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

**There is currently no installable NYAGRAM IPA.** A previous device-IPA workflow packaged a separate SwiftUI/WebKit demo shell that loaded a website; it was not Telegram. That misleading workflow and its demo app source have been removed. The remaining macOS workflow compiles only the real upstream Telegram source for the iOS Simulator. It does not create an iPhone app.

A genuine device build must compile the `Telegram` target from `upstream/Telegram-iOS` using NYAGRAM's real Telegram API configuration and a valid Apple development signing setup. This has not yet been completed or tested on an iPhone 7.

## API configuration and credentials

Telegram's iOS compilation guide asks third-party developers to obtain their **own** API ID through [my.telegram.org/apps](https://my.telegram.org/apps). NYAGRAM must not ship using API credentials copied from AyuGram, Telegram, or another independent client. AyuGram4A is an Android project; its documented Android API values are not NYAGRAM's registered iOS app identity.

The simulator workflow deliberately uses dummy API values only to compile source code. Those placeholders do not provide Telegram connectivity and must never be used in a runnable app.

For a functional NYAGRAM build, the project owner must configure NYAGRAM's own Telegram API ID/hash and a valid Apple development signing identity/provisioning setup. Keep these values private: do not post them in chat or commit them to the repository. Never use credentials copied from another Telegram client.

## macOS Simulator build workflow

Run **Actions → NYAGRAM macOS Simulator Build → Run workflow**. The workflow generates the upstream Xcode project and compiles the `debug_sim_arm64` iOS Simulator target on a macOS runner. It is a compile check only: it does not log in to Telegram, create an IPA, or test installation on an iPhone.

## Upstream and licensing

- Official source: https://github.com/TelegramMessenger/Telegram-iOS
- Follow the upstream repository's compilation guidance and security requirements.
- Preserve copyright and license notices. Publish corresponding source code and comply with the applicable GPL license when distributing modified builds.
- NYAGRAM is unofficial and is not affiliated with Telegram. Use NYAGRAM's own name and branding.
