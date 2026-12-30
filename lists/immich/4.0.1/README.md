# Immich 4.0.1

The cryptography in the source of [Immich](https://github.com/immich-app/immich) 4.0.1, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[immich.cbom.json](immich.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests. The file has these places too, and also 4 public keys, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch v4.0.1 https://github.com/immich-app/immich
npx qnsqy-cbom scan immich --target-name Immich --target-version 4.0.1 --output immich.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| bcrypt | [server/src/repositories/crypto.repository.ts:18](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/server/src/repositories/crypto.repository.ts#L18)<br>[server/src/repositories/crypto.repository.ts:22](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/server/src/repositories/crypto.repository.ts#L22) |
| HMAC-SHA-256 | [server/src/repositories/crypto.repository.ts:64](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/server/src/repositories/crypto.repository.ts#L64)<br>[server/src/repositories/crypto.repository.ts:69](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/server/src/repositories/crypto.repository.ts#L69)<br>[server/src/utils/maintenance.ts:21](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/server/src/utils/maintenance.ts#L21) |
| RSA-2048 | `server/src/repositories/config.repository.ts!/embedded-pem-1`<br>`server/src/repositories/config.repository.ts!/embedded-pem-2`<br>`server/src/repositories/config.repository.ts!/embedded-pem-3`<br>and 1 more |
| SHA-1 | [mobile/android/app/src/main/kotlin/app/alextran/immich/sync/MessagesImplBase.kt:449](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/mobile/android/app/src/main/kotlin/app/alextran/immich/sync/MessagesImplBase.kt#L449)<br>[mobile/ios/Runner/Sync/MessagesImpl.swift:406](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/mobile/ios/Runner/Sync/MessagesImpl.swift#L406)<br>[packages/cli/src/utils.ts:211](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/packages/cli/src/utils.ts#L211)<br>and 7 more |
| SHA-256 | [install.sh:28](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/install.sh#L28)<br>[mobile/lib/data/store/passkey.dart:70](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/mobile/lib/data/store/passkey.dart#L70)<br>[mobile/lib/widgets/forms/login/login_form.dart:357](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/mobile/lib/widgets/forms/login/login_form.dart#L357)<br>and 3 more |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `jwtVerify` | [server/src/repositories/oauth.repository.ts:168](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/server/src/repositories/oauth.repository.ts#L168) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | App Transport Security | [mobile/ios/Runner/Info.plist:124](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/mobile/ios/Runner/Info.plist#L124) |
| TLS | App Transport Security | [mobile/ios/WidgetExtension/Info.plist:10](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/mobile/ios/WidgetExtension/Info.plist#L10) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| @noble/hashes | 1.4.0 | [pnpm-lock.yaml:4400](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/pnpm-lock.yaml#L4400) |
| @noble/hashes | 1.8.0 | [pnpm-lock.yaml:4404](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/pnpm-lock.yaml#L4404) |
| @noble/hashes | 2.4.0 | [pnpm-lock.yaml:4408](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/pnpm-lock.yaml#L4408) |
| @peculiar/x509 | 1.14.3 | [pnpm-lock.yaml:4826](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/pnpm-lock.yaml#L4826) |
| @peculiar/x509 | 2.1.0 | [pnpm-lock.yaml:4830](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/pnpm-lock.yaml#L4830) |
| bcrypt | 6.0.0 | [pnpm-lock.yaml:6693](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/pnpm-lock.yaml#L6693) |
| hash-wasm | 4.13.0 | [pnpm-lock.yaml:8763](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/pnpm-lock.yaml#L8763) |
| ItsDangerous | 2.2.0 | [machine-learning/uv.lock:1068](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/machine-learning/uv.lock#L1068) |
| jose | 6.2.19 | [pnpm-lock.yaml:9342](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/pnpm-lock.yaml#L9342) |
| js-sha256 | 0.10.1 | [pnpm-lock.yaml:9345](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/pnpm-lock.yaml#L9345) |
| jsonwebtoken | 9.0.3 | [pnpm-lock.yaml:9427](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/pnpm-lock.yaml#L9427) |
| jwa | 2.0.1 | [pnpm-lock.yaml:9437](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/pnpm-lock.yaml#L9437) |
| jws | 4.0.1 | [pnpm-lock.yaml:9440](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/pnpm-lock.yaml#L9440) |
| md5 | 0.8.1 | [native/Cargo.lock:845](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/native/Cargo.lock#L845) |
| pkijs | 3.4.0 | [pnpm-lock.yaml:10758](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/pnpm-lock.yaml#L10758) |
| ruby-jwt | 3.3.0 | [mobile/android/Gemfile.lock:175](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/mobile/android/Gemfile.lock#L175) |
| selfsigned | 5.5.0 | [pnpm-lock.yaml:11909](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/pnpm-lock.yaml#L11909) |
| ssh2 | 1.17.0 | [pnpm-lock.yaml:12133](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/pnpm-lock.yaml#L12133) |
| tweetnacl | 0.14.5 | [pnpm-lock.yaml:12740](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/pnpm-lock.yaml#L12740) |

See [about these files](../../../README.md#about-these-files).
