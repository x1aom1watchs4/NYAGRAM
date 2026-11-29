import UIKit

/// NYAGRAM's Material You-inspired Mint color roles.
/// Kept in a separate namespace so the upstream Telegram code remains easy to rebase.
enum NYAGRAMPalette {
    static let primary = UIColor { traits in
        traits.userInterfaceStyle == .dark
            ? UIColor(red: 0.55, green: 0.86, blue: 0.77, alpha: 1.0)
            : UIColor(red: 0.03, green: 0.49, blue: 0.43, alpha: 1.0)
    }

    static let onPrimary = UIColor { traits in
        traits.userInterfaceStyle == .dark
            ? UIColor(red: 0.04, green: 0.19, blue: 0.16, alpha: 1.0)
            : UIColor.white
    }

    static let secondary = UIColor { traits in
        traits.userInterfaceStyle == .dark
            ? UIColor(red: 0.31, green: 0.53, blue: 0.47, alpha: 1.0)
            : UIColor(red: 0.66, green: 0.86, blue: 0.81, alpha: 1.0)
    }

    static let background = UIColor { traits in
        traits.userInterfaceStyle == .dark
            ? UIColor(red: 0.06, green: 0.12, blue: 0.10, alpha: 1.0)
            : UIColor(red: 0.96, green: 0.98, blue: 0.97, alpha: 1.0)
    }

    static let surface = UIColor { traits in
        traits.userInterfaceStyle == .dark
            ? UIColor(red: 0.09, green: 0.16, blue: 0.14, alpha: 1.0)
            : UIColor.white
    }

    static let outline = UIColor { traits in
        traits.userInterfaceStyle == .dark
            ? UIColor(red: 0.35, green: 0.45, blue: 0.41, alpha: 1.0)
            : UIColor(red: 0.78, green: 0.84, blue: 0.81, alpha: 1.0)
    }
}
