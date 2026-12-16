# Compatibilidad de plataformas

La tabla muestra funciones del cliente. Las sesiones SSH requieren un servidor Linux compatible. En el teléfono abre el agente desde las herramientas de la terminal activa. Para Ansible en el móvil usa un ejecutor remoto. Instala el servicio desde el escritorio.

| Función | Windows x64 | macOS Intel / Apple Silicon | Linux x64 / ARM64 | Android / RuStore | iOS Simulator |
| --- | --- | --- | --- | --- | --- |
| Sesiones SSH de ConsoleCrypt en un servidor Linux | Sí | Sí | Sí | Sí | Sí |
| Biblioteca de proyectos e historial de trabajos | Sí | Sí | Sí | Sí | Sí |
| Verificar un ejecutor remoto por SSH | Sí | Sí | Sí | Sí | Sí |
| Instalar el ejecutor con paquetes incluidos | Sí | Sí | Sí | No | No |
| Ejecutor local | WSL2 | Python | Python | No | No |
| CLI, perfiles de acceso y sugerencia $cc-cli | Sí | Sí | Sí | No | No |
| Panel de tareas del agente | Sí | Sí | Sí | No | No |

Android y RuStore comparten la interfaz Android. El archivo iOS es para el simulador de Mac y no se puede instalar en un iPhone. La tabla describe funciones y no certifica pruebas en dispositivos físicos.

[Agente de sesiones SSH propio de ConsoleCrypt](SSH_AGENT.md) · [Automatización y ejecutores](AUTOMATION.md) · [Utilidad CLI de ConsoleCrypt](CLI.md)

Paquetes y requisitos → [ConsoleCrypt](https://consolecrypt.dev/download?lang=es)

[Linux instalación: DEB, RPM y llavero](../../../guide/es.md#linux-install) · [Actualizaciones del cliente](../../../guide/es.md#updates)

![Ventana ancha de Android con navegación lateral y un terminal SSH activo.](../../../assets/guide/android-wide-terminal-es.png)

## Archivos de contraseñas y acceso

En el escritorio puedes editar un archivo KDBX directamente. En el móvil, impórtalo y exporta una copia tras editarlo. Usa WebDAV para abrir una misma base en varios dispositivos. La bóveda sincroniza los ajustes de conexión y el archivo permanece en WebDAV.

[KDBX · WebDAV · Vault · OpenBao](KEEPASS.md)
