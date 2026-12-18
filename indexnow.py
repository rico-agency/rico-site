#!/usr/bin/env python3
"""Tells the search engines that follow IndexNow (Bing, Yandex, ...) which pages of the site changed.

    python3 indexnow.py dist/site          every page of the sitemap
    python3 indexnow.py dist/site --recent only the pages changed in the last two days
    python3 indexnow.py dist/site --dry-run  prints what would be sent

The key is public by design: site.py publishes it as <key>.txt, so the engines can check that the site is ours.
Standard library only.
"""
import datetime
import json
import re
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
HOST = "rico-agent.com"
ENDPOINT = "https://api.indexnow.org/indexnow"


def pages(sitemap, recent):
    """The <loc> of each <url>, with its <lastmod>; `recent` keeps the last two days only."""
    since = datetime.date.today() - datetime.timedelta(days=2)
    urls = []
    for block in re.findall(r"<url>(.*?)</url>", sitemap, re.S):
        loc = re.search(r"<loc>(.*?)</loc>", block).group(1)
        mod = re.search(r"<lastmod>(.*?)</lastmod>", block)
        if recent and mod and datetime.date.fromisoformat(mod.group(1)) < since:
            continue
        urls.append(loc)
    return urls


def main(argv):
    out = Path(argv[0])
    key = (HERE / "indexnow.key").read_text().strip()
    urls = pages((out / "sitemap.xml").read_text(), "--recent" in argv)
    if not urls:
        print("IndexNow: no page changed, nothing to send.")
        return 0
    body = {"host": HOST, "key": key, "keyLocation": f"https://{HOST}/{key}.txt", "urlList": urls}
    if "--dry-run" in argv:
        print(f"IndexNow (dry run): {len(urls)} pages\n" + "\n".join(urls))
        return 0
    req = urllib.request.Request(ENDPOINT, json.dumps(body).encode(), {"Content-Type": "application/json; charset=utf-8"})
    with urllib.request.urlopen(req, timeout=30) as res:  # 200 or 202: received
        print(f"IndexNow: {len(urls)} pages sent, answer {res.status}.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
