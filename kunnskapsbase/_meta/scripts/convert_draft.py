#!/usr/bin/env python3
"""Konverter Digdir-utkastet (GitHub Pages-HTML) til Obsidian-vennleg markdown.

Bruk:
  python convert_draft.py <crawl-mappe med .html> <KB-rot>

Krev beautifulsoup4 + markdownify (bruk ein scratch-venv).
- Interne lenkjer (/efm-peppol-egovernment-draft/...html#id) vert relative .md-lenkjer
  med Obsidian-overskriftsanker (overskriftsteksten, URL-koda).
- <div class="mermaid"> vert ```mermaid-blokker.
- Bilete vert ![[fil.png]] med alt-tekst som kursiv bilettekst; filene vert lasta ned til raw/assets/.
- sha256 i frontmatter er rekna over brødteksten etter konvertering (driftkontroll ved re-innhenting).
"""
import os, re, sys, hashlib, datetime, urllib.request, urllib.parse
from bs4 import BeautifulSoup
from markdownify import markdownify as md

SITE, KB = sys.argv[1], sys.argv[2]
BASE = "https://felleslosninger.github.io"
PREFIX = "/efm-peppol-egovernment-draft/"
RAW = os.path.join(KB, "raw/efm-peppol-egovernment-draft")
ASSETS = os.path.join(KB, "raw/assets/efm-peppol-egovernment-draft")
TODAY = datetime.date.today().isoformat()

def rel_of(path):  # 'adr/0001-x.html' -> 'adr/0001-x.md' ; '' / 'adr/' -> index.md
    if path == "" or path.endswith("/"):
        path += "index.html"
    return path[:-5] + ".md" if path.endswith(".html") else path

# 1) les alle sider og bygg id -> overskriftstekst per side
pages, headings = {}, {}
for root, _, fs in os.walk(SITE):
    for f in fs:
        if not f.endswith(".html"):
            continue
        p = os.path.join(root, f)
        rel = os.path.relpath(p, SITE)
        soup = BeautifulSoup(open(p, encoding="utf-8").read(), "html.parser")
        body = soup.select_one("div.markdown-body") or soup.body
        pages[rel] = (soup, body)
        headings[rel_of(rel)] = {h["id"]: h.get_text(" ", strip=True)
                                 for h in body.find_all(re.compile("^h[1-6]$")) if h.get("id")}

def lang(el):
    c = el.find("code")
    for k in ((c.get("class") if c else el.get("class")) or []):
        if k.startswith("language-"):
            return k[9:]
    return None

os.makedirs(ASSETS, exist_ok=True)
for rel, (soup, body) in pages.items():
    src_md = rel_of(rel)
    for sc in body.find_all(["script", "style"]):
        sc.decompose()
    for d in body.select("div.mermaid"):
        pre = soup.new_tag("pre"); code = soup.new_tag("code", attrs={"class": "language-mermaid"})
        code.string = d.get_text(); pre.append(code); d.replace_with(pre)
    imgs = []
    for img in body.find_all("img"):
        src = img["src"]; name = os.path.basename(src)
        url = BASE + src if src.startswith("/") else src
        try:
            open(os.path.join(ASSETS, name), "wb").write(urllib.request.urlopen(url, timeout=30).read())
        except Exception as e:
            print("bilete feila:", url, e)
        imgs.append((name, img.get("alt", "")))
        img.replace_with(f"OBSIMG{len(imgs)-1}X")
    for a in body.find_all("a", href=True):
        href = a["href"]
        if href.startswith(BASE + PREFIX):
            href = href[len(BASE):]
        if href.startswith(PREFIX) or href.startswith("#"):
            path, _, frag = (href[len(PREFIX):] if href.startswith(PREFIX) else rel + href).partition("#")
            if path.startswith(("assets", "excalidraw")):
                continue
            tgt = rel_of(path)
            link = os.path.relpath(tgt, os.path.dirname(src_md) or ".")
            if frag:
                frag = urllib.parse.unquote(frag)
                head = headings.get(tgt, {}).get(frag)
                if head:
                    head = re.sub(r"\s+", " ", re.sub(r"[:#|^\[\]\\]", " ", head)).strip()
                    link += "#" + head
            a["href"] = urllib.parse.quote(link, safe="/#")
    text = md(str(body), heading_style="ATX", code_language_callback=lang)
    for i, (name, alt) in enumerate(imgs):
        text = text.replace(f"OBSIMG{i}X", f"![[{name}]]\n*{alt}*")
    text = re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"
    out = os.path.join(RAW, src_md)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    url = BASE + PREFIX + (rel[:-10] if rel.endswith("index.html") else rel)
    fm = (f"---\nsource_url: {url}\ningested: {TODAY}\n"
          f"sha256: {hashlib.sha256(text.encode()).hexdigest()}\n"
          f"converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)\n---\n\n")
    open(out, "w", encoding="utf-8").write(fm + text)
print(f"{len(pages)} sider konverterte")
