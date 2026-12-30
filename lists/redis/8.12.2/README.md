# Redis 8.12.2

The cryptography in the source of [Redis](https://github.com/redis/redis) 8.12.2, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[redis.cbom.json](redis.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, benchmarks and the folder `scripts`. The file has these places, too. The scan did not read `TLS.md`.

Make it yourself:

```
git clone --depth 1 --branch 8.12.2 https://github.com/redis/redis
npx qnsqy-cbom scan redis --ignore TLS.md --target-name Redis --target-version 8.12.2 --output redis.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| SHA-1 | [src/debug.c:179](https://github.com/redis/redis/blob/048c952b2e2625af56ed152431a18556804a322d/src/debug.c#L179)<br>[src/debug.c:211](https://github.com/redis/redis/blob/048c952b2e2625af56ed152431a18556804a322d/src/debug.c#L211)<br>[src/debug.c:242](https://github.com/redis/redis/blob/048c952b2e2625af56ed152431a18556804a322d/src/debug.c#L242)<br>and 12 more |
| SHA-256 | [modules/Makefile:78](https://github.com/redis/redis/blob/048c952b2e2625af56ed152431a18556804a322d/modules/Makefile#L78)<br>[src/acl.c:225](https://github.com/redis/redis/blob/048c952b2e2625af56ed152431a18556804a322d/src/acl.c#L225)<br>[src/tls.c:577](https://github.com/redis/redis/blob/048c952b2e2625af56ed152431a18556804a322d/src/tls.c#L577)<br>and 2 more |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | C program | [src/cli_common.c:142](https://github.com/redis/redis/blob/048c952b2e2625af56ed152431a18556804a322d/src/cli_common.c#L142) |
| TLS | C program | [src/cli_common.h:15](https://github.com/redis/redis/blob/048c952b2e2625af56ed152431a18556804a322d/src/cli_common.h#L15) |
| TLS | C program | [src/tls.c:223](https://github.com/redis/redis/blob/048c952b2e2625af56ed152431a18556804a322d/src/tls.c#L223) |
| TLS | C program | [src/tls.c:61](https://github.com/redis/redis/blob/048c952b2e2625af56ed152431a18556804a322d/src/tls.c#L61) |
| TLS 1.2 and 1.3 | C program | [deps/hiredis/ssl.c:275](https://github.com/redis/redis/blob/048c952b2e2625af56ed152431a18556804a322d/deps/hiredis/ssl.c#L275) |

See [about these files](../../../README.md#about-these-files).
