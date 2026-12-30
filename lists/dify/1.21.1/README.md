# Dify 1.21.1

The cryptography in the source of [Dify](https://github.com/langgenius/dify) 1.21.1, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[dify.cbom.json](dify.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests.

Make it yourself:

```
git clone --depth 1 --branch 1.21.1 https://github.com/langgenius/dify
npx qnsqy-cbom scan dify --target-name Dify --target-version 1.21.1 --output dify.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128-EAX | [api/libs/key_providers/azure_keyvault_key_provider.py:115](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/libs/key_providers/azure_keyvault_key_provider.py#L115)<br>[api/libs/rsa.py:51](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/libs/rsa.py#L51) |
| AES-256-CBC | [api/core/human_input_v2/im_integration/adapters/feishu_lark.py:1885](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/core/human_input_v2/im_integration/adapters/feishu_lark.py#L1885)<br>[api/core/tools/utils/system_encryption.py:68](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/core/tools/utils/system_encryption.py#L68)<br>[api/core/tools/utils/system_encryption.py:116](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/core/tools/utils/system_encryption.py#L116) |
| AES-256-EAX | [api/libs/key_providers/deployment_azure.py:111](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/libs/key_providers/deployment_azure.py#L111)<br>[api/libs/key_providers/deployment_local.py:89](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/libs/key_providers/deployment_local.py#L89) |
| AES-256-GCM | [dify-agent/src/dify_agent/agent_stub/server/tokens/agent_stub.py:141](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/dify-agent/src/dify_agent/agent_stub/server/tokens/agent_stub.py#L141) |
| AES-CBC | [api/services/dsl_dataset_reference.py:25](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/services/dsl_dataset_reference.py#L25)<br>[api/services/dsl_dataset_reference.py:38](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/services/dsl_dataset_reference.py#L38) |
| AES-EAX | [api/libs/key_providers/azure_keyvault_key_provider.py:202](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/libs/key_providers/azure_keyvault_key_provider.py#L202)<br>[api/libs/key_providers/deployment_azure.py:150](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/libs/key_providers/deployment_azure.py#L150)<br>[api/libs/key_providers/deployment_local.py:105](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/libs/key_providers/deployment_local.py#L105)<br>and 1 more |
| AES-GCM | [api/services/knowledge_fs/tidb_binding.py:141](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/services/knowledge_fs/tidb_binding.py#L141) |
| HMAC-SHA-1 | [api/configs/remote_settings_sources/apollo/utils.py:19](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/configs/remote_settings_sources/apollo/utils.py#L19)<br>[api/configs/remote_settings_sources/nacos/http_request.py:70](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/configs/remote_settings_sources/nacos/http_request.py#L70)<br>[api/controllers/inner_api/wraps.py:71](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/controllers/inner_api/wraps.py#L71) |
| HMAC-SHA-256 | [api/core/app/workflow/file_runtime.py:153](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/core/app/workflow/file_runtime.py#L153)<br>[api/core/app/workflow/file_runtime.py:171](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/core/app/workflow/file_runtime.py#L171)<br>[api/core/datasource/datasource_file_manager.py:37](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/core/datasource/datasource_file_manager.py#L37)<br>and 31 more |
| MD5 | [api/configs/remote_settings_sources/apollo/client.py:183](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/configs/remote_settings_sources/apollo/client.py#L183)<br>[api/core/app/task_pipeline/message_cycle_manager.py:150](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/core/app/task_pipeline/message_cycle_manager.py#L150)<br>[api/core/plugin/impl/model_runtime.py:782](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/core/plugin/impl/model_runtime.py#L782)<br>and 11 more |
| PBKDF2-SHA-256 | [api/libs/password.py:23](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/libs/password.py#L23) |
| RSA | [api/libs/key_providers/deployment_local.py:58](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/libs/key_providers/deployment_local.py#L58)<br>[api/libs/key_providers/deployment_local.py:72](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/libs/key_providers/deployment_local.py#L72)<br>[api/libs/rsa.py:55](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/libs/rsa.py#L55)<br>and 1 more |
| RSA-2048 | [api/libs/key_providers/deployment_local.py:39](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/libs/key_providers/deployment_local.py#L39)<br>[api/libs/rsa.py:30](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/libs/rsa.py#L30) |
| RSA-OAEP-SHA-1 | [api/libs/key_providers/deployment_local.py:92](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/libs/key_providers/deployment_local.py#L92)<br>[api/libs/key_providers/deployment_local.py:104](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/libs/key_providers/deployment_local.py#L104) |
| RSA-PKCS1-1.5-SHA-256 | [api/dev/generate_knowledge_fs_contract.py:506](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/dev/generate_knowledge_fs_contract.py#L506)<br>[api/services/knowledge_fs_capability.py:1236](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/services/knowledge_fs_capability.py#L1236) |
| SHA-1 | [api/dev/generate_swagger_specs.py:141](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/dev/generate_swagger_specs.py#L141)<br>[api/libs/flask_restx_compat.py:127](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/libs/flask_restx_compat.py#L127)<br>[api/libs/flask_restx_compat.py:282](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/libs/flask_restx_compat.py#L282)<br>and 3 more |
| SHA-256 | [api/adapters/external_agents/gateway.py:439](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/adapters/external_agents/gateway.py#L439)<br>[api/adapters/external_agents/workflow_node.py:281](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/adapters/external_agents/workflow_node.py#L281)<br>[api/controllers/openapi/&#95;catalog.py:197](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/controllers/openapi/_catalog.py#L197)<br>and 167 more |
| SHA3-256 | [api/core/datasource/datasource_file_manager.py:80](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/core/datasource/datasource_file_manager.py#L80)<br>[api/libs/rsa.py:68](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/libs/rsa.py#L68)<br>[api/services/agent/package_resource.py:584](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/services/agent/package_resource.py#L584)<br>and 5 more |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | Python ssl | [api/configs/remote_settings_sources/apollo/python_3x.py:12](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/configs/remote_settings_sources/apollo/python_3x.py#L12) |
| TLS | code | [api/configs/remote_settings_sources/apollo/python_3x.py:11](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/configs/remote_settings_sources/apollo/python_3x.py#L11)<br>[api/providers/vdb/vdb-huawei-cloud/src/dify_vdb_huawei_cloud/huawei_cloud_vector.py:35](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/providers/vdb/vdb-huawei-cloud/src/dify_vdb_huawei_cloud/huawei_cloud_vector.py#L35)<br>[api/services/knowledge_fs/text_store_tidb.py:76](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/services/knowledge_fs/text_store_tidb.py#L76)<br>and 1 more |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| Authlib | 1.9.1 | [api/uv.lock:426](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/uv.lock#L426) |
| bcrypt | 5.0.0 | [api/uv.lock:564](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/uv.lock#L564) |
| ItsDangerous | 2.2.0 | [api/uv.lock:3959](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/uv.lock#L3959) |
| joserfc | 1.7.7 | [api/uv.lock:4031](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/uv.lock#L4031) |
| jwcrypto | 1.5.7 | [dify-agent/uv.lock:1276](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/dify-agent/uv.lock#L1276) |
| pyca/cryptography | 50.0.0 | [api/uv.lock:1239](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/uv.lock#L1239)<br>[dify-agent/uv.lock:443](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/dify-agent/uv.lock#L443) |
| PyCryptodome | 3.23.0 | [api/pyproject.toml:50](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/pyproject.toml#L50)<br>[api/uv.lock:5864](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/uv.lock#L5864) |
| PyJWT | 2.15.0 | [api/uv.lock:6029](https://github.com/langgenius/dify/blob/08a0c35ed107b59bcab589e9bef4e2e77f081825/api/uv.lock#L6029) |

See [about these files](../../../README.md#about-these-files).
