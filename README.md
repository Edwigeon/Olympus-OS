# Olympus OS Official Repository

Official **Emporium** software repository, shared libraries, and OS package catalogue for **Atlas Systems AT-32** / **Olympus OS**.

## Repository Structure

```text
repository.json          # Repository metadata (id, name, trust, schema version)
catalog.json             # Package index consumed by Emporium
packages/
├── apps/                # Self-contained .sapp applications & games
│   └── pong.sapp        # Pulsar Pong (system.pong)
└── libs/                # Distributable .slib shared libraries
assets/
└── icons/               # Package preview icons (.simg)
    └── pong.simg
docs/
└── AT32_MANUAL.md       # Atlas Systems AT-32 / Olympus OS manual
scripts/
└── validate_catalog.py  # Validates metadata, checksums, sizes, and signatures
```

## Available Packages

| ID | Name | Type | Version | Size |
| :---- | :---- | :---- | :---- | :---- |
| `system.pong` | Pulsar Pong | Game | `1.0.0` | `22,864 B` |

## Adding a Package

1. Build a verified release `.sapp` or `.slib` archive (`scpkg pack-sapp` / `scpkg verify`).
2. Place the binary under `packages/apps/` or `packages/libs/` (and optional icon under `assets/icons/`).
3. Compute its SHA-256 checksum (`sha256sum`) and exact byte size.
4. Add an entry to `catalog.json` with `id`, `name`, `type`, `version`, `artifact`, `sha256`, `size`, `category`, `tags`, `minimum_os_version`, `permissions`, `dependencies`, and optional `intents` / `signature`.
5. Run `python3 scripts/validate_catalog.py` to verify schema, checksums, byte sizes, and icon paths.
6. Commit and push to `main`. Emporium clients fetch `catalog.json` directly from GitHub.

## Ed25519 Signature Envelope

Olympus OS verifies asymmetric package and catalogue signatures in the Rust host TCB (`sys.verify_ed25519` + `emporium.trust`). Never commit private signing keys to this repository.

```json
"signature": {
  "key_id": "olympus-official-2026",
  "algorithm": "ed25519",
  "value": "<128-hex-char Ed25519 signature>"
}
```

Domain-separated payloads:
- Packages: `AT32-SAPP-SIG-V1:<lowercase-sha256-of-artifact>`
- Catalogues: `AT32-REPO-SIG-V1:<lowercase-sha256-of-catalog.json>`

Legacy `hmac-sha256` envelopes remain accepted for local development keyrings, and `emporium.trust` strictly rejects algorithm downgrades between a key's declared algorithm and the signature envelope.

