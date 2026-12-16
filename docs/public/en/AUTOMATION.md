# Automation and runners · 1.5.6

## Where your data lives

- **Client.** The library entry, working folder, verified runner connection and job queue are distinct. On another device, check the project folder first. A library entry does not transfer files.

- **Sync.** The personal vault carries an encrypted list of remote runner references. Entries contain `name`, `host_id` and `kind` (remote or service_remote). Secrets, local paths, the installed instance ID and execution rights are excluded. Project settings references sync separately.

- **SSH host.** The service runner executes accepted jobs and schedules and stores events and results. The SSH session component handles interactive terminals. Check the two components independently.

- **macOS.** Intel and Apple Silicon share one set of eight Runner archives inside the app. When installing or updating the agent, ConsoleCrypt selects an archive for the target Linux host and checks its SHA-256 against the built-in catalog. If an archive is missing or damaged, reinstall ConsoleCrypt from a verified DMG.

[Library projects · 1.5.6](../../../guide/en.md#automation-projects)

![Only metadata is available for Edge. Open a folder or remove the entry.](../../../assets/guide/library-missing-en.png)

## Installation and in-place updates

The host check identifies the architecture, distribution, glibc and systemd. The desktop client selects a compatible bundled package. The archive, installer and manifest are verified separately over SSH. Python environment files and checksums are checked before registration. A `dependency_files_digest` error identifies this step and does not by itself establish that PyPI is unreachable.

Choose a maintenance window. Verify the host and instance, wait for jobs to finish and avoid overlapping starts. The client checks the installed instance against its manifest. The installer prepares a separate environment before switching the service. Check the state, ID and schedules before the first check run.

[Installing the ConsoleCrypt agent for automation](../../../guide/en.md#automation-runner-install)

![Adding saves a connection. Updating changes the component on the host.](../../../assets/guide/agent-existing-en.png)

## Moving to another computer

Sync the personal vault and check that it contains the SSH host. Set up access on the new device. After verifying the address and host key, run discovery. Add a running instance without reinstalling. If the service is stopped or reports an error, resolve it and check again. Configure local WSL2 or Python environments separately.

[Connecting a runner from another device](../../../guide/en.md#automation-runner-sync)

## Recovering after a connection loss

Find the original job in history. Open its output and details and check hosts, exit code, cancellation and timeout status. Avoid repeating apply while the outcome is unknown. Clearing local history and uninstalling a server agent have different effects. Before uninstalling, check jobs and schedules and read the host-specific confirmation.

![The history shows successful, failed and cancelled jobs. The action bar stays in place while you scroll.](../../../assets/guide/agent-jobs-en.png)

[Checking a job after a disconnect](../../../guide/en.md#automation-background-jobs)

## Implementation

- [Encrypted runner list](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/rust/app-core/src/automation_runners/roster.rs)
- [Package selection and host checks](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/rust/app-core/src/bundled_runner.rs)
- [Installation and updates](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/runner/deployment/host_install.py)
- [Package inventory verification](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/session-agent/verify_service_bundles.py)
