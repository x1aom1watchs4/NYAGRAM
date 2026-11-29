#!/usr/bin/env python3
"""Apply NYAGRAM's reviewable Mint appearance patches to the pinned Telegram source."""

from pathlib import Path

CHAT_LIST = Path("upstream/Telegram-iOS/submodules/ChatListUI/Sources/ChatListController.swift")
TAB_BAR = Path("upstream/Telegram-iOS/submodules/TelegramUI/Components/TabBarComponent/Sources/TabBarComponent.swift")

CHAT_MARKER = "// NYAGRAM: Material You Mint appearance"
CHAT_ANCHOR = """        if self.isNodeLoaded {
            self.chatListDisplayNode.updatePresentationData(self.presentationData)
        }
"""
CHAT_PATCH = """        if self.isNodeLoaded {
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

TAB_MARKER = "// NYAGRAM: Mint bottom navigation colors"
TAB_ANCHOR = """private func tabBarUnselectedItemColor(theme: PresentationTheme) -> UIColor {
    return theme.overallDarkAppearance ? .white : .black
}
"""
TAB_PATCH = """// NYAGRAM: Mint bottom navigation colors
private func tabBarUnselectedItemColor(theme: PresentationTheme) -> UIColor {
    return theme.overallDarkAppearance
        ? UIColor(red: 0.66, green: 0.82, blue: 0.76, alpha: 1.0)
        : UIColor(red: 0.28, green: 0.43, blue: 0.39, alpha: 1.0)
}

private func tabBarSelectedItemColor(theme: PresentationTheme) -> UIColor {
    return theme.overallDarkAppearance
        ? UIColor(red: 0.55, green: 0.86, blue: 0.77, alpha: 1.0)
        : UIColor(red: 0.03, green: 0.49, blue: 0.43, alpha: 1.0)
}
"""

def apply(target: Path, marker: str, anchor: str, replacement: str) -> None:
    if not target.is_file():
        raise SystemExit(f"Telegram source file not found: {target}")
    source = target.read_text(encoding="utf-8")
    if marker in source:
        print(f"Already applied: {target}")
        return
    if source.count(anchor) != 1:
        raise SystemExit(f"Expected source block not found exactly once in {target}; refusing to patch unknown upstream code.")
    target.write_text(source.replace(anchor, replacement, 1), encoding="utf-8")
    print(f"Applied NYAGRAM patch: {target}")

def main() -> None:
    apply(CHAT_LIST, CHAT_MARKER, CHAT_ANCHOR, CHAT_PATCH)
    apply(TAB_BAR, TAB_MARKER, TAB_ANCHOR, TAB_PATCH)

    tab_source = TAB_BAR.read_text(encoding="utf-8")
    selected_anchor = "component.theme.rootController.tabBar.selectedTextColor : unselectedColor"
    selected_replacement = "tabBarSelectedItemColor(theme: component.theme) : unselectedColor"
    if selected_anchor in tab_source:
        tab_source = tab_source.replace(selected_anchor, selected_replacement, 1)
    elif selected_replacement not in tab_source:
        raise SystemExit("Could not locate the selected bottom-tab icon tint expression.")

    selected_title_anchor = "(component.isSelected && component.tintSelectedItem) ? component.theme.rootController.tabBar.selectedTextColor : unselectedColor"
    selected_title_replacement = "(component.isSelected && component.tintSelectedItem) ? tabBarSelectedItemColor(theme: component.theme) : unselectedColor"
    if selected_title_anchor in tab_source:
        tab_source = tab_source.replace(selected_title_anchor, selected_title_replacement, 1)
    elif selected_title_replacement not in tab_source:
        raise SystemExit("Could not locate the selected bottom-tab title tint expression.")

    TAB_BAR.write_text(tab_source, encoding="utf-8")
    print("Applied NYAGRAM selected icon and title colors.")

if __name__ == "__main__":
    main()
