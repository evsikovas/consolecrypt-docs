# ConsoleCrypt 1.4.2

Split a terminal tab into independent sessions, check an Ansible playbook against a host group, then apply it with the same settings. Linux ARM64 joins the release with experimental DEB and RPM packages.

### ConsoleCrypt Terminal

- **Panes and keyboard shortcuts**. Split the focused pane to the right or below to keep a log beside your shell. Open up to nine sessions per tab and drag the dividers to resize them. On Mac use ⌘[, ⌘] and ⌘W to split or close a pane. On Windows and Linux use Ctrl with the same keys.
- **Inline images**. Local macOS and Linux shells display images from `imgcat` and `kitten icat`. In bash and zsh, `imgcat` selects the fast transfer mode when the utility supports `--legacy`. Windows includes `imgcat` for PowerShell and Command Prompt. Images scroll with the output.
- **Standalone app**. ConsoleCrypt Terminal has its own shield icon with a T. Fixed a crash when opening the app from Finder on Mac. Choose splits, search, encoding or settings in the command palette with the arrow keys and Enter.

### ConsoleCrypt

- **Terminal and navigation**. The built-in terminal shares panes, shortcuts and inline images with the standalone app. Each pane has a scrollbar on its right edge. Background transparency goes up to 75%. Search Settings by name or press `⌘,` on Mac to open them. Hold ⌘ or Ctrl to see assigned digits beside sidebar sections. About links to the website, Telegram and source code.
- **Automation**. Select targets from ConsoleCrypt hosts and groups or an INI/YAML inventory. The Runner, playbook and run controls take up less space, with the log docked at the bottom. Choose `check` or `apply` explicitly. After a successful check, apply the same parameters. PLAY RECAP shows zero counts as 0.
- **Local Runner recovery**. The client tries to reconnect if the local Runner becomes unreachable during validation or while reading a job log. Log reading resumes from the last event. If the reply to a submission was lost, check Jobs before launching it again.
- **Editor**. Enable autosave in Editor settings and select an interval from 1 to 30 minutes. It starts off, with a five-minute interval when enabled. Tab indents text and playbooks. On Mac you can create a folder in the folder picker. Select and copy the name in a host's details.
- **Linux ARM64**. Experimental DEB and RPM packages are available for 64-bit ARM Linux with glibc 2.39 or later. Raspberry Pi needs a compatible 64-bit OS and a graphical desktop session. Install ARM64 updates from the download page.

![ConsoleCrypt 1.4.2](https://raw.githubusercontent.com/evsikovas/consolecrypt-client/refs/tags/v1.4.2/docs/public/release-covers/1.4.2.png)
