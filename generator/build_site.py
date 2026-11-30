#!/usr/bin/env python3
"""
مولّد موقع الشركة (GitHub Pages). يقرأ config.json ويكتب الموقع الجاهز في ../GitHubPages
لإضافة تطبيق جديد: أضف كائناً في "apps" داخل config.json (وصور في source/) ثم شغّل:  python3 build_site.py
ينتج لكل تطبيق مجلداً مستقلاً: /<id>/ (صفحة التطبيق) و/<id>/privacy/ و/<id>/delete/
"""
import html, json, os, shutil
from urllib.parse import urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(HERE, "config.json"), encoding="utf-8"))
OUT = os.path.abspath(os.path.join(HERE, "..", "GitHubPages"))
BASE = CFG["base_url"].rstrip("/") + "/"
BASE_PATH = urlparse(BASE).path
C = CFG["company"]
TODAY = CFG["updated"]
YEAR = TODAY[:4]


def e(s): return html.escape(s, quote=True)
def B(en, ar): return f'<span class="en" lang="en" dir="ltr">{en}</span><span class="ar" lang="ar" dir="rtl">{ar}</span>'
def BB(en, ar): return f'<div class="en" lang="en" dir="ltr">{en}</div><div class="ar" lang="ar" dir="rtl">{ar}</div>'
def write(rel, text):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(text)
def jl(d): return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + "</script>"

CO_EN, CO_AR = C["name_en"], C["name_ar"]
EMAIL = C["email"]

