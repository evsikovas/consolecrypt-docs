# Compatibilidad y sincronización

Comprueba /readyz y consulta en /v1/meta las funciones disponibles, como equipos, inicio corporativo y notas compartidas. En el cliente indica la dirección HTTPS sin /v1, inicia sesión o regístrate y comprueba la sincronización en otro dispositivo.

[Su propio servidor: Kubernetes](../../../guide/es.md#server-setup) · [Su propio servidor: características, banderas y límites](../../../guide/es.md#server-config)

## KDBX más WebDAV y sincronización

Configure WebDAV antes de abrir una base de datos. ConsoleCrypt cifra los ajustes de conexión y lee y guarda el KDBX en su servidor WebDAV.

1. El menú ... junto a un botón de configuración de la base de datos desbloqueado WebDAV expone el desbloqueo rápido a través de la autenticación del dispositivo y una clave física en las plataformas soportadas. Abra la base de datos con su contraseña primero. WebDAV configuración sincronizar por separado; la tecla de desbloqueo rápido permanece en el dispositivo.

2. Seleccione Connect WebDAV e introduzca un nombre, el completo HTTPS URL terminando en .kdbx, un nombre de usuario y una contraseña WebDAV o una ficha de aplicación. Una dirección de host o carpeta sola es rechazada antes de que la red abra.

3. Después de guardar la conexión, desbloquee la base de datos utilizando su contraseña y archivo clave si es necesario. Las contraseñas WebDAV y KDBX son secretos diferentes. La apertura puede ser cancelada; las operaciones de red tienen timeouts.

4. Los cambios confirmados guardan automáticamente a WebDAV . Safe escribe utilizar un ETag; un servidor sin un ETag confiable debe soportar WebDAV LOCK. Un archivo cambiado externamente nunca es silenciosamente sobrescrito.

5. Después de un error o conflicto, los cambios permanecen en la base de datos abierta. Guardar una copia local antes de resolver el conflicto. Retry guarda errores de red temporales sin desactivar la protección de sobreescritura.

6. Actualice cada dispositivo antes de añadir WebDAV conexiones. Los ajustes viven dentro de la configuración de la bóveda cifrada y la contraseña en un secreto encriptado separado. Un cliente más viejo puede dejar un campo desconocido al guardar la configuración.

7. Conecta WebDAV en el ordenador y sincroniza tu perfil. Abre el mismo perfil en el teléfono y elige la base de datos WebDAV. En Bases de datos recientes puedes abrir hasta cinco bases recientes de este dispositivo.

8. Abre la base con su contraseña maestra. Si el teléfono ofrece desbloqueo rápido, actívalo para esta base y confirma con la huella o el PIN del sistema.

El servidor sincroniza la configuración cifrada de WebDAV y la contraseña. No transfiere el archivo KDBX, el archivo de clave ni las claves de desbloqueo rápido.

![Ajustes de conexión con un ejemplo de un archivo completo HTTPS URL .](../../../assets/guide/passwords-webdav-en.png)

[KDBX más WebDAV y sincronización](../../../guide/es.md#password-webdav)

## Bases de datos: SQLite, Cassandra y ScyllaDB

SQLite guarda los datos en un archivo. Cassandra y ScyllaDB usan CQL. Puedes sincronizar las conexiones a Cassandra, ScyllaDB y SQLite por SSH con la bóveda. El archivo SQLite local permanece en el equipo.

1. Para SQLite, elija “Nueva conexión de base de datos”, seleccione el motor “SQLite” y establezca “Ubicación de archivo” a “Este ordenador” macOS , Windows , Linux . Escriba la ruta o utilice “Elija el archivo...”. Sólo “Crear nueva base de datos...” crea un archivo vacío: la aplicación nunca se conecta a un archivo perdido y rechaza un archivo que no es una base de datos SQLite (o una cifrada).

2. Un archivo en un servidor, en un contenedor o un Pod abre a través de “ SSH host”, “ Docker contenedor” o “ Kubernetes Pod”: el programa sqlite3 (3.16 o más) ejecuta las consultas donde está el archivo, y el archivo en sí nunca se copia. Un contexto de producción Kubernetes debe permitir el funcionamiento de comandos. Los teléfonos sólo ofrecen estas opciones.

3. “Leer sólo” está por defecto: el archivo abre sólo lectura y ninguna consulta puede cambiarlo. Sin ella, se aplican las reglas habituales: se revisan los cambios y la producción necesita una ventana de escritura temporal. ATTACH, VACUUM INTO, cargar extensiones y cambiar pragmas siempre se rechazan.

4. Estructura de un archivo: Tablas, Vistas, Índices, Secuencias (contadores de AUTOINCREMENT), Activadores de mesa y tipos de datos. Una tabla sostiene Columnas mostradas como “nombre (TYPE)”, Claves, Claves extranjeras, Índices, Referencias (otras tablas’ llaves extranjeras apuntando aquí) y Triggers. DDL, detalles de objetos, el Árbol EXPLAIN QUERY PLAN, exportación y edición de celdas por trabajo primario llave o hilado como para los otros motores.

5. Para Cassandra y ScyllaDB, elija el motor “Cassandra / ScyllaDB” (puerto 9042): “Host” es el primer punto de contacto y “Keyspace” el espacio clave predeterminado. Bajo “Configuración de entrada”, establece “Más puntos de contacto”, “Centro de datos local”, la lectura (LOCAL_ONE por defecto) y escribe (LOCAL_QUORUM) consistencia y “Cambios por página” (500).

6. Directamente, las solicitudes se extienden sobre cada nodo en el centro de datos del primer punto de contacto que responde y se mueven a otros nodos cuando uno falla; a través SSH, túneles y reenvíe la sesión funciona a través de un nodo. Con ScyllaDB en una ruta directa, la sesión abre una conexión por nodo shard (el puerto de shard-aware 19042) y vuelve al puerto regular cuando eso es inalcanzable. A través de los túneles mantienen los nodos en la red local del ordenador o usan un nodo. Con un conjunto de centro de datos local, el punto de contacto debe estar en él.

7. Las consultas están escritas en CQL, y cada una es analizada en la aplicación antes de ser enviada: SELECT, DESCRIBE, LIST y USE leído; INSERT, UPDATE, DELETE y BATCH pasan por la revisión del cambio; DROP y TRUNCATE cuentan como peligrosos; GRANT, REVOKE y la gestión del papel se niegan a la producción incluso en una ventana de escritura. Un SELECT con ALLOW FILTERING, o sin WHERE y LIMIT, pide la confirmación primero. La página siguiente sólo carga en “Cargar más”.

8. Estructura de Cassandra: espacios clave con su replicación → tablas, vistas materializadas, tipos de usuario, funciones y agregados → columnas marcadas PARTITION KEY, CLUSTERING ASC/DESC y STATIC. Una célula se puede editar cuando el resultado contiene toda la clave principal: las filas se actualizan con UPDATE ... IF EXISTS, y filas de una partición en una sola partición condicional BATCH (todo o ninguno). Diferentes particiones no cambian juntas — la revisión advierte al respecto.

Con «Solo en este dispositivo», la conexión y la contraseña se cifran en el perfil local con las claves de la bóveda. No se pueden compartir ni se incluyen en las copias de la bóveda. El historial queda en el equipo. Comprueba la compatibilidad en todos los dispositivos antes de elegir «Sincronizar con la bóveda».

![Una conexión SQLite: un archivo en este ordenador, “sólo” en, y la nota “Este dispositivo solamente”.](../../../assets/guide/db-sqlite-connection-en.png)

[Bases de datos: SQLite, Cassandra y ScyllaDB](../../../guide/es.md#databases-sqlite-cassandra)
