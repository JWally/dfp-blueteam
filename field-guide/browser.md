# Browser consistency

Use comparable observations from the same page and time period. A browser context such as a page, frame or worker has its own set of APIs. Save a small reason code with the supported scope and collector build. Skip unsupported comparisons.

## B1. Compare browser claims across contexts

**Signal** · [R2](evidence.md#r2) · Start with the strongest matched comparison.

**Check.** Compare the browser family and platform reported on the initial request with their normalized equivalents from the page, a controlled frame and an eligible worker. Compare only fields supported in both contexts. Reduced version strings, absent hints and privacy restrictions need an explicit unknown state. A mobile platform label and a compatible desktop display mode may both be legitimate.

**Interpretation.** In the matched comparison, three related inconsistencies appeared together in an automated session and none appeared in the control. Count a disagreement in the user agent, its legacy version string and its platform hint as one family. All three can reflect a single underlying change.

**Control.** Hold browser build, route, hardware and test action fixed. Vary automation separately from browser mode. Include mobile desktop mode, web views and a worker blocked by site policy. Confirm any finding with an independent server observation before taking action.

## B2. Compare an API declaration with its behavior

**Signal** · [R3](evidence.md#r3) · Detect inconsistent wrappers.

**Check.** On a short allowlist of APIs already used by the application, compare where a property is defined, whether it is an accessor or data property and whether a harmless, documented call returns the expected type. Repeat on a disposable test element in a comparable frame. Record only which part differed. Avoid changing global objects or logging source text.

**Interpretation.** A wrapper-specific observation split one tested configuration while a common automation boolean was constant. Count a wrapper and its downstream effects together. A native-looking function string gives little assurance by itself.

**Control.** Test framework instrumentation, accessibility tools, security extensions and application wrappers. Do not compare class identity across realms. Different contexts can have different constructor objects.

## B3. Separate unstable reads from unstable rendering

**Signal** · [R4](evidence.md#r4) · Diagnose the source of rendering noise.

**Check.** With a small, fixed, first-party test scene, read the same buffer twice, then draw the scene independently and compare again. Keep dimensions, color space, drawing commands and resources fixed. Wait for required resources or omit them. Report only a coarse difference bucket, never the image, text or a persistent render hash.

| Same buffer | Fresh draw | Interpretation |
|---|---|---|
| Stable | Stable | No instability observed |
| Unstable | Either | Readback varies, so the redraw comparison is inconclusive |
| Stable | Unstable | Check draw state, resources and rendering environment |
| Unavailable | Either | Coverage gap |

**Control.** Include privacy protection, software rendering, GPU changes and page zoom. In the comparison a second automated configuration also produced stable output. This check can identify variation, with no reliable inference about who operated the browser.

## B4. Check a small capability matrix

**Mechanism** · [R12](evidence.md#r12) · Catch implausible combinations.

**Check.** Compare an existing platform claim with a small set of relevant capabilities. For example, pair pointer and hover media queries with the reported device class, then check the consistency of graphics limits and feature support. For a media application compare supported, unsupported and unavailable responses for the same format across compatible decoding APIs.

**Interpretation.** Flag a combination only after it contradicts an expected invariant for that engine and build. An unusual device can still be valid. Count several limits from the same GPU as one source.

**Control.** Include tablets with keyboards, dual GPUs, enterprise codec restrictions, remote desktops and virtual machines. Keep a versioned baseline. Retire a rule on a browser update until its controls still hold. Avoid capability calls that prompt users.

## B5. Check which changes the application introduced

**Proposal** · [R3](evidence.md#r3) · Reduce false positives from the site's own code.

**Check.** Compare the same small set of descriptors before the application loads and after approved integrations initialize. In staging, repeat with each integration disabled in turn. Record the build and a bitmap of affected categories. Compare only contexts with the same origin, permissions and lifecycle.

**Interpretation.** A difference that first appears with a site release across a large share of ordinary sessions belongs in the integration queue. A preexisting change confined to one session warrants investigation only with other evidence. Do not enumerate arbitrary page globals.

**Control.** Run the same test with the monitoring library itself enabled and disabled. Exclude its own traffic from event counts. Late initialization or a missing first sample makes the change unmeasurable.

## B6. Test temporary storage before inferring churn

**Mechanism** · [R12](evidence.md#r12) · Explain disappearing state.

**Check.** If the application relies on first-party storage, test a small temporary write, read and removal in that same partition. Use a unique disposable key, remove it in cleanup and bound the wait. Track unavailable, refused, inconsistent and timed-out operations separately. Never store a tracking identifier for the test.

**Interpretation.** If the temporary check fails, reduce confidence in any finding based on absent continuity. A successful round trip only measures that moment. It cannot demonstrate persistence across visits.

**Control.** Compare first-party and embedded operation separately. Include private mode, quota exhaustion, cleared data and slow devices. Do not infer a private browsing session or recreate a cleared key.