CSS = r"""
:root{--bg:#f6f6fb;--surface:#fff;--text:#15152a;--muted:#585872;--line:#e4e4ef;--brand:#d81b60;--brand2:#2b59d9;--link:#2347b8;--badge-bg:rgba(43,89,217,.12);--badge-fg:#2b59d9;--shadow:0 10px 30px rgba(20,20,60,.08);--radius:18px}
@media (prefers-color-scheme:dark){:root{--bg:#0d0d18;--surface:#161625;--text:#f0f0fa;--muted:#a8a8c4;--line:#26263c;--link:#8fb0ff;--badge-bg:rgba(120,160,255,.16);--badge-fg:#9db8ff;--shadow:0 10px 30px rgba(0,0,0,.45)}}
*{box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans Arabic","Noto Naskh Arabic",Tahoma,Arial,sans-serif;background:var(--bg);color:var(--text);line-height:1.75}
html[data-lang="ar"] .en{display:none!important}
html[data-lang="en"] .ar{display:none!important}
img{max-width:100%;height:auto}
a{color:var(--link)}
:focus-visible{outline:3px solid var(--link);outline-offset:3px;border-radius:6px}
.skip{position:absolute;inset-inline-start:-999px;top:8px;background:var(--surface);color:var(--text);padding:8px 14px;border-radius:8px;z-index:50}
.skip:focus{inset-inline-start:12px}
.wrap{max-width:1080px;margin-inline:auto;padding-inline:20px}
.site-header{position:sticky;top:0;z-index:20;background:var(--bg);border-bottom:1px solid var(--line)}
@supports (backdrop-filter:blur(8px)){.site-header{background:color-mix(in srgb,var(--bg) 80%,transparent);backdrop-filter:blur(12px)}}
.bar{display:flex;align-items:center;gap:16px;min-height:64px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--text);font-weight:800}
.brand img{width:40px;height:40px}
nav{margin-inline-start:auto;display:flex;gap:6px}
nav a{color:var(--muted);text-decoration:none;padding:6px 12px;border-radius:10px;font-weight:600}
nav a:hover{color:var(--text);background:var(--line)}
.lang{border:1px solid var(--line);background:var(--surface);color:var(--text);border-radius:999px;padding:6px 16px;font-weight:800;cursor:pointer;font-family:inherit}
.hero{background:linear-gradient(135deg,#1b1038 0%,#2a1c63 48%,#0f3d7a 100%);color:#fff;overflow:hidden}
.hero .wrap{display:grid;grid-template-columns:1.1fr .9fr;gap:30px;align-items:center;padding-block:58px}
.hero h1{font-size:clamp(2rem,5vw,3.3rem);line-height:1.15;margin:0 0 12px}
.hero p{color:#d6d9f5;font-size:1.12rem;max-width:34em;margin:0 0 22px}
.hero-art{position:relative;display:grid;place-items:center}
.hero-art::before{content:"";position:absolute;width:78%;aspect-ratio:1;border-radius:50%;background:radial-gradient(circle,rgba(123,211,72,.30),rgba(216,27,96,.20) 45%,transparent 70%);filter:blur(6px)}
.hero-art img{position:relative;width:min(380px,82%);filter:drop-shadow(0 14px 30px rgba(0,0,0,.4))}
.actions{display:flex;flex-wrap:wrap;gap:12px}
.btn{display:inline-flex;align-items:center;gap:8px;padding:12px 24px;border-radius:999px;font-weight:800;text-decoration:none;border:2px solid transparent;font-family:inherit;font-size:1rem}
.btn-primary{background:linear-gradient(90deg,var(--brand),#ff6a3d);color:#fff}
.btn-ghost{border-color:rgba(255,255,255,.55);color:#fff}
.btn-outline{border-color:var(--line);background:var(--surface);color:var(--text)}
.btn[aria-disabled="true"]{opacity:.65;pointer-events:none}
section{padding-block:58px}
section.alt{background:var(--surface);border-block:1px solid var(--line)}
h2{font-size:1.7rem;margin:0 0 8px;line-height:1.3}
.lead{color:var(--muted);max-width:46em;margin:0 0 26px}
.grid{display:grid;gap:18px}
.apps{grid-template-columns:repeat(auto-fill,minmax(290px,1fr))}
.features{grid-template-columns:repeat(auto-fit,minmax(250px,1fr))}
.steps{grid-template-columns:repeat(auto-fit,minmax(230px,1fr))}
.card{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);padding:22px;box-shadow:var(--shadow)}
section.alt .card{background:var(--bg)}
.app-card{display:flex;flex-direction:column;gap:12px}
.app-head{display:flex;gap:14px;align-items:center}
.app-head img{width:68px;height:68px;border-radius:16px;flex:none}
.app-head h3{margin:0;font-size:1.25rem}
.app-head p{margin:0;color:var(--muted);font-size:.95rem}
.badge{display:inline-block;font-size:.8rem;font-weight:800;padding:3px 12px;border-radius:999px;background:var(--badge-bg);color:var(--badge-fg)}
.card-links{display:flex;gap:10px;flex-wrap:wrap;margin-top:auto}
.card-links .btn{padding:8px 18px;font-size:.92rem}
.more{display:grid;place-items:center;text-align:center;color:var(--muted);border-style:dashed;box-shadow:none}
.more img{width:84px;opacity:.55;margin-bottom:6px}
.icon{font-size:1.8rem;line-height:1}
.card h3{margin:.4rem 0 .3rem;font-size:1.1rem}
.card p{margin:0;color:var(--muted)}
.num{display:inline-grid;place-items:center;width:38px;height:38px;border-radius:50%;background:linear-gradient(135deg,var(--brand),var(--brand2));color:#fff;font-weight:800;margin-bottom:6px}
.contact-list{display:grid;gap:12px;list-style:none;padding:0;margin:0 0 20px}
.contact-list a{font-weight:700}
.app-hero{background:linear-gradient(135deg,#0a1c2e 0%,#0b3a4a 100%);color:#fff}
.app-hero .wrap{display:flex;gap:26px;align-items:center;padding-block:46px;flex-wrap:wrap}
.app-hero img.icon-lg{width:132px;height:132px;border-radius:30px;box-shadow:0 14px 34px rgba(0,0,0,.45)}
.app-hero h1{margin:0 0 6px;font-size:clamp(2rem,5vw,3rem);line-height:1.15}
.app-hero p{margin:0 0 16px;color:#cfe3ea;max-width:36em;font-size:1.08rem}
.banner{border-radius:var(--radius);overflow:hidden;border:1px solid var(--line);box-shadow:var(--shadow)}
.banner img{display:block;width:100%}
details{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:4px 18px;margin-bottom:10px}
summary{cursor:pointer;font-weight:700;padding:12px 0}
details p{margin:0 0 14px;color:var(--muted)}
.doc{max-width:780px;padding-block:44px}
.doc h1{font-size:2rem;margin:0 0 4px;line-height:1.25}
.doc h2{font-size:1.25rem;margin:2rem 0 .4rem}
.doc p,.doc li{color:var(--text)}
.doc .meta{color:var(--muted);margin-bottom:1.4rem}
.doc ol{padding-inline-start:1.4rem}
.doc .note{border-inline-start:4px solid var(--brand2);background:var(--surface);border-radius:10px;padding:12px 16px;margin:16px 0}
.crumbs{font-size:.92rem;color:var(--muted);margin-bottom:10px}
.crumbs a{color:var(--muted)}
.site-footer{border-top:1px solid var(--line);padding-block:34px;color:var(--muted);font-size:.95rem}
.foot{display:flex;flex-wrap:wrap;gap:22px;justify-content:space-between;align-items:flex-start}
.foot a{color:var(--muted);text-decoration:none;font-weight:600}
.foot a:hover{color:var(--text);text-decoration:underline}
.foot ul{list-style:none;margin:0;padding:0;display:grid;gap:6px}
.foot strong{color:var(--text)}
@media (max-width:760px){
 .hero .wrap{grid-template-columns:1fr;padding-block:36px}
 .hero-art{order:-1}.hero-art img{width:min(260px,70%)}
 nav{order:3;width:100%;justify-content:space-around;margin:0 0 8px}
 .lang{margin-inline-start:auto}
 section{padding-block:40px}
}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""

JS = r"""
(function () {
  var root = document.documentElement, KEY = 'site-lang';
  function apply(l) {
    root.setAttribute('data-lang', l); root.lang = l; root.dir = (l === 'ar' ? 'rtl' : 'ltr');
    var b = document.getElementById('lang'); if (b) b.textContent = (l === 'ar' ? 'EN' : 'عربي');
  }
  var saved = null; try { saved = localStorage.getItem(KEY); } catch (e) {}
  var first = saved || (((navigator.language || '').toLowerCase().indexOf('ar') === 0) ? 'ar' : 'en');
  apply(first);
  document.addEventListener('DOMContentLoaded', function () {
    apply(root.getAttribute('data-lang'));
    var b = document.getElementById('lang');
    if (b) b.addEventListener('click', function () {
      var n = root.getAttribute('data-lang') === 'ar' ? 'en' : 'ar'; apply(n);
      try { localStorage.setItem(KEY, n); } catch (e) {}
    });
    var y = document.getElementById('year'); if (y) y.textContent = new Date().getFullYear();
  });
})();
"""


def page(*, depth, path, title_en, title_ar, desc_en, desc_ar, body, ld=None, og="shared/img/og-image.png", is404=False, index=True):
    rel = BASE_PATH if is404 else "../" * depth
    home = rel if rel else "./"
    url = BASE + path
    title = f"{title_en} | {title_ar}"
    desc = f"{desc_en} — {desc_ar}"
    ld_html = "".join(jl(x) for x in (ld or []))
    verify = f'<meta name="google-site-verification" content="{e(CFG["google_site_verification"])}">\n' if CFG.get("google_site_verification") else ""
    robots = "" if index else '<meta name="robots" content="noindex">\n'
    canon = "" if is404 else f'<link rel="canonical" href="{e(url)}">\n'
    ogimg = BASE + og
    nav_a = lambda a, en, ar: f'<a href="{rel}{a}">{B(en, ar)}</a>'
    return f"""<!doctype html>
