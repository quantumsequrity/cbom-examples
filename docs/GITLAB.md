# Make the list in a GitLab pipeline

Add this to the `.gitlab-ci.yml` of your project. It works on GitLab.com and on a server of your own, from version 17.9 on:

```yaml
include:
  - remote: https://raw.githubusercontent.com/quantumsequrity/cbom-examples/2d0047aa974b79ff6721602d0699f9e95e42581c/gitlab/cbom.yml
    integrity: sha256-Rd3tV8p+lRAHMOUgKh5JBnF2aFkstCFV+wS5pPq0ueY=
```

**What you get:** a job `cbom` that writes three files: `cbom.cdx.json` (the list), `cbom.html` (a report to read) and `cbom.sarif` (the findings for other programs). A merge request shows a link "CBOM" to them.

**To let the job fail on a serious finding,** add an input:

```yaml
    inputs:
      fail-on: high
```

**When there are findings today already,** put the list of today into the project as `cbom.baseline.json` and add `baseline: cbom.baseline.json`. Then only new findings count.

**More inputs:** `paths` (what to scan, without it the whole project) and `stage` (without it `test`).

**What runs:** [one short file](../gitlab/cbom.yml). It takes version 1.2.0 of [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom), checks its SHA-256 and scans. The scan opens no network connection. With `integrity`, GitLab stops when the file at that address is another one.
