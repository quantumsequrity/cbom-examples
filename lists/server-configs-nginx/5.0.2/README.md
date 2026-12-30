# Nginx Server Configs 5.0.2

The cryptography in the source of [Nginx Server Configs](https://github.com/h5bp/server-configs-nginx) 5.0.2, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[server-configs-nginx.cbom.json](server-configs-nginx.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below name everything in it. The scan did not read `CHANGELOG.md`.

Make it yourself:

```
git clone --depth 1 --branch 5.0.2 https://github.com/h5bp/server-configs-nginx
npx qnsqy-cbom scan server-configs-nginx --ignore CHANGELOG.md --target-name "Nginx Server Configs" --target-version 5.0.2 --output server-configs-nginx.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES | [h5bp/tls/policy_balanced.conf:17](https://github.com/h5bp/server-configs-nginx/blob/5318c401154d489729f8de1befed410cbce1a6f7/h5bp/tls/policy_balanced.conf#L17) |
| ChaCha20-Poly1305 | [h5bp/tls/policy_balanced.conf:17](https://github.com/h5bp/server-configs-nginx/blob/5318c401154d489729f8de1befed410cbce1a6f7/h5bp/tls/policy_balanced.conf#L17) |
| ECDHE | [h5bp/tls/policy_balanced.conf:17](https://github.com/h5bp/server-configs-nginx/blob/5318c401154d489729f8de1befed410cbce1a6f7/h5bp/tls/policy_balanced.conf#L17) |
| ECDHE-P-256 | [h5bp/tls/policy_balanced.conf:20](https://github.com/h5bp/server-configs-nginx/blob/5318c401154d489729f8de1befed410cbce1a6f7/h5bp/tls/policy_balanced.conf#L20) |
| ECDHE-P-384 | [h5bp/tls/policy_balanced.conf:20](https://github.com/h5bp/server-configs-nginx/blob/5318c401154d489729f8de1befed410cbce1a6f7/h5bp/tls/policy_balanced.conf#L20) |
| ML-KEM-768 | [h5bp/tls/policy_balanced.conf:20](https://github.com/h5bp/server-configs-nginx/blob/5318c401154d489729f8de1befed410cbce1a6f7/h5bp/tls/policy_balanced.conf#L20)<br>[h5bp/tls/policy_strict.conf:45](https://github.com/h5bp/server-configs-nginx/blob/5318c401154d489729f8de1befed410cbce1a6f7/h5bp/tls/policy_strict.conf#L45) |
| x25519 | [h5bp/tls/policy_balanced.conf:20](https://github.com/h5bp/server-configs-nginx/blob/5318c401154d489729f8de1befed410cbce1a6f7/h5bp/tls/policy_balanced.conf#L20)<br>[h5bp/tls/policy_strict.conf:45](https://github.com/h5bp/server-configs-nginx/blob/5318c401154d489729f8de1befed410cbce1a6f7/h5bp/tls/policy_strict.conf#L45) |
| X25519MLKEM768 | [h5bp/tls/policy_balanced.conf:20](https://github.com/h5bp/server-configs-nginx/blob/5318c401154d489729f8de1befed410cbce1a6f7/h5bp/tls/policy_balanced.conf#L20)<br>[h5bp/tls/policy_strict.conf:45](https://github.com/h5bp/server-configs-nginx/blob/5318c401154d489729f8de1befed410cbce1a6f7/h5bp/tls/policy_strict.conf#L45) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS 1.2 and 1.3 | nginx | [h5bp/tls/policy_balanced.conf:16](https://github.com/h5bp/server-configs-nginx/blob/5318c401154d489729f8de1befed410cbce1a6f7/h5bp/tls/policy_balanced.conf#L16) |
| TLS 1.3 | nginx | [h5bp/tls/policy_strict.conf:42](https://github.com/h5bp/server-configs-nginx/blob/5318c401154d489729f8de1befed410cbce1a6f7/h5bp/tls/policy_strict.conf#L42) |

See [about these files](../../../README.md#about-these-files).
