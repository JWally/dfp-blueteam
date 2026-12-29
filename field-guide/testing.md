# How to read the browser matrix

On 2026-12-29 we collected 198 completed runs across 33 locally installed browser builds on one Linux host. Each build has one randomly assigned letter code, A through AG. A letter means the same build on every row of this snapshot. Versions and variants can share an engine. These are not 33 independent browser families.

[Browse the matrix](index.html#matrix) · [Open the numbered list](index.html#catalog) · [Review the earlier studies](evidence.md)

## What actually separated the runs

| Observation | Driven only | Both fired | Quiet in both | Interpretation |
|---|---:|---:|---:|---|
| [Automation declaration](index.html#sig-driver) | 22 | 7 | 4 | Broadest consistent separation. Seven builds declared automation even in the control. |
| [Known automation globals](index.html#sig-globals) | 2 | 0 | 31 | L and V only. Both also declared automation. |
| [Page and worker languages differ](index.html#sig-worker_languages) | 2 | 0 | 31 | D and M only. Both declared automation in their controls as well. |
| [Page and worker platforms differ](index.html#sig-worker_platform) | 2 | 0 | 31 | F and T only. Both already declared automation in driven runs. |
| [Repeated canvas read changes](index.html#sig-readback) | 0 | 2 | 31 | B and J varied in both modes. Flagging them would pick up the build or settings. |
| [Legacy command events](index.html#sig-listeners) | 0 | 0 | 33 | The listener self-test succeeded everywhere. The natural event never arrived. |

The declaration fired on 87 of 99 driven runs and 21 of 99 controls. It missed 12 driven runs on A, C, G and AC. Neither the globals nor the two worker comparisons rescued those four misses. The two stock reference builds each had three driven hits and three quiet controls for this check.

Do not add the driven-only column down the table. Signals overlap, and adding a noisy rule can cost more than it gains. The [legacy transformation API](index.html#sig-transform) separated seven pairs but also fired in both modes on 19 builds. Its behavior can follow version and launch settings. Leave it in the lab.

## Experimental design

1. Start a visible process in a fresh test context on a virtual 1440 × 900 display. Serve one controlled page on loopback. Use the same installed executable for both modes. Alternate which mode goes first across repeats. A driver may select its own profile defaults and launch settings.
2. For the **control**, launch directly without a connected driver and let the page collect the passive sample. There is no person interacting. For the **driven run**, use a standard browser driver, activate the same button three times and press Enter. The page measures its own state and events.
3. Record passive observations before intentional self-tests. Finish the event sample and then dispatch one scripted click and four artificial listener events. Keep their outcomes separate. Never count a self-test as catching a browser.
4. Retain three completed runs per mode and build. Retry launches that never returned a sample in a fresh process. Only the first completed result for each slot counts. Some launches required retries, especially one undriven control. This sample describes completed launches, without estimating startup reliability.
5. Evaluate the same predicates offline and check agreement with the in-page evaluations where available. The examples ran inside 67 completed launches, covering both modes of every build at least once. All 223 passed trigger, quiet and missing-input checks. The synthetic tests validate predicate behavior. Only 57 checks also have observations from the page.

| Type | Count | How to read it |
|---|---:|---|
| Paired | 47 | A build earns **Driven only** for three quiet controls and three driven hits. **Both fired**, **Control only** and **Quiet in both** require the same consistency. A varying result is **Mixed**. Any missing reading takes priority as **Incomplete**. |
| Input only | 8 | The driven side supplied the events. There is no matching human baseline. Two builds lacked qualifying pointer samples. |
| Self-test | 2 | Synthetic stimuli check the measurement path in each mode. A trigger means the instrumentation worked. |
| Example only | 166 | Synthetic examples exercise the predicate. No live result is assigned. Server decisions and account relationships require their own evidence. |

The centered-click example triggered on all 31 builds with eligible pointer input. The test repeatedly used a single button, so a person could match that pattern too. None of the 93 eligible driven pointer samples triggered the untrusted-click predicate. All 198 separate scripted clicks did. Event trust alone cannot identify a human.

## Ranking and coverage

The default order uses the minimum number of distinct vendor implementations documented using the mechanism in the local review. We counted a vendor once per technique across versions, repositories and repeated captures. The collection includes first-party implementations. Evidence can be a direct read of an automation indicator, a decoded signal, an implemented check or an integration contract. For instance, checking pointer event trust counts for the mechanism. Counting three pointer activations is our example. None of these establishes a blocking decision, the exact sample threshold or current market share. Names and per-vendor attribution are omitted.

The catalog assigns a count to 49 techniques, including 13 with multiple documented implementations. A dash means there was insufficient evidence to assign a count. A separate related-input count appears where useful. For example, collecting window geometry does not establish a zero-size rule. Related counts never increase the rank.

Ties favor **Start here** for server or workflow checks, **Corroborate** for supporting evidence, **Lab only** for experiments and **Avoid** for practices to audit or remove. The next tie breakers favor more consistently separated builds and a lower observed control trigger rate. The result sorts include paired checks only. Rank numbers stay fixed while filtering. Use the stable check ID across revisions.

## Trial format

[trials.json](trials.json) contains anonymous codes, run counts, in-browser fixture coverage and outcomes. Each observations array follows the builds array. The two halves of `000/111` represent three quiet controls and three driven hits, in repeat order. A dash denotes unavailable data. Counts beside a check include all available individual readings, even if another repeat is missing. Build labels summarize complete groups only. The fixture count for a build is the number of modes where its in-page suite completed successfully at least once.

The [local collector](examples/measure.js) is for a disposable test page. The study supplied additional tool-specific event names, property markers and root attributes. The public defaults are shorter. The [predicates](examples/checks.js) operate on normalized observations. Raw device values, paths, per-installation identifiers and the letter lookup are excluded. The letter codes support comparisons inside this snapshot. They are not cross-study identities or a guarantee against re-identification from patterns.

## Limits on interpretation

A control trigger is a false alarm for this comparison. A quiet driven observation is a miss for this driver task. The rates describe a small, correlated lab sample with fixed hardware and a single workflow. They cannot establish zero false positives or zero false negatives in the field. Before considering enforcement, measure supported devices, accessibility tools, privacy settings, shared machines, ordinary account changes and independently labeled outcomes. Follow the [evaluation plan](evidence.md#how-to-evaluate-a-candidate).
