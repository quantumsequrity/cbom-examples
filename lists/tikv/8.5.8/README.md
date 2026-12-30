# TiKV 8.5.8

The cryptography in the source of [TiKV](https://github.com/tikv/tikv) 8.5.8, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[tikv.cbom.json](tikv.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests.

Make it yourself:

```
git clone --depth 1 --branch v8.5.8 https://github.com/tikv/tikv
npx qnsqy-cbom scan tikv --target-name TiKV --target-version 8.5.8 --output tikv.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128-CTR | [components/encryption/src/io.rs:480](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/components/encryption/src/io.rs#L480) |
| AES-192-CTR | [components/encryption/src/io.rs:481](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/components/encryption/src/io.rs#L481) |
| AES-256-CTR | [components/encryption/src/io.rs:482](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/components/encryption/src/io.rs#L482) |
| AES-256-GCM | [components/encryption/src/crypter.rs:163](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/components/encryption/src/crypter.rs#L163)<br>[components/encryption/src/crypter.rs:176](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/components/encryption/src/crypter.rs#L176) |
| MD5 | [components/cloud/aws/src/s3.rs:458](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/components/cloud/aws/src/s3.rs#L458)<br>[components/tidb_query_expr/src/impl_encryption.rs:31](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/components/tidb_query_expr/src/impl_encryption.rs#L31) |
| RSA-PKCS1-1.5-4096 | [SECURITY.md:47](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/SECURITY.md#L47) |
| SHA-1 | [components/cloud/azure/src/token_credentials/certificate_credentials.rs:129](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/components/cloud/azure/src/token_credentials/certificate_credentials.rs#L129)<br>[components/tidb_query_expr/src/impl_encryption.rs:40](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/components/tidb_query_expr/src/impl_encryption.rs#L40)<br>[components/tidb_query_expr/src/impl_encryption.rs:153](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/components/tidb_query_expr/src/impl_encryption.rs#L153)<br>and 1 more |
| SHA-224 | [components/tidb_query_expr/src/impl_encryption.rs:56](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/components/tidb_query_expr/src/impl_encryption.rs#L56) |
| SHA-256 | [components/backup-stream/src/router.rs:1850](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/components/backup-stream/src/router.rs#L1850)<br>[components/cloud/azure/src/token_credentials/certificate_credentials.rs:122](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/components/cloud/azure/src/token_credentials/certificate_credentials.rs#L122)<br>[components/external_storage/src/lib.rs:493](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/components/external_storage/src/lib.rs#L493)<br>and 3 more |
| SHA-384 | [components/tidb_query_expr/src/impl_encryption.rs:57](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/components/tidb_query_expr/src/impl_encryption.rs#L57) |
| SHA-512 | [components/tidb_query_expr/src/impl_encryption.rs:58](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/components/tidb_query_expr/src/impl_encryption.rs#L58) |
| SM4-CTR | [components/encryption/src/io.rs:486](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/components/encryption/src/io.rs#L486) |

## Chosen at run time

The tool cannot tell which algorithm these calls use. Most often it comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `hash::hash` | [components/tidb_query_expr/src/impl_encryption.rs:165](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/components/tidb_query_expr/src/impl_encryption.rs#L165) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | code | [src/server/status_server/mod.rs:1097](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/src/server/status_server/mod.rs#L1097) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| aws-lc-fips-sys | 0.13.13 | [Cargo.lock:390](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/Cargo.lock#L390) |
| aws-lc-rs | 1.16.3 | [Cargo.lock:404](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/Cargo.lock#L404) |
| aws-lc-sys | 0.40.0 | [Cargo.lock:415](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/Cargo.lock#L415) |
| hmac | 0.12.1 | [Cargo.lock:3681](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/Cargo.lock#L3681) |
| md-5 | 0.10.6 | [Cargo.lock:4637](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/Cargo.lock#L4637) |
| md5 | 0.7.0 | [Cargo.lock:4647](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/Cargo.lock#L4647) |
| md5 | 0.8.0 | [Cargo.lock:4653](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/Cargo.lock#L4653) |
| native-tls | 0.2.12 | [Cargo.lock:4871](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/Cargo.lock#L4871) |
| openssl-src | 300.5.2+3.5.2 | [Cargo.lock:5232](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/Cargo.lock#L5232) |
| openssl-sys | 0.9.117 | [Cargo.lock:5241](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/Cargo.lock#L5241) |
| ring | 0.17.14 | [Cargo.lock:6689](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/Cargo.lock#L6689) |
| rust-openssl | 0.10.80 | [Cargo.lock:5195](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/Cargo.lock#L5195) |
| rustls | 0.23.40 | [Cargo.lock:6805](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/Cargo.lock#L6805) |
| rustls-webpki | 0.103.13 | [Cargo.lock:6852](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/Cargo.lock#L6852) |
| schannel | 0.1.28 | [Cargo.lock:6897](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/Cargo.lock#L6897) |
| security-framework | 2.2.0 | [Cargo.lock:6955](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/Cargo.lock#L6955) |
| security-framework | 3.7.0 | [Cargo.lock:6968](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/Cargo.lock#L6968) |
| security-framework-sys | 2.17.0 | [Cargo.lock:6981](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/Cargo.lock#L6981) |
| sha1 | 0.10.6 | [Cargo.lock:7258](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/Cargo.lock#L7258) |
| sha1 | 0.6.1 | [Cargo.lock:7249](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/Cargo.lock#L7249) |
| sha1_smol | 1.0.1 | [Cargo.lock:7269](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/Cargo.lock#L7269) |
| sha2 | 0.10.8 | [Cargo.lock:7275](https://github.com/tikv/tikv/blob/a1fdd6a59bb9c8a282c15677e1894501a52425cf/Cargo.lock#L7275) |

See [about these files](../../../README.md#about-these-files).
