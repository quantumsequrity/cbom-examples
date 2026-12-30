# OpenCost 1.122.0

The cryptography in the three container images of [OpenCost](https://github.com/opencost/opencost) 1.122.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026. Each image is the one for Linux on x86-64 with this digest:

| Image | Made on | Digest | CycloneDX file |
|---|---|---|---|
| `ghcr.io/opencost/opencost:1.122.0` | 17 December 2026 | `sha256:600c706deeee1bc3f6b2c1a8f5ffadf8ad441ce13e53b4851faffac433fc8c76` | [opencost.cbom.json](opencost.cbom.json) |
| `ghcr.io/opencost/opencost-ui:1.122.0` | 17 December 2026 | `sha256:23d062a258be443980b4e8d428c0abce828767d0d8990e1625dbfe97f760d24a` | [opencost-ui.cbom.json](opencost-ui.cbom.json) |
| `ghcr.io/opencost/opencost-parquet-exporter:v0.2.3` | 8 December 2026 | `sha256:f10e6397fd3bb162cff4bde3abe5db71d9596467c435408ef4c3ccf1b008b469` | [opencost-parquet-exporter.cbom.json](opencost-parquet-exporter.cbom.json) |

The tables below have one row for each file with cryptography. The number says how many algorithms a file holds, each size and mode counted, and not how many of them OpenCost uses. Where no library is named, the file is a settings file, source code, or a program that does not say which library it holds or calls. A file that a later layer of the image replaces stands only in the CycloneDX file. So do `Unknown (chosen at run time)`, `Unknown (CTR, block cipher not known)`, `Unknown (HMAC-Streebog-256)`, `Unknown (HMAC-Streebog-512)`, `Unknown (Salsa20/12)`, `Unknown (Streebog-256)` and `Unknown (Streebog-512)`, which the number leaves out.

Make it yourself:

```
docker pull ghcr.io/opencost/opencost@sha256:600c706deeee1bc3f6b2c1a8f5ffadf8ad441ce13e53b4851faffac433fc8c76
docker save ghcr.io/opencost/opencost@sha256:600c706deeee1bc3f6b2c1a8f5ffadf8ad441ce13e53b4851faffac433fc8c76 -o opencost.tar
npx qnsqy-cbom scan opencost.tar --target-name OpenCost --target-version 1.122.0 --output opencost.cbom.json

docker pull ghcr.io/opencost/opencost-ui@sha256:23d062a258be443980b4e8d428c0abce828767d0d8990e1625dbfe97f760d24a
docker save ghcr.io/opencost/opencost-ui@sha256:23d062a258be443980b4e8d428c0abce828767d0d8990e1625dbfe97f760d24a -o opencost-ui.tar
npx qnsqy-cbom scan opencost-ui.tar --target-name "OpenCost UI" --target-version 1.122.0 --output opencost-ui.cbom.json

docker pull ghcr.io/opencost/opencost-parquet-exporter@sha256:f10e6397fd3bb162cff4bde3abe5db71d9596467c435408ef4c3ccf1b008b469
docker save ghcr.io/opencost/opencost-parquet-exporter@sha256:f10e6397fd3bb162cff4bde3abe5db71d9596467c435408ef4c3ccf1b008b469 -o opencost-parquet-exporter.tar
npx qnsqy-cbom scan opencost-parquet-exporter.tar --target-name "OpenCost Parquet Exporter" --target-version 0.2.3 --output opencost-parquet-exporter.cbom.json
```

## opencost

### Libraries and programs

| File | Library | Version | Algorithms |
|---|---|---|---|
| `usr/lib/libcrypto.so.3` | OpenSSL | 3.5.10 | 184 |
| `go/bin/app` | Go standard library<br>github.com/go-jose/go-jose<br>github.com/golang-jwt/jwt | 1.27.5<br>v4.1.6<br>v5.3.1 | 42 |
| `usr/lib/libssl.so.3` | OpenSSL | 3 | 8 |
| `lib/apk/db/installed` | OpenSSL (apk package) | 3.5.10-r0 |  |
| `usr/lib/ossl-modules/legacy.so` | linked with OpenSSL |  | 23 |
| `etc/ssl/openssl.cnf` |  |  | 5 |
| `etc/ssl/openssl.cnf.dist` |  |  | 5 |
| `lib/ld-musl-x86_64.so.1` |  |  | 4 |
| `bin/busybox` |  |  | 2 |
| `usr/bin/c_rehash` | linked with OpenSSL |  | 1 |
| `usr/lib/engines-3/afalg.so` | linked with OpenSSL |  | 1 |
| `usr/lib/engines-3/padlock.so` | linked with OpenSSL |  | 1 |
| `usr/lib/libapk.so.3.0.0` | linked with OpenSSL |  | 1 |

Of a compiled OpenSSL, this list has the version and many of its algorithms. What else that version offers stands in its [release notes](https://github.com/openssl/openssl/blob/master/NEWS.md): X25519, Ed25519 and TLS 1.3, for example, and from 3.5 on also ML-KEM, ML-DSA and SLH-DSA.

Of the modules in a Go program, this list names only libraries of cryptography, with a release of their own and one main version of each. The program itself names all of its modules: `go version -m FILE`.

### Certificates and public keys

| File | Certificates | Other public keys |
|---|---|---|
| `etc/ssl/certs/ca-certificates.crt` | 118 |  |
| `usr/share/ca-certificates/mozilla/` (118 files) | 118 |  |
| `usr/share/apk/keys/` (18 files) |  | 18 |
| `etc/apk/keys/` (3 files) |  | 3 |

## opencost-ui

### Libraries and programs

| File | Library | Version | Algorithms |
|---|---|---|---|
| `usr/lib/libcrypto.so.3` | OpenSSL | 3.5.10 | 184 |
| `usr/lib/libmd.so.0.2.0` | libmd |  | 16 |
| `usr/lib/libssl.so.3` | OpenSSL | 3 | 8 |
| `lib/apk/db/installed` | OpenSSL (apk package) | 3.5.10-r0 |  |
| `usr/lib/nginx/modules/ngx_http_acme_module-debug.so` |  |  | 100 |
| `usr/lib/ossl-modules/legacy.so` | linked with OpenSSL |  | 23 |
| `usr/bin/njs` | linked with OpenSSL |  | 22 |
| `usr/lib/nginx/modules/ngx_http_js_module-debug.so` |  |  | 19 |
| `usr/lib/nginx/modules/ngx_http_js_module.so` |  |  | 19 |
| `usr/lib/nginx/modules/ngx_stream_js_module-debug.so` |  |  | 19 |
| `usr/lib/nginx/modules/ngx_stream_js_module.so` |  |  | 19 |
| `usr/sbin/nginx` | linked with OpenSSL |  | 14 |
| `usr/sbin/nginx-debug` | linked with OpenSSL |  | 14 |
| `usr/lib/nginx/modules/ngx_http_acme_module.so` |  |  | 6 |
| `etc/ssl/openssl.cnf` |  |  | 5 |
| `etc/ssl/openssl.cnf.dist` |  |  | 5 |
| `lib/ld-musl-x86_64.so.1` |  |  | 4 |
| `usr/lib/libcurl.so.4.8.0` | linked with OpenSSL |  | 4 |
| `bin/busybox` |  |  | 2 |
| `docker-entrypoint.d/10-listen-on-ipv6-by-default.sh` |  |  | 2 |
| `usr/bin/c_rehash` | linked with OpenSSL |  | 1 |
| `usr/lib/engines-3/afalg.so` | linked with OpenSSL |  | 1 |
| `usr/lib/engines-3/padlock.so` | linked with OpenSSL |  | 1 |
| `usr/lib/libapk.so.3.0.0` | linked with OpenSSL |  | 1 |
| `usr/lib/libbsd.so.0.12.2` | linked with libmd |  | 1 |
| `usr/lib/liblzma.so.5.8.5` |  |  | 1 |

Of a compiled OpenSSL, this list has the version and many of its algorithms. What else that version offers stands in its [release notes](https://github.com/openssl/openssl/blob/master/NEWS.md): X25519, Ed25519 and TLS 1.3, for example, and from 3.5 on also ML-KEM, ML-DSA and SLH-DSA.

### Certificates and public keys

| File | Certificates | Other public keys |
|---|---|---|
| `etc/ssl/certs/ca-certificates.crt` | 118 |  |
| `usr/share/ca-certificates/mozilla/` (118 files) | 118 |  |
| `usr/share/apk/keys/` (18 files) |  | 18 |
| `etc/apk/keys/` (4 files) |  | 4 |

## opencost-parquet-exporter

### Libraries and programs

| File | Library | Version | Algorithms |
|---|---|---|---|
| `usr/lib/x86_64-linux-gnu/libcrypto.a` | OpenSSL | 3.0.22 | 189 |
| `usr/lib/x86_64-linux-gnu/libcrypto.so.3` | OpenSSL | 3.0.22 | 189 |
| `app/.venv/lib/python3.11/site-packages/cryptography/hazmat/bindings/_rust.abi3.so` | OpenSSL | 4.0.3 | 181 |
| `app/.venv/lib/python3.11/site-packages/pyarrow/libarrow.so.2600` | OpenSSL | 3.6.5 | 181 |
| `app/.venv/lib/python3.11/site-packages/pyarrow/libarrow_flight.so.2600` | OpenSSL | 3.6.5 | 181 |
| `app/.venv/lib/python3.11/site-packages/pyarrow/libarrow_s3.so.2600` | OpenSSL | 3.6.5 | 181 |
| `usr/lib/x86_64-linux-gnu/libnettle.so.8.6` | nettle |  | 97 |
| `usr/lib/x86_64-linux-gnu/libgnutls.so.30.34.3` | GnuTLS | 3.7.9 | 66 |
| `usr/lib/x86_64-linux-gnu/libhogweed.so.6.6` | nettle |  | 25 |
| `usr/lib/x86_64-linux-gnu/libssh2.so.1.0.1` | libssh2 | 1.10.0 | 21 |
| `usr/lib/x86_64-linux-gnu/libgcrypt.so.20.4.1` | Libgcrypt | 1.10.1 | 13 |
| `usr/lib/x86_64-linux-gnu/libmd.so.0.0.5` | libmd |  | 8 |
| `usr/lib/x86_64-linux-gnu/libssl.so.3` | OpenSSL | 3 | 8 |
| `usr/lib/x86_64-linux-gnu/libk5crypto.so.3.1` | MIT Kerberos |  | 4 |
| `usr/lib/x86_64-linux-gnu/libcrypt.a` | crypt, for passwords |  | 3 |
| `usr/lib/x86_64-linux-gnu/libcrypt.so.1.1.0` | crypt, for passwords |  | 3 |
| `usr/lib/x86_64-linux-gnu/libksba.so.8.14.3` | Libksba | 1.6.3 | 3 |
| `usr/lib/x86_64-linux-gnu/libssl.a` | OpenSSL |  | 2 |
| `app/.venv/lib/python3.11/site-packages/pyjwt-2.15.1.dist-info/METADATA` | PyJWT (PyPI) | 2.15.1 | 1 |
| `app/.venv/lib/python3.11/site-packages/cryptography-50.0.2.dist-info/METADATA` | pyca/cryptography (PyPI package cryptography) | 50.0.2 |  |
| `app/.venv/lib/python3.11/site-packages/rsa-4.9.1.dist-info/METADATA` | Python-RSA (PyPI package rsa) | 4.9.1 |  |
| `var/lib/dpkg/status` | GnuPG (dpkg package gnupg2)<br>GnuTLS (dpkg package gnutls28)<br>Libgcrypt (dpkg package libgcrypt20)<br>MIT Kerberos (dpkg package krb5)<br>OpenSSH (dpkg package)<br>OpenSSL (dpkg package)<br>libmd (dpkg package)<br>libssh2 (dpkg package)<br>libxcrypt (dpkg package)<br>nettle (dpkg package)<br>p11-kit (dpkg package) | 2.2.40-1.1+deb12u2<br>3.7.9-2+deb12u7<br>1.10.1-3+deb12u1<br>1.20.1-2+deb12u5<br>1:9.2p1-2+deb12u10<br>3.0.22-1&#126;deb12u2<br>1.0.4-2<br>1.10.0-3+deb12u1<br>1:4.4.33-2<br>3.8.1-2<br>0.24.1-2 |  |
| `app/.venv/lib/python3.11/site-packages/pyarrow/libparquet.so.2600` |  |  | 181 |
| `app/.venv/lib/python3.11/site-packages/cryptography/` |  |  | 33 |
| `usr/lib/x86_64-linux-gnu/ossl-modules/legacy.so` | linked with OpenSSL |  | 28 |
| `usr/bin/sq` | linked with OpenSSL, nettle |  | 25 |
| `usr/bin/ssh` | linked with OpenSSL |  | 23 |
| `usr/bin/ssh-keyscan` | linked with OpenSSL |  | 23 |
| `usr/lib/openssh/ssh-keysign` | linked with OpenSSL |  | 21 |
| `usr/bin/ssh-add` | linked with OpenSSL |  | 20 |
| `usr/bin/ssh-agent` | linked with OpenSSL |  | 20 |
| `usr/bin/ssh-keygen` | linked with OpenSSL |  | 20 |
| `usr/lib/openssh/ssh-pkcs11-helper` | linked with OpenSSL |  | 20 |
| `usr/lib/openssh/ssh-sk-helper` | linked with OpenSSL |  | 20 |
| `app/.venv/lib/python3.11/site-packages/jwt/` |  |  | 15 |
| `usr/bin/openssl` | linked with OpenSSL |  | 12 |
| `app/.venv/lib/python3.11/site-packages/rsa/` |  |  | 11 |
| `usr/lib/x86_64-linux-gnu/apr-util-1/apr_crypto_openssl-1.so` | linked with OpenSSL |  | 9 |
| `app/.venv/lib/python3.11/site-packages/azure/` |  |  | 7 |
| `app/.venv/lib/python3.11/site-packages/google/` |  |  | 7 |
| `usr/lib/x86_64-linux-gnu/libfido2.so.1.12.0` | linked with OpenSSL |  | 7 |
| `usr/lib/x86_64-linux-gnu/libmariadb3/plugin/caching_sha2_password.so` | linked with OpenSSL |  | 7 |
| `usr/lib/x86_64-linux-gnu/libmariadb3/plugin/client_ed25519.so` | linked with OpenSSL |  | 7 |
| `usr/lib/x86_64-linux-gnu/libpq.so.5.15` | linked with OpenSSL |  | 7 |
| `app/.venv/lib/python3.11/site-packages/botocore/` |  |  | 5 |
| `app/.venv/lib/python3.11/site-packages/pip/` |  |  | 5 |
| `etc/ssl/openssl.cnf` |  |  | 5 |

And 107 more files with at most 5 algorithms each.

Of a compiled OpenSSL, this list has the version and many of its algorithms. What else that version offers stands in its [release notes](https://github.com/openssl/openssl/blob/master/NEWS.md): X25519, Ed25519 and TLS 1.3, for example, and from 3.5 on also ML-KEM, ML-DSA and SLH-DSA.

### Certificates and public keys

| File | Certificates | Other public keys |
|---|---|---|
| `etc/ssl/certs/ca-certificates.crt` | 148 |  |
| `usr/share/ca-certificates/mozilla/` (148 files) | 148 |  |
| `app/.venv/lib/python3.11/site-packages/pip/_vendor/certifi/cacert.pem` | 141 |  |
| `usr/local/lib/python3.11/ensurepip/_bundled/pip-24.0-py3-none-any.whl!/pip/_vendor/certifi/cacert.pem` | 141 |  |
| `usr/local/lib/python3.11/site-packages/pip/_vendor/certifi/cacert.pem` | 141 |  |
| `app/.venv/lib/python3.11/site-packages/botocore/cacert.pem` | 130 |  |
| `app/.venv/lib/python3.11/site-packages/certifi/cacert.pem` | 113 |  |
| `app/.venv/lib/python3.11/site-packages/botocore/data/eks/2017-11-01/examples-1.json!/embedded-pem-1` | 1 |  |
| `usr/lib/python3/dist-packages/mercurial/dummycert.pem` | 1 |  |
| `usr/share/gnupg/sks-keyservers.netCA.pem` | 1 |  |
| `usr/share/info/gnupg.info-2.gz!/gnupg.info-2` | 1 |  |
| `usr/share/keyrings/` (11 files) |  | 44 |
| `etc/apt/trusted.gpg.d/` (9 files) |  | 15 |
| `usr/share/gnupg/distsigkey.gpg` |  | 4 |
| `app/.venv/lib/python3.11/site-packages/botocore/data/ec2-instance-connect/2018-04-02/examples-1.json` |  | 1 |
| `app/.venv/lib/python3.11/site-packages/botocore/data/elb/2012-06-01/examples-1.json!/embedded-der-1` |  | 1 |

See [about these files](../../../README.md#about-these-files).
