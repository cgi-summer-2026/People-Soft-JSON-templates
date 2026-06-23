# People-Soft-JSON-templates

Versioned PeopleSoft expense-report templates consumed by [Receipt-Automation-Agent](https://github.com/CGI-SBU-Canada/Receipt-Automation-Agent).

## Structure

```
v1/
├── index.json        # lists all expense type templates
├── fragments.json     # shared/static fields and extension fragments
├── README.md          # generation notes for this version
├── templates/*.json   # one template per expense type
└── options/*.json      # option lists (currencies, locations, payment types, etc.)
```

## Consuming a version

Consumers should pin to a Git tag (e.g. `v1.0.0`), never to `main`. See `Receipt-Automation-Agent/config/templates-version.txt` for the version currently in use downstream.

## Releasing a new version

1. Update files under `v1/` (or add `v2/` for a breaking change).
2. Update `CHANGELOG.md`.
3. Open a PR into `main`. CI validates JSON syntax and required keys.
4. After merge, tag the release:

   ```bash
   git checkout main && git pull
   git tag -a vX.Y.Z -m "PeopleSoft templates vX.Y.Z"
   git push origin vX.Y.Z
   ```

5. Update the version pointer in the consuming repo.

Use semantic versioning: patch for safe fixes, minor for backward-compatible additions, major for breaking structural changes.
