# restic 0.20.0

The cryptography in the source of [restic](https://github.com/restic/restic) 0.20.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[restic.cbom.json](restic.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests. The file has these places too, and also 2 public keys, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch v0.20.0 https://github.com/restic/restic
npx qnsqy-cbom scan restic --target-name restic --target-version 0.20.0 --output restic.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES | [internal/repository/crypto/crypto.go:69](https://github.com/restic/restic/blob/9c88ff768f10c192dc6a87619a65a16374080e33/internal/repository/crypto/crypto.go#L69)<br>[internal/repository/crypto/crypto.go:262](https://github.com/restic/restic/blob/9c88ff768f10c192dc6a87619a65a16374080e33/internal/repository/crypto/crypto.go#L262)<br>[internal/repository/crypto/crypto.go:315](https://github.com/restic/restic/blob/9c88ff768f10c192dc6a87619a65a16374080e33/internal/repository/crypto/crypto.go#L315)<br>and 1 more |
| AES-CTR | [internal/repository/crypto/crypto.go:266](https://github.com/restic/restic/blob/9c88ff768f10c192dc6a87619a65a16374080e33/internal/repository/crypto/crypto.go#L266)<br>[internal/repository/crypto/crypto.go:319](https://github.com/restic/restic/blob/9c88ff768f10c192dc6a87619a65a16374080e33/internal/repository/crypto/crypto.go#L319)<br>[internal/repository/debug.go:280](https://github.com/restic/restic/blob/9c88ff768f10c192dc6a87619a65a16374080e33/internal/repository/debug.go#L280) |
| MD5 | [internal/backend/azure/azure.go:223](https://github.com/restic/restic/blob/9c88ff768f10c192dc6a87619a65a16374080e33/internal/backend/azure/azure.go#L223)<br>[internal/backend/azure/azure.go:309](https://github.com/restic/restic/blob/9c88ff768f10c192dc6a87619a65a16374080e33/internal/backend/azure/azure.go#L309)<br>[internal/backend/gs/gs.go:187](https://github.com/restic/restic/blob/9c88ff768f10c192dc6a87619a65a16374080e33/internal/backend/gs/gs.go#L187)<br>and 1 more |
| Poly1305 | [internal/repository/crypto/crypto.go:54](https://github.com/restic/restic/blob/9c88ff768f10c192dc6a87619a65a16374080e33/internal/repository/crypto/crypto.go#L54)<br>[internal/repository/crypto/crypto.go:86](https://github.com/restic/restic/blob/9c88ff768f10c192dc6a87619a65a16374080e33/internal/repository/crypto/crypto.go#L86) |
| RSA-PKCS1-1.5-4096 | [internal/selfupdate/verify.go:11](https://github.com/restic/restic/blob/9c88ff768f10c192dc6a87619a65a16374080e33/internal/selfupdate/verify.go#L11) |
| scrypt | [internal/repository/crypto/kdf.go:74](https://github.com/restic/restic/blob/9c88ff768f10c192dc6a87619a65a16374080e33/internal/repository/crypto/kdf.go#L74) |
| SHA-256 | [cmd/restic/cmd_stats.go:327](https://github.com/restic/restic/blob/9c88ff768f10c192dc6a87619a65a16374080e33/cmd/restic/cmd_stats.go#L327)<br>[internal/fuse/snapshots_dirstruct.go:323](https://github.com/restic/restic/blob/9c88ff768f10c192dc6a87619a65a16374080e33/internal/fuse/snapshots_dirstruct.go#L323)<br>[internal/repository/checker.go:409](https://github.com/restic/restic/blob/9c88ff768f10c192dc6a87619a65a16374080e33/internal/repository/checker.go#L409)<br>and 4 more |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| github.com/cloudflare/circl | v1.6.3 | [go.mod:60](https://github.com/restic/restic/blob/9c88ff768f10c192dc6a87619a65a16374080e33/go.mod#L60) |
| github.com/elithrar/simple-scrypt | v1.4.1 | [go.mod:20](https://github.com/restic/restic/blob/9c88ff768f10c192dc6a87619a65a16374080e33/go.mod#L20) |
| github.com/go-jose/go-jose | v4.1.6 | [go.mod:68](https://github.com/restic/restic/blob/9c88ff768f10c192dc6a87619a65a16374080e33/go.mod#L68) |
| github.com/golang-jwt/jwt | v5.3.1 | [go.mod:72](https://github.com/restic/restic/blob/9c88ff768f10c192dc6a87619a65a16374080e33/go.mod#L72) |
| github.com/ProtonMail/go-crypto | v1.5.2 | [go.mod:16](https://github.com/restic/restic/blob/9c88ff768f10c192dc6a87619a65a16374080e33/go.mod#L16) |
| golang.org/x/crypto | v0.58.0 | [go.mod:36](https://github.com/restic/restic/blob/9c88ff768f10c192dc6a87619a65a16374080e33/go.mod#L36) |

See [about these files](../../../README.md#about-these-files).
