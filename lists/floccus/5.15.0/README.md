# floccus 5.15.0

The cryptography in the source of [floccus](https://github.com/floccusaddon/floccus) 5.15.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[floccus.cbom.json](floccus.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out the lock file of npm (`package-lock.json`). The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v5.15.0 https://github.com/floccusaddon/floccus
npx qnsqy-cbom scan floccus --target-name floccus --target-version 5.15.0 --output floccus.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-256-GCM | [src/lib/Crypto.ts:49](https://github.com/floccusaddon/floccus/blob/cb86ee7baa7f1e136db4cc7699b364a99735d705/src/lib/Crypto.ts#L49) |
| AES-CBC | [src/lib/DefunctCrypto.js:31](https://github.com/floccusaddon/floccus/blob/cb86ee7baa7f1e136db4cc7699b364a99735d705/src/lib/DefunctCrypto.js#L31)<br>[src/lib/DefunctCrypto.js:43](https://github.com/floccusaddon/floccus/blob/cb86ee7baa7f1e136db4cc7699b364a99735d705/src/lib/DefunctCrypto.js#L43)<br>[src/lib/DefunctCrypto.js:53](https://github.com/floccusaddon/floccus/blob/cb86ee7baa7f1e136db4cc7699b364a99735d705/src/lib/DefunctCrypto.js#L53) |
| AES-GCM | [src/lib/Crypto.ts:72](https://github.com/floccusaddon/floccus/blob/cb86ee7baa7f1e136db4cc7699b364a99735d705/src/lib/Crypto.ts#L72)<br>[src/lib/Crypto.ts:81](https://github.com/floccusaddon/floccus/blob/cb86ee7baa7f1e136db4cc7699b364a99735d705/src/lib/Crypto.ts#L81) |
| HMAC | [src/lib/S3Signer.ts:63](https://github.com/floccusaddon/floccus/blob/cb86ee7baa7f1e136db4cc7699b364a99735d705/src/lib/S3Signer.ts#L63) |
| HMAC-SHA-256 | [src/lib/S3Signer.ts:56](https://github.com/floccusaddon/floccus/blob/cb86ee7baa7f1e136db4cc7699b364a99735d705/src/lib/S3Signer.ts#L56) |
| MD5 | `android/gradle/wrapper/gradle-wrapper.jar!/org/gradle/wrapper/PathAssembler.class` |
| PBKDF2 | [src/lib/Crypto.ts:48](https://github.com/floccusaddon/floccus/blob/cb86ee7baa7f1e136db4cc7699b364a99735d705/src/lib/Crypto.ts#L48) |
| PBKDF2-SHA-256 | [src/lib/Crypto.ts:49](https://github.com/floccusaddon/floccus/blob/cb86ee7baa7f1e136db4cc7699b364a99735d705/src/lib/Crypto.ts#L49) |
| SHA-256 | [src/lib/Crypto.ts:22](https://github.com/floccusaddon/floccus/blob/cb86ee7baa7f1e136db4cc7699b364a99735d705/src/lib/Crypto.ts#L22)<br>[src/lib/DefunctCrypto.js:4](https://github.com/floccusaddon/floccus/blob/cb86ee7baa7f1e136db4cc7699b364a99735d705/src/lib/DefunctCrypto.js#L4)<br>[src/lib/DefunctCrypto.js:27](https://github.com/floccusaddon/floccus/blob/cb86ee7baa7f1e136db4cc7699b364a99735d705/src/lib/DefunctCrypto.js#L27)<br>and 2 more |

See [about these files](../../../README.md#about-these-files).
