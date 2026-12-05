# ConsoleCrypt 1.4.1

Notes from the 1.4.1 test build. These features shipped in the [public 1.4.2 release](RELEASE_1_4_2.md).

ConsoleCrypt 1.4.1 lets you split one terminal tab into several sessions. Keep a command’s output visible while you check a log or run the next command in the pane beside it.

### ConsoleCrypt Terminal

- **Standalone app.** ConsoleCrypt Terminal has its own shield icon with a T. Fixed a crash that could occur when opening the app from Finder on macOS.
- **Panes and shortcuts.** Use the toolbar to split the active pane to the right or below. Each tab holds up to nine sessions, with draggable dividers. On Mac use ⌘[, ⌘] and ⌘W. On Windows and Linux use Ctrl with the same keys.
- **Inline images.** Local macOS and Linux shells display images from `imgcat` and `kitten icat`. In local zsh and bash sessions, `imgcat` automatically uses the faster transfer mode when the utility supports `--legacy`. No alias is needed. Pictures scroll with the output and the prompt returns underneath.
- **Command palette.** Choose split actions, terminal search, encoding or settings using the arrow keys and Enter. On Mac, press Command + comma to open settings directly.

### ConsoleCrypt

- **Built-in terminal.** The main app now shares pane layouts, shortcuts and inline image support in local shells. Each split pane has its scrollbar on the right, below the close button. Both apps support up to 75% terminal background transparency with opaque text.
- **Settings search.** Type part of a name in the Settings header. Choosing a result opens its section and scrolls to the control. Standalone Terminal also searches across its own settings tabs.
- **About.** The new description covers servers, terminals, files, databases, containers and Kubernetes. Open the website, Telegram, author email or client source code with a click. Synced profiles also link to the server source code when the server supplies a URL.
