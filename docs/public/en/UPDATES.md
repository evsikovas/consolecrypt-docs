# Updates ConsoleCrypt

## Update the skill and agent

The bundled cc-cli skill follows the app build number. Update an installed copy in CLI settings. Check the host separately. Adding a running runner saves the connection without replacing the agent.

[Install and update the cc-cli skill](../../../guide/en.md#cli-skill) · [Automation and runners](AUTOMATION.md)

![The list identifies older installed skills. Selecting a client grants no server access.](../../../assets/guide/cli-skill-en.png)

## Client updates

On Windows, macOS, Android and Linux (a DEB or RPM copy), “Settings → Updates” offers startup checks and a manual check. A check does not install an update by itself.

1. The direct Android APK has a new signing key. Before uninstalling the old direct APK, save an encrypted backup outside the app and verify you can restore it. Reinstall ConsoleCrypt and restore your data. If you installed via RuStore, update through the store. Choose Open RuStore in Settings.

2. Turn off automatic checks if you prefer manual checks. Choose “Check for updates” and review the new version and notes.

3. Save a backup and finish important sessions before installation. When downloaded through the app, the package is checked against signed metadata and a checksum; installation requires your action.

4. On Windows, “Download and install” downloads and verifies the installer; then ConsoleCrypt closes, the installer updates the app and starts it again. SSH sessions close; profiles and vaults are kept. A copy unpacked from the ZIP archive cannot update itself: download the installer or a new archive from Downloads. The ordinary Android APK uses the system APK installer; the RuStore variant uses the store.

5. If the Windows update fails, back up your vault, download the installer from the Downloads page and run it over your existing installation.

6. On Linux, Download and install checks the package against the separate signed Linux feed and SHA-256; the system then asks for the administrator password, and apt, dnf or zypper installs it. Choose Restart to open the new version; profiles, vaults and the keyring are kept. Closing the password dialog cancels. Without pkexec, or on an error, install the DEB or RPM from Downloads manually (see the Linux installation chapter).

7. On macOS, choose a new DMG filename or folder in the system “Save and open” dialog after downloading. Once the DMG opens, quit the app, drag the new copy to Applications and confirm replacement.

8. Cancelling the dialog keeps the verified download ready for retry. Choose a new filename when saving: an existing file is never overwritten.

![Update checking with a separate startup-check preference.](../../../assets/guide/updates-en.png)

[Client updates](../../../guide/en.md#updates)

If macOS cannot open the updated app, download the DMG in a browser and replace the app in Applications.

[ConsoleCrypt](https://consolecrypt.dev/download?lang=en) · [Linux](BUILD_LINUX.md) · [iOS Simulator](BUILD_IOS.md) · [RuStore](ANDROID_RUSTORE.md)