<html lang="ar" dir="rtl" data-lang="ar">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{canon}{robots}{verify}<meta name="theme-color" content="#1b1038">
<link rel="icon" href="{rel}favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{rel}shared/img/favicon-32.png">
<link rel="apple-touch-icon" href="{rel}shared/img/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{e(CO_EN)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{e(url)}">
<meta property="og:image" content="{e(ogimg)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{e(ogimg)}">
<link rel="stylesheet" href="{rel}shared/css/site.css">
<noscript><style>html[data-lang] .en,html[data-lang] .ar{{display:revert!important}}</style></noscript>
<script src="{rel}shared/js/site.js"></script>
{ld_html}
</head>
<body>
<a class="skip" href="#main">{B("Skip to content", "انتقل إلى المحتوى")}</a>
<header class="site-header"><div class="wrap bar">
  <a class="brand" href="{home}"><img src="{rel}shared/img/logo-96.png" alt="" width="40" height="40"><span>{B(e(CO_EN), e(CO_AR))}</span></a>
  <nav aria-label="Main">{nav_a("#apps", "Apps", "التطبيقات")}{nav_a("#about", "About", "عن الشركة")}{nav_a("#contact", "Contact", "تواصل")}</nav>
  <button id="lang" class="lang" type="button" aria-label="Switch language / تغيير اللغة">EN</button>
</div></header>
<main id="main">
{body}
</main>
{footer(rel)}
</body>
</html>
"""


def footer(rel):
    app_links = "".join(
        f'<li><a href="{rel}{a["id"]}/privacy/">{B(e(a["name"]) + " — Privacy Policy", e(a["name"]) + " — سياسة الخصوصية")}</a></li>'
        f'<li><a href="{rel}{a["id"]}/delete/">{B(e(a["name"]) + " — Delete app &amp; data", e(a["name"]) + " — حذف التطبيق والبيانات")}</a></li>'
        for a in CFG["apps"])
    return f"""<footer class="site-footer"><div class="wrap foot">
  <div><strong>{B(e(CO_EN), e(CO_AR))}</strong><br>© <span id="year">{YEAR}</span> {B("All rights reserved.", "جميع الحقوق محفوظة.")}</div>
  <ul>{app_links}<li><a href="{rel}privacy/">{B("Website privacy", "خصوصية الموقع")}</a></li></ul>
  <ul><li><a href="mailto:{e(EMAIL)}">{e(EMAIL)}</a></li><li><a href="tel:{e(C['phone_tel'])}" dir="ltr">{e(C['phone_display'])}</a></li><li><a href="{e(C['github'])}" rel="noopener">GitHub</a></li></ul>
</div></footer>"""


def crumbs(rel, items):
    parts = [f'<a href="{rel if rel else "./"}">{B("Home", "الرئيسية")}</a>'] + items
    return '<div class="crumbs">' + " › ".join(parts) + "</div>"


def breadcrumb_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}


def build_home():
    cards = ""
    for a in CFG["apps"]:
        soon = a["status"] != "live"
        badge = B("Coming soon on Google Play", "قريباً على Google Play") if soon else B("Available on Google Play", "متوفر على Google Play")
        cards += f"""<article class="card app-card">
  <div class="app-head"><img src="{a['id']}/img/icon-512.png" alt="{e(a['name'])}" width="68" height="68" loading="lazy">
   <div><h3>{e(a['name'])}</h3><p>{B(e(a['tagline_en']), e(a['tagline_ar']))}</p></div></div>
  <span class="badge">{badge}</span>
  <p>{B(e(a['short_en']), e(a['short_ar']))}</p>
  <div class="card-links"><a class="btn btn-primary" href="{a['id']}/">{B("Details", "التفاصيل")}</a>
   <a class="btn btn-outline" href="{a['id']}/privacy/">{B("Privacy", "الخصوصية")}</a></div>
