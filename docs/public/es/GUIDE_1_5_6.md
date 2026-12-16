# ConsoleCrypt · 1.5.6

> El APK de descarga directa para Android cambia de firma. Antes de desinstalar la versión anterior, guarda una copia de seguridad cifrada fuera de la aplicación y comprueba que puedes restaurarla. Instala la versión 1.5.6 y recupera tus datos. Si instalaste la aplicación desde RuStore, actualízala en la tienda.

Retoma la misma sesión SSH tras un corte de conexión o consulta el resultado de una tarea de Ansible. Pide a la IA que revise un servidor con `$cc-cli` en el chat. Tú eliges los equipos, los permisos y el plazo de acceso.

- [Agente de sesiones SSH propio de ConsoleCrypt · 1.5.6](../../../guide/es.md#terminal-ssh-agent)
- [Cómo retomar una sesión y qué conserva el servidor](../../../guide/es.md#terminal-ssh-resume)
- [Tareas, estado y acceso a la salida](../../../guide/es.md#terminal-ssh-tasks)
- [Proyectos de la biblioteca · 1.5.6](../../../guide/es.md#automation-projects)
- [Instalar el agente de ConsoleCrypt para la automatización](../../../guide/es.md#automation-runner-install)
- [Conectar un ejecutor de otro dispositivo](../../../guide/es.md#automation-runner-sync)
- [Comprobar un trabajo tras una desconexión](../../../guide/es.md#automation-background-jobs)
- [Habilidad cc-cli y su versión · 1.5.6](../../../guide/es.md#cli-skill)
- [Acceso temporal a equipos concretos](../../../guide/es.md#cli-access)
- [Diagnóstico desde el chat con $cc-cli · 1.5.6](../../../guide/es.md#ai-cli-chat)
- [Chat del proyecto y creación de archivos · 1.5.6](../../../guide/es.md#editor-project-chat)
- [Revisar un plan de Docker desde la CLI · 1.5.6](../../../guide/es.md#docker-details-cli-review)

![La pestaña Ops está conectada al proceso remoto. Dejar en segundo plano vuelve a la pestaña SSH normal.](../../../assets/guide/ssh-active-es.png)

## Compatibilidad de plataformas

| Función | Windows x64 | macOS Intel / Apple Silicon | Linux x64 / ARM64 | Android / RuStore | iOS Simulator |
| --- | --- | --- | --- | --- | --- |
| Sesiones SSH de ConsoleCrypt en un servidor Linux | Sí | Sí | Sí | Sí | Sí |
| Biblioteca de proyectos e historial de trabajos | Sí | Sí | Sí | Sí | Sí |
| Verificar un ejecutor remoto por SSH | Sí | Sí | Sí | Sí | Sí |
| Instalar el ejecutor con paquetes incluidos | Sí | Sí | Sí | No | No |
| Ejecutor local | WSL2 | Python | Python | No | No |
| CLI, perfiles de acceso y sugerencia $cc-cli | Sí | Sí | Sí | No | No |
| Panel de tareas del agente | Sí | Sí | Sí | No | No |

La tabla muestra funciones del cliente. Las sesiones SSH requieren un servidor Linux compatible. En el teléfono abre el agente desde las herramientas de la terminal activa. Para Ansible en el móvil usa un ejecutor remoto. Instala el servicio desde el escritorio.

Android y RuStore comparten la interfaz Android. El archivo iOS es para el simulador de Mac y no se puede instalar en un iPhone. La tabla describe funciones y no certifica pruebas en dispositivos físicos.

## Compatibilidad de las actualizaciones

Tras actualizar, comprueba la migración a ~/.consolecrypt y el acceso a la bóveda anterior. Conserva el directorio original hasta verificar y hacer una copia. Se actualizaron dependencias RSA de SSH y RDP. Se comprueban el contenido del entorno y las sumas de los instaladores para x86-64 y ARM64.

[Agente de sesiones SSH propio de ConsoleCrypt](SSH_AGENT.md) · [Automatización y ejecutores · 1.5.6](AUTOMATION.md) · [Utilidad CLI de ConsoleCrypt](CLI.md)
