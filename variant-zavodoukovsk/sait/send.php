<?php
// Приём заявок с сайта агентства «Вариант».
// 1) Копия каждой заявки сохраняется на сервере: data/leads.csv (не теряется, даже если письмо не ушло).
// 2) Письмо Ольге на почту (MAIL_TO в config.php, можно несколько адресов через запятую).
//    Надёжнее через почтовый ящик с паролем: SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS (mailer.php).
// 3) Max, если в config.php заданы MAX_TOKEN и MAX_CHAT_ID (необязательно).
// Telegram не подключаем: с российского хостинга он недоступен.
header('Content-Type: application/json; charset=utf-8');
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); echo '{"ok":false}'; exit; }
if (!empty($_POST['site'])) { echo '{"ok":true}'; exit; } // ловушка для ботов

$cfg = __DIR__ . '/config.php';
// если в config.php опечатка, заявка всё равно сохранится в data/leads.csv, а форма не сломается
if (is_file($cfg)) { ob_start(); try { require $cfg; } catch (Throwable $e) { @file_put_contents(__DIR__ . '/data/config-error.txt', date('c') . ' ' . $e->getMessage() . "\n", FILE_APPEND); } ob_end_clean(); }

function clean($v, $max) { $v = trim(strip_tags((string)$v)); $v = preg_replace('/\s+/u', ' ', $v); return mb_substr($v, 0, $max); }
$name  = clean(isset($_POST['name']) ? $_POST['name'] : '', 80);
$phone = clean(isset($_POST['phone']) ? $_POST['phone'] : '', 40);
$text  = mb_substr(trim(strip_tags((string)(isset($_POST['text']) ? $_POST['text'] : ''))), 0, 1500);
if (strlen(preg_replace('/\D/', '', $phone)) < 10 || $text === '') { http_response_code(400); echo '{"ok":false,"err":"data"}'; exit; }

// не чаще одной заявки в 20 секунд с одного адреса
$dir = __DIR__ . '/data'; if (!is_dir($dir)) @mkdir($dir, 0750);
$lock = $dir . '/ip_' . md5(isset($_SERVER['REMOTE_ADDR']) ? $_SERVER['REMOTE_ADDR'] : '');
if (is_file($lock) && time() - filemtime($lock) < 20) { http_response_code(429); echo '{"ok":false,"err":"often"}'; exit; }
@touch($lock);

// 1. копия на сервере
$row = [date('Y-m-d H:i:s'), $name, $phone, str_replace(["\r", "\n"], ' | ', $text)];
$f = @fopen($dir . '/leads.csv', 'a'); if ($f) { fputcsv($f, $row, ';'); fclose($f); }

date_default_timezone_set('Asia/Yekaterinburg'); // время Заводоуковска в письме
$msg = "Заявка с сайта агентства «Вариант»\n\n" . $text . "\n\n" . date('d.m.Y H:i');
$sent = [];

// 2. почта: через ящик с паролем (SMTP_* в config.php) или функцией mail() хостинга, см. mailer.php
$mailTo = (defined('MAIL_TO') && strpos(MAIL_TO, '@') !== false) ? MAIL_TO : 'op280472@gmail.com'; // почта Ольги по умолчанию
if ($mailTo && is_file(__DIR__ . '/mailer.php')) {
  require_once __DIR__ . '/mailer.php';
  $kind = trim(str_replace('•', '', strtok($text, "\n")));
  $mlog = [];
  if (site_mail($mailTo, 'Заявка с сайта: ' . $kind . ', ' . $name, $msg, 'Сайт агентства «Вариант»', $mlog)) $sent[] = 'mail';
  else @file_put_contents($dir . '/mail-error.txt', date('c') . "\n" . implode("\n", $mlog) . "\n\n", FILE_APPEND);
}

// 3. Max (если в config.php заданы MAX_TOKEN и MAX_CHAT_ID)
if (defined('MAX_TOKEN') && defined('MAX_CHAT_ID') && strpos(MAX_TOKEN, 'ВСТАВИТЬ') === false && strpos(MAX_CHAT_ID, 'ВСТАВИТЬ') === false && function_exists('curl_init')) {
  $api = defined('MAX_API') ? rtrim(MAX_API, '/') : 'https://platform-api.max.ru';
  $ch = curl_init($api . '/messages?chat_id=' . urlencode(trim(MAX_CHAT_ID)));
  curl_setopt_array($ch, [CURLOPT_POST => 1, CURLOPT_POSTFIELDS => json_encode(['text' => $msg], JSON_UNESCAPED_UNICODE),
    CURLOPT_HTTPHEADER => ['Authorization: ' . trim(MAX_TOKEN), 'Content-Type: application/json'],
    CURLOPT_RETURNTRANSFER => 1, CURLOPT_TIMEOUT => 6, CURLOPT_CONNECTTIMEOUT => 4]);
  $res = curl_exec($ch); if ($res !== false && curl_getinfo($ch, CURLINFO_HTTP_CODE) === 200) $sent[] = 'max'; curl_close($ch);
}

// заявка уже сохранена на сервере, поэтому человеку отвечаем «принято»
echo json_encode(['ok' => true, 'sent' => $sent]);