</article>"""
    cards += f"""<article class="card more"><div><img src="shared/img/logo-192.png" alt="" width="84" height="84" loading="lazy">
  <p>{B("More apps are on the way.", "المزيد من التطبيقات قادم.")}</p></div></article>"""
    about = [
        ("🎯", "Focused", "مركّزة", "Each app does one job and does it well, without clutter.", "كل تطبيق يؤدي مهمة واحدة ويتقنها، بلا ازدحام."),
        ("🔐", "Private by design", "خصوصية بالتصميم", "Apps collect as little data as possible, and every app has its own clear privacy policy.", "تجمع التطبيقات أقل قدر ممكن من البيانات، ولكل تطبيق سياسة خصوصية واضحة."),
        ("🧾", "Transparent", "شفافة", "Clear descriptions, honest limits, and simple steps to delete an app and its data.", "وصف واضح وحدود صريحة وخطوات بسيطة لحذف التطبيق وبياناته."),
    ]
    about_html = "".join(f'<div class="card"><div class="icon" aria-hidden="true">{i}</div><h3>{B(en, ar)}</h3><p>{B(e(d_en), e(d_ar))}</p></div>' for i, en, ar, d_en, d_ar in about)
    body = f"""<section class="hero"><div class="wrap">
 <div><h1>{B(e(CO_EN), e(CO_AR))}</h1>
  <p>{B(e(C['tagline_en']) + ". Fast, simple and respectful of your privacy.", e(C['tagline_ar']) + ". سريعة وبسيطة وتحترم خصوصيتك.")}</p>
  <div class="actions"><a class="btn btn-primary" href="#apps">{B("Explore apps", "استكشف التطبيقات")}</a>
  <a class="btn btn-ghost" href="#contact">{B("Contact", "تواصل معنا")}</a></div></div>
 <div class="hero-art"><img src="shared/img/logo-512.png" alt="{e(CO_EN)} logo" width="380" height="380"></div>
</div></section>
<section id="apps"><div class="wrap"><h2>{B("Our apps", "تطبيقاتنا")}</h2>
 <p class="lead">{B("Android apps built for one purpose each.", "تطبيقات أندرويد، لكلٍّ منها غرض واحد.")}</p>
 <div class="grid apps">{cards}</div></div></section>
<section id="about" class="alt"><div class="wrap"><h2>{B("About", "عن الشركة")}</h2>
 <p class="lead">{B("We build focused Android apps with clear behaviour and careful handling of your data.", "نبني تطبيقات أندرويد مركّزة بسلوك واضح وتعامل حذر مع بياناتك.")}</p>
 <div class="grid features">{about_html}</div></div></section>
<section id="contact"><div class="wrap"><h2>{B("Contact", "تواصل معنا")}</h2>
 <p class="lead">{B("Questions, support or privacy requests? Write to us and we will reply.", "أسئلة أو دعم أو طلبات خصوصية؟ راسلنا وسنردّ عليك.")}</p>
 <ul class="contact-list">
  <li>✉️ <a href="mailto:{e(EMAIL)}">{e(EMAIL)}</a></li>
  <li>📞 <a href="tel:{e(C['phone_tel'])}" dir="ltr">{e(C['phone_display'])}</a></li>
  <li>💻 <a href="{e(C['github'])}" rel="noopener">github.com/belalmomani</a></li></ul>
 <a class="btn btn-primary" href="mailto:{e(EMAIL)}">{B("Send an email", "أرسل بريداً")}</a></div></section>"""
    org = {"@context": "https://schema.org", "@type": "Organization", "name": CO_EN, "alternateName": CO_AR, "url": BASE,
           "logo": BASE + "shared/img/logo-512.png", "email": EMAIL, "telephone": C["phone_tel"], "sameAs": [C["github"]]}
    site = {"@context": "https://schema.org", "@type": "WebSite", "name": CO_EN, "url": BASE, "inLanguage": ["ar", "en"]}
    write("index.html", page(depth=0, path="", title_en=f"{CO_EN} — {C['tagline_en']}", title_ar=f"{CO_AR} — {C['tagline_ar']}",
          desc_en=f"Android apps by {CO_EN}: {', '.join(a['name'] for a in CFG['apps'])}. Privacy policies and app deletion guides.",
          desc_ar=f"تطبيقات أندرويد من {CO_AR}: {'، '.join(a['name'] for a in CFG['apps'])}. سياسات الخصوصية وأدلة حذف التطبيق.",
          body=body, ld=[org, site]))


def build_site_privacy():
    apps_li = "".join(f'<li><a href="../{a["id"]}/privacy/">{e(a["name"])}</a></li>' for a in CFG["apps"])
    body = f"""<div class="wrap doc">{crumbs("../", [B("Website privacy", "خصوصية الموقع")])}
<h1>{B("Website privacy", "خصوصية الموقع")}</h1>
<p class="meta">{B("Effective: " + TODAY, "سارية من: " + TODAY)}</p>
{BB("<h2>What this website collects</h2><p>This website does not use cookies, analytics, advertising or tracking scripts, and it does not collect personal data. Your language choice is saved only in your own browser (local storage) to remember your preference.</p><h2>Hosting</h2><p>The site is hosted on GitHub Pages. GitHub may process technical data such as IP addresses in its server logs under its own privacy statement.</p><h2>If you contact us</h2><p>If you email us, we use your message and email address only to reply to you.</p><h2>App privacy policies</h2><p>Each app has its own privacy policy:</p><ul>" + apps_li + "</ul><h2>Contact</h2><p>" + e(CO_EN) + " — <a href=\"mailto:" + e(EMAIL) + "\">" + e(EMAIL) + "</a></p>",
    "<h2>ما الذي يجمعه هذا الموقع</h2><p>لا يستخدم هذا الموقع ملفات تعريف الارتباط ولا التحليلات ولا الإعلانات ولا نصوص التتبع، ولا يجمع بيانات شخصية. يُحفظ اختيار اللغة في متصفحك أنت فقط (التخزين المحلي) لتذكّر تفضيلك.</p><h2>الاستضافة</h2><p>يُستضاف الموقع على GitHub Pages، وقد تعالج GitHub بيانات تقنية مثل عناوين IP في سجلات خوادمها وفق بيان الخصوصية الخاص بها.</p><h2>إن تواصلت معنا</h2><p>إن راسلتنا بالبريد فنستخدم رسالتك وبريدك للردّ عليك فقط.</p><h2>سياسات خصوصية التطبيقات</h2><p>لكل تطبيق سياسة خصوصية خاصة به:</p><ul>" + apps_li + "</ul><h2>التواصل</h2><p>" + e(CO_AR) + " — <a href=\"mailto:" + e(EMAIL) + "\">" + e(EMAIL) + "</a></p>")}
