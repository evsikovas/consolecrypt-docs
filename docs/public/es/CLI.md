# Utilidad CLI de ConsoleCrypt

En Windows, macOS y Linux, `consolecrypt-cli` usa los perfiles de la aplicación instalada. Los dos clientes ven los cambios. Evita editar la misma entrada en ambos al mismo tiempo. Android e iOS no incluyen una CLI independiente.

## Instalación y verificación

Instala los comandos desde **Ajustes → Utilidad CLI**. Abre otra terminal y comprueba qué copia encuentra. Si PATH apunta a una versión antigua, revisa el orden de directorios y la reparación de PATH en Ajustes. Desinstalar los comandos retira el enlace o entrada que creó la aplicación.

```text
Windows     bin\consolecrypt-cli.exe   (PATH)
macOS       /usr/local/bin/consolecrypt-cli
Linux       ~/.local/bin/consolecrypt-cli

consolecrypt-cli --version
consolecrypt-cli --help
```

![Comprueba la ruta y la compilación de la CLI.](../../../assets/guide/settings-cli-es.png)

## Habilidad de agente cc-cli en 1.5.6

Elige el cliente en **Habilidad del agente · cc-cli**. Instalar la guía no concede acceso a los equipos. SKILL.md usa la versión de la aplicación con el número de compilación. Actualiza la copia instalada por separado. Compara `installed_version` y `bundled_version`.

```text
consolecrypt-cli skill status --agent codex
consolecrypt-cli skill show
consolecrypt-cli skill setup --agent codex --dry-run
consolecrypt-cli skill setup --agent codex
```

Usa `--project` para el directorio del proyecto. Sin esa opción, Codex usa `~/.agents/skills/cc-cli`. El estado `outdated` indica que la copia gestionada difiere de la incluida. Ante `modified`, guarda los cambios y compara con `skill show`. El instalador comprueba SHA-256 y respeta las ediciones. La migración solo retira cc-run y cc-result si coinciden exactamente con las copias originales.

![La lista muestra las versiones anteriores. Seleccionar un cliente no concede acceso a los servidores.](../../../assets/guide/cli-skill-es.png)

[Habilidad cc-cli y su versión · 1.5.6](../../../guide/es.md#cli-skill)

## Perfil de acceso y consulta del resultado

En **Acceso CLI**, comprueba equipos, cuentas, operaciones y vencimiento. El agente de sesiones SSH debe estar instalado para el usuario elegido. Se guarda la composición del grupo al conceder acceso. Puedes añadir equipos con otros permisos hasta el vencimiento original. Las herramientas de tu cuenta local podrán usar el perfil.

[Acceso temporal a equipos concretos](../../../guide/es.md#cli-access)

![Comprueba equipo, permisos y duración antes de conceder acceso.](../../../assets/guide/cli-grant-es.png)

Ejecuta la primera orden y sustituye los ID del perfil y de un equipo autorizado. Usa solo las operaciones enumeradas para ese equipo. Sustituye RUN por el ID público de ejecución. Si se perdió la respuesta, consulta la ejecución original con la última orden.

```text
consolecrypt-cli access info
consolecrypt-cli access run resource_usage --scope PROFILE --host HOST
consolecrypt-cli access result RUN --scope PROFILE --host HOST
```

Para tareas individuales usa `task status ID`, `task wait ID --seconds 30` y, con acceso a la salida, `task result ID`. Comprueba el código de salida de la tarea. Revocar el perfil, alcanzar el vencimiento, bloquear la bóveda o cerrar la aplicación termina el acceso temporal. Los procesos iniciados pueden continuar.

[Diagnóstico desde el chat con $cc-cli · 1.5.6](../../../guide/es.md#ai-cli-chat)

[Revisar un plan de Docker desde la CLI · 1.5.6](../../../guide/es.md#docker-details-cli-review)

## Otros comandos y perfiles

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

Añade `--help` al comando. Las opciones globales incluyen `--profile`, `--json`, `--offline` y `-v`. Indica otro directorio mediante `--data-dir` o `CONSOLECRYPT_DATA_DIR`. Introduce los secretos cuando se soliciten. Evita guardarlos en el historial y usa un entorno protegido para automatizar.

Utiliza HTTPS por defecto. La opción `--insecure-http` permite HTTP sin cifrar fuera de localhost. Actívala solo en una red de pruebas de confianza.

```text
CC_PASSPHRASE  CC_PASSWORD  CC_SECRET
CC_KEY_PASSPHRASE  CC_SSH_PASSWORD  CC_RECOVERY_KEY
```

## Implementación

- [Instalación y comprobación de la versión](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/rust/cc-cli/src/skill.rs)
- [Número de compilación común](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/scripts/bump-version.py)
- [Operaciones de acceso temporal](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/rust/cc-cli/src/access.rs)
