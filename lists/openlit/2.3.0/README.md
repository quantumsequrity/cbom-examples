# OpenLIT 2.3.0

The cryptography in the container image of [OpenLIT](https://github.com/openlit/openlit) 2.3.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026. It is the one for Linux on x86-64 with this digest:

| Image | Made on | Digest | CycloneDX file |
|---|---|---|---|
| `ghcr.io/openlit/openlit:2.3.0` | 24 December 2026 | `sha256:b7543738fceba39eb3361dba63a53caafd9245eb19f6720926bb5873c4a1959c` | [openlit.cbom.json](openlit.cbom.json) |

The tables below have one row for each file with cryptography. The number says how many algorithms a file holds, each size and mode counted, and not how many of them OpenLIT uses. Where no library is named, the tool found algorithms in the file but not whose they are: it is a settings file, source code, or a program that does not say which library it holds or calls. A file that a later layer of the image replaces stands only in the CycloneDX file. So do `Unknown (chosen at run time)`, `Unknown (CTR, block cipher not known)`, `Unknown (HMAC-Streebog-256)`, `Unknown (HMAC-Streebog-512)`, `Unknown (Salsa20/12)`, `Unknown (Streebog-256)`, `Unknown (Streebog-512)` and `Unknown (XSalsa20-Poly1305)`, which the number leaves out.

Make it yourself:

```
docker pull ghcr.io/openlit/openlit@sha256:b7543738fceba39eb3361dba63a53caafd9245eb19f6720926bb5873c4a1959c
docker save ghcr.io/openlit/openlit@sha256:b7543738fceba39eb3361dba63a53caafd9245eb19f6720926bb5873c4a1959c -o openlit.tar
npx qnsqy-cbom scan openlit.tar --target-name OpenLIT --target-version 2.3.0 --output openlit.cbom.json
```

## Libraries and programs

| File | Library | Version | Algorithms |
|---|---|---|---|
| `usr/local/bin/node` | OpenSSL | 3.0.19 | 194 |
| `usr/lib/x86_64-linux-gnu/libcrypto.so.3` | OpenSSL | 3.0.22 | 189 |
| `usr/lib/x86_64-linux-gnu/libnettle.so.8.6` | nettle |  | 97 |
| `usr/lib/x86_64-linux-gnu/libgnutls.so.30.34.3` | GnuTLS | 3.7.9 | 66 |
| `app/engine/openlit-engine` | Go standard library<br>golang.org/x/crypto | 1.26.11<br>v0.59.0 | 35 |
| `app/otlp-receiver/otlp-receiver` | Go standard library<br>golang.org/x/crypto | 1.26.11<br>v0.55.0 | 35 |
| `usr/lib/x86_64-linux-gnu/libhogweed.so.6.6` | nettle |  | 25 |
| `usr/lib/x86_64-linux-gnu/libgcrypt.so.20.4.1` | Libgcrypt | 1.10.1 | 13 |
| `usr/lib/x86_64-linux-gnu/libmd.so.0.0.5` | libmd |  | 8 |
| `usr/lib/x86_64-linux-gnu/libssl.so.3` | OpenSSL | 3 | 8 |
| `usr/lib/x86_64-linux-gnu/libcrypt.so.1.1.0` | crypt, for passwords |  | 3 |
| `var/lib/dpkg/status` | GnuPG (dpkg package gnupg2)<br>GnuTLS (dpkg package gnutls28)<br>Libgcrypt (dpkg package libgcrypt20)<br>OpenSSL (dpkg package)<br>libmd (dpkg package)<br>libxcrypt (dpkg package)<br>nettle (dpkg package)<br>p11-kit (dpkg package) | 2.2.40-1.1+deb12u2<br>3.7.9-2+deb12u6<br>1.10.1-3<br>3.0.22-1&#126;deb12u2<br>1.0.4-2<br>1:4.4.33-2<br>3.8.1-2<br>0.24.1-2 |  |
| `usr/lib/x86_64-linux-gnu/ossl-modules/legacy.so` | linked with OpenSSL |  | 28 |
| `usr/bin/openssl` | linked with OpenSSL |  | 12 |
| `app/client/node_modules/next/` |  |  | 11 |
| `opt/yarn-v1.22.22/lib/cli.js` |  |  | 11 |
| `app/client/.next/server/chunks/3371.js` |  |  | 7 |
| `app/client/.next/server/chunks/5477.js` |  |  | 7 |
| `app/client/.next/server/src/middleware.js` |  |  | 5 |
| `etc/ssl/openssl.cnf` |  |  | 5 |
| `app/client/node_modules/prisma/` |  |  | 4 |
| `app/client/.next/server/chunks/3110.js` |  |  | 3 |
| `app/client/node_modules/@prisma/` | linked with OpenSSL |  | 3 |
| `usr/local/lib/node_modules/npm/node_modules/@npmcli/` |  |  | 3 |
| `usr/local/lib/node_modules/npm/node_modules/node-gyp/` |  |  | 3 |
| `app/client/.next/server/chunks/84.js` |  |  | 2 |
| `app/client/.next/server/chunks/8923.js` |  |  | 2 |
| `usr/local/lib/node_modules/corepack/` |  |  | 2 |
| `usr/local/lib/node_modules/npm/node_modules/@sigstore/` |  |  | 2 |
| `app/client/.next/server/app/api/connectors/route.js` |  |  | 1 |
| `app/client/.next/server/app/api/controller/poll/route.js` |  |  | 1 |
| `app/client/.next/server/app/api/evaluation/config/route.js` |  |  | 1 |
| `app/client/.next/server/app/api/internal/realtime/findings/route.js` |  |  | 1 |
| `app/client/.next/server/app/api/internal/realtime/rules/route.js` |  |  | 1 |
| `app/client/.next/server/chunks/1509.js` |  |  | 1 |
| `app/client/.next/server/chunks/1881.js` |  |  | 1 |
| `app/client/.next/server/chunks/1918.js` |  |  | 1 |

And 49 more files with one algorithm each.

Not in this list yet: a module of a Go program that has no release of its own (its version is v0.0.0 with a date), and a second main version of a module, such as v4 beside v5.

## Certificates and public keys

| File | Certificates | Other public keys |
|---|---|---|
| `etc/ssl/certs/ca-certificates.crt` | 148 |  |
| `usr/share/ca-certificates/mozilla/` (148 files) | 148 |  |
| `usr/share/keyrings/` (11 files) |  | 44 |
| `etc/apt/trusted.gpg.d/` (9 files) |  | 15 |
| `usr/local/lib/node_modules/npm/node_modules/@sigstore/tuf/seeds.json!/embedded-pem-1` |  | 7 |
| `usr/local/lib/node_modules/corepack/dist/lib/corepack.cjs!/embedded-der-1` |  | 1 |
| `usr/local/lib/node_modules/corepack/dist/lib/corepack.cjs!/embedded-der-2` |  | 1 |

See [about these files](../../../README.md#about-these-files).
