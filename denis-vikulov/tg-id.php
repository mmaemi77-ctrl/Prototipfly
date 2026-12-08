<?php
// Служебная страница: проверяет ключ бота и связь с Telegram, показывает номер группы.
// Ключ бота на странице не выводится. После настройки файл можно удалить.
ini_set('display_errors', '1'); error_reporting(E_ALL);
header('Content-Type: text/html; charset=utf-8');
echo '<meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:18px/1.5 system-ui,sans-serif;padding:20px;max-width:640px">';
function ok($t){ echo '<p style="color:#0a7d32">✔ '.$t.'</p>'; }
function bad($t){ echo '<p style="color:#b00020">✘ '.$t.'</p></body>'; exit; }

if (!is_file(__DIR__.'/config.php')) bad('Нет файла config.php в этой папке.');
ob_start(); try { require __DIR__.'/config.php'; ob_end_clean(); } catch (Throwable $e) { ob_end_clean(); bad('В config.php ошибка в записи (кавычки или скобки): '.htmlspecialchars($e->getMessage())); }
if (!defined('TG_TOKEN')) bad('В config.php нет строки с TG_TOKEN, или в первой строке нет &lt;?php.');
$t = trim(TG_TOKEN);
if (strpos($t, 'ВСТАВИТЬ') !== false) bad('Ключ бота ещё не вписан в config.php.');
if (!preg_match('/^\d+:[A-Za-z0-9_-]{30,}$/', $t)) bad('Ключ выглядит неправильно: внутри кавычек должен быть только ключ, без пробелов и переносов.');
ok('config.php читается, ключ записан.');

function tg($method, $t) {
  $url = 'https://api.telegram.org/bot'.$t.'/'.$method;
  if (function_exists('curl_init')) {
    $ch = curl_init($url);
    curl_setopt_array($ch, [CURLOPT_RETURNTRANSFER=>1, CURLOPT_TIMEOUT=>12, CURLOPT_CONNECTTIMEOUT=>6]);
    $body = curl_exec($ch); $err = curl_error($ch); curl_close($ch);
    return [$body, $err];
  }
  $body = @file_get_contents($url, false, stream_context_create(['http'=>['timeout'=>12]]));
  return [$body, $body === false ? 'нет ответа' : ''];
}
list($b, $e) = tg('getMe', $t);
if ($b === false || $b === '') bad('Сервер хостинга не достучался до Telegram ('.htmlspecialchars($e).'). Напишите в поддержку SpaceWeb: «нужен исходящий доступ к api.telegram.org по https».');
$me = json_decode($b, true);
if (empty($me['ok'])) bad('Telegram не принял ключ. Проверьте, что ключ скопирован целиком.');
ok('Связь с Telegram есть, бот @'.htmlspecialchars($me['result']['username']).' на месте.');

list($b, $e) = tg('getUpdates', $t);
$j = json_decode((string)$b, true);
$chats = [];
if (!empty($j['result'])) foreach ($j['result'] as $u) foreach (['message','my_chat_member','channel_post'] as $k)
  if (!empty($u[$k]['chat']) && $u[$k]['chat']['type'] !== 'private') $chats[$u[$k]['chat']['id']] = isset($u[$k]['chat']['title']) ? $u[$k]['chat']['title'] : '';
if (!$chats) bad('Бот пока не видит группу. В группе напишите сообщение, начиная с @ и адреса бота, и обновите страницу.');
echo '<p>Номер группы для config.php (вместе с минусом):</p>';
foreach ($chats as $id => $title) echo '<p style="font-size:22px"><b>'.htmlspecialchars((string)$id).'</b> — '.htmlspecialchars($title).'</p>';
echo '</body>';
