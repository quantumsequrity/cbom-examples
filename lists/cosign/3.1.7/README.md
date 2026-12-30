# Cosign 3.1.7

The cryptography in the source of [Cosign](https://github.com/sigstore/cosign) 3.1.7, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[cosign.cbom.json](cosign.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, documentation and the folder `.github`. The file has these places too, and also 1 public key, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch v3.1.7 https://github.com/sigstore/cosign
npx qnsqy-cbom scan cosign --target-name Cosign --target-version 3.1.7 --output cosign.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128-GCM | [internal/pkg/cosign/tsa/client/client.go:65](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/internal/pkg/cosign/tsa/client/client.go#L65) |
| AES-256-GCM | [internal/pkg/cosign/tsa/client/client.go:66](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/internal/pkg/cosign/tsa/client/client.go#L66) |
| ChaCha20-Poly1305 | [internal/pkg/cosign/tsa/client/client.go:67](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/internal/pkg/cosign/tsa/client/client.go#L67) |
| EC-P-256 | [release/release-cosign.pub:1](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/release/release-cosign.pub#L1) |
| ECDSA | [pkg/cosign/keys.go:113](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/pkg/cosign/keys.go#L113)<br>[pkg/cosign/pivkey/pivkey.go:184](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/pkg/cosign/pivkey/pivkey.go#L184)<br>[pkg/cosign/pkcs11key/pkcs11key.go:238](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/pkg/cosign/pkcs11key/pkcs11key.go#L238) |
| Ed25519 | [pkg/cosign/keys.go:121](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/pkg/cosign/keys.go#L121) |
| RSA | [pkg/cosign/keys.go:119](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/pkg/cosign/keys.go#L119) |
| RSA-PKCS1-1.5 | [pkg/cosign/pkcs11key/pkcs11key.go:243](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/pkg/cosign/pkcs11key/pkcs11key.go#L243) |
| RSA-PKCS1-1.5-SHA-256 | [pkg/cosign/pivkey/pivkey.go:189](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/pkg/cosign/pivkey/pivkey.go#L189) |
| SHA-256 | [cmd/cosign/cli/verify/verify_bundle.go:56](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/cmd/cosign/cli/verify/verify_bundle.go#L56)<br>[cmd/cosign/cli/verify/verify_bundle.go:112](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/cmd/cosign/cli/verify/verify_bundle.go#L112)<br>[internal/key/svkeypair.go:56](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/internal/key/svkeypair.go#L56)<br>and 6 more |
| SHA-512 | [pkg/blob/load.go:95](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/pkg/blob/load.go#L95) |
| x25519 | [pkg/cosign/git/github/github.go:187](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/pkg/cosign/git/github/github.go#L187) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS 1.3 | Go program | [internal/pkg/cosign/tsa/client/client.go:63](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/internal/pkg/cosign/tsa/client/client.go#L63) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| filippo.io/edwards25519 | v1.2.0 | [go.mod:78](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/go.mod#L78) |
| github.com/cloudflare/circl | v1.6.3 | [go.mod:139](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/go.mod#L139) |
| github.com/decred/dcrd/dcrec/secp256k1 | v4.4.1 | [go.mod:146](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/go.mod#L146) |
| github.com/digitorus/pkcs7 | v0.0.0-20260821105541-05f79448fa77 | [go.mod:147](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/go.mod#L147) |
| github.com/go-jose/go-jose | v4.1.9 | [go.mod:15](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/go.mod#L15) |
| github.com/golang-jwt/jwt | v4.5.2 | [go.mod:182](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/go.mod#L182) |
| github.com/golang-jwt/jwt | v5.3.1 | [go.mod:183](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/go.mod#L183) |
| github.com/jedisct1/go-minisign | v0.0.0-20230811132847-661be99b8267 | [go.mod:203](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/go.mod#L203) |
| github.com/lestrrat-go/jwx | v3.2.0 | [go.mod:213](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/go.mod#L213) |
| github.com/miekg/pkcs11 | v1.1.2 | [go.mod:28](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/go.mod#L28) |
| github.com/ProtonMail/go-crypto | v1.5.2 | [go.mod:99](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/go.mod#L99) |
| github.com/tink-crypto/tink-go | v2.9.0 | [go.mod:260](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/go.mod#L260) |
| github.com/tjfoc/gmsm | v1.4.1 | [go.mod:261](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/go.mod#L261) |
| github.com/youmark/pkcs8 | v0.0.0-20240726163527-a2c0da244d78 | [go.mod:270](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/go.mod#L270) |
| golang.org/x/crypto | v0.61.0 | [go.mod:55](https://github.com/sigstore/cosign/blob/b885999ed48e497e2d8992e9bb89a3b69eedf687/go.mod#L55) |

See [about these files](../../../README.md#about-these-files).
