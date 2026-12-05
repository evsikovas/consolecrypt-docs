# Terminal and settings in ConsoleCrypt 1.4.2

Keep several shells in one tab, display an image in a local terminal, or jump straight to a setting by name.

## Split the active terminal

On desktop, open a session in ConsoleCrypt or ConsoleCrypt Terminal. Click a pane and choose Split right or Split down in the toolbar. A new session takes half of the selected pane. Each tab supports up to nine panes.

Drag a divider to resize. On Mac, use ⌘[ and ⌘] to split, and ⌘W to close the active pane. On Windows and Linux use Ctrl with the same keys. Each split pane has its own close button and a scrollbar below it.

![Split the active terminal](../../../assets/guide/workspace-terminal-panes-en.png)

## Display an image in a local shell

On macOS or Linux, open a local shell, change to the directory containing the image and run `imgcat ./logo.png`. With Kitty’s utility installed, `kitten icat ./logo.png` also works. The regular imgcat command needs no shell alias.

The prompt returns below the image. Pressing Enter keeps the picture in the terminal history, where it scrolls with the surrounding text.

On Windows, open a local PowerShell or Command Prompt in either app and run `imgcat ".\photo.png"`. The command ships with the installer and portable ZIP and accepts files up to 16 MiB each.

![Display an image in a local shell](../../../assets/guide/workspace-terminal-images-en.png)

## Find a setting

Open Settings. On Mac you can press Command + comma. Type part of a name in Search settings, for example “font”. Each result shows its section so you can distinguish Terminal from Editor. Click a result or use the arrow keys and Enter.

The matching section opens and scrolls to the control. In standalone Terminal the search also covers the other settings tabs. Search for “background transparency” to adjust the terminal background up to 75% while keeping text opaque.

![Find a setting](../../../assets/guide/workspace-settings-search-en.png)

## Open the project links

In Settings, open About. Follow the links to the website, client source code or Telegram channel, or click the author’s email address to open your mail app.

Synced profiles also show the source code link supplied by their sync server, when available.

![Open the project links](../../../assets/guide/workspace-about-en.png)
