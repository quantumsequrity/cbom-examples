# ThunderID 1.1.2

The cryptography in the backend of [ThunderID](https://github.com/thunder-id/thunderid) 1.1.2, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[thunderid.cbom.json](thunderid.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests. The file has these places too, and also 1 certificate and 1 public key, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch v1.1.2 https://github.com/thunder-id/thunderid
npx qnsqy-cbom scan thunderid/backend --target-name ThunderID --target-version 1.1.2 --output thunderid.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES | [backend/internal/system/cryptolib/decrypt.go:85](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/decrypt.go#L85)<br>[backend/internal/system/cryptolib/decrypt.go:201](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/decrypt.go#L201)<br>[backend/internal/system/cryptolib/encrypt.go:92](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/encrypt.go#L92)<br>and 7 more |
| AES-CBC | [backend/internal/system/jose/jwe/utils.go:157](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/jose/jwe/utils.go#L157)<br>[backend/internal/system/jose/jwe/utils.go:192](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/jose/jwe/utils.go#L192) |
| AES-GCM | [backend/internal/system/cryptolib/decrypt.go:89](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/decrypt.go#L89)<br>[backend/internal/system/cryptolib/decrypt.go:205](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/decrypt.go#L205)<br>[backend/internal/system/cryptolib/encrypt.go:96](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/encrypt.go#L96)<br>and 3 more |
| Argon2id | [backend/internal/system/cryptolib/hash.go:257](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/hash.go#L257)<br>[backend/internal/system/cryptolib/hash.go:303](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/hash.go#L303) |
| ECDH-P-256 | [backend/internal/system/cryptolib/utils.go:29](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/utils.go#L29)<br>[backend/internal/system/jose/jwe/utils.go:273](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/jose/jwe/utils.go#L273) |
| ECDH-P-384 | [backend/internal/system/cryptolib/utils.go:31](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/utils.go#L31)<br>[backend/internal/system/jose/jwe/utils.go:275](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/jose/jwe/utils.go#L275) |
| ECDH-P-521 | [backend/internal/system/cryptolib/utils.go:33](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/utils.go#L33)<br>[backend/internal/system/jose/jwe/utils.go:277](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/jose/jwe/utils.go#L277) |
| ECDSA | [backend/internal/system/cryptolib/sign.go:173](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/sign.go#L173)<br>[backend/internal/system/cryptolib/sign.go:197](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/sign.go#L197) |
| ECDSA-P-256 | [backend/internal/authn/openid4vp/service.go:107](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/authn/openid4vp/service.go#L107) |
| ECDSA-P-384 | [backend/cmd/server/config/default.json:360](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/cmd/server/config/default.json#L360) |
| ECDSA-P-384-SHA-384 | [backend/cmd/server/config/default.json:360](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/cmd/server/config/default.json#L360) |
| Ed25519 | [backend/internal/system/cryptolib/sign.go:208](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/sign.go#L208)<br>[backend/internal/system/cryptolib/sign.go:216](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/sign.go#L216) |
| HMAC | [backend/internal/system/jose/jwe/utils.go:217](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/jose/jwe/utils.go#L217) |
| PBKDF2-SHA-256 | [backend/internal/system/cryptolib/hash.go:199](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/hash.go#L199)<br>[backend/internal/system/cryptolib/hash.go:230](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/hash.go#L230) |
| RSA-OAEP-SHA-1 | [backend/internal/system/cryptolib/decrypt.go:167](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/decrypt.go#L167)<br>[backend/internal/system/cryptolib/encrypt.go:209](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/encrypt.go#L209) |
| RSA-OAEP-SHA-256 | [backend/internal/system/cryptolib/decrypt.go:106](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/decrypt.go#L106)<br>[backend/internal/system/cryptolib/encrypt.go:119](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/encrypt.go#L119) |
| RSA-PKCS1-1.5 | [backend/internal/system/cryptolib/sign.go:129](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/sign.go#L129)<br>[backend/internal/system/cryptolib/sign.go:137](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/sign.go#L137) |
| RSA-PSS | [backend/internal/system/cryptolib/sign.go:151](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/sign.go#L151)<br>[backend/internal/system/cryptolib/sign.go:162](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/sign.go#L162) |
| SHA-1 | [backend/internal/oauth/jwks/service.go:75](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/oauth/jwks/service.go#L75) |
| SHA-256 | [backend/internal/attestation/app_attest.go:189](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/attestation/app_attest.go#L189)<br>[backend/internal/attestation/app_attest.go:214](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/attestation/app_attest.go#L214)<br>[backend/internal/authn/openid4vp/init.go:145](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/authn/openid4vp/init.go#L145)<br>and 14 more |
| SHA-384 | [backend/internal/system/cryptolib/hash.go:336](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/hash.go#L336)<br>[backend/internal/system/cryptolib/hash.go:352](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/hash.go#L352)<br>[backend/internal/system/cryptolib/sign.go:112](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/sign.go#L112)<br>and 1 more |
| SHA-512 | [backend/internal/system/cryptolib/hash.go:339](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/hash.go#L339)<br>[backend/internal/system/cryptolib/hash.go:354](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/hash.go#L354)<br>[backend/internal/system/cryptolib/sign.go:109](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/sign.go#L109)<br>and 1 more |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `schemes.ByName` | [backend/internal/system/cryptolib/pqc.go:92](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/pqc.go#L92) |
| `schemes.ByName` | [backend/internal/system/cryptolib/pqc.go:163](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/cryptolib/pqc.go#L163) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | Go program | [backend/cmd/server/main.go:220](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/cmd/server/main.go#L220) |
| TLS | Go program | [backend/internal/system/http/httpclient.go:67](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/http/httpclient.go#L67) |
| TLS | Go program | [backend/internal/system/http/httpclient.go:87](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/http/httpclient.go#L87) |
| TLS | Go program | [backend/internal/system/kmprovider/defaultkm/pki/utils.go:55](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/kmprovider/defaultkm/pki/utils.go#L55) |
| TLS 1.2 and 1.3 | Go program | [backend/internal/system/email/smtp_client.go:209](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/email/smtp_client.go#L209) |
| TLS 1.3 | Go program | [backend/internal/system/http/utils.go:23](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/internal/system/http/utils.go#L23) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| github.com/cloudflare/circl | v1.6.4 | [backend/go.mod:8](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/go.mod#L8) |
| github.com/golang-jwt/jwt | v5.3.1 | [backend/go.mod:43](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/go.mod#L43) |
| github.com/google/go-tpm | v0.9.8 | [backend/go.mod:44](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/go.mod#L44) |
| golang.org/x/crypto | v0.53.0 | [backend/go.mod:22](https://github.com/thunder-id/thunderid/blob/fd420951cba4aa7debe7ca26bd27bc30d12d5cbe/backend/go.mod#L22) |

See [about these files](../../../README.md#about-these-files).
