# Keep the list beside the image in Harbor

[Harbor](https://goharbor.io) can store a CBOM next to the container image that it belongs to. Nothing has to be installed or changed on the server, and the image stays as it is. You need one small program, [ORAS](https://oras.land).

```sh
# make the list (the image has to be on this device: docker pull)
docker save harbor.example.com/team/my-app:1.2.3 -o my-app.tar
npx qnsqy-cbom scan my-app.tar --output my-app.cbom.json

# attach it to the image (after "docker login", oras needs no login of its own)
oras login harbor.example.com
oras attach --artifact-type application/vnd.cyclonedx+json \
  harbor.example.com/team/my-app:1.2.3 my-app.cbom.json
```

**In Harbor:** open the repository and unfold the row of the image with the arrow at its left. The list stands under it as an accessory of the type `subject.accessory`, with its size and date. When the image is deleted, the list goes with it.

**To get it back:** the first command shows which files belong to the image. Take the digest under `application/vnd.cyclonedx+json`. When there are several lists, the newest stands last.

```sh
oras discover harbor.example.com/team/my-app:1.2.3
oras pull harbor.example.com/team/my-app@sha256:[DIGEST]
```

**In a pipeline:** a robot account with the right to push is enough. Write its name in single quotes, for example `'robot$team+cbom'`. Give the scan the option `--force`, because it does not replace a list that is already there.

An image for several platforms: the list describes the one that `docker save` wrote, which is the platform of your device.

Tried with Harbor 2.16.0 and ORAS 1.5.0. The commands also work with other registries that keep attached files (OCI 1.1).
