# Vaultwarden 1.38.0

The cryptography in the source of [Vaultwarden](https://github.com/dani-garcia/vaultwarden) 1.38.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[vaultwarden.cbom.json](vaultwarden.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch 1.38.0 https://github.com/dani-garcia/vaultwarden
npx qnsqy-cbom scan vaultwarden --target-name Vaultwarden --target-version 1.38.0 --output vaultwarden.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| Argon2id | [src/api/admin.rs:240](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/src/api/admin.rs#L240)<br>[src/main.rs:172](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/src/main.rs#L172) |
| HMAC-SHA-1 | [src/crypto.rs:76](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/src/crypto.rs#L76) |
| HMAC-SHA-256 | [src/auth.rs:111](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/src/auth.rs#L111)<br>[src/auth.rs:112](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/src/auth.rs#L112) |
| HMAC-SHA-512 | [src/api/core/two_factor/duo_oidc.rs:35](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/src/api/core/two_factor/duo_oidc.rs#L35)<br>[src/api/core/two_factor/duo_oidc.rs:38](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/src/api/core/two_factor/duo_oidc.rs#L38) |
| PBKDF2-SHA-256 | [src/crypto.rs:62](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/src/crypto.rs#L62)<br>[src/crypto.rs:69](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/src/crypto.rs#L69) |
| RSA | [src/crypto.rs:29](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/src/crypto.rs#L29) |
| RSA-2048 | [src/crypto.rs:24](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/src/crypto.rs#L24) |
| RSA-PKCS1-1.5-SHA-256 | [src/auth.rs:45](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/src/auth.rs#L45) |
| SHA-256 | [src/crypto.rs:167](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/src/crypto.rs#L167) |
| SHA-512/256 | [src/api/core/two_factor/duo_oidc.rs:401](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/src/api/core/two_factor/duo_oidc.rs#L401)<br>[src/api/core/two_factor/duo_oidc.rs:470](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/src/api/core/two_factor/duo_oidc.rs#L470) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| aes | 0.9.4 | [Cargo.lock:23](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L23) |
| aes-gcm | 0.11.1 | [Cargo.lock:34](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L34) |
| aes-kw | 0.3.1 | [Cargo.lock:48](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L48) |
| argon2 | 0.6.0 | [Cargo.lock:121](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L121) |
| aws-lc-rs | 1.20.0 | [Cargo.lock:448](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L448) |
| aws-lc-sys | 0.48.0 | [Cargo.lock:459](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L459) |
| blake2 | 0.11.0 | [Cargo.lock:828](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L828) |
| cbc | 0.2.1 | [Cargo.lock:942](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L942) |
| chacha20 | 0.10.2 | [Cargo.lock:969](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L969) |
| ctr | 0.10.1 | [Cargo.lock:1340](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L1340) |
| curve25519-dalek | 5.1.0 | [Cargo.lock:1368](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L1368) |
| ecdsa | 0.17.1 | [Cargo.lock:1798](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L1798) |
| ed25519 | 3.0.0 | [Cargo.lock:1813](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L1813) |
| ed25519-dalek | 3.0.0 | [Cargo.lock:1823](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L1823) |
| elliptic-curve | 0.14.3 | [Cargo.lock:1844](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L1844) |
| ghash | 0.6.0 | [Cargo.lock:2194](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L2194) |
| hkdf | 0.13.0 | [Cargo.lock:2428](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L2428) |
| hmac | 0.13.0 | [Cargo.lock:2437](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L2437) |
| jsonwebtoken | 12.0.0 | [Cargo.lock:3003](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L3003) |
| md-5 | 0.11.0 | [Cargo.lock:3179](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L3179) |
| md5 | 0.8.1 | [Cargo.lock:3189](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L3189) |
| p256 | 0.14.0 | [Cargo.lock:3635](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L3635) |
| p384 | 0.14.0 | [Cargo.lock:3648](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L3648) |
| p521 | 0.14.1 | [Cargo.lock:3662](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L3662) |
| password-hash | 0.6.1 | [Cargo.lock:3727](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L3727) |
| pbkdf2 | 0.13.0 | [Cargo.lock:3743](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L3743) |
| pkcs1 | 0.8.0 | [Cargo.lock:3967](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L3967) |
| pkcs5 | 0.8.1 | [Cargo.lock:3977](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L3977) |
| pkcs8 | 0.11.0 | [Cargo.lock:3994](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L3994) |
| polyval | 0.7.3 | [Cargo.lock:4026](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L4026) |
| primeorder | 0.14.0 | [Cargo.lock:4114](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L4114) |
| ring | 0.17.14 | [Cargo.lock:4508](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L4508) |
| rsa | 0.10.0 | [Cargo.lock:4649](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L4649) |
| rustls | 0.23.49 | [Cargo.lock:4730](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L4730) |
| rustls-webpki | 0.103.17 | [Cargo.lock:4794](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L4794) |
| salsa20 | 0.11.0 | [Cargo.lock:4818](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L4818) |
| schannel | 0.1.31 | [Cargo.lock:4843](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L4843) |
| scrypt | 0.12.0 | [Cargo.lock:4894](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L4894) |
| security-framework | 3.7.0 | [Cargo.lock:4920](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L4920) |
| security-framework-sys | 2.17.0 | [Cargo.lock:4933](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L4933) |
| sha1 | 0.10.7 | [Cargo.lock:5163](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L5163) |
| sha1 | 0.11.0 | [Cargo.lock:5174](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L5174) |
| sha2 | 0.10.9 | [Cargo.lock:5185](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L5185) |
| sha2 | 0.11.3 | [Cargo.lock:5196](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L5196) |
| tiny-keccak | 2.0.2 | [Cargo.lock:5598](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L5598) |
| x509-cert | 0.3.1 | [Cargo.lock:6661](https://github.com/dani-garcia/vaultwarden/blob/d9c15a57f626348db121e48341e2a4c6b56b5547/Cargo.lock#L6661) |

See [about these files](../../../README.md#about-these-files).
