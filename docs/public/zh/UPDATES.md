# 最新情况ConsoleCrypt

## 更新技能和代理

内置 cc-cli 技能使用应用构建号。已安装的副本需从 CLI 设置中更新。请单独检查主机。添加运行中的执行器会保存连接，无需替换代理。

[安装和更新 cc-cli 技能](../../../guide/zh.md#cli-skill) · [自动化与执行器](AUTOMATION.md)

![列表会显示仍在使用旧版技能的客户端。选择客户端不会授予服务器访问权限。](../../../assets/guide/cli-skill-zh.png)

## 客户端更新

在Windows、macOS、Android和Linux(DEB或RPM副本)上,“Settings – Updates”提供启动检查和人工检查。 检查本身不会安装更新 。

1. Android 直装 APK 已更换签名。卸载旧版前，请将加密备份保存在应用之外，并确认备份可以恢复。重新安装 ConsoleCrypt 后恢复数据。通过 RuStore 安装的用户请在商店内更新。在设置中选择“打开 RuStore”。

2. 如果你喜欢人工检查,请关闭自动检查。 选择“ 检查更新” 并审查新版本和注释 。

3. 在安装前保存备份并完成重要会话 。 在通过应用程序下载时,会对照签名的元数据和检查和;安装需要您采取行动.

4. 在Windows上,“下载和安装”下载并验证安装器;然后ConsoleCrypt关闭,安装器更新应用程序并再次启动。 SSH会议结束;保存概况和金库。 从 ZIP 归档中解开的复制件无法更新自己:从下载下载下载安装器或一个新的归档. 普通AndroidAPK使用系统APK安装器;RuStore变体使用商店.

5. 若 Windows 更新失败，请先备份保险库，再从下载页获取安装程序并覆盖安装。

6. 在Linux上,下载并安装包与单独签名的Linuxfeed和SHA-256核对;系统然后要求管理员密码,然后pt,dnf或zypper安装. 选择重新开始打开新版本; 配置文件、 保险库和密钥环被保存 。 关闭密码对话框取消 。 没有pkexec,或者在错误中,手动从下载中安装DEB或RPM(见Linux安装章).

7. 在 macOS 上,在下载后在系统“保存和打开”对话框中选择一个新的 DMG文件名或文件夹。 一旦DMG打开,退出应用程序,将新副本拖至应用程序,并确认替换.

8. 取消对话框可以让已核实的下载准备进行重试 。 保存时选择新文件名: 已经存在的文件永远不会被覆盖 。

![以单独的启动检查偏好更新检查 。](../../../assets/guide/updates-en.png)

[客户端更新](../../../guide/zh.md#updates)

若更新后 macOS 无法打开应用，请通过浏览器下载 DMG 并替换“应用程序”中的应用。

[ConsoleCrypt](https://consolecrypt.dev/download?lang=zh) · [Linux](BUILD_LINUX.md) · [iOS Simulator](BUILD_IOS.md) · [RuStore](ANDROID_RUSTORE.md)
