"""Build a static, Vercel-ready copy of the Intent site into dist-vercel/.

Usage:  python tools/mirror_site.py      (refresh site-local/ first)
        python tools/build_vercel.py
        cd dist-vercel && vercel deploy --prod

The copy is the mirrored page plus its assets. vercel.json adds a fallback: any asset
under /_ext/<host>/ that was not downloaded is fetched from the original CDN, so lazily
loaded images and modules still work.
"""

import json
import shutil
import sys

from framer_local import ASSET_HOSTS, PAGES, ROOT, page_file

DIST = ROOT.parent / "dist-vercel"


def main() -> int:
    if not page_file(PAGES[0]).exists():
        sys.exit("site-local/ is empty: run  python tools/mirror_site.py  first.")
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(ROOT, DIST)

    config = {
        "$schema": "https://openapi.vercel.sh/vercel.json",
        "cleanUrls": True,
        "trailingSlash": False,
        # Static files win; these rewrites only apply when a file was not mirrored.
        "rewrites": [
            {"source": "/_ext/%s/:path*" % host, "destination": "https://%s/:path*" % host}
            for host in ASSET_HOSTS
        ],
        "headers": [
            {
                "source": "/_ext/(.*)",
                "headers": [{"key": "Cache-Control", "value": "public, max-age=31536000, immutable"}],
            },
            {
                "source": "/(.*).mjs",
                "headers": [{"key": "Content-Type", "value": "text/javascript; charset=utf-8"}],
            },
        ],
    }
    (DIST / "vercel.json").write_text(json.dumps(config, indent=2), encoding="utf-8")

    files = sum(1 for p in DIST.rglob("*") if p.is_file())
    size = sum(p.stat().st_size for p in DIST.rglob("*") if p.is_file()) / 1e6
    print(f"dist-vercel/ ready: {files} files, {size:.1f} MB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
