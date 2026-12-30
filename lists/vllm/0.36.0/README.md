# vLLM 0.36.0

The cryptography in the source of [vLLM](https://github.com/vllm-project/vllm) 0.36.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[vllm.cbom.json](vllm.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, examples and the folder `.buildkite`. The file has these places too, and also 1 public key, `Unknown (args.ssl_ciphers)` and `Unknown (self.args.ssl_ciphers)`, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch v0.36.0 https://github.com/vllm-project/vllm
npx qnsqy-cbom scan vllm --target-name vLLM --target-version 0.36.0 --output vllm.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| BLAKE2b-128 | [vllm/model_executor/models/llava_onevision2.py:319](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/vllm/model_executor/models/llava_onevision2.py#L319) |
| HMAC-SHA-256 | [rust/src/shm-object-storage/src/object_storage.rs:159](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/rust/src/shm-object-storage/src/object_storage.rs#L159)<br>[vllm/distributed/device_communicators/shm_object_storage.py:641](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/vllm/distributed/device_communicators/shm_object_storage.py#L641) |
| MD5 | [csrc/rocm/generate_paged_attn.py:201](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/csrc/rocm/generate_paged_attn.py#L201)<br>[vllm/distributed/kv_transfer/kv_connector/v1/hf3fs/hf3fs_connector.py:1113](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/vllm/distributed/kv_transfer/kv_connector/v1/hf3fs/hf3fs_connector.py#L1113)<br>[vllm/utils/hashing.py:119](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/vllm/utils/hashing.py#L119) |
| RSA-PKCS1-1.5-4096 | [docker/keys/ubuntu-toolchain-r.asc:1](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docker/keys/ubuntu-toolchain-r.asc#L1) |
| SHA-1 | [vllm/models/dots3_note/common/video.py:471](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/vllm/models/dots3_note/common/video.py#L471)<br>[vllm/models/dots3_note/common/video.py:472](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/vllm/models/dots3_note/common/video.py#L472)<br>[vllm/models/dots3_note/common/video.py:473](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/vllm/models/dots3_note/common/video.py#L473)<br>and 1 more |
| SHA-256 | [docker/Dockerfile:656](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docker/Dockerfile#L656)<br>[docker/Dockerfile:662](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docker/Dockerfile#L662)<br>[docker/Dockerfile:1348](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docker/Dockerfile#L1348)<br>and 72 more |
| SHA-512 | [vllm/multimodal/hasher.py:66](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/vllm/multimodal/hasher.py#L66) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | Rust program | [rust/src/server/src/tls.rs:73](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/rust/src/server/src/tls.rs#L73) |
| TLS | code | [rust/src/server/src/tls.rs:47](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/rust/src/server/src/tls.rs#L47) |
| TLS | code | [vllm/entrypoints/launchers/api_server/entry.py:157](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/vllm/entrypoints/launchers/api_server/entry.py#L157) |
| TLS | code | [vllm/entrypoints/launchers/dp_supervisor.py:370](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/vllm/entrypoints/launchers/dp_supervisor.py#L370) |
| TLS | code | [vllm/entrypoints/launchers/render/entry.py:58](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/vllm/entrypoints/launchers/render/entry.py#L58) |
| TLS 1.2 and 1.3 | shell script | [docker/Dockerfile.rocm:377](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docker/Dockerfile.rocm#L377) |
| TLS 1.2 and 1.3 | shell script | [docker/build_vllm_ppc64le.sh:153](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docker/build_vllm_ppc64le.sh#L153) |
| TLS 1.2 and 1.3 | shell script | [tools/build_rust.sh:18](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/tools/build_rust.sh#L18) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| blake3 (crates.io) | 1.8.5 | [rust/Cargo.lock:460](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/rust/Cargo.lock#L460) |
| blake3 (PyPI) | not named there | [requirements/common.txt:10](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/requirements/common.txt#L10) |
| chacha20 | 0.10.2 | [rust/Cargo.lock:604](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/rust/Cargo.lock#L604) |
| hmac | 0.12.1 | [rust/Cargo.lock:1705](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/rust/Cargo.lock#L1705) |
| native-tls | 0.2.18 | [rust/Cargo.lock:2645](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/rust/Cargo.lock#L2645) |
| openssl-src | 300.5.5+3.5.5 | [rust/Cargo.lock:2879](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/rust/Cargo.lock#L2879) |
| openssl-sys | 0.9.117 | [rust/Cargo.lock:2888](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/rust/Cargo.lock#L2888) |
| ring | 0.17.14 | [rust/Cargo.lock:3629](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/rust/Cargo.lock#L3629) |
| rust-openssl | 0.10.81 | [rust/Cargo.lock:2848](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/rust/Cargo.lock#L2848) |
| rustls | 0.23.45 | [rust/Cargo.lock:3743](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/rust/Cargo.lock#L3743) |
| rustls-webpki | 0.103.15 | [rust/Cargo.lock:3765](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/rust/Cargo.lock#L3765) |
| schannel | 0.1.29 | [rust/Cargo.lock:3822](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/rust/Cargo.lock#L3822) |
| security-framework | 3.7.0 | [rust/Cargo.lock:3886](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/rust/Cargo.lock#L3886) |
| security-framework-sys | 2.17.0 | [rust/Cargo.lock:3899](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/rust/Cargo.lock#L3899) |
| sha2 | 0.10.9 | [rust/Cargo.lock:4113](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/rust/Cargo.lock#L4113) |
| tiny-keccak | 2.0.2 | [rust/Cargo.lock:4700](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/rust/Cargo.lock#L4700) |

See [about these files](../../../README.md#about-these-files).
