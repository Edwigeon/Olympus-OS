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
```

## Available Packages

| ID | Name | Type | Version | Size |
| :---- | :---- | :---- | :---- | :---- |
| `system.pong` | Pulsar Pong | Game | `1.0.0` | `22,864 B` |

## Adding a Package

1. Build a verified release `.sapp` or `.slib` archive.
2. Place the binary under `packages/apps/` or `packages/libs/` (and optional icon under `assets/icons/`).
3. Compute its SHA-256 checksum (`sha256sum`) and exact byte size.
4. Add an entry to `catalog.json` with `id`, `name`, `type`, `version`, `artifact`, `sha256`, `size`, `category`, `tags`, `minimum_os_version`, `permissions`, and `dependencies`.
5. Commit and push to `main`. Emporium clients fetch `catalog.json` directly from GitHub.
