<p align="center">
  <img src="assets/REPLACE_WITH_BANNER_FILENAME" width="100%" alt="Skins for Valenced">
</p><h1 align="center">Skins for Valenced</h1><p align="center">
  Customize your profile. Make it yours.
</p><p align="center">
  A client-side appearance plugin for Valenced.
</p><p align="center">
  <a href="#features">Features</a> ·
  <a href="#installation">Installation</a> ·
  <a href="#screenshots">Screenshots</a> ·
  <a href="#privacy">Privacy</a> ·
  <a href="#development">Development</a>
</p>---

Overview

Skins lets you customize how your Discord profile looks on your own device.

From profile appearances and badges to themes, typography and server tags, everything is designed to give you more control over your visual experience.

Features

- Profile customization — Avatars, banners and image positioning.
- Badges & decorations — Customize profile cosmetics and their appearance.
- Themes & typography — Colors, fonts and text styling.
- Identity — Display names, usernames and profile details.
- Server tags — Customize tag appearances.
- Presets — Save and reuse your favorite configurations.

Installation

Add the Skins repository to Valenced:

"https://vocaliza.github.io/skins-valenced/index.json"

1. Open Settings → Valenced → Plugins.
2. Open the repository manager using the gear icon.
3. Add the repository URL.
4. Open Browse Plugins.
5. Find Skins and install it.

Keep the repository enabled to receive future updates.

Manual installation

You can also install Skins using a ZIP file through Install from file.

Keep in mind that sideloaded installations are not connected to the repository and won't receive automatic updates.

If you're switching from the old "xx.profile-spoof" plugin, install this version once using the new ID: "skins".

Screenshots

<p align="center">
  <!-- Add your screenshots here -->
</p>Compatibility

Requirement| Version
Valenced API| ">=1 <2"
Discord| "*"
Plugin ID| "skins"

Privacy

Skins applies visual changes locally on your device.

- No changes are made to Discord's servers.
- Your actual account information is not modified.
- Visual Nitro-style customizations do not grant real Nitro benefits.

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

Never reuse a previously published version. Keep the plugin ID as "skins".

GitHub Pages setup

- Default branch: "main".
- Workflow permissions: Read and write.
- Pages deployment: "gh-pages" branch, root directory.

The release workflow handles the repository index and packaged releases.

Credits

Creator: XPEC
Platform: Valenced

Disclaimer

Skins is an independent community-made project. It is not affiliated with, endorsed by, or officially associated with Discord or Valenced. Discord is a trademark of its respective owner.

---

<p align="center">
  <strong>Skins for Valenced</strong>
  <br>
  <sub>Make your profile yours.</sub>
</p>
