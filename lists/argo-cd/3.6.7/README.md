# Argo CD 3.6.7

The cryptography in the source of [Argo CD](https://github.com/argoproj/argo-cd) 3.6.7, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[argo-cd.cbom.json](argo-cd.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, documentation and the folder `.github`. The file has these places too, and also 11 public keys, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch v3.6.7 https://github.com/argoproj/argo-cd
npx qnsqy-cbom scan argo-cd --target-name "Argo CD" --target-version 3.6.7 --output argo-cd.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES | [util/crypto/crypto.go:38](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/util/crypto/crypto.go#L38)<br>[util/crypto/crypto.go:53](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/util/crypto/crypto.go#L53) |
| AES-GCM | [util/crypto/crypto.go:42](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/util/crypto/crypto.go#L42)<br>[util/crypto/crypto.go:57](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/util/crypto/crypto.go#L57) |
| bcrypt | [cmd/argocd/commands/bcrypt.go:31](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/cmd/argocd/commands/bcrypt.go#L31)<br>[util/password/password.go:89](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/util/password/password.go#L89)<br>[util/password/password.go:98](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/util/password/password.go#L98) |
| EC-P-256 | [hack/generate-release-notes.sh:61](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/hack/generate-release-notes.sh#L61) |
| ECDSA-P-224 | [util/tls/tls.go:304](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/util/tls/tls.go#L304) |
| ECDSA-P-256 | [hack/ssh_known_hosts:2](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/hack/ssh_known_hosts#L2)<br>[hack/ssh_known_hosts:5](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/hack/ssh_known_hosts#L5)<br>[hack/ssh_known_hosts:8](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/hack/ssh_known_hosts#L8)<br>and 70 more |
| ECDSA-P-384 | [util/tls/tls.go:308](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/util/tls/tls.go#L308) |
| ECDSA-P-521 | [util/tls/tls.go:310](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/util/tls/tls.go#L310) |
| Ed25519 | [hack/ssh_known_hosts:3](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/hack/ssh_known_hosts#L3)<br>[hack/ssh_known_hosts:6](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/hack/ssh_known_hosts#L6)<br>[hack/ssh_known_hosts:9](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/hack/ssh_known_hosts#L9)<br>and 69 more |
| HKDF-SHA-256 | [util/crypto/crypto.go:17](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/util/crypto/crypto.go#L17) |
| HMAC | [util/session/sessionmanager.go:271](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/util/session/sessionmanager.go#L271) |
| HMAC-SHA-256 | [util/session/sessionmanager.go:234](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/util/session/sessionmanager.go#L234)<br>[util/webhook/ghcr.go:123](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/util/webhook/ghcr.go#L123) |
| RSA | [util/tls/tls.go:302](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/util/tls/tls.go#L302) |
| RSA-2048 | [hack/ssh_known_hosts:16](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/hack/ssh_known_hosts#L16)<br>[hack/ssh_known_hosts:20](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/hack/ssh_known_hosts#L20)<br>[hack/ssh_known_hosts:21](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/hack/ssh_known_hosts#L21)<br>and 33 more |
| RSA-3072 | [hack/ssh_known_hosts:4](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/hack/ssh_known_hosts#L4)<br>[hack/ssh_known_hosts:7](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/hack/ssh_known_hosts#L7)<br>[hack/ssh_known_hosts:10](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/hack/ssh_known_hosts#L10)<br>and 57 more |
| scrypt | [util/crypto/crypto.go:27](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/util/crypto/crypto.go#L27) |
| SHA-256 | [Makefile:713](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/Makefile#L713)<br>[cmd/argocd/commands/cert.go:142](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/cmd/argocd/commands/cert.go#L142)<br>[cmd/argocd/commands/login.go:300](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/cmd/argocd/commands/login.go#L300)<br>and 16 more |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| @noble/hashes | 1.4.0 | [ui/pnpm-lock.yaml:1576](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/ui/pnpm-lock.yaml#L1576) |
| @noble/hashes | 1.8.0 | [ui/pnpm-lock.yaml:1580](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/ui/pnpm-lock.yaml#L1580) |
| @peculiar/x509 | 1.14.3 | [ui/pnpm-lock.yaml:1744](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/ui/pnpm-lock.yaml#L1744) |
| github.com/cloudflare/circl | v1.6.3 | [go.mod:185](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/go.mod#L185) |
| github.com/go-jose/go-jose | v3.0.5 | [go.mod:203](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/go.mod#L203) |
| github.com/go-jose/go-jose | v4.1.7 | [go.mod:48](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/go.mod#L48) |
| github.com/golang-jwt/jwt | v4.5.2 | [go.mod:225](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/go.mod#L225) |
| github.com/golang-jwt/jwt | v5.3.1 | [go.mod:57](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/go.mod#L57) |
| github.com/minio/blake2b-simd | v0.0.0-20160723061019-3f5f724cb5b1 | [go.mod:83](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/go.mod#L83) |
| github.com/nats-io/nkeys | v0.4.11 | [go.mod:262](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/go.mod#L262) |
| github.com/ProtonMail/go-crypto | v1.1.6 | [go.mod:167](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/go.mod#L167) |
| golang.org/x/crypto | v0.58.0 | [go.mod:112](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/go.mod#L112) |
| pkijs | 3.4.0 | [ui/pnpm-lock.yaml:4393](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/ui/pnpm-lock.yaml#L4393) |
| selfsigned | 5.5.0 | [ui/pnpm-lock.yaml:4796](https://github.com/argoproj/argo-cd/blob/803c55c4f03d8800ec228b9c24dd302c23df2ec1/ui/pnpm-lock.yaml#L4796) |

See [about these files](../../../README.md#about-these-files).
