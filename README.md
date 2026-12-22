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
</p><a id="overview"></a>

✦ Overview

Skins gives you more control over how your Discord profile looks on your device.

Customize profile appearances, badges, themes, typography and server tags, all through one plugin.

Fine-tune individual elements or save configurations as presets to switch between different looks.

<a id="features"></a>

✦ Features

Profile appearance

- Custom profile pictures and banners.
- Image cropping, positioning and zoom.
- Profile appearance customization.

Badges & decorations

- Badge appearance customization.
- Badge variants.
- Profile decorations and cosmetics.

Profile styling

- Profile themes.
- Display name colors and styles.
- Custom font families.
- Text effects and styling.

Identity & profile details

- Username and display name customization.
- Email and phone presentation.
- Member Since date.
- Connections and profile information.

Server tags

- Server tag appearance customization.
- Tag-related settings.
- Reusable configurations.

Presets

- Save custom configurations.
- Reuse saved presets.
- Switch between different appearances.

<a id="installation"></a>

✦ Installation

Repository installation

Add the official Skins repository to Valenced:

"https://vocaliza.github.io/skins-valenced/index.json"

1. Open Settings → Valenced → Plugins.
2. Open the repository manager using the gear icon.
3. Add the repository URL.
4. Open Browse Plugins.
5. Find Skins and select Install.

Keep the repository enabled to receive future updates through Valenced.

Manual installation

1. Download the latest packaged Skins ZIP.
2. Open Settings → Valenced → Plugins.
3. Open the plugin settings menu.
4. Select Install from file.
5. Choose the downloaded ZIP.
6. Enable Skins in your plugin list.

Note: Manually installed ZIP files are sideloaded and are not connected to the repository. They will not receive repository-based automatic updates.

If you're switching from the previous "xx.profile-spoof" installation, install this version separately. The current plugin ID is "skins", so the old installation cannot be updated in place.

<a id="screenshots"></a>

✦ Screenshots

Interface previews of Skins will be displayed here.

<!--
Add screenshots inside assets/screenshots/ and replace the examples below.

<p align="center">
  <img src="assets/screenshots/profile.png" width="90%" alt="Profile customization">
</p>

<p align="center">
  <img src="assets/screenshots/themes.png" width="90%" alt="Themes and typography">
</p>

<p align="center">
  <img src="assets/screenshots/server-tags.png" width="90%" alt="Server tags">
</p>
--><a id="compatibility"></a>

✦ Compatibility

API compatibility

Component| Requirement
Valenced API| ">=1 <2"
Discord API| "*"
Plugin ID| "skins"
Current version| "0.18.0"

Dependencies

Skins declares the following dependencies:

"valenced.api" · "discord" · "valenced.settings" · "valenced.settings.plugins"

Requirements

- Valenced installed on a compatible Discord client.
- The required APIs and modules listed above available in the Valenced environment.
- Plugin installation enabled in Valenced.

<a id="privacy"></a>

✦ Privacy & limitations

Skins applies visual modifications locally within your own Valenced client.

- It does not modify your actual Discord profile on Discord's servers.
- Your account information is not changed.
- Nitro-style visual customizations do not grant an actual Nitro subscription or server-side benefits.
- Local visual changes should not be confused with real Discord account entitlements.

<a id="development"></a>

✦ Development

This repository distributes the prebuilt JavaScript plugin bundle. No Android or Gradle build is required.

Repository structure

skins-valenced/
│
├── .github/
│   └── workflows/
│       └── release.yml
│
├── assets/
│   ├── skins-banner.png
│   └── screenshots/
│
├── plugins/
│   └── skins/
│       ├── manifest.json
│       └── index.js
│
├── scripts/
│   └── release.py
│
├── repo.config.json
└── README.md

The "screenshots/" directory is the intended location for README screenshots. Add the images there when they are ready.

Project files

File| Description
"manifest.json"| Plugin metadata, ID, version, dependencies and compatibility.
"index.js"| Compiled JavaScript plugin bundle.
"release.py"| Release packaging and repository metadata generation.
"release.yml"| GitHub Actions release workflow.
"repo.config.json"| Repository configuration.
"skins-banner.png"| README banner.

Publishing updates

1. Replace "plugins/skins/index.js" with the updated bundle.
2. Increment the "version" field in "plugins/skins/manifest.json".
3. Commit and push the changes to "main".
4. GitHub Actions runs the release workflow.
5. The workflow packages the plugin into a versioned ZIP file.
6. It generates the SHA-256 checksum and updates "index.json".
7. The updated repository is published to "gh-pages".

Never reuse or lower a published version. Keep the plugin ID as "skins" to preserve repository-based update compatibility.

GitHub configuration

Setting| Value
Default branch| "main"
Actions workflow permissions| Read and write
GitHub Pages source| Deploy from a branch
Deployment branch| "gh-pages"
Deployment directory| "/" (root)

The release workflow handles packaging, checksum generation and repository index updates.

<a id="versioning"></a>

✦ Versioning

The plugin version is defined in "plugins/skins/manifest.json".

Each release must use a new version number while preserving the plugin ID "skins". Published versions should never be reused or decreased.

<a id="credits"></a>

✦ Credits

Creator: XPEC

Platform: Valenced

Plugin: Skins

<a id="disclaimer"></a>

✦ Disclaimer

Skins is an independent community-made project. It is not affiliated with, endorsed by, or officially associated with Discord or Valenced. Discord is a trademark of its respective owner.

<p align="center">
  <strong>Skins for Valenced</strong>
  <br>
  <sub>Make your profile yours.</sub>
</p>
