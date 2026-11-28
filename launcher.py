#!/usr/bin/python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Desktop window for the bundled Sarkar Setu directory."""
import json
import sys
from html import escape
from pathlib import Path

from PySide6.QtCore import QSettings, QTimer, QUrl, Signal, Qt
from PySide6.QtGui import QDesktopServices, QIcon, QKeySequence, QShortcut
from PySide6.QtWidgets import (
    QApplication, QDialog, QDialogButtonBox, QLabel, QMainWindow, QStackedWidget, QTabWidget, QTextBrowser, QVBoxLayout,
)
from PySide6.QtWebEngineCore import (
    QWebEnginePage, QWebEngineScript, QWebEngineSettings, QWebEngineUrlRequestInterceptor,
)
from PySide6.QtWebEngineWidgets import QWebEngineView

ASSETS = Path(__file__).resolve().parent / 'assets'
DIRECTORY = QUrl.fromLocalFile(str(ASSETS / 'sarkar-setu.html'))
SUPPORT_LOCALES = json.loads((ASSETS.parent / 'support-locales.json').read_text(encoding='utf-8'))
LOCALES = frozenset(json.loads((ASSETS.parent / 'target-locales.json').read_text(encoding='utf-8')))


SUPPORT_HOST = 'support.sarkar-setu.invalid'


def open_external_url(url):
    if (url.isValid() and url.scheme() == 'https' and url.host()
            and url.host() != SUPPORT_HOST and not url.userInfo()):
        QDesktopServices.openUrl(url)


class DirectoryRequests(QWebEngineUrlRequestInterceptor):
    def interceptRequest(self, info):
        # Site links are handed to the browser before WebEngine loads them.
        if info.requestUrl() != DIRECTORY:
            info.block(True)


class DirectoryPage(QWebEnginePage):
    support_requested = Signal(str)
    language_changed = Signal(str)

    def acceptNavigationRequest(self, url, navigation_type, is_main_frame):
        if not is_main_frame:
            return False
        if url == DIRECTORY:
            return True
        if url.host() == SUPPORT_HOST:
            if url.path().startswith('/language/'):
                locale = url.path().removeprefix('/language/')
                if locale in LOCALES:
                    self.language_changed.emit(locale)
                return False
            section = url.path().removeprefix('/')
            if (navigation_type == QWebEnginePage.NavigationType.NavigationTypeLinkClicked
                    and section in SUPPORT):
                self.support_requested.emit(section)
            return False
        if navigation_type == QWebEnginePage.NavigationType.NavigationTypeLinkClicked:
            open_external_url(url)
        return False


SUPPORT = {
    "guide": ("User Guide", "Find and open a public service", """
        <h3>Search by name or task</h3>
        <p>Try <b>passport</b>, <b>पासपोर्ट</b>, or part of a website address.
        Press Enter or select the magnifying glass to search the directory.
        Clear the field to see the current category again.</p>
        <h3>Browse by category</h3>
        <p>Choose Identity, Health, States/UTs, or another category.
        Select All to return to the complete directory.</p>
        <h3>Open a service</h3>
        <p>Read the address shown on the card, then select the card to open it
        in your default browser. The directory works offline, and the linked
        websites require internet access.</p>
    """),
    "disclaimer": ("Disclaimer", "Directory information and external services", """
        <h3>Independent project</h3>
        <p>Sarkar Setu is maintained by JatayuOS. It is independent of the
        Government of India and the organisations listed in the directory.</p>
        <h3>Check service details on the provider’s site</h3>
        <p>Addresses, eligibility rules, fees, and availability can change.
        Confirm the destination and current requirements in your browser.</p>
        <h3>Where personal information goes</h3>
        <p>Sign-ins, OTPs, payments, and document uploads are handled on the
        provider’s website. Check the address before entering personal information.</p>
    """),
    "about": ("About Sarkar Setu", "Government services directory for JatayuOS", """
        <h3>Sarkar Setu</h3>
        <p><b>Version</b> &nbsp; {version}<br>
        <b>Creator</b> &nbsp; Anup Kumar Yadav<br>
        <b>Licence</b> &nbsp; GPL-3.0-or-later</p>
        <h3>About the directory</h3>
        <p>Browse public service links from central, state, and union territory
        providers in one desktop directory.</p>
        <p><a href="https://jatayuos.in/">Visit the JatayuOS website ↗</a></p>
    """),
    "licence": ("Licence and Artwork Credits", "Software terms and icon attribution", ""),
}


def make_reader(parent, content, *, plain=False):
    reader = QTextBrowser(parent)
    reader.setOpenLinks(False)
    reader.anchorClicked.connect(open_external_url)
    reader.setFrameShape(QTextBrowser.Shape.NoFrame)
    reader.document().setDocumentMargin(16)
    font = reader.font()
    font.setPointSize(11)
    reader.setFont(font)
    reader.document().setDefaultFont(font)
    if plain:
        reader.setPlainText(content)
    else:
        reader.setHtml(content)
    return reader


