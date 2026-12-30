# SOPS 3.13.3

The cryptography in the source of [SOPS](https://github.com/getsops/sops) 3.13.3, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[sops.cbom.json](sops.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, examples and the folder `.github`. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v3.13.3 https://github.com/getsops/sops
npx qnsqy-cbom scan sops --target-name SOPS --target-version 3.13.3 --output sops.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES | [aes/cipher.go:88](https://github.com/getsops/sops/blob/26e2f4784ca61353082c32dbd987c25eda086dc9/aes/cipher.go#L88)<br>[aes/cipher.go:145](https://github.com/getsops/sops/blob/26e2f4784ca61353082c32dbd987c25eda086dc9/aes/cipher.go#L145) |
| AES-GCM | [aes/cipher.go:93](https://github.com/getsops/sops/blob/26e2f4784ca61353082c32dbd987c25eda086dc9/aes/cipher.go#L93)<br>[aes/cipher.go:159](https://github.com/getsops/sops/blob/26e2f4784ca61353082c32dbd987c25eda086dc9/aes/cipher.go#L159) |
| SHA-256 | [age/encrypted_keys.go:135](https://github.com/getsops/sops/blob/26e2f4784ca61353082c32dbd987c25eda086dc9/age/encrypted_keys.go#L135)<br>[cmd/sops/edit.go:308](https://github.com/getsops/sops/blob/26e2f4784ca61353082c32dbd987c25eda086dc9/cmd/sops/edit.go#L308) |
| SHA-512 | [sops.go:527](https://github.com/getsops/sops/blob/26e2f4784ca61353082c32dbd987c25eda086dc9/sops.go#L527)<br>[sops.go:592](https://github.com/getsops/sops/blob/26e2f4784ca61353082c32dbd987c25eda086dc9/sops.go#L592) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| filippo.io/age | v1.3.1 | [go.mod:8](https://github.com/getsops/sops/blob/26e2f4784ca61353082c32dbd987c25eda086dc9/go.mod#L8) |
| filippo.io/edwards25519 | v1.2.0 | [go.mod:61](https://github.com/getsops/sops/blob/26e2f4784ca61353082c32dbd987c25eda086dc9/go.mod#L61) |
| filippo.io/hpke | v0.4.0 | [go.mod:62](https://github.com/getsops/sops/blob/26e2f4784ca61353082c32dbd987c25eda086dc9/go.mod#L62) |
| github.com/cloudflare/circl | v1.6.4 | [go.mod:87](https://github.com/getsops/sops/blob/26e2f4784ca61353082c32dbd987c25eda086dc9/go.mod#L87) |
| github.com/go-jose/go-jose | v4.1.4 | [go.mod:101](https://github.com/getsops/sops/blob/26e2f4784ca61353082c32dbd987c25eda086dc9/go.mod#L101) |
| github.com/golang-jwt/jwt | v5.3.1 | [go.mod:105](https://github.com/getsops/sops/blob/26e2f4784ca61353082c32dbd987c25eda086dc9/go.mod#L105) |
| github.com/ProtonMail/go-crypto | v1.4.1 | [go.mod:12](https://github.com/getsops/sops/blob/26e2f4784ca61353082c32dbd987c25eda086dc9/go.mod#L12) |
| github.com/tjfoc/gmsm | v1.4.1 | [go.mod:139](https://github.com/getsops/sops/blob/26e2f4784ca61353082c32dbd987c25eda086dc9/go.mod#L139) |
| golang.org/x/crypto | v0.54.0 | [go.mod:39](https://github.com/getsops/sops/blob/26e2f4784ca61353082c32dbd987c25eda086dc9/go.mod#L39) |

See [about these files](../../../README.md#about-these-files).
