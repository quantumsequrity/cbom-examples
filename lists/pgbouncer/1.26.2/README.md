# PgBouncer 1.26.2

The cryptography in the source of [PgBouncer](https://github.com/pgbouncer/pgbouncer) 1.26.2, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[pgbouncer.cbom.json](pgbouncer.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch pgbouncer_1_26_2 https://github.com/pgbouncer/pgbouncer
npx qnsqy-cbom scan pgbouncer --target-name PgBouncer --target-version 1.26.2 --output pgbouncer.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| FFDH-2048 | [lib/usual/tls/tls_compat.c:48](https://github.com/pgbouncer/pgbouncer/blob/b346c7d623d50fd0e681ef4b9fded0da249a2d78/lib/usual/tls/tls_compat.c#L48) |
| FFDH-4096 | [lib/usual/tls/tls_compat.c:58](https://github.com/pgbouncer/pgbouncer/blob/b346c7d623d50fd0e681ef4b9fded0da249a2d78/lib/usual/tls/tls_compat.c#L58) |
| MD5 | [etc/pgbouncer.ini:135](https://github.com/pgbouncer/pgbouncer/blob/b346c7d623d50fd0e681ef4b9fded0da249a2d78/etc/pgbouncer.ini#L135)<br>[src/util.c:123](https://github.com/pgbouncer/pgbouncer/blob/b346c7d623d50fd0e681ef4b9fded0da249a2d78/src/util.c#L123) |
| SHA-1 | [lib/usual/tls/tls_cert.c:517](https://github.com/pgbouncer/pgbouncer/blob/b346c7d623d50fd0e681ef4b9fded0da249a2d78/lib/usual/tls/tls_cert.c#L517) |
| SHA-256 | [lib/usual/tls/tls_cert.c:519](https://github.com/pgbouncer/pgbouncer/blob/b346c7d623d50fd0e681ef4b9fded0da249a2d78/lib/usual/tls/tls_cert.c#L519)<br>[lib/usual/tls/tls_conninfo.c:67](https://github.com/pgbouncer/pgbouncer/blob/b346c7d623d50fd0e681ef4b9fded0da249a2d78/lib/usual/tls/tls_conninfo.c#L67) |

## Settings of TLS and other protocols

| Protocol | Set in | Where |
|---|---|---|
| PgBouncer client authentication | settings file | [etc/pgbouncer.ini:135](https://github.com/pgbouncer/pgbouncer/blob/b346c7d623d50fd0e681ef4b9fded0da249a2d78/etc/pgbouncer.ini#L135) |
| TLS | C program | [lib/usual/tls/tls.c:424](https://github.com/pgbouncer/pgbouncer/blob/b346c7d623d50fd0e681ef4b9fded0da249a2d78/lib/usual/tls/tls.c#L424) |
| TLS | C program | [lib/usual/tls/tls_config.c:296](https://github.com/pgbouncer/pgbouncer/blob/b346c7d623d50fd0e681ef4b9fded0da249a2d78/lib/usual/tls/tls_config.c#L296) |
| TLS | C program | [lib/usual/tls/tls_ocsp.c:749](https://github.com/pgbouncer/pgbouncer/blob/b346c7d623d50fd0e681ef4b9fded0da249a2d78/lib/usual/tls/tls_ocsp.c#L749) |

See [about these files](../../../README.md#about-these-files).
