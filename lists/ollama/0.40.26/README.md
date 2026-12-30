# Ollama 0.40.26

The cryptography in the source of [Ollama](https://github.com/ollama/ollama) 0.40.26, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[ollama.cbom.json](ollama.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v0.40.26 https://github.com/ollama/ollama
npx qnsqy-cbom scan ollama --target-name Ollama --target-version 0.40.26 --output ollama.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| Ed25519 | [cmd/cmd.go:2392](https://github.com/ollama/ollama/blob/e26e8ad74e547a85e3c723c7410cee2ffe87cedf/cmd/cmd.go#L2392) |
| MD5 | [app/wintray/tray.go:436](https://github.com/ollama/ollama/blob/e26e8ad74e547a85e3c723c7410cee2ffe87cedf/app/wintray/tray.go#L436)<br>[server/upload.go:185](https://github.com/ollama/ollama/blob/e26e8ad74e547a85e3c723c7410cee2ffe87cedf/server/upload.go#L185)<br>[server/upload.go:230](https://github.com/ollama/ollama/blob/e26e8ad74e547a85e3c723c7410cee2ffe87cedf/server/upload.go#L230)<br>and 3 more |
| SHA-256 | [app/store/image.go:72](https://github.com/ollama/ollama/blob/e26e8ad74e547a85e3c723c7410cee2ffe87cedf/app/store/image.go#L72)<br>[app/updater/updater.go:292](https://github.com/ollama/ollama/blob/e26e8ad74e547a85e3c723c7410cee2ffe87cedf/app/updater/updater.go#L292)<br>[cmd/create_safetensors_remote.go:125](https://github.com/ollama/ollama/blob/e26e8ad74e547a85e3c723c7410cee2ffe87cedf/cmd/create_safetensors_remote.go#L125)<br>and 29 more |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| github.com/quic-go/quic-go | v0.64.1 | [go.mod:63](https://github.com/ollama/ollama/blob/e26e8ad74e547a85e3c723c7410cee2ffe87cedf/go.mod#L63) |
| golang.org/x/crypto | v0.60.0 | [go.mod:91](https://github.com/ollama/ollama/blob/e26e8ad74e547a85e3c723c7410cee2ffe87cedf/go.mod#L91) |

See [about these files](../../../README.md#about-these-files).
