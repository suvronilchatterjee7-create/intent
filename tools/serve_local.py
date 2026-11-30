"""Serve the local copy of the Intent site on http://localhost:8080.

Usage:  python tools/serve_local.py [port]
Run tools/mirror_site.py first. Assets the page requests that were not downloaded yet
are fetched once from Framer's CDN and cached in site-local/_ext/.
"""

import mimetypes
import sys
import urllib.error
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from framer_local import ASSET_HOSTS, EXT_DIR, PAGES, ROOT, local_path_for, save_asset

mimetypes.add_type("text/javascript", ".mjs")
mimetypes.add_type("font/woff2", ".woff2")


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_GET(self):
        path = self.path.split("?", 1)[0].split("#", 1)[0]
        if path in ("/", "/index.html"):
            self.send_response(302)
            self.send_header("Location", PAGES[0])
            self.end_headers()
            return
        if path in PAGES:
            self.path = path + ".html"
        elif path.startswith("/_ext/"):
            host = path.split("/")[2]
            if host in ASSET_HOSTS:
                url = "https://" + path[len("/_ext/"):]
                if not local_path_for(url).exists():
                    try:
                        save_asset(url)
                        self.log_message("cached %s", url)
                    except (urllib.error.URLError, TimeoutError) as err:
                        self.send_error(502, f"Could not fetch {url}: {err}")
                        return
            self.path = path
        return super().do_GET()


def main() -> None:
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
    if not (ROOT / (PAGES[0].strip("/") + ".html")).exists():
        sys.exit("site-local/ is empty: run  python tools/mirror_site.py  first.")
    EXT_DIR.mkdir(parents=True, exist_ok=True)
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"Intent local copy: http://localhost:{port}{PAGES[0]}  (Ctrl+C to stop)")
    server.serve_forever()


if __name__ == "__main__":
    main()
