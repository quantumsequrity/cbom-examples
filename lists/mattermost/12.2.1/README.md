# Mattermost 12.2.1

The cryptography in the source of [Mattermost](https://github.com/mattermost/mattermost) 12.2.1, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[mattermost.cbom.json](mattermost.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, documentation, the development environment and the folder `.github`. The file has these places too, and also 6 public keys, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch v12.2.1 https://github.com/mattermost/mattermost
npx qnsqy-cbom scan mattermost --target-name Mattermost --target-version 12.2.1 --output mattermost.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES | [server/public/model/integration_action.go:1659](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/public/model/integration_action.go#L1659)<br>[server/public/model/integration_action.go:1689](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/public/model/integration_action.go#L1689)<br>[server/public/model/remote_cluster.go:444](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/public/model/remote_cluster.go#L444)<br>and 1 more |
| AES-128-GCM | [server/channels/app/server.go:1364](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/server.go#L1364)<br>[server/channels/app/server.go:1366](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/server.go#L1366)<br>[server/channels/app/server.go:1368](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/server.go#L1368) |
| AES-256-GCM | [server/channels/app/server.go:1365](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/server.go#L1365)<br>[server/channels/app/server.go:1367](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/server.go#L1367)<br>[server/channels/app/server.go:1369](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/server.go#L1369) |
| AES-GCM | [server/public/model/integration_action.go:1664](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/public/model/integration_action.go#L1664)<br>[server/public/model/integration_action.go:1694](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/public/model/integration_action.go#L1694)<br>[server/public/model/remote_cluster.go:449](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/public/model/remote_cluster.go#L449)<br>and 1 more |
| bcrypt | [server/channels/app/password/hashers/bcrypt.go:59](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/password/hashers/bcrypt.go#L59)<br>[server/channels/app/password/hashers/bcrypt.go:80](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/password/hashers/bcrypt.go#L80) |
| ECDHE | [server/channels/app/server.go:1364](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/server.go#L1364)<br>[server/channels/app/server.go:1365](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/server.go#L1365)<br>[server/channels/app/server.go:1366](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/server.go#L1366)<br>and 1 more |
| ECDSA | [server/channels/app/server.go:1364](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/server.go#L1364)<br>[server/channels/app/server.go:1365](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/server.go#L1365)<br>[server/public/model/integration_action.go:757](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/public/model/integration_action.go#L757) |
| ECDSA-P-256 | [server/channels/app/platform/config.go:300](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/platform/config.go#L300) |
| ECDSA-P-256-SHA-256 | [server/channels/app/ephemeral_mode.go:33](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/ephemeral_mode.go#L33)<br>[server/channels/app/notification_push.go:221](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/notification_push.go#L221)<br>[server/channels/app/session.go:222](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/session.go#L222) |
| HMAC-SHA-256 | [server/public/model/saml_relay_state.go:32](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/public/model/saml_relay_state.go#L32)<br>[server/public/model/saml_relay_state.go:56](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/public/model/saml_relay_state.go#L56) |
| PBKDF2-SHA-256 | [server/channels/app/password/hashers/pbkdf2.go:136](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/password/hashers/pbkdf2.go#L136)<br>[server/public/model/remote_cluster.go:432](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/public/model/remote_cluster.go#L432)<br>[server/public/model/remote_cluster.go:490](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/public/model/remote_cluster.go#L490) |
| RSA | [server/channels/app/server.go:1368](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/server.go#L1368)<br>[server/channels/app/server.go:1369](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/server.go#L1369) |
| RSA-2048 | [server/channels/utils/license-public-key-test.txt:1](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/utils/license-public-key-test.txt#L1)<br>[server/channels/utils/license-public-key.txt:1](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/utils/license-public-key.txt#L1) |
| RSA-3072 | [server/channels/app/plugin_public_keys.go:6](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/plugin_public_keys.go#L6) |
| RSA-PKCS1-1.5 | [server/channels/app/server.go:1368](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/server.go#L1368)<br>[server/channels/app/server.go:1369](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/server.go#L1369)<br>[server/channels/app/server.go:1366](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/server.go#L1366)<br>and 1 more |
| RSA-PKCS1-1.5-2048 | [server/platform/services/upgrader/pubkey.gpg:1](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/platform/services/upgrader/pubkey.gpg#L1) |
| RSA-PKCS1-1.5-4096 | [server/build/plugin-production-public-key.gpg:1](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/build/plugin-production-public-key.gpg#L1)<br>[server/channels/app/plugin_public_keys.go:32](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/plugin_public_keys.go#L32) |
| RSA-PKCS1-1.5-SHA-512 | [server/channels/utils/license.go:159](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/utils/license.go#L159) |
| scrypt | [server/public/model/remote_cluster.go:438](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/public/model/remote_cluster.go#L438)<br>[server/public/model/remote_cluster.go:496](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/public/model/remote_cluster.go#L496) |
| SHA-1 | [server/public/model/channel.go:648](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/public/model/channel.go#L648) |
| SHA-256 | [server/build/Dockerfile:44](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/build/Dockerfile#L44)<br>[server/build/Dockerfile.buildenv-fips:30](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/build/Dockerfile.buildenv-fips#L30)<br>[server/build/Dockerfile.fips:40](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/build/Dockerfile.fips#L40)<br>and 18 more |
| SHA-512 | [server/channels/utils/license.go:91](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/utils/license.go#L91) |

## Settings of TLS and other protocols

| Protocol | Set in | Where |
|---|---|---|
| PostgreSQL connection | settings file | [server/build/docker-preview/config_docker.json:9](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/build/docker-preview/config_docker.json#L9) |
| TLS 1.0, 1.1, 1.2 and 1.3 | Go program | [server/channels/app/server.go:1354](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/server.go#L1354) |
| TLS 1.0, 1.1, 1.2 and 1.3 | Go program | [server/cmd/mmctl/commands/init.go:183](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/cmd/mmctl/commands/init.go#L183) |
| TLS 1.1, 1.2 and 1.3 | Go program | [server/channels/app/server.go:1356](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/server.go#L1356) |
| TLS 1.2 and 1.3 | Go program | [server/channels/app/server.go:1360](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/server.go#L1360) |
| TLS 1.2 and 1.3 | Go program | [server/cmd/mmctl/commands/init.go:179](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/cmd/mmctl/commands/init.go#L179) |
| TLS 1.2 and 1.3 | Go program | [server/platform/services/cache/redis_tls.go:24](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/platform/services/cache/redis_tls.go#L24) |
| TLS 1.2 and 1.3 | Go program | [server/platform/shared/filestore/s3store.go:188](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/platform/shared/filestore/s3store.go#L188) |
| TLS 1.3 | Go program | [server/channels/app/server.go:1358](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/channels/app/server.go#L1358) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| browserify-aes | 1.2.0 | [webapp/package-lock.json:13145](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/webapp/package-lock.json#L13145) |
| browserify-cipher | 1.0.1 | [webapp/package-lock.json:13159](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/webapp/package-lock.json#L13159) |
| browserify-des | 1.0.2 | [webapp/package-lock.json:13170](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/webapp/package-lock.json#L13170) |
| browserify-rsa | 4.1.1 | [webapp/package-lock.json:13182](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/webapp/package-lock.json#L13182) |
| browserify-sign | 4.2.6 | [webapp/package-lock.json:13196](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/webapp/package-lock.json#L13196) |
| create-ecdh | 4.0.4 | [webapp/package-lock.json:14072](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/webapp/package-lock.json#L14072) |
| create-hash | 1.2.0 | [webapp/package-lock.json:14088](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/webapp/package-lock.json#L14088) |
| create-hmac | 1.1.7 | [webapp/package-lock.json:14101](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/webapp/package-lock.json#L14101) |
| crypto-browserify | 3.12.1 | [webapp/channels/package.json:48](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/webapp/channels/package.json#L48)<br>[webapp/package-lock.json:14148](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/webapp/package-lock.json#L14148) |
| des.js | 1.1.0 | [webapp/package-lock.json:14711](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/webapp/package-lock.json#L14711) |
| diffie-hellman | 5.0.3 | [webapp/package-lock.json:14772](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/webapp/package-lock.json#L14772) |
| elliptic | 6.6.1 | [webapp/package-lock.json:14997](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/webapp/package-lock.json#L14997) |
| evp_bytestokey | 1.0.3 | [webapp/package-lock.json:16103](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/webapp/package-lock.json#L16103) |
| filippo.io/edwards25519 | v1.2.0 | [server/go.mod:93](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/go.mod#L93) |
| github.com/cloudflare/circl | v1.6.3 | [server/go.mod:121](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/go.mod#L121) |
| github.com/golang-jwt/jwt | v5.3.1 | [server/go.mod:28](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/go.mod#L28) |
| github.com/ProtonMail/go-crypto | v1.5.2 | [server/go.mod:11](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/go.mod#L11) |
| github.com/russellhaering/goxmldsig | v1.6.1 | [server/go.mod:191](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/go.mod#L191)<br>[server/public/go.mod:86](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/public/go.mod#L86) |
| golang.org/x/crypto | v0.60.0 | [server/go.mod:83](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/go.mod#L83)<br>[server/public/go.mod:30](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/server/public/go.mod#L30) |
| hash.js | 1.1.7 | [webapp/package-lock.json:17191](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/webapp/package-lock.json#L17191) |
| hmac-drbg | 1.0.1 | [webapp/package-lock.json:17275](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/webapp/package-lock.json#L17275) |
| md5.js | 1.3.5 | [webapp/package-lock.json:21116](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/webapp/package-lock.json#L21116) |
| node-forge | 1.4.0 | [webapp/package-lock.json:21661](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/webapp/package-lock.json#L21661) |
| pbkdf2 | 3.1.7 | [webapp/package-lock.json:22505](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/webapp/package-lock.json#L22505) |
| public-encrypt | 4.0.3 | [webapp/package-lock.json:23164](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/webapp/package-lock.json#L23164) |
| ripemd160 | 2.0.3 | [webapp/package-lock.json:24245](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/webapp/package-lock.json#L24245) |
| selfsigned | 2.4.1 | [webapp/package-lock.json:24638](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/webapp/package-lock.json#L24638) |
| sha.js | 2.4.12 | [webapp/package-lock.json:24868](https://github.com/mattermost/mattermost/blob/24c611dff9a87901fda7f07051095b51b4dfe1da/webapp/package-lock.json#L24868) |

See [about these files](../../../README.md#about-these-files).
