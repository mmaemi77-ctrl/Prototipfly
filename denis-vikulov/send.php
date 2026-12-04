<?php
// Приём заявок с сайта: пишет копию на сервер (data/leads.csv) и отправляет в Telegram-группу.
// Токен бота и ID группы лежат в config.php на хостинге, в код страницы они не попадают.
header('Content-Type: application/json; charset=utf-8');
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); echo '{"ok":false}'; exit; }
if (!empty($_POST['site'])) { echo '{"ok":true}'; exit; } // ловушка для ботов: настоящий человек это поле не видит

$cfg = __DIR__ . '/config.php';
if (!is_file($cfg)) { http_response_code(500); echo '{"ok":false,"err":"config"}'; exit; }
require $cfg;

function clean($v, $max) { $v = trim(strip_tags((string)$v)); $v = preg_replace('/\s+/u', ' ', $v); return mb_substr($v, 0, $max); }
$name  = clean($_POST['name'] ?? '', 80);
$phone = clean($_POST['phone'] ?? '', 40);
$text  = trim(strip_tags((string)($_POST['text'] ?? '')));
$text  = mb_substr($text, 0, 1500);
if (strlen(preg_replace('/\D/', '', $phone)) < 10 || $text === '') { http_response_code(400); echo '{"ok":false,"err":"data"}'; exit; }

// не чаще одной заявки в 20 секунд с одного адреса
$dir = __DIR__ . '/data'; if (!is_dir($dir)) @mkdir($dir, 0750);
$ip = $_SERVER['REMOTE_ADDR'] ?? '';
$lock = $dir . '/ip_' . md5($ip);
if (is_file($lock) && time() - filemtime($lock) < 20) { http_response_code(429); echo '{"ok":false,"err":"often"}'; exit; }
@touch($lock);

// копия заявки на сервере в России
$row = [date('Y-m-d H:i:s'), $name, $phone, str_replace(["\r","\n"], ' | ', $text)];
$f = @fopen($dir . '/leads.csv', 'a'); if ($f) { fputcsv($f, $row, ';'); fclose($f); }

// отправка в Telegram
$msg = "Заявка с сайта Дениса Викулова\n" . $text . "\n" . date('d.m.Y H:i');
$url = 'https://api.telegram.org/bot' . trim(TG_TOKEN) . '/sendMessage';
$post = http_build_query(['chat_id' => trim(TG_CHAT_ID), 'text' => $msg, 'disable_web_page_preview' => 1]);
$ok = false;
if (function_exists('curl_init')) {
  $ch = curl_init($url);
  curl_setopt_array($ch, [CURLOPT_POST => 1, CURLOPT_POSTFIELDS => $post, CURLOPT_RETURNTRANSFER => 1, CURLOPT_TIMEOUT => 10]);
  $res = curl_exec($ch); $ok = $res !== false && curl_getinfo($ch, CURLINFO_HTTP_CODE) === 200; curl_close($ch);
} else {
  $res = @file_get_contents($url, false, stream_context_create(['http' => ['method' => 'POST', 'header' => "Content-Type: application/x-www-form-urlencoded\r\n", 'content' => $post, 'timeout' => 10]]));
  $ok = $res !== false;
}
// заявка уже сохранена на сервере, поэтому человеку отвечаем «принято», даже если Telegram не ответил
echo json_encode(['ok' => true, 'tg' => $ok]);
