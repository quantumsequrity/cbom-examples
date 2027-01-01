# Rocket.Chat 9.1.3

The cryptography in the source of [Rocket.Chat](https://github.com/RocketChat/Rocket.Chat) 9.1.3, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.1 on 1 January 2027.

**[rocket-chat.cbom.json](rocket-chat.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, the package manager Yarn, the development environment and the folder `.github`. The file has these places too, and also 2 public keys and `Unknown (a JOSE algorithm that is not registered)`, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch 9.1.3 https://github.com/RocketChat/Rocket.Chat
npx qnsqy-cbom scan Rocket.Chat --target-name Rocket.Chat --target-version 9.1.3 --output rocket-chat.cbom.json
```

## What changed since 9.1.2

No algorithm, library or setting is new, gone or of another version. What the tables below leave out is left out here, too. The whole comparison:

```
npx qnsqy-cbom diff ../9.1.2/rocket-chat.cbom.json rocket-chat.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-256-CTR | [apps/meteor/client/lib/e2ee/helper.ts:6](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/client/lib/e2ee/helper.ts#L6) |
| AES-CTR | [apps/meteor/client/lib/e2ee/helper.ts:2](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/client/lib/e2ee/helper.ts#L2)<br>[apps/meteor/public/enc.js:26](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/public/enc.js#L26)<br>[apps/meteor/public/enc.js:27](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/public/enc.js#L27) |
| AES-GCM | [apps/meteor/client/views/omnichannel/crypto.ts:7](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/client/views/omnichannel/crypto.ts#L7)<br>[apps/meteor/client/views/omnichannel/crypto.ts:13](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/client/views/omnichannel/crypto.ts#L13) |
| bcrypt | [apps/meteor/server/lib/2fa/code/EmailCheck.ts:93](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/server/lib/2fa/code/EmailCheck.ts#L93)<br>[apps/meteor/server/lib/2fa/code/EmailCheck.ts:106](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/server/lib/2fa/code/EmailCheck.ts#L106)<br>[ee/apps/account-service/src/lib/utils.ts:60](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/ee/apps/account-service/src/lib/utils.ts#L60)<br>and 2 more |
| HMAC-MD5 | [packages/node-poplib/src/index.js:344](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/packages/node-poplib/src/index.js#L344)<br>[packages/ntlm/src/messages.ts:162](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/packages/ntlm/src/messages.ts#L162)<br>[packages/ntlm/src/messages.ts:175](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/packages/ntlm/src/messages.ts#L175)<br>and 1 more |
| HMAC-SHA-1 | [ee/packages/media-calls/src/server/getIceServer.ts:18](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/ee/packages/media-calls/src/server/getIceServer.ts#L18) |
| HMAC-SHA-256 | [ee/packages/xmpp-server/src/s2s/dialback.ts:10](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/ee/packages/xmpp-server/src/s2s/dialback.ts#L10)<br>[ee/packages/xmpp-server/src/service/helpers/messageId.ts:22](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/ee/packages/xmpp-server/src/service/helpers/messageId.ts#L22)<br>[packages/jwt/src/index.ts:44](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/packages/jwt/src/index.ts#L44) |
| MD5 | [packages/node-poplib/src/index.js:403](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/packages/node-poplib/src/index.js#L403)<br>[packages/ntlm/src/channelBinding.ts:110](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/packages/ntlm/src/channelBinding.ts#L110) |
| RSA | [packages/apps/src/server/marketplace/license/Crypto.ts:15](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/packages/apps/src/server/marketplace/license/Crypto.ts#L15)<br>[packages/models/src/models/FederationKeys.ts:24](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/packages/models/src/models/FederationKeys.ts#L24) |
| RSA-2048 | `ee/packages/license/src/token.ts!/embedded-pem-2`<br>[packages/models/src/models/FederationKeys.ts:31](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/packages/models/src/models/FederationKeys.ts#L31) |
| RSA-4096 | `ee/packages/license/src/token.ts!/embedded-pem-1` |
| RSA-PKCS1-1.5 | [ee/packages/license/src/token.ts:62](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/ee/packages/license/src/token.ts#L62) |
| RSA-PKCS1-1.5-SHA-256 | [apps/meteor/server/lib/auth-providers/apple/handleIdentityToken.ts:127](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/server/lib/auth-providers/apple/handleIdentityToken.ts#L127)<br>[packages/jwt/src/index.ts:24](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/packages/jwt/src/index.ts#L24) |
| RSA-PKCS1-1.5-SHA-512 | [packages/apps/src/server/managers/AppSignatureManager.ts:37](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/packages/apps/src/server/managers/AppSignatureManager.ts#L37)<br>[packages/apps/src/server/managers/AppSignatureManager.ts:39](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/packages/apps/src/server/managers/AppSignatureManager.ts#L39) |
| SHA-1 | [apps/meteor/server/configuration/configureBoilerplate.ts:15](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/server/configuration/configureBoilerplate.ts#L15)<br>[apps/meteor/server/lib/media/assets/assets.ts:332](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/server/lib/media/assets/assets.ts#L332)<br>[apps/meteor/server/lib/ui-master/inject.ts:104](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/server/lib/ui-master/inject.ts#L104)<br>and 2 more |
| SHA-256 | [apps/meteor/client/lib/e2ee/helper.ts:44](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/client/lib/e2ee/helper.ts#L44)<br>[apps/meteor/client/lib/e2ee/helper.ts:51](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/client/lib/e2ee/helper.ts#L51)<br>[apps/meteor/ee/server/api/mcp/catalog.ts:317](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/ee/server/api/mcp/catalog.ts#L317)<br>and 19 more |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `subtle.encrypt` | [apps/meteor/client/lib/e2ee/crypto/shared.ts:37](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/client/lib/e2ee/crypto/shared.ts#L37) |
| `subtle.decrypt` | [apps/meteor/client/lib/e2ee/crypto/shared.ts:42](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/client/lib/e2ee/crypto/shared.ts#L42) |
| `subtle.deriveBits` | [apps/meteor/client/lib/e2ee/crypto/shared.ts:43](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/client/lib/e2ee/crypto/shared.ts#L43) |
| `subtle.generateKey` | [apps/meteor/client/lib/e2ee/crypto/shared.ts:75](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/client/lib/e2ee/crypto/shared.ts#L75) |
| `subtle.generateKey` | [apps/meteor/client/lib/e2ee/crypto/shared.ts:109](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/client/lib/e2ee/crypto/shared.ts#L109) |
| `subtle.importKey` | [apps/meteor/client/lib/e2ee/crypto/shared.ts:182](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/client/lib/e2ee/crypto/shared.ts#L182) |
| `subtle.importKey` | [apps/meteor/client/lib/e2ee/crypto/shared.ts:196](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/client/lib/e2ee/crypto/shared.ts#L196) |
| `createSign` | [apps/meteor/ee/server/lib/saml/lib/ServiceProvider.ts:48](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/ee/server/lib/saml/lib/ServiceProvider.ts#L48) |
| `createVerify` | [apps/meteor/ee/server/lib/saml/lib/signature/validateRedirectSignature.ts:33](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/apps/meteor/ee/server/lib/saml/lib/signature/validateRedirectSignature.ts#L33) |
| `jwtVerify` | [packages/apps/src/server/managers/AppSignatureManager.ts:26](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/packages/apps/src/server/managers/AppSignatureManager.ts#L26) |
| `createHash` | [packages/apps/src/server/managers/AppSignatureManager.ts:61](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/packages/apps/src/server/managers/AppSignatureManager.ts#L61) |
| `importPKCS8` | [packages/jwt/src/index.ts:5](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/packages/jwt/src/index.ts#L5) |
| `setProtectedHeader` | [packages/jwt/src/index.ts:7](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/packages/jwt/src/index.ts#L7) |
| `importSPKI` | [packages/jwt/src/index.ts:13](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/packages/jwt/src/index.ts#L13) |
| `jwtVerify` | [packages/jwt/src/index.ts:15](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/packages/jwt/src/index.ts#L15) |
| `createHash` | [packages/ntlm/src/channelBinding.ts:102](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/packages/ntlm/src/channelBinding.ts#L102) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| @aws-crypto/sha256-browser | 5.2.0 | [yarn.lock:140](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/yarn.lock#L140) |
| @aws-crypto/sha256-js | 5.2.0 | [yarn.lock:155](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/yarn.lock#L155) |
| @noble/ciphers | 1.3.0 | [yarn.lock:5321](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/yarn.lock#L5321) |
| @noble/ed25519 | 3.0.1 | [yarn.lock:5328](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/yarn.lock#L5328) |
| @noble/hashes | 1.8.0 | [yarn.lock:5335](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/yarn.lock#L5335) |
| bcrypt | 6.0.0 | [yarn.lock:18631](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/yarn.lock#L18631) |
| jose | 4.15.9 | [yarn.lock:26319](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/yarn.lock#L26319) |
| jose | 6.2.10 | [yarn.lock:26326](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/yarn.lock#L26326) |
| js-md5 | 0.8.3 | [yarn.lock:26340](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/yarn.lock#L26340) |
| jsonwebtoken | 9.0.3 | [yarn.lock:26544](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/yarn.lock#L26544) |
| jsrsasign | 11.1.5 | [yarn.lock:26562](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/yarn.lock#L26562) |
| jwa | 2.0.1 | [yarn.lock:26603](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/yarn.lock#L26603) |
| jws | 4.0.1 | [yarn.lock:26614](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/yarn.lock#L26614) |
| libsodium.js (libsodium) | 0.7.10 | [yarn.lock:26850](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/yarn.lock#L26850) |
| libsodium.js (libsodium-wrappers) | 0.7.10 | [yarn.lock:26841](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/yarn.lock#L26841) |
| node-forge | 1.4.2 | [yarn.lock:28577](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/yarn.lock#L28577) |
| node-rsa | 1.1.1 | [yarn.lock:28665](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/yarn.lock#L28665) |
| sodium-native | 4.3.3 | [yarn.lock:33805](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/yarn.lock#L33805) |
| tweetnacl | 1.0.3 | [yarn.lock:35703](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/yarn.lock#L35703) |
| xml-crypto | 6.4.0 | [yarn.lock:37321](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/yarn.lock#L37321) |
| xml-encryption | 4.0.1 | [yarn.lock:37332](https://github.com/RocketChat/Rocket.Chat/blob/c4e2bc0d75fcd29371b2694daac41b76c9233401/yarn.lock#L37332) |

See [about these files](../../../README.md#about-these-files).
