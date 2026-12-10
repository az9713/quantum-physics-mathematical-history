"""Independent QA for the new scientist relationship atlas.

Authorized route: ordinary Playwright CLI (`playwright.sync_api`), matching
book/research/root-reader-check.py. Do not use CUA file URLs, serve chapter
previews, or navigate to C43/C44/C46. The atlas is a separate new artifact.

Planned full interaction matrix once book/scientist-relationships.html exists:
- 1440x1000 and 390x844: document/SVG overflow, readable text, SVG labels,
  page errors, failed local resources, screenshot each viewport.
- Keyboard: tab to view controls and SVG nodes/edges; activate node and edge,
  verify selected state and evidence panel; Escape/clear behavior if present.
- Views/tabs: network, chronology, evidence; check each selection and pane.
- Search plus scientist selection, relation type, time period, and context
  filters; verify resulting graph/count and no stale selected detail.
- Focus selected scientist, reset filters/view, guided tours start/next/exit.
- Open an actual sourced edge and verify source title, locator, source kind,
  claim description and source link shown in its evidence panel.
- Download current SVG/CSV/JSON and parse contents against the verified dataset.
- Print media: verify a tabular relationship/source view exists and print page
  text remains legible. Save PDF and page screenshots under atlas-ui-*.
- Static-only data checks: unique stable node/edge IDs, all edge endpoints,
  valid chronology, required bibliography fields/URLs, distinct Carl/Philip
  Anderson names/IDs, and existence of local chapter/portrait targets. Chapter
  targets are path-checked only; never preview them.

The current run records data/static readiness. UI tests activate automatically
when the root-owned atlas HTML is present; no author HTML/data files are edited.
"""
from __future__ import annotations
import csv, hashlib, json, re, sys, traceback
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

BOOK = Path(__file__).resolve().parents[1]
DATA_PATH = BOOK / "research" / "relationship-atlas-verified-edges.json"
HTML_PATH = BOOK / "scientist-relationships.html"
OUT_PATH = BOOK / "research" / "relationship-atlas-ui-check.json"


def sha(path: Path) -> str | None:
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else None


def static_audit() -> dict:
    d = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    nodes, edges = d.get("nodes", []), d.get("edges", [])
    node_ids = [n.get("id") for n in nodes]
    edge_ids = [e.get("id") for e in edges]
    checks: dict[str, object] = {}
    checks["dataset_counts_match"] = (
        d.get("coverage", {}).get("node_count") == len(nodes)
        and d.get("coverage", {}).get("edge_count") == len(edges)
    )
    checks["unique_node_ids"] = len(node_ids) == len(set(node_ids))
    checks["unique_edge_ids"] = len(edge_ids) == len(set(edge_ids))
    idset = set(node_ids)
    bad_edges = [e.get("id") for e in edges if e.get("source") not in idset or e.get("target") not in idset]
    checks["edge_endpoints_exist"] = not bad_edges
    bad_years = [e.get("id") for e in edges if e.get("year_end") is not None and e.get("year_start") is not None and e["year_end"] < e["year_start"]]
    checks["chronology_ranges_valid"] = not bad_years
    bad_evidence = []
    bad_urls = []
    for e in edges:
        evs = e.get("evidence") or []
        if not evs:
            bad_evidence.append(e.get("id"))
        for ev in evs:
            if not all(ev.get(k) for k in ("title", "url", "locator", "source_kind")):
                bad_evidence.append(e.get("id"))
            if urlsplit(ev.get("url", "")).scheme not in {"https", "http"}:
                bad_urls.append((e.get("id"), ev.get("url")))
    checks["bibliography_fields_complete"] = not bad_evidence
    checks["bibliography_urls_http"] = not bad_urls
    anderson = {n.get("id"): n.get("name") for n in nodes if n.get("id") in {"carl-anderson", "philip-anderson"}}
    checks["andersons_unambiguous"] = anderson == {
        "carl-anderson": "Carl David Anderson",
        "philip-anderson": "Philip W. Anderson",
    }
    local_targets = []
    for n in nodes:
        local_targets.extend((n.get("chapter_links") or []))
        if n.get("portrait_link"):
            local_targets.append(n["portrait_link"])
    for e in edges:
        local_targets.extend(e.get("chapter_links") or [])
    missing_targets = sorted({t for t in local_targets if not (BOOK / t).is_file()})
    checks["chapter_portrait_paths_exist"] = not missing_targets
    checks["replacement_characters_absent"] = "\ufffd" not in DATA_PATH.read_text(encoding="utf-8")
    return {
        "dataset": str(DATA_PATH.relative_to(BOOK)),
        "dataset_sha256": sha(DATA_PATH),
        "schema_version": d.get("schema_version"),
        "scope": d.get("scope"),
        "node_count": len(nodes),
        "edge_count": len(edges),
        "node_group_counts": dict(Counter(n.get("group") for n in nodes)),
        "static_checks": checks,
        "findings": {
            "bad_edge_endpoints": bad_edges,
            "bad_chronology_ranges": bad_years,
            "bad_evidence_edges": sorted(set(bad_evidence)),
            "bad_evidence_urls": bad_urls,
            "anderson_records": anderson,
            "missing_local_targets": missing_targets,
        },
    }


