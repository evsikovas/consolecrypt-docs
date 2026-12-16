# ConsoleCrypt local terminals

## Keeping work running on a server

For a long task on a remote Linux host, open a session with ConsoleCrypt’s own agent. Use Leave running to reconnect from another computer. A regular local shell runs on your current device.

[ConsoleCrypt’s own SSH session agent](SSH_AGENT.md) · [Reconnecting and understanding what the server keeps](../../../guide/en.md#terminal-ssh-resume)

![Ops can be reopened. Archive has ended and can be removed from the list.](../../../assets/guide/ssh-agent-en.png)

[Terminal and settings in ConsoleCrypt](TERMINAL_WORKSPACE.md)

Translated reference · [Russian source](../LOCAL_TERMINALS.md)

## Local terminals: zsh, PowerShell and WSL

On macOS, Windows and Linux, open a local shell alongside SSH tabs. The shell runs as your OS user.

1. In the Cmd+K / Ctrl+K palette, choose New local terminal. macOS opens zsh immediately; Windows offers PowerShell, cmd and individual WSL distributions.

2. Open Terminal and use its new-tab button, Cmd+T on macOS or Ctrl+T on Windows. Under Local shells choose zsh, Windows PowerShell, Command Prompt or installed PowerShell 7. The app’s global “+” still opens the SSH/RDP host picker.

3. Each installed WSL distribution appears separately. Choose Ubuntu, Debian or another available distribution; you can open several tabs for one shell. The client does not install WSL itself.

4. Check the This computer label and WSL distribution name when switching between local and SSH tabs. Input, resizing, Ctrl+C and interactive programs use a real PTY/ConPTY. SFTP is an SSH-host action and is absent from the local tab.

5. AI receives the active shell dialect and only explicitly selected context. AI commands and snippets can be inserted into a local tab without Enter; automatic execution is disabled. Review the text and press Enter yourself if you want to run it.

6. Closing a tab ends its process. Restart shell starts a new session. Profile switch and quit close the shell and its current foreground process group. Locking the vault (also automatically) keeps terminals open: local and SSH tabs carry on after unlocking. Detached/background processes such as nohup are not searched for, and the entire WSL distribution is not stopped.

On Windows the local shell picker includes installed WSL distributions.

![Choosing local zsh and SSH hosts: real interface with demo profiles.](../../../assets/guide/terminal-local-picker-en.png)

[Local terminals: zsh, PowerShell and WSL](../../../guide/en.md#local-terminals)

## Terminal Only

Open a separate window with a local shell and put the tabs on the left or at the top.

1. Windows: open ConsoleCrypt Terminal from Start or run ConsoleCrypt Terminal.cmd from the portable ZIP. macOS: open ConsoleCrypt Terminal through Finder or Spotlight. Linux: choose ConsoleCrypt Terminal from the application menu or run consolecrypt --terminal-only.

2. Choose + or press Ctrl+K (⌘K on macOS) to open the palette and select an installed shell. The terminal toolbar controls tab placement.

3. Open new window appears below the available shells. The magnifier searches the active pane.

![Minimal mode with top tabs and the SFTP button on the left.](../../../assets/guide/terminal-minimal-top-en.png)

[Terminal Only](../../../guide/en.md#terminal-only)

[Terminal, tabs and selection](../../../guide/en.md#terminal) · [ConsoleCrypt Terminal](TERMINAL_WORKSPACE.md)
