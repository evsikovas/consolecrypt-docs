# Terminales locales de ConsoleCrypt

## Dejar un proceso activo en el servidor

Para una tarea larga en Linux remoto, abre una sesión del agente propio de ConsoleCrypt. Dejar en segundo plano permite volver desde otro equipo. El intérprete local se ejecuta en el dispositivo actual.

[Agente de sesiones SSH propio de ConsoleCrypt](SSH_AGENT.md) · [Cómo retomar una sesión y qué conserva el servidor](../../../guide/es.md#terminal-ssh-resume)

![Puedes volver a abrir Ops. Archive ha terminado y puedes quitarla de la lista.](../../../assets/guide/ssh-agent-es.png)

[Terminal y ajustes en ConsoleCrypt](TERMINAL_WORKSPACE.md)

Referencia traducida · [Original en ruso](../LOCAL_TERMINALS.md)

## Terminales locales: zsh, PowerShell y WSL

En macOS, Windows y Linux puedes abrir una shell local junto a las pestañas SSH. La shell utiliza tu cuenta del sistema.

1. En la paleta Cmd+K / Ctrl+K, seleccione Nuevo terminal local. macOS abre zsh inmediatamente; Windows ofrece distribuciones PowerShell, cmd e individuales WSL.

2. Abrir Terminal y utilizar su botón de nueva pestaña, Cmd+T en macOS o Ctrl+T en Windows . Bajo las cáscaras locales elige zsh Windows PowerShell, Command Prompt o PowerShell instalado 7. El “+” global de la aplicación todavía abre el SSH /RDP host picker.

3. Cada distribución WSL instalada aparece por separado. Elija Ubuntu, Debian u otra distribución disponible; puede abrir varias pestañas para una cáscara. El cliente no instala WSL en sí mismo.

4. Compruebe el nombre de la etiqueta de ordenador y la distribución WSL cuando se cambia entre las pestañas locales y SSH. Los programas de entrada, redimensionamiento, Ctrl+C y interactivos utilizan un PTY/ConPTY real. SFTP es una acción anfitriona SSH y está ausente de la pestaña local.

5. AI recibe el dialecto de cáscara activo y sólo el contexto explícitamente seleccionado. Los comandos y los snippets AI se pueden insertar en una pestaña local sin Enter; la ejecución automática está deshabilitada. Revise el texto y presione Introdúcese si desea ejecutarlo.

6. Cerrar una pestaña termina su proceso. La cáscara de reinicio comienza una nueva sesión. Interruptor de perfil y dejar de cerrar la cáscara y su grupo de proceso de primer plano actual. El bloqueo de la bóveda (también automáticamente) mantiene los terminales abiertos: las pestañas locales y SSH continúan después del desbloqueo. No se buscan procesos desprendidos o subterráneos, como el nohup, y no se detiene toda la distribución WSL.

En Windows, el selector de shells también muestra las distribuciones WSL instaladas.

![Elegir zsh local y SSH hosts: interfaz real con perfiles demo.](../../../assets/guide/terminal-local-picker-en.png)

[Terminales locales: zsh, PowerShell y WSL](../../../guide/es.md#local-terminals)

## Modo Solo terminal

Abre una ventana independiente con una consola local y coloca las pestañas a la izquierda o arriba.

1. En Windows, abre ConsoleCrypt Terminal desde Inicio o ejecuta ConsoleCrypt Terminal.cmd desde el ZIP portátil. En macOS, abre ConsoleCrypt Terminal desde Finder o Spotlight. En Linux, elige ConsoleCrypt Terminal en el menú de aplicaciones o ejecuta consolecrypt --terminal-only.

2. Pulsa + o abre la paleta con Ctrl+K (⌘K en macOS). Elige una consola instalada. Cambia la posición de las pestañas en la barra del terminal.

3. Abrir nueva ventana aparece al final de la lista de shells. La lupa busca en el panel activo.

![Modo mínimo con las pestañas superiores y el botón SFTP a la izquierda.](../../../assets/guide/terminal-minimal-top-en.png)

[Modo Solo terminal](../../../guide/es.md#terminal-only)

[Terminal, pestañas y selección](../../../guide/es.md#terminal) · [ConsoleCrypt Terminal](TERMINAL_WORKSPACE.md)
