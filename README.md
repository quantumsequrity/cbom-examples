# CBOM examples

Lists of the cryptography inside open-source projects: algorithms, certificates, public keys, TLS settings and libraries, each with its place in the code. Such a list is called a Cryptography Bill of Materials (CBOM).

**Look up a project, an algorithm or a library:** https://quantumsequrity.github.io/cbom-examples/ . The same on one page: [INDEX.md](INDEX.md).

Make a list of your own project with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom). It is open source (Apache-2.0) and works fully offline, on Linux, macOS and Windows:

```
npx qnsqy-cbom scan . --output cbom.json
```

Such a list also goes into OWASP Dependency-Track 5: [how](docs/DEPENDENCY-TRACK.md). In a GitLab pipeline: [how](docs/GITLAB.md). In Harbor: [keep the list beside the image](docs/HARBOR.md).

To test how a program matches names of algorithms: [all names in these lists](names/README.md).

What 479 names from JOSE, SSH and object identifiers stand for, and which name of the CycloneDX registry fits each one: [a table](identifiers/README.md).

Which TLS groups and which curves for signature keys 116 projects have in their code, and which documents of CFRG go above 128 bits: [four tables](groups/README.md).

Test vectors for suites above 128 bits: [HPKE and others](vectors/README.md).

Files to practise with, from our free course on such lists: [a small made-up shop](practice/README.md).

How SSH keys, a certificate and settings look in CycloneDX: [an example](ssh/README.md).

## Lists that name a post-quantum algorithm

From the newest list of each source, without tests, examples and documentation. The page of a project says where each one stands and what it leaves out. A project that is not in this table can use one all the same: Go (from 1.24 on) and OpenSSL (from 3.5 on) offer X25519MLKEM768 for TLS when no list of groups is set.

| Project | Version | Algorithms |
|---|---|---|
| [age](lists/age/1.4.0) | 1.4.0 | ML-KEM-768, ML-KEM-768-X25519, MLKEM768-P256 |
| [Artifact Keeper](lists/artifact-keeper/1.13.11) | 1.13.11 | ML-KEM-768, X25519MLKEM768 |
| [Authelia](lists/authelia/4.39.28) | 4.39.28 | ML-DSA-44, ML-DSA-65, ML-DSA-87 |
| [authentik](lists/authentik/2026.11.1) | 2026.11.1 | ML-DSA-44, ML-DSA-65, ML-DSA-87, ML-KEM-768, X25519MLKEM768 |
| [Boulder](lists/boulder/0.20261214.0) | 0.20261214.0 | ML-DSA-44, ML-DSA-65, ML-DSA-87 |
| [Bruno](lists/bruno/4.4.0) | 4.4.0 | ML-KEM-768, X25519MLKEM768 |
| [Databend](lists/databend/main-04c93ad) | main, 29 December 2026 | ML-KEM-768, ML-KEM-1024, SecP256r1MLKEM768, X25519MLKEM768 |
| [Istio](lists/istio/1.32.2) | 1.32.2 | ML-KEM-768, X25519MLKEM768 |
| [kagent](lists/kagent/1.1.1) | 1.1.1 | ML-KEM-768, X25519MLKEM768 |
| [Kubernetes](lists/kubernetes/1.38.0) | 1.38.0 | ML-DSA-44, ML-DSA-65, ML-DSA-87 |
| [Lego](lists/lego/5.10.3) | 5.10.3 | ML-DSA-44, ML-DSA-65, ML-DSA-87 |
| [NetBird](lists/netbird/0.86.1) | 0.86.1 | ML-KEM-1024 |
| [Nginx Server Configs](lists/server-configs-nginx/5.0.2) | 5.0.2 | ML-KEM-768, X25519MLKEM768 |
| [Open WebUI](lists/open-webui/0.14.3) | 0.14.3 | ML-KEM |
| [SPIRE](lists/spire/1.17.0) | 1.17.0 | ML-DSA-44, ML-DSA-65, ML-DSA-87, ML-KEM-768, ML-KEM-1024, SecP256r1MLKEM768, SecP384r1MLKEM1024, X25519MLKEM768 |
| [strongSwan](lists/strongswan/6.2.0) | 6.2.0 | ML-DSA, ML-KEM |
| [Tailscale](lists/tailscale/1.106.7) | 1.106.7 | ML-KEM-768, ML-KEM-1024, SecP256r1MLKEM768, SecP384r1MLKEM1024, X25519MLKEM768 |
| [ThunderID](lists/thunderid/main-18e4f2d) | main, 24 December 2026 | ML-DSA-44, ML-DSA-65, ML-DSA-87 |
| [Warpgate](lists/warpgate/0.32.0) | 0.32.0 | ML-DSA-65, ML-KEM-768, ML-KEM-1024, SecP256r1MLKEM768, X25519MLKEM768 |