</div>"""
    write("privacy/index.html", page(depth=1, path="privacy/", title_en="Website privacy", title_ar="خصوصية الموقع",
          desc_en=f"Privacy information for the {CO_EN} website.", desc_ar=f"معلومات الخصوصية لموقع {CO_AR}.", body=body,
          ld=[breadcrumb_ld([("Home", BASE), ("Website privacy", BASE + "privacy/")])]))


def policy_sections(app):
    ads = app.get("ads", False)
    n = e(app["name"])
    if ads:
        collect_en = f"{n} itself has no accounts and does not upload your videos or files. In this version, the advertising service described under “Advertising” collects the data listed there."
        collect_ar = f"لا يملك {n} حسابات ولا يرفع فيديوهاتك أو ملفاتك. وفي هذه النسخة تجمع خدمة الإعلانات الموضّحة في قسم «الإعلانات» البيانات المذكورة هناك."
        perms_en = f"{n} does not request location, storage, contacts, camera or microphone permissions. This version needs internet access (and the Android advertising ID permission) to load ads."
        perms_ar = f"لا يطلب {n} أذونات الموقع أو التخزين أو جهات الاتصال أو الكاميرا أو الميكروفون. تحتاج هذه النسخة إلى الإنترنت (وإلى إذن معرّف الإعلان في أندرويد) لتحميل الإعلانات."
    else:
        collect_en = f"<b>{n} does not collect, transmit or share personal data.</b> The app has no accounts, no analytics, no advertising and no crash-reporting service, and it does not need internet access."
        collect_ar = f"<b>لا يجمع {n} بيانات شخصية ولا يرسلها ولا يشاركها.</b> لا توجد حسابات ولا تحليلات ولا إعلانات ولا خدمة تقارير أعطال، ولا يحتاج التطبيق إلى الإنترنت."
        perms_en = f"{n} does not request any permissions. Files are selected through Android’s system file picker."
        perms_ar = f"لا يطلب {n} أي أذونات. تُختار الملفات عبر منتقي الملفات في النظام."
    en = [
        ("Overview", f"<p>{n} (“the app”) is an Android app that splits videos stored on your device into separate parts. This policy explains what information the app handles.</p>"),
        ("Information we collect", f"<p>{collect_en}</p>"),
        ("Your videos", f"<p>Videos are processed only on your device. You choose files with Android’s system file picker; the app reads them to show a preview and to cut them. Exported parts are saved on your device (in the Movies/{n} folder on Android 10 and later). Your videos are never uploaded by {n}.</p>"),
        ("Data stored on your device", "<p>Temporary files created during export are deleted when each part finishes or is cancelled.</p><p>A small diagnostic log (export_log.txt) is kept in the app’s private storage. It contains technical details such as the device model, Android version, library version and the result of each export. It is not sent anywhere and is removed when you clear the app’s data or uninstall it.</p><p>If you make an ads choice (ads version only), the choice is stored locally.</p>"),
        ("Permissions", f"<p>{perms_en}</p>"),
        ("Children", f"<p>{n} is not directed to children and does not knowingly collect information from anyone.</p>"),
        ("Deleting your data", "<p>See <a href=\"../delete/\">Delete app and data</a> for step-by-step instructions.</p>"),
        ("Changes to this policy", "<p>If this policy changes, the new version will be posted at this address with a new effective date.</p>"),
        ("Contact", f"<p>{e(CO_EN)} — <a href=\"mailto:{e(EMAIL)}\">{e(EMAIL)}</a></p>"),
    ]
    ar = [
        ("نظرة عامة", f"<p>{n} («التطبيق») تطبيق أندرويد يقسّم مقاطع الفيديو المخزّنة على جهازك إلى أجزاء مستقلة. توضّح هذه السياسة المعلومات التي يتعامل معها التطبيق.</p>"),
        ("المعلومات التي نجمعها", f"<p>{collect_ar}</p>"),
        ("فيديوهاتك", f"<p>تُعالَج الفيديوهات على جهازك فقط. تختار الملفات عبر منتقي الملفات في النظام، ويقرؤها التطبيق لعرض المعاينة وللقص. تُحفَظ الأجزاء المصدَّرة على جهازك (في مجلد Movies/{n} على أندرويد 10 فما فوق). لا يرفع {n} فيديوهاتك أبداً.</p>"),
        ("البيانات المخزّنة على جهازك", "<p>تُحذف الملفات المؤقتة التي تُنشأ أثناء التصدير عند اكتمال كل جزء أو إلغائه.</p><p>يُحفظ سجل تشخيص صغير (export_log.txt) في التخزين الخاص بالتطبيق، يحوي تفاصيل تقنية مثل طراز الجهاز وإصدار أندرويد وإصدار المكتبة ونتيجة كل تصدير. لا يُرسل إلى أي جهة ويُحذف عند مسح بيانات التطبيق أو إزالته.</p><p>إن اخترتَ إعدادات الإعلانات (في نسخة الإعلانات فقط) فيُخزَّن اختيارك محلياً.</p>"),
        ("الأذونات", f"<p>{perms_ar}</p>"),
        ("الأطفال", f"<p>{n} غير موجّه للأطفال ولا يجمع عمداً معلومات من أحد.</p>"),
        ("حذف بياناتك", "<p>راجع صفحة <a href=\"../delete/\">حذف التطبيق والبيانات</a> للخطوات.</p>"),
        ("تغييرات هذه السياسة", "<p>عند تغيّر السياسة تُنشر النسخة الجديدة على هذا العنوان مع تاريخ سريان جديد.</p>"),
        ("التواصل", f"<p>{e(CO_AR)} — <a href=\"mailto:{e(EMAIL)}\">{e(EMAIL)}</a></p>"),
    ]
    if ads:
        en.insert(4, ("Advertising (this version only)",
            "<p>This version shows a banner ad on the home screen, provided by Start.io (<a href=\"https://www.start.io/policy/privacy-policy/\" rel=\"noopener\">Start.io Privacy Policy</a>). No ads are shown while you split or export.</p>"
            "<p>Start.io’s software in the app may collect and share with advertisers and data partners information such as your device’s advertising ID, IP address, approximate location, device and network details (for example model, operating system, carrier and connection type), and your interactions with ads. Start.io states in its own materials that it may also collect additional data such as lists of apps, paired Bluetooth devices and device sensor data. The app does not request location or Bluetooth permissions and does not give Start.io access to your videos or files.</p>"
            "<p>Your choices: on first launch, and any time from “Privacy and ads” on the home screen, you can choose personalized ads or non-personalized ads. Some device data may still be processed to deliver and measure ads. You can reset or delete your advertising ID in Android Settings (Privacy → Ads). Depending on where you live (for example EEA/UK or California) you may have rights to access, delete, or object to the processing of your data; to exercise them contact Start.io at privacy@start.io, and contact us for questions about the app.</p>"
            "<p>Start.io states that it does not collect data from apps designated for children. This app is not designed for children.</p>"))
        ar.insert(4, ("الإعلانات (في هذه النسخة فقط)",
            "<p>تعرض هذه النسخة لافتة إعلانية في الشاشة الرئيسية يقدّمها Start.io (<a href=\"https://www.start.io/policy/privacy-policy/\" rel=\"noopener\">سياسة خصوصية Start.io</a>). لا تظهر إعلانات أثناء التقسيم أو التصدير.</p>"
            "<p>قد تجمع برمجيات Start.io داخل التطبيق وتشارك مع المعلنين وشركاء البيانات معلومات مثل معرّف الإعلان في جهازك وعنوان IP وموقعاً تقريبياً وتفاصيل الجهاز والشبكة (مثل الطراز ونظام التشغيل والناقل ونوع الاتصال) وتفاعلك مع الإعلانات. ويذكر Start.io في موادّه أنه قد يجمع أيضاً بيانات إضافية مثل قوائم التطبيقات وأجهزة البلوتوث المقترنة وبيانات حساسات الجهاز. لا يطلب التطبيق أذونات الموقع أو البلوتوث ولا يمنح Start.io وصولاً إلى فيديوهاتك أو ملفاتك.</p>"
            "<p>خياراتك: عند أول تشغيل، وفي أي وقت من «الخصوصية والإعلانات» في الشاشة الرئيسية، يمكنك اختيار إعلانات مخصّصة أو غير مخصّصة. وقد تستمر معالجة بعض بيانات الجهاز لتقديم الإعلانات وقياسها. يمكنك إعادة ضبط معرّف الإعلان أو حذفه من إعدادات أندرويد (الخصوصية ← الإعلانات). وبحسب مكان إقامتك (مثل المنطقة الاقتصادية الأوروبية والمملكة المتحدة أو كاليفورنيا) قد تكون لك حقوق الاطلاع والحذف والاعتراض على معالجة بياناتك؛ لممارستها تواصل مع Start.io على privacy@start.io، وتواصل معنا لأي استفسار عن التطبيق.</p>"
            "<p>يذكر Start.io أنه لا يجمع بيانات من التطبيقات المخصصة للأطفال. وهذا التطبيق غير موجّه للأطفال.</p>"))
    return en, ar


def build_app(a):
    aid, name = a["id"], e(a["name"])
    os.makedirs(os.path.join(OUT, aid, "img"), exist_ok=True)
    shutil.copy(os.path.join(HERE, a["icon"]), os.path.join(OUT, aid, "img", "icon-512.png"))
    shutil.copy(os.path.join(HERE, a["feature"]), os.path.join(OUT, aid, "img", "feature-1024x500.png"))
    soon = a["status"] != "live"
    status_badge = B("Coming soon on Google Play", "قريباً على Google Play") if soon else B("Available on Google Play", "متوفر على Google Play")
    play_btn = (f'<a class="btn btn-primary" aria-disabled="true" href="#features">{B("Coming soon on Google Play", "قريباً على Google Play")}</a>'
                if soon else f'<a class="btn btn-primary" href="{e(a["play_url"])}" rel="noopener">{B("Get it on Google Play", "حمّله من Google Play")}</a>')
    feats = "".join(f'<div class="card"><div class="icon" aria-hidden="true">{ic}</div><h3>{B(e(t_en), e(t_ar))}</h3><p>{B(e(d_en), e(d_ar))}</p></div>' for ic, t_en, t_ar, d_en, d_ar in a["features"])
    steps = "".join(f'<div class="card"><span class="num">{i + 1}</span><h3>{B(e(t_en), e(t_ar))}</h3><p>{B(e(d_en), e(d_ar))}</p></div>' for i, (t_en, t_ar, d_en, d_ar) in enumerate(a["steps"]))
    faq = "".join(f'<details><summary>{B(e(q_en), e(q_ar))}</summary><p>{B(e(a_en), e(a_ar))}</p></details>' for q_en, q_ar, a_en, a_ar in a["faq"])
    body = f"""<section class="app-hero"><div class="wrap">
 <img class="icon-lg" src="img/icon-512.png" alt="{name}" width="132" height="132">
 <div><div class="crumbs" style="color:#9fc4cf"><a href="../" style="color:#9fc4cf">{B("Home", "الرئيسية")}</a> › {name}</div>
  <h1>{name}</h1><p>{B(e(a['short_en']), e(a['short_ar']))}</p>
  <div class="actions">{play_btn}<a class="btn btn-ghost" href="privacy/">{B("Privacy Policy", "سياسة الخصوصية")}</a><a class="btn btn-ghost" href="delete/">{B("Delete app &amp; data", "حذف التطبيق والبيانات")}</a></div></div>
