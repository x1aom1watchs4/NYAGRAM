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
- `.github/scripts/apply_nyagram_theme.py` — repeatable patches for Telegram's real chat-list controller and bottom tab component.
- `config/nyagram.json` — product and design metadata.
- `.github/workflows/ci.yml` — validates project metadata.
- `.github/workflows/upstream-check.yml` — checks out upstream, applies the chat-list and bottom-navigation patches, and verifies the iOS deployment target.

Clone with submodules enabled:

```sh
git clone --recurse-submodules https://github.com/x1aom1watchs4/NYAGRAM.git
```

If you already cloned the repository without submodules:

```sh
git submodule update --init --recursive
```

## Current UI integration

The upstream Telegram `ChatListController` and `TabBarComponent` are patched by the CI workflow in its checkout workspace. The chat-list patch applies adaptive Mint accent and background colors to the controller and display node. The bottom-tab patch changes selected and unselected tab icon/label colors to Mint tonal roles. Both patches fail rather than silently editing an unexpected upstream source layout.

The separate `NYAGRAMPalette.swift` file documents the design color roles. This is an initial visual integration, not a complete Material You redesign: chat-row surfaces, message screens, dialogs, and the rest of Telegram's component-level theme still need dedicated work. Telegram already supplies its own bottom tab component; NYAGRAM is recoloring that component rather than replacing its navigation behavior.

## Build status

The upstream source is pinned as a Git submodule so its history and license notices remain intact. GitHub Actions currently validates metadata, checks the upstream minimum iOS version, and applies/verifies the chat-list and bottom-navigation appearance patches in the CI workspace.

These workflows do **not** yet compile the app or produce an IPA. The upstream project uses Bazel through `build-system/Make/Make.py`, along with its own dependencies and configuration. An IPA workflow still needs a verified build configuration, distinct app identity, API credentials, and appropriate signing setup. iPhone 7 installation and runtime behavior must be tested separately.

## Upstream and licensing

- Official source: https://github.com/TelegramMessenger/Telegram-iOS
- Follow the upstream repository's compilation guidance and security requirements.
- Preserve copyright and license notices. Publish corresponding source code and comply with the applicable GPL license when distributing modified builds.
- NYAGRAM is unofficial and is not affiliated with Telegram. Use NYAGRAM's own name and branding.

## API configuration

A separate Telegram API ID and hash are required for an independently configured client. Do not commit credentials, signing certificates, provisioning profiles, or private keys. Use repository secrets for CI-only credentials.


## macOS Simulator build workflow

The manual **NYAGRAM macOS Simulator Build** workflow generates the upstream Xcode project and compiles the `debug_sim_arm64` iOS Simulator configuration on a macOS runner. It is a compile check, not an IPA export and not a device-installation test.

Before running it, add these repository Actions secrets:

- `NYAGRAM_API_ID` — an API ID created for this unofficial NYAGRAM client.
- `NYAGRAM_API_HASH` — the matching API hash.
- `NYAGRAM_TEAM_ID` — the Apple Developer Team ID used by the upstream build configuration.

Run it from **Actions → NYAGRAM macOS Simulator Build → Run workflow**. The workflow writes credentials only to a temporary configuration file and removes that file at the end of the job. Do not commit API credentials or signing material.

An installable iPhone 7 IPA is a separate milestone: it requires a device-compatible arm64 release build, Apple distribution signing/provisioning, and a real-device test. The simulator workflow does not claim those steps are complete.
