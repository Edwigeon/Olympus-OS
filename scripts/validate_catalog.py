#!/usr/bin/env python3
"""Validate Olympus-OS repository.json, catalog.json, and local package artifacts."""

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO_PREFIX = "https://raw.githubusercontent.com/Edwigeon/Olympus-OS/main/"
VALID_TYPES = {"application", "game", "library", "utility", "extension"}
VALID_TRUST = {"official", "verified", "community"}
VALID_SIG_ALGS = {"ed25519", "hmac-sha256"}
ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]+$")
SEMVER_RE = re.compile(r"^\d+\.\d+(?:\.\d+)?$")
HEX64_RE = re.compile(r"^[0-9a-fA-F]{64}$")
HEX128_RE = re.compile(r"^[0-9a-fA-F]{128}$")


def fail(errors: list[str]) -> None:
    for err in errors:
        print(f"ERROR: {err}", file=sys.stderr)
    sys.exit(1)


def validate_repo(errors: list[str]) -> dict:
    path = ROOT / "repository.json"
    if not path.is_file():
        errors.append("missing repository.json")
        return {}
    repo = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(repo.get("id"), str) or not ID_RE.match(repo["id"]):
        errors.append(f"repository.json: invalid id: {repo.get('id')!r}")
    if not isinstance(repo.get("name"), str) or not repo["name"].strip():
        errors.append("repository.json: missing name")
    if repo.get("version") != 1:
        errors.append(f"repository.json: unsupported version: {repo.get('version')!r}")
    if str(repo.get("trust", "")).lower() not in VALID_TRUST:
        errors.append(f"repository.json: invalid trust: {repo.get('trust')!r}")
    catalog_name = repo.get("catalog", "catalog.json")
    if not isinstance(catalog_name, str) or ".." in catalog_name or catalog_name.startswith("/"):
        errors.append(f"repository.json: unsafe catalog path: {catalog_name!r}")
    url = repo.get("url")
    if url is not None and not (isinstance(url, str) and url.startswith(("https://", "http://"))):
        errors.append(f"repository.json: invalid url: {url!r}")
    return repo


def validate_signature(prefix: str, sig: object, errors: list[str]) -> None:
    if sig is None:
        return
    if not isinstance(sig, dict):
        errors.append(f"{prefix}: signature must be an object")
        return
    key_id = sig.get("key_id")
    alg = str(sig.get("algorithm", "")).lower()
    val = sig.get("value")
    if not isinstance(key_id, str) or not key_id:
        errors.append(f"{prefix}: signature missing key_id")
    if alg not in VALID_SIG_ALGS:
        errors.append(f"{prefix}: unsupported signature algorithm: {alg!r}")
    if not isinstance(val, str) or not val:
        errors.append(f"{prefix}: signature missing value")
    elif alg == "ed25519" and not HEX128_RE.match(val):
        errors.append(f"{prefix}: ed25519 signature value must be 128 hex chars")
    elif alg == "hmac-sha256" and not HEX64_RE.match(val):
        errors.append(f"{prefix}: hmac-sha256 signature value must be 64 hex chars")


def check_local_asset(prefix: str, url: str, errors: list[str]) -> Path | None:
    if not url.startswith(REPO_PREFIX):
        return None
    rel = url[len(REPO_PREFIX):]
    if ".." in rel or rel.startswith("/"):
        errors.append(f"{prefix}: unsafe local asset path: {rel!r}")
        return None
    local = ROOT / rel
    if not local.is_file():
        errors.append(f"{prefix}: referenced file missing in repo: {rel}")
        return None
    return local


def validate_catalog(repo: dict, errors: list[str]) -> int:
    catalog_name = repo.get("catalog", "catalog.json")
    path = ROOT / catalog_name
    if not path.is_file():
        errors.append(f"missing {catalog_name}")
        return 0
    cat = json.loads(path.read_text(encoding="utf-8"))
    if cat.get("version") != 1:
        errors.append(f"{catalog_name}: unsupported version: {cat.get('version')!r}")
    pkgs = cat.get("packages")
    if not isinstance(pkgs, list):
        errors.append(f"{catalog_name}: 'packages' must be a list")
        return 0

    seen_ids: set[str] = set()
    for idx, pkg in enumerate(pkgs):
        prefix = f"{catalog_name} packages[{idx}]"
        if not isinstance(pkg, dict):
            errors.append(f"{prefix}: entry must be an object")
            continue
        pid = pkg.get("id")
        if not isinstance(pid, str) or not ID_RE.match(pid):
            errors.append(f"{prefix}: invalid id: {pid!r}")
            continue
        prefix = f"{catalog_name} ({pid})"
        if pid in seen_ids:
            errors.append(f"{prefix}: duplicate package id")
        seen_ids.add(pid)

        if not isinstance(pkg.get("name"), str) or not pkg["name"].strip():
            errors.append(f"{prefix}: missing name")
        if str(pkg.get("type", "")).lower() not in VALID_TYPES:
            errors.append(f"{prefix}: invalid type: {pkg.get('type')!r}")
        if not isinstance(pkg.get("version"), str) or not SEMVER_RE.match(pkg["version"]):
            errors.append(f"{prefix}: invalid semver version: {pkg.get('version')!r}")

        artifact = pkg.get("artifact")
        if not isinstance(artifact, str) or not artifact.startswith(("https://", "http://", "rom://", "user://", "file://")):
            errors.append(f"{prefix}: invalid artifact URL: {artifact!r}")
        else:
            local = check_local_asset(prefix, artifact, errors)
            if local is not None:
                data = local.read_bytes()
                actual_size = len(data)
                actual_sha = hashlib.sha256(data).hexdigest()
                if pkg.get("size") is not None and pkg.get("size") != actual_size:
                    errors.append(f"{prefix}: size mismatch (catalog={pkg.get('size')}, actual={actual_size})")
                expected_sha = pkg.get("sha256")
                if not isinstance(expected_sha, str) or not HEX64_RE.match(expected_sha):
                    errors.append(f"{prefix}: invalid or missing sha256: {expected_sha!r}")
                elif expected_sha.lower() != actual_sha:
                    errors.append(f"{prefix}: sha256 mismatch (catalog={expected_sha.lower()}, actual={actual_sha})")

        icon = pkg.get("icon")
        if isinstance(icon, str) and icon:
            check_local_asset(f"{prefix} icon", icon, errors)

        validate_signature(prefix, pkg.get("signature"), errors)

    return len(pkgs)


def main() -> None:
    errors: list[str] = []
    repo = validate_repo(errors)
    count = validate_catalog(repo, errors) if repo else 0
    if errors:
        fail(errors)
    print(f"OK: validated repository.json and catalog.json ({count} package(s)).")


if __name__ == "__main__":
    main()
