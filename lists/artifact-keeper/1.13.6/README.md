# Artifact Keeper 1.13.6

The cryptography in the source of [Artifact Keeper](https://github.com/artifact-keeper/artifact-keeper) 1.13.6, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[artifact-keeper.cbom.json](artifact-keeper.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, benchmarks, examples, documentation and the folders `scripts` and `.github`. The file has these places too, and also 5 certificates, 11 public keys and `Unknown (a JOSE algorithm that is not registered)`, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch v1.13.6 https://github.com/artifact-keeper/artifact-keeper
npx qnsqy-cbom scan artifact-keeper --target-name "Artifact Keeper" --target-version 1.13.6 --output artifact-keeper.cbom.json
```

## What changed since 1.13.5

| | Before | Now |
|---|---|---|
| ECDHE-P-256 | in the list only in documentation | [backend/src/tls_provider.rs:145](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/tls_provider.rs#L145) |
| ECDHE-P-384 | in the list only in documentation | [backend/src/tls_provider.rs:145](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/tls_provider.rs#L145) |
| TLS, Rust program | in the list only in tests | [backend/src/tls_provider.rs:145](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/tls_provider.rs#L145) |

This compares what the two lists name, so code that is only written in another way can count as a change, too. 1 entry is in both versions, but not in the same files. What the tables below leave out is left out here, too. The whole comparison:

```
npx qnsqy-cbom diff ../1.13.5/artifact-keeper.cbom.json artifact-keeper.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-256-GCM | [backend/src/formats/mcp.rs:1744](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/formats/mcp.rs#L1744)<br>[backend/src/formats/mcp.rs:1780](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/formats/mcp.rs#L1780)<br>[backend/src/services/encryption.rs:98](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/services/encryption.rs#L98)<br>and 2 more |
| bcrypt | [backend/src/services/auth_service.rs:4313](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/services/auth_service.rs#L4313)<br>[backend/src/services/auth_service.rs:4341](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/services/auth_service.rs#L4341)<br>[backend/src/services/auth_service.rs:4360](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/services/auth_service.rs#L4360) |
| BLAKE2b-256 | [backend/src/api/handlers/conda.rs:545](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/conda.rs#L545)<br>[backend/src/api/handlers/conda.rs:561](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/conda.rs#L561) |
| EC-P-256 | `backend/src/services/curation/attestation_verify/sigstore_trusted_root.json!/embedded-der-1`<br>`backend/src/services/curation/attestation_verify/sigstore_trusted_root.json!/embedded-der-6`<br>`backend/src/services/curation/attestation_verify/sigstore_trusted_root.json!/embedded-der-7` |
| ECDHE-P-256 | [backend/src/tls_provider.rs:145](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/tls_provider.rs#L145) |
| ECDHE-P-384 | [backend/src/tls_provider.rs:145](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/tls_provider.rs#L145) |
| ECDSA-P-256-SHA-256 | [backend/src/api/handlers/sso.rs:3027](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/sso.rs#L3027)<br>[backend/src/services/ci_oidc_service.rs:1885](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/services/ci_oidc_service.rs#L1885) |
| ECDSA-P-384 | `backend/src/services/curation/attestation_verify/sigstore_trusted_root.json!/embedded-der-3`<br>`backend/src/services/curation/attestation_verify/sigstore_trusted_root.json!/embedded-der-4`<br>`backend/src/services/curation/attestation_verify/sigstore_trusted_root.json!/embedded-der-5`<br>and 2 more |
| ECDSA-P-384-SHA-384 | `backend/src/services/curation/attestation_verify/sigstore_trusted_root.json!/embedded-der-3`<br>`backend/src/services/curation/attestation_verify/sigstore_trusted_root.json!/embedded-der-5`<br>`backend/src/services/curation/attestation_verify/sigstore_trusted_root.json!/embedded-der-9`<br>and 2 more |
| ECDSA-SHA-384 | `backend/src/services/curation/attestation_verify/sigstore_trusted_root.json!/embedded-der-4`<br>`backend/src/services/curation/attestation_verify/sigstore_trusted_root.json!/embedded-der-8` |
| Ed25519 | `backend/src/services/curation/attestation_verify/sigstore_trusted_root.json!/embedded-der-2`<br>[backend/src/services/wasm_plugin_service.rs:218](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/services/wasm_plugin_service.rs#L218)<br>[backend/src/services/webhook_signing_keys.rs:117](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/services/webhook_signing_keys.rs#L117)<br>and 1 more |
| HMAC-SHA-256 | [backend/src/api/handlers/sso_binding.rs:106](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/sso_binding.rs#L106)<br>[backend/src/formats/mcp.rs:1726](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/formats/mcp.rs#L1726)<br>[backend/src/services/auth_service.rs:397](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/services/auth_service.rs#L397)<br>and 12 more |
| MD5 | [backend/migrations/166_artifacts_cocoapods_cdn_shard_index.sql:60](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/migrations/166_artifacts_cocoapods_cdn_shard_index.sql#L60)<br>[backend/migrations/316_finding_acknowledgements.sql:110](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/migrations/316_finding_acknowledgements.sql#L110)<br>[backend/migrations/316_finding_acknowledgements.sql:111](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/migrations/316_finding_acknowledgements.sql#L111)<br>and 8 more |
| ML-KEM-768 | [backend/src/tls_provider.rs:119](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/tls_provider.rs#L119) |
| PBKDF2 | [backend/src/services/password_pbkdf2.rs:153](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/services/password_pbkdf2.rs#L153)<br>[backend/src/services/password_pbkdf2.rs:182](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/services/password_pbkdf2.rs#L182) |
| PBKDF2-SHA-256 | [backend/src/services/password_pbkdf2.rs:69](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/services/password_pbkdf2.rs#L69) |
| PBKDF2-SHA-512 | [backend/src/services/password_pbkdf2.rs:70](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/services/password_pbkdf2.rs#L70) |
| RSA | [backend/src/api/handlers/sso.rs:2857](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/sso.rs#L2857)<br>[backend/src/services/mcpb.rs:1005](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/services/mcpb.rs#L1005)<br>[backend/src/services/signing_service.rs:904](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/services/signing_service.rs#L904)<br>and 5 more |
| RSA-PKCS1-1.5-2048 | [docker/keys/curl-daniel-stenberg.gpg](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/docker/keys/curl-daniel-stenberg.gpg) |
| RSA-PKCS1-1.5-SHA-1 | [backend/src/storage/s3.rs:3975](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/storage/s3.rs#L3975) |
| RSA-PKCS1-1.5-SHA-256 | [backend/src/api/handlers/sso.rs:2866](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/sso.rs#L2866)<br>[backend/src/api/handlers/sso.rs:3024](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/sso.rs#L3024)<br>[backend/src/services/ci_oidc_service.rs:1882](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/services/ci_oidc_service.rs#L1882)<br>and 4 more |
| RSA-PKCS1-1.5-SHA-384 | [backend/src/api/handlers/sso.rs:2871](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/sso.rs#L2871)<br>[backend/src/api/handlers/sso.rs:3025](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/sso.rs#L3025)<br>[backend/src/services/ci_oidc_service.rs:1883](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/services/ci_oidc_service.rs#L1883) |
| RSA-PKCS1-1.5-SHA-512 | [backend/src/api/handlers/sso.rs:2876](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/sso.rs#L2876)<br>[backend/src/api/handlers/sso.rs:3026](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/sso.rs#L3026)<br>[backend/src/services/ci_oidc_service.rs:1884](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/services/ci_oidc_service.rs#L1884)<br>and 1 more |
| RSA-PSS-SHA-256 | [backend/src/api/handlers/sso.rs:3029](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/sso.rs#L3029)<br>[backend/src/services/ci_oidc_service.rs:1887](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/services/ci_oidc_service.rs#L1887) |
| RSA-PSS-SHA-384 | [backend/src/api/handlers/sso.rs:3030](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/sso.rs#L3030)<br>[backend/src/services/ci_oidc_service.rs:1888](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/services/ci_oidc_service.rs#L1888) |
| RSA-PSS-SHA-512 | [backend/src/api/handlers/sso.rs:3031](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/sso.rs#L3031)<br>[backend/src/services/ci_oidc_service.rs:1889](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/services/ci_oidc_service.rs#L1889) |
| SHA-1 | [backend/src/api/handlers/alpine.rs:377](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/alpine.rs#L377)<br>[backend/src/api/handlers/maven.rs:2779](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/maven.rs#L2779)<br>[backend/src/api/handlers/maven.rs:5582](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/maven.rs#L5582)<br>and 6 more |
| SHA-256 | [backend/src/api/handlers/agent_plugins.rs:652](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/agent_plugins.rs#L652)<br>[backend/src/api/handlers/alpine.rs:2455](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/alpine.rs#L2455)<br>[backend/src/api/handlers/bazel.rs:614](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/bazel.rs#L614)<br>and 138 more |
| SHA-384 | [backend/src/migration_repair.rs:85](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/migration_repair.rs#L85)<br>[backend/src/migration_repair.rs:319](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/migration_repair.rs#L319)<br>[backend/src/migration_repair.rs:339](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/migration_repair.rs#L339) |
| SHA-512 | [backend/src/api/handlers/maven.rs:5593](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/maven.rs#L5593)<br>[backend/src/api/handlers/maven.rs:6517](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/maven.rs#L6517)<br>[backend/src/api/handlers/npm.rs:7295](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/npm.rs#L7295)<br>and 2 more |
| SHAKE256 | [backend/src/api/handlers/protobuf_wire.rs:235](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/protobuf_wire.rs#L235) |
| x25519 | [backend/src/tls_provider.rs:145](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/tls_provider.rs#L145)<br>[backend/src/tls_provider.rs:119](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/tls_provider.rs#L119) |
| X25519MLKEM768 | [backend/src/tls_provider.rs:119](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/tls_provider.rs#L119) |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `Validation.new` | [backend/src/api/handlers/sso.rs:2969](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/api/handlers/sso.rs#L2969) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | Rust program | [backend/src/tls_provider.rs:145](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/tls_provider.rs#L145) |
| TLS | code | [backend/src/services/crypto_report.rs:311](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/services/crypto_report.rs#L311)<br>[backend/src/services/ldap_service.rs:642](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/backend/src/services/ldap_service.rs#L642) |
| TLS 1.2 and 1.3 | shell script | [docker/Dockerfile.backend.alpine:33](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/docker/Dockerfile.backend.alpine#L33)<br>[docker/Dockerfile.backend:1078](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/docker/Dockerfile.backend#L1078)<br>[docker/Dockerfile.backend:1152](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/docker/Dockerfile.backend#L1152)<br>and 4 more |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| aes | 0.8.4 | [Cargo.lock:41](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L41) |
| aes | 0.9.3 | [Cargo.lock:52](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L52) |
| aes-gcm | 0.10.3 | [Cargo.lock:64](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L64) |
| aes-kw | 0.2.1 | [Cargo.lock:78](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L78) |
| argon2 | 0.5.3 | [Cargo.lock:252](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L252) |
| aws-lc-fips-sys | 0.14.2 | [Cargo.lock:583](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L583) |
| aws-lc-rs | 1.18.1 | [Cargo.lock:598](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L598) |
| aws-lc-sys | 0.45.0 | [Cargo.lock:610](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L610) |
| bcrypt | 0.19.3 | [Cargo.lock:827](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L827) |
| blake2 | 0.10.6 | [Cargo.lock:1135](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L1135) |
| blake2 | 0.11.0 | [Cargo.lock:1144](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L1144) |
| blowfish | 0.10.0 | [Cargo.lock:1191](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L1191) |
| blowfish | 0.9.1 | [Cargo.lock:1181](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L1181) |
| camellia | 0.1.0 | [Cargo.lock:1322](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L1322) |
| cast5 | 0.11.1 | [Cargo.lock:1350](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L1350) |
| cbc | 0.1.2 | [Cargo.lock:1359](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L1359) |
| cfb-mode | 0.8.2 | [Cargo.lock:1395](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L1395) |
| chacha20 | 0.10.0 | [Cargo.lock:1416](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L1416) |
| cmac | 0.7.2 | [Cargo.lock:1514](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L1514) |
| cms | 0.2.3 | [Cargo.lock:1540](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L1540) |
| crypto_secretbox | 0.1.1 | [Cargo.lock:2014](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L2014) |
| cryptoki | 0.12.1 | [Cargo.lock:2029](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L2029) |
| ctr | 0.9.2 | [Cargo.lock:2051](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L2051) |
| curve25519-dalek | 4.1.3 | [Cargo.lock:2069](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L2069) |
| des | 0.8.1 | [Cargo.lock:2365](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L2365) |
| dsa | 0.6.3 | [Cargo.lock:2474](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L2474) |
| eax | 0.5.0 | [Cargo.lock:2502](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L2502) |
| ecdsa | 0.16.9 | [Cargo.lock:2515](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L2515) |
| ed25519 | 2.2.3 | [Cargo.lock:2529](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L2529) |
| ed25519-dalek | 2.2.0 | [Cargo.lock:2539](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L2539) |
| ed448-goldilocks | 0.7.2 | [Cargo.lock:2554](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L2554) |
| elliptic-curve | 0.13.8 | [Cargo.lock:2586](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L2586) |
| ghash | 0.5.1 | [Cargo.lock:3195](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L3195) |
| hkdf | 0.12.4 | [Cargo.lock:3379](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L3379) |
| hkdf | 0.13.0 | [Cargo.lock:3388](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L3388) |
| hmac | 0.12.1 | [Cargo.lock:3397](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L3397) |
| hmac | 0.13.0 | [Cargo.lock:3406](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L3406) |
| idea | 0.5.1 | [Cargo.lock:3701](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L3701) |
| jsonwebtoken | 10.4.0 | [Cargo.lock:4022](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L4022) |
| jsonwebtoken | 11.1.0 | [Cargo.lock:4038](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L4038) |
| k256 | 0.13.4 | [Cargo.lock:4056](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L4056) |
| keccak | 0.1.6 | [Cargo.lock:4070](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L4070) |
| keccak | 0.2.0 | [Cargo.lock:4079](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L4079) |
| md-5 | 0.10.6 | [Cargo.lock:4440](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L4440) |
| md-5 | 0.11.0 | [Cargo.lock:4450](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L4450) |
| ml-dsa | 0.1.1 | [Cargo.lock:4598](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L4598) |
| native-tls | 0.2.18 | [Cargo.lock:4678](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L4678) |
| ocb3 | 0.1.0 | [Cargo.lock:5029](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L5029) |
| openssl-src | 300.5.5+3.5.5 | [Cargo.lock:5205](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L5205) |
| openssl-sys | 0.9.118 | [Cargo.lock:5214](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L5214) |
| p256 | 0.13.2 | [Cargo.lock:5329](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L5329) |
| p384 | 0.13.1 | [Cargo.lock:5341](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L5341) |
| p521 | 0.13.3 | [Cargo.lock:5353](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L5353) |
| password-hash | 0.5.0 | [Cargo.lock:5396](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L5396) |
| password-hash | 0.6.1 | [Cargo.lock:5407](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L5407) |
| pbkdf2 | 0.12.2 | [Cargo.lock:5422](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L5422) |
| pbkdf2 | 0.13.0 | [Cargo.lock:5432](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L5432) |
| pkcs1 | 0.7.5 | [Cargo.lock:5643](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L5643) |
| pkcs5 | 0.7.1 | [Cargo.lock:5654](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L5654) |
| pkcs8 | 0.10.2 | [Cargo.lock:5671](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L5671) |
| pkcs8 | 0.11.0 | [Cargo.lock:5683](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L5683) |
| poly1305 | 0.8.0 | [Cargo.lock:5712](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L5712) |
| polyval | 0.6.2 | [Cargo.lock:5723](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L5723) |
| primeorder | 0.13.6 | [Cargo.lock:5847](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L5847) |
| rcgen | 0.14.10 | [Cargo.lock:6547](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L6547) |
| ring | 0.17.14 | [Cargo.lock:6770](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L6770) |
| ripemd | 0.1.3 | [Cargo.lock:6784](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L6784) |
| rPGP | 0.14.2 | [Cargo.lock:5498](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L5498) |
| rsa | 0.9.10 | [Cargo.lock:6812](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L6812) |
| rust-openssl | 0.10.82 | [Cargo.lock:5174](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L5174) |
| rustls | 0.23.46 | [Cargo.lock:6935](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L6935) |
| rustls-webpki | 0.103.16 | [Cargo.lock:7000](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L7000) |
| salsa20 | 0.10.2 | [Cargo.lock:7042](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L7042) |
| salsa20 | 0.11.0 | [Cargo.lock:7051](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L7051) |
| schannel | 0.1.28 | [Cargo.lock:7070](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L7070) |
| scrypt | 0.11.0 | [Cargo.lock:7115](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L7115) |
| scrypt | 0.12.0 | [Cargo.lock:7126](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L7126) |
| security-framework | 3.5.1 | [Cargo.lock:7162](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L7162) |
| security-framework-sys | 2.15.0 | [Cargo.lock:7175](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L7175) |
| sha1 | 0.10.7 | [Cargo.lock:7388](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L7388) |
| sha1 | 0.11.0 | [Cargo.lock:7399](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L7399) |
| sha1_smol | 1.0.1 | [Cargo.lock:7421](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L7421) |
| sha2 | 0.10.9 | [Cargo.lock:7427](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L7427) |
| sha2 | 0.11.0 | [Cargo.lock:7438](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L7438) |
| sha3 | 0.10.8 | [Cargo.lock:7449](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L7449) |
| sha3 | 0.11.0 | [Cargo.lock:7459](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L7459) |
| slh-dsa | 0.2.0-rc.5 | [Cargo.lock:7673](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L7673) |
| twofish | 0.7.1 | [Cargo.lock:8844](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L8844) |
| x25519-dalek | 2.0.1 | [Cargo.lock:10261](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L10261) |
| x448 | 0.6.0 | [Cargo.lock:10273](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L10273) |
| x509-cert | 0.2.5 | [Cargo.lock:10284](https://github.com/artifact-keeper/artifact-keeper/blob/a5febd0c31371e3783648259ccaa3398b55ec18d/Cargo.lock#L10284) |

See [about these files](../../../README.md#about-these-files).
