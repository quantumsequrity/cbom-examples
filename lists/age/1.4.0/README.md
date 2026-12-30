# age 1.4.0

The cryptography in the source of [age](https://github.com/FiloSottile/age) 1.4.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[age.cbom.json](age.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests.

Make it yourself:

```
git clone --depth 1 --branch v1.4.0 https://github.com/FiloSottile/age
npx qnsqy-cbom scan age --target-name age --target-version 1.4.0 --output age.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| ChaCha20-Poly1305 | [agessh/agessh.go:419](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/agessh/agessh.go#L419)<br>[agessh/agessh.go:428](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/agessh/agessh.go#L428)<br>[internal/stream/stream.go:69](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/internal/stream/stream.go#L69)<br>and 8 more |
| ECDH-P-256 | [tag/tag.go:98](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/tag/tag.go#L98) |
| Ed25519 | [SIGSUM.md:10](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/SIGSUM.md#L10)<br>[SIGSUM.md:11](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/SIGSUM.md#L11) |
| HKDF-SHA-256 | [agessh/agessh.go:254](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/agessh/agessh.go#L254)<br>[agessh/agessh.go:269](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/agessh/agessh.go#L269)<br>[agessh/agessh.go:366](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/agessh/agessh.go#L366)<br>and 9 more |
| HMAC-SHA-256 | [primitives.go:58](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/primitives.go#L58) |
| ML-KEM-768 | [pq.go:36](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/pq.go#L36)<br>[pq.go:106](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/pq.go#L106)<br>[pq.go:115](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/pq.go#L115)<br>and 2 more |
| ML-KEM-768-X25519 | [pq.go:36](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/pq.go#L36)<br>[pq.go:106](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/pq.go#L106)<br>[pq.go:115](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/pq.go#L115) |
| MLKEM768-P256 | [tag/tag.go:108](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/tag/tag.go#L108)<br>[tag/tag.go:117](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/tag/tag.go#L117) |
| RSA-OAEP-SHA-256 | [agessh/agessh.go:96](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/agessh/agessh.go#L96)<br>[agessh/agessh.go:147](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/agessh/agessh.go#L147) |
| scrypt | [scrypt.go:77](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/scrypt.go#L77)<br>[scrypt.go:193](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/scrypt.go#L193) |
| SHA-256 | [agessh/agessh.go:37](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/agessh/agessh.go#L37)<br>[tag/tag.go:135](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/tag/tag.go#L135)<br>[tag/tag.go:152](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/tag/tag.go#L152) |
| SHA-512 | [agessh/agessh.go:324](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/agessh/agessh.go#L324) |
| x25519 | [agessh/agessh.go:243](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/agessh/agessh.go#L243)<br>[agessh/agessh.go:248](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/agessh/agessh.go#L248)<br>[agessh/agessh.go:258](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/agessh/agessh.go#L258)<br>and 9 more |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| filippo.io/edwards25519 | v1.2.0 | [go.mod:9](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/go.mod#L9) |
| filippo.io/hpke | v0.4.0 | [go.mod:10](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/go.mod#L10) |
| filippo.io/nistec | v0.0.4 | [go.mod:11](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/go.mod#L11) |
| golang.org/x/crypto | v0.55.0 | [go.mod:12](https://github.com/FiloSottile/age/blob/27282b6f4feedd127d810e21e119d1ca61fcbadb/go.mod#L12) |

See [about these files](../../../README.md#about-these-files).
