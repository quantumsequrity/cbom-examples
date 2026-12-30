# Cilium 1.20.6

The cryptography in the source of [Cilium](https://github.com/cilium/cilium) 1.20.6, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[cilium.cbom.json](cilium.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, examples, documentation and the folders `scripts` and `.github`. The file has these places, too. The scan did not read `vendor`.

Make it yourself:

```
git clone --depth 1 --branch v1.20.6 https://github.com/cilium/cilium
npx qnsqy-cbom scan cilium --ignore '**/vendor/**' --target-name Cilium --target-version 1.20.6 --output cilium.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128-GCM | [api/v1/health/server/server.go:432](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/health/server/server.go#L432)<br>[api/v1/health/server/server.go:433](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/health/server/server.go#L433)<br>[api/v1/kvstoremesh/server/server.go:429](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/kvstoremesh/server/server.go#L429)<br>and 7 more |
| AES-256-GCM | [api/v1/health/server/server.go:430](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/health/server/server.go#L430)<br>[api/v1/health/server/server.go:431](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/health/server/server.go#L431)<br>[api/v1/kvstoremesh/server/server.go:427](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/kvstoremesh/server/server.go#L427)<br>and 7 more |
| ChaCha20-Poly1305 | [api/v1/health/server/server.go:434](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/health/server/server.go#L434)<br>[api/v1/health/server/server.go:435](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/health/server/server.go#L435)<br>[api/v1/kvstoremesh/server/server.go:431](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/kvstoremesh/server/server.go#L431)<br>and 7 more |
| ECDHE | [api/v1/health/server/server.go:430](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/health/server/server.go#L430)<br>[api/v1/health/server/server.go:431](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/health/server/server.go#L431)<br>[api/v1/health/server/server.go:432](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/health/server/server.go#L432)<br>and 27 more |
| ECDHE-P-256 | [api/v1/health/server/server.go:423](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/health/server/server.go#L423)<br>[api/v1/kvstoremesh/server/server.go:420](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/kvstoremesh/server/server.go#L420)<br>[api/v1/operator/server/server.go:426](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/operator/server/server.go#L426)<br>and 2 more |
| ECDSA | [api/v1/health/server/server.go:430](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/health/server/server.go#L430)<br>[api/v1/health/server/server.go:432](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/health/server/server.go#L432)<br>[api/v1/health/server/server.go:434](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/health/server/server.go#L434)<br>and 12 more |
| MD5 | [pkg/hubble/exporter/config_watcher.go:94](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/pkg/hubble/exporter/config_watcher.go#L94)<br>[pkg/hubble/metrics/metric_config_watcher.go:128](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/pkg/hubble/metrics/metric_config_watcher.go#L128) |
| RSA-PKCS1-1.5 | [api/v1/health/server/server.go:431](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/health/server/server.go#L431)<br>[api/v1/health/server/server.go:433](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/health/server/server.go#L433)<br>[api/v1/health/server/server.go:435](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/health/server/server.go#L435)<br>and 12 more |
| SHA-224 | [pkg/policy/api/groups.go:61](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/pkg/policy/api/groups.go#L61) |
| SHA-256 | [bugtool/cmd/helper.go:188](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/bugtool/cmd/helper.go#L188)<br>[hubble/Makefile:60](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/hubble/Makefile#L60)<br>[images/builder/install-protoplugins.sh:36](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/images/builder/install-protoplugins.sh#L36)<br>and 13 more |
| SHA-512 | [pkg/datapath/linux/ipsec/ipsec_linux.go:308](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/pkg/datapath/linux/ipsec/ipsec_linux.go#L308) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | Go program | [pkg/hubble/metrics/cell/server.go:99](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/pkg/hubble/metrics/cell/server.go#L99) |
| TLS | Go program | [pkg/hubble/peer/types/client.go:81](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/pkg/hubble/peer/types/client.go#L81) |
| TLS | Go program | [pkg/hubble/relay/pool/client.go:58](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/pkg/hubble/relay/pool/client.go#L58) |
| TLS | Go program | [pkg/hubble/relay/server/server.go:110](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/pkg/hubble/relay/server/server.go#L110) |
| TLS | Go program | [pkg/hubble/server/server.go:66](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/pkg/hubble/server/server.go#L66) |
| TLS 1.2 and 1.3 | Go program | [api/v1/health/server/server.go:423](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/health/server/server.go#L423) |
| TLS 1.2 and 1.3 | Go program | [api/v1/kvstoremesh/server/server.go:420](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/kvstoremesh/server/server.go#L420) |
| TLS 1.2 and 1.3 | Go program | [api/v1/operator/server/server.go:426](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/operator/server/server.go#L426) |
| TLS 1.2 and 1.3 | Go program | [api/v1/server.gotmpl:432](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/server.gotmpl#L432) |
| TLS 1.2 and 1.3 | Go program | [api/v1/server/server.go:511](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/api/v1/server/server.go#L511) |
| TLS 1.3 | Go program | [operator/metrics/certloader.go:83](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/operator/metrics/certloader.go#L83) |
| TLS 1.3 | Go program | [pkg/auth/mutual_authhandler.go:124](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/pkg/auth/mutual_authhandler.go#L124) |
| TLS 1.3 | Go program | [pkg/auth/mutual_authhandler.go:212](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/pkg/auth/mutual_authhandler.go#L212) |
| TLS 1.3 | Go program | [pkg/crypto/certloader/server.go:136](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/pkg/crypto/certloader/server.go#L136) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| github.com/cloudflare/cfssl | v1.6.5 | [go.mod:30](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/go.mod#L30) |
| github.com/go-jose/go-jose | v4.1.6 | [go.mod:179](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/go.mod#L179) |
| github.com/golang-jwt/jwt | v5.3.1 | [go.mod:199](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/go.mod#L199) |
| golang.org/x/crypto | v0.60.0 | [go.mod:110](https://github.com/cilium/cilium/blob/377d3a6afa357478bf7cabc31ffd86cbc68dab3b/go.mod#L110) |

See [about these files](../../../README.md#about-these-files).
