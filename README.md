<p align="center">
  <img src="assets/skins-banner.png" width="100%" alt="Skins for Valenced">
</p><h1 align="center">Skins for Valenced</h1><p align="center">
  Customize your profile. Make it yours.
  <br>
  A client-side appearance plugin for Valenced.
</p><p align="center">
  <a href="#overview">Overview</a> ·
  <a href="#features">Features</a> ·
  <a href="#installation">Installation</a> ·
  <a href="#screenshots">Screenshots</a> ·
  <a href="#compatibility">Compatibility</a> ·
  <a href="#privacy">Privacy</a> ·
  <a href="#development">Development</a>
</p>---

<a id="overview"></a>

Overview

Skins gives you more control over how your Discord profile looks on your device.

Customize profile appearances, badges, themes, typography and server tags, all through one plugin.

<a id="features"></a>

Features

- Profile customization — Avatars, banners and image positioning.
- Badges & decorations — Customize profile cosmetics and their appearance.
- Themes & typography — Colors, fonts and text styling.
- Identity — Display names, usernames and profile details.
- Server tags — Customize tag appearances.
- Presets — Save and reuse your favorite configurations.

<a id="installation"></a>

Installation

Repository

Add the official Skins repository to Valenced:

"https://vocaliza.github.io/skins-valenced/index.json"

1. Open Settings → Valenced → Plugins.
2. Open the repository manager using the gear icon.
3. Add the repository URL.
4. Open Browse Plugins.
5. Find Skins and install it.

Keep the repository enabled to receive future updates.

Manual installation

You can also install Skins using a ZIP file through Install from file.

Sideloaded installations are not connected to the repository and won't receive automatic updates.

If you're switching from the old "xx.profile-spoof" installation, install this version once using the new plugin ID: "skins".

<a id="screenshots"></a>

Screenshots

<p align="center">
  <!-- Add screenshots here when available -->
</p><a id="compatibility"></a>

Compatibility

Requirement| Version
Valenced API| ">=1 <2"
Discord| "*"
Plugin ID| "skins"

<a id="privacy"></a>

Privacy

Skins applies visual modifications locally on your device.

- No changes are made to Discord's servers.
- Your actual account information is not modified.
- Visual Nitro-style customizations do not grant real Nitro benefits.

<a id="development"></a>

Development

This repository distributes the prebuilt JavaScript plugin bundle. No Android or Gradle build is required.

Repository structure

plugins/skins/
  manifest.json
  index.js

scripts/release.py
.github/workflows/release.yml
repo.config.json

Publishing updates

1. Replace "plugins/skins/index.js" with the updated bundle.
2. Increase the version in "plugins/skins/manifest.json".
3. Commit and push your changes to "main".
4. GitHub Actions builds and publishes the ZIP and updates "index.json".

Never reuse or lower a published version. Keep the plugin ID as "skins".

GitHub Pages setup

- Default branch: "main".
- Workflow permissions: Read and write.
- Pages deployment: "gh-pages" branch, root directory.

The release workflow handles packaging, SHA-256 generation and repository index updates.

<a id="credits"></a>

Credits

Creator: XPEC
Platform: Valenced

<a id="disclaimer"></a>

Disclaimer

Skins is an independent community-made project. It is not affiliated with, endorsed by, or officially associated with Discord or Valenced. Discord is a trademark of its respective owner.

---

<p align="center">
  <strong>Skins for Valenced</strong>
  <br>
  <sub>Make your profile yours.</sub>
</p>
