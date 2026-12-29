# Session and account switching

Ask what stayed fixed while something else changed. Keep four separate, short-lived views within one tenant and action type. A **lane** is one server-issued sequence of steps in a single handoff. A **handle** represents verified first-party continuity. An **account** comes from an authenticated record. A **destination** is a server-side reference to the recipient of a benefit. None of these identifies a human on its own.

For every count below, deduplicate retries by the server's action identifier, exclude empty values and count distinct counterparts over a trailing window. Use a longer history only where a specific abuse case warrants it. The [offline examples](examples/README.md) demonstrate S1 through S5.

## S1. Context changes before confirmation

**Access** · [R1](evidence.md#r1) · Begin here for session handoffs.

In one comparison the same session reached the page with matching request headers. Changing either of two request attributes led to a denial. This shows sensitivity to request context. The particular policy and its false-positive rate remain unknown.

**Check.** At issue and confirm, compare a coarse browser family with an independently observed transport family. Keep the source of each field. A header and a copy of that header in a browser report count once. Distinguish a missing observation, one changed family and two changed families. Record a paired change once for the entire transition.

**Decision.** Investigate an unexpected paired change at a sensitive step. Offer fresh verification when account risk also rises. A single language change, a mobile IP handoff or a browser update needs no intervention. Give an approved transfer from an embedded browser to the system browser a new lane.

## S2. A profile changes and then returns

**Proposal** · [R1](evidence.md#r1) · Test for rapid reversals.

**Check.** Keep the last three complete context pairs in one ordered lane after collapsing adjacent duplicates. Mark `A → B → A` only when both components changed, all three observations fit inside the window, and the server observed uninterrupted action order. Start over after a handoff, an observation gap or an ambiguous sequence.

**Decision.** A reversal refines S1. Count it once. Check whether the account or benefit changed in the middle. Compare against legitimate back navigation, embedded payment windows, concurrent tabs and gateway changes. If the server cannot separate tabs, omit this check.

## S3. One handle serves many accounts

**Proposal** · [R6](evidence.md#r6) · Look for account turnover.

**Check.** For each verified handle count distinct accounts that completed a specific server-side step. Compare short-window turnover to the usual number of accounts for that device class and workflow. Keep attempted, completed and reversed actions separate. A hundred retries by one account still represent one account.

**Decision.** First investigate bursts involving newly created accounts and the same high-value action. A library terminal, family tablet or staff workstation can have high turnover every day. Segment these cohorts before tuning. Account count alone never establishes abuse.

## S4. One account acquires many handles

**Proposal** · [R6](evidence.md#r6) · Look for changes in an established relationship.

**Check.** Reverse S3. Count distinct verified handles per account and separately track which ones the service first saw recently. Compare the time since the last strong authentication with the age of each relationship. An absent cookie is unknown. A client-generated visitor ID alone cannot create a verified relationship.

**Decision.** A burst of new relationships followed by a recovery change or payout deserves more scrutiny than a familiar pair of devices alternating. Check account recovery, storage clearing, privacy mode and fleet upgrades. Honor resets and never rebuild cleared identifiers from a fingerprint.

## S5. Different accounts converge on one destination

**Proposal** · [R7](evidence.md#r7) · Useful when browser profiles keep changing.

**Check.** Count distinct authenticated accounts and distinct verified handles per destination using first-party business records. Contrast attempts with actual grants. A useful review question is whether several newly eligible accounts requested the same limited benefit for one recipient during the same period. Store only the scoped recipient reference in this analysis.

**Decision.** Review the benefit under its actual eligibility rules. Keep incidental associations such as a shared IP or postal address out of the join. Test households, central purchasing, resellers, group payouts and shared mailboxes. Many accounts on one handle and many handles on one destination are different observations. If the same events explain both, group them into one case.

## S6. A checkpoint fails but the journey continues

**Proposal** · [R7](evidence.md#r7) · Reconcile retries with outcomes.

**Check.** Follow one server-side business operation through request, challenge, retry, verification and commit. Record both the last failed checkpoint and the final state. Count one conversion per committed operation. Compare unique attempts and final outcomes separately by policy version.

**Decision.** A denial followed by a legitimate recovery is expected. A committed action with no required authorization record needs an integration review. First check late events, duplicated deliveries and missing joins. Reconcile against the authoritative transaction record before attributing abuse.

## Worked example

Three accounts claim a benefit during a short window. The numbers below are synthetic.

| History | What the service can conclude | Next check |
|---|---|---|
| One verified handle, three accounts, three recipients | High account turnover | Is it a shared workstation? |
| Three verified handles, three accounts, one recipient | The recipient links the requests | Does policy permit a shared recipient? |
| One account retries three times after a timeout | One distinct account, possibly one operation | Reconcile the transaction identifier |
| A phone changes networks during verification | One route changed | Check continuity and allow the normal handoff |
| A changed profile returns in a separate tab | Two lanes | Exclude the apparent reversal |
