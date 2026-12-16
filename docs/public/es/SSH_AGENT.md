# Agente de sesiones SSH propio de ConsoleCrypt

> 1.5.6. Las capturas muestran la interfaz con datos de demostración. Los números de compilación pueden variar.

Inicia una tarea larga en una sesión con nombre en el servidor. El servicio de usuario mantiene la terminal activa aunque cierres el portátil, cambies de red o reinicies ConsoleCrypt. En otro dispositivo abre la misma sesión con la misma cuenta de Linux. Las cuentas distintas mantienen sesiones independientes.

[Agente de sesiones SSH propio de ConsoleCrypt · 1.5.6](../../../guide/es.md#terminal-ssh-agent)

## Cómo se transmiten la entrada y la salida

```text
SSH + tmux          SSH → PTY → tmux client → tmux server → PTY → shell  (2 PTY)
SSH + ConsoleCrypt  SSH → Unix socket → ConsoleCrypt agent → PTY → shell  (1 PTY)
```

En una sesión interactiva típica con tmux, SSH asigna un PTY al cliente tmux y el servidor tmux crea otro para el intérprete. ConsoleCrypt abre un canal SSH directo al socket Unix del agente. El agente crea un PTY para el proceso. Así se evitan el PTY intermedio y el cliente tmux, sin abrir otro puerto TCP. El recuento corresponde a una sesión conectada. Una pestaña SSH normal independiente puede tener su propio PTY.

Al conectar, el cliente recibe el estado de la terminal y la salida posterior. Si faltan datos se necesita una nueva instantánea. El cliente y el agente negocian el formato para grandes volúmenes. La reducción del recorrido no garantiza una aceleración fija. Influyen la red, la carga y el volumen de salida.

## Instalación y almacenamiento en Linux

Se necesita el cliente SSH integrado, Linux x86-64 o ARM64, systemd de usuario, systemctl, loginctl y reenvío de sockets Unix por SSH (StreamLocal). Selecciona la pestaña y abre **Agente de ConsoleCrypt**. Comprueba el usuario del panel. Si el servicio está instalado y detenido, pulsa **Iniciar servicio**.

![Comprueba qué cuenta de Linux ejecutará el servicio antes de instalarlo.](../../../assets/guide/ssh-install-es.png)

```text
~/.local/share/consolecrypt/session-agent/
~/.config/systemd/user/consolecrypt-session-agent.service
~/.local/state/consolecrypt/ta/
```

Los programas, el servicio y el estado de las sesiones residen en el directorio personal del usuario del servidor SSH. El archivo terminal.journal registra la salida y los cambios de tamaño de la ventana. Puede contener órdenes, respuestas de servicios y datos sensibles. Tenlo presente al hacer copias o conceder acceso al directorio.

La implementación actual permite hasta 16 conexiones simultáneas a una sesión. El límite por registro es de 256 MiB. Si la siguiente escritura lo supera, el agente detiene la sesión para proteger los datos de recuperación. Para salidas continuas y extensas, usa registros separados con rotación.

## Prueba con dos dispositivos

1. Crea la sesión Ops en el primer dispositivo, ejecuta `echo $$`, anota el PID y deja la sesión en segundo plano.

2. En el segundo dispositivo, conéctate al mismo servidor con la misma cuenta. Abre Ops y comprueba la salida anterior y el PID. Ambos clientes pueden escribir en el mismo intérprete.

3. Desconecta un cliente. El otro seguirá conectado. **Finalizar sesión** detiene el proceso para todos. Finalizar, ocultar la entrada o quitar el agente conserva los registros en el servidor. Tras reiniciar el servidor, ver la salida anterior no significa que el proceso siga activo.

![La pestaña Ops está conectada al proceso remoto. Dejar en segundo plano vuelve a la pestaña SSH normal.](../../../assets/guide/ssh-active-es.png)

## Si falla la reconexión

- Sesión ausente. Comprueba dirección, cuenta y servicio. Actualiza la lista antes de crear otra sesión.

- Servicio activo sin acceso al panel. Consulta con el administrador si se permite StreamLocal. Si falla al salir de SSH, comprueba el gestor de usuario systemd y la política linger.

- Conexión ocupada. Desconecta una pestaña sin uso. Si la versión admite una sola conexión, programa la actualización después de finalizar las sesiones activas.

[Tareas, estado y acceso a la salida](../../../guide/es.md#terminal-ssh-tasks)

## Implementación

- [Canal SSH y negociación de salida](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/rust/app-core/src/session_agent_stream.rs)
- [PTY y restauración de la pantalla](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/session-agent/src/main.rs)
- [Registro de terminal](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/session-agent/src/store.rs)
- [Conexiones simultáneas](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/session-agent/src/control.rs)
- [Instalación del servicio](https://github.com/evsikovas/consolecrypt-client/blob/dc1ac6167da663747fc9ae7388be48db4db03107/client/rust/app-core/src/session_agent_host.py)
