#!/usr/bin/env python3
"""Build the Starfed Guides static site.

Converts the Markdown sources in src/ into HTML pages under guides/,
using the shared template (header, breadcrumb, TOC, footer).

Usage:
    python3 tools/build.py            # build everything
    python3 tools/build.py <src.md>   # build a single source file

Guides are registered in GUIDES below: (slug, source file, title EN, title IT).
Each guide gets guides/<slug>/en.html and guides/<slug>/it.html.
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
OUT = ROOT / "guides"

GUIDES = [
    {
        "slug": "cadaxity-chat",
        "src": "cadaxity-chat",
        "title": {"en": "Cadaxity Chat (Matrix) User Guide", "it": "Guida utente di Cadaxity Chat (Matrix)"},
        "desc": {
            "en": "Log in with Keystone, use Element, calls, IRC bridge, encryption, privacy and getting help.",
            "it": "Accedi con Keystone, usa Element, chiamate, bridge IRC, crittografia, privacy e come chiedere aiuto.",
        },
        "tags": {"en": ["chat", "matrix", "beginner"], "it": ["chat", "matrix", "base"]},
        "time": {"en": "~15 min", "it": "~15 min"},
    },
    {
        "slug": "keystone-account",
        "src": "keystone-account",
        "title": {"en": "Keystone: Account, Sign-In & Security", "it": "Keystone: account, accesso e sicurezza"},
        "desc": {
            "en": "Your Starfed login: password + authenticator, phishing rules, sessions, and deleting your data.",
            "it": "Il tuo login Starfed: password + autenticatore, regole anti-phishing, sessioni e cancellazione dei dati.",
        },
        "tags": {"en": ["account", "login", "security"], "it": ["account", "accesso", "sicurezza"]},
        "time": {"en": "~12 min", "it": "~12 min"},
    },
    {
        "slug": "watching-media",
        "src": "watching-media",
        "title": {"en": "Watching Media: A User Guide", "it": "Guardare film e serie: guida utente"},
        "desc": {
            "en": "Dine in vs fast food on watch.sardiniangale.org, and using Jellyfin apps on TV, phone, and computer.",
            "it": "Dine in vs fast food su watch.sardiniangale.org e le app Jellyfin su TV, telefono e computer.",
        },
        "tags": {"en": ["media", "jellyfin", "watch"], "it": ["media", "jellyfin", "guarda"]},
        "time": {"en": "~12 min", "it": "~12 min"},
    },
]


def slugify(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s-]", "", text)
    return re.sub(r"[\s-]+", "-", text).strip("-")


def inline(text):
    """Escape HTML, then apply inline Markdown (code, bold, italic, links)."""
    text = html.escape(text, quote=False)
    # inline code first, protect it from further formatting
    codes = []

    def stash_code(m):
        codes.append(m.group(1))
        return f"\x00{len(codes) - 1}\x00"

    text = re.sub(r"`([^`]+)`", stash_code, text)
    # links [text](url)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', text)
    # bold, then italic
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)

    def unstash(m):
        return f"<code>{codes[int(m.group(1))]}</code>"

    return re.sub(r"\x00(\d+)\x00", unstash, text)


def parse_table(lines, i):
    """Parse a Markdown table starting at line i. Returns (html, next_i)."""
    header = [c.strip() for c in lines[i].strip().strip("|").split("|")]
    i += 1  # skip separator row (---)
    i += 1
    rows = []
    while i < len(lines) and lines[i].strip().startswith("|"):
        rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
        i += 1
    out = ["<table>", "<thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in header) + "</tr></thead>", "<tbody>"]
    for r in rows:
        out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
    out.append("</tbody></table>")
    return "\n".join(out), i


def parse_list(lines, i):
    """Parse a single-level list (ul or ol) starting at line i. Returns (html, next_i)."""
    ordered = bool(re.match(r"\s*\d+\.\s", lines[i]))
    tag = "ol" if ordered else "ul"
    out = [f"<{tag}>"]
    while i < len(lines):
        m = re.match(r"\s*(?:[-*]|\d+\.)\s+(.*)", lines[i])
        if m:
            out.append(f"<li>{inline(m.group(1))}</li>")
            i += 1
        elif lines[i].strip() == "":
            break
        elif re.match(r"\s{2,}\S", lines[i]) and out[-1].startswith("<li>"):
            # continuation line of the previous item
            if lines[i].strip().startswith("```"):
                # fenced code block inside the list item
                i += 1
                code = []
                while i < len(lines) and not lines[i].strip().startswith("```"):
                    code.append(lines[i].strip())
                    i += 1
                i += 1  # skip closing fence
                block = "<pre><code>" + html.escape("\n".join(code), quote=False) + "</code></pre>"
                out[-1] = out[-1][:-5] + " " + block + "</li>"
            else:
                cont = lines[i].strip()
                out[-1] = out[-1][:-5] + " " + inline(cont) + "</li>"
                i += 1
        else:
            break
    out.append(f"</{tag}>")
    return "\n".join(out), i


def markdown_to_html(md):
    lines = md.split("\n")
    out = []
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            i += 1
            continue
        if stripped.startswith("```"):
            i += 1
            code = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code.append(lines[i])
                i += 1
            i += 1
            out.append("<pre><code>" + html.escape("\n".join(code), quote=False) + "</code></pre>")
            continue
        m = re.match(r"^(#{1,4})\s+(.*)", line)
        if m:
            level = len(m.group(1))
            out.append(f'<h{level} id="{slugify(m.group(2))}">{inline(m.group(2))}</h{level}>')
            i += 1
            continue
        if re.match(r"^-{3,}\s*$", stripped):
            out.append("<hr>")
            i += 1
            continue
        if stripped.startswith("|"):
            table, i = parse_table(lines, i)
            out.append(table)
            continue
        if re.match(r"\s*(?:[-*]|\d+\.)\s+", line):
            lst, i = parse_list(lines, i)
            out.append(lst)
            continue
        if stripped.startswith(">"):
            quote = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            out.append("<blockquote><p>" + inline(" ".join(q.strip() for q in quote)) + "</p></blockquote>")
            continue
        # paragraph: gather until blank line or block start
        para = [stripped]
        i += 1
        while i < len(lines):
            s = lines[i].strip()
            if (
                not s
                or s.startswith("```")
                or re.match(r"^#{1,4}\s", lines[i])
                or re.match(r"^-{3,}\s*$", s)
                or s.startswith("|")
                or re.match(r"\s*(?:[-*]|\d+\.)\s+", lines[i])
                or s.startswith(">")
            ):
                break
            para.append(s)
            i += 1
        out.append("<p>" + inline(" ".join(para)) + "</p>")
    return "\n".join(out)


def toc_from_html(body):
    """Build a TOC from h2 headings."""
    items = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    if not items:
        return ""
    lis = "\n".join(f'<li><a href="#{sid}">{re.sub("<[^>]+>", "", title)}</a></li>' for sid, title in items)
    return f'<nav class="toc"><strong>Contents</strong><ul>\n{lis}\n</ul></nav>'


def page(lang, title, body, breadcrumb, lang_links):
    home = "index.html" if lang == "en" else "index.it.html"
    return f"""<!DOCTYPE html>
