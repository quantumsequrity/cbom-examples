# Jitsi Meet 11653

The cryptography in the source of [Jitsi Meet](https://github.com/jitsi/jitsi-meet) 11653, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[jitsi-meet.cbom.json](jitsi-meet.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch stable/jitsi-meet_11653 https://github.com/jitsi/jitsi-meet
npx qnsqy-cbom scan jitsi-meet --target-name "Jitsi Meet" --target-version 11653 --output jitsi-meet.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128-GCM | [doc/debian/jitsi-meet-turn/turnserver.conf:19](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet-turn/turnserver.conf#L19)<br>[doc/debian/jitsi-meet/jitsi-meet.example:78](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet/jitsi-meet.example#L78)<br>[doc/debian/jitsi-meet/jitsi-meet.example-apache:56](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet/jitsi-meet.example-apache#L56) |
| AES-256-GCM | [doc/debian/jitsi-meet-turn/turnserver.conf:19](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet-turn/turnserver.conf#L19)<br>[doc/debian/jitsi-meet/jitsi-meet.example:78](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet/jitsi-meet.example#L78)<br>[doc/debian/jitsi-meet/jitsi-meet.example-apache:56](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet/jitsi-meet.example-apache#L56) |
| AES-GCM | [react/features/e2ee/middleware.ts:101](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/react/features/e2ee/middleware.ts#L101) |
| ChaCha20-Poly1305 | [doc/debian/jitsi-meet-turn/turnserver.conf:19](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet-turn/turnserver.conf#L19)<br>[doc/debian/jitsi-meet/jitsi-meet.example:78](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet/jitsi-meet.example#L78)<br>[doc/debian/jitsi-meet/jitsi-meet.example-apache:56](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet/jitsi-meet.example-apache#L56) |
| ECDHE | [doc/debian/jitsi-meet-turn/turnserver.conf:19](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet-turn/turnserver.conf#L19)<br>[doc/debian/jitsi-meet/jitsi-meet.example:78](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet/jitsi-meet.example#L78)<br>[doc/debian/jitsi-meet/jitsi-meet.example-apache:56](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet/jitsi-meet.example-apache#L56) |
| ECDSA | [doc/debian/jitsi-meet-turn/turnserver.conf:19](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet-turn/turnserver.conf#L19)<br>[doc/debian/jitsi-meet/jitsi-meet.example:78](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet/jitsi-meet.example#L78)<br>[doc/debian/jitsi-meet/jitsi-meet.example-apache:56](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet/jitsi-meet.example-apache#L56) |
| FFDHE | [doc/debian/jitsi-meet-turn/turnserver.conf:19](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet-turn/turnserver.conf#L19)<br>[doc/debian/jitsi-meet/jitsi-meet.example:78](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet/jitsi-meet.example#L78)<br>[doc/debian/jitsi-meet/jitsi-meet.example-apache:56](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet/jitsi-meet.example-apache#L56) |
| HMAC-SHA-256 | [resources/prosody-plugins/luajwtjitsi.lib.lua:89](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/resources/prosody-plugins/luajwtjitsi.lib.lua#L89) |
| HMAC-SHA-384 | [resources/prosody-plugins/luajwtjitsi.lib.lua:90](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/resources/prosody-plugins/luajwtjitsi.lib.lua#L90) |
| HMAC-SHA-512 | [resources/prosody-plugins/luajwtjitsi.lib.lua:91](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/resources/prosody-plugins/luajwtjitsi.lib.lua#L91) |
| MD5 | [debian/jitsi-meet-web-config.postinst:208](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/debian/jitsi-meet-web-config.postinst#L208)<br>[react/features/base/redux/PersistenceRegistry.ts:118](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/react/features/base/redux/PersistenceRegistry.ts#L118)<br>[react/features/calendar-sync/functions.any.ts:60](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/react/features/calendar-sync/functions.any.ts#L60)<br>and 3 more |
| RSA-4096 | [debian/jitsi-meet-web-config.postinst:115](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/debian/jitsi-meet-web-config.postinst#L115) |
| RSA-PKCS1-1.5 | [doc/debian/jitsi-meet-turn/turnserver.conf:19](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet-turn/turnserver.conf#L19)<br>[doc/debian/jitsi-meet/jitsi-meet.example:78](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet/jitsi-meet.example#L78)<br>[doc/debian/jitsi-meet/jitsi-meet.example-apache:56](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet/jitsi-meet.example-apache#L56) |
| SHA-256 | [react/features/authentication/functions.web.ts:122](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/react/features/authentication/functions.web.ts#L122)<br>`android/gradle/wrapper/gradle-wrapper.jar!/org/gradle/wrapper/Install.class`<br>`twa/gradle/wrapper/gradle-wrapper.jar!/org/gradle/wrapper/Install.class` |
| SHA-512/256 | [react/features/base/conference/functions.ts:444](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/react/features/base/conference/functions.ts#L444) |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `openssl.digest.new` | [resources/prosody-plugins/luajwtjitsi.lib.lua:67](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/resources/prosody-plugins/luajwtjitsi.lib.lua#L67) |
| `openssl.digest.new` | [resources/prosody-plugins/luajwtjitsi.lib.lua:84](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/resources/prosody-plugins/luajwtjitsi.lib.lua#L84) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | App Transport Security | [ios/app/src/Info.plist:63](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/ios/app/src/Info.plist#L63) |
| TLS | coturn | [doc/debian/jitsi-meet-turn/turnserver.conf:16](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet-turn/turnserver.conf#L16) |
| TLS 1.2 and 1.3 | Apache httpd | [doc/debian/jitsi-meet/jitsi-meet.example-apache:55](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet/jitsi-meet.example-apache#L55) |
| TLS 1.2 and 1.3 | nginx | [doc/debian/jitsi-meet/jitsi-meet.example:77](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/doc/debian/jitsi-meet/jitsi-meet.example#L77) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| @noble/hashes | 1.4.0 | [package-lock.json:4160](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/package-lock.json#L4160) |
| @peculiar/x509 | 1.14.3 | [package-lock.json:4364](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/package-lock.json#L4364) |
| blueimp-md5 | 2.19.0 | [package-lock.json:9443](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/package-lock.json#L9443) |
| js-md5 | 0.0.0 | [react-native-sdk/package.json:31](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/react-native-sdk/package.json#L31) |
| js-md5 | 0.6.1 | [package-lock.json:14996](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/package-lock.json#L14996)<br>[package.json:75](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/package.json#L75) |
| js-md5 | 0.7.3 | [package-lock.json:3655](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/package-lock.json#L3655)<br>[package-lock.json:3705](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/package-lock.json#L3705)<br>[package-lock.json:15418](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/package-lock.json#L15418) |
| js-sha512 | 0.0.0 | [react-native-sdk/package.json:33](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/react-native-sdk/package.json#L33) |
| js-sha512 | 0.8.0 | [package-lock.json:15001](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/package-lock.json#L15001)<br>[package.json:76](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/package.json#L76) |
| pkijs | 3.4.0 | [package-lock.json:18164](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/package-lock.json#L18164) |
| ruby-jwt | 2.10.1 | [Gemfile.lock:238](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/Gemfile.lock#L238) |
| selfsigned | 5.5.0 | [package-lock.json:20455](https://github.com/jitsi/jitsi-meet/blob/cdc7bb725d642d5a820887cc5e9b211577ceffe7/package-lock.json#L20455) |

See [about these files](../../../README.md#about-these-files).
