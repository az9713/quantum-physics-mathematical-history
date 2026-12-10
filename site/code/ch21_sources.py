"""Acquire public C21 original-source leads, save access results and page text.

No claim of original-page inspection is made by a successful download.
Only the C21-prefixed research files are written.
"""
from pathlib import Path
import hashlib
import json
import shutil
import warnings
from urllib.parse import urlsplit, urlunsplit

import fitz
import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research"
session = requests.Session()
session.headers["User-Agent"] = "Mozilla/5.0"
records = {
    "anderson1936": "https://authors.library.caltech.edu/records/kdeta-qmz63",
    "neddermeyer1937": "https://authors.library.caltech.edu/records/45wxv-rfz74",
    "anderson1932-energies": "https://authors.library.caltech.edu/records/44qws-yk633",
    "anderson1933-followup": "https://authors.library.caltech.edu/records/y7bw6-vtt26",
}
leads = {
    "anderson1932": [
        "http://hep.ucsb.edu/courses/ph225a/andersonscience.pdf",
        "https://hep.ucsb.edu/courses/ph225a/andersonscience.pdf",
        "https://articles.adsabs.harvard.edu/pdf/1932Sci....76..238A",
        "https://www.science.org/doi/pdf/10.1126/science.76.1967.238"],
    "neddermeyer1937": [
        "https://web.ihep.su/dbserv/compas/src/neddermeyer37/eng.pdf",
        "https://journals.aps.org/pr/pdf/10.1103/PhysRev.51.884"],
    "street1937": [
        "https://kirkmcd.princeton.edu/examples/QED/street_pr_52_1003_37.pdf",
        "https://harvest.aps.org/v2/journals/articles/10.1103/PhysRev.52.1003/fulltext",
        "https://web.ihep.su/dbserv/compas/src/street37b/eng.pdf",
        "https://journals.aps.org/pr/pdf/10.1103/PhysRev.52.1003"],
    "blackett1933": [
        "http://hep.ucsb.edu/courses/ph225a/blackettocchialini.pdf",
        "https://hep.ucsb.edu/courses/ph225a/blackettocchialini.pdf",
        "https://royalsocietypublishing.org/doi/pdf/10.1098/rspa.1933.0048"],
    "nobel1936": ["https://www.nobelprize.org/uploads/2018/06/anderson-lecture.pdf"],
    "conversi1947": [
        "https://kirkmcd.princeton.edu/examples/QED/conversi_pr_71_209_47.pdf"],
    "lattes1947": [
        "https://kirkmcd.princeton.edu/examples/QED/lattes_nature_159_694_47.pdf"],
}
report = []
old_log = OUT / "ch21-source-access.json"
previous = json.loads(old_log.read_text(encoding="utf-8")) if old_log.exists() else []
failed = {r["url"]: r for r in previous
          if "url" in r and r.get("status", 0) != 200
          and "kirkmcd.princeton.edu" not in r["url"]}
for name, record in records.items():
    try:
        response = session.get(record, timeout=35)
        soup = BeautifulSoup(response.text, "html.parser")
        urls = [requests.compat.urljoin(record, a["href"])
                for a in soup.select("a[href]")
                if ".pdf" in a["href"] and "/files/" in a["href"]]
        leads[name] = list(dict.fromkeys(urls))
        report.append({"record": record, "status": response.status_code,
                       "pdf_leads": leads[name]})
    except requests.RequestException as exc:
        report.append({"record": record, "error": str(exc)})
existing = ROOT / "sources/primary/ch20_anderson1933.pdf"
if existing.exists():
    shutil.copyfile(existing, OUT / "ch21-anderson1933.pdf")
    report.append({"name": "anderson1933", "copied_existing": str(existing),
                   "origin": "https://authors.library.caltech.edu/records/3cqmp-9q965"})
for name, urls in leads.items():
    target = OUT / f"ch21-{name}.pdf"
    if target.exists():
        continue
    for url in urls:
        if url in failed:
            report.append(dict(failed[url], cached_failure=True))
            continue
        item = {"name": name, "url": url}
        try:
            verify_tls = "kirkmcd.princeton.edu" not in url
            item["tls_certificate_verified"] = verify_tls
            # Public historical-document mirror only; identity is checked in images.
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                response = session.get(url, timeout=15, verify=verify_tls)
            parts = urlsplit(response.url)
            clean_url = urlunsplit((parts.scheme, parts.netloc, parts.path, "", ""))
            item.update(status=response.status_code, bytes=len(response.content),
                        final_url=clean_url)
            if response.ok and response.content.startswith(b"%PDF"):
                target.write_bytes(response.content)
                item["saved"] = str(target)
                report.append(item)
                break
        except requests.RequestException as exc:
            item["error"] = str(exc)
        report.append(item)
for path in sorted(OUT.glob("ch21-*.pdf")):
    doc = fitz.open(path)
    (OUT / f"{path.stem}.txt").write_text("\n\n".join(
        f"PDF PAGE {i+1}\n{page.get_text()}" for i, page in enumerate(doc)),
        encoding="utf-8")
    report.append({"file": str(path), "pages": len(doc),
                   "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
(OUT / "ch21-source-access.json").write_text(
    json.dumps(report, indent=2), encoding="utf-8")
print(json.dumps(report, indent=2))
