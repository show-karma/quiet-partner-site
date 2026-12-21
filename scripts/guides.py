#!/usr/bin/env python3
"""Build and publish the Quietsense guides.

Sources are Markdown files with a small front matter block:

    ---
    title: What LYBUNT and SYBUNT mean
    description: One sentence for search results and link previews.
    section: Donor analysis
    ---

content/drafts/NN-slug.md   queued guides, published lowest number first
content/guides/slug.md      published guides (the source of truth for guides/*.html)

Commands:
    python3 scripts/guides.py publish 5   move the next 5 drafts to content/guides, then build
    python3 scripts/guides.py build       rebuild guides/*.html, guides/index.html, sitemap.xml, llms.txt, llms-full.txt
    python3 scripts/guides.py lint        flag phrasing that reads as machine-written

Pages carry no dates on purpose.
"""
import html
import json
import os
import re
import sys

import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DRAFTS = os.path.join(ROOT, "content", "drafts")
PUBLISHED = os.path.join(ROOT, "content", "guides")
OUT = os.path.join(ROOT, "guides")
SITE = "https://quietsense.org"

SECTIONS = [
    "AI basics",
    "Donor analysis",
    "Data cleanup",
    "Surveys and programs",
    "Writing with your data",
    "Privacy and compliance",
]

FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23291c36'/%3E%3Ccircle cx='13' cy='16' r='6' fill='none' stroke='%23f3eef6' stroke-width='2.5'/%3E%3Ccircle cx='21' cy='16' r='3' fill='%236cc596'/%3E%3C/svg%3E"

POSTHOG = """<script>
!function(t,e){var o,n,p,r;e.__SV||(window.posthog=e,e._i=[],e.init=function(i,s,a){function g(t,e){var o=e.split(".");2==o.length&&(t=t[o[0]],e=o[1]),t[e]=function(){t.push([e].concat(Array.prototype.slice.call(arguments,0)))}}(p=t.createElement("script")).type="text/javascript",p.crossOrigin="anonymous",p.async=!0,p.src=s.api_host.replace(".i.posthog.com","-assets.i.posthog.com")+"/static/array.js",(r=t.getElementsByTagName("script")[0]).parentNode.insertBefore(p,r);var u=e;for(void 0!==a?u=e[a]=[]:a="posthog",u.people=u.people||[],u.toString=function(t){var e="posthog";return"posthog"!==a&&(e+="."+a),t||(e+=" (stub)"),e},u.people.toString=function(){return u.toString(1)+".people (stub)"},o="capture identify alias people.set people.set_once set_config register register_once unregister opt_out_capturing has_opted_out_capturing opt_in_capturing reset isFeatureEnabled onFeatureFlags getFeatureFlag getFeatureFlagPayload reloadFeatureFlags group updateEarlyAccessFeatureEnrollment getEarlyAccessFeatures getActiveMatchingSurveys getSurveys onSessionId".split(" "),n=0;n<o.length;n++)g(u,o[n]);e._i.push([i,s,a])},e.__SV=1)}(document,window.posthog||[]);
posthog.init("phc_uSyeWKLy8K7gX3nG5U8xaKh6VneBPkLwyTiBP7AgxM6k",{api_host:"https://us.i.posthog.com",persistence:"memory",disable_session_recording:true,person_profiles:"identified_only",loaded:function(ph){ph.register({site:"quietsense"})}});
</script>
<script src="/ga.js" async></script>"""

UTM = """<script>
/* Ad attribution without cookies: keep campaign tags on internal links so a signup on any page is credited to the ad that brought the visitor. */
(function(){var q=new URLSearchParams(location.search),keep={};["utm_source","utm_medium","utm_campaign","utm_term","utm_content","gclid","gbraid","wbraid"].forEach(function(k){if(q.get(k))keep[k]=q.get(k)});if(!Object.keys(keep).length)return;try{window.posthog&&posthog.register(keep)}catch(_){}document.addEventListener("DOMContentLoaded",function(){document.querySelectorAll("a[href]").forEach(function(a){var u=new URL(a.href,location.href);if(u.origin!==location.origin)return;for(var k in keep)if(!u.searchParams.has(k))u.searchParams.set(k,keep[k]);a.href=u.toString()})})})();
</script>"""


