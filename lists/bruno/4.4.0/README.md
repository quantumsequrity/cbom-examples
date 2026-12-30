# Bruno 4.4.0

The cryptography in the source of [Bruno](https://github.com/usebruno/bruno) 4.4.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[bruno.cbom.json](bruno.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests. The file has these places too, and also `Unknown (PEM block PUBLIC KEY not read)`, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch v4.4.0 https://github.com/usebruno/bruno
npx qnsqy-cbom scan bruno --target-name Bruno --target-version 4.4.0 --output bruno.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-256-CBC | [packages/bruno-electron/src/utils/encryption.js:36](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-electron/src/utils/encryption.js#L36)<br>[packages/bruno-electron/src/utils/encryption.js:51](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-electron/src/utils/encryption.js#L51)<br>[packages/bruno-electron/src/utils/encryption.js:59](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-electron/src/utils/encryption.js#L59) |
| ECDHE-P-256 | [packages/bruno-requests/src/utils/hybrid-key-exchange.ts:10](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-requests/src/utils/hybrid-key-exchange.ts#L10) |
| ECDHE-P-384 | [packages/bruno-requests/src/utils/hybrid-key-exchange.ts:10](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-requests/src/utils/hybrid-key-exchange.ts#L10) |
| ECDHE-P-521 | [packages/bruno-requests/src/utils/hybrid-key-exchange.ts:10](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-requests/src/utils/hybrid-key-exchange.ts#L10) |
| FFDHE-ffdhe2048 | [packages/bruno-requests/src/utils/hybrid-key-exchange.ts:10](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-requests/src/utils/hybrid-key-exchange.ts#L10) |
| FFDHE-ffdhe3072 | [packages/bruno-requests/src/utils/hybrid-key-exchange.ts:10](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-requests/src/utils/hybrid-key-exchange.ts#L10) |
| FFDHE-ffdhe4096 | [packages/bruno-requests/src/utils/hybrid-key-exchange.ts:10](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-requests/src/utils/hybrid-key-exchange.ts#L10) |
| FFDHE-ffdhe6144 | [packages/bruno-requests/src/utils/hybrid-key-exchange.ts:10](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-requests/src/utils/hybrid-key-exchange.ts#L10) |
| FFDHE-ffdhe8192 | [packages/bruno-requests/src/utils/hybrid-key-exchange.ts:10](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-requests/src/utils/hybrid-key-exchange.ts#L10) |
| HMAC | [packages/bruno-common/src/utils/edgegrid.ts:26](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-common/src/utils/edgegrid.ts#L26) |
| HMAC-SHA-1 | [packages/bruno-requests/src/auth/oauth1-request-authorization.ts:206](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-requests/src/auth/oauth1-request-authorization.ts#L206) |
| HMAC-SHA-256 | [packages/bruno-common/src/utils/edgegrid.ts:25](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-common/src/utils/edgegrid.ts#L25)<br>[packages/bruno-js/src/sandbox/quickjs/shims/lib/jwt.js:27](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-js/src/sandbox/quickjs/shims/lib/jwt.js#L27)<br>[packages/bruno-js/src/sandbox/quickjs/shims/lib/jwt.js:65](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-js/src/sandbox/quickjs/shims/lib/jwt.js#L65)<br>and 1 more |
| HMAC-SHA-512 | [packages/bruno-requests/src/auth/oauth1-request-authorization.ts:200](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-requests/src/auth/oauth1-request-authorization.ts#L200) |
| MD5 | [packages/bruno-app/plugins/remote-images/loader.cjs:28](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-app/plugins/remote-images/loader.cjs#L28)<br>[packages/bruno-app/plugins/remote-images/loader.cjs:70](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-app/plugins/remote-images/loader.cjs#L70)<br>[packages/bruno-app/plugins/remote-images/utils.js:91](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-app/plugins/remote-images/utils.js#L91)<br>and 3 more |
| ML-KEM-768 | [packages/bruno-requests/src/utils/hybrid-key-exchange.ts:8](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-requests/src/utils/hybrid-key-exchange.ts#L8) |
| SHA-1 | [packages/bruno-cli/src/runner/prepare-request.js:191](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-cli/src/runner/prepare-request.js#L191)<br>[packages/bruno-cli/src/runner/prepare-request.js:261](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-cli/src/runner/prepare-request.js#L261)<br>[packages/bruno-electron/src/ipc/network/prepare-request.js:76](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-electron/src/ipc/network/prepare-request.js#L76)<br>and 1 more |
| SHA-256 | [packages/bruno-app/plugins/remote-images/loader.cjs:14](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-app/plugins/remote-images/loader.cjs#L14)<br>[packages/bruno-common/src/utils/edgegrid.ts:30](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-common/src/utils/edgegrid.ts#L30)<br>[packages/bruno-electron/src/services/pool/jobs/parse-file.js:6](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-electron/src/services/pool/jobs/parse-file.js#L6)<br>and 10 more |
| x25519 | [packages/bruno-requests/src/utils/hybrid-key-exchange.ts:10](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-requests/src/utils/hybrid-key-exchange.ts#L10) |
| X25519MLKEM768 | [packages/bruno-requests/src/utils/hybrid-key-exchange.ts:8](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-requests/src/utils/hybrid-key-exchange.ts#L8) |
| x448 | [packages/bruno-requests/src/utils/hybrid-key-exchange.ts:10](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-requests/src/utils/hybrid-key-exchange.ts#L10) |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `sign` | [packages/bruno-js/src/sandbox/quickjs/shims/lib/jwt.js:26](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-js/src/sandbox/quickjs/shims/lib/jwt.js#L26) |
| `sign` | [packages/bruno-js/src/sandbox/quickjs/shims/lib/jwt.js:64](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-js/src/sandbox/quickjs/shims/lib/jwt.js#L64) |
| `verify` | [packages/bruno-js/src/sandbox/quickjs/shims/lib/jwt.js:96](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-js/src/sandbox/quickjs/shims/lib/jwt.js#L96) |
| `verify` | [packages/bruno-js/src/sandbox/quickjs/shims/lib/jwt.js:97](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-js/src/sandbox/quickjs/shims/lib/jwt.js#L97) |
| `verify` | [packages/bruno-js/src/sandbox/quickjs/shims/lib/jwt.js:135](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-js/src/sandbox/quickjs/shims/lib/jwt.js#L135) |
| `verify` | [packages/bruno-js/src/sandbox/quickjs/shims/lib/jwt.js:136](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-js/src/sandbox/quickjs/shims/lib/jwt.js#L136) |
| `createSign` | [packages/bruno-requests/src/auth/oauth1-request-authorization.ts:194](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-requests/src/auth/oauth1-request-authorization.ts#L194) |
| `createHash` | [packages/bruno-requests/src/auth/oauth1-request-authorization.ts:223](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-requests/src/auth/oauth1-request-authorization.ts#L223) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | JavaScript program | [packages/bruno-requests/src/utils/agent-cache.ts:180](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-requests/src/utils/agent-cache.ts#L180) |
| TLS | JavaScript program | [packages/bruno-requests/src/utils/hybrid-key-exchange.ts:38](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-requests/src/utils/hybrid-key-exchange.ts#L38) |
| TLS 1.0, 1.1, 1.2 and 1.3 | JavaScript program | [packages/bruno-electron/src/utils/proxy-util.js:109](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-electron/src/utils/proxy-util.js#L109) |
| TLS 1.0, 1.1, 1.2 and 1.3 | JavaScript program | [packages/bruno-requests/src/utils/http-https-agents.ts:481](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/packages/bruno-requests/src/utils/http-https-agents.ts#L481) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| @aws-crypto/sha256-browser | 5.2.0 | [package-lock.json:224](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L224) |
| @aws-crypto/sha256-js | 5.2.0 | [package-lock.json:269](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L269) |
| @noble/hashes | 1.8.0 | [package-lock.json:6838](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L6838) |
| @peculiar/webcrypto | 1.7.2 | [package-lock.json:8810](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L8810) |
| browserify-aes | 1.2.0 | [package-lock.json:14753](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L14753) |
| browserify-cipher | 1.0.1 | [package-lock.json:14766](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L14766) |
| browserify-des | 1.0.2 | [package-lock.json:14776](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L14776) |
| browserify-rsa | 4.1.1 | [package-lock.json:14787](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L14787) |
| browserify-sign | 4.2.5 | [package-lock.json:14800](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L14800) |
| create-ecdh | 4.0.4 | [package-lock.json:16521](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L16521) |
| create-hash | 1.2.0 | [package-lock.json:16537](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L16537) |
| create-hmac | 1.1.7 | [package-lock.json:16549](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L16549) |
| crypto-browserify | 3.12.1 | [package-lock.json:16636](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L16636) |
| crypto-js | 4.2.0 | [package-lock.json:16661](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L16661) |
| des.js | 1.1.0 | [package-lock.json:17274](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L17274) |
| diffie-hellman | 5.0.3 | [package-lock.json:17379](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L17379) |
| elliptic | 6.6.1 | [package-lock.json:17971](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L17971) |
| evp_bytestokey | 1.0.3 | [package-lock.json:18574](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L18574) |
| hash.js | 1.1.7 | [package-lock.json:19909](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L19909) |
| hmac-drbg | 1.0.1 | [package-lock.json:20002](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L20002) |
| jsonwebtoken | 9.0.3 | [package-lock.json:22490](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L22490) |
| jwa | 2.0.1 | [package-lock.json:22574](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L22574) |
| jws | 4.0.1 | [package-lock.json:22583](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L22583) |
| md5.js | 1.3.5 | [package-lock.json:23259](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L23259) |
| pbkdf2 | 3.1.7 | [package-lock.json:25094](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L25094) |
| pkijs | 3.4.3 | [package-lock.json:25249](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L25249) |
| public-encrypt | 4.0.3 | [package-lock.json:26547](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L26547) |
| ripemd160 | 2.0.3 | [package-lock.json:27830](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L27830) |
| sha.js | 2.4.12 | [package-lock.json:28712](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L28712) |
| webcrypto-core | 1.9.2 | [package-lock.json:31634](https://github.com/usebruno/bruno/blob/8a7a9148167d7e8214eaaa2a52f493bc8aa79a36/package-lock.json#L31634) |

See [about these files](../../../README.md#about-these-files).
