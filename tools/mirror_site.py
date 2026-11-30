"""Download the published Intent page and its assets into site-local/.

Usage:  python tools/mirror_site.py
Run it again after re-publishing in Framer to refresh the local copy.
"""

import sys
import urllib.error
import urllib.parse

from framer_local import PAGES, ROOT, SITE, discover, fetch, local_path_for, rewrite, save_asset


def main() -> int:
    ROOT.mkdir(parents=True, exist_ok=True)
    queue, seen, failed = [], set(), []

    for page in PAGES:
        html = fetch(SITE + page).decode("utf-8", errors="replace")
        (ROOT / (page.strip("/") + ".html")).write_text(rewrite(html), encoding="utf-8")
        queue += sorted(discover(SITE + page, html))
        print(f"page  {page}")

    while queue:
        url = queue.pop()
        key = urllib.parse.urlsplit(url)._replace(query="", fragment="").geturl()
        if key in seen:
            continue
        seen.add(key)
        if local_path_for(key).exists():
            continue
        try:
            _, text = save_asset(key)
        except (urllib.error.URLError, TimeoutError) as err:
            failed.append((key, str(err)))
            continue
        if text:
            queue += [u for u in discover(key, text) if u not in seen]

    print(f"assets downloaded: {len(seen) - len(failed)}, failed: {len(failed)}")
    for url, err in failed[:20]:
        print(f"  failed {url}: {err}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
