from pathlib import Path
import hashlib, json
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
target = root / 'bridges' / 'b12.html'
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe', headless=True)
    page = browser.new_page(viewport={'width': 390, 'height': 900})
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.goto(target.as_uri(), wait_until='load')
    page.evaluate('() => MathJax.startup.promise')
    page.wait_for_function("() => [...document.querySelectorAll('mjx-container[display=true]')].some(e => e.scrollWidth > e.clientWidth + 1 && e.tabIndex === 0)")
    result = page.evaluate('''() => {
      const all=[...document.querySelectorAll('mjx-container[display="true"]')];
      const wide=all.filter(e=>e.scrollWidth>e.clientWidth+1);
      return {wide:wide.length, labelled:wide.filter(e=>e.tabIndex===0 && e.getAttribute('role')==='region' && e.getAttribute('aria-label')).length,
              noteVisible:getComputedStyle(document.querySelector('.math-scroll-note')).display!=='none'};
    }''')
    first = page.locator('mjx-container[display="true"][tabindex="0"]').first
    first.focus()
    for _ in range(8):
        first.press('ArrowRight')
    page.wait_for_timeout(300)
    result['keyboardMoved'] = first.evaluate('(e) => e.scrollLeft > 0')
    page.set_viewport_size({'width': 1440, 'height': 900})
    result['desktopNoteHidden'] = page.evaluate("() => getComputedStyle(document.querySelector('.math-scroll-note')).display === 'none'")
    result['pageErrors'] = errors
    result['sha256'] = hashlib.sha256(target.read_bytes()).hexdigest()
    browser.close()
print(json.dumps(result, indent=2))
assert result['wide'] == result['labelled'] and result['wide'] > 0
assert result['noteVisible'] and result['keyboardMoved'] and result['desktopNoteHidden'] and not errors
(root / 'research' / 'b12-scroll-check.json').write_text(json.dumps(result, indent=2), encoding='utf8')
