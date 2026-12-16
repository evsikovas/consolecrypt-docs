# 自动化与执行器 · 1.5.6

## 数据存储位置

- **客户端。**项目条目、工作目录、已验证的执行器连接和作业队列是独立对象。更换设备后先检查项目文件夹。项目库条目本身不会传输文件。

- **同步。**个人保险库同步加密的远程执行器引用列表。每条记录包含 `name`、`host_id` 和 `kind`（remote 或 service_remote）。列表不包含机密、本地路径、服务实例 ID 或执行权限。项目设置引用另行同步。

- **SSH 主机。**服务端执行器处理已接收的作业与计划，保存事件和结果。SSH 会话组件负责交互式终端。请分别检查这两个组件。

- **macOS。** Intel 和 Apple Silicon 版本共用应用内的八个 Runner 压缩包。安装或更新代理时，ConsoleCrypt 会根据目标 Linux 主机选择压缩包，并对照内置目录核验其 SHA-256。如果压缩包缺失或损坏，请使用已验证的 DMG 重新安装 ConsoleCrypt。

[项目库 · 1.5.6](../../../guide/zh.md#automation-projects)

![Edge 只有项目信息，可打开文件夹或移除条目。](../../../assets/guide/library-missing-zh.png)

## 安装与原位更新

主机检查会识别架构、发行版、glibc 和 systemd。桌面客户端选择兼容的内置软件包。通过 SSH 传输时，分别验证归档、安装程序及清单。注册前检查 Python 环境文件和校验和。`dependency_files_digest` 表示此步骤失败，仅凭该错误无法判定 PyPI 不可用。

选择维护窗口。核对主机和实例，等待作业完成并避免新的作业同时启动。客户端根据已安装实例的清单进行检查。安装程序先单独准备新环境，再切换服务。首次运行 check 前重新核对状态、ID 和计划。

[安装用于自动化的 ConsoleCrypt 代理](../../../guide/zh.md#automation-runner-install)

![添加操作保存连接，更新操作会更改主机上的组件。](../../../assets/guide/agent-existing-zh.png)

## 迁移到另一台电脑

同步个人保险库，确认其中包含目标 SSH 主机。在新设备上配置访问权限，验证地址和主机密钥后执行发现。运行中的实例可以直接添加，无需重装。若服务已停止或报告错误，请先处理再检查。WSL2 或本地 Python 环境需要单独配置。

[连接其他设备上的执行器](../../../guide/zh.md#automation-runner-sync)

## 断线后恢复

在历史中找到原作业，打开输出和详情，核对主机、退出码、取消和超时状态。结果未明时请勿重复执行 apply。清理本地历史与在服务器上卸载代理影响不同。卸载前请检查作业、计划和目标主机的确认提示。

![历史记录区分成功、失败和已取消的作业。滚动时操作栏保持固定。](../../../assets/guide/agent-jobs-zh.png)

[断线后检查作业](../../../guide/zh.md#automation-background-jobs)

## 实现

- [加密执行器列表](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/rust/app-core/src/automation_runners/roster.rs)
- [软件包选择和主机检查](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/rust/app-core/src/bundled_runner.rs)
- [安装与更新](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/runner/deployment/host_install.py)
- [软件包内容校验](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/session-agent/verify_service_bundles.py)
