# ConsoleCrypt 1.4.2

Divide una pestaña del terminal en sesiones independientes, comprueba un playbook de Ansible en un grupo de hosts y ejecútalo con los mismos parámetros. Linux ARM64 se incorpora con paquetes DEB y RPM experimentales.

### ConsoleCrypt Terminal

- **Paneles y atajos**. Divide el panel activo hacia la derecha o hacia abajo para ver un registro junto a la consola. Abre hasta nueve sesiones por pestaña y arrastra los separadores para ajustar su tamaño. En Mac usa ⌘[, ⌘] y ⌘W para dividir o cerrar un panel. En Windows y Linux usa Ctrl con las mismas teclas.
- **Imágenes en el terminal**. Las consolas locales de macOS y Linux muestran imágenes con `imgcat` y `kitten icat`. En bash y zsh, `imgcat` elige la transferencia rápida si la utilidad admite `--legacy`. En Windows se incluye `imgcat` para PowerShell y cmd. Las imágenes se desplazan con la salida.
- **Aplicación independiente**. ConsoleCrypt Terminal tiene su propio icono de escudo con una T. Se corrigió un cierre al abrir la aplicación desde Finder. En la paleta de comandos, usa las flechas e Intro para dividir paneles, buscar, cambiar la codificación o abrir los ajustes.

### ConsoleCrypt

- **Terminal y navegación**. El terminal integrado ofrece los mismos paneles, atajos e imágenes. La barra de desplazamiento está en el borde derecho de cada panel. La transparencia del fondo llega al 75 %. Busca ajustes por nombre o ábrelos con `⌘,` en Mac. Mantén pulsada ⌘ o Ctrl para ver los números asignados en el menú lateral. Acerca de enlaza al sitio web, Telegram y el código fuente.
- **Automatización**. Elige hosts y grupos de ConsoleCrypt o un inventario INI/YAML. Los controles del Runner, el playbook y los parámetros son más compactos. El registro queda en la parte inferior. Selecciona `check` o `apply`. Tras una comprobación correcta puedes ejecutar con los mismos parámetros. PLAY RECAP muestra los contadores a cero como 0.
- **Reconexión del Runner local**. El cliente intenta reconectarse si pierde la comunicación al validar o leer el registro. La lectura continúa desde el último evento. Si se perdió la respuesta al iniciar una tarea, consulta Tareas antes de volver a iniciarla.
- **Editor**. Activa el guardado automático en los ajustes del editor y elige un intervalo de 1 a 30 minutos. Está desactivado inicialmente. Al activarlo, el intervalo es de cinco minutos. Tab aplica sangría al texto y a los playbooks. En Mac puedes crear una carpeta en el selector. Puedes seleccionar y copiar el nombre en la ficha de un host.
- **Linux ARM64**. Paquetes DEB y RPM experimentales para ARM Linux de 64 bits con glibc 2.39 o posterior. Raspberry Pi requiere un sistema de 64 bits compatible con escritorio gráfico. Instala las actualizaciones ARM64 desde la página de descargas.

![ConsoleCrypt 1.4.2](https://raw.githubusercontent.com/evsikovas/consolecrypt-client/refs/tags/v1.4.2/docs/public/release-covers/1.4.2.png)
