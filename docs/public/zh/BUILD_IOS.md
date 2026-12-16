# 构建 iOS 版 ConsoleCrypt

ZIP 适用于 Mac 上的 iOS 模拟器。真机需要单独签名的构建。

## 要求

- macOS,通过`xcode-select`和iOSSDK选择了完整的Xcode安装;
- 在Xcode 模拟器运行时间中安装;
- 小蝶、可可花、碎屑/破碎和Python 3
- 装配工具来自[общего руководства](BUILDING.md).

不要在同一时间同时进行蝶式测试或其他本地建筑
退房 退房 退房 他们使用共享生成的文件. 私人签名钥匙,
Git不添加提供配置文件和个人团队设置 。

## 没有苹果账户的模拟器

从根寄存器 :

```sh
client/scripts/build-ios.sh --simulator
```

脚本为ARM64和Intel模拟器安装 Rust目标, 保留
一个新的构建数字会编译真实的内核,并检查版本在`Info.plist`.
结果有`dist/ios/`:ZIP与`Runner.app`,SHA-256以及文件版本.
失败的尝试也会消耗数字;不要手动减少计数器 。

在Xcode 中运行想要的模拟器 。 对于本脚本收集的应用程序 :

```sh
xcrun simctl install booted client/flutter/build/ios/iphonesimulator/Runner.app
xcrun simctl launch booted io.consolecrypt.consolecrypt
```

对于多个模拟器,而不是`booted`指定理想设备的UDID.
ZIP,先检查SHA-256,然后打包`Runner.app`并安装
由他同一支队伍。 这个ZIP不是安装在iPhone上的IPA.

### [iOS Simulator ZIP](https://consolecrypt.dev/download?lang=zh)

下载 ZIP 并核对 GitHub 上的 SHA-256。解压并启动模拟器，在包含 Runner.app 的目录中执行以下命令。

~~~sh
xcrun simctl install booted Runner.app
xcrun simctl launch booted io.consolecrypt.consolecrypt
~~~

## GitHub行动和iOS模拟器

在工作流程`Client tag release`中,工作流程`ios`在源头检查后开始
`cc-macos-arm64`)),无论工作macOS. 设置
`MACOS_BUILD_RUNNER`只改变工作macOS. 任务iOS发射
`ci-ios.sh --build-only` ,在单独的模拟器中安装并打开预览.
动作文物包含**完整模拟器ZIP**,它的SHA-256和版本文件.
保存期为30天. 在成功验证所有工作平台后`publish`
版本收据经过核实,七个包会自动发布.
校验和于GitHub发布. 推线本身释放不运行。
[Раннеры и номера сборок](GITHUB_ACTIONS.md)

在GitHub行动`Client tag release`中,在主机源门之后运行`ios`,
独立于macOS工作,在献身的Mac跑车上. 其上传.
完整的模拟器 ZIP, 校验和版本接收。 毕竟是平台
通过,出版单位对收据进行核对,自动公布发行情况.
文物和发行的ZIP是用于模拟器,而非可安装的iPhone IPA.

## 一个真正的iPhone.

```sh
client/scripts/build-ios.sh --device
```

结果是一个没有签名的ARM64开发捆绑. 他检查汇编。
它不是作为普通应用程序安装在电话上。 安装
在Xcode中打开`client/flutter/ios/Runner.xcworkspace`,选择您的手机.
以您的 Apple 账户/ 个人团队 设置签名功能( C)
在您的手机上打开开发者模式,从Xcode 运行Runner 。 必要时,
为您的团队选择一个独特的捆绑标识符 。

签名和发行提供规则由苹果公司定义:
([настройка iOS в Flutter](https://docs.flutter.dev/platform-integration/ios/setup)号),,
[Apple Developer account](https://developer.apple.com/help/account/basics/about-your-developer-account)
TestFlight/App Store 需要一个苹果程序; 模拟器
不确认是否愿意在商店中发表。
