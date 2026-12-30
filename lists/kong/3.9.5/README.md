# Kong Gateway 3.9.5

The cryptography in the source of [Kong Gateway](https://github.com/Kong/kong) 3.9.5, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[kong.cbom.json](kong.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, documentation and the folders `scripts` and `.github`. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch 3.9.5 https://github.com/Kong/kong
npx qnsqy-cbom scan kong --target-name "Kong Gateway" --target-version 3.9.5 --output kong.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-256-GCM | [kong/cmd/utils/process_secrets.lua:87](https://github.com/Kong/kong/blob/b8299857f4e3db3ab29cdcc7859b435909de43a1/kong/cmd/utils/process_secrets.lua#L87)<br>[kong/cmd/utils/process_secrets.lua:119](https://github.com/Kong/kong/blob/b8299857f4e3db3ab29cdcc7859b435909de43a1/kong/cmd/utils/process_secrets.lua#L119) |
| HMAC-SHA-1 | [kong/plugins/hmac-auth/access.lua:37](https://github.com/Kong/kong/blob/b8299857f4e3db3ab29cdcc7859b435909de43a1/kong/plugins/hmac-auth/access.lua#L37) |
| MD5 | [kong/clustering/config_helper.lua:45](https://github.com/Kong/kong/blob/b8299857f4e3db3ab29cdcc7859b435909de43a1/kong/clustering/config_helper.lua#L45)<br>[kong/clustering/config_helper.lua:140](https://github.com/Kong/kong/blob/b8299857f4e3db3ab29cdcc7859b435909de43a1/kong/clustering/config_helper.lua#L140)<br>[kong/clustering/config_helper.lua:170](https://github.com/Kong/kong/blob/b8299857f4e3db3ab29cdcc7859b435909de43a1/kong/clustering/config_helper.lua#L170)<br>and 7 more |
| SHA-1 | [kong/plugins/basic-auth/crypto.lua:26](https://github.com/Kong/kong/blob/b8299857f4e3db3ab29cdcc7859b435909de43a1/kong/plugins/basic-auth/crypto.lua#L26)<br>[kong/plugins/oauth2/daos/oauth2_tokens.lua:9](https://github.com/Kong/kong/blob/b8299857f4e3db3ab29cdcc7859b435909de43a1/kong/plugins/oauth2/daos/oauth2_tokens.lua#L9) |
| SHA-256 | [kong/cmd/utils/process_secrets.lua:39](https://github.com/Kong/kong/blob/b8299857f4e3db3ab29cdcc7859b435909de43a1/kong/cmd/utils/process_secrets.lua#L39)<br>[kong/plugins/jwt/jwt_parser.lua:40](https://github.com/Kong/kong/blob/b8299857f4e3db3ab29cdcc7859b435909de43a1/kong/plugins/jwt/jwt_parser.lua#L40)<br>[kong/tools/sha256.lua:12](https://github.com/Kong/kong/blob/b8299857f4e3db3ab29cdcc7859b435909de43a1/kong/tools/sha256.lua#L12) |
| SHA-384 | [kong/plugins/jwt/jwt_parser.lua:45](https://github.com/Kong/kong/blob/b8299857f4e3db3ab29cdcc7859b435909de43a1/kong/plugins/jwt/jwt_parser.lua#L45) |
| SHA-512 | [kong/plugins/jwt/jwt_parser.lua:50](https://github.com/Kong/kong/blob/b8299857f4e3db3ab29cdcc7859b435909de43a1/kong/plugins/jwt/jwt_parser.lua#L50) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | nginx | [kong/templates/nginx_kong.lua:34](https://github.com/Kong/kong/blob/b8299857f4e3db3ab29cdcc7859b435909de43a1/kong/templates/nginx_kong.lua#L34) |
| TLS | nginx | [kong/templates/nginx_kong.lua:38](https://github.com/Kong/kong/blob/b8299857f4e3db3ab29cdcc7859b435909de43a1/kong/templates/nginx_kong.lua#L38) |
| TLS | nginx | [kong/templates/nginx_kong_stream.lua:28](https://github.com/Kong/kong/blob/b8299857f4e3db3ab29cdcc7859b435909de43a1/kong/templates/nginx_kong_stream.lua#L28) |
| TLS | nginx (connection to the upstream) | [kong/templates/nginx_kong.lua:33](https://github.com/Kong/kong/blob/b8299857f4e3db3ab29cdcc7859b435909de43a1/kong/templates/nginx_kong.lua#L33) |
| TLS | nginx (connection to the upstream) | [kong/templates/nginx_kong_stream.lua:38](https://github.com/Kong/kong/blob/b8299857f4e3db3ab29cdcc7859b435909de43a1/kong/templates/nginx_kong_stream.lua#L38) |
| TLS 1.2 and 1.3 | code | [kong/templates/kong_defaults.lua:58](https://github.com/Kong/kong/blob/b8299857f4e3db3ab29cdcc7859b435909de43a1/kong/templates/kong_defaults.lua#L58) |
| TLS 1.2 and 1.3 | shell script | [Makefile:79](https://github.com/Kong/kong/blob/b8299857f4e3db3ab29cdcc7859b435909de43a1/Makefile#L79) |

See [about these files](../../../README.md#about-these-files).
