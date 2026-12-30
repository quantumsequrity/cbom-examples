# Codex CLI 0.180.0

The cryptography in the source of [Codex CLI](https://github.com/openai/codex) 0.180.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[codex.cbom.json](codex.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests and the folders `scripts` and `.github`. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch rust-v0.180.0 https://github.com/openai/codex
npx qnsqy-cbom scan codex --target-name "Codex CLI" --target-version 0.180.0 --output codex.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| BLAKE3 | [codex-rs/app-server-daemon/src/managed_install.rs:225](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/app-server-daemon/src/managed_install.rs#L225)<br>[codex-rs/app-server-daemon/src/managed_install.rs:247](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/app-server-daemon/src/managed_install.rs#L247)<br>[codex-rs/app-server-daemon/src/managed_install.rs:256](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/app-server-daemon/src/managed_install.rs#L256)<br>and 16 more |
| EC-P-256 | [codex-rs/user-verification/src/credential.rs:30](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/user-verification/src/credential.rs#L30) |
| ECDSA-P-256-SHA-256 | [codex-rs/network-proxy/src/jwt_presentation.rs:130](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/network-proxy/src/jwt_presentation.rs#L130) |
| Ed25519 | [codex-rs/agent-identity/src/lib.rs:438](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/agent-identity/src/lib.rs#L438)<br>[codex-rs/agent-identity/src/lib.rs:562](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/agent-identity/src/lib.rs#L562)<br>[codex-rs/runtime-agent-instance/src/runtime.rs:41](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/runtime-agent-instance/src/runtime.rs#L41) |
| HMAC-SHA-256 | [codex-rs/cloud-config/src/cache.rs:260](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/cloud-config/src/cache.rs#L260)<br>[codex-rs/cloud-config/src/cache.rs:282](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/cloud-config/src/cache.rs#L282)<br>[codex-rs/websocket-auth/src/lib.rs:333](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/websocket-auth/src/lib.rs#L333) |
| RSA-PKCS1-1.5-SHA-256 | [codex-rs/agent-identity/src/lib.rs:283](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/agent-identity/src/lib.rs#L283)<br>[codex-rs/plugin-archive-verification/src/archive_verification.rs:345](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/plugin-archive-verification/src/archive_verification.rs#L345) |
| SHA-1 | [codex-rs/analytics/src/accepted_lines.rs:64](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/analytics/src/accepted_lines.rs#L64)<br>[codex-rs/analytics/src/reducer.rs:1571](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/analytics/src/reducer.rs#L1571)<br>[codex-rs/analytics/src/reducer.rs:4299](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/analytics/src/reducer.rs#L4299)<br>and 9 more |
| SHA-256 | [codex-rs/app-server-transport/src/transport/unix_socket.rs:366](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/app-server-transport/src/transport/unix_socket.rs#L366)<br>[codex-rs/app-server/src/request_processors/account_processor/organization_messages.rs:161](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/app-server/src/request_processors/account_processor/organization_messages.rs#L161)<br>[codex-rs/app-server/src/request_processors/feedback_processor.rs:599](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/app-server/src/request_processors/feedback_processor.rs#L599)<br>and 78 more |
| SHA-512 | [codex-rs/agent-identity/src/lib.rs:432](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/agent-identity/src/lib.rs#L432)<br>[codex-rs/agent-identity/src/lib.rs:544](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/agent-identity/src/lib.rs#L544) |
| x25519 | [codex-rs/agent-identity/src/lib.rs:550](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/agent-identity/src/lib.rs#L550) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | Rust program | [codex-rs/network-proxy/src/certs.rs:181](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/network-proxy/src/certs.rs#L181) |
| TLS | Rust program | [codex-rs/network-proxy/src/upstream.rs:354](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/network-proxy/src/upstream.rs#L354) |
| TLS | code | [codex-rs/http-client/src/client_tls.rs:95](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/http-client/src/client_tls.rs#L95)<br>[codex-rs/http-client/src/custom_ca.rs:249](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/http-client/src/custom_ca.rs#L249)<br>[codex-rs/tcp-tunnel/src/lib.rs:182](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/tcp-tunnel/src/lib.rs#L182) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| aes | 0.8.4 | [codex-rs/Cargo.lock:42](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L42) |
| aes | 0.9.3 | [codex-rs/Cargo.lock:53](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L53) |
| aes-gcm | 0.10.3 | [codex-rs/Cargo.lock:65](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L65) |
| age | 0.12.1 | [codex-rs/Cargo.lock:79](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L79) |
| aws-lc-rs | 1.18.1 | [codex-rs/Cargo.lock:803](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L803) |
| aws-lc-sys | 0.45.0 | [codex-rs/Cargo.lock:814](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L814) |
| blake2 | 0.10.6 | [codex-rs/Cargo.lock:1371](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L1371) |
| blake3 (crates.io) | 1.8.2 | [codex-rs/Cargo.lock:1380](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L1380) |
| cbc | 0.1.2 | [codex-rs/Cargo.lock:1685](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L1685) |
| ccm | 0.5.0 | [codex-rs/Cargo.lock:1706](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L1706) |
| chacha20 | 0.10.2 | [codex-rs/Cargo.lock:1766](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L1766) |
| chacha20 | 0.9.1 | [codex-rs/Cargo.lock:1755](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L1755) |
| chacha20poly1305 | 0.10.1 | [codex-rs/Cargo.lock:1777](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L1777) |
| crypto_box | 0.9.1 | [codex-rs/Cargo.lock:6763](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L6763) |
| crypto_secretbox | 0.1.1 | [codex-rs/Cargo.lock:6778](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L6778) |
| ctr | 0.9.2 | [codex-rs/Cargo.lock:6850](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L6850) |
| curve25519-dalek | 4.1.3 | [codex-rs/Cargo.lock:6898](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L6898) |
| ecdsa | 0.16.9 | [codex-rs/Cargo.lock:7591](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L7591) |
| ed25519 | 2.2.3 | [codex-rs/Cargo.lock:7605](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L7605) |
| ed25519-dalek | 2.2.0 | [codex-rs/Cargo.lock:7615](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L7615) |
| elliptic-curve | 0.13.8 | [codex-rs/Cargo.lock:7638](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L7638) |
| ghash | 0.5.1 | [codex-rs/Cargo.lock:8453](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L8453) |
| hkdf | 0.12.4 | [codex-rs/Cargo.lock:9615](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L9615) |
| hkdf | 0.13.0 | [codex-rs/Cargo.lock:9624](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L9624) |
| hmac | 0.12.1 | [codex-rs/Cargo.lock:9633](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L9633) |
| hmac | 0.13.0 | [codex-rs/Cargo.lock:9642](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L9642) |
| hpke | 0.12.0 | [codex-rs/Cargo.lock:9660](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L9660) |
| jose | 6.1.3 | [pnpm-lock.yaml:1602](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/pnpm-lock.yaml#L1602) |
| jsonwebtoken | 9.3.1 | [codex-rs/Cargo.lock:10639](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L10639) |
| keccak | 0.1.6 | [codex-rs/Cargo.lock:10665](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L10665) |
| md-5 | 0.10.6 | [codex-rs/Cargo.lock:11052](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L11052) |
| md-5 | 0.11.0 | [codex-rs/Cargo.lock:11062](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L11062) |
| md5 | 0.8.0 | [codex-rs/Cargo.lock:11072](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L11072) |
| ml-kem | 0.2.3 | [codex-rs/Cargo.lock:11152](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L11152) |
| native-tls | 0.2.14 | [codex-rs/Cargo.lock:11263](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L11263) |
| openssl-src | 300.6.1+3.6.3 | [codex-rs/Cargo.lock:12013](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L12013) |
| openssl-sys | 0.9.118 | [codex-rs/Cargo.lock:12022](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L12022) |
| p256 | 0.13.2 | [codex-rs/Cargo.lock:12229](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L12229) |
| p384 | 0.13.1 | [codex-rs/Cargo.lock:12241](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L12241) |
| pbkdf2 | 0.12.2 | [codex-rs/Cargo.lock:12371](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L12371) |
| pbkdf2 | 0.13.0 | [codex-rs/Cargo.lock:12381](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L12381) |
| pkcs8 | 0.10.2 | [codex-rs/Cargo.lock:12600](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L12600) |
| poly1305 | 0.8.0 | [codex-rs/Cargo.lock:12662](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L12662) |
| polyval | 0.6.2 | [codex-rs/Cargo.lock:12673](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L12673) |
| primeorder | 0.13.6 | [codex-rs/Cargo.lock:12817](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L12817) |
| rcgen | 0.14.9 | [codex-rs/Cargo.lock:13783](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L13783) |
| ring | 0.17.14 | [codex-rs/Cargo.lock:14013](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L14013) |
| rust-openssl | 0.10.82 | [codex-rs/Cargo.lock:11976](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L11976) |
| rustls | 0.23.46 | [codex-rs/Cargo.lock:14499](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L14499) |
| rustls-webpki | 0.103.16 | [codex-rs/Cargo.lock:14564](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L14564) |
| salsa20 | 0.10.2 | [codex-rs/Cargo.lock:14610](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L14610) |
| schannel | 0.1.28 | [codex-rs/Cargo.lock:14643](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L14643) |
| scrypt | 0.11.0 | [codex-rs/Cargo.lock:14767](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L14767) |
| security-framework | 2.11.1 | [codex-rs/Cargo.lock:14835](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L14835) |
| security-framework | 3.5.1 | [codex-rs/Cargo.lock:14848](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L14848) |
| security-framework-sys | 2.15.0 | [codex-rs/Cargo.lock:14861](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L14861) |
| sha1 | 0.10.6 | [codex-rs/Cargo.lock:15135](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L15135) |
| sha1 | 0.11.0 | [codex-rs/Cargo.lock:15146](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L15146) |
| sha1_smol | 1.0.1 | [codex-rs/Cargo.lock:15157](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L15157) |
| sha2 | 0.10.9 | [codex-rs/Cargo.lock:15169](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L15169) |
| sha2 | 0.11.0 | [codex-rs/Cargo.lock:15180](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L15180) |
| sha3 | 0.10.9 | [codex-rs/Cargo.lock:15191](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L15191) |
| x25519-dalek | 2.0.1 | [codex-rs/Cargo.lock:18779](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/Cargo.lock#L18779) |

See [about these files](../../../README.md#about-these-files).
