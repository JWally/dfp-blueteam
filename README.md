# Bot detection and account switching

[**Read the field guide**](https://jwally.github.io/dfp-blueteam/field-guide/) · [**Compare browser results**](https://jwally.github.io/dfp-blueteam/field-guide/#matrix) · [**What held up in the exercises**](https://jwally.github.io/dfp-blueteam/field-guide/#after-action)

A defender’s reference with 223 numbered checks, editable examples and 24 investigations. Search by signal, compare anonymous browser builds and inspect the control results behind each finding.

## Start with a question

| Question | Read |
|---|---|
| Which checks picked up automation? | [Numbered catalog](field-guide/numbered.md) and [study design](field-guide/testing.md) |
| What happened when the client report changed? | [Ten cases from the exercises](field-guide/after-action.md) |
| Did someone switch accounts or devices? | [Switching patterns](field-guide/switching.md) |
| Was the final action authorized? | [Request and action integrity](field-guide/requests.md) |
| Do the browser’s claims agree? | [Browser consistency](field-guide/browser.md) |
| How do we distinguish automation from assisted input? | [Interaction checks](field-guide/interaction.md) |
| What did obfuscation protect? | [Client code protection and release checks](field-guide/hardening.md) |
| How strong is the evidence? | [Study notes and evaluation plan](field-guide/evidence.md) |

The matrix covers 198 completed runs on 33 browser builds on one host. Of the 223 checks, 47 have paired observations, eight have driven input only, two are instrumentation tests and 166 use example inputs only. The study did not measure a production false-positive rate.

Vendor counts refer to documented mechanisms in the reviewed material. The guide omits vendor and browser identities. The build letters apply only to this snapshot.

## Use it offline

Download the repository and open [field-guide/index.html](field-guide/index.html) in a browser. That single file includes the guide, examples and trial results. Editing the example JSON runs a local predicate. Opening the guide performs no device checks.

For a text edition, use the [guide index](field-guide/README.md). The [example instructions](field-guide/examples/README.md) cover local tests, switching and release review.

## Rebuild and test

Use Python 3.10 or newer with `markdown-it-py` and Node.js 18 or newer. From the repository root, run

```sh
python3 -B tools/build_field_guide.py
python3 -B -m unittest tools.test_field_guide
python3 -B -m unittest discover -s field-guide/examples
node field-guide/examples/checks.js
```

The builder generates the [offline file](field-guide/index.html) and [numbered list](field-guide/numbered.md) from the articles, [catalog](catalog.json), [examples](field-guide/examples/checks.js) and [trial data](field-guide/trials.json). If a measured predicate changes, collect fresh observations or retire its old results.
