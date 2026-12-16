# Compatibilidad de plataformas

## 1.5.6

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

[Agente de sesiones SSH propio de ConsoleCrypt](SSH_AGENT.md) · [Automatización y ejecutores · 1.5.6](AUTOMATION.md) · [Utilidad CLI de ConsoleCrypt](CLI.md)

## Compatibilidad de versiones anteriores

Referencia traducida · [Original en ruso](../PLATFORM_SUPPORT.md)

Los datos básicos y las funciones operativas utilizan un núcleo común de Flutter/Rust.
Las capacidades del sistema dependen del sistema operativo, y una construcción exitosa no sustituye la verificación.
Un escáner de huellas dactilares real o una llave USB. A continuación se muestra el conjunto real de liberación.

| Oportunidad | Windows | macOS | Linux | Android | iOS Simulador |
| --- | --- | --- | --- | --- | --- |
| SSH , SFTP , RDP, database connections | Sí. | Sí. | Sí. | Sí. | Puerto provisional |
| Kubernetes y Docker vía SSH | Sí. | Sí. | Sí. | Sí. | Puerto provisional |
| Terminales locales y Docker en esta computadora | Sí. | Sí. | Sí. | No. | No. |
| KDBX 3/4, archivo clave/contraseña, carpetas, registros, generador | Sí. | Sí. | Sí. | Sí. | Sí. |
| WebDAV y ahorro automático KDBX | Sí. | Sí. | Sí. | Sí. | Sí. |
| Encontrar contraseñas en la paleta y limpiar el búfer | Sí. | Sí. | Sí. | Sí, botón de pantalla / teclado | Sí. |
| Registros de menús y transferencia entre carpetas | PCM, arrastrar y soltar | PCM, arrastrar y soltar | PCM, arrastrar y soltar | Botón de menú / prensa de larga duración | Botón de menú / prensa de larga duración |
| Local KDBX | Edición de archivos | Edición de archivos | Edición de archivos | Importaciones a la aplicación + exportaciones | Importaciones a la aplicación + exportaciones |
| Biometrics/PIN for KDBX | Windows | Protección del sistema de enclave seguro | Aún no se ha aplicado | Android Keystore + petición del sistema | Depende de las capacidades de Simulator; contraseña siempre está disponible |
| FIDO2/PRF for KDBX and storage | Sí. | Sí. | Aún no. | Aún no. | No. |
| IA a través de API/Ollama personalizada | Sí. | Sí. | Sí. | Sí. | Sí. |
| Instalación de AI local incorporada | Sí. | Sí. | Sí, CPU x64. | Aún no. | No. |
| Salve los pases Docker / Kubernetes | Sí. | Sí. | Sí. | Sí. | Sí. |
| Sincronización cifrada, comandos, notas, acceso compartido | Sí. | Sí. | Sí. | Sí. | Puerto provisional |

## Liberar archivos

- Windows x64: EXE instalador y ZIP portátil.
- macOS Apple Silicon/Intel: Universal DMG.
- Linux x64: DEB y RPM; entorno de escritorio con Servicio Secreto.
- [Linux ARM64 · DEB / RPM · glibc 2.39+](https://consolecrypt.dev/download?lang=es#linux-arm64)
- Android ARM64: firmado por APK, Android 11+.
- iOS : Aplicaciones ZIP universales para Simulador en Mac, iOS 15+.
  No es una aplicación IPA, TestFlight o un iPhone físico.

Para cada paquete, se publican la versión/número de construcción y SHA-256. iOS Simulador
incluido en el CI obligatorio de la edición 1.0.0: la ausencia de su archivo bloquea la publicación.

## Almacenamiento y sincronización de contraseñas

El archivo local seleccionado se edita en ordenadores. Sistemas telefónicos.
El picker puede devolver una copia temporal, por lo que ConsoleCrypt la importa.
cifrado KDBX en su almacenamiento privado permanente. Cambios de ahorro automático
Esta copia; "Guardar copia local" la carga a través del diálogo del sistema.
El documento original del teléfono no está escrito espontáneamente.

WebDAV funciona lo mismo en todas las plataformas: HTTPS URL con una final `.kdbx` .
Protección contra versiones de conflictos, ahorro automático, cancelación de aperturas y timeouts.
Los parámetros WebDAV se sincronizan internamente E2EE , la contraseña es un secreto separado.
Rutas locales, sobres biométricos y almacenados Docker / Kubernetes -pasajes
No están sincronizados.