</div></section>
<section><div class="wrap"><div class="banner"><img src="img/feature-1024x500.png" alt="{name} — {e(a['tagline_en'])}" width="1024" height="500"></div></div></section>
<section id="features" class="alt"><div class="wrap"><h2>{B("Features", "المزايا")}</h2>
 <p class="lead">{B(e(a['name']) + " focuses on one job: splitting videos precisely. It is not a full video editor.", "يركّز " + e(a['name']) + " على مهمة واحدة: تقسيم الفيديو بدقة. وهو ليس محرر فيديو شاملاً.")}</p>
 <div class="grid features">{feats}</div></div></section>
<section><div class="wrap"><h2>{B("How it works", "كيف يعمل")}</h2><div class="grid steps" style="margin-top:18px">{steps}</div></div></section>
<section class="alt"><div class="wrap"><h2>{B("Privacy at a glance", "الخصوصية باختصار")}</h2>
 <p class="lead">{B("Your videos stay on your device. " + name + " has no accounts. Read the full policy for details.", "تبقى فيديوهاتك على جهازك. لا حسابات في " + name + ". اقرأ السياسة الكاملة للتفاصيل.")}</p>
 <div class="actions"><a class="btn btn-outline" href="privacy/">{B("Privacy Policy", "سياسة الخصوصية")}</a><a class="btn btn-outline" href="delete/">{B("Delete app &amp; data", "حذف التطبيق والبيانات")}</a></div></div></section>
