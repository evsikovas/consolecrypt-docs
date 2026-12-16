# Platform support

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

[ConsoleCrypt’s own SSH session agent](SSH_AGENT.md) · [Automation and runners](AUTOMATION.md) · [ConsoleCrypt CLI utility](CLI.md)

Packages and requirements → [ConsoleCrypt](https://consolecrypt.dev/download?lang=en)

[Linux installation: DEB, RPM and keyring](../../../guide/en.md#linux-install) · [Client updates](../../../guide/en.md#updates)

![A wide Android window with sidebar navigation and an active SSH terminal.](../../../assets/guide/android-wide-terminal-en.png)

## Password files and access

Edit a local KDBX file directly on desktop. On mobile, import it and export a copy after editing. To use one database on multiple devices, configure WebDAV. Vault sync carries connection settings. The file stays on WebDAV.

[KDBX · WebDAV · Vault · OpenBao](KEEPASS.md)
