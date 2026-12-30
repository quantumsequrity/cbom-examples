# containerd 2.4.4

The cryptography in the source of [containerd](https://github.com/containerd/containerd) 2.4.4, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[containerd.cbom.json](containerd.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests and the folder `.github`. The file has these places, too. The scan did not read `vendor`.

Make it yourself:

```
git clone --depth 1 --branch v2.4.4 https://github.com/containerd/containerd
npx qnsqy-cbom scan containerd --ignore vendor --target-name containerd --target-version 2.4.4 --output containerd.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| SHA-1 | [contrib/gce/configure.sh:134](https://github.com/containerd/containerd/blob/575b6ec1f834632945ce544c157809932e75af95/contrib/gce/configure.sh#L134) |
| SHA-256 | [Makefile:329](https://github.com/containerd/containerd/blob/575b6ec1f834632945ce544c157809932e75af95/Makefile#L329)<br>[Makefile:343](https://github.com/containerd/containerd/blob/575b6ec1f834632945ce544c157809932e75af95/Makefile#L343)<br>[Makefile:398](https://github.com/containerd/containerd/blob/575b6ec1f834632945ce544c157809932e75af95/Makefile#L398)<br>and 3 more |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| github.com/cloudflare/circl | v1.6.3 | [go.mod:105](https://github.com/containerd/containerd/blob/575b6ec1f834632945ce544c157809932e75af95/go.mod#L105) |
| github.com/go-jose/go-jose | v4.1.7 | [go.mod:113](https://github.com/containerd/containerd/blob/575b6ec1f834632945ce544c157809932e75af95/go.mod#L113) |
| github.com/miekg/pkcs11 | v1.1.2 | [go.mod:125](https://github.com/containerd/containerd/blob/575b6ec1f834632945ce544c157809932e75af95/go.mod#L125) |
| github.com/ProtonMail/go-crypto | v1.4.1 | [go.mod:99](https://github.com/containerd/containerd/blob/575b6ec1f834632945ce544c157809932e75af95/go.mod#L99) |
| github.com/smallstep/pkcs7 | v0.2.1 | [go.mod:137](https://github.com/containerd/containerd/blob/575b6ec1f834632945ce544c157809932e75af95/go.mod#L137) |
| golang.org/x/crypto | v0.57.0 | [go.mod:147](https://github.com/containerd/containerd/blob/575b6ec1f834632945ce544c157809932e75af95/go.mod#L147) |

See [about these files](../../../README.md#about-these-files).
