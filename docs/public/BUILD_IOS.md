# Сборка ConsoleCrypt для iOS

Архив предназначен для iOS Simulator на Mac. На физическом iPhone требуется отдельная подписанная сборка.

## Требования

- macOS с полной установкой Xcode, выбранной через `xcode-select`, и iOS SDK;
- установленный в Xcode Simulator runtime;
- Flutter, CocoaPods, Rust/rustup и Python 3;
- инструменты сборки из [общего руководства](BUILDING.md).

Не запускайте Flutter-тесты или другую нативную сборку одновременно в том же
checkout. Они используют общие сгенерированные файлы. Private signing keys,
provisioning profiles и настройки личной команды не добавляются в Git.

## Simulator без Apple Account

Из корня репозитория:

```sh
client/scripts/build-ios.sh --simulator
```

Скрипт устанавливает Rust targets для ARM64 и Intel Simulator, резервирует
новый номер сборки, компилирует реальное ядро и проверяет версии в `Info.plist`.
Результаты находятся в `dist/ios/`: ZIP с `Runner.app`, SHA-256 и файл версии.
Неудачная попытка тоже расходует номер; не уменьшайте счётчик вручную.

Запустите нужный Simulator в Xcode. Для приложения, собранного этим скриптом:

```sh
xcrun simctl install booted client/flutter/build/ios/iphonesimulator/Runner.app
xcrun simctl launch booted io.consolecrypt.consolecrypt
```

При нескольких Simulator вместо `booted` укажите UDID нужного устройства.
Для ZIP сначала проверьте SHA-256, затем распакуйте `Runner.app` и установите
его той же командой. Этот ZIP не является IPA для установки на iPhone.

### [iOS Simulator ZIP](https://consolecrypt.dev/download?lang=ru)

Скачайте ZIP, сравните SHA-256 с контрольной суммой на GitHub, распакуйте архив и запустите симулятор. В каталоге с Runner.app выполните команды ниже.

~~~sh
xcrun simctl install booted Runner.app
xcrun simctl launch booted io.consolecrypt.consolecrypt
~~~

## GitHub Actions и iOS Simulator

В workflow `Client tag release` job `ios` запускается после проверки исходников
на выделенном `cc-macos-arm64`, независимо от job macOS. Настройка
`MACOS_BUILD_RUNNER` изменяет только job macOS. Job iOS запускает
`ci-ios.sh --build-only`, устанавливает и открывает preview в отдельном Simulator.
Actions artifact содержит **полный Simulator ZIP**, его SHA-256 и файл версии;
срок хранения — 30 дней. После успешной проверки всех платформ job `publish`
сверяет квитанции версий и автоматически публикует семь пакетов и общие
контрольные суммы в GitHub Release. Push ветки сам по себе выпуск не запускает.
[Раннеры и номера сборок](GITHUB_ACTIONS.md).

In GitHub Actions, `Client tag release` runs `ios` after the hosted source gate,
independently of the macOS job, on the dedicated Mac runner. It uploads
the complete Simulator ZIP, checksum and version receipt. After all platforms
pass, the publisher checks the receipts and publishes the release automatically.
The artifact and released ZIP are for Simulator, not installable iPhone IPAs.

## Настоящий iPhone

```sh
client/scripts/build-ios.sh --device
```

Результат — неподписанный ARM64 development bundle. Он проверяет компиляцию,
но не устанавливается на телефон как обычное приложение. Для установки
откройте `client/flutter/ios/Runner.xcworkspace` в Xcode, выберите свой телефон,
настройте Signing & Capabilities со своей Apple Account/Personal Team,
включите Developer Mode на телефоне и запустите Runner из Xcode. При необходимости
выберите уникальный bundle identifier для своей команды.

Правила подписи и доступности распространения определяет Apple:
[настройка iOS в Flutter](https://docs.flutter.dev/platform-integration/ios/setup),
[Apple Developer account](https://developer.apple.com/help/account/basics/about-your-developer-account).
Для TestFlight/App Store нужна соответствующая программа Apple; Simulator
не подтверждает готовность к публикации в магазине.
