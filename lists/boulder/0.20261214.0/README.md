# Boulder 0.20261214.0

The cryptography in the source of [Boulder](https://github.com/letsencrypt/boulder) 0.20261214.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[boulder.cbom.json](boulder.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests and the folder `.github`. The file has these places too, and also 8 public keys, which the tables do not show. The scan did not read `vendor`.

Make it yourself:

```
git clone --depth 1 --branch v0.20261214.0 https://github.com/letsencrypt/boulder
npx qnsqy-cbom scan boulder --ignore '**/vendor/**' --target-name Boulder --target-version 0.20261214.0 --output boulder.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES | [nonce/nonce.go:128](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/nonce/nonce.go#L128) |
| AES-GCM | [nonce/nonce.go:132](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/nonce/nonce.go#L132) |
| ECDH-P-256 | [linter/lints/cpcps/lint_subscriber_server_certificate.go:265](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/linter/lints/cpcps/lint_subscriber_server_certificate.go#L265) |
| ECDH-P-384 | [linter/lints/cpcps/lint_cross_certified_subordinate_ca_certificate.go:189](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/linter/lints/cpcps/lint_cross_certified_subordinate_ca_certificate.go#L189)<br>[linter/lints/cpcps/lint_root_ca_certificate.go:169](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/linter/lints/cpcps/lint_root_ca_certificate.go#L169)<br>[linter/lints/cpcps/lint_subscriber_server_certificate.go:268](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/linter/lints/cpcps/lint_subscriber_server_certificate.go#L268)<br>and 1 more |
| ECDH-P-521 | [linter/lints/cpcps/lint_subscriber_server_certificate.go:271](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/linter/lints/cpcps/lint_subscriber_server_certificate.go#L271) |
| ECDSA | [linter/linter.go:210](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/linter/linter.go#L210)<br>[privatekey/privatekey.go:49](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/privatekey/privatekey.go#L49)<br>[privatekey/privatekey.go:54](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/privatekey/privatekey.go#L54)<br>and 1 more |
| ECDSA-P-256-SHA-256 | [wfe2/verify.go:48](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/wfe2/verify.go#L48)<br>[wfe2/verify.go:75](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/wfe2/verify.go#L75) |
| ECDSA-P-384-SHA-384 | [wfe2/verify.go:50](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/wfe2/verify.go#L50)<br>[wfe2/verify.go:76](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/wfe2/verify.go#L76) |
| ECDSA-P-521-SHA-512 | [wfe2/verify.go:52](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/wfe2/verify.go#L52)<br>[wfe2/verify.go:77](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/wfe2/verify.go#L77) |
| HMAC-SHA-256 | [nonce/nonce.go:61](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/nonce/nonce.go#L61)<br>[unpause/unpause.go:54](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/unpause/unpause.go#L54)<br>[unpause/unpause.go:113](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/unpause/unpause.go#L113) |
| ML-DSA-44 | [cmd/ceremony/main.go:131](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/cmd/ceremony/main.go#L131)<br>[cmd/ceremony/mldsa.go:20](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/cmd/ceremony/mldsa.go#L20)<br>[cmd/ceremony/mldsa.go:28](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/cmd/ceremony/mldsa.go#L28)<br>and 8 more |
| ML-DSA-65 | [cmd/ceremony/main.go:132](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/cmd/ceremony/main.go#L132)<br>[cmd/ceremony/mldsa.go:21](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/cmd/ceremony/mldsa.go#L21)<br>[cmd/ceremony/mldsa.go:29](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/cmd/ceremony/mldsa.go#L29)<br>and 1 more |
| ML-DSA-87 | [cmd/ceremony/main.go:133](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/cmd/ceremony/main.go#L133)<br>[cmd/ceremony/mldsa.go:22](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/cmd/ceremony/mldsa.go#L22)<br>[cmd/ceremony/mldsa.go:30](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/cmd/ceremony/mldsa.go#L30)<br>and 1 more |
| RSA | [linter/linter.go:205](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/linter/linter.go#L205) |
| RSA-PKCS1-1.5-4096 | [tools/fetch-and-verify-go.sh:34](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/tools/fetch-and-verify-go.sh#L34) |
| RSA-PKCS1-1.5-SHA-256 | [wfe2/verify.go:44](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/wfe2/verify.go#L44)<br>[wfe2/verify.go:74](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/wfe2/verify.go#L74) |
| RSA-PSS-SHA-256 | [privatekey/privatekey.go:35](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/privatekey/privatekey.go#L35)<br>[privatekey/privatekey.go:40](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/privatekey/privatekey.go#L40) |
| SHA-1 | [issuance/issuer.go:58](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/issuance/issuer.go#L58) |
| SHA-256 | [ca/crl.go:158](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/ca/crl.go#L158)<br>[core/util.go:110](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/core/util.go#L110)<br>[core/util.go:135](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/core/util.go#L135)<br>and 19 more |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `jose.SignatureAlgorithm` | [wfe2/verify.go:87](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/wfe2/verify.go#L87) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS 1.2 and 1.3 | Go program | [va/tlsalpn.go:170](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/va/tlsalpn.go#L170) |
| TLS 1.3 | Go program | [cmd/config.go:223](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/cmd/config.go#L223) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| filippo.io/edwards25519 | v1.1.1 | [go.mod:48](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/go.mod#L48) |
| github.com/go-jose/go-jose | v4.1.8 | [go.mod:11](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/go.mod#L11) |
| github.com/miekg/pkcs11 | another module stands in for it | [go.mod:22](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/go.mod#L22) |
| golang.org/x/crypto | v0.60.0 | [go.mod:36](https://github.com/letsencrypt/boulder/blob/68d322b22ccc1a65fc4a1a1bf7e60ec19c109e57/go.mod#L36) |

See [about these files](../../../README.md#about-these-files).
