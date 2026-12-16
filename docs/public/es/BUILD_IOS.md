# Compilar ConsoleCrypt para iOS

El ZIP está destinado al simulador de iOS en Mac. Un iPhone físico requiere una compilación firmada por separado.

## Requisitos

- macOS con una instalación completa de código X seleccionada a través de `xcode-select` y iOS SDK;
- instalado en Xcode Simulator runtime;
- Flutter, CocoaPods, Rust/rustup y Python 3
- herramientas de montaje desde [guía de compilación](BUILDING.md) .

No haga pruebas de Flutter u otra construcción nativa al mismo tiempo en el mismo
checkout. Utilizan archivos generados compartidos. Teclas privadas de firma,
no se añaden a Git perfiles de disposición y ajustes personales de equipo.

## Simulador sin cuenta de Apple

Del repositorio raíz:

```sh
client/scripts/build-ios.sh --simulator
```

El script instala objetivos de Rust para ARM64 e Intel Simulator, reservas
Un nuevo número de compilación compila el núcleo real y comprueba las versiones en `Info.plist` .
Los resultados son en `dist/ios/` : ZIP con `Runner.app` , SHA-256 y versión de archivo.
Un intento fallido también consume el número; no reducir el medidor manualmente.

Ejecute el Simulador deseado en Xcode. Para la aplicación recogida por este script:

```sh
xcrun simctl install booted client/flutter/build/ios/iphonesimulator/Runner.app
xcrun simctl launch booted io.consolecrypt.consolecrypt
```

Para múltiples simuladores, en lugar de `booted` especificar el UDID del dispositivo deseado.
Para ZIP, primer cheque para SHA-256, luego desempaque `Runner.app` e instalar
por su mismo equipo. Este ZIP no es un IPA para instalar en un iPhone.

### [iOS Simulator ZIP](https://consolecrypt.dev/download?lang=es)

Descarga el ZIP, verifica su SHA-256 con la suma en GitHub, descomprímelo e inicia el simulador. Ejecuta los comandos en la carpeta que contiene Runner.app.

~~~sh
xcrun simctl install booted Runner.app
xcrun simctl launch booted io.consolecrypt.consolecrypt
~~~

## GitHub Acciones y iOS Simulador

In workflow `Client tag release` , workflow `ios` comienza después de la comprobación de la fuente
sobre el asignado `cc-macos-arm64` , independientemente del trabajo macOS . Configuración
`MACOS_BUILD_RUNNER` sólo cambia el trabajo macOS . Job iOS lanzamientos
`ci-ios.sh --build-only` , instala y abre la vista previa en un Simulador separado.
Actions artifact contains **complete Simulator ZIP**, its SHA-256 and the version file.
La vida del estante es de 30 días. Después de la validación exitosa de todas las plataformas de trabajo `publish`
Los recibos de la versión se verifican y se publican automáticamente siete paquetes.
Checksums in GitHub Release. Empujar hilos por sí mismos liberación no funciona.
[Ejecutores y números de compilación](GITHUB_ACTIONS.md).

En GitHub Acciones, `Client tag release` corre `ios` después de la puerta de origen anfitriona,
independientemente del trabajo macOS, en el corredor Mac dedicado. Sube.
el Simulador completo ZIP, checksum y la versión de recibo. Después de todo, plataformas
pasar, el editor revisa los recibos y publica la versión automáticamente.
El artefacto y lanzado ZIP son para Simulator, no instalado iPhone IPAs.

## Un iPhone de verdad.

```sh
client/scripts/build-ios.sh --device
```

El resultado es un paquete de desarrollo ARM64 no firmado. Revisa la compilación.
No se instala en el teléfono como una aplicación regular. Para instalación
Abra `client/flutter/ios/Runner.xcworkspace` en Xcode, seleccione su teléfono.
Configurar sesión &quot; Capacidades con tu cuenta de Apple / equipo personal &quot;
Encienda el modo desarrollador en su teléfono y ejecute Runner desde Xcode. Si es necesario,
Elija un identificador de paquete único para su equipo.

Reglas de Disponibilidad de Firma y Distribución están definidas por Apple:
[Configurar iOS en Flutter](https://docs.flutter.dev/platform-integration/ios/setup) ,
[Apple Developer account](https://developer.apple.com/help/account/basics/about-your-developer-account).
TestFlight/App Store requiere un programa de Apple; Simulador
no confirma la disposición a publicar en la tienda.
