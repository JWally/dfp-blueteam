# What the comparisons actually showed

The review covered 41 local repositories and two companion study folders, including the comparative index, its seven guides, five dossiers and the later field notes. The review cutoff was 2026-12-29. These notes synthesize recorded results. The [browser matrix](index.html#matrix) reports a separate [local study](testing.md). No external challenge, signup, transaction or vendor assessment was run for this guide.

The references below group related observations by question. Each is a summary across the relevant evidence, with product names, sites, proprietary field names and identifiers omitted. The reference numbers identify findings. They do not identify systems or imply independent replications. A repeated citation of the same run counts once.

The [exercise review](after-action.md) traces the strongest results back to their last verified step, including [the comparison that changed a conclusion](after-action.md#the-control-that-changed-our-conclusion).

## Evidence labels

| Label | What was recorded | What remains open |
|---|---|---|
| **Access** | The application or edge served, challenged or refused a request | Which individual check caused it and whether a later action completed |
| **Signal** | A measured value, missing observation or classification changed in a comparison | Whether it drove enforcement |
| **Mechanism** | A check or design appeared in an implementation, trace or integration description | Whether it reliably separates automation from legitimate use |
| **Proposal** | A defensive adaptation suggested by those observations | Its incremental value and operating cost |

Labels describe the source of an idea. Every recommended implementation in this guide still needs local validation. No entry has an established production detection rate.

## R1

**Request continuity · October to December 2026.** A page-access comparison reported a successful response with matching session context and a refusal when either the declared browser or language header changed separately. A second comparison on that page distinguished an automated launch from a normal launch. No purchase, login or durable device identity was verified by those differences. The proposed two-family transition in S1 is a conservative adaptation.

## R2

**Related browser claims · November 2026.** On the same site and network, an automated headless session had three inconsistencies across related browser fields. A normally launched session had zero. An unrelated private-mode indicator was also wrong in the automated run. The pair changed launch mode and automation together. It cannot isolate the cause or establish a transaction verdict.

## R3

**Control matrix · December 2026.** A five-configuration comparison reported the same automation boolean in every column. An API wrapper indicator separated one configuration. Two debugger indicators also appeared in the nominal control. In a separate local comparison, an automated profile and the ordinary control had the same count of findings. This supports measuring which observations actually vary and grouping related ones. It does not support a universal threshold.

## R4

**Rendering · December 2026.** A repeat-render comparison showed a large difference on one noise-enabled profile and no difference in the ordinary control or a second automated configuration. Separate browser controls also showed that legitimate privacy protections can vary repeated reads. The tests measured different operations. Keep same-buffer reads separate from independent draws.

## R5

**Classification and enforcement · December 2026.** One test integration returned a bot classification alongside an allow action with an unvalidated deployment key. A different access check challenged a nominal control alongside automated sessions. The first result says little about production policy. The second makes the control failure important. Neither is evidence of reliable discrimination.

## R6

**Identity continuity · October to December 2026.** One paired collection returned a different visitor reference and a different score after multiple reported attributes changed. Other integration descriptions separated browser, device, account and network references. These observations motivate keeping those relationships separate. The field studies did not validate a many-to-many switching detector.

## R7

**Repeated registrations · late December 2026.** Some registration attempts hit a checkpoint or timed out before a later attempt succeeded. Follow-up records distinguished accounts created from accounts subsequently verified. The reports had no reliable downstream abuse labels. Recipient convergence is a proposed business-level check. A completed signup alone cannot supply its ground truth.

## R8

**Network attribution · November to December 2026.** Some integrations used independent resolver or transport observations. One local feature test only established that a lookup was attempted. Later registrations with varying asserted network context had mixed outcomes. Those records leave the downstream model inputs unclear. A separate controlled study found that a client-reported success could be stored alongside a failed independent verification. The address from the trusted network path remained stable when the supplied claim changed. Preserve both results with their provenance.

## R9

**Action scope · October to December 2026.** The studies described expiring tickets, site binding and server verification. Some requests failed before a challenge could start. Other studies saw challenges render without a final result or saw signup proceed. These are separate checkpoints. They do not establish atomic redemption or resistance to concurrent submissions.

## R10

**Silent collection loss · November 2026.** A local flag matrix found an enabled capability that produced no expected fields after a permission setting was overwritten. Another check ran under an unexpected switch. The tests established a configuration and observability problem locally. Production scoring was outside the experiment.

## R11

**Journey phases · December 2026.** Traces showed initial collection, later refreshes, lifecycle listeners and response metadata read back by the page. Static inspections also found visibility-triggered delivery. The source material supports phased collection. It does not demonstrate that any specific server reconciled the phases or that the client receipt proved human input.

## R12

**Capability and storage checks · December 2026.** The index documented matrices of media capabilities and temporary storage round trips. These complement single property checks. No sufficiently broad comparison isolated their incremental value across device families, storage restrictions or software decoding.

## R13

**Interaction context · December 2026.** Implementation reviews found separate categories for replacement, paste and assisted form entry, and separate observations for event trust, position, visibility and focus. They establish that this context can be represented. They do not show which events affected a server decision. This guide intentionally drops content and fine-grained trajectories.

## R14

**Assistant indicators · December 2026.** Controlled marker fixtures triggered several detectors and left other lookalikes quiet. The experiment measured recognition of selected artifacts. It did not establish that a real assistant was actively controlling a browser or that an action was abusive.

## How to evaluate a candidate

1. **Choose the unit.** Count one server operation per tenant and action. Deduplicate retries and join final outcomes after the same observation horizon for all groups. Keep authorizations, completions and later confirmed abuse as separate labels.
2. **Run paired controls.** Start with an ordinary session and authorized automation on the same route, build and network. Then vary one factor at a time. Include assistive input, enterprise routing, mobile handoff, private mode, shared devices and slow hardware. Rerun on each relevant release.
3. **Measure incremental value.** Compare the existing policy with the candidate in observation mode. Count additional independently confirmed abusive operations found and additional legitimate operations challenged at the same review capacity. Keep unlabeled and ineligible populations visible. A block by the existing policy is not a ground-truth label.
4. **Hold out later traffic.** Keep related accounts and handles together when splitting data. Report denominators and uncertainty by cohort. Sample quiet traffic as well as alerts. If only flagged actions receive labels, describe that selection bias and leave recall unknown.
5. **Define a stop condition.** Set a review budget, a false-positive ceiling per cohort, a latency budget and a person responsible for disabling the rule. Roll back on a coverage collapse, an unsupported build or a disproportionate increase in friction. Retire signals that add no lift.

| Metric | Numerator | Denominator |
|---|---|---|
| Coverage | Operations with all required comparable observations | Eligible operations |
| Review precision | Independently confirmed abuse among reviewed operations | Reviewed operations with mature labels |
| Added friction | Legitimate actions newly challenged by the candidate | Eligible, independently labeled legitimate actions |
| Recovery | Challenged operations eventually completed | Challenged operations with a complete observation window |
| Unresolved share | Operations still missing an outcome | All operations in the evaluation cohort |

**Illustrative calculation.** Suppose 1,000 operations are eligible, 850 have comparable observations and 12 would enter the review queue. If six are confirmed abusive, four legitimate and two unresolved, coverage is 85% and labeled review precision is 6/10. Only 10 of the 12 have labels. Neither figure estimates the share of all abuse caught.

## Public design references

- Use [layered bot defenses and per-flow limits](https://cheatsheetseries.owasp.org/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet.html) to choose a proportionate response and independent review criteria.
- Follow the [browser fingerprinting privacy guidance](https://www.w3.org/TR/fingerprinting-guidance/) when deciding which measurements to omit. Favor existing first-party context, short retention and aggregate results. Do not reconstruct deleted state.
