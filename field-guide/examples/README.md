# Run the examples offline

## JavaScript checks

Use Node.js 18 or newer inside this directory. Run `node checks.js` to test every [predicate](checks.js) with trigger, quiet and missing inputs. A failure produces a nonzero exit status. The [numbered list](../numbered.md) includes a stable ID for each predicate.

```js
const {all} = require("./checks.js");
const check = all.find(row => row.id === "worker_platform");
check.evaluate({same: false}); // true
check.evaluate({same: true});  // false
check.evaluate({});            // null
```

A trigger only means the predicate matched. The label and caveat explain how to interpret it. In particular, an **Avoid** example recognizes an invasive collection practice for audit. It never performs that practice.

## Measure a local page

In a disposable page you control, load [checks.js](checks.js) and [measure.js](measure.js) as ordinary scripts after a single button. Run the first line in the page console, allow the setup to finish, then click the button three times and press Enter with it focused. Run the remaining lines once.

```js
const finish = await measure(document.querySelector("button"));
// Perform the inputs before calling finish.
const {readings, failed} = fieldChecks.runSuite(finish());
console.table(readings);
```

Reload to repeat. Keep the page isolated. The collector exercises a scripted click and four synthetic events after the real sample. It compares some local browser properties, creates a temporary frame and worker where supported, reads a small canvas and removes a temporary session storage entry. It makes no requests. The code accompanying the guide uses short example marker lists. The [study](../testing.md) used additional local tool names. Opening the guide itself runs no probes.

## Python switching checks

Run these commands inside this directory with Python 3.10 or newer. The example uses the standard library, creates no files with these flags and makes no network requests.

```sh
python3 -B switches.py
python3 -B -m unittest -v
```

The [example](switches.py) uses invented events. The [tests](test_switches.py) cover paired changes, missing evidence, tabs, retry handling, short-window counts, scoping and malformed events. The output shows the tenant, action, event identifier and reasons.

```text
t claim check S1
t claim finish S2
t claim grant-2 S5
```

The first two lines describe one journey. The profile changed at the check and returned at the finish. The last line marks the third account associated with a recipient. These are observations for review. The example makes no access or benefit decisions.

## Input assumptions

The function `review(events, seconds=..., breadth=...)` expects a small, complete batch. Set both parameters explicitly. The 60-second window and breadth of three in the demo are arbitrary fixture values. Choose policy windows from measured traffic.

| Input | Contract |
|---|---|
| `at` | Server timestamp in integer seconds. The trailing interval excludes its left endpoint. |
| `tenant`, `action` | Independent scopes. Never combine organizations or unrelated action types. |
| `event_id` | Server identifier for one step, stable across delivery retries. Assign a distinct ID to the committed record. Pre-deduplicate business operations in the authoritative ledger. |
| `lane`, `step` | Server sequence for one journey with positive consecutive step numbers. Omit both for unrelated records. Start a fresh lane on an approved handoff. |
| `client`, `transport` | Coarse comparable classes from the client and an independent server observation. Omit either if the observation is ineligible. Never put raw addresses or full fingerprints here. |
| `committed` | True only for a final server-confirmed action. |
| `account`, `handle`, `recipient` | Opaque tenant-scoped references. An empty string means unknown. Never use a shared placeholder for missing data. |

## Reading the reasons

- **S1 and S2** compare consecutive complete pairs. S2 replaces S1 on the return step. Collapse repeated pairs. A missing component, a sequence gap or an expired observation breaks the comparison.
- **S3** counts accounts per handle, **S4** handles per account and **S5** accounts per recipient. Emit a reason only on crossing the chosen breadth. A count can fall below it and cross again after expiry.
- A single record can carry several reasons. Group them for review. The example measures breadth only. Review handle diversity for S5 separately. The example does not infer account age, beneficiary eligibility or a device owner's identity. [S6](../switching.md#s6-a-checkpoint-fails-but-the-journey-continues) requires an authoritative operation ledger and is outside the example.

For reproducibility, the example orders ties by step and then event identifier. In real data use the server's causal sequence. Ambiguous ordering and conflicting duplicate identifiers require investigation before evaluation. Supply a full window of history before the first operation you intend to assess. For large streams replace the batch scan with expiring, tenant-scoped distinct counts and durable idempotency records.

## Review a release inventory

The [release check](release_check.py) compares an approved list against a public build manifest. Run `python3 -B -m unittest -v test_release_check` for its [five tests](test_release_check.py). These use invented files. No script reads a deployment or contacts an external site.
