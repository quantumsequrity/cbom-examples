# RustDesk 1.5.5

The cryptography in the source of [RustDesk](https://github.com/rustdesk/rustdesk) 1.5.5, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[rustdesk.cbom.json](rustdesk.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests and the folder `.github`. The file has these places too, and also 1 certificate and 3 public keys, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch 1.5.5 https://github.com/rustdesk/rustdesk
npx qnsqy-cbom scan rustdesk --target-name RustDesk --target-version 1.5.5 --output rustdesk.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| Ed25519 | [res/update/generate_update_metadata.py:130](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/res/update/generate_update_metadata.py#L130)<br>[res/update/generate_update_metadata.py:151](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/res/update/generate_update_metadata.py#L151)<br>[res/update/generate_update_metadata.py:235](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/res/update/generate_update_metadata.py#L235) |
| MD5 | [build.py:250](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/build.py#L250)<br>[build.py:1078](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/build.py#L1078)<br>[libs/portable/generate.py:35](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/libs/portable/generate.py#L35)<br>and 3 more |
| RSA-2048 | `src/platform/windows_delete_test_cert.cc!/embedded-hex-1` |
| RSA-PKCS1-1.5-4096 | [appimage/ubuntu-archive-keyring.asc:1](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/appimage/ubuntu-archive-keyring.asc#L1) |
| RSA-PKCS1-1.5-SHA-1-2048 | `src/platform/windows_delete_test_cert.cc!/embedded-hex-1` |
| SHA-256 | [appimage/build-apprun.sh:27](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/appimage/build-apprun.sh#L27)<br>[res/update/generate_update_metadata.py:48](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/res/update/generate_update_metadata.py#L48)<br>[src/hbbs_http/sync.rs:195](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/src/hbbs_http/sync.rs#L195)<br>and 1 more |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS 1.2 and 1.3 | shell script | [Dockerfile:56](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Dockerfile#L56) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| aes | 0.8.4 | [Cargo.lock:54](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L54) |
| aes-gcm | 0.10.3 | [Cargo.lock:65](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L65) |
| cbc | 0.1.2 | [Cargo.lock:1091](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L1091) |
| ccm | 0.5.0 | [Cargo.lock:1111](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L1111) |
| ctr | 0.9.2 | [Cargo.lock:1853](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L1853) |
| curve25519-dalek | 4.1.3 | [Cargo.lock:1878](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L1878) |
| ecdsa | 0.16.9 | [Cargo.lock:2440](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L2440) |
| ed25519 | 1.5.2 | [libs/virtual_display/Cargo.lock:224](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/libs/virtual_display/Cargo.lock#L224) |
| ed25519 | 1.5.3 | [Cargo.lock:2454](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L2454) |
| elliptic-curve | 0.13.8 | [Cargo.lock:2469](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L2469) |
| ghash | 0.5.1 | [Cargo.lock:3258](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L3258) |
| hkdf | 0.12.4 | [Cargo.lock:3790](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L3790) |
| hmac | 0.12.1 | [Cargo.lock:3799](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L3799) |
| libsodium | not named there | [vcpkg.json:24](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/vcpkg.json#L24) |
| libsodium-sys | 0.2.7 | [Cargo.lock:4486](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L4486)<br>[libs/virtual_display/Cargo.lock:513](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/libs/virtual_display/Cargo.lock#L513) |
| md-5 | 0.10.6 | [Cargo.lock:4632](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L4632) |
| md5 | 0.7.0 | [Cargo.lock:4642](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L4642)<br>[libs/portable/Cargo.lock:111](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/libs/portable/Cargo.lock#L111) |
| native-tls | 0.2.12 | [Cargo.lock:4830](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L4830) |
| openssl-src | 300.5.3+3.5.4 | [Cargo.lock:5692](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L5692) |
| openssl-sys | 0.9.104 | [Cargo.lock:5701](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L5701) |
| p256 | 0.13.2 | [Cargo.lock:5802](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L5802) |
| p384 | 0.13.1 | [Cargo.lock:5814](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L5814) |
| pkcs8 | 0.10.2 | [Cargo.lock:6094](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L6094) |
| polyval | 0.6.2 | [Cargo.lock:6181](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L6181) |
| primeorder | 0.13.6 | [Cargo.lock:6256](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L6256) |
| pyca/cryptography | 50.0.0 | [res/update/update_metadata_requirements.txt:2](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/res/update/update_metadata_requirements.txt#L2) |
| rcgen | 0.13.2 | [Cargo.lock:6736](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L6736) |
| ring | 0.17.14 | [Cargo.lock:6943](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L6943) |
| rust-openssl | 0.10.68 | [Cargo.lock:5660](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L5660) |
| rustls | 0.23.46 | [Cargo.lock:7258](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L7258) |
| rustls-webpki | 0.103.16 | [Cargo.lock:7322](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L7322) |
| schannel | 0.1.23 | [Cargo.lock:7363](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L7363) |
| security-framework | 2.10.0 | [Cargo.lock:7469](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L7469) |
| security-framework | 3.5.1 | [Cargo.lock:7482](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L7482) |
| security-framework-sys | 2.15.0 | [Cargo.lock:7495](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L7495) |
| sha1 | 0.10.6 | [Cargo.lock:7644](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L7644) |
| sha2 | 0.10.8 | [Cargo.lock:7655](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L7655) |
| sodiumoxide | 0.2.7 | [Cargo.lock:7879](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L7879)<br>[libs/virtual_display/Cargo.lock:949](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/libs/virtual_display/Cargo.lock#L949) |
| x25519-dalek | 2.0.1 | [Cargo.lock:10676](https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/Cargo.lock#L10676) |

See [about these files](../../../README.md#about-these-files).
