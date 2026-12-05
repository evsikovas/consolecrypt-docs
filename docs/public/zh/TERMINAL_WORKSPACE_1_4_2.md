# ConsoleCrypt 1.4.2 终端与设置指南

在同一标签页中使用多个终端，在本地终端中查看图片，或按名称查找设置项。

## 拆分当前终端

在桌面版 ConsoleCrypt 或 ConsoleCrypt Terminal 中打开会话。点选一个窗格，然后在顶部工具栏选择向右拆分或向下拆分。新会话占用所选窗格的一半。每个标签页最多可有九个窗格。

拖动分隔线可调整大小。Mac 使用 ⌘[ 和 ⌘] 拆分，按 ⌘W 关闭当前窗格。Windows 和 Linux 使用 Ctrl 配合同样的键。各窗格右上角都有关闭按钮，滚动条位于按钮下方。

![拆分当前终端](../../../assets/guide/workspace-terminal-panes-zh.png)

## 在本地终端中显示图片

在 macOS 或 Linux 上打开本地终端，进入图片所在目录并运行 `imgcat ./logo.png`。安装 Kitty 工具后也可以运行 `kitten icat ./logo.png`。使用 imgcat 无需设置别名。

命令提示符会出现在图片下方。按回车后，图片会保留在终端历史记录中，随文本一起滚动。

在 Windows 上，在任一应用中打开本地 PowerShell 或命令提示符并运行 `imgcat ".\photo.png"`。安装包和便携 ZIP 均自带此命令，每个文件最多 16 MiB。

![在本地终端中显示图片](../../../assets/guide/workspace-terminal-images-zh.png)

## 查找设置项

打开设置。Mac 也可按 Command + 逗号键。在搜索框中输入名称的一部分，例如“字体”。每个结果下方都有所属分区，可区分终端和编辑器的同名设置。点击结果，或用方向键选择后按回车。

应用会展开对应分区并滚动到控件。在独立终端中也可搜索其他设置标签页。搜索背景透明度可将终端背景透明度调至最高 75%，文字仍然不透明。

![查找设置项](../../../assets/guide/workspace-settings-search-zh.png)

## 打开项目链接

在设置中打开“关于”。点击链接可访问官网、客户端源代码或 Telegram 频道。点击作者邮箱会打开邮件应用。

如果同步服务器提供了源代码链接，使用同步配置文件时也可以在这里查看。

![打开项目链接](../../../assets/guide/workspace-about-zh.png)
