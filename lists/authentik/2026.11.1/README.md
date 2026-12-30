# authentik 2026.11.1

The cryptography in the source of [authentik](https://github.com/goauthentik/authentik) 2026.11.1, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[authentik.cbom.json](authentik.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, examples, the website, the description of the API and the folder `scripts`. The file has these places too, and also 5 certificates and 5 public keys, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch version/2026.11.1 https://github.com/goauthentik/authentik
npx qnsqy-cbom scan authentik --target-name authentik --target-version 2026.11.1 --output authentik.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-256-CBC-HMAC-SHA-512 | [authentik/providers/oauth2/models.py:569](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/providers/oauth2/models.py#L569) |
| AES-256-GCM | [authentik/enterprise/endpoints/connectors/agent/http.py:90](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/enterprise/endpoints/connectors/agent/http.py#L90) |
| EC-P-256 | [authentik/crypto/builder.py:75](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/crypto/builder.py#L75)<br>[authentik/enterprise/endpoints/connectors/agent/http.py:43](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/enterprise/endpoints/connectors/agent/http.py#L43)<br>[authentik/enterprise/endpoints/connectors/agent/views/apple_token.py:172](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/enterprise/endpoints/connectors/agent/views/apple_token.py#L172)<br>and 1 more |
| ECDH | [authentik/enterprise/endpoints/connectors/agent/http.py:48](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/enterprise/endpoints/connectors/agent/http.py#L48)<br>[authentik/enterprise/endpoints/connectors/agent/views/apple_token.py:175](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/enterprise/endpoints/connectors/agent/views/apple_token.py#L175) |
| ECDHE-P-256 | [internal/utils/tls.go:16](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/internal/utils/tls.go#L16) |
| ECDHE-P-384 | [internal/utils/tls.go:17](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/internal/utils/tls.go#L17) |
| ECDSA-P-256-SHA-256 | [authentik/enterprise/endpoints/connectors/agent/views/apple_authorize.py:117](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/enterprise/endpoints/connectors/agent/views/apple_authorize.py#L117)<br>[authentik/enterprise/endpoints/connectors/agent/views/apple_token.py:120](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/enterprise/endpoints/connectors/agent/views/apple_token.py#L120)<br>[authentik/sources/oauth/types/apple.py:72](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/sources/oauth/types/apple.py#L72) |
| ECDSA-P-384 | [authentik/enterprise/public.pem:1](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/enterprise/public.pem#L1) |
| ECDSA-P-384-SHA-384 | [authentik/enterprise/public.pem:1](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/enterprise/public.pem#L1)<br>[authentik/enterprise/license.py:127](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/enterprise/license.py#L127) |
| ECDSA-P-521-SHA-512 | [authentik/enterprise/license.py:127](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/enterprise/license.py#L127) |
| Ed25519 | [authentik/crypto/builder.py:27](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/crypto/builder.py#L27)<br>[authentik/crypto/builder.py:81](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/crypto/builder.py#L81)<br>[internal/outpost/rac/ssh.go:34](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/internal/outpost/rac/ssh.go#L34) |
| Ed448 | [authentik/crypto/builder.py:28](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/crypto/builder.py#L28)<br>[authentik/crypto/builder.py:83](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/crypto/builder.py#L83) |
| HMAC-MD5 | [internal/outpost/radius/request.go:51](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/internal/outpost/radius/request.go#L51)<br>[internal/outpost/radius/request.go:67](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/internal/outpost/radius/request.go#L67) |
| HMAC-SHA-1 | [authentik/stages/authenticator/oath.py:36](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/stages/authenticator/oath.py#L36) |
| HMAC-SHA-256 | [authentik/admin/files/backends/file.py:88](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/admin/files/backends/file.py#L88)<br>[authentik/admin/files/backends/file.py:96](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/admin/files/backends/file.py#L96)<br>[authentik/core/user_switching.py:54](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/core/user_switching.py#L54)<br>and 11 more |
| HMAC-SHA-512 | [authentik/endpoints/connectors/agent/stage.py:65](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/endpoints/connectors/agent/stage.py#L65)<br>[authentik/endpoints/connectors/agent/stage.py:68](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/endpoints/connectors/agent/stage.py#L68) |
| MD5 | [authentik/crypto/migrations/0006_certificatekeypair_cert_expiry_and_more.py:49](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/crypto/migrations/0006_certificatekeypair_cert_expiry_and_more.py#L49)<br>[authentik/crypto/models.py:131](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/crypto/models.py#L131)<br>[authentik/lib/avatars.py:64](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/lib/avatars.py#L64)<br>and 2 more |
| ML-DSA-44 | [authentik/crypto/builder.py:29](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/crypto/builder.py#L29)<br>[authentik/crypto/builder.py:85](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/crypto/builder.py#L85)<br>[authentik/lib/jwt_mldsa.py:33](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/lib/jwt_mldsa.py#L33)<br>and 2 more |
| ML-DSA-65 | [authentik/crypto/builder.py:30](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/crypto/builder.py#L30)<br>[authentik/crypto/builder.py:87](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/crypto/builder.py#L87)<br>[authentik/lib/jwt_mldsa.py:44](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/lib/jwt_mldsa.py#L44)<br>and 1 more |
| ML-DSA-87 | [authentik/crypto/builder.py:31](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/crypto/builder.py#L31)<br>[authentik/crypto/builder.py:89](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/crypto/builder.py#L89)<br>[authentik/lib/jwt_mldsa.py:45](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/lib/jwt_mldsa.py#L45)<br>and 1 more |
| ML-KEM-768 | [internal/utils/tls.go:14](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/internal/utils/tls.go#L14) |
| RSA-2048 | [authentik/stages/authenticator_webauthn/mds/blob.jwt:1](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/stages/authenticator_webauthn/mds/blob.jwt#L1)<br>[authentik/stages/authenticator_webauthn/mds/root-r3.crt](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/stages/authenticator_webauthn/mds/root-r3.crt)<br>[internal/crypto/generate.go:18](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/internal/crypto/generate.go#L18) |
| RSA-4096 | [authentik/stages/authenticator_webauthn/mds/blob.jwt:1](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/stages/authenticator_webauthn/mds/blob.jwt#L1)<br>[authentik/crypto/builder.py:77](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/crypto/builder.py#L77) |
| RSA-OAEP-SHA-256 | [authentik/providers/oauth2/models.py:568](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/providers/oauth2/models.py#L568) |
| RSA-PKCS1-1.5-SHA-256 | [authentik/stages/authenticator_webauthn/mds/blob.jwt:1](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/stages/authenticator_webauthn/mds/blob.jwt#L1)<br>[packages/ak-common/src/tls/self_signed.rs:14](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/packages/ak-common/src/tls/self_signed.rs#L14)<br>[src/outpost/proxy/token.rs:108](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/src/outpost/proxy/token.rs#L108) |
| RSA-PKCS1-1.5-SHA-256-2048 | [authentik/stages/authenticator_webauthn/mds/root-r3.crt](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/stages/authenticator_webauthn/mds/root-r3.crt) |
| RSA-PKCS1-1.5-SHA-384 | [authentik/stages/authenticator_webauthn/mds/blob.jwt:1](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/stages/authenticator_webauthn/mds/blob.jwt#L1) |
| SHA-1 | [authentik/crypto/signals.py:36](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/crypto/signals.py#L36)<br>[authentik/enterprise/policies/unique_password/models.py:141](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/enterprise/policies/unique_password/models.py#L141)<br>[authentik/enterprise/stages/mtls/stage.py:187](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/enterprise/stages/mtls/stage.py#L187)<br>and 2 more |
| SHA-256 | [authentik/admin/files/backends/file.py:94](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/admin/files/backends/file.py#L94)<br>[authentik/core/models.py:622](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/core/models.py#L622)<br>[authentik/crypto/builder.py:137](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/crypto/builder.py#L137)<br>and 40 more |
| SHA-384 | [authentik/providers/oauth2/models.py:210](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/providers/oauth2/models.py#L210) |
| SHA-512 | [authentik/blueprints/v1/hash.py:47](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/blueprints/v1/hash.py#L47)<br>[authentik/blueprints/v1/hash.py:76](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/blueprints/v1/hash.py#L76)<br>[authentik/crypto/models.py:124](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/crypto/models.py#L124)<br>and 5 more |
| SHAKE256 | [authentik/providers/oauth2/models.py:212](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/providers/oauth2/models.py#L212)<br>[authentik/providers/oauth2/models.py:236](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/providers/oauth2/models.py#L236) |
| x25519 | [internal/utils/tls.go:15](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/internal/utils/tls.go#L15) |
| X25519MLKEM768 | [internal/utils/tls.go:14](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/internal/utils/tls.go#L14) |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `jwt.encode` | [authentik/endpoints/connectors/agent/auth.py:84](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/endpoints/connectors/agent/auth.py#L84) |
| `jwt.decode` | [authentik/endpoints/connectors/agent/auth.py:140](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/endpoints/connectors/agent/auth.py#L140) |
| `jwt.decode` | [authentik/endpoints/connectors/agent/stage.py:48](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/endpoints/connectors/agent/stage.py#L48) |
| `jwt.encode` | [authentik/endpoints/connectors/agent/stage.py:125](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/endpoints/connectors/agent/stage.py#L125) |
| `jwt.decode` | [authentik/enterprise/endpoints/connectors/agent/views/apple_token.py:150](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/enterprise/endpoints/connectors/agent/views/apple_token.py#L150) |
| `jwt.encode` | [authentik/enterprise/endpoints/connectors/agent/views/apple_token.py:216](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/enterprise/endpoints/connectors/agent/views/apple_token.py#L216) |
| `jwt.encode` | [authentik/enterprise/providers/ssf/models.py:217](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/enterprise/providers/ssf/models.py#L217) |
| `jwt.decode` | [authentik/providers/oauth2/dpop.py:182](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/providers/oauth2/dpop.py#L182) |
| `jwt.encode` | [authentik/providers/oauth2/models.py:556](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/providers/oauth2/models.py#L556) |
| `add_recipient` | [authentik/providers/oauth2/models.py:575](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/providers/oauth2/models.py#L575) |
| `jwt.decode` | [authentik/providers/oauth2/token/base_fed.py:99](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/providers/oauth2/token/base_fed.py#L99) |
| `jwt.decode` | [authentik/providers/oauth2/token/base_fed.py:133](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/providers/oauth2/token/base_fed.py#L133) |
| `jwt.decode` | [authentik/providers/oauth2/views/end_session.py:84](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/providers/oauth2/views/end_session.py#L84) |
| `jwt.decode` | [authentik/sources/oauth/types/oidc.py:63](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/sources/oauth/types/oidc.py#L63) |
| `Validation.new` | [src/outpost/proxy/token.rs:25](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/src/outpost/proxy/token.rs#L25) |
| `signature::UnparsedPublicKey::new` | [src/outpost/proxy/token.rs:169](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/src/outpost/proxy/token.rs#L169) |
| `Validation.new` | [src/server/static.rs:68](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/src/server/static.rs#L68) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | code | [authentik/outposts/controllers/k8s/base.py:245](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/authentik/outposts/controllers/k8s/base.py#L245)<br>[packages/ak-common/src/tls/client.rs:13](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/packages/ak-common/src/tls/client.rs#L13)<br>[packages/ak-common/src/tls/mod.rs:33](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/packages/ak-common/src/tls/mod.rs#L33)<br>and 5 more |
| TLS 1.2 and 1.3 | Go program | [internal/utils/tls.go:12](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/internal/utils/tls.go#L12) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| @noble/hashes | 1.4.0 | [pnpm-lock.yaml:2418](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/pnpm-lock.yaml#L2418) |
| @peculiar/x509 | 1.14.3 | [pnpm-lock.yaml:2714](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/pnpm-lock.yaml#L2714) |
| argon2-cffi | 25.1.0 | [pyproject.toml:9](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/pyproject.toml#L9)<br>[uv.lock:167](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/uv.lock#L167) |
| argon2-cffi-bindings | 26.1.0 | [uv.lock:179](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/uv.lock#L179) |
| aws-lc-fips-sys | 0.14.2 | [Cargo.lock:389](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.lock#L389) |
| aws-lc-rs | 1.19.0 | [Cargo.lock:404](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.lock#L404)<br>[Cargo.toml:25](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.toml#L25) |
| aws-lc-sys | 0.47.0 | [Cargo.lock:416](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.lock#L416) |
| bcrypt | 5.0.0 | [pyproject.toml:10](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/pyproject.toml#L10)<br>[uv.lock:672](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/uv.lock#L672) |
| chacha20 | 0.10.2 | [Cargo.lock:739](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.lock#L739) |
| github.com/golang-jwt/jwt | v5.3.1 | [go.mod:14](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/go.mod#L14) |
| golang.org/x/crypto | v0.59.0 | [go.mod:30](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/go.mod#L30) |
| hkdf | 0.12.4 | [Cargo.lock:1633](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.lock#L1633) |
| hkdf | 0.13.0 | [Cargo.lock:1642](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.lock#L1642) |
| hmac | 0.12.1 | [Cargo.lock:1651](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.lock#L1651) |
| hmac | 0.13.0 | [Cargo.lock:1660](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.lock#L1660) |
| jsonwebtoken | 11.1.0 | [Cargo.lock:2144](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.lock#L2144)<br>[Cargo.toml:61](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.toml#L61) |
| jwcrypto | 1.6.1 | [pyproject.toml:43](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/pyproject.toml#L43)<br>[uv.lock:2146](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/uv.lock#L2146) |
| md-5 | 0.11.0 | [Cargo.lock:2301](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.lock#L2301) |
| paramiko | 5.0.1 | [pyproject.toml:61](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/pyproject.toml#L61)<br>[uv.lock:3024](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/uv.lock#L3024) |
| pkijs | 3.4.0 | [pnpm-lock.yaml:6066](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/pnpm-lock.yaml#L6066) |
| pyca/cryptography | 50.0.2 | [pyproject.toml:14](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/pyproject.toml#L14)<br>[uv.lock:1063](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/uv.lock#L1063) |
| PyJWT | 2.15.1 | [pyproject.toml:65](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/pyproject.toml#L65)<br>[uv.lock:3335](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/uv.lock#L3335) |
| PyNaCl | 1.6.2 | [uv.lock:3349](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/uv.lock#L3349) |
| pyOpenSSL | 26.4.0 | [uv.lock:3384](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/uv.lock#L3384) |
| rcgen | 0.14.10 | [Cargo.lock:3211](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.lock#L3211)<br>[Cargo.toml:80](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.toml#L80) |
| ring | 0.17.14 | [Cargo.lock:3323](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.lock#L3323) |
| rustls | 0.23.46 | [Cargo.lock:3380](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.lock#L3380)<br>[Cargo.toml:100](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.toml#L100) |
| rustls-webpki | 0.103.16 | [Cargo.lock:3445](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.lock#L3445) |
| schannel | 0.1.29 | [Cargo.lock:3478](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.lock#L3478) |
| security-framework | 3.7.0 | [Cargo.lock:3499](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.lock#L3499) |
| security-framework-sys | 2.17.0 | [Cargo.lock:3512](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.lock#L3512) |
| selfsigned | 5.5.0 | [pnpm-lock.yaml:6867](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/pnpm-lock.yaml#L6867) |
| sha1 | 0.10.6 | [Cargo.lock:3740](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.lock#L3740) |
| sha1 | 0.11.0 | [Cargo.lock:3751](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.lock#L3751) |
| sha2 | 0.10.9 | [Cargo.lock:3762](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.lock#L3762) |
| sha2 | 0.11.0 | [Cargo.lock:3773](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/Cargo.lock#L3773) |
| xmlsec | 1.3.18 | [pyproject.toml:86](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/pyproject.toml#L86)<br>[uv.lock:4543](https://github.com/goauthentik/authentik/blob/c306447fdeff77b34c2600f70bc0c47d5edec516/uv.lock#L4543) |

See [about these files](../../../README.md#about-these-files).
