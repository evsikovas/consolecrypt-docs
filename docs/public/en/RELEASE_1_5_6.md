# ConsoleCrypt 1.5.6

The direct Android APK has a new signing key. Before uninstalling the old direct APK, save an encrypted backup outside the app and verify you can restore it. Install 1.5.6 and restore your data. If you installed via RuStore, update through the store. Pick up the same SSH session after a disconnect or check how an Ansible job finished. Ask AI to inspect a server with `$cc-cli` in chat. You choose the hosts, permissions and time limit.

- **SSH session agent**. The ConsoleCrypt agent keeps named sessions and output history on Linux. Leave a process running and reconnect from another device with the same Linux account. Each shell uses one pseudoterminal. A server reboot stops the process.
- **Ansible automation**. The automation agent works alongside the SSH session agent. Jobs started on the agent keep running after you disconnect. Open Jobs to check the log and exit code before retrying.
- **Runners across devices**. Sync the runner name, type and SSH host reference. Passwords, keys and execution permissions stay out of this list. Verify the agent over SSH and add it without reinstalling.
- **CLI and AI**. Install the cc-cli skill in CLI settings or use it in ConsoleCrypt chat. Ask about server load, services and logs. Review and confirm actions such as running a script or deploying a container. The bundled skill version now includes the client build number.
- **Projects and terminal tabs**. Create a project from the + menu while another is open. Remove a library entry and keep its files and job history. Restore an agent tab from the terminal toolbar.
- **Windows and WSLc**. ConsoleCrypt now handles image events in WSLc 3.1.0 Preview and retains support for 3.0.1 through 3.0.5.
- **Security**. We updated cryptographic dependencies and tightened permission and job isolation checks.

![ConsoleCrypt 1.5.6](https://raw.githubusercontent.com/evsikovas/consolecrypt-client/refs/tags/v1.5.6/docs/public/release-covers/1.5.6.png)
