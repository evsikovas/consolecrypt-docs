# ConsoleCrypt · 1.5.6

> Android 直装 APK 已更换签名。卸载旧版前，请将加密备份保存在应用之外，并确认备份可以恢复。重新安装 1.5.6 后恢复数据。通过 RuStore 安装的用户请在商店内更新。

断线后可以重新进入原来的 SSH 会话，也可以查看 Ansible 任务的结果。在聊天中使用 `$cc-cli` 请 AI 检查服务器。由你选择主机、权限和访问时限。

- [ConsoleCrypt 自研 SSH 会话代理 · 1.5.6](../../../guide/zh.md#terminal-ssh-agent)
- [重新连接与服务器保存的内容](../../../guide/zh.md#terminal-ssh-resume)
- [任务、状态与输出权限](../../../guide/zh.md#terminal-ssh-tasks)
- [项目库 · 1.5.6](../../../guide/zh.md#automation-projects)
- [安装用于自动化的 ConsoleCrypt 代理](../../../guide/zh.md#automation-runner-install)
- [连接其他设备上的执行器](../../../guide/zh.md#automation-runner-sync)
- [断线后检查作业](../../../guide/zh.md#automation-background-jobs)
- [cc-cli 技能及版本 · 1.5.6](../../../guide/zh.md#cli-skill)
- [临时访问指定主机](../../../guide/zh.md#cli-access)
- [在聊天中使用 $cc-cli 诊断 · 1.5.6](../../../guide/zh.md#ai-cli-chat)
- [项目聊天与创建文件 · 1.5.6](../../../guide/zh.md#editor-project-chat)
- [审核来自 CLI 的 Docker 计划 · 1.5.6](../../../guide/zh.md#docker-details-cli-review)

![Ops 标签页已连接服务器上的进程。“转到后台”会返回普通 SSH 标签页。](../../../assets/guide/ssh-active-zh.png)

## 平台支持

| 功能 | Windows x64 | macOS Intel / Apple Silicon | Linux x64 / ARM64 | Android / RuStore | iOS Simulator |
| --- | --- | --- | --- | --- | --- |
| Linux 主机上的自研 SSH 会话代理 | 支持 | 支持 | 支持 | 支持 | 支持 |
| 项目库与作业历史 | 支持 | 支持 | 支持 | 支持 | 支持 |
| 通过 SSH 检查远程执行器 | 支持 | 支持 | 支持 | 支持 | 支持 |
| 从内置包安装服务端执行器 | 支持 | 支持 | 支持 | 不支持 | 不支持 |
| 本地执行器 | WSL2 | Python | Python | 不支持 | 不支持 |
| CLI、访问配置与 $cc-cli 补全 | 支持 | 支持 | 支持 | 不支持 | 不支持 |
| 代理任务面板 | 支持 | 支持 | 支持 | 不支持 | 不支持 |

下表列出客户端功能。SSH 会话需要受支持的 Linux 主机。在手机上，从当前终端的工具中打开代理。移动端 Ansible 使用远程执行器。请在桌面端安装自动化服务。

Android 与 RuStore 使用相同的 Android 界面。iOS 归档仅供 Mac 上的模拟器使用，无法安装到 iPhone 上。功能表说明功能范围，不代表已通过真机测试。

## 更新兼容性

更新后请检查迁移到 ~/.consolecrypt 的配置及原保险库的访问情况。验证并备份前请保留旧目录。SSH 和 RDP 的 RSA 依赖已更新。软件包检查覆盖 x86-64 和 ARM64 上的运行环境清单和安装程序校验和。

[ConsoleCrypt 自研 SSH 会话代理](SSH_AGENT.md) · [自动化与执行器 · 1.5.6](AUTOMATION.md) · [ConsoleCrypt CLI 工具](CLI.md)
