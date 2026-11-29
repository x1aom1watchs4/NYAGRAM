#!/usr/bin/env python3
"""Apply NYAGRAM's small, reviewable UIKit accent patch to the pinned Telegram source."""

from pathlib import Path

TARGET = Path("upstream/Telegram-iOS/submodules/ChatListUI/Sources/ChatListController.swift")
MARKER = "// NYAGRAM: Material You Mint appearance"

ANCHOR = """        if self.isNodeLoaded {
            self.chatListDisplayNode.updatePresentationData(self.presentationData)
        }
"""

PATCHED = """        if self.isNodeLoaded {
            // NYAGRAM: Material You Mint appearance
            let nyagramAccent = UIColor { traits in
                traits.userInterfaceStyle == .dark
                    ? UIColor(red: 0.55, green: 0.86, blue: 0.77, alpha: 1.0)
                    : UIColor(red: 0.03, green: 0.49, blue: 0.43, alpha: 1.0)
            }
            let nyagramBackground = UIColor { traits in
                traits.userInterfaceStyle == .dark
                    ? UIColor(red: 0.06, green: 0.12, blue: 0.10, alpha: 1.0)
                    : UIColor(red: 0.96, green: 0.98, blue: 0.97, alpha: 1.0)
            }
            self.view.tintColor = nyagramAccent
            self.view.backgroundColor = nyagramBackground
            self.chatListDisplayNode.view.tintColor = nyagramAccent
            self.chatListDisplayNode.view.backgroundColor = nyagramBackground
            self.tabBarController?.tabBar.tintColor = nyagramAccent
            self.chatListDisplayNode.updatePresentationData(self.presentationData)
        }
"""

def main() -> None:
    if not TARGET.is_file():
        raise SystemExit(f"Telegram source file not found: {TARGET}")
    source = TARGET.read_text(encoding="utf-8")
    if MARKER in source:
        print("NYAGRAM Mint appearance is already applied.")
        return
    if source.count(ANCHOR) != 1:
        raise SystemExit("Could not locate the expected ChatListController theme-update block; refusing to patch an unknown upstream layout.")
    TARGET.write_text(source.replace(ANCHOR, PATCHED, 1), encoding="utf-8")
    print(f"Applied NYAGRAM Mint appearance to {TARGET}")

if __name__ == "__main__":
    main()
