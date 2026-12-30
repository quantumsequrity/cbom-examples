# KubeEdge 1.23.1

The cryptography in the source of [KubeEdge](https://github.com/kubeedge/kubeedge) 1.23.1, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[kubeedge.cbom.json](kubeedge.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, examples, documentation and the folder `.github`. The file has these places, too. The scan did not read `vendor`.

Make it yourself:

```
git clone --depth 1 --branch v1.23.1 https://github.com/kubeedge/kubeedge
npx qnsqy-cbom scan kubeedge --ignore vendor --target-name KubeEdge --target-version 1.23.1 --output kubeedge.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| 3DES-CBC | [build/tools/certgen.sh:16](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/build/tools/certgen.sh#L16) |
| AES-128-CBC | [cloud/pkg/cloudhub/servers/server.go:50](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/cloud/pkg/cloudhub/servers/server.go#L50) |
| AES-128-GCM | [cloud/pkg/cloudhub/servers/server.go:49](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/cloud/pkg/cloudhub/servers/server.go#L49)<br>[cloud/pkg/cloudstream/tunnelserver.go:205](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/cloud/pkg/cloudstream/tunnelserver.go#L205)<br>[cloud/pkg/router/utils/http/http.go:58](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/cloud/pkg/router/utils/http/http.go#L58)<br>and 1 more |
| AES-256-CBC | [build/tools/certgen.sh:36](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/build/tools/certgen.sh#L36) |
| EC-P-256 | [build/tools/certgen.sh:35](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/build/tools/certgen.sh#L35)<br>[build/tools/certgen.sh:38](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/build/tools/certgen.sh#L38)<br>[build/tools/certgen.sh:87](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/build/tools/certgen.sh#L87)<br>and 1 more |
| ECDHE | [cloud/pkg/cloudhub/servers/server.go:49](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/cloud/pkg/cloudhub/servers/server.go#L49)<br>[cloud/pkg/cloudhub/servers/server.go:50](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/cloud/pkg/cloudhub/servers/server.go#L50)<br>[cloud/pkg/cloudstream/tunnelserver.go:205](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/cloud/pkg/cloudstream/tunnelserver.go#L205)<br>and 2 more |
| ECDSA | [cloud/pkg/cloudhub/servers/server.go:49](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/cloud/pkg/cloudhub/servers/server.go#L49)<br>[cloud/pkg/cloudstream/tunnelserver.go:205](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/cloud/pkg/cloudstream/tunnelserver.go#L205) |
| ECDSA-P-256 | [pkg/security/certs/x509_ca.go:40](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/pkg/security/certs/x509_ca.go#L40)<br>[pkg/security/certs/x509_certs.go:40](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/pkg/security/certs/x509_certs.go#L40) |
| HMAC | [pkg/security/token/token.go:55](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/pkg/security/token/token.go#L55) |
| HMAC-SHA-256 | [cloud/pkg/cloudhub/servers/server.go:50](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/cloud/pkg/cloudhub/servers/server.go#L50)<br>[pkg/security/token/token.go:34](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/pkg/security/token/token.go#L34) |
| MD5 | [hack/lib/util.sh:72](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/hack/lib/util.sh#L72)<br>[hack/lib/util.sh:74](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/hack/lib/util.sh#L74)<br>[staging/src/github.com/kubeedge/mapper-framework/hack/lib/util.sh:72](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/staging/src/github.com/kubeedge/mapper-framework/hack/lib/util.sh#L72)<br>and 1 more |
| RSA-2048 | [build/admission/gen-admission-secret.sh:35](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/build/admission/gen-admission-secret.sh#L35)<br>[build/admission/gen-admission-secret.sh:38](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/build/admission/gen-admission-secret.sh#L38)<br>[build/tools/certgen.sh:85](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/build/tools/certgen.sh#L85)<br>and 3 more |
| RSA-4096 | [build/tools/certgen.sh:16](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/build/tools/certgen.sh#L16)<br>[build/tools/certgen.sh:18](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/build/tools/certgen.sh#L18) |
| RSA-PKCS1-1.5 | [cloud/pkg/cloudhub/servers/server.go:50](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/cloud/pkg/cloudhub/servers/server.go#L50)<br>[cloud/pkg/router/utils/http/http.go:58](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/cloud/pkg/router/utils/http/http.go#L58)<br>[edge/pkg/edgehub/certificate/http/http.go:60](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/edge/pkg/edgehub/certificate/http/http.go#L60) |
| SHA-256 | [build/tools/certgen.sh:171](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/build/tools/certgen.sh#L171)<br>[cloud/pkg/controllermanager/edgeapplication/overridemanager/nameoverrider.go:36](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/cloud/pkg/controllermanager/edgeapplication/overridemanager/nameoverrider.go#L36)<br>[hack/local-up-kubeedge.sh:355](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/hack/local-up-kubeedge.sh#L355)<br>and 2 more |
| SHA-512 | [hack/make-rules/release.sh:153](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/hack/make-rules/release.sh#L153)<br>[hack/make-rules/release.sh:191](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/hack/make-rules/release.sh#L191)<br>[hack/make-rules/release.sh:223](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/hack/make-rules/release.sh#L223)<br>and 1 more |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS 1.2 and 1.3 | Go program | [cloud/pkg/cloudhub/servers/httpserver/server.go:53](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/cloud/pkg/cloudhub/servers/httpserver/server.go#L53)<br>[cloud/pkg/cloudhub/servers/server.go:46](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/cloud/pkg/cloudhub/servers/server.go#L46)<br>[cloud/pkg/cloudstream/streamserver.go:404](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/cloud/pkg/cloudstream/streamserver.go#L404)<br>and 6 more |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| github.com/golang-jwt/jwt | v5.2.2 | [go.mod:16](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/go.mod#L16) |
| golang.org/x/crypto | v0.36.0 | [go.mod:237](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/go.mod#L237)<br>[staging/src/github.com/kubeedge/api/go.mod:114](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/staging/src/github.com/kubeedge/api/go.mod#L114) |
| gopkg.in/square/go-jose.v2 | v2.6.0 | [go.mod:44](https://github.com/kubeedge/kubeedge/blob/1a7ee88d3c61dc781cc9c9053066ab3d38519dd5/go.mod#L44) |

See [about these files](../../../README.md#about-these-files).
