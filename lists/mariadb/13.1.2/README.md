# MariaDB Server 13.1.2

The cryptography in the source of [MariaDB Server](https://github.com/MariaDB/server) 13.1.2, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[mariadb.cbom.json](mariadb.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests. The file has these places too, and also `Unknown ("$ssl_cipher") (the character $ could not be placed))`, `Unknown ($(trim_string (the character $ could not be placed))` and `Unknown (${WSREP_NOTIFY_SSL_CIPHER-} (the character $ could not be placed))`, which the tables do not show. The scan did not read `sql/sql_lex.h` and `client/mysqltest.cc`.

Make it yourself:

```
git clone --depth 1 --branch mariadb-13.1.2 https://github.com/MariaDB/server
npx qnsqy-cbom scan server --ignore sql/sql_lex.h --ignore client/mysqltest.cc --target-name "MariaDB Server" --target-version 13.1.2 --output mariadb.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-256-CBC | [mysys_ssl/my_crypt.cc:416](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/mysys_ssl/my_crypt.cc#L416) |
| Ed25519 | [plugin/auth_ed25519/client_ed25519.c:38](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/plugin/auth_ed25519/client_ed25519.c#L38)<br>[plugin/auth_ed25519/server_ed25519.c:56](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/plugin/auth_ed25519/server_ed25519.c#L56)<br>[plugin/auth_ed25519/server_ed25519.c:70](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/plugin/auth_ed25519/server_ed25519.c#L70)<br>and 3 more |
| HKDF | [sql/item_strfunc.cc:570](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/sql/item_strfunc.cc#L570)<br>[sql/item_strfunc.cc:571](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/sql/item_strfunc.cc#L571)<br>[sql/item_strfunc.cc:572](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/sql/item_strfunc.cc#L572) |
| HKDF-SHA-512 | [sql/item_strfunc.cc:569](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/sql/item_strfunc.cc#L569) |
| MD5 | [extra/mariabackup/xbcloud.cc:1127](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/extra/mariabackup/xbcloud.cc#L1127)<br>[extra/mariabackup/xbcloud.cc:1129](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/extra/mariabackup/xbcloud.cc#L1129)<br>[mysys_ssl/my_md5.cc:44](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/mysys_ssl/my_md5.cc#L44)<br>and 1 more |
| PBKDF2 | [mysys_ssl/my_crypt.cc:421](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/mysys_ssl/my_crypt.cc#L421) |
| PBKDF2-SHA-512 | [plugin/auth_parsec/server_parsec.cc:135](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/plugin/auth_parsec/server_parsec.cc#L135)<br>[sql/item_strfunc.cc:584](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/sql/item_strfunc.cc#L584) |
| RSA | [plugin/auth_mysql_sha2/openssl1-compat.c:25](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/plugin/auth_mysql_sha2/openssl1-compat.c#L25)<br>[plugin/auth_mysql_sha2/openssl1-compat.c:30](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/plugin/auth_mysql_sha2/openssl1-compat.c#L30)<br>[vio/viosslfactories.c:111](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/vio/viosslfactories.c#L111) |
| RSA-2048 | [plugin/auth_mysql_sha2/ssl_stuff.c:62](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/plugin/auth_mysql_sha2/ssl_stuff.c#L62) |
| RSA-4096 | [vio/viosslfactories.c:117](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/vio/viosslfactories.c#L117) |
| RSA-OAEP | [plugin/auth_mysql_sha2/ssl_stuff.c:32](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/plugin/auth_mysql_sha2/ssl_stuff.c#L32) |
| SHA-1 | [mysys_ssl/my_crypt.cc:398](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/mysys_ssl/my_crypt.cc#L398) |
| SHA-224 | [mysys_ssl/my_crypt.cc:399](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/mysys_ssl/my_crypt.cc#L399) |
| SHA-256 | [mysys_ssl/my_crypt.cc:400](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/mysys_ssl/my_crypt.cc#L400)<br>[sql-common/client.c:2649](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/sql-common/client.c#L2649)<br>[sql/mysqld.cc:4843](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/sql/mysqld.cc#L4843)<br>and 1 more |
| SHA-384 | [mysys_ssl/my_crypt.cc:401](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/mysys_ssl/my_crypt.cc#L401) |
| SHA-512 | [mysys_ssl/my_crypt.cc:402](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/mysys_ssl/my_crypt.cc#L402)<br>[plugin/auth_ed25519/ref10/keypair.c:14](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/plugin/auth_ed25519/ref10/keypair.c#L14)<br>[plugin/auth_ed25519/ref10/open.c:26](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/plugin/auth_ed25519/ref10/open.c#L26)<br>and 3 more |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `crypt` | [sql/item_strfunc.cc:2545](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/sql/item_strfunc.cc#L2545) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | C program | [vio/viosslfactories.c:503](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/vio/viosslfactories.c#L503) |
| TLS | code | [support-files/wsrep_notify.sh:26](https://github.com/MariaDB/server/blob/8d58226507635114bf4547ce4e10a61f3e578c00/support-files/wsrep_notify.sh#L26) |

See [about these files](../../../README.md#about-these-files).
