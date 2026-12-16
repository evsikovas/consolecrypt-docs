# ConsoleCrypt CLI utility

On Windows, macOS and Linux, `consolecrypt-cli` uses the installed app’s profiles. Both clients see vault changes. Avoid editing one item in both clients simultaneously. Android and iOS do not include a separate CLI.

## Installation and verification

In **Settings → CLI utility**, install the commands. Open a new terminal and check which copy it finds. If PATH resolves to an older copy, check directory order and the PATH repair option in Settings. Removing the commands removes the link or PATH entry the app created.

```text
Windows     bin\consolecrypt-cli.exe   (PATH)
macOS       /usr/local/bin/consolecrypt-cli
Linux       ~/.local/bin/consolecrypt-cli

consolecrypt-cli --version
consolecrypt-cli --help
```

![Check the installed CLI path and build number.](../../../assets/guide/settings-cli-en.png)

## The cc-cli agent skill in 1.5.6

Choose the client under **Agent skill · cc-cli**. Installing instructions grants no host access. SKILL.md metadata uses the full app version including the build number. Update the installed copy separately. Compare `installed_version` with `bundled_version`.

```text
consolecrypt-cli skill status --agent codex
consolecrypt-cli skill show
consolecrypt-cli skill setup --agent codex --dry-run
consolecrypt-cli skill setup --agent codex
```

Use `--project` for the project directory instead of the home directory. Without it Codex uses `~/.agents/skills/cc-cli`. A managed copy that differs from the bundled one is `outdated`. For `modified`, preserve local changes and compare with `skill show`. The installer checks SHA-256 and preserves edits. Migration removes old cc-run and cc-result guides only when they match shipped copies exactly.

![The list identifies older installed skills. Selecting a client grants no server access.](../../../assets/guide/cli-skill-en.png)

[The cc-cli skill and its version · 1.5.6](../../../guide/en.md#cli-skill)

## Access profile and result lookup

In **CLI access**, check the hosts, accounts, operations and expiry. The selected user needs the SSH session agent. Group membership is captured at grant time. You can add hosts with other rights until the original expiry. Tools running under your local account can use this profile.

[Temporary access to selected hosts](../../../guide/en.md#cli-access)

![Check the selected host, permission level and duration before granting access.](../../../assets/guide/cli-grant-en.png)

Run the first command and substitute its profile and permitted host IDs below. Use only operations listed for that host. Replace RUN with the public run ID. If the reply was lost, use the last command to inspect the original run.

```text
consolecrypt-cli access info
consolecrypt-cli access run resource_usage --scope PROFILE --host HOST
consolecrypt-cli access result RUN --scope PROFILE --host HOST
```

Individual tasks support `task status ID`, `task wait ID --seconds 30` and, with output access, `task result ID`. Check the task’s own exit code. Revocation, expiry, vault locking or quitting the app ends temporary access. Processes already started may continue.

[Diagnostics in chat with $cc-cli · 1.5.6](../../../guide/en.md#ai-cli-chat)

[Review a Docker plan from the CLI · 1.5.6](../../../guide/en.md#docker-details-cli-review)

## Other commands and profiles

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

Append `--help` to a command for details. Global options include `--profile`, `--json`, `--offline` and `-v`. Choose another data directory with `--data-dir` or `CONSOLECRYPT_DATA_DIR`. Enter secrets at the prompt. Keep them out of shell history. Use a protected process environment for automation.

Use HTTPS by default. The `--insecure-http` flag allows plain HTTP beyond localhost. Only enable it on a trusted test network.

```text
CC_PASSPHRASE  CC_PASSWORD  CC_SECRET
CC_KEY_PASSPHRASE  CC_SSH_PASSWORD  CC_RECOVERY_KEY
```

## Implementation

- [Skill installation and version checks](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/rust/cc-cli/src/skill.rs)
- [Shared build number](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/scripts/bump-version.py)
- [Temporary access operations](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/rust/cc-cli/src/access.rs)
