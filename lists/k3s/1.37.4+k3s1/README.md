# K3s 1.37.4+k3s1

The cryptography in the source of [K3s](https://github.com/k3s-io/k3s) 1.37.4+k3s1, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[k3s.cbom.json](k3s.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests and the folders `scripts` and `.github`. The file has these places too, and also 1 public key, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch v1.37.4+k3s1 https://github.com/k3s-io/k3s
npx qnsqy-cbom scan k3s --target-name K3s --target-version 1.37.4+k3s1 --output k3s.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES | [pkg/cluster/encrypt.go:32](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/pkg/cluster/encrypt.go#L32)<br>[pkg/cluster/encrypt.go:61](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/pkg/cluster/encrypt.go#L61) |
| AES-128-GCM | [manifests/metrics-server/metrics-server-deployment.yaml:53](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/manifests/metrics-server/metrics-server-deployment.yaml#L53) |
| AES-256-CBC | [contrib/util/diagnostics.sh:236](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/contrib/util/diagnostics.sh#L236)<br>[contrib/util/fetch-diags.sh:66](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/contrib/util/fetch-diags.sh#L66) |
| AES-256-GCM | [manifests/metrics-server/metrics-server-deployment.yaml:53](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/manifests/metrics-server/metrics-server-deployment.yaml#L53) |
| AES-GCM | [pkg/cluster/encrypt.go:37](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/pkg/cluster/encrypt.go#L37)<br>[pkg/cluster/encrypt.go:66](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/pkg/cluster/encrypt.go#L66) |
| ChaCha20-Poly1305 | [manifests/metrics-server/metrics-server-deployment.yaml:53](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/manifests/metrics-server/metrics-server-deployment.yaml#L53) |
| ECDHE | [manifests/metrics-server/metrics-server-deployment.yaml:53](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/manifests/metrics-server/metrics-server-deployment.yaml#L53) |
| ECDSA | [manifests/metrics-server/metrics-server-deployment.yaml:53](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/manifests/metrics-server/metrics-server-deployment.yaml#L53) |
| PBKDF2-SHA-1 | [pkg/cluster/encrypt.go:31](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/pkg/cluster/encrypt.go#L31)<br>[pkg/cluster/encrypt.go:60](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/pkg/cluster/encrypt.go#L60) |
| RSA-4096 | [contrib/util/diagnostics.sh:23](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/contrib/util/diagnostics.sh#L23) |
| RSA-PKCS1-1.5 | [manifests/metrics-server/metrics-server-deployment.yaml:53](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/manifests/metrics-server/metrics-server-deployment.yaml#L53)<br>[contrib/util/diagnostics.sh:249](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/contrib/util/diagnostics.sh#L249)<br>[contrib/util/fetch-diags.sh:47](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/contrib/util/fetch-diags.sh#L47) |
| scrypt | [pkg/authenticator/hash/scrypt.go:46](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/pkg/authenticator/hash/scrypt.go#L46)<br>[pkg/authenticator/hash/scrypt.go:78](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/pkg/authenticator/hash/scrypt.go#L78) |
| SHA-256 | [contrib/util/check-config.sh:177](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/contrib/util/check-config.sh#L177)<br>[install.sh:479](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/install.sh#L479)<br>[install.sh:569](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/install.sh#L569)<br>and 14 more |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | Go program | [pkg/cluster/https.go:66](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/pkg/cluster/https.go#L66) |
| TLS | Go server | [manifests/metrics-server/metrics-server-deployment.yaml:53](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/manifests/metrics-server/metrics-server-deployment.yaml#L53) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| filippo.io/edwards25519 | v1.2.0 | [go.mod:196](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/go.mod#L196) |
| github.com/cloudflare/circl | v1.6.3 | [go.mod:223](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/go.mod#L223) |
| github.com/decred/dcrd/dcrec/secp256k1 | v4.4.1 | [go.mod:258](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/go.mod#L258) |
| github.com/flynn/noise | v1.1.0 | [go.mod:276](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/go.mod#L276) |
| github.com/go-jose/go-jose | v4.1.7 | [go.mod:281](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/go.mod#L281) |
| github.com/golang-jwt/jwt | v5.3.1 | [go.mod:303](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/go.mod#L303) |
| github.com/google/go-tpm | v0.9.8 | [go.mod:313](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/go.mod#L313) |
| github.com/miekg/pkcs11 | v1.1.2 | [go.mod:374](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/go.mod#L374) |
| github.com/minio/sha256-simd | v1.0.1 | [go.mod:380](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/go.mod#L380) |
| github.com/nats-io/nkeys | v0.4.17 | [go.mod:415](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/go.mod#L415) |
| github.com/pion/dtls | v3.1.16 | [go.mod:430](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/go.mod#L430) |
| github.com/pion/srtp | v3.0.6 | [go.mod:440](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/go.mod#L440) |
| github.com/ProtonMail/go-crypto | v1.4.1 | [go.mod:207](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/go.mod#L207) |
| github.com/quic-go/quic-go | v0.64.1 | [go.mod:454](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/go.mod#L454) |
| github.com/smallstep/pkcs7 | v0.2.1 | [go.mod:462](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/go.mod#L462) |
| golang.org/x/crypto | v0.54.0 | [go.mod:149](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/go.mod#L149) |
| gopkg.in/go-jose/go-jose.v2 | v2.6.3 | [go.mod:517](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/go.mod#L517) |
| lukechampine.com/blake3 | v1.5.1 | [go.mod:537](https://github.com/k3s-io/k3s/blob/7543011913203918f19d4049d8cc58ab42d67605/go.mod#L537) |

See [about these files](../../../README.md#about-these-files).
