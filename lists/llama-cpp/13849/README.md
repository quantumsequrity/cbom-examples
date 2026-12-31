# llama.cpp 13849

The cryptography in the source of [llama.cpp](https://github.com/ggml-org/llama.cpp) 13849, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 31 December 2026.

**[llama-cpp.cbom.json](llama-cpp.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, examples and the folders `scripts` and `.github`. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch b13849 https://github.com/ggml-org/llama.cpp
npx qnsqy-cbom scan llama.cpp --target-name llama.cpp --target-version 13849 --output llama-cpp.cbom.json
```

## What changed since 13810

No algorithm, library or setting is new, gone or of another version. What the tables below leave out is left out here, too. The whole comparison:

```
npx qnsqy-cbom diff ../13810/llama-cpp.cbom.json llama-cpp.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| CTR_DRBG | [vendor/cpp-httplib/httplib.cpp:17859](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/vendor/cpp-httplib/httplib.cpp#L17859)<br>[vendor/cpp-httplib/httplib.cpp:17979](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/vendor/cpp-httplib/httplib.cpp#L17979)<br>[vendor/cpp-httplib/httplib.cpp:18035](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/vendor/cpp-httplib/httplib.cpp#L18035) |
| MD5 | [vendor/cpp-httplib/httplib.cpp:6681](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/vendor/cpp-httplib/httplib.cpp#L6681)<br>[vendor/cpp-httplib/httplib.cpp:6727](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/vendor/cpp-httplib/httplib.cpp#L6727)<br>[vendor/cpp-httplib/httplib.cpp:6729](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/vendor/cpp-httplib/httplib.cpp#L6729)<br>and 2 more |
| SHA-1 | [gguf-py/gguf/scripts/gguf_hash.py:31](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/gguf-py/gguf/scripts/gguf_hash.py#L31)<br>[gguf-py/gguf/scripts/gguf_hash.py:33](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/gguf-py/gguf/scripts/gguf_hash.py#L33)<br>[gguf-py/gguf/scripts/gguf_hash.py:68](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/gguf-py/gguf/scripts/gguf_hash.py#L68) |
| SHA-256 | [conversion/base.py:2247](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/conversion/base.py#L2247)<br>[convert_hf_to_gguf_update.py:341](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/convert_hf_to_gguf_update.py#L341)<br>[gguf-py/gguf/scripts/gguf_hash.py:32](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/gguf-py/gguf/scripts/gguf_hash.py#L32)<br>and 6 more |
| SHA-512 | [vendor/cpp-httplib/httplib.cpp:6689](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/vendor/cpp-httplib/httplib.cpp#L6689)<br>[vendor/cpp-httplib/httplib.cpp:6755](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/vendor/cpp-httplib/httplib.cpp#L6755)<br>[vendor/cpp-httplib/httplib.cpp:6757](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/vendor/cpp-httplib/httplib.cpp#L6757)<br>and 2 more |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `subtle.digest` | [ui/lib/huggingface/src/client.ts:46](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/ui/lib/huggingface/src/client.ts#L46) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | C++ program | [vendor/cpp-httplib/httplib.cpp:16783](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/vendor/cpp-httplib/httplib.cpp#L16783) |
| TLS | C++ program | [vendor/cpp-httplib/httplib.cpp:18093](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/vendor/cpp-httplib/httplib.cpp#L18093) |
| TLS | C++ program | [vendor/cpp-httplib/httplib.cpp:18105](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/vendor/cpp-httplib/httplib.cpp#L18105) |
| TLS | C++ program | [vendor/cpp-httplib/httplib.cpp:19364](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/vendor/cpp-httplib/httplib.cpp#L19364) |
| TLS 1.2 | C++ program | [vendor/cpp-httplib/httplib.cpp:19301](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/vendor/cpp-httplib/httplib.cpp#L19301) |
| TLS 1.2 | C++ program | [vendor/cpp-httplib/httplib.cpp:19328](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/vendor/cpp-httplib/httplib.cpp#L19328) |
| TLS 1.2 | C++ program | [vendor/cpp-httplib/httplib.cpp:20106](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/vendor/cpp-httplib/httplib.cpp#L20106) |
| TLS 1.2 and 1.3 | C++ program | [vendor/cpp-httplib/httplib.cpp:16772](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/vendor/cpp-httplib/httplib.cpp#L16772)<br>[vendor/cpp-httplib/httplib.cpp:16941](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/vendor/cpp-httplib/httplib.cpp#L16941)<br>[vendor/cpp-httplib/httplib.cpp:18010](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/vendor/cpp-httplib/httplib.cpp#L18010)<br>and 3 more |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| jose | 6.2.16 | [ui/apps/chat/package-lock.json:7405](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/ui/apps/chat/package-lock.json#L7405) |
| jose | 6.2.19 | [ui/lib/mcp/package-lock.json:669](https://github.com/ggml-org/llama.cpp/blob/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100/ui/lib/mcp/package-lock.json#L669) |

See [about these files](../../../README.md#about-these-files).
