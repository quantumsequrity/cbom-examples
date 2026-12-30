# Databend 1.2.969

The cryptography in the package `databend-v1.2.969-nightly-x86_64-unknown-linux-gnu.tar.gz` of [Databend](https://github.com/databendlabs/databend), data warehouse (SHA-256 `19a673680ba389e654fa5bc55e47e11de87fa5414a2f0ad6644670985be27293`), listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[databend-programs.cbom.json](databend-programs.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below name everything that was found inside, libraries included. Databend may use only a part of it.

Programs in it that name none of their cryptographic functions: 5. The tool finds in them only algorithms with fixed numbers of their own, such as SHA-256, so they can hold more than the list says.

Make it yourself:

```
curl -LO https://github.com/databendlabs/databend/releases/download/v1.2.969-nightly/databend-v1.2.969-nightly-x86_64-unknown-linux-gnu.tar.gz
mkdir databend-programs
tar -xf databend-v1.2.969-nightly-x86_64-unknown-linux-gnu.tar.gz -C databend-programs
npx qnsqy-cbom scan databend-programs --target-name Databend --target-version 1.2.969 --output databend-programs.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| ChaCha20 | `bin/bendsql`<br>`bin/databend-meta`<br>`bin/databend-metabench`<br>`bin/databend-metactl`<br>`bin/databend-query` |
| EC-P-256 | `bin/bendsql`<br>`bin/databend-meta`<br>`bin/databend-metabench`<br>`bin/databend-metactl`<br>`bin/databend-query` |
| EC-P-384 | `bin/bendsql`<br>`bin/databend-meta`<br>`bin/databend-metabench`<br>`bin/databend-metactl`<br>`bin/databend-query` |
| Ed25519 | `bin/databend-meta`<br>`bin/databend-metabench`<br>`bin/databend-metactl`<br>`bin/databend-query` |
| RSA-PKCS1-1.5 | `bin/bendsql`<br>`bin/databend-meta`<br>`bin/databend-metabench`<br>`bin/databend-metactl`<br>`bin/databend-query` |
| SHA-256 | `bin/bendsql`<br>`bin/databend-meta`<br>`bin/databend-metabench`<br>`bin/databend-metactl`<br>`bin/databend-query` |
| SHA-512 | `bin/bendsql`<br>`bin/databend-meta`<br>`bin/databend-metabench`<br>`bin/databend-metactl`<br>`bin/databend-query` |

See [about these files](../../../README.md#about-these-files).
