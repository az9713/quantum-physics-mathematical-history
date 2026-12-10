"""Validate declared graph structure and roster coverage, not scientific proofs."""
import json
import re
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[1]
    plan = json.loads((root / 'plan/chapters.json').read_text(encoding='utf-8'))
    roster = json.loads((root / 'research/contribution-inventory.json').read_text(encoding='utf-8'))
    nodes = {n['id']: n for n in plan['bridges'] + plan['chapters']}
    assert len(nodes) == len(plan['bridges']) + len(plan['chapters'])
    edges = {}
    for node_id, node in nodes.items():
        deps = node.get('depends_on', node.get('prerequisites', []) + node.get('bridge_prerequisites', []))
        assert all(d in nodes for d in deps), node_id
        edges[node_id] = deps
    visiting, visited = set(), set()

    def visit(node_id):
        assert node_id not in visiting, 'Cycle: ' + node_id
        if node_id in visited:
            return
        visiting.add(node_id)
        for dep in edges[node_id]:
            visit(dep)
        visiting.remove(node_id)
        visited.add(node_id)

    for node_id in nodes:
        visit(node_id)
    core = {s['id'] for s in roster['scientists'] if s['coverage_role'] == 'quantum_core'}
    covered = {s for c in plan['chapters'] for s in c['scientists']}
    assert core <= covered, core - covered
    assert len(plan['prologue']['scientists']) == 7
    results = json.loads((root / 'plan/results.yaml').read_text(encoding='utf-8'))
    exact = {r['id']: r for r in results['opening_results']}
    for r in exact.values():
        assert all(d in exact for d in r['depends_on']), r['id']
    result_visiting, result_done = set(), set()

    def visit_result(result_id):
        assert result_id not in result_visiting, 'Result cycle: ' + result_id
        if result_id in result_done:
            return
        result_visiting.add(result_id)
        for dep in exact[result_id]['depends_on']:
            visit_result(dep)
        result_visiting.remove(result_id)
        result_done.add(result_id)

    for result_id in exact:
        visit_result(result_id)
    opening_html = (root / 'chapters/ch01.html').read_text(encoding='utf-8')
    actual = re.findall(r'<h2 id="([^"]+)">1\.\d+ ', opening_html)
    planned = [s['anchor'] for s in plan['chapters'][0]['sections']]
    assert actual == planned, (actual, planned)
    print(f"PASS: {len(plan['chapters'])} chapters, {len(plan['bridges'])} bridges, "
          f"{sum(len(v) for v in edges.values())} declared edges, no missing nodes/cycles.")
    print(f"PASS: all {len(core)} core names have chapter destinations; 7 brief prologue names.")
    print(f"PASS: {len(exact)} opening result IDs resolve without cycles; nine section anchors match.")
    print('Scientific completeness and future proofs are not certified by this check.')


if __name__ == '__main__':
    main()
