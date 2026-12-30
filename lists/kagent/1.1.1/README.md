# kagent 1.1.1

The cryptography in the source of [kagent](https://github.com/kagent-dev/kagent) 1.1.1, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[kagent.cbom.json](kagent.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, the package manager Yarn and the folders `scripts` and `.github`. The file has these places, too. The scan did not read `scripts/get-kagent` and `scripts/get-kagent_test.sh`.

Make it yourself:

```
git clone --depth 1 --branch v1.1.1 https://github.com/kagent-dev/kagent
npx qnsqy-cbom scan kagent --ignore scripts/get-kagent --ignore scripts/get-kagent_test.sh --target-name kagent --target-version 1.1.1 --output kagent.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| ECDHE-P-256 | [go/core/pkg/install/bundled_postgres.yaml:29](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/core/pkg/install/bundled_postgres.yaml#L29) |
| ECDHE-P-384 | [go/core/pkg/install/bundled_postgres.yaml:29](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/core/pkg/install/bundled_postgres.yaml#L29) |
| ECDSA-P-256-SHA-256 | [go/core/internal/substrate/actor_jwt.go:170](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/core/internal/substrate/actor_jwt.go#L170) |
| ECDSA-P-384 | [go/core/pkg/install/substrate_init.go:214](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/core/pkg/install/substrate_init.go#L214)<br>[go/core/pkg/install/substrate_init.go:278](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/core/pkg/install/substrate_init.go#L278) |
| ECDSA-P-384-SHA-384 | [go/core/internal/substrate/actor_jwt.go:170](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/core/internal/substrate/actor_jwt.go#L170) |
| Ed25519 | [go/core/pkg/install/substrate_init.go:208](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/core/pkg/install/substrate_init.go#L208) |
| EdDSA | [go/core/internal/service/session/push_jwt.go:378](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/core/internal/service/session/push_jwt.go#L378) |
| MD5 | [python/packages/kagent-langgraph/src/kagent/langgraph/&#95;converters.py:77](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/python/packages/kagent-langgraph/src/kagent/langgraph/_converters.py#L77) |
| ML-KEM-768 | [go/core/pkg/install/bundled_postgres.yaml:29](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/core/pkg/install/bundled_postgres.yaml#L29) |
| RSA-PKCS1-1.5-SHA-256 | [go/core/internal/substrate/actor_jwt.go:170](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/core/internal/substrate/actor_jwt.go#L170) |
| RSA-PKCS1-1.5-SHA-384 | [go/core/internal/substrate/actor_jwt.go:170](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/core/internal/substrate/actor_jwt.go#L170) |
| RSA-PKCS1-1.5-SHA-512 | [go/core/internal/substrate/actor_jwt.go:170](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/core/internal/substrate/actor_jwt.go#L170) |
| SHA-256 | [go/Makefile:82](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/Makefile#L82)<br>[go/Makefile:88](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/Makefile#L88)<br>[go/Makefile:94](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/Makefile#L94)<br>and 34 more |
| x25519 | [go/core/pkg/install/bundled_postgres.yaml:29](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/core/pkg/install/bundled_postgres.yaml#L29) |
| X25519MLKEM768 | [go/core/pkg/install/bundled_postgres.yaml:29](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/core/pkg/install/bundled_postgres.yaml#L29) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | PostgreSQL | [go/core/pkg/install/bundled_postgres.yaml:29](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/core/pkg/install/bundled_postgres.yaml#L29) |
| TLS | code | [python/packages/kagent-adk/src/kagent/adk/models/&#95;sap_ai_core.py:184](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/python/packages/kagent-adk/src/kagent/adk/models/_sap_ai_core.py#L184)<br>[python/packages/kagent-adk/src/kagent/adk/models/&#95;sap_ai_core.py:189](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/python/packages/kagent-adk/src/kagent/adk/models/_sap_ai_core.py#L189)<br>[python/packages/kagent-adk/src/kagent/adk/models/&#95;ssl.py:211](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/python/packages/kagent-adk/src/kagent/adk/models/_ssl.py#L211)<br>and 1 more |
| TLS 1.2 and 1.3 | Go program | [go/adk/pkg/controllerclient/client.go:66](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/adk/pkg/controllerclient/client.go#L66) |
| TLS 1.2 and 1.3 | Go program | [go/api/client/grpc.go:178](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/api/client/grpc.go#L178) |
| TLS 1.2 and 1.3 | Go program | [go/core/internal/grpcserver/server.go:315](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/core/internal/grpcserver/server.go#L315) |
| TLS 1.2 and 1.3 | Go program | [go/core/internal/substrate/client.go:73](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/core/internal/substrate/client.go#L73) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| Authlib | 1.9.11 | [python/uv.lock:383](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/python/uv.lock#L383) |
| bcrypt | 5.0.0 | [python/uv.lock:460](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/python/uv.lock#L460) |
| github.com/decred/dcrd/dcrec/secp256k1 | v4.4.1 | [go/go.mod:194](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/go.mod#L194) |
| github.com/golang-jwt/jwt | v5.4.0 | [go/go.mod:28](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/go.mod#L28) |
| github.com/lestrrat-go/jwx | v1.2.31 | [go/go.mod:41](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/go.mod#L41) |
| golang.org/x/crypto | v0.60.0 | [go/go.mod:447](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/go/go.mod#L447) |
| joserfc | 1.7.4 | [python/uv.lock:1751](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/python/uv.lock#L1751) |
| pyca/cryptography | 51.0.1 | [python/uv.lock:842](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/python/uv.lock#L842) |
| PyJWT | 2.15.1 | [python/uv.lock:3988](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/python/uv.lock#L3988) |
| pyOpenSSL | &#62;=26.0.0 (asked for) | [python/pyproject.toml:28](https://github.com/kagent-dev/kagent/blob/1728858c3b60e94f5c637b3cd3227310f859ba94/python/pyproject.toml#L28) |

See [about these files](../../../README.md#about-these-files).
