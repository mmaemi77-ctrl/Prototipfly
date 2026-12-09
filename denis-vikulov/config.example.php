<?php
// Настройки заявок. На хостинге этот файл называется config.php. В репозиторий и переписку не отправлять.
define('MAIL_TO', 'ВСТАВИТЬ_ПОЧТУ');              // куда слать заявки, можно несколько через запятую
define('TG_TOKEN', 'ВСТАВИТЬ_ТОКЕН');             // Telegram (если хостинг достаёт до api.telegram.org)
define('TG_CHAT_ID', 'ВСТАВИТЬ_НОМЕР_ГРУППЫ');
define('MAX_TOKEN', 'ВСТАВИТЬ_ТОКЕН_MAX');           // Max: ключ бота
define('MAX_CHAT_ID', 'ВСТАВИТЬ_НОМЕР_ЧАТА_MAX');      // покажет max-id.php
// Письма через почтовый ящик с паролем (надёжнее mail(), письма не уходят в спам). Проверка: /pochta-test.php
define('SMTP_HOST', 'smtp.spaceweb.ru');            // для ящика на mail.ru: smtp.mail.ru
define('SMTP_PORT', 465);
define('SMTP_USER', 'zayavki@vikulov-dom.ru');      // ящик, от имени которого уходят письма
define('SMTP_PASS', 'ПАРОЛЬ');                      // пароль ящика (для mail.ru: пароль для внешних приложений)
