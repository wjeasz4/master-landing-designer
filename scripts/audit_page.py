#!/usr/bin/env python3
"""Render a landing page and measure what a design review needs to know.

Usage:
    python3 audit_page.py index.html [--out audit] [--json]
    python3 audit_page.py http://localhost:3000 --out audit

Requires: pip install playwright, and Chrome or `playwright install chromium`.

Results:
    error    a defect to fix
    warning  fix it, or write down why it stays
    signal   a common default; ask "who chose this, and why?"
    claim    a number, rating, or superlative that needs a source

Exit code: 0 no errors, 1 errors found, 2 the page could not be audited.
Automated checks find only part of all accessibility problems. Look at the
screenshots and use the page as well.
"""
import argparse
import json
import re
import sys
from pathlib import Path

WIDTHS = {"320": 320, "768": 768, "1440": 1440}  # 320 is the WCAG 1.4.10 reflow width
MAX_TABS = 60        # enough for the interactive elements of a long landing page
MAX_EXAMPLES = 5     # examples printed per finding; the total is always given
LCP_GOOD_MS, CLS_GOOD = 2500, 0.1  # Core Web Vitals "good" limits

STATIC_JS = r"""
() => {
  const out = [];
  const add = (level, id, msg, where) => out.push({level, id, msg, where: where || ''});
  const vis = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'; };
  const srOnly = e => { for (let n = e; n && n !== document.body; n = n.parentElement) {
    const r = n.getBoundingClientRect(), s = getComputedStyle(n);
    if ((r.width <= 1 || r.height <= 1) && s.overflow !== 'visible') return true;
    if (s.clipPath !== 'none' && /inset\(50%|inset\(100%/.test(s.clipPath)) return true;
    if (r.right < 0 || r.bottom + scrollY < 0) return true; } return false; };
  const name = e => { const t = (e.innerText || e.getAttribute('aria-label') || e.alt || '').trim().replace(/\s+/g, ' ').slice(0, 45);
    return e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (t ? ` "${t}"` : ''); };
  const all = [...document.body.querySelectorAll('*')].filter(e => !['SCRIPT','STYLE','NOSCRIPT','TEMPLATE'].includes(e.tagName));

  // Any CSS color, including oklch(), to RGBA through a canvas.
  const cv = document.createElement('canvas'); cv.width = cv.height = 1;
  const cx = cv.getContext('2d', {willReadFrequently: true}); const cache = {};
  const rgba = c => { if (cache[c]) return cache[c]; cx.clearRect(0, 0, 1, 1); cx.fillStyle = '#000'; cx.fillStyle = c;
    cx.fillRect(0, 0, 1, 1); const d = cx.getImageData(0, 0, 1, 1).data; return cache[c] = [d[0], d[1], d[2], d[3] / 255]; };
  const over = (a, b) => [0, 1, 2].map(i => a[i] * a[3] + b[i] * (1 - a[3])).concat(1);
  const lum = c => { const f = c.slice(0, 3).map(v => { v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; });
    return .2126 * f[0] + .7152 * f[1] + .0722 * f[2]; };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); };

  // Document basics
  if (!document.documentElement.lang) add('error', 'lang', 'The html element has no lang attribute');
  if (!document.title.trim()) add('error', 'title', 'The page has no title');
  if (!document.querySelector('meta[name=viewport]')) add('error', 'viewport', 'No viewport meta tag');
  else if (/user-scalable\s*=\s*(no|0)|maximum-scale\s*=\s*1(\.0)?\b/.test(document.querySelector('meta[name=viewport]').content)) add('error', 'zoom', 'The viewport tag blocks zooming');
  if (!document.querySelector('meta[name=description]')) add('warning', 'description', 'No meta description');
  if (!document.querySelector('main,[role=main]')) add('warning', 'landmark', 'No main landmark');

  // Headings
  const hs = all.filter(e => /^H[1-6]$/.test(e.tagName) && vis(e));
  const h1 = hs.filter(e => e.tagName === 'H1');
  if (h1.length !== 1) add(h1.length ? 'warning' : 'error', 'h1', `Found ${h1.length} visible h1 elements; expected one`);
  let prev = 0; hs.forEach(h => { const l = +h.tagName[1]; if (prev && l > prev + 1) add('warning', 'heading-skip', 'Heading level skipped', name(h)); prev = l; });

  // Text: contrast, hidden content, size
  // Text inside SVG uses fill, not color; it is left to the visual check.
  const textEls = all.filter(e => e instanceof HTMLElement && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim().length > 1));
  textEls.forEach(e => {
    const s = getComputedStyle(e);
    if (s.display === 'none' || e.closest('[aria-hidden=true],[hidden],dialog:not([open]),[popover]')) return;
    let op = 1; for (let n = e; n; n = n.parentElement) op *= +getComputedStyle(n).opacity;
    if (!vis(e) || srOnly(e)) return;
    if (op < .05) { add('error', 'invisible', 'Text is still invisible after load and scrolling, with reduced motion on', name(e)); return; }
    const size = parseFloat(s.fontSize), big = size >= 24 || (size >= 18.66 && +s.fontWeight >= 700);
    if (size < 12) add('warning', 'small-text', `Text at ${size}px`, name(e));
    if (s.webkitBackgroundClip === 'text' || s.backgroundClip === 'text') { add('signal', 'gradient-text', 'Gradient or image-filled text', name(e)); return; }
    if (e.closest('button:disabled,[aria-disabled=true]')) return;
    const layers = []; let unknown = false;
    for (let n = e; n; n = n.parentElement) { const b = getComputedStyle(n); if (b.backgroundImage !== 'none') { unknown = true; break; }
      const c = rgba(b.backgroundColor); if (c[3] > 0) layers.push(c); if (c[3] === 1) break; }
    // Media stacked behind the text cannot be seen through its ancestors.
    const r = e.getBoundingClientRect();
    if (!unknown && r.top >= 0 && r.top < innerHeight) unknown = document.elementsFromPoint(r.left + r.width / 2, r.top + r.height / 2)
      .some(n => ['IMG','VIDEO','CANVAS','PICTURE'].includes(n.tagName));
    if (unknown) { add('warning', 'contrast-manual', 'Text over an image or gradient: check contrast by eye', name(e)); return; }
    const bg = layers.reverse().reduce((b, c) => over(c, b), [255, 255, 255, 1]);
    const fg = rgba(s.color), shown = over([fg[0], fg[1], fg[2], fg[3] * op], bg), q = ratio(shown, bg), need = big ? 3 : 4.5;
    if (q < need) add('error', 'contrast', `Contrast ${q.toFixed(2)}:1, needs ${need}:1`, name(e));
  });

  // Images
  document.querySelectorAll('img').forEach(i => {
    const src = (i.getAttribute('src') || '').slice(0, 60);
    if (!i.hasAttribute('alt')) add('error', 'alt', 'Image has no alt attribute', src);
    if (i.complete && !i.naturalWidth) add('error', 'broken-image', 'Image did not load', src);
    if (!(i.hasAttribute('width') && i.hasAttribute('height')) && getComputedStyle(i).aspectRatio === 'auto') add('warning', 'image-size', 'Image has no width and height, which can shift the layout', src);
  });

  // Controls
  const ctl = all.filter(e => e.matches('a[href],button,input:not([type=hidden]),select,textarea,[role=button],summary') && vis(e) && !srOnly(e));
  ctl.forEach(e => {
    if (e.matches('input:not([type=submit],[type=button],[type=reset],[type=image]),select,textarea')) {
      if (!(e.labels && e.labels.length) && !e.getAttribute('aria-label') && !e.getAttribute('aria-labelledby')) add('error', 'label', 'Form field has no label', `${e.tagName.toLowerCase()}[name=${e.name}] placeholder="${e.placeholder || ''}"`);
      if (['email', 'tel'].includes(e.type) && !e.autocomplete) add('warning', 'autocomplete', `The ${e.type} field has no autocomplete`, e.name);
    } else if (!(e.innerText || '').trim() && !e.value && !e.getAttribute('aria-label') && !e.getAttribute('aria-labelledby') && !e.title && !e.querySelector('img[alt]:not([alt=""]),svg title')) add('error', 'name', 'Control has no accessible name', e.outerHTML.slice(0, 70));
    const r = e.getBoundingClientRect();
    const inline = getComputedStyle(e).display === 'inline' && e.parentElement.innerText.trim().length > (e.innerText || '').trim().length + 3;
    const wrapped = e.matches('input') && e.labels && [...e.labels].some(l => { const q = l.getBoundingClientRect(); return q.width >= 24 && q.height >= 24; });
    if (!inline && !wrapped && (r.width < 24 || r.height < 24)) add('warning', 'target', `Target is ${Math.round(r.width)}x${Math.round(r.height)}px; WCAG 2.2 asks for 24x24 or enough spacing`, name(e));
    const h = e.getAttribute('href');
    if (h === '#' || h === '' || /^javascript:/.test(h || '')) add('error', 'dead-link', 'Link goes nowhere', name(e));
    if (h && /^#./.test(h) && !document.getElementById(decodeURIComponent(h.slice(1)))) add('error', 'dead-anchor', `No element with id ${h}`, name(e));
    if (/^(get started|learn more|submit|click here|read more|discover more)\W*$/i.test((e.innerText || e.value || '').trim())) add('warning', 'vague-action', 'Label does not say what happens', name(e));
  });
  document.querySelectorAll('form').forEach(f => { if (!f.hasAttribute('action')) add('warning', 'form-destination', 'Form has no action; confirm that a script sends it and handles failure', f.id || f.className); });

  // Copy
  const text = document.body.innerText;
  if (/lorem ipsum|dolor sit amet/i.test(text)) add('error', 'placeholder', 'Placeholder text on the page');
  (text.match(/\[(NEEDS|TODO|TBD)[^\]]*\]/g) || []).forEach(t => add('warning', 'open-content', 'Content still missing', t));
  const stock = text.match(/\b(elevate your|unlock (the|your)|supercharge|seamless(ly)?|empower(s|ing)?|revolutioni[sz]e|cutting-edge|game-chang\w+|next-level|take your .{3,30} to the next)\b/gi) || [];
  [...new Set(stock.map(s => s.toLowerCase()))].forEach(s => add('signal', 'stock-phrase', 'Phrase that fits any product', s));
  text.split('\n').filter(l => /\d[\d.,]*\s?(%|\+|x\b|k\b|m\b)|%\s?\d|\b[45][.,]\d\s?(\/|★|stars?)|★{3,}|trusted by|#1\b|\bbest\b|leading|award/i.test(l))
    .slice(0, 25).forEach(l => add('claim', 'source', 'Needs a source', l.trim().slice(0, 100)));

  // Common defaults
  const st = new Map(all.filter(vis).map(e => [e, getComputedStyle(e)]));
  const hue = c => { const [r, g, b] = c.map(v => v / 255), M = Math.max(r, g, b), m = Math.min(r, g, b), d = M - m; if (d < .15) return -1;
    return 60 * (M === r ? ((g - b) / d + 6) % 6 : M === g ? (b - r) / d + 2 : (r - g) / d + 4); };
  let glass = 0, purple = 0, radius = {}, eyebrow = 0, arrows = 0;
  st.forEach((s, e) => {
    if ((s.backdropFilter || 'none') !== 'none') glass++;
    if (/gradient/.test(s.backgroundImage)) { const cs = s.backgroundImage.match(/(rgba?|oklch|oklab|color|hsla?)\([^)]*\)/g) || [];
      if (cs.some(c => { const h = hue(rgba(c).slice(0, 3)); return h >= 235 && h <= 290; })) purple++; }
    if (parseFloat(s.borderRadius) >= 8 && (s.boxShadow !== 'none' || parseFloat(s.borderTopWidth) > 0) && e.children.length > 1) radius[s.borderRadius] = (radius[s.borderRadius] || 0) + 1;
    if (e.children.length === 0 && s.textTransform === 'uppercase' && parseFloat(s.letterSpacing) > .4 && parseFloat(s.fontSize) <= 14) eyebrow++;
    if (e.matches('a,button') && /[→↗➔›]\s*$/.test(e.innerText || '')) arrows++;
  });
  if (purple) add('signal', 'purple-gradient', `${purple} gradient(s) in the purple-indigo range`);
  if (glass > 1) add('signal', 'glass', `${glass} blurred glass surfaces`);
  Object.entries(radius).forEach(([k, n]) => { if (n >= 6) add('signal', 'card-kit', `${n} boxes share the same ${k} radius with a border or shadow`); });
  if (eyebrow >= 3) add('signal', 'eyebrows', `${eyebrow} small uppercase tracked labels`);
  if (arrows >= 3) add('signal', 'arrows', `${arrows} links or buttons end in an arrow`);
  all.filter(e => e.children.length === 3 && vis(e)).forEach(p => { const k = [...p.children], r = k.map(x => x.getBoundingClientRect());
    if (k.every(x => /H[2-6]/.test((x.querySelector('h2,h3,h4,h5,h6') || {}).tagName)) && r.every(x => Math.abs(x.width - r[0].width) < 2 && Math.abs(x.top - r[0].top) < 2) && r[0].width < innerWidth / 2.5)
      add('signal', 'three-columns', 'Three equal columns with headings', k.map(x => x.querySelector('h2,h3,h4,h5,h6').innerText).join(' | ').slice(0, 80)); });
  const nums = textEls.filter(e => /^0[1-9]\.?$/.test(e.innerText.trim())).length;
  if (nums >= 3) add('signal', 'numbered', 'Items marked 01, 02, 03: is this a real sequence?');
  const main = getComputedStyle(document.body), h = h1[0] && getComputedStyle(h1[0]);
  const face = f => f.split(',')[0].replace(/["']/g, '').trim();
  const fonts = [...new Set([...st].filter(([e]) => textEls.includes(e)).map(([, s]) => face(s.fontFamily)))];
  if (h && /^(inter|roboto|arial|helvetica|system-ui|-apple-system|segoe ui|ui-sans-serif|sans-serif)$/i.test(face(h.fontFamily))) add('signal', 'default-face', `The headline uses ${face(h.fontFamily)}`);
  if (h1[0] && [...h1[0].querySelectorAll('em,i,span')].some(x => { const s = getComputedStyle(x); return x.innerText.trim() && x.innerText.trim() !== h1[0].innerText.trim() && (s.fontStyle !== h.fontStyle || s.color !== h.color); })) add('signal', 'headline-word', 'Part of the headline is italic or colored differently');
  const b = rgba(main.backgroundColor);
  if (b[3] && b[0] > 235 && b[0] - b[2] >= 6 && b[0] - b[2] < 40 && h && /serif|georgia|fraunces|playfair|garamond|lora|newsreader|instrument/i.test(h.fontFamily.replace(/sans-serif/gi, ''))) add('signal', 'cream-serif', 'Cream background with a serif headline');
  if (b[3] && lum(b) < .015) add('signal', 'near-black', 'Near-black page background');
  return {findings: out, fonts, words: text.trim().split(/\s+/).length, headings: hs.map(x => x.tagName + ' ' + x.innerText.trim().replace(/\s+/g, ' ').slice(0, 90))};
}
"""

