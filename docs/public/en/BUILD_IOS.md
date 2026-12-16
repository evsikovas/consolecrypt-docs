# Build ConsoleCrypt for iOS

The ZIP runs in iOS Simulator on a Mac. A physical iPhone requires a separately signed build.

## Requirements

- macOS with a complete Xcode installation selected through `xcode-select` and iOS SDK;
- installed in Xcode Simulator runtime;
- Flutter, CocoaPods, Rust/rustup and Python 3
- assembly tools from [общего руководства](BUILDING.md).

Do not run Flutter tests or another native build at the same time in the same
checkout. They use shared generated files. Private signing keys,
provisioning profiles and personal team settings are not added to Git.

## Simulator without Apple Account

From the root repository:

```sh
client/scripts/build-ios.sh --simulator
```

The script installs Rust targets for ARM64 and Intel Simulator, reserves
A new build number compiles the real kernel and checks the versions in `Info.plist`.
The results are in `dist/ios/`: ZIP with `Runner.app`, SHA-256 and file version.
A failed attempt also consumes the number; do not reduce the meter manually.

Run the desired Simulator in Xcode. For the application collected by this script:

```sh
xcrun simctl install booted client/flutter/build/ios/iphonesimulator/Runner.app
xcrun simctl launch booted io.consolecrypt.consolecrypt
```

For multiple Simulators, instead of `booted` specify the UDID of the desired device.
For ZIP, first check for SHA-256, then unpack `Runner.app` and install
by his same team. This ZIP is not an IPA to install on an iPhone.

### [iOS Simulator ZIP](https://consolecrypt.dev/download?lang=en)

Download the ZIP, compare its SHA-256 with the GitHub checksum, extract it and start Simulator. Run the commands below in the directory containing Runner.app.

~~~sh
xcrun simctl install booted Runner.app
xcrun simctl launch booted io.consolecrypt.consolecrypt
~~~

## GitHub Actions and iOS Simulator

In workflow `Client tag release`, workflow `ios` starts after source check
on the allocated `cc-macos-arm64`, regardless of the job macOS. Setting up
`MACOS_BUILD_RUNNER` changes only the job macOS. Job iOS launches
`ci-ios.sh --build-only`, installs and opens the preview in a separate Simulator.
Actions artifact contains **complete Simulator ZIP**, its SHA-256 and the version file.
The shelf life is 30 days. After successful validation of all job platforms `publish`
Version receipts are verified and seven packages are automatically published.
Checksums in GitHub Release. Push threads by themselves release does not run.
[Раннеры и номера сборок](GITHUB_ACTIONS.md).

In GitHub Actions, `Client tag release` runs `ios` after the hosted source gate,
independently of the macOS job, on the dedicated Mac runner. It uploads.
the complete Simulator ZIP, checksum and version receipt. After all, platforms
pass, the publisher checks the receipts and publishes the release automatically.
The artifact and released ZIP are for Simulator, not installable iPhone IPAs.

## A real iPhone.

```sh
client/scripts/build-ios.sh --device
```

The result is an unsigned ARM64 development bundle. He checks the compilation.
It is not installed on the phone as a regular app. For installation
Open `client/flutter/ios/Runner.xcworkspace` in Xcode, select your phone.
Set up Signing & Capabilities with your Apple Account/Personal Team
Turn on Developer Mode on your phone and run Runner from Xcode. If necessary,
Choose a unique bundle identifier for your team.

Signature and Distribution Availability Rules are defined by Apple:
[настройка iOS в Flutter](https://docs.flutter.dev/platform-integration/ios/setup),
[Apple Developer account](https://developer.apple.com/help/account/basics/about-your-developer-account).
TestFlight/App Store requires an Apple program; Simulator
does not confirm the readiness to publish in the store.
