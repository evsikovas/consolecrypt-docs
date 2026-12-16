# 兼容性与同步

通过 /readyz 检查服务是否就绪，在 /v1/meta 确认团队、企业登录和共享备注等功能。在客户端输入不含 /v1 的 HTTPS 地址，登录或注册后在第二台设备上检查同步。

[您自己的服务器 : Kubernetes](../../../guide/zh.md#server-setup) · [您自己的服务器: 特性、 旗帜和限制](../../../guide/zh.md#server-config)

## KDBX 超过WebDAV和同步

在打开数据库之前配置WebDAV 。 ConsoleCrypt加密连接设置,并读取和保存您WebDAV服务器上的KDBX.

1. 除了一个解锁的WebDAV数据库设置按钮外, 先用密码打开数据库 。 WebDAV 设置单独同步;快速解锁密钥留在设备上.

2. 选择连接WebDAV,并输入一个名称,完整HTTPSURL以.kdbx结尾,一个用户名和一个WebDAV密码或app sord. 仅在主机地址或文件夹在网络打开前被拒绝.

3. 在保存连接后,如果需要,请使用其密码和密钥文件解锁数据库. 密码WebDAV和KDBX是不同的秘密. 打开可以取消;网络操作有超时.

4. 已确认的更改自动保存到WebDAV 。 安全写法使用ETag;没有可靠的ETag的服务器必须支持WebDAVLOCK. 外部更改的文件从不默默覆盖 。

5. 保存错误或冲突后,更改会留在开放数据库中。 在解决冲突前保存本地副本 。 重试保存手柄会临时出现网络错误,而不解除覆盖保护功能.

6. 在添加WebDAV连接之前,将每个设备更新. 设置存在于加密金库设置和密码中单独的加密密钥中。 较老的客户端在保存设置时可以放下一个不熟悉的字段.

7. 在电脑上连接 WebDAV 并同步配置。在手机上打开相同的配置，然后选择 WebDAV 数据库。「最近打开的数据库」最多显示此设备上最近打开的五个数据库。

8. 用主密码打开数据库。如果手机提供快速解锁，可为此数据库启用该功能，再使用指纹或系统 PIN 确认。

服务器同步加密的 WebDAV 设置和密码，不传输 KDBX 文件、密钥文件或快速解锁密钥。

![用一个完整HTTPS文件的例子连接设置URL.](../../../assets/guide/passwords-webdav-en.png)

[KDBX 超过WebDAV和同步](../../../guide/zh.md#password-webdav)

## 数据库:SQLite、Cassandra和ScyllaDB

SQLite 使用文件，Cassandra 和 ScyllaDB 使用 CQL。可通过保险库同步 Cassandra、ScyllaDB 及经 SSH 访问的 SQLite 连接。本地 SQLite 文件保留在此电脑上。

1. 对于SQLite,选择“新数据库连接”,选择“SQLite”引擎,并将“文件位置”设置为“此计算机”macOS,Windows,Linux......)。 键入路径或使用“选择文件...”。 只有“ 创建新数据库... ” 才会创建空文件: app从未连接到缺失的文件, 拒绝一个不是 SQLite 数据库( 或加密数据库) 的文件 。

2. 服务器、容器或Pod上的文件通过“SSH主机”、“Docker容器”或“KubernetesPod”打开:sqlite3程序(3.16或较新)运行文件所在的查询,文件本身从未被复制。 一个生产Kubernetes上下文必须允许运行命令. 电话只能提供这些选择。

3. “只读” 默认为:文件只打开只读,没有查询可以更改它 。 没有它,通常的规则适用:修改经过审查,生产需要临时的写窗. ATTACH,VAUUM INTO,加载扩展和改变的纸盘总是被拒绝.

4. 文件的结构:表格、视图、索引、序列(AUTOINCREMENT计数器)、表格触发器和数据类型。 表格中包含显示为“名称(TYPE)、密钥、外国密钥、索引、参考文献(其他表格的外国密钥指向这里)和触发器的列。 DDL,对象细节,EXPLAIN QUERY PLAN树,导出和单元格编辑按主键或划线工作与其他引擎相同.

5. 对于Cassandra和ScyllaDB,选择“Cassandra / ScyllaDB”引擎(端口9042):“Host”是第一个联络点,“Keyspace”是默认的密钥空间。 在“司机设置”下,设置“更多联络点”、“本地数据中心”,读作(默认情况下为LOCAL_ONE)和写作(LOCAL_QUORUM)一致性和“每页倾角”(500)。

6. 直接地,请求分布在第一个联络点数据中心的每一个节点上,当一个节点失败时回答并移动到其他节点;通过SSH,隧道和转发会话通过一个节点工作. 随着ScyllaDB在一条直接路线上,会话打开了每个节点shard(shard-aware port 19042)的连接,当无法到达时会掉回正端口. 通过隧道将节点保留在计算机的局部网络上或使用一个节点. 拥有本地数据中心集,联系点必须在其中.

7. 查询用CQL写成,在发送之前,每个查询都在应用程序中解析:SELECT,DESCRIBE,List and USE read;INSERT,UPDATE,DELETE和BATCH经过更改审查;DROP和TRUNCATE计数为危险;GRAT,REVOKE和角色管理即使在写字窗口中也被拒绝生产. 一个有ALLOWE FILTERING的SELECT,或者没有在哪里和LIMIT, 要求先确认。 下一个结果页只加载到“更多损失”。

8. Cassandra结构:带有复制功能的键盘空间 – 表格、实际视图、用户类型、功能和集合 – 栏标注了Partition 关键字,CLUSTERING ASC/DESC和STATIC. 当结果持有整个主键时可以编辑一个单元格:行用 UPDATE 更新. IF EXISTS,以及一个有条件的BATCH(全部或无)中一个分区的行. 不同的分区不能一起改变——评论对此提出警告.

选择“仅此设备”时，连接和密码以保险库密钥加密，存入本地配置数据库，无法共享，也不包含在保险库备份中。查询历史保留在本地。确认所有设备均支持后，选择“通过保险库同步”。

![SQLite 连接:此计算机上的一个文件, “只读” 和 “只读此设备 ” 注释 。](../../../assets/guide/db-sqlite-connection-en.png)

[数据库:SQLite、Cassandra和ScyllaDB](../../../guide/zh.md#databases-sqlite-cassandra)
