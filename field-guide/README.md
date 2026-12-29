# Field guide to bot detection and account switching

**[223 numbered checks](numbered.md)** · **[Offline catalog](index.html#catalog)** · **[Browser matrix](index.html#matrix)** · **[How we tested](testing.md)**

The catalog starts with the most frequently documented techniques. Select a build letter or sort by the number of builds where a check fired only under automation. Open any row to edit synthetic JSON. Only the local predicate runs, and the result updates as you type. The 24 investigations below group related checks around a decision.

Start with the operation you want to protect. A shopper switching from Wi-Fi to a mobile network, a staff member using several accounts and a bot collecting a limited benefit can all look unusual. The useful question is which relationships changed, what remained stable and whether the service actually granted anything.

**[What held up in the red-team exercises](after-action.md)** compares the strongest observed defenses, the fastest disclosures and an apparent success that fell apart under a control test.

For release engineering, see [reverse engineering and client code protection](hardening.md). The ten recommendations cover server trust, source maps, obfuscation tradeoffs and release tests.

## Where to start

| What you see | First check | What would change the decision |
|---|---|---|
| A session changes character at confirmation | [Compare the two contexts](switching.md#s1-context-changes-before-confirmation) | Was there an approved handoff? Does independent server evidence also change? |
| Many fresh accounts, few obvious browser tells | [Look for shared recipients](switching.md#s5-different-accounts-converge-on-one-destination) | Are the benefits actually limited per recipient? Did they commit? |
| A browser claims a normal configuration | [Compare related claims](browser.md#b1-compare-browser-claims-across-contexts) | Which contexts produced comparable measurements? Do several findings share one cause? |
| A check quietly stops reporting | [Audit expected coverage](requests.md#e3-detect-silently-missing-checks) | Did the loss affect one sensitive step or everyone on the new build? |
| A form is completed unusually fast | [Identify the input method](interaction.md#i1-distinguish-typing-paste-and-assisted-entry) | Does ordinary assisted entry explain the timing? |
| A dashboard says blocked but accounts still appear | [Trace the final outcome](requests.md#e6-reconcile-detection-with-enforcement) | Which server operation consumed authorization and granted the result? |

## What to try first

1. **Establish the outcome.** Join eligibility, actual observations, the server decision and the final operation. This exposes silent failures before adding more probes.
2. **Compare like with like.** Start with B1 and S1. The strongest matched observations here were a difference in related browser claims and a change in page access across session contexts. Their effects on production fraud are unknown.
3. **Test switching in observation mode.** Try S3 through S5 on a single workflow with confirmed outcomes. Count distinct relationships, keep retry noise out and include shared-device controls. [Run the synthetic examples](examples/README.md) without contacting any service.

## Technique index

The evidence column describes what the studies established. **Access** means a page outcome was observed. **Signal** means a measurable difference was recorded. **Mechanism** means the check was present. **Proposal** means the design still needs an experiment. The [evidence notes](evidence.md) explain the comparisons, limits and evaluation metrics.

### Session and account switching

| ID | Check | Evidence |
|---|---|---|
| S1 | [Context changes before confirmation](switching.md#s1-context-changes-before-confirmation) | [Access](evidence.md#r1) |
| S2 | [A profile changes and then returns](switching.md#s2-a-profile-changes-and-then-returns) | [Proposal](evidence.md#r1) |
| S3 | [One handle serves many accounts](switching.md#s3-one-handle-serves-many-accounts) | [Proposal](evidence.md#r6) |
| S4 | [One account acquires many handles](switching.md#s4-one-account-acquires-many-handles) | [Proposal](evidence.md#r6) |
| S5 | [Different accounts converge on one destination](switching.md#s5-different-accounts-converge-on-one-destination) | [Proposal](evidence.md#r7) |
| S6 | [A checkpoint fails but the journey continues](switching.md#s6-a-checkpoint-fails-but-the-journey-continues) | [Proposal](evidence.md#r7) |

### Request and action integrity

| ID | Check | Evidence |
|---|---|---|
| E1 | [Establish which address the service observed](requests.md#e1-establish-which-address-the-service-observed) | [Proposal](evidence.md#r8) |
| E2 | [Tie approval to the final operation](requests.md#e2-tie-approval-to-the-final-operation) | [Mechanism](evidence.md#r9) |
| E3 | [Detect silently missing checks](requests.md#e3-detect-silently-missing-checks) | [Signal](evidence.md#r10) |
| E4 | [Match the page to the submitted action](requests.md#e4-match-the-page-to-the-submitted-action) | [Mechanism](evidence.md#r11) |
| E5 | [Verify independent network observations](requests.md#e5-verify-independent-network-observations) | [Mechanism](evidence.md#r8) |
| E6 | [Reconcile detection with enforcement](requests.md#e6-reconcile-detection-with-enforcement) | [Access](evidence.md#r5) |

### Browser consistency

| ID | Check | Evidence |
|---|---|---|
| B1 | [Compare browser claims across contexts](browser.md#b1-compare-browser-claims-across-contexts) | [Signal](evidence.md#r2) |
| B2 | [Compare an API declaration with its behavior](browser.md#b2-compare-an-api-declaration-with-its-behavior) | [Signal](evidence.md#r3) |
| B3 | [Separate unstable reads from unstable rendering](browser.md#b3-separate-unstable-reads-from-unstable-rendering) | [Signal](evidence.md#r4) |
| B4 | [Check a small capability matrix](browser.md#b4-check-a-small-capability-matrix) | [Mechanism](evidence.md#r12) |
| B5 | [Check which changes the application introduced](browser.md#b5-check-which-changes-the-application-introduced) | [Proposal](evidence.md#r3) |
| B6 | [Test temporary storage before inferring churn](browser.md#b6-test-temporary-storage-before-inferring-churn) | [Mechanism](evidence.md#r12) |

### Interaction and automation

| ID | Check | Evidence |
|---|---|---|
| I1 | [Distinguish typing, paste and assisted entry](interaction.md#i1-distinguish-typing-paste-and-assisted-entry) | [Mechanism](evidence.md#r13) |
| I2 | [Check whether a pointer activation was possible](interaction.md#i2-check-whether-a-pointer-activation-was-possible) | [Mechanism](evidence.md#r13) |
| I3 | [Measure active time between steps](interaction.md#i3-measure-active-time-between-steps) | [Mechanism](evidence.md#r11) |
| I4 | [Test the listener before trusting silence](interaction.md#i4-test-the-listener-before-trusting-silence) | [Proposal](evidence.md#r10) |
| I5 | [Separate an assistant's presence from its actions](interaction.md#i5-separate-an-assistants-presence-from-its-actions) | [Signal](evidence.md#r14) |
| I6 | [Calibrate timing against a local control](interaction.md#i6-calibrate-timing-against-a-local-control) | [Mechanism](evidence.md#r3) |

## Review one case at a time

Suppose a session has three related browser mismatches, a changed IP and a fast form submission. Group the related fields into one browser observation. Check for mobile handoff and autofill. If those explain the rest, avoid adding friction. If separate first-party records also show several new accounts receiving a limited benefit at the same destination, review the benefit under the applicable business rule.

**Privacy boundary.** Prefer observations already necessary for the action. Keep identifiers tenant-scoped, minimize retention and honor consent and deletion. Exclude extension inventories, local network scans, clipboard or form contents, persistent render hashes and raw movement traces. Provide a usable recovery path and accessible alternatives.

**Using this guide.** This directory stands alone. It contains no product-to-technique mapping. The examples use synthetic records. Measured results use anonymous local browser trials. The [evaluation plan](evidence.md#how-to-evaluate-a-candidate) explains what to measure before using a signal for enforcement.
