# Gitea 29.0.0

The cryptography in the source of [Gitea](https://github.com/go-gitea/gitea) 29.0.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[gitea.cbom.json](gitea.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests.

Make it yourself:

```
git clone --depth 1 --branch v29.0.0 https://github.com/go-gitea/gitea
npx qnsqy-cbom scan gitea --target-name Gitea --target-version 29.0.0 --output gitea.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES | [modules/secret/secret.go:21](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/secret/secret.go#L21)<br>[modules/secret/secret.go:39](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/secret/secret.go#L39)<br>[modules/util/legacy.go:46](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/util/legacy.go#L46)<br>and 1 more |
| AES-CFB | [modules/secret/secret.go:31](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/secret/secret.go#L31)<br>[modules/secret/secret.go:48](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/secret/secret.go#L48) |
| AES-GCM | [modules/util/legacy.go:51](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/util/legacy.go#L51)<br>[modules/util/legacy.go:72](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/util/legacy.go#L72) |
| Argon2id | [modelmigration/v1_14/v166.go:51](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modelmigration/v1_14/v166.go#L51)<br>[modules/auth/password/hash/argon2.go:33](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/auth/password/hash/argon2.go#L33) |
| bcrypt | [modelmigration/v1_14/v166.go:46](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modelmigration/v1_14/v166.go#L46)<br>[modelmigration/v1_14/v166.go:69](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modelmigration/v1_14/v166.go#L69)<br>[models/auth/oauth2.go:232](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/models/auth/oauth2.go#L232)<br>and 3 more |
| ECDH-P-256 | [modelmigration/v1_16/v210.go:24](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modelmigration/v1_16/v210.go#L24) |
| ECDSA | [modules/generate/generate.go:127](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/generate/generate.go#L127)<br>[services/oauth2_provider/jwtsigningkey.go:276](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/oauth2_provider/jwtsigningkey.go#L276) |
| ECDSA-P-224 | [cmd/cert.go:113](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/cmd/cert.go#L113) |
| ECDSA-P-256 | [cmd/cert.go:115](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/cmd/cert.go#L115)<br>[services/oauth2_provider/jwtsigningkey.go:363](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/oauth2_provider/jwtsigningkey.go#L363) |
| ECDSA-P-256-SHA-256 | [services/oauth2_provider/jwtsigningkey.go:258](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/oauth2_provider/jwtsigningkey.go#L258) |
| ECDSA-P-384 | [cmd/cert.go:117](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/cmd/cert.go#L117)<br>[services/oauth2_provider/jwtsigningkey.go:359](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/oauth2_provider/jwtsigningkey.go#L359) |
| ECDSA-P-384-SHA-384 | [services/oauth2_provider/jwtsigningkey.go:260](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/oauth2_provider/jwtsigningkey.go#L260) |
| ECDSA-P-521 | [cmd/cert.go:119](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/cmd/cert.go#L119)<br>[services/oauth2_provider/jwtsigningkey.go:361](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/oauth2_provider/jwtsigningkey.go#L361) |
| ECDSA-P-521-SHA-512 | [services/oauth2_provider/jwtsigningkey.go:262](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/oauth2_provider/jwtsigningkey.go#L262) |
| Ed25519 | [modules/generate/generate.go:114](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/generate/generate.go#L114)<br>[services/oauth2_provider/jwtsigningkey.go:270](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/oauth2_provider/jwtsigningkey.go#L270)<br>[services/oauth2_provider/jwtsigningkey.go:356](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/oauth2_provider/jwtsigningkey.go#L356) |
| EdDSA | [services/oauth2_provider/jwtsigningkey.go:264](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/oauth2_provider/jwtsigningkey.go#L264) |
| HMAC | [services/actions/auth.go:94](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/actions/auth.go#L94)<br>[services/lfs/server.go:566](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/lfs/server.go#L566)<br>[services/packages/auth.go:73](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/packages/auth.go#L73) |
| HMAC-SHA-1 | [modules/base/tool.go:82](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/base/tool.go#L82)<br>[modules/markup/camo.go:26](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/markup/camo.go#L26)<br>[services/webhook/deliver.go:100](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/webhook/deliver.go#L100) |
| HMAC-SHA-256 | [modules/actions/artifacts.go:20](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/actions/artifacts.go#L20)<br>[modules/generate/generate.go:40](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/generate/generate.go#L40)<br>[modules/imagecaptcha/imagecaptcha.go:66](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/imagecaptcha/imagecaptcha.go#L66)<br>and 9 more |
| HMAC-SHA-384 | [services/oauth2_provider/jwtsigningkey.go:246](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/oauth2_provider/jwtsigningkey.go#L246) |
| HMAC-SHA-512 | [services/oauth2_provider/jwtsigningkey.go:248](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/oauth2_provider/jwtsigningkey.go#L248) |
| MD5 | [modelmigration/v1_11/v115.go:148](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modelmigration/v1_11/v115.go#L148)<br>[models/auth/twofactor.go:103](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/models/auth/twofactor.go#L103)<br>[modules/packages/multi_hasher.go:43](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/packages/multi_hasher.go#L43)<br>and 8 more |
| PBKDF2-SHA-256 | [modelmigration/base/hash.go:14](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modelmigration/base/hash.go#L14)<br>[modelmigration/v1_14/v166.go:55](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modelmigration/v1_14/v166.go#L55)<br>[models/auth/twofactor.go:89](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/models/auth/twofactor.go#L89)<br>and 1 more |
| RSA | [models/asymkey/ssh_key.go:65](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/models/asymkey/ssh_key.go#L65)<br>[cmd/cert.go:111](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/cmd/cert.go#L111)<br>[modules/generate/generate.go:112](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/generate/generate.go#L112)<br>and 1 more |
| RSA-4096 | [services/oauth2_provider/jwtsigningkey.go:354](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/oauth2_provider/jwtsigningkey.go#L354) |
| RSA-PKCS1-1.5 | [routers/api/packages/chef/auth.go:259](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/routers/api/packages/chef/auth.go#L259)<br>[services/oauth2_provider/jwtsigningkey.go:282](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/oauth2_provider/jwtsigningkey.go#L282) |
| RSA-PKCS1-1.5-4096 | [SECURITY.md:57](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/SECURITY.md#L57) |
| RSA-PKCS1-1.5-SHA-1 | [services/packages/alpine/repository.go:278](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/packages/alpine/repository.go#L278) |
| RSA-PKCS1-1.5-SHA-256 | [services/oauth2_provider/jwtsigningkey.go:251](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/oauth2_provider/jwtsigningkey.go#L251) |
| RSA-PKCS1-1.5-SHA-384 | [services/oauth2_provider/jwtsigningkey.go:253](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/oauth2_provider/jwtsigningkey.go#L253) |
| RSA-PKCS1-1.5-SHA-512 | [services/oauth2_provider/jwtsigningkey.go:255](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/oauth2_provider/jwtsigningkey.go#L255) |
| scrypt | [modelmigration/v1_14/v166.go:49](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modelmigration/v1_14/v166.go#L49)<br>[modules/auth/password/hash/scrypt.go:30](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/auth/password/hash/scrypt.go#L30) |
| SHA-1 | [modelmigration/v1_10/v88.go:15](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modelmigration/v1_10/v88.go#L15)<br>[models/git/commit_status.go:563](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/models/git/commit_status.go#L563)<br>[modules/auth/password/pwn/pwn.go:44](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/auth/password/pwn/pwn.go#L44)<br>and 14 more |
| SHA-224 | [modules/packages/rpm/sign.go:24](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/packages/rpm/sign.go#L24) |
| SHA-256 | [contrib/upgrade.sh:108](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/contrib/upgrade.sh#L108)<br>[modules/avatar/hash.go:15](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/avatar/hash.go#L15)<br>[modules/avatar/identicon/identicon.go:43](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/avatar/identicon/identicon.go#L43)<br>and 26 more |
| SHA-384 | [modules/packages/rpm/sign.go:24](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/packages/rpm/sign.go#L24) |
| SHA-512 | [modules/packages/multi_hasher.go:46](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/packages/multi_hasher.go#L46)<br>[modules/packages/npm/creator.go:389](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/packages/npm/creator.go#L389)<br>[modules/packages/rpm/sign.go:24](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/modules/packages/rpm/sign.go#L24)<br>and 1 more |

## Chosen at run time

The tool cannot tell which algorithm these calls use. Most often it comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `ssh-keygen` | [docker/root/etc/s6/openssh/setup:13](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/docker/root/etc/s6/openssh/setup#L13) |
| `jwt.NewWithClaims` | [services/actions/oidc.go:149](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/actions/oidc.go#L149) |
| `jwt.NewWithClaims` | [services/oauth2_provider/token.go:61](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/oauth2_provider/token.go#L61) |
| `jwt.NewWithClaims` | [services/oauth2_provider/token.go:91](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/services/oauth2_provider/token.go#L91) |

## Settings of TLS and other protocols

| Protocol | Set in | Where |
|---|---|---|
| SSH | sshd_config | [docker/root/etc/templates/sshd_config:2](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/docker/root/etc/templates/sshd_config#L2) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| filippo.io/edwards25519 | v1.2.0 | [go.mod:109](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/go.mod#L109) |
| github.com/cloudflare/circl | v1.6.3 | [go.mod:146](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/go.mod#L146) |
| github.com/go-jose/go-jose | v4.1.8 | [go.mod:156](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/go.mod#L156) |
| github.com/golang-jwt/jwt | v5.4.0 | [go.mod:48](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/go.mod#L48) |
| github.com/google/go-tpm | v0.9.8 | [go.mod:166](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/go.mod#L166) |
| github.com/ProtonMail/go-crypto | v1.5.2 | [go.mod:18](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/go.mod#L18) |
| github.com/zeebo/blake3 | v0.2.4 | [go.mod:219](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/go.mod#L219) |
| golang.org/x/crypto | v0.62.0 | [go.mod:90](https://github.com/go-gitea/gitea/blob/e6ebf1e5bc01b3221743a1cd0615cf37d7dc8f03/go.mod#L90) |

See [about these files](../../../README.md#about-these-files).
