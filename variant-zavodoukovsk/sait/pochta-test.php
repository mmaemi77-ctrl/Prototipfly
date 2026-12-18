<?php
// Служебная страница: проверка писем с заявками. Пароль и ключи на странице не показываются.
// /pochta-test.php — куда и как уходят письма; /pochta-test.php?send=1 — отправить проверочное письмо (не чаще раза в минуту).
// После настройки файл можно удалить.
ini_set('display_errors', '1'); error_reporting(E_ALL);
header('Content-Type: text/html; charset=utf-8');
header('X-Robots-Tag: noindex');
echo '<meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:17px/1.5 system-ui,sans-serif;padding:20px;max-width:760px">';
function ok($t){ echo '<p style="color:#0a7d32">✔ '.$t.'</p>'; }
function warn($t){ echo '<p style="color:#9a5b00">● '.$t.'</p>'; }
function bad($t){ echo '<p style="color:#b00020">✘ '.$t.'</p>'; }
function h($t){ return htmlspecialchars((string)$t, ENT_QUOTES, 'UTF-8'); }

echo '<h3>Письма с заявками</h3>';
if (!is_file(__DIR__.'/config.php')) { bad('Нет файла config.php.'); exit; }
ob_start(); try { require __DIR__.'/config.php'; ob_end_clean(); } catch (Throwable $e) { ob_end_clean(); bad('В config.php ошибка в записи: '.h($e->getMessage()).'. Часто это «умные» кавычки ’ вместо прямых \'.'); exit; }
if (!is_file(__DIR__.'/mailer.php')) { bad('Нет файла mailer.php: загрузите архив обновления ещё раз.'); exit; }
require_once __DIR__.'/mailer.php';

$mailTo = (defined('MAIL_TO') && strpos(MAIL_TO, '@') !== false) ? MAIL_TO : 'op280472@gmail.com';
ok('Заявки уходят на: <b>'.h($mailTo).'</b>');
if (smtp_on()) ok('Способ: через ящик <b>'.h(SMTP_USER).'</b>, сервер '.h(SMTP_HOST).':'.(defined('SMTP_PORT') ? (int)SMTP_PORT : 465));
else warn('Способ: функция mail() хостинга. Такие письма часто попадают в «Спам» или не доходят до mail.ru. Надёжнее добавить в config.php строки SMTP_HOST, SMTP_USER, SMTP_PASS.');

$err = __DIR__.'/data/mail-error.txt';
if (is_file($err)) warn('Последняя ошибка отправки ('.date('d.m.Y H:i', filemtime($err)).'):<br><small>'.nl2br(h(implode("\n", array_slice(file($err, FILE_IGNORE_NEW_LINES), -14)))).'</small>');

if (isset($_GET['send'])) {
  $lock = __DIR__.'/data/pochta-test.lock';
  if (is_file($lock) && time() - filemtime($lock) < 60) { warn('Проверочное письмо уже отправлялось меньше минуты назад. Подождите минуту и обновите страницу.'); exit; }
  @touch($lock);
  $log = [];
  $r = site_mail($mailTo, 'Проверка: письмо с сайта variant-zvd.pro', "Это проверочное письмо с сайта variant-zvd.pro.\nЕсли оно пришло во «Входящие», заявки с сайта тоже будут приходить сюда.\n\n".date('d.m.Y H:i'), 'Сайт агентства «Вариант»', $log);
  $r ? ok('Проверочное письмо отправлено. Через 1–2 минуты проверьте «Входящие» и папку «Спам».') : bad('Письмо не ушло. Ход отправки ниже, пришлите его скриншот.');
  echo '<pre style="white-space:pre-wrap;font-size:13px;background:#f4f4f4;padding:12px;border-radius:8px">'.h(implode("\n", $log)).'</pre>';
} else {
  echo '<p><a href="?send=1" style="display:inline-block;padding:12px 18px;background:#A9D401;color:#22242B;border-radius:10px;text-decoration:none">Отправить проверочное письмо</a></p>';
}
