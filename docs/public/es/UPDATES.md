# Actualizaciones ConsoleCrypt

## Actualizar la habilidad y el agente

La habilidad cc-cli incluida usa la compilación de la aplicación. Actualiza la copia instalada desde los ajustes de CLI. Verifica el servidor por separado. Añadir un ejecutor activo conserva el agente instalado.

[Instalar y actualizar la habilidad cc-cli](../../../guide/es.md#cli-skill) · [Automatización y ejecutores](AUTOMATION.md)

![La lista muestra las versiones anteriores. Seleccionar un cliente no concede acceso a los servidores.](../../../assets/guide/cli-skill-es.png)

## Actualizaciones del cliente

En Windows , macOS , Android y Linux (una copia DEB o RPM), “Settings → Updates” ofrece cheques de inicio y un cheque manual. Un cheque no instala una actualización por sí mismo.

1. El APK de descarga directa para Android cambia de firma. Antes de desinstalar la versión anterior, guarda una copia de seguridad cifrada fuera de la aplicación y comprueba que puedes restaurarla. Vuelve a instalar ConsoleCrypt y recupera tus datos. Si instalaste la aplicación desde RuStore, actualízala en la tienda. Pulsa «Abrir RuStore» en Ajustes.

2. Apaga los cheques automáticos si prefieres los cheques manuales. Elija “Comprobar actualizaciones” y revisar la nueva versión y notas.

3. Guardar una copia de seguridad y terminar sesiones importantes antes de la instalación. Cuando se descarga a través de la aplicación, el paquete se comprueba contra metadatos firmados y un chequesum; la instalación requiere su acción.

4. En Windows , “Descargar e instalar” descarga y verifica el instalador; luego ConsoleCrypt cierra, el instalador actualiza la aplicación y la inicia de nuevo. SSH sesiones cerrar; perfiles y bóvedas se guardan. Una copia desempaquetada del archivo ZIP no puede actualizarse: descargar el instalador o un nuevo archivo de Descargas. El APK común Android utiliza el instalador APK del sistema; la variante RuStore utiliza la tienda.

5. Si falla la actualización de Windows, guarda una copia de la bóveda, descarga el instalador y ejecútalo sobre la instalación actual.

6. En Linux , Descargue e instale comprueba el paquete contra el feed firmado Linux y SHA-256; el sistema entonces pide la contraseña del administrador, y apt, dnf o zypper lo instala. Elija reiniciar para abrir la nueva versión; se mantienen perfiles, bóvedas y el llavero. Cierre el diálogo de contraseña cancela. Sin pkexec, o en un error, instalar el DEB o RPM de Descargas manualmente (ver el capítulo de instalación Linux).

7. En macOS , elija un nuevo nombre de archivo DMG o carpeta en el diálogo “Guardar y abrir” después de descargar. Una vez que se abra el DMG, deje la aplicación, arrastre la nueva copia a Aplicaciones y confirme la sustitución.

8. Cancelar el diálogo mantiene la descarga verificada lista para reingresar. Elija un nuevo nombre de archivo al guardar: un archivo existente nunca es sobrescrito.

![Actualizar la comprobación con una preferencia de arranque independiente.](../../../assets/guide/updates-en.png)

[Actualizaciones del cliente](../../../guide/es.md#updates)

Si macOS no abre la aplicación actualizada, descarga el DMG en el navegador y sustituye la aplicación en Aplicaciones.

[ConsoleCrypt](https://consolecrypt.dev/download?lang=es) · [Linux](BUILD_LINUX.md) · [iOS Simulator](BUILD_IOS.md) · [RuStore](ANDROID_RUSTORE.md)
