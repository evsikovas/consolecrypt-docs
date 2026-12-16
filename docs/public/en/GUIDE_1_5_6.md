# ConsoleCrypt · 1.5.6

> The direct Android APK has a new signing key. Before uninstalling the old direct APK, save an encrypted backup outside the app and verify you can restore it. Install 1.5.6 and restore your data. If you installed via RuStore, update through the store.

Pick up the same SSH session after a disconnect or check how an Ansible job finished. Ask AI to inspect a server with `$cc-cli` in chat. You choose the hosts, permissions and time limit.

- [ConsoleCrypt’s own SSH session agent · 1.5.6](../../../guide/en.md#terminal-ssh-agent)
- [Reconnecting and understanding what the server keeps](../../../guide/en.md#terminal-ssh-resume)
- [Tasks, status and output access](../../../guide/en.md#terminal-ssh-tasks)
- [Library projects · 1.5.6](../../../guide/en.md#automation-projects)
- [Installing the ConsoleCrypt agent for automation](../../../guide/en.md#automation-runner-install)
- [Connecting a runner from another device](../../../guide/en.md#automation-runner-sync)
- [Checking a job after a disconnect](../../../guide/en.md#automation-background-jobs)
- [The cc-cli skill and its version · 1.5.6](../../../guide/en.md#cli-skill)
- [Temporary access to selected hosts](../../../guide/en.md#cli-access)
- [Diagnostics in chat with $cc-cli · 1.5.6](../../../guide/en.md#ai-cli-chat)
- [Project chat and file creation · 1.5.6](../../../guide/en.md#editor-project-chat)
- [Review a Docker plan from the CLI · 1.5.6](../../../guide/en.md#docker-details-cli-review)

![The Ops tab is attached to a server process. Leave running returns to the regular SSH tab.](../../../assets/guide/ssh-active-en.png)

## Platform support

| Feature | Windows x64 | macOS Intel / Apple Silicon | Linux x64 / ARM64 | Android / RuStore | iOS Simulator |
| --- | --- | --- | --- | --- | --- |
| ConsoleCrypt SSH sessions on a Linux host | Yes | Yes | Yes | Yes | Yes |
| Project library and job history | Yes | Yes | Yes | Yes | Yes |
| Check a remote runner over SSH | Yes | Yes | Yes | Yes | Yes |
| Install a service runner from bundled packages | Yes | Yes | Yes | No | No |
| Local runner | WSL2 | Python | Python | No | No |
| CLI, access profiles and $cc-cli completion | Yes | Yes | Yes | No | No |
| Agent task panel | Yes | Yes | Yes | No | No |

This table describes client capabilities. SSH sessions require a supported Linux host. On phones, open the agent in the active terminal’s tools. Use a remote runner for Ansible on mobile. Install the automation service from a desktop client.

Android and RuStore share the Android UI. The iOS archive targets the simulator on a Mac and cannot be installed on an iPhone. The table describes feature availability and does not certify physical-device tests.

## Update compatibility

After upgrading, verify migration to ~/.consolecrypt and access to the existing vault. Keep the previous directory until you verify the migration and back up your data. The client updates RSA dependencies for SSH and RDP. Package checks cover the runtime inventory and runner installer checksums on x86-64 and ARM64.

[ConsoleCrypt’s own SSH session agent](SSH_AGENT.md) · [Automation and runners · 1.5.6](AUTOMATION.md) · [ConsoleCrypt CLI utility](CLI.md)
