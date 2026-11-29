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

The upstream source is pinned as a Git submodule so its history and license notices remain intact. GitHub Actions validates metadata, checks the upstream minimum iOS version, applies/verifies the chat-list and bottom-navigation appearance patches, and provides a manual simulator compile workflow.

These workflows do **not** yet produce an installable IPA. The upstream project uses Bazel through `build-system/Make/Make.py`. iPhone 7 installation and runtime behavior must be tested separately.

## API configuration and credentials

Telegram's iOS compilation guide asks third-party developers to obtain their **own** API ID through [my.telegram.org/apps](https://my.telegram.org/apps). NYAGRAM must not ship using API credentials copied from AyuGram, Telegram, or another independent client. AyuGram4A is an Android project; its documented Android API values are not NYAGRAM's registered iOS app identity.

The simulator workflow deliberately uses dummy API values and an empty Team ID only to compile source code. Those placeholders do not provide Telegram connectivity and must never be used in a runnable release. No API credentials or Apple signing secrets are needed for this simulator-only check.

For a functional NYAGRAM build, configure the app with NYAGRAM's own Telegram API ID/hash. Device distribution is a separate step and requires the appropriate Apple signing and provisioning setup. Do not commit credentials, signing certificates, provisioning profiles, or private keys.

## macOS Simulator build workflow

Run **Actions → NYAGRAM macOS Simulator Build → Run workflow**. The workflow generates the upstream Xcode project and compiles the `debug_sim_arm64` iOS Simulator target on a macOS runner. It is a compile check only: it does not log in to Telegram, create an IPA, or test installation on an iPhone.

## Upstream and licensing

- Official source: https://github.com/TelegramMessenger/Telegram-iOS
- Follow the upstream repository's compilation guidance and security requirements.
- Preserve copyright and license notices. Publish corresponding source code and comply with the applicable GPL license when distributing modified builds.
- NYAGRAM is unofficial and is not affiliated with Telegram. Use NYAGRAM's own name and branding.
