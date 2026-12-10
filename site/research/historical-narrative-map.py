"""Build a paragraph-to-source record for historical-narrative.html."""
from __future__ import annotations

import json
from pathlib import Path
from urllib.parse import urlparse

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[2]
HTML = ROOT / "book/historical-narrative.html"
OUT = ROOT / "book/research/historical-narrative-source-map.json"

soup = BeautifulSoup(HTML.read_text(encoding="utf-8"), "html.parser")
entries = []
for paragraph in soup.select('p[id^="HN"]'):
    citations = []
    for link in paragraph.find_all("a", href=True):
        href = link["href"]
        parsed = urlparse(href)
        item = {
            "label": link.get_text(" ", strip=True),
            "href": href,
            "kind": "external-link" if parsed.scheme in {"http", "https"} else "book-reading-branch",
        }
        if not parsed.scheme and not href.startswith("#"):
            relative, _, fragment = href.partition("#")
            target_path = (HTML.parent / relative).resolve()
            item["target"] = target_path.relative_to(ROOT).as_posix()
            if fragment:
                item["fragment"] = fragment
                if target_path.exists():
                    target_soup = BeautifulSoup(target_path.read_text(encoding="utf-8"), "html.parser")
                    target = target_soup.find(id=fragment)
                    if target is not None and fragment.startswith("s-"):
                        item["kind"] = "portrait-source-record"
                        item["source_record_text"] = target.get_text(" ", strip=True)
                    elif target is not None:
                        item["kind"] = "portrait-context-or-claim"
        citations.append(item)
    entries.append({
        "paragraph_id": paragraph.get("id"),
        "claim_text": paragraph.get_text(" ", strip=True),
        "citations": citations,
        "status": "drafted; independent historical review pending",
    })

payload = {
    "title": "Quantum physics was made in arguments, laboratories, and lives",
    "artifact": "book/historical-narrative.html",
    "scope": "Continuous documentary narrative from 1900 through the formation of the post-1973 particle-physics framework, organized into 1900–1924, 1925–1935, war and exile, and postwar symmetry/particle eras.",
    "evidence_policy": "Source-record text is copied from the cited reviewed portrait's own source list to preserve the original paper/correspondence metadata and its declared access limit. This narrative author does not claim to have independently reread or visually reinspected every item. A context link is not a primary-source citation. Chapter links are navigation branches, not source evidence.",
    "unresolved_boundaries": [
        "No claim of exhaustive corpus coverage for any scientist or of a complete archive survey.",
        "The narrative does not independently rederive the physics; mathematical proof obligations remain in the linked reviewed or review-queued chapters.",
        "Priority, influence, private motive and relationship claims stay at the strength supported by the linked contemporary document or attributed retrospective.",
        "Later discoveries and open problems beyond the narrative's organizing endpoint remain for the book's chapters and future historical synthesis."
    ],
    "paragraphs": entries,
}
OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"wrote {len(entries)} claim entries to {OUT.relative_to(ROOT)}")
