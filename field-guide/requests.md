# Request and action integrity

Keep two decisions separate. Did the service authorize this operation? Is there evidence that the session is automated? A missing authorization can prevent an operation even when bot risk is unknown. A suspicious browser can still belong to an authorized user.

## E1. Establish which address the service observed

**Proposal** · [R8](evidence.md#r8) · Start at the first trusted hop.

**Check.** Document each ingress path. At the public boundary, strip incoming client-address claims and create a canonical record from the observed connection. Only accept that record from the configured upstream over an authenticated path. Keep the peer, the verified client attribution and its source distinct. An unexpected proxy path makes client attribution unknown.

**Decision.** Key any address-based counters on verified context only. Alert operators if a supposedly private backend sees a direct public path. Test a direct connection, a valid multi-hop path, a duplicate header and an unknown peer. Shared gateways and mobile networks give many people the same observed address.

The [Forwarded header security considerations](https://www.rfc-editor.org/rfc/rfc7239.html#section-8.1) explain why provenance matters.

## E2. Tie approval to the final operation

**Mechanism** · [R9](evidence.md#r9) · Check again at commit.

**Check.** Resolve the verification result on the server. Match tenant, intended origin, action, account or anonymous session, operation version, expiration and unused status. Bind material details such as recipient and amount to the version. When those details change, request fresh authorization.

**Decision.** Commit the operation and consume approval atomically where possible. For an external side effect use a durable operation record, an idempotent downstream request and reconciliation. A retry of the same operation returns its recorded state. A different operation cannot inherit the result. A missing required approval stops commitment without labeling the user a bot.

**Control.** Simulate two simultaneous submits, a lost response and a recipient change. Count actual side effects. See [transaction authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html).

## E3. Detect silently missing checks

**Signal** · [R10](evidence.md#r10) · Audit what actually ran.

**Check.** The server records the collection policy and expected checks for this build, route, browser class and consent state. For each eligible check track requested, started, completed and independently observed where applicable. Separate unsupported, declined, timed out, invalid and absent. A reported attempt cannot stand in for an external observation.

**Example.** A client reports three successful network checks. Only one observer receipt matches this operation. Keep the two counts separate, even if the browser sealed the report. Base network trust on the server's own records.

```js
function reviewCoverage(expected, claimed, verifiedForAction) {
  const required = new Set(expected);
  const seen = new Set(verifiedForAction);
  return {
    unsupportedClaims: [...new Set(claimed)].filter(id => !seen.has(id)),
    missingReceipts: [...required].filter(id => !seen.has(id))
  };
}
reviewCoverage(["a","b","c"], ["a","b","c"], ["a"]);
```

Here the server has already checked origin, freshness, operation and tenant on the receipts. A missing receipt can mean an outage. Distinguish a retry from a policy violation. See [reverse engineering and client code protection](hardening.md) for how this affects the code you ship.

**Decision.** Compare missingness across the same release and cohort. A sudden cohort-wide drop is an integration incident. Repeated gaps confined to a high-risk step deserve investigation only when eligibility and observation time match. Provide an alternate path for restricted browsers.

**Control.** In a local fixture toggle each feature separately, then in relevant pairs. Verify the emitted record and downstream acknowledgment. Include negative controls with collection disabled. This catches inert switches and unexpected coupling between features.

## E4. Match the page to the submitted action

**Mechanism** · [R11](evidence.md#r11) · Catch mixed or stale page state.

**Check.** Give each page instance an opaque short-lived reference scoped to the server-side journey. Match the initial response, any later evidence and the action on that reference and expected sequence. A performance entry visible to client code can help diagnose delivery. Only the server record establishes issuance.

**Decision.** Separate a stale page, another tab, a duplicate and an unknown reference. Reissue stale state when safe. Refuse transfers of authorization between different operations. Avoid caching a personalized reference in a shared response.

**Control.** Exercise two tabs, back/forward restoration, delivery out of order, a delayed background tab and a retried request. Only rely on ordering guarantees that the application actually provides.

## E5. Verify independent network observations

**Mechanism** · [R8](evidence.md#r8) · Compare sources only after a valid join.

**Check.** If the deployment already uses a first-party network observer, give each observation a fresh scoped reference, expected channel and short lifetime. Require a matching observation from the observer itself. Verify freshness and scope before comparing it with the connection at ingress. Record missing, late, unbound and conflicting observations separately.

**Decision.** A DNS resolver can serve many users. Never require its address to equal the browser's. Different routes for distinct transports can reflect an enterprise gateway or privacy relay. Use the pattern to qualify confidence in the network context, with an explicit unknown state when a channel is unavailable.

**Control.** Include split tunnels, dual stack, encrypted DNS, blocked transports and mobile handover. Expire the join state promptly. Skip extra probes where the decision is already supported.

## E6. Reconcile detection with enforcement

**Access** · [R5](evidence.md#r5) · Find policy or measurement gaps.

**Check.** For one operation link the collector receipt, classification, recommended action, actual server action and final business outcome. Retain a policy version and a reason category on the server. Record how much evidence arrived before the decision. Mark later observations as enrichment.

**Decision.** A risk label paired with an allow can reflect a deliberate monitoring policy. Confirm policy mode and eligible origin before calling it a failure. Verify that any mandatory step precedes the side effect. Never mark a missing verdict as low risk.

**Control.** Compare monitor-only and enforced runs in a fixture. Force a timeout and a late decision, then reconcile both against the final transaction. Keep exact rules and diagnostic details in access-controlled logs. Give the user a clear next step.

**Diagnostic access.** Label the client preview, server verdict and committed outcome separately. Restrict session views and downloads to authorized viewers for that tenant. Test anonymous and cross-tenant denial with synthetic records. Allow only approved cross-origin readers and require credentials only where necessary.
