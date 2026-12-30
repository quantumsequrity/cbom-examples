# Home Assistant Core 2026.12.4

The cryptography in the source of [Home Assistant Core](https://github.com/home-assistant/core) 2026.12.4, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[home-assistant.cbom.json](home-assistant.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests and the folder `.github`. The file has these places too, and also `Unknown (self._ssl_cipher_list)`, `Unknown (ssl_cipher)` and `Unknown (XSalsa20)`, which the tables do not show. The scan did not read `tests`.

Make it yourself:

```
git clone --depth 1 --branch 2026.12.4 https://github.com/home-assistant/core
npx qnsqy-cbom scan core --ignore tests --target-name "Home Assistant Core" --target-version 2026.12.4 --output home-assistant.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| bcrypt | [homeassistant/auth/providers/homeassistant.py:127](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/auth/providers/homeassistant.py#L127)<br>[homeassistant/auth/providers/homeassistant.py:136](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/auth/providers/homeassistant.py#L136)<br>[homeassistant/auth/providers/homeassistant.py:144](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/auth/providers/homeassistant.py#L144) |
| BLAKE2s-40 | [homeassistant/components/tts/&#95;&#95;init&#95;&#95;.py:963](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/tts/__init__.py#L963) |
| EC-P-224 | [homeassistant/components/iseo_argo_ble/&#95;&#95;init&#95;&#95;.py:32](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/iseo_argo_ble/__init__.py#L32)<br>[homeassistant/components/iseo_argo_ble/config_flow.py:42](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/iseo_argo_ble/config_flow.py#L42) |
| EC-P-256 | [homeassistant/components/html5/config_flow.py:22](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/html5/config_flow.py#L22) |
| ECDSA-P-256-SHA-256 | [homeassistant/components/html5/http.py:209](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/html5/http.py#L209)<br>[homeassistant/components/html5/http.py:219](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/html5/http.py#L219) |
| HMAC-SHA-256 | [homeassistant/auth/&#95;&#95;init&#95;&#95;.py:636](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/auth/__init__.py#L636)<br>[homeassistant/auth/&#95;&#95;init&#95;&#95;.py:643](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/auth/__init__.py#L643)<br>[homeassistant/components/html5/http.py:209](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/html5/http.py#L209)<br>and 7 more |
| MD5 | [homeassistant/components/device_tracker/legacy.py:1122](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/device_tracker/legacy.py#L1122)<br>[homeassistant/components/emulated_hue/hue_api.py:792](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/emulated_hue/hue_api.py#L792)<br>[homeassistant/helpers/collection.py:388](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/helpers/collection.py#L388)<br>and 1 more |
| Poly1305 | [homeassistant/components/mobile_app/helpers.py:49](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/mobile_app/helpers.py#L49)<br>[homeassistant/components/mobile_app/helpers.py:66](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/mobile_app/helpers.py#L66)<br>[homeassistant/components/owntracks/messages.py:38](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/owntracks/messages.py#L38)<br>and 1 more |
| RSA-2048 | [homeassistant/components/http/server.py:579](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/http/server.py#L579) |
| RSA-PKCS1-1.5-SHA-256 | [homeassistant/components/google_assistant/http.py:64](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/google_assistant/http.py#L64) |
| SHA-1 | [homeassistant/components/backup/manager.py:2278](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/backup/manager.py#L2278)<br>[homeassistant/components/seafile/config_flow.py:158](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/seafile/config_flow.py#L158)<br>[homeassistant/components/tts/&#95;&#95;init&#95;&#95;.py:1395](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/tts/__init__.py#L1395)<br>and 1 more |
| SHA-256 | [homeassistant/components/androidtv/media_player.py:176](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/androidtv/media_player.py#L176)<br>[homeassistant/components/auth/&#95;&#95;init&#95;&#95;.py:273](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/auth/__init__.py#L273)<br>[homeassistant/components/command_line/utils.py:123](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/command_line/utils.py#L123)<br>and 16 more |
| SHA-512 | [homeassistant/helpers/template/extensions/crypto.py:62](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/helpers/template/extensions/crypto.py#L62) |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `jwt.decode` | [homeassistant/components/august/config_flow.py:49](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/august/config_flow.py#L49) |
| `jwt.decode` | [homeassistant/components/yale/config_flow.py:37](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/yale/config_flow.py#L37) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | Python ssl | [homeassistant/components/airos/helpers.py:9](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/airos/helpers.py#L9) |
| TLS | code | [homeassistant/components/airos/helpers.py:8](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/airos/helpers.py#L8)<br>[homeassistant/components/elmax/common.py:19](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/elmax/common.py#L19)<br>[homeassistant/components/http/server.py:217](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/http/server.py#L217)<br>and 9 more |
| TLS | code | [homeassistant/components/reolink/host.py:99](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/reolink/host.py#L99) |
| TLS | code | [homeassistant/components/rest/data.py:106](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/rest/data.py#L106) |
| TLS | code | [homeassistant/components/rest_command/services.py:57](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/rest_command/services.py#L57) |
| TLS | code | [homeassistant/helpers/aiohttp_client.py:245](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/helpers/aiohttp_client.py#L245) |
| TLS 1.0 | code | [homeassistant/components/airos/helpers.py:10](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/components/airos/helpers.py#L10) |
| TLS 1.2 | code | [homeassistant/util/ssl.py:253](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/util/ssl.py#L253)<br>[homeassistant/util/ssl.py:258](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/util/ssl.py#L258) |
| TLS 1.3 | code | [homeassistant/util/ssl.py:250](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/homeassistant/util/ssl.py#L250) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| AsyncSSH | 2.24.1 | [requirements_all.txt:644](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/requirements_all.txt#L644) |
| bcrypt | 5.0.0 | [pyproject.toml:43](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/pyproject.toml#L43)<br>[requirements.txt:21](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/requirements.txt#L21) |
| pyca/cryptography | 50.0.2 | [pyproject.toml:60](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/pyproject.toml#L60)<br>[requirements.txt:25](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/requirements.txt#L25) |
| PyJWT | 2.15.1 | [pyproject.toml:58](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/pyproject.toml#L58)<br>[requirements.txt:47](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/requirements.txt#L47) |
| PyNaCl | 1.6.2 | [requirements_all.txt:73](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/requirements_all.txt#L73) |
| pyOpenSSL | 26.4.0 | [pyproject.toml:63](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/pyproject.toml#L63)<br>[requirements.txt:49](https://github.com/home-assistant/core/blob/cd52891c1d391d0dcb625381e3a9462a06baab25/requirements.txt#L49) |

See [about these files](../../../README.md#about-these-files).
