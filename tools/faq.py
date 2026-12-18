"""Turns the app's Docs/FAQ.md into faq.html: sections, then each question as a <details>.

Handles only what the FAQ uses: ## sections, ### questions, paragraphs, lists (nested by two spaces, wrapped
lines indented), numbered lists, tables and **bold**. Usage: python3 tools/faq.py path/to/FAQ.md > faq.html
"""
import html
import re
import sys


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    return re.sub(r"`(.+?)`", r"<code>\1</code>", text)


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def blocks(lines):
    """Groups a question's lines into paragraphs, lists and tables."""
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip("|").split("|")])
                i += 1
            head, body = rows[0], [r for r in rows[1:] if not set("".join(r)) <= set("-: ")]
            out.append("<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
                       + "</tbody></table>")
        elif re.match(r"\s*(- |\d+\. )", line):
            items = []
            while i < len(lines) and lines[i].strip() and (re.match(r"\s*(- |\d+\. )", lines[i]) or lines[i].startswith(" ")):
                m = re.match(r"(\s*)(- |\d+\. )(.*)", lines[i])
                if m:
                    items.append([len(m.group(1)) // 2, m.group(2) != "- ", m.group(3)])
                else:
                    items[-1][2] += " " + lines[i].strip()
                i += 1
            out.append(render_list(items))
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not lines[i].startswith("|") and not re.match(r"\s*(- |\d+\. )", lines[i]):
                para.append(lines[i].strip())
                i += 1
            out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out)


def render_list(items, level=0):
    tag = "ol" if items[0][1] else "ul"
    parts, j = [f"<{tag}>"], 0
    while j < len(items):
        depth, _, text = items[j]
        children = []
        k = j + 1
        while k < len(items) and items[k][0] > depth:
            children.append(items[k])
            k += 1
        parts.append(f"<li>{inline(text)}" + (render_list(children, level + 1) if children else "") + "</li>")
        j = k
    parts.append(f"</{tag}>")
    return "".join(parts)


def main(path):
    sections, current, question = [], None, None
    for line in open(path, encoding="utf-8").read().splitlines():
        if line.startswith("# ") or line.startswith("Draft,") or line.startswith("Written for"):
            continue
        if line.startswith("## "):
            current = {"title": line[3:], "questions": []}
            sections.append(current)
        elif line.startswith("### "):
            question = {"title": line[4:], "lines": []}
            current["questions"].append(question)
        elif question is not None:
            question["lines"].append(line)

    print("---\ntitle: FAQ\ndescription: Questions and answers about Atomic Groups for iPhone, Mac and Apple TV.\n---")
    print("<!-- Made by tools/faq.py from the app's Docs/FAQ.md: edit that, then run the script again. -->")
    print('<article class="prose faq">\n  <h1>Questions and answers</h1>')
    print('  <nav class="toc" aria-label="Sections">' + " ".join(
        f'<a href="#{slug(s["title"])}">{inline(s["title"])}</a>' for s in sections) + "</nav>")
    for s in sections:
        print(f'  <section id="{slug(s["title"])}">\n    <h2>{inline(s["title"])}</h2>')
        for q in s["questions"]:
            print(f'    <details id="{slug(q["title"])}">\n      <summary>{inline(q["title"])}</summary>')
            print(f'      <div class="answer">\n{blocks(q["lines"])}\n      </div>\n    </details>')
        print("  </section>")
    print('  <p>Didn\'t find your answer? <a href="{{ \'/groups/support.html\' | relative_url }}">Contact support</a>.</p>')
    print("</article>")


main(sys.argv[1])
