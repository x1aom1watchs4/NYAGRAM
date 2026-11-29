# NYAGRAM

An unofficial Telegram iOS client project with a Material You-inspired Mint interface.

## Project direction

- **Name:** NYAGRAM
- **Target device:** iPhone 7
- **Target OS:** iOS 15 (compatibility target; device testing is still required)
- **Visual style:** Material You-inspired Mint
- **Navigation direction:** Bottom navigation

## Repository layout

- `upstream/Telegram-iOS` — pinned Git submodule pointing to the official Telegram iOS source.
- `NYAGRAM/Design/NYAGRAMPalette.swift` — adaptive Mint color roles for UIKit.
- `.github/scripts/apply_nyagram_theme.py` — repeatable patch for the real Telegram chat-list controller.
- `config/nyagram.json` — product and design metadata.
- `.github/workflows/ci.yml` — validates project metadata.
- `.github/workflows/upstream-check.yml` — checks out upstream, applies the chat-list patch, and verifies the iOS deployment target.

Clone with submodules enabled:

```sh
git clone --recurse-submodules https://github.com/x1aom1watchs4/NYAGRAM.git
```

If you already cloned the repository without submodules:

```sh
git submodule update --init --recursive
```

## Current UI integration

The upstream Telegram `ChatListController` is patched by the CI workflow in its checkout workspace. The patch applies NYAGRAM's adaptive Mint accent and background colors to the chat-list controller, its display node, and the UIKit tab bar tint. It is intentionally small and fails rather than silently editing an unexpected upstream source layout.

The separate `NYAGRAMPalette.swift` file documents the design color roles. The current patch is an initial integration step, not a complete Material You redesign: Telegram's component-level theme, chat rows, icons, and a custom bottom navigation bar still need dedicated work.

## Build status

The upstream source is pinned as a Git submodule so its history and license notices remain intact. GitHub Actions currently validates metadata, checks the upstream minimum iOS version, and applies/verifies the chat-list appearance patch in the CI workspace.

These workflows do **not** yet compile the app or produce an IPA. The upstream project uses Bazel through `build-system/Make/Make.py`, along with its own dependencies and configuration. An IPA workflow still needs a verified build configuration, distinct app identity, API credentials, and appropriate signing setup. iPhone 7 installation and runtime behavior must be tested separately.

## Upstream and licensing

- Official source: https://github.com/TelegramMessenger/Telegram-iOS
- Follow the upstream repository's compilation guidance and security requirements.
- Preserve copyright and license notices. Publish corresponding source code and comply with the applicable GPL license when distributing modified builds.
- NYAGRAM is unofficial and is not affiliated with Telegram. Use NYAGRAM's own name and branding.

## API configuration

A separate Telegram API ID and hash are required for an independently configured client. Do not commit credentials, signing certificates, provisioning profiles, or private keys. Use repository secrets for CI-only credentials.
