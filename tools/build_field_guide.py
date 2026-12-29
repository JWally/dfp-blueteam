"""Render the anonymous Markdown guide as one offline file. Needs markdown-it-py and Node.js."""
from html import escape
from pathlib import Path
from urllib.parse import urlsplit
import json
import re

from markdown_it import MarkdownIt

if __package__:
    from . import check_catalog
else:
    import check_catalog


ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "field-guide"
INDEX = json.loads((ROOT / "catalog.json").read_text())["field_guide"]
CHECKS = INDEX["techniques"]
PARSER = MarkdownIt("commonmark", {"html": False}).enable("table")
TITLES = {
    "switching": "Session and account switching",
    "requests": "Request and action integrity",
    "browser": "Browser consistency",
    "interaction": "Interaction and automation",
}
REFS = {v["anchor"]: k for k, v in CHECKS.items()}
NOTES = (GUIDE / "evidence.md").read_text()
LINKS = {
    "README.md": "start",
    "index.html": "catalog",
    "numbered.md": "catalog",
    "testing.md": "testing",
    "../testing.md": "testing",
    "../numbered.md": "catalog",
    "checks.js": "check-source",
    "measure.js": "probe-source",
    "examples/checks.js": "check-source",
    "examples/measure.js": "probe-source",
    "trials.json": "trials-data",
    "hardening.md": "hardening",
    "after-action.md": "after-action",
    "examples/release_check.py": "release-source",
    "examples/test_release_check.py": "release-tests",
    "release_check.py": "release-source",
    "test_release_check.py": "release-tests",
    "examples/README.md": "examples",
    "evidence.md": "evidence",
    "switches.py": "source",
    "test_switches.py": "tests",
    **{k + ".md": k for k in TITLES},
}


def local_link(match):
    link = urlsplit(match[1])
    if link.scheme == "https":
        return match[0]
    if link.scheme or link.netloc:
        raise ValueError("Unexpected URL")
    key = link.fragment
    return 'href="#' + (REFS.get(key, key) if key else LINKS[link.path]) + '"'


def md(text):
    body = re.sub(r'href="([^"]+)"', local_link, PARSER.render(text))

    # Unique heading IDs for the guide, evidence notes and worked examples.
    def heading(match):
        level, label = match.groups()
        anchor = re.sub(r"[^a-z0-9 -]", "", label.lower()).replace(" ", "-")
        return f'<h{level} id="{anchor}">{label}</h{level}>'

    body = re.sub(r"<h([23])>([^<]+)</h[23]>", heading, body)
    return body.replace("<table>", '<div class="table"><table>').replace("</table>", "</table></div>")


def sections(text):
    return re.split(r"^## ", text, flags=re.M)


def page(page_id, label, body):
    return f'<article id="{page_id}" hidden><div class="overline">{escape(label)}</div>{body}</article>'


def render(programs, data):
    toc, articles = [], []
    notes = {s.splitlines()[0]: s.partition("\n")[2].strip() for s in sections(NOTES)[1:]}
    start = (GUIDE / "README.md").read_text()
    # In the browser, the searchable sidebar replaces the Markdown index.
    start = re.sub(r"^## Technique index\n.*?(?=^## |\Z)", "", start, flags=re.M | re.S)
    articles.append(page("start", "Getting started", md(start)))
    articles.append(page("evidence", "Study notes", md(NOTES)))
    articles.append(page("hardening", "Release review", md((GUIDE / "hardening.md").read_text())))
    articles.append(page("after-action", "Exercise review", md((ROOT / INDEX["after_action"]).read_text())))
    study = md((GUIDE / "testing.md").read_text())
    study += ('<h2 id="trials-data">Anonymous trial data</h2><pre><code>'
              + escape(json.dumps(data, indent=1)) + '</code></pre>')
    articles.append(page("testing", "Study design", study))
    examples = md((GUIDE / "examples/README.md").read_text())
    for key, filename in (("probe-source", "measure.js"), ("check-source", "checks.js"),
                          ("source", "switches.py"), ("tests", "test_switches.py"),
                          ("release-source", "release_check.py"),
                          ("release-tests", "test_release_check.py")):
        source = escape((GUIDE / "examples" / filename).read_text())
        examples += f'<h2 id="{key}">{filename}</h2><pre><code>{source}</code></pre>'
    articles.append(page("examples", "JavaScript and Python", examples))

    ids = list(CHECKS)
    seen = []
    for topic, heading in TITLES.items():
        intro, *items = sections((GUIDE / f"{topic}.md").read_text())
        toc.append(f'<div class="group" data-topic="{topic}"><h2>{heading}</h2>')
        for part in items:
            title, _, body = part.partition("\n")
            if not re.match(r"^[A-Z]\d+\. ", title):
                intro += "## " + part
                continue
            code, name = title.split(". ", 1)
            seen.append(code)
            entry = CHECKS[code]
            label, note = entry["evidence"], entry["note"]
            if (entry["name"] != name or Path(entry["page"]).stem != topic
                    or f"**{label.title()}** · [{note}]" not in body):
                raise ValueError(f"Catalog mismatch for {code}")
            line, _, body = body.strip().partition("\n")
            tag = f'<span class="tag {label}">{label.title()}</span>'
            toc.append(f'<a class="item" href="#{code}" data-label="{label}">'
                       f'<span class="code">{code}</span><span>{escape(name)}</span></a>')
            content = f'<h1>{escape(name)}</h1><div class="label">{tag} {escape(line.split(" · ")[-1])}</div>'
            content += md(body)
            related = [p for p in programs if p["topic"] == code]
            if related:
                content += '<h2>Numbered examples</h2><ul>'
                for p in related:
                    content += (f'<li><a href="#sig-{p["id"]}">{p["rank"]}. '
                                f'{escape(p["title"])}</a></li>')
                content += '</ul>'
            content += (f'<aside><a class="note" href="#{note.lower()}">Evidence note {note} ↗</a>'
                        + md(notes[note]) + '</aside>')
            next_id = ids[(ids.index(code) + 1) % len(ids)]
            content += (f'<footer><a href="#{topic}">Topic notes</a>'
                        f'<a href="#{next_id}">Next check · {next_id} →</a></footer>')
            articles.append(page(code, heading + "  /  " + code, content))
        articles.append(page(topic, "Topic notes", md(intro)))
        toc.append("</div>")
    if seen != ids:
        raise ValueError("Check order or number is inconsistent")
    options = "".join(f'<option value="{k}">{v}</option>' for k, v in TITLES.items())
    template = Path(__file__).with_name("field_guide.html").read_text()
    return (template.replace("@TOPICS@", options).replace("@LIST@", "\n".join(toc))
            .replace("@COUNT@", str(len(ids))).replace("@DATE@", INDEX["reviewed"])
            .replace("@CATALOG_CSS@", Path(__file__).with_name("inventory.css").read_text())
            .replace("@INVENTORY@", check_catalog.render(programs, data))
            .replace("@ARTICLES@", "\n".join(articles)))


if __name__ == "__main__":
    rows, trials = check_catalog.load()
    html = render(rows, trials)
    (GUIDE / "numbered.md").write_text(check_catalog.markdown(rows, trials), encoding="utf-8")
    (GUIDE / "index.html").write_text(html, encoding="utf-8")
