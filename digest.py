import html
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

URL = ("https://export.arxiv.org/api/query?search_query=cat:cs.LG"
       "&sortBy=submittedDate&sortOrder=descending&max_results=5")
NS = {"a": "http://www.w3.org/2005/Atom"}

with urllib.request.urlopen(URL, timeout=60) as response:
    feed = ET.fromstring(response.read())

items = ""
for entry in feed.findall("a:entry", NS):
    title = " ".join(entry.findtext("a:title", "", NS).split())
    link = entry.findtext("a:id", "", NS)
    items += f'<li><a href="{html.escape(link)}">{html.escape(title)}</a></li>\n'

if not items:
    raise SystemExit("No papers found, so the old page was kept.")

today = datetime.now(timezone.utc).strftime("%d %B %Y")
page = f"""<!doctype html>
<html lang="en">
<head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Swati's Daily ML Digest</title>
<style>body{{font:1.1rem/1.6 system-ui,sans-serif;max-width:40rem;margin:auto;padding:2rem 1.25rem}}li{{margin-bottom:1rem}}</style>
</head>
<body><h1>Swati's Daily ML Digest</h1><p>Updated {today}</p>
<ol>
{items}</ol></body></html>
"""

with open("digest.html", "w", encoding="utf-8") as f:
    f.write(page)
