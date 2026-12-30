# Find an algorithm or a library

Made from the newest list of each project in [the library](README.md), without tests. A name leads to the page of the project, which says where the algorithm or the library stands. In brackets is the rest of its name, such as the mode, or the version of a library: AES-256 (GCM) is AES-256-GCM.

What a project names in its source and what only sits in a library inside a package or an image are two different things, so packages and images have [a table of their own](#in-packages-and-images).

## Post-quantum algorithms

A project that is missing here can still use one of them: Go (from 1.24 on) and OpenSSL (from 3.5 on) offer X25519MLKEM768 for TLS by themselves.

| Algorithm | In the source of |
|---|---|
| ML-DSA-44 | [Authelia][authelia], [authentik][authentik], [Boulder][boulder], [Kubernetes][kubernetes], [Lego][lego], [ThunderID][thunderid] |
| ML-DSA-65 | [Authelia][authelia], [authentik][authentik], [Boulder][boulder], [Kubernetes][kubernetes], [Lego][lego], [ThunderID][thunderid] |
| ML-DSA-87 | [Authelia][authelia], [authentik][authentik], [Boulder][boulder], [Kubernetes][kubernetes], [Lego][lego], [ThunderID][thunderid] |
| ML-KEM-768 | [Artifact Keeper][artifact-keeper], [authentik][authentik], [Databend][databend], [Istio][istio] |
| ML-KEM-1024 | [Databend][databend], [NetBird][netbird] |
| SecP256r1MLKEM768 | [Databend][databend] |
| X25519MLKEM768 | [Artifact Keeper][artifact-keeper], [authentik][authentik], [Databend][databend], [Istio][istio] |

## Other algorithms

| Algorithm | In the source of |
|---|---|
| 3DES | [Apache CloudStack][cloudstack] (168-CBC), [PostgreSQL][postgresql] (CBC, ECB), [Traefik][traefik] (168-CBC) |
| AES | [Apache CloudStack][cloudstack] (CBC, CTR, GCM), [Argo CD][argo-cd] (GCM), [Authelia][authelia] (GCM), [Boulder][boulder] (GCM), [Dex][dex] (GCM), [Gitea][gitea] (CFB, GCM), [Grafana][grafana] (CFB, GCM), [Harbor][harbor] (CFB), [Jenkins][jenkins], [K3s][k3s] (GCM) <details><summary>and 10 more</summary>[Keycloak][keycloak] (CBC, GCM, KW), [Kubernetes][kubernetes] (GCM), [LiteLLM][litellm] (CBC, GCM), [Mattermost][mattermost] (GCM), [NATS Server][nats-server] (CTR, GCM), [NetBird][netbird] (GCM), [Synapse][synapse] (GCM), [Teleport][teleport] (GCM), [ThunderID][thunderid] (CBC, GCM), [Zulip][zulip] (GCM)</details> |
| AES-128 | [Apache APISIX][apisix] (CBC), [Apache CloudStack][cloudstack] (CBC, GCM), [Caddy][caddy] (GCM), [Cosign][cosign] (GCM), [coturn][coturn] (CTR, GCM), [Dex][dex] (GCM), [HAProxy][haproxy] (CBC, CCM, CTR, GCM, KW), [Harbor][harbor] (GCM), [HestiaCP][hestiacp] (CBC, GCM), [Istio][istio] (GCM) <details><summary>and 12 more</summary>[K3s][k3s] (GCM), [Keycloak][keycloak] (KW), [LiteLLM][litellm] (CBC, GCM), [Mattermost][mattermost] (GCM), [NATS Server][nats-server] (GCM), [NetBird][netbird] (GCM), [nginx][nginx] (CBC, CCM, CTR, GCM), [PostgreSQL][postgresql] (CBC, CFB, ECB), [Synapse][synapse], [Traefik][traefik] (CBC, GCM), [Weaviate][weaviate] (GCM), [Zulip][zulip] (GCM)</details> |
| AES-192 | [HAProxy][haproxy] (KW), [LiteLLM][litellm], [PostgreSQL][postgresql] (CBC, CFB, ECB) |
| AES-256 | [Apache APISIX][apisix] (CBC, GCM), [Apache CloudStack][cloudstack] (CBC, GCM), [Artifact Keeper][artifact-keeper] (GCM), [authentik][authentik] (CBC-HMAC-SHA-512, GCM), [Caddy][caddy] (GCM), [Cosign][cosign] (GCM), [coturn][coturn] (GCM), [Dex][dex] (GCM), [Envoy][envoy] (CBC, GCM), [HAProxy][haproxy] (CBC, CTR, GCM, KW) <details><summary>and 19 more</summary>[Harbor][harbor] (GCM), [HestiaCP][hestiacp] (CBC, GCM), [Istio][istio] (GCM), [K3s][k3s] (CBC, GCM), [Kong Gateway][kong] (GCM), [Langfuse][langfuse] (GCM), [LiteLLM][litellm] (CBC, GCM), [MariaDB Server][mariadb] (CBC), [Mattermost][mattermost] (GCM), [NetBird][netbird] (GCM), [nginx][nginx] (CBC, CTR, GCM), [PostgreSQL][postgresql] (CBC, CFB, ECB), [RabbitMQ][rabbitmq] (GCM), [Synapse][synapse], [Teleport][teleport] (CBC), [TinyPilot][tinypilot] (CBC, GCM), [Traefik][traefik] (CBC, GCM), [Weaviate][weaviate] (CFB, GCM), [Zulip][zulip] (GCM)</details> |
| Argon2 | [Keycloak][keycloak] |
| Argon2id | [Caddy][caddy], [Gitea][gitea], [NetBird][netbird], [ThunderID][thunderid], [Vaultwarden][vaultwarden] |
| bcrypt | [Argo CD][argo-cd], [Artifact Keeper][artifact-keeper], [Caddy][caddy], [Chroma][chroma], [Dex][dex], [etcd][etcd], [Gitea][gitea], [Headscale][headscale], [HestiaCP][hestiacp], [Home Assistant Core][home-assistant] <details><summary>and 9 more</summary>[Immich][immich], [Langfuse][langfuse], [Mattermost][mattermost], [NATS Server][nats-server], [NetBird][netbird], [Nextcloud Server][nextcloud], [Rancher][rancher], [Synapse][synapse], [Teleport][teleport]</details> |
| BLAKE2 | [NetBird][netbird] |
| BLAKE2b-64 | [LiteLLM][litellm], [Ray][ray] |
| BLAKE2b-128 | [Synapse][synapse], [vLLM][vllm] |
| BLAKE2b-256 | [Artifact Keeper][artifact-keeper], [LiteLLM][litellm] |
| BLAKE2b-512 | [Synapse][synapse] |
| BLAKE2s-40 | [Home Assistant Core][home-assistant] |
| BLAKE2s-256 | [NetBird][netbird] |
| BLAKE3 | [Databend][databend] |
| Blowfish | [PostgreSQL][postgresql] (CBC, CFB, ECB) |
| CAST5 | [PostgreSQL][postgresql] (CBC, ECB) |
| ChaCha20 | [HAProxy][haproxy], [NATS Server][nats-server], [nginx][nginx] |
| ChaCha20-Poly1305 | [Caddy][caddy], [Cosign][cosign], [Dex][dex], [HAProxy][haproxy], [Harbor][harbor], [HestiaCP][hestiacp], [K3s][k3s], [LiteLLM][litellm], [nginx][nginx], [OpenVPN][openvpn] <details><summary>and 4 more</summary>[Synapse][synapse], [Traefik][traefik], [Weaviate][weaviate], [Zulip][zulip]</details> |
| CTR_DRBG | [llama.cpp][llama-cpp], [OpenVPN][openvpn] |
| DES | [Apache CloudStack][cloudstack] (CBC, ECB), [PostgreSQL][postgresql] (CBC, ECB) |
| DSA | [Apache CloudStack][cloudstack], [Keycloak][keycloak] |
| EC | [Argo CD][argo-cd] (P-256), [Artifact Keeper][artifact-keeper] (P-256), [authentik][authentik] (P-256), [Cosign][cosign] (P-256), [Databend][databend] (P-256), [Envoy][envoy] (P-256), [HAProxy][haproxy], [Home Assistant Core][home-assistant] (P-224, P-256), [Keycloak][keycloak], [Linkerd][linkerd] (P-256), [OpenVPN][openvpn] (P-384), [step-ca][step-ca] (P-256) |
| ECDH | [authentik][authentik], [Boulder][boulder] (P-256, P-384, P-521), [Gitea][gitea] (P-256), [Grafana][grafana] (P-521), [Keycloak][keycloak], [Teleport][teleport] (P-256), [ThunderID][thunderid] (P-256, P-384, P-521) |
| ECDHE | [Apache CloudStack][cloudstack], [authentik][authentik] (P-256, P-384), [Databend][databend] (P-256), [Dex][dex] (P-256), [Harbor][harbor] (P-256), [HestiaCP][hestiacp], [Istio][istio] (P-256, P-384), [K3s][k3s], [Langfuse][langfuse] (P-256, P-384), [LiteLLM][litellm] (P-256, P-384, P-521) <details><summary>and 8 more</summary>[Mattermost][mattermost], [NATS Server][nats-server], [NetBird][netbird], [Synapse][synapse] (P-384), [TinyPilot][tinypilot] (P-384), [Traefik][traefik], [Weaviate][weaviate] (P-256), [Zulip][zulip]</details> |
| ECDSA | [Apache CloudStack][cloudstack], [Apache Kafka][kafka] (SHA-256), [Artifact Keeper][artifact-keeper] (SHA-384), [Authelia][authelia], [Boulder][boulder], [Cosign][cosign], [Dex][dex], [Envoy][envoy], [etcd][etcd], [Gitea][gitea] <details><summary>and 18 more</summary>[Harbor][harbor], [HestiaCP][hestiacp], [Istio][istio], [K3s][k3s], [Keycloak][keycloak] (SHA-256), [Kubernetes][kubernetes], [Linkerd][linkerd] (SHA-256), [LiteLLM][litellm], [Mattermost][mattermost], [NATS Server][nats-server], [NetBird][netbird], [step-ca][step-ca] (SHA-256), [Teleport][teleport], [ThunderID][thunderid], [TinyPilot][tinypilot], [Traefik][traefik], [Weaviate][weaviate], [Zulip][zulip]</details> |
| ECDSA-P-224 | [Argo CD][argo-cd], [Gitea][gitea] |
| ECDSA-P-256 | [Argo CD][argo-cd], [Artifact Keeper][artifact-keeper] (SHA-256), [authentik][authentik] (SHA-256), [Boulder][boulder] (SHA-256), [Databend][databend] (SHA-256), [Dex][dex] (SHA-256), [Gitea][gitea] (SHA-256), [Grafana][grafana] (SHA-256), [Home Assistant Core][home-assistant] (SHA-256), [Kubernetes][kubernetes] (SHA-256) <details><summary>and 11 more</summary>[Langfuse][langfuse] (SHA-256), [Lego][lego] (SHA-256), [Linkerd][linkerd], [LiteLLM][litellm] (SHA-256), [Mattermost][mattermost] (SHA-256), [Moby][moby] (SHA-256), [NetBird][netbird], [step-ca][step-ca], [Teleport][teleport] (SHA-256), [ThunderID][thunderid], [Zulip][zulip]</details> |
| ECDSA-P-384 | [Argo CD][argo-cd], [Artifact Keeper][artifact-keeper] (SHA-384), [authentik][authentik] (SHA-384), [Boulder][boulder] (SHA-384), [Databend][databend] (SHA-384), [Dex][dex] (SHA-384), [Gitea][gitea] (SHA-384), [Grafana][grafana] (SHA-384), [Kubernetes][kubernetes] (SHA-384), [Lego][lego] (SHA-384) <details><summary>and 5 more</summary>[LiteLLM][litellm] (SHA-384), [NetBird][netbird] (SHA-384), [step-ca][step-ca] (SHA-384), [Teleport][teleport] (SHA-384), [ThunderID][thunderid] (SHA-384)</details> |
| ECDSA-P-521 | [Argo CD][argo-cd], [authentik][authentik] (SHA-512), [Boulder][boulder] (SHA-512), [Dex][dex] (SHA-512), [etcd][etcd], [Gitea][gitea] (SHA-512), [Grafana][grafana] (SHA-512), [Kubernetes][kubernetes] (SHA-512), [Lego][lego] (SHA-512), [Teleport][teleport] (SHA-512) |
| Ed448 | [authentik][authentik] |
| Ed25519 | [Argo CD][argo-cd], [Artifact Keeper][artifact-keeper], [Authelia][authelia], [authentik][authentik], [Cosign][cosign], [Databend][databend], [Envoy][envoy], [etcd][etcd], [Gitea][gitea], [Kubernetes][kubernetes] <details><summary>and 12 more</summary>[MariaDB Server][mariadb], [NetBird][netbird], [Nextcloud Server][nextcloud], [Ollama][ollama], [RustDesk][rustdesk], [step-ca][step-ca], [Synapse][synapse], [Teleport][teleport], [ThunderID][thunderid], [Traefik][traefik], [Weaviate][weaviate], [Zulip][zulip]</details> |
| EdDSA | [Dex][dex], [Gitea][gitea], [Grafana][grafana], [Keycloak][keycloak], [Langfuse][langfuse], [LiteLLM][litellm], [NetBird][netbird], [Teleport][teleport] |
| FFDH | [coturn][coturn] (1066), [HAProxy][haproxy], [HestiaCP][hestiacp] (4096), [Jenkins][jenkins], [PostgreSQL][postgresql] (modp2048), [Zulip][zulip] (ffdhe2048) |
| FFDHE | [Apache CloudStack][cloudstack], [HestiaCP][hestiacp], [Synapse][synapse], [TinyPilot][tinypilot], [Zulip][zulip] |
| HKDF | [Argo CD][argo-cd] (SHA-256), [Authelia][authelia], [Caddy][caddy] (SHA-256), [HAProxy][haproxy], [Kubernetes][kubernetes] (SHA-256), [Langfuse][langfuse] (SHA-256), [LiteLLM][litellm] (SHA-256), [MariaDB Server][mariadb] (SHA-512), [NetBird][netbird] (SHA-256), [Nextcloud Server][nextcloud] (SHA-512), [nginx][nginx] |
| HMAC | [Apache APISIX][apisix] (SHA-1), [Apache CloudStack][cloudstack] (MD5, SHA-1, SHA-256, SHA-384, SHA-512), [Apache Kafka][kafka] (SHA-512), [Argo CD][argo-cd] (SHA-256), [Artifact Keeper][artifact-keeper] (SHA-256), [Authelia][authelia] (SHA-256, SHA-384, SHA-512), [authentik][authentik] (MD5, SHA-1, SHA-256, SHA-512), [Boulder][boulder] (SHA-256), [Caddy][caddy] (SHA-256), [coturn][coturn] (SHA-1, SHA-256, SHA-384, SHA-512) <details><summary>and 39 more</summary>[Databend][databend] (SHA-256), [Dex][dex] (SHA-256), [Envoy][envoy] (SHA-256), [etcd][etcd], [Flux][flux] (SHA-256), [Gitea][gitea] (SHA-1, SHA-256, SHA-384, SHA-512), [Grafana][grafana] (SHA-256, SHA-384, SHA-512), [HAProxy][haproxy], [HestiaCP][hestiacp] (SHA-256, SHA-384), [Home Assistant Core][home-assistant] (SHA-256), [Immich][immich] (SHA-256), [Jenkins][jenkins] (SHA-256), [Keycloak][keycloak] (SHA-256), [Kong Gateway][kong] (SHA-1), [Kubernetes][kubernetes] (SHA-256), [Langfuse][langfuse] (SHA-256), [Lego][lego] (SHA-1, SHA-256), [LiteLLM][litellm] (SHA-256, SHA-384), [Mattermost][mattermost] (SHA-256), [Moby][moby] (SHA-256), [NATS Server][nats-server] (SHA-256), [NetBird][netbird] (SHA-256), [Nextcloud Server][nextcloud] (SHA-1, SHA-256), [nginx][nginx], [OpenVPN][openvpn], [PostgreSQL][postgresql] (MD5, SHA-1, SHA-224, SHA-256, SHA-384, SHA-512), [Qdrant][qdrant] (SHA-256), [RabbitMQ][rabbitmq] (SHA-256), [Rancher][rancher] (SHA-256, SHA-512), [step-ca][step-ca] (SHA-256), [Synapse][synapse] (SHA-1, SHA-256), [Teleport][teleport] (SHA-1, SHA-256), [ThunderID][thunderid] (SHA-1), [TinyPilot][tinypilot] (SHA-384), [Traefik][traefik] (SHA-1, SHA-256), [Vaultwarden][vaultwarden] (SHA-1, SHA-256, SHA-512), [vLLM][vllm] (SHA-256), [Weaviate][weaviate] (SHA-256), [Zulip][zulip] (SHA-1, SHA-256)</details> |
| JKS-KeyProtector | [Apache CloudStack][cloudstack] (SHA-1), [Apache Tomcat][tomcat] (SHA-1) |
| MD5 | [Apache APISIX][apisix], [Apache CloudStack][cloudstack], [Apache Tomcat][tomcat], [Artifact Keeper][artifact-keeper], [authentik][authentik], [Chroma][chroma], [CoreDNS][coredns], [coturn][coturn], [Databend][databend], [Envoy][envoy] <details><summary>and 29 more</summary>[Gitea][gitea], [Grafana][grafana], [Harbor][harbor], [HestiaCP][hestiacp], [Home Assistant Core][home-assistant], [Jellyfin][jellyfin], [Jenkins][jenkins], [Keycloak][keycloak], [Kong Gateway][kong], [Kubernetes][kubernetes], [Langfuse][langfuse], [Lego][lego], [LiteLLM][litellm], [llama.cpp][llama-cpp], [MariaDB Server][mariadb], [Moby][moby], [Nextcloud Server][nextcloud], [Ollama][ollama], [OpenVPN][openvpn], [PostgreSQL][postgresql], [Prometheus][prometheus], [RabbitMQ][rabbitmq], [Rancher][rancher], [Ray][ray], [RustDesk][rustdesk], [Teleport][teleport], [vLLM][vllm], [Weaviate][weaviate], [Zulip][zulip]</details> |
| OpenPGP-S2K-iterated-salted | [Weaviate][weaviate] (SHA-256) |
| PBKDF1 | [Apache CloudStack][cloudstack] (MD5) |
| PBKDF2 | [Apache CloudStack][cloudstack] (SHA-1), [Artifact Keeper][artifact-keeper] (SHA-256, SHA-512), [Eclipse Mosquitto][mosquitto] (SHA-512), [Gitea][gitea] (SHA-256), [Grafana][grafana] (SHA-256), [Harbor][harbor], [Jellyfin][jellyfin] (SHA-1, SHA-512), [Jenkins][jenkins] (SHA-512), [K3s][k3s] (SHA-1), [Langfuse][langfuse] (SHA-256) <details><summary>and 9 more</summary>[LiteLLM][litellm] (SHA-256, SHA-384, SHA-512), [MariaDB Server][mariadb] (SHA-512), [Mattermost][mattermost] (SHA-256), [Nextcloud Server][nextcloud] (SHA-256), [RabbitMQ][rabbitmq] (SHA-256), [Rancher][rancher] (SHA3-512), [ThunderID][thunderid] (SHA-256), [TinyPilot][tinypilot] (SHA-256), [Vaultwarden][vaultwarden] (SHA-256)</details> |
| Poly1305 | [Home Assistant Core][home-assistant], [LiteLLM][litellm], [Zulip][zulip] |
| RC4 | [Apache CloudStack][cloudstack], [Traefik][traefik] (128) |
| RIPEMD-160 | [OpenVPN][openvpn] |
| RSA | [Apache CloudStack][cloudstack], [Argo CD][argo-cd], [Artifact Keeper][artifact-keeper], [Authelia][authelia], [Boulder][boulder], [Cosign][cosign], [Dex][dex], [Gitea][gitea], [HAProxy][haproxy], [HestiaCP][hestiacp] <details><summary>and 11 more</summary>[Istio][istio], [Jenkins][jenkins], [Keycloak][keycloak], [Kubernetes][kubernetes], [LiteLLM][litellm], [MariaDB Server][mariadb], [Mattermost][mattermost], [Synapse][synapse], [Teleport][teleport], [Traefik][traefik], [Vaultwarden][vaultwarden]</details> |
| RSA-1024 | [Jenkins][jenkins], [step-ca][step-ca], [Teleport][teleport] |
| RSA-2048 | [Apache CloudStack][cloudstack], [Argo CD][argo-cd], [Artifact Keeper][artifact-keeper], [authentik][authentik], [Dex][dex], [HestiaCP][hestiacp], [Home Assistant Core][home-assistant], [Immich][immich], [Jenkins][jenkins], [Keycloak][keycloak] <details><summary>and 14 more</summary>[Kubernetes][kubernetes], [Lego][lego], [LiteLLM][litellm], [MariaDB Server][mariadb], [Mattermost][mattermost], [NetBird][netbird], [Nextcloud Server][nextcloud], [RabbitMQ][rabbitmq], [Rancher][rancher], [Ray][ray], [step-ca][step-ca], [Teleport][teleport], [Traefik][traefik], [Vaultwarden][vaultwarden]</details> |
| RSA-3072 | [Apache APISIX][apisix], [Apache Tomcat][tomcat], [Argo CD][argo-cd], [Kubernetes][kubernetes], [Lego][lego], [Mattermost][mattermost], [Rancher][rancher], [Zulip][zulip] |
| RSA-4096 | [Apache Tomcat][tomcat], [authentik][authentik], [Boulder][boulder], [Envoy][envoy], [Gitea][gitea], [Grafana][grafana], [Harbor][harbor], [HestiaCP][hestiacp], [Istio][istio], [Jenkins][jenkins] <details><summary>and 13 more</summary>[K3s][k3s], [Kubernetes][kubernetes], [Lego][lego], [MariaDB Server][mariadb], [Mattermost][mattermost], [NetBird][netbird], [Rancher][rancher], [Ray][ray], [RustDesk][rustdesk], [step-ca][step-ca], [Teleport][teleport], [Traefik][traefik], [vLLM][vllm]</details> |
| RSA-8192 | [Lego][lego] |
| RSA-OAEP | [Apache CloudStack][cloudstack] (SHA-256), [authentik][authentik] (SHA-256), [Envoy][envoy] (SHA-1), [HAProxy][haproxy], [Keycloak][keycloak] (SHA-256), [MariaDB Server][mariadb], [Nextcloud Server][nextcloud] (SHA-1), [Rancher][rancher] (SHA-256), [Teleport][teleport] (SHA-256), [ThunderID][thunderid] (SHA-1, SHA-256) |
| RSA-PKCS1-1.5 | [Apache APISIX][apisix] (SHA-256-3072), [Apache CloudStack][cloudstack] (SHA-1, SHA-1-2048, SHA-256), [Apache Kafka][kafka] (SHA-256), [Apache Tomcat][tomcat] (SHA-256), [Artifact Keeper][artifact-keeper] (2048, SHA-1, SHA-256, SHA-384, SHA-512), [authentik][authentik] (SHA-256, SHA-256-2048, SHA-384), [Boulder][boulder] (4096, SHA-256), [Cosign][cosign] (SHA-256), [Databend][databend] (SHA-256, SHA-384, SHA-512), [Dex][dex] (SHA-256, SHA-384, SHA-512) <details><summary>and 31 more</summary>[Envoy][envoy] (4096), [etcd][etcd], [Gitea][gitea] (4096, SHA-1, SHA-256, SHA-384, SHA-512), [Grafana][grafana] (SHA-256, SHA-384, SHA-512), [Harbor][harbor] (SHA-1, SHA-256-4096), [HestiaCP][hestiacp] (2048), [Home Assistant Core][home-assistant] (SHA-256), [Istio][istio], [Jenkins][jenkins] (SHA-1, SHA-1-2048, SHA-256-4096, SHA-512), [K3s][k3s], [Keycloak][keycloak] (SHA-256), [Kubernetes][kubernetes] (SHA-256, SHA-256-2048, SHA-384, SHA-512), [Langfuse][langfuse] (SHA-256), [Lego][lego] (SHA-256), [LiteLLM][litellm] (SHA-256), [Mattermost][mattermost] (2048, 4096, SHA-512), [NATS Server][nats-server], [NetBird][netbird] (SHA-256-4096), [Nextcloud Server][nextcloud] (SHA-256, SHA-256-2048), [OpenVPN][openvpn], [Rancher][rancher] (SHA-256), [RustDesk][rustdesk] (4096), [step-ca][step-ca] (SHA-1-1024, SHA-256, SHA-256-1024, SHA-256-2048, SHA-256-4096, SHA-512-2048), [Teleport][teleport] (4096, SHA-1, SHA-1-2048, SHA-256, SHA-256-2048, SHA-384, SHA-384-4096, SHA-512, SHA-512-2048), [ThunderID][thunderid], [TinyPilot][tinypilot], [Traefik][traefik], [Vaultwarden][vaultwarden] (SHA-256), [vLLM][vllm] (4096), [Weaviate][weaviate], [Zulip][zulip]</details> |
| RSA-PSS | [Artifact Keeper][artifact-keeper] (SHA-256, SHA-384, SHA-512), [Boulder][boulder] (SHA-256), [Envoy][envoy], [etcd][etcd], [Grafana][grafana] (SHA-256, SHA-384, SHA-512), [Harbor][harbor], [Keycloak][keycloak], [Kubernetes][kubernetes] (SHA-256, SHA-384, SHA-512), [LiteLLM][litellm] (SHA-256), [Teleport][teleport] (SHA-256, SHA-384, SHA-512), [ThunderID][thunderid] |
| scrypt | [Argo CD][argo-cd], [Gitea][gitea], [K3s][k3s], [LiteLLM][litellm], [Mattermost][mattermost], [Rancher][rancher] |
| SHA1PRNG | [Apache CloudStack][cloudstack], [Apache Tomcat][tomcat], [Jenkins][jenkins], [Keycloak][keycloak] |
| SHA3-256 | [Teleport][teleport] |
| SHA3-512 | [Rancher][rancher] |
| SHA-1 | [Apache APISIX][apisix], [Apache CloudStack][cloudstack], [Apache Tomcat][tomcat], [Artifact Keeper][artifact-keeper], [Authelia][authelia], [authentik][authentik], [Boulder][boulder], [containerd][containerd], [coturn][coturn], [Databend][databend] <details><summary>and 38 more</summary>[Eclipse Mosquitto][mosquitto], [Envoy][envoy], [etcd][etcd], [Gitea][gitea], [Grafana][grafana], [HAProxy][haproxy], [Harbor][harbor], [HestiaCP][hestiacp], [Home Assistant Core][home-assistant], [Immich][immich], [Jellyfin][jellyfin], [Jenkins][jenkins], [Keycloak][keycloak], [Kong Gateway][kong], [Kubernetes][kubernetes], [Langfuse][langfuse], [Lego][lego], [LiteLLM][litellm], [llama.cpp][llama-cpp], [MariaDB Server][mariadb], [Mattermost][mattermost], [NATS Server][nats-server], [NetBird][netbird], [Nextcloud Server][nextcloud], [nginx][nginx], [OpenVPN][openvpn], [PostgreSQL][postgresql], [Rancher][rancher], [Ray][ray], [Redis][redis], [step-ca][step-ca], [Synapse][synapse], [Teleport][teleport], [ThunderID][thunderid], [Traefik][traefik], [Valkey][valkey], [vLLM][vllm], [Zulip][zulip]</details> |
| SHA-224 | [Databend][databend], [Envoy][envoy], [Gitea][gitea], [MariaDB Server][mariadb], [OpenVPN][openvpn], [PostgreSQL][postgresql] |
| SHA-256 | [Apache APISIX][apisix], [Apache CloudStack][cloudstack], [Apache Kafka][kafka], [Apache Tomcat][tomcat], [Argo CD][argo-cd], [Artifact Keeper][artifact-keeper], [Authelia][authelia], [authentik][authentik], [Boulder][boulder], [Caddy][caddy] <details><summary>and 59 more</summary>[Chroma][chroma], [containerd][containerd], [CoreDNS][coredns], [Cosign][cosign], [coturn][coturn], [Databend][databend], [Dex][dex], [Eclipse Mosquitto][mosquitto], [Envoy][envoy], [etcd][etcd], [Flux][flux], [Gitea][gitea], [Grafana][grafana], [HAProxy][haproxy], [Harbor][harbor], [Headscale][headscale], [Helm][helm], [HestiaCP][hestiacp], [Home Assistant Core][home-assistant], [Immich][immich], [Istio][istio], [Jellyfin][jellyfin], [Jenkins][jenkins], [K3s][k3s], [Keycloak][keycloak], [Kong Gateway][kong], [Kubernetes][kubernetes], [Langfuse][langfuse], [Lego][lego], [Linkerd][linkerd], [LiteLLM][litellm], [llama.cpp][llama-cpp], [MariaDB Server][mariadb], [Mattermost][mattermost], [Moby][moby], [NATS Server][nats-server], [NetBird][netbird], [Nextcloud Server][nextcloud], [nginx][nginx], [Ollama][ollama], [OpenVPN][openvpn], [PostgreSQL][postgresql], [Prometheus][prometheus], [Qdrant][qdrant], [RabbitMQ][rabbitmq], [Rancher][rancher], [Ray][ray], [Redis][redis], [RustDesk][rustdesk], [step-ca][step-ca], [Synapse][synapse], [Teleport][teleport], [ThunderID][thunderid], [Traefik][traefik], [Valkey][valkey], [Vaultwarden][vaultwarden], [vLLM][vllm], [Weaviate][weaviate], [Zulip][zulip]</details> |
| SHA-384 | [Apache APISIX][apisix], [Artifact Keeper][artifact-keeper], [authentik][authentik], [coturn][coturn], [Databend][databend], [Dex][dex], [Envoy][envoy], [Gitea][gitea], [HAProxy][haproxy], [HestiaCP][hestiacp] <details><summary>and 7 more</summary>[Keycloak][keycloak], [Kong Gateway][kong], [MariaDB Server][mariadb], [nginx][nginx], [OpenVPN][openvpn], [PostgreSQL][postgresql], [ThunderID][thunderid]</details> |
| SHA-512 | [Apache APISIX][apisix], [Apache CloudStack][cloudstack], [Apache Kafka][kafka], [Artifact Keeper][artifact-keeper], [Authelia][authelia], [authentik][authentik], [CoreDNS][coredns], [Cosign][cosign], [coturn][coturn], [Databend][databend] <details><summary>and 23 more</summary>[Dex][dex], [Eclipse Mosquitto][mosquitto], [Envoy][envoy], [Gitea][gitea], [Grafana][grafana], [HAProxy][haproxy], [Home Assistant Core][home-assistant], [Jenkins][jenkins], [Keycloak][keycloak], [Kong Gateway][kong], [Kubernetes][kubernetes], [llama.cpp][llama-cpp], [MariaDB Server][mariadb], [Mattermost][mattermost], [Nextcloud Server][nextcloud], [OpenVPN][openvpn], [PostgreSQL][postgresql], [RabbitMQ][rabbitmq], [Rancher][rancher], [ThunderID][thunderid], [Traefik][traefik], [vLLM][vllm], [Zulip][zulip]</details> |
| SHA-512/256 | [Authelia][authelia], [Kubernetes][kubernetes], [Vaultwarden][vaultwarden] |
| SHAKE128 | [Ray][ray] |
| SHAKE256 | [Artifact Keeper][artifact-keeper], [authentik][authentik] |
| x25519 | [Artifact Keeper][artifact-keeper], [authentik][authentik], [Caddy][caddy], [Cosign][cosign], [Databend][databend], [Harbor][harbor], [Istio][istio], [LiteLLM][litellm], [NetBird][netbird], [Zulip][zulip] |
| XChaCha20-Poly1305 | [NATS Server][nats-server] |

## Libraries

Where no file of a project settles the version, the range that it asks for stands there, such as &gt;= 2.1.

| Library | In the source of |
|---|---|
| @noble/hashes (npm) | [Argo CD][argo-cd] (1.4.0, 1.8.0), [authentik][authentik] (1.4.0), [Harbor][harbor] (1.4.0), [Immich][immich] (1.4.0, 1.8.0, 2.4.0), [Keycloak][keycloak] (2.0.1), [Langfuse][langfuse] (1.7.1), [Linkerd][linkerd] (1.4.0), [Nextcloud Server][nextcloud] (1.4.0), [Teleport][teleport] (1.4.0, 1.8.0), [Traefik][traefik] (2.4.0), [Zulip][zulip] (1.8.0) |
| @peculiar/x509 (npm) | [Argo CD][argo-cd] (1.14.3), [authentik][authentik] (1.14.3), [Harbor][harbor] (1.14.3), [Immich][immich] (1.14.3, 2.1.0), [Linkerd][linkerd] (1.14.3), [Nextcloud Server][nextcloud] (1.14.3), [Zulip][zulip] (1.14.3) |
| aes (crates.io) | [Artifact Keeper][artifact-keeper] (0.8.4, 0.9.3), [Chroma][chroma] (0.8.4), [Databend][databend] (0.8.4, 0.9.4), [LiteLLM][litellm] (0.8.4), [RustDesk][rustdesk] (0.8.4), [Teleport][teleport] (0.9.1), [Vaultwarden][vaultwarden] (0.9.4) |
| aes-gcm (crates.io) | [Artifact Keeper][artifact-keeper] (0.10.3), [Databend][databend] (0.10.3), [LiteLLM][litellm] (0.10.3), [RustDesk][rustdesk] (0.10.3), [Teleport][teleport] (0.11.0-rc.4), [Vaultwarden][vaultwarden] (0.11.1) |
| aes-kw (crates.io) | [Artifact Keeper][artifact-keeper] (0.2.1), [Teleport][teleport] (0.3.1), [Vaultwarden][vaultwarden] (0.3.1) |
| argon2-cffi (PyPI) | [authentik][authentik] (25.1.0), [LiteLLM][litellm] (25.1.0), [Ray][ray] (25.1.0), [Zulip][zulip] (25.1.0) |
| argon2-cffi-bindings (PyPI) | [authentik][authentik] (26.1.0), [LiteLLM][litellm] (25.1.0), [Ray][ray] (25.1.0), [Zulip][zulip] (26.1.0) |
| aws-lc-fips-sys (crates.io) | [Artifact Keeper][artifact-keeper] (0.14.2), [authentik][authentik] (0.14.2), [Langfuse][langfuse] (0.14.5), [LiteLLM][litellm] (0.14.4) |
| aws-lc-rs (crates.io) | [Artifact Keeper][artifact-keeper] (1.18.1), [authentik][authentik] (1.19.0), [Chroma][chroma] (1.16.2), [Databend][databend] (1.19.0), [Langfuse][langfuse] (1.20.0), [Linkerd][linkerd] (1.17.0), [LiteLLM][litellm] (1.19.0), [Qdrant][qdrant] (1.18.1), [Teleport][teleport] (1.18.2), [Vaultwarden][vaultwarden] (1.20.0) |
| aws-lc-sys (crates.io) | [Artifact Keeper][artifact-keeper] (0.45.0), [authentik][authentik] (0.47.0), [Chroma][chroma] (0.39.0), [Databend][databend] (0.47.0), [Langfuse][langfuse] (0.48.0), [Linkerd][linkerd] (0.41.0), [LiteLLM][litellm] (0.47.0), [Qdrant][qdrant] (0.45.0), [Teleport][teleport] (0.46.0), [Vaultwarden][vaultwarden] (0.48.0) |
| bcrypt (PyPI) | [authentik][authentik] (5.0.0), [Chroma][chroma] (&#62;=4.0.1, &#62;= 4.0.1), [Home Assistant Core][home-assistant] (5.0.0), [Synapse][synapse] (5.0.0) |
| blake2 (crates.io) | [Artifact Keeper][artifact-keeper] (0.10.6, 0.11.0), [Synapse][synapse] (0.11.0), [Vaultwarden][vaultwarden] (0.11.0) |
| Bouncy Castle for Java | [Apache CloudStack][cloudstack] (1.83), [Jenkins][jenkins] (1.85.2), [Keycloak][keycloak] |
| browserify-aes (npm) | [Apache CloudStack][cloudstack] (1.2.0), [Mattermost][mattermost] (1.2.0), [Nextcloud Server][nextcloud] (1.2.0) |
| browserify-cipher (npm) | [Apache CloudStack][cloudstack] (1.0.1), [Mattermost][mattermost] (1.0.1), [Nextcloud Server][nextcloud] (1.0.1) |
| browserify-des (npm) | [Apache CloudStack][cloudstack] (1.0.2), [Mattermost][mattermost] (1.0.2), [Nextcloud Server][nextcloud] (1.0.2) |
| browserify-rsa (npm) | [Apache CloudStack][cloudstack] (4.1.0), [Mattermost][mattermost] (4.1.1), [Nextcloud Server][nextcloud] (4.1.1) |
| browserify-sign (npm) | [Apache CloudStack][cloudstack] (4.2.1), [Mattermost][mattermost] (4.2.6), [Nextcloud Server][nextcloud] (4.2.6) |
| cbc (crates.io) | [Artifact Keeper][artifact-keeper] (0.1.2), [Databend][databend] (0.1.2), [LiteLLM][litellm] (0.1.2), [RustDesk][rustdesk] (0.1.2), [Teleport][teleport] (0.2.1), [Vaultwarden][vaultwarden] (0.2.1) |
| chacha20 (crates.io) | [Artifact Keeper][artifact-keeper] (0.10.0), [authentik][authentik] (0.10.2), [Chroma][chroma] (0.10.0), [Databend][databend] (0.10.0), [Envoy][envoy] (0.10.0), [Langfuse][langfuse] (0.10.2), [Linkerd][linkerd] (0.10.0), [LiteLLM][litellm] (0.10.1), [Qdrant][qdrant] (0.10.2), [Synapse][synapse] (0.10.1) <details><summary>and 3 more</summary>[Teleport][teleport] (0.10.0), [Vaultwarden][vaultwarden] (0.10.2), [vLLM][vllm] (0.10.2)</details> |
| create-ecdh (npm) | [Apache CloudStack][cloudstack] (4.0.4), [Mattermost][mattermost] (4.0.4), [Nextcloud Server][nextcloud] (4.0.4) |
| create-hash (npm) | [Apache CloudStack][cloudstack] (1.2.0), [Mattermost][mattermost] (1.2.0), [Nextcloud Server][nextcloud] (1.2.0) |
| create-hmac (npm) | [Apache CloudStack][cloudstack] (1.1.7), [Mattermost][mattermost] (1.1.7), [Nextcloud Server][nextcloud] (1.1.7) |
| crypto-browserify (npm) | [Apache CloudStack][cloudstack] (3.12.0), [Mattermost][mattermost] (3.12.1), [Nextcloud Server][nextcloud] (3.12.1) |
| ctr (crates.io) | [Artifact Keeper][artifact-keeper] (0.9.2), [Databend][databend] (0.9.2), [LiteLLM][litellm] (0.9.2), [RustDesk][rustdesk] (0.9.2), [Teleport][teleport] (0.10.1), [Vaultwarden][vaultwarden] (0.10.1) |
| curve25519-dalek (crates.io) | [Artifact Keeper][artifact-keeper] (4.1.3), [LiteLLM][litellm] (4.1.3), [Qdrant][qdrant] (5.1.0), [RustDesk][rustdesk] (4.1.3), [Synapse][synapse] (5.0.0), [Teleport][teleport] (5.0.0-rc.1), [Vaultwarden][vaultwarden] (5.1.0) |
| des (crates.io) | [Artifact Keeper][artifact-keeper] (0.8.1), [LiteLLM][litellm] (0.8.1), [Teleport][teleport] (0.9.0) |
| des.js (npm) | [Apache CloudStack][cloudstack] (1.0.1), [Mattermost][mattermost] (1.1.0), [Nextcloud Server][nextcloud] (1.1.0) |
| diffie-hellman (npm) | [Apache CloudStack][cloudstack] (5.0.3), [Mattermost][mattermost] (5.0.3), [Nextcloud Server][nextcloud] (5.0.3) |
| ecdsa (crates.io) | [Artifact Keeper][artifact-keeper] (0.16.9), [Chroma][chroma] (0.14.8), [Databend][databend] (0.16.9), [LiteLLM][litellm] (0.16.9), [Qdrant][qdrant] (0.17.0), [RustDesk][rustdesk] (0.16.9), [Teleport][teleport] (0.17.0-rc.22), [Vaultwarden][vaultwarden] (0.17.1) |
| ed25519 (crates.io) | [Artifact Keeper][artifact-keeper] (2.2.3), [LiteLLM][litellm] (2.2.3), [Qdrant][qdrant] (3.0.0), [RustDesk][rustdesk] (1.5.2, 1.5.3), [Synapse][synapse] (3.0.0), [Teleport][teleport] (3.0.0), [Vaultwarden][vaultwarden] (3.0.0) |
| ed25519-dalek (crates.io) | [Artifact Keeper][artifact-keeper] (2.2.0), [LiteLLM][litellm] (2.2.0), [Qdrant][qdrant] (3.0.0), [Synapse][synapse] (3.0.0), [Teleport][teleport] (3.0.0-rc.1), [Vaultwarden][vaultwarden] (3.0.0) |
| elliptic (npm) | [Apache CloudStack][cloudstack] (6.5.4), [Mattermost][mattermost] (6.6.1), [Nextcloud Server][nextcloud] (6.6.1) |
| elliptic-curve (crates.io) | [Artifact Keeper][artifact-keeper] (0.13.8), [Chroma][chroma] (0.12.3), [Databend][databend] (0.13.8), [LiteLLM][litellm] (0.13.8), [Qdrant][qdrant] (0.14.3), [RustDesk][rustdesk] (0.13.8), [Teleport][teleport] (0.14.1), [Vaultwarden][vaultwarden] (0.14.3) |
| evp_bytestokey (npm) | [Apache CloudStack][cloudstack] (1.0.3), [Mattermost][mattermost] (1.0.3), [Nextcloud Server][nextcloud] (1.0.3) |
| filippo.io/edwards25519 | [Authelia][authelia] (v1.2.0), [Boulder][boulder] (v1.1.1), [Caddy][caddy] (v1.2.0), [Cosign][cosign] (v1.2.0), [Dex][dex] (v1.2.0), [etcd][etcd] (v1.1.1), [Gitea][gitea] (v1.2.0), [Grafana][grafana] (v1.2.0), [Headscale][headscale] (v1.2.0), [K3s][k3s] (v1.2.0) <details><summary>and 3 more</summary>[Mattermost][mattermost] (v1.2.0), [NetBird][netbird] (v1.1.1), [step-ca][step-ca] (v1.2.0)</details> |
| ghash (crates.io) | [Artifact Keeper][artifact-keeper] (0.5.1), [Databend][databend] (0.5.1), [LiteLLM][litellm] (0.5.1), [RustDesk][rustdesk] (0.5.1), [Teleport][teleport] (0.6.0), [Vaultwarden][vaultwarden] (0.6.0) |
| github.com/cloudflare/circl | [Argo CD][argo-cd] (v1.6.3), [Caddy][caddy] (v1.6.5), [containerd][containerd] (v1.6.3), [Cosign][cosign] (v1.6.3), [Flux][flux] (v1.6.5), [Gitea][gitea] (v1.6.3), [Grafana][grafana] (v1.6.5), [Helm][helm] (v1.6.3), [K3s][k3s] (v1.6.3), [LiteLLM][litellm] (v1.6.1) <details><summary>and 5 more</summary>[Mattermost][mattermost] (v1.6.3), [Moby][moby] (v1.6.3), [NetBird][netbird], [Rancher][rancher] (v1.6.3), [Teleport][teleport] (v1.6.3)</details> |
| github.com/decred/dcrd/dcrec/secp256k1 | [Cosign][cosign] (v4.4.1), [Istio][istio] (v4.4.0), [K3s][k3s] (v4.4.1) |
| github.com/digitorus/pkcs7 | [Cosign][cosign] (v0.0.0-20260821105541-05f79448fa77), [Moby][moby] (v0.0.0-20230818184609-3a137a874352), [Teleport][teleport] (v0.0.0-20250730155240-ffadbf3f398c) |
| github.com/go-jose/go-jose | [Argo CD][argo-cd] (v3.0.5, v4.1.7), [Boulder][boulder] (v4.1.8), [Caddy][caddy] (v3.0.5, v4.1.6), [containerd][containerd] (v4.1.7), [CoreDNS][coredns] (v4.1.4), [Cosign][cosign] (v4.1.9), [Dex][dex] (v4.1.5), [Flux][flux] (v4.1.6), [Gitea][gitea] (v4.1.8), [Grafana][grafana] (v4.1.9) <details><summary>and 13 more</summary>[Harbor][harbor] (v4.1.6), [Headscale][headscale] (v4.1.8), [Helm][helm] (v4.1.4), [Istio][istio] (v4.1.9), [K3s][k3s] (v4.1.7), [Kubernetes][kubernetes] (v4.1.9), [Lego][lego] (v4.1.9), [NetBird][netbird] (v4.1.4), [Rancher][rancher] (v4.1.6), [step-ca][step-ca] (v4.1.9), [Teleport][teleport] (v3.0.6-0.20261030183946-0e502b87c7aa, v4.1.6), [Traefik][traefik] (v4.1.9), [Weaviate][weaviate] (v4.1.6)</details> |
| github.com/golang-jwt/jwt | [Argo CD][argo-cd] (v4.5.2, v5.3.1), [Authelia][authelia] (v5.3.1), [authentik][authentik] (v5.3.1), [CoreDNS][coredns] (v4.5.2, v5.3.1), [Cosign][cosign] (v4.5.2, v5.3.1), [Dex][dex] (v5.3.1), [etcd][etcd] (v5.3.1), [Flux][flux] (v5.3.1), [Gitea][gitea] (v5.4.0), [Grafana][grafana] (v4.5.2, v5.3.1) <details><summary>and 16 more</summary>[Harbor][harbor] (v4.5.2, v5.3.1), [Headscale][headscale] (v5.3.1), [K3s][k3s] (v5.3.1), [Kubernetes][kubernetes] (v5.3.1), [Lego][lego] (v4.5.2, v5.3.1), [Linkerd][linkerd] (v5.3.1), [Mattermost][mattermost] (v5.3.1), [Moby][moby] (v5.3.1), [NetBird][netbird] (v4.5.2, v5.3.1), [Prometheus][prometheus] (v5.3.1), [Rancher][rancher] (v4.5.2, v5.3.1), [step-ca][step-ca] (v5.3.1), [Teleport][teleport] (v4.5.2, v5.3.1), [ThunderID][thunderid] (v5.3.1), [Traefik][traefik] (v4.5.2, v5.3.1), [Weaviate][weaviate] (v4.5.2, v5.3.1)</details> |
| github.com/google/go-tpm | [Authelia][authelia] (v0.9.8), [Caddy][caddy] (v0.9.8), [Dex][dex] (v0.9.8), [Gitea][gitea] (v0.9.8), [Grafana][grafana] (v0.9.8), [K3s][k3s] (v0.9.8), [NATS Server][nats-server] (v0.9.8), [NetBird][netbird] (v0.9.8), [step-ca][step-ca] (v0.9.8), [Teleport][teleport] (v0.9.8), [ThunderID][thunderid] (v0.9.8) |
| github.com/miekg/pkcs11 | [Boulder][boulder], [containerd][containerd] (v1.1.2), [Cosign][cosign] (v1.1.2), [K3s][k3s] (v1.1.2), [Teleport][teleport] (v1.1.2) |
| github.com/nats-io/nkeys | [Argo CD][argo-cd] (v0.4.11), [Grafana][grafana] (v0.4.16), [K3s][k3s] (v0.4.17), [NATS Server][nats-server] (v0.5.1) |
| github.com/ProtonMail/go-crypto | [Argo CD][argo-cd] (v1.1.6), [containerd][containerd] (v1.4.1), [Cosign][cosign] (v1.5.2), [Flux][flux] (v1.5.2), [Gitea][gitea] (v1.5.2), [Grafana][grafana] (v1.5.2), [Helm][helm] (v1.4.1), [K3s][k3s] (v1.4.1), [LiteLLM][litellm] (v1.3.0), [Mattermost][mattermost] (v1.5.2) <details><summary>and 4 more</summary>[Moby][moby] (v1.4.1), [NetBird][netbird] (v1.3.0), [Rancher][rancher] (v1.4.1), [Teleport][teleport] (v1.1.6)</details> |
| github.com/quic-go/quic-go | [Caddy][caddy] (v0.63.0), [CoreDNS][coredns] (v0.64.1), [Istio][istio] (v0.66.0), [K3s][k3s] (v0.64.1), [NetBird][netbird] (v0.64.0), [Ollama][ollama] (v0.64.1), [Prometheus][prometheus] (v0.64.0), [Teleport][teleport] (v0.59.1), [Traefik][traefik] (v0.66.0) |
| github.com/russellhaering/goxmldsig | [Dex][dex] (v1.6.1), [Grafana][grafana] (v1.6.1), [Mattermost][mattermost] (v1.6.1), [NetBird][netbird] (v1.6.0), [Rancher][rancher] (v1.6.1), [Teleport][teleport] (v1.6.0) |
| github.com/smallstep/pkcs7 | [Caddy][caddy] (v0.2.3), [containerd][containerd] (v0.2.1), [Grafana][grafana] (v0.2.3), [K3s][k3s] (v0.2.1), [step-ca][step-ca] (v0.3.0) |
| github.com/tjfoc/gmsm | [Cosign][cosign] (v1.4.1), [Lego][lego] (v1.4.1), [Rancher][rancher] (v1.4.1), [Traefik][traefik] (v1.4.1) |
| github.com/youmark/pkcs8 | [Cosign][cosign] (v0.0.0-20240726163527-a2c0da244d78), [Grafana][grafana] (v0.0.0-20240726163527-a2c0da244d78), [Lego][lego] (v0.0.0-20240726163527-a2c0da244d78), [Moby][moby] (v0.0.0-20240726163527-a2c0da244d78), [Prometheus][prometheus] (v0.0.0-20240726163527-a2c0da244d78), [Teleport][teleport] (v0.0.0-20240726163527-a2c0da244d78), [Traefik][traefik] (v0.0.0-20240726163527-a2c0da244d78) |
| github.com/zeebo/blake3 | [Caddy][caddy] (v0.2.4), [CoreDNS][coredns] (v0.2.4), [Gitea][gitea] (v0.2.4), [NetBird][netbird] (v0.2.3) |
| go.step.sm/crypto | [Caddy][caddy] (v0.91.0), [step-ca][step-ca] (v0.95.0), [Teleport][teleport] (v0.82.0-dev3) |
| golang.org/x/crypto | [Argo CD][argo-cd] (v0.58.0), [Authelia][authelia] (v0.57.0), [authentik][authentik] (v0.59.0), [Boulder][boulder] (v0.60.0), [Caddy][caddy] (v0.57.0), [Chroma][chroma] (v0.25.0), [containerd][containerd] (v0.57.0), [CoreDNS][coredns] (v0.57.0), [Cosign][cosign] (v0.61.0), [Dex][dex] (v0.57.0) <details><summary>and 25 more</summary>[etcd][etcd] (v0.60.0), [Flux][flux] (v0.58.0), [Gitea][gitea] (v0.62.0), [Grafana][grafana] (v0.59.0, v0.61.0), [Harbor][harbor] (v0.57.0), [Headscale][headscale] (v0.62.0), [Helm][helm] (v0.58.0), [Istio][istio] (v0.61.0), [K3s][k3s] (v0.54.0), [Kubernetes][kubernetes] (v0.59.0), [Lego][lego] (v0.61.0), [Linkerd][linkerd] (v0.53.0), [LiteLLM][litellm] (v0.53.0), [Mattermost][mattermost] (v0.60.0), [Moby][moby] (v0.60.0), [NATS Server][nats-server] (v0.61.0), [NetBird][netbird] (v0.57.0), [Ollama][ollama] (v0.60.0), [Prometheus][prometheus] (v0.59.0), [Rancher][rancher] (v0.59.0), [step-ca][step-ca] (v0.61.0), [Teleport][teleport] (v0.58.0), [ThunderID][thunderid] (v0.58.0), [Traefik][traefik] (v0.61.0), [Weaviate][weaviate] (v0.58.0)</details> |
| hash.js (npm) | [Apache CloudStack][cloudstack] (1.1.7), [Mattermost][mattermost] (1.1.7), [Nextcloud Server][nextcloud] (1.1.7) |
| hkdf (crates.io) | [Artifact Keeper][artifact-keeper] (0.12.4, 0.13.0), [authentik][authentik] (0.12.4, 0.13.0), [Chroma][chroma] (0.12.4), [Databend][databend] (0.12.4), [LiteLLM][litellm] (0.12.4, 0.13.0), [RustDesk][rustdesk] (0.12.4), [Teleport][teleport] (0.13.0), [Vaultwarden][vaultwarden] (0.13.0) |
| hmac (crates.io) | [Artifact Keeper][artifact-keeper] (0.12.1, 0.13.0), [authentik][authentik] (0.12.1, 0.13.0), [Chroma][chroma] (0.12.1), [Databend][databend] (0.12.1, 0.13.0), [LiteLLM][litellm] (0.12.1, 0.13.0), [Qdrant][qdrant] (0.13.0), [RustDesk][rustdesk] (0.12.1), [Synapse][synapse] (0.13.0), [Teleport][teleport] (0.13.0), [Vaultwarden][vaultwarden] (0.13.0), [vLLM][vllm] (0.12.1) |
| hmac-drbg (npm) | [Apache CloudStack][cloudstack] (1.0.1), [Mattermost][mattermost] (1.0.1), [Nextcloud Server][nextcloud] (1.0.1) |
| http-signature (npm) | [Apache CloudStack][cloudstack] (1.2.0), [Harbor][harbor] (1.4.0), [Langfuse][langfuse] (1.3.1) |
| ItsDangerous (PyPI) | [Immich][immich] (2.2.0), [LiteLLM][litellm] (2.2.0), [Ray][ray] (2.2.0), [TinyPilot][tinypilot] (2.2.0) |
| jose (npm) | [Grafana][grafana] (6.2.1), [Harbor][harbor] (6.2.8), [Immich][immich] (6.2.19), [Langfuse][langfuse] (4.15.9, 6.2.3), [llama.cpp][llama-cpp] (6.2.16, 6.2.19) |
| jsonwebtoken (crates.io) | [Artifact Keeper][artifact-keeper] (10.4.0, 11.1.0), [authentik][authentik] (11.1.0), [Chroma][chroma] (10.3.0), [Databend][databend] (9.3.1), [LiteLLM][litellm] (11.1.0), [Qdrant][qdrant] (12.0.0), [Vaultwarden][vaultwarden] (12.0.0) |
| jsonwebtoken (npm) | [Immich][immich] (9.0.3), [Langfuse][langfuse] (9.0.3), [LiteLLM][litellm] (9.0.3) |
| jwa (npm) | [Chroma][chroma] (2.0.1), [Immich][immich] (2.0.1), [Langfuse][langfuse] (2.0.1), [LiteLLM][litellm] (2.0.1) |
| jws (npm) | [Chroma][chroma] (4.0.0), [Immich][immich] (4.0.1), [Langfuse][langfuse] (4.0.1), [LiteLLM][litellm] (4.0.1) |
| keccak (crates.io) | [Artifact Keeper][artifact-keeper] (0.1.6, 0.2.0), [Chroma][chroma] (0.1.6), [Teleport][teleport] (0.2.0) |
| md5 (crates.io) | [Chroma][chroma] (0.7.0), [Databend][databend] (0.8.1), [Immich][immich] (0.8.1), [RustDesk][rustdesk] (0.7.0), [Vaultwarden][vaultwarden] (0.8.1) |
| md5.js (npm) | [Apache CloudStack][cloudstack] (1.3.5), [Mattermost][mattermost] (1.3.5), [Nextcloud Server][nextcloud] (1.3.5) |
| md-5 (crates.io) | [Artifact Keeper][artifact-keeper] (0.10.6, 0.11.0), [authentik][authentik] (0.11.0), [Chroma][chroma] (0.10.6), [Databend][databend] (0.10.6, 0.11.0), [LiteLLM][litellm] (0.11.0), [Qdrant][qdrant] (0.11.0), [RustDesk][rustdesk] (0.10.6), [Synapse][synapse] (0.11.0), [Teleport][teleport] (0.10.6, 0.11.0), [Vaultwarden][vaultwarden] (0.11.0) |
| native-tls (crates.io) | [Artifact Keeper][artifact-keeper] (0.2.18), [Chroma][chroma] (0.2.18), [RustDesk][rustdesk] (0.2.12), [vLLM][vllm] (0.2.18) |
| node-forge (npm) | [Apache CloudStack][cloudstack] (0.10.0), [Grafana][grafana] (1.4.4), [Linkerd][linkerd] (1.4.0), [Mattermost][mattermost] (1.4.0), [Prometheus][prometheus] (1.4.0), [Ray][ray] (1.3.1), [Teleport][teleport] (1.4.2) |
| OpenSSL (vcpkg) | [coturn][coturn], [Eclipse Mosquitto][mosquitto], [OpenVPN][openvpn] |
| openssl-src (crates.io) | [Artifact Keeper][artifact-keeper] (300.5.5+3.5.5), [RustDesk][rustdesk] (300.5.3+3.5.4), [vLLM][vllm] (300.5.5+3.5.5) |
| openssl-sys (crates.io) | [Artifact Keeper][artifact-keeper] (0.9.118), [Chroma][chroma] (0.9.112), [Linkerd][linkerd] (0.9.117), [RustDesk][rustdesk] (0.9.104), [vLLM][vllm] (0.9.117) |
| p256 (crates.io) | [Artifact Keeper][artifact-keeper] (0.13.2), [Chroma][chroma] (0.11.1), [Databend][databend] (0.13.2), [LiteLLM][litellm] (0.13.2), [Qdrant][qdrant] (0.14.0), [RustDesk][rustdesk] (0.13.2), [Teleport][teleport] (0.14.0-rc.14), [Vaultwarden][vaultwarden] (0.14.0) |
| p384 (crates.io) | [Artifact Keeper][artifact-keeper] (0.13.1), [Databend][databend] (0.13.1), [LiteLLM][litellm] (0.13.1), [Qdrant][qdrant] (0.14.0), [RustDesk][rustdesk] (0.13.1), [Teleport][teleport] (0.14.0-rc.14), [Vaultwarden][vaultwarden] (0.14.0) |
| p521 (crates.io) | [Artifact Keeper][artifact-keeper] (0.13.3), [Teleport][teleport] (0.14.0-rc.14), [Vaultwarden][vaultwarden] (0.14.1) |
| pbkdf2 (crates.io) | [Artifact Keeper][artifact-keeper] (0.12.2, 0.13.0), [Chroma][chroma] (0.12.2), [Databend][databend] (0.12.2, 0.13.0), [LiteLLM][litellm] (0.12.2), [Teleport][teleport] (0.13.0), [Vaultwarden][vaultwarden] (0.13.0) |
| pbkdf2 (npm) | [Apache CloudStack][cloudstack] (3.1.2), [Mattermost][mattermost] (3.1.7), [Nextcloud Server][nextcloud] (3.1.5, 3.1.7) |
| pkcs1 (crates.io) | [Artifact Keeper][artifact-keeper] (0.7.5), [Chroma][chroma] (0.7.5), [Databend][databend] (0.7.5), [LiteLLM][litellm] (0.7.5), [Qdrant][qdrant] (0.8.0), [Teleport][teleport] (0.7.5, 0.8.0-rc.4), [Vaultwarden][vaultwarden] (0.8.0) |
| pkcs5 (crates.io) | [Artifact Keeper][artifact-keeper] (0.7.1), [Databend][databend] (0.7.1), [LiteLLM][litellm] (0.7.1), [Vaultwarden][vaultwarden] (0.8.1) |
| pkcs8 (crates.io) | [Artifact Keeper][artifact-keeper] (0.10.2, 0.11.0), [Chroma][chroma] (0.9.0, 0.10.2), [Databend][databend] (0.10.2), [LiteLLM][litellm] (0.10.2), [Qdrant][qdrant] (0.11.0), [RustDesk][rustdesk] (0.10.2), [Teleport][teleport] (0.10.2, 0.11.0), [Vaultwarden][vaultwarden] (0.11.0) |
| pkijs (npm) | [Argo CD][argo-cd] (3.4.0), [authentik][authentik] (3.4.0), [Harbor][harbor] (3.4.0), [Immich][immich] (3.4.0), [Linkerd][linkerd] (3.3.3), [Nextcloud Server][nextcloud] (3.4.0), [Teleport][teleport] (3.4.0), [Zulip][zulip] (3.4.1) |
| polyval (crates.io) | [Artifact Keeper][artifact-keeper] (0.6.2), [Databend][databend] (0.6.2), [LiteLLM][litellm] (0.6.2), [RustDesk][rustdesk] (0.6.2), [Teleport][teleport] (0.7.1), [Vaultwarden][vaultwarden] (0.7.3) |
| primeorder (crates.io) | [Artifact Keeper][artifact-keeper] (0.13.6), [Databend][databend] (0.13.6), [LiteLLM][litellm] (0.13.6), [Qdrant][qdrant] (0.14.0), [RustDesk][rustdesk] (0.13.6), [Teleport][teleport] (0.14.0-rc.14), [Vaultwarden][vaultwarden] (0.14.0) |
| public-encrypt (npm) | [Apache CloudStack][cloudstack] (4.0.3), [Mattermost][mattermost] (4.0.3), [Nextcloud Server][nextcloud] (4.0.3) |
| pyca/cryptography (PyPI) | [authentik][authentik] (50.0.2), [Envoy][envoy] (50.0.0), [Home Assistant Core][home-assistant] (50.0.2), [LiteLLM][litellm] (50.0.0), [Ray][ray] (44.0.3, 47.0.0), [RustDesk][rustdesk] (50.0.0), [Synapse][synapse] (50.0.1), [Zulip][zulip] (50.0.2) |
| PyJWT (PyPI) | [authentik][authentik] (2.15.1), [Envoy][envoy] (2.15.1), [Home Assistant Core][home-assistant] (2.15.1), [LiteLLM][litellm] (2.15.0), [Ray][ray] (2.12.1), [Synapse][synapse] (2.15.1), [Zulip][zulip] (2.15.1) |
| PyNaCl (PyPI) | [authentik][authentik] (1.6.2), [Envoy][envoy] (1.6.2), [Home Assistant Core][home-assistant] (1.6.2), [LiteLLM][litellm] (1.6.2), [Synapse][synapse] (1.6.2), [Zulip][zulip] (1.6.2) |
| pyOpenSSL (PyPI) | [authentik][authentik] (26.4.0), [Envoy][envoy] (26.4.0), [Home Assistant Core][home-assistant] (26.4.0), [Ray][ray] (25.1.0, 26.2.0), [Synapse][synapse] (26.4.0), [Zulip][zulip] (26.4.0) |
| rcgen (crates.io) | [Artifact Keeper][artifact-keeper] (0.14.10), [authentik][authentik] (0.14.10), [LiteLLM][litellm] (0.14.10), [RustDesk][rustdesk] (0.13.2) |
| ring (crates.io) | [Artifact Keeper][artifact-keeper] (0.17.14), [authentik][authentik] (0.17.14), [Chroma][chroma] (0.17.14), [Databend][databend] (0.17.14), [Envoy][envoy] (0.17.14), [Langfuse][langfuse] (0.17.14), [Linkerd][linkerd] (0.17.14), [LiteLLM][litellm] (0.17.14), [Qdrant][qdrant] (0.17.14), [RustDesk][rustdesk] (0.17.14) <details><summary>and 4 more</summary>[Synapse][synapse] (0.17.14), [Teleport][teleport] (0.17.14), [Vaultwarden][vaultwarden] (0.17.14), [vLLM][vllm] (0.17.14)</details> |
| ripemd160 (npm) | [Apache CloudStack][cloudstack] (2.0.2), [Mattermost][mattermost] (2.0.3), [Nextcloud Server][nextcloud] (2.0.3) |
| rsa (crates.io) | [Artifact Keeper][artifact-keeper] (0.9.10), [Chroma][chroma] (0.9.10), [Databend][databend] (0.9.8), [LiteLLM][litellm] (0.9.10), [Qdrant][qdrant] (0.10.0), [Teleport][teleport] (0.9.10, 0.10.0-rc.18), [Vaultwarden][vaultwarden] (0.10.0) |
| rust-openssl (crates.io) | [Artifact Keeper][artifact-keeper] (0.10.82), [Chroma][chroma] (0.10.76), [Linkerd][linkerd] (0.10.81), [RustDesk][rustdesk] (0.10.68), [vLLM][vllm] (0.10.81) |
| rustls (crates.io) | [Artifact Keeper][artifact-keeper] (0.23.46), [authentik][authentik] (0.23.46), [Chroma][chroma] (0.21.12, 0.23.37), [Databend][databend] (0.23.40, 0.23.48), [Envoy][envoy] (0.23.45), [Langfuse][langfuse] (0.23.49), [Linkerd][linkerd] (0.23.40), [LiteLLM][litellm] (0.23.42), [Qdrant][qdrant] (0.23.48), [RustDesk][rustdesk] (0.23.46) <details><summary>and 4 more</summary>[Synapse][synapse] (0.23.46), [Teleport][teleport] (0.23.45), [Vaultwarden][vaultwarden] (0.23.49), [vLLM][vllm] (0.23.45)</details> |
| rustls-webpki (crates.io) | [Artifact Keeper][artifact-keeper] (0.103.16), [authentik][authentik] (0.103.16), [Chroma][chroma] (0.101.7, 0.103.9), [Databend][databend] (0.103.13, 0.103.15), [Envoy][envoy] (0.103.16), [Langfuse][langfuse] (0.103.16), [Linkerd][linkerd] (0.103.13), [LiteLLM][litellm] (0.103.13), [Qdrant][qdrant] (0.103.16), [RustDesk][rustdesk] (0.103.16) <details><summary>and 4 more</summary>[Synapse][synapse] (0.103.16), [Teleport][teleport] (0.103.16), [Vaultwarden][vaultwarden] (0.103.17), [vLLM][vllm] (0.103.15)</details> |
| salsa20 (crates.io) | [Artifact Keeper][artifact-keeper] (0.10.2, 0.11.0), [Databend][databend] (0.10.2), [LiteLLM][litellm] (0.10.2), [Vaultwarden][vaultwarden] (0.11.0) |
| schannel (crates.io) | [Artifact Keeper][artifact-keeper] (0.1.28), [authentik][authentik] (0.1.29), [Chroma][chroma] (0.1.29), [Databend][databend] (0.1.27), [Langfuse][langfuse] (0.1.29), [Linkerd][linkerd] (0.1.29), [LiteLLM][litellm] (0.1.29), [Qdrant][qdrant] (0.1.28), [RustDesk][rustdesk] (0.1.23), [Synapse][synapse] (0.1.27) <details><summary>and 3 more</summary>[Teleport][teleport] (0.1.29), [Vaultwarden][vaultwarden] (0.1.31), [vLLM][vllm] (0.1.29)</details> |
| scrypt (crates.io) | [Artifact Keeper][artifact-keeper] (0.11.0, 0.12.0), [Databend][databend] (0.11.0), [LiteLLM][litellm] (0.11.0), [Vaultwarden][vaultwarden] (0.12.0) |
| security-framework (crates.io) | [Artifact Keeper][artifact-keeper] (3.5.1), [authentik][authentik] (3.7.0), [Chroma][chroma] (2.11.1, 3.7.0), [Databend][databend] (3.2.0), [Langfuse][langfuse] (3.7.0), [Linkerd][linkerd] (2.11.1, 3.2.0), [LiteLLM][litellm] (3.7.0), [Qdrant][qdrant] (3.7.0), [RustDesk][rustdesk] (2.10.0, 3.5.1), [Synapse][synapse] (3.2.0) <details><summary>and 3 more</summary>[Teleport][teleport] (3.7.0), [Vaultwarden][vaultwarden] (3.7.0), [vLLM][vllm] (3.7.0)</details> |
| security-framework-sys (crates.io) | [Artifact Keeper][artifact-keeper] (2.15.0), [authentik][authentik] (2.17.0), [Chroma][chroma] (2.17.0), [Databend][databend] (2.14.0), [Langfuse][langfuse] (2.17.0), [Linkerd][linkerd] (2.17.0), [LiteLLM][litellm] (2.17.0), [Qdrant][qdrant] (2.17.0), [RustDesk][rustdesk] (2.15.0), [Synapse][synapse] (2.14.0) <details><summary>and 3 more</summary>[Teleport][teleport] (2.17.0), [Vaultwarden][vaultwarden] (2.17.0), [vLLM][vllm] (2.17.0)</details> |
| selfsigned (npm) | [Apache CloudStack][cloudstack] (1.10.14), [Argo CD][argo-cd] (5.5.0), [authentik][authentik] (5.5.0), [Harbor][harbor] (5.5.0), [Immich][immich] (5.5.0), [Linkerd][linkerd] (5.5.0), [Mattermost][mattermost] (2.4.1), [Nextcloud Server][nextcloud] (5.5.0), [Prometheus][prometheus] (2.4.1), [Ray][ray] (2.1.1), [Zulip][zulip] (5.5.0) |
| sha1 (crates.io) | [Artifact Keeper][artifact-keeper] (0.10.7, 0.11.0), [authentik][authentik] (0.10.6, 0.11.0), [Chroma][chroma] (0.10.6), [Databend][databend] (0.10.6, 0.11.0), [Linkerd][linkerd] (0.10.6), [LiteLLM][litellm] (0.10.7, 0.11.0), [Qdrant][qdrant] (0.11.0), [RustDesk][rustdesk] (0.10.6), [Synapse][synapse] (0.10.6), [Teleport][teleport] (0.10.6, 0.11.0), [Vaultwarden][vaultwarden] (0.10.7, 0.11.0) |
| sha2 (crates.io) | [Artifact Keeper][artifact-keeper] (0.10.9, 0.11.0), [authentik][authentik] (0.10.9, 0.11.0), [Chroma][chroma] (0.10.9), [Databend][databend] (0.10.9, 0.11.1), [Langfuse][langfuse] (0.10.9), [Linkerd][linkerd] (0.10.9), [LiteLLM][litellm] (0.10.9, 0.11.0), [Qdrant][qdrant] (0.10.9, 0.11.3), [RustDesk][rustdesk] (0.10.8), [Synapse][synapse] (0.11.0) <details><summary>and 3 more</summary>[Teleport][teleport] (0.11.0), [Vaultwarden][vaultwarden] (0.10.9, 0.11.3), [vLLM][vllm] (0.10.9)</details> |
| sha3 (crates.io) | [Artifact Keeper][artifact-keeper] (0.10.8, 0.11.0), [Chroma][chroma] (0.10.8), [Teleport][teleport] (0.12.0) |
| sha.js (npm) | [Apache CloudStack][cloudstack] (2.4.11), [Grafana][grafana] (2.4.12), [Harbor][harbor] (2.4.12), [Mattermost][mattermost] (2.4.12), [Nextcloud Server][nextcloud] (2.4.12) |
| software.sslmate.com/src/go-pkcs12 | [Grafana][grafana] (v0.7.2), [Headscale][headscale] (v0.7.3), [Lego][lego] (v0.7.4), [Teleport][teleport] (v0.5.0), [Traefik][traefik] (v0.7.4) |
| ssh2 (npm) | [Chroma][chroma] (1.15.0, 1.16.0), [Immich][immich] (1.17.0), [Langfuse][langfuse] (1.17.0), [Nextcloud Server][nextcloud] (1.17.0) |
| sshpk (npm) | [Apache CloudStack][cloudstack] (1.15.2, 1.17.0), [Harbor][harbor] (1.18.0), [Langfuse][langfuse] (1.18.0) |
| tiny-keccak (crates.io) | [Chroma][chroma] (2.0.2), [Databend][databend] (2.0.2), [Vaultwarden][vaultwarden] (2.0.2), [vLLM][vllm] (2.0.2) |
| tweetnacl (npm) | [Apache CloudStack][cloudstack] (0.14.5), [Chroma][chroma] (0.14.5), [Harbor][harbor] (0.14.5), [Immich][immich] (0.14.5), [Langfuse][langfuse] (0.14.5), [Nextcloud Server][nextcloud] (0.14.5) |
| x509-cert (crates.io) | [Artifact Keeper][artifact-keeper] (0.2.5), [Teleport][teleport] (0.2.5), [Vaultwarden][vaultwarden] (0.3.1) |
| x25519-dalek (crates.io) | [Artifact Keeper][artifact-keeper] (2.0.1), [RustDesk][rustdesk] (2.0.1), [Teleport][teleport] (3.0.0-rc.1) |
| xmlsec (PyPI) | [authentik][authentik] (1.3.18), [LiteLLM][litellm] (1.3.17), [Zulip][zulip] (1.3.17) |

## Libraries in one or two projects

| Project | Libraries |
|---|---|
| [Apache CloudStack][cloudstack] | Jasypt 1.9.3; JSch 0.1.55; md5 (npm) 2.3.0; Tink for Java; Trilead SSH-2 |
| [Argo CD][argo-cd] | github.com/minio/blake2b-simd v0.0.0-20160723061019-3f5f724cb5b1 |
| [Artifact Keeper][artifact-keeper] | argon2 (crates.io) 0.5.3; bcrypt (crates.io) 0.19.3; blowfish (crates.io) 0.9.1, 0.10.0; camellia (crates.io) 0.1.0; cast5 (crates.io) 0.11.1; cfb-mode (crates.io) 0.8.2; cmac (crates.io) 0.7.2; cms (crates.io) 0.2.3; crypto_secretbox (crates.io) 0.1.1; cryptoki (crates.io) 0.12.1; dsa (crates.io) 0.6.3; eax (crates.io) 0.5.0; ed448-goldilocks (crates.io) 0.7.2; idea (crates.io) 0.5.1; k256 (crates.io) 0.13.4; ml-dsa (crates.io) 0.1.1; ocb3 (crates.io) 0.1.0; password-hash (crates.io) 0.5.0, 0.6.1; poly1305 (crates.io) 0.8.0; ripemd (crates.io) 0.1.3 <details><summary>and 5 more</summary>rPGP (crates.io) 0.14.2; sha1_smol (crates.io) 1.0.1; slh-dsa (crates.io) 0.2.0-rc.5; twofish (crates.io) 0.7.1; x448 (crates.io) 0.6.0</details> |
| [authentik][authentik] | jwcrypto (PyPI) 1.6.1; paramiko (PyPI) 5.0.1 |
| [Chroma][chroma] | @aws-crypto/sha256-browser (npm) 3.0.0, 5.2.0; @aws-crypto/sha256-js (npm) 3.0.0, 5.2.0; bcrypt (npm) 5.1.1; blueimp-md5 (npm) 2.19.0 |
| [Cosign][cosign] | github.com/jedisct1/go-minisign v0.0.0-20230811132847-661be99b8267; github.com/lestrrat-go/jwx v3.2.0; github.com/tink-crypto/tink-go v2.9.0 |
| [Databend][databend] | blake2b_simd (crates.io) 1.0.3; blake3 (crates.io) 1.8.2; ed25519-compact (crates.io) 2.1.1; hmac-sha256 (crates.io) 1.1.8; hmac-sha512 (crates.io) 1.1.6; jwt-simple (crates.io) 0.12.12; k256 (crates.io) 0.13.4 |
| [Eclipse Mosquitto][mosquitto] | libargon2 (vcpkg) |
| [Envoy][envoy] | python-gnupg (PyPI) 0.5.6 |
| [etcd][etcd] | github.com/cloudflare/cfssl v1.6.5 |
| [Grafana][grafana] | filippo.io/age v1.3.2; filippo.io/hpke v0.4.0; gopkg.in/go-jose/go-jose.v2 v2.6.3 |
| [HestiaCP][hestiacp] | phpseclib (Packagist) 2.0.55; symfony/password-hasher (Packagist) v6.4.32 |
| [Home Assistant Core][home-assistant] | AsyncSSH (PyPI) 2.24.1 |
| [Immich][immich] | bcrypt (npm) 6.0.0; hash-wasm (npm) 4.13.0; js-sha256 (npm) 0.10.1; ruby-jwt (RubyGems) 3.3.0 |
| [Istio][istio] | github.com/lestrrat-go/jwx v1.2.31 |
| [Jenkins][jenkins] | Apache MINA SSHD 2.19.0 |
| [K3s][k3s] | github.com/flynn/noise v1.1.0; github.com/minio/sha256-simd v1.0.1; github.com/pion/dtls v3.1.16; github.com/pion/srtp v3.0.6; gopkg.in/go-jose/go-jose.v2 v2.6.3; lukechampine.com/blake3 v1.5.1 |
| [Keycloak][keycloak] | Apache Santuario 3.0.6; Bouncy Castle FIPS for Java 2.1.3, 2.1.8, 2.1.13, 2.1.25; WildFly Elytron |
| [Langfuse][langfuse] | @aws-crypto/sha256-browser (npm) 5.2.0; @aws-crypto/sha256-js (npm) 5.2.0; bcryptjs (npm) 2.4.3; sha2-asm (crates.io) 0.6.4 |
| [LiteLLM][litellm] | crypto_secretbox (crates.io) 0.1.1; poly1305 (crates.io) 0.8.0; sha1_smol (crates.io) 1.0.1 |
| [Moby][moby] | github.com/cloudflare/cfssl v1.6.5; github.com/fernet/fernet-go v0.0.0-20240119011108-303da6aec611 |
| [NetBird][netbird] | github.com/flynn/noise v1.1.0; github.com/gliderlabs/ssh v0.3.9-0.20250127223818-909fa952d4e4; github.com/pion/dtls v3.0.9; gopkg.in/square/go-jose.v2 v2.6.0 |
| [Nextcloud Server][nextcloud] | md5 (npm) 2.3.0; ts-md5 (npm) 2.0.1 |
| [Ray][ray] | joserfc (PyPI) 1.5.0; jwcrypto (PyPI) 1.5.7; Python-RSA (PyPI) 4.7.2 |
| [RustDesk][rustdesk] | ccm (crates.io) 0.5.0; libsodium (vcpkg); libsodium-sys (crates.io) 0.2.7; sodiumoxide (crates.io) 0.2.7 |
| [Synapse][synapse] | Authlib (PyPI) 1.9.1; joserfc (PyPI) 1.7.7 |
| [Teleport][teleport] | @peculiar/webcrypto (npm) 1.7.1; boring 4.7.0; cryptoki (crates.io) 0.12.0; filippo.io/age v1.2.1; github.com/jedisct1/go-minisign v0.0.0-20230811132847-661be99b8267; md4 (crates.io) 0.10.2; rc2 (crates.io) 0.9.0; webcrypto-core (npm) 1.9.2 |
| [TinyPilot][tinypilot] | passlib (PyPI) 1.7.4 |
| [Traefik][traefik] | @noble/ed25519 (npm) 3.2.0 |
| [Vaultwarden][vaultwarden] | argon2 (crates.io) 0.6.0; password-hash (crates.io) 0.6.1 |
| [vLLM][vllm] | blake3 (crates.io) 1.8.5; blake3 (PyPI) |
| [Weaviate][weaviate] | github.com/alexedwards/argon2id v1.0.0 |
| [Zulip][zulip] | blueimp-md5 (npm) 2.19.0 |

## In packages and images

These are programs together with their libraries. A library such as OpenSSL brings many algorithms, and the project may use only a few of them.

| Project | Libraries | Algorithms |
|---|---|---|
| [CCF][ccf] | jwcrypto (PyPI) &#62;= 1.5.6, &#60; 2; OpenSSL 3; pyca/cryptography (PyPI) &#62;= 49, &#60; 51; PyJWT (PyPI) &#62;= 2.10.0, &#60; 3 | ML-KEM-768, ML-KEM-1024, SecP256r1MLKEM768, SecP384r1MLKEM1024, X25519MLKEM768, AES, AES-128, AES-192, AES-256, EC <details><summary>and 16 more</summary>ECDHE, ECDSA, Ed25519, HKDF, HMAC, RSA, RSA-3072, RSA-4096, RSA-OAEP, RSA-PKCS1-1.5, RSA-PSS, SHA-1, SHA-256, SHA-384, SHA-512, x25519</details> |
| [Databend][databend-programs] |  | ChaCha20, EC, Ed25519, RSA-PKCS1-1.5, SHA-256, SHA-512 |
| [IPFS Cluster][ipfs-cluster] | github.com/decred/dcrd/dcrec/secp256k1 v4.4.1; github.com/golang-jwt/jwt v4.5.2; github.com/minio/sha256-simd v1.0.1; github.com/pion/dtls v3.1.2; github.com/quic-go/quic-go v0.59.0; Go standard library 1.26.3; golang.org/x/crypto v0.51.0; lukechampine.com/blake3 v1.4.1; OpenSSL 3.3.7-r0 | ML-KEM-768, ML-KEM-1024, 3DES, AES, AES-128, AES-192, AES-256, ARIA, BLAKE2, BLAKE2b-256 <details><summary>and 55 more</summary>BLAKE2b-384, BLAKE2b-512, BLAKE2s-256, Blowfish, CAMELLIA, CAST5, ChaCha20, ChaCha20-Poly1305, CMAC, DES, descrypt, DESX, DSA, EC, ECDH, ECDSA, ECDSA-P-256, ECDSA-P-384, ECDSA-P-521, Ed25519, FFDH, HKDF, HMAC, MD4, MD5, PBKDF2, RC2, RC4, RIPEMD-160, RSA, RSA-2048, RSA-4096, RSA-OAEP, RSA-PKCS1-1.5, RSA-PSS, Salsa20, scrypt, SHA3, SHA3-224, SHA3-256, SHA3-384, SHA3-512, SHA-1, SHA-224, SHA-256, SHA-384, SHA-512, SHA-512/224, SHA-512/256, SHAKE128, SHAKE256, SM3, SM4, Whirlpool, x25519</details> |
| [Mail-Archiver][mail-archiver] | Bouncy Castle for .NET (NuGet) 2.6.2; GnuPG 2.4.4-2ubuntu17.7; GnuTLS 3.8.3-1.1ubuntu3.6; Libgcrypt 1.10.3-2ubuntu0.2; libmd 1.1.0-2build1.1; libssh 0.10.6-2ubuntu0.6; libxcrypt 1:4.4.36-4build1; Microsoft IdentityModel (NuGet) 8.19.2; Microsoft.Bcl.Cryptography (NuGet) 10.0.2; MIT Kerberos 1.20.1-6ubuntu2.12 <details><summary>and 4 more</summary>nettle 3.9.1-2.2build1.1; OpenSSL 3.0.13-0ubuntu3.18; p11-kit 0.25.3-4ubuntu2.2; System.Security.Cryptography.ProtectedData (NuGet) 4.5.0</details> | ML-DSA, ML-KEM, SLH-DSA, 3DES, AES, AES-128, AES-192, AES-256, ARIA, bcrypt <details><summary>and 68 more</summary>BLAKE2b-512, BLAKE2s-256, Blowfish, CAMELLIA, CAST5, ChaCha20, ChaCha20-Poly1305, CMAC, DES, descrypt, DESX, DSA, DSA-1024, EC, ECDH, ECDSA, ECDSA-P-256, ECDSA-P-384, ECDSA-P-521, Ed448, Ed25519, FFDH, GOSTR3410, GOSTR3411-94, HKDF, HMAC, MD2, MD4, MD5, PBKDF2, Poly1305, RC2, RC4, RIPEMD-160, RSA, RSA-2048, RSA-4096, RSA-OAEP, RSA-PKCS1-1.5, RSA-PSS, Salsa20, scrypt, SEED, Serpent, SHA3, SHA3-224, SHA3-256, SHA3-384, SHA3-512, sha512crypt, SHA-1, SHA-224, SHA-256, SHA-384, SHA-512, SHA-512/224, SHA-512/256, SHAKE128, SHAKE256, SM3, SM4, Twofish, UMAC, Whirlpool, x448, x25519, Yarrow, yescrypt</details> |
| [OpenCost][opencost] | github.com/go-jose/go-jose v4.1.6; github.com/golang-jwt/jwt v5.3.1; GnuPG 2.2.40-1.1+deb12u2; GnuTLS 3.7.9-2+deb12u7; Go standard library 1.27.5; Libgcrypt 1.10.1-3+deb12u1; Libksba 1.6.3; libmd 1.0.4-2; libssh2 1.10.0-3+deb12u1; libxcrypt 1:4.4.33-2 <details><summary>and 8 more</summary>MIT Kerberos 1.20.1-2+deb12u5; nettle 3.8.1-2; OpenSSH 1:9.2p1-2+deb12u10; OpenSSL 3.0.22-1&#126;deb12u2, 3.5.10-r0, 3.6.5, 4.0.3; p11-kit 0.24.1-2; pyca/cryptography (PyPI) 50.0.2; PyJWT (PyPI) 2.15.1; Python-RSA (PyPI) 4.9.1</details> | ML-DSA, ML-KEM-768, ML-KEM-1024, 3DES, AES, AES-128, AES-192, AES-256, ARIA, bcrypt <details><summary>and 78 more</summary>BLAKE2b, BLAKE2b-256, BLAKE2b-384, BLAKE2b-512, BLAKE2s-256, Blowfish, CAMELLIA, CAST5, ChaCha20, ChaCha20-Poly1305, CMAC, DES, descrypt, DESX, DSA, DSA-1024, EC, ECDH, ECDSA, ECDSA-brainpoolP256r1, ECDSA-P-256, ECDSA-P-384, ECDSA-P-521, Ed448, Ed25519, EdDSA, ElGamal-2048, FFDH, GOSTR3410, GOSTR3411-94, HKDF, HMAC, IDEA, MD2, MD4, MD5, PBKDF2, Poly1305, RC2, RC4, RIPEMD-160, RSA, RSA-512, RSA-1024, RSA-2048, RSA-3072, RSA-4096, RSA-OAEP, RSA-PKCS1-1.5, RSA-PSS, Salsa20, scrypt, SEED, Serpent, SHA3, SHA3-224, SHA3-256, SHA3-384, SHA3-512, sha512crypt, SHA-1, SHA-224, SHA-256, SHA-384, SHA-512, SHA-512/224, SHA-512/256, SHAKE128, SHAKE256, SM3, SM4, Twofish, UMAC, Whirlpool, x448, x25519, Yarrow, yescrypt</details> |
| [OpenLIT][openlit] | GnuPG 2.2.40-1.1+deb12u2; GnuTLS 3.7.9-2+deb12u6; Go standard library 1.26.11; golang.org/x/crypto v0.55.0, v0.59.0; Libgcrypt 1.10.1-3; libmd 1.0.4-2; libxcrypt 1:4.4.33-2; nettle 3.8.1-2; OpenSSL 3.0.19, 3.0.22-1&#126;deb12u2; p11-kit 0.24.1-2 | ML-KEM-768, ML-KEM-1024, 3DES, AES, AES-128, AES-192, AES-256, ARIA, bcrypt, BLAKE2b-256 <details><summary>and 71 more</summary>BLAKE2b-384, BLAKE2b-512, BLAKE2s-256, Blowfish, CAMELLIA, CAST5, ChaCha20, ChaCha20-Poly1305, CMAC, DES, descrypt, DESX, DSA, DSA-1024, EC, ECDH, ECDSA, ECDSA-P-256, ECDSA-P-384, Ed448, Ed25519, ElGamal-2048, FFDH, GOSTR3410, GOSTR3411-94, HKDF, HMAC, IDEA, MD2, MD4, MD5, PBKDF2, Poly1305, RC2, RC4, RIPEMD-160, RSA, RSA-1024, RSA-2048, RSA-4096, RSA-OAEP, RSA-PKCS1-1.5, RSA-PSS, Salsa20, scrypt, SEED, Serpent, SHA3, SHA3-224, SHA3-256, SHA3-384, SHA3-512, sha512crypt, SHA-1, SHA-224, SHA-256, SHA-384, SHA-512, SHA-512/224, SHA-512/256, SHAKE128, SHAKE256, SM3, SM4, Twofish, UMAC, Whirlpool, x448, x25519, Yarrow, yescrypt</details> |
| [RabbitMQ][rabbitmq-image] | GnuPG 2.4.8-4ubuntu3.1; Go standard library 1.27.3; Libgcrypt 1.12.0-2ubuntu1.1; libmd 1.1.0-2build4; libxcrypt 1:4.5.1-1; OpenSSL 3.5.5-1ubuntu3.8, 3.5.10 | ML-DSA, ML-KEM, ML-KEM-768, ML-KEM-1024, 3DES, AES, AES-128, AES-192, AES-256, ARIA <details><summary>and 58 more</summary>BLAKE2b-512, BLAKE2s-256, Blowfish, CAMELLIA, CAST5, ChaCha20, ChaCha20-Poly1305, CMAC, DES, descrypt, DESX, DSA, DSA-1024, EC, ECDH, ECDSA, ECDSA-P-256, ECDSA-P-384, ECDSA-P-521, Ed25519, FFDH, HKDF, HMAC, IDEA, MD2, MD4, MD5, PBKDF2, RC2, RC4, RIPEMD-160, RSA, RSA-2048, RSA-4096, RSA-OAEP, RSA-PKCS1-1.5, RSA-PSS, scrypt, SEED, SHA3, SHA3-224, SHA3-256, SHA3-384, SHA3-512, SHA-1, SHA-224, SHA-256, SHA-384, SHA-512, SHA-512/224, SHA-512/256, SHAKE128, SHAKE256, SM3, SM4, Whirlpool, x25519, yescrypt</details> |

[apisix]: apisix/3.21.0
[argo-cd]: argo-cd/3.6.7
[artifact-keeper]: artifact-keeper/1.13.5
[authelia]: authelia/4.39.28
[authentik]: authentik/2026.11.1
[boulder]: boulder/0.20261214.0
[caddy]: caddy/2.11.9
[ccf]: ccf/7.0.34
[chroma]: chroma/1.5.9
[cloudstack]: cloudstack/main-2358f5f
[containerd]: containerd/2.4.4
[coredns]: coredns/1.15.0
[cosign]: cosign/3.1.7
[coturn]: coturn/4.19.2
[databend]: databend/main-04c93ad
[databend-programs]: databend-programs/1.2.969
[dex]: dex/2.46.1
[envoy]: envoy/1.40.2
[etcd]: etcd/3.7.5
[flux]: flux/2.10.2
[gitea]: gitea/29.0.0
[grafana]: grafana/13.4.1
[haproxy]: haproxy/3.5.0
[harbor]: harbor/2.16.0
[headscale]: headscale/0.29.9
[helm]: helm/4.3.3
[hestiacp]: hestiacp/1.10.11
[home-assistant]: home-assistant/2026.12.4
[immich]: immich/4.0.1
[ipfs-cluster]: ipfs-cluster/1.1.6
[istio]: istio/1.32.2
[jellyfin]: jellyfin/12.4
[jenkins]: jenkins/2.580.3
[k3s]: k3s/1.37.4+k3s1
[kafka]: kafka/4.4.0
[keycloak]: keycloak/26.8.4
[kong]: kong/3.9.5
[kubernetes]: kubernetes/1.38.0
[langfuse]: langfuse/4.107.0
[lego]: lego/5.10.3
[linkerd]: linkerd/2.20
[litellm]: litellm/1.116.0
[llama-cpp]: llama-cpp/13810
[mail-archiver]: mail-archiver/2612.1
[mariadb]: mariadb/13.1.2
[mattermost]: mattermost/12.2.1
[moby]: moby/29.10.2
[mosquitto]: mosquitto/2.1.4
[nats-server]: nats-server/2.15.4
[netbird]: netbird/0.86.1
[nextcloud]: nextcloud/35.0.4
[nginx]: nginx/1.30.9
[ollama]: ollama/0.40.26
[opencost]: opencost/1.122.0
[openlit]: openlit/2.3.0
[openvpn]: openvpn/2.7.10
[postgresql]: postgresql/19.0
[prometheus]: prometheus/3.17.0
[qdrant]: qdrant/1.21.0
[rabbitmq]: rabbitmq/4.4.2
[rabbitmq-image]: rabbitmq-image/4.4.2
[rancher]: rancher/2.16.0
[ray]: ray/2.61.0
[redis]: redis/8.12.2
[rustdesk]: rustdesk/1.5.5
[step-ca]: step-ca/0.31.0
[synapse]: synapse/1.167.1
[teleport]: teleport/18.11.10
[thunderid]: thunderid/main-18e4f2d
[tinypilot]: tinypilot/2.5.0
[tomcat]: tomcat/11.0.30
[traefik]: traefik/3.8.3
[valkey]: valkey/9.2.2
[vaultwarden]: vaultwarden/1.38.0
[vllm]: vllm/0.36.0
[weaviate]: weaviate/1.41.3
[zulip]: zulip/13.5