<html lang="{lang}" data-theme="constellation-dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} - Starfed Guides</title>
<meta name="description" content="Starfed community guides, in plain language. Guide della community Starfed, in parole semplici.">
<link rel="icon" href="../../assets/logo.png" type="image/png">
<link rel="stylesheet" href="../../assets/style.css">
</head>
<body>
<header class="site-header">
  <div class="header-inner">
    <a class="logo" href="https://starfed.org"><img src="../../assets/logo.png" alt="Starfed logo"><span>Starfed Guides</span></a>
    <nav class="lang-switch">{lang_links}</nav>
  </div>
</header>
<main class="container">
{breadcrumb}
{body}
</main>
<footer class="site-footer">
  Starfed Guides · <a href="mailto:info@starfed.org">info@starfed.org</a> ·
  <a href="https://matrix.to/#/#help:cadaxity.it">#help:cadaxity.it</a> ·
  <a href="https://status.starfed.org/">status.starfed.org</a><br>
  <a href="https://starfed.uptimepage.dev?utm_source=status-badge&utm_medium=badge&utm_campaign=embed" target="_blank" rel="noopener"><img src="https://starfed.uptimepage.dev/api/public/v1/badge.svg" alt="Starfed Status" height="20" loading="lazy" decoding="async"></a>
</footer>
</body>
</html>
"""


def build_guide(guide):
    slug = guide["slug"]
    for lang in ("en", "it"):
        src_file = SRC / f"{guide['src']}.{lang}.md"
        if not src_file.exists():
            print(f"  ! missing source: {src_file}")
            continue
        md = src_file.read_text(encoding="utf-8")
        # drop the H1 (rendered by the template header area instead)
        md_body = re.sub(r"^# .+\n", "", md, count=1)
        body_html = markdown_to_html(md_body)
        title = guide["title"][lang]
        other = "it" if lang == "en" else "en"
        lang_links = (
            f'<a href="en.html"{" class=\"active\"" if lang == "en" else ""}>EN</a>'
            f'<a href="it.html"{" class=\"active\"" if lang == "it" else ""}>IT</a>'
        )
        home = "index.html" if lang == "en" else "index.it.html"
        breadcrumb = (
            f'<nav class="breadcrumb"><a href="../../{home}">{"Guides" if lang == "en" else "Guide"}</a>'
            f' &rsaquo; {html.escape(title)}</nav>'
        )
        h1 = f'<h1>{html.escape(title)}</h1>'
        article = f'<article class="guide">\n{h1}\n{toc_from_html(body_html)}\n{body_html}\n</article>'
        out_dir = OUT / slug
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / f"{lang}.html").write_text(
            page(lang, title, article, breadcrumb, lang_links), encoding="utf-8"
        )
        print(f"  built guides/{slug}/{lang}.html")


def main():
    print("Building guides...")
    if len(sys.argv) > 1:
        for g in GUIDES:
            if sys.argv[1] in (g["slug"], g["src"]):
                build_guide(g)
                return
        print(f"unknown guide: {sys.argv[1]}")
        sys.exit(1)
    for g in GUIDES:
        build_guide(g)


if __name__ == "__main__":
    main()
