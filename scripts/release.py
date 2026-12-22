#!/usr/bin/env python3
"""Package the prebuilt Skins bundle and publish a Valenced-compatible repository index."""
import argparse
import hashlib
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "skins"


def read_manifest(path: Path):
    manifest_path = path / "manifest.json"
    bundle_path = path / "index.js"
    if not manifest_path.is_file() or not bundle_path.is_file():
        raise SystemExit(f"Missing manifest.json or index.js in {path}")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for key in ("format", "id", "name", "description", "author", "version", "dependencies", "dist"):
        if key not in manifest:
            raise SystemExit(f"manifest.json is missing required field: {key}")
    if manifest["format"] != 1:
        raise SystemExit("Only manifest format 1 is supported")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9.-]*", manifest["id"]) or ".." in manifest["id"]:
        raise SystemExit(f"Invalid plugin ID: {manifest['id']}")
    if not re.fullmatch(r"\d+(?:\.\d+)*(?:-[a-z0-9]+)?", manifest["version"]):
        raise SystemExit(f"Invalid Valenced version: {manifest['version']}")
    for dep in ("valenced.api", "discord"):
        if dep not in manifest["dependencies"]:
            raise SystemExit(f"Required dependency missing: {dep}")
    if manifest["dist"].get("script") != "index.js":
        raise SystemExit("This package expects dist.script to be index.js")
    return manifest


def version_key(version):
    core, sep, label = version.partition("-")
    nums = tuple(int(x) for x in core.split("."))
    return (nums, 0 if sep else 1, label)


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def prepare(out_dir: Path):
    manifest = read_manifest(PLUGIN)
    out_dir.mkdir(parents=True, exist_ok=True)
    filename = f"{manifest['id']}@{manifest['version']}.zip"
    artifact = out_dir / filename
    with zipfile.ZipFile(artifact, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        z.write(PLUGIN / "manifest.json", "manifest.json")
        z.write(PLUGIN / "index.js", "index.js")
    # Verify the archive itself before it can be published.
    with zipfile.ZipFile(artifact) as z:
        archived = json.loads(z.read("manifest.json"))
        if archived["id"] != manifest["id"] or archived["version"] != manifest["version"]:
            raise SystemExit("Packaged manifest does not match the source manifest")
        if "index.js" not in z.namelist():
            raise SystemExit("Packaged archive has no index.js")
    (out_dir / "release.json").write_text(json.dumps({
        "id": manifest["id"], "version": manifest["version"], "file": filename,
        "sha256": sha256(artifact), "size": artifact.stat().st_size
    }, indent=2) + "\n", encoding="utf-8")
    print(f"Prepared {artifact} ({artifact.stat().st_size} bytes)")


def publish(artifact_dir: Path, published_dir: Path, base_url: str):
    info = json.loads((artifact_dir / "release.json").read_text(encoding="utf-8"))
    artifact = artifact_dir / info["file"]
    if not artifact.is_file():
        raise SystemExit(f"Prepared artifact not found: {artifact}")
    pool = published_dir / "pool"
    pool.mkdir(parents=True, exist_ok=True)

    # Read the published ledger and prevent downgrades or accidental version reuse.
    published = {}
    for zpath in pool.glob("*.zip"):
        try:
            with zipfile.ZipFile(zpath) as z:
                m = json.loads(z.read("manifest.json"))
            if zpath.name != f"{m['id']}@{m['version']}.zip":
                raise SystemExit(f"Artifact filename does not match its manifest: {zpath.name}")
            published.setdefault(m["id"], []).append(m["version"])
        except (zipfile.BadZipFile, KeyError, json.JSONDecodeError) as e:
            raise SystemExit(f"Invalid published artifact {zpath.name}: {e}")

    existing_versions = published.get(info["id"], [])
    if existing_versions:
        newest = max(existing_versions, key=version_key)
        if version_key(info["version"]) < version_key(newest):
            raise SystemExit(f"Refusing downgrade: {info['version']} is below published {newest}")
        if info["version"] in existing_versions:
            dest = pool / info["file"]
            if dest.exists() and sha256(dest) == info["sha256"]:
                print(f"{info['file']} is already published; index will be regenerated")
            else:
                raise SystemExit(f"Version {info['version']} already exists. Bump manifest.version before changing the bundle.")

    dest = pool / info["file"]
    if not dest.exists():
        shutil.copy2(artifact, dest)

    # Rebuild the index from the ZIP pool, matching Valenced's static repository schema.
    plugins = {}
    for zpath in sorted(pool.glob("*.zip")):
        with zipfile.ZipFile(zpath) as z:
            m = json.loads(z.read("manifest.json"))
        entry = plugins.setdefault(m["id"], {
            "name": m["name"], "description": m["description"], "author": m["author"],
            "channels": {}, "versions": {}
        })
        entry["name"] = m["name"]
        entry["description"] = m["description"]
        entry["author"] = m["author"]
        version = m["version"]
        entry["versions"][version] = {
            "url": f"{base_url.rstrip('/')}/pool/{zpath.name}",
            "sha256": sha256(zpath),
            "size": zpath.stat().st_size,
            "dependencies": m["dependencies"]
        }

    for pid, entry in plugins.items():
        versions = list(entry["versions"].keys())
        stable = [v for v in versions if "-" not in v]
        if stable:
            entry["channels"]["latest"] = max(stable, key=version_key)
        newest = max(versions, key=version_key)
        if not stable or newest != entry["channels"].get("latest"):
            entry["channels"]["beta"] = newest

    config_path = ROOT / "repo.config.json"
    config = json.loads(config_path.read_text(encoding="utf-8")) if config_path.exists() else {}
    index = {
        "format": 1,
        "name": config.get("name", "Skins for Valenced"),
        "description": config.get("description", "Community plugins for Valenced."),
        "plugins": plugins
    }
    if config.get("icon"):
        index["icon"] = config["icon"]
    (published_dir / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Published index with {len(plugins)} plugin(s) and {sum(len(p['versions']) for p in plugins.values())} version(s)")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="command", required=True)
    p = sub.add_parser("prepare")
    p.add_argument("--out-dir", type=Path, required=True)
    q = sub.add_parser("publish")
    q.add_argument("--artifact-dir", type=Path, required=True)
    q.add_argument("--published-dir", type=Path, required=True)
    q.add_argument("--base-url", required=True)
    args = ap.parse_args()
    if args.command == "prepare":
        prepare(args.out_dir)
    else:
        publish(args.artifact_dir, args.published_dir, args.base_url)

if __name__ == "__main__":
    main()
