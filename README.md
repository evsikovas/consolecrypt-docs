# ConsoleCrypt — документация

Руководство описывает клиент 1.5.6. [Скачать ConsoleCrypt](https://consolecrypt.dev/download?lang=ru) · [Проверки релиза](https://github.com/evsikovas/consolecrypt-client/actions/runs/49717604554)

| Язык | Руководство со скриншотами | Техническая документация и выпуски | Выпуск и инструкции |
| --- | --- | --- | --- |
| Русский | [Руководство](guide/ru.md) | [Справочник](docs/public/README.md) | [Версия 1.5.6](docs/public/GUIDE_1_5_6.md) · [Агент SSH-сессий](docs/public/SSH_AGENT.md) |
| English | [User guide](guide/en.md) | [Reference](docs/public/en/README.md) | [1.5.6](docs/public/en/GUIDE_1_5_6.md) · [SSH session agent](docs/public/en/SSH_AGENT.md) |
| Español | [Guía de uso](guide/es.md) | [Referencia](docs/public/es/README.md) | [1.5.6](docs/public/es/GUIDE_1_5_6.md) · [Agente de sesiones SSH](docs/public/es/SSH_AGENT.md) |
| 简体中文 | [使用指南](guide/zh.md) | [技术参考](docs/public/zh/README.md) | [1.5.6](docs/public/zh/GUIDE_1_5_6.md) · [SSH 会话代理](docs/public/zh/SSH_AGENT.md) |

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
- [Сервер и протокол](https://github.com/evsikovas/consolecrypt-server) · [Изменения сервера 0.2.12](https://github.com/evsikovas/consolecrypt-server/releases/tag/v0.2.12).
- [Свой сервер в Docker и Kubernetes](docs/public/HOSTING.md).
- Свой сервер: [справочник параметров](guide/ru.md#server-reference), [корпоративный вход — рецепты](guide/ru.md#server-idp), [параметры по способам установки](guide/ru.md#server-settings).
- [Совместный доступ](docs/public/SHARING.md).
- [Аккаунт и синхронизация](docs/public/SYNC_ACCOUNT.md): подключение к серверу, одобрение нового устройства, корпоративный вход.
- [Android: публикация в RuStore](docs/public/ANDROID_RUSTORE.md): подпись APK/AAB, CI и обновления через магазин.
- [Пароли в KDBX, Vault и OpenBao](docs/public/KEEPASS.md) · [Импорт и экспорт записей](guide/ru.md#password-manager-kdbx-transfer) · [Подключение к Vault и OpenBao](guide/ru.md#password-manager-vault-openbao).
- [Поддержка платформ 1.0](docs/public/PLATFORM_SUPPORT.md), [совместимость сервера](docs/public/COMPATIBILITY_1_0.md).
- [Буфер обмена](docs/public/CLIPBOARD.md): защищённое копирование секретов и автоочистка.
- [Ключ безопасности (YubiKey, FIDO2)](docs/public/SECURITY_KEY.md): разблокировка хранилища физическим ключом на Windows и macOS.
- Свой сервер: [параметры](docs/public/CONFIGURATION.md), [корпоративный вход](docs/public/ENTERPRISE.md).
- [RDP](docs/public/RDP.md), включая мобильный тачпад.
- [Локальные терминалы: zsh, PowerShell, cmd и WSL](docs/public/LOCAL_TERMINALS.md).
- [Локальный ИИ на Windows, macOS и Linux x64](docs/public/LOCAL_AI.md): три модели и сохранение установленных файлов при обновлении.
- [Kubernetes](docs/public/KUBERNETES.md): подключения, ресурсы, логи, Helm и GitOps.
- [Базы данных](docs/public/DATABASES.md): подключения и маршруты, запросы, защита прода и ИИ-помощник.
- [Docker](docs/public/DOCKER.md): контейнеры, логи, тома, пробросы и compose-проекты.

## Сборка и выпуски

- [Мобильный RDP и настольные улучшения](docs/public/RELEASE_0_5_5.md).
- [Исправление комплекта восстановления на телефоне](docs/public/RELEASE_0_5_6.md).
- [Linux](docs/public/BUILD_LINUX.md).
- [macOS и Android](docs/public/BUILDING.md), [Windows](docs/public/BUILD_WINDOWS.md), [iOS Simulator](docs/public/BUILD_IOS.md).
- [Обновления](docs/public/UPDATES.md), [версия 1.5.6](docs/public/RELEASE_1_5_6.md), [версия 1.4.2](docs/public/RELEASE_1_4_2.md), [версия 1.3.5](docs/public/RELEASE_1_3_5.md), [версия 1.3.1](docs/public/RELEASE_1_3_1.md), [версия 1.2.5](docs/public/RELEASE_1_2_5.md), [версия 1.2.3](docs/public/RELEASE_1_2_3.md), [версия 1.2.1](docs/public/RELEASE_1_2_1.md), [версия 1.2.0](docs/public/RELEASE_1_2_0.md), [версия 1.1.3](docs/public/RELEASE_1_1_3.md), [версия 1.1.0](docs/public/RELEASE_1_1_0.md), [версия 1.0.6](docs/public/RELEASE_1_0_6.md), [версия 1.0.4](docs/public/RELEASE_1_0_4.md), [версия 1.0.1](docs/public/RELEASE_1_0_1.md), [версия 1.0.0](docs/public/RELEASE_1_0_0.md), [версия 0.9.15](docs/public/RELEASE_0_9_15.md), [версия 0.9.14](docs/public/RELEASE_0_9_14.md), [версия 0.9.2](docs/public/RELEASE_0_9_2.md), [версия 0.9.1](docs/public/RELEASE_0_9_1.md), [версия 0.8.6](docs/public/RELEASE_0_8_6.md), [версия 0.8.5](docs/public/RELEASE_0_8_5.md), [версия 0.6.4](docs/public/RELEASE_0_6_4.md).
- [GitHub Actions и раннеры](docs/public/GITHUB_ACTIONS.md).
- [Подписание и продление ленты обновлений](docs/public/UPDATE_FEED_PUBLISHER.md).
- [Рабочий сайт](https://consolecrypt.dev/guide?lang=ru).

## Готовые сборки 1.5.6

11 файлов выпущено из одного тега [v1.5.6](https://github.com/evsikovas/consolecrypt-client/releases/tag/v1.5.6).
Перед установкой сверьте файл с [SHA-256 релиза](https://github.com/evsikovas/consolecrypt-client/releases/download/v1.5.6/SHA256SUMS-1.5.6.txt).

| Платформа | Сборка | Файл | Размер, байт |
| --- | --- | --- | ---: |
| macOS, Apple Silicon и Intel | 1.5.6+126021 | [DMG](https://github.com/evsikovas/consolecrypt-client/releases/download/v1.5.6/ConsoleCrypt-1.5.6%2B126021-macos-universal.dmg) | 410 888 534 |
| Windows x64 | 1.5.6+126022 | [EXE](https://github.com/evsikovas/consolecrypt-client/releases/download/v1.5.6/ConsoleCrypt-1.5.6%2B126022-windows-x64-setup.exe) | 283 013 411 |
| Windows x64 | 1.5.6+126022 | [Portable ZIP](https://github.com/evsikovas/consolecrypt-client/releases/download/v1.5.6/ConsoleCrypt-1.5.6%2B126022-windows-x64.zip) | 319 574 106 |
| Linux x64 | 1.5.6+126023 | [DEB](https://github.com/evsikovas/consolecrypt-client/releases/download/v1.5.6/ConsoleCrypt-1.5.6%2B126023-linux-x64.deb) | 292 679 402 |
| Linux x64 | 1.5.6+126023 | [RPM](https://github.com/evsikovas/consolecrypt-client/releases/download/v1.5.6/ConsoleCrypt-1.5.6%2B126023-linux-x64.rpm) | 324 405 884 |
| Linux ARM64 · экспериментально, glibc 2.39+ | 1.5.6+126026 | [DEB](https://github.com/evsikovas/consolecrypt-client/releases/download/v1.5.6/ConsoleCrypt-1.5.6%2B126026-linux-arm64.deb) | 291 464 168 |
| Linux ARM64 · экспериментально, glibc 2.39+ | 1.5.6+126026 | [RPM](https://github.com/evsikovas/consolecrypt-client/releases/download/v1.5.6/ConsoleCrypt-1.5.6%2B126026-linux-arm64.rpm) | 326 786 399 |
| Android ARM64 | 1.5.6+126024 | [APK](https://github.com/evsikovas/consolecrypt-client/releases/download/v1.5.6/ConsoleCrypt-1.5.6%2B126024-android-arm64.apk) | 181 456 383 |
| iOS Simulator на Mac (не iPhone) | 1.5.6+126025 | [Simulator ZIP](https://github.com/evsikovas/consolecrypt-client/releases/download/v1.5.6/ConsoleCrypt-1.5.6%2B126025-ios-simulator-universal.zip) | 281 497 547 |
| Android ARM64 · RuStore | 1.5.6+126024 | [APK](https://github.com/evsikovas/consolecrypt-client/releases/download/v1.5.6/ConsoleCrypt-1.5.6%2B126024-rustore-arm64.apk) | 181 324 751 |
| Android ARM64 · RuStore | 1.5.6+126024 | [AAB](https://github.com/evsikovas/consolecrypt-client/releases/download/v1.5.6/ConsoleCrypt-1.5.6%2B126024-rustore-arm64.aab) | 160 821 212 |

Приложение для Android в магазине · [ConsoleCrypt в RuStore](https://www.rustore.ru/catalog/app/io.consolecrypt.consolecrypt).

Архив iOS предназначен для Simulator, а не для установки на физический iPhone; [порядок запуска](docs/public/BUILD_IOS.md).

## Структура

- `guide/ru.md`, `guide/en.md`, `guide/es.md`, `guide/zh.md` — руководство, которое читается прямо на GitHub.
- `assets/guide-content.js` — структурированный текст четырёх локалей.
- `assets/guide/` — скриншоты и manifest с их происхождением/контрольными суммами.
- `docs/public/` — справочник на четырёх языках и заметки выпусков. Русские страницы находятся в корне, переводы в `en/`, `es/`, `zh/`. Для сравнения с исходными документами клиента и сервера используйте
  `python3 scripts/sync-public-docs.py --client ../consolecrypt-client --server ../consolecrypt-server --check`.
  Сверяйте изменения с каждой локализацией. Без `--check` скрипт перезапишет одноимённые русские страницы исходными материалами без локальных снимков и ссылок. Для импорта укажите отдельный существующий каталог через `--out`. Черновики будущих выпусков в импорт не входят.
- `docs/brand/` — знак проекта.

Команды в инструкциях сборки выполняются в соответствующем репозитории клиента
или сервера, а не в этом репозитории документации. Исторические заметки выпусков
сохраняют ссылки и номера проверенных сборок; это не ссылки текущей загрузки.

## Ограничения текущей версии

На iOS распространяется предварительная сборка для Simulator, не установщик
для физического iPhone. Возможности, доступные на компьютере, могут отличаться
от мобильных. В RDP смена общей папки/прав иногда обрывает сеанс — сохраните
работу и при необходимости подключитесь снова. Подробнее в руководстве.

## Обновление документации

Обновляйте все четыре локали и сохраняйте реальные названия элементов интерфейса.
Для скриншотов используйте только демонстрационные данные, без личных
подключений, паролей, токенов и ключей. Внутренние ТЗ и планы здесь не хранятся.
Workflow `Documentation` проверяет руководство в GitHub Actions. Публикация сайта
выполняется отдельно из приватного репозитория сайта; push в docs не меняет
production. См. [MIGRATION.md](MIGRATION.md).

## Лицензия

Текущая собственная документация — [AGPL-3.0-only](LICENSE), Alexander Evsikov.
Сторонние материалы и исторические выпуски сохраняют свои условия.

## Генерация Markdown

Нужен Node.js 22+. Из корня этой репы, без установки npm-зависимостей:

```sh
node scripts/render-guide.mjs . .
node scripts/render-guide.mjs . . --check
```

Генератор проверяет четыре локали, структуру глав, наличие изображений,
размеры PNG и SHA-256 по манифесту. Режим `--check` не изменяет файлы.
