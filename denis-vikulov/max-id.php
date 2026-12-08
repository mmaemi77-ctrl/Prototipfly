<?php
// Служебная страница: проверка заявок (почта и Max) и поиск номера чата Max.
// Ключи на странице не показываются. Личные данные из заявок тоже. После настройки файл можно удалить.
ini_set('display_errors', '1'); error_reporting(E_ALL);
header('Content-Type: text/html; charset=utf-8');
echo '<meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:17px/1.5 system-ui,sans-serif;padding:20px;max-width:760px">';
function ok($t){ echo '<p style="color:#0a7d32">✔ '.$t.'</p>'; }
function warn($t){ echo '<p style="color:#9a5b00">● '.$t.'</p>'; }
function bad($t, $stop = true){ echo '<p style="color:#b00020">✘ '.$t.'</p>'; if ($stop) { echo '</body>'; exit; } }
function h($t){ return htmlspecialchars((string)$t, ENT_QUOTES, 'UTF-8'); }

// 1. config.php
if (!is_file(__DIR__.'/config.php')) bad('Нет файла config.php.');
ob_start(); try { require __DIR__.'/config.php'; ob_end_clean(); } catch (Throwable $e) { ob_end_clean(); bad('В config.php ошибка в записи: '.h($e->getMessage())); }
echo '<h3>Почта</h3>';
$mailTo = (defined('MAIL_TO') && strpos(MAIL_TO, '@') !== false) ? MAIL_TO : 'Dvikulov77@mail.ru';
ok('Заявки уходят на: <b>'.h($mailTo).'</b>'.(defined('MAIL_TO') ? '' : ' (адрес по умолчанию, в config.php строки MAIL_TO нет — так тоже можно)'));
$leads = __DIR__.'/data/leads.csv';
if (is_file($leads)) { $n = count(file($leads)); ok('Заявок сохранено на сервере: '.$n.', последняя: '.date('d.m.Y H:i', filemtime($leads))); }
else warn('Заявок на сервере пока нет.');
if (is_file(__DIR__.'/data/config-error.txt')) warn('Была ошибка в config.php (форма при этом работала). Последняя запись: '.h(trim(@end(file(__DIR__.'/data/config-error.txt')))));

if (isset($_GET['test'])) {
  $from = defined('MAIL_FROM') ? MAIL_FROM : 'noreply@vikulov-dom.ru';
  $subj = '=?UTF-8?B?'.base64_encode('Проверка: письмо с сайта vikulov-dom.ru').'?=';
  $hd = "From: =?UTF-8?B?".base64_encode('Сайт Дениса Викулова')."?= <$from>\r\nMIME-Version: 1.0\r\nContent-Type: text/plain; charset=utf-8\r\n";
  $r = 0; foreach (array_filter(array_map('trim', explode(',', $mailTo))) as $to) $r += @mail($to, $subj, "Это проверочное письмо с сайта. Если оно пришло, заявки тоже приходят.\n".date('d.m.Y H:i'), $hd, '-f'.$from) ? 1 : 0;
  $r ? ok('Проверочное письмо отправлено. Проверьте почту и папку «Спам» через 1–2 минуты.') : bad('Хостинг не смог отправить письмо (функция mail выключена). Напишите в поддержку SpaceWeb.', false);
}

// 2. Max
echo '<h3>Max</h3>';
if (!defined('MAX_TOKEN') || strpos(MAX_TOKEN, 'ВСТАВИТЬ') !== false) bad('Ключ Max не читается: проверьте, что первая строка config.php — &lt;?php, и что в строке MAX_TOKEN есть ключ.');
$api = defined('MAX_API') ? rtrim(MAX_API, '/') : 'https://platform-api.max.ru';
function mx($path, $api, $post = null) {
  $ch = curl_init($api.$path);
  $o = [CURLOPT_RETURNTRANSFER=>1, CURLOPT_TIMEOUT=>15, CURLOPT_CONNECTTIMEOUT=>6, CURLOPT_HTTPHEADER=>['Authorization: '.trim(MAX_TOKEN), 'Content-Type: application/json']];
  if ($post !== null) { $o[CURLOPT_POST] = 1; $o[CURLOPT_POSTFIELDS] = json_encode($post, JSON_UNESCAPED_UNICODE); }
  curl_setopt_array($ch, $o);
  $b = curl_exec($ch); $code = curl_getinfo($ch, CURLINFO_HTTP_CODE); $e = curl_error($ch); curl_close($ch);
  return [$b, $code, $e];
}
// ищет все chat_id в ответе, с названием чата, если есть
function findChats($x, &$out, $title = '') {
  if (!is_array($x)) return;
  $t = isset($x['title']) && is_string($x['title']) ? $x['title'] : $title;
  foreach ($x as $k => $v) {
    if ($k === 'chat_id' && (is_int($v) || (is_string($v) && preg_match('/^-?\d+$/', $v)))) { if (!isset($out[$v]) || $t) $out[$v] = $t; }
    elseif (is_array($v)) findChats($v, $out, $t);
  }
}
list($b, $code, $e) = mx('/me', $api);
if ($b === false || $b === '') bad('Сервер не достучался до Max ('.h($e).'). Адрес API: '.h($api).'.');
if ($code == 401) bad('Max не принял ключ. Проверьте, что ключ скопирован целиком.');
$me = json_decode($b, true);
ok('Связь с Max есть, бот: '.h(isset($me['username']) ? $me['username'] : (isset($me['name']) ? $me['name'] : '')));

$chats = [];
list($b1, $c1) = mx('/chats?count=100', $api); findChats(json_decode((string)$b1, true), $chats);
list($b2, $c2) = mx('/updates?limit=100&timeout=0', $api); findChats(json_decode((string)$b2, true), $chats);

if ($chats) {
  echo '<p>Номер чата для config.php (MAX_CHAT_ID), с минусом, если он есть:</p>';
  foreach ($chats as $id => $t) echo '<p style="font-size:22px"><b>'.h($id).'</b>'.($t ? ' — '.h($t) : '').'</p>';
} else {
  bad('Бот пока не видит ни одного чата.', false);
  echo '<p>Что проверить: бот добавлен именно в групповой чат (не в канал); после добавления в чате написано новое сообщение, которое начинается с упоминания бота через @; в настройках чата у бота есть права администратора.</p>';
}
if (defined('MAX_CHAT_ID') && strpos(MAX_CHAT_ID, 'ВСТАВИТЬ') === false && isset($_GET['test'])) {
  list($b3, $c3) = mx('/messages?chat_id='.urlencode(trim(MAX_CHAT_ID)), $api, ['text' => 'Проверка: так будут приходить заявки с сайта vikulov-dom.ru']);
  $c3 == 200 ? ok('Проверочное сообщение отправлено в чат Max.') : bad('Max не принял сообщение (код '.$c3.'): '.h(mb_substr((string)$b3, 0, 300)), false);
}
echo '<details style="margin-top:24px"><summary>Технические ответы Max (для разработчика)</summary><pre style="white-space:pre-wrap;font-size:13px;background:#f4f4f4;padding:10px">/chats → '.$c1.'<br>'.h(mb_substr((string)$b1, 0, 1500)).'<br><br>/updates → '.$c2.'<br>'.h(mb_substr((string)$b2, 0, 2500)).'</pre></details>';
echo '<p style="margin-top:24px"><a href="?test=1">Отправить проверочное письмо и сообщение в Max</a></p></body>';
