# Chroma 1.5.9

The cryptography in the source of [Chroma](https://github.com/chroma-core/chroma) 1.5.9, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[chroma.cbom.json](chroma.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, examples and the package manager Yarn. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch 1.5.9 https://github.com/chroma-core/chroma
npx qnsqy-cbom scan chroma --target-name Chroma --target-version 1.5.9 --output chroma.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| bcrypt | [chromadb/auth/basic_authn/&#95;&#95;init&#95;&#95;.py:122](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/chromadb/auth/basic_authn/__init__.py#L122) |
| MD5 | [chromadb/db/migrations.py:260](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/chromadb/db/migrations.py#L260)<br>[chromadb/db/migrations.py:262](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/chromadb/db/migrations.py#L262)<br>[rust/sqlite/src/migrations.rs:139](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/rust/sqlite/src/migrations.rs#L139) |
| SHA-256 | [chromadb/db/migrations.py:265](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/chromadb/db/migrations.py#L265)<br>[chromadb/utils/embedding_functions/onnx_mini_lm_l6_v2.py:23](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/chromadb/utils/embedding_functions/onnx_mini_lm_l6_v2.py#L23)<br>[rust/spanner-migrations/src/migrations.rs:271](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/rust/spanner-migrations/src/migrations.rs#L271)<br>and 1 more |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS 1.2 | code | [Dockerfile.windows:4](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Dockerfile.windows#L4) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| @aws-crypto/sha256-browser | 3.0.0 | [clients/js/pnpm-lock.yaml:282](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/clients/js/pnpm-lock.yaml#L282) |
| @aws-crypto/sha256-browser | 5.2.0 | [clients/new-js/pnpm-lock.yaml:814](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/clients/new-js/pnpm-lock.yaml#L814) |
| @aws-crypto/sha256-js | 3.0.0 | [clients/js/pnpm-lock.yaml:288](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/clients/js/pnpm-lock.yaml#L288) |
| @aws-crypto/sha256-js | 5.2.0 | [clients/new-js/pnpm-lock.yaml:817](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/clients/new-js/pnpm-lock.yaml#L817) |
| aes | 0.8.4 | [Cargo.lock:22](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L22) |
| aws-lc-rs | 1.16.2 | [Cargo.lock:654](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L654) |
| aws-lc-sys | 0.39.0 | [Cargo.lock:665](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L665) |
| bcrypt (npm) | 5.1.1 | [clients/js/pnpm-lock.yaml:2405](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/clients/js/pnpm-lock.yaml#L2405)<br>[clients/new-js/pnpm-lock.yaml:2260](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/clients/new-js/pnpm-lock.yaml#L2260) |
| bcrypt (PyPI) | &#62;= 4.0.1 (asked for) | [pyproject.toml:10](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/pyproject.toml#L10) |
| bcrypt (PyPI) | &#62;=4.0.1 (asked for) | [requirements.txt:1](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/requirements.txt#L1) |
| blueimp-md5 | 2.19.0 | [rust/js_bindings/pnpm-lock.yaml:139](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/rust/js_bindings/pnpm-lock.yaml#L139) |
| chacha20 | 0.10.0 | [Cargo.lock:1536](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L1536) |
| ecdsa | 0.14.8 | [Cargo.lock:3184](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L3184) |
| elliptic-curve | 0.12.3 | [Cargo.lock:3205](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L3205) |
| golang.org/x/crypto | v0.25.0 | [go/go.mod:146](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/go/go.mod#L146) |
| hkdf | 0.12.4 | [Cargo.lock:4458](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L4458) |
| hmac | 0.12.1 | [Cargo.lock:4467](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L4467) |
| jsonwebtoken | 10.3.0 | [Cargo.lock:5246](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L5246) |
| jwa | 2.0.1 | [clients/new-js/pnpm-lock.yaml:3438](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/clients/new-js/pnpm-lock.yaml#L3438) |
| jws | 4.0.0 | [clients/new-js/pnpm-lock.yaml:3441](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/clients/new-js/pnpm-lock.yaml#L3441) |
| keccak | 0.1.6 | [Cargo.lock:5277](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L5277) |
| md-5 | 0.10.6 | [Cargo.lock:5731](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L5731) |
| md5 | 0.7.0 | [Cargo.lock:5741](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L5741) |
| native-tls | 0.2.18 | [Cargo.lock:6015](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L6015) |
| openssl-sys | 0.9.112 | [Cargo.lock:6414](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L6414) |
| p256 | 0.11.1 | [Cargo.lock:6550](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L6550) |
| pbkdf2 | 0.12.2 | [Cargo.lock:6646](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L6646) |
| pkcs1 | 0.7.5 | [Cargo.lock:6791](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L6791) |
| pkcs8 | 0.10.2 | [Cargo.lock:6812](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L6812) |
| pkcs8 | 0.9.0 | [Cargo.lock:6802](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L6802) |
| ring | 0.17.14 | [Cargo.lock:7784](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L7784) |
| rsa | 0.9.10 | [Cargo.lock:7808](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L7808) |
| rust-openssl | 0.10.76 | [Cargo.lock:6376](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L6376) |
| rustls | 0.21.12 | [Cargo.lock:7969](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L7969) |
| rustls | 0.23.37 | [Cargo.lock:7981](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L7981) |
| rustls-webpki | 0.101.7 | [Cargo.lock:8076](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L8076) |
| rustls-webpki | 0.103.9 | [Cargo.lock:8086](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L8086) |
| schannel | 0.1.29 | [Cargo.lock:8193](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L8193) |
| security-framework | 2.11.1 | [Cargo.lock:8318](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L8318) |
| security-framework | 3.7.0 | [Cargo.lock:8331](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L8331) |
| security-framework-sys | 2.17.0 | [Cargo.lock:8344](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L8344) |
| sha1 | 0.10.6 | [Cargo.lock:8567](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L8567) |
| sha2 | 0.10.9 | [Cargo.lock:8578](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L8578) |
| sha3 | 0.10.8 | [Cargo.lock:8589](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L8589) |
| ssh2 | 1.15.0 | [clients/js/pnpm-lock.yaml:5509](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/clients/js/pnpm-lock.yaml#L5509) |
| ssh2 | 1.16.0 | [clients/new-js/pnpm-lock.yaml:4254](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/clients/new-js/pnpm-lock.yaml#L4254) |
| tiny-keccak | 2.0.2 | [Cargo.lock:9625](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.lock#L9625) |
| tweetnacl | 0.14.5 | [clients/js/pnpm-lock.yaml:5902](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/clients/js/pnpm-lock.yaml#L5902)<br>[clients/new-js/pnpm-lock.yaml:4511](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/clients/new-js/pnpm-lock.yaml#L4511) |

See [about these files](../../../README.md#about-these-files).
