# ConsoleCrypt 自研 SSH 会话代理

> 1.5.6。截图来自使用演示数据的客户端界面，测试构建号可能不同。

在服务器上创建命名会话，再启动耗时任务。合上笔记本、切换网络或重启 ConsoleCrypt 时，用户服务仍会维持终端。在另一台设备上使用同一 Linux 账户打开该会话即可。同一主机上的不同 Linux 账户拥有各自独立的会话。

[ConsoleCrypt 自研 SSH 会话代理 · 1.5.6](../../../guide/zh.md#terminal-ssh-agent)

## 输入与输出路径

```text
SSH + tmux          SSH → PTY → tmux client → tmux server → PTY → shell  (2 PTY)
SSH + ConsoleCrypt  SSH → Unix socket → ConsoleCrypt agent → PTY → shell  (1 PTY)
```

通常，交互式 tmux 连接会由 SSH 为 tmux 客户端分配一个 PTY，再由 tmux 服务端为 Shell 分配一个。ConsoleCrypt 通过 SSH 通道直连代理的 Unix 套接字，由代理为进程创建一个 PTY。这条路径省去了中间 PTY 和 tmux 客户端，无需额外开放 TCP 端口。这里统计的是单个已连接会话，单独的普通 SSH 标签页可有自己的 PTY。

连接时客户端接收终端状态和后续输出。若数据流有缺口，需要获取新快照。客户端和代理会协商大量输出的传输格式。路径更短并不保证固定的加速比例，延迟还受网络、主机负载和输出量影响。

## Linux 安装与存储

需要内置 SSH 客户端、x86-64 或 ARM64 Linux、用户级 systemd、systemctl、loginctl，以及 SSH Unix 套接字转发（StreamLocal）。选择对应标签页并打开“ConsoleCrypt 代理”，核对账户。若服务已安装但处于停止状态，选择“启动服务”。

![安装前核对运行服务的 Linux 账户。](../../../assets/guide/ssh-install-zh.png)

```text
~/.local/share/consolecrypt/session-agent/
~/.config/systemd/user/consolecrypt-session-agent.service
~/.local/state/consolecrypt/ta/
```

程序、用户服务和会话状态存放在 SSH 主机上所选用户的主目录中。terminal.journal 记录终端输出和窗口大小变化。输出中可能包含命令、服务响应及敏感数据。请在备份主目录或授予访问权时考虑这些内容。

当前实现支持同一会话最多 16 个并发连接。每个会话的日志上限为 256 MiB。下一条记录若会超限，代理将停止会话以保留恢复数据。对于持续的大量输出，应使用单独的轮转日志。

## 双设备验证

1. 在第一台设备上创建 Ops 会话，执行 `echo $$`，记下 PID，再转到后台。

2. 在第二台设备上用同一账户连接原主机。打开 Ops，检查先前输出和 PID。两台客户端均能向同一个 Shell 输入命令。

3. 断开其中一个客户端，另一个仍保持连接。“结束会话”会停止所有人使用的进程。结束会话、隐藏条目或卸载代理都会保留服务器日志。服务器重启后，看到历史输出不代表原进程仍在运行。

![Ops 标签页已连接服务器上的进程。“转到后台”会返回普通 SSH 标签页。](../../../assets/guide/ssh-active-zh.png)

## 无法重新连接时

- 找不到会话。核对地址、账户和服务状态，先刷新列表再决定是否新建。

- 服务运行但面板不可用。请管理员确认当前连接允许 StreamLocal。若退出 SSH 后出现问题，请检查用户级 systemd 和 linger 策略。

- 连接已占用。断开不用的标签页。若旧版代理仅支持一个连接，请在结束活动会话后再更新。

[任务、状态与输出权限](../../../guide/zh.md#terminal-ssh-tasks)

## 实现

- [SSH 通道与输出协商](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/rust/app-core/src/session_agent_stream.rs)
- [PTY 与画面恢复](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/session-agent/src/main.rs)
- [终端日志](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/session-agent/src/store.rs)
- [并发连接](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/session-agent/src/control.rs)
- [安装服务](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/rust/app-core/src/session_agent_host.py)
