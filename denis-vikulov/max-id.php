<?php
// Служебная страница для Max: проверяет ключ бота и показывает номера чатов, куда он добавлен.
// Ключ на странице не выводится. После настройки файл можно удалить.
ini_set('display_errors', '1'); error_reporting(E_ALL);
header('Content-Type: text/html; charset=utf-8');
echo '<meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:18px/1.5 system-ui,sans-serif;padding:20px;max-width:640px">';
function ok($t){ echo '<p style="color:#0a7d32">✔ '.$t.'</p>'; }
function bad($t){ echo '<p style="color:#b00020">✘ '.$t.'</p></body>'; exit; }
if (!is_file(__DIR__.'/config.php')) bad('Нет файла config.php.');
try { require __DIR__.'/config.php'; } catch (Throwable $e) { bad('В config.php ошибка в записи: '.htmlspecialchars($e->getMessage())); }
if (!defined('MAX_TOKEN') || strpos(MAX_TOKEN, 'ВСТАВИТЬ') !== false) bad('В config.php ещё нет ключа бота Max (MAX_TOKEN).');
$api = defined('MAX_API') ? rtrim(MAX_API, '/') : 'https://platform-api.max.ru';
function mx($path, $api) {
  $ch = curl_init($api.$path);
  curl_setopt_array($ch, [CURLOPT_RETURNTRANSFER=>1, CURLOPT_TIMEOUT=>12, CURLOPT_CONNECTTIMEOUT=>6, CURLOPT_HTTPHEADER=>['Authorization: '.trim(MAX_TOKEN)]]);
  $b = curl_exec($ch); $code = curl_getinfo($ch, CURLINFO_HTTP_CODE); $e = curl_error($ch); curl_close($ch);
  return [$b, $code, $e];
}
list($b, $code, $e) = mx('/me', $api);
if ($b === false || $b === '') bad('Сервер не достучался до Max ('.htmlspecialchars($e).'). Адрес API: '.htmlspecialchars($api).'. Если Max сменил адрес, впишите новый в config.php как MAX_API.');
if ($code == 401) bad('Max не принял ключ. Проверьте, что ключ скопирован целиком, без пробелов.');
$me = json_decode($b, true);
if ($code != 200 || !$me) bad('Max ответил кодом '.$code.': '.htmlspecialchars(mb_substr($b, 0, 300)));
ok('Связь с Max есть, бот: '.htmlspecialchars(isset($me['name']) ? $me['name'] : (isset($me['username']) ? $me['username'] : 'найден')));
list($b, $code) = mx('/chats', $api);
$j = json_decode((string)$b, true);
$chats = isset($j['chats']) ? $j['chats'] : [];
if (!$chats) bad('Бот пока не видит ни одного чата. Добавьте его в группу «Заявки с сайта», напишите там что-нибудь и обновите страницу.');
echo '<p>Номер чата для config.php (MAX_CHAT_ID):</p>';
foreach ($chats as $c) echo '<p style="font-size:22px"><b>'.htmlspecialchars((string)$c['chat_id']).'</b> — '.htmlspecialchars(isset($c['title']) ? $c['title'] : '').'</p>';
echo '</body>';
