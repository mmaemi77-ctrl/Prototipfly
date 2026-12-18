<?php
// Отправка писем с заявками.
// Если в config.php заданы SMTP_HOST, SMTP_USER и SMTP_PASS, письмо уходит через почтовый ящик с паролем
// (например, zayavki@variant-zvd.pro на SpaceWeb или ящик на mail.ru). Такие письма почтовики не прячут в спам.
// Без этих настроек письмо уходит обычной функцией mail() хостинга.
// $log собирает ход отправки без пароля: его показывает pochta-test.php и пишет send.php при ошибке.

function site_mail($to, $subject, $body, $fromName, &$log) {
  $log = [];
  $subjEnc = '=?UTF-8?B?' . base64_encode($subject) . '?=';
  $nameEnc = '=?UTF-8?B?' . base64_encode($fromName) . '?=';
  if (smtp_on()) {
    $port = defined('SMTP_PORT') ? (int)SMTP_PORT : 465;
    $ok = smtp_send(trim(SMTP_HOST), $port, trim(SMTP_USER), SMTP_PASS, $to, $subjEnc, $body, $nameEnc, $log, true);
    // сертификат почтового сервера не прошёл проверку на старом PHP хостинга: пробуем ещё раз без проверки
    if (!$ok && $port == 465 && strpos(implode(' ', $log), 'нет соединения') !== false) {
      $log[] = 'повтор без проверки сертификата';
      $ok = smtp_send(trim(SMTP_HOST), $port, trim(SMTP_USER), SMTP_PASS, $to, $subjEnc, $body, $nameEnc, $log, false);
    }
    return $ok;
  }
  $from = defined('MAIL_FROM') ? MAIL_FROM : 'noreply@variant-zvd.pro';
  $headers = "From: $nameEnc <$from>\r\nMIME-Version: 1.0\r\nContent-Type: text/plain; charset=utf-8\r\nContent-Transfer-Encoding: 8bit\r\n";
  $ok = @mail($to, $subjEnc, $body, $headers, '-f' . $from);
  $log[] = 'mail() хостинга: ' . ($ok ? 'письмо принято к отправке' : 'хостинг отказал');
  return $ok;
}

function smtp_on() {
  return defined('SMTP_HOST') && defined('SMTP_USER') && defined('SMTP_PASS')
    && trim(SMTP_HOST) !== '' && strpos(SMTP_USER, '@') !== false
    && SMTP_PASS !== '' && strpos(SMTP_PASS, 'ВСТАВИТЬ') === false && strpos(SMTP_PASS, 'ПАРОЛЬ') === false;
}

function smtp_read($fp, &$log) {
  $data = '';
  while (($line = fgets($fp, 1024)) !== false) {
    $data .= $line;
    if (strlen($line) < 4 || $line[3] !== '-') break; // последняя строка ответа: «250 OK», а не «250-…»
  }
  $log[] = '← ' . trim(preg_replace('/\s+/', ' ', $data));
  return (int)substr($data, 0, 3);
}

function smtp_cmd($fp, $cmd, $expect, &$log, $show = null) {
  fwrite($fp, $cmd . "\r\n");
  $log[] = '→ ' . ($show !== null ? $show : $cmd);
  $code = smtp_read($fp, $log);
  return in_array($code, (array)$expect, true);
}

function smtp_send($host, $port, $user, $pass, $to, $subjEnc, $body, $nameEnc, &$log, $verify) {
  $remote = ($port == 465 ? 'ssl://' : 'tcp://') . $host . ':' . $port;
  $ctx = stream_context_create(['ssl' => ['verify_peer' => $verify, 'verify_peer_name' => $verify, 'allow_self_signed' => !$verify]]);
  $fp = @stream_socket_client($remote, $errno, $errstr, 8, STREAM_CLIENT_CONNECT, $ctx);
  if (!$fp) { $log[] = "нет соединения с $host:$port ($errno $errstr)"; return false; }
  stream_set_timeout($fp, 10);
  $domain = substr(strrchr($user, '@'), 1);
  $ok = smtp_read($fp, $log) === 220 && smtp_cmd($fp, 'EHLO ' . $domain, 250, $log);
  if ($ok && $port != 465) {
    // порты 587 и 25: шифрование включается командой STARTTLS
    if (smtp_cmd($fp, 'STARTTLS', 220, $log)) {
      $ok = @stream_socket_enable_crypto($fp, true, STREAM_CRYPTO_METHOD_TLS_CLIENT) && smtp_cmd($fp, 'EHLO ' . $domain, 250, $log);
      if (!$ok) $log[] = 'не удалось включить шифрование';
    }
  }
  $ok = $ok
    && smtp_cmd($fp, 'AUTH LOGIN', 334, $log)
    && smtp_cmd($fp, base64_encode($user), 334, $log, '(логин)')
    && smtp_cmd($fp, base64_encode($pass), 235, $log, '(пароль)');
  if (!$ok) { $log[] = 'почтовый сервер не принял логин или пароль (или ящик ещё не создан)'; fclose($fp); return false; }
  $sent = 0;
  foreach (array_filter(array_map('trim', explode(',', $to))) as $rcpt) {
    if (!smtp_cmd($fp, 'MAIL FROM:<' . $user . '>', 250, $log)) break;
    if (!smtp_cmd($fp, 'RCPT TO:<' . $rcpt . '>', [250, 251], $log)) { smtp_cmd($fp, 'RSET', 250, $log); continue; }
    if (!smtp_cmd($fp, 'DATA', 354, $log)) break;
    $msg = 'Date: ' . date('r') . "\r\n"
         . "From: $nameEnc <$user>\r\n"
         . "To: <$rcpt>\r\n"
         . "Subject: $subjEnc\r\n"
         . 'Message-ID: <' . time() . '.' . mt_rand(100000, 999999) . '@' . $domain . ">\r\n"
         . "MIME-Version: 1.0\r\nContent-Type: text/plain; charset=utf-8\r\nContent-Transfer-Encoding: base64\r\n\r\n"
         . rtrim(chunk_split(base64_encode($body), 76, "\r\n")) . "\r\n.";
    if (smtp_cmd($fp, $msg, 250, $log, '(текст письма)')) $sent++;
  }
  smtp_cmd($fp, 'QUIT', 221, $log);
  fclose($fp);
  return $sent > 0;
}
