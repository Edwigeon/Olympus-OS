# Olympus-OS

Official public distribution repository for **Olympus OS** core updates, shared libraries (`.slib`), and applications (`.sapp`) for **Atlas Systems AT-32**.

Because this repository is public, any AT-32 machine can fetch metadata and verified release artifacts over HTTPS without authentication credentials.

## Structure

- `repository.json` — Repository identity, trust classification (`official`), and catalogue pointer
- `catalog.json` — Indexed Olympus OS packages, versions, SHA-256 checksums, minimum OS requirements, and artifact release URLs
- `assets/` — Optional catalogue icons and promotional banners

## Trust & Verification

Every `.sapp` and `.slib` artifact indexed in `catalog.json` is verified locally by Olympus OS prior to installation or update (`SHA-256` digest verification, container/manifest validation, and capability declaration checks).
