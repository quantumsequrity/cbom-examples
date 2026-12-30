# Torrust Tracker

The cryptography in the source of [Torrust Tracker](https://github.com/torrust/torrust-tracker) (`develop`, 30 December 2026), listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[torrust-tracker.cbom.json](torrust-tracker.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, documentation and the folder `contrib/dev-tools`. The file has these places, too.

Make it yourself:

```
git init torrust-tracker
git -C torrust-tracker fetch --depth 1 https://github.com/torrust/torrust-tracker 7b94e011aeec67a954ca763ce9a7638c41f7a24a
git -C torrust-tracker checkout FETCH_HEAD
npx qnsqy-cbom scan torrust-tracker --target-name "Torrust Tracker" --target-version develop-7b94e01 --output torrust-tracker.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| Blowfish | [packages/udp-core/src/crypto/cookie_cipher.rs:69](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/packages/udp-core/src/crypto/cookie_cipher.rs#L69) |
| SHA-256 | [Containerfile:45](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Containerfile#L45)<br>[Containerfile:77](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Containerfile#L77) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | Rust program | [packages/axum-server/src/tls.rs:87](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/packages/axum-server/src/tls.rs#L87) |
| TLS 1.2 and 1.3 | shell script | [Containerfile:43](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Containerfile#L43) |
| TLS 1.2 and 1.3 | shell script | [Containerfile:75](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Containerfile#L75) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| aws-lc-rs | 1.20.0 | [Cargo.lock:292](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L292) |
| aws-lc-sys | 0.48.0 | [Cargo.lock:302](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L302) |
| blowfish | 0.10.0 | [Cargo.lock:512](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L512) |
| chacha20 | 0.10.2 | [Cargo.lock:762](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L762) |
| hkdf | 0.12.4 | [Cargo.lock:1848](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L1848) |
| hmac | 0.12.1 | [Cargo.lock:1857](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L1857) |
| hmac | 0.13.0 | [Cargo.lock:1866](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L1866) |
| md-5 | 0.10.6 | [Cargo.lock:2547](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L2547) |
| native-tls | 0.2.18 | [Cargo.lock:2647](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L2647) |
| openssl-sys | 0.9.119 | [Cargo.lock:2868](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L2868) |
| pbkdf2 | 0.13.0 | [Cargo.lock:2975](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L2975) |
| pkcs1 | 0.7.5 | [Cargo.lock:3150](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L3150) |
| pkcs8 | 0.10.2 | [Cargo.lock:3161](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L3161) |
| rcgen | 0.14.12 | [Cargo.lock:3520](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L3520) |
| ring | 0.17.14 | [Cargo.lock:3650](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L3650) |
| rsa | 0.9.10 | [Cargo.lock:3681](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L3681) |
| rust-openssl | 0.10.83 | [Cargo.lock:2837](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L2837) |
| rustls | 0.23.49 | [Cargo.lock:3777](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L3777) |
| rustls-webpki | 0.103.17 | [Cargo.lock:3841](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L3841) |
| schannel | 0.1.31 | [Cargo.lock:3874](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L3874) |
| security-framework | 3.7.0 | [Cargo.lock:3933](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L3933) |
| security-framework-sys | 2.17.0 | [Cargo.lock:3946](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L3946) |
| sha1 | 0.10.7 | [Cargo.lock:4150](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L4150) |
| sha1 | 0.11.0 | [Cargo.lock:4161](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L4161) |
| sha2 | 0.10.9 | [Cargo.lock:4172](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L4172) |
| sha2 | 0.11.3 | [Cargo.lock:4183](https://github.com/torrust/torrust-tracker/blob/7b94e011aeec67a954ca763ce9a7638c41f7a24a/Cargo.lock#L4183) |

See [about these files](../../../README.md#about-these-files).
