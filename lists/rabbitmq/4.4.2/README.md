# RabbitMQ 4.4.2

The cryptography in the source of [RabbitMQ](https://github.com/rabbitmq/rabbitmq-server) 4.4.2, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[rabbitmq.cbom.json](rabbitmq.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests.

Make it yourself:

```
git clone --depth 1 --branch v4.4.2 https://github.com/rabbitmq/rabbitmq-server
npx qnsqy-cbom scan rabbitmq-server --ignore test --ignore selenium --ignore demo --ignore rabbitmq_ct_helpers --target-name RabbitMQ --target-version 4.4.2 --output rabbitmq.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-256-GCM | [deps/rabbitmq_management/src/rabbit_mgmt_basic_credentials_token.erl:42](https://github.com/rabbitmq/rabbitmq-server/blob/9ece0b3d054e805f36f769de1b0412b94cdc7244/deps/rabbitmq_management/src/rabbit_mgmt_basic_credentials_token.erl#L42)<br>[deps/rabbitmq_management/src/rabbit_mgmt_basic_credentials_token.erl:57](https://github.com/rabbitmq/rabbitmq-server/blob/9ece0b3d054e805f36f769de1b0412b94cdc7244/deps/rabbitmq_management/src/rabbit_mgmt_basic_credentials_token.erl#L57) |
| HMAC-SHA-256 | [deps/rabbitmq_auth_backend_cache/src/rabbit_auth_backend_cache.erl:217](https://github.com/rabbitmq/rabbitmq-server/blob/9ece0b3d054e805f36f769de1b0412b94cdc7244/deps/rabbitmq_auth_backend_cache/src/rabbit_auth_backend_cache.erl#L217)<br>[deps/rabbitmq_aws/src/rabbitmq_aws_sign.erl:178](https://github.com/rabbitmq/rabbitmq-server/blob/9ece0b3d054e805f36f769de1b0412b94cdc7244/deps/rabbitmq_aws/src/rabbitmq_aws_sign.erl#L178)<br>[deps/rabbitmq_aws/src/rabbitmq_aws_sign.erl:271](https://github.com/rabbitmq/rabbitmq-server/blob/9ece0b3d054e805f36f769de1b0412b94cdc7244/deps/rabbitmq_aws/src/rabbitmq_aws_sign.erl#L271)<br>and 1 more |
| MD5 | [deps/rabbit/src/rabbit_classic_queue_index_v2.erl:1157](https://github.com/rabbitmq/rabbitmq-server/blob/9ece0b3d054e805f36f769de1b0412b94cdc7244/deps/rabbit/src/rabbit_classic_queue_index_v2.erl#L1157)<br>[deps/rabbit/src/rabbit_guid.erl:111](https://github.com/rabbitmq/rabbitmq-server/blob/9ece0b3d054e805f36f769de1b0412b94cdc7244/deps/rabbit/src/rabbit_guid.erl#L111)<br>[deps/rabbit/src/rabbit_vhost.erl:727](https://github.com/rabbitmq/rabbitmq-server/blob/9ece0b3d054e805f36f769de1b0412b94cdc7244/deps/rabbit/src/rabbit_vhost.erl#L727)<br>and 6 more |
| PBKDF2-SHA-256 | [deps/rabbit_common/src/rabbit_password_hashing_pbkdf2_sha256.erl:24](https://github.com/rabbitmq/rabbitmq-server/blob/9ece0b3d054e805f36f769de1b0412b94cdc7244/deps/rabbit_common/src/rabbit_password_hashing_pbkdf2_sha256.erl#L24) |
| RSA-2048 | [deps/rabbitmq_auth_backend_oauth2/README.md:88](https://github.com/rabbitmq/rabbitmq-server/blob/9ece0b3d054e805f36f769de1b0412b94cdc7244/deps/rabbitmq_auth_backend_oauth2/README.md#L88)<br>[deps/rabbitmq_auth_backend_oauth2/README.md:112](https://github.com/rabbitmq/rabbitmq-server/blob/9ece0b3d054e805f36f769de1b0412b94cdc7244/deps/rabbitmq_auth_backend_oauth2/README.md#L112) |
| SHA-256 | [deps/rabbit_common/src/rabbit_password_hashing_sha256.erl:15](https://github.com/rabbitmq/rabbitmq-server/blob/9ece0b3d054e805f36f769de1b0412b94cdc7244/deps/rabbit_common/src/rabbit_password_hashing_sha256.erl#L15)<br>[deps/rabbitmq_aws/src/rabbitmq_aws_sign.erl:246](https://github.com/rabbitmq/rabbitmq-server/blob/9ece0b3d054e805f36f769de1b0412b94cdc7244/deps/rabbitmq_aws/src/rabbitmq_aws_sign.erl#L246)<br>[deps/rabbitmq_management/priv/www/js/oidc-oauth/oidc-client-ts.3.0.1.min.js:1](https://github.com/rabbitmq/rabbitmq-server/blob/9ece0b3d054e805f36f769de1b0412b94cdc7244/deps/rabbitmq_management/priv/www/js/oidc-oauth/oidc-client-ts.3.0.1.min.js#L1)<br>and 2 more |
| SHA-512 | [deps/rabbit_common/src/rabbit_password_hashing_sha512.erl:15](https://github.com/rabbitmq/rabbitmq-server/blob/9ece0b3d054e805f36f769de1b0412b94cdc7244/deps/rabbit_common/src/rabbit_password_hashing_sha512.erl#L15) |

## Chosen at run time

The tool cannot tell which algorithm these calls use. Most often it comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `crypto:hash` | [deps/rabbit/src/rabbit_definitions_hashing.erl:90](https://github.com/rabbitmq/rabbitmq-server/blob/9ece0b3d054e805f36f769de1b0412b94cdc7244/deps/rabbit/src/rabbit_definitions_hashing.erl#L90) |
| `crypto:hash` | [deps/rabbit/src/rabbit_definitions_hashing.erl:96](https://github.com/rabbitmq/rabbitmq-server/blob/9ece0b3d054e805f36f769de1b0412b94cdc7244/deps/rabbit/src/rabbit_definitions_hashing.erl#L96) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS 1.2 | code | [deps/rabbit/src/rabbit_definitions_import_https.erl:141](https://github.com/rabbitmq/rabbitmq-server/blob/9ece0b3d054e805f36f769de1b0412b94cdc7244/deps/rabbit/src/rabbit_definitions_import_https.erl#L141) |

See [about these files](../../../README.md#about-these-files).
