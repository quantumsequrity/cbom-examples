# Apache Server Configs 6.0.0

The cryptography in the source of [Apache Server Configs](https://github.com/h5bp/server-configs-apache) 6.0.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[server-configs-apache.cbom.json](server-configs-apache.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below name everything in it.

Make it yourself:

```
git clone --depth 1 --branch 6.0.0 https://github.com/h5bp/server-configs-apache
npx qnsqy-cbom scan server-configs-apache --target-name "Apache Server Configs" --target-version 6.0.0 --output server-configs-apache.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES | [h5bp/tls/policy_balanced.conf:14](https://github.com/h5bp/server-configs-apache/blob/14d8af4ac96a0918713f63e370f894b4305bb025/h5bp/tls/policy_balanced.conf#L14) |
| ChaCha20-Poly1305 | [h5bp/tls/policy_balanced.conf:14](https://github.com/h5bp/server-configs-apache/blob/14d8af4ac96a0918713f63e370f894b4305bb025/h5bp/tls/policy_balanced.conf#L14) |
| ECDHE | [h5bp/tls/policy_balanced.conf:14](https://github.com/h5bp/server-configs-apache/blob/14d8af4ac96a0918713f63e370f894b4305bb025/h5bp/tls/policy_balanced.conf#L14) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS 1.2 and 1.3 | Apache httpd | [h5bp/tls/policy_balanced.conf:13](https://github.com/h5bp/server-configs-apache/blob/14d8af4ac96a0918713f63e370f894b4305bb025/h5bp/tls/policy_balanced.conf#L13) |
| TLS 1.3 | Apache httpd | [h5bp/tls/policy_strict.conf:25](https://github.com/h5bp/server-configs-apache/blob/14d8af4ac96a0918713f63e370f894b4305bb025/h5bp/tls/policy_strict.conf#L25) |

See [about these files](../../../README.md#about-these-files).
