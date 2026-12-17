"""Windows-App fuer das Nachschlagewerk.

Oeffnet die eingebettete HTML-Datei in einem eigenen Fenster (Microsoft Edge WebView2,
bei Windows 10/11 vorhanden). Fehlt WebView2, wird die Seite im Standardbrowser geoeffnet.
Die Seite schaut beim Start auf GitHub nach, ob es eine neuere Version gibt, und zeigt dann oben einen Hinweis.
"""
import os
import shutil
import sys
import tempfile
import webbrowser

REPO = "StevenMatzinger93/tks-nachschlagewerk"
HTML_NAME = "TKS_Nachschlagewerk.html"
TITEL = "TKS Nachschlagewerk"


def resource(name):
    base = getattr(sys, "_MEIPASS", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dist"))
    return os.path.join(base, name)


def version():
    try:
        return open(resource("version.txt"), encoding="utf-8").read().strip()
    except OSError:
        return "0.0.0"


class Api:
    def download_oeffnen(self):
        webbrowser.open(f"https://github.com/{REPO}/releases/latest")

    def repo_oeffnen(self):
        webbrowser.open(f"https://github.com/{REPO}")


def im_browser_oeffnen(html):
    ziel = os.path.join(tempfile.gettempdir(), HTML_NAME)
    shutil.copyfile(html, ziel)
    webbrowser.open("file:///" + ziel.replace("\\", "/"))


def versionierte_seite(html, eigene):
    ziel = os.path.join(os.path.dirname(html), f"{HTML_NAME[:-5]}_v{eigene}.html")
    if os.path.exists(ziel) or not os.path.exists(html):
        return ziel
    try:
        os.replace(html, ziel)          # im entpackten Ordner der exe: sofort, ohne Kopie
    except OSError:
        try:
            shutil.copyfile(html, ziel)
        except OSError:
            return html
    return ziel


def main():
    html = resource(HTML_NAME)
    eigene = version()
    if "--selftest" in sys.argv:
        ok = os.path.exists(html) and os.path.getsize(html) > 1_000_000
        if ok:
            seite = versionierte_seite(html, eigene)
            ok = os.path.getsize(seite) > 1_000_000 and seite.endswith(f"_v{eigene}.html")
            html = seite
        print(f"{TITEL} v{eigene}: HTML {'OK' if ok else 'FEHLT'} ({os.path.getsize(html) if ok else 0} Bytes)")
        sys.exit(0 if ok else 1)
    if "--browser" in sys.argv:
        im_browser_oeffnen(html)
        return
    try:
        import webview

        # Eigener Dateiname pro Version: WebView2 speichert Seiten zwischen (pywebview nutzt immer
        # denselben lokalen Port). Mit gleichem Namen zeigte eine neue exe sonst den alten Inhalt.
        seite = versionierte_seite(html, eigene)
        window = webview.create_window(
            f"{TITEL} – v{eigene}", url=seite, js_api=Api(), width=1400, height=900, min_size=(900, 600)
        )
        # Der Hinweis auf neue Versionen kommt seit v1.4.0 aus der HTML-Seite selbst (funktioniert auch im Browser).
        webview.start(gui="edgechromium", private_mode=False)
    except Exception:
        im_browser_oeffnen(html)


if __name__ == "__main__":
    main()
