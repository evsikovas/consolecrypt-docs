# 平台支持

下表列出客户端功能。SSH 会话需要受支持的 Linux 主机。在手机上，从当前终端的工具中打开代理。移动端 Ansible 使用远程执行器。请在桌面端安装自动化服务。

| 功能 | Windows x64 | macOS Intel / Apple Silicon | Linux x64 / ARM64 | Android / RuStore | iOS Simulator |
| --- | --- | --- | --- | --- | --- |
| Linux 主机上的自研 SSH 会话代理 | 支持 | 支持 | 支持 | 支持 | 支持 |
| 项目库与作业历史 | 支持 | 支持 | 支持 | 支持 | 支持 |
| 通过 SSH 检查远程执行器 | 支持 | 支持 | 支持 | 支持 | 支持 |
| 从内置包安装服务端执行器 | 支持 | 支持 | 支持 | 不支持 | 不支持 |
| 本地执行器 | WSL2 | Python | Python | 不支持 | 不支持 |
| CLI、访问配置与 $cc-cli 补全 | 支持 | 支持 | 支持 | 不支持 | 不支持 |
| 代理任务面板 | 支持 | 支持 | 支持 | 不支持 | 不支持 |

Android 与 RuStore 使用相同的 Android 界面。iOS 归档仅供 Mac 上的模拟器使用，无法安装到 iPhone 上。功能表说明功能范围，不代表已通过真机测试。

[ConsoleCrypt 自研 SSH 会话代理](SSH_AGENT.md) · [自动化与执行器](AUTOMATION.md) · [ConsoleCrypt CLI 工具](CLI.md)

安装包和系统要求 → [ConsoleCrypt](https://consolecrypt.dev/download?lang=zh)

[Linux 安装: DEB、RPM和密钥环](../../../guide/zh.md#linux-install) · [客户端更新](../../../guide/zh.md#updates)

![宽窗口 Android 布局，左侧为导航，右侧为当前 SSH 终端。](../../../assets/guide/android-wide-terminal-zh.png)

## 密码文件和访问方式

桌面端可直接编辑本地 KDBX 文件。移动端需先导入，编辑后导出副本。要在多台设备共享同一个数据库，请配置 WebDAV。保险库同步连接设置，文件保留在 WebDAV 上。

[KDBX · WebDAV · Vault · OpenBao](KEEPASS.md)
