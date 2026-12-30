# Apache APISIX 3.21.0

The cryptography in the source of [Apache APISIX](https://github.com/apache/apisix) 3.21.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[apisix.cbom.json](apisix.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, benchmarks, documentation and the folder `ci`. The file has these places too, and also 1 certificate and 1 public key, which the tables do not show. The scan did not read `apisix/cli/config.lua`.

Make it yourself:

```
git clone --depth 1 --branch 3.21.0 https://github.com/apache/apisix
npx qnsqy-cbom scan apisix --ignore apisix/cli/config.lua --target-name "Apache APISIX" --target-version 3.21.0 --output apisix.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128-CBC | [apisix/core/data_encryption.lua:71](https://github.com/apache/apisix/blob/07446140f87b475330ab86f280b94eaf2aeda020/apisix/core/data_encryption.lua#L71) |
| AES-256-CBC | [apisix/core/data_encryption.lua:69](https://github.com/apache/apisix/blob/07446140f87b475330ab86f280b94eaf2aeda020/apisix/core/data_encryption.lua#L69) |
| AES-256-GCM | [apisix/plugins/jwe-decrypt.lua:23](https://github.com/apache/apisix/blob/07446140f87b475330ab86f280b94eaf2aeda020/apisix/plugins/jwe-decrypt.lua#L23) |
| HMAC-SHA-1 | [apisix/discovery/nacos/client.lua:121](https://github.com/apache/apisix/blob/07446140f87b475330ab86f280b94eaf2aeda020/apisix/discovery/nacos/client.lua#L121)<br>[apisix/plugins/ai-aliyun-content-moderation.lua:175](https://github.com/apache/apisix/blob/07446140f87b475330ab86f280b94eaf2aeda020/apisix/plugins/ai-aliyun-content-moderation.lua#L175)<br>[apisix/plugins/hmac-auth.lua:104](https://github.com/apache/apisix/blob/07446140f87b475330ab86f280b94eaf2aeda020/apisix/plugins/hmac-auth.lua#L104)<br>and 1 more |
| MD5 | [apisix/balancer.lua:422](https://github.com/apache/apisix/blob/07446140f87b475330ab86f280b94eaf2aeda020/apisix/balancer.lua#L422)<br>[apisix/plugins/ai-transport/auth.lua:52](https://github.com/apache/apisix/blob/07446140f87b475330ab86f280b94eaf2aeda020/apisix/plugins/ai-transport/auth.lua#L52)<br>[apisix/plugins/graphql-proxy-cache.lua:266](https://github.com/apache/apisix/blob/07446140f87b475330ab86f280b94eaf2aeda020/apisix/plugins/graphql-proxy-cache.lua#L266)<br>and 3 more |
| RSA-3072 | [conf/cert/ssl_PLACE_HOLDER.crt:1](https://github.com/apache/apisix/blob/07446140f87b475330ab86f280b94eaf2aeda020/conf/cert/ssl_PLACE_HOLDER.crt#L1) |
| RSA-PKCS1-1.5-SHA-256-3072 | [conf/cert/ssl_PLACE_HOLDER.crt:1](https://github.com/apache/apisix/blob/07446140f87b475330ab86f280b94eaf2aeda020/conf/cert/ssl_PLACE_HOLDER.crt#L1) |
| SHA-1 | [apisix/plugins/limit-count/sliding-window/store/redis.lua:33](https://github.com/apache/apisix/blob/07446140f87b475330ab86f280b94eaf2aeda020/apisix/plugins/limit-count/sliding-window/store/redis.lua#L33)<br>[apisix/plugins/limit-count/sliding-window/store/redis.lua:74](https://github.com/apache/apisix/blob/07446140f87b475330ab86f280b94eaf2aeda020/apisix/plugins/limit-count/sliding-window/store/redis.lua#L74)<br>[apisix/plugins/limit-count/util.lua:36](https://github.com/apache/apisix/blob/07446140f87b475330ab86f280b94eaf2aeda020/apisix/plugins/limit-count/util.lua#L36)<br>and 1 more |
| SHA-256 | [apisix/plugins/ai-cache/key.lua:34](https://github.com/apache/apisix/blob/07446140f87b475330ab86f280b94eaf2aeda020/apisix/plugins/ai-cache/key.lua#L34)<br>[apisix/plugins/ai-cache/semantic.lua:203](https://github.com/apache/apisix/blob/07446140f87b475330ab86f280b94eaf2aeda020/apisix/plugins/ai-cache/semantic.lua#L203)<br>[apisix/plugins/ai-protocols/converters/anthropic-messages-to-openai-chat.lua:76](https://github.com/apache/apisix/blob/07446140f87b475330ab86f280b94eaf2aeda020/apisix/plugins/ai-protocols/converters/anthropic-messages-to-openai-chat.lua#L76)<br>and 7 more |
| SHA-384 | [apisix/plugins/jwt-auth/parser.lua:58](https://github.com/apache/apisix/blob/07446140f87b475330ab86f280b94eaf2aeda020/apisix/plugins/jwt-auth/parser.lua#L58) |
| SHA-512 | [apisix/plugins/jwt-auth/parser.lua:63](https://github.com/apache/apisix/blob/07446140f87b475330ab86f280b94eaf2aeda020/apisix/plugins/jwt-auth/parser.lua#L63) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | nginx | [apisix/cli/ngx_tpl.lua:761](https://github.com/apache/apisix/blob/07446140f87b475330ab86f280b94eaf2aeda020/apisix/cli/ngx_tpl.lua#L761) |
| TLS | nginx | [apisix/cli/ngx_tpl.lua:889](https://github.com/apache/apisix/blob/07446140f87b475330ab86f280b94eaf2aeda020/apisix/cli/ngx_tpl.lua#L889) |

See [about these files](../../../README.md#about-these-files).
