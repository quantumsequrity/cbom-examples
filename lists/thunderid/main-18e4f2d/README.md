# ThunderID

The cryptography in the backend of [ThunderID](https://github.com/thunder-id/thunderid) (`main`, 24 December 2026), listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 29 December 2026.

**[thunderid.cbom.json](thunderid.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests. The file has these places too, and also 1 certificate and 1 public key, which the tables do not show.

Make it yourself:

```
git init thunderid
git -C thunderid fetch --depth 1 https://github.com/thunder-id/thunderid 18e4f2dd8ec4859fefee475d0e208f8d01b05e48
git -C thunderid checkout FETCH_HEAD
npx qnsqy-cbom scan thunderid/backend --target-name ThunderID --target-version main-18e4f2d --output thunderid.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES | [backend/internal/system/cryptolib/decrypt.go:85](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/decrypt.go#L85)<br>[backend/internal/system/cryptolib/decrypt.go:201](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/decrypt.go#L201)<br>[backend/internal/system/cryptolib/encrypt.go:92](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/encrypt.go#L92)<br>and 7 more |
| AES-CBC | [backend/internal/system/jose/jwe/utils.go:157](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/jose/jwe/utils.go#L157)<br>[backend/internal/system/jose/jwe/utils.go:192](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/jose/jwe/utils.go#L192) |
| AES-GCM | [backend/internal/system/cryptolib/decrypt.go:89](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/decrypt.go#L89)<br>[backend/internal/system/cryptolib/decrypt.go:205](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/decrypt.go#L205)<br>[backend/internal/system/cryptolib/encrypt.go:96](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/encrypt.go#L96)<br>and 3 more |
| Argon2id | [backend/internal/system/cryptolib/hash.go:202](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/hash.go#L202) |
| ECDH-P-256 | [backend/internal/system/cryptolib/utils.go:29](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/utils.go#L29)<br>[backend/internal/system/jose/jwe/utils.go:273](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/jose/jwe/utils.go#L273) |
| ECDH-P-384 | [backend/internal/system/cryptolib/utils.go:31](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/utils.go#L31)<br>[backend/internal/system/jose/jwe/utils.go:275](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/jose/jwe/utils.go#L275) |
| ECDH-P-521 | [backend/internal/system/cryptolib/utils.go:33](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/utils.go#L33)<br>[backend/internal/system/jose/jwe/utils.go:277](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/jose/jwe/utils.go#L277) |
| ECDSA | [backend/internal/system/cryptolib/sign.go:174](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/sign.go#L174)<br>[backend/internal/system/cryptolib/sign.go:198](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/sign.go#L198) |
| ECDSA-P-256 | [backend/internal/authn/openid4vp/service.go:115](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/authn/openid4vp/service.go#L115) |
| ECDSA-P-384 | [backend/cmd/server/config/default.json:511](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/cmd/server/config/default.json#L511) |
| ECDSA-P-384-SHA-384 | [backend/cmd/server/config/default.json:511](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/cmd/server/config/default.json#L511) |
| Ed25519 | [backend/internal/system/cryptolib/sign.go:209](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/sign.go#L209)<br>[backend/internal/system/cryptolib/sign.go:217](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/sign.go#L217) |
| HMAC | [backend/internal/system/jose/jwe/utils.go:217](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/jose/jwe/utils.go#L217) |
| HMAC-SHA-1 | [backend/internal/authn/totp/code.go:47](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/authn/totp/code.go#L47) |
| ML-DSA-44 | [backend/internal/system/kmprovider/defaultkm/pki/service.go:247](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/kmprovider/defaultkm/pki/service.go#L247)<br>[backend/internal/system/kmprovider/defaultkm/runtime_crypto_provider.go:479](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/kmprovider/defaultkm/runtime_crypto_provider.go#L479) |
| ML-DSA-65 | [backend/internal/system/kmprovider/defaultkm/pki/service.go:249](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/kmprovider/defaultkm/pki/service.go#L249)<br>[backend/internal/system/kmprovider/defaultkm/runtime_crypto_provider.go:481](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/kmprovider/defaultkm/runtime_crypto_provider.go#L481) |
| ML-DSA-87 | [backend/internal/system/kmprovider/defaultkm/pki/service.go:251](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/kmprovider/defaultkm/pki/service.go#L251)<br>[backend/internal/system/kmprovider/defaultkm/runtime_crypto_provider.go:483](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/kmprovider/defaultkm/runtime_crypto_provider.go#L483) |
| PBKDF2-SHA-256 | [backend/internal/system/cryptolib/hash.go:199](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/hash.go#L199) |
| RSA-OAEP-SHA-1 | [backend/internal/system/cryptolib/decrypt.go:167](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/decrypt.go#L167)<br>[backend/internal/system/cryptolib/encrypt.go:209](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/encrypt.go#L209) |
| RSA-OAEP-SHA-256 | [backend/internal/system/cryptolib/decrypt.go:106](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/decrypt.go#L106)<br>[backend/internal/system/cryptolib/encrypt.go:119](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/encrypt.go#L119) |
| RSA-PKCS1-1.5 | [backend/internal/system/cryptolib/sign.go:130](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/sign.go#L130)<br>[backend/internal/system/cryptolib/sign.go:138](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/sign.go#L138) |
| RSA-PSS | [backend/internal/system/cryptolib/sign.go:152](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/sign.go#L152)<br>[backend/internal/system/cryptolib/sign.go:163](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/sign.go#L163) |
| SHA-1 | [backend/internal/oauth/jwks/service.go:71](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/oauth/jwks/service.go#L71) |
| SHA-256 | [backend/internal/attestation/app_attest.go:189](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/attestation/app_attest.go#L189)<br>[backend/internal/attestation/app_attest.go:214](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/attestation/app_attest.go#L214)<br>[backend/internal/authn/openid4vp/init.go:139](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/authn/openid4vp/init.go#L139)<br>and 20 more |
| SHA-384 | [backend/internal/system/cryptolib/hash.go:233](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/hash.go#L233)<br>[backend/internal/system/cryptolib/hash.go:249](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/hash.go#L249)<br>[backend/internal/system/cryptolib/sign.go:113](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/sign.go#L113)<br>and 1 more |
| SHA-512 | [backend/internal/system/cryptolib/hash.go:236](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/hash.go#L236)<br>[backend/internal/system/cryptolib/hash.go:251](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/hash.go#L251)<br>[backend/internal/system/cryptolib/sign.go:110](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/cryptolib/sign.go#L110)<br>and 1 more |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | Go program | [backend/cmd/cpserver/main.go:260](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/cmd/cpserver/main.go#L260) |
| TLS | Go program | [backend/cmd/server/main.go:259](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/cmd/server/main.go#L259) |
| TLS | Go program | [backend/internal/system/http/outbound.go:163](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/http/outbound.go#L163) |
| TLS | Go program | [backend/internal/system/kmprovider/defaultkm/pki/utils.go:55](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/kmprovider/defaultkm/pki/utils.go#L55) |
| TLS 1.2 and 1.3 | Go program | [backend/internal/notification/client/smtp_email_client.go:296](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/notification/client/smtp_email_client.go#L296) |
| TLS 1.2 and 1.3 | Go program | [backend/internal/system/database/utils/redistls.go:28](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/database/utils/redistls.go#L28) |
| TLS 1.3 | Go program | [backend/internal/system/http/utils.go:23](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/internal/system/http/utils.go#L23) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| github.com/golang-jwt/jwt | v5.3.1 | [backend/go.mod:42](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/go.mod#L42) |
| github.com/google/go-tpm | v0.9.8 | [backend/go.mod:43](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/go.mod#L43) |
| golang.org/x/crypto | v0.58.0 | [backend/go.mod:22](https://github.com/thunder-id/thunderid/blob/18e4f2dd8ec4859fefee475d0e208f8d01b05e48/backend/go.mod#L22) |

See [about these files](../../../README.md#about-these-files).