VITALS_JS = """
window.__v = {lcp: 0, el: '', lazy: false, cls: 0};
new PerformanceObserver(l => { for (const e of l.getEntries()) { __v.lcp = e.startTime; const n = e.element;
  __v.el = n ? n.tagName.toLowerCase() + ' ' + (n.currentSrc || n.innerText || '').trim().slice(0, 60) : '';
  __v.lazy = !!(n && n.loading === 'lazy' && n.tagName === 'IMG'); } }).observe({type: 'largest-contentful-paint', buffered: true});
new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) __v.cls += e.value; }).observe({type: 'layout-shift', buffered: true});
"""

FOCUS_TAG_JS = """
() => { const st = document.createElement('style'); st.textContent = '*{transition:none!important}'; document.head.append(st);
  window.__look = e => [e, e.parentElement].map(n => { const s = getComputedStyle(n);
    return [s.outlineStyle === 'none' ? 0 : s.outlineWidth + s.outlineColor, s.boxShadow, s.borderColor, s.backgroundColor, s.color, s.textDecorationLine].join('|'); }).join('~');
  window.__base = new Map([...document.querySelectorAll('a[href],button,input,select,textarea,summary,[tabindex]')].map(e => [e, __look(e)])); scrollTo(0, 0); }
"""
FOCUS_JS = """
() => { const e = document.activeElement; if (!e || e === document.body) return null;
  const r = e.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2, t = document.elementFromPoint(x, y);
  const label = e.tagName.toLowerCase() + ' "' + (e.innerText || e.getAttribute('aria-label') || e.name || '').trim().slice(0, 40) + '"';
  const seen = !!e.__seen; e.__seen = true;
  return {label, seen, changed: !__base.has(e) || __look(e) !== __base.get(e),
    covered: !!t && y >= 0 && y < innerHeight && !e.contains(t) && !t.contains(e) && !(e.labels && [...e.labels].some(l => l.contains(t)))}; }
"""


