# Istio 1.32.2

The cryptography in the source of [Istio](https://github.com/istio/istio) 1.32.2, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[istio.cbom.json](istio.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, examples and the folder `scripts`. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch 1.32.2 https://github.com/istio/istio
npx qnsqy-cbom scan istio --target-name Istio --target-version 1.32.2 --output istio.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128-GCM | [pkg/model/fips.go:35](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pkg/model/fips.go#L35)<br>[pkg/model/fips.go:36](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pkg/model/fips.go#L36)<br>[pkg/model/fips.go:79](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pkg/model/fips.go#L79) |
| AES-256-GCM | [pkg/model/fips.go:37](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pkg/model/fips.go#L37)<br>[pkg/model/fips.go:38](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pkg/model/fips.go#L38)<br>[pkg/model/fips.go:79](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pkg/model/fips.go#L79) |
| ECDHE | [pkg/model/fips.go:35](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pkg/model/fips.go#L35)<br>[pkg/model/fips.go:36](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pkg/model/fips.go#L36)<br>[pkg/model/fips.go:37](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pkg/model/fips.go#L37)<br>and 1 more |
| ECDHE-P-256 | [pkg/model/fips.go:61](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pkg/model/fips.go#L61)<br>[pkg/model/fips.go:75](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pkg/model/fips.go#L75) |
| ECDHE-P-384 | [pkg/model/fips.go:75](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pkg/model/fips.go#L75) |
| ECDSA | [pkg/model/fips.go:35](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pkg/model/fips.go#L35)<br>[pkg/model/fips.go:37](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pkg/model/fips.go#L37)<br>[security/pkg/pki/util/generate_cert.go:138](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/security/pkg/pki/util/generate_cert.go#L138)<br>and 1 more |
| ML-KEM-768 | [pkg/model/fips.go:80](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pkg/model/fips.go#L80) |
| RSA | [security/pkg/pki/util/generate_cert.go:152](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/security/pkg/pki/util/generate_cert.go#L152)<br>[security/pkg/pki/util/generate_csr.go:67](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/security/pkg/pki/util/generate_csr.go#L67) |
| RSA-4096 | [tools/certs/Makefile.k8s.mk:72](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/tools/certs/Makefile.k8s.mk#L72)<br>[tools/certs/Makefile.k8s.mk:102](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/tools/certs/Makefile.k8s.mk#L102)<br>[tools/certs/Makefile.selfsigned.mk:37](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/tools/certs/Makefile.selfsigned.mk#L37)<br>and 2 more |
| RSA-PKCS1-1.5 | [pkg/model/fips.go:36](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pkg/model/fips.go#L36)<br>[pkg/model/fips.go:38](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pkg/model/fips.go#L38) |
| SHA-256 | [pilot/pkg/config/file/store.go:466](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pilot/pkg/config/file/store.go#L466)<br>[pilot/pkg/config/kube/gateway/inferencepool_collection.go:488](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pilot/pkg/config/kube/gateway/inferencepool_collection.go#L488)<br>[pkg/filewatcher/worker.go:262](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pkg/filewatcher/worker.go#L262)<br>and 12 more |
| x25519 | [pkg/model/fips.go:80](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pkg/model/fips.go#L80) |
| X25519MLKEM768 | [pkg/model/fips.go:80](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pkg/model/fips.go#L80) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS 1.2 | Go program | [pkg/model/fips.go:58](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pkg/model/fips.go#L58) |
| TLS 1.2 and 1.3 | Go program | [istioctl/pkg/kubeinject/kubeinject.go:95](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/istioctl/pkg/kubeinject/kubeinject.go#L95)<br>[istioctl/pkg/xds/google.go:115](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/istioctl/pkg/xds/google.go#L115)<br>[pilot/pkg/bootstrap/server.go:832](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pilot/pkg/bootstrap/server.go#L832)<br>and 6 more |
| TLS 1.3 | Go program | [pkg/model/fips.go:78](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/pkg/model/fips.go#L78) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| github.com/decred/dcrd/dcrec/secp256k1 | v4.4.0 | [go.mod:140](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/go.mod#L140) |
| github.com/go-jose/go-jose | v4.1.9 | [go.mod:29](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/go.mod#L29) |
| github.com/lestrrat-go/jwx | v1.2.31 | [go.mod:48](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/go.mod#L48) |
| github.com/quic-go/quic-go | v0.66.0 | [go.mod:64](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/go.mod#L64) |
| golang.org/x/crypto | v0.61.0 | [go.mod:220](https://github.com/istio/istio/blob/6aa211025f72fd9e96f37d3b0b3a8502dedafacc/go.mod#L220) |

See [about these files](../../../README.md#about-these-files).
