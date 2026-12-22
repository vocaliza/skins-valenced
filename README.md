
<p align="center">
  <img src="assets/skins-banner.png" width="100%" alt="Skins for Valenced">
</p>

<h1 align="center">Skins for Valenced</h1>

<p align="center">
  Customize your profile. Make it yours.
  <br>
  A client-side appearance plugin for Valenced.
</p>

<p align="center">
  <a href="#overview">Overview</a> ·
  <a href="#features">Features</a> ·
  <a href="#installation">Installation</a> ·
  <a href="#screenshots">Screenshots</a> ·
  <a href="#compatibility">Compatibility</a> ·
  <a href="#privacy">Privacy</a> ·
  <a href="#development">Development</a>
</p>

## Overview

Skins gives you more control over how your Discord profile looks.

Customize profile appearances, badges, themes, typography, decorations and server tags through a single plugin.

Your appearance can also be shared with other Skins users, allowing them to see your customizations automatically.

## Features

- **Profile customization** — Profile pictures, banners, cropping and image positioning.
- **Badges and decorations** — Customize badges, variants and profile cosmetics.
- **Themes and typography** — Profile colors, fonts and display name styling.
- **Identity** — Usernames, display names and profile details.
- **Server tags** — Customize server tag appearances.
- **Presets** — Save and reuse your configurations.

## Installation

### Repository installation

Add the official Skins repository to Valenced:

`https://vocaliza.github.io/skins-valenced/index.json`

1. Open **Settings → Valenced → Plugins**.
2. Open the repository manager using the gear icon.
3. Add the repository URL.
4. Open **Browse Plugins**.
5. Find Skins and select **Install**.

Keep the repository enabled to receive future updates.

### Manual installation

1. Download the latest Skins ZIP package.
2. Open **Settings → Valenced → Plugins**.
3. Select **Install from file**.
4. Choose the downloaded ZIP.
5. Enable Skins.

**Note:** Manual ZIP installations are sideloaded and are not connected to the repository. They do not receive repository-based automatic updates.

If you're switching from the previous `xx.profile-spoof` installation, install this version separately. The current plugin ID is `skins`, so the previous installation cannot be updated in place.

## Screenshots

Screenshots of the plugin interface will be added here.

<!--
Add screenshots to assets/screenshots/ and insert them below.

<p align="center">
  <img src="assets/screenshots/profile.png" width="90%" alt="Profile customization">
</p>

<p align="center">
  <img src="assets/screenshots/themes.png" width="90%" alt="Themes and typography">
</p>

<p align="center">
  <img src="assets/screenshots/server-tags.png" width="90%" alt="Server tags">
</p>
-->

## Compatibility

### API requirements

| Component | Version requirement |
|:--|:--|
| Valenced API | `>=1 <2` |
| Discord API | `*` |
| Plugin ID | `skins` |
| Current version | `0.23.2` |

### Dependencies

The plugin declares the following dependencies in `manifest.json`:

- `valenced.api` — `>=1 <2`
- `discord` — `*`
- `valenced.settings` — No specific version constraint declared.
- `valenced.settings.plugins` — No specific version constraint declared.

### System requirements

- A working Valenced installation.
- A Discord client supported by Valenced.
- The dependencies listed above available in the plugin environment.

The `*` Discord API requirement means the manifest does not specify a version restriction. It does not guarantee compatibility with every Discord client version.

## Privacy

Skins applies profile customizations through the Valenced client.

Some appearance data is written invisibly into your Discord bio. When a hub channel is configured, appearance data can also be written there. This allows other Skins users to see your customizations automatically.

Nitro-style visual customizations do not grant an actual Nitro subscription or server-side benefits.

## Development

This repository distributes the prebuilt JavaScript plugin bundle. No Android or Gradle build is required.

### Repository structure

```text
skins-valenced/
├── .github/
│   └── workflows/
│       └── release.yml
├── assets/
│   └── skins-banner.png
├── plugins/
│   └── skins/
│       ├── manifest.json
│       └── index.js
├── scripts/
│   └── release.py
├── repo.config.json
└── README.md
```

Screenshots can be stored in `assets/screenshots/` once that directory has been created.

### Project files

- `plugins/skins/manifest.json` — Plugin metadata, ID, version and dependencies.
- `plugins/skins/index.js` — Compiled JavaScript plugin bundle.
- `scripts/release.py` — Release packaging and repository metadata generation.
- `.github/workflows/release.yml` — GitHub Actions release workflow.
- `repo.config.json` — Repository configuration.
- `assets/skins-banner.png` — README banner.

### Publishing updates

1. Replace `plugins/skins/index.js` with the updated bundle.
2. Increment the `version` field in `plugins/skins/manifest.json`.
3. Commit and push the changes to `main`.
4. GitHub Actions runs the release workflow.
5. The workflow generates the versioned ZIP package.
6. It calculates the SHA-256 checksum and updates `index.json`.
7. The updated repository is published to `gh-pages`.

Never reuse or lower a published version. Keep the plugin ID as `skins` to preserve repository-based update compatibility.

### GitHub Pages configuration

| Setting | Value |
|:--|:--|
| Default branch | `main` |
| Workflow permissions | Read and write |
| Pages deployment source | Deploy from a branch |
| Deployment branch | `gh-pages` |
| Deployment directory | `/` (root) |

The release workflow handles packaging, checksum generation and repository index updates.

## Versioning

The plugin version is defined in `plugins/skins/manifest.json`.

Each release must use a new version number. Preserve the plugin ID `skins` and never reuse or decrease a published version.

## Credits

**Creator:** XPEC

**Platform:** Valenced

## Disclaimer

Skins is an independent community-made project. It is not affiliated with, endorsed by, or officially associated with Discord or Valenced. Discord is a trademark of its respective owner.

<p align="center">
  <strong>Skins for Valenced</strong>
  <br>
  <sub>Make your profile yours.</sub>
</p>
