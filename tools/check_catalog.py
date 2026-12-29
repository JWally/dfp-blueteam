"""Join anonymous trial results to the checks and render the numbered reference."""
import json
import re
import subprocess
from collections import Counter
from functools import lru_cache
from html import escape
from pathlib import Path

GUIDE = Path(__file__).resolve().parents[1] / "field-guide"
LEVELS = {"start": "Start here", "check": "Corroborate", "lab": "Lab only", "avoid": "Avoid"}
RESULTS = {"hit": "Driven only", "miss": "Quiet in both", "both": "Both fired",
           "reverse": "Control only", "mixed": "Mixed", "gap": "Incomplete",
           "yes": "Triggered", "no": "Quiet"}
EVENTS = {"keyboard", "center", "hold", "click", "coalesced", "pressure", "offtarget", "travel"}
FIXTURE = {"listenerControl", "script"}


def classify(pair, mode):
    control, driven = pair.split("/")
    if mode == "event":
        if "-" in driven:
            return "gap"
        return {"111": "yes", "000": "no"}.get(driven, "mixed")
    if "-" in pair:
        return "gap"
    if mode == "control":
        return {"111/111": "yes", "000/000": "no"}.get(pair, "mixed")
    return {"000/111": "hit", "000/000": "miss", "111/111": "both",
            "111/000": "reverse"}.get(pair, "mixed")


def load():
    data = json.loads((GUIDE / "trials.json").read_text())
    programs = json.loads(subprocess.check_output([
        "node", "-e", "const c = require(process.argv[1]);"
        "if (c.runSuite().failed.length) process.exit(1);"
        "console.log(JSON.stringify(c.all))", str(GUIDE / "examples/checks.js")], text=True))
    ids = {p["id"] for p in programs}
    builds = data["builds"]
    assert data["fixture_checks"] == len(ids) == len(programs)
    assert data["runs_per_arm"] == 3
    assert all(re.fullmatch("[A-Z]{1,2}", name) for name in builds)
    assert (EVENTS | FIXTURE) <= data["observations"].keys()
    assert all(re.fullmatch("[a-zA-Z][a-zA-Z0-9_]*", key) for key in ids)
    assert all(0 <= value <= 6 for value in data["launches"])
    assert all(0 <= value <= 2 for value in data["in_browser_fixtures"])
    assert len(builds) == len(set(builds)) and set(data["observations"]) <= ids
    assert len(data["in_browser_fixtures"]) == len(builds) == len(data["launches"])
    for p in programs:
        k = p["id"]
        assert (p["method"] or 0) <= (p["vendors"] or 0)
        assert p["priority"] in LEVELS and re.fullmatch("[SBEI][1-6]", p["topic"])
        observed = data["observations"].get(k, [])
        if k in data["observations"]:
            assert len(observed) == len(builds) and observed
            if k in EVENTS:
                assert all(pair.startswith("---/") for pair in observed)
        mode = ("fixture" if not observed else "event" if k in EVENTS else
                "control" if k in FIXTURE else "pair")
        p.update(mode=mode, groups={}, pairs=observed)
        for name, pair in zip(builds, observed):
            assert re.fullmatch("[01-]{3}/[01-]{3}", pair)
            status = classify(pair, mode)
            p["groups"].setdefault(status, []).append(name)
        p["tally"] = {key: int("".join(values).count(char)) for values, key, char in [
            ([x.split("/")[1] for x in observed], "tp", "1"),
            ([x.split("/")[1] for x in observed], "fn", "0"),
            ([x.split("/")[0] for x in observed], "fp", "1"),
            ([x.split("/")[0] for x in observed], "tn", "0")]}
        p["hits"] = len(p["groups"].get("hit", []))
        controls = p["tally"]["fp"] + p["tally"]["tn"]
        p["noise"] = p["tally"]["fp"] / controls if controls else 2
    programs.sort(key=lambda p: (-(p["method"] or 0), list(LEVELS).index(p["priority"]),
                                  -p["hits"], p["noise"], p["title"]))
    for n, p in enumerate(programs, 1):
        p["rank"] = n
    return programs, data


def compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(", ", ": "))


@lru_cache(maxsize=1)
def collectors():
    """Reuse the local page's small read functions verbatim where self-contained."""
    source = (GUIDE / "examples/measure.js").read_text()
    functions = {}
    matches = re.findall(r'^  read\("(\w+)", (\(\) => .*?)\);$', source, re.M)
    for key, expression in matches:
        functions[key] = re.sub(r"\bn\.", "navigator.", expression)
    for key in ("globals", "attributes"):
        default = re.search(rf"const {key} = markers\.{key} \?\? (.*?);$", source, re.M)[1]
        functions[key] = functions[key].replace(key + ".", "(" + default + ").")
    return functions


def snippet(p):
    key = p["id"]
    example = ""
    if key in collectors():
        example = ("// On a supported test page\nconst observe = " + collectors()[key] + ";\n")
    elif p["mode"] != "fixture":
        example = ("// Use the finish callback from measure.js once after the test\n"
                   "const observe = finish => finish()." + key + " ?? null;\n")
    return (example + "const check = " + p["code"] + ";\n"
            + "check(" + compact(p["positive"]) + "); // true\n"
            + "check(" + compact(p["negative"]) + "); // false")


