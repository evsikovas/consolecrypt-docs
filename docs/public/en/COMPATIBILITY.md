# Compatibility and sync

Check /readyz for readiness and /v1/meta for capabilities such as teams, corporate sign-in and shared notes. In the client enter the base HTTPS address without /v1, sign in or register and check sync on a second device.

[Your own server: Kubernetes](../../../guide/en.md#server-setup) · [Your own server: features, flags and limits](../../../guide/en.md#server-config)

## KDBX over WebDAV and sync

Configure WebDAV before opening a database. ConsoleCrypt encrypts connection settings and reads and saves the KDBX on your WebDAV server.

1. The … menu beside an unlocked WebDAV database’s settings button exposes quick unlock through device authentication and a physical key on supported platforms. Open the database with its password first. WebDAV settings sync separately; the quick-unlock key stays on the device.

2. Choose Connect WebDAV and enter a name, the full HTTPS URL ending in .kdbx, a username and a WebDAV password or app token. A host address or folder alone is rejected before the network open.

3. After saving the connection, unlock the database using its password and key file if required. The WebDAV and KDBX passwords are different secrets. Opening can be cancelled; network operations have timeouts.

4. Confirmed changes save automatically to WebDAV. Safe writes use an ETag; a server without a reliable ETag must support WebDAV LOCK. An externally changed file is never silently overwritten.

5. After a save error or conflict, changes stay in the open database. Save a local copy before resolving the conflict. Retry save handles temporary network errors without disabling overwrite protection.

6. Update every device before adding WebDAV connections. Settings live inside encrypted vault settings and the password in a separate encrypted secret. An older client can drop an unfamiliar field when saving settings.

7. Connect WebDAV on your computer and sync your profile. Open the same profile on your phone and choose the WebDAV database. Recent databases gives you quick access to up to five recently opened databases on this device.

8. Open the database with its master password. If your phone offers Quick unlock, enable it for this database and confirm with a fingerprint or system PIN.

The server syncs encrypted WebDAV settings and the password. It does not transfer the KDBX file, key file or quick unlock keys.

![Connection settings with an example of a full HTTPS file URL.](../../../assets/guide/passwords-webdav-en.png)

[KDBX over WebDAV and sync](../../../guide/en.md#password-webdav)

## Databases: SQLite, Cassandra and ScyllaDB

SQLite stores data in a file. Cassandra and ScyllaDB use CQL. You can sync Cassandra, ScyllaDB and remote SQLite connections via the vault. A local SQLite file stays on this computer.

1. For SQLite, choose “New database connection”, pick the “SQLite” engine and set “File location” to “This computer” (macOS, Windows, Linux). Type the path or use “Choose file…”. Only “Create new database…” creates an empty file: the app never connects to a missing file and refuses a file that is not an SQLite database (or an encrypted one).

2. A file on a server, in a container or a Pod opens through “SSH host”, “Docker container” or “Kubernetes Pod”: the sqlite3 program (3.16 or newer) runs the queries where the file is, and the file itself is never copied. A production Kubernetes context must allow running commands. Phones offer only these options.

3. “Read only” is on by default: the file opens read-only and no query can change it. Without it, the usual rules apply: changes are reviewed, and production needs a temporary write window. ATTACH, VACUUM INTO, loading extensions and changing pragmas are always refused.

4. A file’s structure: Tables, Views, Indexes, Sequences (AUTOINCREMENT counters), Table triggers and Data types. A table holds Columns shown as “name (TYPE)”, Keys, Foreign keys, Indexes, References (other tables’ foreign keys pointing here) and Triggers. DDL, object details, the EXPLAIN QUERY PLAN tree, export and cell editing by primary key or rowid work as for the other engines.

5. For Cassandra and ScyllaDB, choose the “Cassandra / ScyllaDB” engine (port 9042): “Host” is the first contact point and “Keyspace” the default keyspace. Under “Driver settings”, set “More contact points”, “Local data center”, the read (LOCAL_ONE by default) and write (LOCAL_QUORUM) consistency and “Rows per page” (500).

6. Directly, requests spread over every node in the data center of the first contact point that answers and move to other nodes when one fails; through SSH, tunnels and forwards the session works through one node. With ScyllaDB on a direct route the session opens a connection per node shard (the shard-aware port 19042) and falls back to the regular port when that is unreachable. Through tunnels keep the nodes on the computer’s local network or use one node. With a local data center set, the contact point must be in it.

7. Queries are written in CQL, and each one is parsed in the app before it is sent: SELECT, DESCRIBE, LIST and USE read; INSERT, UPDATE, DELETE and BATCH go through the change review; DROP and TRUNCATE count as dangerous; GRANT, REVOKE and role management are refused on production even in a write window. A SELECT with ALLOW FILTERING, or without WHERE and LIMIT, asks for confirmation first. The next result page loads only on “Load more”.

8. Cassandra structure: keyspaces with their replication → tables, materialized views, user types, functions and aggregates → columns marked PARTITION KEY, CLUSTERING ASC/DESC and STATIC. A cell can be edited when the result holds the whole primary key: rows are updated with UPDATE … IF EXISTS, and rows of one partition in one conditional BATCH (all or none). Different partitions do not change together — the review warns about it.

With “This device only”, vault keys encrypt the connection and password in the local profile database. Vault backups exclude them and sharing is unavailable. Query history stays local. Check support on all devices before choosing “Sync with the vault”.

![An SQLite connection: a file on this computer, “Read only” on, and the “This device only” note.](../../../assets/guide/db-sqlite-connection-en.png)

[Databases: SQLite, Cassandra and ScyllaDB](../../../guide/en.md#databases-sqlite-cassandra)
