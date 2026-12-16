# ConsoleCrypt for Linux: installation and build

Translated reference · [Russian source](../BUILD_LINUX.md)

Choose Linux x64 or Linux ARM64 to match your system architecture. Linux x64 targets Ubuntu 22.04, Debian 12 and Fedora 43 graphical desktops.

## Linux ARM64 on Raspberry Pi

For 64-bit ARM (aarch64), choose the Linux ARM64 card on Downloads. Use the DEB on Ubuntu 24.04 or Debian 13, or the RPM on a compatible RPM-based system. You need glibc 2.39 or later, a graphical desktop and an unlocked Secret Service keyring. On Raspberry Pi, check the architecture with `uname -m` and the glibc version with `getconf GNU_LIBC_VERSION`. Install ARM64 updates from the downloaded package.

[Linux ARM64 · DEB / RPM](https://consolecrypt.dev/download?lang=en#linux-arm64)

## System keyring

The client needs the D-Bus of the current session and the provider **Secret Service** with the already created one.
and the unlocked main keyboard. GNOME Keyring: It's usually the same.
Unlocks the entrance to the graphic session. In another environment, set up a compatible
Provider Secret Service and unlock the keyboard by means of the desktop.
The client does not create or unlock the keyboard and does not save the keys in the open.
Seen in her absence. Start ConsoleCrypt from your user.
**without `sudo` and within a graphics session, rather than with a separate SSH console.

## System-based folder selection for RDP

Selecting a local folder uses **XDG Desktop Portal** in D-Bus
your graphics session. DEB/RPM packets require service `xdg-desktop-portal`.
The dialogue itself is provided by a separate provider **FileChooser**
desktop: `xdg-desktop-portal-gnome` for GNOME,
`xdg-desktop-portal-kde` for KDE Plasma or `xdg-desktop-portal-gtk` for environments
GTK. The provider is usually part of the desktop. If he's not,
install the appropriate package via `apt` or `dnf` and re-enter the graphics
session. ConsoleCrypt does not assign a provider instead of desktop settings.

In wlroots environments, one `xdg-desktop-portal-wlr` is not enough to choose from.
Folders: You need an additional provider with FileChooser, such as GTK.
This is the requirement of the chosen [RFD XDG backend](https://docs.rs/rfd/0.15.4/rfd/#xdg-desktop-portal-backend).
Do not run an application with `sudo` or a separate D-Bus from another user.

## Installation `.deb`

Download the package to [странице загрузки](https://consolecrypt.dev/download?lang=en).
Open the terminal in the download directory and substitute the exact name of the received file:

```sh
sudo apt install ./ConsoleCrypt-*-linux-x64.deb
consolecrypt
```

`apt` establishes system dependencies; you can also open the packet with a graphical
program manager. If you do not have a Secret Service provider,
`gnome-keyring` and re-enter the graphics session.

## Installation `.rpm`

```sh
sudo dnf install ./ConsoleCrypt-*-linux-x64.rpm
consolecrypt
```

Fedora also needs a Secret Service provider, such as `gnome-keyring`.
Do not use `rpm --nodeps`: library checks must be performed `dnf`.

## Update and deletion

Save an encrypted backup and finish important SSH sessions. For DEB and RPM installations open Settings → Updates, choose Download and install, enter the administrator password and restart the app. If the button is missing, download the package for your architecture and install it over the existing copy. Keep the vault and keyring.

```sh
# Debian/Ubuntu
sudo apt remove consolecrypt
# Fedora
sudo dnf remove consolecrypt
```

Installing and deleting a package does not change the profiles in the home directory or keyboard.
Before transferring data between computers, save an encrypted backup
and a recovery kit. Do not remove the keys in the system keyboard manually.

## Build from source

Clone the entire repository along with `crates/`. Need Flutter **3.47.5**,
Rust of `rust-toolchain.toml`, Python 3.10+, Clang, CMake, Ninja, pkg-config,
GTK 3 headers, C/C++ compiler, Perl and tools `dpkg-deb` / `rpmbuild`.
For Ubuntu 22.04:

```sh
sudo apt update
sudo apt install clang cmake ninja-build pkg-config libgtk-3-dev libwayland-dev libstdc++-12-dev \
  build-essential perl libssl-dev python3 dpkg-dev rpm
client/scripts/build-linux.sh
```

Script reserves a new build number, compiles a real backend
`CC_MOCK=false` and creates both packets in `dist/linux/` together with SHA-256,
The exact version and description of the native files. Do not run several at the same time.
Flutter-assembly in one directory. Save `Cargo.lock` and `pubspec.lock`.

For a reproducible environment, there is
[`client/ci/linux/Dockerfile`](https://github.com/evsikovas/consolecrypt-client/blob/main/client/ci/linux/Dockerfile): Ubuntu 22.04,
Verified revision of the official Flutter and fixed Rust. Job `linux`
c [GitHub Actions](GITHUB_ACTIONS.md) uses Docker on a separate Linux x64
runner `cc-linux-k3s` and mounts only prepared public sources;
home directory, D-Bus, keyboards, SSH keys and Kubernetes configuration
They're not transferred to the container.

Image also contains Wayland Headers for Addiction `ashpd` and Service
`xdg-desktop-portal` / `xdg-desktop-portal-gtk` for own isolated
A graphical screening session. The presence of these packages in itself does not confirm the
Opening the dialog: you need a running portal, FileChooser provider and
separate check of folder selection. GTK-provider of test image is not assigned
It's a custom desktop.
Before packaging, the job passes tests of the real Rust bridge and the creation scenario
Storage, restart and unlock through the interface. They're made for them.
separate Xvfb, D-Bus and encrypted test keyboard that are deleted after
checks. Only fixed stages and results are included in the journal.
without passwords or words of recovery.

[Linux installation: DEB, RPM and keyring](../../../guide/en.md#linux-install) · [Client updates](../../../guide/en.md#updates)

![Update checking with a separate startup-check preference.](../../../assets/guide/updates-en.png)
