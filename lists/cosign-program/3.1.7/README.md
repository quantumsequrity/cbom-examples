# Cosign 3.1.7

The cryptography in the released program `cosign-linux-amd64` of [Cosign](https://github.com/sigstore/cosign) (SHA-256 `51c91de4d1a42872db0067b48518175e8cb08f6c1d53c21bdc8cb1c552f53afe`), listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[cosign-program.cbom.json](cosign-program.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below name what was found inside, libraries included. Cosign may use only a part of it. The file also has `Unknown (CBC, block cipher not known)`, `Unknown (CFB, block cipher not known)`, `Unknown (CTR, block cipher not known)`, `Unknown (EAX, block cipher not known)` and `Unknown (XSalsa20-Poly1305)`, which the tables do not show.

Make it yourself:

```
curl -LO https://github.com/sigstore/cosign/releases/download/v3.1.7/cosign-linux-amd64
npx qnsqy-cbom scan cosign-linux-amd64 --target-name Cosign --target-version 3.1.7 --output cosign-program.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| 3DES-CBC | `cosign-linux-amd64` |
| AES-128-GCM | `cosign-linux-amd64` |
| AES-256-GCM | `cosign-linux-amd64` |
| AES-CBC | `cosign-linux-amd64` |
| AES-CTR | `cosign-linux-amd64` |
| AES-GCM | `cosign-linux-amd64` |
| AES-OCB | `cosign-linux-amd64` |
| Argon2id | `cosign-linux-amd64` |
| BLAKE2 | `cosign-linux-amd64` |
| BLAKE2b-256 | `cosign-linux-amd64` |
| BLAKE2b-384 | `cosign-linux-amd64` |
| BLAKE2b-512 | `cosign-linux-amd64` |
| BLAKE2s-256 | `cosign-linux-amd64` |
| CAST5 | `cosign-linux-amd64` |
| ChaCha20 | `cosign-linux-amd64` |
| ChaCha20-Poly1305 | `cosign-linux-amd64` |
| DSA | `cosign-linux-amd64` |
| ECDH | `cosign-linux-amd64` |
| ECDSA | `cosign-linux-amd64` |
| Ed25519 | `cosign-linux-amd64` |
| Ed448 | `cosign-linux-amd64` |
| ElGamal | `cosign-linux-amd64` |
| HKDF | `cosign-linux-amd64` |
| HMAC | `cosign-linux-amd64` |
| MD5 | `cosign-linux-amd64` |
| ML-DSA | `cosign-linux-amd64` |
| ML-DSA-65 | `cosign-linux-amd64` |
| ML-DSA-87 | `cosign-linux-amd64` |
| ML-KEM-1024 | `cosign-linux-amd64` |
| ML-KEM-768 | `cosign-linux-amd64` |
| PBKDF2 | `cosign-linux-amd64` |
| RC2-CBC | `cosign-linux-amd64` |
| RC4 | `cosign-linux-amd64` |
| RSA | `cosign-linux-amd64` |
| RSA-OAEP | `cosign-linux-amd64` |
| RSA-PKCS1-1.5 | `cosign-linux-amd64` |
| RSA-PSS | `cosign-linux-amd64` |
| scrypt | `cosign-linux-amd64` |
| SHA-1 | `cosign-linux-amd64` |
| SHA-224 | `cosign-linux-amd64` |
| SHA-256 | `cosign-linux-amd64` |
| SHA-384 | `cosign-linux-amd64` |
| SHA-512 | `cosign-linux-amd64` |
| SHA-512/224 | `cosign-linux-amd64` |
| SHA-512/256 | `cosign-linux-amd64` |
| SHA3-224 | `cosign-linux-amd64` |
| SHA3-256 | `cosign-linux-amd64` |
| SHA3-384 | `cosign-linux-amd64` |
| SHA3-512 | `cosign-linux-amd64` |
| SHAKE128 | `cosign-linux-amd64` |
| SHAKE256 | `cosign-linux-amd64` |
| SLH-DSA | `cosign-linux-amd64` |
| x25519 | `cosign-linux-amd64` |
| x448 | `cosign-linux-amd64` |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | program | `cosign-linux-amd64` |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| filippo.io/edwards25519 | v1.2.0 | `cosign-linux-amd64` |
| github.com/cloudflare/circl | v1.6.3 | `cosign-linux-amd64` |
| github.com/go-jose/go-jose | v4.1.9 | `cosign-linux-amd64` |
| github.com/golang-jwt/jwt | v5.3.1 | `cosign-linux-amd64` |
| github.com/lestrrat-go/jwx | v3.2.0 | `cosign-linux-amd64` |
| github.com/ProtonMail/go-crypto | v1.5.2 | `cosign-linux-amd64` |
| github.com/tjfoc/gmsm | v1.4.1 | `cosign-linux-amd64` |
| Go standard library | 1.27.3 | `cosign-linux-amd64` |
| golang.org/x/crypto | v0.61.0 | `cosign-linux-amd64` |

Of the modules in a Go program, this list names only libraries of cryptography, with a release of their own and one main version of each. The program itself names all of its modules: `go version -m FILE`.

See [about these files](../../../README.md#about-these-files).
