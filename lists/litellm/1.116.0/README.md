# LiteLLM 1.116.0

The cryptography in the source of [LiteLLM](https://github.com/BerriAI/litellm) 1.116.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[litellm.cbom.json](litellm.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests and the folders `scripts` and `.github`. The file has these places too, and also 1 public key, `Unknown (XSalsa20)` and `Unknown (XSalsa20-Poly1305)`, which the tables do not show. The scan did not read `litellm/rust/crates/python-bridge/src/http.rs` and `surface_tests.rs`.

Make it yourself:

```
git clone --depth 1 --branch v1.116.0 https://github.com/BerriAI/litellm
npx qnsqy-cbom scan litellm --ignore litellm/rust/crates/python-bridge/src/http.rs --ignore surface_tests.rs --target-name LiteLLM --target-version 1.116.0 --output litellm.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128 | [litellm/rust/crates/redis-client/src/fips.rs:64](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/crates/redis-client/src/fips.rs#L64) |
| AES-128-CBC | [litellm/deploy/terraform/litellm/aws/alb.tf:139](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/deploy/terraform/litellm/aws/alb.tf#L139)<br>[litellm/proxy/plugin_routes.py:159](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/plugin_routes.py#L159)<br>[litellm/proxy/plugin_routes.py:162](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/plugin_routes.py#L162) |
| AES-128-GCM | [litellm/deploy/terraform/litellm/aws/alb.tf:139](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/deploy/terraform/litellm/aws/alb.tf#L139) |
| AES-192 | [litellm/rust/crates/redis-client/src/fips.rs:65](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/crates/redis-client/src/fips.rs#L65) |
| AES-256 | [litellm/rust/crates/redis-client/src/fips.rs:66](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/crates/redis-client/src/fips.rs#L66) |
| AES-256-CBC | [litellm/deploy/terraform/litellm/aws/alb.tf:139](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/deploy/terraform/litellm/aws/alb.tf#L139) |
| AES-256-GCM | [litellm/deploy/terraform/litellm/aws/alb.tf:139](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/deploy/terraform/litellm/aws/alb.tf#L139)<br>[litellm/proxy/mcp_server/state_tokens.py:55](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/mcp_server/state_tokens.py#L55)<br>[litellm/rust/crates/at-rest/src/approved.rs:64](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/crates/at-rest/src/approved.rs#L64)<br>and 1 more |
| AES-CBC | [litellm/proxy/plugin_routes.py:176](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/plugin_routes.py#L176) |
| AES-GCM | [litellm/litellm_core_utils/app_crypto.py:20](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/litellm_core_utils/app_crypto.py#L20)<br>[litellm/litellm_core_utils/app_crypto.py:32](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/litellm_core_utils/app_crypto.py#L32)<br>[litellm/proxy/common_utils/encrypt_decrypt_utils.py:233](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/common_utils/encrypt_decrypt_utils.py#L233)<br>and 3 more |
| BLAKE2b-256 | [litellm/integrations/prompt_cache_alerts/evidence.py:171](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/integrations/prompt_cache_alerts/evidence.py#L171)<br>[litellm/integrations/prompt_cache_alerts/evidence.py:184](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/integrations/prompt_cache_alerts/evidence.py#L184) |
| BLAKE2b-64 | [litellm/proxy/mcp_server/db.py:748](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/mcp_server/db.py#L748)<br>[litellm/router_utils/kubernetes_pod_discovery.py:66](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/router_utils/kubernetes_pod_discovery.py#L66) |
| ChaCha20-Poly1305 | [litellm/deploy/terraform/litellm/aws/alb.tf:139](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/deploy/terraform/litellm/aws/alb.tf#L139) |
| ECDHE | [litellm/deploy/terraform/litellm/aws/alb.tf:139](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/deploy/terraform/litellm/aws/alb.tf#L139) |
| ECDHE-P-256 | [litellm/deploy/terraform/litellm/aws/alb.tf:139](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/deploy/terraform/litellm/aws/alb.tf#L139) |
| ECDHE-P-384 | [litellm/deploy/terraform/litellm/aws/alb.tf:139](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/deploy/terraform/litellm/aws/alb.tf#L139) |
| ECDHE-P-521 | [litellm/deploy/terraform/litellm/aws/alb.tf:139](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/deploy/terraform/litellm/aws/alb.tf#L139) |
| ECDSA | [litellm/deploy/terraform/litellm/aws/alb.tf:139](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/deploy/terraform/litellm/aws/alb.tf#L139) |
| ECDSA-P-256-SHA-256 | [litellm/llms/base_llm/auth/jwt_signing.py:115](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/llms/base_llm/auth/jwt_signing.py#L115)<br>[litellm/proxy/auth/dpop.py:54](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/auth/dpop.py#L54)<br>[litellm/rust/crates/gateway-auth-core/src/authn/jwt/verify.rs:761](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/crates/gateway-auth-core/src/authn/jwt/verify.rs#L761) |
| ECDSA-P-384-SHA-384 | [litellm/rust/crates/gateway-auth-core/src/authn/jwt/verify.rs:762](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/crates/gateway-auth-core/src/authn/jwt/verify.rs#L762) |
| EdDSA | [litellm/rust/crates/gateway-auth-core/src/authn/jwt/verify.rs:787](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/crates/gateway-auth-core/src/authn/jwt/verify.rs#L787) |
| HKDF-SHA-256 | [litellm/proxy/mcp_server/state_tokens.py:49](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/mcp_server/state_tokens.py#L49) |
| HMAC | [litellm/proxy/common_utils/fips_jwt.py:29](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/common_utils/fips_jwt.py#L29) |
| HMAC-SHA-256 | [litellm/deploy/terraform/litellm/aws/alb.tf:139](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/deploy/terraform/litellm/aws/alb.tf#L139)<br>[litellm/integrations/lens/proxy/adapter.py:78](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/integrations/lens/proxy/adapter.py#L78)<br>[litellm/integrations/lens/proxy/adapter.py:88](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/integrations/lens/proxy/adapter.py#L88)<br>and 31 more |
| HMAC-SHA-384 | [litellm/deploy/terraform/litellm/aws/alb.tf:139](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/deploy/terraform/litellm/aws/alb.tf#L139) |
| MD5 | [litellm/proxy/control_plane/audit/s3.py:158](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/control_plane/audit/s3.py#L158)<br>[litellm/rust/crates/callbacks-s3-log/src/upload.rs:207](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/crates/callbacks-s3-log/src/upload.rs#L207)<br>[litellm/rust/crates/callbacks-s3-log/src/upload.rs:423](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/crates/callbacks-s3-log/src/upload.rs#L423) |
| PBKDF2-SHA-256 | [litellm/proxy/utils.py:10250](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/utils.py#L10250)<br>[litellm/proxy/utils.py:10270](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/utils.py#L10270)<br>[litellm/rust/crates/redis-client/src/fips.rs:58](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/crates/redis-client/src/fips.rs#L58) |
| PBKDF2-SHA-384 | [litellm/rust/crates/redis-client/src/fips.rs:59](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/crates/redis-client/src/fips.rs#L59) |
| PBKDF2-SHA-512 | [litellm/rust/crates/redis-client/src/fips.rs:60](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/crates/redis-client/src/fips.rs#L60) |
| Poly1305 | [litellm/proxy/common_utils/encrypt_decrypt_utils.py:469](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/common_utils/encrypt_decrypt_utils.py#L469)<br>[litellm/proxy/common_utils/encrypt_decrypt_utils.py:490](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/common_utils/encrypt_decrypt_utils.py#L490) |
| RSA | [litellm/rust/crates/auth-gcp/src/google/builders.rs:148](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/crates/auth-gcp/src/google/builders.rs#L148)<br>[litellm/rust/crates/license/src/signed.rs:26](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/crates/license/src/signed.rs#L26) |
| RSA-2048 | [litellm/proxy/auth/public_key.pem:1](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/auth/public_key.pem#L1)<br>[litellm/proxy/guardrails/guardrail_hooks/mcp_jwt_signer/mcp_jwt_signer.py:171](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/guardrails/guardrail_hooks/mcp_jwt_signer/mcp_jwt_signer.py#L171) |
| RSA-PKCS1-1.5 | [litellm/deploy/terraform/litellm/aws/alb.tf:139](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/deploy/terraform/litellm/aws/alb.tf#L139) |
| RSA-PKCS1-1.5-SHA-256 | [litellm/llms/github_copilot/app_auth.py:336](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/llms/github_copilot/app_auth.py#L336)<br>[litellm/llms/github_copilot/app_auth.py:339](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/llms/github_copilot/app_auth.py#L339)<br>[litellm/llms/oci/common_utils.py:463](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/llms/oci/common_utils.py#L463)<br>and 1 more |
| RSA-PSS-SHA-256 | [litellm/proxy/auth/litellm_license.py:213](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/auth/litellm_license.py#L213)<br>[litellm/rust/crates/license/src/signed.rs:72](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/crates/license/src/signed.rs#L72) |
| scrypt | [litellm/proxy/mcp_server/outbound_credentials/bridge_credentials.py:75](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/mcp_server/outbound_credentials/bridge_credentials.py#L75)<br>[litellm/proxy/mcp_server/outbound_credentials/bridge_credentials.py:84](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/mcp_server/outbound_credentials/bridge_credentials.py#L84)<br>[litellm/proxy/mcp_server/outbound_credentials/session_credentials.py:72](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/mcp_server/outbound_credentials/session_credentials.py#L72)<br>and 2 more |
| SHA-1 | [litellm/litellm_core_utils/get_model_cost_map.py:574](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/litellm_core_utils/get_model_cost_map.py#L574)<br>[litellm/proxy/auth/password_policy.py:128](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/auth/password_policy.py#L128)<br>[litellm/rust/crates/model-catalog/src/cost_map.rs:157](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/crates/model-catalog/src/cost_map.rs#L157) |
| SHA-256 | [litellm/a2a_protocol/providers/bedrock_agentcore/transformation.py:115](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/a2a_protocol/providers/bedrock_agentcore/transformation.py#L115)<br>[litellm/a2a_protocol/providers/watsonx_orchestrate/handler.py:107](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/a2a_protocol/providers/watsonx_orchestrate/handler.py#L107)<br>[litellm/a2a_protocol/utils.py:195](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/a2a_protocol/utils.py#L195)<br>and 240 more |
| x25519 | [litellm/deploy/terraform/litellm/aws/alb.tf:139](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/deploy/terraform/litellm/aws/alb.tf#L139) |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `jwt.decode` | [litellm/proxy/control_plane/auth/jwt.py:142](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/control_plane/auth/jwt.py#L142) |
| `jwt.decode` | [litellm/proxy/guardrails/guardrail_hooks/mcp_jwt_signer/mcp_jwt_signer.py:508](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/guardrails/guardrail_hooks/mcp_jwt_signer/mcp_jwt_signer.py#L508) |
| `jwt.encode` | [litellm/proxy/guardrails/guardrail_hooks/mcp_jwt_signer/mcp_jwt_signer.py:882](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/guardrails/guardrail_hooks/mcp_jwt_signer/mcp_jwt_signer.py#L882) |
| `jwt.encode` | [litellm/proxy/guardrails/guardrail_hooks/mcp_jwt_signer/mcp_jwt_signer.py:902](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/guardrails/guardrail_hooks/mcp_jwt_signer/mcp_jwt_signer.py#L902) |
| `jwt.decode` | [litellm/proxy/mcp_server/oauth_identity_binding.py:167](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/mcp_server/oauth_identity_binding.py#L167) |
| `jwt.decode` | [litellm/proxy/mcp_server/outbound_credentials/session_token.py:574](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/mcp_server/outbound_credentials/session_token.py#L574) |
| `jwt.encode` | [litellm/proxy/mcp_server/outbound_credentials/token_endpoint.py:302](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/mcp_server/outbound_credentials/token_endpoint.py#L302) |
| `Validation.new` | [litellm/rust/crates/gateway-auth-core/src/authn/jwt/verify.rs:776](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/crates/gateway-auth-core/src/authn/jwt/verify.rs#L776) |
| `cipher::UnboundCipherKey::new` | [litellm/rust/crates/redis-client/src/fips.rs:78](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/crates/redis-client/src/fips.rs#L78) |

## Settings of TLS and other protocols

| Protocol | Set in | Where |
|---|---|---|
| TLS | code | [litellm/llms/custom_httpx/http_handler.py:558](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/llms/custom_httpx/http_handler.py#L558)<br>[litellm/llms/custom_httpx/http_handler.py:730](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/llms/custom_httpx/http_handler.py#L730)<br>[litellm/proxy/client/cli/commands/antigravity_forwarder.py:175](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/proxy/client/cli/commands/antigravity_forwarder.py#L175)<br>and 6 more |
| TLS 1.2 | code | [litellm/llms/custom_httpx/http_handler.py:516](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/llms/custom_httpx/http_handler.py#L516) |
| TLS 1.2 and 1.3 | settings file | [litellm/deploy/terraform/litellm/gcp/private_load_balancer.tf:90](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/deploy/terraform/litellm/gcp/private_load_balancer.tf#L90) |
| TLS 1.3 | code | [litellm/llms/custom_httpx/http_handler.py:522](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/llms/custom_httpx/http_handler.py#L522) |
| Terraform listener | settings file | [litellm/deploy/terraform/litellm/aws/alb.tf:139](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/deploy/terraform/litellm/aws/alb.tf#L139) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| aes | 0.8.4 | [litellm/rust/Cargo.lock:23](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L23) |
| aes-gcm | 0.10.3 | [litellm/rust/Cargo.lock:34](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L34) |
| argon2-cffi | 25.1.0 | [pyproject.toml:322](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/pyproject.toml#L322)<br>[uv.lock:401](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/uv.lock#L401) |
| argon2-cffi-bindings | 25.1.0 | [uv.lock:413](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/uv.lock#L413) |
| aws-lc-fips-sys | 0.14.4 | [litellm/rust/Cargo.lock:319](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L319) |
| aws-lc-rs | 1.19.0 | [litellm/rust/Cargo.lock:334](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L334) |
| aws-lc-sys | 0.47.0 | [litellm/rust/Cargo.lock:346](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L346) |
| cbc | 0.1.2 | [litellm/rust/Cargo.lock:1246](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L1246) |
| chacha20 | 0.10.1 | [litellm/rust/Cargo.lock:1288](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L1288) |
| crypto_secretbox | 0.1.1 | [litellm/rust/Cargo.lock:1669](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L1669) |
| ctr | 0.9.2 | [litellm/rust/Cargo.lock:1684](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L1684) |
| curve25519-dalek | 4.1.3 | [litellm/rust/Cargo.lock:1702](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L1702) |
| des | 0.8.1 | [litellm/rust/Cargo.lock:1939](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L1939) |
| ecdsa | 0.16.9 | [litellm/rust/Cargo.lock:2012](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L2012) |
| ed25519 | 2.2.3 | [litellm/rust/Cargo.lock:2026](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L2026) |
| ed25519-dalek | 2.2.0 | [litellm/rust/Cargo.lock:2036](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L2036) |
| elliptic-curve | 0.13.8 | [litellm/rust/Cargo.lock:2059](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L2059) |
| ghash | 0.5.1 | [litellm/rust/Cargo.lock:2496](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L2496) |
| github.com/cloudflare/circl | v1.6.1 | [litellm/deploy/terraform/provider/go.mod:14](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/deploy/terraform/provider/go.mod#L14) |
| github.com/ProtonMail/go-crypto | v1.3.0 | [litellm/deploy/terraform/provider/go.mod:11](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/deploy/terraform/provider/go.mod#L11) |
| golang.org/x/crypto | v0.53.0 | [litellm/deploy/terraform/provider/go.mod:50](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/deploy/terraform/provider/go.mod#L50) |
| hkdf | 0.12.4 | [litellm/rust/Cargo.lock:2826](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L2826) |
| hkdf | 0.13.0 | [litellm/rust/Cargo.lock:2835](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L2835) |
| hmac | 0.12.1 | [litellm/rust/Cargo.lock:2844](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L2844) |
| hmac | 0.13.0 | [litellm/rust/Cargo.lock:2853](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L2853) |
| ItsDangerous | 2.2.0 | [uv.lock:4162](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/uv.lock#L4162) |
| jsonwebtoken (crates.io) | 11.1.0 | [litellm/rust/Cargo.lock:3430](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L3430) |
| jsonwebtoken (npm) | 9.0.3 | [litellm/vscode-extension/package-lock.json:2306](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/vscode-extension/package-lock.json#L2306) |
| jwa | 2.0.1 | [litellm/vscode-extension/package-lock.json:2329](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/vscode-extension/package-lock.json#L2329) |
| jws | 4.0.1 | [litellm/vscode-extension/package-lock.json:2341](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/vscode-extension/package-lock.json#L2341) |
| md-5 | 0.11.0 | [litellm/rust/Cargo.lock:5715](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L5715) |
| p256 | 0.13.2 | [litellm/rust/Cargo.lock:6106](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L6106) |
| p384 | 0.13.1 | [litellm/rust/Cargo.lock:6118](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L6118) |
| pbkdf2 | 0.12.2 | [litellm/rust/Cargo.lock:6206](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L6206) |
| pkcs1 | 0.7.5 | [litellm/rust/Cargo.lock:6325](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L6325) |
| pkcs5 | 0.7.1 | [litellm/rust/Cargo.lock:6336](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L6336) |
| pkcs8 | 0.10.2 | [litellm/rust/Cargo.lock:6352](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L6352) |
| poly1305 | 0.8.0 | [litellm/rust/Cargo.lock:6398](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L6398) |
| polyval | 0.6.2 | [litellm/rust/Cargo.lock:6409](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L6409) |
| primeorder | 0.13.6 | [litellm/rust/Cargo.lock:6470](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L6470) |
| pyca/cryptography | 50.0.0 | [uv.lock:1728](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/uv.lock#L1728) |
| PyJWT | 2.15.0 | [uv.lock:9052](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/uv.lock#L9052) |
| PyNaCl | 1.6.2 | [pyproject.toml:276](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/pyproject.toml#L276)<br>[uv.lock:9088](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/uv.lock#L9088) |
| rcgen | 0.14.10 | [litellm/rust/Cargo.lock:6885](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L6885) |
| ring | 0.17.14 | [litellm/rust/Cargo.lock:7075](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L7075) |
| rsa | 0.9.10 | [litellm/rust/Cargo.lock:7089](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L7089) |
| rustls | 0.23.42 | [litellm/rust/Cargo.lock:7235](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L7235) |
| rustls-webpki | 0.103.13 | [litellm/rust/Cargo.lock:7300](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L7300) |
| salsa20 | 0.10.2 | [litellm/rust/Cargo.lock:7336](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L7336) |
| schannel | 0.1.29 | [litellm/rust/Cargo.lock:7364](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L7364) |
| scrypt | 0.11.0 | [litellm/rust/Cargo.lock:7417](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L7417) |
| security-framework | 3.7.0 | [litellm/rust/Cargo.lock:7442](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L7442) |
| security-framework-sys | 2.17.0 | [litellm/rust/Cargo.lock:7455](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L7455) |
| sha1 | 0.10.7 | [litellm/rust/Cargo.lock:7627](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L7627) |
| sha1 | 0.11.0 | [litellm/rust/Cargo.lock:7638](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L7638) |
| sha1_smol | 1.0.1 | [litellm/rust/Cargo.lock:7649](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L7649) |
| sha2 | 0.10.9 | [litellm/rust/Cargo.lock:7655](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L7655) |
| sha2 | 0.11.0 | [litellm/rust/Cargo.lock:7666](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/litellm/rust/Cargo.lock#L7666) |
| xmlsec | 1.3.17 | [uv.lock:12146](https://github.com/BerriAI/litellm/blob/ebddb944097ff8699a4b6c9478b7f08287c2cbcb/uv.lock#L12146) |

See [about these files](../../../README.md#about-these-files).
