# CoreDNS 1.15.0

The cryptography in the source of [CoreDNS](https://github.com/coredns/coredns) 1.15.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[coredns.cbom.json](coredns.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests and the folder `.github`. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v1.15.0 https://github.com/coredns/coredns
npx qnsqy-cbom scan coredns --target-name CoreDNS --target-version 1.15.0 --output coredns.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| MD5 | [plugin/loadbalance/weighted.go:248](https://github.com/coredns/coredns/blob/a6fde3fe339c6ec848447e11cc9796be8c97b4e0/plugin/loadbalance/weighted.go#L248) |
| SHA-256 | [Makefile.release:112](https://github.com/coredns/coredns/blob/a6fde3fe339c6ec848447e11cc9796be8c97b4e0/Makefile.release#L112) |
| SHA-512 | [plugin/reload/reload.go:98](https://github.com/coredns/coredns/blob/a6fde3fe339c6ec848447e11cc9796be8c97b4e0/plugin/reload/reload.go#L98)<br>[plugin/reload/reload.go:119](https://github.com/coredns/coredns/blob/a6fde3fe339c6ec848447e11cc9796be8c97b4e0/plugin/reload/reload.go#L119) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS 1.2 and 1.3 | Go program | [plugin/pkg/tls/tls.go:15](https://github.com/coredns/coredns/blob/a6fde3fe339c6ec848447e11cc9796be8c97b4e0/plugin/pkg/tls/tls.go#L15) |
| TLS 1.2 and 1.3 | Go program | [plugin/tls/acme.go:289](https://github.com/coredns/coredns/blob/a6fde3fe339c6ec848447e11cc9796be8c97b4e0/plugin/tls/acme.go#L289) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| github.com/go-jose/go-jose | v4.1.4 | [go.mod:116](https://github.com/coredns/coredns/blob/a6fde3fe339c6ec848447e11cc9796be8c97b4e0/go.mod#L116) |
| github.com/golang-jwt/jwt | v4.5.2 | [go.mod:133](https://github.com/coredns/coredns/blob/a6fde3fe339c6ec848447e11cc9796be8c97b4e0/go.mod#L133) |
| github.com/golang-jwt/jwt | v5.3.1 | [go.mod:134](https://github.com/coredns/coredns/blob/a6fde3fe339c6ec848447e11cc9796be8c97b4e0/go.mod#L134) |
| github.com/quic-go/quic-go | v0.64.1 | [go.mod:35](https://github.com/coredns/coredns/blob/a6fde3fe339c6ec848447e11cc9796be8c97b4e0/go.mod#L35) |
| github.com/zeebo/blake3 | v0.2.4 | [go.mod:188](https://github.com/coredns/coredns/blob/a6fde3fe339c6ec848447e11cc9796be8c97b4e0/go.mod#L188) |
| golang.org/x/crypto | v0.57.0 | [go.mod:41](https://github.com/coredns/coredns/blob/a6fde3fe339c6ec848447e11cc9796be8c97b4e0/go.mod#L41) |

See [about these files](../../../README.md#about-these-files).