<section><div class="wrap"><h2>{B("Questions", "أسئلة شائعة")}</h2><div style="margin-top:16px">{faq}</div></div></section>
<section class="alt"><div class="wrap"><h2>{B("Requirements and support", "المتطلبات والدعم")}</h2>
 <p class="lead">{B("Android " + e(a['android_min']) + " or later. Version " + e(a['version']) + ".", "أندرويد " + e(a['android_min']) + " فما فوق. الإصدار " + e(a['version']) + ".")}</p>
 <a class="btn btn-primary" href="mailto:{e(EMAIL)}?subject={name}%20support">{B("Contact support", "تواصل مع الدعم")}</a></div></section>"""
    app_url = BASE + aid + "/"
    sw = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": a["name"], "description": a["short_en"],
          "applicationCategory": a["category"], "operatingSystem": f"Android {a['android_min']}+", "softwareVersion": a["version"],
          "url": app_url, "image": app_url + "img/icon-512.png", "inLanguage": ["en", "ar"],
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
          "author": {"@type": "Organization", "name": CO_EN, "url": BASE}}
    if not soon and a.get("play_url"): sw["downloadUrl"] = a["play_url"]
    write(f"{aid}/index.html", page(depth=1, path=f"{aid}/", title_en=f"{a['name']} — {a['tagline_en']}", title_ar=f"{a['name']} — {a['tagline_ar']}",
          desc_en=a.get("meta_en", a["short_en"]), desc_ar=a.get("meta_ar", a["short_ar"]), body=body, og=f"{aid}/img/feature-1024x500.png",
          ld=[sw, breadcrumb_ld([("Home", BASE), (a["name"], app_url)])]))

    en, ar = policy_sections(a)
    sec = lambda items: "".join(f"<h2>{t}</h2>{b}" for t, b in items)
    pbody = f"""<div class="wrap doc">{crumbs("../../", [f'<a href="../">{name}</a>', B("Privacy Policy", "سياسة الخصوصية")])}
<h1>{name} — {B("Privacy Policy", "سياسة الخصوصية")}</h1>
<p class="meta">{B("Effective: " + TODAY, "سارية من: " + TODAY)}</p>
{BB(sec(en), sec(ar))}</div>"""
    write(f"{aid}/privacy/index.html", page(depth=2, path=f"{aid}/privacy/", title_en=f"{a['name']} Privacy Policy", title_ar=f"سياسة خصوصية {a['name']}",
          desc_en=f"Privacy policy for the {a['name']} Android app by {CO_EN}.", desc_ar=f"سياسة الخصوصية لتطبيق {a['name']} لأندرويد من {CO_AR}.", body=pbody,
          ld=[breadcrumb_ld([("Home", BASE), (a["name"], app_url), ("Privacy Policy", app_url + "privacy/")])]))

    ads_note_en = ("<h2>If your version shows ads</h2><p>Reset or delete your advertising ID: Android Settings → Privacy → Ads → Delete advertising ID. Data held by the ad provider (Start.io) is handled under its own policy; to request access or deletion contact privacy@start.io.</p>") if a.get("ads") else ""
    ads_note_ar = ("<h2>إن كانت نسختك تعرض إعلانات</h2><p>أعد ضبط معرّف الإعلان أو احذفه: إعدادات أندرويد ← الخصوصية ← الإعلانات ← حذف معرّف الإعلان. البيانات التي يحتفظ بها مزوّد الإعلانات (Start.io) تخضع لسياسته؛ لطلب الاطلاع أو الحذف راسل privacy@start.io.</p>") if a.get("ads") else ""
    d_en = f"""<h2>1. Uninstall the app</h2><ol><li>Open <b>Settings → Apps → {name}</b> and tap <b>Uninstall</b>.</li><li>Or open <b>Google Play → your profile icon → Manage apps &amp; device → Manage</b>, select {name} and tap <b>Uninstall</b>.</li></ol>