def launch(p):
    """Use Playwright's Chromium, or an installed Chrome if that is missing."""
    errors = []
    for kw in ({}, {"channel": "chrome"}, {"channel": "msedge"}):
        try:
            return p.chromium.launch(**kw)
        except Exception as exc:  # try the next browser before giving up
            errors.append(str(exc).splitlines()[0])
    raise RuntimeError("No browser found. Run `playwright install chromium`. " + "; ".join(errors))


def settle(page):
    """Scroll through once so lazy images and scroll-triggered content appear."""
    page.evaluate("""async () => { const wait = ms => new Promise(r => setTimeout(r, ms));
      for (let y = 0; y < document.documentElement.scrollHeight && y < 40000; y += innerHeight * .8) { scrollTo(0, y); await wait(60); }
      scrollTo(0, 0); await wait(250); }""")


def audit(target, out):
    from playwright.sync_api import sync_playwright

    findings, info = [], {}

    def add(level, id_, msg, where=""):
        findings.append({"level": level, "id": id_, "msg": msg, "where": where})

    with sync_playwright() as p:
        browser = launch(p)

        # Normal settings: loading behavior and console errors.
        page = browser.new_page(viewport={"width": 390, "height": 844})
        page.add_init_script(VITALS_JS)
        size = {"bytes": 0, "third": set()}
        host = re.sub(r"^https?://([^/]+).*", r"\1", target)

        def seen(resp):
            try:
                size["bytes"] += len(resp.body())
            except Exception:
                pass  # redirects and aborted requests have no body
            m = re.match(r"https?://([^/]+)", resp.url)
            if m and m.group(1) != host:
                size["third"].add(m.group(1))

        page.on("response", seen)
        page.on("pageerror", lambda e: add("error", "script-error", str(e).splitlines()[0][:120]))
        page.on("requestfailed", lambda r: add("warning", "request-failed", "A file did not load", r.url[:100]))
        page.goto(target, wait_until="load", timeout=45000)
        page.wait_for_timeout(1200)
        v = page.evaluate("__v")
        settle(page)
        v["cls"] = page.evaluate("__v.cls")
        text_js = len(page.evaluate("document.body.innerText"))
        page.close()
        info.update(lcp_ms=round(v["lcp"]), lcp_element=v["el"], cls=round(v["cls"], 3),
                    kilobytes=round(size["bytes"] / 1024), third_parties=sorted(size["third"]))
        if v["lazy"]:
            add("error", "lazy-lcp", "The largest image is lazy-loaded", v["el"])
        if v["lcp"] > LCP_GOOD_MS:
            add("warning", "lcp", f"LCP {v['lcp']:.0f} ms in this run; aim for {LCP_GOOD_MS}", v["el"])
        if v["cls"] > CLS_GOOD:
            add("error", "cls", f"Layout shift {v['cls']:.2f}; the limit is {CLS_GOOD}")

        # Without JavaScript.
        ctx = browser.new_context(java_script_enabled=False, viewport={"width": 1440, "height": 900})
        page = ctx.new_page()
        page.goto(target, wait_until="load", timeout=45000)
        text_plain = len(page.locator("body").inner_text())
        ctx.close()
        if text_js > 200 and text_plain < text_js * 0.5:
            add("warning", "needs-js", f"Only {text_plain * 100 // text_js}% of the text exists without JavaScript")

        # Reduced motion: static checks at three widths, with screenshots.
        for label, width in WIDTHS.items():
            ctx = browser.new_context(viewport={"width": width, "height": 900 if width > 500 else 700}, reduced_motion="reduce")
            page = ctx.new_page()
            page.goto(target, wait_until="load", timeout=45000)
            settle(page)
            extra = page.evaluate("document.documentElement.scrollWidth - innerWidth")
            if extra > 1:
                who = page.evaluate("""() => { const e = [...document.body.querySelectorAll('*')].find(e => { const r = e.getBoundingClientRect(); return r.right > innerWidth + 1 && r.width; });
                  return e ? e.tagName.toLowerCase() + (e.className && e.className.baseVal === undefined ? '.' + e.className : '') : ''; }""")
                add("error", "overflow", f"Scrolls sideways by {extra}px at {width}px wide", who)
            if out:
                page.screenshot(path=str(out / f"{label}-first-screen.png"))
                page.screenshot(path=str(out / f"{label}-full.png"), full_page=True)
            res = page.evaluate(STATIC_JS)
            for f in res["findings"]:
                f["at"] = width
                findings.append(f)
            if width == 1440:
                info.update(fonts=res["fonts"], words=res["words"], headings=res["headings"])
                moving = page.evaluate("document.getAnimations().filter(a => a.playState === 'running' && a.effect && a.effect.getTiming().iterations === Infinity).length")
                if moving:
                    add("error", "reduced-motion", f"{moving} endless animation(s) still run with reduced motion on")
                page.evaluate(FOCUS_TAG_JS)
                for _ in range(MAX_TABS):
                    page.keyboard.press("Tab")
                    f = page.evaluate(FOCUS_JS)
                    if not f or f["seen"]:
                        break
                    if not f["changed"]:
                        add("error", "focus", "No visible change when focused", f["label"])
                    if f["covered"]:
                        add("error", "focus-covered", "Focused element is covered by something else", f["label"])
            ctx.close()
        browser.close()

    # The same problem at three widths is one finding.
    merged = {}
    for f in findings:
        key = (f["level"], f["id"], f["where"] or f["msg"])
        m = merged.setdefault(key, {**f, "widths": []})
        if "at" in f and f["at"] not in m["widths"]:
            m["widths"].append(f["at"])
        m.pop("at", None)
    return list(merged.values()), info


