# Olympus-OS

Official public distribution repository for **SC-OS** core updates, shared libraries (`.slib`), and applications (`.sapp`) for **Saturnus Cosmos SC-32**.

Because this repository is public, any SC-32 machine can fetch metadata and verified release artifacts over HTTPS without authentication credentials.

## Structure

- `repository.json` — Repository identity, trust classification (`official`), and catalogue pointer
- `catalog.json` — Indexed SC-OS packages, versions, SHA-256 checksums, minimum OS requirements, and artifact release URLs
- `assets/` — Optional catalogue icons and promotional banners

## Trust & Verification

Every `.sapp` and `.slib` artifact indexed in `catalog.json` is verified locally by SC-OS prior to installation or update (`SHA-256` digest verification, SCART container/manifest validation, and capability declaration checks).
