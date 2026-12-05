# Terminal y ajustes en ConsoleCrypt 1.4.2

Abre varias sesiones en una pestaña, muestra imágenes en el terminal local y busca un ajuste por su nombre.

## Dividir el panel activo

En el escritorio, abre una sesión en ConsoleCrypt o ConsoleCrypt Terminal. Haz clic en un panel y elige dividir a la derecha o hacia abajo en la barra superior. La sesión nueva ocupa la mitad del panel seleccionado. Puedes tener hasta nueve paneles por pestaña.

Arrastra el separador para ajustar el tamaño. En Mac, divide con ⌘[ y ⌘] y cierra el panel activo con ⌘W. En Windows y Linux usa Ctrl con las mismas teclas. La barra de desplazamiento de cada panel dividido queda debajo del botón de cierre.

![Dividir el panel activo](../../../assets/guide/workspace-terminal-panes-es.png)

## Mostrar una imagen en el terminal local

En macOS o Linux, abre un terminal local, entra en la carpeta de la imagen y ejecuta `imgcat ./logo.png`. Si tienes la utilidad de Kitty, también puedes usar `kitten icat ./logo.png`. No hace falta configurar un alias para imgcat.

El cursor vuelve a aparecer debajo de la imagen. Al pulsar Intro, la imagen permanece en el historial y se desplaza junto con el texto.

En Windows, abre una consola local de PowerShell o cmd en cualquiera de las aplicaciones y ejecuta `imgcat ".\photo.png"`. El instalador y el ZIP portátil incluyen el comando. El límite es de 16 MiB por archivo.

![Mostrar una imagen en el terminal local](../../../assets/guide/workspace-terminal-images-es.png)

## Buscar un ajuste

Abre Ajustes. En Mac puedes usar Comando + coma. Escribe parte de un nombre, por ejemplo «fuente». Cada resultado indica su sección para que puedas distinguir el terminal del editor. Haz clic o usa las flechas y pulsa Intro.

La sección se abre y muestra el control elegido. En ConsoleCrypt Terminal también se buscan las demás pestañas de ajustes. Busca la transparencia del fondo para ajustarla hasta el 75 % y mantener el texto opaco.

![Buscar un ajuste](../../../assets/guide/workspace-settings-search-es.png)

## Enlaces del proyecto

Abre la sección de información en los ajustes. Desde allí puedes visitar el sitio web, consultar el código fuente del cliente, abrir el canal de Telegram o escribir al autor.

Los perfiles sincronizados también muestran el enlace al código fuente de su servidor cuando este lo proporciona.

![Enlaces del proyecto](../../../assets/guide/workspace-about-es.png)
