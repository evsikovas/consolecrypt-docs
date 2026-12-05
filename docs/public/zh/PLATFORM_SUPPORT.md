# 平台支持ConsoleCrypt 1.0.0

参考文档译文 · [俄文原文](../PLATFORM_SUPPORT.md)

核心数据和操作函数使用通用的Flustter/Rust核心.
系统能力依赖于操作系统,成功的构建并不能取代验证.
真正的指纹扫描仪或USB密钥. 下面是实际发行的一套.

| 机会 | Windows | macOS | Linux | Android | iOS 模拟器 |
| --- | --- | --- | --- | --- | --- |
| SSH, SFTP, RDP, 数据库连接 | 对 | 对 | 对 | 对 | 临时港口 |
| Kubernetes和Docker通过SSH | 对 | 对 | 对 | 对 | 临时港口 |
| 本地终端和Docker此计算机 | 对 | 对 | 对 | 没有。 | 没有。 |
| KDBX 3/4,密码/密钥文件、文件夹、记录、生成器 | 对 | 对 | 对 | 对 | 对 |
| WebDAV和自动保存KDBX | 对 | 对 | 对 | 对 | 对 |
| 在调色板中查找密码并清除缓冲器 | 对 | 对 | 对 | 是, 屏幕按钮/ 键盘 | 对 |
| 菜单记录和文件夹之间的传输 | PCM, 拖放 | PCM, 拖放 | PCM, 拖放 | 菜单按钮/ 长按键 | 菜单按钮/ 长按键 |
| 当地KDBX | 文件编辑 | 文件编辑 | 文件编辑 | 应用程序的进口+出口 | 应用程序的进口+出口 |
| KDBX生物计量/PIN | (Windows号)你好 | 安全飞地系统保护 | 尚未执行 | Android Keystore + 系统请求 | 取决于模拟器的能力; 密码总是可用的 |
| FIDO2/PRF用于KDBX和储存 | 对 | 对 | 还没有。 | 还没有。 | 没有。 |
| AI通过定制API/Ollama | 对 | 对 | 对 | 对 | 对 |
| 安装本地内置AI | 对 | 对 | 是的,CPUx64。 \ N | 还没有。 | 没有。 |
| 保存通行证Docker/Kubernetes | 对 | 对 | 对 | 对 | 对 |
| 加密同步、 命令、 注释、 共享访问 | 对 | 对 | 对 | 对 | 临时港口 |

## 发布文件

- Windows x64:EXE安装器和便携式ZIP.
- macOS 苹果硅/英特尔:通用DMG.
- Linux×64:DEB和RPM;与特勤局的桌面环境.
- [Linux ARM64 · DEB / RPM · glibc 2.39+](https://consolecrypt.dev/download?lang=zh#linux-arm64)
- AndroidARM64:由APK签署,Android11+.
- iOS:Mac上的模拟器通用ZIP应用,iOS15+.
  它不是IPA、TestFlight或物理的iPhone应用。

每个软件包的构建版本/编号和SHA-256都发布. iOS模拟器.
问题1.0.0的强制性CI中包括:没有它的档案会阻碍出版物的出版。

## 密码的存储和同步

选中的本地文件会在计算机上编辑 。 电话系统。
采摘者可以退回临时副本,所以ConsoleCrypt进口.
在其永久私人存储中加密KDBX. 自动保存更改
此副本;"保存本地副本"通过系统对话框上传.
电话的原始文件不是自发的覆写.

WebDAV所有平台的作品相同: HTTPS URL带有一个最终的`.kdbx`.
防范冲突版本,自动节约,取消开放和超时.
参数WebDAV在内部同步E2EE,密码是单独的密语.
本地路径、生物鉴别信封和储存Docker/Kubernetes - 通道
它们不是同步的。
