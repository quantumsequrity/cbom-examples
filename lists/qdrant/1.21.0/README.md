# Qdrant 1.21.0

The cryptography in the source of [Qdrant](https://github.com/qdrant/qdrant) 1.21.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[qdrant.cbom.json](qdrant.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests and benchmarks. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v1.21.0 https://github.com/qdrant/qdrant
npx qnsqy-cbom scan qdrant --target-name Qdrant --target-version 1.21.0 --output qdrant.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| HMAC-SHA-256 | [src/common/auth/jwt_parser.rs:15](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/src/common/auth/jwt_parser.rs#L15) |
| SHA-256 | [lib/collection/src/common/sha_256.rs:16](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/lib/collection/src/common/sha_256.rs#L16)<br>[lib/common/io_bridge_object_store/src/append/context/goog4.rs:43](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/lib/common/io_bridge_object_store/src/append/context/goog4.rs#L43)<br>[lib/common/io_bridge_object_store/src/append/context/goog4.rs:80](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/lib/common/io_bridge_object_store/src/append/context/goog4.rs#L80)<br>and 5 more |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | code | [src/actix/certificate_helpers.rs:150](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/src/actix/certificate_helpers.rs#L150) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| aws-lc-rs | 1.18.1 | [Cargo.lock:683](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L683) |
| aws-lc-sys | 0.45.0 | [Cargo.lock:693](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L693) |
| chacha20 | 0.10.2 | [Cargo.lock:1173](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L1173) |
| curve25519-dalek | 5.1.0 | [Cargo.lock:1875](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L1875) |
| ecdsa | 0.17.0 | [Cargo.lock:2299](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L2299) |
| ed25519 | 3.0.0 | [Cargo.lock:2323](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L2323) |
| ed25519-dalek | 3.0.0 | [Cargo.lock:2333](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L2333) |
| elliptic-curve | 0.14.3 | [Cargo.lock:2443](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L2443) |
| hmac | 0.13.0 | [Cargo.lock:3464](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L3464) |
| jsonwebtoken | 12.0.0 | [Cargo.lock:4282](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L4282) |
| md-5 | 0.11.0 | [Cargo.lock:4567](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L4567) |
| p256 | 0.14.0 | [Cargo.lock:5250](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L5250) |
| p384 | 0.14.0 | [Cargo.lock:5263](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L5263) |
| pkcs1 | 0.8.0 | [Cargo.lock:5562](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L5562) |
| pkcs8 | 0.11.0 | [Cargo.lock:5572](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L5572) |
| primeorder | 0.14.0 | [Cargo.lock:5773](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L5773) |
| ring | 0.17.14 | [Cargo.lock:6862](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L6862) |
| rsa | 0.10.0 | [Cargo.lock:6912](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L6912) |
| rustls | 0.23.48 | [Cargo.lock:7045](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L7045) |
| rustls-webpki | 0.103.16 | [Cargo.lock:7118](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L7118) |
| schannel | 0.1.28 | [Cargo.lock:7172](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L7172) |
| security-framework | 3.7.0 | [Cargo.lock:7267](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L7267) |
| security-framework-sys | 2.17.0 | [Cargo.lock:7280](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L7280) |
| sha1 | 0.11.0 | [Cargo.lock:7607](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L7607) |
| sha2 | 0.10.9 | [Cargo.lock:7618](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L7618) |
| sha2 | 0.11.3 | [Cargo.lock:7629](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.lock#L7629) |

See [about these files](../../../README.md#about-these-files).
