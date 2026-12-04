<?php
// Служебная страница: показывает номер Telegram-группы, куда добавлен бот.
// Порядок: вписать токен в config.php, написать в группе любое сообщение с упоминанием бота, открыть эту страницу.
// Номер вписать в config.php как TG_CHAT_ID, а ЭТОТ ФАЙЛ СРАЗУ УДАЛИТЬ с хостинга.
header('Content-Type: text/html; charset=utf-8');
require __DIR__ . '/config.php';
$res = @file_get_contents('https://api.telegram.org/bot' . trim(TG_TOKEN) . '/getUpdates');
$j = $res ? json_decode($res, true) : null;
echo '<meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:18px/1.5 system-ui;padding:20px">';
if (!$j || empty($j['ok'])) { echo '<p>Не получилось связаться с Telegram. Проверьте токен в config.php.</p>'; exit; }
$chats = [];
foreach ($j['result'] as $u) { foreach (['message','my_chat_member','channel_post'] as $k) { if (!empty($u[$k]['chat'])) { $c = $u[$k]['chat']; if ($c['type'] !== 'private') $chats[$c['id']] = $c['title'] ?? ''; } } }
if (!$chats) { echo '<p>Групп пока не видно. Напишите в группе сообщение с упоминанием бота (например, @имя_бота привет) и обновите страницу.</p>'; exit; }
echo '<p>Номер группы для config.php:</p>';
foreach ($chats as $id => $t) echo '<p><b>' . htmlspecialchars((string)$id) . '</b> — ' . htmlspecialchars($t) . '</p>';
echo '<p style="color:#b00">После этого удалите файл tg-id.php с хостинга.</p>';
