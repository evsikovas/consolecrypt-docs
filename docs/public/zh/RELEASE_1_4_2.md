# ConsoleCrypt 1.4.2

在同一个终端标签页中打开多个独立会话，对一组主机检查 Ansible playbook，再用相同参数执行。Linux ARM64 新增实验性 DEB 和 RPM 软件包。

### ConsoleCrypt Terminal

- **窗格和快捷键**。将当前窗格向右或向下拆分，即可并排查看日志和命令行。每个标签页最多容纳九个会话，可拖动分隔线调整大小。在 Mac 上用 ⌘[、⌘] 和 ⌘W 拆分或关闭窗格。在 Windows 和 Linux 上使用 Ctrl 配合同样的按键。
- **终端内图片**。macOS 和 Linux 本地终端支持 `imgcat` 和 `kitten icat`。如果工具支持 `--legacy`，bash 和 zsh 中的 `imgcat` 会自动选择快速传输。Windows 版自带 `imgcat`，可在 PowerShell 和命令提示符中使用。图片会随输出滚动。
- **独立应用**。ConsoleCrypt Terminal 使用带 T 字母的盾牌图标。修复了从 Mac 访达打开时可能崩溃的问题。在命令面板中使用方向键和回车，可拆分窗格、搜索、更改编码或打开设置。

### ConsoleCrypt

- **终端和导航**。内置终端同样支持窗格、快捷键和图片。滚动条位于每个窗格右侧。背景透明度最高可设为 75%。可以按名称搜索设置，在 Mac 上按 `⌘,` 即可打开。按住 ⌘ 或 Ctrl 可查看侧栏各项绑定的数字。“关于”页面提供官网、Telegram 和源代码链接。
- **自动化**。从 ConsoleCrypt 主机和分组或 INI/YAML 清单中选择目标。Runner、playbook 和运行参数采用紧凑布局，日志固定在底部。主动选择 `check` 或 `apply`。检查成功后，可以使用相同参数执行。PLAY RECAP 中的零值显示为 0。
- **本地 Runner 重连**。验证任务或读取日志时，如果本地 Runner 失去连接，客户端会尝试重连。日志从上次读取的事件继续。如果提交任务后的响应丢失，请在再次运行前查看任务列表。
- **编辑器**。在编辑器设置中启用自动保存并选择 1 至 30 分钟的间隔。此功能默认关闭，启用时默认为五分钟。Tab 可缩进文本和 playbook。在 Mac 的文件夹选择器中可以新建文件夹，在主机详情中可以选中并复制名称。
- **Linux ARM64**。为采用 glibc 2.39 或更高版本的 64 位 ARM Linux 提供实验性 DEB 和 RPM 软件包。Raspberry Pi 需要兼容的 64 位系统和图形桌面。请通过下载页面获取 ARM64 更新。

![ConsoleCrypt 1.4.2](https://raw.githubusercontent.com/evsikovas/consolecrypt-client/refs/tags/v1.4.2/docs/public/release-covers/1.4.2.png)
