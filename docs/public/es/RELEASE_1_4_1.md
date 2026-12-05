# ConsoleCrypt 1.4.1

Notas de la versión de prueba 1.4.1. Estas funciones se publicaron en la [versión 1.4.2](RELEASE_1_4_2.md).

ConsoleCrypt 1.4.1 permite dividir una pestaña del terminal en varias sesiones. Mantén a la vista la salida de un comando mientras consultas un registro o ejecutas el siguiente comando en el panel contiguo.

### ConsoleCrypt Terminal

- **Aplicación independiente.** ConsoleCrypt Terminal tiene su propio icono, un escudo con una T. Se corrigió un fallo que podía cerrar la aplicación al abrirla desde Finder en macOS.
- **Paneles y atajos.** Divide el panel activo hacia la derecha o hacia abajo desde la barra superior. Abre hasta nueve sesiones por pestaña y arrastra los separadores para ajustar el tamaño. En Mac usa ⌘[, ⌘] y ⌘W. En Windows y Linux usa Ctrl con las mismas teclas.
- **Imágenes en el terminal.** En los terminales locales de macOS y Linux puedes mostrar imágenes con `imgcat` y `kitten icat`. En sesiones locales de zsh y bash, `imgcat` elige automáticamente la transferencia rápida si la utilidad admite `--legacy`. No hace falta un alias. La imagen se desplaza junto con la salida y puedes seguir escribiendo debajo.
- **Paleta de comandos.** Usa las flechas e Intro para dividir paneles, buscar en el terminal, cambiar la codificación o abrir los ajustes. En Mac también puedes abrir los ajustes con Comando + coma.

### ConsoleCrypt

- **Terminal integrado.** La aplicación principal incorpora la misma división de paneles, los atajos y las imágenes en el terminal local. La barra de desplazamiento está debajo del botón de cierre, en el borde derecho de cada panel dividido. En ambas aplicaciones puedes ajustar la transparencia del fondo hasta el 75 % y mantener el texto opaco.
- **Búsqueda en ajustes.** Escribe parte del nombre de un ajuste y selecciona el resultado. La sección se abre y se desplaza hasta el control correspondiente. El terminal independiente también busca en sus demás pestañas de ajustes.
- **Acerca de.** La descripción ahora incluye servidores, terminales, archivos, bases de datos, contenedores y Kubernetes. Puedes abrir el sitio web, el canal de Telegram, el correo del autor y el código del cliente. Los perfiles sincronizados también muestran un enlace al código fuente si lo proporciona el servidor.
