# Interaction and automation

Distinguish the page's capabilities, the events the collector observed and the server operation that followed. For a first experiment, retain only counts, eligibility and broad timing bins. Exclude field contents, individual keys, clipboard contents, cursor paths, full DOM snapshots and installed-extension lists.

## I1. Distinguish typing, paste and assisted entry

**Mechanism** · [R13](evidence.md#r13) · Explain fast form completion.

**Check.** For eligible, nonsensitive controls, summarize changes by insertion, replacement, paste, composition and unknown. Include whether the field had focus and whether the observer was already listening. Respect unknown edit types. Only label autofill when the application has positive evidence of it.

**Interpretation.** A burst of edits without key presses can be normal. Compare like workflows and entry methods. Repeated impossible state transitions in multiple controls deserve an application trace before any risk decision. Avoid collecting events from password, payment and recovery inputs.

**Control.** Exercise password managers, address autofill, speech input, translation, mobile keyboards, input method editors, assistive technology and keyboard-only navigation. A lack of physical typing is never a reason to block.

## I2. Check whether a pointer activation was possible

**Mechanism** · [R13](evidence.md#r13) · Resolve apparent off-target clicks.

**Check.** On an eligible pointer activation, compare the event position with the visible target region in the same coordinate system at event time. Account for nested elements, labels, delegated controls, pointer capture and layout changes. Store only inside, outside or unknown. Count the browser's event trust bit separately.

**Interpretation.** Investigate persistent contradictions across stable targets. An event can come from the browser without proving physical human input. An application can dispatch a synthetic event on behalf of a legitimate user.

**Control.** Skip keyboard activation, assistive clicks, transitions, uncertain transforms and events observed after a layout shift. Test scrolling, zoom, touch, sticky headers, labels and nested frames.

## I3. Measure active time between steps

**Mechanism** · [R11](evidence.md#r11) · Understand repeated journeys.

**Check.** Start timing only after the observer attaches and the relevant control becomes usable. Count visible intervals between readiness, interaction and submit. Pause on hide or freeze and separate resumed pages. Use server timestamps for the order of committed operations. Never subtract a browser clock from a server clock.

**Interpretation.** Compare repeated phase patterns within one workflow and input class. A fast submit once has little meaning. A whole group moving through identical timing bins merits a review of caching, automatic redirects and application-driven transitions first.

**Control.** Include restored tabs, prerendering, background throttling, slow networks and interrupted mobile flows. If an interval spans a missing lifecycle event, mark it incomplete. Avoid retaining a per-user typing rhythm.

## I4. Test the listener before trusting silence

**Proposal** · [R10](evidence.md#r10) · Catch broken instrumentation.

**Check.** In a test fixture, exercise each monitored event category with a known positive example and a quiet control. Verify observation, serialization, receipt and classification separately. In production a harmless, explicitly tagged internal event can check the reporting pipeline. Keep it out of all user activity counts.

**Interpretation.** A working internal event confirms that particular path only. A missing marker on a page that never reached the relevant state conveys no information about automation. Mark the affected category unmeasured when its control fails.

**Control.** Reproduce the real listener phase and frame boundary in the fixture. Test late registration, propagation stopped by the application, navigation teardown, consent disabled and a blocked worker. Never send synthetic clicks or form submissions to real users.

## I5. Separate an assistant's presence from its actions

**Signal** · [R14](evidence.md#r14) · Avoid accusing users who have tools installed.

**Check.** Distinguish a capability exposed by the site, a UI marker seen in the current document, a declared agent session and a server-observed operation. A page offering machine-readable controls describes the page. An overlay can be idle. Only use evidence within the application's own context.

**Interpretation.** A marker alone is useful for compatibility testing. For explicitly delegated actions, verify scope, account, operation and confirmation on the server. Apply the same authorization and abuse limits to sensitive actions regardless of input tool. Do not infer a product name or a person's intent from a selector.

**Control.** Use synthetic layout fixtures containing an intentional marker, an unrelated lookalike and no marker. Repeat with an installed but idle tool, then with authorized assistance. Keep these populations separate in evaluation.

## I6. Calibrate timing against a local control

**Mechanism** · [R3](evidence.md#r3) · Stop treating slow hardware as automation.

**Check.** Pair a lightweight observation with a matched control in the same visible interval. Alternate order, bound repetitions and compare robust summaries such as medians. Discard a pair if timer precision is insufficient, the baseline is near zero, the page lost visibility or a long task overlapped the sample.

**Interpretation.** Investigate stable changes in a ratio within a matched browser cohort. Treat timing and debugger indicators with the same underlying cause as one weak observation. Coalesced pointer events vary with hardware and browser scheduling. A sparse event stream is inconclusive.

**Control.** Compare development tools open and closed, low-power devices, CPU contention, remote desktops and several refresh rates. Keep handlers passive and cheap. Disable the check if it changes interaction latency or adds no useful separation.
