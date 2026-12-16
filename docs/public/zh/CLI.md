# ConsoleCrypt CLI 工具

在 Windows、macOS 和 Linux 上，`consolecrypt-cli` 与已安装的应用共用配置。两者都能看到保险库的更改。请避免同时编辑同一条目。Android 和 iOS 不提供独立 CLI。

## 安装与验证

在“设置 → CLI 工具”中安装命令，打开新终端检查实际调用的副本。若 PATH 仍指向旧版本，请检查目录顺序以及设置中的 PATH 修复选项。移除 CLI 命令只会删除应用创建的链接或 PATH 条目。

```text
Windows     bin\consolecrypt-cli.exe   (PATH)
macOS       /usr/local/bin/consolecrypt-cli
Linux       ~/.local/bin/consolecrypt-cli

consolecrypt-cli --version
consolecrypt-cli --help
```

![在 1.5.6 中查看已安装的 CLI 路径和构建号。](../../../assets/guide/settings-cli-zh.png)

## 1.5.6 中的 cc-cli 代理技能

在“代理技能 · cc-cli”中选择客户端。安装说明文件不会授予主机访问权限。SKILL.md 元数据采用应用完整版本号，含构建号。已安装的副本需单独更新。对照 `installed_version` 和 `bundled_version`。

```text
consolecrypt-cli skill status --agent codex
consolecrypt-cli skill show
consolecrypt-cli skill setup --agent codex --dry-run
consolecrypt-cli skill setup --agent codex
```

使用 `--project` 可选择项目目录。默认情况下 Codex 使用 `~/.agents/skills/cc-cli`。`outdated` 表示受管理副本与内置版本不同。若状态为 `modified`，请保存本地修改并与 `skill show` 对照。安装程序验证 SHA-256 并保留用户修改。迁移仅移除与原始发行内容完全一致的 cc-run 和 cc-result。

![列表会显示仍在使用旧版技能的客户端。选择客户端不会授予服务器访问权限。](../../../assets/guide/cli-skill-zh.png)

[cc-cli 技能及版本 · 1.5.6](../../../guide/zh.md#cli-skill)

## 访问配置与结果查询

在“CLI 访问权限”中检查主机、账户、操作和期限。所选用户需安装 SSH 会话代理。授权时固定组成员。可为新增主机设置不同权限，有效期沿用原配置。同一本地账户下运行的工具可以使用此配置。

[临时访问指定主机](../../../guide/zh.md#cli-access)

![授权前核对所选主机、权限级别和有效期。](../../../assets/guide/cli-grant-zh.png)

先运行第一条命令，再填入返回的配置 ID 和一台获准主机的 ID。仅使用该主机列出的操作。将 RUN 替换为公开运行 ID。若响应丢失，可用最后一条命令查询原运行结果。

```text
consolecrypt-cli access info
consolecrypt-cli access run resource_usage --scope PROFILE --host HOST
consolecrypt-cli access result RUN --scope PROFILE --host HOST
```

单项任务可使用 `task status ID`、`task wait ID --seconds 30`，以及获得输出权限后的 `task result ID`。注意检查任务自身的退出码。撤销、到期、锁定保险库或退出应用会终止临时访问。已经启动的进程可能继续运行。

[在聊天中使用 $cc-cli 诊断 · 1.5.6](../../../guide/zh.md#ai-cli-chat)

[审核来自 CLI 的 Docker 计划 · 1.5.6](../../../guide/zh.md#docker-details-cli-review)

## 其他命令与配置

```text
consolecrypt-cli profiles
consolecrypt-cli unlock-check
consolecrypt-cli host list
consolecrypt-cli cred list
consolecrypt-cli ssh HOST
consolecrypt-cli ssh HOST -- uptime
consolecrypt-cli tunnel list
consolecrypt-cli sftp --help
consolecrypt-cli sync status
consolecrypt-cli device list
consolecrypt-cli backup --help
consolecrypt-cli recovery-kit --help
consolecrypt-cli passphrase --help
consolecrypt-cli ai --help
```

在子命令后添加 `--help` 查看帮助。全局选项包括 `--profile`、`--json`、`--offline` 和 `-v`。可通过 `--data-dir` 或 `CONSOLECRYPT_DATA_DIR` 更改数据目录。按提示输入机密，避免写入 Shell 历史。自动化时应使用受保护的进程环境。

默认使用 HTTPS。`--insecure-http` 允许在 localhost 之外使用未加密的 HTTP。仅在可信的测试网络中启用此选项。

```text
CC_PASSPHRASE  CC_PASSWORD  CC_SECRET
CC_KEY_PASSPHRASE  CC_SSH_PASSWORD  CC_RECOVERY_KEY
```

## 实现

- [技能安装与版本检查](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/rust/cc-cli/src/skill.rs)
- [统一构建号](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/scripts/bump-version.py)
- [临时访问操作](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/rust/cc-cli/src/access.rs)
