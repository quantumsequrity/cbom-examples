# IPFS Cluster 1.1.6

The cryptography in the container image of [IPFS Cluster](https://github.com/ipfs-cluster/ipfs-cluster) 1.1.6, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026. It is the one for Linux on x86-64 with this digest:

| Image | Made on | Digest | CycloneDX file |
|---|---|---|---|
| `docker.io/ipfs/ipfs-cluster:v1.1.6` | 11 May 2026 | `sha256:58ca3196ae77b8ef2e1487ed505598da45a3012688964287a8f5a2e49ce19f10` | [ipfs-cluster.cbom.json](ipfs-cluster.cbom.json) |

The tables below have one row for each file with cryptography. The number says how many algorithms a file holds, each size and mode counted, and not how many of them IPFS Cluster uses. Where no library is named, the tool found algorithms in the file but not whose they are: it is a settings file, source code, or a program that does not say which library it holds or calls. A file that a later layer of the image replaces stands only in the CycloneDX file. So do `Unknown (chosen at run time)`, `Unknown (CTR, block cipher not known)` and `Unknown (HSalsa20)`, which the number leaves out.

Make it yourself:

```
docker pull docker.io/ipfs/ipfs-cluster@sha256:58ca3196ae77b8ef2e1487ed505598da45a3012688964287a8f5a2e49ce19f10
docker save docker.io/ipfs/ipfs-cluster@sha256:58ca3196ae77b8ef2e1487ed505598da45a3012688964287a8f5a2e49ce19f10 -o ipfs-cluster.tar
npx qnsqy-cbom scan ipfs-cluster.tar --target-name "IPFS Cluster" --target-version 1.1.6 --output ipfs-cluster.cbom.json
```

## Libraries and programs

| File | Library | Version | Algorithms |
|---|---|---|---|
| `usr/lib/libcrypto.so.3` | OpenSSL | 3.3.7 | 184 |
| `usr/local/bin/ipfs-cluster-follow` | Go standard library<br>github.com/decred/dcrd/dcrec/secp256k1<br>github.com/golang-jwt/jwt<br>github.com/minio/sha256-simd<br>github.com/pion/dtls<br>github.com/quic-go/quic-go<br>golang.org/x/crypto<br>lukechampine.com/blake3 | 1.26.3<br>v4.4.1<br>v4.5.2<br>v1.0.1<br>v3.1.2<br>v0.59.0<br>v0.51.0<br>v1.4.1 | 40 |
| `usr/local/bin/ipfs-cluster-service` | Go standard library<br>github.com/decred/dcrd/dcrec/secp256k1<br>github.com/golang-jwt/jwt<br>github.com/minio/sha256-simd<br>github.com/pion/dtls<br>github.com/quic-go/quic-go<br>golang.org/x/crypto<br>lukechampine.com/blake3 | 1.26.3<br>v4.4.1<br>v4.5.2<br>v1.0.1<br>v3.1.2<br>v0.59.0<br>v0.51.0<br>v1.4.1 | 40 |
| `usr/local/bin/ipfs-cluster-ctl` | Go standard library<br>github.com/decred/dcrd/dcrec/secp256k1<br>github.com/pion/dtls<br>github.com/quic-go/quic-go<br>golang.org/x/crypto<br>lukechampine.com/blake3 | 1.26.3<br>v4.4.1<br>v3.1.2<br>v0.59.0<br>v0.51.0<br>v1.4.1 | 39 |
| `usr/lib/libssl.so.3` | OpenSSL | 3 | 8 |
| `lib/apk/db/installed` | OpenSSL (apk package) | 3.3.7-r0 |  |
| `usr/lib/ossl-modules/legacy.so` | linked with OpenSSL |  | 23 |
| `etc/ssl/openssl.cnf` |  |  | 5 |
| `etc/ssl/openssl.cnf.dist` |  |  | 5 |
| `lib/ld-musl-x86_64.so.1` |  |  | 4 |
| `usr/lib/libapk.so.2.14.0` | linked with OpenSSL |  | 3 |
| `bin/busybox` |  |  | 2 |
| `sbin/apk` | linked with OpenSSL |  | 1 |
| `usr/bin/c_rehash` | linked with OpenSSL |  | 1 |
| `usr/lib/engines-3/afalg.so` | linked with OpenSSL |  | 1 |
| `usr/lib/engines-3/padlock.so` | linked with OpenSSL |  | 1 |

Not in this list yet: a module of a Go program that has no release of its own (its version is v0.0.0 with a date), and a second main version of a module, such as v4 beside v5.

## Certificates and public keys

| File | Certificates | Other public keys |
|---|---|---|
| `etc/ssl/certs/ca-certificates.crt` | 145 |  |
| `usr/share/ca-certificates/mozilla/` (145 files) | 145 |  |
| `usr/share/apk/keys/` (18 files) |  | 18 |
| `etc/apk/keys/` (5 files) |  | 5 |

See [about these files](../../../README.md#about-these-files).
