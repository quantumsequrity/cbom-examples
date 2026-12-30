# NetBird 0.86.1

The cryptography in the source of [NetBird](https://github.com/netbirdio/netbird) 0.86.1, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[netbird.cbom.json](netbird.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests and the folder `.github`. The file has these places too, and also 2 certificates, 2 public keys, `Unknown (PEM block ROOT PUBLIC KEY not read)` and `Unknown (XSalsa20-Poly1305)`, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch v0.86.1 https://github.com/netbirdio/netbird
npx qnsqy-cbom scan netbird --target-name NetBird --target-version 0.86.1 --output netbird.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES | [management/internals/modules/mcpapi/seal.go:54](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/management/internals/modules/mcpapi/seal.go#L54)<br>[util/crypt/crypt.go:29](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/util/crypt/crypt.go#L29) |
| AES-128-GCM | [infrastructure_files/getting-started.sh:1572](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/infrastructure_files/getting-started.sh#L1572)<br>[proxy/internal/acme/manager.go:321](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/proxy/internal/acme/manager.go#L321) |
| AES-256-GCM | [infrastructure_files/getting-started.sh:1572](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/infrastructure_files/getting-started.sh#L1572) |
| AES-GCM | [management/internals/modules/mcpapi/seal.go:58](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/management/internals/modules/mcpapi/seal.go#L58) |
| Argon2id | [shared/hash/argon2id/argon2id.go:39](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/shared/hash/argon2id/argon2id.go#L39)<br>[shared/hash/argon2id/argon2id.go:68](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/shared/hash/argon2id/argon2id.go#L68) |
| bcrypt | [idp/dex/provider.go:572](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/idp/dex/provider.go#L572)<br>[idp/dex/provider.go:721](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/idp/dex/provider.go#L721)<br>[idp/dex/provider.go:726](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/idp/dex/provider.go#L726)<br>and 2 more |
| BLAKE2 | [shared/sshauth/userhash.go:15](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/shared/sshauth/userhash.go#L15) |
| BLAKE2s-256 | [client/internal/updater/reposign/artifact.go:33](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/client/internal/updater/reposign/artifact.go#L33) |
| ECDHE | [infrastructure_files/getting-started.sh:1572](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/infrastructure_files/getting-started.sh#L1572)<br>[proxy/internal/acme/manager.go:321](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/proxy/internal/acme/manager.go#L321) |
| ECDSA | [infrastructure_files/getting-started.sh:1572](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/infrastructure_files/getting-started.sh#L1572)<br>[proxy/internal/acme/manager.go:321](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/proxy/internal/acme/manager.go#L321)<br>[shared/management/certposture/proof.go:128](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/shared/management/certposture/proof.go#L128)<br>and 1 more |
| ECDSA-P-256 | [client/ssh/ssh.go:43](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/client/ssh/ssh.go#L43) |
| ECDSA-P-384 | [util/embeddedroots/isrg-root-x2.pem:1](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/util/embeddedroots/isrg-root-x2.pem#L1) |
| ECDSA-P-384-SHA-384 | [util/embeddedroots/isrg-root-x2.pem:1](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/util/embeddedroots/isrg-root-x2.pem#L1) |
| Ed25519 | [client/internal/profilemanager/config.go:550](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/client/internal/profilemanager/config.go#L550)<br>[client/internal/profilemanager/config.go:1299](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/client/internal/profilemanager/config.go#L1299)<br>[client/internal/updater/reposign/artifact.go:66](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/client/internal/updater/reposign/artifact.go#L66)<br>and 16 more |
| EdDSA | [management/internals/modules/reverseproxy/sessionkey/sessionkey.go:85](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/management/internals/modules/reverseproxy/sessionkey/sessionkey.go#L85) |
| HKDF-SHA-256 | [client/internal/pqkem/datapath_auth.go:20](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/client/internal/pqkem/datapath_auth.go#L20)<br>[client/internal/pqkem/kem.go:185](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/client/internal/pqkem/kem.go#L185)<br>[management/internals/modules/mcpapi/seal.go:50](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/management/internals/modules/mcpapi/seal.go#L50) |
| HMAC | [shared/relay/auth/hmac/token.go:76](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/shared/relay/auth/hmac/token.go#L76)<br>[shared/relay/auth/hmac/v2/generator.go:36](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/shared/relay/auth/hmac/v2/generator.go#L36)<br>[shared/relay/auth/hmac/v2/validator.go:41](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/shared/relay/auth/hmac/v2/validator.go#L41) |
| HMAC-SHA-256 | [client/internal/pqkem/datapath_auth.go:29](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/client/internal/pqkem/datapath_auth.go#L29)<br>[client/internal/pqkem/datapath_auth.go:42](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/client/internal/pqkem/datapath_auth.go#L42)<br>[client/vnc/server/agent_handshake.go:63](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/client/vnc/server/agent_handshake.go#L63)<br>and 3 more |
| ML-KEM-1024 | [client/internal/pqkem/kem.go:75](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/client/internal/pqkem/kem.go#L75)<br>[client/internal/pqkem/kem.go:124](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/client/internal/pqkem/kem.go#L124) |
| RSA-2048 | [client/ssh/ssh.go:45](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/client/ssh/ssh.go#L45)<br>[shared/relay/tls/server_dev.go:34](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/shared/relay/tls/server_dev.go#L34) |
| RSA-4096 | [util/embeddedroots/isrg-root-x1.pem:1](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/util/embeddedroots/isrg-root-x1.pem#L1) |
| RSA-PKCS1-1.5 | [infrastructure_files/getting-started.sh:1572](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/infrastructure_files/getting-started.sh#L1572) |
| RSA-PKCS1-1.5-SHA-256-4096 | [util/embeddedroots/isrg-root-x1.pem:1](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/util/embeddedroots/isrg-root-x1.pem#L1) |
| RSA-PSS-SHA-256 | [shared/management/certposture/proof.go:134](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/shared/management/certposture/proof.go#L134) |
| SHA-1 | [management/internals/shared/grpc/token_mgr.go:142](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/management/internals/shared/grpc/token_mgr.go#L142)<br>[management/internals/shared/grpc/token_mgr.go:293](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/management/internals/shared/grpc/token_mgr.go#L293) |
| SHA-256 | [client/firewall/manager/set.go:46](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/client/firewall/manager/set.go#L46)<br>[client/firewall/manager/set.go:64](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/client/firewall/manager/set.go#L64)<br>[client/internal/acl/id/id.go:30](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/client/internal/acl/id/id.go#L30)<br>and 49 more |
| SHA-384 | [shared/management/certposture/proof.go:59](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/shared/management/certposture/proof.go#L59)<br>[shared/management/certposture/proof.go:130](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/shared/management/certposture/proof.go#L130) |
| x25519 | [client/internal/pqkem/kem.go:71](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/client/internal/pqkem/kem.go#L71)<br>[client/internal/pqkem/kem.go:104](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/client/internal/pqkem/kem.go#L104)<br>[client/internal/pqkem/kem.go:130](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/client/internal/pqkem/kem.go#L130)<br>and 2 more |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `cipher.NewGCM` | [util/crypt/crypt.go:44](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/util/crypt/crypt.go#L44) |
| `cipher.NewGCM` | [util/crypt/crypt.go:70](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/util/crypt/crypt.go#L70) |
| `cipher.NewCBCEncrypter` | [util/crypt/legacy.go:20](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/util/crypt/legacy.go#L20) |
| `cipher.NewCBCDecrypter` | [util/crypt/legacy.go:33](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/util/crypt/legacy.go#L33) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | Go program | [proxy/internal/acme/manager.go:321](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/proxy/internal/acme/manager.go#L321) |
| TLS 1.2 | Go program | [client/wasm/internal/rdp/cert_validation.go:114](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/client/wasm/internal/rdp/cert_validation.go#L114) |
| TLS 1.2 and 1.3 | Go program | [client/internal/debug/upload.go:49](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/client/internal/debug/upload.go#L49) |
| TLS 1.2 and 1.3 | Go program | [client/wasm/internal/rdp/cert_validation.go:117](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/client/wasm/internal/rdp/cert_validation.go#L117) |
| TLS 1.2 and 1.3 | nginx | [infrastructure_files/getting-started.sh:1570](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/infrastructure_files/getting-started.sh#L1570) |
| TLS 1.3 | Go program | [shared/relay/tls/version.go:42](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/shared/relay/tls/version.go#L42) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| filippo.io/edwards25519 | v1.1.1 | [go.mod:169](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/go.mod#L169) |
| github.com/cloudflare/circl | another module stands in for it | [go.mod:12](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/go.mod#L12) |
| github.com/flynn/noise | v1.1.0 | [go.mod:56](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/go.mod#L56) |
| github.com/gliderlabs/ssh | v0.3.9-0.20250127223818-909fa952d4e4 | [go.mod:58](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/go.mod#L58) |
| github.com/go-jose/go-jose | v4.1.4 | [go.mod:59](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/go.mod#L59) |
| github.com/golang-jwt/jwt | v4.5.2 | [go.mod:246](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/go.mod#L246) |
| github.com/golang-jwt/jwt | v5.3.1 | [go.mod:65](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/go.mod#L65) |
| github.com/google/go-tpm | v0.9.8 | [go.mod:67](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/go.mod#L67) |
| github.com/pion/dtls | v3.0.9 | [go.mod:323](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/go.mod#L323) |
| github.com/ProtonMail/go-crypto | v1.3.0 | [go.mod:178](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/go.mod#L178) |
| github.com/quic-go/quic-go | v0.64.0 | [go.mod:113](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/go.mod#L113) |
| github.com/russellhaering/goxmldsig | v1.6.0 | [go.mod:333](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/go.mod#L333) |
| github.com/zeebo/blake3 | v0.2.3 | [go.mod:353](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/go.mod#L353) |
| golang.org/x/crypto | v0.57.0 | [go.mod:24](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/go.mod#L24) |
| gopkg.in/square/go-jose.v2 | v2.6.0 | [go.mod:367](https://github.com/netbirdio/netbird/blob/dbbf6a730b75af45b6b62b0805b5ed6b14f14048/go.mod#L367) |

See [about these files](../../../README.md#about-these-files).