def report(target, findings, info, out):
    n = {k: sum(f["level"] == k for f in findings) for k in ("error", "warning", "signal", "claim")}
    lines = [f"# Page audit: {target}", "",
             f"{n['error']} errors, {n['warning']} warnings, {n['signal']} signals, {n['claim']} claims to source", "",
             f"- LCP {info['lcp_ms']} ms ({info['lcp_element'] or 'unknown element'}), CLS {info['cls']}, {info['kilobytes']} KB. One laboratory run, not field data.",
             f"- Fonts in use: {', '.join(info['fonts']) or 'none'}. Words: {info['words']}.",
             f"- Other hosts: {', '.join(info['third_parties']) or 'none'}."]
    titles = {"error": "Errors: fix", "warning": "Warnings: fix or give a reason",
              "signal": "Signals: who chose this, and why?", "claim": "Claims: name the source or remove"}
    for level, title in titles.items():
        groups = {}
        for f in findings:
            if f["level"] == level:
                groups.setdefault(f["id"], []).append(f)
        if groups:
            lines += ["", f"## {title}", ""]
        for id_, fs in groups.items():
            limit = 25 if level == "claim" else MAX_EXAMPLES
            lines.append(f"- **{id_}** ({len(fs)})")
            for f in fs[:limit]:
                w = f["widths"]
                at = f" [{', '.join(map(str, w))}px]" if w and len(w) < len(WIDTHS) else ""
                lines.append(f"  - {f['msg']}{': ' + f['where'] if f['where'] else ''}{at}")
            if len(fs) > limit:
                lines.append(f"  - and {len(fs) - limit} more")
    lines += ["", "## Heading outline", ""] + [f"- {h}" for h in info["headings"]]
    if out:
        lines += ["", f"Screenshots: {out}. Look at them; numbers cannot judge a composition."]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description="Render a landing page and measure it.")
    ap.add_argument("target", help="HTML file or http(s) address")
    ap.add_argument("--out", help="folder for screenshots and report")
    ap.add_argument("--json", action="store_true", help="print JSON instead of Markdown")
    a = ap.parse_args()
    target = a.target
    if not re.match(r"https?://", target):
        path = Path(target).resolve()
        if not path.is_file():
            print(f"File not found: {path}", file=sys.stderr)
            return 2
        target = path.as_uri()
    out = Path(a.out) if a.out else None
    if out:
        out.mkdir(parents=True, exist_ok=True)
    try:
        findings, info = audit(target, out)
    except ImportError:
        print("Playwright is missing. Run: pip install playwright && playwright install chromium", file=sys.stderr)
        return 2
    except Exception as exc:
        print(f"Could not audit the page: {exc}", file=sys.stderr)
        return 2
    text = json.dumps({"findings": findings, "info": info}, indent=2, ensure_ascii=False) if a.json else report(a.target, findings, info, out)
    if out:
        (out / ("audit.json" if a.json else "audit.md")).write_text(text, encoding="utf-8")
    print(text)
    return 1 if any(f["level"] == "error" for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
