import UIKit
import WebKit

@main
final class AppDelegate: UIResponder, UIApplicationDelegate {
    var window: UIWindow?

    func application(
        _ application: UIApplication,
        didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?
    ) -> Bool {
        let window = UIWindow(frame: UIScreen.main.bounds)
        let controller = NYAGRAMViewController()
        window.rootViewController = controller
        window.makeKeyAndVisible()
        self.window = window
        return true
    }
}

final class NYAGRAMViewController: UIViewController, WKNavigationDelegate {
    private var webView: WKWebView!
    private let progress = UIProgressView(progressViewStyle: .bar)

    override func viewDidLoad() {
        super.viewDidLoad()
        view.backgroundColor = UIColor(red: 0.95, green: 0.98, blue: 0.96, alpha: 1)

        let configuration = WKWebViewConfiguration()
        webView = WKWebView(frame: .zero, configuration: configuration)
        webView.navigationDelegate = self
        webView.translatesAutoresizingMaskIntoConstraints = false
        webView.isOpaque = false
        webView.backgroundColor = view.backgroundColor
        webView.scrollView.contentInsetAdjustmentBehavior = .never

        progress.translatesAutoresizingMaskIntoConstraints = false
        progress.tintColor = UIColor(red: 0.14, green: 0.55, blue: 0.41, alpha: 1)
        progress.trackTintColor = .clear
        view.addSubview(webView)
        view.addSubview(progress)

        NSLayoutConstraint.activate([
            progress.topAnchor.constraint(equalTo: view.safeAreaLayoutGuide.topAnchor),
            progress.leadingAnchor.constraint(equalTo: view.leadingAnchor),
            progress.trailingAnchor.constraint(equalTo: view.trailingAnchor),
            webView.topAnchor.constraint(equalTo: progress.bottomAnchor),
            webView.leadingAnchor.constraint(equalTo: view.leadingAnchor),
            webView.trailingAnchor.constraint(equalTo: view.trailingAnchor),
            webView.bottomAnchor.constraint(equalTo: view.bottomAnchor)
        ])

        webView.addObserver(self, forKeyPath: "estimatedProgress", options: .new, context: nil)
        loadDemo()
    }

    deinit {
        webView?.removeObserver(self, forKeyPath: "estimatedProgress")
    }

    override func observeValue(forKeyPath keyPath: String?, of object: Any?,
                               change: [NSKeyValueChangeKey: Any]?, context: UnsafeMutableRawPointer?) {
        guard keyPath == "estimatedProgress" else { return }
        progress.progress = Float(webView.estimatedProgress)
        progress.isHidden = webView.estimatedProgress >= 1
    }

    private func loadDemo() {
        guard let url = URL(string: "https://x1aom1watchs4.github.io/NYAGRAM/") else { return }
        webView.load(URLRequest(url: url, cachePolicy: .reloadIgnoringLocalCacheData,
                                timeoutInterval: 30))
    }

    func webView(_ webView: WKWebView, didFail navigation: WKNavigation!, withError error: Error) {
        showOfflineMessage()
    }

    func webView(_ webView: WKWebView, didFailProvisionalNavigation navigation: WKNavigation!,
                 withError error: Error) {
        showOfflineMessage()
    }

    private func showOfflineMessage() {
        let html = """
        <!doctype html><html lang="ru"><meta name="viewport" content="width=device-width,initial-scale=1">
        <body style="font:17px -apple-system;padding:32px;color:#17231f;background:#f3f8f5">
        <h2>NYAGRAM</h2><p>Не удалось загрузить демо. Проверь подключение к интернету и попробуй снова.</p>
        <button onclick="location.reload()" style="padding:12px 18px;border:0;border-radius:12px;background:#bcebd5">Повторить</button>
        </body></html>
        """
        webView.loadHTMLString(html, baseURL: nil)
    }
}
