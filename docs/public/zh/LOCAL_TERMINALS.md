# ConsoleCrypt 本地终端

## 在服务器上保持任务运行

如需在 Linux 主机上执行耗时任务，请使用 ConsoleCrypt 自研代理创建会话，转入后台后可从其他电脑继续。普通本地 Shell 在当前设备上运行。

[ConsoleCrypt 自研 SSH 会话代理](SSH_AGENT.md) · [重新连接与服务器保存的内容](../../../guide/zh.md#terminal-ssh-resume)

![可重新打开 Ops。Archive 已结束，可以从列表中移除。](../../../assets/guide/ssh-agent-zh.png)

[ConsoleCrypt 终端与设置指南](TERMINAL_WORKSPACE.md)

参考文档译文 · [俄文原文](../LOCAL_TERMINALS.md)

## 本地终端: zsh、 PowerShell 和 WSL

在 macOS、Windows 和 Linux 上，你可以在 SSH 标签页旁打开本地终端。终端使用当前系统用户的权限。

1. 在Cmd+K / Ctrl+K调色板中,选择新的本地终端. macOS立即打开zsh; Windows提供PowerShell,cmd和单个WSL分布.

2. 开放终端并使用其新塔布按钮,Cmd+T在macOS或Ctrl+T在Windows. 在本地贝壳下选择zsh, WindowsPowerShell, Command Point 或安装PowerShell 7. 该应用程序的全球“+”仍然打开了SSH/RDP主机拾取器。

3. 每个安装的WSL分布单独显示. 选择 Ubuntu, Debian 或其它可用的发行区;您可以为一个 shell 打开多个标签 。 客户端不安装WSL本身.

4. 在本地和 SSH 标签之间切换时,请检查此计算机标签和 WSL 分布名称 。 输入,调整大小,Ctrl+C和交互程序使用真实的PTY/ConPTY. SFTP是SSH-宿主动作,不在本地标签中.

5. AI接收活性壳体方言,且仅明确选择上下文. AI命令和片段可以插入本地标签,而不包含 Enter;自动执行被禁用. 如果您想要运行,请按“ 输入” 键。请检查文本并按“ 输入” 键 。

6. 关闭标签结束其进程 。 重新启动 shell 启动新会话 。 配置切换并退出关闭 shell 及其当前前景处理组 。 锁定金库(也自动)保持终端开放:本地和SSH标签解锁后继续. 不搜索断层/ 背面进程,如 nohup 等, 并且不停止整个 WSL 分布 。

在 Windows 上，本地终端选择器还会列出已安装的 WSL 发行版。

![选择本地 zsh 和 SSH主机: 与演示配置文件的真实接口 。](../../../assets/guide/terminal-local-picker-en.png)

[本地终端: zsh、 PowerShell 和 WSL](../../../guide/zh.md#local-terminals)

## 仅终端模式

在独立窗口中打开本地 Shell，选项卡可放置在左侧或顶部。

1. Windows：从开始菜单打开 ConsoleCrypt Terminal，或运行便携 ZIP 中的 ConsoleCrypt Terminal.cmd。macOS：通过 Finder 或 Spotlight 打开 ConsoleCrypt Terminal。Linux：在应用程序菜单中选择 ConsoleCrypt Terminal，或运行 consolecrypt --terminal-only。

2. 点击「+」或按 Ctrl+K（macOS 上为 ⌘K）打开命令面板，再选择已安装的 Shell。通过终端工具栏可更改选项卡位置。

3. 打开新窗口位于 shell 列表末尾。放大镜可在当前窗格内搜索。

![最小模式带有顶标签和左侧的SFTP按钮.](../../../assets/guide/terminal-minimal-top-en.png)

[仅终端模式](../../../guide/zh.md#terminal-only)

[终端、 标签和选择](../../../guide/zh.md#terminal) · [ConsoleCrypt Terminal](TERMINAL_WORKSPACE.md)
