# What held up in the red-team exercises

The strongest result came from a system that let us read part of its client report. A valid session worked. When the same evidence appeared outside that session, the server rejected it. In another exercise, the team estimated that understanding a compiled client took several days. Our own receiver accepted the changed report. We never saw how the real service would have scored it.

**A useful test for any design is to give the reviewer the readable report up front. Which decisions can the server still defend?**

[What held](#what-held) · [Where the line moved](#where-the-line-moved) · [What fell quickly](#what-fell-quickly) · [How to score a retest](#how-to-score-a-retest)

## What held

The ranking follows the strength of the observed comparison. A control earns credit only for the step where we saw it work.

### 1. The server recognized its own session

**Strongest rejection test.** A profiling request worked in its original session. Reuse outside that context and a separate mismatch both returned HTTP 400. The client exposed enough information to understand the report structure. That knowledge did not supply the missing server state.

**What survived.** The receiver enforced a relationship between the report and the session. We could not isolate every input to that decision or observe a downstream transaction. In the next build, keep a valid same-session control beside every rejection test.

### 2. The network observer had its own evidence

**Strongest partial failure.** In a development environment, changing browser claims moved the browser component from a bot verdict to clean. The combined assessment moved only as far as suspicious. The server still saw a network risk, and an independent verification stayed negative even though the client claimed success.

**What survived.** The server had a second source of evidence the browser could not author. The weak spot was that the system also stored the unverified success claim. A later consumer could easily mistake it for a verified observation. Keep [claimed and verified coverage](requests.md#e3-detect-silently-missing-checks) separate in storage, policy and reporting.

### 3. The edge checked continuity at the page

**Strongest page comparison.** A page loaded with matching session context. With the same session reference and changed request context, it returned HTTP 403. A separate comparison on that page also showed an automated visit challenged while the ordinary visit loaded.

**What survived.** The edge made an access decision even though a related collector could issue a cookie. The tests establish page access only. They leave open how a normal handoff, a changed preference or a legitimate privacy setting would fare. Test those cases before making a context change a reason to deny access.

### 4. One challenge stopped the tested signup

A visual challenge rendered, the attempt ended without a verified result and no account was created. That is a real stop in the observed workflow. It is weaker evidence than the paired tests above because there was no comparable successful control for that step.

Elsewhere a different visual challenge passed on the third attempt and the account reached login. The first two failures bought delay. Counting only the first attempt would have given the wrong answer about the account.

## Where the line moved

### 5. The hardest client to read still produced usable output

The highest difficulty rating went to a client built around a custom interpreter. Its instructions and data were hard to follow together, and some fields stayed unexplained. The team could still run the original implementation locally and observe fresh output. The interpreter bought time against someone trying to recreate it from scratch. It bought much less against someone who only needed to observe its behavior. No access decision was tested.

### 6. Compiled code hid the implementation better than the data

One retrospective estimated **several days** to understand a compiled client. The report was visible while the program was using it. A changed record reached a local receiver. A broader summary described this as a live success, but the primary run explicitly says no telemetry reached the service. We credit the local result only.

Another compiled module resisted complete independent reproduction. The team could still see the input record. That is a meaningful win for implementation concealment and a loss for the narrower goal of keeping those fields secret from the person running the program.

**The memory question.** A program can encrypt a report with AES and still have a readable copy in its heap while it prepares the data. One report also described key material in client memory. That does not mean every snapshot contains a usable key. The more general finding was that the program already had the readable data. Seeing it required no failure of the encryption algorithm. Keep private scoring logic and privileged secrets out of distributed code. See the [client security guidance](https://cheatsheetseries.owasp.org/cheatsheets/Web_Frontend_Security_Cheat_Sheet.html).

### 7. An expensive challenge had a cheap acceptance test

One build used a substantial client interpreter to perform work. The issuing service returned fresh tokens in the baseline comparison and for several invalid answers. Correct work was therefore unnecessary for issuance in that deployment. We did not establish whether a later operation would honor those tokens.

For a release check, compare a correct fixture with one intentionally invalid fixture. Verify both the issuer's decision and whether the [final operation](requests.md#e2-tie-approval-to-the-final-operation) committed. Measuring CPU time alone would have missed the failure.

### 8. Authentic results still let automation through

In a separate live exercise, earlier attempts stopped at verification. Later automated sessions received genuine passes and continued through signup. A follow-up confirmed login. The evidence supports a failure to distinguish the tested automation. There was no demonstrated counterfeit approval. Review acceptance quality and final eligibility separately from proof authenticity.

### 9. A persistent label looked stronger than it was

One classifier retained its invalid-traffic label when the reported identity changed. An ordinary browser in the same network environment received the same label. The label was stable, but the comparison gave it no credit for separating those sessions. Elsewhere, a test integration produced the same risk label alongside both allow and block actions. The final application decision remained unknown.

### 10. Valid pieces formed an inconsistent identity

A test collector rejected an invalid device reference. It accepted individually valid references that belonged to different test devices. Validation worked for the individual value and failed to enforce the relationship. The test ended at collection, so the downstream identity decision remains unknown.

The release test needs three cases. A valid pair should succeed, an invalid component should fail, and a mismatched pair should never inherit the trust earned by either device. See [changes in session context](switching.md#s1-context-changes-before-confirmation).

## What fell quickly

The notes give estimates for individual tasks. **We found no timed, end-to-end defeat of a protected operation in under five minutes.**

| Reported effort | What became visible | What that established |
|---|---|---|
| About 30 seconds | A list of profiling modules left in readable text | The client exposed its inventory. The same system still rejected out-of-session evidence. |
| Under a minute, estimated | Constants behind a layer of arithmetic obfuscation | The author estimated the cost of resolving that layer. There was no stopwatch result for the whole program. |
| Minutes, unspecified | The string tables in a loader and collector | The public code became readable. The review never reached the service's scoring decision. |
| No timing required to explain the failure | A development build sent a second, readable copy of a protected report | The duplicate disclosed the fields. The development server stored a changed value. Production impact was untested. |

For scale, a different review estimated **about a day and a half** to read one obfuscated report. Both the original and changed submissions were denied from the test origin. The origin restriction held in that test. The comparison tells us nothing about whether the service could distinguish an altered report from an original on an authorized origin.

The best quick review question is **“Where else does this same information appear?”** Include debug output, duplicate reports and support views in the [release inventory](hardening.md#4-publish-from-an-explicit-inventory).

## The control that changed our conclusion

An initial report credited altered telemetry for successful registrations. A later comparison completed registration and login **5 out of 5 times with altered reports and 5 out of 5 times with the original reports**. The additional challenge was inactive in all ten counted runs.

The comparison excluded an earlier altered batch in which only one of five completed. Three encountered an additional challenge and one never loaded the form. Keep that batch visible. The paired result describes the path without that extra gate. It gives us no evidence that changing the report improved success, and it cannot estimate success across all visits.

## How to score a retest

Record three separate outcomes for each attempt.

1. **Visibility.** What could the reviewer understand, and how long did that specific task take? Distinguish a stopwatch from an estimate.
2. **Acceptance.** Did the local fixture, collector or issuer accept the evidence? Did an independent observer agree?
3. **Consequence.** Did a page load, a session start, an account reach login or a protected benefit actually commit? Include quiet controls, failed starts and retries. See [reconciling decisions with outcomes](requests.md#e6-reconcile-detection-with-enforcement).

### What the index covered

The original comparison indexed 44 exercises. It marked 20 reports fully readable, 15 partially readable, four opaque after an attempt and five outside the capture scope. **In 17 of the 20 fully readable cases the index recorded no downstream decision.** Across all 44 entries, 35 lacked a decision, four showed an intermediate result, three ended in denial or a failed approval attempt and two reached the index's page-access or final-verdict category.

Each entry represents an exercise. The same implementation can appear in several entries, so these totals cannot give a product success rate. The cases above also use later reports through December 29, 2026. Where a broad summary disagreed with a primary run or a later control, the more specific evidence determined the conclusion. These are historical observations. The [anonymous browser matrix](index.html#matrix) is a separate local study.

[Return to client code protection](hardening.md) · [Read the evidence notes](evidence.md)
