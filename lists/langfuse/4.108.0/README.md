# Langfuse 4.108.0

The cryptography in the source of [Langfuse](https://github.com/langfuse/langfuse) 4.108.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.1 on 1 January 2027.

**[langfuse.cbom.json](langfuse.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, benchmarks and the folders `scripts` and `.github`. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v4.108.0 https://github.com/langfuse/langfuse
npx qnsqy-cbom scan langfuse --target-name Langfuse --target-version 4.108.0 --output langfuse.cbom.json
```

## What changed since 4.107.0

No algorithm, library or setting is new, gone or of another version. What the tables below leave out is left out here, too. The whole comparison:

```
npx qnsqy-cbom diff ../4.107.0/langfuse.cbom.json langfuse.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-256-GCM | [packages/shared/src/encryption/encryption.ts:23](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/packages/shared/src/encryption/encryption.ts#L23)<br>[packages/shared/src/encryption/encryption.ts:49](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/packages/shared/src/encryption/encryption.ts#L49)<br>[packages/shared/src/server/ee/encryption/envelope.ts:120](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/packages/shared/src/server/ee/encryption/envelope.ts#L120)<br>and 3 more |
| bcrypt | [packages/shared/src/server/auth/apiKeys.ts:60](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/packages/shared/src/server/auth/apiKeys.ts#L60)<br>[packages/shared/src/server/auth/apiKeys.ts:82](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/packages/shared/src/server/auth/apiKeys.ts#L82)<br>[web/src/features/auth-credentials/lib/passwordHash.ts:37](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/web/src/features/auth-credentials/lib/passwordHash.ts#L37)<br>and 1 more |
| ECDHE-P-256 | [ai-gateway/src/crypto.rs:87](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/ai-gateway/src/crypto.rs#L87) |
| ECDHE-P-384 | [ai-gateway/src/crypto.rs:88](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/ai-gateway/src/crypto.rs#L88) |
| ECDSA-P-256-SHA-256 | [web/src/ee/features/support-access/server/conductorOneAuth.ts:26](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/web/src/ee/features/support-access/server/conductorOneAuth.ts#L26) |
| EdDSA | [web/src/ee/features/support-access/server/conductorOneAuth.ts:26](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/web/src/ee/features/support-access/server/conductorOneAuth.ts#L26) |
| HKDF-SHA-256 | [packages/shared/src/server/ee/bedrockRoleAuth/bedrockRoleCredentials.ts:71](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/packages/shared/src/server/ee/bedrockRoleAuth/bedrockRoleCredentials.ts#L71)<br>[packages/shared/src/server/ee/encryption/envelope.ts:178](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/packages/shared/src/server/ee/encryption/envelope.ts#L178)<br>[packages/shared/src/server/ee/encryption/providers/envKey.ts:32](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/packages/shared/src/server/ee/encryption/providers/envKey.ts#L32) |
| HMAC-SHA-256 | [ai-gateway/src/crypto.rs:124](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/ai-gateway/src/crypto.rs#L124)<br>[ai-gateway/src/resolution/signing.rs:34](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/ai-gateway/src/resolution/signing.rs#L34)<br>[packages/shared/src/encryption/signature.ts:32](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/packages/shared/src/encryption/signature.ts#L32)<br>and 4 more |
| MD5 | [packages/shared/prisma/migrations/20240611113517_backfill_manual_score_configs/migration.sql:13](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/packages/shared/prisma/migrations/20240611113517_backfill_manual_score_configs/migration.sql#L13)<br>[packages/shared/prisma/migrations/20240807111359_add_organizations_main_migration/migration.sql:66](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/packages/shared/prisma/migrations/20240807111359_add_organizations_main_migration/migration.sql#L66)<br>[packages/shared/prisma/migrations/20241024100928_add_prices_table/migration.sql:52](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/packages/shared/prisma/migrations/20241024100928_add_prices_table/migration.sql#L52)<br>and 3 more |
| PBKDF2-SHA-256 | [web/src/features/auth-credentials/lib/passwordHash.ts:41](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/web/src/features/auth-credentials/lib/passwordHash.ts#L41)<br>[web/src/features/auth-credentials/lib/passwordHash.ts:68](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/web/src/features/auth-credentials/lib/passwordHash.ts#L68) |
| RSA-PKCS1-1.5-SHA-256 | [web/src/ee/features/support-access/server/conductorOneAuth.ts:26](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/web/src/ee/features/support-access/server/conductorOneAuth.ts#L26) |
| SHA-1 | [worker/src/features/eventsDispatch/readiness.ts:82](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/worker/src/features/eventsDispatch/readiness.ts#L82) |
| SHA-256 | [ai-gateway/Dockerfile:54](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/ai-gateway/Dockerfile#L54)<br>[ai-gateway/src/crypto.rs:106](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/ai-gateway/src/crypto.rs#L106)<br>[ai-gateway/src/crypto.rs:110](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/ai-gateway/src/crypto.rs#L110)<br>and 62 more |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | JavaScript program | [packages/shared/src/server/redis/redis.ts:139](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/packages/shared/src/server/redis/redis.ts#L139) |
| TLS | Rust program | [ai-gateway/src/crypto.rs:86](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/ai-gateway/src/crypto.rs#L86) |
| TLS 1.2 and 1.3 | Go program | [packages/shared/clickhouse/jwt-migrate/main.go:208](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/packages/shared/clickhouse/jwt-migrate/main.go#L208) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| @aws-crypto/sha256-browser | 5.2.0 | [pnpm-lock.yaml:1671](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/pnpm-lock.yaml#L1671) |
| @aws-crypto/sha256-js | 5.2.0 | [packages/shared/package.json:334](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/packages/shared/package.json#L334)<br>[pnpm-lock.yaml:1674](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/pnpm-lock.yaml#L1674) |
| @noble/hashes | 1.7.1 | [pnpm-lock.yaml:3713](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/pnpm-lock.yaml#L3713) |
| aws-lc-fips-sys | 0.14.5 | [ai-gateway/Cargo.lock:127](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/ai-gateway/Cargo.lock#L127) |
| aws-lc-rs | 1.20.0 | [ai-gateway/Cargo.lock:141](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/ai-gateway/Cargo.lock#L141) |
| aws-lc-sys | 0.48.0 | [ai-gateway/Cargo.lock:152](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/ai-gateway/Cargo.lock#L152) |
| bcryptjs | 2.4.3 | [pnpm-lock.yaml:7851](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/pnpm-lock.yaml#L7851) |
| chacha20 | 0.10.2 | [ai-gateway/Cargo.lock:303](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/ai-gateway/Cargo.lock#L303) |
| http-signature | 1.3.1 | [pnpm-lock.yaml:9369](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/pnpm-lock.yaml#L9369) |
| jose | 4.15.9 | [pnpm-lock.yaml:9739](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/pnpm-lock.yaml#L9739) |
| jose | 6.2.3 | [pnpm-lock.yaml:9742](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/pnpm-lock.yaml#L9742)<br>[web/package.json:145](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/web/package.json#L145) |
| jsonwebtoken | 9.0.3 | [pnpm-lock.yaml:9845](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/pnpm-lock.yaml#L9845) |
| jwa | 2.0.1 | [pnpm-lock.yaml:9860](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/pnpm-lock.yaml#L9860) |
| jws | 4.0.1 | [pnpm-lock.yaml:9863](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/pnpm-lock.yaml#L9863) |
| ring | 0.17.14 | [ai-gateway/Cargo.lock:1548](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/ai-gateway/Cargo.lock#L1548) |
| rustls | 0.23.49 | [ai-gateway/Cargo.lock:1577](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/ai-gateway/Cargo.lock#L1577) |
| rustls-webpki | 0.103.16 | [ai-gateway/Cargo.lock:1640](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/ai-gateway/Cargo.lock#L1640) |
| schannel | 0.1.29 | [ai-gateway/Cargo.lock:1673](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/ai-gateway/Cargo.lock#L1673) |
| security-framework | 3.7.0 | [ai-gateway/Cargo.lock:1698](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/ai-gateway/Cargo.lock#L1698) |
| security-framework-sys | 2.17.0 | [ai-gateway/Cargo.lock:1711](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/ai-gateway/Cargo.lock#L1711) |
| sha2 | 0.10.9 | [packages/native/Cargo.lock:1260](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/packages/native/Cargo.lock#L1260) |
| sha2-asm | 0.6.4 | [packages/native/Cargo.lock:1272](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/packages/native/Cargo.lock#L1272) |
| ssh2 | 1.17.0 | [pnpm-lock.yaml:11606](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/pnpm-lock.yaml#L11606) |
| sshpk | 1.18.0 | [pnpm-lock.yaml:11610](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/pnpm-lock.yaml#L11610) |
| tweetnacl | 0.14.5 | [pnpm-lock.yaml:12047](https://github.com/langfuse/langfuse/blob/e83606d00a3a80177bd26ecfeb55b4b483602ec1/pnpm-lock.yaml#L12047) |

See [about these files](../../../README.md#about-these-files).
