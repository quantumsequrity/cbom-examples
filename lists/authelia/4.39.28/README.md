# Authelia 4.39.28

The cryptography in the source of [Authelia](https://github.com/authelia/authelia) 4.39.28, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[authelia.cbom.json](authelia.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, documentation and the folder `.github`. The file has these places too, and also `Placeholder for RSA PUBLIC KEY`, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch v4.39.28 https://github.com/authelia/authelia
npx qnsqy-cbom scan authelia --target-name Authelia --target-version 4.39.28 --output authelia.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES | [internal/utils/crypto.go:830](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/utils/crypto.go#L830)<br>[internal/utils/crypto.go:856](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/utils/crypto.go#L856) |
| AES-GCM | [internal/utils/crypto.go:834](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/utils/crypto.go#L834)<br>[internal/utils/crypto.go:860](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/utils/crypto.go#L860) |
| ECDSA | [internal/commands/crypto_helper.go:172](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/commands/crypto_helper.go#L172)<br>[internal/utils/crypto.go:186](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/utils/crypto.go#L186) |
| Ed25519 | [internal/commands/crypto_helper.go:176](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/commands/crypto_helper.go#L176)<br>[internal/utils/crypto.go:169](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/utils/crypto.go#L169) |
| HKDF | [internal/utils/crypto.go:879](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/utils/crypto.go#L879) |
| HMAC | [internal/authentication/cached.go:69](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/authentication/cached.go#L69)<br>[internal/middlewares/identity_verification.go:69](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/middlewares/identity_verification.go#L69) |
| HMAC-SHA-256 | [api/openapi.yml:2276](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/api/openapi.yml#L2276)<br>[api/openapi.yml:2935](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/api/openapi.yml#L2935)<br>[api/openapi.yml:5588](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/api/openapi.yml#L5588)<br>and 5 more |
| HMAC-SHA-384 | [internal/middlewares/identity_verification.go:75](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/middlewares/identity_verification.go#L75) |
| HMAC-SHA-512 | [internal/middlewares/identity_verification.go:77](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/middlewares/identity_verification.go#L77)<br>[internal/storage/sql_provider_encryption.go:644](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/storage/sql_provider_encryption.go#L644) |
| ML-DSA-44 | [internal/oidc/mldsa.go:35](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/oidc/mldsa.go#L35)<br>[internal/utils/crypto_mldsa.go:29](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/utils/crypto_mldsa.go#L29)<br>[internal/utils/crypto_mldsa.go:85](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/utils/crypto_mldsa.go#L85) |
| ML-DSA-65 | [internal/oidc/mldsa.go:37](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/oidc/mldsa.go#L37)<br>[internal/utils/crypto_mldsa.go:31](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/utils/crypto_mldsa.go#L31)<br>[internal/utils/crypto_mldsa.go:87](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/utils/crypto_mldsa.go#L87) |
| ML-DSA-87 | [internal/oidc/mldsa.go:39](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/oidc/mldsa.go#L39)<br>[internal/utils/crypto_mldsa.go:33](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/utils/crypto_mldsa.go#L33)<br>[internal/utils/crypto_mldsa.go:89](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/utils/crypto_mldsa.go#L89) |
| RSA | [internal/commands/crypto_helper.go:155](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/commands/crypto_helper.go#L155)<br>[internal/utils/crypto.go:161](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/utils/crypto.go#L161) |
| SHA-1 | [internal/server/asset.go:485](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/server/asset.go#L485)<br>[internal/templates/funcs.go:60](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/templates/funcs.go#L60) |
| SHA-256 | [Dockerfile.coverage:20](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/Dockerfile.coverage#L20)<br>[Dockerfile.dev:20](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/Dockerfile.dev#L20)<br>[internal/handlers/handler_authz_authn.go:209](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/handlers/handler_authz_authn.go#L209)<br>and 9 more |
| SHA-512 | [internal/templates/funcs.go:62](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/templates/funcs.go#L62) |
| SHA-512/256 | [internal/oidc/config.go:779](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/oidc/config.go#L779) |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `jwt.WithValidMethods` | [internal/handlers/handler_reset_password.go:57](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/handlers/handler_reset_password.go#L57) |
| `jwt.WithValidMethods` | [internal/middlewares/identity_verification.go:194](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/middlewares/identity_verification.go#L194) |

## Settings of TLS and other protocols

| Protocol | Set in | Where |
|---|---|---|
| SSL 3.0 | Go program | [internal/commands/debug.go:335](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/commands/debug.go#L335) |
| TLS | Go program | [internal/utils/crypto.go:338](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/utils/crypto.go#L338) |
| TLS 1.0, 1.1, 1.2 and 1.3 | Go program | [internal/commands/debug.go:335](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/commands/debug.go#L335) |
| TLS 1.2 and 1.3 | Go program | [internal/commands/context.go:257](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/internal/commands/context.go#L257) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| filippo.io/edwards25519 | v1.2.0 | [go.mod:64](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/go.mod#L64) |
| github.com/golang-jwt/jwt | v5.3.1 | [go.mod:28](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/go.mod#L28) |
| github.com/google/go-tpm | v0.9.8 | [go.mod:79](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/go.mod#L79) |
| golang.org/x/crypto | v0.57.0 | [go.mod:54](https://github.com/authelia/authelia/blob/8da42b2348b0351c6284a2940a9c5eec3d4cd3fd/go.mod#L54) |

See [about these files](../../../README.md#about-these-files).
