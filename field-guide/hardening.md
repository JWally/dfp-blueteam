# Reverse engineering and client code protection

Assume someone can read the entire shipped program. If that lets them approve an operation, fix the authorization boundary first. If it only makes proprietary code easier to understand, weigh the cost of making it harder to read against slower releases, slower pages and harder debugging.

Read the **[anonymous exercise review](after-action.md)** for the cases behind this advice, including [what fell quickly](after-action.md#what-fell-quickly) and [what survived](after-action.md#what-held).

**A concrete example.** A browser reports that three checks passed. The service has one matching receipt. Renaming the client functions or compiling them to bytecode leaves the server with the same one receipt. Compare [expected and verified observations](requests.md#e3-detect-silently-missing-checks) and keep private policy in the service.

These ten recommendations are engineering guidance. They have no vendor prevalence or browser detection score.

## Decide what needs protecting

| Asset | First control | Release question |
|---|---|---|
| Authorization and benefit policy | Server decision at commit | Could an unverified browser claim alone grant the benefit? |
| Secrets and private scoring logic | Keep them off the client | Could we publish the bundle without rotating a key or revealing private policy? |
| Original source and internal notes | Restrict debug artifacts | Can the on-call team resolve a production error without publishing the map? |
| Proprietary client implementation | Small public surface and optional obfuscation | What extra review effort does the transform buy and what does it cost users? |
| Integrity of distributed code | Controlled builds and reviewed asset versions | Does the shipped version match what we approved? |

## Protect the decision

### 1. Separate evidence from authority

Collect only what the operation needs. Put privileged credentials, private thresholds, relationship history and the final policy on the server. Public site identifiers and public verification keys can be visible by design. Treat values supplied by the page as claims even when the page packages them in a signed or encrypted message. Check who controls the signing authority and what it actually observed. See the [web frontend security guidance](https://cheatsheetseries.owasp.org/cheatsheets/Web_Frontend_Security_Cheat_Sheet.html).

### 2. Bind approval to one operation

Resolve a short-lived server record for the right tenant, account, action, recipient and operation version. Require fresh authorization after a material change. Commit and consume the approval atomically. Make legitimate retries idempotent. Test expiry, account switching and duplicate delivery with invented operations. See [request and action integrity](requests.md).

### 3. Limit what the response discloses

Send a clear result and a useful recovery action. Keep rule identifiers, cutoffs, raw browser details and internal score components in access-controlled diagnostics. Use an opaque support reference. Test cross-tenant denial for both the screen and its export. Keep the user's right to an explanation or review intact. Follow [server-side authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html).

## Reduce accidental disclosure

### 4. Publish from an explicit inventory

Generate a clean public directory per release. Compare it with an independently reviewed plan. Include dynamic chunks, workers, styles, static configuration and alternate encodings. Keep development fixtures, unredacted test records, build logs and staging configuration outside that directory. Reconcile the final published inventory after packaging and cache changes.

### 5. Keep private source maps useful

For private code, store maps and debugging symbols with the exact release in restricted tooling. Verify that a marked synthetic error resolves there. Check public artifacts for standalone maps, embedded data, map annotations and response headers. Removing a reference alone leaves a separately published file available. The [source map specification](https://tc39.es/ecma426/) describes both header and inline linkage.

**Try the release check.** The [Python example](examples/release_check.py) compares two local JSON exports. In this example the private source map should stay in the debugging system.

```python
from release_check import review

approved = ["main.js"]
public = [
    dict(path="main.js", sourceMapLink=False, inlineMap=False, debugBuild=False),
    dict(path="main.js.map", sourceMapLink=False, inlineMap=False, debugBuild=False)
]
assert review(approved, public) == [
    ("main.js.map", "debug artifact"), ("main.js.map", "unexpected")
]
assert review(approved, public[:1]) == []
```

Use `python3 -B release_check.py approved.json public.json` inside the examples directory. Supply a list of approved path strings and a list of public objects with the four fields above. Set `sourceMapLink` for file annotations or response headers, `inlineMap` for embedded maps and `debugBuild` for diagnostic builds. The build pipeline must supply those facts. Unknown flags, empty inventories and duplicates fail review. This example cannot discover files omitted from the export or detect arbitrary secrets in a file. The [tests](examples/test_release_check.py) cover clean, exposed and incomplete inventories.

## Choose an obfuscation budget

### 6. Establish the simple baseline

Start with a production build, remove unused code and development instrumentation, and minify internal names. Preserve required license notices. Define public exports, wire keys, reflection, localization and accessibility labels as compatibility requirements. A smaller public module surface can also reduce maintenance cost.

### 7. Evaluate selective obfuscation against that baseline

Pick one component whose implementation genuinely has independent value. Compare the same release with and without a reviewed transformation. Keep maps private, retain the build configuration and verify equivalent outputs on the same inputs. Review ownership and data-handling terms before giving proprietary source to any build service.

| Option | Possible benefit | Cost to check |
|---|---|---|
| Minification and local identifier renaming | Smaller files and fewer descriptive internals | Public exports, error reports and stack reconstruction |
| More aggressive property or control-flow transforms | May increase time to understand a small proprietary module | Dynamic property lookups, parse time, long tasks, bundle growth and maintenance |
| Compiled modules including WebAssembly | May suit an existing compute-heavy component | Startup, imports, exported interfaces, debugging and platform coverage |
| Server-side execution | Keeps the implementation and private inputs off the client | Latency, availability, cost and explicit request authorization |

String encoding, bytecode and compiled formats still deliver material the client can use. Avoid shipping secrets in any of them. Do not penalize debugging tools, privacy settings or an unexpected execution speed. Avoid disruptive anti-debugging behavior that harms support and accessibility.

## Check the delivered build

### 8. Control the delivery path

Pin dependencies, review build changes, retain release provenance and verify the artifact selected for deployment. For stable external scripts or styles, consider [subresource integrity](https://www.w3.org/TR/SRI/) with appropriate cross-origin settings. Test a mismatched fixture and a recovery path. This control checks resource bytes against trusted page metadata. It cannot establish the truth of a session's later browser reports.

### 9. Measure the tradeoff

Give a reviewer a bounded task on your own sample component, such as explaining how it classifies an invented input. Compare time and correctness across matched builds. Rotate reviewers or use equivalent tasks to limit learning effects. Separately compare compressed size, slow-device startup, long tasks, lost events, crash rate, symbolication and accessibility. Check agreement on both trigger and quiet fixtures. The [browser matrix](index.html#matrix) is a baseline for detection behavior. It did not compare obfuscators.

### 10. Rehearse rollback

Keep the previous reviewed build, service compatibility window and matching private symbols available. Set rollback thresholds before rollout. Revert when correctness, accessibility, visibility into failures or user experience regresses beyond that budget. If the only benefit is a harder-to-read file, record that finding and keep the simpler build.

**Release review.** Have one person verify the public inventory, another resolve a synthetic error through private tooling and the service owner show that a missing or mismatched approval cannot commit a benefit. Those checks answer different questions.
