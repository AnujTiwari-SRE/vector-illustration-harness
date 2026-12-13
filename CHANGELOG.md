# Changelog

All notable changes to this project are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- `CONTRIBUTING.md`, `SECURITY.md`, `CITATION.cff`, and this changelog.

## [1.0.0] - 2026-12-13

### Added

- First version: parametric spot-illustration system for AI agents.
- Brief schema with palette roles; two blueprints (`checkpoint`,
  `storefront`) with pass/blocked and open variants, dark and light.
- Parts library composed from primitives; palette roles only, no raw hex.
- Composer CLI (`core/compose.py`) and 10 verify gates
  (`scripts/verify.py`): valid XML, viewBox, title/description,
  self-contained, size, elements, colours, palette-only,
  accent contrast, semantic groups, no text.
- Four agent skills: `illustration-brief`, `scene-architect`,
  `svg-composer`, `illustration-verify`, plus `scripts/install-kit.sh`.
- Six generated example scenes (pr-sandbox checkpoint pass/blocked
  dark/light, LocalCraft storefront dark/light) with PNG proofs.
- Detailed README with gallery, installing section, and licensing notes.