def rate(p):
    t = p["tally"]
    n = len(p["pairs"]) * 3
    if p["mode"] == "pair":
        return (f'Driven runs · {t["tp"]} hits, {t["fn"]} misses, {n-t["tp"]-t["fn"]} missing. '
                f'Controls · {t["fp"]} hits, {t["tn"]} quiet, {n-t["fp"]-t["tn"]} missing.')
    if p["mode"] == "event":
        return (f'Driven interactions only. Triggered {t["tp"]}, quiet {t["fn"]}, '
                f'missing {n-t["tp"]-t["fn"]}. '
                'No matching human input control.')
    if p["mode"] == "control":
        return (f'Instrumentation check. Expected triggers on both sides. '
                f'Observed {t["tp"]} driven and {t["fp"]} control triggers out of {n} each.')
    return 'Example inputs only. No measured browser result.'


def details(p):
    for status in RESULTS:
        labels = p["groups"].get(status)
        if labels:
            yield RESULTS[status], ", ".join(labels)


def counts(p):
    if p["method"]:
        return str(p["method"]) + (" vendor" if p["method"] == 1 else " vendors")
    return "Unconfirmed"


def markdown(programs, data):
    out = ["# Numbered signal catalog", "",
           "Sorted by the minimum number of distinct vendors documented using the technique. "
           "Ties favor practical use and then consistent local separation. Ranks can change. "
           "Use the stable identifier when referring to a check.", "",
           "Open the [browser matrix](index.html#matrix) to filter by anonymous build, "
           "sort by test results and see each repeat. Read the [study design](testing.md) "
           "before interpreting counts. The [runnable examples](examples/checks.js) treat missing "
           "input as unknown. A dash in the vendor column means unconfirmed. Snippets below assume complete observations.", "",
           "| # | Technique | Vendors | Use | Driven only |", "|---:|---|---:|---|---|"]
    for p in programs:
        n = p["rank"]
        hits = str(p["hits"]) if p["mode"] == "pair" else "—"
        out.append(f'| {n} | [{p["title"]}](#check-{n}) | {p["method"] or "—"} | '
                   f'{LEVELS[p["priority"]]} | {hits} |')
    for p in programs:
        out += ["", f'## Check {p["rank"]}', "", f'**{p["title"]}** · `{p["id"]}` · '
                f'{counts(p)} · {LEVELS[p["priority"]]}', "", p["caution"], "", rate(p), ""]
        if p["vendors"] and p["vendors"] != p["method"]:
            out += [f'Broader input group — {p["scope"]}. Documented in {p["vendors"]} '
                    + ("vendor" if p["vendors"] == 1 else "vendors") + ". "
                    "This count is excluded from the technique rank.", ""]
        for label, names in details(p):
            out.append(f"- **{label}** — {names}")
        if p["pairs"]:
            out.append("")
        out += ["```js", snippet(p), "```"]
    return "\n".join(out)+"\n"


def render(programs, data):
    template = Path(__file__).with_name("inventory.html").read_text()
    code = (GUIDE / "examples/checks.js").read_text()
    if "</script" in code.lower():
        raise ValueError("Cannot embed unescaped script closer")
    choices = "".join(f'<option value="{b}">{b}</option>' for b in data["builds"])
    totals = Counter(p["mode"] for p in programs)
    lines = []
    for p in programs:
        n, key, mode = p["rank"], p["id"], p["mode"]
        status = "".join(f'<div class="status {name}"><strong>{RESULTS[name]}</strong>'
                         f'<span>{", ".join(p["groups"][name])}</span></div>'
                         for name in RESULTS if name in p["groups"])
        text = ""
        if p["vendors"] and p["vendors"] != p["method"]:
            text = (f'<p class="related">Related input · {escape(p["scope"])} appeared in '
                    f'{p["vendors"]} vendor {"study" if p["vendors"] == 1 else "studies"}. '
                    'Excluded from the technique rank.</p>')
        matrix = ""
        if p["pairs"]:
            cells = "".join(f'<span><b>{b}</b> {value}</span>'
                            for b,value in zip(data["builds"],p["pairs"]))
            matrix = ('<details class="repeat"><summary>Individual trials</summary>'
                      '<p>Control / driven. Each digit is a fresh run. 1 triggered, 0 quiet, '
                      'and a dash means unavailable.</p><div class="pairgrid">'+cells+'</div></details>')
        if mode == "pair":
            badge = f'{p["hits"]} driven only'
        else:
            badge = {"event":"Input only","control":"Self-test","fixture":"Example only"}[mode]
        example = ('<p><a href="#probe-source">View the local collector</a></p>'
                   if mode != "fixture" else "")
        mask = {build:k for k,labels in p["groups"].items() for build in labels}
        lines.append(f"""<details class="record" id="sig-{key}" data-number="{n}"
 data-mode="{mode}" data-priority="{p['priority']}" data-topic="{p['topic']}"
 data-mask='{json.dumps(mask)}' data-hits="{p['hits']}" data-noise="{p['noise']}">
<summary><span class="num">{n:03d}</span><span class="name">{escape(p['title'])}</span>
<span class="vendors">{counts(p) if p['method'] else '—'}</span>
<span class="tested">{badge}</span><span class="expand" aria-hidden="true">+</span></summary>
<div class="inside"><div class="label"><span class="tag {p['priority']}">{LEVELS[p['priority']]}</span>
<a href="#{p['topic']}">Guide {p['topic']}</a><a href="#sig-{key}">#{key}</a></div>
<p>{escape(p['caution'])}</p>{text}<p>{escape(rate(p))}</p>
<div class="outcomes">{status}</div>{matrix}
<pre><code>{escape(snippet(p))}</code></pre><div class="runner"></div>{example}</div></details>""")
    return (template.replace("@PREDICATES@", code).replace("@BUILD_CHOICES@", choices).replace("@RECORDS@", "\n".join(lines))
            .replace("@SIGNALS@", str(len(programs))).replace("@PAIRS@", str(totals["pair"]))
            .replace("@BUILDS@", str(len(data["builds"]))))
