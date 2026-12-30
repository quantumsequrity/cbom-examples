# Caddy 2.11.9

The cryptography in the source of [Caddy](https://github.com/caddyserver/caddy) 2.11.9, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[caddy.cbom.json](caddy.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v2.11.9 https://github.com/caddyserver/caddy
npx qnsqy-cbom scan caddy --target-name Caddy --target-version 2.11.9 --output caddy.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128-GCM | [modules/caddytls/ech.go:677](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/modules/caddytls/ech.go#L677) |
| AES-256-GCM | [modules/caddytls/ech.go:681](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/modules/caddytls/ech.go#L681) |
| Argon2id | [modules/caddyhttp/caddyauth/argon2id.go:67](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/modules/caddyhttp/caddyauth/argon2id.go#L67)<br>[modules/caddyhttp/caddyauth/argon2id.go:89](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/modules/caddyhttp/caddyauth/argon2id.go#L89) |
| bcrypt | [modules/caddyhttp/caddyauth/bcrypt.go:52](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/modules/caddyhttp/caddyauth/bcrypt.go#L52)<br>[modules/caddyhttp/caddyauth/bcrypt.go:69](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/modules/caddyhttp/caddyauth/bcrypt.go#L69) |
| ChaCha20-Poly1305 | [modules/caddytls/ech.go:685](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/modules/caddytls/ech.go#L685) |
| HKDF-SHA-256 | [modules/caddytls/ech.go:676](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/modules/caddytls/ech.go#L676)<br>[modules/caddytls/ech.go:680](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/modules/caddytls/ech.go#L680)<br>[modules/caddytls/ech.go:684](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/modules/caddytls/ech.go#L684) |
| HMAC-SHA-256 | [modules/caddyhttp/reverseproxy/selectionpolicies.go:798](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/modules/caddyhttp/reverseproxy/selectionpolicies.go#L798) |
| SHA-256 | [modules/caddyhttp/replacer.go:580](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/modules/caddyhttp/replacer.go#L580)<br>[modules/caddyhttp/replacer.go:590](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/modules/caddyhttp/replacer.go#L590)<br>[modules/logging/filters.go:80](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/modules/logging/filters.go#L80) |
| x25519 | [modules/caddytls/ech.go:656](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/modules/caddytls/ech.go#L656) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS 1.2 and 1.3 | Go program | [modules/caddytls/connpolicy.go:143](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/modules/caddytls/connpolicy.go#L143) |
| TLS 1.2 and 1.3 | Go program | [modules/caddytls/connpolicy.go:329](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/modules/caddytls/connpolicy.go#L329) |
| TLS 1.3 | Go program | [modules/caddytls/connpolicy.go:975](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/modules/caddytls/connpolicy.go#L975) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| filippo.io/edwards25519 | v1.2.0 | [go.mod:121](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/go.mod#L121) |
| github.com/cloudflare/circl | v1.6.5 | [go.mod:15](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/go.mod#L15) |
| github.com/go-jose/go-jose | v3.0.5 | [go.mod:69](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/go.mod#L69) |
| github.com/go-jose/go-jose | v4.1.6 | [go.mod:70](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/go.mod#L70) |
| github.com/google/go-tpm | v0.9.8 | [go.mod:72](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/go.mod#L72) |
| github.com/quic-go/quic-go | v0.63.0 | [go.mod:25](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/go.mod#L25) |
| github.com/smallstep/pkcs7 | v0.2.3 | [go.mod:89](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/go.mod#L89) |
| github.com/zeebo/blake3 | v0.2.4 | [go.mod:93](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/go.mod#L93) |
| go.step.sm/crypto | v0.91.0 | [go.mod:42](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/go.mod#L42) |
| golang.org/x/crypto | v0.57.0 | [go.mod:46](https://github.com/caddyserver/caddy/blob/0d98caea58f794f88e709b1bef2880996a471bca/go.mod#L46) |

See [about these files](../../../README.md#about-these-files).