## All projects

| Project | Version | CycloneDX file | Older lists |
|---|---|---|---|
| [age](lists/age/1.4.0) | 1.4.0 | [age.cbom.json](lists/age/1.4.0/age.cbom.json) |  |
| [Ansible](lists/ansible/2.22.1) | 2.22.1 | [ansible.cbom.json](lists/ansible/2.22.1/ansible.cbom.json) |  |
| [Apache APISIX](lists/apisix/3.21.0) | 3.21.0 | [apisix.cbom.json](lists/apisix/3.21.0/apisix.cbom.json) |  |
| [Apache CloudStack](lists/cloudstack/main-2358f5f) | main, 29 December 2026 | [cloudstack.cbom.json](lists/cloudstack/main-2358f5f/cloudstack.cbom.json) | [4.23.0.0](lists/cloudstack/4.23.0.0) |
| [Apache Kafka](lists/kafka/4.4.0) | 4.4.0 | [kafka.cbom.json](lists/kafka/4.4.0/kafka.cbom.json) |  |
| [Apache Pulsar](lists/pulsar/5.0.2) | 5.0.2 | [pulsar.cbom.json](lists/pulsar/5.0.2/pulsar.cbom.json) |  |
| [Apache Server Configs](lists/server-configs-apache/6.0.0) | 6.0.0 | [server-configs-apache.cbom.json](lists/server-configs-apache/6.0.0/server-configs-apache.cbom.json) |  |
| [Apache Tomcat](lists/tomcat/11.0.30) | 11.0.30 | [tomcat.cbom.json](lists/tomcat/11.0.30/tomcat.cbom.json) |  |
| [Argo CD](lists/argo-cd/3.6.7) | 3.6.7 | [argo-cd.cbom.json](lists/argo-cd/3.6.7/argo-cd.cbom.json) |  |
| [Artifact Keeper](lists/artifact-keeper/1.13.11) | 1.13.11 | [artifact-keeper.cbom.json](lists/artifact-keeper/1.13.11/artifact-keeper.cbom.json) | [1.13.10](lists/artifact-keeper/1.13.10)<br>[1.13.8](lists/artifact-keeper/1.13.8)<br>[1.13.7](lists/artifact-keeper/1.13.7)<br>[1.13.6](lists/artifact-keeper/1.13.6)<br>[1.13.5](lists/artifact-keeper/1.13.5) |
| [Authelia](lists/authelia/4.39.28) | 4.39.28 | [authelia.cbom.json](lists/authelia/4.39.28/authelia.cbom.json) |  |
| [authentik](lists/authentik/2026.11.1) | 2026.11.1 | [authentik.cbom.json](lists/authentik/2026.11.1/authentik.cbom.json) |  |
| [Boulder](lists/boulder/0.20261214.0) | 0.20261214.0 | [boulder.cbom.json](lists/boulder/0.20261214.0/boulder.cbom.json) |  |
| [Bruno](lists/bruno/4.4.0) | 4.4.0 | [bruno.cbom.json](lists/bruno/4.4.0/bruno.cbom.json) |  |
| [Caddy](lists/caddy/2.11.9) | 2.11.9 | [caddy.cbom.json](lists/caddy/2.11.9/caddy.cbom.json) |  |
| [CCF](lists/ccf/7.0.34) | 7.0.34 | [ccf.cbom.json](lists/ccf/7.0.34/ccf.cbom.json) | [7.0.13](lists/ccf/7.0.13) |
| [Certbot](lists/certbot/5.12.1) | 5.12.1 | [certbot.cbom.json](lists/certbot/5.12.1/certbot.cbom.json) |  |
| [Chroma](lists/chroma/1.5.9) | 1.5.9 | [chroma.cbom.json](lists/chroma/1.5.9/chroma.cbom.json) |  |
| [Cilium](lists/cilium/1.20.6) | 1.20.6 | [cilium.cbom.json](lists/cilium/1.20.6/cilium.cbom.json) |  |
| [ClickHouse](lists/clickhouse/26.12.15.4-stable) | 26.12.15.4-stable | [clickhouse.cbom.json](lists/clickhouse/26.12.15.4-stable/clickhouse.cbom.json) | [26.12.14.7-stable](lists/clickhouse/26.12.14.7-stable)<br>[26.12.12.6-stable](lists/clickhouse/26.12.12.6-stable)<br>[26.12.11.7-stable](lists/clickhouse/26.12.11.7-stable) |
| [Codex CLI](lists/codex/0.180.0) | 0.180.0 | [codex.cbom.json](lists/codex/0.180.0/codex.cbom.json) |  |
| [containerd](lists/containerd/2.4.4) | 2.4.4 | [containerd.cbom.json](lists/containerd/2.4.4/containerd.cbom.json) |  |
| [CoreDNS](lists/coredns/1.15.0) | 1.15.0 | [coredns.cbom.json](lists/coredns/1.15.0/coredns.cbom.json) |  |
| [Cosign](lists/cosign/3.1.7) | 3.1.7 | [cosign.cbom.json](lists/cosign/3.1.7/cosign.cbom.json) |  |
| [Cosign, released program](lists/cosign-program/3.1.7) | 3.1.7 | [cosign-program.cbom.json](lists/cosign-program/3.1.7/cosign-program.cbom.json) |  |
| [coturn](lists/coturn/4.19.2) | 4.19.2 | [coturn.cbom.json](lists/coturn/4.19.2/coturn.cbom.json) |  |
| [Databend](lists/databend/main-04c93ad) | main, 29 December 2026 | [databend.cbom.json](lists/databend/main-04c93ad/databend.cbom.json) | [1.2.969](lists/databend/1.2.969) |
| [Databend, package of the release](lists/databend-programs/1.2.969) | 1.2.969 | [databend-programs.cbom.json](lists/databend-programs/1.2.969/databend-programs.cbom.json) |  |
| [dcm4chee-arc-light](lists/dcm4chee-arc/5.35.2) | 5.35.2 | [dcm4chee-arc.cbom.json](lists/dcm4chee-arc/5.35.2/dcm4chee-arc.cbom.json) |  |
| [Dex](lists/dex/2.46.1) | 2.46.1 | [dex.cbom.json](lists/dex/2.46.1/dex.cbom.json) |  |
| [Dify](lists/dify/1.21.1) | 1.21.1 | [dify.cbom.json](lists/dify/1.21.1/dify.cbom.json) |  |
| [Eclipse Mosquitto](lists/mosquitto/2.1.4) | 2.1.4 | [mosquitto.cbom.json](lists/mosquitto/2.1.4/mosquitto.cbom.json) |  |
| [Envoy](lists/envoy/1.40.2) | 1.40.2 | [envoy.cbom.json](lists/envoy/1.40.2/envoy.cbom.json) |  |
| [etcd](lists/etcd/3.7.5) | 3.7.5 | [etcd.cbom.json](lists/etcd/3.7.5/etcd.cbom.json) |  |
| [floccus](lists/floccus/5.15.0) | 5.15.0 | [floccus.cbom.json](lists/floccus/5.15.0/floccus.cbom.json) |  |
| [Flux](lists/flux/2.10.2) | 2.10.2 | [flux.cbom.json](lists/flux/2.10.2/flux.cbom.json) |  |
| [Gitea](lists/gitea/29.0.0) | 29.0.0 | [gitea.cbom.json](lists/gitea/29.0.0/gitea.cbom.json) |  |
| [Grafana](lists/grafana/13.4.1) | 13.4.1 | [grafana.cbom.json](lists/grafana/13.4.1/grafana.cbom.json) |  |
| [HAProxy](lists/haproxy/3.5.0) | 3.5.0 | [haproxy.cbom.json](lists/haproxy/3.5.0/haproxy.cbom.json) |  |
| [Harbor](lists/harbor/2.16.0) | 2.16.0 | [harbor.cbom.json](lists/harbor/2.16.0/harbor.cbom.json) |  |
| [Headscale](lists/headscale/0.29.9) | 0.29.9 | [headscale.cbom.json](lists/headscale/0.29.9/headscale.cbom.json) |  |
| [Helm](lists/helm/4.3.3) | 4.3.3 | [helm.cbom.json](lists/helm/4.3.3/helm.cbom.json) |  |
| [HestiaCP](lists/hestiacp/1.10.11) | 1.10.11 | [hestiacp.cbom.json](lists/hestiacp/1.10.11/hestiacp.cbom.json) |  |
| [Home Assistant Core](lists/home-assistant/2026.12.4) | 2026.12.4 | [home-assistant.cbom.json](lists/home-assistant/2026.12.4/home-assistant.cbom.json) |  |
| [Immich](lists/immich/4.0.1) | 4.0.1 | [immich.cbom.json](lists/immich/4.0.1/immich.cbom.json) |  |
| [IPFS Cluster](lists/ipfs-cluster/1.1.6) | 1.1.6 | [ipfs-cluster.cbom.json](lists/ipfs-cluster/1.1.6/ipfs-cluster.cbom.json) |  |
| [Istio](lists/istio/1.32.2) | 1.32.2 | [istio.cbom.json](lists/istio/1.32.2/istio.cbom.json) |  |
| [Jellyfin](lists/jellyfin/12.4) | 12.4 | [jellyfin.cbom.json](lists/jellyfin/12.4/jellyfin.cbom.json) |  |
| [Jenkins](lists/jenkins/2.580.3) | 2.580.3 | [jenkins.cbom.json](lists/jenkins/2.580.3/jenkins.cbom.json) |  |
| [Jitsi Meet](lists/jitsi-meet/11653) | 11653 | [jitsi-meet.cbom.json](lists/jitsi-meet/11653/jitsi-meet.cbom.json) |  |
| [K3s](lists/k3s/1.37.4+k3s1) | 1.37.4+k3s1 | [k3s.cbom.json](lists/k3s/1.37.4+k3s1/k3s.cbom.json) |  |
| [kagent](lists/kagent/1.1.1) | 1.1.1 | [kagent.cbom.json](lists/kagent/1.1.1/kagent.cbom.json) |  |
| [Keycloak](lists/keycloak/26.8.4) | 26.8.4 | [keycloak.cbom.json](lists/keycloak/26.8.4/keycloak.cbom.json) |  |
| [Kong Gateway](lists/kong/3.9.5) | 3.9.5 | [kong.cbom.json](lists/kong/3.9.5/kong.cbom.json) |  |
| [KubeEdge](lists/kubeedge/1.23.1) | 1.23.1 | [kubeedge.cbom.json](lists/kubeedge/1.23.1/kubeedge.cbom.json) |  |
| [Kubernetes](lists/kubernetes/1.38.0) | 1.38.0 | [kubernetes.cbom.json](lists/kubernetes/1.38.0/kubernetes.cbom.json) |  |
| [Langfuse](lists/langfuse/4.108.0) | 4.108.0 | [langfuse.cbom.json](lists/langfuse/4.108.0/langfuse.cbom.json) | [4.107.0](lists/langfuse/4.107.0) |
| [Lego](lists/lego/5.10.3) | 5.10.3 | [lego.cbom.json](lists/lego/5.10.3/lego.cbom.json) |  |
| [Linkerd](lists/linkerd/2.20) | 2.20 | [linkerd.cbom.json](lists/linkerd/2.20/linkerd.cbom.json) |  |
| [LiteLLM](lists/litellm/1.116.0) | 1.116.0 | [litellm.cbom.json](lists/litellm/1.116.0/litellm.cbom.json) |  |
| [llama.cpp](lists/llama-cpp/13898) | 13898 | [llama-cpp.cbom.json](lists/llama-cpp/13898/llama-cpp.cbom.json) | [13893](lists/llama-cpp/13893)<br>[13853](lists/llama-cpp/13853)<br>[13849](lists/llama-cpp/13849)<br>[13810](lists/llama-cpp/13810) |
| [LocalAI](lists/localai/5.3.1) | 5.3.1 | [localai.cbom.json](lists/localai/5.3.1/localai.cbom.json) |  |
| [Mail-Archiver](lists/mail-archiver/2612.1) | 2612.1 | [mail-archiver.cbom.json](lists/mail-archiver/2612.1/mail-archiver.cbom.json) |  |
| [MariaDB Server](lists/mariadb/13.1.2) | 13.1.2 | [mariadb.cbom.json](lists/mariadb/13.1.2/mariadb.cbom.json) |  |
| [Mastodon](lists/mastodon/5.0.4) | 5.0.4 | [mastodon.cbom.json](lists/mastodon/5.0.4/mastodon.cbom.json) |  |
| [Mattermost](lists/mattermost/12.2.1) | 12.2.1 | [mattermost.cbom.json](lists/mattermost/12.2.1/mattermost.cbom.json) |  |
| [Medplum](lists/medplum/5.3.2) | 5.3.2 | [medplum.cbom.json](lists/medplum/5.3.2/medplum.cbom.json) | [5.3.1](lists/medplum/5.3.1) |
| [Milvus](lists/milvus/3.0.8) | 3.0.8 | [milvus.cbom.json](lists/milvus/3.0.8/milvus.cbom.json) |  |
| [MLflow](lists/mlflow/3.19.0) | 3.19.0 | [mlflow.cbom.json](lists/mlflow/3.19.0/mlflow.cbom.json) |  |
| [Moby](lists/moby/29.10.2) | 29.10.2 | [moby.cbom.json](lists/moby/29.10.2/moby.cbom.json) |  |
| [NATS Server](lists/nats-server/2.15.4) | 2.15.4 | [nats-server.cbom.json](lists/nats-server/2.15.4/nats-server.cbom.json) |  |
| [Nebula](lists/nebula/1.12.0) | 1.12.0 | [nebula.cbom.json](lists/nebula/1.12.0/nebula.cbom.json) |  |
| [NetBird](lists/netbird/0.86.1) | 0.86.1 | [netbird.cbom.json](lists/netbird/0.86.1/netbird.cbom.json) |  |
| [Nextcloud Server](lists/nextcloud/35.0.4) | 35.0.4 | [nextcloud.cbom.json](lists/nextcloud/35.0.4/nextcloud.cbom.json) |  |
| [nginx](lists/nginx/1.30.9) | 1.30.9 | [nginx.cbom.json](lists/nginx/1.30.9/nginx.cbom.json) |  |
| [Nginx Proxy Manager](lists/nginx-proxy-manager/2.17.1) | 2.17.1 | [nginx-proxy-manager.cbom.json](lists/nginx-proxy-manager/2.17.1/nginx-proxy-manager.cbom.json) |  |
| [Nginx Server Configs](lists/server-configs-nginx/5.0.2) | 5.0.2 | [server-configs-nginx.cbom.json](lists/server-configs-nginx/5.0.2/server-configs-nginx.cbom.json) |  |
| [Ollama](lists/ollama/0.40.26) | 0.40.26 | [ollama.cbom.json](lists/ollama/0.40.26/ollama.cbom.json) |  |
| [Open WebUI](lists/open-webui/0.14.3) | 0.14.3 | [open-webui.cbom.json](lists/open-webui/0.14.3/open-webui.cbom.json) |  |
| [OpenCost](lists/opencost/1.122.0) | 1.122.0 | [opencost.cbom.json](lists/opencost/1.122.0/opencost.cbom.json)<br>[opencost-ui.cbom.json](lists/opencost/1.122.0/opencost-ui.cbom.json)<br>[opencost-parquet-exporter.cbom.json](lists/opencost/1.122.0/opencost-parquet-exporter.cbom.json) |  |
| [OpenEMR](lists/openemr/8.6.0) | 8.6.0 | [openemr.cbom.json](lists/openemr/8.6.0/openemr.cbom.json) |  |
| [OpenLIT](lists/openlit/2.3.0) | 2.3.0 | [openlit.cbom.json](lists/openlit/2.3.0/openlit.cbom.json) |  |
| [OpenSearch](lists/opensearch/3.10.1) | 3.10.1 | [opensearch.cbom.json](lists/opensearch/3.10.1/opensearch.cbom.json) |  |
| [OpenVPN](lists/openvpn/2.7.10) | 2.7.10 | [openvpn.cbom.json](lists/openvpn/2.7.10/openvpn.cbom.json) |  |
| [PgBouncer](lists/pgbouncer/1.26.2) | 1.26.2 | [pgbouncer.cbom.json](lists/pgbouncer/1.26.2/pgbouncer.cbom.json) |  |
| [PostgreSQL](lists/postgresql/19.0) | 19.0 | [postgresql.cbom.json](lists/postgresql/19.0/postgresql.cbom.json) |  |
| [Prometheus](lists/prometheus/3.17.0) | 3.17.0 | [prometheus.cbom.json](lists/prometheus/3.17.0/prometheus.cbom.json) |  |
| [Qdrant](lists/qdrant/1.21.0) | 1.21.0 | [qdrant.cbom.json](lists/qdrant/1.21.0/qdrant.cbom.json) |  |
| [RabbitMQ](lists/rabbitmq/4.4.2) | 4.4.2 | [rabbitmq.cbom.json](lists/rabbitmq/4.4.2/rabbitmq.cbom.json) |  |
| [RabbitMQ, container image](lists/rabbitmq-image/4.4.2) | 4.4.2 | [rabbitmq-image.cbom.json](lists/rabbitmq-image/4.4.2/rabbitmq-image.cbom.json) |  |
| [Rancher](lists/rancher/2.16.0) | 2.16.0 | [rancher.cbom.json](lists/rancher/2.16.0/rancher.cbom.json) |  |
| [Ray](lists/ray/2.61.0) | 2.61.0 | [ray.cbom.json](lists/ray/2.61.0/ray.cbom.json) |  |
| [Redis](lists/redis/8.12.2) | 8.12.2 | [redis.cbom.json](lists/redis/8.12.2/redis.cbom.json) |  |
| [restic](lists/restic/0.20.0) | 0.20.0 | [restic.cbom.json](lists/restic/0.20.0/restic.cbom.json) |  |
| [Rocket.Chat](lists/rocket-chat/9.1.3) | 9.1.3 | [rocket-chat.cbom.json](lists/rocket-chat/9.1.3/rocket-chat.cbom.json) | [9.1.2](lists/rocket-chat/9.1.2) |
| [RustDesk](lists/rustdesk/1.5.5) | 1.5.5 | [rustdesk.cbom.json](lists/rustdesk/1.5.5/rustdesk.cbom.json) |  |
| [RustDesk Server](lists/rustdesk-server/1.1.16) | 1.1.16 | [rustdesk-server.cbom.json](lists/rustdesk-server/1.1.16/rustdesk-server.cbom.json) |  |
| [SOPS](lists/sops/3.13.3) | 3.13.3 | [sops.cbom.json](lists/sops/3.13.3/sops.cbom.json) |  |
| [SPIRE](lists/spire/1.17.0) | 1.17.0 | [spire.cbom.json](lists/spire/1.17.0/spire.cbom.json) |  |
| [Squid](lists/squid/7.8) | 7.8 | [squid.cbom.json](lists/squid/7.8/squid.cbom.json) |  |
| [step-ca](lists/step-ca/0.31.0) | 0.31.0 | [step-ca.cbom.json](lists/step-ca/0.31.0/step-ca.cbom.json) |  |
| [strongSwan](lists/strongswan/6.2.0) | 6.2.0 | [strongswan.cbom.json](lists/strongswan/6.2.0/strongswan.cbom.json) |  |
| [Synapse](lists/synapse/1.167.1) | 1.167.1 | [synapse.cbom.json](lists/synapse/1.167.1/synapse.cbom.json) |  |
| [Syncthing](lists/syncthing/2.2.0) | 2.2.0 | [syncthing.cbom.json](lists/syncthing/2.2.0/syncthing.cbom.json) |  |
| [Tailscale](lists/tailscale/1.106.7) | 1.106.7 | [tailscale.cbom.json](lists/tailscale/1.106.7/tailscale.cbom.json) |  |
| [Teleport](lists/teleport/18.11.10) | 18.11.10 | [teleport.cbom.json](lists/teleport/18.11.10/teleport.cbom.json) |  |
| [ThunderID](lists/thunderid/main-18e4f2d) | main, 24 December 2026 | [thunderid.cbom.json](lists/thunderid/main-18e4f2d/thunderid.cbom.json) | [1.1.2](lists/thunderid/1.1.2) |
| [TiKV](lists/tikv/8.5.8) | 8.5.8 | [tikv.cbom.json](lists/tikv/8.5.8/tikv.cbom.json) |  |
| [TinyPilot](lists/tinypilot/2.5.0) | 2.5.0 | [tinypilot.cbom.json](lists/tinypilot/2.5.0/tinypilot.cbom.json) |  |
| [Torrust Tracker](lists/torrust-tracker/develop-7b94e01) | develop, 30 December 2026 | [torrust-tracker.cbom.json](lists/torrust-tracker/develop-7b94e01/torrust-tracker.cbom.json) |  |
| [Traefik](lists/traefik/3.8.3) | 3.8.3 | [traefik.cbom.json](lists/traefik/3.8.3/traefik.cbom.json) |  |
| [Valkey](lists/valkey/9.2.2) | 9.2.2 | [valkey.cbom.json](lists/valkey/9.2.2/valkey.cbom.json) |  |
| [Vaultwarden](lists/vaultwarden/1.38.0) | 1.38.0 | [vaultwarden.cbom.json](lists/vaultwarden/1.38.0/vaultwarden.cbom.json) |  |
| [vLLM](lists/vllm/0.36.0) | 0.36.0 | [vllm.cbom.json](lists/vllm/0.36.0/vllm.cbom.json) |  |
| [Warpgate](lists/warpgate/0.32.0) | 0.32.0 | [warpgate.cbom.json](lists/warpgate/0.32.0/warpgate.cbom.json) |  |
| [Wazuh](lists/wazuh/5.0.0) | 5.0.0 | [wazuh.cbom.json](lists/wazuh/5.0.0/wazuh.cbom.json) |  |
| [Weaviate](lists/weaviate/1.41.3) | 1.41.3 | [weaviate.cbom.json](lists/weaviate/1.41.3/weaviate.cbom.json) |  |
| [ZITADEL](lists/zitadel/4.23.2) | 4.23.2 | [zitadel.cbom.json](lists/zitadel/4.23.2/zitadel.cbom.json) |  |
| [Zulip](lists/zulip/13.5) | 13.5 | [zulip.cbom.json](lists/zulip/13.5/zulip.cbom.json) |  |

## About these files

* Each list was made from the public source or package of the project, with the command on its page.
* These files name, they do not judge: how the tool rates an algorithm, a setting or a library is left out. Left out, too, are private keys, keystores, password hashes, signatures, mail addresses and what a certificate marks as the name of a person.
* The projects did not make or check these files.
* You maintain one of these projects, or want yours in the list? [Open an issue](https://github.com/quantumsequrity/cbom-examples/issues).

Did a list help you? [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom), the scanner that makes them, is open source. Give it a star, or share it with someone who needs it.
