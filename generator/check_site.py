#!/usr/bin/env python3
"""يفحص الموقع الناتج: كل رابط/صورة/ملف داخلي موجود، خريطة الموقع مطابقة، JSON-LD صالح، الوسوم متوازنة، عناصر SEO الأساسية."""
import json, os, re, sys
from html.parser import HTMLParser
from urllib.parse import urlparse, urljoin, unquote

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "GitHubPages"))
cfg = json.load(open(os.path.join(os.path.dirname(__file__), "config.json"), encoding="utf-8"))
BASE = cfg["base_url"].rstrip("/") + "/"
BASE_PATH = urlparse(BASE).path
VOID = {"meta", "link", "img", "br", "hr", "input"}
errors = []

def local(url_path):
    p = unquote(url_path)
    if p.startswith(BASE_PATH): p = p[len(BASE_PATH):]
    full = os.path.join(ROOT, p.lstrip("/"))
    if os.path.isdir(full): full = os.path.join(full, "index.html")
    return full

class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.stack = []; s.links = []; s.ids = set(); s.jsonld = []; s._ld = False; s.title = ""; s._t = False
        s.meta = {}; s.canonical = None; s.h1 = 0; s.imgs_no_alt = 0
    def handle_starttag(s, t, a):
        d = dict(a)
        if t not in VOID: s.stack.append(t)
        if "id" in d: s.ids.add(d["id"])
        if t == "a" and "href" in d: s.links.append(d["href"])
        if t == "img":
            s.links.append(d.get("src", ""))
            if "alt" not in d: s.imgs_no_alt += 1
        if t == "link" and "href" in d: s.links.append(d["href"])
        if t == "script" and "src" in d: s.links.append(d["src"])
        if t == "link" and d.get("rel") == "canonical": s.canonical = d["href"]
        if t == "meta" and ("name" in d or "property" in d): s.meta[d.get("name") or d.get("property")] = d.get("content", "")
        if t == "script" and d.get("type") == "application/ld+json": s._ld = True; s.jsonld.append("")
        if t == "title": s._t = True
        if t == "h1": s.h1 += 1
    def handle_endtag(s, t):
        if t == "script": s._ld = False
        if t == "title": s._t = False
        if t in VOID: return
        if s.stack and s.stack[-1] == t: s.stack.pop()
        else: errors.append(f"tag mismatch </{t}> (stack top {s.stack[-1:]})")
    def handle_data(s, data):
        if s._ld: s.jsonld[-1] += data
        if s._t: s.title += data

pages = [os.path.join(r, f) for r, _, fs in os.walk(ROOT) for f in fs if f.endswith(".html")]
for pg in sorted(pages):
    rel = os.path.relpath(pg, ROOT).replace(os.sep, "/")
    p = P(); p.feed(open(pg, encoding="utf-8").read())
    if p.stack: errors.append(f"{rel}: unclosed {p.stack}")
    is404 = rel == "404.html"
    page_url = BASE_PATH + ("" if rel == "index.html" else rel[:-len("index.html")] if rel.endswith("/index.html") else rel)
    for l in p.links:
        if l.startswith(("mailto:", "tel:", "http://", "https://", "data:")) or l == "": continue
        path, _, frag = l.partition("#")
        target = page_url if path == "" else urljoin(page_url, path)
        full = local(target)
        if not os.path.isfile(full): errors.append(f"{rel}: broken link {l!r} -> {os.path.relpath(full, ROOT)}")
        elif frag and full.endswith(".html"):
            q = P(); q.feed(open(full, encoding="utf-8").read())
            if frag not in q.ids: errors.append(f"{rel}: missing anchor #{frag} in {os.path.relpath(full, ROOT)}")
    for j in p.jsonld:
        try: json.loads(j)
        except Exception as ex: errors.append(f"{rel}: bad JSON-LD {ex}")
    if not p.title.strip(): errors.append(f"{rel}: empty title")
    if len(p.meta.get("description", "")) < 40: errors.append(f"{rel}: short description")
    if len(p.meta.get("description", "")) > 200: errors.append(f"{rel}: description > 200 chars ({len(p.meta['description'])})")
    if not is404 and not p.canonical: errors.append(f"{rel}: no canonical")
    if not is404 and p.canonical and not p.canonical.startswith(BASE): errors.append(f"{rel}: canonical off-base {p.canonical}")
    if p.h1 != 1: errors.append(f"{rel}: h1 count {p.h1}")
    if p.imgs_no_alt: errors.append(f"{rel}: {p.imgs_no_alt} img without alt attribute")
    for k in ("og:title", "og:image", "twitter:card"):
        if k not in p.meta: errors.append(f"{rel}: missing {k}")
    print(f"{rel:28s} title={len(p.title):3d}c desc={len(p.meta.get('description','')):3d}c ld={len(p.jsonld)} links={len(p.links)}")

sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
locs = re.findall(r"<loc>(.*?)</loc>", sm)
for u in locs:
    if not os.path.isfile(local(urlparse(u).path)): errors.append(f"sitemap URL has no file: {u}")
expected = {BASE + ("" if f == "index.html" else f[:-len("index.html")]) for f in [os.path.relpath(p, ROOT).replace(os.sep, "/") for p in pages] if f != "404.html"}
if set(locs) != expected: errors.append(f"sitemap mismatch: extra={set(locs)-expected} missing={expected-set(locs)}")
if f"Sitemap: {BASE}sitemap.xml" not in open(os.path.join(ROOT, "robots.txt")).read(): errors.append("robots.txt lacks Sitemap line")
for f in ("favicon.ico", ".nojekyll", "shared/img/og-image.png"):
    if not os.path.isfile(os.path.join(ROOT, f)): errors.append(f"missing {f}")
total = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(ROOT) for f in fs)
print(f"\nsitemap URLs: {len(locs)} | total size: {total/1024:.0f} KB")
print("ERRORS:" if errors else "ALL CHECKS PASSED", *errors, sep="\n  " if errors else "")
sys.exit(1 if errors else 0)
