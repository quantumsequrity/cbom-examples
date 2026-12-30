# Tailscale 1.106.7

The cryptography in the source of [Tailscale](https://github.com/tailscale/tailscale) 1.106.7, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[tailscale.cbom.json](tailscale.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests.

Make it yourself:

```
git clone --depth 1 --branch v1.106.7 https://github.com/tailscale/tailscale
npx qnsqy-cbom scan tailscale --target-name Tailscale --target-version 1.106.7 --output tailscale.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| Argon2i | [tka/state.go:129](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/tka/state.go#L129) |
| BLAKE2s-256 | [clientupdate/distsign/distsign.go:165](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/clientupdate/distsign/distsign.go#L165)<br>[control/controlbase/handshake.go:346](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/control/controlbase/handshake.go#L346)<br>[control/controlbase/handshake.go:443](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/control/controlbase/handshake.go#L443)<br>and 4 more |
| ChaCha20-Poly1305 | [control/controlbase/handshake.go:429](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/control/controlbase/handshake.go#L429)<br>[control/controlbase/handshake.go:433](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/control/controlbase/handshake.go#L433)<br>[control/controlbase/handshake.go:455](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/control/controlbase/handshake.go#L455) |
| ECDHE-P-256 | [cmd/tailscale/cli/debug.go:1257](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/cmd/tailscale/cli/debug.go#L1257) |
| ECDHE-P-384 | [cmd/tailscale/cli/debug.go:1257](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/cmd/tailscale/cli/debug.go#L1257)<br>[control/controlhttp/client.go:232](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/control/controlhttp/client.go#L232) |
| ECDHE-P-521 | [control/controlhttp/client.go:231](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/control/controlhttp/client.go#L231) |
| ECDSA | [cmd/ssh-auth-none-demo/ssh-auth-none-demo.go:184](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/cmd/ssh-auth-none-demo/ssh-auth-none-demo.go#L184)<br>[ssh/tailssh/hostkeys.go:118](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/ssh/tailssh/hostkeys.go#L118) |
| ECDSA-P-256 | [cmd/derper/cert.go:194](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/cmd/derper/cert.go#L194)<br>[cmd/derper/ipcert.go:122](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/cmd/derper/ipcert.go#L122)<br>[cmd/derper/ipcert.go:406](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/cmd/derper/ipcert.go#L406)<br>and 3 more |
| ECDSA-P-384 | [net/bakedroots/bakedroots.go:131](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/net/bakedroots/bakedroots.go#L131)<br>[net/bakedroots/bakedroots.go:154](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/net/bakedroots/bakedroots.go#L154) |
| ECDSA-P-384-SHA-384 | [net/bakedroots/bakedroots.go:131](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/net/bakedroots/bakedroots.go#L131)<br>[net/bakedroots/bakedroots.go:154](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/net/bakedroots/bakedroots.go#L154) |
| Ed25519 | [clientupdate/distsign/distsign.go:84](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/clientupdate/distsign/distsign.go#L84)<br>[clientupdate/distsign/distsign.go:113](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/clientupdate/distsign/distsign.go#L113)<br>[clientupdate/distsign/distsign.go:123](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/clientupdate/distsign/distsign.go#L123)<br>and 11 more |
| HKDF | [control/controlbase/handshake.go:376](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/control/controlbase/handshake.go#L376)<br>[control/controlbase/handshake.go:422](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/control/controlbase/handshake.go#L422) |
| HMAC-SHA-256 | [feature/conn25/token.go:85](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/feature/conn25/token.go#L85)<br>[tempfork/acme/jws.go:144](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/tempfork/acme/jws.go#L144)<br>[tka/deeplink.go:30](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/tka/deeplink.go#L30) |
| MD5 | [packages/deb/deb.go:55](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/packages/deb/deb.go#L55) |
| ML-KEM-1024 | [control/controlhttp/client.go:228](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/control/controlhttp/client.go#L228) |
| ML-KEM-768 | [control/controlhttp/client.go:229](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/control/controlhttp/client.go#L229)<br>[control/controlhttp/client.go:230](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/control/controlhttp/client.go#L230) |
| RSA | [cmd/tsidp/tsidp.go:1390](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/cmd/tsidp/tsidp.go#L1390) |
| RSA-2048 | [cmd/ssh-auth-none-demo/ssh-auth-none-demo.go:190](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/cmd/ssh-auth-none-demo/ssh-auth-none-demo.go#L190)<br>[ssh/tailssh/hostkeys.go:124](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/ssh/tailssh/hostkeys.go#L124) |
| RSA-4096 | [net/bakedroots/bakedroots.go:92](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/net/bakedroots/bakedroots.go#L92)<br>[net/bakedroots/bakedroots.go:175](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/net/bakedroots/bakedroots.go#L175) |
| RSA-PKCS1-1.5-SHA-256 | [cmd/tsidp/tsidp.go:1027](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/cmd/tsidp/tsidp.go#L1027)<br>[cmd/tsidp/tsidp.go:1084](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/cmd/tsidp/tsidp.go#L1084)<br>[cmd/tsidp/tsidp.go:1151](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/cmd/tsidp/tsidp.go#L1151) |
| RSA-PKCS1-1.5-SHA-256-4096 | [net/bakedroots/bakedroots.go:92](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/net/bakedroots/bakedroots.go#L92)<br>[net/bakedroots/bakedroots.go:175](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/net/bakedroots/bakedroots.go#L175) |
| SecP256r1MLKEM768 | [control/controlhttp/client.go:230](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/control/controlhttp/client.go#L230) |
| SecP384r1MLKEM1024 | [control/controlhttp/client.go:228](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/control/controlhttp/client.go#L228) |
| SHA-1 | [packages/deb/deb.go:55](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/packages/deb/deb.go#L55) |
| SHA-256 | [cmd/derper/cert.go:150](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/cmd/derper/cert.go#L150)<br>[cmd/gitops-pusher/gitops-pusher.go:285](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/cmd/gitops-pusher/gitops-pusher.go#L285)<br>[cmd/k8s-operator/egress-services.go:778](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/cmd/k8s-operator/egress-services.go#L778)<br>and 27 more |
| SHA-384 | [util/eventbus/fetch-htmx.go:87](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/util/eventbus/fetch-htmx.go#L87) |
| x25519 | [cmd/tailscale/cli/debug.go:1257](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/cmd/tailscale/cli/debug.go#L1257)<br>[cmd/tta/wgserver_linux.go:96](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/cmd/tta/wgserver_linux.go#L96)<br>[control/controlbase/handshake.go:371](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/control/controlbase/handshake.go#L371)<br>and 7 more |
| X25519MLKEM768 | [control/controlhttp/client.go:229](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/control/controlhttp/client.go#L229) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS 1.2 and 1.3 | Go program | [cmd/derper/derper.go:382](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/cmd/derper/derper.go#L382) |
| TLS 1.3 | Go program | [cmd/tailscale/cli/debug.go:1248](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/cmd/tailscale/cli/debug.go#L1248) |
| TLS 1.3 | Go program | [cmd/tailscale/cli/debug.go:1255](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/cmd/tailscale/cli/debug.go#L1255) |
| TLS 1.3 | Go program | [control/controlhttp/client.go:607](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/control/controlhttp/client.go#L607) |
| TLS 1.3 | Go program | [logpolicy/logpolicy.go:978](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/logpolicy/logpolicy.go#L978) |
| TLS 1.3 | Go program | [net/dns/resolver/forwarder.go:619](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/net/dns/resolver/forwarder.go#L619) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| filippo.io/edwards25519 | v1.2.0 | [go.mod:184](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/go.mod#L184) |
| github.com/cloudflare/circl | v1.6.3 | [go.mod:260](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/go.mod#L260) |
| github.com/go-jose/go-jose | v4.1.4 | [go.mod:52](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/go.mod#L52) |
| github.com/google/go-tpm | v0.9.8 | [go.mod:71](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/go.mod#L71) |
| github.com/ProtonMail/go-crypto | v1.4.1 | [go.mod:204](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/go.mod#L204) |
| golang.org/x/crypto | v0.59.0 | [go.mod:139](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/go.mod#L139) |
| software.sslmate.com/src/go-pkcs12 | v0.7.3 | [go.mod:168](https://github.com/tailscale/tailscale/blob/d2641f8fb86254fe12d145ff57e6846603ef0257/go.mod#L168) |

See [about these files](../../../README.md#about-these-files).
