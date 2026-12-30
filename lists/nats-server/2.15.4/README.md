# NATS Server 2.15.4

The cryptography in the source of [NATS Server](https://github.com/nats-io/nats-server) 2.15.4, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[nats-server.cbom.json](nats-server.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests. The file has these places, too. The scan did not read `test`.

Make it yourself:

```
git clone --depth 1 --branch v2.15.4 https://github.com/nats-io/nats-server
npx qnsqy-cbom scan nats-server --ignore test --target-name "NATS Server" --target-version 2.15.4 --output nats-server.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES | [server/filestore.go:915](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/server/filestore.go#L915)<br>[server/filestore.go:979](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/server/filestore.go#L979) |
| AES-128-GCM | [server/opts.go:995](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/server/opts.go#L995)<br>[server/opts.go:996](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/server/opts.go#L996) |
| AES-CTR | [server/filestore.go:983](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/server/filestore.go#L983) |
| AES-GCM | [server/filestore.go:919](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/server/filestore.go#L919) |
| bcrypt | [server/auth.go:1814](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/server/auth.go#L1814) |
| ChaCha20 | [server/filestore.go:977](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/server/filestore.go#L977) |
| ECDHE | [server/opts.go:995](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/server/opts.go#L995)<br>[server/opts.go:996](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/server/opts.go#L996) |
| ECDSA | [server/opts.go:995](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/server/opts.go#L995) |
| HMAC-SHA-256 | [server/jetstream.go:268](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/server/jetstream.go#L268) |
| RSA-PKCS1-1.5 | [server/opts.go:996](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/server/opts.go#L996) |
| SHA-1 | [server/websocket.go:113](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/server/websocket.go#L113) |
| SHA-256 | [conf/parse.go:119](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/conf/parse.go#L119)<br>[server/auth.go:474](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/server/auth.go#L474)<br>[server/certidp/certidp.go:180](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/server/certidp/certidp.go#L180)<br>and 17 more |
| XChaCha20-Poly1305 | [server/filestore.go:913](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/server/filestore.go#L913) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | code | [server/opts.go:994](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/server/opts.go#L994) |
| TLS 1.2 and 1.3 | Go program | [server/leafnode.go:3795](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/server/leafnode.go#L3795) |
| TLS 1.2 and 1.3 | Go program | [server/leafnode.go:672](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/server/leafnode.go#L672) |
| TLS 1.2 and 1.3 | Go program | [server/opts.go:6039](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/server/opts.go#L6039) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| github.com/google/go-tpm | v0.9.8 | [go.mod:9](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/go.mod#L9) |
| github.com/nats-io/nkeys | v0.5.1 | [go.mod:14](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/go.mod#L14) |
| golang.org/x/crypto | v0.61.0 | [go.mod:16](https://github.com/nats-io/nats-server/blob/0045630c9d65e23d6173642b071d4c5d78d0de87/go.mod#L16) |

See [about these files](../../../README.md#about-these-files).