def run_ui(static: dict) -> dict:
    """Exercise the visible atlas without following any textbook chapter links."""
    from playwright.sync_api import TimeoutError as PlaywrightTimeout
    d = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    html_bytes = HTML_PATH.read_bytes()
    digest = hashlib.sha256(html_bytes).hexdigest()
    tag = digest[:10]
    soup = BeautifulSoup(html_bytes, "html.parser")
    ids = [el.get("id") for el in soup.select("[id]")]
    local_refs = []
    broken_refs = []
    for el in soup.select("a[href],link[href],script[src],img[src]"):
        raw = el.get("href") or el.get("src")
        u = urlsplit(raw)
        if u.scheme or u.netloc:
            continue
        target = (HTML_PATH.parent / u.path).resolve() if u.path else HTML_PATH.resolve()
        local_refs.append(raw)
        if not target.is_file():
            broken_refs.append(raw)
        # Do not inspect or preview linked chapters. Local chapter targets are
        # already path-checked in the graph dataset audit.
    tests: dict[str, object] = {"duplicate_html_ids": sorted(k for k,v in Counter(ids).items() if v>1), "broken_local_page_assets": broken_refs}
    viewports = []
    browser_errors = []
    expected_data = d
    if soup.select_one("#atlas-data") is None:
        raise AssertionError("Embedded #atlas-data JSON is missing")
    embedded = json.loads(soup.select_one("#atlas-data").string or soup.select_one("#atlas-data").get_text())
    tests["embedded_dataset_matches_verified_file"] = embedded == expected_data
    if embedded != expected_data:
        tests["embedded_dataset_hash"] = hashlib.sha256(json.dumps(embedded,ensure_ascii=False,separators=(",",":")).encode()).hexdigest()

    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for width, height, name in [(1440, 1000, "desktop"), (390, 844, "mobile")]:
            page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
            errors = []
            page.on("pageerror", lambda err, sink=errors: sink.append(str(err)))
            page.on("console", lambda msg, sink=errors: sink.append("console error: "+msg.text) if msg.type=="error" else None)
            page.goto(HTML_PATH.as_uri(), wait_until="load")
            page.locator("#network g[data-person]").first.wait_for(state="visible", timeout=15000)
            page.evaluate("document.fonts.ready")
            # A new artifact only: never click textbook/source anchors.
            initial = page.evaluate("""()=>({
              viewport:innerWidth,documentWidth:document.documentElement.scrollWidth,
              bodyWidth:document.body.scrollWidth,svgWidth:document.querySelector('#network').getBoundingClientRect().width,
              svgHeight:document.querySelector('#network').getBoundingClientRect().height,
              nodeCount:document.querySelectorAll('#network g[data-person]').length,
              edgeCount:document.querySelectorAll('#network g[data-edge]').length,
              tabs:[...document.querySelectorAll('[role=tab]')].map(x=>({name:x.textContent.trim(),selected:x.getAttribute('aria-selected')})),
              labels:[...document.querySelectorAll('#network g[data-person] text')].map(x=>{const b=x.getBBox(),r=x.getBoundingClientRect();return{text:x.textContent,b:{x:b.x,y:b.y,width:b.width,height:b.height},r:{x:r.x,y:r.y,width:r.width,height:r.height}}}),
              focusedControls:[...document.querySelectorAll('button,input,select,[role=tab]')].filter(x=>!x.getAttribute('aria-label')&&!x.labels?.length&&!x.textContent.trim()).length
            })""")
            initial["page_errors"] = errors[:]
            initial["svg_labels_inside_viewbox"] = all(
                label["b"]["x"] >= -1 and label["b"]["y"] >= -1 and
                label["b"]["x"] + label["b"]["width"] <= initial["svgWidth"] + 1 and
                label["b"]["y"] + label["b"]["height"] <= initial["svgHeight"] + 1
                for label in initial["labels"]
            )
            overlaps=[]
            for i, first in enumerate(initial["labels"]):
                a=first["r"]
                for second in initial["labels"][i+1:]:
                    b=second["r"]
                    if a["x"]<b["x"]+b["width"] and b["x"]<a["x"]+a["width"] and a["y"]<b["y"]+b["height"] and b["y"]<a["y"]+a["height"]:
                        overlaps.append([first["text"],second["text"]])
            initial["svg_label_overlap_pairs"]=overlaps
            page.screenshot(path=str(BOOK/"research"/f"atlas-ui-{tag}-{name}-top.png"), full_page=False)
            page.locator("#network").scroll_into_view_if_needed()
            page.screenshot(path=str(BOOK/"research"/f"atlas-ui-{tag}-{name}-map.png"), full_page=False)
            viewports.append({"name":name,"width":width,"height":height,"initial":initial})

            # Keep the mobile filter accordion expanded in a separate artifact.
            if width == 390:
                if not page.locator("#filter-details").evaluate("e=>e.open"):
                    page.locator(".filter-summary").click()
                page.screenshot(path=str(BOOK/"research"/f"atlas-ui-{tag}-mobile-filters.png"), full_page=False)
                tests["mobile_default_einstein_focus"] = page.locator("#inspector h2").inner_text() == "Albert Einstein" and page.locator("#focus").is_checked()
                tests["mobile_default_focus_edges_are_incident"] = all(a=="einstein" or b=="einstein" for a,b in page.evaluate("relationshipAtlas.getVisible().edges.map(e=>[e.source,e.target])"))
            else:
                # Views and table contents.
                page.get_by_role("tab", name="Chronology").click()
                tests["chronology_tab_selects_panel"] = page.locator("#tab-timeline").get_attribute("aria-selected")=="true" and not page.locator("#view-timeline").is_hidden()
                page.get_by_role("tab", name="Evidence table").click()
                tests["evidence_tab_selects_panel"] = page.locator("#tab-table").get_attribute("aria-selected")=="true" and not page.locator("#view-table").is_hidden()
                tests["evidence_rows_match_visible_edges"] = page.locator("#table-body tr").count()==page.evaluate("relationshipAtlas.getVisible().edges.length")
                page.get_by_role("tab", name="Network").click()

                type_labels=[" ".join(x.split()) for x in page.locator("#types label").all_inner_texts()]
                duplicates=sorted(label for label,count in Counter(type_labels).items() if count>1)
                tests["duplicate_relationship_type_labels"] = not duplicates
                tests["duplicate_type_label_details"] = duplicates

                # Context, type, period and search filters.
                default_count = page.evaluate("relationshipAtlas.getVisible().nodes.length")
                page.locator("#context").check()
                tests["context_filter_expands_roster"] = page.evaluate("relationshipAtlas.getVisible().nodes.length") > default_count
                page.locator("#context").uncheck()
                edge_before = page.evaluate("relationshipAtlas.getVisible().edges.length")
                type_inputs = page.locator("#types input[data-type]")
                type_count = type_inputs.count()
                if type_count:
                    type_inputs.first.uncheck()
                    tests["type_filter_reduces_or_changes_edges"] = page.evaluate("relationshipAtlas.getVisible().edges.length") < edge_before
                    type_inputs.first.check()
                else:
                    tests["type_filter_reduces_or_changes_edges"] = False
                page.locator("#period").select_option("1920")
                range_edges = page.evaluate("relationshipAtlas.getVisible().edges.map(e=>[e.year_start,e.year_end])")
                tests["period_filter_respects_1920s_range"] = all(a is not None and a<=1939 and (b or a)>=1920 for a,b in range_edges)
                page.locator("#period").select_option("all")
                page.locator("#search").fill("Bose")
                search_ids = page.evaluate("relationshipAtlas.getVisible().nodes.map(n=>n.id)")
                tests["search_filters_to_matching_thread"] = "bose" in search_ids and len(search_ids)<default_count
                page.locator("#search").fill("zz-no-match-zz")
                tests["search_empty_state_visible"] = page.locator("#network text").filter(has_text="No matches").count()==1
                page.locator("#search").fill("")

                # Scientist selection, focus-only mode and unambiguous Anderson names.
                page.locator("#person").select_option("carl-anderson")
                tests["carl_anderson_inspector_identity"] = page.locator("#inspector h2").inner_text()=="Carl David Anderson"
                page.locator("#person").select_option("philip-anderson")
                tests["philip_anderson_inspector_identity"] = page.locator("#inspector h2").inner_text()=="Philip W. Anderson"
                page.locator("#focus").check()
                focus_edges = page.evaluate("relationshipAtlas.getVisible().edges.map(e=>[e.source,e.target])")
                tests["focus_keeps_only_selected_incident_edges"] = all(a=="philip-anderson" or b=="philip-anderson" for a,b in focus_edges)
                page.locator("#reset").click()
                tests["reset_clears_filters_and_focus"] = page.locator("#person").input_value()=="" and page.locator("#search").input_value()=="" and page.locator("#period").input_value()=="all" and not page.locator("#focus").is_checked() and not page.locator("#context").is_checked()

                # Guided tour populates a reproducible subset; reset returns the broader roster.
                page.locator('[data-tour="mass"]').click()
                tour_state = page.evaluate("({tour:relationshipAtlas.state.tour?.length||0,nodes:relationshipAtlas.getVisible().nodes.map(n=>n.id),edges:relationshipAtlas.getVisible().edges.length})")
                tests["tour_selects_thematic_subset"] = tour_state["tour"]>=4 and "higgs" in tour_state["nodes"]
                page.locator("#reset").click()
                tests["reset_restores_default_roster"] = page.evaluate("relationshipAtlas.getVisible().nodes.length")==31

                # Keyboard activation of a scientist and an edge.
                person = page.locator('#network g[role="button"][data-person="einstein"]')
                person.focus(); person.press("Enter")
                tests["keyboard_scientist_activation"] = page.locator("#inspector h2").inner_text()=="Albert Einstein"
                tests["keyboard_scientist_focus_preserved"] = page.evaluate("document.activeElement?.getAttribute('data-person')==='einstein'")
                edge = page.locator('#network g[role="button"][data-edge]').first
                edge_id = edge.get_attribute("data-edge")
                edge.focus(); edge.press("Space")
                tests["keyboard_edge_focus_preserved"] = page.evaluate("id=>document.activeElement?.getAttribute('data-edge')===id", edge_id)
                expected_edge = next(e for e in d["edges"] if e["id"]==edge_id)
                panel = page.locator("#inspector").inner_text()
                source0 = expected_edge["evidence"][0]
                tests["keyboard_edge_opens_real_evidence"] = all(s in panel for s in [source0["title"],source0["locator"],source0["source_kind"],expected_edge.get("description",expected_edge.get("label",""))])
                tests["inspector_source_link_matches_dataset"] = page.locator("#inspector .evidence-source a").first.get_attribute("href")==source0["url"]
                net_tab = page.get_by_role("tab", name="Network")
                net_tab.focus(); net_tab.press("ArrowRight")
                tests["keyboard_tab_arrow_navigation"] = page.get_by_role("tab", name="Chronology").get_attribute("aria-selected")=="true" and page.evaluate("document.activeElement?.textContent.trim()==='Chronology'")
                page.get_by_role("tab", name="Chronology").press("End")
                tests["keyboard_tab_end_navigation"] = page.get_by_role("tab", name="Evidence table").get_attribute("aria-selected")=="true" and page.evaluate("document.activeElement?.textContent.trim()==='Evidence table'")
                page.get_by_role("tab", name="Evidence table").press("Home")
                tests["keyboard_tab_home_navigation"] = page.get_by_role("tab", name="Network").get_attribute("aria-selected")=="true" and page.evaluate("document.activeElement?.textContent.trim()==='Network'")

                # Reset before checking exports and print output.
                page.locator("#reset").click()
                expected_visible = page.evaluate("relationshipAtlas.getVisible().edges.map(e=>e.id)")
                with page.expect_download() as info:
                    page.locator("#export-json").click()
                json_path=BOOK/"research"/f"atlas-ui-{tag}-export.json"; info.value.save_as(str(json_path))
                exported=json.loads(json_path.read_text(encoding="utf-8"))
                tests["JSON_download_matches_verified_data"] = exported==d
                with page.expect_download() as info:
                    page.locator("#export-csv").click()
                csv_path=BOOK/"research"/f"atlas-ui-{tag}-export.csv"; info.value.save_as(str(csv_path))
                with csv_path.open(encoding="utf-8-sig",newline="") as f: rows=list(csv.reader(f))
                tests["CSV_download_headers_and_rows"] = rows[0]==["Scientist 1","Scientist 2","Relationship","Start","End","Claim","Sources"] and len(rows)-1==len(expected_visible)
                with page.expect_download() as info:
                    page.locator("#export-svg").click()
                svg_path=BOOK/"research"/f"atlas-ui-{tag}-export.svg"; info.value.save_as(str(svg_path))
                svg_text=svg_path.read_text(encoding="utf-8")
                tests["SVG_download_has_graph_labels"] = "<svg" in svg_text and "Albert Einstein" in svg_text and "xmlns=\"http://www.w3.org/2000/svg\"" in svg_text

                # Save an explicitly full-context map/table for reuse with the textbook.
                if width == 1440:
                    page.locator("#context").check()
                    page.wait_for_timeout(500)
                    full_counts=page.evaluate("() => ({nodes:relationshipAtlas.getVisible().nodes.length,edges:relationshipAtlas.getVisible().edges.length})")
                    tests["full_context_has_41_people_79_edges"] = full_counts=={"nodes":41,"edges":79}
                    full_svg_path=BOOK/"scientist-relationships-map.svg"
                    with page.expect_download() as info:
                        page.locator("#export-svg").click()
                    info.value.save_as(str(full_svg_path))
                    full_csv_path=BOOK/"scientist-relationships.csv"
                    with page.expect_download() as info:
                        page.locator("#export-csv").click()
                    info.value.save_as(str(full_csv_path))
                    with full_csv_path.open(encoding="utf-8-sig",newline="") as f: full_rows=list(csv.reader(f))
                    full_svg_text=full_svg_path.read_text(encoding="utf-8")
                    tests["full_context_svg_and_csv_complete"] = (
                        "Albert Einstein" in full_svg_text and "Galileo Galilei" in full_svg_text
                        and full_rows[0]==["Scientist 1","Scientist 2","Relationship","Start","End","Claim","Sources"]
                        and len(full_rows)-1==79
                    )
                    full_context_screenshot=BOOK/"research"/f"atlas-ui-{tag}-full-context.png"
                    page.screenshot(path=str(full_context_screenshot),full_page=True)
                    full_context_artifacts={
                        "nodes":full_counts["nodes"],"edges":full_counts["edges"],
                        "svg_sha256":sha(full_svg_path),"csv_sha256":sha(full_csv_path),
                        "screenshot":full_context_screenshot.name,
                    }
                    page.locator("#context").uncheck()

                # Print event populates the selected-filter relationship/source table.
                page.evaluate("dispatchEvent(new Event('beforeprint'))")
                print_rows=page.locator("#print-table tbody tr").count()
                tests["print_table_matches_current_edges"] = print_rows==len(expected_visible) and page.locator("#print-table a").count()>0
                pdf_path=BOOK/"research"/f"atlas-ui-{tag}-print.pdf"
                page.emulate_media(media="print")
                page.pdf(path=str(pdf_path),format="A4",print_background=True)
                page.evaluate("dispatchEvent(new Event('afterprint'))")
                import fitz
                pdf=fitz.open(pdf_path); pdftext="\n".join(pg.get_text() for pg in pdf)
                tests["print_pdf_contains_table_and_source"] = len(pdf)>0 and "Documented relationships" in pdftext and source0["title"] in pdftext
                tests["print_page_count"] = len(pdf)
                for ix in sorted(set([0,max(0,len(pdf)-1)])):
                    page_name=f"atlas-ui-{tag}-print-page-{ix+1:02d}.png"
                    pdf[ix].get_pixmap(matrix=fitz.Matrix(1,1),alpha=False).save(str(BOOK/"research"/page_name))
                page.emulate_media(media="screen")

            page.close()
            if errors: browser_errors.extend({"viewport":width,"error":e} for e in errors)
        browser.close()
    tests["page_errors"] = browser_errors
    tests["no_page_or_console_errors"] = not browser_errors
    tests["all_viewports_fit"] = all(v["initial"]["documentWidth"]<=v["width"] for v in viewports)
    tests["all_svg_labels_inside_viewbox"] = all(v["initial"]["svg_labels_inside_viewbox"] for v in viewports)
    tests["svg_label_overlap_pairs"] = {v["name"]:v["initial"]["svg_label_overlap_pairs"] for v in viewports}
    tests["svg_labels_do_not_overlap"] = all(not v["initial"]["svg_label_overlap_pairs"] for v in viewports)
    return {
        "status": "completed",
        "html_sha256": digest,
        "data_sha256": sha(DATA_PATH),
        "tests": tests,
        "viewports": viewports,
        "artifacts": [p.name for p in (BOOK/"research").glob(f"atlas-ui-{tag}-*")],
        "full_context_exports": full_context_artifacts if "full_context_artifacts" in locals() else None,
    }


