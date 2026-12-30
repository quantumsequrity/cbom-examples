# Headscale 0.29.9

The cryptography in the source of [Headscale](https://github.com/juanfont/headscale) 0.29.9, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[headscale.cbom.json](headscale.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v0.29.9 https://github.com/juanfont/headscale
npx qnsqy-cbom scan headscale --target-name Headscale --target-version 0.29.9 --output headscale.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| bcrypt | [hscontrol/db/api_key.go:69](https://github.com/juanfont/headscale/blob/22e4ee9a40b2d2a2ed2c189c10465fbf2b197323/hscontrol/db/api_key.go#L69)<br>[hscontrol/db/api_key.go:268](https://github.com/juanfont/headscale/blob/22e4ee9a40b2d2a2ed2c189c10465fbf2b197323/hscontrol/db/api_key.go#L268)<br>[hscontrol/db/api_key.go:297](https://github.com/juanfont/headscale/blob/22e4ee9a40b2d2a2ed2c189c10465fbf2b197323/hscontrol/db/api_key.go#L297)<br>and 2 more |
| SHA-256 | [cmd/vendorhash/main.go:151](https://github.com/juanfont/headscale/blob/22e4ee9a40b2d2a2ed2c189c10465fbf2b197323/cmd/vendorhash/main.go#L151)<br>[hscontrol/dns/extrarecords.go:250](https://github.com/juanfont/headscale/blob/22e4ee9a40b2d2a2ed2c189c10465fbf2b197323/hscontrol/dns/extrarecords.go#L250) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS 1.2 and 1.3 | Go program | [hscontrol/app.go:1116](https://github.com/juanfont/headscale/blob/22e4ee9a40b2d2a2ed2c189c10465fbf2b197323/hscontrol/app.go#L1116) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| filippo.io/edwards25519 | v1.2.0 | [go.mod:86](https://github.com/juanfont/headscale/blob/22e4ee9a40b2d2a2ed2c189c10465fbf2b197323/go.mod#L86) |
| github.com/go-jose/go-jose | v4.1.8 | [go.mod:136](https://github.com/juanfont/headscale/blob/22e4ee9a40b2d2a2ed2c189c10465fbf2b197323/go.mod#L136) |
| github.com/golang-jwt/jwt | v5.3.1 | [go.mod:142](https://github.com/juanfont/headscale/blob/22e4ee9a40b2d2a2ed2c189c10465fbf2b197323/go.mod#L142) |
| golang.org/x/crypto | v0.62.0 | [go.mod:63](https://github.com/juanfont/headscale/blob/22e4ee9a40b2d2a2ed2c189c10465fbf2b197323/go.mod#L63) |
| software.sslmate.com/src/go-pkcs12 | v0.7.3 | [go.mod:249](https://github.com/juanfont/headscale/blob/22e4ee9a40b2d2a2ed2c189c10465fbf2b197323/go.mod#L249) |

See [about these files](../../../README.md#about-these-files).
