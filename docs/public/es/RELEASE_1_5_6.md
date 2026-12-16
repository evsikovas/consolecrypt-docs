# ConsoleCrypt 1.5.6

El APK de descarga directa para Android cambia de firma. Antes de desinstalar la versión anterior, guarda una copia de seguridad cifrada fuera de la aplicación y comprueba que puedes restaurarla. Instala la versión 1.5.6 y recupera tus datos. Si instalaste la aplicación desde RuStore, actualízala en la tienda. Retoma la misma sesión SSH tras un corte de conexión o consulta el resultado de una tarea de Ansible. Pide a la IA que revise un servidor con `$cc-cli` en el chat. Tú eliges los equipos, los permisos y el plazo de acceso.

- **Agente de sesiones SSH**. El agente de ConsoleCrypt guarda las sesiones con nombre y el historial de salida en Linux. Deja un proceso en segundo plano y vuelve a conectarte desde otro dispositivo con la misma cuenta de Linux. Cada shell usa un pseudoterminal. Al reiniciar el servidor se detiene el proceso.
- **Automatización con Ansible**. El agente de automatización trabaja junto al de sesiones SSH. Las tareas iniciadas en el agente siguen en ejecución aunque se pierda la conexión. Consulta el registro y el código de salida antes de volver a lanzarlas.
- **Runners en otros dispositivos**. La lista sincroniza el nombre, el tipo y la referencia al host SSH. Excluye contraseñas, claves y permisos de ejecución. Verifica el agente por SSH y añádelo sin reinstalarlo.
- **CLI e IA**. Instala la habilidad `cc-cli` en los ajustes de la CLI o úsala en el chat de ConsoleCrypt. Consulta la carga, los servicios y los registros del servidor. Revisa y confirma la ejecución de scripts o el despliegue de contenedores. La versión de la habilidad incluye el número de compilación del cliente.
- **Proyectos y terminal**. Crea un proyecto desde el menú + con otro ya abierto. Retira una entrada de la biblioteca sin perder archivos ni historial. Restaura una pestaña del agente desde la barra del terminal.
- **Windows y WSLc**. Se admiten los eventos de imágenes de WSLc 3.1.0 Preview y se mantiene la compatibilidad con las versiones 3.0.1 a 3.0.5.
- **Seguridad**. Actualizamos las dependencias criptográficas y reforzamos las comprobaciones de permisos y aislamiento de tareas.

![ConsoleCrypt 1.5.6](https://raw.githubusercontent.com/evsikovas/consolecrypt-client/refs/tags/v1.5.6/docs/public/release-covers/1.5.6.png)
