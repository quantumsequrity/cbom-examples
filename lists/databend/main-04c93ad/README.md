# Databend

The cryptography in the source of [Databend](https://github.com/databendlabs/databend) (`main`, 29 December 2026), listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[databend.cbom.json](databend.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests.

Make it yourself:

```
git clone --depth 1 https://github.com/databendlabs/databend
npx qnsqy-cbom scan databend --target-name Databend --target-version main-04c93ad --output databend.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| BLAKE3 | [src/query/functions/src/scalars/hash.rs:182](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/query/functions/src/scalars/hash.rs#L182) |
| EC-P-256 | [src/query/ee/license/src/license_mgr.rs:40](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/query/ee/license/src/license_mgr.rs#L40) |
| ECDHE-P-256 | [src/common/base/src/tls.rs:152](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/common/base/src/tls.rs#L152) |
| ECDSA-P-256-SHA-256 | [src/query/ee/license/src/license_mgr.rs:121](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/query/ee/license/src/license_mgr.rs#L121)<br>[src/query/users/src/jwt/jwk.rs:104](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/query/users/src/jwt/jwk.rs#L104)<br>[src/query/users/src/jwt/key_pair.rs:54](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/query/users/src/jwt/key_pair.rs#L54) |
| ECDSA-P-384-SHA-384 | [src/query/users/src/jwt/key_pair.rs:57](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/query/users/src/jwt/key_pair.rs#L57) |
| Ed25519 | [src/query/users/src/jwt/key_pair.rs:60](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/query/users/src/jwt/key_pair.rs#L60) |
| HMAC-SHA-256 | [src/common/storage/src/azblob_presign.rs:605](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/common/storage/src/azblob_presign.rs#L605)<br>[src/query/service/src/servers/http/v1/query/credential_binding.rs:70](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/query/service/src/servers/http/v1/query/credential_binding.rs#L70) |
| MD5 | [benchmark/disk_cache_merge_into/control_insert_only.sql:8](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/benchmark/disk_cache_merge_into/control_insert_only.sql#L8)<br>[benchmark/disk_cache_merge_into/create.sql:40](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/benchmark/disk_cache_merge_into/create.sql#L40)<br>[benchmark/disk_cache_merge_into/create.sql:41](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/benchmark/disk_cache_merge_into/create.sql#L41)<br>and 8 more |
| ML-KEM-1024 | [src/common/base/src/tls.rs:154](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/common/base/src/tls.rs#L154) |
| ML-KEM-768 | [src/common/base/src/tls.rs:153](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/common/base/src/tls.rs#L153) |
| RSA-PKCS1-1.5-SHA-256 | [src/query/users/src/jwt/jwk.rs:93](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/query/users/src/jwt/jwk.rs#L93)<br>[src/query/users/src/jwt/key_pair.rs:44](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/query/users/src/jwt/key_pair.rs#L44)<br>[src/query/users/src/jwt/key_pair.rs:93](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/query/users/src/jwt/key_pair.rs#L93) |
| RSA-PKCS1-1.5-SHA-384 | [src/query/users/src/jwt/key_pair.rs:98](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/query/users/src/jwt/key_pair.rs#L98) |
| RSA-PKCS1-1.5-SHA-512 | [src/query/users/src/jwt/key_pair.rs:103](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/query/users/src/jwt/key_pair.rs#L103) |
| SecP256r1MLKEM768 | [src/common/base/src/tls.rs:152](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/common/base/src/tls.rs#L152) |
| SHA-1 | [docker/bootstrap.sh:69](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/docker/bootstrap.sh#L69)<br>[src/meta/app/src/principal/user_auth.rs:188](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/meta/app/src/principal/user_auth.rs#L188)<br>[src/meta/app/src/principal/user_auth.rs:349](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/meta/app/src/principal/user_auth.rs#L349)<br>and 1 more |
| SHA-224 | [src/query/functions/src/scalars/hash.rs:198](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/query/functions/src/scalars/hash.rs#L198) |
| SHA-256 | [docker/meta-chaos/chaos-daemon.Dockerfile:9](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/docker/meta-chaos/chaos-daemon.Dockerfile#L9)<br>[src/common/frozen_api/src/lib.rs:124](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/common/frozen_api/src/lib.rs#L124)<br>[src/meta/app/src/principal/user_auth.rs:93](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/meta/app/src/principal/user_auth.rs#L93)<br>and 15 more |
| SHA-384 | [src/query/functions/src/scalars/hash.rs:208](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/query/functions/src/scalars/hash.rs#L208) |
| SHA-512 | [src/query/functions/src/scalars/hash.rs:213](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/query/functions/src/scalars/hash.rs#L213) |
| x25519 | [src/common/base/src/tls.rs:151](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/common/base/src/tls.rs#L151) |
| X25519MLKEM768 | [src/common/base/src/tls.rs:151](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/common/base/src/tls.rs#L151) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | code | [src/common/http/src/tls.rs:81](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/common/http/src/tls.rs#L81)<br>[src/query/service/src/servers/mysql/tls.rs:63](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/src/query/service/src/servers/mysql/tls.rs#L63) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| aes | 0.8.4 | [Cargo.lock:53](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L53) |
| aes | 0.9.4 | [Cargo.lock:64](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L64) |
| aes-gcm | 0.10.3 | [Cargo.lock:75](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L75) |
| aws-lc-rs | 1.19.0 | [Cargo.lock:873](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L873) |
| aws-lc-sys | 0.47.0 | [Cargo.lock:883](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L883) |
| blake2b_simd | 1.0.3 | [Cargo.lock:1464](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L1464) |
| blake3 | 1.8.2 | [Cargo.lock:1475](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L1475) |
| cbc | 0.1.2 | [Cargo.lock:1844](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L1844) |
| chacha20 | 0.10.0 | [Cargo.lock:1917](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L1917)<br>[benchmark/Cargo.lock:362](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/benchmark/Cargo.lock#L362) |
| ctr | 0.9.2 | [Cargo.lock:2684](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L2684) |
| ecdsa | 0.16.9 | [Cargo.lock:6230](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L6230) |
| ed25519-compact | 2.1.1 | [Cargo.lock:6244](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L6244) |
| elliptic-curve | 0.13.8 | [Cargo.lock:6272](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L6272) |
| ghash | 0.5.1 | [Cargo.lock:7184](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L7184) |
| hkdf | 0.12.4 | [Cargo.lock:7565](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L7565) |
| hmac | 0.12.1 | [Cargo.lock:7574](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L7574) |
| hmac | 0.13.0 | [Cargo.lock:7583](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L7583) |
| hmac-sha256 | 1.1.8 | [Cargo.lock:7598](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L7598) |
| hmac-sha512 | 1.1.6 | [Cargo.lock:7607](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L7607) |
| jsonwebtoken | 9.3.1 | [Cargo.lock:8559](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L8559) |
| jwt-simple | 0.12.12 | [Cargo.lock:8574](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L8574) |
| k256 | 0.13.4 | [Cargo.lock:8600](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L8600) |
| md-5 | 0.10.6 | [Cargo.lock:9258](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L9258) |
| md-5 | 0.11.0 | [Cargo.lock:9268](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L9268) |
| md5 | 0.8.1 | [Cargo.lock:9278](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L9278) |
| p256 | 0.13.2 | [Cargo.lock:10253](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L10253) |
| p384 | 0.13.1 | [Cargo.lock:10265](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L10265) |
| pbkdf2 | 0.12.2 | [Cargo.lock:10448](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L10448) |
| pbkdf2 | 0.13.0 | [Cargo.lock:10458](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L10458) |
| pkcs1 | 0.7.5 | [Cargo.lock:10731](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L10731) |
| pkcs5 | 0.7.1 | [Cargo.lock:10742](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L10742) |
| pkcs8 | 0.10.2 | [Cargo.lock:10757](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L10757) |
| polyval | 0.6.2 | [Cargo.lock:10831](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L10831) |
| primeorder | 0.13.6 | [Cargo.lock:10952](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L10952) |
| ring | 0.17.14 | [Cargo.lock:12147](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L12147)<br>[benchmark/Cargo.lock:2103](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/benchmark/Cargo.lock#L2103) |
| rsa | 0.9.8 | [Cargo.lock:12360](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L12360) |
| rustls | 0.23.40 | [benchmark/Cargo.lock:2159](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/benchmark/Cargo.lock#L2159) |
| rustls | 0.23.48 | [Cargo.lock:12561](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L12561) |
| rustls-webpki | 0.103.13 | [benchmark/Cargo.lock:2183](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/benchmark/Cargo.lock#L2183) |
| rustls-webpki | 0.103.15 | [Cargo.lock:12599](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L12599) |
| salsa20 | 0.10.2 | [Cargo.lock:12749](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L12749) |
| schannel | 0.1.27 | [Cargo.lock:12773](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L12773) |
| scrypt | 0.11.0 | [Cargo.lock:12800](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L12800) |
| security-framework | 3.2.0 | [Cargo.lock:12831](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L12831) |
| security-framework-sys | 2.14.0 | [Cargo.lock:12844](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L12844) |
| sha1 | 0.10.6 | [Cargo.lock:13115](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L13115) |
| sha1 | 0.11.0 | [Cargo.lock:13126](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L13126) |
| sha2 | 0.10.9 | [Cargo.lock:13137](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L13137) |
| sha2 | 0.11.1 | [Cargo.lock:13148](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L13148) |
| tiny-keccak | 2.0.2 | [Cargo.lock:14386](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/Cargo.lock#L14386)<br>[benchmark/Cargo.lock:2472](https://github.com/databendlabs/databend/blob/04c93ad8cf9276a5055adf2863c10eb4ce9db466/benchmark/Cargo.lock#L2472) |

See [about these files](../../../README.md#about-these-files).
