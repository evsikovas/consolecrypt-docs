# ConsoleCrypt guide

[Русский](ru.md) · [Español](es.md) · [简体中文](zh.md) · [README](../README.md) · [Website](https://consolecrypt.dev/guide?lang=en)

Step-by-step instructions with screenshots using demo data.

## Common tasks

- [First launch and profiles](#first-start)
- [Hosts: add, find and connect](#hosts)
- [Monitor host load in an SSH session](#terminal-ssh-monitoring)
- [Connect to Vault or OpenBao](#password-manager-vault-openbao)

## Contents

**Getting started**

- [First launch and profiles](#first-start)
- [Linux installation: DEB, RPM and keyring](#linux-install)
- [Which password do I need?](#passwords)
- [Vault, recovery and biometrics](#vault)
- [Sync and trusted devices](#devices)
- [Protection against sign-ins from new devices](#device-protection)
- [Corporate sign-in: SSO and Active Directory](#enterprise-sign-in)

**Your workspace**

- [Hosts: add, find and connect](#hosts)
- [RDP: Windows remote desktop](#rdp)
- [RDP on a phone: touchpad and keyboard](#rdp-mobile)
- [Quick search and connect](#quick-connect)
- [Groups and jump hosts](#groups)
- [Passwords: KDBX, Vault and OpenBao](#password-manager)
- [Password generator](#password-generator)
- [KDBX over WebDAV and sync](#password-webdav)
- [Passwords in the command palette](#password-palette)
- [Passwords, keys and credentials](#credentials)
- [Known hosts and SSH-key verification](#host-keys)
- [Terminal, tabs and selection](#terminal)
- [TCPdump: inspect traffic between two hosts](#tcpdump)
- [Local terminals: zsh, PowerShell and WSL](#local-terminals)
- [Keyboard shortcuts](#shortcuts)
- [SFTP: transfers and file preview](#sftp)
- [Message queues](#queues)
- [Storage and network shares](#storage)
- [Editor with a terminal](#editor)
- [SFTP: default editor](#sftp-editor)
- [SSH tunnels](#tunnels)
- [Snippets, variables and starter sets](#snippets)
- [AI chat and the context you send](#ai)
- [Local AI: models, your own GGUF and upgrades](#local-ai)
- [Notes, tasks and reminders](#notes)
- [Ansible automation](#automation)
- [Terminal Only](#terminal-only)
- [Kubernetes: connections and access](#kubernetes-connections)
- [Kubernetes: resources and changes](#kubernetes-resources)
- [Kubernetes: logs, shell and tunnels](#kubernetes-logs-shell)
- [Kubernetes: GitOps and problems](#kubernetes-gitops)
- [Kubernetes: Helm](#kubernetes-helm)
- [Kubernetes: context terminal and AI](#kubernetes-terminal-ai)
- [Databases: connections and routes](#databases-connections)
- [Databases: SQLite, Cassandra and ScyllaDB](#databases-sqlite-cassandra)
- [Databases: structure, queries and results](#databases-queries)
- [Databases: production, changes, history and export](#databases-changes)
- [Databases: writing to production](#databases-production)
- [Databases: table designer and CSV import](#databases-designer)
- [Databases: AI assistant](#databases-ai)
- [Docker: hosts and containers](#docker-containers)
- [Docker: details, logs, volumes and forwards](#docker-details)
- [Docker: compose projects](#docker-compose)

**Working together**

- [Teams](#teams)
- [Sharing: getting started](#sharing-start)
- [Shared hosts, groups and secrets](#sharing-items)
- [Shared database connections](#databases-sharing)
- [Shared notes on shared objects](#shared-notes)
- [A colleague’s new personal devices](#sharing-devices)
- [Revocation, queues and trust recovery](#sharing-revoke)

**Settings and maintenance**

- [Settings: what is where](#settings-overview)
- [Command line: consolecrypt-cli](#cli)
- [Colors, text size and glass effects](#appearance)
- [Right panel: bubbles or one workspace](#right-panel)
- [Screenshots, screen protection and clipboard](#screenshots)
- [Backups and restore](#backups)
- [Version, author and licenses](#about)
- [Client updates](#updates)
- [Account: password, disconnecting and the website account](#server-account)
- [Your own server: Kubernetes](#server-setup)
- [Your own server: Docker Compose](#server-docker)
- [Your own server: installation and parameters by method](#server-settings)
- [Your own server: corporate sign-in and shared notes](#server-enterprise)
- [Your own server: corporate sign-in recipes](#server-idp)
- [Your own server: features, flags and limits](#server-config)
- [Your own server: configuration reference](#server-reference)
- [Your own server: backups, upgrades and commands](#server-maintenance)

<a name="first-start"></a>

## 1. First launch and profiles

Start locally or connect encrypted sync. A profile contains its own vault and, when connected, an account on the chosen server.

1. Install the client from Downloads. On macOS, drag ConsoleCrypt to Applications; on Windows, run the installer; on Linux, install the DEB or RPM as described in the Linux installation chapter; on Android, confirm the APK installation in the system dialog.

2. On macOS and Windows, the app starts in a large window fitted to the available screen space. Resize it for your workflow so the terminal and side tools can stay alongside each other.

3. To work without a server, choose “Use locally”, name the profile and create a vault.

4. For multiple devices, choose “Connect to a server”, check its HTTPS address and sign in or create an account. Verify your email when required by the server.

5. Switch profiles at the top of the sidebar. Settings lets you add profiles or enable sync; data from different profiles stays separate.

6. When connecting a server, Check first shows the server version, protocol and whether registration is open. Enter a name for this device — it appears in your device list. “Forgot account password?” resets the account password by email, not the vault passphrase.

7. “Settings → Profiles” renames and deletes profiles. Deleting removes the profile from this device only and needs the “I understand that this cannot be undone” tick; a synced profile’s encrypted vault on the server is not touched, while a local vault can come back only from a backup. The “Open the last profile at startup” checkbox in Appearance opens the last profile right away (the system may ask for keychain access).

**In this chapter** [Install the apps on macOS](#first-start-macos-install)

<a id="first-start-macos-install"></a>

### Install the apps on macOS

On macOS, open the DMG. In Finder, drag ConsoleCrypt, ConsoleCrypt Terminal, or both onto Applications on the same row. Launch the app you need from Applications. ConsoleCrypt Terminal opens the standalone terminal interface.

> **Keep in mind**
>
> The account portal serves public sync.consolecrypt.dev and retains consolecrypt.evsikov.net accounts. Use your existing email and password. The old domain is currently unavailable, and existing profile addresses do not change automatically. Save a backup before reconfiguring the server. Accounts from other servers do not appear here automatically.

![First launch: local use, server connection and restoring a backup.](../assets/guide/welcome-en.png)

First launch: local use, server connection and restoring a backup.

![Connecting to your own server: Check shows its version and protocol, then sign in or register with an email and account password.](../assets/guide/login-standard-en.png)

Connecting to your own server: Check shows its version and protocol, then sign in or register with an email and account password.

![The profile switcher at the top of the sidebar: the active profile, “Add profile…” and “Manage profiles”.](../assets/guide/profiles-menu-en.png)

The profile switcher at the top of the sidebar: the active profile, “Add profile…” and “Manage profiles”.

<a name="linux-install"></a>

## 2. Linux installation: DEB, RPM and keyring

Choose Linux x64 or Linux ARM64 to match your system architecture. Linux x64 targets Ubuntu 22.04, Debian 12 and Fedora 43 graphical desktops.

1. On Downloads, choose DEB for Ubuntu/Debian or RPM for Fedora. Check the supported system versions and architecture in the release notes, then compare the file’s SHA-256 with the published checksum.

2. Open a terminal in the folder containing the downloaded package. Replace consolecrypt.deb or consolecrypt.rpm below with your exact filename; run only the command for your package format.

3. After installation, open ConsoleCrypt from your application menu in your normal desktop session. Do not run the client with sudo: its keys and settings belong to your user.

4. Device keys require a running, unlocked system keyring with Secret Service, such as GNOME Keyring. Create and unlock the default keyring using your desktop tools before starting the client. The keyring password is separate from your ConsoleCrypt account password and vault passphrase.

5. Save an encrypted backup and finish important SSH sessions. For DEB and RPM installations open Settings → Updates, choose Download and install, enter the administrator password and restart the app. If the button is missing, download the package for your architecture and install it over the existing copy. Keep the vault and keyring.

### Ubuntu / Debian — DEB package

The filename is an example. apt installs the local package and available dependencies from your configured repositories.

```text
sudo apt install ./consolecrypt.deb
```

### Fedora — RPM package

The filename is an example. dnf installs the local package and checks dependencies. Keep these checks enabled.

```text
sudo dnf install ./consolecrypt.rpm
```

**In this chapter** [Linux ARM64 on Raspberry Pi](#linux-install-linux-arm64-install)

<a id="linux-install-linux-arm64-install"></a>

### Linux ARM64 on Raspberry Pi

For 64-bit ARM (aarch64), choose the Linux ARM64 card on Downloads. Use the DEB on Ubuntu 24.04 or Debian 13, or the RPM on a compatible RPM-based system. You need glibc 2.39 or later, a graphical desktop and an unlocked Secret Service keyring. On Raspberry Pi, check the architecture with `uname -m` and the glibc version with `getconf GNU_LIBC_VERSION`. Install ARM64 updates from the downloaded package.

> **Keep in mind**
>
> If Secret Service is unavailable or the keyring is locked, resolve its state in your desktop settings and retry. The client does not fall back to storing keys in a plain file. Do not delete your keyring to clear an error: doing so can remove this device’s access.

<a name="passwords"></a>

## 3. Which password do I need?

ConsoleCrypt has separate access layers. Resetting your account password by email does not unlock the encrypted vault.

| What | Purpose |
| --- | --- |
| Account password | Signing in to the server and website account; it can be reset by email. |
| Vault passphrase | Decrypting data on your device and confirming dangerous actions (where enabled, also with Touch ID, Windows Hello or a fingerprint). The server does not know it. |
| Recovery Kit | Recovering vault access after losing the passphrase. |
| macOS Keychain password | System permission to access a device key; usually your Mac user account password. |
| SSH password or key | Signing in to a remote host, separate from the sync server. |

1. If macOS asks for access to the login Keychain after a new build, check the application name and use that Keychain’s password. A changed app signature may require renewed permission.

2. After a Mac account password change, the Keychain may still use its previous password. Check it in Keychain Access without deleting ConsoleCrypt keys.

> **Keep in mind**
>
> Do not reset the Keychain just to remove a prompt: doing so may delete device keys. Preserve your Recovery Kit and an encrypted backup first.

![The unlock screen: passphrase, system unlock, “Unlock with security key”, “Forgot passphrase?” and profile actions.](../assets/guide/unlock-en.png)

The unlock screen: passphrase, system unlock, “Unlock with security key”, “Forgot passphrase?” and profile actions.

<a name="vault"></a>

## 4. Vault, recovery and biometrics

Your vault unlocks on your device. Configure locking and unlocking after creating it.

1. In the Recovery Kit window, “Print / Save as PDF” opens the system print dialog: print the sheet or save a PDF. A saved PDF is as secret as the printed sheet; keep it out of cloud-synced folders.

2. Save the Recovery Kit offline and complete the word check. Its words and QR code grant vault access: do not send them by email, chat or AI.

3. On phones, Recovery Kit words remain whole. The column count follows the screen width and text size, with the QR code below the words. Scroll to save the complete kit.

4. A locked vault opens with its passphrase or, when enabled, Touch ID, Windows Hello or a fingerprint. The same screen offers “Forgot passphrase?”, Sign out, “Delete this profile…” and “Add profile”.

5. “Forgot passphrase?” opens recovery: enter the kit’s 24 words or its QR-code text, or read the QR: “Scan the QR” with the camera on phones, “QR from a picture” from a photo or screenshot everywhere (decoded on the device, sent nowhere), or, on a trusted device with device unlock enabled, choose “This trusted device”. Then set a new passphrase.

6. In “Settings → Vault”, select the auto-lock interval. “Lock now” locks the vault; “Change passphrase…” changes the vault passphrase.

7. A new vault passphrase needs at least 12 characters. Existing vaults still open with their current passphrase; at the next passphrase unlock the key is re-wrapped with stronger Argon2id parameters (at least 64 MiB).

8. Dangerous actions are confirmed with the vault passphrase instead of typing a connection, context or resource name: changing database queries and cell edits, Unlock production, YAML apply, deletion, restart and scaling in Kubernetes. A wrong passphrase runs nothing, the field is cleared after every attempt and Enter confirms.

9. With device unlock on, these actions can be confirmed with Touch ID, Windows Hello or a fingerprint: “Confirm actions with biometrics” in “Settings → Vault” turns on together with it. The confirmation offers a button such as “Confirm with Touch ID” first and “Enter the vault passphrase” as the fallback; if the check is cancelled or fails, the passphrase field appears. A confirmation is single-use and covers only that action and object.

10. The vault passphrase is still always required to change the passphrase, create a new Recovery Kit, turn off device unlock, work with backups, approve devices and change account or organisation security. On Linux, where the key sits in the desktop keyring, biometric confirmation is not offered.

11. Unlocking with this device is off by default. To turn it on, unlock the vault with its passphrase and in “Settings → Vault” enable “Unlock with Touch ID”, “… Windows Hello” or “… fingerprint”. The system asks for confirmation once; set up biometrics in system settings first.

12. What it protects: on Mac and iPhone the unlock key is held by the Secure Enclave, on Windows by Windows Hello, on Android by the Keystore. The system releases it only after your fingerprint, face or device password, so another program cannot get the key without your confirmation. Adding a fingerprint or resetting Windows Hello switches device unlock off: unlock with the vault passphrase and turn it on again.

13. Linux has no such protection: the key sits in the desktop keyring, so unlocking without a passphrase is available to any program running under your user account. It is off by default there and can be turned on only after a warning.

14. Physical security key (preview, Windows and macOS): the vault can be opened with a USB FIDO2 key such as a YubiKey and its PIN. Unlock with the passphrase and turn on “Settings → Vault → Physical security key”: enter the PIN and touch the key twice. The lock screen then offers “Unlock with security key”; after the PIN the key blinks and waits for a touch. On Windows, Windows asks for the PIN and the touch. The key seals the vault key in a local envelope on this device only; the passphrase and the Recovery Kit keep working.

15. Without device unlock, the local vault database opens only with the passphrase or the Recovery Kit. After the update, device unlock stays off until you unlock with the passphrase; the app then offers to turn it on again.

16. The device remembers the fingerprint of its vault key and checks every key it receives against it — on passphrase, Recovery Key or biometric unlock, device approval and enabling sync. If the server sends a different key, the “Different vault key” screen appears: data on the device stays unchanged, sync stops and there is no way to accept the “new” key. Do not enter secrets on that device; choose “Copy diagnostics” and tell the server administrator.

17. If the kit is lost while the vault is still unlocked, create and save a “New Recovery Kit…”. The previous kit will stop working.

> **Keep in mind**
>
> Device unlock is a setting of this device for this vault: it does not sync and does not replace your passphrase and Recovery Kit. The system dialog may offer your device password. Face ID on a physical iPhone still needs separate verification.

![Unlock with Touch ID is on and protected by the system, next to “Confirm actions with biometrics” and “Physical security key”; no secrets are revealed.](../assets/guide/vault-settings-en.png)

Unlock with Touch ID is on and protected by the system, next to “Confirm actions with biometrics” and “Physical security key”; no secrets are revealed.

![Unlocking production is confirmed with Touch ID; “Enter the vault passphrase” remains the fallback.](../assets/guide/step-up-biometric-en.png)

Unlocking production is confirmed with Touch ID; “Enter the vault passphrase” remains the fallback.

![“Different vault key”: sync is stopped, and the only choices are Lock, Copy diagnostics and More; demo values.](../assets/guide/vault-key-mismatch-en.png)

“Different vault key”: sync is stopped, and the only choices are Lock, Copy diagnostics and More; demo values.

![Recovery Kit on a phone: whole words with the QR code below. The illustration contains demonstration data only.](../assets/guide/recovery-kit-mobile-en.png)

Recovery Kit on a phone: whole words with the QR code below. The illustration contains demonstration data only.

![The app asks for the security key PIN (macOS); on Windows, Windows asks for it.](../assets/guide/security-key-pin-en.png)

The app asks for the security key PIN (macOS); on Windows, Windows asks for it.

![After the PIN the key blinks and waits for a touch; the app says so until the key answers.](../assets/guide/security-key-touch-en.png)

After the PIN the key blinks and waits for a touch; the app says so until the key answers.

![Recovering access: the 24-word Recovery Key or this trusted device, then a new passphrase.](../assets/guide/recovery-en.png)

Recovering access: the 24-word Recovery Key or this trusted device, then a new passphrase.

![“Change passphrase…” in the vault settings.](../assets/guide/change-passphrase-en.png)

“Change passphrase…” in the vault settings.

![“New Recovery Kit…”: the old kit stops working.](../assets/guide/recovery-kit-new-en.png)

“New Recovery Kit…”: the old kit stops working.

<a name="devices"></a>

## 5. Sync and trusted devices

Signing in and being allowed to decrypt the vault are separate actions. A new device needs approval.

1. On the second device, select the same server and account. When approval is required, open “Devices” on an already trusted device.

2. Select the pending device, choose “Verify and approve” and compare the entire displayed code on both devices through an independent channel.

3. As soon as the request is opened on a trusted device, the new device shows that device’s name and the same pairing code, computed from both devices’ keys. On the new device, tick “The code matches the one on “…”” and choose “Codes match”; without the tick you cannot confirm. The approval signature covers the vault key, and the new device checks it with the key you confirmed. Once the server has shown this pairing code, it cannot go back to the old unchecked way — the app refuses the approval.

4. With an older server, approval works as before and the vault key is marked “Vault key not confirmed”. Choose “Confirm with passphrase” in Devices or “Settings → Vault” and enter the vault passphrase once. If another device of the account reports a different key, Devices shows “A device received a different vault key” with a Revoke button.

5. Tick “All 6 groups exactly match…” and choose Approve. If any group differs, choose “Codes don’t match”: the request is rejected and no vault key is handed over.

6. In “Synchronization”, check the connection, pending changes and conflicts. Offline changes remain local and are sent when connectivity returns. The Sync indicator in the top bar shows the same at a glance: last sync, server, queue, “Sync now” and “Details”.

7. “Settings → Account &amp; sync → Disconnect (keep data locally)…” turns the profile into a local one: the data stays on the device and the encrypted copy on the server is unchanged. “Also revoke this device on the server” revokes it at the same time.

8. Revoke a lost device in the client or website account. Reconnecting it requires a new approval.

9. The server may limit sync. When it temporarily limits requests, the indicator and Sync show “The server temporarily limited sync; resuming at HH:MM”: changes stay on the device and go out by themselves. When the server refuses changes because of the vault’s object or storage limit, the “Changes not accepted by the server” card explains why — delete items you no longer need and choose Retry.

10. When you sign in from a new device, the server may answer “Device limit (N) reached — revoke devices you no longer use, then sign in again” or “Too many new devices today. Try again after …”. Colleague lookup, sharing and adding your own devices show how many seconds to wait when requests are limited.

11. Deleting the vault from a device that is not trusted yet takes effect after 7 days. Trusted devices show “This vault will be deleted on …” with “Keep the vault”; if you did not ask for it, choose it and change the account password.

12. When the vault was deleted on the server, sync stops and names the reason (“vault not found on server”) instead of retrying forever. Data from the server that fails the authenticity check never replaces the last decrypted copy on the device.

> **Keep in mind**
>
> Revocation ends sessions and future sync, but cannot erase previously read data or change SSH-server passwords. After a compromise, replace the affected passwords and keys on the hosts themselves.

![Demo device list; access approval is a separate step.](../assets/guide/devices-en.png)

Demo device list; access approval is a separate step.

![Approving a new device: the 6 code groups are compared with the new device’s screen; demo codes.](../assets/guide/device-approve-en.png)

Approving a new device: the 6 code groups are compared with the new device’s screen; demo codes.

![The new device: the pairing code with “Office Mac” and the mandatory match tick; demo codes.](../assets/guide/approval-pairing-en.png)

The new device: the pairing code with “Office Mac” and the mandatory match tick; demo codes.

![“Vault key not confirmed” in Devices with “Confirm with passphrase”.](../assets/guide/devices-key-unconfirmed-en.png)

“Vault key not confirmed” in Devices with “Confirm with passphrase”.

![Sync paused by the server until the shown time; changes over the object limit wait for Retry.](../assets/guide/sync-limits-en.png)

Sync paused by the server until the shown time; changes over the object limit wait for Retry.

![Sync status and queue for the demo profile.](../assets/guide/sync-en.png)

Sync status and queue for the demo profile.

![The Sync indicator in the top bar: last sync, server and queue.](../assets/guide/sync-popover-en.png)

The Sync indicator in the top bar: last sync, server and queue.

![“Disconnect (keep data locally)…” with optional revocation of this device.](../assets/guide/disconnect-en.png)

“Disconnect (keep data locally)…” with optional revocation of this device.

<a name="device-protection"></a>

## 6. Protection against sign-ins from new devices

If someone signs in to your account from a new device, you find out right away, and the device is restricted for a while.

1. For every new device, the server sends an email to your account address. The email contains a “This wasn’t me” link.

2. Your trusted devices show a “New device signed in” notice with the device name and system. If it was you, choose “It’s me” to dismiss the notice.

3. In Devices, such a device is marked “Not confirmed” and “New, restricted until …”. For its first 14 days it cannot revoke your trusted devices or end their sessions, and attempts to open the vault from new devices are rate-limited.

4. If it was not you, revoke the device: “Revoke…” in the notice, the device menu in Devices or the “This wasn’t me” link in the email, which opens your website account. Then change your account password: whoever signed in knows it.

5. “Settings → Account &amp; sync → Sign out on all devices…” ends every session of the account, including this one. Devices sign in again with the account password; their local data is kept.

> **Keep in mind**
>
> Signing in does not open the vault by itself: a new device still needs approval with a code check on a trusted device. Signing out everywhere or changing the password from a new device leaves trusted devices untouched during its first days.

![The new sign-in notice and a new device marked “Not confirmed” and “New, restricted until …”; all devices are demo devices.](../assets/guide/devices-en.png)

The new sign-in notice and a new device marked “Not confirmed” and “New, restricted until …”; all devices are demo devices.

<a name="enterprise-sign-in"></a>

## 7. Corporate sign-in: SSO and Active Directory

The client detects corporate sign-in from the server and shows the appropriate form. After signing in, unlock the vault with its vault password.

1. Choose “Connect to a server”, enter the HTTPS address from your administrator and press Check. A corporate server shows a “Corporate sign-in” block naming the authorization server; registration, the account password and “Forgot password” are not offered in this mode.

2. SSO (OIDC): optionally enter your e-mail and press “Sign in with …”. Your organisation’s sign-in page opens in the system browser and returns you to the app afterwards. While signing in, the app shows a waiting state with Cancel.

3. Active Directory: enter your login (e-mail, UPN or DOMAIN\\user) and domain password. The password goes to the server once over TLS, is never stored and is cleared from the field after every attempt.

4. A new user creates a vault after the first sign-in as usual. A known device opens the vault with the vault passphrase; a new device is approved with a code check, the Recovery Key or the vault passphrase.

5. The app remembers the sign-in method and login (never the password) for every server: next time they are prefilled, and the hint “Last time you signed in with …” offers Forget. Settings, Sync and Devices show the corporate server and when this device signed in under “Authorization”.

6. If your organisation disables your account, the app shows “Access disabled by the administrator” and locks the profile. Data on the device stays encrypted; you can delete the profile from the device or sign in again once access is restored.

[Account, sync and corporate sign-in ↗](../docs/public/en/SYNC_ACCOUNT.md)

> **Keep in mind**
>
> Your organisation’s password does not open the vault, and neither the authorization server nor the sync server receives vault keys. Sign-in errors — domain not allowed, group missing, second factor required, identity already linked to another account, sign-in service unavailable — are explained in plain words; contact your administrator about them.

![A server with SSO sign-in: the “Corporate sign-in” block, an optional e-mail and the “Sign in with Acme SSO” button; the server is a demo one.](../assets/guide/enterprise-login-sso-en.png)

A server with SSO sign-in: the “Corporate sign-in” block, an optional e-mail and the “Sign in with Acme SSO” button; the server is a demo one.

![Active Directory sign-in: the domain login and the organisation’s password.](../assets/guide/enterprise-login-ldap-en.png)

Active Directory sign-in: the domain login and the organisation’s password.

![Settings: the Authorization row names the corporate server and shows when this device signed in.](../assets/guide/enterprise-settings-en.png)

Settings: the Authorization row names the corporate server and shows when this device signed in.

![The account was disabled by the organisation: the profile is locked and the data stays encrypted.](../assets/guide/enterprise-disabled-en.png)

The account was disabled by the organisation: the profile is locked and the data stays encrypted.

<a name="hosts"></a>

## 8. Hosts: add, find and connect

A host stores SSH or RDP connection settings. Cards and list rows show its address, user and group.

1. Open “Hosts → New host” and first choose SSH or RDP. Enter a name, address, port, username and credential. SSH supports group defaults and jump hosts; RDP uses a password, an optional Windows domain and port 3389 by default.

2. On desktop, click Import in the new SSH-host form. It reads ~/.ssh/known\_hosts and /etc/ssh/ssh\_known\_hosts on Linux/macOS, or %USERPROFILE%\\\\.ssh\\\\known\_hosts on Windows. Review and select addresses; existing connections are excluded. Supply usernames and credentials separately.

3. Import creates connections without importing key trust. Hashed names, patterns, revoked keys and CA records are skipped. Verify the server key normally when first connecting.

4. “From ~/.ssh/config”, next to Import, reads your OpenSSH configuration (including Include files). Each Host entry becomes a host with its address, port and user; wildcard blocks such as Host \* apply as defaults. ProxyJump hosts are imported with the chosen host, and IdentityFile keys can be added to the vault at once — an encrypted key keeps its passphrase. ProxyCommand is not supported.

5. Search names, addresses, groups and tags. The grid/list toggle changes the view; opening a group card shows its contents.

6. Select a host to open an SSH terminal or RDP desktop. To check the address, port and username first, select the host’s info icon. On desktop, the details appear below the list.

7. The “…” menu offers connection, SFTP, editing, deletion and adding to an existing group. “Share…” appears when the server supports it, “Copy to team…” and “Move to team…” when you have teams (see Teams).

8. The host form is made of cards. Authentication: a password (saved in the vault or entered at connect time), an SSH key (pick, generate or import it right here), an agent (the system SSH agent or a socket path) or “Inherit from group”. “Choose credential…” assigns a saved one. If the key is encrypted and its passphrase is not saved, connecting shows “Passphrase for key “…”” — used for that connection only.

9. Security: the host-key policy — Ask (confirm unknown keys), Strict (only keys from known hosts) or Accept new (save unknown keys automatically); a changed key always blocks the connection. It also holds the SSH implementation (“Built-in (russh)” or “System OpenSSH (compatibility)” for old servers), the keepalive interval and “Agent forwarding” — enable it only for hosts you trust.

10. Organisation holds tags and free-text notes. At the bottom, “Effective settings” show what a connection will actually use — group, user, port, credential and route — and where each value comes from; problems such as a deleted jump host appear there too.

[Monitor host load in an SSH session](#terminal-ssh-monitoring)

![An overview of demo hosts and their connection details.](../assets/guide/hosts-en.png)

An overview of demo hosts and their connection details.

![Hosts in a demo group: cards, search and connection actions.](../assets/guide/inventory-production-en.png)

Hosts in a demo group: cards, search and connection actions.

![The selected host’s action menu: connect, notes, group, SFTP, sharing and edit.](../assets/guide/host-menu-en.png)

The selected host’s action menu: connect, notes, group, SFTP, sharing and edit.

![A new SSH host: connection type, address, user, group and authentication.](../assets/guide/host-editor-en.png)

A new SSH host: connection type, address, user, group and authentication.

![The Security card: host-key policy, SSH implementation, keepalive and agent forwarding.](../assets/guide/host-editor-security-en.png)

The Security card: host-key policy, SSH implementation, keepalive and agent forwarding.

![“Effective settings”: what a connection will use and where it comes from.](../assets/guide/host-effective-en.png)

“Effective settings”: what a connection will use and where it comes from.

![Importing addresses from a demo known\_hosts: select before saving.](../assets/guide/host-import-en.png)

Importing addresses from a demo known\_hosts: select before saving.

![Importing from ~/.ssh/config: Host entries with documentation-range addresses.](../assets/guide/ssh-config-import-en.png)

Importing from ~/.ssh/config: Host entries with documentation-range addresses.

<a name="rdp"></a>

## 9. RDP: Windows remote desktop

ConsoleCrypt now supports RDP connections. It connects directly to a standard Microsoft RDP server; no IronRDP add-on needs to be installed on Windows.

1. In “Hosts”, create an RDP connection. Enter the address, Windows username, password and optional domain. Save the password in the encrypted vault or enter it for each connection. SSH group defaults do not apply to RDP.

2. Before connecting, review the address, account and certificate fingerprint. Compare the fingerprint with the server administrator. Changed host details require a fresh confirmation.

3. Under “Remote desktop”, use the central connection button or the “+” beside the tabs to choose a saved RDP host. Open desktops appear in the tab strip. Switch between them, open new sessions and close sessions you no longer need. Up to four RDP sessions can run at once.

4. Click “Full screen” to use the entire screen. Reveal the top connection bar by moving to the blue indicator at the top edge or pressing Ctrl+Alt+Home. Pin the bar if needed. It lets you switch sessions, manage permissions, minimize the window, restore its previous size or disconnect the current session. Escape is sent to the remote computer.

5. Enable text clipboard access for the selected session. Ctrl+V (⌘V on macOS) in the active desktop now sends and pastes local text into Windows without first clicking “Send”. With sharing disabled, Ctrl+V uses the remote Windows clipboard only.

6. “Send” offers text without pasting, while “Receive” requests text from Windows. Changing the local clipboard alone does not send anything. Text up to 64 KiB is supported; images and files are not transferred through the clipboard.

7. On macOS, Windows and Linux, select one local folder in session permissions. Wait for “Folder connected”, then open ConsoleCrypt under redirected drives in Windows File Explorer. Access is read-only by default; enable writing separately. Other local folders and drives are not shared.

8. If the folder is unavailable, check the Windows server drive-redirection policy. The desktop remains usable independently of folder access. Replacing the folder interrupts operations on previously opened files.

9. File exchange supports files up to 256 MiB and up to 512 MiB of attempted writes per session. Reconnect after reaching the limit. Symbolic links, original timestamps and file locks are not transferred.

10. Turn off folder or clipboard access in the session panel when finished. Locking the vault (also automatically) hides the desktop and closes dialogs but not the session: after unlocking the tab carries on. Signing out closes connections and revokes temporary permissions.

> **Keep in mind**
>
> RDP hosts sync across devices. Choose Share in the host menu and select a verified recipient. The address, port, user and domain are included. Tick notes and password to include them. Folder redirection is unavailable on mobile. Windows policies may restrict drives and clipboard access.

![Creating an RDP host: Windows-specific fields and saving its password in the vault. Demo data.](../assets/guide/rdp-host-editor-en.png)

Creating an RDP host: Windows-specific fields and saving its password in the vault. Demo data.

![Sharing an RDP host: what the colleague sees, the notes and password options and the chosen recipient device.](../assets/guide/sharing-rdp-en.png)

Sharing an RDP host: what the colleague sees, the notes and password options and the chosen recipient device.

![Choosing a saved RDP host from Remote desktop.](../assets/guide/rdp-host-picker-en.png)

Choosing a saved RDP host from Remote desktop.

![Demo session permissions: text clipboard and a selected folder with a separate write permission. The Windows desktop is not shown.](../assets/guide/rdp-permissions-en.png)

Demo session permissions: text clipboard and a selected folder with a separate write permission. The Windows desktop is not shown.

![Full-screen connection bar: session switching, permissions and window controls. Demo data.](../assets/guide/rdp-fullscreen-bar-en.png)

Full-screen connection bar: session switching, permissions and window controls. Demo data.

<a name="rdp-mobile"></a>

## 10. RDP on a phone: touchpad and keyboard

On a phone, the connected desktop automatically opens fullscreen. Touchpad is the default: your finger moves the pointer relative to its current position. One floating button opens the session controls.

| Touchpad gesture | Action |
| --- | --- |
| Move one finger | Move the pointer; lift and reposition your finger as needed. |
| Short tap | Left-click at the current pointer position. |
| Two quick taps | Double left-click. |
| Double-tap and hold the second tap, or hold for about 500 ms | Start dragging; lifting the finger releases the mouse button. |
| Two-finger tap | Right-click. |
| Move two fingers together | Scroll without moving the pointer. |
| Pinch | Zoom 1–4×; the view follows the pointer near an edge. |
| Two-finger double tap | Fit the desktop to the screen. |
| Three-finger tap | Show or hide the keyboard. |

1. Tap the floating button at the edge. A grid of tiles opens with the keyboard, touchpad or direct touch, extra keys, clipboard, sessions, orientation and minimize. Drag the button to a convenient edge; its position is remembered separately for both orientations.

2. In Direct touch mode, a tap acts under your finger. The selected mode for a host is remembered only on this device. An attached mouse works normally.

3. The keyboard overlays the desktop without shrinking it. An extra-key strip appears above it; a separate sheet provides F1–F12, arrows and shortcuts. Tap Ctrl, Alt, Win or Shift once for the next key, twice to lock the modifier, then again to release it.

4. If the keyboard is still composing a word, finish that input first. Extra keys do not send commands during composition. Switching sessions, going into the background and locking release held keys and mouse buttons.

5. Mobile RDP settings provide pointer speed and acceleration, cursor size, clarity, Windows scale, orientation and button hiding. Resolution follows the screen when the RDP server supports resizing; otherwise the session keeps its existing resolution.

6. On Android, Back first hides the keyboard. It then opens the controls; another press within two seconds minimizes without disconnecting. Switch among up to four sessions. Disconnect asks for confirmation.

> **Keep in mind**
>
> Tablets enter fullscreen manually, and automatic mode selects direct touch. With a screen reader enabled, direct touch is used and the button stays visible. Phone folder redirection is unavailable. The iOS release is a Simulator build only; there is no iPhone installer. Screenshots use real widgets with a drawn, synthetic Windows desktop; the empty area is reserved for the system keyboard.

![Desktop and floating button, with permanent panels hidden.](../assets/guide/mobile-rdp-portrait-dark-en.png)

Desktop and floating button, with permanent panels hidden.

![Session controls in portrait orientation.](../assets/guide/mobile-rdp-portrait-controls-dark-en.png)

Session controls in portrait orientation.

![Extra-key strip above the reserved system-keyboard area.](../assets/guide/mobile-rdp-portrait-keyboard-dark-en.png)

Extra-key strip above the reserved system-keyboard area.

![Landscape orientation and session controls.](../assets/guide/mobile-rdp-landscape-controls-dark-en.png)

Landscape orientation and session controls.

![Keys in landscape orientation; the desktop size stays stable.](../assets/guide/mobile-rdp-landscape-keyboard-dark-en.png)

Keys in landscape orientation; the desktop size stays stable.

![The same controls in the light theme.](../assets/guide/mobile-rdp-portrait-controls-light-en.png)

The same controls in the light theme.

<a name="quick-connect"></a>

## 11. Quick search and connect

Find a saved host from anywhere in the app and open an SSH or RDP session. The command palette brings together hosts, snippets and quick actions.

1. In the top bar, the round “+” button opens your saved SSH and RDP hosts. Find a host by name or address and select it to connect. If it is not saved yet, click “New host”. Search fills the available space between the section title and the “+” button; the compact “Sync” status appears on the right.

2. Press ⌘K on macOS or Ctrl+K on Windows/Linux. Type a host name or IP address; search also matches the address and username shown in its connection label.

3. Look in the Hosts group. The connection details appear below each name: check the address, username and port before choosing.

4. Choose a result with ↑ and ↓, then press Enter or click its row. The app opens an SSH terminal or RDP session according to the host type. On the first connection, verify the SSH host key or RDP certificate.

5. Esc closes the palette. If a host is not found, add it in Hosts and search again.

> **Keep in mind**
>
> Saved-host search runs locally. If the entered name or IP address is not found, Enter does not send an AI request. To use AI, explicitly click its row or select it with the arrow keys and confirm. Typing an address does not create a new host.

![Local search for saved hosts in the command palette.](../assets/guide/host-palette-en.png)

Local search for saved hosts in the command palette.

![The global “+”: choosing saved SSH and RDP hosts.](../assets/guide/connection-picker-en.png)

The global “+”: choosing saved SSH and RDP hosts.

<a name="groups"></a>

## 12. Groups and jump hosts

Groups organize your inventory and provide common settings. A jump-host chain reaches an SSH host through intermediate machines.

1. Open “Hosts” in the left menu and click “New group”. Hosts and groups share one inventory; use nested groups for environments and projects.

2. Set a group’s common username, port, credential and jump-host profile. A value set directly on a host overrides inheritance.

3. Create a jump-host profile and choose existing hosts in the required order. Assign the profile to a group or individual host.

4. In the host form’s Jump hosts card choose “Inherit / direct” (the group’s profile, if any), “Jump profile” or “Custom chain”. A custom chain is built from existing hosts with the add-hop button; there is no limit on hops, and the resulting route is shown below the chain.

5. Before moving or deleting a group, check the resulting inherited settings: changing its parent can change the connection.

> **Keep in mind**
>
> The client establishes SSH connections directly, including jump hosts. The sync server never relays SSH traffic. A private group and a shared collection are different objects; shared collections are explained below.

![Demo group inventory and workspace navigation.](../assets/guide/inventory-groups-en.png)

Demo group inventory and workspace navigation.

![A new group: its name, parent and defaults for its hosts.](../assets/guide/group-editor-en.png)

A new group: its name, parent and defaults for its hosts.

![Jump profiles: named chains of intermediate hosts.](../assets/guide/jump-profiles-en.png)

Jump profiles: named chains of intermediate hosts.

![A custom chain of two jump hosts and the resulting route to the host.](../assets/guide/host-editor-jump-en.png)

A custom chain of two jump hosts and the resulting route to the host.

![Adding a demo host to an existing group.](../assets/guide/host-groups-en.png)

Adding a demo host to an existing group.

<a name="password-manager"></a>

## 13. Passwords: KDBX, Vault and OpenBao

Use Passwords to open a KeePass KDBX 3/4 database or connect to a Vault or OpenBao secrets server. SSH and RDP credentials have their own section.

1. The lower-left list shows only unlocked databases. The small lock button beside + opens other remembered databases. Select one to unlock it; its … menu and WebDAV settings remain available in that picker.

2. All entries and No folder are entry filters, separate from the actual folder tree. No folder shows entries stored at the database root, so it cannot be renamed as a folder. The recycle bin is separate from active groups. Field cards are more compact while accommodating long values and larger text.

3. On the welcome screen, choose Create KDBX, Open KDBX or Connect WebDAV. Enter the database password and select a key file when needed. Use + beside Password databases to add another database.

4. Folders of the selected database appear on the left, with unlocked databases and a picker for the others at the bottom. Search entries by title, username or URL in the middle and open a card on the right. Drag the divider to resize the list and card.

5. Add entry and Add group create content. Entries support a title, username, URL, password, notes and custom fields. Confirming a form immediately saves the encrypted file; the status beside the database name shows the result.

6. Use a folder’s … menu or right-click to rename it or delete it after confirmation. Deletion moves the folder, subgroups and entries to the KDBX recycle bin; the root group and the system bin itself are protected from deletion. A folder containing the system recycle bin can only be renamed. On a phone, select a folder with the groups button, then open the adjacent … menu. Both changes autosave, including WebDAV databases.

7. The system recycle bin has a trash icon. Select it or a recycled folder and use Empty recycle bin, also available from the bin menu. Confirmation removes all recycled groups, subgroups and entries while preserving active data. A recycled group or entry also has Delete permanently with confirmation. The empty system bin stays; changes autosave, including WebDAV.

8. Notes in an open card are always visible as plain text, including multiple lines. The password and custom secret fields stay masked; the KDBX file remains encrypted.

9. Right-click an entry to open its card, move it to another group or delete it. You can also drag entries onto folders. On a phone, use the … button or a long press.

10. Right-click a database or use … to lock it, save a local copy or remove it from the list; WebDAV also has connection settings. Removing a database from the list does not delete its source KDBX. The password and key file remain available for reopening.

11. On Android/iOS, a local file is imported into durable private app storage. Autosave changes that copy; Save local copy exports it through the system picker. Use WebDAV to edit one remote file from several devices.

12. After the first password unlock, enable quick unlock for this database on this device through Windows Hello, Apple system protection or Android Keystore. FIDO2/PRF is available on Windows/macOS. Linux biometric quick unlock is not implemented yet; iOS Simulator capabilities depend on its environment.

13. On the start screen, find your recently opened KDBX files, WebDAV connections or Vault / OpenBao connections in their respective groups. Select an entry to reopen it.

**In this chapter** [Import and export KDBX entries](#password-manager-kdbx-transfer) · [Connect to Vault or OpenBao](#password-manager-vault-openbao) · [Find a Vault secret and copy a field](#password-manager-vault-browse)

<a id="password-manager-kdbx-transfer"></a>

### Import and export KDBX entries

1. In Passwords, open and unlock a KDBX database. In the database menu, choose Export as CSV or Export as JSON. CSV is suitable for standard fields such as username, password, and URL. ConsoleCrypt JSON also preserves custom fields. Both files contain plaintext passwords.
2. To import, open the destination database menu and choose Import CSV or JSON. Select the file. Check the entry count and destination name before confirming. CSV needs title and password headers or supported equivalents. For JSON, use a ConsoleCrypt export. Each file supports up to 10,000 entries and 16 MiB.
3. After import, open an entry and check its group and fields. To reopen a database or secrets server later, use the five recent sources in Passwords. The list includes local KDBX, WebDAV, Vault, and OpenBao.

![The menu of an unlocked KDBX database offers CSV or JSON import and export to either format.](../assets/guide/kdbx-csv-json-en.png)

The menu of an unlocked KDBX database offers CSV or JSON import and export to either format.

<a id="password-manager-vault-openbao"></a>

### Connect to Vault or OpenBao

1. Open Passwords → Vault / OpenBao → Add connection. Enter a name and the server URL. Use HTTPS for a network connection. HTTP sends tokens, passwords, and retrieved secrets without transport encryption.
2. Choose a token or a username and password. In Vault settings, set the KV v1/v2 mount if it differs from the suggested path. If userpass is mounted at a custom path, enter that path too. Connect.
3. To use the connection on another device, sync the same personal profile. Connection settings are stored in the encrypted vault. To include its token or password, select Save this sign-in in my encrypted ConsoleCrypt vault. On the other device, open the connection after sync and select Sign in with the synced credential. Set up biometric sign-in separately on each device.

![Vault/OpenBao connection setup, with the server address on the left and sign-in and storage options on the right.](../assets/guide/vault-connection-en.png)

Vault/OpenBao connection setup, with the server address on the left and sign-in and storage options on the right.

![Choose a recent Vault or OpenBao connection in Passwords to return to its secrets.](../assets/guide/vault-sources-en.png)

Choose a recent Vault or OpenBao connection in Passwords to return to its secrets.

<a id="password-manager-vault-browse"></a>

### Find a Vault secret and copy a field

Open the connection in Passwords, then select a folder and a secret. Search filters the current folder. If your policy grants read access and hides the list, enter the full path within the KV mount. In the secret details, use the eye icon to reveal a field or the copy icon next to it.

[Copy from the command palette](#password-palette-vault-openbao)

![Folders, secrets and fields open in adjacent columns. Each field has reveal and copy controls on the right.](../assets/guide/vault-browse-en.png)

Folders, secrets and fields open in adjacent columns. Each field has reveal and copy controls on the right.

> **Keep in mind**
>
> KDBX files are not sent to the ConsoleCrypt sync server. Local paths and quick-unlock keys belong to this device. Copy buttons use the shared secret-clipboard clearing timer in Security settings.

![Only the unlocked database remains in the list; the lock button opens other remembered databases.](../assets/guide/passwords-open-only-en.png)

Only the unlocked database remains in the list; the lock button opens other remembered databases.

![Choose a database to unlock. Its management menu is available before opening.](../assets/guide/passwords-locked-picker-en.png)

Choose a database to unlock. Its management menu is available before opening.

![KDBX welcome: create, open or connect WebDAV.](../assets/guide/passwords-welcome-en.png)

KDBX welcome: create, open or connect WebDAV.

![Folders, entry list and compact card with demo data.](../assets/guide/passwords-workspace-en.png)

Folders, entry list and compact card with demo data.

![Group menu: rename or move to the recycle bin.](../assets/guide/passwords-group-menu-en.png)

Group menu: rename or move to the recycle bin.

![Rename the selected group without changing its contents.](../assets/guide/passwords-group-rename-en.png)

Rename the selected group without changing its contents.

![Confirm moving a group and all its contents to the KDBX recycle bin.](../assets/guide/passwords-group-delete-en.png)

Confirm moving a group and all its contents to the KDBX recycle bin.

![The selected group menu on a phone.](../assets/guide/passwords-phone-group-menu-en.png)

The selected group menu on a phone.

![System recycle bin: trash icon, a deleted entry and the clear button.](../assets/guide/passwords-trash-en.png)

System recycle bin: trash icon, a deleted entry and the clear button.

![Confirm deleting every group and entry in the recycle bin.](../assets/guide/passwords-empty-trash-en.png)

Confirm deleting every group and entry in the recycle bin.

![Permanently delete an individual recycled group.](../assets/guide/passwords-trash-group-menu-en.png)

Permanently delete an individual recycled group.

![Recycle bin and clear button on a phone.](../assets/guide/passwords-phone-trash-en.png)

Recycle bin and clear button on a phone.

![Entry editor and custom fields; secrets are masked.](../assets/guide/passwords-editor-en.png)

Entry editor and custom fields; secrets are masked.

![The entry context menu.](../assets/guide/passwords-entry-menu-en.png)

The entry context menu.

![Choosing another folder for an entry.](../assets/guide/passwords-move-en.png)

Choosing another folder for an entry.

![Entry list and touch menus on a narrow screen.](../assets/guide/passwords-phone-en.png)

Entry list and touch menus on a narrow screen.

![Entry card on a phone.](../assets/guide/passwords-phone-card-en.png)

Entry card on a phone.

<a name="password-generator"></a>

## 14. Password generator

The generator is available on the manager welcome screen, in an open database and in the password editor. It runs on your device without a server.

1. Choose a length from 8 to 128 using the slider or number. Enable uppercase letters, lowercase letters, digits and special characters as needed. You can exclude similar characters.

2. Generate again creates another random password. The indicator estimates the entropy of the generation settings; it is not a breach check.

3. In the editor, choose Use password, then save the entry. When opened separately, copy the password; the clipboard follows the shared Security settings.

![Length, character sets and entropy estimate; the password is masked.](../assets/guide/passwords-generator-en.png)

Length, character sets and entropy estimate; the password is masked.

<a name="password-webdav"></a>

## 15. KDBX over WebDAV and sync

Configure WebDAV before opening a database. ConsoleCrypt encrypts connection settings and reads and saves the KDBX on your WebDAV server.

1. The … menu beside an unlocked WebDAV database’s settings button exposes quick unlock through device authentication and a physical key on supported platforms. Open the database with its password first. WebDAV settings sync separately; the quick-unlock key stays on the device.

2. Choose Connect WebDAV and enter a name, the full HTTPS URL ending in .kdbx, a username and a WebDAV password or app token. A host address or folder alone is rejected before the network open.

3. After saving the connection, unlock the database using its password and key file if required. The WebDAV and KDBX passwords are different secrets. Opening can be cancelled; network operations have timeouts.

4. Confirmed changes save automatically to WebDAV. Safe writes use an ETag; a server without a reliable ETag must support WebDAV LOCK. An externally changed file is never silently overwritten.

5. After a save error or conflict, changes stay in the open database. Save a local copy before resolving the conflict. Retry save handles temporary network errors without disabling overwrite protection.

6. Update every device before adding WebDAV connections. Settings live inside encrypted vault settings and the password in a separate encrypted secret. An older client can drop an unfamiliar field when saving settings.

7. Connect WebDAV on your computer and sync your profile. Open the same profile on your phone and choose the WebDAV database. Recent databases gives you quick access to up to five recently opened databases on this device.

8. Open the database with its master password. If your phone offers Quick unlock, enable it for this database and confirm with a fingerprint or system PIN.

> **Keep in mind**
>
> The server syncs encrypted WebDAV settings and the password. It does not transfer the KDBX file, key file or quick unlock keys.

![Connection settings with an example of a full HTTPS file URL.](../assets/guide/passwords-webdav-en.png)

Connection settings with an example of a full HTTPS file URL.

<a name="password-palette"></a>

## 16. Passwords in the command palette

Find a username, password or API key from any section, including the terminal. Choose the entry first, then the field.

1. Open the palette with Ctrl+K (Cmd+K on Mac) or the search button and enter passwords: (or the localized Passwords label followed by a colon). You can open a KDBX directly from the palette when needed.

2. Type part of a title, username or URL. Choose a card with the arrows and Enter or by clicking. This step does not copy a secret.

3. In the next menu, select a password, username, URL, notes or custom field such as API token. Enter copies only that field and closes the palette. Esc returns to the entry list.

4. The database must be unlocked; locking the profile closes open databases. Secret values are not shown in search results. Copies use the shared clipboard clearing timer.

**In this chapter** [Copy a Vault or OpenBao secret from the palette](#password-palette-vault-openbao)

<a id="password-palette-vault-openbao"></a>

### Copy a Vault or OpenBao secret from the palette

Open the command palette and type the name of the saved connection. Select it, sign in if prompted, and open the folder and secret. Use the copy icon beside the field you need. The palette copies that field and closes.

![The command palette lists the secret's fields. Use the copy button next to the field you need.](../assets/guide/vault-palette-en.png)

The command palette lists the secret's fields. Use the copy button next to the field you need.

[Find and copy a Vault or OpenBao secret](#password-manager-vault-openbao)

![Find an entry by title before copying anything.](../assets/guide/passwords-palette-en.png)

Find an entry by title before copying anything.

![Second step: choose the field to copy.](../assets/guide/passwords-palette-fields-en.png)

Second step: choose the field to copy.

<a name="credentials"></a>

## 17. Passwords, keys and credentials

Credentials are separate from hosts: one credential can be assigned to multiple connections.

1. In “Credentials → New credential”, choose a type: a password, a new SSH key, an imported key, an SSH certificate (a private key plus its OpenSSH certificate) or an SSH agent — the system one or an external agent by socket or pipe path. To import a key, paste it or choose “Choose file…”: the file (up to 64 KB) is read without making a copy.

2. A new key is generated on the device as Ed25519, RSA 3072 or RSA 4096; the private part goes straight into the vault and the public key is shown for authorized\_keys. FIDO2 keys cannot be created yet.

3. Use a descriptive name. Assign the credential to a host or group; enter a key passphrase separately when required.

4. Open its card for metadata and the public key. A secret is revealed only after an explicit action; handle clipboard copies carefully.

5. A copied secret stays out of clipboard history and other devices and is cleared after the timeout in “Settings → Security” if the clipboard has not been replaced with another value. Changing the setting affects future copies; if the app closed before the deadline, the clear completes at the next start. See “Screenshots, screen protection and clipboard” for details.

**In this chapter** [Saved broker and storage connections](#credentials-services)

<a id="credentials-services"></a>

### Saved broker and storage connections

Create the connection in Queues or Storage. Open Credentials and look up the entry by its connection name. The profile’s encrypted vault stores the settings and any saved password or secret key. To use the entry on another device, open the same synced profile there and let sync finish. Then open Queues or Storage and connect.

![Find saved queue and storage connections by name in Credentials.](../assets/guide/credentials-services-en.png)

Find saved queue and storage connections by name in Credentials.

> **Keep in mind**
>
> Do not put a password or private key into a host name, note or snippet. Use the separate protected sharing workflow to share a secret with a colleague, rather than AI chat.

![Credentials in a demo vault; values are masked.](../assets/guide/credentials-en.png)

Credentials in a demo vault; values are masked.

![Choosing the type of a new credential.](../assets/guide/credential-chooser-en.png)

Choosing the type of a new credential.

![Generating an SSH key: name and algorithm.](../assets/guide/credential-generate-en.png)

Generating an SSH key: name and algorithm.

<a name="host-keys"></a>

## 18. Known hosts and SSH-key verification

A server key identifies the SSH host you are connecting to. This is separate from trusting a ConsoleCrypt device.

1. On first connection, compare the key fingerprint with the administrator or another trusted source before accepting it.

2. Saved keys appear in the separate “Known hosts” sidebar section. Check the address, algorithm and fingerprint.

3. If the key changes, connection is blocked. Establish the reason first; remove the old entry only after independently verifying the new key.

![A separate known-host list with demo fingerprints.](../assets/guide/known-hosts-en.png)

A separate known-host list with demo fingerprints.

<a name="terminal"></a>

## 19. Terminal, tabs and selection

On Windows, macOS and Linux a tab can hold up to nine panes with SSH sessions or local shells. Phones have a special-key bar.

1. On Windows, macOS and Linux, enable Minimal mode with the terminal toolbar button or Ctrl+Shift+M / ⌘⇧M. Only the terminal and top or left tabs remain. Sessions, output and split panes stay intact; Ctrl+K / ⌘K opens the usual command palette. The exit button or the same shortcut restores the interface. This mode is absent on phones.

2. An SSH session has an Open SFTP button at the upper left. The same action is in the tab’s right-click menu, including inactive tabs, and opens that tab’s server. It works in Minimal mode and keeps terminal sessions. Local terminals have no SFTP button.

3. Click inside the terminal to type. The “+” button opens another connection. When tabs overflow, scroll the strip with the mouse wheel or its edge arrows. The total number of open tabs appears in parentheses beside the arrows.

4. To select several screens of output, hold the mouse button and scroll the history with the wheel. Move the pointer beyond the terminal’s top or bottom edge to scroll automatically while extending the selection.

5. Select text and right-click for the menu. It offers Copy, Paste, Select all, Ask AI and saving the selection as a snippet. Shift+F10 opens it from the keyboard.

6. On a phone, use the keyboard icon and “…” below the terminal. Esc, Tab, Ctrl+C, Ctrl+D, Ctrl+L and arrows are also available in the scrollable bar.

7. Multiline paste and control characters require review. Check the target and text before confirming; execution remains your action.

8. Right-click a tab to rename, duplicate, close it, close others or close tabs to the right. A background tab with new output is highlighted, and the sidebar shows a separate count of such tabs next to the tab count. Settings → Terminal sets the font (from installed monospace fonts) and the tab subtitle: the list name, the address or computer name, or nothing.

9. Drag tabs along the top or left tab bar. Alt+↑ and Alt+↓ also work in the left bar. Select a pane and choose Split right (Cmd/Ctrl+Shift+\\) or Split down (Cmd/Ctrl+Shift+−). Panes scroll independently. Click a pane or press Cmd/Ctrl+\] to switch focus. Drag a divider to resize.

10. After a disconnect, use reconnect in the tab’s banner. The output buffer stays until the tab closes; closing ends that session.

11. “Settings → Terminal → Tab placement”: Top or Left. Left is a column of tabs with names and addresses; drag its edge to change the width or fold it to icons. While the column is shown, the app sidebar stays folded until you unfold it. The choice is kept on this device.

**In this chapter** [Monitor host load in an SSH session](#terminal-ssh-monitoring) · [Manage tmux sessions over SSH](#terminal-tmux) · [Search, encoding and status bar](#terminal-session-tools) · [Android tablets and external displays](#terminal-android-wide) · [Inspect a remote crontab over SSH](#terminal-cron) · [ConsoleCrypt’s own SSH session agent](#terminal-ssh-agent) · [Reconnecting and understanding what the server keeps](#terminal-ssh-resume) · [Tasks, status and output access](#terminal-ssh-tasks)

<a id="terminal-ssh-monitoring"></a>

### Monitor host load in an SSH session

1. Connect to a Linux host using the built-in SSH client. On desktop, open Monitoring in the right sidebar. On a phone, open it from the session tools.
2. The chart shows CPU usage over the last five minutes. Memory, disk and network readings appear alongside it.
3. You can close the panel. The client keeps collecting readings while the SSH session is open.

![The Monitoring panel beside the terminal shows CPU, memory and disk usage, network throughput and Linux host details.](../assets/guide/terminal-ssh-metrics-en.png)

The Monitoring panel beside the terminal shows CPU, memory and disk usage, network throughput and Linux host details.

<a id="terminal-tmux"></a>

### Manage tmux sessions over SSH

1. Connect over SSH to a host with tmux installed. Open tmux in that terminal’s tools to see the installed version and sessions.
2. Choose + and enter a name, or select an existing session. Its card shows the directory and window count. Use the terminal icon to attach.
3. Detach to leave the process running. Ending a session with the trash button also closes its processes and asks for confirmation.

![The deploy and logs sessions in the active terminal’s right panel.](../assets/guide/ssh-tmux-sessions-en.png)

The deploy and logs sessions in the active terminal’s right panel.

<a id="terminal-session-tools"></a>

### Search, encoding and status bar

Select the split you want and click the magnifier to search its output. Use the encoding menu to select a character set for that terminal. In terminal mode, Ctrl+Enter (⌘+Enter on Mac) toggles full screen. The SSH history panel reads the server shell’s history file.

In Settings → Terminal, enable the status bar and choose its metrics and colors. On narrow panes, the arrow reveals hidden metrics. You can also group side tabs by host folder here. To paste several lines at once, enable multiline paste in Settings → Security. Control characters still prompt for confirmation.

<a id="terminal-android-wide"></a>

### Android tablets and external displays

Maximize ConsoleCrypt on a tablet or open it on an external display using Android windowing, Samsung DeX or Pixel Desktop. When the window is wide enough, the sidebar and workspace panes appear. Narrow it to return to the compact view. The active SSH terminal stays open.

![A wide Android window with sidebar navigation and an active SSH terminal.](../assets/guide/android-wide-terminal-en.png)

A wide Android window with sidebar navigation and an active SSH terminal.

<a id="terminal-cron"></a>

### Inspect a remote crontab over SSH

Connect to a Linux host over SSH and open Scheduler in the session tools. In User crontab, select an entry or use the plus to add one. Enter a cron expression and command. For example, `30 9 * * 1-5` means 09:30 Monday through Friday. Check Upcoming runs against the server’s time zone, then save. You can pause a user job and enable it again.

In System tasks, select an entry to see its source file, schedule and command. System entries are read-only. For `@reboot`, the next run depends on when the server restarts.

![The reports-sync task runs at 09:30 UTC on weekdays. The SSH panel shows the command and its next runs.](../assets/guide/terminal-cron-en.png)

The reports-sync task runs at 09:30 UTC on weekdays. The SSH panel shows the command and its next runs.

<a id="terminal-ssh-agent"></a>

### ConsoleCrypt’s own SSH session agent

To leave a build running on the server and return from another computer, first create an agent session. Its shell and processes keep running under your Linux account when the client disconnects. Existing work in a regular SSH tab stays in that tab.

On a computer, open the right sidebar. On a phone, use the tools in the active SSH terminal. The agent connects the client to the shell through a Unix socket over SSH. Each shell needs one pseudoterminal (PTY). A typical interactive SSH connection to tmux also uses a second PTY for the tmux client.

1. Connect over SSH to an x86-64 or ARM64 Linux host. Open **ConsoleCrypt agent** and check the host and account. For terminal use, choose **Install SSH sessions only**.

2. Review the user service prompt. Enabling linger also lets other services of this account continue after logout. Removing the agent leaves that setting in place.

3. In **Sessions**, click **+**, enter a name and run your command in the new tab. To test reconnection, run `echo $$`, note the shell PID and choose **Leave running**.

![Check which Linux account will own the service before installing it.](../assets/guide/ssh-install-en.png)

Check which Linux account will own the service before installing it.

![The Ops tab is attached to a server process. Leave running returns to the regular SSH tab.](../assets/guide/ssh-active-en.png)

The Ops tab is attached to a server process. Leave running returns to the regular SSH tab.

<a id="terminal-ssh-resume"></a>

### Reconnecting and understanding what the server keeps

After a disconnect or client restart, reconnect to the same host as the same Linux user. Refresh **ConsoleCrypt agent → Sessions** and select **Open** on the running session. Run `echo $$` again. The same shell keeps its PID. Creating a new session starts a different shell.

Several devices can open one session. Each can detach independently, but everyone sees the same process and input goes to the same shell. Coordinate who types. Older agents may accept only one connection.

The agent journals terminal output and resize events on the host. **End session** stops the process for every device. **Remove from list** hides a finished entry. Both leave the journal on the server. History cannot revive a process after a server reboot.

For heavy terminal output, enable **Large output** in **Agent settings** before reopening the session. The panel reports when the server uses normal output instead. End active sessions before updating or removing the component. Removing the service preserves journals.

SSH in as the same user. Run `cc-session ls` to list sessions and `cc-session attach deploy` to join deploy. A unique ID prefix also works. Press `Ctrl+]` to leave the process running. From another terminal, `cc-session detach deploy` disconnects the sole viewer. With multiple viewers, press `Ctrl+]` in the window you want to detach. Running `cc-session kill deploy` and typing `yes` ends the session for everyone.

![Ops can be reopened. Archive has ended and can be removed from the list.](../assets/guide/ssh-agent-en.png)

Ops can be reopened. Archive has ended and can be removed from the list.

<a id="terminal-ssh-tasks"></a>

### Tasks, status and output access

The desktop client shows commands run by the agent in the Tasks tab. To inspect an Ansible run, open **Automation → Jobs**.

In **Tasks**, select an entry or choose **Find a task by ID** and paste the 32-character ID. Check the host, state and exit code. If the connection dropped after approval, look up that ID before running anything again.

For an individual task, allow CLI status checks only or also share output. Review the command and arguments before approval. Logs can contain application data. A task ID alone grants no read access.

Choose **Select**, mark one or more finished tasks and confirm deletion. Commands, output and attachments are removed from the host for all devices. The agent retains the ID to prevent duplicate execution. Running tasks cannot be selected.

When an update is available, wait for tasks to finish, end active sessions and click **Update agent**. Detaching leaves a session active. An installation as root links /usr/local/bin/cc-session only if that name is free. Shell profiles stay unchanged.

![Update the agent, find a task by ID or select tasks.](../assets/guide/ssh-tasks-en.png)

Update the agent, find a task by ID or select tasks.

![Two finished tasks are selected while deploy keeps running.](../assets/guide/agent-select-en.png)

Two finished tasks are selected while deploy keeps running.

[Paste multiple lines in PowerShell](#local-terminals-powershell-paste)

> **Keep in mind**
>
> Open a new SSH session after updating. Built-in SSH requests UTF-8 for entering and deleting Cyrillic text. If characters are still corrupted, check the remote host’s UTF-8 locale: its shell and SSH-server settings can override the client’s request.

![Context menu over a selection in the demo terminal.](../assets/guide/terminal-menu-en.png)

Context menu over a selection in the demo terminal.

![Minimal mode with top tabs and the SFTP button on the left.](../assets/guide/terminal-minimal-top-en.png)

Minimal mode with top tabs and the SFTP button on the left.

![Minimal mode with a left tab column; sessions and output continue working.](../assets/guide/terminal-minimal-left-en.png)

Minimal mode with a left tab column; sessions and output continue working.

![The Ctrl+K command palette remains available over the minimal terminal.](../assets/guide/terminal-minimal-palette-en.png)

The Ctrl+K command palette remains available over the minimal terminal.

![A tab split into two panes: a command on the left and a log of the same host on the right, each pane with its own session.](../assets/guide/terminal-split-en.png)

A tab split into two panes: a command on the left and a log of the same host on the right, each pane with its own session.

![The tab menu on right-click: rename, duplicate and close.](../assets/guide/terminal-tab-menu-en.png)

The tab menu on right-click: rename, duplicate and close.

![“Settings → Terminal”: font, size, colour scheme and tab subtitle.](../assets/guide/terminal-settings-en.png)

“Settings → Terminal”: font, size, colour scheme and tab subtitle.

![Text selected in the middle of the demo terminal’s scrollback history.](../assets/guide/terminal-selection-scroll-en.png)

Text selected in the middle of the demo terminal’s scrollback history.

![Eight open demo tabs: strip navigation and the tab count.](../assets/guide/terminal-tabs-overflow-en.png)

Eight open demo tabs: strip navigation and the tab count.

![Demo Android terminal with its special-key bar.](../assets/guide/mobile-terminal-en.png)

Demo Android terminal with its special-key bar.

<a name="tcpdump"></a>

## 20. TCPdump: inspect traffic between two hosts

Capture runs over SSH on the first server. The list shows packets it exchanges with the second server in both directions.

1. Open TCPdump. Select the capture server on the left and the other saved host on the right. The arrow swaps the hosts and changes where capture runs.

2. Select Check tcpdump. If the utility is missing, review the installation command and confirm it to open it in the first server’s terminal.

3. Packet capture requires capture privileges. Enable sudo with the shield button if needed, then start capture. Enter the password in the separate prompt if sudo requests it.

4. Select a packet. Its endpoints, ports, TCP flags and captured bytes in HEX and ASCII appear above the list. The list stays in place while you inspect it. Use Back to resume live updates or Stop to end capture.

> **Keep in mind**
>
> For a plaintext protocol, the ASCII column can show part of a request. With TLS, the application payload stays encrypted.

![A selected GET /health packet with its endpoints, port 8080 and captured request bytes above the list.](../assets/guide/tcpdump-packet-en.png)

A selected GET /health packet with its endpoints, port 8080 and captured request bytes above the list.

<a name="local-terminals"></a>

## 21. Local terminals: zsh, PowerShell and WSL

On macOS, Windows and Linux, open a local shell alongside SSH tabs. The shell runs as your OS user.

1. In the Cmd+K / Ctrl+K palette, choose New local terminal. macOS opens zsh immediately; Windows offers PowerShell, cmd and individual WSL distributions.

2. Open Terminal and use its new-tab button, Cmd+T on macOS or Ctrl+T on Windows. Under Local shells choose zsh, Windows PowerShell, Command Prompt or installed PowerShell 7. The app’s global “+” still opens the SSH/RDP host picker.

3. Each installed WSL distribution appears separately. Choose Ubuntu, Debian or another available distribution; you can open several tabs for one shell. The client does not install WSL itself.

4. Check the This computer label and WSL distribution name when switching between local and SSH tabs. Input, resizing, Ctrl+C and interactive programs use a real PTY/ConPTY. SFTP is an SSH-host action and is absent from the local tab.

5. AI receives the active shell dialect and only explicitly selected context. AI commands and snippets can be inserted into a local tab without Enter; automatic execution is disabled. Review the text and press Enter yourself if you want to run it.

6. Closing a tab ends its process. Restart shell starts a new session. Profile switch and quit close the shell and its current foreground process group. Locking the vault (also automatically) keeps terminals open: local and SSH tabs carry on after unlocking. Detached/background processes such as nohup are not searched for, and the entire WSL distribution is not stopped.

**In this chapter** [Paste multiple lines in PowerShell](#local-terminals-powershell-paste) · [Display an image in a local shell](#local-terminals-workspace-terminal-images)

<a id="local-terminals-powershell-paste"></a>

### Paste multiple lines in PowerShell

On Windows, open a local PowerShell tab. Use terminal paste to insert several lines at an empty prompt. To check the result, try two Write-Output lines with different words and review their order before executing.

<a id="local-terminals-workspace-terminal-images"></a>

### Display an image in a local shell

On macOS or Linux, open a local shell, change to the directory containing the image and run `imgcat ./logo.png`. With Kitty’s utility installed, `kitten icat ./logo.png` also works. The regular imgcat command needs no shell alias.

The prompt returns below the image. Pressing Enter keeps the picture in the terminal history, where it scrolls with the surrounding text.

On Windows, open a local PowerShell or Command Prompt in either app and run `imgcat ".\photo.png"`. The command ships with the installer and portable ZIP and accepts files up to 16 MiB each.

![Display an image in a local shell](../assets/guide/workspace-terminal-images-en.png)

Display an image in a local shell

> **Keep in mind**
>
> On Windows the local shell picker includes installed WSL distributions.

![New local terminal in the command palette.](../assets/guide/local-terminal-palette-en.png)

New local terminal in the command palette.

![Choosing local zsh and SSH hosts: real interface with demo profiles.](../assets/guide/terminal-local-picker-en.png)

Choosing local zsh and SSH hosts: real interface with demo profiles.

![SSH and local zsh side by side. Terminal text is synthetic; no user commands ran.](../assets/guide/terminal-local-tabs-en.png)

SSH and local zsh side by side. Terminal text is synthetic; no user commands ran.

![Windows-style picker for PowerShell, cmd and two WSL distributions in a macOS-hosted widget test. No shells ran.](../assets/guide/terminal-wsl-picker-en.png)

Windows-style picker for PowerShell, cmd and two WSL distributions in a macOS-hosted widget test. No shells ran.

<a name="shortcuts"></a>

## 22. Keyboard shortcuts

The main modifier is ⌘ on macOS and Ctrl on Windows/Linux. Copy on Windows does not use Ctrl+C, which interrupts a command. App shortcuts can be remapped in Settings → Keyboard shortcuts: choose Change and press a new combination with ⌘/Ctrl or Alt. If another command has it, that command loses it; if the system or terminal uses it, you are warned. Restore defaults brings back the table below. Hold ⌘ on Mac or Ctrl on Windows and Linux to see the digits assigned to sidebar sections in shortcut settings.

| Action | macOS | Windows / Linux |
| --- | --- | --- |
| Find a host, snippet or action | ⌘K | Ctrl+K |
| New SSH tab | ⌘T | Ctrl+T |
| Close active tab | ⌘W | Ctrl+W |
| New host | ⌘N | Ctrl+N |
| Lock vault | ⌘L | Ctrl+L |
| Settings | ⌘, | Ctrl+, |
| Snippets | ⌘. | Ctrl+. |
| Copy in terminal | ⌘C | Ctrl+Shift+C |
| Paste in terminal | ⌘V | Ctrl+V; also Shift+Insert on Windows |
| Split terminal right | ⌘⇧\\ | Ctrl+Shift+\\ |
| Split terminal down | ⌘⇧− | Ctrl+Shift+− |
| Next terminal pane | ⌘\] | Ctrl+\] |

> **Keep in mind**
>
> Application shortcuts take priority over terminal input. To send Ctrl+L to the remote shell on a phone, use its special-key button.

![“Settings → Keyboard shortcuts”: every action can be remapped or restored to its default.](../assets/guide/shortcuts-settings-en.png)

“Settings → Keyboard shortcuts”: every action can be remapped or restored to its default.

<a name="sftp"></a>

## 23. SFTP: transfers and file preview

Open SFTP from a host’s menu or the sidebar. Files travel directly between your device and the SSH host.

1. Select a host and connect. On a computer, use the local and remote panes; on a phone, switch areas and use the system file picker.

2. Select a file and choose upload or download. The activity panel shows transfer progress and cancellation.

3. Files can be dragged: from Finder or Explorer onto the host list to upload, from the host list onto the local pane to download, onto a folder or the path bar to move on the server. On macOS and Windows, files from the host list can be dragged straight into Finder or Explorer: the file is downloaded into a temporary folder, handed to the system and deleted, with progress in Transfers. Folders do not go this way; use Download for them. Linux has no drag out.

4. For reading, open “Quick Look”. Line numbers are in a separate gutter and are excluded from text selection and copying.

5. A folder the SSH user cannot read is marked as inaccessible instead of looking empty. From Docker, a volume or mount path on an SSH host opens straight in SFTP.

6. The actions menu (toolbar button or right-click) gathers everything for the selected files: open, open with, Quick Look, download, upload here, new folder and new file, rename, duplicate, delete, Get Info, copy path or name and refresh.

7. Get Info shows the size, location, owner and permissions. Change permissions with the Read, Write and Execute checkboxes for owner, group and others or with an octal code; Apply saves them on the server. For a symbolic link, permissions apply to the item it points to.

8. The path bar can be edited or copied; search filters the current folder. Columns, “Folders first” and showing hidden files are set in the list header, and failed transfers can be retried from the activity panel.

![Quick Look for a demo file with a separate line-number gutter.](../assets/guide/sftp-preview-en.png)

Quick Look for a demo file with a separate line-number gutter.

![The actions menu for a selected file on a demo host.](../assets/guide/sftp-actions-en.png)

The actions menu for a selected file on a demo host.

![Get Info for a file: size, owner and permissions with the octal code.](../assets/guide/sftp-get-info-en.png)

Get Info for a file: size, owner and permissions with the octal code.

![The local pane on the left and the remote host on the right; a demo “disk” /Users/demo is shown.](../assets/guide/sftp-local-pane-en.png)

The local pane on the left and the remote host on the right; a demo “disk” /Users/demo is shown.

![The Transfers panel: downloads and an upload are done, and a failed transfer has a retry button.](../assets/guide/sftp-transfers-en.png)

The Transfers panel: downloads and an upload are done, and a failed transfer has a retry button.

<a name="queues"></a>

## 24. Message queues

Use Queues to find the partition where a consumer is falling behind, check how many messages await delivery, or inspect a failed job. Each open broker has its own tab.

1. Open Queues → New connection. Choose the broker, enter a name, host and port, and set TLS to match the server. Save the connection and select Connect on its row.

2. To open another broker, use the plus beside the tabs and select a saved connection. Switch back to the first tab to return to the queue or partition you were viewing.

**In this chapter** [Kafka and Redpanda](#queues-kafka) · [RabbitMQ messages and permissions](#queues-rabbitmq) · [Find BullMQ jobs](#queues-bullmq)

<a id="queues-kafka"></a>

### Kafka and Redpanda

If the broker uses SASL, select the matching mechanism and enter the username and password. Open a topic and select Partitions. Select a partition row to read its first available records. Expand a record to see its key, offset and body.

To investigate a slow consumer, open Consumer groups and select a group. Compare its committed offset with each partition’s end offset. Lag is the distance between the two offsets.

![The first record in partition 0 of orders.events, with its key, offset and expanded order.created payload.](../assets/guide/queues-kafka-message-en.png)

The first record in partition 0 of orders.events, with its key, offset and expanded order.created payload.

![The billing-worker group is 16 records behind in partition 0 and caught up in the other two partitions.](../assets/guide/queues-consumer-lag-en.png)

The billing-worker group is 16 records behind in partition 0 and caught up in the other two partitions.

<a id="queues-rabbitmq"></a>

### RabbitMQ messages and permissions

Connect to the RabbitMQ management plugin’s HTTP API, usually on port `15672` for HTTP or `15671` for HTTPS. Enter your RabbitMQ credentials. In Overview, compare messages ready for delivery with messages already delivered but awaiting acknowledgement. Select a queue to preview one message. The broker requeues it after the preview.

Topology lists queues, exchanges and bindings. In Administration, select a user to edit or create a new one. Permissions apply to a specific virtual host. Changes to users, permissions and policies take effect on the broker and require the appropriate privileges.

To grant access, open Permissions, specify the user and virtual host, and set the configure, write and read patterns. For a policy, enter the virtual host, resource name pattern, scope, priority and JSON definition.

![In orders.delivery, 24 messages are ready for delivery and 3 are awaiting acknowledgement.](../assets/guide/queues-rabbit-delivery-en.png)

In orders.delivery, 24 messages are ready for delivery and 3 are awaiting acknowledgement.

<a id="queues-bullmq"></a>

### Find BullMQ jobs

Enter the Redis host, database number and key prefix used by the BullMQ application. The default prefix is `bull`. If the connection succeeds but no queues appear, check the database number and prefix against the application settings. Open a queue and choose a state such as waiting, active or failed to inspect its jobs.

![With invoice-export filtered to failed jobs, each entry shows the failure reason and number of attempts.](../assets/guide/queues-bull-jobs-en.png)

With invoice-export filtered to failed jobs, each entry shows the failure reason and number of attempts.

<a name="storage"></a>

## 25. Storage and network shares

Open an S3 bucket or a NAS share from Storage. Each connection has its own tab with its current folder and search.

1. Select New connection, choose a storage type and enter the details for that service. Save the entry and select Connect. To open another storage connection, use the plus beside the tabs and choose another entry.

**In this chapter** [Amazon S3, RustFS, MinIO and Ceph RGW](#storage-s3) · [Choose SMB or NFSv3 for a NAS](#storage-nas) · [Upload, download and preview files](#storage-files)

<a id="storage-s3"></a>

### Amazon S3, RustFS, MinIO and Ceph RGW

Enter the service endpoint URL, bucket name and region. For RustFS, MinIO and Ceph RGW, use the S3 API endpoint. Enter the access key ID and the secret access key in their separate fields. When editing the same connection, leave the secret field blank to keep the stored key or enter a new secret to replace it. If you change the access settings, enter the secret key again.

![S3 Reports connection settings. The team-reports bucket, region and access key ID have separate fields from the secret key.](../assets/guide/storage-s3-connection-en.png)

S3 Reports connection settings. The team-reports bucket, region and access key ID have separate fields from the secret key.

<a id="storage-nas"></a>

### Choose SMB or NFSv3 for a NAS

For a share that asks for a username and password, choose SMB. Enter the host, share name and credentials. Supply the domain if you use a domain account.

For an NFSv3 export, enter the host, export path and numeric UID and GID. In this mode the NAS checks the client address and the access granted to those IDs. If access is denied, check that the path is exported to your device. You can specify NFS and mountd ports when required.

![An SMB connection to the projects share on nas.example.net using the reader account in the LAB domain.](../assets/guide/storage-smb-connection-en.png)

An SMB connection to the projects share on nas.example.net using the reader account in the LAB domain.

![The NFSv3 export /exports/archive uses numeric UID 1000 and GID 1000.](../assets/guide/storage-nfs-connection-en.png)

The NFSv3 export /exports/archive uses numeric UID 1000 and GID 1000.

<a id="storage-files"></a>

### Upload, download and preview files

Open the destination folder and select Upload. On desktop you can also drag files from your system file manager into the open folder. To upload into a new folder, create it and open it first.

Right-click a file or open its three-dot menu to preview or download it. Use the view button in the toolbar to switch between list and icon views.

![The file menu for monthly-report.pdf in the reports folder. Team NAS stays open in the other tab.](../assets/guide/storage-file-actions-en.png)

The file menu for monthly-report.pdf in the reports folder. Team NAS stays open in the other tab.

<a name="editor"></a>

## 26. Editor with a terminal

Open a folder on your computer or an SSH server. Switch between files, edit code with syntax highlighting, and preview Markdown. The terminal below the editor starts in the project directory.

1. In the Editor, choose Open folder for a local project. For a remote project, choose Open SSH folder and select a saved host and directory.

2. Select a file in the project tree. To run a command, click the terminal icon below the file. Choose a shell for a local project. For an SSH project, the terminal opens on the same server.

**In this chapter** [File autosave](#editor-editor-autosave) · [Project chat and file creation](#editor-project-chat) · [Two files side by side](#editor-split) · [Git changes and branches](#editor-git) · [Large log files](#editor-logs)

<a id="editor-editor-autosave"></a>

### File autosave

Open Settings → Editor, turn on autosave and select how long to wait after the last edit. The initial interval is five minutes. If the file changed on disk or on the server, review the conflict before saving.

![File autosave](../assets/guide/editor-autosave-en.png)

File autosave

<a id="editor-project-chat"></a>

### Project chat and file creation

Open a folder in the editor and select **Editor** in AI chat. When you switch files or close the side panel, the open project keeps its conversation. General chat is separate.

Ask for a README.md. Select the folder where this chat may create files. Check paths and drafts, resolve conflicts with existing files and save the changes you want. You can revoke folder access.

Compare the AI suggestion with your previous draft before saving. If the file also changed on disk, review the three versions and choose the changes to keep. Chat displays Markdown lists and code blocks.

![The folder picker limits where this project chat can create files.](../assets/guide/project-ai-en.png)

The folder picker limits where this project chat can create files.

<a id="editor-split"></a>

### Two files side by side

Open vars.yml, then playbook.yml. In the top toolbar, open the command palette, choose **Open beside current file** and select vars.yml. Drag the divider to resize the panes. Each scrolls independently. Use the split button to view two parts of one file.

The command palette, quick file picker and project search work even before you open a file. In a terminal, the same actions on the right target the active editor project. Remap shortcuts in ConsoleCrypt settings.

![A playbook and its variables side by side.](../assets/guide/editor-split-en.png)

A playbook and its variables side by side.

<a id="editor-git"></a>

### Git changes and branches

Open a local or SSH repository. Save your edits and select Git. Check the branch or create one. Select a file to review the diff and click **+** to stage it. Check the staged files, enter a message and commit. Use the history tab to inspect earlier commits.

**Fetch** refreshes remote branches. **Pull** fast-forwards the current branch. If the branches diverge, reconcile them first. Check the destination branch before **Push**.

![The timeout in vars.yml changes from 15 to 30 seconds.](../assets/guide/editor-git-en.png)

The timeout in vars.yml changes from 15 to 30 seconds.

<a id="editor-logs"></a>

### Large log files

Select a UTF-8 text file larger than 4 MiB in a local or SFTP project and confirm read-only mode. The editor loads sections on demand, so you can read a 1–2 GB log without loading it all at once. Search covers the current section. Jump to the end and select **Follow new lines**. You can copy text but cannot save edits in this mode.

![Confirm read-only mode for a large file.](../assets/guide/editor-log-open-en.png)

Confirm read-only mode for a large file.

![The api.log viewer and section controls.](../assets/guide/editor-log-en.png)

The api.log viewer and section controls.

![compose.yaml and a terminal in the project directory](../assets/guide/editor-workspace-en.png)

compose.yaml and a terminal in the project directory

<a name="sftp-editor"></a>

## 27. SFTP: default editor

On a computer, files can open in an external editor. ConsoleCrypt remembers the chosen application on that device.

1. In “Settings → Default editor for SFTP”, choose “Choose Application” and select an installed VS Code, Zed or another editor.

2. “Open” and “Open in editor” use that choice. “Open with…” selects another application for one file; “System default” resets the preference.

3. ConsoleCrypt never runs files whose default action would execute code (scripts, shortcuts, .exe, .command, .desktop and similar). “Open” first warns “This file can run code”, then “Open as Text” opens the file in a text editor. When no editor is found, “Choose an Editor…” is offered. Downloaded files are marked as coming from the Internet (Windows) and quarantined (macOS).

4. Read the first-use notice: a working copy is stored locally, and each save uploads it to the remote server automatically.

5. If another user changes the remote file, resolve the conflict in the editing panel. Stop editing through ConsoleCrypt to complete the upload and remove the working copy.

> **Keep in mind**
>
> External-editor autosave, backups and cloud features are outside ConsoleCrypt’s control. The working-copy folder carries CACHEDIR.TAG and .nobackup, so borg, restic, tar and other backup tools that honour them skip it; on macOS it is excluded from Time Machine. This preference is for desktop systems; mobile file handling depends on system capabilities.

![The remembered-editor local preference in the demo client.](../assets/guide/sftp-settings-en.png)

The remembered-editor local preference in the demo client.

![Open on a script: the file opens as text and never runs.](../assets/guide/sftp-open-as-text-en.png)

Open on a script: the file opens as text and never runs.

<a name="tunnels"></a>

## 28. SSH tunnels

A tunnel uses an SSH connection to the chosen host. Local forwarding, remote forwarding and dynamic SOCKS5 are available.

1. Open “Tunnels” and create one. Select the host, type, listening address and port; for local or remote forwarding, specify a destination address and port.

2. Prefer 127.0.0.1 for a local service needed only by you. A non-loopback address (such as 0.0.0.0) shows a “Not bound to loopback” warning, and the tunnel can be saved only after ticking “I understand this tunnel is reachable from the network”. For remote forwarding such an address works only if the SSH server allows GatewayPorts.

3. Start the tunnel with its switch and check its status: the row shows active connections and uptime, or the reason after an error. Stop it when finished. “Start automatically after unlock” brings the tunnel up every time the vault is unlocked on this device.

**In this chapter** [Restore a Docker or Kubernetes port forward](#tunnels-restore)

<a id="tunnels-restore"></a>

### Restore a Docker or Kubernetes port forward

When forwarding a port from Docker or Kubernetes, enable Save tunnel. The preset appears in Tunnels, where you can start, stop or remove it. Port 0 selects an available local port on each start.

In Tunnels, find the saved Docker or Kubernetes forward. Check its host or cluster, destination resource, and local port. Press Start. When its status becomes active, connect to the local address shown.

![In Tunnels, click the play button beside a saved Docker or Kubernetes forward to start it again.](../assets/guide/tunnels-saved-forwards-en.png)

In Tunnels, click the play button beside a saved Docker or Kubernetes forward to start it again.

> **Keep in mind**
>
> Ordinary SSH tunnel definitions can sync with the vault. Saved Docker/Kubernetes forwards stay local to this profile and device; a running tunnel belongs to the device where it was started. On phones, background operation depends on OS restrictions.

![Demo tunnel definitions and statuses.](../assets/guide/tunnels-en.png)

Demo tunnel definitions and statuses.

![Save a preset while creating a Docker forward; demo data only.](../assets/guide/tunnels-save-forward-en.png)

Save a preset while creating a Docker forward; demo data only.

![Restart saved forwards from Tunnels.](../assets/guide/tunnels-saved-en.png)

Restart saved forwards from Tunnels.

![Remote forwarding on 0.0.0.0: the warning and the required acknowledgement.](../assets/guide/tunnel-editor-en.png)

Remote forwarding on 0.0.0.0: the warning and the required acknowledgement.

<a name="snippets"></a>

## 29. Snippets, variables and starter sets

A snippet is a saved command or template. Open the tool with the &lt;/&gt; icon on the right or its shortcut.

1. Choose “New snippet” and enter its name, command, type, tags and optional set. Use variables such as {{service}} in the template; each can have a description and a default value.

2. The risk level — Read-only, Modifying, Destructive or Unknown — decides how strictly a run is confirmed: modifying and destructive commands run only after you tick that you checked the command. Commands that start other programs or write files themselves are never Read-only: \`env -S\`, \`fd -x\`, \`rg --pre\`, \`sed\` with \`e\`/\`w\`, \`awk\` with \`\| getline\`, \`git -c\` — the level comes from the wrapped command, or is Unknown. On team hosts with the “Ask before running risky commands” policy the tick is always required.

3. “Starter packages” offers Linux diagnostics, Docker, Kubernetes and database sets: SQL · PostgreSQL, SQL · MySQL/MariaDB and SQL · ClickHouse (20 queries each), Redis, MongoDB and SQLite (15 each), Cassandra / ScyllaDB (17) — active and long-running queries, locks, sizes, indexes, replication and top queries. Add the sets explicitly; their commands become ordinary vault objects.

4. Database snippets also run inside psql, mysql, clickhouse-client, redis-cli and mongosh in an SSH session: a multi-line query is sent as one paste, and changing commands need confirmation. In a database workspace, the Snippets button (⌘J / Ctrl+J) inserts a snippet for that engine into the editor without running it.

5. Edit commands, move them to another set or delete them. Deleting a set deletes its snippets after confirmation and syncs the change; examples do not reappear automatically.

6. Fill variables and inspect the rendered command before using it: the variables dialog shows a preview. “Insert” puts it in the terminal without Enter; “Run” opens a confirmation with the host, the command and the risk level. “Run in multiple terminals…” in the snippet menu runs the command in the open terminal tabs you select after a separate confirmation.

> **Keep in mind**
>
> Snippet changes sync in a server-connected profile. They stay local in a local profile. A snippet received from a colleague never executes automatically either.

![Starter packages: Linux, Docker, Kubernetes and the database sets.](../assets/guide/snippet-catalog-en.png)

Starter packages: Linux, Docker, Kubernetes and the database sets.

![The snippet editor: a template with variables, their defaults and the risk level.](../assets/guide/snippets-editor-en.png)

The snippet editor: a template with variables, their defaults and the risk level.

![Before running: variable values and a preview of the final command.](../assets/guide/snippets-variables-en.png)

Before running: variable values and a preview of the final command.

![Confirming a destructive command: the host, the command and the required tick.](../assets/guide/snippets-run-confirm-en.png)

Confirming a destructive command: the host, the command and the required tick.

![Filtering and managing snippet sets.](../assets/guide/snippet-packages-en.png)

Filtering and managing snippet sets.

<a name="ai"></a>

## 30. AI chat and the context you send

Select a provider and review the context before sending. Host diagnostics with $cc-cli require separate permissions.

1. In “Settings → AI providers”, choose “Add provider”: pick the type, address, model and, if needed, an API key (kept in the vault), then “Save &amp; test”. One provider is marked as the default. For a remote provider, check its address and data-handling policy.

2. “Default privacy” sets the redaction profile; the provider dialog can set a different profile for that provider.

3. The Strict profile hides secrets, addresses, hostnames, usernames and database names. Standard keeps host metadata; Local provides more context while still hiding secrets.

4. Select the required terminal text and choose “Ask AI”, or enable attaching the selection in chat. Review the context before Send; do not paste secrets into free text.

5. Before “Insert” or “Execute…”, review the proposed command and target host. Execution requires confirmation; assess the command yourself.

6. The “Conversation history” button in the chat header lists this session’s conversations and those kept in the vault. Pick one to continue it: the messages come back to the chat and the model gets the earlier turns again (with the same data hidden as before). A conversation can be deleted there too.

7. Answers render Markdown: headings, lists, emphasis and code; commands in code blocks appear as cards with actions. The icon at the bottom of the sidebar shows who answers by default: the built-in model (chip), a local server (server) or a cloud API (globe); clicking it opens Settings. The chip is green only while the built-in model is actually running: blue while it starts, red after an error and grey when it is not running yet; it starts with the first request.

**In this chapter** [Diagnostics in chat with $cc-cli](#ai-cli-chat)

<a id="ai-cli-chat"></a>

### Diagnostics in chat with $cc-cli

The built-in mini harness connects chat to ConsoleCrypt tools. Describe the task and the AI selects permitted checks and reports the results in chat. You can use this workflow without installing the skill in an external AI client.

On desktop, grant temporary access to the intended hosts in **CLI access**. Type `$cc` in chat. Click the suggestion above the input or press Tab or Enter to complete it. Esc dismisses it. Completion leaves the message unsent.

Try `$cc-cli show CPU, memory and disk usage on staging-web`. Check the host list. Available operations depend on the granted permissions for metrics, services, logs and containers. Review the provider address and shared data for each external model request. In this flow terminal output and chat history stay in ConsoleCrypt.

Use the paperclip to attach a file or script. Check the destination in the SFTP plan before transfer. Review the action and target for script execution, service changes, image removal and log rotation. To clarify a request, edit your last message or answer the follow-up question.

![The suggestion appears above the input. Attachment and model controls stay in place.](../assets/guide/cli-hint-en.png)

The suggestion appears above the input. Attachment and model controls stay in place.

> **Keep in mind**
>
> The AI subsystem has no API access to the vault passphrase or private keys. Conversations last until the vault locks; with “Keep AI conversations in the vault” every completed turn is stored in the vault (and synced with it), and secrets typed into a question are replaced by placeholders. Locking the vault or switching profiles clears the chat and cancels the current response; this does not erase context already sent to the provider.

![AI chat with selected context from the demo terminal.](../assets/guide/workspace-ai-selection-en.png)

AI chat with selected context from the demo terminal.

![“Settings → AI providers”: local and remote providers, the default provider and default privacy.](../assets/guide/ai-providers-en.png)

“Settings → AI providers”: local and remote providers, the default provider and default privacy.

![Adding a provider: address, model, an API key kept in the vault and the privacy profile.](../assets/guide/ai-provider-dialog-en.png)

Adding a provider: address, model, an API key kept in the vault and the privacy profile.

<a name="local-ai"></a>

## 31. Local AI: models, your own GGUF and upgrades

On macOS, Windows and Linux x64, the model answers on your computer. Choose Light Qwen2.5-Coder 1.5B, Medium Qwen3.5 4B or Strong Qwen3.5 9B and preserves downloaded models across updates. You can add your own GGUF model too.

| Tier | Model and download | Total RAM guidance |
| --- | --- | --- |
| Light | Qwen2.5-Coder 1.5B Q4\_K\_M · 1.1 GB | 4 GiB |
| Medium | Qwen3.5 4B Q4\_K\_M · 2.7 GB | 8 GiB |
| Heavy | Qwen3.5 9B Q4\_K\_M · 5.7 GB | 16 GiB |

1. In Settings, open Built-in local AI and select a model. The star recommends a tier based on total system RAM but never changes your choice automatically. Unknown RAM or less than 4 GiB shows no star. RAM guidance is not a speed guarantee.

2. Choose Install local AI. Files are checked by exact size and SHA-256; progress is visible and downloads can be cancelled and resumed. Windows installs a separate runtime; macOS includes the small runtime in its package. Large model files are not bundled in the app installer.

3. Use by default after installation is saved only on this device. Turning it off returns to your usual provider. After a local model is installed with local default enabled, selecting another model that is not downloaded asks for installation instead of silently sending the request to the cloud.

4. Add your own model (GGUF)… picks a GGUF file on the computer: the app checks its header, copies it into the models folder with a SHA-256 check and selects it; you can delete the original. Your own model is marked Custom, memory guidance is estimated from the file size, and its origin and license are yours to check. Remove deletes the copy and returns the selection to Qwen2.5-Coder 1.5B.

5. Switching models stops the current process and retains the other GGUF files. Remove deletes only the selected model and its partial downloads. Updating or repairing the runtime reuses a verified model; the original Qwen2.5-Coder 1.5B and default preference are preserved.

6. The model starts on the first request or with Start. It stops after 15 idle minutes, vault lock, profile switch or quit. Apple Silicon uses Metal; Intel Mac and Windows x64 use CPU. Built-in installation is unavailable on Linux and mobile platforms.

7. Open Model sources and licenses: Qwen publishes the 1.5B GGUF, and Unsloth provides GGUF quantizations of Qwen 4B/9B; all three use Apache-2.0. License text is available offline.

> **Keep in mind**
>
> Local requests use only 127.0.0.1 with a random token; context filtering remains active. In local terminals, AI commands are inserted without Enter and executed manually after your review. Linux uses x64 CPU inference; GPU/CUDA and built-in model installation on Android/iOS are not supported yet. On macOS, keep the previous data container when upgrading: the profile and model are reused in place. Screenshots show synthetic states, not real downloads or response speeds.

![Linux x64: choose and install a local CPU model. Synthetic state before downloading.](../assets/guide/local-ai-linux-en.png)

Linux x64: choose and install a local CPU model. Synthetic state before downloading.

![Three models, sizes and RAM guidance. The 9B star uses synthetic 16 GiB hardware, not a measurement of the user’s computer.](../assets/guide/local-ai-catalog-en.png)

Three models, sizes and RAM guidance. The 9B star uses synthetic 16 GiB hardware, not a measurement of the user’s computer.

![Local model selection and the default preference. Demo profile.](../assets/guide/local-ai-install-en.png)

Local model selection and the default preference. Demo profile.

![Download and verification progress with cancellation; progress is synthetic.](../assets/guide/local-ai-progress-en.png)

Download and verification progress with cancellation; progress is synthetic.

![The selected model is ready with stop and remove actions; the process state is simulated.](../assets/guide/local-ai-ready-en.png)

The selected model is ready with stop and remove actions; the process state is simulated.

<a name="notes"></a>

## 32. Notes, tasks and reminders

Notes is a right-panel tool next to Snippets and AI. Open it with the note icon, from the command palette or from the phone header. Notes are encrypted on the device and sync with the vault.

1. The Object tab shows notes about what is open now: the SSH host of the active terminal tab, the RDP host, the SFTP host, the database connection, the Kubernetes resource or context, the selected Docker container. “+” creates a note already attached to that object.

2. “All” lists every note and what it is attached to; “Tasks” lists only tasks, with overdue ones first and highlighted, and completed ones grouped separately. Search covers titles, text and tags.

3. Write the text in Markdown; the Preview tab shows the result. Add comma-separated tags. A note’s “…” menu pins it, snoozes it for an hour (“Remind in an hour”), attaches it to the current object or to any host (“Attach to…”) or detaches it, and deletes it. The Task switch adds a due time and a Done mark.

4. Changes save themselves a moment after you type; Save (⌘S / Ctrl+S) saves at once. The status below reads “Saved” or “Unsaved changes”. If the note could not be saved, leaving the editor asks “Leave without saving?”.

5. A host card in Hosts shows how many notes the host has. The button with the number, or Notes in the host’s “…” menu, opens its notes without connecting. On the Object tab, pick a host with the search icon or clear it with the cross; the editor’s “Attached to” field offers “Choose a host…”.

6. Reminder offers in an hour, today at 18:00, tomorrow at 09:00, in a week or a time of your choice. While the app is open a notice with Open appears on time; the Notes icon counts overdue tasks and reminders that went off.

7. The host card’s free-text notes move into a regular note with “Move to notes”. When a note’s object is deleted, leaves with a share or a team, or was attached by a newer app version, the note stays, marked “Not linked” with the object’s former name. In All, “Show → Not linked (N)” collects such notes, and “Attach to…” in their menu attaches them again.

8. New notes are always personal, also about team hosts: only you see them, and they stay after you leave the team.

> **Keep in mind**
>
> Reminders arrive with the app closed too, as a system notification “A reminder from ConsoleCrypt” without the note text: the notification centre is not encrypted. The system holds up to 64 nearest reminders of the unlocked profile; signing out of the profile removes them. On Android the time may drift by a few minutes (battery saving); on Linux reminders work only while the app is open.

![Notes about the SSH host of the active tab: an overdue task, a tagged note and the host’s shared notes; all data is demo data.](../assets/guide/notes-object-en.png)

Notes about the SSH host of the active tab: an overdue task, a tagged note and the host’s shared notes; all data is demo data.

![The Tasks tab: overdue first, each task with its due time, reminder and attachment.](../assets/guide/notes-tasks-en.png)

The Tasks tab: overdue first, each task with its due time, reminder and attachment.

![A task with Markdown, a tag, a due time and a reminder, with Save and the “Saved” status.](../assets/guide/notes-editor-en.png)

A task with Markdown, a tag, a due time and a reminder, with Save and the “Saved” status.

![Edited text: the status reads “Unsaved changes” until the autosave or Save.](../assets/guide/notes-editor-save-en.png)

Edited text: the status reads “Unsaved changes” until the autosave or Save.

![The note count on a host card opens its notes without connecting.](../assets/guide/notes-host-en.png)

The note count on a host card opens its notes without connecting.

![The “Not linked” filter: a note of the removed host old-db-1 and “Attach to…”.](../assets/guide/notes-not-linked-en.png)

The “Not linked” filter: a note of the removed host old-db-1 and “Attach to…”.

![A note’s menu: pin, remind in an hour, detach from the object and delete.](../assets/guide/notes-menu-en.png)

A note’s menu: pin, remind in an hour, detach from the object and delete.

<a name="automation"></a>

## 33. Ansible automation

Build an Ansible project from playbooks and roles in the library. Choose a runner and review targets and changes before running.

1. Open Automation → Library. Create a project, import a Git repository, or choose a .ccproject archive exported from ConsoleCrypt. For an encrypted archive, enter the password used at export.

2. In Settings → Inventory sources, choose ConsoleCrypt hosts, an inventory file (YAML or INI), or Hybrid to combine both sources.

3. Open Job settings, choose the targets and check or apply, then validate the parameters. Open Jobs for status and results.

4. In Settings → Automation runners, select a local environment or SSH host. Local runners use WSL2 on Windows and local Python on Linux and supported Macs.

5. On a phone, use a reachable remote Runner. For schedules that continue after the app closes, connect a persistent server Runner and create a schedule on the Schedules tab.

6. In Library, the header groups the run, import and project settings actions. After starting a playbook, open Jobs to check the result, or open Schedules to set up a recurring run.

**In this chapter** [Targets and run mode](#automation-automation-targets) · [Library projects](#automation-projects) · [Installing the ConsoleCrypt agent for automation](#automation-runner-install) · [Connecting a runner from another device](#automation-runner-sync) · [Checking a job after a disconnect](#automation-background-jobs) · [Ansible editor](#automation-editor)

<a id="automation-automation-targets"></a>

### Targets and run mode

In Job settings, select a Runner and a playbook. Select individual hosts or add hosts from a folder to include its nested groups. Use Hosts from INI/YAML for an external inventory. Select check or apply before validating the parameters. After a successful check, choose Apply in the result pane and confirm the parameters. If a submission loses its reply, check Jobs first.

![Targets and run mode](../assets/guide/automation-targets-en.png)

Targets and run mode

<a id="automation-projects"></a>

### Library projects

Click **+** beside the open project's name and choose **New project**. Name and save it. This also works when viewing a read-only project. If the editor prompts you about unsaved changes, resolve them before switching.

If a project appears with metadata only after a move, open a local folder or recover its files from Git or a .ccproject archive. For a read error, check access and retry. Missing files on this device do not mean the original project is empty.

To clear a stale entry, open the project's context menu or choose **Remove from library** on its card. Verify the name before confirming. The folder and job history remain intact. Removing a host agent is a separate action.

![New project appears alongside the playbook, role and file actions.](../assets/guide/library-new-en.png)

New project appears alongside the playbook, role and file actions.

![Only metadata is available for Edge. Open a folder or remove the entry.](../assets/guide/library-missing-en.png)

Only metadata is available for Edge. Open a folder or remove the entry.

<a id="automation-runner-install"></a>

### Installing the ConsoleCrypt agent for automation

On desktop, open **Automation → Settings → Automation runners**. Add a runner, select the ConsoleCrypt agent for Linux and a saved SSH host. Check the name, address and account, then check the agent on the host. SSH sessions and automation are separate components.

If the automation role is missing, choose **Install the ConsoleCrypt agent for automation**. Wait for the system checks and installation. Ubuntu 24.04 may offer a separate AppArmor profile for bubblewrap. Review the prompt first because the change also affects other users on the server.

If installation was interrupted, check the host again. For a checksum mismatch, identify which verification step failed. Keep package verification enabled. For support, record the step and error code without passwords or keys.

The code `dependency_files_digest` means installation stopped during the dependency file check. First verify the desktop client version and the package selected for the host. This code alone cannot tell you whether PyPI is reachable.

![Noble already supports SSH sessions. Ansible still needs the automation component.](../assets/guide/agent-install-en.png)

Noble already supports SSH sessions. Ansible still needs the automation component.

<a id="automation-runner-sync"></a>

### Connecting a runner from another device

1. Sync the personal vault on both devices. In Automation runners, look under **From other devices**. The encrypted list carries the name, runner type and SSH host reference. It excludes passwords, keys and execution permissions.

2. Choose **Check via SSH**. Verify that the new device can reach the same host. If no entry appears, select the saved SSH host manually and check the agent. If several instances are found, select the intended ID.

3. For a verified running agent, choose **Add to runner list**. This saves the connection without reinstalling, even if an update is available. If the service is stopped or needs repair, resolve that first and check again. The same host and instance cannot be added twice.

**Update automation** changes server software and can interrupt active jobs. Let jobs finish first. An in-place upgrade keeps the runner ID, job history and schedules. Check the agent again afterwards.

![Adding saves a connection. Updating changes the component on the host.](../assets/guide/agent-existing-en.png)

Adding saves a connection. Updating changes the component on the host.

<a id="automation-background-jobs"></a>

### Checking a job after a disconnect

For background work, select a service runner. Verify the project, playbook and targets. Run check first. Confirm apply separately to make changes. Use **Schedules** with an available service runner for recurring jobs.

The service agent continues an accepted job while the client is closed. Reconnect, open **Jobs**, find the playbook and start time, and open the output and details. Check per-host results and the exit code. **Retry** on the fixed bottom bar refreshes the list. Check the original outcome before starting another job.

![The history shows successful, failed and cancelled jobs. The action bar stays in place while you scroll.](../assets/guide/agent-jobs-en.png)

The history shows successful, failed and cancelled jobs. The action bar stays in place while you scroll.

<a id="automation-editor"></a>

### Ansible editor

In the Library, open a project and select a playbook and variables file in the tree on the left. Switch tabs or use the minimap, project search, command palette and editor shortcuts. The right panel includes editor commands and Ansible actions. Save, select **Validate and run**, then check the runner and targets.

![A playbook and variables in separate Library tabs.](../assets/guide/automation-editor-en.png)

A playbook and variables in separate Library tabs.

> **Keep in mind**
>
> Project settings sync shares encrypted settings and references among the profile’s devices. Use Git or an encrypted .ccproject archive for the project files. Check Runner and target availability on the second device.

![Choose a project and playbook in the Library, then select Validate and run.](../assets/guide/automation-library-en.png)

Choose a project and playbook in the Library, then select Validate and run.

![In Job settings, select a Runner and targets, then choose Validate project and targets.](../assets/guide/automation-run-en.png)

In Job settings, select a Runner and targets, then choose Validate project and targets.

<a name="terminal-only"></a>

## 34. Terminal Only

Open a separate window with a local shell and put the tabs on the left or at the top.

1. Windows: open ConsoleCrypt Terminal from Start or run ConsoleCrypt Terminal.cmd from the portable ZIP. macOS: open ConsoleCrypt Terminal through Finder or Spotlight. Linux: choose ConsoleCrypt Terminal from the application menu or run consolecrypt --terminal-only.

2. Choose + or press Ctrl+K (⌘K on macOS) to open the palette and select an installed shell. The terminal toolbar controls tab placement.

3. Open new window appears below the available shells. The magnifier searches the active pane.

**In this chapter** [Split the active terminal](#terminal-only-workspace-terminal-panes)

<a id="terminal-only-workspace-terminal-panes"></a>

### Split the active terminal

On desktop, open a session in ConsoleCrypt or ConsoleCrypt Terminal. Click a pane and choose Split right or Split down in the toolbar. A new session takes half of the selected pane. Each tab supports up to nine panes.

Drag a divider to resize. On Mac, use ⌘[ and ⌘] to split, and ⌘W to close the active pane. On Windows and Linux use Ctrl with the same keys. Each split pane has its own close button and a scrollbar below it.

![Split the active terminal](../assets/guide/workspace-terminal-panes-en.png)

Split the active terminal

[Install the apps on macOS](#first-start-macos-install)

<a name="teams"></a>

## 35. Teams

A team is a vault shared by several accounts on the same server. All members see its hosts, groups, credentials and snippets; roles decide who may change them. Team names, settings and resources are end-to-end encrypted: the server only sees who is a member. Teams are available in a synced profile (public sync.consolecrypt.dev supports them); a local profile has no Teams section.

| Server limit | Default |
| --- | --- |
| Teams per account | 50 (CC\_MAX\_TEAMS\_PER\_ACCOUNT) |
| Members per team | 200 (CC\_MAX\_TEAM\_MEMBERS) |
| Invitation lifetime | 7 days |
| Invitations per team | at most 20 per hour |

1. Open “Settings → Teams”. It lists your teams with your role and the member count, incoming invitations and the “Create team” and Refresh buttons. Click a team to open its window.

2. “Create team”: set a name, a description and a colour from the palette or “Custom…”. The creator becomes the owner, and the team appears on all your devices after they unlock. If the server requires a verified email, verify your address first.

3. On “Members”, choose “Invite member”: enter the email, the role and, optionally, a note. The note is not encrypted — the server can read it. The server does not reveal whether such an account exists; only an account with a verified address gets the invitation and the email, and the email is sent only if the server has mail configured. An invitation is valid for 7 days; pending invitations can be cancelled.

4. The invitee sees the invitation in “Settings → Teams” and chooses Accept (or Decline). A code of 6 groups of 5 digits appears — read it to the admin in person, by phone or in a messenger. The code covers that admin’s key: the team opens only if that admin adds you; a team the server made up is not opened and shows “The team is paused”.

5. The admin’s team window shows “… accepted the invitation” with “Compare code”. Compare every group with your colleague’s screen, tick the confirmation and choose “Add to team”. If the codes differ, choose “Codes don’t match”: nobody is added and the invitation is rejected. The team key goes only to the member keys the code on your screen was computed from: if the server reports other keys or another role after the check, adding fails with “Verification codes do not match” — open the request and compare the code again.

6. Roles: there is one Owner, who can appoint admins and hand over ownership (“Make owner”). An Admin invites editors and viewers, changes their roles, removes members and edits settings. An Editor changes resources; a Viewer only views and connects, and their team is marked “Read only” in lists.

7. In Hosts, the sidebar shows Personal and each team with its colour and host count; team hosts carry a coloured label in lists. In a team section, “New team group” creates a group inside the team: everything created in a team group belongs to the team.

8. A host’s “…” menu offers “Copy to team…” and “Move to team…” (into teams you can edit), and “Move to personal” for a team host. The credentials the host needs are copied along. Terminal tabs of team hosts carry a stripe in the team colour. Only the team owner can take a host out of the team (to personal or another team); other members can copy it. When the same key is already in the vault the host goes to, that key is used instead of another copy. Team credentials carry the team label in the list.

9. The team’s Settings tab holds the name, description, colour and policies. “Mark new Kubernetes contexts and databases as production” makes the team’s new connections production right away. “Never send these resources to AI assistants” keeps team resources out of AI context. “Ask before running risky commands” runs snippet and AI commands on team hosts only after ticking “I checked this command…”, even read-only ones; text you type into the terminal yourself is not checked. Owners and admins change settings; everyone else sees them read-only.

10. “My colour for this team” changes the colour on your devices only. “Leave team” is available to everyone except the owner (hand over ownership first). “Rotate key” issues a new key generation manually; the generation number is shown at the bottom of the tab.

11. When a member leaves or is removed, the team key is rotated: new resources are encrypted with the next key generation and the former member cannot read them. If a rotation is still due, admins see a badge and a warning with “Rotate key”. The History tab shows the signed log: who added, removed or promoted whom, handed over ownership or rotated the key, and when.

> **Keep in mind**
>
> Every membership change is signed by an admin, and every client verifies the whole log itself. If the server shows a member nobody signed, or an older membership, the team is paused read-only with a warning and no keys are handed out. The app also remembers the team key: if the server hands out another key for the same epoch, or a new key that does not chain back to the previous one, the team is paused too. The owner or an admin signs the team key’s fingerprint, and a new member opens the team only if the key matches it. A removed member keeps only what they had already downloaded. The “Clear copied secrets after” policy shortens how long a team credential’s password stays in the clipboard; it never extends the local Security setting.

![“Settings → Teams”: an incoming invitation with a note and two teams with your role and member count; all addresses are demo addresses.](../assets/guide/teams-settings-en.png)

“Settings → Teams”: an incoming invitation with a note and two teams with your role and member count; all addresses are demo addresses.

![Creating a team: name, description and colour.](../assets/guide/teams-create-en.png)

Creating a team: name, description and colour.

![The Members tab: a join request with “Compare code”, member roles and a sent invitation.](../assets/guide/teams-members-en.png)

The Members tab: a join request with “Compare code”, member roles and a sent invitation.

![Inviting a member: email, role and a note the server can read.](../assets/guide/teams-invite-en.png)

Inviting a member: email, role and a note the server can read.

![The invitee accepted: the 6-group code to compare with the admin (a demo code).](../assets/guide/teams-join-code-en.png)

The invitee accepted: the 6-group code to compare with the admin (a demo code).

![The admin compares the same code, ticks the match and adds the member.](../assets/guide/teams-compare-en.png)

The admin compares the same code, ticks the match and adds the member.

![The Settings tab: the team’s name, description, colour and policies.](../assets/guide/teams-policies-en.png)

The Settings tab: the team’s name, description, colour and policies.

![The History tab: the signed log of additions, a role change, a removal and a key rotation.](../assets/guide/teams-history-en.png)

The History tab: the signed log of additions, a role change, a removal and a key rotation.

![Hosts: Personal and team sections in their colours, with team labels on hosts.](../assets/guide/teams-hosts-en.png)

Hosts: Personal and team sections in their colours, with team labels on hosts.

![A team section: only its groups and hosts, with “New team group”.](../assets/guide/teams-hosts-section-en.png)

A team section: only its groups and hosts, with “New team group”.

![A personal host’s menu: “Copy to team…” and “Move to team…”.](../assets/guide/teams-host-menu-en.png)

A personal host’s menu: “Copy to team…” and “Move to team…”.

![Terminal tabs of team hosts carry stripes in the team colours.](../assets/guide/teams-terminal-en.png)

Terminal tabs of team hosts carry stripes in the team colours.

![The “Ask before running risky commands” policy: even a harmless snippet on a team host needs the tick.](../assets/guide/teams-run-confirm-en.png)

The “Ask before running risky commands” policy: even a harmless snippet on a team host needs the tick.

<a name="sharing-start"></a>

## 36. Sharing: getting started

Share individual items with verified devices of people on the same server. Your private vault and its key are not shared.

1. Open “Sharing”. “Shared by me” and “Available to me” list created and received items. If unavailable, check server support and configuration.

2. The “Access on another device” card groups adding this device and confirming another. “Device requests” and “More actions” are below; the item-list tabs stay above the card.

3. Choose “Share…” in a host or snippet menu. Review the data: a host is shared without private credentials; pay particular attention to notes.

4. Find your colleague’s devices by email and tick “Give access to this device”: the device’s keys are pinned on your device as “Chosen (not verified)”. The email address and the server’s device list do not prove the keys on their own.

5. Choose Verify next to the device. The “Safety number” tab shows 12 groups of digits computed from both devices’ keys; your colleague opens the same check for your device and reads their number out by phone or in person, and you type it — pasting is disabled. In person, scan the colleague’s “QR code” or enter its text. Once it matches, the status becomes “Verified” with the date.

6. If the server later reports other keys for a known device, it is marked “Keys changed” and gets no new access until verified again. Secrets, Kubernetes contexts and database connections go only to verified devices by default — the “Sharing: verified recipients only” setting in “Settings → Vault” (it can also require verification for hosts, groups and snippets). It applies to new access and new devices; existing recipients keep theirs.

7. Keep “Read” for viewing, or explicitly choose “Edit”. Check recipients and publish. In “Verify and accept”, the recipient sees the owner and may verify them the same way; an item from an unverified owner is marked “Owner not verified” and its hosts never connect automatically. A one-time list shows the recipients of secrets, Kubernetes contexts and databases worth verifying.

> **Keep in mind**
>
> Availability depends on a compatible server, verified email and device trust. Sharing, groups, secrets and verified enrollment of a colleague’s new devices are enabled on public sync.consolecrypt.dev. Each item is published only through an explicit action by its owner. On your own server sharing is off by default; the flags are described in “Your own server: features, flags and limits”.

![Sharing: the device card, “My device key fingerprint” and received items marked “Owner not verified”.](../assets/guide/sharing-main-en.png)

Sharing: the device card, “My device key fingerprint” and received items marked “Owner not verified”.

![The colleague’s device is chosen: “Chosen (not verified)”, the Verify button and the key fingerprint; demo data.](../assets/guide/sharing-recipient-en.png)

The colleague’s device is chosen: “Chosen (not verified)”, the Verify button and the key fingerprint; demo data.

![Verifying the colleague’s device: the 12-group safety number and the number typed as the colleague reads it; demo digits.](../assets/guide/sharing-verify-en.png)

Verifying the colleague’s device: the 12-group safety number and the number typed as the colleague reads it; demo digits.

![Selecting Reader or Editor access.](../assets/guide/sharing-roles-en.png)

Selecting Reader or Editor access.

![“Sharing: verified recipients only” in the Vault card: secrets, Kubernetes contexts and databases are on by default.](../assets/guide/sharing-policy-en.png)

“Sharing: verified recipients only” in the Vault card: secrets, Kubernetes contexts and databases are on by default.

![The one-time list of secret recipients worth verifying and the “Owner not verified” mark.](../assets/guide/sharing-verify-banner-en.png)

The one-time list of secret recipients worth verifying and the “Owner not verified” mark.

<a name="sharing-items"></a>

## 37. Shared hosts, groups and secrets

Each item has its own access rights. A group does not automatically grant access to all its children.

1. For a received host, create a private copy and assign your own credential. A new address or port needs a separate check, including its jump-host chain.

2. When publishing a group, explicitly select references to items already shared independently. Inaccessible children remain locked for the recipient; adding a private host to a group does not publish it.

3. Publish a secret separately from the credential card, with an explicit warning. The main password or key and an SSH-key passphrase are separate items; the masked preview reveals no value.

4. The recipient explicitly reveals or copies the secret after a fresh access check. Revealing is time-limited; locking, switching profiles and closing the dialog remove the revealed value.

> **Keep in mind**
>
> Reader permits viewing and saving accessible data, including a separately shared secret. It cannot prevent copying data that has already been read. Secrets are not put into ordinary host JSON, snippets or AI context.

![The separate secret-publishing dialog: the value is masked and consent has not been given.](../assets/guide/sharing-secret-en.png)

The separate secret-publishing dialog: the value is masked and consent has not been given.

![“Verify and accept”: the owner, their device, the key status and the Verify button; demo data.](../assets/guide/share-accept-en.png)

“Verify and accept”: the owner, their device, the key status and the Verify button; demo data.

<a name="databases-sharing"></a>

## 38. Shared database connections

A saved database connection can be shared with a colleague’s verified device, just like a host or a Kubernetes context. It needs sync server with the feature enabled; sync.consolecrypt.dev has it on. With an older server the action is hidden. On your own server the CC\_SHARED\_DB\_CONNECTIONS\_ENABLED flag turns it on (see “Your own server: features, flags and limits”).

1. In Databases, open the connection’s “…” menu and choose “Sharing”. “What will be shared” lists everything the colleague receives: the name, engine, address, port, database, user, route type and production marker. The TLS mode and limits are shared too.

2. Groups, query history, AI settings and session permissions are never shared. The password and client key are sent only with “Include the saved password and client key” ticked, and only if the server supports shared secrets.

3. A route through an SSH host, jump profile, proxy or tunnel is not shared: the recipient picks their own. A Kubernetes forward keeps its namespace and workload while the recipient picks the context; a Docker forward keeps the container name while the recipient picks the engine. Such a connection cannot be saved as direct.

4. Find your colleague’s devices by email, compare the device code through an independent channel, choose the role and select Share. Your own other devices are not picked as recipients: they get shared items through a verified device enrollment, and a device the server presents as yours is refused.

5. For the recipient, the connection appears at the top of Databases under “Shared connections” with a “Shared” badge; your own published ones say “Shared by you”. “Verify and accept” confirms the owner, and “Details” opens saving a personal copy, members and revoking access. The password and client key are imported into the copy only when explicitly ticked.

6. A copy of a production connection stays a production connection and opens read-only. Connections can be added to shared groups.

7. Like secrets and Kubernetes contexts, database connections go only to verified colleague devices by default: choose Verify first and compare the safety number (see “Sharing: getting started”).

8. SQLite and Cassandra / ScyllaDB connections cannot be shared with colleagues: they have no Sharing item. Between your own devices, Cassandra / ScyllaDB and SQLite-through-a-host connections sync after “Sync with the vault”.

> **Keep in mind**
>
> Revoking access does not invalidate a password that has already been copied; change it on the database server.

![Shared connections: received ones marked “Shared”, your own “Shared by you”, and an invitation awaiting verification.](../assets/guide/db-shared-en.png)

Shared connections: received ones marked “Shared”, your own “Shared by you”, and an invitation awaiting verification.

![Sharing a connection: what the colleague receives; the route is not shared, and the password only when ticked.](../assets/guide/db-share-en.png)

Sharing a connection: what the colleague receives; the route is not shared, and the password only when ticked.

<a name="shared-notes"></a>

## 39. Shared notes on shared objects

A shared host, database connection or Kubernetes context has shared notes that every member sees. This needs sync server with shared notes enabled by the administrator (CC\_SHARED\_NOTES\_ENABLED). An object holds up to 500 notes of up to 288 KiB each, encrypted.

1. Open the shared object and the Notes tool on the Object tab. Below your personal notes, a “Shared notes” block appears; its “+” creates a shared note.

2. Any member can write. Only the author edits a note; the author or the object’s owner deletes it. Each note shows its author: You, Owner or Member.

3. A note about a Docker container of a shared SSH host or a resource of a shared Kubernetes context shows only with that container or resource.

4. Until the owner has opened the notes panel for the object once, members see a waiting message. After a member is removed, the owner’s device moves the notes to a new key the next time the panel opens.

5. Publishing an item or saving a personal copy records a link to the original. If the link is missing, publish the item or save a copy again.

> **Keep in mind**
>
> The owner’s device issues and signs the shared-notes key, and the author’s device signs every note: the server can neither read the text, substitute the key nor pass someone else’s note off as yours.

![The Shared notes block of a shared host: a member’s note and your own note with its delete button.](../assets/guide/notes-object-en.png)

The Shared notes block of a shared host: a member’s note and your own note with its delete button.

<a name="sharing-devices"></a>

## 40. A colleague’s new personal devices

A grant applies only to new devices belonging to an already verified colleague. It does not invite other people or elevate permissions.

1. The item owner opens “New personal devices” and chooses the colleague’s verified anchor device, role ceiling, expiry and admission limit. Manual approval is the default; Automatic must be explicitly enabled.

2. Forward the public grant package to the new device. Choose “Add this device” in the “Access on another device” card: it inspects the package and creates a request with Reader as the default.

3. On the colleague’s already verified device, choose “Confirm another device”, open the package and type the code (6 groups of 5 digits) from the new device’s screen — at this step the code is neither shown nor filled in. Then return the endorsed package; when continuing the enrollment, the new device likewise types the code shown on the confirming device.

4. The new device continues enrollment and responds to the key-possession challenge through “Device requests”. In Manual mode, the owner approves the request; Automatic acts only within the pre-authorized limits.

> **Keep in mind**
>
> Completing the workflow requires the owner to be online with an unlocked vault. Both modes require full code verification; importing a package alone grants no access. Public packages contain public keys and signatures, not recovery words or private keys. On your own server the CC\_SHARING\_OWNER\_ONLINE\_ENROLLMENT\_ENABLED flag turns this on.

![Configuring a new-device grant: Manual approval remains the initial choice.](../assets/guide/enrollment-owner-en.png)

Configuring a new-device grant: Manual approval remains the initial choice.

![“Confirm another device”: the code is typed from the other device’s screen; pasting and autofill are off; demo data.](../assets/guide/enrollment-endorse-en.png)

“Confirm another device”: the code is typed from the other device’s screen; pasting and autofill are off; demo data.

<a name="sharing-revoke"></a>

## 41. Revocation, queues and trust recovery

The owner manages participants. An editor changes content; participant access remains under the owner’s control.

1. Open an item’s access management and revoke the appropriate device. The key changes for future data; previously read copies remain with the recipient.

2. Revoke the new-device grant to stop future admissions. Devices already admitted must be revoked separately.

3. Check the outgoing queue: pending signed changes can be retried explicitly. Removing a queued operation does not undo a change already published.

4. When warned about stale state, use explicit trust recovery with the owner and the saved public package. Do not delete system keys to bypass the check.

5. Only the owner can delete a shared item: “Delete shared item” removes recipients’ access at once. For 30 days it can be restored from “Shared by me” → “Recently deleted” → “Restore”. A restored item is shared again with the same people except those who left, and they accept it again.

6. A recipient can leave with “Leave share” on the item or on an incoming invitation. The item stops arriving on all of their devices, saved personal copies stay, and the owner sees who left.

7. A shared entry that cannot be read is hidden, and a warning above the list says how many entries were skipped; the other items show as usual.

> **Keep in mind**
>
> Revoking access leaves previously saved copies with the recipient. If a secret may have leaked, rotate the password or SSH key on the target server. Restore and Leave appear when the sync server supports them.

![Recently deleted: shared items can be restored for 30 days.](../assets/guide/sharing-deleted-en.png)

Recently deleted: shared items can be restored for 30 days.

![“Manage access”: a colleague’s verified device and its role; future changes are encrypted with a new key.](../assets/guide/share-access-en.png)

“Manage access”: a colleague’s verified device and its role; future changes are encrypted with a new key.

<a name="settings-overview"></a>

## 42. Settings: what is where

Settings open from the sidebar or with ⌘, / Ctrl+,. It is one scrolling page of cards; some cards appear only where the feature is available. Appearance, terminal, shortcut and editor preferences stay on the device, while vault data lives in the encrypted profile.

| Card | What it holds |
| --- | --- |
| Profiles | The profile list, “Add profile”, renaming and removing from this device. |
| Account &amp; sync (or Sync for a local profile) | Server, sign-in method, account, device; changing the account password, disconnecting, signing out. A local profile offers enabling sync. |
| Vault | Auto-lock, device unlock, confirming actions with biometrics, “Sharing: verified recipients only”, changing the passphrase, a new Recovery Kit, backups, “Lock now”. |
| Teams | The profile’s teams and invitations; only on a server with teams. |
| Appearance | Theme, glass effect, text size, colours, sidebar and right panel, language, opening the last profile. |
| Security | Clipboard clearing (on Android, also in the background) and screenshot and screen-recording protection. |
| Local AI and AI providers | The built-in model (where available), providers, default privacy. |
| Terminal | Command history, font size and family, colour theme, tab subtitle, scrollback. |
| Keyboard shortcuts and SFTP | Remapping shortcuts and the default editor — on computers. |
| Command line | “Install CLI commands”: the consolecrypt-cli terminal command — on computers. |
| Updates and About | Update checks, version, author and licences. |

1. Click a settings section title to collapse or expand it. Settings and entered values stay intact, and each section folds independently.

2. Cards follow the order of the table. The chapters of this guide describe each one: “Vault, recovery and biometrics”, “Teams”, “Colors, text size and glass effects”, “Screenshots and screen protection”, “AI chat”, “Terminal”, “Keyboard shortcuts”, “Client updates”.

3. Terminal scrollback stays on this device and never syncs. The Remote desktop card appears on phones only.

**In this chapter** [Find a setting](#settings-overview-workspace-settings-search) · [Open the project links](#settings-overview-workspace-about)

<a id="settings-overview-workspace-settings-search"></a>

### Find a setting

Open Settings. On Mac you can press Command + comma. Type part of a name in Search settings, for example “font”. Each result shows its section so you can distinguish Terminal from Editor. Click a result or use the arrow keys and Enter.

The matching section opens and scrolls to the control. In standalone Terminal the search also covers the other settings tabs. Search for “background transparency” to adjust the terminal background up to 75% while keeping text opaque.

![Find a setting](../assets/guide/workspace-settings-search-en.png)

Find a setting

<a id="settings-overview-workspace-about"></a>

### Open the project links

In Settings, open About. Follow the links to the website, client source code or Telegram channel, or click the author’s email address to open your mail app.

Synced profiles also show the source code link supplied by their sync server, when available.

![Open the project links](../assets/guide/workspace-about-en.png)

Open the project links

![The top of Settings: profiles, account and sync, the vault.](../assets/guide/settings-overview-en.png)

The top of Settings: profiles, account and sync, the vault.

![Terminal: command history, font, colour theme, tab subtitle and scrollback.](../assets/guide/terminal-settings-en.png)

Terminal: command history, font, colour theme, tab subtitle and scrollback.

![Security and AI providers: clipboard clearing, local and remote providers, default privacy.](../assets/guide/ai-providers-en.png)

Security and AI providers: clipboard clearing, local and remote providers, default privacy.

<a name="cli"></a>

## 43. Command line: consolecrypt-cli

consolecrypt-cli is the ConsoleCrypt command-line client. It ships with the macOS, Windows and Linux installers and works with the same profiles as the app.

1. Install CLI commands in Settings → CLI utility. Windows adds the app’s bin directory to the user PATH. The link is /usr/local/bin/consolecrypt-cli on macOS and ~/.local/bin/consolecrypt-cli on Linux.

2. Open a new terminal window and run consolecrypt-cli --help. There are commands for profiles, hosts, credentials, SSH (interactive or one command after --), tunnels, SFTP, sync, devices, backups and AI; flags --profile, --json and --offline.

3. The command asks for the passphrase and other secrets itself; scripts can pass them in environment variables (CC\_PASSPHRASE and the others in docs/public/CLI.md). “Remove CLI commands” removes only what ConsoleCrypt created.

**In this chapter** [Install and update the cc-cli skill](#cli-skill) · [Temporary access to selected hosts](#cli-access)

<a id="cli-skill"></a>

### Install and update the cc-cli skill

Open **Settings → CLI utility** and check the command path and version. If an update is available, reinstall the CLI and open a new terminal. Compare `consolecrypt-cli --version` with the full version in **About**.

Open **Agent skill · cc-cli**, select a client and install or update the skill. The bundled guide includes the app build number. Update an installed copy separately. If you edited SKILL.md, compare it with `consolecrypt-cli skill show` and preserve your edits.

![The list identifies older installed skills. Selecting a client grants no server access.](../assets/guide/cli-skill-en.png)

The list identifies older installed skills. Selecting a client grants no server access.

<a id="cli-access"></a>

### Temporary access to selected hosts

Open **CLI access** on the desktop sidebar. You can start without an open terminal tab. Search by name, address or group. Check the final host list, especially after adding a folder with subgroups. For new hosts, first verify the SSH host keys along the connection path.

For diagnostics, start with read access for 15 minutes. Choose the minimum permissions for each host. Read covers metrics and logs. Write adds notes and reviewed files. Execute enables actions subject to further approval. Limited access authorizes an exact command and arguments.

Check the expiry time, up to 12 hours. Keep the public run ID for looking up results. Revoke the profile when finished. Expiry does not cancel work already started.

![Check the selected host, permission level and duration before granting access.](../assets/guide/cli-grant-en.png)

Check the selected host, permission level and duration before granting access.

[consolecrypt-cli commands and flags ↗](../docs/public/en/CLI.md)

> **Keep in mind**
>
> Phones have no command line. When ~/.local/bin is not on PATH on Linux, the section says so; add it in your shell settings.

![Check the installed CLI path and build number.](../assets/guide/settings-cli-en.png)

Check the installed CLI path and build number.

<a name="appearance"></a>

## 44. Colors, text size and glass effects

Appearance preferences are stored on this device. Interface text size and terminal font size are adjusted separately.

1. In “Settings → Appearance”, choose System, Light or Dark and decrease or increase text scale relative to the 100% baseline.

2. Set accent and background using the spectrum or a color value; reset restores the original theme. The terminal section controls its font, size and scrollback buffer.

3. Choose a terminal preset or “Customize / import…”. ConsoleCrypt JSON and iTerm color presets are supported; background, text, cursor, selection and ANSI colors can be adjusted individually.

4. Choose Clear, Default, Tinted or Solid glass. If effects are simplified, check the performance message and system transparency settings.

5. Drop-down lists across the app use the same glass style with compact type. Menus, tooltips and dialogs take the background colour you choose.

**In this chapter** [Group sidebar sections into folders](#appearance-sidebar-folders)

<a id="appearance-sidebar-folders"></a>

### Group sidebar sections into folders

Open Customize sidebar from the command palette. Select New folder, name it and pick an icon. For each section, select Move to folder and choose the folder you created. For example, put Docker and Kubernetes under “Containers”. Select the group heading in the sidebar to collapse or expand it.

Choose Outside folders to return a section to the top level. Section visibility is a separate setting. When the profile uses a sync server, its folder layout and section assignments carry over to other devices using the same profile.

![Docker and Kubernetes share a Containers folder. Its contents are visible in the sidebar settings.](../assets/guide/sidebar-section-folders-en.png)

Docker and Kubernetes share a Containers folder. Its contents are visible in the sidebar settings.

> **Keep in mind**
>
> Security dialogs stay opaque. System transparency reduction and performance mode can limit glass effects; terminal palette selection is independent of the interface.

![Theme, scale and glass settings in the demo interface.](../assets/guide/appearance-en.png)

Theme, scale and glass settings in the demo interface.

<a name="right-panel"></a>

## 45. Right panel: bubbles or one workspace

Snippets, notes, AI and port forwards are in the right-side tool panel. Choose its behavior in appearance settings.

1. Bubbles opens the tool as a separate floating card. The close button dismisses it.

2. Unified panel expands a shared workspace on the right. On a wide display, resize it and continue using the terminal alongside it.

3. When finished with a tool, close it and click inside the active terminal to resume typing. This returns input to the SSH session after using the palette or right-panel fields.

4. Switch between the snippet, AI and port-forward icons. The forwards panel lists running Kubernetes and Docker forwards together and opens by itself when a new one starts. On a narrow screen, the tool opens over the workspace so its controls remain usable.

![The two right-panel modes in settings.](../assets/guide/panel-mode-settings-en.png)

The two right-panel modes in settings.

![The expanded snippets panel alongside a demo terminal.](../assets/guide/workspace-snippets-expanded-en.png)

The expanded snippets panel alongside a demo terminal.

![The expanded AI panel alongside a demo terminal.](../assets/guide/workspace-ai-expanded-en.png)

The expanded AI panel alongside a demo terminal.

<a name="screenshots"></a>

## 46. Screenshots, screen protection and clipboard

Whether an app can block screen capture depends on the OS. Capture preferences are local to the current device. Copied secrets stay out of clipboard history and are removed after a timeout.

| Platform | Behavior |
| --- | --- |
| Android | Enable “Allow screenshots” in security settings. Capture is blocked by default; the toggle also affects recording and recent-app previews. |
| macOS | Screenshots are allowed. Modern macOS does not provide a reliable way for an app to block all screenshots and recording; there is no working block toggle. |
| iOS | There is no universal screenshot block. An app-switcher cover protects the preview when backgrounded; physical-iPhone checks remain separate. |
| Windows | “Settings → Security → Hide window from screen capture”: Never, While secrets are shown (default) or Always. While a password, key or recovery words are shown, the window stays out of screenshots, recordings and screen sharing. |

1. In the same section, “Clear clipboard” sets when a copied secret is removed from the clipboard: from 30 seconds (the default) to 1 day. A team policy can only shorten it. Clearing also completes after an app restart and never touches what you copied later in other apps.

2. Secrets — passwords, keys, revealed Kubernetes Secret and Docker environment values, sensitive database cells, recovery words — are copied in a protected way: they stay out of the Windows clipboard history and cloud clipboard (Win+V), are not sent to iPhone or iPad through Universal Clipboard, are marked as secret for clipboard managers and, on Linux, never land in the middle-click selection. Closing the window (Windows) or quitting the app (macOS, Linux) removes the secret.

3. Terminal and log selections and query results also stay out of clipboard history and other devices but are not removed by the timer; a selection that looks like a secret (password=…, a token, a private key) is copied as a secret. If the protected clipboard is unavailable, the app says “Couldn’t copy securely” and copies nothing.

4. Android does not let a background app read the clipboard, so “Clear the clipboard in the background even if the secret can’t be verified” (on by default) clears it at the deadline without a check, which may also erase text you copied in another app meanwhile. With it off, the secret stays until you return to ConsoleCrypt. In battery saver, the clear may come up to about 10 minutes later.

> **Keep in mind**
>
> Do not capture revealed secrets or your Recovery Kit. Every image in this guide uses demo data. An app that read the clipboard before it was cleared, or a clipboard manager that ignores the hints, may have kept the secret.

![Android: the clipboard clearing time, clearing in the background and screenshot permission in the demo interface; this shows the UI, not enforcement on a physical phone.](../assets/guide/mobile-screen-capture-en.png)

Android: the clipboard clearing time, clearing in the background and screenshot permission in the demo interface; this shows the UI, not enforcement on a physical phone.

![“Clear clipboard”: from 30 seconds to 1 day after copying a secret.](../assets/guide/clipboard-settings-en.png)

“Clear clipboard”: from 30 seconds to 1 day after copying a secret.

![The macOS security section: the clipboard clearing time and the OS limitation.](../assets/guide/security-settings-en.png)

The macOS security section: the clipboard clearing time and the OS limitation.

![Windows: “Hide window from screen capture” — Never, While secrets are shown or Always.](../assets/guide/security-settings-windows-en.png)

Windows: “Hide window from screen capture” — Never, While secrets are shown or Always.

<a name="backups"></a>

## 47. Backups and restore

Sync does not replace a backup. Keep the encrypted file apart from your device and the Recovery Kit apart from that file.

1. In “Backups”, export the vault as a .ccbackup file. On a computer, configure a folder and automatic-backup schedule; mobile capabilities depend on the system file picker.

2. To restore, choose the file from the welcome screen or backup section. Review its information first.

3. Unlock the backup with its passphrase, or with the Recovery Kit and a new passphrase. Restoring creates a new local profile on this device; existing profiles are not touched. To sync the data again, enable sync in that profile.

> **Keep in mind**
>
> When moving to another server, keep the original profile until you verify the restore. Editor and appearance preferences and terminal scrollback do not become synced vault data.

![Encrypted backups and scheduling in the demo client.](../assets/guide/backups-en.png)

Encrypted backups and scheduling in the demo client.

![Restoring from the welcome screen: a .ccbackup file opens into a new local profile.](../assets/guide/restore-backup-en.png)

Restoring from the welcome screen: a .ccbackup file opens into a new local profile.

<a name="about"></a>

## 48. Version, author and licenses

About shows details of the installed app: its version, build number, author and licenses.

1. Open “Settings → About”. On macOS, the same dialog is also available from the ConsoleCrypt app menu.

2. When contacting support, include the version and build number from this dialog along with your operating system. They identify the update you have installed.

3. In a synced profile the dialog also shows “Source code of your sync server:”, the link the server reports about itself (an AGPL-3.0 requirement for network services).

4. Client and server licenses are listed separately; both are labelled AGPL-3.0 in the interface. Check for new versions in Updates. The website, Telegram, author email and source code links open when selected.

![About: version, author and the client and server license labels.](../assets/guide/about-license-en.png)

About: version, author and the client and server license labels.

<a name="updates"></a>

## 49. Client updates

On Windows, macOS, Android and Linux (a DEB or RPM copy), “Settings → Updates” offers startup checks and a manual check. A check does not install an update by itself.

1. The direct Android APK has a new signing key. Before uninstalling the old direct APK, save an encrypted backup outside the app and verify you can restore it. Reinstall ConsoleCrypt and restore your data. If you installed via RuStore, update through the store. Choose Open RuStore in Settings.

2. Turn off automatic checks if you prefer manual checks. Choose “Check for updates” and review the new version and notes.

3. Save a backup and finish important sessions before installation. When downloaded through the app, the package is checked against signed metadata and a checksum; installation requires your action.

4. On Windows, “Download and install” downloads and verifies the installer; then ConsoleCrypt closes, the installer updates the app and starts it again. SSH sessions close; profiles and vaults are kept. A copy unpacked from the ZIP archive cannot update itself: download the installer or a new archive from Downloads. The ordinary Android APK uses the system APK installer; the RuStore variant uses the store.

5. If the Windows update fails, back up your vault, download the installer from the Downloads page and run it over your existing installation.

6. On Linux, Download and install checks the package against the separate signed Linux feed and SHA-256; the system then asks for the administrator password, and apt, dnf or zypper installs it. Choose Restart to open the new version; profiles, vaults and the keyring are kept. Closing the password dialog cancels. Without pkexec, or on an error, install the DEB or RPM from Downloads manually (see the Linux installation chapter).

7. On macOS, choose a new DMG filename or folder in the system “Save and open” dialog after downloading. Once the DMG opens, quit the app, drag the new copy to Applications and confirm replacement.

8. Cancelling the dialog keeps the verified download ready for retry. Choose a new filename when saving: an existing file is never overwritten.

[Full client update instructions ↗](../docs/public/en/UPDATES.md)

![Update checking with a separate startup-check preference.](../assets/guide/updates-en.png)

Update checking with a separate startup-check preference.

<a name="server-account"></a>

## 50. Account: password, disconnecting and the website account

The website account manages your public-server account. Decrypted hosts, keys and snippets remain in the application.

1. Open “Account” and use your public-server email and account password, including existing consolecrypt.evsikov.net accounts. You can verify email, change the account password and revoke devices here.

2. For a private environment, deploy a compatible server from the repository’s server component. Docker and Helm instructions are intended for administrators.

3. Create a client profile using your server’s HTTPS address and sign in, or register if the server allows registration; a corporate server signs you in through your organisation. The administrator configures email, server backups and sharing availability.

4. In the app, “Settings → Account &amp; sync” shows the server, the sign-in method, the account and this device’s name. “Change account password” asks for the current and a new password (at least 10 characters); the vault passphrase does not change. On a corporate server the password is changed in your organisation.

5. “Sign out” ends this device’s session; “Sign out on all devices…” ends every session of the account. “Disconnect (keep data locally)…” turns the profile into a local one and can also revoke this device on the server.

> **Keep in mind**
>
> The server sees accounts and operational metadata, stores encrypted objects and has no decryption key. Signing in to this website does not transfer an account from another server.

![Settings: profiles, “Account &amp; sync” with the account actions, and the vault.](../assets/guide/settings-overview-en.png)

Settings: profiles, “Account &amp; sync” with the account actions, and the vault.

![“Change account password”: the vault passphrase stays the same.](../assets/guide/account-password-en.png)

“Change account password”: the vault passphrase stays the same.

<a name="kubernetes-connections"></a>

## 51. Kubernetes: connections and access

Import existing contexts and keep credentials in your encrypted vault. Cluster requests originate from your device.

1. Open Kubernetes, choose kubeconfig import and select a file or paste YAML. Desktop supports multiple files and folder scanning.

2. Select contexts and review the server, user, namespace and authentication. Mark production clusters. The original file is unchanged.

3. For exec authentication, review the executable path, arguments and SHA-256. Import does not run the command; its first execution needs separate approval.

4. Configure SSH or a proxy when needed, then connect. Use token, client certificate or OIDC on mobile; external exec plugins require desktop.

5. To share with colleagues, open Shared access and select a context. Credentials are excluded by default and require explicit inclusion.

[Full Kubernetes instructions ↗](../docs/public/en/KUBERNETES.md)

[Deploy a container to Kubernetes](#docker-details-deploy-kubernetes)

> **Keep in mind**
>
> Cluster connections sync as encrypted objects. Exporting a kubeconfig creates a separate file that can contain secrets.

![Kubernetes interface with demonstration data.](../assets/guide/kube-inventory-1400-en.png)

Kubernetes interface with demonstration data.

![Kubernetes interface with demonstration data.](../assets/guide/kube-inventory-412-en.png)

Kubernetes interface with demonstration data.

![kubeconfig import: contexts of a demo file, their authentication, the Production switch and a certificate file that needs separate approval.](../assets/guide/kube-import-en.png)

kubeconfig import: contexts of a demo file, their authentication, the Production switch and a certificate file that needs separate approval.

<a name="kubernetes-resources"></a>

## 52. Kubernetes: resources and changes

Live lists and details show objects from available APIs, including installed CRDs.

1. On desktop, the navigator on the left lists clusters and collapsible resource groups, custom resources by API group and favourites. A cluster opens on an overview with nodes, running Pods, problems, CPU and memory charts and Pod states. Without metrics-server the overview offers a basic one; turn on --kubelet-insecure-tls for local clusters. Right-click a cluster for rename, properties, test/production, colour label, sharing and kubeconfig export.

2. Select a namespace and resource kind. Use search, filtering and column settings; the list updates automatically.

3. Open an object for status, YAML, events and related resources. Supported workloads expose rollout history and revision comparisons.

4. To edit YAML, open the editor and choose Apply: the change is validated on the server first, then the diff and a vault passphrase confirmation follow. A refusal shows which controller owns a field or which fields were rejected. Field ownership conflicts require a separate decision.

5. Deletion, restart, scaling, cordon/drain and debug containers require confirmation with the vault passphrase; no resource name needs typing. Secret values are hidden and revealed separately.

6. A production context blocks writes. Desktop allows a 10-minute write window confirmed with the vault passphrase; bulk production mutations remain prohibited.

7. Open a resource row’s context menu for available actions. In its details, hover over an icon to read the tooltip. For image pull failures, open the Pod’s events tab and read the Failed event message.

[Full Kubernetes instructions ↗](../docs/public/en/KUBERNETES.md)

> **Keep in mind**
>
> Kubernetes RBAC still applies. Metrics require an accessible metrics-server; missing data or permissions are reported explicitly.

![Kubernetes interface with demonstration data.](../assets/guide/kube-resources-1400-en.png)

Kubernetes interface with demonstration data.

![Kubernetes interface with demonstration data.](../assets/guide/kube-resources-412-en.png)

Kubernetes interface with demonstration data.

![Editing YAML: after “Validate on the server” the difference is shown, and applying needs a separate confirmation.](../assets/guide/kube-yaml-en.png)

Editing YAML: after “Validate on the server” the difference is shown, and applying needs a separate confirmation.

![Rollout history: two Deployment revisions compared field by field.](../assets/guide/kube-rollout-en.png)

Rollout history: two Deployment revisions compared field by field.

<a name="kubernetes-logs-shell"></a>

## 53. Kubernetes: logs, shell and tunnels

Logs, shell and port forwarding are built into the client and require no external kubectl.

1. Select a container in Pod details and open Logs. Stream output, filter lines or inspect the previous container run.

2. Open related Pod logs from a workload. Save output to a file on desktop or use system sharing on mobile.

3. Running port forwards live in the right panel together with Docker forwards: each shows its status, local address with a copy button, Pod and port, traffic and a stop button. The panel opens after a forward starts, and the cluster header has a “Port forwards: N” button.

4. Open the Pod terminal. Automatic selection tries bash, ash and sh, or choose a command explicitly. Production requires the corresponding context permission.

5. Create a port forward for the desired port. Use the displayed local address and stop the tunnel when finished.

6. A Pod with a standard database port (PostgreSQL, MySQL, MariaDB, ClickHouse, Redis, MongoDB) has a “Connect to database” button. It opens a saved connection with the same route, or a Databases form with a Kubernetes route: to the Pod itself for a StatefulSet, otherwise to its only Service or Deployment, so the connection survives Pod restarts. The forward is restored on every connect.

7. On Android, active tunnels appear in a notification with a stop action. iOS is available as a Simulator build only. Locking the vault keeps the cluster session: pod terminals and port forwards keep running, and after unlocking the section reopens the same cluster.

[Full Kubernetes instructions ↗](../docs/public/en/KUBERNETES.md)

![Kubernetes interface with demonstration data.](../assets/guide/kube-details-1400-en.png)

Kubernetes interface with demonstration data.

![Kubernetes interface with demonstration data.](../assets/guide/kube-details-412-en.png)

Kubernetes interface with demonstration data.

![A PostgreSQL Pod with the “Connect to database” button. Demonstration data.](../assets/guide/kube-database-1400-en.png)

A PostgreSQL Pod with the “Connect to database” button. Demonstration data.

![Pod logs in the resource card: container choice, the previous run, following, filtering and levels.](../assets/guide/kube-logs-en.png)

Pod logs in the resource card: container choice, the previous run, following, filtering and levels.

![The Pod terminal in the bottom panel: the container and Pod address in its header; the output is a demo.](../assets/guide/kube-shell-en.png)

The Pod terminal in the bottom panel: the container and Pod address in its header; the output is a demo.

![A Pod port forward: the address on this device and the list of active forwards on the right.](../assets/guide/kube-forward-en.png)

A Pod port forward: the address on this device and the list of active forwards on the right.

<a name="kubernetes-gitops"></a>

## 54. Kubernetes: GitOps and problems

Flux and Argo CD are discovered from available CRDs. Overview combines status, dependencies and links to problematic objects.

1. Open GitOps and select sources, Kustomizations, HelmReleases or another available group. Search narrows the list.

2. Use resource flow and dependencies to navigate from a source to its workload. Status and events help explain failures.

3. For Flux, select Sync now, Sync with source or Pause/Resume sync — the tooltip explains what Flux will do. Review the object and confirm with the vault passphrase. Argo provides sync and refresh.

4. Set a suspension reason and reminder separately. A reminder never resumes an object automatically.

5. Optionally enable Flux alerts and event history for the context. History stays local for up to seven days; alerts operate within the running app.

6. Problems collects diagnostics for Pods, workloads, nodes and GitOps. Open the object, logs or an AI explanation from a finding.

[Full Kubernetes instructions ↗](../docs/public/en/KUBERNETES.md)

> **Keep in mind**
>
> Overview is marked partial when RBAC prevents some reads or a data limit is reached.

![Kubernetes interface with demonstration data.](../assets/guide/kube-gitops-1400-en.png)

Kubernetes interface with demonstration data.

![GitOps on a phone with demonstration data. The filter panel is scrolled; scroll it to the top to use search.](../assets/guide/kube-gitops-412-en.png)

GitOps on a phone with demonstration data. The filter panel is scrolled; scroll it to the top to use search.

<a name="kubernetes-helm"></a>

## 55. Kubernetes: Helm

Inspect stored Helm releases and compare them with the current cluster.

1. Open Helm, choose a namespace and release. History shows status, chart and revision.

2. Inspect values and manifest. All string values and credential-named fields are masked. Computed values may be incomplete for chart dependencies.

3. Compare two revisions or select live comparison. Unavailable and masked data are indicated separately.

4. Desktop rollback requires installed helm and separate approval with the vault passphrase. Production restrictions apply to this operation too.

[Full Kubernetes instructions ↗](../docs/public/en/KUBERNETES.md)

> **Keep in mind**
>
> Live comparison reads the stored manifest and live objects; it does not perform dry-run or replace controller drift diagnostics.

![Kubernetes interface with demonstration data.](../assets/guide/kube-helm-1400-en.png)

Kubernetes interface with demonstration data.

![Kubernetes interface with demonstration data.](../assets/guide/kube-helm-412-en.png)

Kubernetes interface with demonstration data.

<a name="kubernetes-terminal-ai"></a>

## 56. Kubernetes: context terminal and AI

The context remains explicit for both local commands and AI assistance.

1. On desktop, open a context terminal and choose a shell. Its title shows the cluster and default namespace; the tab keeps that context during navigation.

2. kubectl and Flux use a temporary kubeconfig for the local proxy. Actual cluster keys are not written to that file, and the proxy enforces production policy.

3. If a CLI is missing, review the installation option, exact command and installation method. Package sources follow the package manager configuration. Execution requires separate approval.

4. Open AI from the Kubernetes panel or a problem. Check the provider and consent to cluster data access.

5. Discuss resources, events and log tails. Suggested commands and YAML only execute after your action through the normal checks.

[Full Kubernetes instructions ↗](../docs/public/en/KUBERNETES.md)

> **Keep in mind**
>
> An external provider receives selected sanitized data. WSL requires access to the Windows loopback proxy; incompatible networking never exposes an external proxy listener.

![AI in Kubernetes: a question about a failing Pod, the logs and events it read and the local model’s answer; the answer is a scripted demo.](../assets/guide/kube-ai-en.png)

AI in Kubernetes: a question about a failing Pod, the logs and events it read and the local model’s answer; the answer is a scripted demo.

<a name="databases-connections"></a>

## 57. Databases: connections and routes

The Databases section works with PostgreSQL, MySQL and MariaDB, ClickHouse, Redis, MongoDB, Cassandra and ScyllaDB, and with SQLite files. Drivers are built into the app, connections live in the encrypted vault, and queries go from your device straight to the database.

1. Open Databases in the sidebar and choose “New database connection”. Enter a name, engine, host, port, database (an index for Redis), username and password. “Test connection” shows the server version before you save.

2. Save the password in the vault or type it each time you open the connection; a typed password is used once and not kept. Under “TLS protection”, the certificate and hostname are verified by default; for a local address or a port forward the mode switches to “Prefer encryption” by itself.

3. Encryption is never dropped silently. “Prefer encryption” goes without TLS only inside a tunnel or forward (SSH host, jump profile, SSH tunnel, Kubernetes, Docker) and on this computer. A direct connection to another host without TLS fails and the password is not sent; if an unencrypted connection is acceptable, choose “Disable TLS” explicitly.

4. With “Require encryption”, PostgreSQL binds the password to the TLS connection (SCRAM-SHA-256-PLUS), so an interceptor with a forged certificate cannot obtain it. Servers that use md5 or password authentication need “Allow sign-in without TLS binding (less secure)”, which is off by default. Over the network without TLS, PostgreSQL never sends the password in plain text.

5. The actual protection shows in the workspace header and on the connection card: “TLS (verified)”, “TLS (certificate not verified)”, “No TLS — protected by a tunnel” or “No TLS”.

6. Under “Connection route”, choose how to reach the database: directly, through a saved SSH host or SSH jump profile, through a saved SSH tunnel, a Kubernetes port forward (Pod, Service, Deployment or StatefulSet) or a Docker container. Tunnels and forwards start by themselves on connect; running ones are reused. A saved tunnel with a network bind address starts on 127.0.0.1 only when a database connection uses it.

7. When the host is localhost and the port matches a saved tunnel’s local port, the form offers to use that tunnel. Through any route, TLS still verifies the original database hostname.

8. “Import connection” accepts a connection string (postgres://, mysql://, clickhouse://, redis://, mongodb://, mongodb+srv://, cassandra:// or scylla://, sqlite:///path/to/file.db) or a .pgpass file. Review the connections found before saving: for each one, mark production, pick a route and decide whether to keep the password.

9. Turn on “Production — read only, writes only in a temporary window” for live databases. Under “Group”, set the group, tags and colour; the colour shows on the card and in the workspace header. Search matches the name, host, database, engine and tags, and the tags above the list act as filters.

10. The toggle next to search switches between cards and a compact list, as in Hosts; the choice is remembered on this device. The icon next to a name shows the route, and the “…” menu connects, edits or deletes.

11. Use the view button in the database connection header to switch between cards and a compact list. Queues, Storage, Docker, Kubernetes and Monitoring have a view switch in the same place.

[Full Databases instructions ↗](../docs/public/en/DATABASES.md)

> **Keep in mind**
>
> Connections sync between your devices only in encrypted form; the sync server sees neither passwords nor queries. Queries travel from the device to the database over the chosen route. SQLite connections to a file on this computer stay here; Cassandra / ScyllaDB and SQLite-through-a-host connections move into the vault with “Sync with the vault”; see the next chapter.

![Demo connections: route icons, colour labels, the PROD badge, tag filters and the “This device only” icon on SQLite and Cassandra.](../assets/guide/db-connections-en.png)

Demo connections: route icons, colour labels, the PROD badge, tag filters and the “This device only” icon on SQLite and Cassandra.

![The same connections as a compact list.](../assets/guide/db-connections-list-en.png)

The same connections as a compact list.

![Choosing the route in the connection form: SSH host, jump profile, Kubernetes, tunnel or Docker container.](../assets/guide/db-connection-form-en.png)

Choosing the route in the connection form: SSH host, jump profile, Kubernetes, tunnel or Docker container.

<a name="databases-sqlite-cassandra"></a>

## 58. Databases: SQLite, Cassandra and ScyllaDB

SQLite stores data in a file. Cassandra and ScyllaDB use CQL. You can sync Cassandra, ScyllaDB and remote SQLite connections via the vault. A local SQLite file stays on this computer.

1. For SQLite, choose “New database connection”, pick the “SQLite” engine and set “File location” to “This computer” (macOS, Windows, Linux). Type the path or use “Choose file…”. Only “Create new database…” creates an empty file: the app never connects to a missing file and refuses a file that is not an SQLite database (or an encrypted one).

2. A file on a server, in a container or a Pod opens through “SSH host”, “Docker container” or “Kubernetes Pod”: the sqlite3 program (3.16 or newer) runs the queries where the file is, and the file itself is never copied. A production Kubernetes context must allow running commands. Phones offer only these options.

3. “Read only” is on by default: the file opens read-only and no query can change it. Without it, the usual rules apply: changes are reviewed, and production needs a temporary write window. ATTACH, VACUUM INTO, loading extensions and changing pragmas are always refused.

4. A file’s structure: Tables, Views, Indexes, Sequences (AUTOINCREMENT counters), Table triggers and Data types. A table holds Columns shown as “name (TYPE)”, Keys, Foreign keys, Indexes, References (other tables’ foreign keys pointing here) and Triggers. DDL, object details, the EXPLAIN QUERY PLAN tree, export and cell editing by primary key or rowid work as for the other engines.

5. For Cassandra and ScyllaDB, choose the “Cassandra / ScyllaDB” engine (port 9042): “Host” is the first contact point and “Keyspace” the default keyspace. Under “Driver settings”, set “More contact points”, “Local data center”, the read (LOCAL\_ONE by default) and write (LOCAL\_QUORUM) consistency and “Rows per page” (500).

6. Directly, requests spread over every node in the data center of the first contact point that answers and move to other nodes when one fails; through SSH, tunnels and forwards the session works through one node. With ScyllaDB on a direct route the session opens a connection per node shard (the shard-aware port 19042) and falls back to the regular port when that is unreachable. Through tunnels keep the nodes on the computer’s local network or use one node. With a local data center set, the contact point must be in it.

7. Queries are written in CQL, and each one is parsed in the app before it is sent: SELECT, DESCRIBE, LIST and USE read; INSERT, UPDATE, DELETE and BATCH go through the change review; DROP and TRUNCATE count as dangerous; GRANT, REVOKE and role management are refused on production even in a write window. A SELECT with ALLOW FILTERING, or without WHERE and LIMIT, asks for confirmation first. The next result page loads only on “Load more”.

8. Cassandra structure: keyspaces with their replication → tables, materialized views, user types, functions and aggregates → columns marked PARTITION KEY, CLUSTERING ASC/DESC and STATIC. A cell can be edited when the result holds the whole primary key: rows are updated with UPDATE … IF EXISTS, and rows of one partition in one conditional BATCH (all or none). Different partitions do not change together — the review warns about it.

> **Keep in mind**
>
> With “This device only”, vault keys encrypt the connection and password in the local profile database. Vault backups exclude them and sharing is unavailable. Query history stays local. Check support on all devices before choosing “Sync with the vault”.

![An SQLite file on this computer: the items table with “name (TYPE)” columns, foreign keys, references and a trigger; below, the sequence, table trigger and data type folders. The session is read-only.](../assets/guide/db-sqlite-tree-en.png)

An SQLite file on this computer: the items table with “name (TYPE)” columns, foreign keys, references and a trigger; below, the sequence, table trigger and data type folders. The session is read-only.

![An SQLite connection: a file on this computer, “Read only” on, and the “This device only” note.](../assets/guide/db-sqlite-connection-en.png)

An SQLite connection: a file on this computer, “Read only” on, and the “This device only” note.

![Cassandra / ScyllaDB: contact points, the local data center, consistency levels and the note on which nodes a session uses.](../assets/guide/db-cassandra-connection-en.png)

Cassandra / ScyllaDB: contact points, the local data center, consistency levels and the note on which nodes a session uses.

<a name="databases-queries"></a>

## 59. Databases: structure, queries and results

Click a connection to open its workspace: the database structure on the left, query tabs, the editor and the result grid on the right. Drag the panel borders to resize them. The main modifier is ⌘ on macOS and Ctrl on Windows and Linux.

| Editor action | macOS | Windows / Linux |
| --- | --- | --- |
| Run the selection or the statement on the caret’s line | ⌘↵ | Ctrl+Enter |
| Run the whole script | ⌥X or ⇧⌘↵ | Alt+X or Ctrl+Shift+Enter |
| Complete at the caret | ⌃Space | Ctrl+Space |
| Format the query | ⇧⌘F | Ctrl+Shift+F |
| Toggle line comments | ⌘/ | Ctrl+/ |
| Find and replace | ⌘F | Ctrl+F |
| Cancel the query | ⌘. | Ctrl+. |
| EXPLAIN | ⌘E | Ctrl+E |
| Query history | ⌘H | Ctrl+H |
| AI assistant | ⌘I | Ctrl+I |
| Insert a snippet | ⌘J | Ctrl+J |

1. On desktop, SQL results have thin vertical and horizontal scrollbars. Hover over a table edge to expand the scrollbar, then drag it. Cell editing and pinned columns continue working.

2. The structure loads as you expand it and sorts objects into folders: tables, views, functions, sequences, dictionaries; a table holds columns, indexes, constraints and triggers. The expanded table is framed, and key columns carry icons. Search filters the objects already loaded; the button next to it collapses everything.

3. An object’s menu offers “Preview first 100 rows”, “Show DDL”, “Insert identifier” and “Object details”. A MongoDB collection also has “Infer schema from sample”: field types and the share of documents that contain each field.

4. Double-clicking a table or choosing “Preview first 100 rows” runs the query right away and shows the data below in a preview tab named “name — data”. There is one such tab, reused for the next table; once you edit its text it becomes an ordinary tab.

5. “Object details” for PostgreSQL, MySQL/MariaDB, ClickHouse and Redis are grouped in sections: owner, estimated rows, data and index sizes, column and index counts, partitioning and sorting keys, last VACUUM and ANALYZE, and for a Redis key its type, TTL, length and memory. Sizes are in KiB/MiB, estimates are marked “≈” and “Copy” copies everything as text. Where there is nothing to show, the menu item is hidden.

6. DDL is shown highlighted with line numbers, each statement (CREATE TABLE, every CREATE INDEX) separated by a rule. The dialog follows the window width; long lines wrap with an indent, and turning off “Wrap lines” scrolls them sideways instead, a choice that is remembered. “Copy” copies the whole text, and “Open in editor” adds it to the current tab below the existing text; nothing runs.

7. The editor numbers lines, highlights syntax and completes keywords, tables and columns, including through an alias: o. after FROM orders o. The “+” above the editor opens another query tab.

8. The Snippets button in the editor toolbar (⌘J / Ctrl+J) opens “Insert a snippet”: your snippets for this engine, with search. After you fill in its variables, the chosen query is added to the current tab below the existing text; nothing runs.

9. “Run” and ⌘↵ / Ctrl+Enter execute the selection or, without one, the statement on the caret’s line, as in familiar SQL clients. Statements end at a semicolon or a blank line; from any line of a multi-line statement the whole statement runs, and on a blank line the nearest statement above runs. The arrow next to Run offers “Whole script”: statements run one by one and stop at the first error. Variables such as {{name}} are filled in a separate window and bound as driver parameters, never pasted into the text.

10. Results are a compact grid with row numbers. Columns can be sorted, filtered, pinned and hidden; headers carry a type glyph and a key on key columns, NULL shows as \[NULL\], and a long value opens in full. The first rows load right away, the rest with “Load more” or from the toolbar under the result (see “Databases: production, changes, history and export”). On a phone, results appear as record cards.

11. The switcher on the left of the result shows it as a Table, Text (an aligned monospace table of up to 2,000 rows that is easy to select and copy) or a Record (one row as a field → value form; ⇧↵ opens it for the current row). The view is remembered per tab.

12. A click frames a cell, and ⌘C / Ctrl+C copies its value. A click on a row number selects the row, Shift+click extends the selection, ⌘/Ctrl+click adds or removes a row and Esc clears the selection. The status line shows “Selected: N rows”, and copy, export and the AI assistant use the selected rows.

13. EXPLAIN draws the plan as a tree: each step shows rows and cost, a bar marks the step’s own share, and “JSON” opens the raw plan. “Execute with ANALYZE” adds real timings but actually runs the query, so it is available only for non-production connections and asks for confirmation first. For Cassandra/ScyllaDB, “Trace query” replaces EXPLAIN: the query runs once with tracing, and the tree shows each node’s steps and delays.

14. Redis: keys are grouped into folders by the “:” separator and read page by page with SCAN; each key shows its type and TTL. KEYS is never run; the equivalent SCAN is offered instead and added to the current tab. MongoDB: commands use the familiar shell syntax, for example db.orders.find({ status: "paid" }).

> **Keep in mind**
>
> Values in columns named like password, token or secret are masked. Data copied from results is cleared from the clipboard by the timer in security settings.

![The workspace: the expanded orders table, a highlighted query and its result on demo data; the header shows the TLS status and Unlock production.](../assets/guide/db-workspace-en.png)

The workspace: the expanded orders table, a highlighted query and its result on demo data; the header shows the TLS status and Unlock production.

![A ScyllaDB query trace: the coordinator and two replicas, each node’s steps with their time; the slowest step is marked.](../assets/guide/db-cassandra-trace-en.png)

A ScyllaDB query trace: the coordinator and two replicas, each node’s steps with their time; the slowest step is marked.

![The “orders — data” preview tab: the table’s first rows appear right away.](../assets/guide/db-preview-tab-en.png)

The “orders — data” preview tab: the table’s first rows appear right away.

![The Record view: the third result row as a field → value form.](../assets/guide/db-result-record-en.png)

The Record view: the third result row as a field → value form.

![“Insert a snippet” (⌘J / Ctrl+J): searching PostgreSQL snippets with their risk levels.](../assets/guide/db-snippets-picker-en.png)

“Insert a snippet” (⌘J / Ctrl+J): searching PostgreSQL snippets with their risk levels.

![Details of the orders table: sections, sizes in MiB and estimates marked “≈”.](../assets/guide/db-details-en.png)

Details of the orders table: sections, sizes in MiB and estimates marked “≈”.

![An EXPLAIN plan: steps, estimated rows and cost; bars show each step’s share.](../assets/guide/db-explain-en.png)

An EXPLAIN plan: steps, estimated rows and cost; bars show each step’s share.

![DDL of the orders table: highlighting, line numbers, statements separated by rules and the line-wrap button.](../assets/guide/db-ddl-en.png)

DDL of the orders table: highlighting, line numbers, statements separated by rules and the line-wrap button.

![Three rows selected: the status line reads “Selected: 3 rows”.](../assets/guide/db-row-selection-en.png)

Three rows selected: the status line reads “Selected: 3 rows”.

<a name="databases-changes"></a>

## 60. Databases: production, changes, history and export

A production connection is read-only, and any change is shown to you before it runs. Writes are turned on explicitly in a non-production session, and in production only within a temporary window.

1. Production has two layers of protection. On the server, PostgreSQL and MySQL/MariaDB run queries in read-only transactions and ClickHouse gets readonly. In the app, each query is parsed before sending: changing commands and attempts to lift the protection never reach the server. When production must be changed, open a temporary write window; see “Databases: writing to production”.

2. “Check privileges” in the workspace header reports whether server-side protection is verified and whether the role can write. For production, prefer a read-only role: SELECT or pg\_read\_all\_data in PostgreSQL, SELECT in MySQL, a readonly profile in ClickHouse, ACL +@read -@write in Redis and the read role in MongoDB.

3. A non-production connection also opens read-only. The lock button in the header allows writes until the connection closes. A changing or dangerous query (DROP, TRUNCATE, UPDATE or DELETE without WHERE, FLUSHALL, dropping a collection) is shown in “Review query” as a highlighted code block with line numbers that you can select and copy. It runs only after you enter the vault passphrase; a wrong passphrase runs nothing.

4. A toolbar sits under the result. Refresh (F5, ⌘R / Ctrl+R) runs the tab’s last read query again after a fresh review, and the menu next to it turns on auto-refresh every 5, 10 or 30 seconds, 1 or 5 minutes. It repeats read queries only (production included) and skips a beat while changes are pending, a query runs or the window is hidden.

5. The gear and the “Rows per fetch” field set the size of the next page (1–1,000, remembered per connection), next to “Load the next rows” and “Fetch all rows”. The arrows move to the first, previous, next and last row. The status line shows the rows fetched, the elapsed time, the date and time the query finished, “more available”, the selected rows and the pending changes.

6. On desktop, when writes are allowed (a non-production session or production with an open write window), rows of a simple single-table SELECT on PostgreSQL, MySQL or MariaDB can be changed, added and deleted. A row is identified by its primary key or, without one, by the first unique key of NOT NULL columns; otherwise the buttons are off and the tooltip says why. Without write access, a double-click opens the value viewer.

7. Double-click a cell (or press Enter or F2) to edit it in place: Enter keeps the value, Esc cancels and Tab moves to the next cell; the type comes from the column and NULL is its own toggle. Changed cells are highlighted yellow. “Add a row” (⌥⌘N / Ctrl+Alt+N) adds a green row marked “+”: columns the server fills show \[DEFAULT\], and required ones must be filled in. “Duplicate the row” (⌘D / Ctrl+D) copies a row without its key. “Delete the row” (⌘⌫ / Ctrl+Delete) strikes the row through in red (or every selected row); pressing it again clears the mark.

8. Nothing runs before Save (⌘S / Ctrl+S). The review shows the DELETE, UPDATE and INSERT statements by key with the actual values and asks for the vault passphrase (or Touch ID, Windows Hello, a fingerprint); then everything runs in one transaction where each statement must change exactly one row, or all of it rolls back. “Show SQL” in the Save button’s menu opens the statements to copy them or put them in the editor; “Discard changes” (⌥⌘Z / Ctrl+Alt+Z) drops the edits. Leaving with pending changes — running again, refreshing, closing the tab — asks whether to save, discard or stay.

9. “Query history” keeps the text, time, duration, row count and errors, but not parameter values or data. Filter by Successful, With errors or Favorites. By default history is encrypted and stays on this device; you can sync it or turn it off. Save a query from history as a snippet, and its {{name}} placeholders become snippet variables.

10. Copy a cell, a row, a selection or the whole loaded result. “Export result” re-runs the read query and streams every row to a file as CSV, TSV, JSON, NDJSON, Markdown or SQL INSERT, with progress and cancellation. CSV and TSV escape spreadsheet formulas (“Escape formulas (for Excel)”, on by default), and SQL INSERT escapes quotes and backslashes correctly for each database. A changing query is never repeated for export.

> **Keep in mind**
>
> The app’s protection complements database privileges but does not replace them. For production, a read-only account remains the main safeguard.

![Pending changes: an edited cell (yellow), a row to delete (red) and a new row (green), with Save (3) and the toolbar under the result.](../assets/guide/db-result-toolbar-en.png)

Pending changes: an edited cell (yellow), a row to delete (red) and a new row (green), with Save (3) and the toolbar under the result.

![Editing a production table in an open write window: the changed cell is highlighted, the next one is open for input.](../assets/guide/db-prod-write-en.png)

Editing a production table in an open write window: the changed cell is highlighted, the next one is open for input.

![Reviewing edits: the UPDATE statements with the actual values and the vault passphrase field.](../assets/guide/db-query-review-en.png)

Reviewing edits: the UPDATE statements with the actual values and the vault passphrase field.

<a name="databases-production"></a>

## 61. Databases: writing to production

A production connection opens read-only. When production must be changed, open a temporary write window: it lasts a few minutes and applies to this session only.

1. Choose “Unlock production” in the workspace header. Enter the vault passphrase — or confirm with Touch ID, Windows Hello or a fingerprint when “Confirm actions with biometrics” is on — and pick 5, 15 or 30 minutes. The confirmation is checked by the app core.

2. While the window is open, the header shows a red “Production writes until HH:MM” badge with a countdown and a Lock button. Every changing statement is still shown for review and runs only after you enter the vault passphrase. Result cells can be edited right in the grid.

3. The window closes by itself when the time runs out, on Lock, on disconnect, when the vault locks or when the profile changes. Reads still run in read-only transactions while it is open.

4. The server still refuses a read-only role: after unlocking, the app checks privileges and warns when the role cannot write. Changes made in the window are marked “Production change” in query history.

> **Keep in mind**
>
> Phones never get a write window. For everyday work with production, prefer a read-only database account: then an accidental change is impossible even with the window open.

![Unlocking production: the vault passphrase and the length of the write window.](../assets/guide/db-prod-unlock-en.png)

Unlocking production: the vault passphrase and the length of the write window.

![An open write window: the red badge with its end time, the countdown and the Lock button.](../assets/guide/db-prod-write-en.png)

An open write window: the red badge with its end time, the countdown and the Lock button.

<a name="databases-designer"></a>

## 62. Databases: table designer and CSV import

Create or change a table without writing SQL, and load CSV data into a table. In both cases nothing runs on the server until you confirm.

1. “Create table…” is in the menu of a schema (PostgreSQL), a database (MySQL/MariaDB, ClickHouse, SQLite), a keyspace (Cassandra/ScyllaDB) and the Tables folder, and on a button in the workspace header; for MongoDB it reads “Create collection…”. “Edit structure…” in a table’s menu loads its current structure. Redis has no designer.

2. The designer opens as a “Design: name” tab next to the query tabs: name, schema or database, comment and the Columns, Keys, Foreign keys, Indexes, Checks, Options and DDL sections. For each column, set the name, the type (the engine’s searchable list or your own), length and scale, NOT NULL, the default (presets such as now() or gen\_random\_uuid()), auto increment, primary key, uniqueness and a comment. Plain text in the default becomes a string: active turns into 'active'.

3. While you design, changes collect in a draft. The new table and its columns show in the tree at once in green with a dot, changed ones in orange; clicking them brings you back to the designer. You can undo the last step or “Revert all changes”, and problems — empty or repeated names, a type without its length, ORDER BY for MergeTree — are flagged right away. The DDL section shows the resulting script.

4. “Save changes” (⌘S / Ctrl+S) opens “‹table› — save changes” with the whole script, and that is the confirmation. The window warns about dropped data or a table rewrite and asks for the vault passphrase; the usual production guard applies, so a write window must be open. “Open in editor” and “Copy” run nothing.

5. On PostgreSQL the script runs in one transaction, so a failure changes nothing. On MySQL/MariaDB, ClickHouse and MongoDB DDL is not transactional: the window says so and, on a failure, shows which statements were already applied. Closing a tab with pending changes asks Save, Don’t save or Cancel.

6. SQLite: renames, new columns at the end and indexes change with ALTER TABLE; other changes rebuild the table in one transaction, keeping its rows and indexes, with foreign key enforcement off for that time. A table with triggers, generated columns or COLLATE is never rebuilt: make such changes in the editor. Options offer STRICT and WITHOUT ROWID. Cassandra/ScyllaDB: a primary key is required, “Key columns in the partition key” splits the partition key from the clustering columns, and the clustering order is written as “at DESC”; collections, counters, one-column secondary indexes, TTL and gc\_grace\_seconds are there. The key, the clustering order and types stay fixed after creation, and only key columns can be renamed.

7. CSV import for PostgreSQL, MySQL, MariaDB, SQLite, ClickHouse, Cassandra/ScyllaDB, MongoDB and Redis on desktop: “Import data…” on the toolbar under the result (into the result’s table) or “Import from CSV…” in the menu of a table, collection, Redis database or key folder; writes must be allowed. In MongoDB a column can create a new field; in Redis columns become the key and value or hash fields. The wizard has five steps: a CSV, TSV or text file up to 200 MB (read as a stream on this device); “Reading settings” with a preview of the first 100 rows — encoding, delimiter (detected), quote character, header row, lines to skip, what counts as NULL, the decimal separator and the date order.

8. Then Columns: each file column goes to the table column with the same name or is skipped, and the first 1,000 rows are checked against the types, with sample values that do not fit. Under “Import options” choose insert, insert skipping existing keys, or insert and update by key; the batch size; on a bad row, stop or skip it into a ‹file›.errors.csv report; one transaction for the file or one per batch; and “Delete all rows of the table first” (off). Then comes the usual review with the vault passphrase and a run with progress and Cancel.

9. SQLite through sqlite3 on a host (SSH, Docker, Kubernetes) and Cassandra/ScyllaDB write without a shared transaction: every statement commits on its own, so there is no one-transaction-per-file option and a stopped import keeps the rows already written. In Cassandra, insert and insert skipping existing keys never overwrite a row with the same key (INSERT … IF NOT EXISTS), insert and update is a plain INSERT, and “Delete all rows of the table first” is a TRUNCATE. Counter columns are not imported. ClickHouse takes rows in INSERT batches without a shared transaction, and “Delete all rows of the table first” is a TRUNCATE TABLE. MongoDB writes documents into a collection: new fields come from the headers, and skip-existing and insert-and-update match by \`\_id\`. Redis writes into a database or key folder as strings (SET) or hashes (HSET), without a transaction.

10. “Create table from CSV…” in a schema (PostgreSQL) or database (MySQL, SQLite, ClickHouse with a MergeTree table) menu builds a simple CREATE TABLE from the file’s first rows; copy it or open it in the editor and run it through the usual review. Cassandra has no such item: a CQL table needs a primary key.

11. In PostgreSQL the designer drops a column identity and switches ALWAYS ↔ BY DEFAULT, and Options offer UNLOGGED. In ClickHouse it renames the table and removes a column default and comment. Comments with an apostrophe are saved in every engine except MySQL comments with a backslash, which the designer refuses.

> **Keep in mind**
>
> Cancelling an import rolls back the open transaction; with one transaction per batch, only finished batches are kept. Values that look like formulas are imported as they are. Other queries of the connection wait while an import runs.

![Designing a new invoices table: columns with types, NOT NULL and defaults; the draft table and its columns show in the tree in green.](../assets/guide/db-designer-en.png)

Designing a new invoices table: columns with types, NOT NULL and defaults; the draft table and its columns show in the tree in green.

![“Save changes”: the whole script, the transaction note and the vault passphrase before anything runs.](../assets/guide/db-designer-save-en.png)

“Save changes”: the whole script, the transaction note and the vault passphrase before anything runs.

![CSV import, step 2 of 5: encoding, delimiter, NULL, decimal separator and a preview of the file’s first rows.](../assets/guide/db-csv-read-en.png)

CSV import, step 2 of 5: encoding, delimiter, NULL, decimal separator and a preview of the file’s first rows.

![Step 3 of 5: file columns mapped by name, manager\_note skipped, and total values with a decimal comma flagged.](../assets/guide/db-csv-map-en.png)

Step 3 of 5: file columns mapped by name, manager\_note skipped, and total values with a decimal comma flagged.

<a name="databases-ai"></a>

## 63. Databases: AI assistant

The assistant writes, explains, fixes and speeds up queries. It uses the provider from Settings → AI and never runs anything on its own.

1. Open the panel with the AI button in the workspace header or ⌘I / Ctrl+I. Pick the provider and the task: compose, explain, fix or optimize a query using its EXPLAIN plan, translate it to another dialect, turn it into a parameterized snippet, suggest example queries or explain selected rows.

2. Describe what you need and choose “AI assistant”. In “Review AI context”, tick what may be shared: schema metadata, explicitly selected rows, a sample of up to 20 rows or one read-only query of up to 50 rows. Everything starts off, and without consent the model receives neither schema nor data.

3. The answer arrives as a draft with an explanation and the list of context that was shared. “Accept draft” adds it to the current editor tab below the existing text; running it is up to you, with the usual checks. “Refine” continues the conversation and “Reject” discards the draft.

4. Passwords, connection strings and server addresses are never sent to the model. For external providers with Strict privacy, table and column names are replaced with aliases before sending and restored in the answer. For production connections, DDL drafts are shown but cannot be run.

> **Keep in mind**
>
> The shield button in the panel revokes the consent given for the current connection.

![The AI assistant: a draft query from a description; only two table names were shared with the model.](../assets/guide/db-ai-en.png)

The AI assistant: a draft query from a description; only two table names were shared with the model.

<a name="docker-containers"></a>

## 64. Docker: hosts and containers

The Docker section connects to the engine on this computer or on a saved SSH host. A remote engine is reached through the host’s SSH connection.

1. If the SSH user cannot access the Docker socket, you see it right away, along with the command that adds the user to the docker group. Run it on the host yourself and reconnect; the new group applies to new SSH sessions. If sshd forbids socket forwarding, set AllowStreamLocalForwarding yes or install the docker CLI on the host.

2. Containers are grouped by compose project, with running ones first and standalone containers last. A group header shows how many are running and collapses the group. The filter matches names and images, and the All / Running / Stopped switch narrows the list.

3. Each row shows the status, health, image, short ID, and ports. The buttons start, stop, or restart the container and open its logs or terminal. The … menu includes pause, kill, removal, and port forwarding.

**In this chapter** [Connect to a local Docker engine or use SSH](#docker-containers-local-engine) · [Remove a container or Compose project](#docker-containers-remove) · [Images, networks, disk usage and events](#docker-containers-engine-storage)

<a id="docker-containers-local-engine"></a>

### Connect to a local Docker engine or use SSH

In Docker, select this computer to use a local engine on Windows, macOS, or Linux, or choose a saved SSH host for a remote engine. Check the connection name above the list. On Windows, WSL Containers is also available for containers in WSL. The header shows the engine version, platform and number of running containers.

On Windows, open Docker → WSLc. ConsoleCrypt uses the installed wslc.exe and supports versions 3.0.1–3.0.5 and 3.1.0 Preview. In 3.1.0 the image list refreshes after tagging or pruning images. Stop a container before exporting its file system as a TAR archive. You can start it again after export.

![This Computer opens the local Docker engine. Saved SSH hosts are listed separately.](../assets/guide/docker-local-engine-en.png)

This Computer opens the local Docker engine. Saved SSH hosts are listed separately.

<a id="docker-containers-remove"></a>

### Remove a container or Compose project

1. Open the container menu and choose Remove container. Check the name and host. If the container is running, confirm that it may be stopped.
2. Volumes and networks start unchecked. Select only the available resources you intend to remove. A protected resource shows why it is unavailable. Shared volumes, built-in networks, and host files used by bind mounts are retained. Confirm and check the outcome for each resource.

To remove the whole project, open the Compose group menu and choose Remove Compose project. Review the container list. Running containers will stop and unused project networks will be removed. Removing volumes is optional. Compose files and bind-mounted host directories stay on the host.

![The removal dialog lets you select a volume and a network. The shared network and host files are protected.](../assets/guide/docker-cleanup-en.png)

The removal dialog lets you select a volume and a network. The shared network and host files are protected.

<a id="docker-containers-engine-storage"></a>

### Images, networks, disk usage and events

Open Docker and connect to an engine. In Images, open an image card or its context menu. In Networks, expand a card to see its subnet, gateway and attached containers.

Open Disk usage to compare storage used by images, containers, volumes and build cache. Reclaimable space appears where the engine reports it. To find when a container stopped or restarted, open Events and filter by name.

![Disk usage on web-01 across the four storage categories.](../assets/guide/docker-engine-disk-en.png)

Disk usage on web-01 across the four storage categories.

[Full Docker instructions ↗](../docs/public/en/DOCKER.md)

> **Keep in mind**
>
> Actions run with the Docker user’s rights on the host: the app never elevates privileges or runs sudo. Switching profiles or locking the vault closes the Docker session.

![Choosing an engine: this computer or a saved SSH host.](../assets/guide/docker-hosts-en.png)

Choosing an engine: this computer or a saved SSH host.

![Demo containers grouped by compose project, with the state filter.](../assets/guide/docker-containers-en.png)

Demo containers grouped by compose project, with the state filter.

<a name="docker-details"></a>

## 65. Docker: details, logs, volumes and forwards

Click a container to open its details on the right while keeping the list in view.

1. The Overview tab shows the image, command, restarts, ports, networks with IP addresses, mounts, labels and environment variables. JSON holds the full inspect output with a copy button. Port bindings in the details are shown in pages of 20.

2. Passwords, tokens and keys are masked not only in environment variables but also in URLs, commands and arguments, labels, the JSON tab and the compose view. References such as ${POSTGRES\_PASSWORD} stay visible: they are not the secret itself.

3. “Show secrets” in the environment and “Show in full” on the JSON tab ask for the vault passphrase. Copied text clears from the clipboard automatically, “Hide secrets” masks the values again, and revealed data is forgotten when the details close or reload and when the vault locks.

4. The Logs tab follows new lines, with stderr in its own colour. Pause (new lines are kept), timestamps, search with a match count, copying the shown lines and clearing are available. Terminal opens a shell inside the container in its own terminal tab: automatic detection tries bash, ash and sh, or choose the shell yourself.

5. The Volumes view lists volumes by compose project with the containers that use them; unused ones are marked. A volume or mount path opens in SFTP on that SSH host, or in the file manager for local Docker. Docker Desktop keeps volumes inside its virtual machine, so their folders cannot be opened from the computer.

6. “Forward port” links a local port to a container port; 0 picks a free one. On an SSH host, the forward runs through the SSH connection. Running Docker and Kubernetes forwards share the right-hand “Port forwards” panel with the address, a copy button, traffic and Stop.

7. A container with a standard database port has a “Connect to database” button. If a connection with the same route is already saved, it opens in Databases at once. Otherwise a form appears with the engine, port and route filled in, plus the database name and user when the environment has them; only the password is left. A published port is saved as an ordinary address; for an unpublished one, the forward is restored on every connect.

**In this chapter** [Deploy a container to Kubernetes](#docker-details-deploy-kubernetes) · [Review a Docker plan from the CLI](#docker-details-cli-review)

<a id="docker-details-deploy-kubernetes"></a>

### Deploy a container to Kubernetes

1. In Docker, open a Linux container without persistent mounts and choose Deploy to Kubernetes. Select the context and namespace, workload name and application TCP port.
2. Select a saved registry. Use + to save an account for Docker Hub, Harbor, GitLab, Forgejo or a compatible registry. Enter the repository and tag. Publish image pushes the existing image from the selected Docker host.
3. To publish multiple architectures, enable building from source. For a local engine, select a project folder with a Dockerfile. For an SSH engine, enter the absolute project path on that server. Select linux/amd64, linux/arm64 or both, then build and publish. The host needs Buildx and a builder that supports the selected platforms. A phone can also start a build on an SSH host.
4. After publication, check the image reference filled in with the tag. Enable digest pinning if you need an immutable version. For a private registry, enter an existing imagePullSecret from the same namespace.
5. Use the template or select an AI provider. You can edit the prompt before sending it. Review the resulting YAML and startup command, confirm the image selection and run the server check. Then create the single-replica Deployment and internal ClusterIP Service.
6. If a Pod shows ImagePullBackOff, open that Pod and its events. A Failed event usually includes the registry’s response about the tag, pull access or platform. Deployment events show ReplicaSet activity.

![Publish from /srv/shop-api on the SSH server with the target Linux platforms selected.](../assets/guide/docker-kube-wizard-en.png)

Publish from /srv/shop-api on the SSH server with the target Linux platforms selected.

<a id="docker-details-cli-review"></a>

### Review a Docker plan from the CLI

Open **CLI access** on the computer that granted access. Verify the deployment host, account, container name and image digest. The left side of the arrow is the host address and port. The right side is the container port. The example is reachable only from the host at 127.0.0.1:9001.

For a port change, check the original container ID. The original stays stopped with its writable layer. The replacement uses the same image and volumes. Check where data lives before removing a container. Reject an incorrect plan. After approval, look up the result by ID.

![Verify the image and the 127.0.0.1:9001 → 8000/tcp binding before confirming.](../assets/guide/cli-review-en.png)

Verify the image and the 127.0.0.1:9001 → 8000/tcp binding before confirming.

![Container details: ports, networks, mounts, labels and masked environment secrets.](../assets/guide/docker-details-en.png)

Container details: ports, networks, mounts, labels and masked environment secrets.

![The JSON tab: the password in the command is masked; the full text needs the vault passphrase.](../assets/guide/docker-json-en.png)

The JSON tab: the password in the command is masked; the full text needs the vault passphrase.

![Volumes by project and the containers that use them.](../assets/guide/docker-volumes-en.png)

Volumes by project and the containers that use them.

![A container port forward in the shared right panel.](../assets/guide/docker-forwards-en.png)

A container port forward in the shared right panel.

![“Connect to database”: the form with the Docker container route; only the password is left.](../assets/guide/docker-database-en.png)

“Connect to database”: the form with the Docker container route; only the password is left.

<a name="docker-compose"></a>

## 66. Docker: compose projects

The menu on a compose group header controls the whole project and opens its files.

1. Choose “…” on the project header or right-click it. “Start all” starts only the stopped containers; “Stop all” and “Restart all” say how many containers are affected and wait for confirmation.

2. “View YAML” opens the project files as tabs with line numbers and highlighting; the project folder and environment files are listed at the top. A file the SSH user cannot read is marked as such. Passwords and tokens in the files are masked; “Show in full” shows the original text after the vault passphrase. Copying goes through the self-clearing clipboard.

3. To edit, choose “Edit YAML” and enter the vault passphrase: compose files can contain passwords and decide what runs on the host. Editing permission lasts a limited time; after that the passphrase is asked again.

4. “Save and apply” first validates the configuration on the host with compose config; on errors nothing is saved. Then a backup such as compose.yaml.bak-YYYYMMDD-HHMMSS is kept next to the file, the file is written and the project is updated with compose up -d, whose output appears in the window. “Save without applying” leaves the running containers on the previous configuration.

5. If a file changed on the host after you opened it, saving is refused: copy your edits and open the file again. Without write permission, the file stays unchanged.

6. Saving is protected against file swaps. The temporary file and the backup are created without following symbolic links, and before and after the replacement the app checks that the file is still the one it wrote. If a file was swapped, saving stops and the original is restored from the backup. If other users can write to the project folder, a warning appears before saving.

> **Keep in mind**
>
> Projects whose containers do not carry the compose labels with file paths (older compose versions or other tools) cannot show or edit their YAML.

![The compose project menu: YAML and actions on every container.](../assets/guide/docker-compose-menu-en.png)

The compose project menu: YAML and actions on every container.

![Compose files as tabs with line numbers: passwords are masked; “Show in full” and editing require the vault passphrase.](../assets/guide/docker-compose-yaml-en.png)

Compose files as tabs with line numbers: passwords are masked; “Show in full” and editing require the vault passphrase.

<a name="server-setup"></a>

## 67. Your own server: Kubernetes

A server enables device sync and collaboration. The client does not need one for local use. Neither the product website nor analytics is required to run your own server.

1. Prepare Kubernetes, Helm, PostgreSQL 16 and an HTTPS domain. A small installation can use the PostgreSQL bundled with the Helm chart; the full instructions below describe both options.

2. Download the source. Keep kubeconfig, the database password and SMTP password outside the repository. Create a namespace and a Secret containing your PostgreSQL URL from a private file.

3. Copy the example Helm values into a private directory. Configure the image repository and immutable digest, your domain, IngressClass, TLS and existing database Secret. Keep mandatory request signatures enabled.

4. Validate the values with helm lint and install the chart. The example below assumes external PostgreSQL and an already configured TLS Ingress; substitute your own domains and file paths.

5. The Ingress should pass only /v1, /healthz and /readyz, forward the /v1/events/ws WebSocket, accept request bodies up to 16 MiB and never rewrite the path, query or body: requests are signed. Do not publish metrics port 9090 through the Ingress.

6. Check /readyz for readiness and /v1/meta for capabilities such as teams, corporate sign-in and shared notes. In the client enter the base HTTPS address without /v1, sign in or register and check sync on a second device.

7. All server settings in Helm come from values blocks: config (features, limits, quotas, tokens, Argon2), auth (corporate sign-in), mail, database (connection and pool), migrations and metrics. The chart turns them into CC\_\* variables in a ConfigMap; an empty "" is not passed and the server default applies. Keys without their own path (for example CC\_TEAMS\_ENABLED and the team limits) go into extraEnv. The mapping table is in “Your own server: configuration reference” and “Your own server: installation and parameters by method”.

8. For email, configure SMTP with TLS and a separate Secret (mail.transport: smtp); without mail, the administrator verifies addresses with admin verify-email. Teams are on by default, while sharing, shared notes and new-device protection are enabled with separate flags — see “Your own server: features, flags and limits”. Schedule PostgreSQL backups and verify restoration before upgrades.

### 1. Source and database Secret

Example for sh/bash/zsh. The database-url file contains your database connection string; the command reads it without printing its contents.

```text
git clone https://github.com/evsikovas/consolecrypt-server.git
cd consolecrypt-server
kubectl --kubeconfig /private/path/kubeconfig.yaml create namespace consolecrypt
kubectl --kubeconfig /private/path/kubeconfig.yaml -n consolecrypt create secret generic consolecrypt-database \
  --from-file=database-url=/private/path/database-url
```

### 2. Validate and install the Helm chart

Complete your private values.yaml using the full instructions first. The example works with Helm 3 and 4. Back up the database before upgrading: a Helm rollback does not undo migrations.

```text
helm lint server/helm/consolecrypt-server -f /private/path/values.yaml
helm upgrade --install consolecrypt server/helm/consolecrypt-server \
  --namespace consolecrypt \
  --kubeconfig /private/path/kubeconfig.yaml \
  -f /private/path/values.yaml \
  --history-max 10 --wait --timeout 10m
```

### 2a. Mail and core flags in values.yaml

A fragment of the private values file. The SMTP password lives in an existing Secret; trustProxyHeaders: auto trusts X-Forwarded-For whenever the Ingress is enabled.

```text
config:
  registrationOpen: true
  requireEmailVerification: true
  requireRequestProof: true
  trustProxyHeaders: auto
mail:
  transport: smtp
  from: "ConsoleCrypt <no-reply@example.com>"
  smtp:
    host: smtp.example.com
    port: 587
    tls: starttls
    username: mailer@example.com
    existingSecret: consolecrypt-smtp
    existingSecretPasswordKey: smtp-password
metrics:
  enabled: true
```

### 3. Check the running API

Use your own domain. /readyz confirms database readiness; /v1/meta reports the server version and protocol.

```text
curl --fail https://sync.example.com/readyz
curl --fail https://sync.example.com/v1/meta
```

[How to set any parameter: Compose, docker run, Helm, JSON, systemd →](#server-settings)

[Every server parameter: Helm paths, defaults, allowed values →](#server-reference)

[Source file on GitHub: HOSTING.md — full Helm install, HTTPS, email, backups ↗](https://github.com/evsikovas/consolecrypt-server/blob/main/docs/public/HOSTING.md)

> **Keep in mind**
>
> Accounts on different servers are independent. The server stores encrypted data and operational metadata, never decrypts your vault and never carries SSH connections. Back up existing vaults before moving them.

![Client connection: choose a server or start working locally.](../assets/guide/welcome-en.png)

Client connection: choose a server or start working locally.

![Sync: the connected profile, status and actions for checking data exchange.](../assets/guide/sync-en.png)

Sync: the connected profile, status and actions for checking data exchange.

<a name="server-docker"></a>

## 68. Your own server: Docker Compose

Run ConsoleCrypt on a single Linux server without Kubernetes: a prebuilt server image, PostgreSQL 16 and Caddy for HTTPS. Database data and certificates are kept in persistent Docker volumes.

1. Prepare an AMD64 or ARM64 Linux server with Docker Engine, Docker Compose 2.24.4 or newer, Git and Python 3.9 or newer. Point your domain’s DNS at the server and make inbound TCP ports 80 and 443 available for HTTPS (Caddy uses UDP 443 for optional HTTP/3). No other proxy may hold these ports.

2. Download the example and run the configuration generator. It creates random database passwords and a private server.env outside the repository, asks for SMTP settings and refuses to overwrite an existing file. Keep this file when upgrading.

3. Validate the configuration and start the https profile. Compose downloads the prebuilt server image and starts PostgreSQL and Caddy. Rust builds and Helm are not required; the server runs database migrations on startup.

4. Check /readyz and /v1/meta through your HTTPS domain. PostgreSQL does not publish a host port; the API’s HTTP port is bound to 127.0.0.1 only. Clients connect through Caddy; do not expose port 8080 to the internet.

5. In the client, choose your own server and enter https://sync.example.com without /v1. Create an account, check email delivery and sync between two devices. This example requires email verification; without SMTP (the generator with --mail-disabled) the administrator verifies an address with admin verify-email. To close registration, set CC\_REGISTRATION\_OPEN=false in server.env and recreate the server service.

6. Check capabilities in /v1/meta. The Compose example pins the image by digest. Set sharing flags in server.env. Put options missing from compose.yaml, including team limits and enterprise sign-in, in compose.override.yaml.

7. If the host already runs your own HTTPS reverse proxy, drop --profile https and point the proxy at http://127.0.0.1:8080 (CC\_HTTP\_PORT changes the port). The proxy must overwrite X-Forwarded-For, forward the /v1/events/ws WebSocket, accept bodies up to 16 MiB and never change the path, query or body of signed requests.

8. Schedule PostgreSQL backups and test restoration (commands are in “Your own server: backups, upgrades and commands”). Before upgrading, save the database, private configuration and current image digest. The Compose project name is consolecrypt-selfhost: another name creates another database. Restarting containers preserves data; down -v and docker volume prune delete it.

### 1. Example and private configuration

Commands for a Linux terminal, Bash or zsh. Replace sync.example.com with your domain. The generator requests the SMTP password without displaying it.

```text
git clone --depth 1 https://github.com/evsikovas/consolecrypt-server.git consolecrypt-server-docker
cd consolecrypt-server-docker
export CC_INSTALL_DIR="$HOME/.config/consolecrypt-docker"
export CC_API_DOMAIN="sync.example.com"
python3 server/deploy/docker/init-config.py \
  --directory "$CC_INSTALL_DIR" --domain "$CC_API_DOMAIN"
```

### 2. Start with HTTPS

In the same terminal, define the cc\_compose helper. config --quiet validates the file without printing passwords; Caddy obtains a certificate for your chosen domain.

```text
cc_compose() {
  docker compose --env-file "$CC_INSTALL_DIR/server.env" \
    -f server/deploy/docker/compose.yaml --profile https "$@"
}
cc_compose config --quiet
cc_compose pull
cc_compose up -d --wait --wait-timeout 180
cc_compose ps
```

### 3. Check and connect your client

Expect HTTP 200, ready from /readyz and version JSON from /v1/meta. Use the same domain with https:// in the client. If the certificate is not ready yet, check DNS, ports and Caddy logs using the full instructions.

```text
curl --fail "https://$CC_API_DOMAIN/readyz"
curl --fail "https://$CC_API_DOMAIN/v1/meta"
```

[Which key goes into server.env and which into compose.override.yaml →](#server-settings-compose)

[Every server parameter: Helm paths, defaults, allowed values →](#server-reference)

[Source file on GitHub: HOSTING.md — full Docker installation ↗](https://github.com/evsikovas/consolecrypt-server/blob/main/docs/public/HOSTING.md#docker-compose)

> **Keep in mind**
>
> This Compose setup runs the sync server. It never decrypts vaults or carries SSH traffic. The private server.env contains passwords: do not publish it or attach it to reports. Do not run the generator again for an existing database. To change SMTP settings, edit server.env and recreate the server container; no image rebuild is needed.

![Choose your own server in the client and enter its HTTPS address.](../assets/guide/welcome-en.png)

Choose your own server in the client and enter its HTTPS address.

<a name="server-settings"></a>

## 69. Your own server: installation and parameters by method

Every server setting is a CC\_\* variable; the full list with Helm paths, defaults and allowed values is in “Your own server: configuration reference”. This chapter shows where to put a key for each installation method (Docker Compose, docker run, Helm, a JSON file and systemd), how to apply and verify a change, and worked examples: shared notes and teams, sign-in with Entra ID and Active Directory, switching limits to enforce, raising quotas.

| Method | Where to put it | How to apply |
| --- | --- | --- |
| Docker Compose: keys compose.yaml interpolates with ${…} | The private server.env | cc\_compose up -d --wait --wait-timeout 180 server |
| Docker Compose: every other key and keys with a fixed value in compose.yaml | services.server.environment in a private compose.override.yaml (a second -f in cc\_compose) | The same command; override values replace the same keys of compose.yaml |
| docker run | -e CC\_KEY=value or --env-file with a private file | Recreate the container: docker rm -f, then the same docker run |
| Kubernetes / Helm | The config, auth, mail, database, migrations and metrics blocks of the values file; keys without a Helm path go into extraEnv | helm upgrade with the complete values file; pods roll automatically when the settings change |
| Binary / systemd | A private JSON file (--config or CC\_CONFIG\_FILE) or Environment= in the unit file | systemctl restart consolecrypt-server: nothing is reloaded on the fly |
| Corporate sign-in secrets | Files only: CC\_OIDC\_CLIENT\_SECRET\_FILE, CC\_OIDC\_TOKEN\_KEY\_FILE, CC\_LDAP\_BIND\_PASSWORD\_FILE and the certificates CC\_OIDC\_CA\_FILE, CC\_LDAP\_CA\_FILE | Mount read-only, readable by UID 65532, restart the server |

**In this chapter** [Rules for every method](#server-settings-rules) · [Docker Compose](#server-settings-compose) · [Plain docker run](#server-settings-docker-run) · [Kubernetes: Helm](#server-settings-helm) · [JSON file, binary and systemd](#server-settings-native) · [Example: shared notes and teams](#server-settings-example-notes) · [Example: corporate sign-in with Entra ID](#server-settings-example-entra) · [Example: Active Directory (LDAP) sign-in](#server-settings-example-ldap) · [Example: request limits from observe to enforce](#server-settings-example-limits) · [Example: raising quotas](#server-settings-example-quotas)

<a id="server-settings-rules"></a>

### Rules for every method

- Parameter names are the same everywhere: the `CC_*` variables of
  [“Your own server: configuration reference”](#server-reference).
- The process environment wins over the JSON file; an empty variable means "not
  set" (the default applies).
- A variable with a typo in its name is silently ignored; an invalid **value**
  stops the start with `invalid configuration: <KEY>: …`.
- Changes apply only after a restart (except `admin limits set`).
- Enterprise secrets are files only (`*_FILE`); database and SMTP passwords go
  through the environment or a private JSON file. There are no other `*_FILE`
  variants.

To verify: the `starting` log line shows the effective configuration (passwords
redacted); `/v1/meta` shows registration, address verification, sign-in mode,
teams and device protection; `admin limits show` and `admin auth status` show
limits, quotas and sign-in.

<a id="server-settings-compose"></a>

### Docker Compose

Compose passes the server only the `environment:` block of the `server`
service. `server.env` is interpolated into `compose.yaml` (`--env-file`) but does
not reach the container itself: `CC_LIMIT_PUSH_ACCOUNT_RATE=600/min` in
`server.env` changes nothing unless `compose.yaml` uses it.

1. **Keys changed in `server.env`** — written as `${KEY:-value}` in
   `compose.yaml`: `CC_DATABASE_PASSWORD`, `CC_RUN_MIGRATIONS`,
   `CC_REGISTRATION_OPEN`, `CC_MAIL_TRANSPORT`, `CC_MAIL_FROM`, `CC_SMTP_HOST`,
   `CC_SMTP_PORT`, `CC_SMTP_TLS`, `CC_SMTP_USERNAME`, `CC_SMTP_PASSWORD`, the seven
   sharing flags, `CC_DEVICE_PROTECTION_ENABLED`, `CC_NEW_DEVICE_MAIL_ENABLED`,
   `CC_DEVICE_QUARANTINE_DAYS`, `CC_TEAMS_ENABLED`, `CC_RATE_LIMIT_MODE`,
   `CC_QUOTAS_V2_ENABLED`, `CC_MAX_DEVICES_PER_ACCOUNT`, `CC_MAX_VAULT_OBJECTS`,
   plus Compose's own `CC_SERVER_VERSION`, `CC_SERVER_IMAGE`, `CC_DOMAIN`,
   `CC_HTTP_PORT`, `CC_POSTGRES_ADMIN_PASSWORD`. Quote values containing `$`, `#`,
   spaces or quotes with single quotes.
2. **Every other key goes into a private `compose.override.yaml`** next to
   `server.env` — keys that `compose.yaml` does not list (`CC_LIMIT_*`,
   `CC_MAX_VAULT_BYTES`, `CC_MAX_TEAM_MEMBERS`, `CC_AUTH_*`, `CC_OIDC_*`,
   `CC_LDAP_*`, retention…) and keys it hard-codes (`CC_DATABASE_URL`,
   `CC_DATABASE_CONNECT_TIMEOUT_SECS`, `CC_LISTEN_ADDR`, `CC_METRICS_LISTEN`,
   `CC_PUBLIC_URL`, `CC_REQUIRE_EMAIL_VERIFICATION`, `CC_REQUIRE_REQUEST_PROOF`,
   `CC_TRUST_PROXY_HEADERS`, `CC_EVENT_BUS`, `CC_HSTS`, `CC_LOG_FORMAT`). The
   override's `environment:` replaces values of the same name. Write values as
   quoted strings and paths as absolute paths, and include the file with a
   second `-f` in every command:

   ```sh
   cc_compose() {
     docker compose --env-file "$CC_INSTALL_DIR/server.env" \
       -f "$CC_COMPOSE_FILE" -f "$CC_INSTALL_DIR/compose.override.yaml" \
       --profile https "$@"
   }
   ```

   An `env_file:` entry on the service works too, but `compose.yaml`'s
   `environment:` wins over `env_file`, so the keys listed above still belong in
   `environment:`.
3. **Secret files** (enterprise `*_FILE` keys and CA certificates): non-Swarm
   Compose mounts `secrets:` as plain files at `/run/secrets/<name>` with the host
   owner and mode. The image runs as UID 65532, so
   `sudo chown 65532:65532 "$CC_INSTALL_DIR"/secrets/*` and
   `sudo chmod 0400 "$CC_INSTALL_DIR"/secrets/*`. A read-only bind mount
   (`…/secrets:/run/secrets/consolecrypt:ro`) works as well.
4. **Apply and verify**:

   ```sh
   cc_compose config --quiet
   cc_compose up -d --wait --wait-timeout 180 server
   cc_compose logs --no-log-prefix server | grep '"starting"' | tail -n 1
   curl --fail --silent --show-error "$CC_API_ORIGIN/v1/meta" | python3 -m json.tool
   cc_compose exec -T server /usr/local/bin/consolecrypt-server admin limits show
   ```

   `up -d` recreates the container only when its configuration changed; volume
   data is kept. Never use `down -v`.

<a id="server-settings-docker-run"></a>

### Plain docker run

Pass keys with `-e KEY=value` or `--env-file`. Note that `docker run --env-file`
takes values literally and **does not strip quotes**, so the quoted `server.env`
written by `init-config.py` does not fit it — write unquoted values. Passwords are
easier to keep in a private JSON file mounted read-only:

```sh
sudo install -d -m 0750 /etc/consolecrypt
sudo install -m 0400 -o 65532 -g 65532 server.json /etc/consolecrypt/server.json
docker run -d --name consolecrypt-server --restart unless-stopped \
  --read-only --cap-drop ALL --security-opt no-new-privileges:true \
  -p 127.0.0.1:8080:8080 \
  -v /etc/consolecrypt/server.json:/etc/consolecrypt/server.json:ro \
  -v /etc/consolecrypt/secrets:/run/secrets/consolecrypt:ro \
  -e CC_TRUST_PROXY_HEADERS=true \
  "ghcr.io/evsikovas/consolecrypt-server:$CC_SERVER_VERSION" \
  --config /etc/consolecrypt/server.json serve
```

`CC_SERVER_VERSION` is the server release (as in the Docker Compose example).
The image already sets `CC_LISTEN_ADDR=0.0.0.0:8080`,
`CC_METRICS_LISTEN=0.0.0.0:9090`, `CC_LOG_FORMAT=json` and `CC_SOURCE_CODE_URL`;
container environment wins over the JSON file, so change these four with `-e`.
To change parameters, `docker rm -f consolecrypt-server` and run the same
`docker run` again (data lives in PostgreSQL). Admin commands:
`docker exec consolecrypt-server /usr/local/bin/consolecrypt-server --config
/etc/consolecrypt/server.json admin …`.

<a id="server-settings-helm"></a>

### Kubernetes: Helm

The chart turns values blocks into `CC_*` variables: non-secret ones into a
ConfigMap, the database URL and SMTP password into a Secret or `secretKeyRef`
references to yours. The "Helm" column of [“Your own server: configuration reference”](#server-reference)
maps every key. Empty strings are omitted, so the server default applies.

| What | Where in values |
|---|---|
| flags, tokens, quotas, limits, WebSocket, maintenance, logging | `config.*` (`config.rateLimit.limits` → `CC_LIMIT_*`) |
| enterprise sign-in | `auth.*`; secrets `auth.oidc.existingSecret` / `auth.ldap.existingSecret` |
| mail | `mail.*`; password `mail.smtp.existingSecret` |
| database | `database.*` or `postgresql.*`; migrations `migrations.*` |
| metrics | `metrics.enabled` (`CC_METRICS_LISTEN`) |
| keys without a chart path (`CC_TEAMS_ENABLED`, `CC_MAX_TEAMS_PER_ACCOUNT`, `CC_MAX_TEAM_MEMBERS`, `RUST_LOG`, `OTEL_*`, an external `CC_DATABASE_PASSWORD`) | `extraEnv` |

```yaml
extraEnv:
  - name: CC_MAX_TEAM_MEMBERS
    value: "50"
  - name: CC_DATABASE_PASSWORD          # external database password apart from the URL
    valueFrom:
      secretKeyRef: {name: consolecrypt-database, key: password}
```

`extraEnv` (the container's `env`) wins over the chart ConfigMap (`envFrom`);
`extraEnvFrom` is added after the chart ConfigMap and overrides it as well. Use
this only for keys without their own path, or values and effective settings drift
apart. Apply with `helm upgrade` and the **complete** private values file — pods
roll by themselves because the ConfigMap checksum changes; after changing the
content of an existing Secret, run `kubectl rollout restart
deployment/consolecrypt`. `kubectl get configmap consolecrypt -o yaml` shows the
non-secret `CC_*` values as the pod sees them.

<a id="server-settings-native"></a>

### JSON file, binary and systemd

Without containers keep settings in a private JSON file (`--config
/etc/consolecrypt/server.json` or `CC_CONFIG_FILE`): one JSON object, string values
only, mode `0600` or `0400`, owned by the service user. An unknown or duplicated
key, invalid JSON or an unreadable file stops the start without printing the
content. `CC_LOG`, `RUST_LOG` and `OTEL_*` are not accepted in the file — set them
in the service environment with a drop-in (`sudo systemctl edit
consolecrypt-server`, `[Service]` / `Environment=CC_LOG=info,sqlx=warn`). See
[server.example.json](https://github.com/evsikovas/consolecrypt-server/blob/main/server/deploy/native/server.example.json), the
[systemd unit](https://github.com/evsikovas/consolecrypt-server/blob/main/server/deploy/native/consolecrypt-server.service) and the
[native README](https://github.com/evsikovas/consolecrypt-server/blob/main/server/deploy/native/README.md). After editing:
`sudo systemctl restart consolecrypt-server`, then
`sudo -u consolecrypt consolecrypt-server --config /etc/consolecrypt/server.json healthcheck`.
If neither `CC_DATABASE_PASSWORD` nor the URL holds the database password, the
driver reads the standard `PGPASSWORD` from the service environment.

<a id="server-settings-example-notes"></a>

### Example: shared notes and teams

Shared notes need the main sharing flag; teams are on by default and independent
of it. Docker Compose, `server.env` (then `cc_compose up -d --wait
--wait-timeout 180 server`):

```dotenv
CC_OBJECT_SHARING_ENABLED=true
CC_SHARED_NOTES_ENABLED=true
CC_TEAMS_ENABLED=true
```

Team limits in `compose.override.yaml`:

```yaml
services:
  server:
    environment:
      CC_MAX_TEAMS_PER_ACCOUNT: "20"
      CC_MAX_TEAM_MEMBERS: "50"
```

Helm:

```yaml
config:
  requireRequestProof: true
  objectSharingEnabled: true
  sharedNotesEnabled: true
extraEnv:
  - name: CC_TEAMS_ENABLED
    value: "true"
  - name: CC_MAX_TEAM_MEMBERS
    value: "50"
```

JSON: `"CC_OBJECT_SHARING_ENABLED": "true", "CC_SHARED_NOTES_ENABLED": "true",
"CC_MAX_TEAM_MEMBERS": "50"`. Check `capabilities.teams: true` in `/v1/meta`; the
client sees note support in `/v1/shares/capabilities` (`supports_notes_v1`).

<a id="server-settings-example-entra"></a>

### Example: corporate sign-in with Entra ID

Register the app as described in [“Your own server: corporate sign-in recipes”](#server-idp-entra)
with the redirect URI `https://sync.example.org/v1/auth/oidc/callback`.

Docker Compose — secrets:

```sh
mkdir -p "$CC_INSTALL_DIR/secrets"
( umask 077
  openssl rand -hex 32 > "$CC_INSTALL_DIR/secrets/oidc-token-key"
  read -rs CC_SECRET && printf '%s' "$CC_SECRET" > "$CC_INSTALL_DIR/secrets/oidc-client-secret"
  unset CC_SECRET )
sudo chown 65532:65532 "$CC_INSTALL_DIR"/secrets/*
sudo chmod 0400 "$CC_INSTALL_DIR"/secrets/*
```

`$CC_INSTALL_DIR/compose.override.yaml` (replace
`/home/admin/.config/consolecrypt-docker` with your `$CC_INSTALL_DIR`):

```yaml
services:
  server:
    environment:
      CC_PUBLIC_URL: https://sync.example.org
      CC_AUTH_MODE: enterprise
      CC_AUTH_PROVIDER: oidc
      CC_AUTH_DISPLAY_NAME: Example SSO
      CC_AUTH_ALLOWED_DOMAINS: example.org
      CC_OIDC_PRESET: entra
      CC_OIDC_ISSUER: https://login.microsoftonline.com/<tenant-id>/v2.0
      CC_OIDC_CLIENT_ID: <application-client-id>
      CC_OIDC_REQUIRED_CLAIM: roles=ConsoleCrypt.User
      CC_OIDC_CLIENT_SECRET_FILE: /run/secrets/oidc-client-secret
      CC_OIDC_TOKEN_KEY_FILE: /run/secrets/oidc-token-key
    secrets: [oidc-client-secret, oidc-token-key]
secrets:
  oidc-client-secret:
    file: /home/admin/.config/consolecrypt-docker/secrets/oidc-client-secret
  oidc-token-key:
    file: /home/admin/.config/consolecrypt-docker/secrets/oidc-token-key
```

Then `cc_compose config --quiet`, `cc_compose up -d --wait --wait-timeout 180
server` and `cc_compose exec -T server /usr/local/bin/consolecrypt-server admin
auth test`. The example Caddy serves only the API, so mail links to
`https://sync.example.org/account` answer 404; the codes in mails work in the app.

Helm:

```sh
cc_kubectl create secret generic consolecrypt-oidc \
  --from-file=client-secret="$CC_INSTALL_DIR/secrets/oidc-client-secret" \
  --from-file=token-key="$CC_INSTALL_DIR/secrets/oidc-token-key"
```

```yaml
config:
  publicUrl: https://sync.example.org
auth:
  mode: enterprise
  provider: oidc
  displayName: Example SSO
  allowedDomains: [example.org]
  oidc:
    preset: entra
    issuer: https://login.microsoftonline.com/<tenant-id>/v2.0
    clientId: <application-client-id>
    requiredClaim: roles=ConsoleCrypt.User
    existingSecret: consolecrypt-oidc
```

JSON or systemd: the same keys as the override file; the `*_FILE` paths point at
files with mode `0400` owned by the service user.

<a id="server-settings-example-ldap"></a>

### Example: Active Directory (LDAP) sign-in

Prepare the service account and certificate as in
[“Your own server: corporate sign-in recipes”](#server-idp-ldap). Docker Compose,
`compose.override.yaml` (`ldap-bind-password` and `ad-ca.pem` in
`$CC_INSTALL_DIR/secrets`, owner 65532, mode `0400`):

```yaml
services:
  server:
    environment:
      CC_AUTH_MODE: enterprise
      CC_AUTH_PROVIDER: ldap
      CC_AUTH_DISPLAY_NAME: ACME
      CC_AUTH_ALLOWED_DOMAINS: acme.com
      CC_LDAP_URL: ldaps://dc1.acme.local:636
      CC_LDAP_CA_FILE: /run/secrets/ad-ca.pem
      CC_LDAP_BIND_DN: CN=svc-consolecrypt,OU=Service,DC=acme,DC=local
      CC_LDAP_BIND_PASSWORD_FILE: /run/secrets/ldap-bind-password
      CC_LDAP_BASE_DN: DC=acme,DC=local
      CC_LDAP_REQUIRED_GROUP: CN=ConsoleCrypt,OU=Groups,DC=acme,DC=local
      CC_LDAP_MAX_FAILURES: "3"
      CC_LDAP_FAILURE_WINDOW_MINUTES: "30"
    secrets: [ldap-bind-password, ad-ca.pem]
secrets:
  ldap-bind-password:
    file: /home/admin/.config/consolecrypt-docker/secrets/ldap-bind-password
  ad-ca.pem:
    file: /home/admin/.config/consolecrypt-docker/secrets/ad-ca.pem
```

The container must resolve the domain controller's DNS name (add `dns:` or
`extra_hosts:` to the service if Docker uses another resolver). Look a user up
without a password: `cc_compose exec -T server /usr/local/bin/consolecrypt-server
admin auth test --login alice@acme.com`.

Helm:

```sh
cc_kubectl create secret generic consolecrypt-ldap \
  --from-file=bind-password="$CC_INSTALL_DIR/secrets/ldap-bind-password" \
  --from-file=ca.pem="$CC_INSTALL_DIR/secrets/ad-ca.pem"
```

```yaml
auth:
  mode: enterprise
  provider: ldap
  displayName: ACME
  allowedDomains: [acme.com]
  ldap:
    url: ldaps://dc1.acme.local:636
    bindDn: CN=svc-consolecrypt,OU=Service,DC=acme,DC=local
    baseDn: DC=acme,DC=local
    requiredGroup: CN=ConsoleCrypt,OU=Groups,DC=acme,DC=local
    maxFailures: 3
    failureWindowMinutes: 30
    existingSecret: consolecrypt-ldap
    caKey: ca.pem
```

<a id="server-settings-example-limits"></a>

### Example: request limits from observe to enforce

1. For a week after upgrading watch `cc_rate_limit_observed_total{limiter}`
   (the metrics port; the Docker example turns it off — enable `CC_METRICS_LISTEN`
   in the override and publish the port on `127.0.0.1` only) or the
   `limit_exceeded` audit events.
2. If ordinary users hit a limit, raise it (e.g.
   `CC_LIMIT_PUSH_ACCOUNT_RATE=600/min`) or override it for one account with
   `admin limits set`.
3. Switch the mode. Docker Compose: `CC_RATE_LIMIT_MODE=enforce` in `server.env`,
   raised limits in `compose.override.yaml`:

```yaml
services:
  server:
    environment:
      CC_METRICS_LISTEN: 0.0.0.0:9090
      CC_LIMIT_PUSH_ACCOUNT_RATE: "600/min"
      CC_LIMIT_PUSH_ACCOUNT_BURST: "600"
      CC_LIMIT_RECIPIENT_LOOKUP_ACCOUNT_PER_DAY: "100"
    ports:
      - "127.0.0.1:9090:9090"
```

Helm:

```yaml
config:
  rateLimit:
    mode: enforce
    limits:
      push_account: {rate: "600/min", burst: 600}
      recipient_lookup_account: {perDay: 100}
```

After the restart `admin limits show` starts with `request limits: enforce` and
lists the effective values (account overrides are marked `*`); refusals are
counted by `cc_rate_limited_total{limiter}`.

<a id="server-settings-example-quotas"></a>

### Example: raising quotas

Server-wide. Docker Compose: `CC_MAX_VAULT_OBJECTS` and
`CC_MAX_DEVICES_PER_ACCOUNT` in `server.env`, the rest in the override:

```dotenv
CC_MAX_VAULT_OBJECTS=200000
CC_MAX_DEVICES_PER_ACCOUNT=40
```

```yaml
services:
  server:
    environment:
      CC_MAX_VAULT_BYTES: "4294967296"
      CC_MAX_VAULTS_PER_ACCOUNT: "100"
      CC_NEW_DEVICES_PER_ACCOUNT_PER_DAY: "20"
```

Helm:

```yaml
config:
  quotas:
    maxVaultBytes: 4294967296
    maxVaultsPerAccount: 100
    maxVaultObjects: 200000
    maxDevicesPerAccount: 40
    newDevicesPerAccountPerDay: 20
```

One account, without a restart (applies within 30 seconds):

```sh
cc_compose exec -T server /usr/local/bin/consolecrypt-server admin limits set \
  --email user@example.org max_vault_bytes=4294967296 max_vault_objects=200000
cc_compose exec -T server /usr/local/bin/consolecrypt-server admin limits show --email user@example.org
```

`CC_MAX_DEVICES_PER_ACCOUNT` cannot exceed 64 and `CC_MAX_VAULT_BYTES` cannot be
below 1 MiB. Plan PostgreSQL disk space for the per-vault quota and the number of
accounts.

[Source file on GitHub: HOSTING.md ↗](https://github.com/evsikovas/consolecrypt-server/blob/main/docs/public/HOSTING.md)

> **Keep in mind**
>
> server.env, an override file with secrets, the values file and the JSON file contain passwords: never publish them and never print docker compose config without --quiet. Access to the Docker daemon or to cluster Secrets reveals these values — limit it to administrators.

<a name="server-enterprise"></a>

## 70. Your own server: corporate sign-in and shared notes

The server can run in enterprise mode: accounts sign in only through an OpenID Connect IdP or Active Directory / LDAP. It is part of the open-source server, with no separate build or licence. Encryption, vaults, devices, sharing and teams work in both modes.

| Key (Helm) | Default | What it does |
| --- | --- | --- |
| CC\_AUTH\_MODE (auth.mode) | standard | standard — email and account password; enterprise — only through the IdP or directory |
| CC\_AUTH\_PROVIDER (auth.provider) | — | oidc or ldap; required in enterprise mode |
| CC\_AUTH\_DISPLAY\_NAME (auth.displayName) | — | Label of the sign-in button in the app, up to 64 printable characters |
| CC\_AUTH\_ALLOWED\_DOMAINS (auth.allowedDomains) | any | Email domains separated by commas or spaces; needed to link existing accounts automatically, mandatory for google |
| CC\_AUTH\_AUTO\_CREATE (auth.autoCreate) | true | Create an account on the first sign-in; false refuses unknown users with 403 |
| CC\_AUTH\_RECHECK\_MINUTES (auth.recheckMinutes) | 15 | How often a user is re-checked with the IdP or directory, 1–1440 |
| CC\_AUTH\_RECHECK\_GRACE\_HOURS (auth.recheckGraceHours) | 24 | How long sessions survive while the IdP or directory is unreachable, 0–720 |
| CC\_PUBLIC\_URL (config.publicUrl) | — | Mandatory https://… for OIDC: the IdP returns the browser to CC\_PUBLIC\_URL/v1/auth/oidc/callback |
| CC\_OIDC\_\* (auth.oidc.\*), CC\_LDAP\_\* (auth.ldap.\*) | — | Provider settings, see the next chapter; ignored in standard mode |

1. Back up the database before updating the server. Migration 0011 adds tables. Check accounts with admin list-users.

2. OIDC: register the server with your IdP as a confidential client with the redirect URI https://&lt;server&gt;/v1/auth/oidc/callback, pick a preset (entra, adfs, keycloak, google, okta or generic) and put the client secret and a 32-byte refresh-token sealing key into a Secret. Set config.publicUrl.

3. LDAP / AD: use ldaps:// (or ldap:// with STARTTLS), a service account for searches and optionally a required group. Keep the server’s failed sign-in limit below the domain’s account lockout threshold.

4. Set auth.mode: enterprise (CC\_AUTH\_MODE=enterprise) and restart the server. On start it checks the IdP or directory and fails with a clear error; admin auth status and admin auth test repeat the checks. With Docker Compose, put the CC\_AUTH\_\*, CC\_OIDC\_\* and CC\_LDAP\_\* keys and secret files into a separate compose.override.yaml; secret files must be readable by the container user (UID 65532), and OIDC needs CC\_PUBLIC\_URL.

5. After the switch, registration, sign-in, password reset and password change answer enterprise\_auth\_required, and sessions opened with a password stop refreshing: every user signs in once through the IdP or AD. An existing password account is linked automatically only if its domain is in allowedDomains (CC\_AUTH\_ALLOWED\_DOMAINS); otherwise sign-in fails with identity\_conflict and the administrator links it with admin identity link (the OIDC sub or the AD objectGUID). Linking removes the account password and ends earlier sessions; devices and vaults are kept.

6. Employees disabled in the IdP or AD lose sync access within auth.recheckMinutes (15 by default) + 1 minute: their sessions are revoked and the app locks the profile. If the IdP or AD is unreachable, sessions keep working for auth.recheckGraceHours (24 hours by default), after which refresh answers idp\_unavailable until the source returns.

7. LDAP sign-in protects domain accounts from lockout: after 3 failed attempts in 15 minutes per login (and 30 per IP) the server answers 429 without contacting AD. Google Workspace requires the allowed-domain list and does not support the MFA check; Entra ID needs an issuer with the tenant id, /common is rejected.

8. There is no emergency password sign-in in enterprise mode. If the IdP or AD fails, temporarily switch back to CC\_AUTH\_MODE=standard and set a password with admin set-password --email … --password-stdin; once enterprise is on again, the password is removed at the user’s next sign-in. admin identity unlink removes a link, admin session revoke ends sessions, and admin list-users shows each account’s sign-in method.

9. Step-by-step recipes for Entra ID, AD FS, Keycloak, Google Workspace, Okta, any OIDC provider and Active Directory, the first-link rules and an error table are in the next chapter, “Your own server: corporate sign-in recipes”.

10. Shared notes are enabled separately with the sharedNotesEnabled flag (CC\_SHARED\_NOTES\_ENABLED) together with objectSharingEnabled, in either sign-in mode.

### Helm: sign-in with Entra ID

A fragment of your private values.yaml. Replace the identifiers and the Secret name with your own; keep secrets only in the Secret.

```text
config:
  publicUrl: https://sync.example.com
  objectSharingEnabled: true
  sharedNotesEnabled: true
auth:
  mode: enterprise
  provider: oidc
  displayName: Acme SSO
  allowedDomains: [example.com]
  oidc:
    preset: entra
    issuer: https://login.microsoftonline.com/<tenant-id>/v2.0
    clientId: <application-id>
    requiredClaim: groups=<group-object-id>
    existingSecret: consolecrypt-oidc
```

### Check the configuration

Kubernetes and Docker Compose (the cc\_compose helper from the Docker chapter). For LDAP, --login looks up the user, its group and disabled state; with --password-stdin it performs a real bind that counts towards the domain lockout policy. For OIDC, --login re-checks the account with the IdP right away.

```text
kubectl -n consolecrypt exec deployment/consolecrypt -- \
  /usr/local/bin/consolecrypt-server admin auth status
kubectl -n consolecrypt exec deployment/consolecrypt -- \
  /usr/local/bin/consolecrypt-server admin auth test --login alice@example.com

cc_compose exec -T server /usr/local/bin/consolecrypt-server admin auth status
cc_compose exec -T server /usr/local/bin/consolecrypt-server admin list-users
```

[Recipes: Entra ID, AD FS, Keycloak, Google Workspace, Okta, Active Directory →](#server-idp)

[Every CC\_AUTH\_\*, CC\_OIDC\_\* and CC\_LDAP\_\* key with its checks →](#server-reference-enterprise)

[Example: Entra ID with Docker Compose and Helm →](#server-settings-example-entra)

> **Keep in mind**
>
> The authorization server only proves identity. Neither the IdP, AD nor the sync server receives anything that decrypts a vault; after signing in, the device is an ordinary new device covered by new-device protection.

![How the client sees a server in enterprise mode with Active Directory.](../assets/guide/enterprise-login-ldap-en.png)

How the client sees a server in enterprise mode with Active Directory.

<a name="server-idp"></a>

## 71. Your own server: corporate sign-in recipes

The complete enterprise-mode guide: what the server needs from the IdP, step-by-step recipes for Microsoft Entra ID, AD FS 2016+, Keycloak, Google Workspace, Okta and any OIDC provider, Active Directory over LDAPS or STARTTLS, account linking at first sign-in, commands, deployment, a troubleshooting table and switching back to standard sign-in. In the examples the server is https://sync.acme.com and angle brackets mark your own values; keep secrets only in files and Secrets.

**In this chapter** [Encryption does not change](#server-idp-encryption) · [How it works](#server-idp-how) · [What the server needs from the IdP](#server-idp-needs) · [OIDC recipes](#server-idp-oidc) · [Microsoft Entra ID](#server-idp-entra) · [AD FS 2016+](#server-idp-adfs) · [Keycloak](#server-idp-keycloak) · [Google Workspace](#server-idp-google) · [Okta](#server-idp-okta) · [Any other OIDC provider](#server-idp-generic) · [Active Directory and LDAP](#server-idp-ldap) · [First sign-in and account linking](#server-idp-linking) · [Switching from standard to enterprise](#server-idp-switch) · [Start-up checks and admin commands](#server-idp-commands) · [Deployment](#server-idp-deployment) · [Troubleshooting](#server-idp-troubleshooting) · [Switching back to standard mode](#server-idp-standard) · [Errors for apps](#server-idp-errors)

<a id="server-idp-encryption"></a>

### Encryption does not change

The account password — or now the IdP or AD — only proves identity to the server.
Data is opened by the vault passphrase (Argon2id on the client), the Recovery Key
or approval from a trusted device. Neither the IdP, AD nor the server receives
anything that decrypts a vault. After an IdP/AD sign-in the device is an ordinary
new device, covered by new-device protection.

<a id="server-idp-how"></a>

### How it works

**OIDC.** The server is a confidential client of the IdP and the app is a public
client of the server, with PKCE (S256) on both legs. The app opens the system
browser at `/v1/auth/oidc/start`; the server redirects to the IdP with its own
`state`, `nonce` and PKCE; the IdP returns the browser to
`https://<server>/v1/auth/oidc/callback`; the server exchanges the code, verifies
the ID token (RS256/PS256/ES256 signature via JWKS, exact `iss`, `aud`, `azp`,
`exp`, `iat`, `nonce`, 60 s clock skew), the domain, group and MFA, and finds or
creates the account; the browser returns to the app with a one-time `login_code`
(60 s, bound to the app's PKCE and device). Only the server's
`/v1/auth/oidc/callback` is registered at the IdP; the app's loopback and
`consolecrypt://auth/callback` addresses are not.

**LDAP / AD.** The app sends the login (e-mail, UPN or `DOMAIN\user`) and the
domain password to `POST /v1/auth/ldap/login` over TLS. The server finds the user
with the service account, then binds as that user's DN with the given password.
The password is never stored or logged. "No such user" and "wrong password" look
the same.

**Account link.** An account is tied to an external identity — OIDC `(iss, sub)`
or the AD `objectGUID`. The e-mail is only an attribute: a changed address does
not break the account, and someone else's account with the same address is never
taken over (`identity_conflict`).

**Re-checks (leavers).** At most every `CC_AUTH_RECHECK_MINUTES` the server asks
the IdP (by refreshing the IdP refresh token) or AD (by searching the
`objectGUID`) whether the user may still work — on app token refresh and in a
background pass every minute for accounts with active sessions. A disabled or
deleted user, a user who left the group or lost the required claim, has all
sessions revoked; the app receives `account_disabled` and locks the synced
profile within `CC_AUTH_RECHECK_MINUTES` + 1 minute. While the IdP or AD is
unreachable, sessions keep working for `CC_AUTH_RECHECK_GRACE_HOURS` after the
last successful check; then refresh answers `503 idp_unavailable` (without
revoking) until the source is back.

<a id="server-idp-needs"></a>

### What the server needs from the IdP

| What | Value | Key |
|---|---|---|
| Public server URL | `https://sync.acme.com` (what users enter in the client, without `/v1`) | `CC_PUBLIC_URL` |
| Redirect URI at the IdP | `https://sync.acme.com/v1/auth/oidc/callback` — exactly `CC_PUBLIC_URL` + `/v1/auth/oidc/callback`, client type "Web" / confidential | — |
| Issuer | exactly as in `https://<issuer>/.well-known/openid-configuration` (the `issuer` field, with or without a trailing `/` as the IdP writes it) | `CC_OIDC_ISSUER` |
| Client ID | the registered application's id | `CC_OIDC_CLIENT_ID` |
| Client secret | a file with the secret; `client_secret_basic` or `client_secret_post` | `CC_OIDC_CLIENT_SECRET_FILE`, `CC_OIDC_TOKEN_AUTH_METHOD` |
| Refresh token sealing key | a file with 32 random bytes (`openssl rand -hex 32`) | `CC_OIDC_TOKEN_KEY_FILE` |
| Grant types | Authorization Code with PKCE S256, and Refresh Token | — |
| Scopes | `openid email profile offline_access` (presets have their own) | `CC_OIDC_SCOPES` |
| Claims in the **ID token** | `sub`; an e-mail (`email`, `preferred_username` or `upn`); `groups` or `roles` to restrict access; `amr`/`acr` for MFA | `CC_OIDC_EMAIL_CLAIM`, `CC_OIDC_REQUIRED_CLAIM`, `CC_OIDC_REQUIRE_MFA` |

At start-up the server checks: discovery over HTTPS, a matching `issuer`, HTTPS
`authorization_endpoint`, `token_endpoint` and `jwks_uri`, at least one RS256,
PS256 or ES256 key in the JWKS, and S256 if the IdP lists PKCE methods. Claims are
read only from the ID token (no userinfo call), so groups, roles and the e-mail
must be in the ID token. The IdP **refresh token** powers leaver re-checks; without
it users simply sign in through the IdP again every `CC_AUTH_RECHECK_GRACE_HOURS`,
and `admin auth test --login <email>` reports `no IdP refresh token stored
(request offline access)`.

<a id="server-idp-oidc"></a>

### OIDC recipes

All recipes assume the server at `https://sync.acme.com`, so the IdP redirect URI
is `https://sync.acme.com/v1/auth/oidc/callback`. Prepare the secret files first
(owned by the server process user — UID 65532 in the container):

```sh
install -d -m 700 /etc/consolecrypt/secrets
( umask 077
  openssl rand -hex 32 > /etc/consolecrypt/secrets/oidc-token-key
  # the IdP client secret, without a newline and without echoing it:
  read -rs CC_SECRET && printf '%s' "$CC_SECRET" > /etc/consolecrypt/secrets/oidc-client-secret
  unset CC_SECRET )
```

Do not rotate `oidc-token-key` without need: stored IdP refresh tokens become
unreadable and users sign in once more. Many IdPs expire client secrets: set a
reminder, then replace the file and restart the server. Keys shared by every
recipe:

```dotenv
CC_AUTH_MODE=enterprise
CC_AUTH_PROVIDER=oidc
CC_AUTH_DISPLAY_NAME=Acme SSO
CC_AUTH_ALLOWED_DOMAINS=acme.com
CC_PUBLIC_URL=https://sync.acme.com
CC_OIDC_CLIENT_SECRET_FILE=/etc/consolecrypt/secrets/oidc-client-secret
CC_OIDC_TOKEN_KEY_FILE=/etc/consolecrypt/secrets/oidc-token-key
```

<a id="server-idp-entra"></a>

### Microsoft Entra ID

1. Microsoft Entra admin center → **App registrations → New registration**: name
   "ConsoleCrypt Sync", **Accounts in this organizational directory only**
   (single tenant), redirect URI on the **Web** platform:
   `https://sync.acme.com/v1/auth/oidc/callback`. Do not pick "SPA" or "Mobile and
   desktop" — the server is a confidential client.
2. On **Overview** copy the **Application (client) ID** → `CC_OIDC_CLIENT_ID` and
   the **Directory (tenant) ID** → issuer
   `https://login.microsoftonline.com/<tenant-id>/v2.0`.
3. **Certificates & secrets → Client secrets → New client secret**: store the value
   (not the Secret ID) in `oidc-client-secret`. Note its expiry date.
4. **API permissions**: Microsoft Graph delegated `openid`, `email`, `profile`,
   `offline_access`; **Grant admin consent** so employees see no consent prompt.
5. **Token configuration → Add optional claim → ID → `email`**. The preset uses
   `preferred_username` (usually the UPN) as the e-mail; if UPNs differ from mail
   addresses, set `CC_OIDC_EMAIL_CLAIM=email` (users need the mail attribute).
6. Restrict access — one of:
   - **App roles** (recommended): **App roles → Create app role**, allowed member
     types Users/Groups, value `ConsoleCrypt.User`; then **Enterprise applications
     → ConsoleCrypt Sync → Users and groups → Add user/group** and assign the role
     to a group. On the server: `CC_OIDC_REQUIRED_CLAIM=roles=ConsoleCrypt.User`;
   - **groups claim**: **Token configuration → Add groups claim → Security
     groups**, **Group ID** in the ID token; on the server
     `CC_OIDC_REQUIRED_CLAIM=groups=<group-object-id>`. For users in more than 200
     groups Entra omits `groups` (overage) and the server logs a warning — use app
     roles or "Groups assigned to the application".
   Also set **Enterprise applications → Properties → Assignment required = Yes** so
   Entra issues no token to unassigned users.
7. MFA: require it with a **Conditional Access** policy for the app.
   `CC_OIDC_REQUIRE_MFA=true` additionally checks `amr`/`acr` in the ID token;
   enable it only after a test sign-in succeeds — if the IdP does not report the
   method, every sign-in gets `mfa_required`.

```dotenv
CC_OIDC_PRESET=entra
CC_OIDC_ISSUER=https://login.microsoftonline.com/<tenant-id>/v2.0
CC_OIDC_CLIENT_ID=<application-client-id>
CC_OIDC_REQUIRED_CLAIM=roles=ConsoleCrypt.User
```

The preset refuses `/common`, `/organizations` and `/consumers` issuers: a tenant
id is required. A user disabled in Entra can no longer refresh, and the server
revokes their sessions at the next re-check.

<a id="server-idp-adfs"></a>

### AD FS 2016+

1. AD FS Management → **Application Groups → Add Application Group → Server
   application** (or "Web browser accessing a web application" with a confidential
   client). Copy the Client Identifier → `CC_OIDC_CLIENT_ID`. Redirect URI:
   `https://sync.acme.com/v1/auth/oidc/callback`.
2. **Configure Application Credentials → Generate a shared secret** → the
   `oidc-client-secret` file.
3. Add a **Web API** to the group with identifier = the server's client id, an
   access control policy (e.g. "Permit specific group") and the permissions
   `openid`, `profile`, `email`, `allatclaims`.
4. Issuance Transform Rules of the Web API: "Send LDAP Attributes as Claims" —
   `E-Mail-Addresses → email`, `User-Principal-Name → upn`; to restrict by group,
   "Send Group Membership as a Claim" (e.g. `group` = `ConsoleCrypt`). The
   `allatclaims` scope (in the preset) puts these claims into the ID token.
5. If the AD FS certificate comes from an internal CA, put the root certificate
   (PEM) in `CC_OIDC_CA_FILE`.
6. The issuer is `https://adfs.acme.com/adfs` — check the `issuer` field of
   `https://adfs.acme.com/adfs/.well-known/openid-configuration`.

```dotenv
CC_OIDC_PRESET=adfs
CC_OIDC_ISSUER=https://adfs.acme.com/adfs
CC_OIDC_CLIENT_ID=<client-id>
CC_OIDC_EMAIL_CLAIM=upn
CC_OIDC_REQUIRED_CLAIM=group=ConsoleCrypt
CC_OIDC_CA_FILE=/etc/consolecrypt/secrets/adfs-ca.pem
# CC_OIDC_TOKEN_AUTH_METHOD=client_secret_post   # if AD FS rejects Basic
```

AD FS reports MFA in `amr` as `http://schemas.microsoft.com/claims/multipleauthn`,
which `CC_OIDC_REQUIRE_MFA=true` accepts.

<a id="server-idp-keycloak"></a>

### Keycloak

1. Pick the realm (e.g. `acme`) → **Clients → Create client**: OpenID Connect,
   Client ID `consolecrypt-server`, **Client authentication: On**, Standard flow:
   On, Direct access grants: Off.
2. **Valid redirect URIs**: `https://sync.acme.com/v1/auth/oidc/callback`.
   **Advanced → Proof Key for Code Exchange Code Challenge Method: S256**.
3. **Credentials** → client secret → the secret file.
4. E-mail: the `email` and `profile` client scopes must be Default for the client.
   Keycloak sends `email_verified`; an unverified address blocks automatic linking
   of an existing password account (`email_not_verified`).
5. Group: **Client scopes → consolecrypt-server-dedicated → Add mapper → By
   configuration → Group Membership**, Token Claim Name `groups`, **Full group
   path: Off** (otherwise the value is `/consolecrypt-users`), Add to ID token: On.
   Then `CC_OIDC_REQUIRED_CLAIM=groups=consolecrypt-users`. A client role with the
   "User Client Role" mapper works too.
6. Disable a user with **Users → Enabled: Off**: their refresh token stops working
   and the server revokes the sessions at the next re-check.

```dotenv
CC_OIDC_PRESET=keycloak
CC_OIDC_ISSUER=https://sso.acme.com/realms/acme
CC_OIDC_CLIENT_ID=consolecrypt-server
CC_OIDC_REQUIRED_CLAIM=groups=consolecrypt-users
```

<a id="server-idp-google"></a>

### Google Workspace

1. Google Cloud Console (a project of your organisation) → **APIs & Services →
   OAuth consent screen**: User type **Internal**, scopes `openid`, `email`,
   `profile`.
2. **Credentials → Create credentials → OAuth client ID → Web application**,
   authorized redirect URI `https://sync.acme.com/v1/auth/oidc/callback`. Client ID
   → `CC_OIDC_CLIENT_ID`, client secret → the file.
3. No issuer is needed (`https://accounts.google.com`). The preset requests offline
   access itself (`access_type=offline`, `prompt=consent`); Google rejects
   `offline_access` in `CC_OIDC_SCOPES` and the server refuses to start with it.
4. `CC_AUTH_ALLOWED_DOMAINS` is mandatory: only Workspace accounts whose ID token
   `hd` is in the list may sign in. A consumer Google account with a
   corporate-looking address has no `hd` and is refused.
5. Google puts neither groups nor MFA into the ID token: restrict who may use the
   app in the Admin console and enforce 2-Step Verification by Workspace policy.
   The server refuses `CC_OIDC_REQUIRE_MFA=true` for google.

```dotenv
CC_OIDC_PRESET=google
CC_AUTH_ALLOWED_DOMAINS=acme.com
CC_OIDC_CLIENT_ID=<client-id>.apps.googleusercontent.com
```

<a id="server-idp-okta"></a>

### Okta

1. Admin Console → **Applications → Create App Integration → OIDC - OpenID
   Connect → Web Application**. Grant types: Authorization Code and **Refresh
   Token**. Sign-in redirect URI: `https://sync.acme.com/v1/auth/oidc/callback`.
2. **Client authentication: Client secret**; turn on **Require PKCE as additional
   verification**. Client ID and secret → `CC_OIDC_CLIENT_ID` and the file.
3. **Assignments**: assign the app to a group. For a groups claim in the ID token:
   **Sign On → OpenID Connect ID Token → Groups claim** named `groups`, filter
   Matches regex `ConsoleCrypt.*` (on a custom authorization server add the
   `groups` claim under **Security → API → Authorization Servers → Claims**).
4. The issuer is the org domain (`https://acme.okta.com`) or an authorization
   server (`https://acme.okta.com/oauth2/default`) and must match `issuer` in
   discovery exactly. On a custom authorization server the access policy must
   allow the `offline_access` scope.

```dotenv
CC_OIDC_PRESET=okta
CC_OIDC_ISSUER=https://acme.okta.com
CC_OIDC_CLIENT_ID=<client-id>
CC_OIDC_REQUIRED_CLAIM=groups=ConsoleCrypt-Users
```

<a id="server-idp-generic"></a>

### Any other OIDC provider

Use `CC_OIDC_PRESET=generic` (the default) and check that: the client is
confidential with Authorization Code + PKCE S256 and Refresh Token and the
redirect URI above; the ID token is signed with RS256, PS256 or ES256 and carries
`sub`, an e-mail (`email` or another claim — `CC_OIDC_EMAIL_CLAIM`) and, if
needed, the group claim for `CC_OIDC_REQUIRED_CLAIM`; discovery
`<issuer>/.well-known/openid-configuration` is reachable over HTTPS (internal CA:
`CC_OIDC_CA_FILE`) and its `issuer` equals `CC_OIDC_ISSUER`. If the IdP rejects
the secret in a Basic header, set `CC_OIDC_TOKEN_AUTH_METHOD=client_secret_post`.
For MFA find out which `amr`/`acr` the IdP writes and list non-standard `acr`
values in `CC_OIDC_MFA_ACR_VALUES`.

```dotenv
CC_OIDC_PRESET=generic
CC_OIDC_ISSUER=https://idp.acme.com
CC_OIDC_CLIENT_ID=consolecrypt-server
CC_OIDC_SCOPES=openid email profile offline_access
CC_OIDC_REQUIRED_CLAIM=groups=consolecrypt-users
```

<a id="server-idp-ldap"></a>

### Active Directory and LDAP

1. **Service account** with minimal rights: an ordinary domain user can read the
   directory; no admin rights are needed. Use a non-expiring password (or your
   rotation procedure: update the file, restart the server). Store the password in
   `ldap-bind-password`, the DN in `CC_LDAP_BIND_DN`.
2. **LDAPS**: domain controllers need a certificate (AD CS "Domain Controller" or
   "Kerberos Authentication"). Export the root CA as PEM → `CC_LDAP_CA_FILE`. The
   host in `CC_LDAP_URL` must match the controller certificate (a DNS name, not an
   IP). Check from the server host:
   `openssl s_client -connect dc1.acme.local:636 -CAfile ad-ca.pem </dev/null`
   (expect `Verify return code: 0 (ok)`). With only port 389 available use
   `ldap://dc1.acme.local:389` and `CC_LDAP_STARTTLS=true`; plain `ldap://` without
   TLS is refused.
3. **Search filter**: by default a user is found by `mail`, `userPrincipalName` or
   `sAMAccountName`, so people may type an e-mail, a UPN or `ACME\alice`. Several
   matches refuse the sign-in. A custom filter must contain `{login}`.
4. **Access group**, e.g. `CN=ConsoleCrypt,OU=Groups,DC=acme,DC=local`; nested
   groups count through the AD rule `LDAP_MATCHING_RULE_IN_CHAIN`. Membership is
   checked at sign-in and every re-check.
5. **Stable id**: `objectGUID` — a changed e-mail, UPN or account rename does not
   break the link. For `admin identity link` take it with
   `(Get-ADUser alice).ObjectGUID`. Disabled accounts (`userAccountControl` with
   `ACCOUNTDISABLE`) cannot sign in and lose their sessions at the next re-check.
6. **Test the search** before switching (the password is prompted, not passed as
   an argument):
   `ldapsearch -H ldaps://dc1.acme.local:636 -D '<service account DN>' -W -b 'DC=acme,DC=local' '(sAMAccountName=alice)' mail objectGUID userAccountControl`.
7. **Domain lockout policy**: keep `CC_LDAP_MAX_FAILURES` below the lockout
   threshold (see below).

```dotenv
CC_AUTH_MODE=enterprise
CC_AUTH_PROVIDER=ldap
CC_AUTH_DISPLAY_NAME=ACME
CC_AUTH_ALLOWED_DOMAINS=acme.com
CC_LDAP_URL=ldaps://dc1.acme.local:636
CC_LDAP_CA_FILE=/etc/consolecrypt/secrets/ad-ca.pem
CC_LDAP_BIND_DN=CN=svc-consolecrypt,OU=Service,DC=acme,DC=local
CC_LDAP_BIND_PASSWORD_FILE=/etc/consolecrypt/secrets/ldap-bind-password
CC_LDAP_BASE_DN=DC=acme,DC=local
CC_LDAP_REQUIRED_GROUP=CN=ConsoleCrypt,OU=Groups,DC=acme,DC=local
CC_LDAP_MAX_FAILURES=3
CC_LDAP_FAILURE_WINDOW_MINUTES=30
```

An empty password is refused before AD is contacted (it would be an anonymous
bind). The server is built for Active Directory; with another LDAP directory set
your own `CC_LDAP_USER_FILTER`, `CC_LDAP_EMAIL_ATTR` and a stable
`CC_LDAP_ID_ATTR` (such as `entryUUID`); `CC_LDAP_REQUIRED_GROUP` uses the AD rule
`LDAP_MATCHING_RULE_IN_CHAIN`, which another directory may not support — test with
`admin auth test --login`.

**Lockout guard.** Failed binds count towards the domain lockout policy, so an
attacker could lock employees out through `/v1/auth/ldap/login`. The server counts
attempts in PostgreSQL (shared by all replicas) per typed login and per directory
user (e-mail, UPN and `DOMAIN\user` spellings count together). After
`CC_LDAP_MAX_FAILURES` failures within `CC_LDAP_FAILURE_WINDOW_MINUTES` further
attempts are refused **without contacting AD** (`429 rate_limited` with
`Retry-After`) until the window passes; unknown logins behave the same, so
existence is not revealed, and a successful sign-in resets the counter. Failures
per client IP are counted separately (`CC_LDAP_MAX_FAILURES_PER_IP`). **Keep
`CC_LDAP_MAX_FAILURES` below the domain's Account lockout threshold and
`CC_LDAP_FAILURE_WINDOW_MINUTES` at least the "Reset account lockout counter
after" time** — e.g. a domain threshold of 5 per 30 minutes → `CC_LDAP_MAX_FAILURES=3`,
`CC_LDAP_FAILURE_WINDOW_MINUTES=30`.

<a id="server-idp-linking"></a>

### First sign-in and account linking

1. **Known identity** (`(iss, sub)` or `objectGUID`): sign in to the linked
   account. If the IdP/AD e-mail changed and no other account uses it, the
   account's address is updated.
2. **New identity, an account with the same address exists** (e.g. created in
   standard mode): it is linked automatically only if the domain is in
   `CC_AUTH_ALLOWED_DOMAINS`, the account has no external identity yet, the IdP did
   not report `email_verified=false`, and the account is not disabled. The account
   password is removed, password sessions end, devices and vaults stay. Otherwise
   sign-in answers `409 identity_conflict` with the reason in the log
   (`linked_to_other_identity`, `link_requires_allowed_domain`,
   `email_not_verified`) — link by hand with
   `consolecrypt-server admin identity link --email alice@acme.com --subject <sub or objectGUID>`
   (`--subject` is the user's ID token `sub` claim — the user ID in the Keycloak
   console, the `00u…` user id in Okta; in Entra ID `sub` is not the Object ID
   `oid` — or the AD `objectGUID`; without `--issuer` the configured
   `CC_OIDC_ISSUER` or base DN is used).
3. **New identity, no account**: an account with a verified address is created
   when `CC_AUTH_AUTO_CREATE=true`. With `false` sign-in answers `403` with reason
   `not_provisioned`; only accounts created beforehand (in standard mode) or linked
   with `admin identity link` may sign in.

An identity without an e-mail (`email_missing`) or with a domain outside
`CC_AUTH_ALLOWED_DOMAINS` is refused with `403 domain_not_allowed`.

<a id="server-idp-switch"></a>

### Switching from standard to enterprise

1. Back up the database before upgrading (migration
   `0011_enterprise_auth` only adds tables and makes `users.password_hash`
   optional).
2. Register the app at the IdP or create the AD service account (recipes above);
   put the secrets into files / a Secret.
3. Review the accounts with `admin list-users` and decide which domains go into
   `CC_AUTH_ALLOWED_DOMAINS` so existing accounts link themselves.
4. Set `CC_AUTH_MODE=enterprise` and restart. Check `admin auth status`,
   `admin auth test` and `"auth": {"mode": "enterprise", …}` in `/v1/meta`.
   Update the apps to a version with enterprise sign-in.
5. Sign in with your own account and check the `sign_in` column of
   `admin list-users`.

Afterwards registration, password sign-in, password reset and change and address
verification answer `403 enterprise_auth_required`; sessions opened with a password
stop refreshing, so every user signs in once through the IdP/AD; devices and vaults
are kept, and an already registered device signs in with its device key as before.

<a id="server-idp-commands"></a>

### Start-up checks and admin commands

At start-up the server validates the configuration and fails with a clear
message: for OIDC the secret files, discovery, the matching `issuer` and a JWKS
with RS256/PS256/ES256 keys; for LDAP the files, connection, TLS, the service
account bind, the base DN and the group.

```sh
consolecrypt-server admin auth status                       # mode, provider, last check, linked accounts
consolecrypt-server admin auth test                         # repeat the start-up checks
consolecrypt-server admin auth test --login alice@acme.com  # LDAP: find the user, group, disabled state
consolecrypt-server admin auth test --login alice@acme.com --password-stdin   # LDAP: a real bind
consolecrypt-server admin auth test --login alice@acme.com  # OIDC: re-check the account at the IdP now
consolecrypt-server admin identity link --email alice@acme.com --subject <sub or objectGUID>
consolecrypt-server admin identity unlink --email alice@acme.com
consolecrypt-server admin session revoke --email alice@acme.com
consolecrypt-server admin list-users                        # sign_in column: password, oidc, ldap
```

OIDC `admin auth test --login` performs a real re-check: if the IdP refuses, the
account's sessions are revoked. LDAP `--password-stdin` performs a real bind that
counts towards the domain lockout policy. With Docker Compose or Kubernetes run the
commands inside the container (`cc_compose exec -T server
/usr/local/bin/consolecrypt-server admin …`, `kubectl -n consolecrypt exec
deployment/consolecrypt -- /usr/local/bin/consolecrypt-server admin …`).

The log and `audit_events` record sign-ins (`login`, `metadata.method`), account
creation, links, refusals (`login_failed` with `metadata.reason`, the same values
as in the Russian section above), re-check revocations
(`enterprise_access_revoked`) and admin revocations — never passwords, client
secrets, tokens or login codes. Metrics: `cc_enterprise_logins_total{method,result}`,
`cc_enterprise_rechecks_total{result}`, `cc_ldap_lockout_guard_total{scope}`,
`cc_oidc_jwks_refetch_total`.

<a id="server-idp-deployment"></a>

### Deployment

- **Helm**: the `auth:` block shown in the Russian section; secrets come from an
  existing Secret (`client-secret` and `token-key` for OIDC, `bind-password` and
  an optional CA key for LDAP) mounted read-only at
  `/run/secrets/consolecrypt-auth`. The chart fills in the `*_FILE` paths and
  refuses `ldap://` without `starttls: true` and OIDC without an `https://`
  `config.publicUrl`.
- **Docker Compose**: keep the keys and secrets in a private
  `compose.override.yaml` next to `server.env`, mount the secrets as Compose
  secrets owned by UID 65532 with mode 0400, and add the override as a second `-f`
  to `cc_compose` (the Russian section shows the full files).
- **Binary**: the same keys in a private JSON file (`--config`, mode 0600) or the
  service environment; `*_FILE` paths point at files owned by the service user
  with mode 0600.

Complete worked examples: [“Your own server: installation and parameters by method”](#server-settings).

<a id="server-idp-troubleshooting"></a>

### Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| No start: `OIDC sign-in requires CC_PUBLIC_URL (https://…)` | `CC_PUBLIC_URL` missing or not `https://` | set the public server URL; in Helm `config.publicUrl` |
| `CC_OIDC_ISSUER: Entra ID multi-tenant endpoints … are not allowed` | `/common`, `/organizations` or `/consumers` issuer | `https://login.microsoftonline.com/<tenant-id>/v2.0` |
| `CC_OIDC_ISSUER: for adfs expected …/adfs`, `for keycloak expected …/realms/<realm>` | issuer does not fit the preset | copy `issuer` from the IdP's discovery |
| `OIDC discovery: issuer mismatch` | `CC_OIDC_ISSUER` differs from discovery `issuer` (often a trailing `/`) | copy it character for character |
| `OIDC discovery at …`: request or certificate error | the server cannot reach the IdP over HTTPS or does not trust its CA | check DNS, egress and proxies; internal CA → `CC_OIDC_CA_FILE` |
| `… none of RS256, PS256, ES256` or `does not support PKCE S256` | another signing algorithm or no PKCE S256 | enable RS256/ES256 and PKCE S256 for the client |
| `CC_OIDC_CLIENT_SECRET_FILE (…): cannot open the file` / `file is empty` | wrong path, UID 65532 cannot read it, empty file | check the mount, `chown 65532:65532`, `chmod 0400`, the content |
| `CC_OIDC_TOKEN_KEY_FILE (…): expected 32 random bytes …` | not 64 hex characters or base64 of 32 bytes | `openssl rand -hex 32 > oidc-token-key` |
| `CC_OIDC_PRESET=google requires CC_AUTH_ALLOWED_DOMAINS` | no domain list for Google | list your Workspace domains |
| The IdP shows a redirect URI error | another redirect URI is registered | `CC_PUBLIC_URL` + `/v1/auth/oidc/callback`, Web client type |
| `403 domain_not_allowed` (`email_missing`) | domain outside `CC_AUTH_ALLOWED_DOMAINS` or no address in the ID token | check `CC_OIDC_EMAIL_CLAIM` (Entra: `email` vs `preferred_username`), the mail attribute, the domain list |
| `403 group_required` | the `CC_OIDC_REQUIRED_CLAIM` claim is missing, or the user is outside `CC_LDAP_REQUIRED_GROUP` | put the claim into the **ID token**, check its value (Keycloak: Full group path Off); Entra overage above 200 groups → app roles |
| `403 mfa_required` | the IdP reported no MFA in `amr`/`acr` | enforce MFA at the IdP; non-standard `acr` → `CC_OIDC_MFA_ACR_VALUES`; otherwise turn `CC_OIDC_REQUIRE_MFA` off |
| `409 identity_conflict` | the address belongs to an account linked elsewhere, the domain is not listed, or `email_verified=false` | `admin identity link` / `unlink`; add the domain to `CC_AUTH_ALLOWED_DOMAINS` |
| `403` with reason `not_provisioned` | `CC_AUTH_AUTO_CREATE=false` and no account | create/link the account or enable auto-creation |
| `503 idp_unavailable` | IdP/directory unreachable for longer than `CC_AUTH_RECHECK_GRACE_HOURS` | restore access; `admin auth status` shows the last check |
| A leaver still syncs | the re-check has not run yet, or no IdP refresh token | wait up to `CC_AUTH_RECHECK_MINUTES` + 1 min; `admin session revoke`; `admin auth test --login` |
| `CC_LDAP_URL: plain ldap:// is refused` | `ldap://` without STARTTLS | `ldaps://…:636` or `CC_LDAP_STARTTLS=true` |
| `LDAP …: cannot connect (network or TLS certificate problem)` | network, port, a host name not in the certificate, wrong CA | the certificate's DNS name, `CC_LDAP_CA_FILE`, `openssl s_client` |
| `LDAP TLS: no system root certificates found` | the image lacks the needed root | set `CC_LDAP_CA_FILE` |
| `service account bind rejected (check CC_LDAP_BIND_DN and password)` | wrong DN or password, disabled service account | check the DN, a password file without extra characters, the account state |
| `LDAP base DN … not found` / `CC_LDAP_REQUIRED_GROUP … not found` | a typo in the DN | copy the DN from the directory |
| `401 invalid_credentials` with the right password | the account is disabled, locked, its password expired, or the search found several entries | check the account in AD; narrow `CC_LDAP_USER_FILTER` |
| `429 rate_limited` at LDAP sign-in | the lockout guard (`CC_LDAP_MAX_FAILURES` or `CC_LDAP_MAX_FAILURES_PER_IP`) | wait for `CC_LDAP_FAILURE_WINDOW_MINUTES`; find out who is guessing passwords |

<a id="server-idp-standard"></a>

### Switching back to standard mode

There is **no emergency password sign-in in enterprise mode**. If the IdP or AD
is down or misconfigured, start with `admin auth status` and `admin auth test`. To
let people in with passwords for a while:

1. Set `CC_AUTH_MODE=standard` (Helm: `auth.mode: standard`) and restart. The
   `CC_OIDC_*` and `CC_LDAP_*` keys may stay: standard mode does not read them, so
   switching back is a one-key change.
2. Linked accounts have no password: set one with
   `admin set-password --email … --password-stdin` (or issue a code with
   `admin reset-token --email …`). The account password still does not open a
   vault.
3. Links are kept. Once enterprise mode is back on, sign-in is IdP/AD only again
   and the password is removed at the user's next sign-in. To remove a link for
   good: `admin identity unlink --email …`.

<a id="server-idp-errors"></a>

### Errors for apps

`enterprise_auth_required` (403), `identity_conflict` (409), `domain_not_allowed`
(403), `group_required` (403), `mfa_required` (403), `idp_unavailable` (503),
`account_disabled` (403), `invalid_credentials` (401), `rate_limited` (429) — see
the table in the Russian section and [PROTOCOL_CHANGELOG.md](https://github.com/evsikovas/consolecrypt-server/blob/main/PROTOCOL_CHANGELOG.md).

[Source file on GitHub: ENTERPRISE.md ↗](https://github.com/evsikovas/consolecrypt-server/blob/main/docs/public/ENTERPRISE.md)

> **Keep in mind**
>
> The IdP and the directory only prove identity. Vault encryption does not depend on them: neither the IdP, AD nor the server receives vault keys, and changing the sign-in method does not change the data.

<a name="server-config"></a>

## 72. Your own server: features, flags and limits

Your own server’s features are turned on with CC\_\* variables. With Docker Compose they go into the private server.env (for the variables compose.yaml lists) or a separate compose.override.yaml; with Helm into the config, auth and mail blocks of your values file; without containers into the service environment or a private JSON file (--config). The values below are the server defaults.

| Feature | Variable (Helm) | Default |
| --- | --- | --- |
| New account registration | CC\_REGISTRATION\_OPEN (config.registrationOpen) | on |
| Required email verification | CC\_REQUIRE\_EMAIL\_VERIFICATION (config.requireEmailVerification) | off; on in the Docker example |
| Mail | CC\_MAIL\_TRANSPORT: smtp, file or disabled (mail.transport) | disabled; smtp in the Docker example |
| Device request signatures | CC\_REQUIRE\_REQUEST\_PROOF (config.requireRequestProof) | on |
| Teams | CC\_TEAMS\_ENABLED (via extraEnv in Helm) | on |
| Teams per account / members per team | CC\_MAX\_TEAMS\_PER\_ACCOUNT / CC\_MAX\_TEAM\_MEMBERS | 50 / 200 |
| Sharing (main flag) | CC\_OBJECT\_SHARING\_ENABLED (config.objectSharingEnabled) | off |
| Shared groups and shared secrets | CC\_SHARED\_GROUPS\_ENABLED, CC\_SHARED\_SECRETS\_ENABLED | off |
| Shared Kubernetes contexts and database connections | CC\_SHARED\_KUBE\_CONTEXTS\_ENABLED, CC\_SHARED\_DB\_CONNECTIONS\_ENABLED | off |
| Shared notes | CC\_SHARED\_NOTES\_ENABLED (config.sharedNotesEnabled) | off |
| A colleague’s new devices with the owner online | CC\_SHARING\_OWNER\_ONLINE\_ENROLLMENT\_ENABLED | off |
| New-device protection | CC\_DEVICE\_PROTECTION\_ENABLED (config.deviceProtection.enabled), quarantine CC\_DEVICE\_QUARANTINE\_DAYS | off; 14-day quarantine |
| Corporate sign-in | CC\_AUTH\_MODE (auth.mode) | standard |
| Vaults per account / vault size | CC\_MAX\_VAULTS\_PER\_ACCOUNT / CC\_MAX\_VAULT\_BYTES (at least 1 MiB; config.quotas.maxVaultsPerAccount / maxVaultBytes) | 50 / 1 GiB |
| Quotas: objects, tombstones, devices | CC\_QUOTAS\_V2\_ENABLED (config.quotas.v2Enabled) | on |
| Objects per vault / tombstone cost | CC\_MAX\_VAULT\_OBJECTS / CC\_TOMBSTONE\_COST\_BYTES (0–1048576) | 100,000 / 256 bytes |
| Devices per account / new devices per day | CC\_MAX\_DEVICES\_PER\_ACCOUNT (1–64) / CC\_NEW\_DEVICES\_PER\_ACCOUNT\_PER\_DAY (0 = no limit) | 20 / 10 |
| Request limits | CC\_RATE\_LIMIT\_ENABLED, mode CC\_RATE\_LIMIT\_MODE: observe or enforce (config.rateLimit.enabled / mode) | on, observe |
| WebSocket connections per account (per replica) | CC\_WS\_MAX\_CONNECTIONS\_PER\_USER (config.websocket.maxConnectionsPerUser) | 32 |
| Prometheus metrics (/metrics) | CC\_METRICS\_LISTEN (metrics.enabled) | port 9090; off in the Docker example |

1. Sharing is off by default. Every extension — groups, secrets, Kubernetes, databases, notes, a colleague’s new devices — needs the main CC\_OBJECT\_SHARING\_ENABLED flag and request signatures turned on, otherwise the server refuses to start. Enable only what you need; turning a flag off hides shared objects and notes without deleting their encrypted content. The client learns the capabilities from the authenticated /v1/shares/capabilities, not from /v1/meta.

2. Teams are on by default and do not depend on the sharing flags. With CC\_TEAMS\_ENABLED=false the team routes answer 404 and clients hide the Teams section. If email verification is required, an account without a verified address cannot create a team. Invitations last 7 days, a team sends at most 20 per hour, and only the owner can appoint admins.

3. New-device protection sends emails with a “This wasn’t me” link to the account page at CC\_PUBLIC\_URL/account. Publish such a page and configure mail before turning it on; without SMTP no emails are sent, while the rest of the protection works. In the Docker example CC\_PUBLIC\_URL is empty and Caddy serves only the API.

4. Without mail (CC\_MAIL\_TRANSPORT=disabled) the administrator verifies addresses with admin verify-email and issues a one-time password-reset token with admin reset-token. On a local or test server CC\_MAIL\_TRANSPORT=file writes every message as &lt;time&gt;-&lt;kind&gt;-&lt;id&gt;.eml into CC\_MAIL\_DIR; the confirmation code is in verify\_email, the reset code in password\_reset (how to read them: HOSTING.md, “Mail without SMTP”). To close the server to newcomers, turn registration off; on a corporate server accounts are created at the first sign-in through the IdP or AD (CC\_AUTH\_AUTO\_CREATE).

5. Request limits live in PostgreSQL and are shared by all replicas. In observe mode (the default) excess requests are only counted in the cc\_rate\_limit\_observed\_total metric and the audit log (limit\_exceeded); in enforce mode the request gets 429 rate\_limited with Retry-After and details.limit. Sign-in and recovery limits (auth\_ip, login\_email, login\_email\_total, recovery\_email, recovery\_email\_total) apply in both modes. To switch: watch the metric for a week, raise thresholds if needed, then set enforce. CC\_RATE\_LIMIT\_ENABLED=false turns off every request limit, but not the quotas.

6. Each limit has four keys: CC\_LIMIT\_&lt;NAME&gt;\_RATE — N per the limit’s natural period or N/s, N/min, N/hour, N/day (0 = no main bucket); \_BURST — the capacity, an integer of at least 1 (default: one period of the rate); \_PER\_HOUR and \_PER\_DAY — extra ceilings (0 = none). For example CC\_LIMIT\_PUSH\_ACCOUNT\_RATE=600/min. The older CC\_RATE\_LIMIT\_AUTH\_PER\_IP\_PER\_MINUTE, CC\_RATE\_LIMIT\_LOGIN\_PER\_EMAIL\_PER\_MINUTE and CC\_RATE\_LIMIT\_RECOVERY\_PER\_EMAIL\_PER\_HOUR set the auth\_ip, login\_email and recovery\_email rate while the new \_RATE key is unset. Each replica also keeps in-memory limits: CC\_RATE\_LIMIT\_AUTH\_PER\_IP\_PER\_MINUTE (30, the first sign-in stage), CC\_RATE\_LIMIT\_PROOF\_PER\_DEVICE\_PER\_MINUTE (20) and CC\_RATE\_LIMIT\_READ\_PER\_DEVICE\_PER\_MINUTE (1200 reads per minute, 0 = off).

7. Quotas (CC\_QUOTAS\_V2\_ENABLED=true; false restores legacy accounting): ciphertext plus tombstones at CC\_TOMBSTONE\_COST\_BYTES each may not exceed CC\_MAX\_VAULT\_BYTES per vault (413 vault\_quota), live objects plus tombstones CC\_MAX\_VAULT\_OBJECTS (413 object\_limit), active devices CC\_MAX\_DEVICES\_PER\_ACCOUNT (403 device\_limit), new devices per day CC\_NEW\_DEVICES\_PER\_ACCOUNT\_PER\_DAY (403 device\_daily\_limit). Deleting a live object is always accepted. admin limits set --email … key=value changes limits and quotas for one account (keys &lt;name&gt;\_rate, \_burst, \_per\_hour, \_per\_day and max\_vault\_bytes, max\_vault\_objects, max\_devices\_per\_account, new\_devices\_per\_account\_per\_day): running servers apply them within 30 seconds, sign-in limits cannot be changed this way, and admin limits reset removes overrides.

8. Docker Compose passes the server only the variables listed in compose.yaml: change registration, mail, sharing flags and device protection in server.env and recreate the server service. Put team limits, corporate sign-in and other keys into a compose.override.yaml in your private directory and add it as a second -f in the cc\_compose helper. In Helm the flags live in the config block, and variables without their own key (such as team limits) go into extraEnv.

### Docker Compose: flags in server.env

Lines of the private server.env: this example enables sharing and shared notes and closes registration. After editing, recreate only the server service: cc\_compose up -d --wait --wait-timeout 180 server.

```text
CC_OBJECT_SHARING_ENABLED=true
CC_SHARED_NOTES_ENABLED=true
CC_REGISTRATION_OPEN=false
```

### Docker Compose: team limits in compose.override.yaml

A file in the private $CC\_INSTALL\_DIR directory next to server.env.

```text
# $CC_INSTALL_DIR/compose.override.yaml
services:
  server:
    environment:
      CC_MAX_TEAMS_PER_ACCOUNT: "20"
      CC_MAX_TEAM_MEMBERS: "50"
```

### Docker Compose: the cc\_compose helper with the override file

Without the second -f, Docker Compose does not read an override file from another directory. Use this helper for all commands.

```text
cc_compose() {
  docker compose --env-file "$CC_INSTALL_DIR/server.env" \
    -f server/deploy/docker/compose.yaml \
    -f "$CC_INSTALL_DIR/compose.override.yaml" --profile https "$@"
}
cc_compose config --quiet
cc_compose up -d --wait --wait-timeout 180 server
```

### Limit names and defaults

A limit name yields the CC\_LIMIT\_&lt;NAME&gt;\_\* keys (push\_account → CC\_LIMIT\_PUSH\_ACCOUNT\_RATE). \* marks sign-in and recovery limits: they apply in observe mode too and cannot be overridden per account. login\_email counts failed sign-ins per email from one network (/24 IPv4, /64 IPv6).

```text
push_device               120/min, burst 60
push_account              300/min
mutations_account         50000/hour
unknown_delete_account    1000/day
share_write_account       60/hour, burst 20
share_revision_account    600/hour
recipient_lookup_account  30/min + 300/day
enrollment_account        30/hour
trust_request_device      10/hour
trust_request_account     30/day
verification_account      20/hour
account_security          10/hour
ws_connect_account        60/min
auth_ip                *  30/min
login_email            *  10/min + 50/hour
login_email_total      *  200/hour
recovery_email         *  5/hour
recovery_email_total   *  20/day
```

### Docker Compose: enforce and quotas

The first lines go into server.env (compose.yaml interpolates them), the rest into compose.override.yaml. Then run cc\_compose up -d --wait --wait-timeout 180 server.

```text
# server.env
CC_RATE_LIMIT_MODE=enforce
CC_MAX_VAULT_OBJECTS=200000
CC_MAX_DEVICES_PER_ACCOUNT=30

# compose.override.yaml
services:
  server:
    environment:
      CC_MAX_VAULT_BYTES: "2147483648"
      CC_LIMIT_PUSH_ACCOUNT_RATE: 600/min
```

### Overrides for one account

They apply without a restart, within 30 seconds. In Kubernetes run them through kubectl exec deployment/consolecrypt.

```text
cc_compose exec -T server /usr/local/bin/consolecrypt-server admin limits show --email user@example.com
cc_compose exec -T server /usr/local/bin/consolecrypt-server admin limits set \
  --email user@example.com push_account_rate=600/min max_vault_objects=200000
cc_compose exec -T server /usr/local/bin/consolecrypt-server admin limits reset --email user@example.com
```

### Helm: a values.yaml fragment

Add the keys you need to your complete values file and apply it with the same helm upgrade --install command.

```text
config:
  requireRequestProof: true
  objectSharingEnabled: true
  sharedNotesEnabled: true
  rateLimit:
    mode: enforce
    limits:
      push_account: {rate: "600/min", burst: 600}
  quotas:
    maxVaultObjects: 200000
extraEnv:
  - name: CC_MAX_TEAM_MEMBERS
    value: "50"
```

[All 18 request limits and their CC\_LIMIT\_\* keys →](#server-reference-limits)

[Quotas: vaults, objects, devices →](#server-reference-sync)

[Example: limits from observe to enforce →](#server-settings-example-limits)

> **Keep in mind**
>
> Flags change only what the server allows. The server still stores only ciphertext and operational metadata: no setting gives it the keys of vaults, teams or shared objects.

![The client shows Teams only when the server supports them.](../assets/guide/teams-settings-en.png)

The client shows Teams only when the server supports them.

<a name="server-reference"></a>

## 73. Your own server: configuration reference

Every sync server parameter: each CC\_\* key with its Helm path, default, allowed values, secret flag and purpose, grouped as in the source reference; the order of configuration sources and start-up checks; all 18 request limits and the admin commands. The reference is checked against the server code at every release. Where to put a key for each installation method is in “Your own server: installation and parameters by method”.

**In this chapter** [How the server reads its settings](#server-reference-sources) · [Network, public URL, TLS and proxy](#server-reference-network) · [Database and connection pool](#server-reference-database) · [Mail (SMTP)](#server-reference-mail) · [Registration, address verification, tokens and account passwords](#server-reference-registration) · [Devices and new-device protection](#server-reference-devices) · [Sync, WebSocket and quotas](#server-reference-sync) · [Sharing and teams](#server-reference-sharing) · [Request limits](#server-reference-rate-limits) · [PostgreSQL limits: CC\_LIMIT\_&lt;NAME&gt;\_\*](#server-reference-limits) · [Enterprise sign-in: CC\_AUTH\_\*, CC\_OIDC\_\*, CC\_LDAP\_\*](#server-reference-enterprise) · [Common keys](#server-reference-auth) · [OIDC](#server-reference-oidc) · [LDAP / Active Directory](#server-reference-ldap) · [Observability: metrics, logs, tracing](#server-reference-observability) · [Maintenance and data retention](#server-reference-maintenance) · [Service variables](#server-reference-service) · [Admin commands](#server-reference-admin)

<a id="server-reference-sources"></a>

### How the server reads its settings

**Sources and precedence.** The server reads `CC_*` environment variables and,
optionally, a private JSON file:

1. the process environment (including an **explicitly empty** variable);
2. the JSON file given by `--config <path>`, or, without the flag, by
   `CC_CONFIG_FILE`;
3. the built-in default.

An empty value means "not set": with `CC_X=` (empty) in the environment the
server uses the default **and does not look at the JSON file** for that key. Only
the known keys of this reference are read from the environment; a variable with
a typo in its name is silently ignored. In the JSON file, by contrast, an unknown
or duplicated key stops the start.

**Value formats.**

| Type | How to write it |
|---|---|
| boolean | `true`/`false`, `1`/`0`, `yes`/`no`, `on`/`off` (lower case) |
| integer | plain decimal without units or separators: `1073741824`, not `1GiB` |
| duration | an integer in the unit named by the key: `_SECS` seconds, `_MINUTES` minutes, `_HOURS` hours, `_DAYS` days |
| address | `host:port`, e.g. `0.0.0.0:8080` or `[::]:8080` |
| list | comma and/or space separated (`CC_AUTH_ALLOWED_DOMAINS`, `CC_OIDC_MFA_ACR_VALUES`); `CC_OIDC_SCOPES` is space separated |
| file path | an absolute path inside the container or on the service host |

In the JSON file every value is a string, numbers and booleans included:
`{"CC_MAX_VAULT_OBJECTS": "200000", "CC_HSTS": "true"}`.

**Validation at start-up.** An invalid value stops the server with
`invalid configuration: <KEY>: …`; the value itself is never printed. Ranges
(listed in the tables) and cross-key rules are checked:

- every sharing flag requires `CC_OBJECT_SHARING_ENABLED=true` and
  `CC_REQUIRE_REQUEST_PROOF=true`;
- `CC_REFRESH_TOKEN_TTL_SECS` must be at least `CC_ACCESS_TOKEN_TTL_SECS`;
- `CC_AUTH_MODE=enterprise` requires `CC_AUTH_PROVIDER` and the provider's keys;
  OIDC also requires an `https://` `CC_PUBLIC_URL`.

Enterprise mode also checks the network at start-up: the IdP's discovery and
JWKS, or the directory connection, TLS and bind (see
[“Your own server: corporate sign-in recipes”](#server-idp)). At start-up the server logs a `starting`
line with the effective configuration, passwords and the database URL redacted —
a quick way to confirm a key reached the process.

**When changes apply.** Only when the process restarts; neither the file nor
the environment is re-read at run time. The exception is per-account limit
overrides (`admin limits set`), which apply within 30 seconds without a restart.

**Secrets.** Secret values are `CC_DATABASE_URL` (when it contains a password),
`CC_DATABASE_PASSWORD`, `CC_SMTP_PASSWORD` and the enterprise sign-in files. The
server never logs them. There is no generic `*_FILE` mechanism: the server does
not know `CC_DATABASE_PASSWORD_FILE` or `CC_SMTP_PASSWORD_FILE`. Only five keys,
which are paths themselves, point at files: `CC_OIDC_CLIENT_SECRET_FILE`,
`CC_OIDC_TOKEN_KEY_FILE`, `CC_LDAP_BIND_PASSWORD_FILE`, `CC_OIDC_CA_FILE`,
`CC_LDAP_CA_FILE`. Pass the database and SMTP passwords through the environment
(a Kubernetes `secretKeyRef`, the private `server.env`) or a private JSON file
with mode `0600`.

**Which commands read the configuration.** `serve` (the default), `migrate` and
`admin …` load and validate the whole configuration, so `admin` needs the same
keys as the server (inside the container they are already there). `healthcheck`
reads only `CC_LISTEN_ADDR` and probes `http://127.0.0.1:<port>/readyz`.

<a id="server-reference-network"></a>

### Network, public URL, TLS and proxy

The server does not terminate TLS and has no certificate settings: a reverse
proxy or Ingress in front provides HTTPS. The proxy must forward the
`/v1/events/ws` WebSocket, accept request bodies up to 16 MiB and leave the path,
query and body untouched: they are covered by the device signature.

| Variable | Helm | Default | Values | Secret | What it does |
|---|---|---|---|---|---|
| `CC_LISTEN_ADDR` | — (the chart always uses `0.0.0.0:8080`) | `0.0.0.0:8080` | `host:port` | no | Address and port of the HTTP/WebSocket API. On a host without containers, with the proxy on the same machine, use `127.0.0.1:8080` so the API is not reachable directly. `healthcheck` uses its port. |
| `CC_PUBLIC_URL` | `config.publicUrl` | not set | `https://…` URL | no | Public base URL of the instance (`https://sync.example.org`, without `/v1`). Mail buttons (`/account#action=verify`, `reset`, `deny-device`) and the OIDC redirect URI `CC_PUBLIC_URL/v1/auth/oidc/callback` are built from it. Without it mails carry only a code and never mention a web page. Must be an absolute `http(s)://` URL without `?` or `#` (otherwise the server does not start). Required for OIDC and must start with `https://` (`http://` only on `127.0.0.1`/`localhost` for development). The `/account` page at this origin is served by your website or by the server itself (`CC_WEB_ACCOUNT=true`); without one, mail links answer 404 — the codes in the mails still work in the app. |
| `CC_WEB_ACCOUNT` | `config.webAccount` | `false` | boolean | no | Built-in account page on the server itself: `GET /account` (+ `app.js`, `app.css`). Confirm email, set a new password with the mailed code, "This wasn't me" for new-device mails — only through the public code-based endpoints, without sign-in, cookies or vault access; strict same-origin CSP. For a self-hosted server without a website: turn it on and set `CC_PUBLIC_URL` to the server's URL; the reverse proxy must pass `/account` and `/account/*`. Off: the server stays API-only. |
| `CC_TRUST_PROXY_HEADERS` | `config.trustProxyHeaders` (`auto` = `ingress.enabled`, `"true"`, `"false"`) | `false` | boolean | no | Take the client address from the **last** `X-Forwarded-For` entry (the one your proxy added). Enable only with exactly one trusted proxy that sets or appends the header and with direct access to the API port closed — otherwise clients can spoof their address. Without it every per-IP limit sees only the proxy's address. |
| `CC_HSTS` | `config.hsts` | `true` | boolean | no | Send `Strict-Transport-Security: max-age=63072000; includeSubDomains`. Turn it off only if the proxy sets HSTS itself or subdomains must stay reachable over HTTP. |
| `CC_SOURCE_CODE_URL` | `config.sourceCodeUrl` | the build's source URL (the image sets it) | URL | no | Source link that `/v1/meta` returns as `source_code_url` (AGPL-3.0 §13). Leave it unset for the official image. If you run a **modified** server, point it at your modified source. |

<a id="server-reference-database"></a>

### Database and connection pool

| Variable | Helm | Default | Values | Secret | What it does |
|---|---|---|---|---|---|
| `CC_DATABASE_URL` | `database.url`, `database.existingSecret` + `database.existingSecretKey`, or the bundled `postgresql.*` | **required** | `postgres://…` URL | yes, with a password | PostgreSQL 16 URL: `postgres://user@host:5432/db?sslmode=verify-full`. For an external database use `sslmode=verify-full` and, with a private CA, `sslrootcert=<path in the container>`. A password inside the URL must be percent-encoded; passing it separately in `CC_DATABASE_PASSWORD` is simpler. **Secret** when it contains a password. In Helm `database.url` is stored in the chart's Secret, `existingSecret` in yours. |
| `CC_DATABASE_PASSWORD` | only with the bundled database (`postgresql.auth.password` / `existingSecret`); for an external one use `extraEnv` with a `secretKeyRef` | not set | string | yes | Password applied on top of the URL; no escaping needed. **Secret.** When neither this nor the URL has a password, the driver uses the standard `PGPASSWORD` variable. |
| `DATABASE_URL` | — | not set | `postgres://…` URL | yes, with a password | Legacy name of `CC_DATABASE_URL`, **environment only**. Used when `CC_DATABASE_URL` is not in the process environment; it then wins over `CC_DATABASE_URL` from the JSON file. **Secret** when it contains a password. |
| `CC_DATABASE_MAX_CONNECTIONS` | `database.maxConnections` | `20` | integer ≥ 1 | no | Pool size per process (pod), at least 1. Each process holds one more connection for `LISTEN/NOTIFY`. Keep `replicas × (value + 1)` below PostgreSQL's `max_connections`. Waiting for a free connection times out after 5 seconds. |
| `CC_DATABASE_CONNECT_TIMEOUT_SECS` | `database.connectTimeoutSecs` | `60` | seconds, integer | no | How many seconds start-up keeps retrying an unreachable database (back-off from 0.25 to 5 seconds) before exiting with an error. Applies to `serve`, `migrate` and `admin`. |
| `CC_RUN_MIGRATIONS` | `migrations.runAtStartup` | `true` | boolean | no | Apply the built-in migrations at start-up (under an advisory lock — safe with several replicas). Use `false` only when migrations run separately (`consolecrypt-server migrate`, Helm `migrations.job.enabled`) or for a rollback you have verified. Rolling the image back does not undo migrations. |
| `CC_EVENT_BUS` | `config.eventBus` | `postgres` | `postgres`, `local` | no | How real-time events reach WebSocket clients: `postgres` (`LISTEN/NOTIFY`, any number of replicas) or `local` (in-process, one replica only; the chart refuses `local` with `replicaCount > 1` or autoscaling). |

<a id="server-reference-mail"></a>

### Mail (SMTP)

Mail carries address verification and password reset codes, device protection
mails, failed sign-in warnings and team invitations.

| Variable | Helm | Default | Values | Secret | What it does |
|---|---|---|---|---|---|
| `CC_MAIL_TRANSPORT` | `mail.transport` | `disabled` | `disabled` (`none`), `smtp`, `file` | no | `disabled` (or `none`): nothing is sent, the operator uses `admin verify-email` and `admin reset-token`; `smtp`: send through SMTP; `file`: development only, each message is written as a file into `CC_MAIL_DIR`. |
| `CC_MAIL_DIR` | `mail.file.dir` (an emptyDir in the pod) | `./.dev-mail` | directory path | no | Directory for `file`; relative to the process working directory. Files are created with mode `0600`. |
| `CC_MAIL_FROM` | `mail.from` | `ConsoleCrypt <no-reply@localhost>` | address `Name <a@example.org>` | no | Sender. Your SMTP server and the sender's DNS records must allow it. |
| `CC_MAIL_LANGUAGE` | `mail.language` | `ru` | `ru`, `en` | no | Language of mail and of the built-in account page. Mail is HTML with a plain-text alternative (UTF-8); the code is always shown for pasting into the app, its validity comes from the TTL settings. |
| `CC_SMTP_HOST` | `mail.smtp.host` | — | host name | no | SMTP host name; required with `smtp`. |
| `CC_SMTP_PORT` | `mail.smtp.port` | `587` | 1–65535 | no | SMTP port (1–65535). |
| `CC_SMTP_TLS` | `mail.smtp.tls` | `starttls` | `starttls`, `tls`, `none` | no | `starttls` (usually 587), `tls` — implicit TLS (usually 465), `none` — unencrypted, only for a local relay or a test mail catcher. |
| `CC_SMTP_USERNAME` | `mail.smtp.username` | not set | string | no | SMTP login. Empty: no authentication (an IP-authorised relay). |
| `CC_SMTP_PASSWORD` | `mail.smtp.password` (chart Secret) or `mail.smtp.existingSecret` + `existingSecretPasswordKey` | not set | string | yes | SMTP password. **Secret**: use `existingSecret` in Helm. |

<a id="server-reference-registration"></a>

### Registration, address verification, tokens and account passwords

| Variable | Helm | Default | Values | Secret | What it does |
|---|---|---|---|---|---|
| `CC_REGISTRATION_OPEN` | `config.registrationOpen` | `true` | boolean | no | Allow new account registration. `false`: registration answers 403 and `/v1/meta` reports `registration_open: false`; existing accounts keep working. Ignored in enterprise mode, where the first IdP/directory sign-in creates accounts (`CC_AUTH_AUTO_CREATE`). |
| `CC_REQUIRE_EMAIL_VERIFICATION` | `config.requireEmailVerification` | `false` | boolean | no | Require a verified address: without it, sign-in and creating a vault, team or shared item answer `email_not_verified`. Needs mail or `admin verify-email`. The Docker Compose example turns it on. |
| `CC_EMAIL_VERIFY_TTL_SECS` | `config.tokens.emailVerifyTtlSecs` | `172800` (48 h) | seconds, integer | no | Lifetime of an address verification code. |
| `CC_PASSWORD_RESET_TTL_SECS` | `config.tokens.passwordResetTtlSecs` | `3600` (1 h) | seconds, integer | no | Lifetime of an account password reset code (from a mail or `admin reset-token`). |
| `CC_ACCESS_TOKEN_TTL_SECS` | `config.tokens.accessTtlSecs` | `900` (15 min) | seconds, 60–86400 | no | Access token lifetime, 60–86400. Shorter means revocation bites sooner but refreshes are more frequent. |
| `CC_REFRESH_TOKEN_TTL_SECS` | `config.tokens.refreshTtlSecs` | `2592000` (30 days) | seconds, ≥ `CC_ACCESS_TOKEN_TTL_SECS` | no | Refresh token lifetime (a device session without a refresh); at least the access token lifetime. After it the device signs in again. |
| `CC_ARGON2_MEMORY_KIB` | `config.argon2.memoryKib` | `19456` (19 MiB) | KiB, integer | no | Argon2id memory for **account password** hashes (the server never gets vault keys). New parameters apply to new hashes; existing hashes are verified with their own parameters until the password changes. |
| `CC_ARGON2_ITERATIONS` | `config.argon2.iterations` | `2` | integer ≥ 1 | no | Argon2id passes. |
| `CC_ARGON2_PARALLELISM` | `config.argon2.parallelism` | `1` | integer ≥ 1 | no | Argon2id parallelism. |
| `CC_ARGON2_MAX_CONCURRENT` | `config.argon2.maxConcurrent` (`4`) | number of CPUs, at most 4 | integer ≥ 1 | no | Hashes computed at the same time (a CPU and memory guard against sign-in floods), at least 1. Peak memory ≈ `CC_ARGON2_MEMORY_KIB × CC_ARGON2_MAX_CONCURRENT` — keep it well below the container's memory limit. |

<a id="server-reference-devices"></a>

### Devices and new-device protection

| Variable | Helm | Default | Values | Secret | What it does |
|---|---|---|---|---|---|
| `CC_REQUIRE_REQUEST_PROOF` | `config.requireRequestProof` | `true` | boolean | no | Require every request to be signed with the device key: a stolen token is useless without the key. `false` is a temporary exception for old clients: invalid proofs are still refused, missing ones are only counted (`cc_request_proofs_total{result="missing"}`). Sharing requires `true`. |
| `CC_DEVICE_REQUEST_TTL_SECS` | `config.tokens.deviceRequestTtlSecs` | `86400` (24 h) | seconds, integer | no | How long a new device's trust request waits for approval on a trusted device. |
| `CC_DEVICE_PROTECTION_ENABLED` | `config.deviceProtection.enabled` | `false` | boolean | no | Protection against sign-ins from new devices: quarantine, limits on unlock material for untrusted devices, "new device" mails, the `device_registered` event, revoking unused devices on password reset. "This wasn't me" links point to `CC_PUBLIC_URL/account`. Details: [“Protection against sign-ins from new devices”](#device-protection). |
| `CC_NEW_DEVICE_MAIL_ENABLED` | `config.deviceProtection.newDeviceMail` | `true` | boolean | no | "New device" mails (with protection on and mail configured). |
| `CC_DEVICE_QUARANTINE_DAYS` | `config.deviceProtection.quarantineDays` | `14` | days, 0–365 | no | Quarantine of a new device in days, 0–365: meanwhile it cannot revoke trusted devices, and a password change or "sign out everywhere" from it does not end trusted devices' sessions. `0`: no quarantine. |
| `CC_ENVELOPE_LIMIT_ACCOUNT_PER_HOUR` | `config.deviceProtection.envelopesPerAccountPerHour` | `5` | integer ≥ 0, `0` = no limit | no | How often per hour the account's untrusted devices may receive vault unlock material (`0` = no limit). Counters are shared by all replicas. |
| `CC_ENVELOPE_LIMIT_ACCOUNT_PER_DAY` | `config.deviceProtection.envelopesPerAccountPerDay` | `20` | integer ≥ 0, `0` = no limit | no | The same per day. |
| `CC_ENVELOPE_LIMIT_DEVICE_PER_HOUR` | `config.deviceProtection.envelopesPerDevicePerHour` | `3` | integer ≥ 0, `0` = no limit | no | The same for one untrusted device per hour. |
| `CC_NEW_DEVICE_MAIL_PER_HOUR` | `config.deviceProtection.newDeviceMailsPerHour` | `10` | integer ≥ 0 | no | "New device" mails per account per hour; later sign-ins of that hour are folded into one mail. |

<a id="server-reference-sync"></a>

### Sync, WebSocket and quotas

| Variable | Helm | Default | Values | Secret | What it does |
|---|---|---|---|---|---|
| `CC_SYNC_PAGE_BYTES` | `config.sync.pageBytes` | `8388608` (8 MiB) | bytes, ≥ 65536 | no | Byte budget of one `changes`/`snapshot` page and of sharing lists, at least 65536. |
| `CC_QUOTAS_V2_ENABLED` | `config.quotas.v2Enabled` | `true` | boolean | no | Server quotas: tombstone and object accounting, device limits, deleting an unknown object without a tombstone. `false` restores legacy accounting (counters are still maintained). |
| `CC_MAX_VAULT_BYTES` | `config.quotas.maxVaultBytes` | `1073741824` (1 GiB) | bytes, ≥ 1048576 | no | Ciphertext plus tombstones per vault, at least 1 MiB. Beyond: `413`, `details.reason = "vault_quota"`. |
| `CC_TOMBSTONE_COST_BYTES` | `config.quotas.tombstoneCostBytes` | `256` | bytes, 0–1048576 | no | Quota bytes each tombstone (deleted object) costs, 0–1048576. |
| `CC_MAX_VAULT_OBJECTS` | `config.quotas.maxVaultObjects` | `100000` | integer ≥ 1 | no | Live objects plus tombstones per vault, at least 1. Beyond: `413`, `object_limit`. |
| `CC_MAX_VAULTS_PER_ACCOUNT` | `config.quotas.maxVaultsPerAccount` | `50` | integer ≥ 1 | no | Vaults an account may own, at least 1. Beyond: `403`, `vault_limit`. |
| `CC_MAX_DEVICES_PER_ACCOUNT` | `config.quotas.maxDevicesPerAccount` | `20` | 1–64 | no | Non-revoked devices per account, 1–64 (64 is the recipient limit of a shared item). One more: `403`, `device_limit`. |
| `CC_NEW_DEVICES_PER_ACCOUNT_PER_DAY` | `config.quotas.newDevicesPerAccountPerDay` | `10` | integer ≥ 0, `0` = no limit | no | New devices per account in any 24 hours, `0` = no limit. Beyond: `403`, `device_daily_limit` with `details.until`. |
| `CC_WS_PING_INTERVAL_SECS` | `config.websocket.pingIntervalSecs` | `30` | seconds, ≥ 1 | no | WebSocket ping interval, at least 1. Lower it if your proxy closes idle connections sooner. |
| `CC_WS_SESSION_RECHECK_SECS` | `config.websocket.sessionRecheckSecs` | `30` | seconds, 1–30 | no | How often an open WebSocket checks that its session is not revoked, 1–30: revocation reaches sockets within 30 seconds. |
| `CC_WS_MAX_CONNECTIONS_PER_USER` | `config.websocket.maxConnectionsPerUser` | `32` | integer ≥ 1 | no | Concurrent WebSocket connections per account per replica, at least 1; more answer `429`. |

Quotas of a single account change without a restart: `admin limits set --email …
max_vault_bytes=… max_vault_objects=… max_devices_per_account=…
new_devices_per_account_per_day=…`. `CC_MAX_VAULTS_PER_ACCOUNT` cannot be
overridden this way.

<a id="server-reference-sharing"></a>

### Sharing and teams

Every sharing flag is off by default and requires `CC_OBJECT_SHARING_ENABLED=true`
and `CC_REQUIRE_REQUEST_PROOF=true` (otherwise the server does not start). Turning
a flag off hides objects of that kind without deleting their ciphertext. Clients
learn the capabilities from the authenticated `/v1/shares/capabilities`. Details:
[“Sharing: getting started”](#sharing-start).

| Variable | Helm | Default | Values | Secret | What it does |
|---|---|---|---|---|---|
| `CC_OBJECT_SHARING_ENABLED` | `config.objectSharingEnabled` | `false` | boolean | no | The main sharing mechanism for hosts. |
| `CC_SHARED_GROUPS_ENABLED` | `config.sharedGroupsEnabled` | `false` | boolean | no | Shared groups (collections). |
| `CC_SHARED_SECRETS_ENABLED` | `config.sharedSecretsEnabled` | `false` | boolean | no | Individual shared secrets. |
| `CC_SHARED_KUBE_CONTEXTS_ENABLED` | `config.sharedKubeContextsEnabled` | `false` | boolean | no | Shared Kubernetes connections (`supports_kube_contexts`). |
| `CC_SHARED_DB_CONNECTIONS_ENABLED` | `config.sharedDbConnectionsEnabled` | `false` | boolean | no | Shared database connections (`supports_db_connections`). |
| `CC_SHARED_NOTES_ENABLED` | `config.sharedNotesEnabled` | `false` | boolean | no | Shared notes on shared objects (`supports_notes_v1`): up to 500 notes per object, up to 288 KiB of ciphertext per note. |
| `CC_SHARING_OWNER_ONLINE_ENROLLMENT_ENABLED` | `config.sharingOwnerOnlineEnrollmentEnabled` | `false` | boolean | no | Adding a recipient's new personal devices with the owner online. |
| `CC_TEAMS_ENABLED` | `extraEnv` | `true` | boolean | no | Teams (shared vaults, `/v1/teams/*`, `capabilities.teams` in `/v1/meta`). Independent of the sharing flags. With `false` the team routes answer 404; data is kept. |
| `CC_MAX_TEAMS_PER_ACCOUNT` | `extraEnv` | `50` | integer ≥ 1 | no | Teams an account may belong to, at least 1. |
| `CC_MAX_TEAM_MEMBERS` | `extraEnv` | `200` | integer ≥ 2 | no | Members of one team, at least 2. |

<a id="server-reference-rate-limits"></a>

### Request limits

Limits protect the server from any single account, device or address. Most
limits live in PostgreSQL (token buckets on database time) and act the same on
every replica; three first-stage limits live in each replica's memory. A refusal
is `429 rate_limited` with `Retry-After` and `details.limit`.

| Variable | Helm | Default | Values | Secret | What it does |
|---|---|---|---|---|---|
| `CC_RATE_LIMIT_ENABLED` | `config.rateLimit.enabled` | `true` | boolean | no | `false` turns off **every** request limit (quotas stay). Debugging only. |
| `CC_RATE_LIMIT_MODE` | `config.rateLimit.mode` | `observe` | `observe`, `enforce` | no | `observe`: excess on the PostgreSQL limits and the read limit is only counted (`cc_rate_limit_observed_total{limiter}`, audit event `limit_exceeded` at most hourly per account and limit); `enforce`: it is refused. Sign-in and recovery limits (marked below) and the first stages `CC_RATE_LIMIT_AUTH_PER_IP_PER_MINUTE` and `CC_RATE_LIMIT_PROOF_PER_DEVICE_PER_MINUTE` act in both modes. Procedure: watch the metric for a week, raise thresholds if needed, then `enforce`. |
| `CC_RATE_LIMIT_AUTH_PER_IP_PER_MINUTE` | `config.rateLimit.authPerIpPerMinute` | `30` | integer, per minute | no | First stage in replica memory: public sign-in, registration and recovery requests per IP (IPv6 per /64) per minute. While `CC_LIMIT_AUTH_IP_RATE` is unset, the same value sets the shared `auth_ip` limit. |
| `CC_RATE_LIMIT_PROOF_PER_DEVICE_PER_MINUTE` | `config.rateLimit.proofPerDevicePerMinute` | `20` | integer, per minute | no | In replica memory: key proof attempts (attest/approve) per device per minute. |
| `CC_RATE_LIMIT_READ_PER_DEVICE_PER_MINUTE` | `config.rateLimit.readPerDevicePerMinute` | `1200` | integer, per minute; `0` = off | no | In replica memory: authenticated reads (GET) per device per minute; `0` = off. Follows `CC_RATE_LIMIT_MODE`. |
| `CC_RATE_LIMIT_LOGIN_PER_EMAIL_PER_MINUTE` | `config.rateLimit.loginPerEmailPerMinute` | not set (`10`) | integer, per minute | no | Legacy name: the per-minute rate (and capacity) of `login_email`. Ignored when `CC_LIMIT_LOGIN_EMAIL_RATE` is set. |
| `CC_RATE_LIMIT_RECOVERY_PER_EMAIL_PER_HOUR` | `config.rateLimit.recoveryPerEmailPerHour` | not set (`5`) | integer, per hour | no | Legacy name: the hourly rate of `recovery_email`. Ignored when `CC_LIMIT_RECOVERY_EMAIL_RATE` is set. |

<a id="server-reference-limits"></a>

### PostgreSQL limits: CC\_LIMIT\_&lt;NAME&gt;\_\*

Each limit has four keys (`<NAME>` is the limit name in upper case):

- `CC_LIMIT_<NAME>_RATE` — rate of the main bucket: `N` per the limit's natural
  period (see the table) or `N/s`, `N/sec`, `N/min` (`N/m`), `N/hour` (`N/h`),
  `N/day` (`N/d`); a fractional `N` is allowed; `0` = no main bucket. Setting only
  the rate makes the capacity one period of that rate.
- `CC_LIMIT_<NAME>_BURST` — bucket capacity (requests in a row), an integer of at
  least 1. Default: one period of the rate unless the table lists a burst.
- `CC_LIMIT_<NAME>_PER_HOUR`, `CC_LIMIT_<NAME>_PER_DAY` — extra hourly and daily
  ceilings, integers; `0` = no ceiling.

A limit with no rate and no ceilings limits nothing. In Helm all four keys come
from `config.rateLimit.limits`, e.g.
`{push_account: {rate: "600/min", burst: 600, perHour: 0, perDay: 0}}` (fields
`rate`, `burst`, `perHour`, `perDay`). For one account:
`admin limits set --email … push_account_rate=600/min` (suffixes `_rate`,
`_burst`, `_per_hour`, `_per_day`); sign-in limits cannot be overridden this way.

| Name | What it limits | Default | Keys |
|---|---|---|---|
| `push_device` | pushes from one device | 120/min, burst 60 | `CC_LIMIT_PUSH_DEVICE_RATE`, `CC_LIMIT_PUSH_DEVICE_BURST`, `CC_LIMIT_PUSH_DEVICE_PER_HOUR`, `CC_LIMIT_PUSH_DEVICE_PER_DAY` |
| `push_account` | pushes from all devices of an account | 300/min | `CC_LIMIT_PUSH_ACCOUNT_RATE`, `CC_LIMIT_PUSH_ACCOUNT_BURST`, `CC_LIMIT_PUSH_ACCOUNT_PER_HOUR`, `CC_LIMIT_PUSH_ACCOUNT_PER_DAY` |
| `mutations_account` | changes inside an account's pushes | 50,000/hour | `CC_LIMIT_MUTATIONS_ACCOUNT_RATE`, `CC_LIMIT_MUTATIONS_ACCOUNT_BURST`, `CC_LIMIT_MUTATIONS_ACCOUNT_PER_HOUR`, `CC_LIMIT_MUTATIONS_ACCOUNT_PER_DAY` |
| `unknown_delete_account` | deletes of objects the server never had | 1000/day | `CC_LIMIT_UNKNOWN_DELETE_ACCOUNT_RATE`, `CC_LIMIT_UNKNOWN_DELETE_ACCOUNT_BURST`, `CC_LIMIT_UNKNOWN_DELETE_ACCOUNT_PER_HOUR`, `CC_LIMIT_UNKNOWN_DELETE_ACCOUNT_PER_DAY` |
| `share_write_account` | creating shared objects | 60/hour, burst 20 | `CC_LIMIT_SHARE_WRITE_ACCOUNT_RATE`, `CC_LIMIT_SHARE_WRITE_ACCOUNT_BURST`, `CC_LIMIT_SHARE_WRITE_ACCOUNT_PER_HOUR`, `CC_LIMIT_SHARE_WRITE_ACCOUNT_PER_DAY` |
| `share_revision_account` | shared object revisions, access changes, shared notes | 600/hour | `CC_LIMIT_SHARE_REVISION_ACCOUNT_RATE`, `CC_LIMIT_SHARE_REVISION_ACCOUNT_BURST`, `CC_LIMIT_SHARE_REVISION_ACCOUNT_PER_HOUR`, `CC_LIMIT_SHARE_REVISION_ACCOUNT_PER_DAY` |
| `recipient_lookup_account` | recipient lookups by e-mail address | 30/min and 300/day | `CC_LIMIT_RECIPIENT_LOOKUP_ACCOUNT_RATE`, `CC_LIMIT_RECIPIENT_LOOKUP_ACCOUNT_BURST`, `CC_LIMIT_RECIPIENT_LOOKUP_ACCOUNT_PER_HOUR`, `CC_LIMIT_RECIPIENT_LOOKUP_ACCOUNT_PER_DAY` |
| `enrollment_account` | adding a recipient's own devices | 30/hour | `CC_LIMIT_ENROLLMENT_ACCOUNT_RATE`, `CC_LIMIT_ENROLLMENT_ACCOUNT_BURST`, `CC_LIMIT_ENROLLMENT_ACCOUNT_PER_HOUR`, `CC_LIMIT_ENROLLMENT_ACCOUNT_PER_DAY` |
| `trust_request_device` | trust requests from one device | 10/hour | `CC_LIMIT_TRUST_REQUEST_DEVICE_RATE`, `CC_LIMIT_TRUST_REQUEST_DEVICE_BURST`, `CC_LIMIT_TRUST_REQUEST_DEVICE_PER_HOUR`, `CC_LIMIT_TRUST_REQUEST_DEVICE_PER_DAY` |
| `trust_request_account` | trust requests from all devices of an account | 30/day | `CC_LIMIT_TRUST_REQUEST_ACCOUNT_RATE`, `CC_LIMIT_TRUST_REQUEST_ACCOUNT_BURST`, `CC_LIMIT_TRUST_REQUEST_ACCOUNT_PER_HOUR`, `CC_LIMIT_TRUST_REQUEST_ACCOUNT_PER_DAY` |
| `verification_account` | key verification: approving-device announcements, signed vault key fingerprints | 20/hour | `CC_LIMIT_VERIFICATION_ACCOUNT_RATE`, `CC_LIMIT_VERIFICATION_ACCOUNT_BURST`, `CC_LIMIT_VERIFICATION_ACCOUNT_PER_HOUR`, `CC_LIMIT_VERIFICATION_ACCOUNT_PER_DAY` |
| `account_security` | password change, recovery kit reissue, envelope replacement | 10/hour | `CC_LIMIT_ACCOUNT_SECURITY_RATE`, `CC_LIMIT_ACCOUNT_SECURITY_BURST`, `CC_LIMIT_ACCOUNT_SECURITY_PER_HOUR`, `CC_LIMIT_ACCOUNT_SECURITY_PER_DAY` |
| `ws_connect_account` | new WebSocket connections of an account | 60/min | `CC_LIMIT_WS_CONNECT_ACCOUNT_RATE`, `CC_LIMIT_WS_CONNECT_ACCOUNT_BURST`, `CC_LIMIT_WS_CONNECT_ACCOUNT_PER_HOUR`, `CC_LIMIT_WS_CONNECT_ACCOUNT_PER_DAY` |
| `auth_ip` (always enforced) | public sign-in, registration and recovery requests from one address, shared by replicas | 30/min | `CC_LIMIT_AUTH_IP_RATE`, `CC_LIMIT_AUTH_IP_BURST`, `CC_LIMIT_AUTH_IP_PER_HOUR`, `CC_LIMIT_AUTH_IP_PER_DAY` |
| `login_email` (always enforced) | **failed** sign-ins to one e-mail address from one network (/24 IPv4, /64 IPv6) | 10/min and 50/hour | `CC_LIMIT_LOGIN_EMAIL_RATE`, `CC_LIMIT_LOGIN_EMAIL_BURST`, `CC_LIMIT_LOGIN_EMAIL_PER_HOUR`, `CC_LIMIT_LOGIN_EMAIL_PER_DAY` |
| `login_email_total` (always enforced) | failed sign-ins to an address from all networks | 200/hour | `CC_LIMIT_LOGIN_EMAIL_TOTAL_RATE`, `CC_LIMIT_LOGIN_EMAIL_TOTAL_BURST`, `CC_LIMIT_LOGIN_EMAIL_TOTAL_PER_HOUR`, `CC_LIMIT_LOGIN_EMAIL_TOTAL_PER_DAY` |
| `recovery_email` (always enforced) | password reset requests to an address from one network | 5/hour | `CC_LIMIT_RECOVERY_EMAIL_RATE`, `CC_LIMIT_RECOVERY_EMAIL_BURST`, `CC_LIMIT_RECOVERY_EMAIL_PER_HOUR`, `CC_LIMIT_RECOVERY_EMAIL_PER_DAY` |
| `recovery_email_total` (always enforced) | reset mails to an address from all networks (the answer is always `202`) | 20/day | `CC_LIMIT_RECOVERY_EMAIL_TOTAL_RATE`, `CC_LIMIT_RECOVERY_EMAIL_TOTAL_BURST`, `CC_LIMIT_RECOVERY_EMAIL_TOTAL_PER_HOUR`, `CC_LIMIT_RECOVERY_EMAIL_TOTAL_PER_DAY` |

Other people's attempts do not lock the owner out: a successful sign-in spends no
e-mail limit, and a sign-in from one of the account's known devices is limited
only by address. Effective values: `consolecrypt-server admin limits show` (with
`--email` for an account).

<a id="server-reference-enterprise"></a>

### Enterprise sign-in: CC\_AUTH\_\*, CC\_OIDC\_\*, CC\_LDAP\_\*

In `standard` mode the provider keys are neither read nor validated, so switching
back and forth is a change of `CC_AUTH_MODE` alone. Setup order, IdP and
directory recipes, commands and troubleshooting: [“Your own server: corporate sign-in recipes”](#server-idp).
In Helm this is the `auth:` block; secrets come from an existing Secret that the
chart mounts read-only at `/run/secrets/consolecrypt-auth`, and the chart fills in
the `*_FILE` paths itself.

<a id="server-reference-auth"></a>

### Common keys

| Variable | Helm | Default | Values | Secret | What it does |
|---|---|---|---|---|---|
| `CC_AUTH_MODE` | `auth.mode` | `standard` | `standard`, `enterprise` | no | `standard`: e-mail and account password; `enterprise`: sign-in only through the IdP (OIDC) or the directory (LDAP); registration and account passwords are off. |
| `CC_AUTH_PROVIDER` | `auth.provider` | — | `oidc`, `ldap` | no | `oidc` or `ldap`; required in enterprise mode. |
| `CC_AUTH_DISPLAY_NAME` | `auth.displayName` | not set | up to 64 printable characters | no | Label of the app's sign-in button ("Sign in with …"), up to 64 printable characters. |
| `CC_AUTH_ALLOWED_DOMAINS` | `auth.allowedDomains` (a list) | empty — any | list of domains | no | Allowed e-mail domains (`acme.com, acme.ru`; a leading `@` is dropped, case-insensitive, subdomains are not included). Required for automatically linking existing password accounts; mandatory for the `google` preset. |
| `CC_AUTH_AUTO_CREATE` | `auth.autoCreate` | `true` | boolean | no | Create an account at a new identity's first sign-in. `false`: only existing or linked accounts sign in; everyone else gets `403` (`not_provisioned`). |
| `CC_AUTH_RECHECK_MINUTES` | `auth.recheckMinutes` | `15` | minutes, 1–1440 | no | How often (1–1440 min) to re-check the user at the IdP/directory. A disabled employee loses sync within this time + 1 minute. |
| `CC_AUTH_RECHECK_GRACE_HOURS` | `auth.recheckGraceHours` | `24` | hours, 0–720 | no | How many hours (0–720) sessions survive while the IdP/directory is unreachable; then refresh answers `503 idp_unavailable`. |

<a id="server-reference-oidc"></a>

### OIDC

| Variable | Helm | Default | Values | Secret | What it does |
|---|---|---|---|---|---|
| `CC_OIDC_PRESET` | `auth.oidc.preset` | `generic` | `generic`, `entra`, `adfs`, `keycloak`, `google`, `okta` | no | `generic`, `entra`, `adfs`, `keycloak`, `google`, `okta`: defaults and start-up checks (Entra: tenant-id issuer, no `/common`, `/organizations`, `/consumers`; AD FS: ends with `/adfs`; Keycloak: contains `/realms/`; Google: fixed issuer, mandatory domain list, `hd` check). |
| `CC_OIDC_ISSUER` | `auth.oidc.issuer` | required (`google`: `https://accounts.google.com`) | `https://…` URL | no | Exact issuer: character for character equal to `issuer` in discovery and `iss` in the ID token, trailing `/` included. `https://` only (`http://` on loopback for development), no query or fragment. |
| `CC_OIDC_CLIENT_ID` | `auth.oidc.clientId` | required | string | no | The server's client (application) id at the IdP. |
| `CC_OIDC_CLIENT_SECRET_FILE` | `auth.oidc.existingSecret` + `clientSecretKey` (`client-secret`) | required | file path | the file: yes | Path of the file with the client secret (UTF-8, trailing newline dropped, up to 64 KiB). **Secret**: the process user must be able to read it (UID 65532 in the container). |
| `CC_OIDC_TOKEN_KEY_FILE` | `auth.oidc.existingSecret` + `tokenKeyKey` (`token-key`) | required | file path | the file: yes | Path of the file with the 32-byte key that seals IdP refresh tokens in the database (ChaCha20-Poly1305): 64 hex characters (`openssl rand -hex 32`), base64 of 32 bytes, or 32 random bytes. **Secret.** Changing it makes stored refresh tokens unreadable — users sign in once more. |
| `CC_OIDC_SCOPES` | `auth.oidc.scopes` | `openid email profile offline_access`; `adfs`: `openid email profile allatclaims`; `google`: `openid email profile` | space-separated list incl. `openid` | no | Space-separated scopes; `openid` is required. `offline_access` provides the refresh token for re-checks; Google rejects it (the preset adds `access_type=offline` and `prompt=consent` itself). |
| `CC_OIDC_EMAIL_CLAIM` | `auth.oidc.emailClaim` | `email`; `entra`: `preferred_username`; `adfs`: `upn` | claim name | no | ID token claim used as the account e-mail (the value must contain `@`). |
| `CC_OIDC_REQUIRED_CLAIM` | `auth.oidc.requiredClaim` | not set | `claim=value` | no | `name=value`: admit only identities whose claim equals the value or, for arrays such as `groups` and `roles`, contains it. Otherwise `403 group_required`. |
| `CC_OIDC_REQUIRE_MFA` | `auth.oidc.requireMfa` | `false` | boolean | no | Require multi-factor sign-in: `mfa` or `http://schemas.microsoft.com/claims/multipleauthn` in `amr`, or an `acr` from `CC_OIDC_MFA_ACR_VALUES`. Otherwise `403 mfa_required`. Refused for `google` without `acr` values. |
| `CC_OIDC_MFA_ACR_VALUES` | `auth.oidc.mfaAcrValues` | empty | list | no | `acr` values that count as multi-factor (comma or space separated). |
| `CC_OIDC_TOKEN_AUTH_METHOD` | `auth.oidc.tokenAuthMethod` | `client_secret_basic` | `client_secret_basic` (`basic`), `client_secret_post` (`post`) | no | How the server authenticates at the token endpoint: `client_secret_basic` (`basic`) or `client_secret_post` (`post`). |
| `CC_OIDC_CA_FILE` | `auth.oidc.caKey` (a key in the same Secret) | system roots | path to a PEM file | no | PEM certificate of an extra root CA for an IdP behind an internal CA (e.g. AD FS). |

<a id="server-reference-ldap"></a>

### LDAP / Active Directory

| Variable | Helm | Default | Values | Secret | What it does |
|---|---|---|---|---|---|
| `CC_LDAP_URL` | `auth.ldap.url` | required | `ldaps://…`, `ldap://…` | no | `ldaps://dc1.acme.local:636`, or `ldap://dc1.acme.local:389` together with `CC_LDAP_STARTTLS=true`. Plain `ldap://` without STARTTLS is refused: domain passwords must not travel in clear text. The host name must match the domain controller's certificate. |
| `CC_LDAP_STARTTLS` | `auth.ldap.starttls` | `false` | boolean | no | STARTTLS for `ldap://`; not allowed with `ldaps://`. |
| `CC_LDAP_CA_FILE` | `auth.ldap.caKey` (a key in the same Secret) | system roots | path to a PEM file | no | PEM with the domain's root CA certificate (one or more certificates). |
| `CC_LDAP_BIND_DN` | `auth.ldap.bindDn` | required | DN | no | DN of the service account for searches and re-checks, e.g. `CN=svc-consolecrypt,OU=Service,DC=acme,DC=local`. Read access to the directory is enough. |
| `CC_LDAP_BIND_PASSWORD_FILE` | `auth.ldap.existingSecret` + `bindPasswordKey` (`bind-password`) | required | file path | the file: yes | Path of the file with the service account password. **Secret.** |
| `CC_LDAP_BASE_DN` | `auth.ldap.baseDn` | required | DN | no | Where to search for users (`DC=acme,DC=local`). It also identifies the source of identity links: after changing it the links must be recreated. |
| `CC_LDAP_USER_FILTER` | `auth.ldap.userFilter` | `(&(objectClass=user)(\|(mail={login})(userPrincipalName={login})(sAMAccountName={login})))` | LDAP filter with `{login}` | no | Search filter with `{login}`; must start with `(`. User input is escaped per RFC 4515 and a `DOMAIN\` prefix is dropped. If several entries match, sign-in is refused. |
| `CC_LDAP_EMAIL_ATTR` | `auth.ldap.emailAttr` | `mail` | attribute name | no | Attribute holding the e-mail address. |
| `CC_LDAP_ID_ATTR` | `auth.ldap.idAttr` | `objectGUID` | attribute name | no | Stable user identifier; `objectGUID` is stored as a GUID string. A changed e-mail or name does not break the link. |
| `CC_LDAP_REQUIRED_GROUP` | `auth.ldap.requiredGroup` | not set | DN | no | DN of the group the user must belong to (nested groups count, AD rule `LDAP_MATCHING_RULE_IN_CHAIN`); checked at sign-in and re-check. At start-up the server checks that the group exists. |
| `CC_LDAP_TIMEOUT_SECS` | `auth.ldap.timeoutSecs` | `10` | seconds, 1–60 | no | Connection and operation timeout, 1–60 seconds. |
| `CC_LDAP_MAX_FAILURES` | `auth.ldap.maxFailures` | `3` | 1–100 | no | Failed sign-ins per login and per directory user within the window, 1–100; after that the server answers `429` **without contacting AD**. Keep it **below** the domain's account lockout threshold. |
| `CC_LDAP_FAILURE_WINDOW_MINUTES` | `auth.ldap.failureWindowMinutes` | `15` | minutes, 1–1440 | no | Failed sign-in window, 1–1440 minutes; not shorter than the domain policy's lockout counter reset time. |
| `CC_LDAP_MAX_FAILURES_PER_IP` | `auth.ldap.maxFailuresPerIp` | `30` | integer ≥ 0, `0` = no limit | no | Failed sign-ins per IP within the window; `0` = no limit. |

<a id="server-reference-observability"></a>

### Observability: metrics, logs, tracing

| Variable | Helm | Default | Values | Secret | What it does |
|---|---|---|---|---|---|
| `CC_METRICS_LISTEN` | `metrics.enabled` (`true` → `0.0.0.0:9090`, `false` → `off`) | `0.0.0.0:9090` | `host:port`, `off`, `disabled` | no | Separate Prometheus listener (`GET /metrics`). `off` or `disabled` turns it off. Metrics are unauthenticated: never publish the port or route it through the Ingress. The Docker Compose example turns them off. |
| `CC_LOG_FORMAT` | `config.log.format` | `json` | `json`, `pretty` (`text`) | no | Log format on stderr: `json` or `pretty` (`text`). `admin` commands always log `pretty`. |
| `CC_LOG` | `config.log.filter` | `info,sqlx=warn` | EnvFilter directive | no | **Environment only** (not accepted in the JSON file). Log filter in `tracing` EnvFilter syntax: `info`, `debug,sqlx=warn`. Without it `RUST_LOG` is read. |
| `RUST_LOG` | `extraEnv` | — | EnvFilter directive | no | **Environment only.** Fallback log filter when `CC_LOG` is unset. |
| `OTEL_EXPORTER_OTLP_ENDPOINT` | `extraEnv` | not set | URL | no | **Environment only.** Enables OpenTelemetry trace export (OTLP HTTP/protobuf), e.g. `http://otel-collector:4318`. Standard `OTEL_*` variables apply. Spans carry only non-secret fields (request id, route, status, user and device UUIDs). |
| `OTEL_EXPORTER_OTLP_TRACES_ENDPOINT` | `extraEnv` | not set | URL | no | **Environment only.** The same with a traces-only endpoint. |

<a id="server-reference-maintenance"></a>

### Maintenance and data retention

The maintenance pass deletes expired bookkeeping rows. It runs on one replica at a
time (advisory lock). Retention is in days, `0` keeps forever, at most 36500.
The server makes no backups: use `pg_dump` as described in [“Your own server: installation and parameters by method”](#server-settings).

| Variable | Helm | Default | Values | Secret | What it does |
|---|---|---|---|---|---|
| `CC_MAINTENANCE_INTERVAL_SECS` | `config.maintenance.intervalSecs` | `3600` | seconds, `0` = off | no | Period of the maintenance pass; `0` turns it off. |
| `CC_RETENTION_SESSION_DAYS` | `config.maintenance.retention.sessionDays` | `7` | days, 0–36500, `0` = forever | no | How long revoked and expired sessions are kept. |
| `CC_RETENTION_SYNC_MUTATION_DAYS` | `config.maintenance.retention.syncMutationDays` | `30` | days, 0–36500, `0` = forever | no | Idempotency records of accepted sync changes. |
| `CC_RETENTION_AUDIT_DAYS` | `config.maintenance.retention.auditDays` | `365` | days, 0–36500, `0` = forever | no | The audit trail (`audit_events`). |
| `CC_RETENTION_DELETED_VAULT_DAYS` | `config.maintenance.retention.deletedVaultDays` | `30` | days, 0–36500, `0` = forever | no | After how many days a deleted vault's ciphertext is purged. |
| `CC_RETENTION_DEVICE_REQUEST_DAYS` | `config.maintenance.retention.deviceRequestDays` | `90` | days, 0–36500, `0` = forever | no | Decided and expired device trust requests. |

<a id="server-reference-service"></a>

### Service variables

| Variable | Where | What it does |
|---|---|---|
| `CC_CONFIG_FILE` | environment only | Path of the private JSON settings file when `--config` is not given. The file: regular, up to 64 KiB, one JSON object of known keys with string values, mode `0600` or `0400` on Unix. It is never looked up in the working directory, never executed, and `$` or commands are not expanded. |

Variables of the Docker Compose example — read by Compose, not by the server:

| Variable | What it does |
|---|---|
| `CC_SERVER_VERSION` | Image version `ghcr.io/evsikovas/consolecrypt-server:<version>`. |
| `CC_SERVER_IMAGE` | The full image reference instead of a version, e.g. with an `@sha256:` digest. |
| `CC_DOMAIN` | Domain Caddy obtains the certificate for. |
| `CC_HTTP_PORT` | API port on the host's `127.0.0.1` (default `8080`). |
| `CC_POSTGRES_ADMIN_PASSWORD` | PostgreSQL administrator password inside the database container (created by `init-config.py`). |
| `CC_POSTGRES_PASSWORD`, `CC_METRICS_PORT` | Only for the development `server/docker-compose.yml`: the bundled database password and the host metrics port. |

<a id="server-reference-admin"></a>

### Admin commands

Commands run with the same binary and the same configuration (`--config` is a
global flag): `docker compose … exec -T server /usr/local/bin/consolecrypt-server
admin …` or `kubectl exec deployment/… -- /usr/local/bin/consolecrypt-server admin
…`. They never give access to vault contents.

| Command | What it does |
|---|---|
| `serve` | Run the server (the default). |
| `migrate` | Apply migrations and exit. |
| `healthcheck` | Probe `/readyz` of the local listener; exit code 0 means ready. |
| `admin list-users` | Accounts: status, sign-in method (`password`, `oidc`, `ldap`), address verification, device and vault counts. |
| `admin verify-email --email …` | Mark the address verified (a server without mail). |
| `admin reset-token --email …` | Print a single-use account password reset code (valid for `CC_PASSWORD_RESET_TTL_SECS`). |
| `admin set-password --email … --password-stdin` | Set the password from the first stdin line; all sessions end. |
| `admin disable-user --email …` / `admin enable-user --email …` | Disable the account and revoke its sessions / enable it again. |
| `admin session revoke --email …` | End every session of the account. |
| `admin rotate-epoch --all` / `--vault <id>` | After restoring the database from a backup: rotate vault epochs so clients notice the rollback. |
| `admin limits show [--email …]` | Effective limits and quotas (of the server or an account). |
| `admin limits set --email … key=value…` | Override an account's limits and quotas; applies within 30 seconds. |
| `admin limits reset --email … [key…]` | Remove overrides (all of them without keys). |
| `admin auth status` | Sign-in mode, provider, last IdP/directory check, linked accounts. |
| `admin auth test [--login … [--password-stdin]]` | Repeat the start-up checks; with `--login` look up an LDAP user (a real bind with `--password-stdin`) or re-check an OIDC account at the IdP. |
| `admin identity link --email … --subject … [--issuer …]` | Link the account to an OIDC `sub` or an `objectGUID`; the account password is removed and sessions end. |
| `admin identity unlink --email … [--subject …]` | Remove the account's links (or one of them). |

[Source file on GitHub: CONFIGURATION.md ↗](https://github.com/evsikovas/consolecrypt-server/blob/main/docs/public/CONFIGURATION.md)

> **Keep in mind**
>
> Secret values — the database and SMTP passwords, a database URL with a password and the enterprise sign-in files — must never be published or committed. The server never logs them; \*\_FILE files should be readable only by the server process user.

<a name="server-maintenance"></a>

## 74. Your own server: backups, upgrades and commands

All persistent server data lives in PostgreSQL. A database backup plus the private configuration is what a restore needs. Admin commands manage accounts and sessions but never give access to vault contents.

| Admin command | What it does |
| --- | --- |
| admin list-users | Accounts: status, sign-in method (password, oidc, ldap), device and vault counts. |
| admin verify-email --email … | Marks the account email as verified (a server without SMTP). |
| admin reset-token --email … | Prints a single-use account password-reset token. |
| admin set-password --email … --password-stdin | Sets a new account password from stdin and signs out all sessions. |
| admin disable-user / enable-user --email … | Disables an account and revokes its sessions, or enables it again. |
| admin session revoke --email … | Signs out every session of the account. |
| admin limits show \| set \| reset --email … | Effective limits and quotas; overrides for one account (applied within 30 seconds). |
| admin rotate-epoch --all \| --vault &lt;id&gt; | After a database restore: rotates vault epochs so clients detect the rollback. |
| admin auth status \| test, admin identity link \| unlink | Corporate sign-in: IdP or AD checks and account linking (see the corporate sign-in chapter). |

1. Run pg\_dump in custom format regularly and keep encrypted copies off the database node. Separately keep server.env or your values file, secrets and the Caddy volumes. A copy contains account metadata even though vault contents are encrypted.

2. Test restoring into a separate empty database that no live client uses: compare tables, migrations, row counts and sharing\_instance.instance\_id. An archive listing does not replace a test restore.

3. After a disaster restore, close client access, restore the whole database before starting the API and run admin rotate-epoch --all before reopening: clients notice the rollback and re-upload what the backup lacks. The command does not reset trust in shared items; the server instance UUID must be preserved.

4. Upgrading: make and verify a backup, keep the previous digest and configuration. Update the clone (git pull) and change CC\_SERVER\_VERSION in server.env to the new version — or set CC\_SERVER\_IMAGE with the digest from server-image.json attached to the release on the consolecrypt-server repository’s Releases page. In Helm the new version arrives with the chart appVersion; pin image.digest for reproducibility. The image reports its own source link: CC\_SOURCE\_CODE\_URL (config.sourceCodeUrl) is only for a modified build, and a line left by the old generator should be removed. Then check /readyz, /v1/meta, mail and sync between two devices.

5. Migrations are built into the server and run at start; going back to an older image does not undo them. Use CC\_RUN\_MIGRATIONS=false (migrations.runAtStartup: false and migrations.job.enabled: false in Helm) only for a rollback you have verified as compatible. Recent migrations: 0008 device protection, 0009 owner deletion of shared items, 0010 shared notes and 0011 corporate sign-in, 0012 teams, 0013\_quotas\_limits quotas and request limits (it recounts objects and tombstones of every vault once, so a large database starts slower).

6. Do not change the PostgreSQL major version by switching the tag, and do not use down -v, docker volume prune or helm uninstall, or delete PVCs to upgrade. /healthz answers without touching the database (liveness), /readyz checks the database, /v1/meta shows the version, protocol and capabilities; Prometheus metrics are served on a separate port 9090.

### Docker Compose: backup and check

pg\_dump runs inside the PostgreSQL container over its local socket, so no password appears in arguments. The cc\_compose helper comes from the Docker chapter.

```text
umask 077
CC_BACKUP_FILE="$CC_INSTALL_DIR/backups/consolecrypt-$(date -u +%Y%m%dT%H%M%SZ).dump"
mkdir -p "$CC_INSTALL_DIR/backups"
cc_compose exec -T postgres pg_dump -U postgres -d consolecrypt \
  --format=custom --no-owner --no-acl > "$CC_BACKUP_FILE"
cc_compose exec -T postgres pg_restore --list < "$CC_BACKUP_FILE" > "$CC_BACKUP_FILE.list"
```

### Docker Compose: upgrading the image

First update the clone (git pull) and change CC\_SERVER\_VERSION in server.env to the new version (or CC\_SERVER\_IMAGE to its digest).

```text
cc_compose config --quiet
cc_compose pull server
cc_compose up -d --wait --wait-timeout 180 server
curl --fail "https://$CC_API_DOMAIN/readyz"
curl --fail "https://$CC_API_DOMAIN/v1/meta"
```

### Admin commands

The first line is Docker Compose, the second Kubernetes. After a database restore, rotate-epoch runs before client access returns.

```text
cc_compose exec -T server /usr/local/bin/consolecrypt-server admin verify-email --email user@example.com
kubectl -n consolecrypt exec deployment/consolecrypt -- \
  /usr/local/bin/consolecrypt-server admin rotate-epoch --all
```

[Every admin command →](#server-reference-admin)

[Source file on GitHub: HOSTING.md — backups, restore and upgrades ↗](https://github.com/evsikovas/consolecrypt-server/blob/main/docs/public/HOSTING.md)

> **Keep in mind**
>
> Restoring the server from a backup does not replace client backups: each user’s encrypted .ccbackup file and Recovery Kit remain their own safety net.
