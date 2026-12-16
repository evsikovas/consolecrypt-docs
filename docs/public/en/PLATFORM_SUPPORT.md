# Platform support

## 1.5.6

This table describes client capabilities. SSH sessions require a supported Linux host. On phones, open the agent in the active terminal’s tools. Use a remote runner for Ansible on mobile. Install the automation service from a desktop client.

| Feature | Windows x64 | macOS Intel / Apple Silicon | Linux x64 / ARM64 | Android / RuStore | iOS Simulator |
| --- | --- | --- | --- | --- | --- |
| ConsoleCrypt SSH sessions on a Linux host | Yes | Yes | Yes | Yes | Yes |
| Project library and job history | Yes | Yes | Yes | Yes | Yes |
| Check a remote runner over SSH | Yes | Yes | Yes | Yes | Yes |
| Install a service runner from bundled packages | Yes | Yes | Yes | No | No |
| Local runner | WSL2 | Python | Python | No | No |
| CLI, access profiles and $cc-cli completion | Yes | Yes | Yes | No | No |
| Agent task panel | Yes | Yes | Yes | No | No |

Android and RuStore share the Android UI. The iOS archive targets the simulator on a Mac and cannot be installed on an iPhone. The table describes feature availability and does not certify physical-device tests.

[ConsoleCrypt’s own SSH session agent](SSH_AGENT.md) · [Automation and runners · 1.5.6](AUTOMATION.md) · [ConsoleCrypt CLI utility](CLI.md)

## Previous version compatibility archive

Translated reference · [Russian source](../PLATFORM_SUPPORT.md)

The core data and operating functions use a common Flutter/Rust core.
System capabilities depend on the OS, and a successful build does not replace verification.
A real fingerprint scanner or USB key. Below is the actual set of release.

| Opportunity | Windows | macOS | Linux | Android | iOS Simulator |
| --- | --- | --- | --- | --- | --- |
| SSH, SFTP, RDP, database connections | Yes. | Yes. | Yes. | Yes. | Provisional port |
| Kubernetes and Docker via SSH | Yes. | Yes. | Yes. | Yes. | Provisional port |
| Local terminals and Docker on this computer | Yes. | Yes. | Yes. | No. | No. |
| KDBX 3/4, password/key file, folders, records, generator | Yes. | Yes. | Yes. | Yes. | Yes. |
| WebDAV and auto-save KDBX | Yes. | Yes. | Yes. | Yes. | Yes. |
| Finding passwords in the palette and clearing the buffer | Yes. | Yes. | Yes. | Yes, screen button/keyboard | Yes. |
| Menu records and transfer between folders | PCM, drag and drop | PCM, drag and drop | PCM, drag and drop | Menu button/long press | Menu button/long press |
| Local KDBX | File editing | File editing | File editing | Imports to the application + exports | Imports to the application + exports |
| Biometrics/PIN for KDBX | Windows Hello | Secure Enclave System Protection | Not yet implemented | Android Keystore + system request | Depends on the capabilities of Simulator; password is always available |
| FIDO2/PRF for KDBX and storage | Yes. | Yes. | Not yet. | Not yet. | No. |
| AI through customized API/Ollama | Yes. | Yes. | Yes. | Yes. | Yes. |
| Installation of built-in local AI | Yes. | Yes. | Yes, CPU x64. | Not yet. | No. |
| Save passes Docker / Kubernetes | Yes. | Yes. | Yes. | Yes. | Yes. |
| Encrypted synchronization, commands, notes, shared access | Yes. | Yes. | Yes. | Yes. | Provisional port |

## Release files

- Windows x64: EXE installer and portable ZIP.
- macOS Apple Silicon/Intel: Universal DMG.
- Linux x64: DEB and RPM; desktop environment with Secret Service.
- [Linux ARM64 · DEB / RPM · glibc 2.39+](https://consolecrypt.dev/download?lang=en#linux-arm64)
- Android ARM64: signed by APK, Android 11+.
- iOS: Universal ZIP applications for Simulator on Mac, iOS 15+.
  It’s not an IPA, TestFlight, or a physical iPhone app.

For each package, the build version/number and SHA-256 are published. iOS Simulator
included in the mandatory CI of issue 1.0.0: the absence of its archive blocks the publication.

## Storage and synchronization of passwords

The selected local file is edited on computers. Phone systems.
The picker can return a temporary copy, so ConsoleCrypt imports it.
encrypted KDBX in its permanent private storage. Auto-saving changes
This copy; "Save local copy" uploads it through the system dialog.
The original document of the phone is not spontaneously overwritten.

WebDAV works the same on all platforms: HTTPS URL with a final `.kdbx`.
Protection against conflict versions, automatic saving, cancellation of opening and timeouts.
Parameters WebDAV are synchronized internally E2EE, the password is a separate secret.
Local paths, biometric envelopes and stored Docker / Kubernetes -passages
They're not synchronized.
