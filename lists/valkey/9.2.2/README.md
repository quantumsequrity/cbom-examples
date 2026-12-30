# Valkey 9.2.2

The cryptography in the source of [Valkey](https://github.com/valkey-io/valkey) 9.2.2, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[valkey.cbom.json](valkey.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests. The file has these places, too. The scan did not read `tests` and `src/unit`.

Make it yourself:

```
git clone --depth 1 --branch 9.2.2 https://github.com/valkey-io/valkey
npx qnsqy-cbom scan valkey --ignore tests --ignore src/unit --target-name Valkey --target-version 9.2.2 --output valkey.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| SHA-1 | [src/debug.c:108](https://github.com/valkey-io/valkey/blob/c949477343c6fcdd984530d905f8b73f35951da8/src/debug.c#L108)<br>[src/debug.c:139](https://github.com/valkey-io/valkey/blob/c949477343c6fcdd984530d905f8b73f35951da8/src/debug.c#L139)<br>[src/eval.c:133](https://github.com/valkey-io/valkey/blob/c949477343c6fcdd984530d905f8b73f35951da8/src/eval.c#L133)<br>and 12 more |
| SHA-256 | [src/acl.c:253](https://github.com/valkey-io/valkey/blob/c949477343c6fcdd984530d905f8b73f35951da8/src/acl.c#L253)<br>[src/acl.c:1279](https://github.com/valkey-io/valkey/blob/c949477343c6fcdd984530d905f8b73f35951da8/src/acl.c#L1279)<br>[src/tls.c:833](https://github.com/valkey-io/valkey/blob/c949477343c6fcdd984530d905f8b73f35951da8/src/tls.c#L833)<br>and 3 more |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | C program | [src/cli_common.c:71](https://github.com/valkey-io/valkey/blob/c949477343c6fcdd984530d905f8b73f35951da8/src/cli_common.c#L71) |
| TLS | C program | [src/tls.c:521](https://github.com/valkey-io/valkey/blob/c949477343c6fcdd984530d905f8b73f35951da8/src/tls.c#L521) |
| TLS | C program | [src/tls.h:17](https://github.com/valkey-io/valkey/blob/c949477343c6fcdd984530d905f8b73f35951da8/src/tls.h#L17) |
| TLS 1.2 and 1.3 | C program | [deps/libvalkey/src/tls.c:274](https://github.com/valkey-io/valkey/blob/c949477343c6fcdd984530d905f8b73f35951da8/deps/libvalkey/src/tls.c#L274) |

See [about these files](../../../README.md#about-these-files).
