# Warpgate 0.32.0

The cryptography in the source of [Warpgate](https://github.com/warp-tech/warpgate) 0.32.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[warpgate.cbom.json](warpgate.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests and the folder `.github`. The file has these places, too. The scan did not read `vendor`.

Make it yourself:

```
git clone --depth 1 --branch v0.32.0 https://github.com/warp-tech/warpgate
npx qnsqy-cbom scan warpgate --ignore 'vendor/**' --target-name Warpgate --target-version 0.32.0 --output warpgate.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128-ECB | [warpgate-protocol-vnc/src/server/rfb.rs:247](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-protocol-vnc/src/server/rfb.rs#L247) |
| AES-256-GCM | [warpgate-tls/src/rustls_helpers.rs:53](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-tls/src/rustls_helpers.rs#L53)<br>[warpgate-common/src/encryption.rs:69](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-common/src/encryption.rs#L69) |
| Argon2id | [warpgate-common/src/helpers/hash.rs:15](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-common/src/helpers/hash.rs#L15)<br>[warpgate-common/src/helpers/hash.rs:18](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-common/src/helpers/hash.rs#L18)<br>[warpgate-common/src/helpers/hash.rs:33](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-common/src/helpers/hash.rs#L33) |
| ChaCha20-Poly1305 | [warpgate-tls/src/rustls_helpers.rs:54](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-tls/src/rustls_helpers.rs#L54) |
| ECDHE-P-256 | [warpgate-tls/src/rustls_helpers.rs:29](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-tls/src/rustls_helpers.rs#L29) |
| ECDSA | [warpgate/src/commands/setup.rs:473](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate/src/commands/setup.rs#L473) |
| ECDSA-P-256-SHA-256 | [warpgate-sso/src/config.rs:255](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-sso/src/config.rs#L255) |
| ECDSA-P-384 | [warpgate-web/src/admin/CertificateCredentialModal.svelte:54](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-web/src/admin/CertificateCredentialModal.svelte#L54) |
| ECDSA-P-384-SHA-384 | [warpgate-ca/src/lib.rs:32](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-ca/src/lib.rs#L32)<br>[warpgate-ca/src/lib.rs:172](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-ca/src/lib.rs#L172) |
| HMAC-SHA-256 | [warpgate-protocol-http/src/api/gitops_webhook.rs:76](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-protocol-http/src/api/gitops_webhook.rs#L76) |
| MD5 | [warpgate-protocol-vnc/src/server/rfb.rs:234](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-protocol-vnc/src/server/rfb.rs#L234) |
| ML-DSA-65 | [warpgate-ca/src/lib.rs:106](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-ca/src/lib.rs#L106) |
| ML-KEM-1024 | [warpgate-tls/src/rustls_helpers.rs:31](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-tls/src/rustls_helpers.rs#L31) |
| ML-KEM-768 | [warpgate-tls/src/rustls_helpers.rs:30](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-tls/src/rustls_helpers.rs#L30) |
| RSA | [warpgate-protocol-mysql/src/client.rs:317](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-protocol-mysql/src/client.rs#L317) |
| RSA-OAEP-SHA-1 | [warpgate-protocol-mysql/src/client.rs:325](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-protocol-mysql/src/client.rs#L325) |
| RSA-PKCS1-1.5-SHA-256 | [warpgate-sso/src/google_groups.rs:136](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-sso/src/google_groups.rs#L136) |
| SecP256r1MLKEM768 | [warpgate-tls/src/rustls_helpers.rs:29](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-tls/src/rustls_helpers.rs#L29) |
| SHA-1 | [warpgate-protocol-mysql/src/common.rs:10](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-protocol-mysql/src/common.rs#L10)<br>[warpgate-protocol-mysql/src/common.rs:11](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-protocol-mysql/src/common.rs#L11)<br>[warpgate-protocol-mysql/src/common.rs:13](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-protocol-mysql/src/common.rs#L13) |
| SHA-256 | [warpgate-ca/src/lib.rs:64](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-ca/src/lib.rs#L64)<br>[warpgate-ca/src/lib.rs:136](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-ca/src/lib.rs#L136)<br>[warpgate-ca/src/lib.rs:142](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-ca/src/lib.rs#L142)<br>and 11 more |
| x25519 | [warpgate-tls/src/rustls_helpers.rs:28](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-tls/src/rustls_helpers.rs#L28) |
| X25519MLKEM768 | [warpgate-tls/src/rustls_helpers.rs:28](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-tls/src/rustls_helpers.rs#L28) |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `Validation.new` | [warpgate-sso/src/logout_token.rs:115](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-sso/src/logout_token.rs#L115) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | Rust program | [warpgate-common-http/src/cluster_tls.rs:90](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-common-http/src/cluster_tls.rs#L90)<br>[warpgate-protocol-kubernetes/src/server/mod.rs:71](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-protocol-kubernetes/src/server/mod.rs#L71)<br>[warpgate-tls/src/rustls_helpers.rs:289](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-tls/src/rustls_helpers.rs#L289)<br>and 3 more |
| TLS 1.0, 1.1, 1.2 and 1.3 | Rust program | [warpgate-protocol-rdp/src/client/tls.rs:220](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-protocol-rdp/src/client/tls.rs#L220) |
| TLS 1.2 | Rust program | [warpgate-protocol-rdp/src/client/tls.rs:194](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-protocol-rdp/src/client/tls.rs#L194) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| @noble/hashes | 2.4.0 | [warpgate-web/package-lock.json:622](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-web/package-lock.json#L622) |
| aes | 0.8.4 | [Cargo.lock:33](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L33) |
| aes | 0.9.4 | [Cargo.lock:44](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L44) |
| aes-gcm | 0.10.3 | [Cargo.lock:56](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L56) |
| aes-gcm | 0.11.1 | [Cargo.lock:70](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L70) |
| aes-kw | 0.3.1 | [Cargo.lock:85](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L85) |
| argon2 | 0.6.0 | [Cargo.lock:178](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L178) |
| aws-lc-rs | 1.19.0 | [Cargo.lock:608](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L608) |
| aws-lc-sys | 0.47.0 | [Cargo.lock:619](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L619) |
| bcrypt-pbkdf | 0.11.0 | [Cargo.lock:1205](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L1205) |
| blake2 | 0.11.0 | [Cargo.lock:1287](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L1287) |
| blowfish | 0.10.0 | [Cargo.lock:1324](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L1324) |
| cbc | 0.2.1 | [Cargo.lock:1436](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L1436) |
| chacha20 | 0.10.2 | [Cargo.lock:1469](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L1469) |
| crypto-js | 3.3.0 | [warpgate-web/package-lock.json:1867](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/warpgate-web/package-lock.json#L1867) |
| cryptoki | 0.12.1 | [Cargo.lock:1941](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L1941) |
| ctr | 0.10.1 | [Cargo.lock:1982](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L1982) |
| ctr | 0.9.2 | [Cargo.lock:1973](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L1973) |
| curve25519-dalek | 5.1.0 | [Cargo.lock:2001](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L2001) |
| des | 0.9.0 | [Cargo.lock:2328](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L2328) |
| dsa | 0.7.0 | [Cargo.lock:2421](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L2421) |
| ecb | 0.2.1 | [Cargo.lock:2461](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L2461) |
| ecdsa | 0.17.0 | [Cargo.lock:2470](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L2470) |
| ed25519 | 3.0.0 | [Cargo.lock:2485](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L2485) |
| ed25519-dalek | 3.0.0 | [Cargo.lock:2495](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L2495) |
| elliptic-curve | 0.14.3 | [Cargo.lock:2520](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L2520) |
| ghash | 0.5.1 | [Cargo.lock:3015](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L3015) |
| ghash | 0.6.0 | [Cargo.lock:3025](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L3025) |
| hkdf | 0.12.4 | [Cargo.lock:4170](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L4170) |
| hkdf | 0.13.0 | [Cargo.lock:4179](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L4179) |
| hmac | 0.12.1 | [Cargo.lock:4188](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L4188) |
| hmac | 0.13.0 | [Cargo.lock:4197](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L4197) |
| jsonwebtoken | 10.4.0 | [Cargo.lock:5198](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L5198) |
| keccak | 0.2.2 | [Cargo.lock:5227](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L5227) |
| md-5 | 0.10.6 | [Cargo.lock:5546](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L5546) |
| md-5 | 0.11.0 | [Cargo.lock:5556](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L5556) |
| md4 | 0.11.0 | [Cargo.lock:5566](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L5566) |
| md5 | 0.8.1 | [Cargo.lock:5575](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L5575) |
| ml-dsa | 0.1.2 | [Cargo.lock:5709](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L5709) |
| ml-kem | 0.3.4 | [Cargo.lock:5725](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L5725) |
| openssl-src | 300.6.1+3.6.3 | [Cargo.lock:6208](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L6208) |
| openssl-sys | 0.9.118 | [Cargo.lock:6217](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L6217) |
| p256 | 0.14.0 | [Cargo.lock:6298](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L6298) |
| p384 | 0.14.0 | [Cargo.lock:6311](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L6311) |
| p521 | 0.14.0 | [Cargo.lock:6325](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L6325) |
| password-hash | 0.6.1 | [Cargo.lock:6455](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L6455) |
| pbkdf2 | 0.12.2 | [Cargo.lock:6465](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L6465) |
| pbkdf2 | 0.13.0 | [Cargo.lock:6474](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L6474) |
| pkcs1 | 0.7.5 | [Cargo.lock:6854](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L6854) |
| pkcs1 | 0.8.0 | [Cargo.lock:6865](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L6865) |
| pkcs5 | 0.8.1 | [Cargo.lock:6875](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L6875) |
| pkcs8 | 0.10.2 | [Cargo.lock:6892](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L6892) |
| pkcs8 | 0.11.0 | [Cargo.lock:6902](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L6902) |
| poly1305 | 0.9.1 | [Cargo.lock:7060](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L7060) |
| polyval | 0.6.2 | [Cargo.lock:7071](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L7071) |
| polyval | 0.7.3 | [Cargo.lock:7083](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L7083) |
| primeorder | 0.14.0 | [Cargo.lock:7187](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L7187) |
| rc2 | 0.9.0 | [Cargo.lock:7644](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L7644) |
| rcgen | 0.14.12 | [Cargo.lock:7653](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L7653) |
| ring | 0.17.14 | [Cargo.lock:7823](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L7823) |
| rsa | 0.10.0 | [Cargo.lock:7857](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L7857) |
| rsa | 0.9.10 | [Cargo.lock:7837](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L7837) |
| russh | 0.66.1 | [Cargo.lock:7895](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L7895) |
| rust-openssl | 0.10.82 | [Cargo.lock:6177](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L6177) |
| rustls | 0.23.48 | [Cargo.lock:8113](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L8113) |
| rustls-webpki | 0.103.17 | [Cargo.lock:8187](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L8187) |
| salsa20 | 0.11.0 | [Cargo.lock:8220](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L8220) |
| schannel | 0.1.30 | [Cargo.lock:8267](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L8267) |
| scrypt | 0.12.0 | [Cargo.lock:8325](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L8325) |
| security-framework | 3.7.0 | [Cargo.lock:8545](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L8545) |
| security-framework-sys | 2.17.0 | [Cargo.lock:8558](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L8558) |
| sha1 | 0.10.7 | [Cargo.lock:8747](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L8747) |
| sha1 | 0.11.0 | [Cargo.lock:8758](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L8758) |
| sha2 | 0.10.9 | [Cargo.lock:8775](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L8775) |
| sha2 | 0.11.3 | [Cargo.lock:8786](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L8786) |
| sha3 | 0.12.0 | [Cargo.lock:8797](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L8797) |
| ssh-key | 0.7.0-rc.13 | [Cargo.lock:9270](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L9270) |
| tiny-keccak | 2.0.2 | [Cargo.lock:9685](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L9685) |
| webpki | 0.22.4 | [Cargo.lock:11449](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L11449) |
| x25519-dalek | 3.0.0 | [Cargo.lock:11907](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L11907) |
| x509-cert | 0.2.5 | [Cargo.lock:11918](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L11918) |
| x509-cert | 0.3.1 | [Cargo.lock:11932](https://github.com/warp-tech/warpgate/blob/6e9188430b8f71f48b7e0d5183a8c7f594236a91/Cargo.lock#L11932) |

See [about these files](../../../README.md#about-these-files).
