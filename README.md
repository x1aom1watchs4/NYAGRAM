# NYAGRAM

An experimental Telegram iOS fork concept with a Material You-inspired Mint interface.

> **Project status:** bootstrap stage. This repository is not yet a fork and does not contain Telegram's iOS source code. Upstream integration and iOS 15 compatibility are pending verification.

## Product direction

- **Name:** NYAGRAM
- **Platform target:** iPhone 7 / iOS 15 (compatibility is a goal, not yet verified)
- **Visual language:** Material You-inspired
- **Accent palette:** Mint
- **Primary navigation:** Bottom navigation

## Planned interface

- Chats
- Contacts
- Calls
- Settings
- Light and dark appearance
- Rounded surfaces, tonal color roles, and accessible contrast

## Build status

The current GitHub Actions workflow validates project metadata only. It does **not** build an IPA yet.

The upstream Telegram iOS project uses its own build system and dependencies. Before adding an IPA workflow, we must import the upstream source, inspect its current build instructions, verify the minimum supported iOS version, and identify the correct app target and signing requirements.

## Upstream

- Telegram iOS: https://github.com/TelegramMessenger/Telegram-iOS

NYAGRAM is an unofficial community project and is not affiliated with Telegram. Preserve upstream copyright and license notices and comply with the applicable license when modifying or distributing source code.

## Development

Project design metadata lives in `config/nyagram.json`. The CI workflow checks that this file remains valid and contains the expected product settings.