def esc(s):
    return html.escape(s, quote=True)


def head(title, description, url, og_type="article", extra=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
<link rel="icon" href="{FAVICON}">
{POSTHOG}
<link rel="canonical" href="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Quietsense">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/og.png">
<meta name="twitter:card" content="summary_large_image">
{extra}</head>
<body>

<header class="nav">
  <div class="wrap">
    <a class="brand" href="/" aria-label="Quietsense home">
      <svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="#291c36"/><circle cx="13" cy="16" r="6" fill="none" stroke="#f3eef6" stroke-width="2.5"/><circle cx="21" cy="16" r="3" fill="#6cc596"/></svg>
      Quietsense
    </a>
    <ul>
      <li><a href="/what-it-does.html">What it does</a></li>
      <li><a href="/privacy.html">Privacy</a></li>
      <li><a href="/guides/" aria-current="page">Guides</a></li>
      <li><a href="/about.html">About</a></li>
    </ul>
    <a class="btn sm" href="/#join">Try it free</a>
  </div>
</header>
"""


FOOTER = f"""
<footer>
  <div class="wrap">
    <div class="cols">
      <div>
        <a class="brand" href="/"><svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="#f3eef6"/><circle cx="13" cy="16" r="6" fill="none" stroke="#291c36" stroke-width="2.5"/><circle cx="21" cy="16" r="3" fill="#2f7d55"/></svg>Quietsense</a>
        <p style="max-width:36ch">A private AI assistant for the social sector, made by the team behind <a href="https://compass.karmahq.org" rel="noopener" style="text-decoration:underline">Karma</a>.</p>
      </div>
      <div>
        <h4>Product</h4>
        <ul><li><a href="/what-it-does.html">What it does</a></li><li><a href="/privacy.html">Privacy</a></li><li><a href="/guides/">Guides</a></li><li><a href="/#join">Try it free</a></li></ul>
      </div>
      <div>
        <h4>Company</h4>
        <ul><li><a href="/about.html">About</a></li><li><a href="https://compass.karmahq.org" rel="noopener">Karma</a></li></ul>
      </div>
    </div>
    <div class="fine"><span>© 2026 Karma</span><span>Your data stays on your computer.</span></div>
  </div>
</footer>
{UTM}
</body>
</html>
"""


def parse(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        sys.exit(f"{path}: missing front matter")
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            v = v.strip()
            if len(v) >= 2 and v[0] == v[-1] == '"':
                v = v[1:-1].replace('\\"', '"')
            meta[k.strip()] = v
    for k in ("title", "description", "section"):
        if not meta.get(k):
            sys.exit(f"{path}: front matter needs {k}")
    if meta["section"] not in SECTIONS:
        sys.exit(f"{path}: unknown section {meta['section']}")
    name = os.path.basename(path)[:-3]
    meta["slug"] = re.sub(r"^\d+-", "", name)
    meta["body"] = m.group(2).strip() + "\n"
    meta["path"] = path
    return meta


def load(folder):
    if not os.path.isdir(folder):
        return []
    files = sorted(f for f in os.listdir(folder) if f.endswith(".md"))
    return [parse(os.path.join(folder, f)) for f in files]


def render_md(body):
    return markdown.markdown(body, extensions=["tables", "sane_lists", "attr_list"], output_format="html")


def plain(body):
    """Markdown to readable plain text for llms-full.txt."""
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", body)
    t = re.sub(r"\*\*([^*]+)\*\*", r"\1", t)
    t = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"\1", t)
    t = t.replace("`", "")
    return t.strip()


def ordered(guides):
    order = {s: i for i, s in enumerate(SECTIONS)}
    return sorted(guides, key=lambda g: (order[g["section"]], g["order"]))


def build():
    guides = load(PUBLISHED)
    # keep publish order stable: content/guides files are prefixed with their original number
    for g in guides:
        g["order"] = os.path.basename(g["path"])
    guides = ordered(guides)
    os.makedirs(OUT, exist_ok=True)
    live = set()
    for g in guides:
        url = f"{SITE}/guides/{g['slug']}.html"
        related = [r for r in guides if r["section"] == g["section"] and r is not g][:3]
        if len(related) < 3:
            related += [r for r in guides if r is not g and r not in related][: 3 - len(related)]
        rel_html = "".join(
            f'<li><a href="/guides/{r["slug"]}.html">{esc(r["title"])}</a></li>' for r in related
        )
        ld = {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "Article",
                    "headline": g["title"],
                    "description": g["description"],
                    "url": url,
                    "mainEntityOfPage": url,
                    "author": {"@type": "Organization", "name": "Quietsense", "url": SITE + "/"},
                    "publisher": {"@type": "Organization", "name": "Karma", "url": "https://compass.karmahq.org"},
                    "image": SITE + "/img/og.png",
                },
                {
                    "@type": "BreadcrumbList",
                    "itemListElement": [
                        {"@type": "ListItem", "position": 1, "name": "Guides", "item": SITE + "/guides/"},
                        {"@type": "ListItem", "position": 2, "name": g["title"], "item": url},
                    ],
                },
            ],
        }
        extra = f'<script type="application/ld+json">{json.dumps(ld)}</script>\n'
        page = head(f"{g['title']} · Quietsense", g["description"], url, "article", extra)
        page += f"""
<main>
<article class="guide">
  <div class="wrap">
    <p class="crumb"><a href="/guides/">Guides</a> <span aria-hidden="true">/</span> {esc(g['section'])}</p>
    <h1>{esc(g['title'])}</h1>
    <p class="dek">{esc(g['description'])}</p>
    <div class="prose">
{render_md(g['body'])}
    </div>
    <aside class="guide-cta">
      <p><b>Quietsense</b> answers questions like these about your own donor, program and survey files. It runs on your computer, so the data is never uploaded. You can try it for a week.</p>
      <a class="btn sm" href="/#join">Try it free</a>
    </aside>
    <nav class="related" aria-label="Related guides">
      <h2>Related guides</h2>
      <ul>{rel_html}</ul>
    </nav>
  </div>
</article>
</main>
"""
        page += FOOTER
        target = os.path.join(OUT, g["slug"] + ".html")
        with open(target, "w", encoding="utf-8") as f:
            f.write(page)
        live.add(g["slug"] + ".html")

    # remove pages whose source is gone
    for f in os.listdir(OUT):
        if f.endswith(".html") and f != "index.html" and f not in live:
            os.remove(os.path.join(OUT, f))

    write_index(guides)
    write_sitemap(guides)
    write_llms(guides)
    print(f"built {len(guides)} guides")


def write_index(guides):
    url = SITE + "/guides/"
    desc = "Plain, practical guides for small nonprofits on AI, donor data, list cleanup, surveys and privacy."
    page = head("Guides for nonprofit staff · Quietsense", desc, url, "website")
    page += """
<main>
<section class="page-head">
  <div class="wrap">
    <h1>Guides</h1>
    <p>Practical help with donor data, surveys, AI and privacy, written for small nonprofits without a data team. Most of it works with a spreadsheet and nothing else.</p>
  </div>
</section>
"""
    for s in SECTIONS:
        items = [g for g in guides if g["section"] == s]
        if not items:
            continue
        lis = "".join(
            f'<li><a href="/guides/{g["slug"]}.html"><b>{esc(g["title"])}</b><span>{esc(g["description"])}</span><em class="go" style="font-style:normal">Read the guide \u2192</em></a></li>'
            for g in items
        )
        page += f"""<section class="block">
  <div class="wrap split">
    <div class="l4"><h2>{esc(s)}</h2></div>
    <div class="r8"><ul class="guide-list">{lis}</ul></div>
  </div>
</section>
"""
    page += "</main>\n" + FOOTER.replace('<li><a href="/guides/">Guides</a></li>', '<li><a href="/guides/">Guides</a></li>', 1)
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(page)


def write_sitemap(guides):
    path = os.path.join(ROOT, "sitemap.xml")
    with open(path, encoding="utf-8") as f:
        text = f.read()
    text = re.sub(r"\s*<!-- guides -->.*?<!-- /guides -->", "", text, flags=re.S)
    urls = [f"{SITE}/guides/"] + [f"{SITE}/guides/{g['slug']}.html" for g in guides]
    block = "\n  <!-- guides -->\n" + "\n".join(f"  <url><loc>{u}</loc></url>" for u in urls) + "\n  <!-- /guides -->"
    text = text.replace("\n</urlset>", block + "\n</urlset>")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def write_llms(guides):
    path = os.path.join(ROOT, "llms.txt")
    with open(path, encoding="utf-8") as f:
        text = f.read()
    text = re.sub(r"## Guides\n.*?(?=\n## )", "", text, flags=re.S)
    lines = ["## Guides", "", f"- [All guides]({SITE}/guides/): index of practical guides for nonprofit staff"]
    lines += [f"- [{g['title']}]({SITE}/guides/{g['slug']}.html): {g['description']}" for g in guides]
    block = "\n".join(lines) + "\n"
    if "\n## Optional" in text:
        text = text.replace("\n## Optional", "\n" + block + "\n## Optional", 1)
    else:
        text = text.rstrip("\n") + "\n\n" + block
    text = re.sub(r"\n{3,}", "\n\n", text)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

    path = os.path.join(ROOT, "llms-full.txt")
    marker = "\n\n=== Guides ===\n"
    with open(path, encoding="utf-8") as f:
        text = f.read()
    text = text.split(marker)[0].rstrip("\n")
    parts = [text, marker.strip("\n")]
    for g in guides:
        parts.append(f"\n---\nPage: {SITE}/guides/{g['slug']}.html\n\n# {g['title']}\n{g['description']}\n\n{plain(g['body'])}")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n\n".join(parts[:1]) + "\n\n" + "\n".join(parts[1:]) + "\n")


def publish(n):
    drafts = load(DRAFTS)
    os.makedirs(PUBLISHED, exist_ok=True)
    moved = 0
    for d in drafts[:n]:
        name = os.path.basename(d["path"])
        os.replace(d["path"], os.path.join(PUBLISHED, name))
        print("published", d["slug"])
        moved += 1
    if not moved:
        print("no drafts left")
    build()


TELLS = [
    "\u2014", "delve", "landscape", "crucial", "robust", "leverag", "seamless", "unlock", "empower",
    "game-changer", "game changer", "in today's", "navigate the", "navigating", "tapestry", "realm",
    "it's important to note", "it is important to note", "in conclusion", "furthermore", "moreover",
    "elevate", "harness", "pivotal", "foster", "streamline", "ever-evolving", "embark", "journey",
    "let's dive", "dive in", "deep dive", "here's the thing", "the bottom line", "at the end of the day",
    "not just", "isn't just", "aren't just", "whether you're", "in the world of", "vital", "paramount",
    "comprehensive", "holistic", "myriad", "plethora", "transformative", "cutting-edge", "supercharge",
    "actionable insights", "key takeaways", "testament", "boasts", "nuanced", "underscore",
]


def lint():
    bad = 0
    allg = load(PUBLISHED) + load(DRAFTS)
    num = {g["slug"]: os.path.basename(g["path"])[:2] for g in allg}
    drafted = {g["slug"] for g in load(DRAFTS)}
    for g in allg:
        mine = os.path.basename(g["path"])[:2]
        for slug in re.findall(r"\(/guides/([a-z0-9-]+)\.html\)", g["body"]):
            if slug not in num:
                bad += 1
                print(f"{os.path.basename(g['path'])}: links to missing guide {slug}")
            elif slug in drafted and num[slug] > mine:
                bad += 1
                print(f"{os.path.basename(g['path'])}: links to {slug}, which publishes later")
    for g in allg:
        low = g["body"].lower() + " " + g["title"].lower() + " " + g["description"].lower()
        hits = [t for t in TELLS if t in low]
        words = len(g["body"].split())
        if hits:
            bad += 1
            print(f"{os.path.basename(g['path'])} ({words} words): {', '.join(hits)}")
        if words < 700:
            print(f"{os.path.basename(g['path'])}: only {words} words")
    print("lint done" if not bad else f"{bad} files to review")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "build"
    if cmd == "publish":
        publish(int(sys.argv[2]) if len(sys.argv) > 2 else 5)
    elif cmd == "build":
        build()
    elif cmd == "lint":
        lint()
    else:
        sys.exit(__doc__)
