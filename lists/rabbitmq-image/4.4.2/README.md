# RabbitMQ 4.4.2

The cryptography in the official container image of [RabbitMQ](https://github.com/rabbitmq/rabbitmq-server) 4.4.2, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026. It is the one for Linux on x86-64 with this digest:

| Image | Made on | Digest | CycloneDX file |
|---|---|---|---|
| `docker.io/library/rabbitmq:4.4.2` | 28 December 2026 | `sha256:226989c6d516fcaaa67c575bf60e463712ea1d4586515466fc7e39029e419a5a` | [rabbitmq-image.cbom.json](rabbitmq-image.cbom.json) |

The tables below have one row for each file with cryptography. The number says how many algorithms a file holds, each size and mode counted, and not how many of them RabbitMQ uses. Where no library is named, the file is a settings file, source code, or a program that does not say which library it holds or calls. A file that a later layer of the image replaces stands only in the CycloneDX file. So do `Unknown (chosen at run time)` and `Unknown (CTR, block cipher not known)`, which the number leaves out.

Make it yourself:

```
docker pull docker.io/library/rabbitmq@sha256:226989c6d516fcaaa67c575bf60e463712ea1d4586515466fc7e39029e419a5a
docker save docker.io/library/rabbitmq@sha256:226989c6d516fcaaa67c575bf60e463712ea1d4586515466fc7e39029e419a5a -o rabbitmq-image.tar
npx qnsqy-cbom scan rabbitmq-image.tar --target-name RabbitMQ --target-version 4.4.2 --output rabbitmq-image.cbom.json
```

## Libraries and programs

| File | Library | Version | Algorithms |
|---|---|---|---|
| `opt/openssl/lib/libcrypto.a` | OpenSSL | 3.5.10 | 194 |
| `opt/openssl/lib/libcrypto.so.3` | OpenSSL | 3.5.10 | 194 |
| `usr/lib/x86_64-linux-gnu/libcrypto.so.3` | OpenSSL | 3.5.5 | 189 |
| `usr/bin/pebble` | Go standard library | 1.27.3 | 33 |
| `usr/lib/x86_64-linux-gnu/libgcrypt.so.20.7.0` | Libgcrypt | 1.12.0 | 16 |
| `usr/lib/x86_64-linux-gnu/libmd.so.0.1.0` | libmd |  | 10 |
| `opt/openssl/lib/libssl.so.3` | OpenSSL | 3 | 8 |
| `usr/lib/x86_64-linux-gnu/libssl.so.3` | OpenSSL | 3 | 8 |
| `usr/lib/x86_64-linux-gnu/libcrypt.so.1.1.0` | crypt, for passwords |  | 3 |
| `opt/openssl/lib/libssl.a` | OpenSSL |  | 2 |
| `var/lib/dpkg/status` | GnuPG (dpkg package gnupg2)<br>Libgcrypt (dpkg package libgcrypt20)<br>OpenSSL (dpkg package)<br>libmd (dpkg package)<br>libxcrypt (dpkg package) | 2.4.8-4ubuntu3.1<br>1.12.0-2ubuntu1.1<br>3.5.5-1ubuntu3.8<br>1.1.0-2build4<br>1:4.5.1-1 |  |
| `opt/erlang/lib/erlang/lib/crypto-5.11/priv/lib/crypto.so` | linked with OpenSSL |  | 64 |
| `opt/openssl/lib/ossl-modules/legacy.so` | linked with OpenSSL |  | 38 |
| `usr/lib/x86_64-linux-gnu/ossl-modules/legacy.so` | linked with OpenSSL |  | 28 |
| `opt/openssl/lib/ossl-modules/fips.so` |  |  | 23 |
| `opt/openssl/bin/openssl` | linked with OpenSSL |  | 12 |
| `usr/bin/openssl` | linked with OpenSSL |  | 12 |
| `opt/erlang/lib/erlang/lib/crypto-5.11/ebin/crypto_ec_curves.beam` |  |  | 9 |
| `usr/bin/gnucksum` | linked with OpenSSL |  | 6 |
| `etc/ssl/openssl.cnf` |  |  | 5 |
| `opt/openssl/etc/ssl/openssl.cnf` |  |  | 5 |
| `opt/openssl/etc/ssl/openssl.cnf.ORIG` |  |  | 5 |
| `opt/openssl/etc/ssl/openssl.cnf.dist` |  |  | 5 |
| `usr/bin/coreutils` |  |  | 4 |
| `usr/lib/x86_64-linux-gnu/libapt-pkg.so.7.0.0` | linked with OpenSSL |  | 4 |
| `usr/share/apt/default-sequoia.config` |  |  | 4 |
| `opt/erlang/lib/erlang/lib/ssl-11.8.1/ebin/ssl_handshake.beam` |  |  | 3 |
| `usr/bin/gnusha224sum` | linked with OpenSSL |  | 2 |
| `usr/bin/gnusha384sum` | linked with OpenSSL |  | 2 |
| `etc/login.defs` |  |  | 1 |
| `etc/pam.d/common-password` |  |  | 1 |
| `opt/erlang/lib/erlang/lib/ssl-11.8.1/ebin/ssl_dh_groups.beam` |  |  | 1 |
| `opt/erlang/lib/erlang/lib/ssl-11.8.1/ebin/ssl_srp_primes.beam` |  |  | 1 |
| `opt/openssl/lib/engines-3/afalg.so` | linked with OpenSSL |  | 1 |
| `opt/openssl/lib/engines-3/padlock.so` | linked with OpenSSL |  | 1 |
| `opt/rabbitmq/plugins/jose-1.11.13/ebin/jose_jwa_chacha20.beam` |  |  | 1 |

And 34 more files with one algorithm each.

Of a compiled OpenSSL, this list has the version and many of its algorithms. What else that version offers stands in its [release notes](https://github.com/openssl/openssl/blob/master/NEWS.md): X25519, Ed25519 and TLS 1.3, for example, and from 3.5 on also ML-KEM, ML-DSA and SLH-DSA.

Of the modules in a Go program, this list names only libraries of cryptography, with a release of their own and one main version of each. The program itself names all of its modules: `go version -m FILE`.

## Certificates and public keys

| File | Certificates | Other public keys |
|---|---|---|
| `etc/ssl/certs/ca-certificates.crt` | 112 |  |
| `usr/share/ca-certificates/mozilla/` (112 files) | 112 |  |
| `usr/share/keyrings/` (4 files) |  | 8 |
| `etc/apt/trusted.gpg.d/ubuntu-keyring-2012-cdimage.gpg` |  | 1 |
| `etc/apt/trusted.gpg.d/ubuntu-keyring-2018-archive.gpg` |  | 1 |

See [about these files](../../../README.md#about-these-files).
