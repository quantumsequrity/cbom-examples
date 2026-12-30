# etcd 3.7.5

The cryptography in the source of [etcd](https://github.com/etcd-io/etcd) 3.7.5, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[etcd.cbom.json](etcd.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests and the folder `.github`. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v3.7.5 https://github.com/etcd-io/etcd
npx qnsqy-cbom scan etcd --target-name etcd --target-version 3.7.5 --output etcd.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| bcrypt | [server/auth/store.go:389](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/server/auth/store.go#L389)<br>[server/auth/store.go:418](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/server/auth/store.go#L418)<br>[server/etcdserver/v3_server.go:893](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/server/etcdserver/v3_server.go#L893)<br>and 1 more |
| ECDSA | [server/auth/jwt.go:162](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/server/auth/jwt.go#L162)<br>[server/auth/options.go:101](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/server/auth/options.go#L101) |
| ECDSA-P-521 | [client/pkg/transport/listener.go:322](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/client/pkg/transport/listener.go#L322) |
| Ed25519 | [server/auth/jwt.go:166](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/server/auth/jwt.go#L166)<br>[server/auth/options.go:103](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/server/auth/options.go#L103) |
| HMAC | [server/auth/options.go:105](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/server/auth/options.go#L105) |
| RSA-PKCS1-1.5 | [server/auth/jwt.go:170](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/server/auth/jwt.go#L170)<br>[server/auth/options.go:99](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/server/auth/options.go#L99) |
| RSA-PSS | [server/auth/jwt.go:170](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/server/auth/jwt.go#L170)<br>[server/auth/options.go:99](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/server/auth/options.go#L99) |
| SHA-1 | [server/etcdserver/api/membership/cluster.go:237](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/server/etcdserver/api/membership/cluster.go#L237)<br>[server/etcdserver/api/membership/member.go:74](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/server/etcdserver/api/membership/member.go#L74) |
| SHA-256 | [etcdutl/snapshot/v3_snapshot.go:492](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/etcdutl/snapshot/v3_snapshot.go#L492)<br>[server/auth/store.go:1235](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/server/auth/store.go#L1235)<br>[server/etcdserver/api/v3rpc/maintenance.go:156](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/server/etcdserver/api/v3rpc/maintenance.go#L156) |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `jwt.NewWithClaims` | [server/auth/jwt.go:100](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/server/auth/jwt.go#L100) |
| `jwt.GetSigningMethod` | [server/auth/options.go:88](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/server/auth/options.go#L88) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | Go program | [client/pkg/transport/listener.go:426](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/client/pkg/transport/listener.go#L426) |
| TLS 1.2 and 1.3 | Go program | [client/pkg/transport/listener.go:422](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/client/pkg/transport/listener.go#L422) |
| TLS 1.2 and 1.3 | Go program | [client/v3/yaml/config.go:81](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/client/v3/yaml/config.go#L81) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| filippo.io/edwards25519 | v1.1.1 | [tools/mod/go.mod:35](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/tools/mod/go.mod#L35) |
| github.com/cloudflare/cfssl | v1.6.5 | [tools/mod/go.mod:10](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/tools/mod/go.mod#L10) |
| github.com/golang-jwt/jwt | v5.3.1 | [etcdutl/go.mod:43](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/etcdutl/go.mod#L43)<br>[go.mod:56](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/go.mod#L56)<br>[server/go.mod:11](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/server/go.mod#L11) |
| golang.org/x/crypto | v0.60.0 | [etcdutl/go.mod:82](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/etcdutl/go.mod#L82)<br>[go.mod:95](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/go.mod#L95)<br>[server/go.mod:37](https://github.com/etcd-io/etcd/blob/fa584c3d18508839a18415675572391aeacd0646/server/go.mod#L37)<br>and 1 more |

See [about these files](../../../README.md#about-these-files).
