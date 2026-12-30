# Flux 2.10.2

The cryptography in the source of [Flux](https://github.com/fluxcd/flux2) 2.10.2, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[flux.cbom.json](flux.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests and the folder `.github`. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v2.10.2 https://github.com/fluxcd/flux2
npx qnsqy-cbom scan flux2 --target-name Flux --target-version 2.10.2 --output flux.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| HMAC-SHA-256 | [cmd/flux/trigger_receiver.go:221](https://github.com/fluxcd/flux2/blob/efb8df68d7ecc2ad693d86f8472d27f6b65236ac/cmd/flux/trigger_receiver.go#L221) |
| SHA-256 | [action/action.yml:160](https://github.com/fluxcd/flux2/blob/efb8df68d7ecc2ad693d86f8472d27f6b65236ac/action/action.yml#L160)<br>[action/action.yml:162](https://github.com/fluxcd/flux2/blob/efb8df68d7ecc2ad693d86f8472d27f6b65236ac/action/action.yml#L162)<br>[install/flux.sh:190](https://github.com/fluxcd/flux2/blob/efb8df68d7ecc2ad693d86f8472d27f6b65236ac/install/flux.sh#L190)<br>and 3 more |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| github.com/cloudflare/circl | v1.6.5 | [go.mod:112](https://github.com/fluxcd/flux2/blob/efb8df68d7ecc2ad693d86f8472d27f6b65236ac/go.mod#L112) |
| github.com/go-jose/go-jose | v4.1.6 | [go.mod:142](https://github.com/fluxcd/flux2/blob/efb8df68d7ecc2ad693d86f8472d27f6b65236ac/go.mod#L142) |
| github.com/golang-jwt/jwt | v5.3.1 | [go.mod:160](https://github.com/fluxcd/flux2/blob/efb8df68d7ecc2ad693d86f8472d27f6b65236ac/go.mod#L160) |
| github.com/ProtonMail/go-crypto | v1.5.2 | [go.mod:10](https://github.com/fluxcd/flux2/blob/efb8df68d7ecc2ad693d86f8472d27f6b65236ac/go.mod#L10) |
| golang.org/x/crypto | v0.58.0 | [go.mod:55](https://github.com/fluxcd/flux2/blob/efb8df68d7ecc2ad693d86f8472d27f6b65236ac/go.mod#L55) |

See [about these files](../../../README.md#about-these-files).
