# ConsoleCrypt para Linux : instalación y montaje

Referencia traducida · [Original en ruso](../BUILD_LINUX.md)

Elige Linux x64 o Linux ARM64 según la arquitectura del sistema. Linux x64 admite los escritorios gráficos de Ubuntu 22.04, Debian 12 y Fedora 43.

## Linux ARM64 en Raspberry Pi

Para ARM de 64 bits (aarch64), elige Linux ARM64 en Descargas. Instala el DEB en Ubuntu 24.04 o Debian 13, o el RPM en un sistema compatible. Se necesitan glibc 2.39 o posterior, escritorio gráfico y un llavero Secret Service desbloqueado. En Raspberry Pi comprueba la arquitectura con `uname -m` y la versión de glibc con `getconf GNU_LIBC_VERSION`. Actualiza ARM64 con el paquete descargado.

[Linux ARM64 · DEB / RPM](https://consolecrypt.dev/download?lang=es#linux-arm64)

## Cierre de sistema

El cliente necesita el D-Bus de la sesión actual y el proveedor **Servicio Secreto** con el ya creado.
y el teclado principal desbloqueado. GNOME Keyring: Normalmente es el mismo.
Desbloquea la entrada a la sesión gráfica. En otro entorno, configura una compatibilidad
Proveedor Servicio Secreto y desbloquear el teclado por medio del escritorio.
El cliente no crea o desbloquea el teclado y no guarda las teclas en el abierto.
Vi en su ausencia. Comience ConsoleCrypt desde su usuario.
**sin `sudo` y dentro de una sesión de gráficos, en lugar de con una consola separada SSH.

## Selección de carpetas basada en el sistema para RDP

Seleccionar una carpeta local utiliza **XDG Desktop Portal** en D-Bus
tu sesión de gráficos. Los paquetes DEB/RPM requieren servicio `xdg-desktop-portal` .
El diálogo en sí mismo es proporcionado por un proveedor separado **FileChooser**
escritorio: `xdg-desktop-portal-gnome` para GNOME,
`xdg-desktop-portal-kde` for KDE Plasma or `xdg-desktop-portal-gtk` for environments
GTK. El proveedor es generalmente parte del escritorio. Si no lo es,
instalar el paquete apropiado a través de `apt` o `dnf` y volver a introducir los gráficos
sesión. ConsoleCrypt no asigna un proveedor en lugar de configuración de escritorio.

En entornos wlroots, uno `xdg-desktop-portal-wlr` no es suficiente para elegir.
Carpetas: Necesita un proveedor adicional con FileChooser, como GTK.
Este es el requisito de los elegidos [RFD XDG backend](https://docs.rs/rfd/0.15.4/rfd/#xdg-desktop-portal-backend) .
No ejecute una aplicación con `sudo` o un D-Bus separado de otro usuario.

## Instalación `.deb`

Descargar el paquete a [странице загрузки](https://consolecrypt.dev/download?lang=es) .
Abra el terminal en el directorio de descargas y sustituya el nombre exacto del archivo recibido:

```sh
sudo apt install ./ConsoleCrypt-*-linux-x64.deb
consolecrypt
```

`apt` establece dependencias del sistema; también puede abrir el paquete con un gráfico
director del programa. Si no tiene un proveedor del Servicio Secreto,
`gnome-keyring` y volver a entrar en la sesión gráfica.

## Instalación `.rpm`

```sh
sudo dnf install ./ConsoleCrypt-*-linux-x64.rpm
consolecrypt
```

Fedora también necesita un proveedor de servicios secretos, como `gnome-keyring` .
No use `rpm --nodeps` : se deben realizar cheques de biblioteca `dnf` .

## Actualización y eliminación

Guarda una copia cifrada y termina las sesiones SSH importantes. Para DEB y RPM, abre Ajustes → Actualizaciones, elige Descargar e instalar, introduce la contraseña de administrador y reinicia la aplicación. Si falta el botón, descarga el paquete para tu arquitectura e instálalo encima del actual. Conserva la bóveda y el llavero.

```sh
# Debian/Ubuntu
sudo apt remove consolecrypt
# Fedora
sudo dnf remove consolecrypt
```

La instalación y eliminación de un paquete no cambia los perfiles en el directorio o teclado del hogar.
Antes de transferir datos entre ordenadores, guardar una copia de seguridad encriptada
y un kit de recuperación. No retire las teclas en el teclado del sistema manualmente.

## Montaje del material de origen

Cierre todo el repositorio junto con `crates/` . Necesito Flutter **3.47.5**,
Rust of `rust-toolchain.toml` , Python 3.10+, Clang, CMake, Ninja, pkg-config,
GTK 3 headers, C/C++ compilador, Perl and tools `dpkg-deb` / `rpmbuild` .
Para Ubuntu 22.04:

```sh
sudo apt update
sudo apt install clang cmake ninja-build pkg-config libgtk-3-dev libwayland-dev libstdc++-12-dev \
  build-essential perl libssl-dev python3 dpkg-dev rpm
client/scripts/build-linux.sh
```

Script se reserva un nuevo número de construcción, compila un backend real
`CC_MOCK=false` y crea ambos paquetes en `dist/linux/` junto con SHA-256,
La versión exacta y la descripción de los archivos nativos. No ejecute varios al mismo tiempo.
Flutter-assembly en un directorio. Guardar `Cargo.lock` y `pubspec.lock` .

Para un ambiente reproducible, hay
[`client/ci/linux/Dockerfile`](https://github.com/evsikovas/consolecrypt-client/blob/main/client/ci/linux/Dockerfile) : Ubuntu 22.04,
Revisión verificada del Flutter oficial y el Rust fijo. Job `linux`
c [GitHub Actions](GITHUB_ACTIONS.md) usos Docker por separado Linux x64
corredor `cc-linux-k3s` y monturas sólo preparan fuentes públicas;
directorio de inicio, D-Bus, teclados, SSH llaves y Kubernetes configuración
No son transferidos al contenedor.

Imagen también contiene los encabezados de Wayland para la adicción `ashpd` y el servicio
`xdg-desktop-portal` / `xdg-desktop-portal-gtk` por cuenta propia
Una sesión de proyección gráfica. La presencia de estos paquetes en sí mismo no confirma la
Abrir el diálogo: necesita un portal de funcionamiento, proveedor de FileChooser y
comprobación separada de la selección de carpetas. GTK-providente de la imagen de prueba no se asigna
Es un escritorio personalizado.
Antes de empaquetar, el trabajo pasa las pruebas del verdadero puente Rust y el escenario de creación
Almacenamiento, reiniciar y desbloquear a través de la interfaz. Están hechos para ellos.
Xvfb separado, D-Bus y teclado de prueba cifrado que se eliminan después de
cheques. Sólo se incluyen etapas fijas y resultados en la revista.
sin contraseñas o palabras de recuperación.

[Linux instalación: DEB, RPM y llavero](../../../guide/es.md#linux-install) · [Actualizaciones del cliente](../../../guide/es.md#updates)

![Actualizar la comprobación con una preferencia de arranque independiente.](../../../assets/guide/updates-en.png)
