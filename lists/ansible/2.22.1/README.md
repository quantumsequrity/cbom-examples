# Ansible 2.22.1

The cryptography in the source of [Ansible](https://github.com/ansible/ansible) 2.22.1, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[ansible.cbom.json](ansible.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests and the folder `hacking`. The file has these places too, and also 2 public keys and `Unknown (PEM block CERTIFICATE not read)`, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch v2.22.1 https://github.com/ansible/ansible
npx qnsqy-cbom scan ansible --target-name Ansible --target-version 2.22.1 --output ansible.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-CTR | [lib/ansible/parsing/vault/&#95;&#95;init&#95;&#95;.py:1165](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/parsing/vault/__init__.py#L1165)<br>[lib/ansible/parsing/vault/&#95;&#95;init&#95;&#95;.py:1223](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/parsing/vault/__init__.py#L1223) |
| DSA | [lib/ansible/&#95;internal/&#95;ssh/&#95;ssh_agent.py:405](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/_internal/_ssh/_ssh_agent.py#L405) |
| EC | [lib/ansible/&#95;internal/&#95;ssh/&#95;ssh_agent.py:401](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/_internal/_ssh/_ssh_agent.py#L401) |
| EC-P-256 | [lib/ansible/&#95;internal/&#95;ssh/&#95;ssh_agent.py:237](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/_internal/_ssh/_ssh_agent.py#L237) |
| EC-P-384 | [lib/ansible/&#95;internal/&#95;ssh/&#95;ssh_agent.py:238](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/_internal/_ssh/_ssh_agent.py#L238) |
| EC-P-521 | [lib/ansible/&#95;internal/&#95;ssh/&#95;ssh_agent.py:239](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/_internal/_ssh/_ssh_agent.py#L239) |
| Ed25519 | [lib/ansible/modules/deb822_repository.py:200](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/modules/deb822_repository.py#L200)<br>[lib/ansible/modules/deb822_repository.py:233](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/modules/deb822_repository.py#L233)<br>[lib/ansible/&#95;internal/&#95;ssh/&#95;ssh_agent.py:403](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/_internal/_ssh/_ssh_agent.py#L403) |
| HMAC-SHA-1 | [lib/ansible/modules/known_hosts.py:301](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/modules/known_hosts.py#L301) |
| HMAC-SHA-256 | [lib/ansible/parsing/vault/&#95;&#95;init&#95;&#95;.py:1172](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/parsing/vault/__init__.py#L1172)<br>[lib/ansible/parsing/vault/&#95;&#95;init&#95;&#95;.py:1216](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/parsing/vault/__init__.py#L1216) |
| MD5 | [lib/ansible/module_utils/powershell/Ansible.ModuleUtils.Legacy.psm1:344](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/module_utils/powershell/Ansible.ModuleUtils.Legacy.psm1#L344)<br>[lib/ansible/utils/hashing.py:79](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/utils/hashing.py#L79)<br>[lib/ansible/utils/hashing.py:85](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/utils/hashing.py#L85) |
| PBKDF2-SHA-256 | [lib/ansible/parsing/vault/&#95;&#95;init&#95;&#95;.py:1133](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/parsing/vault/__init__.py#L1133) |
| RSA | [lib/ansible/modules/user.py:479](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/modules/user.py#L479)<br>[lib/ansible/&#95;internal/&#95;ssh/&#95;ssh_agent.py:398](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/_internal/_ssh/_ssh_agent.py#L398) |
| SHA-1 | [lib/ansible/executor/powershell/psrp_put_file.ps1:22](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/executor/powershell/psrp_put_file.ps1#L22)<br>[lib/ansible/executor/powershell/winrm_put_file.ps1:20](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/executor/powershell/winrm_put_file.ps1#L20)<br>[lib/ansible/module_utils/powershell/Ansible.ModuleUtils.Legacy.psm1:345](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/module_utils/powershell/Ansible.ModuleUtils.Legacy.psm1#L345)<br>and 4 more |
| SHA-256 | [lib/ansible/&#95;internal/&#95;ssh/&#95;ssh_agent.py:450](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/_internal/_ssh/_ssh_agent.py#L450)<br>[lib/ansible/executor/powershell/exec_wrapper.ps1:279](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/executor/powershell/exec_wrapper.ps1#L279)<br>[lib/ansible/galaxy/api.py:656](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/galaxy/api.py#L656)<br>and 12 more |
| SHA-384 | [lib/ansible/module_utils/powershell/Ansible.ModuleUtils.Legacy.psm1:347](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/module_utils/powershell/Ansible.ModuleUtils.Legacy.psm1#L347) |
| SHA-512 | [lib/ansible/module_utils/powershell/Ansible.ModuleUtils.Legacy.psm1:348](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/module_utils/powershell/Ansible.ModuleUtils.Legacy.psm1#L348) |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `getattr(hashlib)` | [lib/ansible/module_utils/basic.py:105](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/module_utils/basic.py#L105) |
| `Get-FileHash` | [lib/ansible/module_utils/powershell/Ansible.ModuleUtils.Legacy.psm1:353](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/module_utils/powershell/Ansible.ModuleUtils.Legacy.psm1#L353) |
| `hashes.Hash` | [lib/ansible/module_utils/urls.py:642](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/module_utils/urls.py#L642) |
| `hashlib.new` | [lib/ansible/plugins/filter/core.py:355](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/plugins/filter/core.py#L355) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | code | [lib/ansible/module_utils/urls.py:508](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/module_utils/urls.py#L508) |
| TLS 1.1 | code | [lib/ansible/module_utils/powershell/Ansible.ModuleUtils.WebRequest.psm1:211](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/module_utils/powershell/Ansible.ModuleUtils.WebRequest.psm1#L211) |
| TLS 1.2 | code | [lib/ansible/module_utils/powershell/Ansible.ModuleUtils.WebRequest.psm1:214](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/lib/ansible/module_utils/powershell/Ansible.ModuleUtils.WebRequest.psm1#L214) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| pyca/cryptography | not named there | [requirements.txt:8](https://github.com/ansible/ansible/blob/80598205eb5e2d462c0e84e64fb65c3241b8efa1/requirements.txt#L8) |

See [about these files](../../../README.md#about-these-files).
