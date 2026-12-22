# Skins for Valenced

Skins is a client-side profile appearance plugin for Valenced. This repository packages the prebuilt plugin bundle and publishes it as a Valenced-compatible plugin repository.

## Install through the repository

1. Open **Settings → Valenced → Plugins**.
2. Open the plugin repository manager (gear icon) and add:
   `https://vocaliza.github.io/skins-valenced/index.json`
3. Open **Browse Plugins**, find **Skins**, and install it.
4. Keep the repository enabled. Valenced can then check for newer versions and apply updates after Discord restarts.

A ZIP installed with **Install from file** is sideloaded and is not linked to this repository. To move an existing installation to repository-based updates, install the repository version with the same plugin ID. The plugin ID in this package is `skins`.

## Repository layout

```text
plugins/skins/
  manifest.json
  index.js
scripts/release.py
.github/workflows/release.yml
repo.config.json
```

The existing JavaScript bundle is already compiled, so no source tree or Android/Gradle build is required for this JS-only package. The release workflow creates `pool/<id>@<version>.zip`, calculates SHA-256, regenerates `index.json`, and publishes both to the `gh-pages` branch.

## Publishing an update

1. Replace `plugins/skins/index.js` with the new compiled bundle.
2. Increment `version` in `plugins/skins/manifest.json`. Never reuse or lower a published version.
3. Commit and push to `main`.
4. GitHub Actions publishes the new ZIP and updates the repository index.

The plugin ID is `skins` and must remain unchanged for future repository-based updates. This changes the ID from the original `xx.profile-spoof`; an installation registered under that old ID will not update in place. Install this `skins` package once, then future releases can update it normally. Each release must use a higher version, for example `0.23.3` after `0.23.2`.

## One-time GitHub setup

- Ensure the repository's default branch is `main`.
- In **Settings → Actions → General → Workflow permissions**, allow workflows to have read and write permissions.
- In **Settings → Pages**, select **Deploy from a branch**, branch `gh-pages`, folder `/ (root)`.
- After the first successful workflow run, the repository index is served at the URL shown above.

## Compatibility and privacy

The package retains the plugin manifest's declared Valenced API dependency (`>=1 <2`) and Discord dependency (`*`). Skins' visual modifications are applied by the plugin on the local client; consult the plugin implementation and its own documentation for the exact behavior of individual features.