def show_support(window, section, preferences):
    locale = preferences.value("language", "en", type=str)
    translations = SUPPORT_LOCALES.get(locale, {})
    labels = translations.get("labels", {})
    title, subtitle, content = translations.get(section, SUPPORT[section])
    dialog = QDialog(window)
    dialog.setWindowTitle(title)
    if locale in {"ks-Arab", "sd-Arab", "ur"}:
        dialog.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
    dialog.resize(650, 490)
    layout = QVBoxLayout(dialog)
    layout.setContentsMargins(20, 20, 20, 16)
    layout.setSpacing(12)
    banner = QLabel(f"<div style='font-size:22pt;font-weight:700'>{escape(title)}</div>"
                    f"<div style='font-size:11pt'>{escape(subtitle)}</div>", dialog)
    banner.setWordWrap(True)
    banner.setStyleSheet("QLabel { background: #1a1a2e; color: #fff; "
                         "border-left: 5px solid #ff9933; border-radius: 10px; padding: 16px; }")
    layout.addWidget(banner)
    if section == "licence":
        tabs = QTabWidget(dialog)
        summary = """
            <h3>Software</h3><p>Sarkar Setu is distributed under the GNU General
            Public License, version 3 or later. The full text is in the GPL tab.</p>
            <h3>Artwork</h3><p>The application icon is retained from the
            JatayuOS Project. The artwork notice describes the upstream terms
            and the JatayuOS branding exclusions.</p>
        """
        tabs.addTab(make_reader(tabs, translations.get("summary", summary)), labels.get("Overview", "Overview"))
        for label, filename in (("GPL text", "LICENSE"),
                                ("Artwork notice", "UPSTREAM-ARTWORK-NOTICE.md")):
            text = (ASSETS.parent / filename).read_text(encoding="utf-8")
            tabs.addTab(make_reader(tabs, text, plain=True), labels.get(label, label))
        layout.addWidget(tabs)
    else:
        if section == "about":
            version_file = ASSETS.parent / "version.txt"
            version = version_file.read_text(encoding="utf-8").strip() if version_file.is_file() else labels.get("Development", "Development")
            content = content.format(version=escape(version))
        layout.addWidget(make_reader(dialog, content), 1)
    buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Close, dialog)
    buttons.button(QDialogButtonBox.StandardButton.Close).setText(labels.get("Close", "Close"))
    buttons.rejected.connect(dialog.reject)
    layout.addWidget(buttons)
    dialog.exec()
    dialog.deleteLater()


def main():
    app = QApplication(sys.argv)
    app.setApplicationName('Sarkar Setu')
    app.setDesktopFileName('org.jatayu.sarkar-setu')
    window = QMainWindow()
    window.setWindowTitle('Sarkar Setu · JatayuOS')
    window.setWindowIcon(QIcon(str(ASSETS / 'sarkar-setu.svg')))
    preferences = QSettings("JatayuOS", "SarkarSetu")
    locale = preferences.value("language", "en", type=str)
    translations = SUPPORT_LOCALES.get(locale, {}).get("labels", {})
    stack = QStackedWidget(window)
    loading = QLabel("Sarkar Setu\n" + translations.get("Opening the directory…", "Opening the directory…"), stack)
    loading.setTextFormat(Qt.TextFormat.PlainText)
    loading.setAlignment(Qt.AlignmentFlag.AlignCenter)
    loading.setStyleSheet("background: #1a1a2e; color: white; font-size: 18pt; padding: 20px;")
    stack.addWidget(loading)
    window.setCentralWidget(stack)
    window.resize(1180, 780)
    window.setMinimumSize(760, 520)
    window.show()
    QTimer.singleShot(0, lambda: load_directory(window, stack, loading, preferences, translations))
    return app.exec()


def load_directory(window, stack, loading, preferences, translations):
    view = QWebEngineView(stack)
    page = DirectoryPage(view)
    profile = page.profile()
    profile.setUrlRequestInterceptor(DirectoryRequests(profile))
    page.language_changed.connect(lambda locale: preferences.setValue("language", locale))

    locale = preferences.value("language", "en", type=str)
    if locale not in LOCALES:
        locale = "en"
    initial_language = QWebEngineScript()
    initial_language.setInjectionPoint(QWebEngineScript.InjectionPoint.DocumentCreation)
    initial_language.setWorldId(QWebEngineScript.ScriptWorldId.MainWorld)
    initial_language.setSourceCode(f"window.initialSetuLanguage = {json.dumps(locale)};")
    page.scripts().insert(initial_language)

    def finish_loading(loaded):
        if loaded:
            stack.setCurrentWidget(view)
        else:
            message = "Could not open the directory. Close the window and try again."
            loading.setText("Sarkar Setu\n" + translations.get(message, message))

    view.loadFinished.connect(finish_loading)
    page.support_requested.connect(lambda section: show_support(window, section, preferences), Qt.ConnectionType.QueuedConnection)
    view.setPage(page)
    settings = view.settings()
    settings.setAttribute(QWebEngineSettings.WebAttribute.LocalContentCanAccessRemoteUrls, False)
    settings.setAttribute(QWebEngineSettings.WebAttribute.LocalContentCanAccessFileUrls, False)
    settings.setAttribute(QWebEngineSettings.WebAttribute.JavascriptCanOpenWindows, False)
    settings.setAttribute(QWebEngineSettings.WebAttribute.DnsPrefetchEnabled, False)
    settings.setUnknownUrlSchemePolicy(
        QWebEngineSettings.UnknownUrlSchemePolicy.DisallowUnknownUrlSchemes
    )
    stack.addWidget(view)
    guide_shortcut = QShortcut(QKeySequence("F1"), window)
    guide_shortcut.activated.connect(lambda: show_support(window, "guide", preferences))
    view.load(DIRECTORY)


if __name__ == '__main__':
    raise SystemExit(main())
