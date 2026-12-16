# Automatización y ejecutores · 1.5.6

## Dónde se guardan los datos

- **Cliente.** La ficha, la carpeta de trabajo, la conexión verificada y la cola de trabajos son independientes. En otro dispositivo comprueba primero la carpeta. La ficha no transfiere archivos.

- **Sincronización.** La bóveda personal guarda una lista cifrada de referencias a ejecutores remotos. Cada entrada contiene `name`, `host_id` y `kind` (remote o service_remote). Se excluyen secretos, rutas locales, ID de instancia y permisos de ejecución. Las referencias de configuración del proyecto se sincronizan aparte.

- **Servidor SSH.** El ejecutor de servicio procesa los trabajos y programaciones aceptados y conserva eventos y resultados. El componente de sesiones SSH gestiona las terminales interactivas. Comprueba los dos componentes por separado.

- **macOS.** Las versiones para Intel y Apple Silicon comparten ocho archivos de Runner dentro de la aplicación. Al instalar o actualizar el agente, ConsoleCrypt elige el archivo adecuado para el equipo Linux de destino y comprueba su SHA-256 con el catálogo integrado. Si falta un archivo o está dañado, reinstala ConsoleCrypt desde un DMG verificado.

[Proyectos de la biblioteca · 1.5.6](../../../guide/es.md#automation-projects)

![Solo hay metadatos de Edge. Puedes abrir una carpeta o quitar la entrada.](../../../assets/guide/library-missing-es.png)

## Instalación y actualización en el mismo servidor

La comprobación identifica arquitectura, distribución, glibc y systemd. El cliente de escritorio elige el paquete compatible. El archivo, el instalador y el manifiesto se verifican por separado durante el envío por SSH. Antes del registro se comprueban los archivos de Python y sus sumas. El error `dependency_files_digest` señala esta etapa y por sí solo no demuestra un fallo de acceso a PyPI.

Elige una ventana de mantenimiento. Comprueba servidor e instancia, espera a que terminen los trabajos y evita nuevos inicios simultáneos. El cliente verifica la instancia con su manifiesto. El instalador prepara un entorno separado antes de cambiar el servicio. Verifica estado, ID y programaciones antes del primer check.

[Instalar el agente de ConsoleCrypt para la automatización](../../../guide/es.md#automation-runner-install)

![Añadir guarda la conexión. Actualizar modifica el componente del servidor.](../../../assets/guide/agent-existing-es.png)

## Cambiar de equipo

Sincroniza la bóveda personal y comprueba que incluya el equipo SSH. Configura el acceso en el nuevo dispositivo. Tras verificar dirección y clave, inicia la detección. Añade la instancia activa sin reinstalar. Si el servicio está detenido o hay un error, resuélvelo y repite la verificación. Configura WSL2 o Python local por separado.

[Conectar un ejecutor de otro dispositivo](../../../guide/es.md#automation-runner-sync)

## Recuperación tras perder la conexión

Busca el trabajo original en el historial. Revisa salida, detalles, equipos, código de salida, cancelación y tiempo de espera. Evita repetir apply si se desconoce el resultado. Borrar el historial local y desinstalar el agente son acciones diferentes. Revisa trabajos, programaciones y la confirmación del servidor antes de desinstalar.

![El historial distingue trabajos correctos, fallidos y cancelados. La barra permanece fija al desplazarte.](../../../assets/guide/agent-jobs-es.png)

[Comprobar un trabajo tras una desconexión](../../../guide/es.md#automation-background-jobs)

## Implementación

- [Lista cifrada de ejecutores](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/rust/app-core/src/automation_runners/roster.rs)
- [Selección de paquetes y comprobación del servidor](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/rust/app-core/src/bundled_runner.rs)
- [Instalación y actualización](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/runner/deployment/host_install.py)
- [Verificación del contenido de los paquetes](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/session-agent/verify_service_bundles.py)
