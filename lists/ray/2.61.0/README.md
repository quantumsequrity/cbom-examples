# Ray 2.61.0

The cryptography in the source of [Ray](https://github.com/ray-project/ray) 2.61.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[ray.cbom.json](ray.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, examples, documentation and the folders `ci`, `release` and `.buildkite`. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch ray-2.61.0 https://github.com/ray-project/ray
npx qnsqy-cbom scan ray --target-name Ray --target-version 2.61.0 --output ray.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| BLAKE2b-64 | [python/ray/data/dataset.py:3526](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/ray/data/dataset.py#L3526)<br>[python/ray/llm/&#95;internal/serve/routing_policies/kv_aware/kv_token_tracker.py:55](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/ray/llm/_internal/serve/routing_policies/kv_aware/kv_token_tracker.py#L55) |
| MD5 | [python/ray/autoscaler/&#95;private/&#95;azure/config.py:614](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/ray/autoscaler/_private/_azure/config.py#L614)<br>[python/ray/data/&#95;internal/datasource/iceberg_datasink.py:222](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/ray/data/_internal/datasource/iceberg_datasink.py#L222)<br>[python/ray/data/&#95;internal/datasource/iceberg_datasink.py:342](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/ray/data/_internal/datasource/iceberg_datasink.py#L342)<br>and 1 more |
| RSA-2048 | [python/ray/&#95;common/tls_utils.py:35](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/ray/_common/tls_utils.py#L35)<br>[python/ray/autoscaler/&#95;private/util.py:1017](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/ray/autoscaler/_private/util.py#L1017) |
| RSA-4096 | [python/ray/autoscaler/&#95;private/vsphere/config.py:128](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/ray/autoscaler/_private/vsphere/config.py#L128) |
| SHA-1 | [python/ray/&#95;common/runtime_env_uri.py:149](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/ray/_common/runtime_env_uri.py#L149)<br>[python/ray/&#95;private/runtime_env/conda.py:210](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/ray/_private/runtime_env/conda.py#L210)<br>[python/ray/&#95;private/runtime_env/conda_utils.py:83](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/ray/_private/runtime_env/conda_utils.py#L83)<br>and 4 more |
| SHA-256 | [python/ray/&#95;common/tls_utils.py:63](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/ray/_common/tls_utils.py#L63)<br>[python/ray/&#95;private/function_manager.py:170](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/ray/_private/function_manager.py#L170)<br>[python/ray/air/&#95;internal/filelock.py:30](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/ray/air/_internal/filelock.py#L30)<br>and 37 more |
| SHAKE128 | [python/ray/&#95;private/function_manager.py:75](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/ray/_private/function_manager.py#L75) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | code | [python/ray/dashboard/modules/dashboard_sdk.py:256](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/ray/dashboard/modules/dashboard_sdk.py#L256) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| argon2-cffi | 25.1.0 | [python/requirements_compiled.txt:116](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/requirements_compiled.txt#L116)<br>[python/requirements_compiled_py3.14.txt:101](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/requirements_compiled_py3.14.txt#L101) |
| argon2-cffi-bindings | 25.1.0 | [python/requirements_compiled.txt:118](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/requirements_compiled.txt#L118)<br>[python/requirements_compiled_py3.14.txt:103](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/requirements_compiled_py3.14.txt#L103) |
| ItsDangerous | 2.2.0 | [python/requirements_compiled.txt:899](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/requirements_compiled.txt#L899)<br>[python/requirements_compiled_py3.14.txt:822](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/requirements_compiled_py3.14.txt#L822) |
| joserfc | 1.5.0 | [python/requirements_compiled.txt:941](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/requirements_compiled.txt#L941)<br>[python/requirements_compiled_py3.14.txt:863](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/requirements_compiled_py3.14.txt#L863) |
| jwcrypto | 1.5.7 | [python/requirements_compiled.txt:1016](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/requirements_compiled.txt#L1016)<br>[python/requirements_compiled_py3.14.txt:938](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/requirements_compiled_py3.14.txt#L938) |
| node-forge | 1.3.1 | [python/ray/dashboard/client/package-lock.json:12198](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/ray/dashboard/client/package-lock.json#L12198) |
| pyca/cryptography | 44.0.3 | [python/requirements_compiled.txt:409](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/requirements_compiled.txt#L409) |
| pyca/cryptography | 47.0.0 | [python/requirements_compiled_py3.14.txt:372](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/requirements_compiled_py3.14.txt#L372) |
| PyJWT | 2.12.1 | [python/requirements_compiled.txt:1781](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/requirements_compiled.txt#L1781)<br>[python/requirements_compiled_py3.14.txt:1640](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/requirements_compiled_py3.14.txt#L1640) |
| pyOpenSSL | 25.1.0 | [python/requirements_compiled.txt:1803](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/requirements_compiled.txt#L1803) |
| pyOpenSSL | 26.2.0 | [python/requirements_compiled_py3.14.txt:1657](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/requirements_compiled_py3.14.txt#L1657) |
| Python-RSA | 4.7.2 | [python/requirements_compiled.txt:2102](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/requirements_compiled.txt#L2102)<br>[python/requirements_compiled_py3.14.txt:1926](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/requirements_compiled_py3.14.txt#L1926) |
| selfsigned | 2.1.1 | [python/ray/dashboard/client/package-lock.json:16111](https://github.com/ray-project/ray/blob/57eb4449db0fd947ffd304817e4e063bcf7adeb3/python/ray/dashboard/client/package-lock.json#L16111) |

See [about these files](../../../README.md#about-these-files).
