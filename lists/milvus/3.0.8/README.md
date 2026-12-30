# Milvus 3.0.8

The cryptography in the source of [Milvus](https://github.com/milvus-io/milvus) 3.0.8, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[milvus.cbom.json](milvus.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests and examples. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v3.0.8 https://github.com/milvus-io/milvus
npx qnsqy-cbom scan milvus --target-name Milvus --target-version 3.0.8 --output milvus.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| bcrypt | [pkg/util/crypto/crypto.go:37](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/pkg/util/crypto/crypto.go#L37)<br>[pkg/util/crypto/password.go:51](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/pkg/util/crypto/password.go#L51) |
| MD5 | [internal/core/thirdparty/tantivy/tantivy-binding/src/analyzer/dict/lindera/fetch.rs:168](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/internal/core/thirdparty/tantivy/tantivy-binding/src/analyzer/dict/lindera/fetch.rs#L168)<br>[pkg/util/crypto/crypto.go:65](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/pkg/util/crypto/crypto.go#L65)<br>[pkg/util/crypto/crypto.go:71](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/pkg/util/crypto/crypto.go#L71) |
| PBKDF2-SHA-512 | [pkg/util/crypto/pbkdf2.go:56](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/pkg/util/crypto/pbkdf2.go#L56) |
| SHA-1 | [internal/core/src/minhash/MinHashComputer.cpp:40](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/internal/core/src/minhash/MinHashComputer.cpp#L40) |
| SHA-256 | [client/milvusclient/telemetry.go:1131](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/client/milvusclient/telemetry.go#L1131)<br>[internal/core/milvus_tsan.py:108](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/internal/core/milvus_tsan.py#L108)<br>[internal/core/milvus_tsan.py:117](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/internal/core/milvus_tsan.py#L117)<br>and 10 more |

## Settings of TLS and other protocols

| Protocol | Set in | Where |
|---|---|---|
| OpenSSL settings for every program | settings file | [configs/ssl/openssl-fips.cnf:21](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/configs/ssl/openssl-fips.cnf#L21) |
| TLS | C program | [internal/core/src/storage/minio/MinioChunkManager.h:417](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/internal/core/src/storage/minio/MinioChunkManager.h#L417) |
| TLS 1.0, 1.1, 1.2 and 1.3 | Go program | [pkg/util/etcd/etcd_util.go:320](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/pkg/util/etcd/etcd_util.go#L320) |
| TLS 1.1, 1.2 and 1.3 | Go program | [pkg/util/etcd/etcd_util.go:322](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/pkg/util/etcd/etcd_util.go#L322) |
| TLS 1.2 and 1.3 | Go program | [pkg/util/etcd/etcd_util.go:324](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/pkg/util/etcd/etcd_util.go#L324) |
| TLS 1.3 | Go program | [client/milvusclient/tls.go:42](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/client/milvusclient/tls.go#L42) |
| TLS 1.3 | Go program | [internal/distributed/proxy/listener_manager.go:145](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/internal/distributed/proxy/listener_manager.go#L145) |
| TLS 1.3 | Go program | [internal/distributed/proxy/service.go:423](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/internal/distributed/proxy/service.go#L423) |
| TLS 1.3 | Go program | [pkg/util/etcd/etcd_util.go:312](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/pkg/util/etcd/etcd_util.go#L312) |
| TLS 1.3 | Go program | [pkg/util/etcd/etcd_util.go:326](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/pkg/util/etcd/etcd_util.go#L326) |
| TLS 1.3 | Go server | [configs/milvus.yaml:54](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/configs/milvus.yaml#L54) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| github.com/go-jose/go-jose | v4.1.4 | [go.mod:167](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/go.mod#L167)<br>[pkg/go.mod:127](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/pkg/go.mod#L127) |
| github.com/golang-jwt/jwt | v4.5.2 | [go.mod:178](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/go.mod#L178)<br>[pkg/go.mod:137](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/pkg/go.mod#L137) |
| github.com/golang-jwt/jwt | v5.3.0 | [go.mod:179](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/go.mod#L179)<br>[pkg/go.mod:138](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/pkg/go.mod#L138) |
| github.com/quic-go/quic-go | v0.59.1 | [go.mod:237](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/go.mod#L237) |
| github.com/tjfoc/gmsm | v1.4.1 | [go.mod:252](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/go.mod#L252)<br>[pkg/go.mod:209](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/pkg/go.mod#L209) |
| golang.org/x/crypto | v0.57.0 | [go.mod:45](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/go.mod#L45)<br>[pkg/go.mod:56](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/pkg/go.mod#L56) |
| md5 | 0.7.0 | [internal/core/thirdparty/tantivy/tantivy-binding/Cargo.lock:2760](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/internal/core/thirdparty/tantivy/tantivy-binding/Cargo.lock#L2760) |
| ring | 0.17.14 | [internal/core/thirdparty/tantivy/tantivy-binding/Cargo.lock:3499](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/internal/core/thirdparty/tantivy/tantivy-binding/Cargo.lock#L3499) |
| rustls | 0.23.32 | [internal/core/thirdparty/tantivy/tantivy-binding/Cargo.lock:3584](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/internal/core/thirdparty/tantivy/tantivy-binding/Cargo.lock#L3584) |
| rustls-webpki | 0.103.6 | [internal/core/thirdparty/tantivy/tantivy-binding/Cargo.lock:3609](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/internal/core/thirdparty/tantivy/tantivy-binding/Cargo.lock#L3609) |
| tiny-keccak | 2.0.2 | [internal/core/thirdparty/tantivy/tantivy-binding/Cargo.lock:4292](https://github.com/milvus-io/milvus/blob/5cb562accd9a7228bda1a4310f00171f3aee2547/internal/core/thirdparty/tantivy/tantivy-binding/Cargo.lock#L4292) |

See [about these files](../../../README.md#about-these-files).
