# ConsoleCrypt用于Linux:安装和装配

参考文档译文 · [俄文原文](../BUILD_LINUX.md)

根据系统架构选择 Linux x64 或 Linux ARM64。Linux x64 面向 Ubuntu 22.04、Debian 12 和 Fedora 43 图形桌面。

## 在 Raspberry Pi 上使用 Linux ARM64

对于 64 位 ARM（aarch64），请在下载页面选择 Linux ARM64。在 Ubuntu 24.04 或 Debian 13 上使用 DEB，在兼容的 RPM 系统上使用 RPM。需要 glibc 2.39 或更高版本、图形桌面和已解锁的 Secret Service 密钥环。在 Raspberry Pi 上使用 `uname -m` 检查架构，使用 `getconf GNU_LIBC_VERSION` 检查 glibc 版本。ARM64 更新通过下载的软件包安装。

[Linux ARM64 · DEB / RPM](https://consolecrypt.dev/download?lang=zh#linux-arm64)

## 系统办事员

客户端需要当前会话的 D- Bus 和 提供者**Secret Service** 和已经创建的 。
和未解锁的主键盘。 GNOME Keyring:通常相同.
解锁图形会话的入口。 在另一个环境中,设置一个兼容的
提供特勤服务并通过桌面解锁键盘.
客户端不创建或解锁键盘,也不在打开时保存密钥.
在她不在的时候看见的 从用户开始ConsoleCrypt.
** 不含`sudo`,且在一个图形会话内,而非另设SSH控制台.

## RDP 的系统文件夹选择

本地文件夹选择器通过图形会话的 D-Bus 使用 **XDG Desktop Portal**。 DEB/RPM包需要服务`xdg-desktop-portal`.
对话本身由一个单独的提供者提供** FileChooser**
桌面 : `xdg-desktop-portal-gnome` GNOME,
`xdg-desktop-portal-kde` 用于 KDE Plasma 或 `xdg-desktop-portal-gtk` 用于环境
GTK(英语:GTK). 提供者通常是桌面的一部分. 如果他没有,
通过`apt`或`dnf`安装适当的软件包,并重新进入图形
届会。 ConsoleCrypt没有指定一个提供者而不是桌面设置.

在wlroot环境中,1`xdg-desktop-portal-wlr`不足以从中选择.
文件夹:您需要添加一个带有 FileChooser 的提供者,如 GTK 。
这是被选中者[RFD XDG backend](https://docs.rs/rfd/0.15.4/rfd/#xdg-desktop-portal-backend)的要求。
不要运行一个包含`sudo`的应用程序,或者从另一个用户中运行一个单独的D-Bus.

## 安装`.deb`

下载软件包到[странице загрузки](https://consolecrypt.dev/download?lang=zh).
在下载目录中打开终端并替换收到的文件的确切名称 :

```sh
sudo apt install ./ConsoleCrypt-*-linux-x64.deb
consolecrypt
```

`apt` 建立系统依赖性;您也可以用图形打开数据包
程序管理员。 如果你没有特勤局的提供商
`gnome-keyring` 并重新进入图形会话.

## 安装`.rpm`

```sh
sudo dnf install ./ConsoleCrypt-*-linux-x64.rpm
consolecrypt
```

费多拉还需要特勤局的提供商,例如`gnome-keyring`.
不要使用`rpm --nodeps`:必须进行图书馆检查`dnf`.

## 更新和删除

先保存加密备份并结束重要的 SSH 会话。若使用 DEB 或 RPM 安装，请打开“设置 → 更新”，选择“下载并安装”，输入管理员密码并重启应用。若没有该按钮，请下载对应架构的安装包并覆盖安装。保留保险库和密钥环。

```sh
# Debian/Ubuntu
sudo apt remove consolecrypt
# Fedora
sudo dnf remove consolecrypt
```

安装和删除软件包不会改变主目录或键盘中的配置 。
在计算机之间传输数据之前,请保存加密备份
还有救生包 不手工删除系统键盘中的密钥 。

## 来源材料的组件

将整个仓库和`crates/`一起克隆。 需要小蝶**3.47.5**,
Rust of `rust-toolchain.toml` , Python 3.10+, Clang, CMake, Ninja, pkg-config,
GTK 3头,C/C++编译器,Perl和工具`dpkg-deb`/`rpmbuild`.
乌本图22.04:

```sh
sudo apt update
sudo apt install clang cmake ninja-build pkg-config libgtk-3-dev libwayland-dev libstdc++-12-dev \
  build-essential perl libssl-dev python3 dpkg-dev rpm
client/scripts/build-linux.sh
```

脚本保留一个新的构建数字, 编译一个真实的后端
`CC_MOCK=false`和在`dist/linux/`中与SHA-256一起创建了两个包,
本土文件的准确版本和描述. 不同时运行多个 。
Flutter-组装在一个目录中. 保存`Cargo.lock`和`pubspec.lock`.

对于一个可复制的环境来说,
[`client/ci/linux/Dockerfile`](https://github.com/evsikovas/consolecrypt-client/blob/main/client/ci/linux/Dockerfile):乌班图22.04,
核实了官方Flutter和固定的Rust的修改. 职务`linux`
c[GitHub Actions](GITHUB_ACTIONS.md)在单独的Linuxx64上使用Docker
跑道`cc-linux-k3s`,只搭载已准备好的公共来源;
主目录, D- Bus, 键盘, SSH 键和 Kubernetes 配置
他们没有转移到容器里。

图片还包含Wayland致瘾信头`ashpd`和服务
`xdg-desktop-portal` / `xdg-desktop-portal-gtk` 自己隔离
图形筛选会话 。 这些软件包的存在本身并不能证实
打开对话框:您需要运行的门户、 FileChooser 提供者和
单独检查文件夹选择。 未指定测试图像的 GTK 提供者
这是自定义的桌面.
在包装之前,工作通过测试 真正的Rust桥 和创建情景
存储,重启和通过接口解锁. 是为众生所造.
将Xvfb、 D- Bus 和加密的测试键盘分开,然后删除
检查。 期刊只收录了固定阶段和结果.
没有密码或恢复的词。

[Linux 安装: DEB、RPM和密钥环](../../../guide/zh.md#linux-install) · [客户端更新](../../../guide/zh.md#updates)

![以单独的启动检查偏好更新检查 。](../../../assets/guide/updates-en.png)
