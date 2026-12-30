# CBOM examples

Lists of the cryptography inside open-source projects: algorithms, certificates, public keys, TLS settings and libraries, each with its place in the code. Such a list is called a Cryptography Bill of Materials (CBOM).

| Project | Version | CycloneDX file | Older lists |
|---|---|---|---|
| [Apache CloudStack](cloudstack/main-2358f5f) | main, 29 December 2026 | [cloudstack.cbom.json](cloudstack/main-2358f5f/cloudstack.cbom.json) | [4.23.0.0](cloudstack/4.23.0.0) |
| [Argo CD](argo-cd/3.6.7) | 3.6.7 | [argo-cd.cbom.json](argo-cd/3.6.7/argo-cd.cbom.json) |  |
| [Artifact Keeper](artifact-keeper/1.13.5) | 1.13.5 | [artifact-keeper.cbom.json](artifact-keeper/1.13.5/artifact-keeper.cbom.json) |  |
| [CCF](ccf/7.0.34) | 7.0.34 | [ccf.cbom.json](ccf/7.0.34/ccf.cbom.json) | [7.0.13](ccf/7.0.13) |
| [etcd](etcd/3.7.5) | 3.7.5 | [etcd.cbom.json](etcd/3.7.5/etcd.cbom.json) |  |
| [Gitea](gitea/29.0.0) | 29.0.0 | [gitea.cbom.json](gitea/29.0.0/gitea.cbom.json) |  |
| [Harbor](harbor/2.16.0) | 2.16.0 | [harbor.cbom.json](harbor/2.16.0/harbor.cbom.json) |  |
| [HestiaCP](hestiacp/1.10.11) | 1.10.11 | [hestiacp.cbom.json](hestiacp/1.10.11/hestiacp.cbom.json) |  |
| [IPFS Cluster](ipfs-cluster/1.1.6) | 1.1.6 | [ipfs-cluster.cbom.json](ipfs-cluster/1.1.6/ipfs-cluster.cbom.json) |  |
| [Mail-Archiver](mail-archiver/2612.1) | 2612.1 | [mail-archiver.cbom.json](mail-archiver/2612.1/mail-archiver.cbom.json) |  |
| [OpenCost](opencost/1.122.0) | 1.122.0 | [opencost.cbom.json](opencost/1.122.0/opencost.cbom.json)<br>[opencost-ui.cbom.json](opencost/1.122.0/opencost-ui.cbom.json)<br>[opencost-parquet-exporter.cbom.json](opencost/1.122.0/opencost-parquet-exporter.cbom.json) |  |
| [OpenLIT](openlit/2.3.0) | 2.3.0 | [openlit.cbom.json](openlit/2.3.0/openlit.cbom.json) |  |
| [RabbitMQ](rabbitmq/4.4.2) | 4.4.2 | [rabbitmq.cbom.json](rabbitmq/4.4.2/rabbitmq.cbom.json) |  |
| [RabbitMQ, container image](rabbitmq-image/4.4.2) | 4.4.2 | [rabbitmq-image.cbom.json](rabbitmq-image/4.4.2/rabbitmq-image.cbom.json) |  |
| [ThunderID](thunderid/main-18e4f2d) | main, 24 December 2026 | [thunderid.cbom.json](thunderid/main-18e4f2d/thunderid.cbom.json) | [1.1.2](thunderid/1.1.2) |
| [TinyPilot](tinypilot/2.5.0) | 2.5.0 | [tinypilot.cbom.json](tinypilot/2.5.0/tinypilot.cbom.json) |  |
| [Vaultwarden](vaultwarden/1.38.0) | 1.38.0 | [vaultwarden.cbom.json](vaultwarden/1.38.0/vaultwarden.cbom.json) |  |

## Make one for your project

```
npx qnsqy-cbom scan . --output cbom.json
```

[qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) is open source (Apache-2.0) and works fully offline, on Linux, macOS and Windows.

## About these files

* Each list was made from the public source or package of the project, with the command on its page.
* Findings, private keys, keystores, password hashes, signatures and switched-off checks are left out of the files here. You see them when you run the tool yourself.
* The projects did not make or check these files.
* You maintain one of these projects, or want yours in the list? [Open an issue](https://github.com/quantumsequrity/cbom-examples/issues).
