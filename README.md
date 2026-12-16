# ConsoleCrypt

[Скачать приложение](https://consolecrypt.dev/download?lang=ru) · [Пакеты и контрольные суммы](https://github.com/evsikovas/consolecrypt-client/releases/latest) · [Сервер синхронизации](https://github.com/evsikovas/consolecrypt-server/releases/latest)

| Язык | Руководство со скриншотами | Справочник | Практические инструкции |
| --- | --- | --- | --- |
| Русский | [Руководство](guide/ru.md) | [Справочник](docs/public/README.md) | [Агент SSH-сессий](docs/public/SSH_AGENT.md) · [Автоматизация](docs/public/AUTOMATION.md) · [CLI](docs/public/CLI.md) |
| English | [User guide](guide/en.md) | [Reference](docs/public/en/README.md) | [SSH session agent](docs/public/en/SSH_AGENT.md) · [Automation](docs/public/en/AUTOMATION.md) · [CLI](docs/public/en/CLI.md) |
| Español | [Guía](guide/es.md) | [Referencia](docs/public/es/README.md) | [Agente de sesiones SSH](docs/public/es/SSH_AGENT.md) · [Automatización](docs/public/es/AUTOMATION.md) · [CLI](docs/public/es/CLI.md) |
| 中文 | [使用指南](guide/zh.md) | [参考文档](docs/public/zh/README.md) | [SSH 会话代理](docs/public/zh/SSH_AGENT.md) · [自动化](docs/public/zh/AUTOMATION.md) · [CLI](docs/public/zh/CLI.md) |

## С чего начать

- [Вернуться к SSH-сессии с другого устройства](guide/ru.md#terminal-ssh-resume)
- [Подключить установленный Runner и проверить задание](docs/public/AUTOMATION.md)
- [Проверить версию скилла cc-cli и настроить доступ](guide/ru.md#cli-skill)
- [Сравнить возможности на разных платформах](docs/public/PLATFORM_SUPPORT.md)
- [Посмотреть трафик между двумя хостами с помощью TCPdump](guide/ru.md#tcpdump)
- [Собрать образ по SSH и развернуть его в Kubernetes](guide/ru.md#docker-details-deploy-kubernetes)
- [Установить приложение и создать профиль](guide/ru.md#first-start)
- [Добавить SSH- или RDP-хост](guide/ru.md#hosts)
- [Посмотреть нагрузку Linux-сервера](guide/ru.md#terminal-ssh-monitoring)
- [Открыть секрет в Vault или OpenBao](guide/ru.md#password-manager-vault-openbao)

## Клиент и сервер

- [Готовые выпуски клиента](https://github.com/evsikovas/consolecrypt-client/releases).
- [Клиент: исходники и сборка](https://github.com/evsikovas/consolecrypt-client).
- [Сервер и протокол](https://github.com/evsikovas/consolecrypt-server).
- [Свой сервер в Docker и Kubernetes](docs/public/HOSTING.md).
- Свой сервер: [справочник параметров](guide/ru.md#server-reference), [корпоративный вход — рецепты](guide/ru.md#server-idp), [параметры по способам установки](guide/ru.md#server-settings).
- [Совместный доступ](docs/public/SHARING.md).
- [Аккаунт и синхронизация](docs/public/SYNC_ACCOUNT.md): подключение к серверу, одобрение нового устройства, корпоративный вход.
- [Android: публикация в RuStore](docs/public/ANDROID_RUSTORE.md): подпись APK/AAB, CI и обновления через магазин.
- [Пароли в KDBX, Vault и OpenBao](docs/public/KEEPASS.md) · [Импорт и экспорт записей](guide/ru.md#password-manager-kdbx-transfer) · [Подключение к Vault и OpenBao](guide/ru.md#password-manager-vault-openbao).
- [Поддержка платформ](docs/public/PLATFORM_SUPPORT.md).
- [Буфер обмена](docs/public/CLIPBOARD.md): защищённое копирование секретов и автоочистка.
- [Ключ безопасности (YubiKey, FIDO2)](docs/public/SECURITY_KEY.md): разблокировка хранилища физическим ключом на Windows и macOS.
- Свой сервер: [параметры](docs/public/CONFIGURATION.md), [корпоративный вход](docs/public/ENTERPRISE.md).
- [RDP](docs/public/RDP.md), включая мобильный тачпад.
- [Локальные терминалы: zsh, PowerShell, cmd и WSL](docs/public/LOCAL_TERMINALS.md).
- [Локальный ИИ на Windows, macOS и Linux x64](docs/public/LOCAL_AI.md): три модели и сохранение установленных файлов при обновлении.
- [Kubernetes](docs/public/KUBERNETES.md): подключения, ресурсы, логи, Helm и GitOps.
- [Базы данных](docs/public/DATABASES.md): подключения и маршруты, запросы, защита прода и ИИ-помощник.
- [Docker](docs/public/DOCKER.md): контейнеры, логи, тома, пробросы и compose-проекты.


## Установка и обновления

- [Сборка из исходников](docs/public/BUILDING.md)
- [Обновление приложения и перенос данных Android](docs/public/UPDATES.md)
- [Выпуски клиента](https://github.com/evsikovas/consolecrypt-client/releases) и [выпуски сервера](https://github.com/evsikovas/consolecrypt-server/releases) на GitHub

## Обновление документации

Проверяйте инструкции по опубликованному клиенту. В справочнике и на сайте описывайте действия и условия доступности функции. Историю изменений ведите в GitHub Releases. Обновляйте все четыре языка вместе. Для снимков используйте демонстрационные данные.

Исходник руководства и снимки переносятся из репозитория сайта командой `node scripts/render-guide.mjs ../consolecrypt-site .`. Тематические справочники в `docs/public` редактируются отдельно. Перед публикацией проверьте ссылки и генерацию Markdown.

## Лицензия

Текущая собственная документация — [AGPL-3.0-only](LICENSE), Alexander Evsikov.
Сторонние материалы и исторические выпуски сохраняют свои условия.

## Генерация Markdown

Нужен Node.js 22+. Из корня этой репы, без установки npm-зависимостей:

```sh
node scripts/render-guide.mjs . .
node scripts/render-guide.mjs . . --check
python3 scripts/check-references.py
```

Генератор проверяет четыре локали, структуру глав, наличие изображений,
размеры PNG и SHA-256 по манифесту. Режим `--check` не изменяет файлы.
