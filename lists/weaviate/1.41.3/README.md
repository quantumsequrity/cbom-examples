# Weaviate 1.41.3

The cryptography in the source of [Weaviate](https://github.com/weaviate/weaviate) 1.41.3, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[weaviate.cbom.json](weaviate.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v1.41.3 https://github.com/weaviate/weaviate
npx qnsqy-cbom scan weaviate --target-name Weaviate --target-version 1.41.3 --output weaviate.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128-GCM | [adapters/handlers/rest/server.go:269](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/adapters/handlers/rest/server.go#L269)<br>[adapters/handlers/rest/server.go:270](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/adapters/handlers/rest/server.go#L270) |
| AES-256-CFB | [tools/ci/sa.json.gpg](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/tools/ci/sa.json.gpg) |
| AES-256-GCM | [adapters/handlers/rest/server.go:267](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/adapters/handlers/rest/server.go#L267)<br>[adapters/handlers/rest/server.go:268](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/adapters/handlers/rest/server.go#L268) |
| ChaCha20-Poly1305 | [adapters/handlers/rest/server.go:271](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/adapters/handlers/rest/server.go#L271)<br>[adapters/handlers/rest/server.go:272](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/adapters/handlers/rest/server.go#L272) |
| ECDHE | [adapters/handlers/rest/server.go:267](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/adapters/handlers/rest/server.go#L267)<br>[adapters/handlers/rest/server.go:268](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/adapters/handlers/rest/server.go#L268)<br>[adapters/handlers/rest/server.go:269](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/adapters/handlers/rest/server.go#L269)<br>and 3 more |
| ECDHE-P-256 | [adapters/handlers/rest/server.go:260](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/adapters/handlers/rest/server.go#L260) |
| ECDSA | [adapters/handlers/rest/server.go:267](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/adapters/handlers/rest/server.go#L267)<br>[adapters/handlers/rest/server.go:269](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/adapters/handlers/rest/server.go#L269)<br>[adapters/handlers/rest/server.go:271](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/adapters/handlers/rest/server.go#L271) |
| Ed25519 | [entities/license/key.go:60](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/entities/license/key.go#L60)<br>[entities/license/key.go:131](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/entities/license/key.go#L131)<br>[entities/license/key.go:142](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/entities/license/key.go#L142)<br>and 5 more |
| HMAC-SHA-256 | [modules/generative-aws/clients/signer.go:87](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/modules/generative-aws/clients/signer.go#L87)<br>[modules/generative-aws/clients/signer.go:102](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/modules/generative-aws/clients/signer.go#L102) |
| MD5 | [tools/dev/goreleaser_and_sign.sh:36](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/tools/dev/goreleaser_and_sign.sh#L36)<br>[tools/dev/windows/create_checksums.sh:41](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/tools/dev/windows/create_checksums.sh#L41)<br>[tools/generate-release-artifacts.sh:78](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/tools/generate-release-artifacts.sh#L78) |
| OpenPGP-S2K-iterated-salted-SHA-256 | [tools/ci/sa.json.gpg](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/tools/ci/sa.json.gpg) |
| RSA-PKCS1-1.5 | [adapters/handlers/rest/server.go:268](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/adapters/handlers/rest/server.go#L268)<br>[adapters/handlers/rest/server.go:270](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/adapters/handlers/rest/server.go#L270)<br>[adapters/handlers/rest/server.go:272](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/adapters/handlers/rest/server.go#L272) |
| SHA-256 | [adapters/handlers/rest/db_users/handlers_db_users.go:483](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/adapters/handlers/rest/db_users/handlers_db_users.go#L483)<br>[adapters/repos/db/lsmkv/bucket_snapshot.go:108](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/adapters/repos/db/lsmkv/bucket_snapshot.go#L108)<br>[adapters/repos/db/shard_usage/usage.go:183](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/adapters/repos/db/shard_usage/usage.go#L183)<br>and 27 more |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS 1.2 and 1.3 | Go program | [adapters/handlers/rest/server.go:260](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/adapters/handlers/rest/server.go#L260) |
| TLS 1.2 and 1.3 | Go program | [usecases/auth/authentication/oidc/middleware.go:362](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/usecases/auth/authentication/oidc/middleware.go#L362) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| github.com/alexedwards/argon2id | v1.0.0 | [go.mod:10](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/go.mod#L10) |
| github.com/go-jose/go-jose | v4.1.6 | [go.mod:36](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/go.mod#L36) |
| github.com/golang-jwt/jwt | v4.5.2 | [go.mod:44](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/go.mod#L44) |
| github.com/golang-jwt/jwt | v5.3.1 | [go.mod:45](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/go.mod#L45) |
| golang.org/x/crypto | v0.58.0 | [go.mod:281](https://github.com/weaviate/weaviate/blob/1f4003d784f4902ad66c5a800a6ce8d7064ddaae/go.mod#L281) |

See [about these files](../../../README.md#about-these-files).
