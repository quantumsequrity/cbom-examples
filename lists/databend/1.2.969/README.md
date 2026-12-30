# Databend 1.2.969

The cryptography in the source of [Databend](https://github.com/databendlabs/databend) 1.2.969, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[databend.cbom.json](databend.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests.

Make it yourself:

```
git clone --depth 1 --branch v1.2.969-nightly https://github.com/databendlabs/databend
npx qnsqy-cbom scan databend --target-name Databend --target-version 1.2.969 --output databend.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| BLAKE3 | [src/query/functions/src/scalars/hash.rs:171](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/src/query/functions/src/scalars/hash.rs#L171) |
| EC-P-256 | [src/query/ee/src/license/license_mgr.rs:41](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/src/query/ee/src/license/license_mgr.rs#L41) |
| ECDSA-P-256-SHA-256 | [src/query/ee/src/license/license_mgr.rs:93](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/src/query/ee/src/license/license_mgr.rs#L93)<br>[src/query/users/src/jwt/jwk.rs:104](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/src/query/users/src/jwt/jwk.rs#L104)<br>[src/query/users/src/jwt/key_pair.rs:54](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/src/query/users/src/jwt/key_pair.rs#L54) |
| ECDSA-P-384-SHA-384 | [src/query/users/src/jwt/key_pair.rs:57](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/src/query/users/src/jwt/key_pair.rs#L57) |
| Ed25519 | [src/query/users/src/jwt/key_pair.rs:60](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/src/query/users/src/jwt/key_pair.rs#L60) |
| HMAC-SHA-256 | [src/common/storage/src/azblob_presign.rs:605](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/src/common/storage/src/azblob_presign.rs#L605) |
| MD5 | [benchmark/disk_cache_merge_into/control_insert_only.sql:8](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/benchmark/disk_cache_merge_into/control_insert_only.sql#L8)<br>[benchmark/disk_cache_merge_into/create.sql:40](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/benchmark/disk_cache_merge_into/create.sql#L40)<br>[benchmark/disk_cache_merge_into/create.sql:41](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/benchmark/disk_cache_merge_into/create.sql#L41)<br>and 8 more |
| RSA-PKCS1-1.5-SHA-256 | [src/query/users/src/jwt/jwk.rs:93](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/src/query/users/src/jwt/jwk.rs#L93)<br>[src/query/users/src/jwt/key_pair.rs:44](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/src/query/users/src/jwt/key_pair.rs#L44)<br>[src/query/users/src/jwt/key_pair.rs:93](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/src/query/users/src/jwt/key_pair.rs#L93) |
| RSA-PKCS1-1.5-SHA-384 | [src/query/users/src/jwt/key_pair.rs:98](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/src/query/users/src/jwt/key_pair.rs#L98) |
| RSA-PKCS1-1.5-SHA-512 | [src/query/users/src/jwt/key_pair.rs:103](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/src/query/users/src/jwt/key_pair.rs#L103) |
| SHA-1 | [docker/bootstrap.sh:20](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/docker/bootstrap.sh#L20)<br>[src/meta/app/src/principal/user_auth.rs:188](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/src/meta/app/src/principal/user_auth.rs#L188)<br>[src/meta/app/src/principal/user_auth.rs:349](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/src/meta/app/src/principal/user_auth.rs#L349)<br>and 1 more |
| SHA-224 | [src/query/functions/src/scalars/hash.rs:189](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/src/query/functions/src/scalars/hash.rs#L189) |
| SHA-256 | [docker/meta-chaos/chaos-daemon.Dockerfile:9](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/docker/meta-chaos/chaos-daemon.Dockerfile#L9)<br>[src/common/frozen_api/src/lib.rs:124](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/src/common/frozen_api/src/lib.rs#L124)<br>[src/meta/app/src/principal/user_auth.rs:93](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/src/meta/app/src/principal/user_auth.rs#L93)<br>and 10 more |
| SHA-384 | [src/query/functions/src/scalars/hash.rs:199](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/src/query/functions/src/scalars/hash.rs#L199) |
| SHA-512 | [src/query/functions/src/scalars/hash.rs:204](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/src/query/functions/src/scalars/hash.rs#L204) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | code | [src/common/http/src/tls.rs:82](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/src/common/http/src/tls.rs#L82)<br>[src/query/service/src/servers/mysql/tls.rs:80](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/src/query/service/src/servers/mysql/tls.rs#L80) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| aes | 0.8.4 | [Cargo.lock:53](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L53) |
| aes | 0.9.4 | [Cargo.lock:64](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L64) |
| aes-gcm | 0.10.3 | [Cargo.lock:75](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L75) |
| blake2b_simd | 1.0.3 | [Cargo.lock:1496](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L1496) |
| blake3 | 1.8.2 | [Cargo.lock:1507](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L1507) |
| cbc | 0.1.2 | [Cargo.lock:1930](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L1930) |
| chacha20 | 0.10.0 | [Cargo.lock:2003](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L2003)<br>[benchmark/Cargo.lock:362](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/benchmark/Cargo.lock#L362) |
| ctr | 0.9.2 | [Cargo.lock:2790](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L2790) |
| des | 0.8.1 | [Cargo.lock:6388](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L6388) |
| ecdsa | 0.16.9 | [Cargo.lock:6612](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L6612) |
| ed25519-compact | 2.1.1 | [Cargo.lock:6626](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L6626) |
| elliptic-curve | 0.13.8 | [Cargo.lock:6657](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L6657) |
| ghash | 0.5.1 | [Cargo.lock:7636](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L7636) |
| hkdf | 0.12.4 | [Cargo.lock:8072](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L8072) |
| hmac | 0.12.1 | [Cargo.lock:8081](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L8081) |
| hmac | 0.13.0 | [Cargo.lock:8090](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L8090) |
| hmac-sha256 | 1.1.8 | [Cargo.lock:8105](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L8105) |
| hmac-sha512 | 1.1.6 | [Cargo.lock:8114](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L8114) |
| jsonwebtoken | 9.3.1 | [Cargo.lock:9107](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L9107) |
| jwt-simple | 0.12.12 | [Cargo.lock:9122](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L9122) |
| k256 | 0.13.4 | [Cargo.lock:9148](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L9148) |
| md-5 | 0.10.6 | [Cargo.lock:9816](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L9816) |
| md5 | 0.8.1 | [Cargo.lock:9826](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L9826) |
| p256 | 0.13.2 | [Cargo.lock:10797](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L10797) |
| p384 | 0.13.1 | [Cargo.lock:10809](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L10809) |
| pbkdf2 | 0.12.2 | [Cargo.lock:11026](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L11026) |
| pbkdf2 | 0.13.0 | [Cargo.lock:11036](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L11036) |
| pkcs1 | 0.7.5 | [Cargo.lock:11301](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L11301) |
| pkcs5 | 0.7.1 | [Cargo.lock:11312](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L11312) |
| pkcs8 | 0.10.2 | [Cargo.lock:11327](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L11327) |
| polyval | 0.6.2 | [Cargo.lock:11401](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L11401) |
| primeorder | 0.13.6 | [Cargo.lock:11523](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L11523) |
| ring | 0.17.14 | [Cargo.lock:12796](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L12796)<br>[benchmark/Cargo.lock:2103](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/benchmark/Cargo.lock#L2103) |
| rsa | 0.9.8 | [Cargo.lock:13001](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L13001) |
| rustls | 0.23.40 | [benchmark/Cargo.lock:2159](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/benchmark/Cargo.lock#L2159) |
| rustls | 0.23.45 | [Cargo.lock:13202](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L13202) |
| rustls-webpki | 0.103.13 | [benchmark/Cargo.lock:2183](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/benchmark/Cargo.lock#L2183) |
| rustls-webpki | 0.103.15 | [Cargo.lock:13261](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L13261) |
| salsa20 | 0.10.2 | [Cargo.lock:13293](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L13293) |
| schannel | 0.1.27 | [Cargo.lock:13317](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L13317) |
| scrypt | 0.11.0 | [Cargo.lock:13350](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L13350) |
| security-framework | 2.11.1 | [Cargo.lock:13381](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L13381) |
| security-framework | 3.2.0 | [Cargo.lock:13394](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L13394) |
| security-framework-sys | 2.14.0 | [Cargo.lock:13407](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L13407) |
| sha1 | 0.10.6 | [Cargo.lock:13678](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L13678) |
| sha1 | 0.11.0 | [Cargo.lock:13689](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L13689) |
| sha1_smol | 1.0.1 | [Cargo.lock:13700](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L13700) |
| sha2 | 0.10.9 | [Cargo.lock:13706](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L13706) |
| sha2 | 0.11.1 | [Cargo.lock:13717](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L13717) |
| tiny-keccak | 2.0.2 | [Cargo.lock:15132](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/Cargo.lock#L15132)<br>[benchmark/Cargo.lock:2472](https://github.com/databendlabs/databend/blob/87dd6a265e9f99e85cdc346a4034db6127bd5e1f/benchmark/Cargo.lock#L2472) |

See [about these files](../../../README.md#about-these-files).
