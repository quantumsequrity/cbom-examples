# Medplum 5.3.2

The cryptography in the source of [Medplum](https://github.com/medplum/medplum) 5.3.2, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 31 December 2026.

**[medplum.cbom.json](medplum.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, examples, documentation and the folders `scripts` and `.github`. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v5.3.2 https://github.com/medplum/medplum
npx qnsqy-cbom scan medplum --target-name Medplum --target-version 5.3.2 --output medplum.cbom.json
```

## What changed since 5.3.1

No algorithm, library or setting is new, gone or of another version. What the tables below leave out is left out here, too. The whole comparison:

```
npx qnsqy-cbom diff ../5.3.1/medplum.cbom.json medplum.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-256-GCM | [packages/server/src/fhir/operations/smarthealthlinks.ts:406](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/src/fhir/operations/smarthealthlinks.ts#L406) |
| bcrypt | [packages/server/src/auth/changepassword.ts:46](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/src/auth/changepassword.ts#L46)<br>[packages/server/src/auth/utils.ts:404](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/src/auth/utils.ts#L404)<br>[packages/server/src/auth/utils.ts:656](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/src/auth/utils.ts#L656)<br>and 4 more |
| HMAC-SHA-256 | [packages/cli/src/utils.ts:305](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/cli/src/utils.ts#L305)<br>[packages/server/src/workers/subscription.ts:978](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/src/workers/subscription.ts#L978) |
| MD5 | [packages/server/src/cloud/aws/storage.ts:49](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/src/cloud/aws/storage.ts#L49) |
| RSA-2048 | [terraform/azure/kms.tf:10](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/terraform/azure/kms.tf#L10)<br>[terraform/azure/kms.tf:56](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/terraform/azure/kms.tf#L56)<br>[packages/cli/src/aws/init.ts:438](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/cli/src/aws/init.ts#L438)<br>and 1 more |
| SHA-1 | [packages/server/src/fhircast/utils.ts:213](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/src/fhircast/utils.ts#L213) |
| SHA-256 | [packages/core/src/crypto.ts:21](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/core/src/crypto.ts#L21)<br>[packages/server/src/auth/preauthorize.ts:59](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/src/auth/preauthorize.ts#L59)<br>[packages/server/src/mcp/server-card.ts:33](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/src/mcp/server-card.ts#L33)<br>and 5 more |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `setProtectedHeader` | [packages/cli/src/utils.ts:315](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/cli/src/utils.ts#L315) |
| `jwtVerify` | [packages/server/src/auth/external.ts:543](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/src/auth/external.ts#L543) |
| `jwtVerify` | [packages/server/src/auth/google.ts:105](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/src/auth/google.ts#L105) |
| `setProtectedHeader` | [packages/server/src/fhir/operations/smarthealthcards.ts:212](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/src/fhir/operations/smarthealthcards.ts#L212) |
| `compactVerify` | [packages/server/src/fhir/operations/smarthealthcards.ts:230](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/src/fhir/operations/smarthealthcards.ts#L230) |
| `importJWK` | [packages/server/src/fhir/operations/smarthealthcards.ts:426](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/src/fhir/operations/smarthealthcards.ts#L426) |
| `importJWK` | [packages/server/src/fhir/operations/smarthealthcards.ts:436](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/src/fhir/operations/smarthealthcards.ts#L436) |
| `compactDecrypt` | [packages/server/src/fhir/operations/smarthealthlinks.ts:414](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/src/fhir/operations/smarthealthlinks.ts#L414) |
| `generateKeyPair` | [packages/server/src/oauth/keys.ts:147](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/src/oauth/keys.ts#L147) |
| `setProtectedHeader` | [packages/server/src/oauth/keys.ts:298](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/src/oauth/keys.ts#L298) |
| `jwtVerify` | [packages/server/src/oauth/keys.ts:333](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/src/oauth/keys.ts#L333) |
| `jwtVerify` | [packages/server/src/oauth/token.ts:1030](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/src/oauth/token.ts#L1030) |
| `jwtVerify` | [packages/server/src/oauth/utils.ts:1239](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/src/oauth/utils.ts#L1239) |
| `jwtVerify` | [packages/server/src/oauth/utils.ts:1256](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/src/oauth/utils.ts#L1256) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS 1.2 and 1.3 | settings file | [terraform/azure/cdn.tf:90](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/terraform/azure/cdn.tf#L90) |
| TLS 1.2 and 1.3 | settings file | [terraform/azure/redis.tf:26](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/terraform/azure/redis.tf#L26) |
| TLS 1.2 and 1.3 | settings file | [terraform/gcp/network.tf:144](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/terraform/gcp/network.tf#L144) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| @noble/hashes | 1.8.2 | [package-lock.json:4940](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/package-lock.json#L4940) |
| bcrypt | 6.0.0 | [package-lock.json:10681](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/package-lock.json#L10681)<br>[packages/server/package.json:74](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/package.json#L74) |
| crypto-js | 4.2.0 | [package-lock.json:11941](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/package-lock.json#L11941) |
| jose | 6.3.1 | [package-lock.json:16914](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/package-lock.json#L16914)<br>[packages/bot-layer/package.json:30](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/bot-layer/package.json#L30)<br>[packages/server/package.json:92](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/server/package.json#L92) |
| jsonwebtoken | 9.0.3 | [package-lock.json:17132](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/package-lock.json#L17132) |
| jwa | 2.0.1 | [package-lock.json:17226](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/package-lock.json#L17226) |
| jws | 4.0.1 | [package-lock.json:17237](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/package-lock.json#L17237) |
| ssh2 | 1.17.0 | [package-lock.json:23317](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/package-lock.json#L23317)<br>[packages/bot-layer/package.json:34](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/packages/bot-layer/package.json#L34) |
| tweetnacl | 0.14.5 | [package-lock.json:24608](https://github.com/medplum/medplum/blob/3cc481367666a93f9606e8edd6644af29607f8a0/package-lock.json#L24608) |

See [about these files](../../../README.md#about-these-files).