def main() -> int:
    static = static_audit()
    report = {
        "title": "Scientist relationship atlas independent UI checks",
        "status": "prepared_html_not_ready",
        "html_path": str(HTML_PATH.relative_to(BOOK)),
        "html_sha256": sha(HTML_PATH),
        "static": static,
        "ui_checks": {
            "status": "not_run_atlas_html_missing" if not HTML_PATH.exists() else "pending_full_browser_pass",
            "planned_viewports": [1440, 390],
            "requirements": [
                "keyboard node/edge/control navigation",
                "network chronology evidence views",
                "search scientist/type/period/context filters, focus/reset/tours",
                "actual source evidence panel",
                "SVG CSV JSON downloads parsed against dataset",
                "print table",
                "text/SVG label legibility, no overflow/errors",
            ],
        },
    }
    if HTML_PATH.exists():
        report["ui_checks"] = run_ui(static)
        ui_tests=report["ui_checks"]["tests"]
        detail_keys={"page_errors","duplicate_html_ids","broken_local_page_assets","duplicate_type_label_details","svg_label_overlap_pairs"}
        ui_pass=all(v for k,v in ui_tests.items() if k not in detail_keys)
        ui_pass=ui_pass and not ui_tests.get("page_errors") and not ui_tests.get("duplicate_html_ids") and not ui_tests.get("broken_local_page_assets")
        report["status"] = "complete" if all(static["static_checks"].values()) and ui_pass else "findings"
    OUT_PATH.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": report["status"], "html_sha256": report["html_sha256"], "static_checks": report["static"]["static_checks"], "ui_status": report["ui_checks"]["status"], "ui_tests": report["ui_checks"].get("tests",{}), "report": str(OUT_PATH.relative_to(BOOK))}, ensure_ascii=False))
    return 0 if report["status"]=="complete" else 1


if __name__ == "__main__":
    raise SystemExit(main())
