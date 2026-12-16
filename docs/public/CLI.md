# CLI-утилита ConsoleCrypt

В Windows, macOS и Linux `consolecrypt-cli` работает с профилями установленного приложения. Изменения хранилища видны обоим клиентам. Избегайте одновременного изменения одной записи. На Android и iOS отдельная CLI-утилита не поставляется.

## Установка и проверка

В «Настройки → CLI-утилита» установите команды CLI. Откройте новый терминал и проверьте, какая копия найдена. Если в PATH осталась старая копия, проверьте порядок каталогов и действие восстановления PATH в настройках. «Удалить команды CLI» убирает созданную приложением ссылку или запись в PATH.

```text
Windows     bin\consolecrypt-cli.exe   (PATH)
macOS       /usr/local/bin/consolecrypt-cli
Linux       ~/.local/bin/consolecrypt-cli

consolecrypt-cli --version
consolecrypt-cli --help
```

![Проверьте путь и номер сборки установленной CLI-утилиты.](../../assets/guide/settings-cli-ru.png)

## Скилл агента cc-cli в 1.5.6

Выберите получателя в окне «Скилл агента · cc-cli». Установка инструкции не предоставляет доступ к хосту. Версия в метаданных SKILL.md берётся из версии клиента вместе с номером сборки. Обновляйте установленную инструкцию отдельно. Сравните `installed_version` и `bundled_version`.

```text
consolecrypt-cli skill status --agent codex
consolecrypt-cli skill show
consolecrypt-cli skill setup --agent codex --dry-run
consolecrypt-cli skill setup --agent codex
```

`--project` выбирает папку проекта вместо домашнего каталога. Без этого флага Codex использует `~/.agents/skills/cc-cli`. Статус `outdated` означает, что управляемая копия отличается от встроенной. При `modified` сохраните локальные изменения и сравните с `skill show`. Установщик сверяет SHA-256 и сохраняет правленые копии. Старые cc-run и cc-result удаляются при переходе только при точном совпадении с поставленными версиями.

![В списке видно, где ещё установлена старая версия скилла. Выбор клиента не предоставляет доступ к серверам.](../../assets/guide/cli-skill-ru.png)

[Скилл cc-cli и его версия · 1.5.6](../../guide/ru.md#cli-skill)

## Профиль доступа и проверка результата

В «Доступ CLI» проверьте конкретные хосты, учётные записи, операции и срок. Для работы требуется агент SSH-сессий под выбранным пользователем. У группы фиксируется состав на момент выдачи. Новые хосты можно добавить с другими правами до исходного срока окончания профиля. Профилем могут пользоваться инструменты вашей локальной учётной записи.

[Временный доступ к выбранным хостам](../../guide/ru.md#cli-access)

![Проверьте выбранный хост, уровень доступа и срок перед выдачей разрешения.](../../assets/guide/cli-grant-ru.png)

Выполните первую команду и подставьте в следующие команды идентификаторы профиля и одного разрешённого хоста. Выберите только операцию из списка этого хоста. RUN замените публичным ID запуска. Если ответ потерялся, используйте последнюю команду, чтобы проверить исходный запуск.

```text
consolecrypt-cli access info
consolecrypt-cli access run resource_usage --scope PROFILE --host HOST
consolecrypt-cli access result RUN --scope PROFILE --host HOST
```

Для отдельных задач доступны `task status ID`, `task wait ID --seconds 30` и, при разрешении на вывод, `task result ID`. Проверьте код завершения самой задачи. Отзыв профиля, истечение срока, блокировка хранилища или выход из приложения прекращают временный доступ. Уже запущенные процессы могут продолжить работу.

[Диагностика из чата с $cc-cli · 1.5.6](../../guide/ru.md#ai-cli-chat)

[Как проверить план Docker из CLI · 1.5.6](../../guide/ru.md#docker-details-cli-review)

## Другие команды и профиль

```text
consolecrypt-cli profiles
consolecrypt-cli unlock-check
consolecrypt-cli host list
consolecrypt-cli cred list
consolecrypt-cli ssh HOST
consolecrypt-cli ssh HOST -- uptime
consolecrypt-cli tunnel list
consolecrypt-cli sftp --help
consolecrypt-cli sync status
consolecrypt-cli device list
consolecrypt-cli backup --help
consolecrypt-cli recovery-kit --help
consolecrypt-cli passphrase --help
consolecrypt-cli ai --help
```

Для выбранной команды добавьте `--help`. Глобальные параметры — `--profile`, `--json`, `--offline`, `-v`. Другой каталог данных задаётся через `--data-dir` или `CONSOLECRYPT_DATA_DIR`. Значения секретов вводите по запросу. Не включайте их в историю оболочки. Для сценариев используйте защищённую среду процесса.

По умолчанию используйте HTTPS. Параметр `--insecure-http` разрешает незашифрованный HTTP за пределами localhost. Включайте его только в доверенной тестовой сети.

```text
CC_PASSPHRASE  CC_PASSWORD  CC_SECRET
CC_KEY_PASSPHRASE  CC_SSH_PASSWORD  CC_RECOVERY_KEY
```

## Реализация

- [Установка скилла и проверка версии](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/rust/cc-cli/src/skill.rs)
- [Общий номер сборки](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/scripts/bump-version.py)
- [Операции временного доступа](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/rust/cc-cli/src/access.rs)
