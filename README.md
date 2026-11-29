# NYAGRAM

An unofficial Telegram iOS client project with a Material You-inspired Mint interface.

## Project direction

- **Name:** NYAGRAM
- **Target device:** iPhone 7
- **Target OS:** iOS 15 (compatibility target; device testing is still required)
- **Visual style:** Material You-inspired Mint
- **Navigation:** Bottom navigation

## Repository layout

- `upstream/Telegram-iOS` — pinned Git submodule pointing to the official Telegram iOS source.
- `NYAGRAM/Design/NYAGRAMPalette.swift` — adaptive Mint color roles for UIKit.
- `config/nyagram.json` — product and design metadata.
- `.github/workflows/ci.yml` — validates project metadata.
- `.github/workflows/upstream-check.yml` — checks out the upstream submodule and verifies its declared minimum iOS version.

Clone with submodules enabled:

```sh
git clone --recurse-submodules https://github.com/x1aom1watchs4/NYAGRAM.git
```

If you already cloned the repository without submodules:

```sh
git submodule update --init --recursive
```

## Build status

The upstream source is pinned as a Git submodule so its history and license notices remain intact. NYAGRAM-specific UI code is kept separate while the integration is developed.

GitHub Actions currently validates metadata and checks that the pinned upstream source is available. These workflows do **not** yet compile the app or produce an IPA.

The upstream project uses Bazel through `build-system/Make/Make.py`, along with its own dependencies and configuration. Before producing an IPA, the project must integrate the NYAGRAM palette into the real Telegram UI, verify the target's deployment settings, configure a distinct app identity, and provide appropriate signing configuration.

## Upstream and licensing

- Official source: https://github.com/TelegramMessenger/Telegram-iOS
- Follow the upstream repository's compilation guidance and security requirements.
- Preserve copyright and license notices. Publish corresponding source code and comply with the applicable GPL license when distributing modified builds.
- NYAGRAM is unofficial and is not affiliated with Telegram. It must use its own name and branding, not Telegram's standard app logo.

## API configuration

A separate Telegram API ID and hash are required for an independently configured client. Do not commit credentials, signing certificates, provisioning profiles, or private keys. Use repository secrets for CI-only credentials.
