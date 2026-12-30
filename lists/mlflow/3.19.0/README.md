# MLflow 3.19.0

The cryptography in the source of [MLflow](https://github.com/mlflow/mlflow) 3.19.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[mlflow.cbom.json](mlflow.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, examples, documentation, the package manager Yarn and the folders `scripts` and `.github`. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v3.19.0 https://github.com/mlflow/mlflow
npx qnsqy-cbom scan mlflow --target-name MLflow --target-version 3.19.0 --output mlflow.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128-CBC | [mlflow/store/model_registry/dbmodels/models.py:300](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/store/model_registry/dbmodels/models.py#L300)<br>[mlflow/store/model_registry/dbmodels/models.py:301](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/store/model_registry/dbmodels/models.py#L301) |
| AES-256-GCM | [mlflow/utils/crypto.py:261](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/utils/crypto.py#L261) |
| AES-GCM | [mlflow/utils/crypto.py:309](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/utils/crypto.py#L309)<br>[mlflow/utils/crypto.py:349](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/utils/crypto.py#L349) |
| HMAC-SHA-256 | [mlflow/server/assistant/delegation.py:40](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/assistant/delegation.py#L40)<br>[mlflow/server/auth/&#95;&#95;init&#95;&#95;.py:624](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/auth/__init__.py#L624)<br>[mlflow/server/issue_merge_api.py:70](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/issue_merge_api.py#L70)<br>and 3 more |
| MD5 | [mlflow/data/digest_utils.py:143](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/data/digest_utils.py#L143)<br>[mlflow/data/evaluation_dataset.py:426](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/data/evaluation_dataset.py#L426)<br>[mlflow/demo/generators/evaluation.py:114](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/demo/generators/evaluation.py#L114)<br>and 7 more |
| PBKDF2-SHA-256 | [mlflow/utils/crypto.py:204](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/utils/crypto.py#L204) |
| RSA | [dev/setup-ssh.sh:2](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/dev/setup-ssh.sh#L2) |
| SHA-1 | [mlflow/pyfunc/&#95;&#95;init&#95;&#95;.py:2787](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/pyfunc/__init__.py#L2787)<br>[mlflow/utils/conda.py:66](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/utils/conda.py#L66)<br>[mlflow/utils/conda.py:73](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/utils/conda.py#L73)<br>and 1 more |
| SHA-256 | [bin/install.py:225](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/bin/install.py#L225)<br>[libs/typescript/core/src/exporters/wal/paths.ts:73](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/libs/typescript/core/src/exporters/wal/paths.ts#L73)<br>[mlflow/assistant/config.py:34](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/assistant/config.py#L34)<br>and 24 more |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| @peculiar/webcrypto | 1.4.0 | [mlflow/server/js/yarn.lock:5754](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L5754) |
| Authlib | 1.9.11 | [uv.lock:413](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/uv.lock#L413) |
| bcrypt | 5.1.0 | [uv.lock:699](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/uv.lock#L699) |
| browserify-aes | 1.2.0 | [mlflow/server/js/yarn.lock:13957](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L13957) |
| browserify-cipher | 1.0.1 | [mlflow/server/js/yarn.lock:13971](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L13971) |
| browserify-des | 1.0.2 | [mlflow/server/js/yarn.lock:13982](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L13982) |
| browserify-rsa | 4.0.1 | [mlflow/server/js/yarn.lock:13994](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L13994) |
| browserify-rsa | 4.1.1 | [mlflow/server/js/yarn.lock:14004](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L14004) |
| browserify-sign | 4.2.5 | [mlflow/server/js/yarn.lock:14015](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L14015) |
| create-ecdh | 4.0.4 | [mlflow/server/js/yarn.lock:15597](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L15597) |
| create-hash | 1.2.0 | [mlflow/server/js/yarn.lock:15607](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L15607) |
| create-hmac | 1.1.7 | [mlflow/server/js/yarn.lock:15620](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L15620) |
| crypto-browserify | 3.12.1 | [mlflow/server/js/yarn.lock:15683](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L15683) |
| des.js | 1.0.0 | [mlflow/server/js/yarn.lock:16902](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L16902) |
| diffie-hellman | 5.0.3 | [mlflow/server/js/yarn.lock:17044](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L17044) |
| elliptic | 6.6.1 | [mlflow/server/js/yarn.lock:17495](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L17495) |
| evp_bytestokey | 1.0.3 | [mlflow/server/js/yarn.lock:18921](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L18921) |
| hash.js | 1.1.7 | [mlflow/server/js/yarn.lock:20878](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L20878) |
| hmac-drbg | 1.0.1 | [mlflow/server/js/yarn.lock:21058](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L21058) |
| ItsDangerous | 2.2.0 | [uv.lock:2959](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/uv.lock#L2959) |
| jose | 4.15.5 | [mlflow/server/js/yarn.lock:23794](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L23794) |
| jose | 6.2.3 | [libs/typescript/package-lock.json:6415](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/libs/typescript/package-lock.json#L6415) |
| joserfc | 1.8.0 | [uv.lock:3159](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/uv.lock#L3159) |
| jwa | 2.0.1 | [libs/typescript/package-lock.json:6535](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/libs/typescript/package-lock.json#L6535) |
| jws | 4.0.0 | [libs/typescript/package-lock.json:6545](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/libs/typescript/package-lock.json#L6545) |
| md5.js | 1.3.5 | [mlflow/server/js/yarn.lock:24878](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L24878) |
| node-forge | 1.3.3 | [mlflow/server/js/yarn.lock:26385](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L26385) |
| paramiko | 3.5.1 | [uv.lock:5760](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/uv.lock#L5760) |
| pbkdf2 | 3.0.17 | [mlflow/server/js/yarn.lock:27747](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L27747) |
| pbkdf2 | 3.1.5 | [mlflow/server/js/yarn.lock:27760](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L27760) |
| public-encrypt | 4.0.3 | [mlflow/server/js/yarn.lock:29295](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L29295) |
| pyca/cryptography | 46.0.7 | [uv.lock:1539](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/uv.lock#L1539) |
| PyCryptodome | 4.7.0 | [uv.lock:6487](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/uv.lock#L6487) |
| PyJWT | 2.15.1 | [uv.lock:6710](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/uv.lock#L6710) |
| PyNaCl | 1.6.2 | [uv.lock:6797](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/uv.lock#L6797) |
| pyOpenSSL | 26.0.0 | [uv.lock:6903](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/uv.lock#L6903) |
| ripemd160 | 2.0.2 | [mlflow/server/js/yarn.lock:31878](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L31878) |
| ripemd160 | 2.0.3 | [mlflow/server/js/yarn.lock:31888](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L31888) |
| selfsigned | 2.4.1 | [mlflow/server/js/yarn.lock:32233](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L32233) |
| sha.js | 2.4.12 | [mlflow/server/js/yarn.lock:32471](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L32471) |
| webcrypto-core | 1.7.5 | [mlflow/server/js/yarn.lock:36189](https://github.com/mlflow/mlflow/blob/07ebabf4878426771cb360ca7febdf2b6ad497a3/mlflow/server/js/yarn.lock#L36189) |

See [about these files](../../../README.md#about-these-files).