<h2>2. Clear the app’s data without uninstalling</h2><p>Open <b>Settings → Apps → {name} → Storage → Clear data</b>. This removes the app’s private data, such as the diagnostic log{" and your ads choice" if a.get("ads") else ""}.</p>
<h2>3. Delete exported videos</h2><p>Parts you exported stay on your device in <b>Movies/{name}</b>, even after you uninstall the app. Delete them with your Files or Gallery app if you no longer need them.</p>
<h2>4. Data on our side</h2><p>{name} has no accounts and no servers, and it does not upload your videos or files, so there is no data stored by us to delete.</p>{ads_note_en}
<div class="note">Questions or requests? Email <a href="mailto:{e(EMAIL)}">{e(EMAIL)}</a>.</div>"""
    d_ar = f"""<h2>1. إزالة التطبيق</h2><ol><li>افتح <b>الإعدادات ← التطبيقات ← {name}</b> واضغط <b>إزالة التثبيت</b>.</li><li>أو افتح <b>Google Play ← أيقونة حسابك ← إدارة التطبيقات والجهاز ← إدارة</b>، واختر {name} ثم <b>إزالة التثبيت</b>.</li></ol>
<h2>2. مسح بيانات التطبيق دون إزالته</h2><p>افتح <b>الإعدادات ← التطبيقات ← {name} ← التخزين ← مسح البيانات</b>. يزيل هذا بيانات التطبيق الخاصة، مثل سجل التشخيص{" واختيارك للإعلانات" if a.get("ads") else ""}.</p>
<h2>3. حذف الفيديوهات المصدَّرة</h2><p>تبقى الأجزاء التي صدّرتها على جهازك في <b>Movies/{name}</b> حتى بعد إزالة التطبيق. احذفها من تطبيق الملفات أو المعرض إن لم تعد بحاجة إليها.</p>
<h2>4. البيانات لدينا</h2><p>لا يملك {name} حسابات ولا خوادم ولا يرفع فيديوهاتك أو ملفاتك، فلا توجد بيانات مخزّنة لدينا لتُحذف.</p>{ads_note_ar}
<div class="note">أسئلة أو طلبات؟ راسلنا على <a href="mailto:{e(EMAIL)}">{e(EMAIL)}</a>.</div>"""
    dbody = f"""<div class="wrap doc">{crumbs("../../", [f'<a href="../">{name}</a>', B("Delete app &amp; data", "حذف التطبيق والبيانات")])}
<h1>{name} — {B("Delete app &amp; data", "حذف التطبيق والبيانات")}</h1>
<p class="meta">{B("Updated: " + TODAY, "آخر تحديث: " + TODAY)}</p>
{BB(d_en, d_ar)}</div>"""
    write(f"{aid}/delete/index.html", page(depth=2, path=f"{aid}/delete/", title_en=f"Delete {a['name']} and its data", title_ar=f"حذف {a['name']} وبياناته",
          desc_en=f"How to uninstall {a['name']}, clear its data and delete exported videos.", desc_ar=f"كيف تزيل {a['name']} وتمسح بياناته وتحذف الفيديوهات المصدَّرة.", body=dbody,
          ld=[breadcrumb_ld([("Home", BASE), (a["name"], app_url), ("Delete app and data", app_url + "delete/")])]))


def build_404():
    body = f"""<div class="wrap doc" style="text-align:center;padding-block:90px"><h1>404</h1>
<p>{B("This page does not exist.", "هذه الصفحة غير موجودة.")}</p>
<a class="btn btn-primary" href="{BASE_PATH}">{B("Back to home", "العودة إلى الرئيسية")}</a></div>"""
    write("404.html", page(depth=0, path="404.html", title_en="Page not found", title_ar="الصفحة غير موجودة",
          desc_en="The page you requested was not found on this website.", desc_ar="الصفحة التي طلبتها غير موجودة في هذا الموقع.", body=body, is404=True, index=False))


def build_seo(urls):
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{e(u)}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    write("sitemap.xml", sm)
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")
    write(".nojekyll", "")


def main():
    os.makedirs(OUT, exist_ok=True)
    write("shared/css/site.css", CSS.strip() + "\n")
    write("shared/js/site.js", JS.strip() + "\n")
    build_home(); build_site_privacy(); build_404()
    urls = [BASE, BASE + "privacy/"]
    for a in CFG["apps"]:
        build_app(a)
        urls += [BASE + a["id"] + "/", BASE + a["id"] + "/privacy/", BASE + a["id"] + "/delete/"]
    build_seo(urls)
    print("site built ->", OUT, "|", len(urls), "URLs in sitemap")


if __name__ == "__main__":
    main()
