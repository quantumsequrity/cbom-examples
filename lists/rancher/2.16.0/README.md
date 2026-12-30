# Rancher 2.16.0

The cryptography in the source of [Rancher](https://github.com/rancher/rancher) 2.16.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[rancher.cbom.json](rancher.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, documentation and the folder `scripts`. The file has these places too, and also 1 public key, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch v2.16.0 https://github.com/rancher/rancher
npx qnsqy-cbom scan rancher --target-name Rancher --target-version 2.16.0 --output rancher.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| bcrypt | [pkg/auth/providers/local/pbkdf2/pbkdf2.go:49](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/auth/providers/local/pbkdf2/pbkdf2.go#L49)<br>[pkg/auth/providers/local/pbkdf2/pbkdf2.go:249](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/auth/providers/local/pbkdf2/pbkdf2.go#L249) |
| HMAC-SHA-256 | [pkg/auth/providers/saml/saml_client.go:688](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/auth/providers/saml/saml_client.go#L688)<br>[pkg/auth/providers/saml/saml_handlers.go:126](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/auth/providers/saml/saml_handlers.go#L126)<br>[pkg/auth/providers/saml/saml_handlers.go:171](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/auth/providers/saml/saml_handlers.go#L171) |
| HMAC-SHA-512 | [pkg/cacerts/handler.go:80](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/cacerts/handler.go#L80) |
| MD5 | [pkg/api/norman/store/ingress/store.go:210](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/api/norman/store/ingress/store.go#L210)<br>[pkg/controllers/management/drivers/base_driver.go:316](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/controllers/management/drivers/base_driver.go#L316)<br>[pkg/httpproxy/signer_digest.go:117](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/httpproxy/signer_digest.go#L117)<br>and 2 more |
| PBKDF2-SHA3-512 | [pkg/auth/providers/local/pbkdf2/pbkdf2.go:305](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/auth/providers/local/pbkdf2/pbkdf2.go#L305) |
| RSA-2048 | [pkg/ext/certs.go:48](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/ext/certs.go#L48)<br>[pkg/ext/certs.go:81](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/ext/certs.go#L81) |
| RSA-3072 | [pkg/oidc/provider/jwks.go:83](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/oidc/provider/jwks.go#L83) |
| RSA-4096 | [rancher-rpm-pkgs.key:1](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/rancher-rpm-pkgs.key#L1) |
| RSA-OAEP-SHA-256 | [pkg/auth/providers/saml/saml_client.go:597](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/auth/providers/saml/saml_client.go#L597) |
| RSA-PKCS1-1.5 | [pkg/oidc/provider/token.go:234](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/oidc/provider/token.go#L234)<br>[pkg/oidc/provider/userinfo.go:59](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/oidc/provider/userinfo.go#L59) |
| RSA-PKCS1-1.5-SHA-256 | [pkg/auth/providers/githubapp/github_data.go:289](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/auth/providers/githubapp/github_data.go#L289)<br>[pkg/auth/requests/authenticate.go:410](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/auth/requests/authenticate.go#L410)<br>[pkg/oidc/provider/token.go:400](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/oidc/provider/token.go#L400)<br>and 2 more |
| scrypt | [pkg/auth/tokens/hashers/scrypt.go:35](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/auth/tokens/hashers/scrypt.go#L35)<br>[pkg/auth/tokens/hashers/scrypt.go:68](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/auth/tokens/hashers/scrypt.go#L68)<br>[pkg/controllers/managementuser/clusterauthtoken/common/crypto.go:30](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/controllers/managementuser/clusterauthtoken/common/crypto.go#L30)<br>and 1 more |
| SHA-1 | [pkg/cert/cert.go:121](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/cert/cert.go#L121)<br>[pkg/controllers/management/drivers/base_driver.go:318](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/controllers/management/drivers/base_driver.go#L318) |
| SHA-256 | [cmd/agent/entrypoint.go:145](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/cmd/agent/entrypoint.go#L145)<br>[package/Dockerfile:248](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/package/Dockerfile#L248)<br>[package/Dockerfile:261](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/package/Dockerfile#L261)<br>and 54 more |
| SHA-512 | [pkg/controllers/management/drivers/base_driver.go:322](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/controllers/management/drivers/base_driver.go#L322) |
| SHA3-512 | [pkg/auth/tokens/hashers/sha3.go:37](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/auth/tokens/hashers/sha3.go#L37)<br>[pkg/auth/tokens/hashers/sha3.go:84](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/auth/tokens/hashers/sha3.go#L84) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | Go program | [pkg/tls/config.go:63](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/pkg/tls/config.go#L63) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| github.com/cloudflare/circl | v1.6.3 | [go.mod:245](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/go.mod#L245) |
| github.com/go-jose/go-jose | v4.1.6 | [go.mod:276](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/go.mod#L276) |
| github.com/golang-jwt/jwt | v4.5.2 | [go.mod:295](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/go.mod#L295) |
| github.com/golang-jwt/jwt | v5.3.1 | [go.mod:93](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/go.mod#L93) |
| github.com/ProtonMail/go-crypto | v1.4.1 | [go.mod:217](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/go.mod#L217) |
| github.com/russellhaering/goxmldsig | v1.6.1 | [go.mod:148](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/go.mod#L148) |
| github.com/tjfoc/gmsm | v1.4.1 | [go.mod:379](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/go.mod#L379) |
| golang.org/x/crypto | v0.59.0 | [go.mod:157](https://github.com/rancher/rancher/blob/f8f1c1deec3b62634a6f68255858cfa7dc7f86c2/go.mod#L157) |

See [about these files](../../../README.md#about-these-files).
