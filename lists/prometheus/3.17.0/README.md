# Prometheus 3.17.0

The cryptography in the source of [Prometheus](https://github.com/prometheus/prometheus) 3.17.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[prometheus.cbom.json](prometheus.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, examples and the folder `scripts`. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v3.17.0 https://github.com/prometheus/prometheus
npx qnsqy-cbom scan prometheus --target-name Prometheus --target-version 3.17.0 --output prometheus.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| MD5 | [model/relabel/relabel.go:417](https://github.com/prometheus/prometheus/blob/09044a3c117f4690a75518ae0ef591a9c7181939/model/relabel/relabel.go#L417)<br>[notifier/alertmanagerset.go:130](https://github.com/prometheus/prometheus/blob/09044a3c117f4690a75518ae0ef591a9c7181939/notifier/alertmanagerset.go#L130)<br>[storage/remote/storage.go:241](https://github.com/prometheus/prometheus/blob/09044a3c117f4690a75518ae0ef591a9c7181939/storage/remote/storage.go#L241) |
| SHA-256 | [config/reload.go:34](https://github.com/prometheus/prometheus/blob/09044a3c117f4690a75518ae0ef591a9c7181939/config/reload.go#L34)<br>[web/api/v1/api.go:2462](https://github.com/prometheus/prometheus/blob/09044a3c117f4690a75518ae0ef591a9c7181939/web/api/v1/api.go#L2462) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| github.com/golang-jwt/jwt | v5.3.1 | [compliance/go.mod:48](https://github.com/prometheus/prometheus/blob/09044a3c117f4690a75518ae0ef591a9c7181939/compliance/go.mod#L48)<br>[go.mod:200](https://github.com/prometheus/prometheus/blob/09044a3c117f4690a75518ae0ef591a9c7181939/go.mod#L200) |
| github.com/quic-go/quic-go | v0.64.0 | [internal/tools/go.mod:66](https://github.com/prometheus/prometheus/blob/09044a3c117f4690a75518ae0ef591a9c7181939/internal/tools/go.mod#L66) |
| github.com/youmark/pkcs8 | v0.0.0-20240726163527-a2c0da244d78 | [go.mod:121](https://github.com/prometheus/prometheus/blob/09044a3c117f4690a75518ae0ef591a9c7181939/go.mod#L121) |
| golang.org/x/crypto | v0.59.0 | [compliance/go.mod:90](https://github.com/prometheus/prometheus/blob/09044a3c117f4690a75518ae0ef591a9c7181939/compliance/go.mod#L90)<br>[go.mod:254](https://github.com/prometheus/prometheus/blob/09044a3c117f4690a75518ae0ef591a9c7181939/go.mod#L254)<br>[internal/tools/go.mod:92](https://github.com/prometheus/prometheus/blob/09044a3c117f4690a75518ae0ef591a9c7181939/internal/tools/go.mod#L92) |
| node-forge | 1.4.0 | [web/ui/react-app/pnpm-lock.yaml:4393](https://github.com/prometheus/prometheus/blob/09044a3c117f4690a75518ae0ef591a9c7181939/web/ui/react-app/pnpm-lock.yaml#L4393) |
| selfsigned | 2.4.1 | [web/ui/react-app/pnpm-lock.yaml:5481](https://github.com/prometheus/prometheus/blob/09044a3c117f4690a75518ae0ef591a9c7181939/web/ui/react-app/pnpm-lock.yaml#L5481) |

See [about these files](../../../README.md#about-these-files).
