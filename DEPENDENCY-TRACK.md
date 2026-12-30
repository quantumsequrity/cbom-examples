# Load a list into Dependency-Track

[OWASP Dependency-Track](https://dependencytrack.org) keeps the lists of all your projects in one place. Version 5 takes a CBOM like any other CycloneDX file. Checked with version 5.2.3.

**With the browser:** open the project, press "Upload BOM", choose the file.

**From a pipeline,** with the key of a team that has the rights `BOM_UPLOAD` and `PROJECT_CREATION_UPLOAD`:

```sh
npx qnsqy-cbom scan . --output my-app.cbom.json
curl -sSf -X POST "https://dependency-track.example.com/api/v1/bom" \
  -H "X-Api-Key: ${DT_API_KEY}" \
  -F "projectName=my-app" -F "projectVersion=1.2.3" -F "autoCreate=true" \
  -F "bom=@my-app.cbom.json"
```

**Where things are:** each algorithm, key, certificate and library is a component of the project. Turn on the column "Occurrences" to see the files. The answers of qnsqy-cbom stand under "View Details", "Properties".

**A rule for what a quantum computer can break:** "Policy Management", "Create Policy", then a condition with the subject "Expression" and the type "Operational":

```js
component.properties.exists(p, p.group == "qnsqy-cbom" && p.name == "quantum" && p.value == "vulnerable")
```

Press "Reanalyze" in the project, and the entries stand under "Policy Violations". With the state "Fail" a pipeline can stop on them.

**Keep the file as well.** The fields under `cryptoProperties`, such as key sizes and the dates of certificates, stand only there, and Dependency-Track shows entries with the same name as one. Version 4 does not know entries of this kind: use version 5.
