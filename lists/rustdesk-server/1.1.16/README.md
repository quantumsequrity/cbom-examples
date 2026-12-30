# RustDesk Server 1.1.16

The cryptography in the source of [RustDesk Server](https://github.com/rustdesk/rustdesk-server) 1.1.16, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[rustdesk-server.cbom.json](rustdesk-server.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below name everything in it.

Make it yourself:

```
git clone --depth 1 --branch 1.1.16 https://github.com/rustdesk/rustdesk-server
npx qnsqy-cbom scan rustdesk-server --target-name "RustDesk Server" --target-version 1.1.16 --output rustdesk-server.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| Ed25519 | [src/common.rs:131](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/src/common.rs#L131)<br>[src/rendezvous_server.rs:1203](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/src/rendezvous_server.rs#L1203)<br>[src/utils.rs:28](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/src/utils.rs#L28)<br>and 2 more |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| bcrypt | 0.13.0 | [Cargo.lock:218](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/Cargo.lock#L218) |
| blowfish | 0.9.1 | [Cargo.lock:274](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/Cargo.lock#L274) |
| ed25519 | 1.5.0 | [Cargo.lock:658](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/Cargo.lock#L658) |
| jsonwebtoken | 8.1.0 | [Cargo.lock:1417](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/Cargo.lock#L1417) |
| libsodium-sys | 0.2.7 | [Cargo.lock:1472](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/Cargo.lock#L1472) |
| native-tls | 0.2.12 | [Cargo.lock:1634](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/Cargo.lock#L1634) |
| openssl-sys | 0.9.104 | [Cargo.lock:1822](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/Cargo.lock#L1822) |
| ring | 0.16.20 | [Cargo.lock:2243](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/Cargo.lock#L2243) |
| ring | 0.17.3 | [Cargo.lock:2258](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/Cargo.lock#L2258) |
| rust-openssl | 0.10.68 | [Cargo.lock:1790](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/Cargo.lock#L1790) |
| rustls | 0.20.4 | [Cargo.lock:2294](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/Cargo.lock#L2294) |
| rustls | 0.21.12 | [Cargo.lock:2306](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/Cargo.lock#L2306) |
| rustls | 0.23.21 | [Cargo.lock:2318](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/Cargo.lock#L2318) |
| rustls-webpki | 0.101.7 | [Cargo.lock:2409](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/Cargo.lock#L2409) |
| rustls-webpki | 0.102.8 | [Cargo.lock:2419](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/Cargo.lock#L2419) |
| schannel | 0.1.27 | [Cargo.lock:2451](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/Cargo.lock#L2451) |
| security-framework | 2.11.1 | [Cargo.lock:2476](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/Cargo.lock#L2476) |
| security-framework-sys | 2.14.0 | [Cargo.lock:2490](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/Cargo.lock#L2490) |
| sha-1 | 0.10.0 | [Cargo.lock:2552](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/Cargo.lock#L2552) |
| sha2 | 0.10.2 | [Cargo.lock:2563](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/Cargo.lock#L2563) |
| sha2 | 0.10.6 | [ui/Cargo.lock:2517](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/ui/Cargo.lock#L2517) |
| sodiumoxide | 0.2.7 | [Cargo.lock:2650](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/Cargo.lock#L2650) |
| webpki | 0.22.0 | [Cargo.lock:3489](https://github.com/rustdesk/rustdesk-server/blob/73523b31cfd25d77dee862e6fc9f5e1fb5e485ef/Cargo.lock#L3489) |

See [about these files](../../../README.md#about-these-files).
