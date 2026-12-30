# Dex 2.46.1

The cryptography in the source of [Dex](https://github.com/dexidp/dex) 2.46.1, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[dex.cbom.json](dex.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, examples and documentation. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v2.46.1 https://github.com/dexidp/dex
npx qnsqy-cbom scan dex --target-name Dex --target-version 2.46.1 --output dex.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES | [server/internal/cookie.go:51](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/internal/cookie.go#L51)<br>[server/internal/cookie.go:73](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/internal/cookie.go#L73) |
| AES-128-GCM | [cmd/dex/serve.go:169](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/serve.go#L169)<br>[cmd/dex/serve.go:171](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/serve.go#L171)<br>[cmd/dex/serve.go:175](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/serve.go#L175) |
| AES-256-GCM | [cmd/dex/serve.go:170](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/serve.go#L170)<br>[cmd/dex/serve.go:172](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/serve.go#L172)<br>[cmd/dex/serve.go:176](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/serve.go#L176) |
| AES-GCM | [server/internal/cookie.go:55](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/internal/cookie.go#L55)<br>[server/internal/cookie.go:77](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/internal/cookie.go#L77) |
| bcrypt | [server/apiserver/passwords.go:170](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/apiserver/passwords.go#L170)<br>[server/connectors/password.go:56](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/connectors/password.go#L56)<br>[storage/conformance/conformance.go:565](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/storage/conformance/conformance.go#L565)<br>and 2 more |
| ChaCha20-Poly1305 | [cmd/dex/serve.go:173](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/serve.go#L173)<br>[cmd/dex/serve.go:174](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/serve.go#L174) |
| ECDHE | [cmd/dex/serve.go:169](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/serve.go#L169)<br>[cmd/dex/serve.go:170](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/serve.go#L170)<br>[cmd/dex/serve.go:171](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/serve.go#L171)<br>and 3 more |
| ECDHE-P-256 | [storage/kubernetes/client.go:372](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/storage/kubernetes/client.go#L372) |
| ECDSA | [cmd/dex/serve.go:171](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/serve.go#L171)<br>[cmd/dex/serve.go:172](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/serve.go#L172)<br>[cmd/dex/serve.go:174](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/serve.go#L174) |
| ECDSA-P-256 | [server/signer/rotation.go:57](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/signer/rotation.go#L57)<br>[storage/conformance/gen_jwks.go:118](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/storage/conformance/gen_jwks.go#L118) |
| ECDSA-P-256-SHA-256 | [cmd/dex/config.go:582](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/config.go#L582)<br>[server/signer/keyset.go:17](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/signer/keyset.go#L17)<br>[server/signer/local.go:30](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/signer/local.go#L30)<br>and 4 more |
| ECDSA-P-384-SHA-384 | [server/signer/keyset.go:17](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/signer/keyset.go#L17)<br>[server/signer/utils.go:54](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/signer/utils.go#L54)<br>[server/tokens/claims.go:22](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/tokens/claims.go#L22) |
| ECDSA-P-521-SHA-512 | [server/signer/keyset.go:17](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/signer/keyset.go#L17)<br>[server/signer/utils.go:56](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/signer/utils.go#L56)<br>[server/tokens/claims.go:23](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/tokens/claims.go#L23) |
| EdDSA | [server/signer/utils.go:40](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/signer/utils.go#L40) |
| HMAC-SHA-256 | [server/internal/hmac.go:15](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/internal/hmac.go#L15)<br>[server/internal/hmac.go:28](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/internal/hmac.go#L28) |
| RSA | [cmd/dex/serve.go:175](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/serve.go#L175)<br>[cmd/dex/serve.go:176](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/serve.go#L176) |
| RSA-2048 | [connector/ldap/gen-certs.sh:21](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/connector/ldap/gen-certs.sh#L21)<br>[connector/ldap/gen-certs.sh:22](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/connector/ldap/gen-certs.sh#L22)<br>[server/signer/rotation.go:53](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/signer/rotation.go#L53)<br>and 1 more |
| RSA-PKCS1-1.5 | [cmd/dex/serve.go:175](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/serve.go#L175)<br>[cmd/dex/serve.go:176](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/serve.go#L176)<br>[cmd/dex/serve.go:169](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/serve.go#L169)<br>and 2 more |
| RSA-PKCS1-1.5-SHA-256 | [cmd/dex/config.go:579](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/config.go#L579)<br>[cmd/dex/config.go:582](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/config.go#L582)<br>[server/discovery/discovery.go:144](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/discovery/discovery.go#L144)<br>and 6 more |
| RSA-PKCS1-1.5-SHA-384 | [server/signer/keyset.go:17](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/signer/keyset.go#L17)<br>[server/tokens/claims.go:19](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/tokens/claims.go#L19) |
| RSA-PKCS1-1.5-SHA-512 | [server/signer/keyset.go:17](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/signer/keyset.go#L17)<br>[server/tokens/claims.go:20](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/tokens/claims.go#L20) |
| SHA-256 | [server/oauth2/pkce.go:16](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/oauth2/pkce.go#L16)<br>[server/signer/vault.go:380](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/signer/vault.go#L380)<br>[server/signer/vault.go:384](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/signer/vault.go#L384)<br>and 5 more |
| SHA-384 | [server/signer/vault.go:388](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/signer/vault.go#L388)<br>[server/tokens/claims.go:19](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/tokens/claims.go#L19)<br>[server/tokens/claims.go:22](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/tokens/claims.go#L22) |
| SHA-512 | [server/signer/vault.go:392](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/signer/vault.go#L392)<br>[server/tokens/claims.go:20](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/tokens/claims.go#L20)<br>[server/tokens/claims.go:23](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/tokens/claims.go#L23) |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `jose.SignatureAlgorithm` | [server/signer/utils.go:21](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/signer/utils.go#L21) |
| `jose.SignatureAlgorithm` | [server/signer/vault.go:362](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/server/signer/vault.go#L362) |
| `jose.SignatureAlgorithm` | [storage/conformance/conformance.go:98](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/storage/conformance/conformance.go#L98) |
| `jose.SignatureAlgorithm` | [storage/conformance/conformance.go:112](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/storage/conformance/conformance.go#L112) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | Go program | [cmd/dex/serve.go:194](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/serve.go#L194) |
| TLS | Go program | [cmd/dex/serve.go:567](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/cmd/dex/serve.go#L567) |
| TLS 1.2 and 1.3 | Go program | [storage/kubernetes/client.go:366](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/storage/kubernetes/client.go#L366) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| filippo.io/edwards25519 | v1.2.0 | [go.mod:56](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/go.mod#L56) |
| github.com/go-jose/go-jose | v4.1.5 | [go.mod:16](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/go.mod#L16) |
| github.com/golang-jwt/jwt | v5.3.1 | [go.mod:82](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/go.mod#L82) |
| github.com/google/go-tpm | v0.9.8 | [go.mod:85](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/go.mod#L85) |
| github.com/russellhaering/goxmldsig | v1.6.1 | [go.mod:36](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/go.mod#L36) |
| golang.org/x/crypto | v0.57.0 | [go.mod:41](https://github.com/dexidp/dex/blob/75eb19238e10fc4750e7efb05a4031b254b04029/go.mod#L41) |

See [about these files](../../../README.md#about-these-files).
