# ZITADEL 4.23.2

The cryptography in the source of [ZITADEL](https://github.com/zitadel/zitadel) 4.23.2, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[zitadel.cbom.json](zitadel.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, benchmarks, examples, documentation and the folder `scripts`. The file has these places too, and also `Unknown (PEM block PUBLIC KEY not read)`, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch v4.23.2 https://github.com/zitadel/zitadel
npx qnsqy-cbom scan zitadel --target-name ZITADEL --target-version 4.23.2 --output zitadel.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES | [internal/crypto/aes.go:173](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/crypto/aes.go#L173)<br>[internal/crypto/aes.go:210](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/crypto/aes.go#L210) |
| AES-256-GCM | [internal/crypto/aes.go:78](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/crypto/aes.go#L78)<br>[internal/crypto/aes.go:79](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/crypto/aes.go#L79)<br>[internal/crypto/aes.go:123](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/crypto/aes.go#L123)<br>and 1 more |
| AES-256-KW | [internal/execution/execution.go:221](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/execution/execution.go#L221) |
| AES-CFB | [internal/crypto/aes.go:188](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/crypto/aes.go#L188)<br>[internal/crypto/aes.go:222](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/crypto/aes.go#L222) |
| ECDHE | [internal/execution/execution.go:221](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/execution/execution.go#L221) |
| ECDSA | [internal/crypto/web_key.go:220](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/crypto/web_key.go#L220) |
| ECDSA-P-256-SHA-256 | [internal/api/oidc/key.go:28](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/api/oidc/key.go#L28)<br>[internal/crypto/web_key.go:149](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/crypto/web_key.go#L149)<br>[internal/idp/providers/apple/apple.go:51](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/idp/providers/apple/apple.go#L51) |
| ECDSA-P-384-SHA-384 | [internal/api/oidc/key.go:29](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/api/oidc/key.go#L29)<br>[internal/crypto/web_key.go:151](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/crypto/web_key.go#L151) |
| ECDSA-P-521-SHA-512 | [internal/api/oidc/key.go:30](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/api/oidc/key.go#L30)<br>[internal/crypto/web_key.go:153](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/crypto/web_key.go#L153) |
| Ed25519 | [internal/crypto/web_key.go:222](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/crypto/web_key.go#L222) |
| EdDSA | [internal/api/oidc/key.go:24](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/api/oidc/key.go#L24)<br>[internal/crypto/web_key.go:188](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/crypto/web_key.go#L188) |
| HKDF-SHA-256 | [apps/login/src/lib/server/session-cookie-signature.ts:42](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/apps/login/src/lib/server/session-cookie-signature.ts#L42) |
| HMAC-SHA-256 | [proto/zitadel/resources/user/v3alpha/authenticator.proto:493](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/proto/zitadel/resources/user/v3alpha/authenticator.proto#L493)<br>[proto/zitadel/user/v2/user_service.proto:3715](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/proto/zitadel/user/v2/user_service.proto#L3715)<br>[apps/login/src/lib/server/session-cookie-signature.ts:165](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/apps/login/src/lib/server/session-cookie-signature.ts#L165)<br>and 4 more |
| MD5 | [internal/command/hosted_login_translation.go:54](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/command/hosted_login_translation.go#L54)<br>[internal/query/hosted_login_translation.go:204](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/query/hosted_login_translation.go#L204)<br>[internal/query/projection/hosted_login_translation.go:142](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/query/projection/hosted_login_translation.go#L142) |
| RSA | [internal/crypto/rsa.go:22](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/crypto/rsa.go#L22)<br>[internal/crypto/rsa.go:88](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/crypto/rsa.go#L88)<br>[internal/crypto/web_key.go:218](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/crypto/web_key.go#L218) |
| RSA-2048 | [apps/login/dockerized/ca/utils/tls.ts:48](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/apps/login/dockerized/ca/utils/tls.ts#L48)<br>[apps/login/dockerized/ca/utils/tls.ts:49](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/apps/login/dockerized/ca/utils/tls.ts#L49) |
| RSA-OAEP-SHA-256 | [internal/execution/execution.go:219](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/execution/execution.go#L219) |
| RSA-PKCS1-1.5-SHA-256 | [cmd/defaults.yaml:778](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/cmd/defaults.yaml#L778)<br>[cmd/defaults.yaml:780](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/cmd/defaults.yaml#L780)<br>[apps/login/dockerized/ca/utils/tls.ts:44](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/apps/login/dockerized/ca/utils/tls.ts#L44)<br>and 4 more |
| RSA-PKCS1-1.5-SHA-384 | [internal/api/oidc/key.go:26](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/api/oidc/key.go#L26)<br>[internal/crypto/web_key.go:118](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/crypto/web_key.go#L118) |
| RSA-PKCS1-1.5-SHA-512 | [internal/api/oidc/key.go:27](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/api/oidc/key.go#L27)<br>[internal/crypto/web_key.go:120](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/crypto/web_key.go#L120) |
| SHA-256 | [internal/command/action_v2_target_key.go:176](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/command/action_v2_target_key.go#L176) |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `jose.SignatureAlgorithm` | [internal/api/oidc/sign/signer.go:44](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/internal/api/oidc/sign/signer.go#L44) |
| `jwtVerify` | [packages/zitadel-client/src/node.ts:94](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/packages/zitadel-client/src/node.ts#L94) |

## Settings of TLS and other protocols

| Protocol | Set in | Where |
|---|---|---|
| XML signature and encryption settings | settings file | [cmd/defaults.yaml:778](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/cmd/defaults.yaml#L778) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| filippo.io/edwards25519 | v1.2.0 | [go.mod:152](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/go.mod#L152) |
| github.com/go-jose/go-jose | v4.1.9 | [go.mod:38](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/go.mod#L38) |
| github.com/golang-jwt/jwt | v4.5.2 | [go.mod:190](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/go.mod#L190) |
| github.com/golang-jwt/jwt | v5.3.1 | [go.mod:191](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/go.mod#L191) |
| github.com/google/go-tpm | v0.9.8 | [go.mod:195](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/go.mod#L195) |
| github.com/russellhaering/goxmldsig | v1.6.0 | [go.mod:84](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/go.mod#L84) |
| golang.org/x/crypto | v0.58.0 | [go.mod:129](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/go.mod#L129) |
| http-signature | 1.4.0 | [pnpm-lock.yaml:7468](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/pnpm-lock.yaml#L7468) |
| jose | 5.10.0 | [pnpm-lock.yaml:7861](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/pnpm-lock.yaml#L7861) |
| jose | 6.2.8 | [pnpm-lock.yaml:7864](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/pnpm-lock.yaml#L7864) |
| jsonwebtoken | 9.0.3 | [pnpm-lock.yaml:7953](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/pnpm-lock.yaml#L7953) |
| jwa | 2.0.1 | [pnpm-lock.yaml:7961](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/pnpm-lock.yaml#L7961) |
| jws | 4.0.1 | [pnpm-lock.yaml:7964](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/pnpm-lock.yaml#L7964) |
| node-forge | 1.4.4 | [pnpm-lock.yaml:8869](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/pnpm-lock.yaml#L8869) |
| ssh2 | 1.17.0 | [pnpm-lock.yaml:10107](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/pnpm-lock.yaml#L10107) |
| sshpk | 1.18.0 | [pnpm-lock.yaml:10111](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/pnpm-lock.yaml#L10111) |
| tweetnacl | 0.14.5 | [pnpm-lock.yaml:10521](https://github.com/zitadel/zitadel/blob/b1aad4be89f27701400946460578f998db486d6e/pnpm-lock.yaml#L10521) |

See [about these files](../../../README.md#about-these-files).
