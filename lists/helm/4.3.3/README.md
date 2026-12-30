# Helm 4.3.3

The cryptography in the source of [Helm](https://github.com/helm/helm) 4.3.3, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[helm.cbom.json](helm.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, the keys of the makers (`KEYS`) and the folder `scripts`. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v4.3.3 https://github.com/helm/helm
npx qnsqy-cbom scan helm --target-name Helm --target-version 4.3.3 --output helm.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| SHA-256 | [internal/plugin/signing_info.go:150](https://github.com/helm/helm/blob/cd79a8946f4c14b5c153fe988f14d0b2fe32f11c/internal/plugin/signing_info.go#L150)<br>[pkg/downloader/chart_downloader.go:272](https://github.com/helm/helm/blob/cd79a8946f4c14b5c153fe988f14d0b2fe32f11c/pkg/downloader/chart_downloader.go#L272)<br>[pkg/downloader/manager.go:913](https://github.com/helm/helm/blob/cd79a8946f4c14b5c153fe988f14d0b2fe32f11c/pkg/downloader/manager.go#L913)<br>and 1 more |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| github.com/cloudflare/circl | v1.6.3 | [go.mod:65](https://github.com/helm/helm/blob/cd79a8946f4c14b5c153fe988f14d0b2fe32f11c/go.mod#L65) |
| github.com/go-jose/go-jose | v4.1.4 | [go.mod:81](https://github.com/helm/helm/blob/cd79a8946f4c14b5c153fe988f14d0b2fe32f11c/go.mod#L81) |
| github.com/ProtonMail/go-crypto | v1.4.1 | [go.mod:13](https://github.com/helm/helm/blob/cd79a8946f4c14b5c153fe988f14d0b2fe32f11c/go.mod#L13) |
| golang.org/x/crypto | v0.58.0 | [go.mod:38](https://github.com/helm/helm/blob/cd79a8946f4c14b5c153fe988f14d0b2fe32f11c/go.mod#L38) |

See [about these files](../../../README.md#about-these-files).
