# PostgreSQL 19.0

The cryptography in the source of [PostgreSQL](https://github.com/postgres/postgres) 19.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[postgresql.cbom.json](postgresql.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out the folders `scripts` and `.github`. The file has these places, too. The scan did not read `test`, `sql` and `expected`.

Make it yourself:

```
git clone --depth 1 --branch REL_19_0 https://github.com/postgres/postgres
npx qnsqy-cbom scan postgres --ignore test --ignore sql --ignore expected --target-name PostgreSQL --target-version 19.0 --output postgresql.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| 3DES-CBC | [contrib/pgcrypto/openssl.c:711](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/contrib/pgcrypto/openssl.c#L711) |
| 3DES-ECB | [contrib/pgcrypto/openssl.c:705](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/contrib/pgcrypto/openssl.c#L705) |
| AES-128-CBC | [contrib/pgcrypto/openssl.c:603](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/contrib/pgcrypto/openssl.c#L603) |
| AES-128-CFB | [contrib/pgcrypto/openssl.c:633](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/contrib/pgcrypto/openssl.c#L633) |
| AES-128-ECB | [contrib/pgcrypto/openssl.c:573](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/contrib/pgcrypto/openssl.c#L573) |
| AES-192-CBC | [contrib/pgcrypto/openssl.c:606](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/contrib/pgcrypto/openssl.c#L606) |
| AES-192-CFB | [contrib/pgcrypto/openssl.c:636](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/contrib/pgcrypto/openssl.c#L636) |
| AES-192-ECB | [contrib/pgcrypto/openssl.c:576](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/contrib/pgcrypto/openssl.c#L576) |
| AES-256-CBC | [contrib/pgcrypto/openssl.c:609](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/contrib/pgcrypto/openssl.c#L609) |
| AES-256-CFB | [contrib/pgcrypto/openssl.c:639](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/contrib/pgcrypto/openssl.c#L639) |
| AES-256-ECB | [contrib/pgcrypto/openssl.c:579](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/contrib/pgcrypto/openssl.c#L579) |
| Blowfish-CBC | [contrib/pgcrypto/openssl.c:675](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/contrib/pgcrypto/openssl.c#L675) |
| Blowfish-CFB | [contrib/pgcrypto/openssl.c:687](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/contrib/pgcrypto/openssl.c#L687) |
| Blowfish-ECB | [contrib/pgcrypto/openssl.c:427](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/contrib/pgcrypto/openssl.c#L427)<br>[contrib/pgcrypto/openssl.c:681](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/contrib/pgcrypto/openssl.c#L681) |
| CAST5-CBC | [contrib/pgcrypto/openssl.c:723](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/contrib/pgcrypto/openssl.c#L723) |
| CAST5-ECB | [contrib/pgcrypto/openssl.c:717](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/contrib/pgcrypto/openssl.c#L717) |
| DES-CBC | [contrib/pgcrypto/openssl.c:699](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/contrib/pgcrypto/openssl.c#L699) |
| DES-ECB | [contrib/pgcrypto/openssl.c:693](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/contrib/pgcrypto/openssl.c#L693) |
| FFDH-modp2048 | [src/include/libpq/libpq-be.h:266](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/src/include/libpq/libpq-be.h#L266) |
| HMAC | [src/common/hmac_openssl.c:224](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/src/common/hmac_openssl.c#L224)<br>[src/common/hmac_openssl.c:296](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/src/common/hmac_openssl.c#L296) |
| HMAC-MD5 | [src/common/hmac_openssl.c:181](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/src/common/hmac_openssl.c#L181) |
| HMAC-SHA-1 | [src/common/hmac_openssl.c:184](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/src/common/hmac_openssl.c#L184) |
| HMAC-SHA-224 | [src/common/hmac_openssl.c:187](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/src/common/hmac_openssl.c#L187) |
| HMAC-SHA-256 | [src/common/hmac_openssl.c:190](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/src/common/hmac_openssl.c#L190) |
| HMAC-SHA-384 | [src/common/hmac_openssl.c:193](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/src/common/hmac_openssl.c#L193) |
| HMAC-SHA-512 | [src/common/hmac_openssl.c:196](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/src/common/hmac_openssl.c#L196) |
| MD5 | [src/common/cryptohash_openssl.c:188](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/src/common/cryptohash_openssl.c#L188) |
| SHA-1 | [src/common/cryptohash_openssl.c:191](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/src/common/cryptohash_openssl.c#L191) |
| SHA-224 | [src/common/cryptohash_openssl.c:194](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/src/common/cryptohash_openssl.c#L194) |
| SHA-256 | [src/backend/libpq/be-secure-openssl.c:2368](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/src/backend/libpq/be-secure-openssl.c#L2368)<br>[src/common/cryptohash_openssl.c:197](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/src/common/cryptohash_openssl.c#L197)<br>[src/interfaces/libpq/fe-secure-openssl.c:413](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/src/interfaces/libpq/fe-secure-openssl.c#L413) |
| SHA-384 | [src/common/cryptohash_openssl.c:200](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/src/common/cryptohash_openssl.c#L200) |
| SHA-512 | [src/common/cryptohash_openssl.c:203](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/src/common/cryptohash_openssl.c#L203) |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `EVP_get_digestbyname` | [contrib/pgcrypto/openssl.c:168](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/contrib/pgcrypto/openssl.c#L168) |
| `EVP_get_digestbynid` | [src/backend/libpq/be-secure-openssl.c:2371](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/src/backend/libpq/be-secure-openssl.c#L2371) |
| `EVP_get_digestbynid` | [src/interfaces/libpq/fe-secure-openssl.c:416](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/src/interfaces/libpq/fe-secure-openssl.c#L416) |

## Settings of TLS and other protocols

| Protocol | Set in | Where |
|---|---|---|
| PostgreSQL password hashing | settings file | [src/backend/utils/misc/postgresql.conf.sample:1](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/src/backend/utils/misc/postgresql.conf.sample#L1) |
| TLS | C program | [src/backend/libpq/be-secure-openssl.c:2178](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/src/backend/libpq/be-secure-openssl.c#L2178) |
| TLS | C program | [src/backend/libpq/be-secure-openssl.c:456](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/src/backend/libpq/be-secure-openssl.c#L456) |
| TLS | C program | [src/interfaces/libpq/fe-secure-openssl.c:838](https://github.com/postgres/postgres/blob/5c839a2a08b9b87a349be97371fac6c5a2873b10/src/interfaces/libpq/fe-secure-openssl.c#L838) |

See [about these files](../../../README.md#about-these-files).
