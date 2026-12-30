# Moby 29.10.2

The cryptography in the source of [Moby](https://github.com/moby/moby) 29.10.2, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[moby.cbom.json](moby.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, documentation and the folder `.github`. The file has these places too, and also 1 certificate and 1 public key, which the tables do not show. The scan did not read `vendor`.

Make it yourself:

```
git clone --depth 1 --branch docker-v29.10.2 https://github.com/moby/moby
npx qnsqy-cbom scan moby --ignore '**/vendor/**' --target-name Moby --target-version 29.10.2 --output moby.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| ECDSA-P-256 | [api/openapi.yaml:4007](https://github.com/moby/moby/blob/d47b4722349508a1cdad9fe684a649feedec33de/api/openapi.yaml#L4007)<br>[api/swagger.yaml:3903](https://github.com/moby/moby/blob/d47b4722349508a1cdad9fe684a649feedec33de/api/swagger.yaml#L3903) |
| ECDSA-P-256-SHA-256 | [api/openapi.yaml:4007](https://github.com/moby/moby/blob/d47b4722349508a1cdad9fe684a649feedec33de/api/openapi.yaml#L4007)<br>[api/swagger.yaml:3903](https://github.com/moby/moby/blob/d47b4722349508a1cdad9fe684a649feedec33de/api/swagger.yaml#L3903) |
| HMAC-SHA-256 | [daemon/internal/distribution/metadata/v2_metadata_service.go:46](https://github.com/moby/moby/blob/d47b4722349508a1cdad9fe684a649feedec33de/daemon/internal/distribution/metadata/v2_metadata_service.go#L46)<br>[daemon/internal/distribution/metadata/v2_metadata_service.go:64](https://github.com/moby/moby/blob/d47b4722349508a1cdad9fe684a649feedec33de/daemon/internal/distribution/metadata/v2_metadata_service.go#L64) |
| MD5 | [daemon/libnetwork/cmd/ssd/ssd.py:169](https://github.com/moby/moby/blob/d47b4722349508a1cdad9fe684a649feedec33de/daemon/libnetwork/cmd/ssd/ssd.py#L169) |
| SHA-256 | [contrib/download-frozen-image-v2.sh:115](https://github.com/moby/moby/blob/d47b4722349508a1cdad9fe684a649feedec33de/contrib/download-frozen-image-v2.sh#L115)<br>[daemon/builder/dockerfile/internals.go:227](https://github.com/moby/moby/blob/d47b4722349508a1cdad9fe684a649feedec33de/daemon/builder/dockerfile/internals.go#L227)<br>[daemon/builder/remotecontext/filehash.go:30](https://github.com/moby/moby/blob/d47b4722349508a1cdad9fe684a649feedec33de/daemon/builder/remotecontext/filehash.go#L30)<br>and 7 more |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS 1.2 | code | [Dockerfile.windows:218](https://github.com/moby/moby/blob/d47b4722349508a1cdad9fe684a649feedec33de/Dockerfile.windows#L218) |
| TLS 1.2 and 1.3 | Go program | [client/client_options.go:261](https://github.com/moby/moby/blob/d47b4722349508a1cdad9fe684a649feedec33de/client/client_options.go#L261) |
| TLS 1.2 and 1.3 | Go program | [client/client_options.go:306](https://github.com/moby/moby/blob/d47b4722349508a1cdad9fe684a649feedec33de/client/client_options.go#L306) |
| TLS 1.2 and 1.3 | Go program | [daemon/hosts.go:156](https://github.com/moby/moby/blob/d47b4722349508a1cdad9fe684a649feedec33de/daemon/hosts.go#L156) |
| TLS 1.2 and 1.3 | Go program | [daemon/logger/syslog/internal/srslog/srslog.go:75](https://github.com/moby/moby/blob/d47b4722349508a1cdad9fe684a649feedec33de/daemon/logger/syslog/internal/srslog/srslog.go#L75) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| github.com/cloudflare/cfssl | v1.6.5 | [go.mod:28](https://github.com/moby/moby/blob/d47b4722349508a1cdad9fe684a649feedec33de/go.mod#L28) |
| github.com/cloudflare/circl | v1.6.3 | [go.mod:160](https://github.com/moby/moby/blob/d47b4722349508a1cdad9fe684a649feedec33de/go.mod#L160) |
| github.com/digitorus/pkcs7 | v0.0.0-20230818184609-3a137a874352 | [go.mod:174](https://github.com/moby/moby/blob/d47b4722349508a1cdad9fe684a649feedec33de/go.mod#L174) |
| github.com/fernet/fernet-go | v0.0.0-20240119011108-303da6aec611 | [go.mod:180](https://github.com/moby/moby/blob/d47b4722349508a1cdad9fe684a649feedec33de/go.mod#L180) |
| github.com/golang-jwt/jwt | v5.3.1 | [go.mod:210](https://github.com/moby/moby/blob/d47b4722349508a1cdad9fe684a649feedec33de/go.mod#L210) |
| github.com/ProtonMail/go-crypto | v1.4.1 | [go.mod:139](https://github.com/moby/moby/blob/d47b4722349508a1cdad9fe684a649feedec33de/go.mod#L139) |
| github.com/youmark/pkcs8 | v0.0.0-20240726163527-a2c0da244d78 | [go.mod:275](https://github.com/moby/moby/blob/d47b4722349508a1cdad9fe684a649feedec33de/go.mod#L275) |
| golang.org/x/crypto | v0.60.0 | [go.mod:298](https://github.com/moby/moby/blob/d47b4722349508a1cdad9fe684a649feedec33de/go.mod#L298) |

See [about these files](../../../README.md#about-these-files).
