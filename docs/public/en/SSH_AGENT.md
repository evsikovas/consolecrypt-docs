# ConsoleCrypt’s own SSH session agent

> 1.5.6. Screenshots use the client UI with demo data. Build numbers can differ.

Start a long-running task in a named session on the host. The user service keeps the terminal running when you close your laptop, change networks or restart ConsoleCrypt. On a second device, open the same session as the same Linux user. Different Linux accounts on that host have separate sessions.

[ConsoleCrypt’s own SSH session agent · 1.5.6](../../../guide/en.md#terminal-ssh-agent)

## How input and output travel

```text
SSH + tmux          SSH → PTY → tmux client → tmux server → PTY → shell  (2 PTY)
SSH + ConsoleCrypt  SSH → Unix socket → ConsoleCrypt agent → PTY → shell  (1 PTY)
```

In a typical interactive tmux setup, SSH allocates a PTY for the tmux client and the tmux server allocates another for the shell. ConsoleCrypt opens an SSH channel directly to the agent’s Unix socket. The agent creates one PTY for the process. This path avoids the intermediate PTY and tmux client and requires no additional listening TCP port. The count is for one attached session. A separate regular SSH tab can have its own PTY.

On attachment the client receives terminal state and subsequent output. A gap requires a fresh snapshot. Client and agent negotiate the output format for high-volume sessions. The shorter path has no fixed speedup. Network latency, host load and output volume still matter.

## Installation and storage on Linux

SSH sessions require the built-in SSH client, Linux x86-64 or ARM64, a systemd user manager, systemctl, loginctl and SSH Unix socket forwarding (StreamLocal). Select the relevant tab, then **ConsoleCrypt agent**. Check the account shown in the panel. If the service is installed but stopped, use **Start service**.

![Check which Linux account will own the service before installing it.](../../../assets/guide/ssh-install-en.png)

```text
~/.local/share/consolecrypt/session-agent/
~/.config/systemd/user/consolecrypt-session-agent.service
~/.local/state/consolecrypt/ta/
```

Programs, the user service and session state live in the selected user’s home on the SSH host. The terminal.journal file records output and resize events. Output may contain commands, service responses and sensitive data. Consider that when backing up the home directory or granting access to it.

The current implementation supports up to 16 simultaneous connections to one session. Each journal is limited to 256 MiB. If the next record would exceed the limit, the agent stops the session to preserve recovery data. Use a separate rotating log for continuous high-volume output.

## Test with two devices

1. On the first device create an Ops session and run `echo $$`. Record the PID and leave the session running.

2. Connect to the same host as the same user on the second device. Open Ops. Check the earlier output and PID. Both clients can type into the same shell.

3. Disconnect one client. The other remains attached. **End session** stops the process for everyone. Ending a session, hiding it or removing the agent leaves the journals on the host. After a server reboot, saved output does not imply the old process is still alive.

![The Ops tab is attached to a server process. Leave running returns to the regular SSH tab.](../../../assets/guide/ssh-active-en.png)

## If reconnection fails

- Missing session. Check the address, account and service state. Refresh before creating another session.

- Service running but panel unavailable. Ask the administrator whether this connection permits StreamLocal. For problems after logout, check the systemd user manager and linger policy.

- Connection busy. Detach an unused tab. For an older single-connection agent, schedule an update after stopping active sessions.

[Tasks, status and output access](../../../guide/en.md#terminal-ssh-tasks)

## Implementation

- [SSH channel and output negotiation](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/rust/app-core/src/session_agent_stream.rs)
- [PTY and screen recovery](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/session-agent/src/main.rs)
- [Terminal journal](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/session-agent/src/store.rs)
- [Concurrent attachments](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/session-agent/src/control.rs)
- [Service installation](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/rust/app-core/src/session_agent_host.py)
