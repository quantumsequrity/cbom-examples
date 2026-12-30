# Lego 5.10.3

The cryptography in the source of [Lego](https://github.com/go-acme/lego) 5.10.3, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[lego.cbom.json](lego.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v5.10.3 https://github.com/go-acme/lego
npx qnsqy-cbom scan lego --target-name Lego --target-version 5.10.3 --output lego.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| ECDSA-P-256 | [certcrypto/crypto_go126.go:60](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/certcrypto/crypto_go126.go#L60)<br>[certcrypto/crypto_go127.go:63](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/certcrypto/crypto_go127.go#L63) |
| ECDSA-P-256-SHA-256 | [acme/api/internal/secure/signer_go126.go:22](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/acme/api/internal/secure/signer_go126.go#L22)<br>[acme/api/internal/secure/signer_go127.go:24](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/acme/api/internal/secure/signer_go127.go#L24) |
| ECDSA-P-384 | [certcrypto/crypto_go126.go:62](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/certcrypto/crypto_go126.go#L62)<br>[certcrypto/crypto_go127.go:65](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/certcrypto/crypto_go127.go#L65) |
| ECDSA-P-384-SHA-384 | [acme/api/internal/secure/signer_go126.go:24](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/acme/api/internal/secure/signer_go126.go#L24)<br>[acme/api/internal/secure/signer_go127.go:26](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/acme/api/internal/secure/signer_go127.go#L26) |
| ECDSA-P-521-SHA-512 | [acme/api/internal/secure/signer_go127.go:28](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/acme/api/internal/secure/signer_go127.go#L28) |
| HMAC-SHA-1 | [providers/dns/constellix/internal/auth.go:89](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/providers/dns/constellix/internal/auth.go#L89)<br>[providers/dns/dnsmadeeasy/internal/client.go:176](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/providers/dns/dnsmadeeasy/internal/client.go#L176)<br>[providers/dns/internal/active24/internal/client.go:166](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/providers/dns/internal/active24/internal/client.go#L166)<br>and 1 more |
| HMAC-SHA-256 | [acme/api/internal/secure/signer.go:59](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/acme/api/internal/secure/signer.go#L59)<br>[providers/dns/dynadot/internal/signer.go:22](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/providers/dns/dynadot/internal/signer.go#L22)<br>[providers/dns/namesurfer/internal/client.go:222](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/providers/dns/namesurfer/internal/client.go#L222)<br>and 1 more |
| MD5 | [providers/dns/dns51/internal/client.go:204](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/providers/dns/dns51/internal/client.go#L204)<br>[providers/dns/gname/internal/client.go:139](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/providers/dns/gname/internal/client.go#L139)<br>[providers/dns/internal/westcn/internal/client.go:138](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/providers/dns/internal/westcn/internal/client.go#L138) |
| ML-DSA-44 | [acme/api/internal/secure/signer_go127.go:32](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/acme/api/internal/secure/signer_go127.go#L32)<br>[acme/api/internal/secure/signer_go127.go:33](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/acme/api/internal/secure/signer_go127.go#L33)<br>[certcrypto/crypto_go127.go:75](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/certcrypto/crypto_go127.go#L75)<br>and 1 more |
| ML-DSA-65 | [acme/api/internal/secure/signer_go127.go:34](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/acme/api/internal/secure/signer_go127.go#L34)<br>[acme/api/internal/secure/signer_go127.go:35](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/acme/api/internal/secure/signer_go127.go#L35)<br>[certcrypto/crypto_go127.go:77](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/certcrypto/crypto_go127.go#L77)<br>and 1 more |
| ML-DSA-87 | [acme/api/internal/secure/signer_go127.go:36](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/acme/api/internal/secure/signer_go127.go#L36)<br>[acme/api/internal/secure/signer_go127.go:37](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/acme/api/internal/secure/signer_go127.go#L37)<br>[certcrypto/crypto_go127.go:79](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/certcrypto/crypto_go127.go#L79)<br>and 1 more |
| RSA-2048 | [certcrypto/crypto_go126.go:64](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/certcrypto/crypto_go126.go#L64)<br>[certcrypto/crypto_go127.go:67](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/certcrypto/crypto_go127.go#L67) |
| RSA-3072 | [certcrypto/crypto_go126.go:66](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/certcrypto/crypto_go126.go#L66)<br>[certcrypto/crypto_go127.go:69](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/certcrypto/crypto_go127.go#L69) |
| RSA-4096 | [certcrypto/crypto_go126.go:68](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/certcrypto/crypto_go126.go#L68)<br>[certcrypto/crypto_go127.go:71](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/certcrypto/crypto_go127.go#L71) |
| RSA-8192 | [certcrypto/crypto_go126.go:70](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/certcrypto/crypto_go126.go#L70)<br>[certcrypto/crypto_go127.go:73](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/certcrypto/crypto_go127.go#L73) |
| RSA-PKCS1-1.5-SHA-256 | [acme/api/internal/secure/signer_go126.go:19](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/acme/api/internal/secure/signer_go126.go#L19)<br>[acme/api/internal/secure/signer_go127.go:20](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/acme/api/internal/secure/signer_go127.go#L20)<br>[providers/dns/hyperone/internal/token.go:43](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/providers/dns/hyperone/internal/token.go#L43) |
| SHA-1 | [providers/dns/nearlyfreespeech/internal/client.go:122](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/providers/dns/nearlyfreespeech/internal/client.go#L122)<br>[providers/dns/nearlyfreespeech/internal/client.go:132](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/providers/dns/nearlyfreespeech/internal/client.go#L132)<br>[providers/dns/wedos/internal/token.go:16](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/providers/dns/wedos/internal/token.go#L16) |
| SHA-256 | [challenge/dns01/dns_challenge.go:207](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/challenge/dns01/dns_challenge.go#L207)<br>[challenge/tlsalpn01/tls_alpn_challenge.go:101](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/challenge/tlsalpn01/tls_alpn_challenge.go#L101)<br>[cmd/internal/clock/renewclock.go:74](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/cmd/internal/clock/renewclock.go#L74) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| github.com/go-jose/go-jose | v4.1.9 | [go.mod:40](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/go.mod#L40) |
| github.com/golang-jwt/jwt | v4.5.2 | [go.mod:162](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/go.mod#L162) |
| github.com/golang-jwt/jwt | v5.3.1 | [go.mod:163](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/go.mod#L163) |
| github.com/tjfoc/gmsm | v1.4.1 | [go.mod:211](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/go.mod#L211) |
| github.com/youmark/pkcs8 | v0.0.0-20240726163527-a2c0da244d78 | [go.mod:95](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/go.mod#L95) |
| golang.org/x/crypto | v0.61.0 | [go.mod:98](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/go.mod#L98) |
| software.sslmate.com/src/go-pkcs12 | v0.7.4 | [go.mod:105](https://github.com/go-acme/lego/blob/5a36ab2498a81306e1b71e893fe0123c6216dccc/go.mod#L105) |

See [about these files](../../../README.md#about-these-files).
