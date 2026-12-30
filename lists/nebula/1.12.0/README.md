# Nebula 1.12.0

The cryptography in the source of [Nebula](https://github.com/slackhq/nebula) 1.12.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[nebula.cbom.json](nebula.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests and the folder `.github`. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v1.12.0 https://github.com/slackhq/nebula
npx qnsqy-cbom scan nebula --target-name Nebula --target-version 1.12.0 --output nebula.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES | [cert/crypto.go:59](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/cert/crypto.go#L59)<br>[cert/crypto.go:88](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/cert/crypto.go#L88) |
| AES-GCM | [cert/crypto.go:64](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/cert/crypto.go#L64)<br>[cert/crypto.go:93](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/cert/crypto.go#L93) |
| Argon2id | [cert/crypto.go:140](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/cert/crypto.go#L140) |
| ECDH-P-256 | [cert/cert_v1.go:151](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/cert/cert_v1.go#L151)<br>[cert/cert_v1.go:174](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/cert/cert_v1.go#L174)<br>[cert/cert_v2.go:190](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/cert/cert_v2.go#L190)<br>and 4 more |
| ECDSA | [cert/cert_v1.go:125](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/cert/cert_v1.go#L125)<br>[cert/cert_v2.go:164](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/cert/cert_v2.go#L164)<br>[cert/sign.go:67](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/cert/sign.go#L67) |
| ECDSA-P-256 | [cmd/nebula-cert/ca.go:282](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/cmd/nebula-cert/ca.go#L282) |
| Ed25519 | [cert/cert_v1.go:118](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/cert/cert_v1.go#L118)<br>[cert/cert_v2.go:157](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/cert/cert_v2.go#L157)<br>[cert/sign.go:54](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/cert/sign.go#L54)<br>and 1 more |
| MD5 | [overlay/tun_windows.go:420](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/overlay/tun_windows.go#L420) |
| SHA-256 | [cert/cert_v1.go:104](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/cert/cert_v1.go#L104)<br>[cert/cert_v1.go:124](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/cert/cert_v1.go#L124)<br>[cert/cert_v2.go:139](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/cert/cert_v2.go#L139)<br>and 3 more |
| x25519 | [cert/cert_v1.go:169](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/cert/cert_v1.go#L169)<br>[cert/cert_v2.go:208](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/cert/cert_v2.go#L208)<br>[cmd/nebula-cert/sign.go:445](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/cmd/nebula-cert/sign.go#L445) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| github.com/flynn/noise | v1.1.0 | [go.mod:12](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/go.mod#L12) |
| github.com/miekg/pkcs11 | v1.1.2 | [go.mod:18](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/go.mod#L18) |
| golang.org/x/crypto | v0.58.0 | [go.mod:27](https://github.com/slackhq/nebula/blob/fb4ef139cbb4af67d142c72083fb735f56460e50/go.mod#L27) |

See [about these files](../../../README.md#about-these-files).
