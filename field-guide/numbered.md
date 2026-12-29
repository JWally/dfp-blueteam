# Numbered signal catalog

Sorted by the minimum number of distinct vendors documented using the technique. Ties favor practical use and then consistent local separation. Ranks can change. Use the stable identifier when referring to a check.

Open the [browser matrix](index.html#matrix) to filter by anonymous build, sort by test results and see each repeat. Read the [study design](testing.md) before interpreting counts. The [runnable examples](examples/checks.js) treat missing input as unknown. A dash in the vendor column means unconfirmed. Snippets below assume complete observations.

| # | Technique | Vendors | Use | Driven only |
|---:|---|---:|---|---|
| 1 | [Automation is declared](#check-1) | 22 | Corroborate | 22 |
| 2 | [Known automation globals](#check-2) | 14 | Corroborate | 2 |
| 3 | [Headless marker in browser identity](#check-3) | 5 | Corroborate | 0 |
| 4 | [A required proof failed verification](#check-4) | 4 | Start here | — |
| 5 | [Extension inventory collected](#check-5) | 3 | Avoid | — |
| 6 | [Approval already consumed](#check-6) | 2 | Start here | — |
| 7 | [Authorization is past its expiration](#check-7) | 2 | Start here | — |
| 8 | [Driver attributes on the document root](#check-8) | 2 | Corroborate | 0 |
| 9 | [A scripted click reports untrusted](#check-9) | 2 | Corroborate | — |
| 10 | [At least one untrusted pointer activation](#check-10) | 2 | Corroborate | — |
| 11 | [Legacy automation command event received](#check-11) | 2 | Lab only | 0 |
| 12 | [Known assistant UI marker present](#check-12) | 2 | Lab only | — |
| 13 | [Local service discovery attempted](#check-13) | 2 | Avoid | — |
| 14 | [Approval belongs to another operation](#check-14) | 1 | Start here | — |
| 15 | [Page and worker disagree on language list](#check-15) | 1 | Corroborate | 2 |
| 16 | [Page and worker disagree on platform](#check-16) | 1 | Corroborate | 2 |
| 17 | [Element factory appears wrapped](#check-17) | 1 | Corroborate | 0 |
| 18 | [Independent redraws disagree](#check-18) | 1 | Corroborate | 0 |
| 19 | [Page and frame disagree on platform](#check-19) | 1 | Corroborate | 0 |
| 20 | [Page and worker disagree on logical processor count](#check-20) | 1 | Corroborate | 0 |
| 21 | [Page and worker disagree on memory bucket](#check-21) | 1 | Corroborate | 0 |
| 22 | [Page and worker disagree on time zone](#check-22) | 1 | Corroborate | 0 |
| 23 | [Page and worker disagree on user agent](#check-23) | 1 | Corroborate | 0 |
| 24 | [Temporary storage round trip failed](#check-24) | 1 | Corroborate | 0 |
| 25 | [Unexpected own navigator properties](#check-25) | 1 | Corroborate | 0 |
| 26 | [An invalid-traffic label appeared](#check-26) | 1 | Corroborate | — |
| 27 | [Collector observes its own traffic](#check-27) | 1 | Corroborate | — |
| 28 | [Pointer activates outside stable bounds](#check-28) | 1 | Corroborate | — |
| 29 | [Required challenge work has no valid receipt](#check-29) | 1 | Corroborate | — |
| 30 | [Tagged test event fails to reach the listener](#check-30) | 1 | Corroborate | — |
| 31 | [Worker and page graphics classes disagree](#check-31) | 1 | Corroborate | — |
| 32 | [Media type check calls an unexpected method](#check-32) | 1 | Lab only | 0 |
| 33 | [Stack formatter has an accessor](#check-33) | 1 | Lab only | 0 |
| 34 | [Two frame window access paths disagree](#check-34) | 1 | Lab only | 0 |
| 35 | [A test element was removed or hidden](#check-35) | 1 | Lab only | — |
| 36 | [Application selector matched a test marker](#check-36) | 1 | Lab only | — |
| 37 | [Audio capability atypical for this device class](#check-37) | 1 | Lab only | — |
| 38 | [Automation-specific integration event observed](#check-38) | 1 | Lab only | — |
| 39 | [Canvas path winding result differs](#check-39) | 1 | Lab only | — |
| 40 | [Debug tooling is present](#check-40) | 1 | Lab only | — |
| 41 | [Graphics adapter reports fallback mode](#check-41) | 1 | Lab only | — |
| 42 | [Legacy performance helper touches an unrelated getter](#check-42) | 1 | Lab only | — |
| 43 | [Microtask order differs from local controls](#check-43) | 1 | Lab only | — |
| 44 | [Movement sample appears ahead of its clock](#check-44) | 1 | Lab only | — |
| 45 | [Page exposes machine-readable actions](#check-45) | 1 | Lab only | — |
| 46 | [Reported core count disagrees with observed parallelism](#check-46) | 1 | Lab only | — |
| 47 | [Unexpected frame during a native call](#check-47) | 1 | Lab only | — |
| 48 | [Worker reports a test-only execution context](#check-48) | 1 | Lab only | — |
| 49 | [Assumes a default extension must be installed](#check-49) | 1 | Avoid | — |
| 50 | [A failed checkpoint precedes a later commit](#check-50) | — | Start here | — |
| 51 | [An account acquires multiple new handles](#check-51) | — | Start here | — |
| 52 | [Client address claimed by an untrusted hop](#check-52) | — | Start here | — |
| 53 | [Client and transport change together](#check-53) | — | Start here | — |
| 54 | [Collection succeeded without a decision](#check-54) | — | Start here | — |
| 55 | [Edge and application client attribution conflict](#check-55) | — | Start here | — |
| 56 | [Frame ancestry violates the allowed embed scope](#check-56) | — | Start here | — |
| 57 | [Many accounts converge on one recipient](#check-57) | — | Start here | — |
| 58 | [Missing required stage before commit](#check-58) | — | Start here | — |
| 59 | [Origin outside the approved deployment](#check-59) | — | Start here | — |
| 60 | [Recommended and enforced actions differ](#check-60) | — | Start here | — |
| 61 | [Reference crosses page instances](#check-61) | — | Start here | — |
| 62 | [Several accounts share one verified handle](#check-62) | — | Start here | — |
| 63 | [Verdict arrives after the operation](#check-63) | — | Start here | — |
| 64 | [A platform getter accepts the wrong receiver](#check-64) | — | Corroborate | 0 |
| 65 | [Available area exceeds the screen](#check-65) | — | Corroborate | 0 |
| 66 | [Content larger than its window](#check-66) | — | Corroborate | 0 |
| 67 | [Empty reported brand list](#check-67) | — | Corroborate | 0 |
| 68 | [Page and frame disagree on language list](#check-68) | — | Corroborate | 0 |
| 69 | [Page and frame disagree on logical processor count](#check-69) | — | Corroborate | 0 |
| 70 | [Page and frame disagree on memory bucket](#check-70) | — | Corroborate | 0 |
| 71 | [Page and frame disagree on time zone](#check-71) | — | Corroborate | 0 |
| 72 | [Page and frame disagree on user agent](#check-72) | — | Corroborate | 0 |
| 73 | [Permission state outside the expected set](#check-73) | — | Corroborate | 0 |
| 74 | [Primary language disagrees with the preference list](#check-74) | — | Corroborate | 0 |
| 75 | [Fixed fractional rectangle drifts](#check-75) | — | Corroborate | 0 |
| 76 | [Repeated reads of one buffer disagree](#check-76) | — | Corroborate | 0 |
| 77 | [All four listener controls fire](#check-77) | — | Corroborate | — |
| 78 | [A context returns after a rapid change](#check-78) | — | Corroborate | — |
| 79 | [A feature switch has no observable effect](#check-79) | — | Corroborate | — |
| 80 | [A later collection phase never arrives](#check-80) | — | Corroborate | — |
| 81 | [Action step loses more coverage than its control](#check-81) | — | Corroborate | — |
| 82 | [Assisted entry occurred](#check-82) | — | Corroborate | — |
| 83 | [Bound device key changed unexpectedly](#check-83) | — | Corroborate | — |
| 84 | [Client attempt lacks independent observation](#check-84) | — | Corroborate | — |
| 85 | [Continuity predates a new key](#check-85) | — | Corroborate | — |
| 86 | [Cookie availability claim disagrees with a write](#check-86) | — | Corroborate | — |
| 87 | [Current account turnover exceeds its own baseline](#check-87) | — | Corroborate | — |
| 88 | [Declared assistant attempts an unapproved operation](#check-88) | — | Corroborate | — |
| 89 | [Declared browser engine contradicts features](#check-89) | — | Corroborate | — |
| 90 | [Desktop identity contradicts reported platform](#check-90) | — | Corroborate | — |
| 91 | [Distinct actors grow faster than completed actions](#check-91) | — | Corroborate | — |
| 92 | [Editing activity while a page is hidden](#check-92) | — | Corroborate | — |
| 93 | [Edits without a preceding keydown](#check-93) | — | Corroborate | — |
| 94 | [Engine traits differ between contexts](#check-94) | — | Corroborate | — |
| 95 | [Expected checks absent from the receipt](#check-95) | — | Corroborate | — |
| 96 | [Graphics APIs report incompatible classes](#check-96) | — | Corroborate | — |
| 97 | [Graphics backend incompatible with platform](#check-97) | — | Corroborate | — |
| 98 | [Instrumentation changed a protected API](#check-98) | — | Corroborate | — |
| 99 | [Internationalization APIs disagree on one setting](#check-99) | — | Corroborate | — |
| 100 | [Listener missed the beginning of a step](#check-100) | — | Corroborate | — |
| 101 | [Media capability APIs disagree on a format](#check-101) | — | Corroborate | — |
| 102 | [Native method string and behavior diverge](#check-102) | — | Corroborate | — |
| 103 | [Observed address and claimed network differ](#check-103) | — | Corroborate | — |
| 104 | [Observed web and datagram paths diverge](#check-104) | — | Corroborate | — |
| 105 | [Paste and replacement explain a fast form](#check-105) | — | Corroborate | — |
| 106 | [Pointer released without an observed press](#check-106) | — | Corroborate | — |
| 107 | [Processor architecture and graphics family conflict](#check-107) | — | Corroborate | — |
| 108 | [Property flags changed](#check-108) | — | Corroborate | — |
| 109 | [Prototype structure changed](#check-109) | — | Corroborate | — |
| 110 | [Renderer label conflicts with graphics limits](#check-110) | — | Corroborate | — |
| 111 | [Request and runtime platform hints conflict](#check-111) | — | Corroborate | — |
| 112 | [Requested worker did not report](#check-112) | — | Corroborate | — |
| 113 | [Resolver observation did not arrive](#check-113) | — | Corroborate | — |
| 114 | [Response metadata missing at the next step](#check-114) | — | Corroborate | — |
| 115 | [Same evidence template spans distinct keys](#check-115) | — | Corroborate | — |
| 116 | [Storage unexpectedly crosses partitions](#check-116) | — | Corroborate | — |
| 117 | [Test configuration leaked into a live decision](#check-117) | — | Corroborate | — |
| 118 | [Time zone name and offset disagree](#check-118) | — | Corroborate | — |
| 119 | [Transport family disagrees with the stated engine](#check-119) | — | Corroborate | — |
| 120 | [Unexpected mapped candidate without a mapping service](#check-120) | — | Corroborate | — |
| 121 | [Unexpected method name or arity](#check-121) | — | Corroborate | — |
| 122 | [Unexpected platform version format](#check-122) | — | Corroborate | — |
| 123 | [Version disagrees with available features](#check-123) | — | Corroborate | — |
| 124 | [Visible active time is shorter than elapsed time](#check-124) | — | Corroborate | — |
| 125 | [Legacy document transformation API present](#check-125) | — | Lab only | 7 |
| 126 | [Optional link translation property absent](#check-126) | — | Lab only | 2 |
| 127 | [Classic fixed viewport size](#check-127) | — | Lab only | 0 |
| 128 | [Color depth disagrees with pixel depth](#check-128) | — | Lab only | 0 |
| 129 | [Conflicting color preferences](#check-129) | — | Lab only | 0 |
| 130 | [Conflicting primary pointer declarations](#check-130) | — | Lab only | 0 |
| 131 | [PDF support with no exposed plugins](#check-131) | — | Lab only | 0 |
| 132 | [Test doubles left on the page](#check-132) | — | Lab only | 0 |
| 133 | [Tiny nonzero pixel ratio offset](#check-133) | — | Lab only | 0 |
| 134 | [Two deliberately different regions look identical](#check-134) | — | Lab only | 0 |
| 135 | [Unexpected accessor or setter](#check-135) | — | Lab only | 0 |
| 136 | [Zero outer window dimensions](#check-136) | — | Lab only | 0 |
| 137 | [Notifications start in denied state](#check-137) | — | Lab only | 0 |
| 138 | [Page and screen sizes coincide](#check-138) | — | Lab only | 0 |
| 139 | [Software renderer reported](#check-139) | — | Lab only | 0 |
| 140 | [A storage operation stalls](#check-140) | — | Lab only | — |
| 141 | [A transient click marker appears](#check-141) | — | Lab only | — |
| 142 | [All three press intervals under five milliseconds](#check-142) | — | Lab only | — |
| 143 | [Approximate device class changes unusually fast](#check-143) | — | Lab only | — |
| 144 | [At most one move per activation](#check-144) | — | Lab only | — |
| 145 | [Authenticator capability unavailable](#check-145) | — | Lab only | — |
| 146 | [Automation command hook received a canary](#check-146) | — | Lab only | — |
| 147 | [Available voices conflict with the locale](#check-147) | — | Lab only | — |
| 148 | [Back navigation misses the page cache](#check-148) | — | Lab only | — |
| 149 | [CSS feature statement disagrees with computed behavior](#check-149) | — | Lab only | — |
| 150 | [Clock wrapper activity exceeds a calibrated range](#check-150) | — | Lab only | — |
| 151 | [Console inspection touches a getter](#check-151) | — | Lab only | — |
| 152 | [Console serialization timing ratio climbs](#check-152) | — | Lab only | — |
| 153 | [Device shape contradicts a phone claim](#check-153) | — | Lab only | — |
| 154 | [Eligible prerender did not activate](#check-154) | — | Lab only | — |
| 155 | [Empty browser plugin list](#check-155) | — | Lab only | — |
| 156 | [Enumeration order differs for the same keys](#check-156) | — | Lab only | — |
| 157 | [Expected platform hints absent from a request](#check-157) | — | Lab only | — |
| 158 | [Expected wide color support missing](#check-158) | — | Lab only | — |
| 159 | [Experimental graphics interfaces exposed](#check-159) | — | Lab only | — |
| 160 | [Extended hold has no movement](#check-160) | — | Lab only | — |
| 161 | [First movement has identical page and screen coordinates](#check-161) | — | Lab only | — |
| 162 | [First navigation provenance is unusual](#check-162) | — | Lab only | — |
| 163 | [Font measurements conflict with the operating system](#check-163) | — | Lab only | — |
| 164 | [Frame creation is expensive relative to a local control](#check-164) | — | Lab only | — |
| 165 | [Handshake time is high relative to network latency](#check-165) | — | Lab only | — |
| 166 | [Inter-key intervals cluster tightly](#check-166) | — | Lab only | — |
| 167 | [Keyboard activation arrives untrusted](#check-167) | — | Lab only | — |
| 168 | [Keypress without a matching keydown](#check-168) | — | Lab only | — |
| 169 | [Known host theme differs from page preference](#check-169) | — | Lab only | — |
| 170 | [Known hosting network is present](#check-170) | — | Lab only | — |
| 171 | [Location permission already granted](#check-171) | — | Lab only | — |
| 172 | [Media device count is atypical](#check-172) | — | Lab only | — |
| 173 | [Memory falls outside the build's documented buckets](#check-173) | — | Lab only | — |
| 174 | [Mouse downs all have zero pressure](#check-174) | — | Lab only | — |
| 175 | [Network hint conflicts with observed path](#check-175) | — | Lab only | — |
| 176 | [No coalesced movement samples](#check-176) | — | Lab only | — |
| 177 | [No connection candidates were observed](#check-177) | — | Lab only | — |
| 178 | [No default voices loaded](#check-178) | — | Lab only | — |
| 179 | [Observed TCP options conflict with the claimed platform](#check-179) | — | Lab only | — |
| 180 | [On-device availability method is wrapped](#check-180) | — | Lab only | — |
| 181 | [On-device model availability is inconsistent](#check-181) | — | Lab only | — |
| 182 | [Orientation disagrees with stable screen bounds](#check-182) | — | Lab only | — |
| 183 | [Origin isolation differs from the lab baseline](#check-183) | — | Lab only | — |
| 184 | [Payment interface absent for an expected platform](#check-184) | — | Lab only | — |
| 185 | [Plugin and MIME type counts tell different stories](#check-185) | — | Lab only | — |
| 186 | [Pointer tilt exceeds its expected range](#check-186) | — | Lab only | — |
| 187 | [Protected media support outside a known baseline](#check-187) | — | Lab only | — |
| 188 | [Repeated graphics buffer read is unstable](#check-188) | — | Lab only | — |
| 189 | [Repeated offline audio output differs](#check-189) | — | Lab only | — |
| 190 | [Reported time zone differs from coarse network region](#check-190) | — | Lab only | — |
| 191 | [Request and runtime language lists do not intersect](#check-191) | — | Lab only | — |
| 192 | [Same phase times repeat across operations](#check-192) | — | Lab only | — |
| 193 | [Sampling overlapped a long task](#check-193) | — | Lab only | — |
| 194 | [Scroll and wheel counters diverge](#check-194) | — | Lab only | — |
| 195 | [Shader precision conflicts with graphics class](#check-195) | — | Lab only | — |
| 196 | [Shadow tree and ordinary tree work diverge](#check-196) | — | Lab only | — |
| 197 | [Small texture limit for the claimed class](#check-197) | — | Lab only | — |
| 198 | [Storage quota falls outside a reference range](#check-198) | — | Lab only | — |
| 199 | [Straight movement through several controls](#check-199) | — | Lab only | — |
| 200 | [Submit precedes field readiness](#check-200) | — | Lab only | — |
| 201 | [Text metrics shift after fonts are ready](#check-201) | — | Lab only | — |
| 202 | [Three clicks near exact target centers](#check-202) | — | Lab only | — |
| 203 | [Touch claim conflicts with touch capability](#check-203) | — | Lab only | — |
| 204 | [Traffic originates from a shared or relayed network](#check-204) | — | Lab only | — |
| 205 | [Two canvas export paths disagree](#check-205) | — | Lab only | — |
| 206 | [Unexpected names in a small audited namespace](#check-206) | — | Lab only | — |
| 207 | [Unexpected protocol upgrade on a browser request](#check-207) | — | Lab only | — |
| 208 | [Unusual battery status combination](#check-208) | — | Lab only | — |
| 209 | [Visible content differs from a known reference](#check-209) | — | Lab only | — |
| 210 | [Window dimensions suggest a docked panel](#check-210) | — | Lab only | — |
| 211 | [Worker startup cost is an outlier](#check-211) | — | Lab only | — |
| 212 | [A wrapper depends on a mutable global](#check-212) | — | Avoid | — |
| 213 | [Challenge requests motion sensor access](#check-213) | — | Avoid | — |
| 214 | [Cleared state restored from another storage area](#check-214) | — | Avoid | — |
| 215 | [Collector requests high-precision position](#check-215) | — | Avoid | — |
| 216 | [Collector retains typed or pasted content](#check-216) | — | Avoid | — |
| 217 | [Extension versions collected](#check-217) | — | Avoid | — |
| 218 | [History throttling appears absent](#check-218) | — | Avoid | — |
| 219 | [Page copy is counted as an agent detector](#check-219) | — | Avoid | — |
| 220 | [Popup allowed without activation](#check-220) | — | Avoid | — |
| 221 | [Repeating default media device labels](#check-221) | — | Avoid | — |
| 222 | [Session recorder captures private surfaces](#check-222) | — | Avoid | — |
| 223 | [State spills into an unintended subdomain](#check-223) | — | Avoid | — |

## Check 1

**Automation is declared** · `driver` · 22 vendors · Corroborate

Some test builds report automation even when launched directly. A missing property is unknown. Compare within each build.

Driven runs · 87 hits, 12 misses, 0 missing. Controls · 21 hits, 78 quiet, 0 missing.

- **Driven only** — B, E, F, H, I, J, K, L, O, Q, R, S, T, U, V, W, Y, Z, AA, AB, AE, AG
- **Quiet in both** — A, C, G, AC
- **Both fired** — D, M, N, P, X, AD, AF

```js
// On a supported test page
const observe = () => ({declared:navigator.webdriver});
const check = ({declared}) => declared;
check({"declared": true}); // true
check({"declared": false}); // false
```

## Check 2

**Known automation globals** · `globals` · 14 vendors · Corroborate

Look for a small set of known framework properties. Test and application globals can collide. The study used an expanded marker list.

Driven runs · 6 hits, 93 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

- **Driven only** — L, V
- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, M, N, O, P, Q, R, S, T, U, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// On a supported test page
const observe = () => ({present:Object.getOwnPropertyNames(window).some(k => (/^(cdc_|__webdriver|__pw_|callPhantom|phantom$|_phantom$)/i).test(k))});
const check = ({present}) => present;
check({"present": true}); // true
check({"present": false}); // false
```

## Check 3

**Headless marker in browser identity** · `headless` · 5 vendors · Corroborate

Separate presentation mode from intent. Treat headless rendering services as their own cohort.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

Broader input group — Browser identity string. Documented in 6 vendors. This count is excluded from the technique rank.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// On a supported test page
const observe = () => ({marked:/headless/i.test(navigator.userAgent)});
const check = ({marked}) => marked;
check({"marked": true}); // true
check({"marked": false}); // false
```

## Check 4

**A required proof failed verification** · `proof` · 4 vendors · Start here

Use the established server verifier. Reject an invalid artifact without declaring the visitor a bot.

Example inputs only. No measured browser result.

```js
const check = ({required, status}) => required && status === 'invalid';
check({"required": true, "status": "invalid"}); // true
check({"required": true, "status": "verified"}); // false
```

## Check 5

**Extension inventory collected** · `extension` · 3 vendors · Avoid

Audit the collector for extension enumeration. Avoid retaining extension identifiers and inferring user behavior.

Example inputs only. No measured browser result.

Broader input group — Extension presence probes. Documented in 4 vendors. This count is excluded from the technique rank.

```js
const check = ({idsCollected}) => idsCollected > 0;
check({"idsCollected": 3}); // true
check({"idsCollected": 0}); // false
```

## Check 6

**Approval already consumed** · `single` · 2 vendors · Start here

Read an atomic consumption result inside the commit transaction. A retried operation may already have a recorded outcome.

Example inputs only. No measured browser result.

```js
const check = ({consumed, sameOperation}) => consumed && !sameOperation;
check({"consumed": true, "sameOperation": false}); // true
check({"consumed": true, "sameOperation": true}); // false
```

## Check 7

**Authorization is past its expiration** · `expired` · 2 vendors · Start here

Resolve both times on the server. An expired approval requires renewal and says nothing about human intent.

Example inputs only. No measured browser result.

```js
const check = ({now, expires}) => now >= expires;
check({"now": 50, "expires": 50}); // true
check({"now": 30, "expires": 50}); // false
```

## Check 8

**Driver attributes on the document root** · `attributes` · 2 vendors · Corroborate

Look for explicit root attributes early. A page can set them too.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// On a supported test page
const observe = () => ({marker:(["webdriver", "driver"]).some(k => document.documentElement.hasAttribute(k))});
const check = ({marker}) => marker;
check({"marker": true}); // true
check({"marker": false}); // false
```

## Check 9

**A scripted click reports untrusted** · `script` · 2 vendors · Corroborate

Positive control for dispatch semantics. A normal page script should trigger this in both arms.

Instrumentation check. Expected triggers on both sides. Observed 99 driven and 99 control triggers out of 99 each.

Broader input group — Event trust. Documented in 9 vendors. This count is excluded from the technique rank.

- **Triggered** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().script ?? null;
const check = ({trusted}) => !trusted;
check({"trusted": false}); // true
check({"trusted": true}); // false
```

## Check 10

**At least one untrusted pointer activation** · `click` · 2 vendors · Corroborate

Driver-originated pointer input can be trusted by the browser. Trust indicates dispatch provenance.

Driven interactions only. Triggered 0, quiet 93, missing 6. No matching human input control.

Broader input group — Event trust. Documented in 9 vendors. This count is excluded from the technique rank.

- **Incomplete** — A, AF
- **Quiet** — B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().click ?? null;
const check = ({trusted}) => !trusted;
check({"trusted": false}); // true
check({"trusted": true}); // false
```

## Check 11

**Legacy automation command event received** · `listeners` · 2 vendors · Lab only

The passive listener may never fire in modern drivers. Verify each registration separately.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().listeners ?? null;
const check = ({count}) => count > 0;
check({"count": 1}); // true
check({"count": 0}); // false
```

## Check 12

**Known assistant UI marker present** · `agent` · 2 vendors · Lab only

Use only documented first-party integration signals and lookalike controls. Presence does not imply use.

Example inputs only. No measured browser result.

Broader input group — Assistant UI indicators. Documented in 3 vendors. This count is excluded from the technique rank.

```js
const check = ({observed}) => observed > 0;
check({"observed": 1}); // true
check({"observed": 0}); // false
```

## Check 13

**Local service discovery attempted** · `port` · 2 vendors · Avoid

Audit the data contract only. Do not scan visitors' local services.

Example inputs only. No measured browser result.

```js
const check = ({localProbeEnabled}) => localProbeEnabled;
check({"localProbeEnabled": true}); // true
check({"localProbeEnabled": false}); // false
```

## Check 14

**Approval belongs to another operation** · `authScope` · 1 vendor · Start here

The application must enforce scope. Verify the result server-side first and require a new authorization on change.

Example inputs only. No measured browser result.

```js
const check = ({approved, pending}) => approved !== pending;
check({"approved": "other", "pending": "buy"}); // true
check({"approved": "buy", "pending": "buy"}); // false
```

## Check 15

**Page and worker disagree on language list** · `worker_languages` · 1 vendor · Corroborate

Language preferences can be reduced in different contexts. Compare normalized tags.

Driven runs · 6 hits, 93 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

- **Driven only** — D, M
- **Quiet in both** — A, B, C, E, F, G, H, I, J, K, L, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().worker_languages ?? null;
const check = ({same}) => !same;
check({"same": false}); // true
check({"same": true}); // false
```

## Check 16

**Page and worker disagree on platform** · `worker_platform` · 1 vendor · Corroborate

Test desktop modes and compatibility aliases before raising a finding.

Driven runs · 6 hits, 93 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

- **Driven only** — F, T
- **Quiet in both** — A, B, C, D, E, G, H, I, J, K, L, M, N, O, P, Q, R, S, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().worker_platform ?? null;
const check = ({same}) => !same;
check({"same": false}); // true
check({"same": true}); // false
```

## Check 17

**Element factory appears wrapped** · `wrap` · 1 vendor · Corroborate

A non-native source string is weak. Compare application polyfills and monitoring wrappers.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// On a supported test page
const observe = () => ({wrapper:!Function.prototype.toString.call(document.createElement).includes("[native code]")});
const check = ({wrapper}) => wrapper;
check({"wrapper": true}); // true
check({"wrapper": false}); // false
```

## Check 18

**Independent redraws disagree** · `redraw` · 1 vendor · Corroborate

Compare fresh draws only after a stable same-buffer control. Treat unavailable reads as missing.

Driven runs · 0 hits, 93 misses, 6 missing. Controls · 0 hits, 93 quiet, 6 missing.

- **Quiet in both** — A, C, D, E, F, G, H, I, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG
- **Incomplete** — B, J

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().redraw ?? null;
const check = ({different}) => different;
check({"different": true}); // true
check({"different": false}); // false
```

## Check 19

**Page and frame disagree on platform** · `frame_platform` · 1 vendor · Corroborate

Test desktop modes and compatibility aliases before raising a finding.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().frame_platform ?? null;
const check = ({same}) => !same;
check({"same": false}); // true
check({"same": true}); // false
```

## Check 20

**Page and worker disagree on logical processor count** · `worker_cpu` · 1 vendor · Corroborate

Partitions and processing limits can legitimately change what each context sees.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

Broader input group — CPU count in a worker. Documented in 3 vendors. This count is excluded from the technique rank.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().worker_cpu ?? null;
const check = ({same}) => !same;
check({"same": false}); // true
check({"same": true}); // false
```

## Check 21

**Page and worker disagree on memory bucket** · `worker_memory` · 1 vendor · Corroborate

Check support and rounding first. Do not infer a device model.

Driven runs · 0 hits, 48 misses, 51 missing. Controls · 0 hits, 48 quiet, 51 missing.

- **Quiet in both** — E, H, I, J, L, Q, R, S, U, V, Y, Z, AA, AB, AC, AE
- **Incomplete** — A, B, C, D, F, G, K, M, N, O, P, T, W, X, AD, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().worker_memory ?? null;
const check = ({same}) => !same;
check({"same": false}); // true
check({"same": true}); // false
```

## Check 22

**Page and worker disagree on time zone** · `worker_zone` · 1 vendor · Corroborate

Exclude a settings update mid-run and normalize aliases.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

Broader input group — Time zone in a worker. Documented in 2 vendors. This count is excluded from the technique rank.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().worker_zone ?? null;
const check = ({same}) => !same;
check({"same": false}); // true
check({"same": true}); // false
```

## Check 23

**Page and worker disagree on user agent** · `worker_ua` · 1 vendor · Corroborate

Use normalized browser families outside the fixture. Reduced hints and embedded views matter.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

Broader input group — Browser identity in another context. Documented in 2 vendors. This count is excluded from the technique rank.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().worker_ua ?? null;
const check = ({same}) => !same;
check({"same": false}); // true
check({"same": true}); // false
```

## Check 24

**Temporary storage round trip failed** · `storage` · 1 vendor · Corroborate

Compare one disposable value in a single partition and remove it immediately. Refusal is unknown.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().storage ?? null;
const check = ({matches}) => !matches;
check({"matches": false}); // true
check({"matches": true}); // false
```

## Check 25

**Unexpected own navigator properties** · `own` · 1 vendor · Corroborate

Compare expected descriptor locations by engine. Privacy extensions also wrap these fields.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

Broader input group — Property ownership or descriptor checks. Documented in 2 vendors. This count is excluded from the technique rank.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// On a supported test page
const observe = () => ({shadow:["webdriver","languages","hardwareConcurrency","platform","userAgent"].some(k => Object.hasOwn(n,k))});
const check = ({shadow}) => shadow;
check({"shadow": true}); // true
check({"shadow": false}); // false
```

## Check 26

**An invalid-traffic label appeared** · `label` · 1 vendor · Corroborate

Keep a label separate from actual access, billing or final disposition.

Example inputs only. No measured browser result.

Broader input group — Traffic classification. Documented in 2 vendors. This count is excluded from the technique rank.

```js
const check = ({classified}) => classified;
check({"classified": true}); // true
check({"classified": false}); // false
```

## Check 27

**Collector observes its own traffic** · `bootstrap` · 1 vendor · Corroborate

Exclude the collector route from activity metrics. Audit this with a controlled request.

Example inputs only. No measured browser result.

```js
const check = ({observerRequests}) => observerRequests > 0;
check({"observerRequests": 2}); // true
check({"observerRequests": 0}); // false
```

## Check 28

**Pointer activates outside stable bounds** · `offtarget` · 1 vendor · Corroborate

Exclude keyboard clicks, labels, transforms and pointer capture. Compare in one coordinate space.

Driven interactions only. Triggered 0, quiet 93, missing 6. No matching human input control.

- **Incomplete** — A, AF
- **Quiet** — B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().offtarget ?? null;
const check = ({outside}) => outside;
check({"outside": true}); // true
check({"outside": false}); // false
```

## Check 29

**Required challenge work has no valid receipt** · `work` · 1 vendor · Corroborate

The receipt must come from a trusted verifier. A solved challenge indicates cost or completion only.

Example inputs only. No measured browser result.

```js
const check = ({required, verified}) => required && !verified;
check({"required": true, "verified": false}); // true
check({"required": true, "verified": true}); // false
```

## Check 30

**Tagged test event fails to reach the listener** · `lost` · 1 vendor · Corroborate

Compare sent and observed control counts without including them in user activity.

Example inputs only. No measured browser result.

```js
const check = ({sent, observed}) => sent > observed;
check({"sent": 4, "observed": 3}); // true
check({"sent": 4, "observed": 4}); // false
```

## Check 31

**Worker and page graphics classes disagree** · `glworker` · 1 vendor · Corroborate

Compare supported contexts on the same adapter, accounting for GPU switching.

Example inputs only. No measured browser result.

Broader input group — Graphics in a worker. Documented in 3 vendors. This count is excluded from the technique rank.

```js
const check = ({same}) => !same;
check({"same": false}); // true
check({"same": true}); // false
```

## Check 32

**Media type check calls an unexpected method** · `media` · 1 vendor · Lab only

A harmless object on a disposable element can reveal a wrapper. Do not change live player state.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().media ?? null;
const check = ({tripped}) => tripped;
check({"tripped": true}); // true
check({"tripped": false}); // false
```

## Check 33

**Stack formatter has an accessor** · `trace` · 1 vendor · Lab only

Error reporting libraries also instrument stacks. Omit all stack text from telemetry.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// On a supported test page
const observe = () => ({getter:!!Object.getOwnPropertyDescriptor(Error, "prepareStackTrace")?.get});
const check = ({getter}) => getter;
check({"getter": true}); // true
check({"getter": false}); // false
```

## Check 34

**Two frame window access paths disagree** · `bridge` · 1 vendor · Lab only

Compare references in a controlled frame. Skip frames navigating during the observation.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().bridge ?? null;
const check = ({same}) => !same;
check({"same": false}); // true
check({"same": true}); // false
```

## Check 35

**A test element was removed or hidden** · `decoy` · 1 vendor · Lab only

Content filters and page frameworks do this too. Keep the test inert and out of the accessibility tree.

Example inputs only. No measured browser result.

Broader input group — Inert page canaries. Documented in 2 vendors. This count is excluded from the technique rank.

```js
const check = ({presentBefore, presentAfter}) => presentBefore && !presentAfter;
check({"presentBefore": true, "presentAfter": false}); // true
check({"presentBefore": true, "presentAfter": true}); // false
```

## Check 36

**Application selector matched a test marker** · `selectors` · 1 vendor · Lab only

Use an instrumented copy of your own component. Do not intercept unrelated browsing activity.

Example inputs only. No measured browser result.

```js
const check = ({markerHits}) => markerHits > 0;
check({"markerHits": 2}); // true
check({"markerHits": 0}); // false
```

## Check 37

**Audio capability atypical for this device class** · `wave` · 1 vendor · Lab only

A single audio response cannot identify an emulator. Include sound-disabled and virtual devices.

Example inputs only. No measured browser result.

```js
const check = ({outlier}) => outlier;
check({"outlier": true}); // true
check({"outlier": false}); // false
```

## Check 38

**Automation-specific integration event observed** · `message` · 1 vendor · Lab only

Use an explicit app integration and verify origin. Do not inspect arbitrary message payloads.

Example inputs only. No measured browser result.

```js
const check = ({originOK, knownAction}) => originOK && knownAction;
check({"originOK": true, "knownAction": true}); // true
check({"originOK": true, "knownAction": false}); // false
```

## Check 39

**Canvas path winding result differs** · `canvasWinding` · 1 vendor · Lab only

Use a deterministic overlapping test path. Avoid storing a render identifier.

Example inputs only. No measured browser result.

```js
const check = ({inside}) => inside;
check({"inside": true}); // true
check({"inside": false}); // false
```

## Check 40

**Debug tooling is present** · `debugger` · 1 vendor · Lab only

Development sessions can be legitimate. Do not turn a debugger observation into a block.

Example inputs only. No measured browser result.

```js
const check = ({indicators}) => indicators > 0;
check({"indicators": 2}); // true
check({"indicators": 0}); // false
```

## Check 41

**Graphics adapter reports fallback mode** · `adapter` · 1 vendor · Lab only

Power saving and driver faults are ordinary causes.

Example inputs only. No measured browser result.

```js
const check = ({fallback}) => fallback;
check({"fallback": true}); // true
check({"fallback": false}); // false
```

## Check 42

**Legacy performance helper touches an unrelated getter** · `legacyTime` · 1 vendor · Lab only

A disposable test harness can detect wrapper behavior. Skip when the legacy API is unavailable.

Example inputs only. No measured browser result.

```js
const check = ({unexpectedReads}) => unexpectedReads > 0;
check({"unexpectedReads": 2}); // true
check({"unexpectedReads": 0}); // false
```

## Check 43

**Microtask order differs from local controls** · `microtasks` · 1 vendor · Lab only

Use a bounded fixture with one stable sequence. Other scripts can affect scheduling.

Example inputs only. No measured browser result.

```js
const check = ({order, expected}) => order !== expected;
check({"order": "BAC", "expected": "ABC"}); // true
check({"order": "ABC", "expected": "ABC"}); // false
```

## Check 44

**Movement sample appears ahead of its clock** · `future` · 1 vendor · Lab only

Use the same time origin. Keep browser predictions separate from observed events.

Example inputs only. No measured browser result.

```js
const check = ({prediction, deltaMs}) => !prediction && deltaMs > 10;
check({"prediction": false, "deltaMs": 30}); // true
check({"prediction": false, "deltaMs": 1}); // false
```

## Check 45

**Page exposes machine-readable actions** · `toolSurface` · 1 vendor · Lab only

This describes the site. Never treat the presence of tools as evidence someone used them.

Example inputs only. No measured browser result.

```js
const check = ({actions}) => actions > 0;
check({"actions": 1}); // true
check({"actions": 0}); // false
```

## Check 46

**Reported core count disagrees with observed parallelism** · `cores` · 1 vendor · Lab only

Reuse a test-lab measurement. Avoid running a load benchmark on customer devices.

Example inputs only. No measured browser result.

```js
const check = ({outsideCalibration}) => outsideCalibration;
check({"outsideCalibration": true}); // true
check({"outsideCalibration": false}); // false
```

## Check 47

**Unexpected frame during a native call** · `stack` · 1 vendor · Lab only

Categorize stack origins in a fixture and drop the stack. Error handlers can add frames.

Example inputs only. No measured browser result.

Broader input group — Stack inspection. Documented in 2 vendors. This count is excluded from the technique rank.

```js
const check = ({foreignFrames}) => foreignFrames > 0;
check({"foreignFrames": 2}); // true
check({"foreignFrames": 0}); // false
```

## Check 48

**Worker reports a test-only execution context** · `workerProtocol` · 1 vendor · Lab only

Restrict to a controlled test fixture. Never log the worker URL.

Example inputs only. No measured browser result.

```js
const check = ({testContext}) => testContext;
check({"testContext": true}); // true
check({"testContext": false}); // false
```

## Check 49

**Assumes a default extension must be installed** · `absentExtension` · 1 vendor · Avoid

Presence depends on distributions and policy. Reject any rule that requires a bundled extension.

Example inputs only. No measured browser result.

```js
const check = ({requiresDefault}) => requiresDefault;
check({"requiresDefault": true}); // true
check({"requiresDefault": false}); // false
```

## Check 50

**A failed checkpoint precedes a later commit** · `retry` · Unconfirmed · Start here

Resolve the original operation and exclude successful recovery. Reconcile duplicate deliveries.

Example inputs only. No measured browser result.

```js
const check = ({failed, recovered, committed}) => failed && !recovered && committed;
check({"failed": true, "recovered": false, "committed": true}); // true
check({"failed": true, "recovered": true, "committed": true}); // false
```

## Check 51

**An account acquires multiple new handles** · `fanin` · Unconfirmed · Start here

Count only verified relationships. Separate expected recovery and fleet upgrades.

Example inputs only. No measured browser result.

```js
const check = ({newHandles, budget, recentRecovery}) => !recentRecovery && newHandles >= budget;
check({"newHandles": 4, "budget": 3, "recentRecovery": false}); // true
check({"newHandles": 1, "budget": 3, "recentRecovery": false}); // false
```

## Check 52

**Client address claimed by an untrusted hop** · `forward` · Unconfirmed · Start here

Use only the server's trusted proxy configuration. Never give a client-supplied address authority.

Example inputs only. No measured browser result.

```js
const check = ({hasClaim, trustedProxy}) => hasClaim && !trustedProxy;
check({"hasClaim": true, "trustedProxy": false}); // true
check({"hasClaim": true, "trustedProxy": true}); // false
```

## Check 53

**Client and transport change together** · `switch` · Unconfirmed · Start here

Match one server-ordered flow. Allow approved handoffs. The paired rule is an adaptation of request continuity.

Example inputs only. No measured browser result.

```js
const check = ({clientChanged, transportChanged, handoff}) => clientChanged && transportChanged && !handoff;
check({"clientChanged": true, "transportChanged": true, "handoff": false}); // true
check({"clientChanged": true, "transportChanged": false, "handoff": false}); // false
```

## Check 54

**Collection succeeded without a decision** · `receipt` · Unconfirmed · Start here

Do not grant trust for a successful response alone. Distinguish no decision from low risk.

Example inputs only. No measured browser result.

```js
const check = ({received, decision}) => received && decision === 'unknown';
check({"received": true, "decision": "unknown"}); // true
check({"received": true, "decision": "allow"}); // false
```

## Check 55

**Edge and application client attribution conflict** · `edge` · Unconfirmed · Start here

Reconcile validated records for the same request. Escalate an infrastructure inconsistency before blaming a user.

Example inputs only. No measured browser result.

```js
const check = ({edge, backend}) => edge !== backend;
check({"edge": "one", "backend": "two"}); // true
check({"edge": "one", "backend": "one"}); // false
```

## Check 56

**Frame ancestry violates the allowed embed scope** · `frameOrigin` · Unconfirmed · Start here

Compare verified embedding records. Sandboxing can make an origin opaque. Unknown calls for a fresh authorized path.

Example inputs only. No measured browser result.

```js
const check = ({known, allowed}) => known && !allowed;
check({"known": true, "allowed": false}); // true
check({"known": true, "allowed": true}); // false
```

## Check 57

**Many accounts converge on one recipient** · `recipient` · Unconfirmed · Start here

Count actual first-party grants, with explicit shared-recipient exceptions and eligibility rules.

Example inputs only. No measured browser result.

```js
const check = ({accounts, budget, limited}) => limited && accounts >= budget;
check({"accounts": 6, "budget": 4, "limited": true}); // true
check({"accounts": 1, "budget": 4, "limited": true}); // false
```

## Check 58

**Missing required stage before commit** · `stage` · Unconfirmed · Start here

Use the authoritative operation log. Wait for asynchronous joins before attributing a gap.

Example inputs only. No measured browser result.

```js
const check = ({committed, confirmed}) => committed && !confirmed;
check({"committed": true, "confirmed": false}); // true
check({"committed": true, "confirmed": true}); // false
```

## Check 59

**Origin outside the approved deployment** · `origin` · Unconfirmed · Start here

Check the registered origin on the server. Match the full normalized origin and allowed environment.

Example inputs only. No measured browser result.

```js
const check = ({registered, observed}) => registered !== observed;
check({"registered": "shop", "observed": "other"}); // true
check({"registered": "shop", "observed": "shop"}); // false
```

## Check 60

**Recommended and enforced actions differ** · `policy` · Unconfirmed · Start here

Separate the client display, authoritative server verdict and final outcome. Check policy mode and exceptions before treating a difference as a failure.

Example inputs only. No measured browser result.

```js
const check = ({recommended, applied, enforcing}) => enforcing && recommended !== applied;
check({"recommended": "review", "applied": "allow", "enforcing": true}); // true
check({"recommended": "allow", "applied": "allow", "enforcing": true}); // false
```

## Check 61

**Reference crosses page instances** · `delivery` · Unconfirmed · Start here

Compare server-generated page references for one operation. Do not mix parallel tabs.

Example inputs only. No measured browser result.

```js
const check = ({issued, submitted}) => issued !== submitted;
check({"issued": "p1", "submitted": "p2"}); // true
check({"issued": "p1", "submitted": "p1"}); // false
```

## Check 62

**Several accounts share one verified handle** · `fanout` · Unconfirmed · Start here

Count distinct confirmed accounts in one scope. Shared workstations need their own calibration.

Example inputs only. No measured browser result.

```js
const check = ({accounts, budget}) => accounts >= budget;
check({"accounts": 4, "budget": 3}); // true
check({"accounts": 1, "budget": 3}); // false
```

## Check 63

**Verdict arrives after the operation** · `lateDecision` · Unconfirmed · Start here

Measure this against server commit time. Classify late data as enrichment.

Example inputs only. No measured browser result.

```js
const check = ({decided, committed}) => decided > committed;
check({"decided": 24, "committed": 20}); // true
check({"decided": 12, "committed": 20}); // false
```

## Check 64

**A platform getter accepts the wrong receiver** · `receiver` · Unconfirmed · Corroborate

Exercise a read-only getter on a disposable object in a test fixture. An exception is expected in matched controls.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

Broader input group — Getter receiver validation. Documented in 2 vendors. This count is excluded from the technique rank.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().receiver ?? null;
const check = ({accepted}) => accepted;
check({"accepted": true}); // true
check({"accepted": false}); // false
```

## Check 65

**Available area exceeds the screen** · `available` · Unconfirmed · Corroborate

Compare in one screen snapshot. Exclude changes of monitor, orientation and scale.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// On a supported test page
const observe = () => ({x:screen.availWidth-screen.width,y:screen.availHeight-screen.height});
const check = ({x, y}) => x > 0 || y > 0;
check({"x": 5, "y": 0}); // true
check({"x": 0, "y": -50}); // false
```

## Check 66

**Content larger than its window** · `outer` · Unconfirmed · Corroborate

Measured excess is in CSS pixels. Allow frame decorations and scaling. Sixteen is a fixture tolerance.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

Broader input group — Window geometry. Documented in 5 vendors. This count is excluded from the technique rank.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// On a supported test page
const observe = () => ({x:innerWidth-outerWidth,y:innerHeight-outerHeight});
const check = ({x, y}) => x > 16 || y > 16;
check({"x": 40, "y": 0}); // true
check({"x": 0, "y": -70}); // false
```

## Check 67

**Empty reported brand list** · `hints` · Unconfirmed · Corroborate

Only evaluate a supported API. An absent API is different from a present but empty list.

Driven runs · 0 hits, 48 misses, 51 missing. Controls · 0 hits, 48 quiet, 51 missing.

Broader input group — Client hints. Documented in 5 vendors. This count is excluded from the technique rank.

- **Quiet in both** — E, H, I, J, L, Q, R, S, U, V, Y, Z, AA, AB, AC, AE
- **Incomplete** — A, B, C, D, F, G, K, M, N, O, P, T, W, X, AD, AF, AG

```js
// On a supported test page
const observe = () => ({empty:navigator.userAgentData.brands.length === 0});
const check = ({empty}) => empty;
check({"empty": true}); // true
check({"empty": false}); // false
```

## Check 68

**Page and frame disagree on language list** · `frame_languages` · Unconfirmed · Corroborate

Language preferences can be reduced in different contexts. Compare normalized tags.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().frame_languages ?? null;
const check = ({same}) => !same;
check({"same": false}); // true
check({"same": true}); // false
```

## Check 69

**Page and frame disagree on logical processor count** · `frame_cpu` · Unconfirmed · Corroborate

Partitions and processing limits can legitimately change what each context sees.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().frame_cpu ?? null;
const check = ({same}) => !same;
check({"same": false}); // true
check({"same": true}); // false
```

## Check 70

**Page and frame disagree on memory bucket** · `frame_memory` · Unconfirmed · Corroborate

Check support and rounding first. Do not infer a device model.

Driven runs · 0 hits, 48 misses, 51 missing. Controls · 0 hits, 48 quiet, 51 missing.

- **Quiet in both** — E, H, I, J, L, Q, R, S, U, V, Y, Z, AA, AB, AC, AE
- **Incomplete** — A, B, C, D, F, G, K, M, N, O, P, T, W, X, AD, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().frame_memory ?? null;
const check = ({same}) => !same;
check({"same": false}); // true
check({"same": true}); // false
```

## Check 71

**Page and frame disagree on time zone** · `frame_zone` · Unconfirmed · Corroborate

Exclude a settings update mid-run and normalize aliases.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().frame_zone ?? null;
const check = ({same}) => !same;
check({"same": false}); // true
check({"same": true}); // false
```

## Check 72

**Page and frame disagree on user agent** · `frame_ua` · Unconfirmed · Corroborate

Use normalized browser families outside the fixture. Reduced hints and embedded views matter.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().frame_ua ?? null;
const check = ({same}) => !same;
check({"same": false}); // true
check({"same": true}); // false
```

## Check 73

**Permission state outside the expected set** · `permstate` · Unconfirmed · Corroborate

Validate the permissions result type against the API contract. Track new engine versions before scoring.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

Broader input group — Permission query. Documented in 1 vendor. This count is excluded from the technique rank.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().permstate ?? null;
const check = ({state}) => !['prompt','granted','denied'].includes(state);
check({"state": "default"}); // true
check({"state": "prompt"}); // false
```

## Check 74

**Primary language disagrees with the preference list** · `lang` · Unconfirmed · Corroborate

Normalize both language tags. Exclude reduced preference lists and missing entries.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

Broader input group — Language preferences. Documented in 5 vendors. This count is excluded from the technique rank.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// On a supported test page
const observe = () => ({same:navigator.languages.length ? navigator.languages[0] === navigator.language : null});
const check = ({same}) => !same;
check({"same": false}); // true
check({"same": true}); // false
```

## Check 75

**Fixed fractional rectangle drifts** · `geometry` · Unconfirmed · Corroborate

Measure a controlled box with fixed CSS and no transforms. Zoom and styling can move it.

Driven runs · 3 hits, 96 misses, 0 missing. Controls · 3 hits, 96 quiet, 0 missing.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG
- **Both fired** — J

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().geometry ?? null;
const check = ({error}) => error > 0.001;
check({"error": 0.01}); // true
check({"error": 0}); // false
```

## Check 76

**Repeated reads of one buffer disagree** · `readback` · Unconfirmed · Corroborate

Fixed pixels read twice. Legitimate privacy protection can vary them. Discard the pixels.

Driven runs · 6 hits, 93 misses, 0 missing. Controls · 6 hits, 93 quiet, 0 missing.

- **Quiet in both** — A, C, D, E, F, G, H, I, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG
- **Both fired** — B, J

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().readback ?? null;
const check = ({different}) => different;
check({"different": true}); // true
check({"different": false}); // false
```

## Check 77

**All four listener controls fire** · `listenerControl` · Unconfirmed · Corroborate

Synthetic self-test after natural observation. Any incomplete set means the listener path needs review.

Instrumentation check. Expected triggers on both sides. Observed 99 driven and 99 control triggers out of 99 each.

- **Triggered** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().listenerControl ?? null;
const check = ({count}) => count === 4;
check({"count": 4}); // true
check({"count": 3}); // false
```

## Check 78

**A context returns after a rapid change** · `return` · Unconfirmed · Corroborate

Require three consecutive complete pairs in the same flow. Suppress parallel tabs.

Example inputs only. No measured browser result.

```js
const check = ({first, middle, last}) => first === last && first !== middle;
check({"first": "a", "middle": "b", "last": "a"}); // true
check({"first": "a", "middle": "b", "last": "c"}); // false
```

## Check 79

**A feature switch has no observable effect** · `feature` · Unconfirmed · Corroborate

Test the emitted fields and delivery in a fixture. A setting alone does not prove execution.

Example inputs only. No measured browser result.

```js
const check = ({enabled, fixturePassed}) => enabled && !fixturePassed;
check({"enabled": true, "fixturePassed": false}); // true
check({"enabled": true, "fixturePassed": true}); // false
```

## Check 80

**A later collection phase never arrives** · `batch` · Unconfirmed · Corroborate

Require an eligible visible window. A closed tab or page freeze may end the session normally.

Example inputs only. No measured browser result.

```js
const check = ({expectedPhase, lastPhase}) => lastPhase < expectedPhase;
check({"expectedPhase": 2, "lastPhase": 1}); // true
check({"expectedPhase": 2, "lastPhase": 2}); // false
```

## Check 81

**Action step loses more coverage than its control** · `stageLoss` · Unconfirmed · Corroborate

Compare eligible rates for the same build and route. Check sample sizes and confidence intervals.

Example inputs only. No measured browser result.

```js
const check = ({step, control, margin}) => control - step > margin;
check({"step": 0.4, "control": 0.95, "margin": 0.1}); // true
check({"step": 0.94, "control": 0.95, "margin": 0.1}); // false
```

## Check 82

**Assisted entry occurred** · `assist` · Unconfirmed · Corroborate

Exclude autofill and composition intervals from a typing model. Unknown input remains unknown.

Example inputs only. No measured browser result.

```js
const check = ({autofill, composing}) => autofill || composing;
check({"autofill": true, "composing": false}); // true
check({"autofill": false, "composing": false}); // false
```

## Check 83

**Bound device key changed unexpectedly** · `key` · Unconfirmed · Corroborate

Use server-verified key references. Treat repair, reset and key rotation as legitimate possibilities.

Example inputs only. No measured browser result.

```js
const check = ({before, after, approvedRotation}) => before !== after && !approvedRotation;
check({"before": "a", "after": "b", "approvedRotation": false}); // true
check({"before": "a", "after": "a", "approvedRotation": false}); // false
```

## Check 84

**Client attempt lacks independent observation** · `missing` · Unconfirmed · Corroborate

Separate attempted, acknowledged and independently verified. Client-generated claims, even in a sealed report, do not establish that a server observer saw the event.

Example inputs only. No measured browser result.

```js
const check = ({attempted, observerAvailable, verified}) => attempted && observerAvailable && !verified;
check({"attempted": true, "observerAvailable": true, "verified": false}); // true
check({"attempted": true, "observerAvailable": true, "verified": true}); // false
```

## Check 85

**Continuity predates a new key** · `birth` · Unconfirmed · Corroborate

An old cookie can outlive a device key. Bound inherited trust to recently verified account history.

Example inputs only. No measured browser result.

```js
const check = ({keyAge, handleAge, limit}) => handleAge - keyAge > limit;
check({"keyAge": 1, "handleAge": 90, "limit": 20}); // true
check({"keyAge": 80, "handleAge": 90, "limit": 20}); // false
```

## Check 86

**Cookie availability claim disagrees with a write** · `cookies` · Unconfirmed · Corroborate

Test only an allowed first-party setting. Partitioning and policy can change the result.

Example inputs only. No measured browser result.

```js
const check = ({enabled, returned}) => enabled && !returned;
check({"enabled": true, "returned": false}); // true
check({"enabled": true, "returned": true}); // false
```

## Check 87

**Current account turnover exceeds its own baseline** · `baseline` · Unconfirmed · Corroborate

Use a matched workflow and an adequate observation window. A historical outlier is a review lead.

Example inputs only. No measured browser result.

```js
const check = ({count, upper}) => count > upper;
check({"count": 18, "upper": 12}); // true
check({"count": 3, "upper": 12}); // false
```

## Check 88

**Declared assistant attempts an unapproved operation** · `agentAction` · Unconfirmed · Corroborate

Use the authenticated delegation scope and the actual action. Require human confirmation where policy demands it.

Example inputs only. No measured browser result.

```js
const check = ({delegated, authorized}) => delegated && !authorized;
check({"delegated": true, "authorized": false}); // true
check({"delegated": true, "authorized": true}); // false
```

## Check 89

**Declared browser engine contradicts features** · `engine` · Unconfirmed · Corroborate

Evaluate several stable feature boundaries in a versioned support table.

Example inputs only. No measured browser result.

```js
const check = ({supported}) => !supported;
check({"supported": false}); // true
check({"supported": true}); // false
```

## Check 90

**Desktop identity contradicts reported platform** · `platform` · Unconfirmed · Corroborate

Use platform families, with explicit compatibility aliases and a tablet exception. Skip masked claims.

Example inputs only. No measured browser result.

```js
const check = ({compatible}) => !compatible;
check({"compatible": false}); // true
check({"compatible": true}); // false
```

## Check 91

**Distinct actors grow faster than completed actions** · `velocity` · Unconfirmed · Corroborate

Check short and long windows by action. A shared IP alone cannot link people.

Example inputs only. No measured browser result.

```js
const check = ({actors, successes, budget}) => actors > budget * Math.max(1,successes);
check({"actors": 25, "successes": 2, "budget": 6}); // true
check({"actors": 2, "successes": 2, "budget": 6}); // false
```

## Check 92

**Editing activity while a page is hidden** · `editFocus` · Unconfirmed · Corroborate

A late callback, virtual keyboard or password manager can explain this. Check visibility changes first.

Example inputs only. No measured browser result.

```js
const check = ({hidden, edits}) => hidden && edits > 0;
check({"hidden": true, "edits": 3}); // true
check({"hidden": false, "edits": 3}); // false
```

## Check 93

**Edits without a preceding keydown** · `entry` · Unconfirmed · Corroborate

Exclude paste, replacement, composition and assistive input. A trusted edit without keys is common.

Example inputs only. No measured browser result.

```js
const check = ({plainEdit, keydown, trusted}) => plainEdit && !keydown && !trusted;
check({"plainEdit": true, "keydown": false, "trusted": false}); // true
check({"plainEdit": true, "keydown": true, "trusted": true}); // false
```

## Check 94

**Engine traits differ between contexts** · `engineRealm` · Unconfirmed · Corroborate

Compare feature families supported in both realms. Missing APIs are inconclusive.

Example inputs only. No measured browser result.

```js
const check = ({page, worker}) => page !== worker;
check({"page": "modern", "worker": "legacy"}); // true
check({"page": "modern", "worker": "modern"}); // false
```

## Check 95

**Expected checks absent from the receipt** · `collect` · Unconfirmed · Corroborate

Derive the required set from policy and eligibility, never a client toggle. Investigate a new release first.

Example inputs only. No measured browser result.

```js
const check = ({expected, arrived}) => arrived < expected;
check({"expected": 5, "arrived": 3}); // true
check({"expected": 5, "arrived": 5}); // false
```

## Check 96

**Graphics APIs report incompatible classes** · `gpuPair` · Unconfirmed · Corroborate

Hybrid GPUs can switch without user intervention. Compare in a short stable interval.

Example inputs only. No measured browser result.

```js
const check = ({compatible}) => !compatible;
check({"compatible": false}); // true
check({"compatible": true}); // false
```

## Check 97

**Graphics backend incompatible with platform** · `render` · Unconfirmed · Corroborate

Use a compatibility table built from device controls. Remote desktops and compatibility layers matter.

Example inputs only. No measured browser result.

```js
const check = ({expectedBackend}) => !expectedBackend;
check({"expectedBackend": false}); // true
check({"expectedBackend": true}); // false
```

## Check 98

**Instrumentation changed a protected API** · `mutation` · Unconfirmed · Corroborate

Capture a small allowlist at two lifecycle points. A new site release can affect every session.

Example inputs only. No measured browser result.

```js
const check = ({start, after}) => start !== after;
check({"start": "native", "after": "wrapped"}); // true
check({"start": "native", "after": "native"}); // false
```

## Check 99

**Internationalization APIs disagree on one setting** · `intl` · Unconfirmed · Corroborate

Normalize aliases, calendar and locale fallbacks before comparison.

Example inputs only. No measured browser result.

```js
const check = ({comparable, conflict}) => comparable && conflict;
check({"comparable": true, "conflict": true}); // true
check({"comparable": true, "conflict": false}); // false
```

## Check 100

**Listener missed the beginning of a step** · `late` · Unconfirmed · Corroborate

Exclude events before observer readiness. Never score a quiet period that could not be observed.

Example inputs only. No measured browser result.

```js
const check = ({attachedMs, firstActionMs}) => attachedMs > firstActionMs;
check({"attachedMs": 120, "firstActionMs": 90}); // true
check({"attachedMs": 10, "firstActionMs": 90}); // false
```

## Check 101

**Media capability APIs disagree on a format** · `codec` · Unconfirmed · Corroborate

Compare the same codec, container and decoding mode. Installed codec packs vary.

Example inputs only. No measured browser result.

Broader input group — Media format capability. Documented in 1 vendor. This count is excluded from the technique rank.

```js
const check = ({comparable, agrees}) => comparable && !agrees;
check({"comparable": true, "agrees": false}); // true
check({"comparable": true, "agrees": true}); // false
```

## Check 102

**Native method string and behavior diverge** · `source` · Unconfirmed · Corroborate

A native-looking string alone is insufficient. Compare a harmless documented behavior in the same build.

Example inputs only. No measured browser result.

```js
const check = ({nativeText, contract}) => nativeText && !contract;
check({"nativeText": true, "contract": false}); // true
check({"nativeText": true, "contract": true}); // false
```

## Check 103

**Observed address and claimed network differ** · `echo` · Unconfirmed · Corroborate

Use a trusted observer and a scoped reference. Network handoffs can create a real difference.

Example inputs only. No measured browser result.

```js
const check = ({sameScope, matches}) => sameScope && !matches;
check({"sameScope": true, "matches": false}); // true
check({"sameScope": true, "matches": true}); // false
```

## Check 104

**Observed web and datagram paths diverge** · `split` · Unconfirmed · Corroborate

Compare verified channels for one event. Include split tunnels, dual stack and carrier handovers.

Example inputs only. No measured browser result.

```js
const check = ({valid, sameNetwork}) => valid && !sameNetwork;
check({"valid": true, "sameNetwork": false}); // true
check({"valid": true, "sameNetwork": true}); // false
```

## Check 105

**Paste and replacement explain a fast form** · `paste` · Unconfirmed · Corroborate

Explanatory flag that reduces suspicion. Never read clipboard contents.

Example inputs only. No measured browser result.

```js
const check = ({pastes, replacements}) => pastes + replacements > 0;
check({"pastes": 1, "replacements": 0}); // true
check({"pastes": 0, "replacements": 0}); // false
```

## Check 106

**Pointer released without an observed press** · `pointerSequence` · Unconfirmed · Corroborate

Check the same pointer and active listener window. Capture changes and browser UI interrupt sequences.

Example inputs only. No measured browser result.

```js
const check = ({captured, up, down}) => captured && up > down;
check({"captured": true, "up": 1, "down": 0}); // true
check({"captured": true, "up": 1, "down": 1}); // false
```

## Check 107

**Processor architecture and graphics family conflict** · `arch` · Unconfirmed · Corroborate

Use a maintained compatibility set. ARM desktops and remote rendering complicate a match.

Example inputs only. No measured browser result.

```js
const check = ({knownPair}) => !knownPair;
check({"knownPair": false}); // true
check({"knownPair": true}); // false
```

## Check 108

**Property flags changed** · `descriptors` · Unconfirmed · Corroborate

Compare the same property with a build-specific control before the app initializes.

Example inputs only. No measured browser result.

Broader input group — Property ownership or descriptor checks. Documented in 2 vendors. This count is excluded from the technique rank.

```js
const check = ({enumerable, expected}) => enumerable !== expected;
check({"enumerable": false, "expected": true}); // true
check({"enumerable": true, "expected": true}); // false
```

## Check 109

**Prototype structure changed** · `prototype` · Unconfirmed · Corroborate

Use a short approved schema. A major release can change the expected owner of a property.

Example inputs only. No measured browser result.

Broader input group — Property ownership or descriptor checks. Documented in 1 vendor. This count is excluded from the technique rank.

```js
const check = ({owner, expected}) => owner !== expected;
check({"owner": "own", "expected": "prototype"}); // true
check({"owner": "prototype", "expected": "prototype"}); // false
```

## Check 110

**Renderer label conflicts with graphics limits** · `graphics` · Unconfirmed · Corroborate

Compare texture dimensions and formats to supported device classes. A marketing name alone is weak.

Example inputs only. No measured browser result.

```js
const check = ({classMatch}) => !classMatch;
check({"classMatch": false}); // true
check({"classMatch": true}); // false
```

## Check 111

**Request and runtime platform hints conflict** · `headers` · Unconfirmed · Corroborate

Only join values from one page instance. Missing hints and enterprise header rewriting are common.

Example inputs only. No measured browser result.

```js
const check = ({request, runtime}) => request !== runtime;
check({"request": "mobile", "runtime": "desktop"}); // true
check({"request": "desktop", "runtime": "desktop"}); // false
```

## Check 112

**Requested worker did not report** · `workerMissing` · Unconfirmed · Corroborate

Segment security policy, load failure and timeouts. Count as a collection gap.

Example inputs only. No measured browser result.

```js
const check = ({eligible, requested, received}) => eligible && requested && !received;
check({"eligible": true, "requested": true, "received": false}); // true
check({"eligible": true, "requested": true, "received": true}); // false
```

## Check 113

**Resolver observation did not arrive** · `dns` · Unconfirmed · Corroborate

Track requested and independently observed lookups. A shared resolver is not the client address.

Example inputs only. No measured browser result.

Broader input group — DNS observations. Documented in 1 vendor. This count is excluded from the technique rank.

```js
const check = ({eligible, credited}) => eligible && !credited;
check({"eligible": true, "credited": false}); // true
check({"eligible": true, "credited": true}); // false
```

## Check 114

**Response metadata missing at the next step** · `serverTime` · Unconfirmed · Corroborate

Echoed metadata can diagnose delivery. Require a server record before crediting it.

Example inputs only. No measured browser result.

Broader input group — Server response timing metadata. Documented in 2 vendors. This count is excluded from the technique rank.

```js
const check = ({expected, matched}) => expected && !matched;
check({"expected": true, "matched": false}); // true
check({"expected": true, "matched": true}); // false
```

## Check 115

**Same evidence template spans distinct keys** · `template` · Unconfirmed · Corroborate

Check matched build and hardware class first. Kiosks and cloned virtual machines collide.

Example inputs only. No measured browser result.

```js
const check = ({sameTemplate, keys}) => sameTemplate && keys > 1;
check({"sameTemplate": true, "keys": 4}); // true
check({"sameTemplate": true, "keys": 1}); // false
```

## Check 116

**Storage unexpectedly crosses partitions** · `partition` · Unconfirmed · Corroborate

Use a disposable fixture and a limited sentinel. Account for explicit storage grants.

Example inputs only. No measured browser result.

```js
const check = ({expectedSeparate, visibleAcross}) => expectedSeparate && visibleAcross;
check({"expectedSeparate": true, "visibleAcross": true}); // true
check({"expectedSeparate": true, "visibleAcross": false}); // false
```

## Check 117

**Test configuration leaked into a live decision** · `site` · Unconfirmed · Corroborate

Exclude prescribed test responses and unvalidated deployments from performance metrics.

Example inputs only. No measured browser result.

```js
const check = ({live, testResult}) => live && testResult;
check({"live": true, "testResult": true}); // true
check({"live": true, "testResult": false}); // false
```

## Check 118

**Time zone name and offset disagree** · `timezone` · Unconfirmed · Corroborate

Compute both offsets for the same instant and sign convention. Include daylight-saving boundaries.

Example inputs only. No measured browser result.

```js
const check = ({reported, computed}) => reported !== computed;
check({"reported": 300, "computed": 240}); // true
check({"reported": 240, "computed": 240}); // false
```

## Check 119

**Transport family disagrees with the stated engine** · `tls` · Unconfirmed · Corroborate

Compare a trusted ingress observation and a coarse calibrated family. Exempt known inspection gateways.

Example inputs only. No measured browser result.

```js
const check = ({compatible, gateway}) => !gateway && !compatible;
check({"compatible": false, "gateway": false}); // true
check({"compatible": true, "gateway": false}); // false
```

## Check 120

**Unexpected mapped candidate without a mapping service** · `iceUnexpected` · Unconfirmed · Corroborate

Use a controlled connection fixture only. Managed networks may provide discovery services.

Example inputs only. No measured browser result.

```js
const check = ({configured, mapped}) => !configured && mapped > 0;
check({"configured": false, "mapped": 1}); // true
check({"configured": false, "mapped": 0}); // false
```

## Check 121

**Unexpected method name or arity** · `method` · Unconfirmed · Corroborate

Bound functions and polyfills can change both. Use the documented receiver for the call.

Example inputs only. No measured browser result.

```js
const check = ({arity, expected}) => arity !== expected;
check({"arity": 3, "expected": 1}); // true
check({"arity": 1, "expected": 1}); // false
```

## Check 122

**Unexpected platform version format** · `hintversion` · Unconfirmed · Corroborate

Compare the declared OS family to allowed build formats. Empty values may be correct.

Example inputs only. No measured browser result.

```js
const check = ({formatValid}) => !formatValid;
check({"formatValid": false}); // true
check({"formatValid": true}); // false
```

## Check 123

**Version disagrees with available features** · `uaversion` · Unconfirmed · Corroborate

Account for reduced user agents, enterprise rollouts and backports. Retest on each release.

Example inputs only. No measured browser result.

```js
const check = ({eligible, contradicts}) => eligible && contradicts;
check({"eligible": true, "contradicts": true}); // true
check({"eligible": true, "contradicts": false}); // false
```

## Check 124

**Visible active time is shorter than elapsed time** · `lifecycle` · Unconfirmed · Corroborate

Exclude background time from journey speed. Treat this as a correction.

Example inputs only. No measured browser result.

```js
const check = ({elapsed, visible}) => visible < elapsed;
check({"elapsed": 90, "visible": 10}); // true
check({"elapsed": 90, "visible": 90}); // false
```

## Check 125

**Legacy document transformation API present** · `transform` · Unconfirmed · Lab only

A release-dependent presence check. Many ordinary browsers still expose it.

Driven runs · 78 hits, 21 misses, 0 missing. Controls · 57 hits, 42 quiet, 0 missing.

- **Driven only** — E, H, I, Q, U, Z, AB
- **Quiet in both** — B, L, R, S, V, Y, AE
- **Both fired** — A, C, D, F, G, J, K, M, N, O, P, T, W, X, AA, AC, AD, AF, AG

```js
// On a supported test page
const observe = () => ({present:typeof XSLTProcessor !== "undefined"});
const check = ({present}) => present;
check({"present": true}); // true
check({"present": false}); // false
```

## Check 126

**Optional link translation property absent** · `translate` · Unconfirmed · Lab only

Useful only with a versioned support baseline. This deliberately naive control can fire on an entire engine.

Driven runs · 63 hits, 36 misses, 0 missing. Controls · 57 hits, 42 quiet, 0 missing.

- **Driven only** — L, V
- **Quiet in both** — E, H, I, Q, R, S, U, Y, Z, AA, AB, AE
- **Both fired** — A, B, C, D, F, G, J, K, M, N, O, P, T, W, X, AC, AD, AF, AG

```js
// On a supported test page
const observe = () => ({missing:!("hrefTranslate" in HTMLAnchorElement.prototype)});
const check = ({missing}) => missing;
check({"missing": true}); // true
check({"missing": false}); // false
```

## Check 127

**Classic fixed viewport size** · `viewport` · Unconfirmed · Lab only

An old default is also a perfectly legitimate small window. Keep this as a negative control.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

Broader input group — Window geometry. Documented in 5 vendors. This count is excluded from the technique rank.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// On a supported test page
const observe = () => ({width:innerWidth,height:innerHeight});
const check = ({width, height}) => width === 800 && height === 600;
check({"width": 800, "height": 600}); // true
check({"width": 1024, "height": 768}); // false
```

## Check 128

**Color depth disagrees with pixel depth** · `color` · Unconfirmed · Lab only

Old drivers and virtual displays can differ. Report a hardware observation only.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// On a supported test page
const observe = () => ({color:screen.colorDepth, pixel:screen.pixelDepth});
const check = ({color, pixel}) => color !== pixel;
check({"color": 24, "pixel": 32}); // true
check({"color": 24, "pixel": 24}); // false
```

## Check 129

**Conflicting color preferences** · `contrast` · Unconfirmed · Lab only

A collector self-check. Re-read after a theme change. Never infer automation from a theme choice.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().contrast ?? null;
const check = ({light, dark}) => light && dark;
check({"light": true, "dark": true}); // true
check({"light": true, "dark": false}); // false
```

## Check 130

**Conflicting primary pointer declarations** · `pointer` · Unconfirmed · Lab only

The same primary pointer cannot be both coarse and fine in a stable snapshot. Exclude input changes.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().pointer ?? null;
const check = ({touchOnly, fine}) => touchOnly && fine;
check({"touchOnly": true, "fine": true}); // true
check({"touchOnly": true, "fine": false}); // false
```

## Check 131

**PDF support with no exposed plugins** · `pdf` · Unconfirmed · Lab only

Modern privacy settings can limit plugin visibility. Report only the combination.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

Broader input group — PDF capability. Documented in 2 vendors. This count is excluded from the technique rank.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// On a supported test page
const observe = () => ({enabled:navigator.pdfViewerEnabled, plugins:navigator.plugins.length});
const check = ({enabled, plugins}) => enabled && plugins === 0;
check({"enabled": true, "plugins": 0}); // true
check({"enabled": true, "plugins": 5}); // false
```

## Check 132

**Test doubles left on the page** · `mock` · Unconfirmed · Lab only

An old framework helper can leak into ordinary app tests. Names change across versions.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// On a supported test page
const observe = () => ({present:Object.hasOwn(window, "generateFunctionMocks")});
const check = ({present}) => present;
check({"present": true}); // true
check({"present": false}); // false
```

## Check 133

**Tiny nonzero pixel ratio offset** · `pixelratio` · Unconfirmed · Lab only

An observed near-integer quirk. Test fractional scaling and zoom before drawing conclusions.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// On a supported test page
const observe = () => ({delta:Math.abs(devicePixelRatio - Math.round(devicePixelRatio))});
const check = ({delta}) => delta > 0 && delta < 0.000001;
check({"delta": 1e-08}); // true
check({"delta": 0.25}); // false
```

## Check 134

**Two deliberately different regions look identical** · `solid` · Unconfirmed · Lab only

A failed paint, blocked readback or uniform replacement can explain this. Validate the reference scene.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().solid ?? null;
const check = ({same}) => same;
check({"same": true}); // true
check({"same": false}); // false
```

## Check 135

**Unexpected accessor or setter** · `setter` · Unconfirmed · Lab only

Consult the property descriptor only in supported builds. Absence is unknown.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().setter ?? null;
const check = ({unexpected}) => unexpected;
check({"unexpected": true}); // true
check({"unexpected": false}); // false
```

## Check 136

**Zero outer window dimensions** · `zero` · Unconfirmed · Lab only

Hidden windows, setup races and embedded views can have no outer geometry.

Driven runs · 0 hits, 99 misses, 0 missing. Controls · 0 hits, 99 quiet, 0 missing.

Broader input group — Window geometry. Documented in 5 vendors. This count is excluded from the technique rank.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// On a supported test page
const observe = () => ({outerWidth,outerHeight});
const check = ({outerWidth, outerHeight}) => outerWidth === 0 || outerHeight === 0;
check({"outerWidth": 0, "outerHeight": 0}); // true
check({"outerWidth": 1250, "outerHeight": 720}); // false
```

## Check 137

**Notifications start in denied state** · `permission` · Unconfirmed · Lab only

Read the existing state without prompting. Ordinary preferences and managed devices frequently trigger it.

Driven runs · 3 hits, 96 misses, 0 missing. Controls · 3 hits, 96 quiet, 0 missing.

Broader input group — Notification permission. Documented in 2 vendors. This count is excluded from the technique rank.

- **Quiet in both** — A, B, C, D, E, F, G, H, I, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG
- **Both fired** — J

```js
// On a supported test page
const observe = () => ({denied:Notification.permission === "denied"});
const check = ({denied}) => denied;
check({"denied": true}); // true
check({"denied": false}); // false
```

## Check 138

**Page and screen sizes coincide** · `fullscreen` · Unconfirmed · Lab only

A kiosk, full-screen view or tablet can match exactly. Count one geometry family.

Driven runs · 4 hits, 95 misses, 0 missing. Controls · 3 hits, 96 quiet, 0 missing.

Broader input group — Window geometry. Documented in 5 vendors. This count is excluded from the technique rank.

- **Quiet in both** — A, C, D, E, F, G, H, I, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG
- **Both fired** — B
- **Mixed** — J

```js
// On a supported test page
const observe = () => ({both:innerWidth === screen.width && innerHeight === screen.height});
const check = ({both}) => both;
check({"both": true}); // true
check({"both": false}); // false
```

## Check 139

**Software renderer reported** · `gpu` · Unconfirmed · Lab only

Remote desktops, driver crashes and virtual displays frequently use software rendering.

Driven runs · 27 hits, 63 misses, 9 missing. Controls · 27 hits, 63 quiet, 9 missing.

- **Quiet in both** — B, E, F, H, I, K, L, O, Q, R, S, T, U, V, Y, Z, AA, AB, AC, AE, AG
- **Both fired** — C, D, M, N, P, W, X, AD, AF
- **Incomplete** — A, G, J

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().gpu ?? null;
const check = ({software}) => software;
check({"software": true}); // true
check({"software": false}); // false
```

## Check 140

**A storage operation stalls** · `storageTimeout` · Unconfirmed · Lab only

Use a short deadline and continue without the result. A busy disk is a normal explanation.

Example inputs only. No measured browser result.

```js
const check = ({deadlineMs, waitedMs}) => waitedMs >= deadlineMs;
check({"deadlineMs": 500, "waitedMs": 510}); // true
check({"deadlineMs": 500, "waitedMs": 80}); // false
```

## Check 141

**A transient click marker appears** · `overlay` · Unconfirmed · Lab only

Use a controlled fixture to distinguish a testing overlay from application UI. Exclude ordinary cursor effects.

Example inputs only. No measured browser result.

```js
const check = ({nearClick, knownUI}) => nearClick && !knownUI;
check({"nearClick": true, "knownUI": false}); // true
check({"nearClick": false, "knownUI": false}); // false
```

## Check 142

**All three press intervals under five milliseconds** · `hold` · Unconfirmed · Lab only

A timing hint from a quiet fixture. Slow handlers or timer rounding invalidate the comparison.

Driven interactions only. Triggered 66, quiet 27, missing 6. No matching human input control.

- **Incomplete** — A, AF
- **Triggered** — B, E, F, H, I, J, K, L, O, Q, R, S, T, U, V, Y, Z, AA, AB, AC, AE, AG
- **Quiet** — C, D, G, M, N, P, W, X, AD

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().hold ?? null;
const check = ({longest}) => longest < 5;
check({"longest": 3}); // true
check({"longest": 170}); // false
```

## Check 143

**Approximate device class changes unusually fast** · `fuzzy` · Unconfirmed · Lab only

Treat similarity as a relationship hint. Major version changes and shared hardware cause collisions.

Example inputs only. No measured browser result.

```js
const check = ({similarity, threshold}) => similarity < threshold;
check({"similarity": 0.2, "threshold": 0.5}); // true
check({"similarity": 0.9, "threshold": 0.5}); // false
```

## Check 144

**At most one move per activation** · `travel` · Unconfirmed · Lab only

Repeated clicks on the same button need no travel. Interpret only for distinct eligible targets.

Driven interactions only. Triggered 93, quiet 0, missing 6. No matching human input control.

Broader input group — Movement events. Documented in 2 vendors. This count is excluded from the technique rank.

- **Incomplete** — A, AF
- **Triggered** — B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().travel ?? null;
const check = ({max}) => max <= 1;
check({"max": 1}); // true
check({"max": 17}); // false
```

## Check 145

**Authenticator capability unavailable** · `authenticator` · Unconfirmed · Lab only

Capability varies by policy, hardware and security context. An unavailable authenticator is not fraud.

Example inputs only. No measured browser result.

```js
const check = ({supported}) => !supported;
check({"supported": false}); // true
check({"supported": true}); // false
```

## Check 146

**Automation command hook received a canary** · `command` · Unconfirmed · Lab only

Use an isolated listener fixture to separate registration from natural evidence.

Example inputs only. No measured browser result.

Broader input group — Legacy command event listeners. Documented in 2 vendors. This count is excluded from the technique rank.

```js
const check = ({naturallySeen, injected}) => !injected && naturallySeen > 0;
check({"naturallySeen": 1, "injected": false}); // true
check({"naturallySeen": 0, "injected": true}); // false
```

## Check 147

**Available voices conflict with the locale** · `voiceLocale` · Unconfirmed · Lab only

Optional language packs vary. Do not log named voices or infer nationality.

Example inputs only. No measured browser result.

```js
const check = ({knownLocale, matched}) => knownLocale && !matched;
check({"knownLocale": true, "matched": false}); // true
check({"knownLocale": true, "matched": true}); // false
```

## Check 148

**Back navigation misses the page cache** · `cache` · Unconfirmed · Lab only

Navigation listeners, background eviction and memory pressure explain many misses.

Example inputs only. No measured browser result.

```js
const check = ({eligible, restored}) => eligible && !restored;
check({"eligible": true, "restored": false}); // true
check({"eligible": true, "restored": true}); // false
```

## Check 149

**CSS feature statement disagrees with computed behavior** · `css` · Unconfirmed · Lab only

Compare supported syntax with a harmless actual calculation. Account for prefixed support.

Example inputs only. No measured browser result.

Broader input group — CSS feature behavior. Documented in 1 vendor. This count is excluded from the technique rank.

```js
const check = ({claimsSupport, applied}) => claimsSupport && !applied;
check({"claimsSupport": true, "applied": false}); // true
check({"claimsSupport": true, "applied": true}); // false
```

## Check 150

**Clock wrapper activity exceeds a calibrated range** · `timingCalls` · Unconfirmed · Lab only

Use test instrumentation only. Performance monitoring tools create additional calls.

Example inputs only. No measured browser result.

Broader input group — Timer instrumentation. Documented in 1 vendor. This count is excluded from the technique rank.

```js
const check = ({observed, upper}) => observed > upper;
check({"observed": 12, "upper": 6}); // true
check({"observed": 2, "upper": 6}); // false
```

## Check 151

**Console inspection touches a getter** · `console` · Unconfirmed · Lab only

Inspect only disposable test objects. Open developer tools and logging extensions change object previews.

Example inputs only. No measured browser result.

```js
const check = ({reads}) => reads > 0;
check({"reads": 1}); // true
check({"reads": 0}); // false
```

## Check 152

**Console serialization timing ratio climbs** · `consoleRatio` · Unconfirmed · Lab only

Use a matched small object, never user content. Skip when timer resolution is poor.

Example inputs only. No measured browser result.

```js
const check = ({heavy, small, limit}) => small > 0 && heavy / small > limit;
check({"heavy": 8, "small": 2, "limit": 3}); // true
check({"heavy": 3, "small": 2, "limit": 3}); // false
```

## Check 153

**Device shape contradicts a phone claim** · `system` · Unconfirmed · Lab only

Use several feature groups. Test desktop modes, tablets and connected peripherals.

Example inputs only. No measured browser result.

```js
const check = ({phone, desktopOnly}) => phone && desktopOnly >= 2;
check({"phone": true, "desktopOnly": 3}); // true
check({"phone": true, "desktopOnly": 0}); // false
```

## Check 154

**Eligible prerender did not activate** · `prerender` · Unconfirmed · Lab only

Use private test navigation only. Battery, data-saving policies and memory pressure can cancel work.

Example inputs only. No measured browser result.

```js
const check = ({eligible, activated}) => eligible && !activated;
check({"eligible": true, "activated": false}); // true
check({"eligible": true, "activated": true}); // false
```

## Check 155

**Empty browser plugin list** · `plugin` · Unconfirmed · Lab only

Many real browsers report zero. A useful negative control.

Example inputs only. No measured browser result.

```js
const check = ({plugins}) => plugins === 0;
check({"plugins": 0}); // true
check({"plugins": 3}); // false
```

## Check 156

**Enumeration order differs for the same keys** · `order` · Unconfirmed · Lab only

Use a fixed reference subset. Same engine and build only. Dynamic application globals invalidate the comparison.

Example inputs only. No measured browser result.

Broader input group — Property enumeration. Documented in 1 vendor. This count is excluded from the technique rank.

```js
const check = ({keysEqual, ordered}) => keysEqual && !ordered;
check({"keysEqual": true, "ordered": false}); // true
check({"keysEqual": true, "ordered": true}); // false
```

## Check 157

**Expected platform hints absent from a request** · `headersOnly` · Unconfirmed · Lab only

Require a supported version, secure context and a request eligible to send hints. Unknown coverage is common.

Example inputs only. No measured browser result.

```js
const check = ({eligible, present}) => eligible && !present;
check({"eligible": true, "present": false}); // true
check({"eligible": true, "present": true}); // false
```

## Check 158

**Expected wide color support missing** · `gamut` · Unconfirmed · Lab only

Only valid against a known display class. External monitors and color management can change the result.

Example inputs only. No measured browser result.

```js
const check = ({expected, observed}) => expected && !observed;
check({"expected": true, "observed": false}); // true
check({"expected": true, "observed": true}); // false
```

## Check 159

**Experimental graphics interfaces exposed** · `gpuFlag` · Unconfirmed · Lab only

Test-build and developer options commonly enable experimental interfaces.

Example inputs only. No measured browser result.

```js
const check = ({unexpected}) => unexpected;
check({"unexpected": true}); // true
check({"unexpected": false}); // false
```

## Check 160

**Extended hold has no movement** · `holdPath` · Unconfirmed · Lab only

Touch users often hold still. Treat this as interaction context, never a standalone challenge verdict.

Example inputs only. No measured browser result.

```js
const check = ({duration, moves}) => duration > 800 && moves === 0;
check({"duration": 900, "moves": 0}); // true
check({"duration": 900, "moves": 15}); // false
```

## Check 161

**First movement has identical page and screen coordinates** · `direct` · Unconfirmed · Lab only

Use only when the window offset makes equality unexpected. Full screen is an obvious exception.

Example inputs only. No measured browser result.

```js
const check = ({offsetKnown, dx, dy}) => offsetKnown && dx === 0 && dy === 0;
check({"offsetKnown": true, "dx": 0, "dy": 0}); // true
check({"offsetKnown": true, "dx": 100, "dy": 55}); // false
```

## Check 162

**First navigation provenance is unusual** · `navigation` · Unconfirmed · Lab only

Distinguish referred visits from direct visits. Missing referrer data is normal.

Example inputs only. No measured browser result.

```js
const check = ({claimedDirect, fetchSite}) => claimedDirect && fetchSite === 'cross-site';
check({"claimedDirect": true, "fetchSite": "cross-site"}); // true
check({"claimedDirect": true, "fetchSite": "none"}); // false
```

## Check 163

**Font measurements conflict with the operating system** · `font` · Unconfirmed · Lab only

Use broad compatibility classes only. Installed fonts and privacy settings vary.

Example inputs only. No measured browser result.

```js
const check = ({compatible}) => !compatible;
check({"compatible": false}); // true
check({"compatible": true}); // false
```

## Check 164

**Frame creation is expensive relative to a local control** · `frameRatio` · Unconfirmed · Lab only

Measure bounded pairs in an isolated test page. Exclude timer clamping and long tasks.

Example inputs only. No measured browser result.

```js
const check = ({frame, control}) => control > 0 && frame > 5 * control;
check({"frame": 20, "control": 2}); // true
check({"frame": 3, "control": 2}); // false
```

## Check 165

**Handshake time is high relative to network latency** · `ratio` · Unconfirmed · Lab only

Compare only matched paths and protocols with a positive baseline. Congestion and slow devices matter.

Example inputs only. No measured browser result.

```js
const check = ({handshake, rtt, budget}) => rtt > 0 && handshake / rtt > budget;
check({"handshake": 200, "rtt": 25, "budget": 5}); // true
check({"handshake": 60, "rtt": 25, "budget": 5}); // false
```

## Check 166

**Inter-key intervals cluster tightly** · `cadence` · Unconfirmed · Lab only

Compare coarse timing bins only. Input methods, autorepeat and buffered delivery can create bursts.

Example inputs only. No measured browser result.

```js
const check = ({events, occupiedBins}) => events >= 10 && occupiedBins === 1;
check({"events": 12, "occupiedBins": 1}); // true
check({"events": 12, "occupiedBins": 5}); // false
```

## Check 167

**Keyboard activation arrives untrusted** · `keyboard` · Unconfirmed · Lab only

Measure activation separately from typing. A driver can generate a browser-trusted activation.

Driven interactions only. Triggered 0, quiet 99, missing 0. No matching human input control.

Broader input group — Event trust. Documented in 9 vendors. This count is excluded from the technique rank.

- **Quiet** — A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AF, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().keyboard ?? null;
const check = ({trusted}) => !trusted;
check({"trusted": false}); // true
check({"trusted": true}); // false
```

## Check 168

**Keypress without a matching keydown** · `keypress` · Unconfirmed · Lab only

Match one focused editing interval. Legacy keypress delivery varies by browser.

Example inputs only. No measured browser result.

```js
const check = ({press, down}) => press > 0 && down === 0;
check({"press": 1, "down": 0}); // true
check({"press": 1, "down": 1}); // false
```

## Check 169

**Known host theme differs from page preference** · `dark` · Unconfirmed · Lab only

For a controlled lab machine only. Per-site preferences are normal.

Example inputs only. No measured browser result.

```js
const check = ({expected, observed}) => expected !== observed;
check({"expected": "dark", "observed": "light"}); // true
check({"expected": "dark", "observed": "dark"}); // false
```

## Check 170

**Known hosting network is present** · `infraagent` · Unconfirmed · Lab only

Hosting can be legitimate. Use existing provider classification with a documented expiry date.

Example inputs only. No measured browser result.

```js
const check = ({hosting, current}) => current && hosting;
check({"hosting": true, "current": true}); // true
check({"hosting": false, "current": true}); // false
```

## Check 171

**Location permission already granted** · `location` · Unconfirmed · Lab only

Only inspect existing state when justified. Never ask for permission for bot detection.

Example inputs only. No measured browser result.

```js
const check = ({firstPartyFresh, state}) => firstPartyFresh && state === 'granted';
check({"firstPartyFresh": true, "state": "granted"}); // true
check({"firstPartyFresh": true, "state": "prompt"}); // false
```

## Check 172

**Media device count is atypical** · `devices` · Unconfirmed · Lab only

Use only counts already available with permission. A real phone and a desktop can have identical counts.

Example inputs only. No measured browser result.

```js
const check = ({unusual}) => unusual;
check({"unusual": true}); // true
check({"unusual": false}); // false
```

## Check 173

**Memory falls outside the build's documented buckets** · `memory` · Unconfirmed · Lab only

Check only when the API is supported. Values are deliberately coarse.

Example inputs only. No measured browser result.

```js
const check = ({inBuckets}) => !inBuckets;
check({"inBuckets": false}); // true
check({"inBuckets": true}); // false
```

## Check 174

**Mouse downs all have zero pressure** · `pressure` · Unconfirmed · Lab only

Use eligible mouse downs only. Exclude touch and pen. Check platform and accessibility controls.

Driven interactions only. Triggered 6, quiet 87, missing 6. No matching human input control.

- **Incomplete** — A, AF
- **Triggered** — L, V
- **Quiet** — B, C, D, E, F, G, H, I, J, K, M, N, O, P, Q, R, S, T, U, W, X, Y, Z, AA, AB, AC, AD, AE, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().pressure ?? null;
const check = ({allZero}) => allZero;
check({"allZero": true}); // true
check({"allZero": false}); // false
```

## Check 175

**Network hint conflicts with observed path** · `netclaim` · Unconfirmed · Lab only

Application latency and client estimates measure different things. Require stable path and matched calibration.

Example inputs only. No measured browser result.

```js
const check = ({samePath, outsideRange}) => samePath && outsideRange;
check({"samePath": true, "outsideRange": true}); // true
check({"samePath": true, "outsideRange": false}); // false
```

## Check 176

**No coalesced movement samples** · `coalesced` · Unconfirmed · Lab only

No samples may mean no movement, no coalescing or an unsupported API. Treat silence as inconclusive.

Driven interactions only. Triggered 0, quiet 93, missing 6. No matching human input control.

Broader input group — Coalesced events. Documented in 3 vendors. This count is excluded from the technique rank.

- **Incomplete** — A, AF
- **Quiet** — B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().coalesced ?? null;
const check = ({empty}) => empty;
check({"empty": true}); // true
check({"empty": false}); // false
```

## Check 177

**No connection candidates were observed** · `ice` · Unconfirmed · Lab only

A failed or restricted connection probe is a coverage gap. Do not initiate extra connectivity for this example.

Example inputs only. No measured browser result.

```js
const check = ({completed, candidates}) => completed && candidates === 0;
check({"completed": true, "candidates": 0}); // true
check({"completed": true, "candidates": 2}); // false
```

## Check 178

**No default voices loaded** · `voices` · Unconfirmed · Lab only

Wait for readiness. Language packs and stripped operating systems vary.

Example inputs only. No measured browser result.

```js
const check = ({ready, count}) => ready && count === 0;
check({"ready": true, "count": 0}); // true
check({"ready": true, "count": 4}); // false
```

## Check 179

**Observed TCP options conflict with the claimed platform** · `kernel` · Unconfirmed · Lab only

Use existing ingress summaries. Middleboxes, tunnels and OS releases change signatures.

Example inputs only. No measured browser result.

```js
const check = ({matched, intermediary}) => !intermediary && !matched;
check({"matched": false, "intermediary": false}); // true
check({"matched": true, "intermediary": false}); // false
```

## Check 180

**On-device availability method is wrapped** · `modelNative` · Unconfirmed · Lab only

Compare the method shape with a matched control, accounting for application instrumentation.

Example inputs only. No measured browser result.

```js
const check = ({wrapped}) => wrapped;
check({"wrapped": true}); // true
check({"wrapped": false}); // false
```

## Check 181

**On-device model availability is inconsistent** · `model` · Unconfirmed · Lab only

Disk space, feature rollout, managed policy and language support all affect this. Never download a model for a probe.

Example inputs only. No measured browser result.

```js
const check = ({eligible, state}) => eligible && state === 'unavailable';
check({"eligible": true, "state": "unavailable"}); // true
check({"eligible": true, "state": "available"}); // false
```

## Check 182

**Orientation disagrees with stable screen bounds** · `orientation` · Unconfirmed · Lab only

Check screen orientation after resize settles. Window size and screen size can differ.

Example inputs only. No measured browser result.

```js
const check = ({portrait, width, height}) => portrait && width > height;
check({"portrait": true, "width": 900, "height": 400}); // true
check({"portrait": true, "width": 400, "height": 900}); // false
```

## Check 183

**Origin isolation differs from the lab baseline** · `isolation` · Unconfirmed · Lab only

Use an existing controlled origin pair and engine-specific expectations. No cross-origin inspection.

Example inputs only. No measured browser result.

```js
const check = ({expected, isolated}) => expected !== isolated;
check({"expected": true, "isolated": false}); // true
check({"expected": true, "isolated": true}); // false
```

## Check 184

**Payment interface absent for an expected platform** · `payment` · Unconfirmed · Lab only

Eligibility depends on embedding, region and user settings. Skip a blocked frame.

Example inputs only. No measured browser result.

```js
const check = ({eligible, available}) => eligible && !available;
check({"eligible": true, "available": false}); // true
check({"eligible": true, "available": true}); // false
```

## Check 185

**Plugin and MIME type counts tell different stories** · `mime` · Unconfirmed · Lab only

Test both APIs on a supported platform. Privacy mode often changes visibility.

Example inputs only. No measured browser result.

```js
const check = ({plugins, types}) => plugins === 0 && types > 0;
check({"plugins": 0, "types": 2}); // true
check({"plugins": 2, "types": 2}); // false
```

## Check 186

**Pointer tilt exceeds its expected range** · `tilt` · Unconfirmed · Lab only

Check stylus events only and allow missing data. This is an input sanity check.

Example inputs only. No measured browser result.

```js
const check = ({tilt}) => Math.abs(tilt) > 90;
check({"tilt": 109}); // true
check({"tilt": 10}); // false
```

## Check 187

**Protected media support outside a known baseline** · `drm` · Unconfirmed · Lab only

Reuse already available capability state only. Do not request licenses or prompt a user.

Example inputs only. No measured browser result.

Broader input group — Protected media support. Documented in 1 vendor. This count is excluded from the technique rank.

```js
const check = ({expected, present}) => expected && !present;
check({"expected": true, "present": false}); // true
check({"expected": true, "present": true}); // false
```

## Check 188

**Repeated graphics buffer read is unstable** · `webglRead` · Unconfirmed · Lab only

Freeze drawing, wait for completion and compare two reads of the same buffer.

Example inputs only. No measured browser result.

```js
const check = ({different}) => different;
check({"different": true}); // true
check({"different": false}); // false
```

## Check 189

**Repeated offline audio output differs** · `audio` · Unconfirmed · Lab only

Check repeat stability in an isolated fixture. Retain neither samples nor a persistent audio signature.

Example inputs only. No measured browser result.

```js
const check = ({stable}) => !stable;
check({"stable": false}); // true
check({"stable": true}); // false
```

## Check 190

**Reported time zone differs from coarse network region** · `tzgeo` · Unconfirmed · Lab only

Travel, border regions, relays and enterprise exits are frequent. Never infer intent or location from one discrepancy.

Example inputs only. No measured browser result.

```js
const check = ({fitsRegion}) => !fitsRegion;
check({"fitsRegion": false}); // true
check({"fitsRegion": true}); // false
```

## Check 191

**Request and runtime language lists do not intersect** · `locale` · Unconfirmed · Lab only

Compare broad subtags. Translation settings and header reduction matter.

Example inputs only. No measured browser result.

```js
const check = ({common}) => common === 0;
check({"common": 0}); // true
check({"common": 1}); // false
```

## Check 192

**Same phase times repeat across operations** · `repeatTime` · Unconfirmed · Lab only

Require matched route and input class. Redirects and caching can create identical times.

Example inputs only. No measured browser result.

```js
const check = ({journeys, distinctBins}) => journeys >= 6 && distinctBins === 1;
check({"journeys": 8, "distinctBins": 1}); // true
check({"journeys": 8, "distinctBins": 4}); // false
```

## Check 193

**Sampling overlapped a long task** · `lag` · Unconfirmed · Lab only

Invalidate timing samples instead of scoring a slow user.

Example inputs only. No measured browser result.

```js
const check = ({longTasks}) => longTasks > 0;
check({"longTasks": 1}); // true
check({"longTasks": 0}); // false
```

## Check 194

**Scroll and wheel counters diverge** · `scroll` · Unconfirmed · Lab only

Scrolling may be keyboard, touch or script driven. Exclude scroll restoration and browser navigation.

Example inputs only. No measured browser result.

```js
const check = ({wheel, scrolled}) => scrolled && wheel === 0;
check({"wheel": 0, "scrolled": true}); // true
check({"wheel": 3, "scrolled": true}); // false
```

## Check 195

**Shader precision conflicts with graphics class** · `shader` · Unconfirmed · Lab only

Require a supported drawing context and several hardware controls.

Example inputs only. No measured browser result.

Broader input group — Shader precision. Documented in 1 vendor. This count is excluded from the technique rank.

```js
const check = ({profileMatch}) => !profileMatch;
check({"profileMatch": false}); // true
check({"profileMatch": true}); // false
```

## Check 196

**Shadow tree and ordinary tree work diverge** · `shadowCost` · Unconfirmed · Lab only

Bound the sample and compare with site scripts disabled in a fixture. An observer may cause the difference.

Example inputs only. No measured browser result.

```js
const check = ({ratio, calibrated}) => ratio > calibrated;
check({"ratio": 7, "calibrated": 5}); // true
check({"ratio": 1, "calibrated": 5}); // false
```

## Check 197

**Small texture limit for the claimed class** · `texture` · Unconfirmed · Lab only

A legacy desktop card can share a mobile limit. Compare against measured hardware.

Example inputs only. No measured browser result.

```js
const check = ({limit, expectedFloor}) => limit < expectedFloor;
check({"limit": 8192, "expectedFloor": 16384}); // true
check({"limit": 16384, "expectedFloor": 16384}); // false
```

## Check 198

**Storage quota falls outside a reference range** · `quota` · Unconfirmed · Lab only

Quota depends on free space, origin state and policy. Never infer private mode from this.

Example inputs only. No measured browser result.

```js
const check = ({bucket, lower}) => bucket < lower;
check({"bucket": 1, "lower": 3}); // true
check({"bucket": 5, "lower": 3}); // false
```

## Check 199

**Straight movement through several controls** · `path` · Unconfirmed · Lab only

Use only aggregate travel and displacement. A mouse shortcut or switch device can jump between controls.

Example inputs only. No measured browser result.

```js
const check = ({path, displacement, samples}) => samples > 5 && path > 0 && displacement / path > 0.995;
check({"path": 100, "displacement": 100, "samples": 8}); // true
check({"path": 180, "displacement": 100, "samples": 8}); // false
```

## Check 200

**Submit precedes field readiness** · `form` · Unconfirmed · Lab only

Check server-issued stage order where possible. Exclude browser restore and saved forms.

Example inputs only. No measured browser result.

```js
const check = ({readyAt, submitAt}) => submitAt < readyAt;
check({"readyAt": 40, "submitAt": 3}); // true
check({"readyAt": 20, "submitAt": 52}); // false
```

## Check 201

**Text metrics shift after fonts are ready** · `text` · Unconfirmed · Lab only

Use fixed test text, a known font and stable scaling. Never collect user-entered strings.

Example inputs only. No measured browser result.

```js
const check = ({ready, shifted}) => ready && shifted;
check({"ready": true, "shifted": true}); // true
check({"ready": true, "shifted": false}); // false
```

## Check 202

**Three clicks near exact target centers** · `center` · Unconfirmed · Lab only

Fixture uses a three percent band around each center. Controls include snapping and assisted activation.

Driven interactions only. Triggered 93, quiet 0, missing 6. No matching human input control.

- **Incomplete** — A, AF
- **Triggered** — B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE, AG

```js
// Use the finish callback from measure.js once after the test
const observe = finish => finish().center ?? null;
const check = ({repeated}) => repeated;
check({"repeated": true}); // true
check({"repeated": false}); // false
```

## Check 203

**Touch claim conflicts with touch capability** · `touch` · Unconfirmed · Lab only

A touch-capable laptop is normal. Look for contradictory combinations rather than touch in isolation.

Example inputs only. No measured browser result.

```js
const check = ({mobileOnly, points}) => mobileOnly && points === 0;
check({"mobileOnly": true, "points": 0}); // true
check({"mobileOnly": true, "points": 5}); // false
```

## Check 204

**Traffic originates from a shared or relayed network** · `networkClass` · Unconfirmed · Lab only

Use a verified network category as context. A shared or privacy relay is not evidence of wrongdoing.

Example inputs only. No measured browser result.

```js
const check = ({category}) => ['relay','gateway'].includes(category);
check({"category": "relay"}); // true
check({"category": "access"}); // false
```

## Check 205

**Two canvas export paths disagree** · `canvasPath` · Unconfirmed · Lab only

Account for color conversion and premultiplication before comparing. Privacy features may affect only an export path.

Example inputs only. No measured browser result.

```js
const check = ({equivalent}) => !equivalent;
check({"equivalent": false}); // true
check({"equivalent": true}); // false
```

## Check 206

**Unexpected names in a small audited namespace** · `names` · Unconfirmed · Lab only

Only compare a fixed list of keys, avoiding contents or a permanent environment hash.

Example inputs only. No measured browser result.

```js
const check = ({unexpected}) => unexpected > 0;
check({"unexpected": 2}); // true
check({"unexpected": 0}); // false
```

## Check 207

**Unexpected protocol upgrade on a browser request** · `upgrade` · Unconfirmed · Lab only

Review cleartext upgrade semantics at your own edge. Skip protocol-translating gateways.

Example inputs only. No measured browser result.

```js
const check = ({browser, h2c}) => browser && h2c;
check({"browser": true, "h2c": true}); // true
check({"browser": true, "h2c": false}); // false
```

## Check 208

**Unusual battery status combination** · `battery` · Unconfirmed · Lab only

Allow mains power and absent batteries. Skip when permission or platform support is missing.

Example inputs only. No measured browser result.

```js
const check = ({charging, onMains}) => onMains && !charging;
check({"charging": false, "onMains": true}); // true
check({"charging": true, "onMains": true}); // false
```

## Check 209

**Visible content differs from a known reference** · `rectangle` · Unconfirmed · Lab only

Exclude zoom, scaling, translations and page transitions. Compare only fixed test content.

Example inputs only. No measured browser result.

```js
const check = ({expected, measured}) => Math.abs(measured - expected) > 0.1;
check({"expected": 50, "measured": 50.25}); // true
check({"expected": 50, "measured": 50}); // false
```

## Check 210

**Window dimensions suggest a docked panel** · `devtoolsSize` · Unconfirmed · Lab only

Sidebars and vertical tabs have the same effect. An intentionally weak baseline.

Example inputs only. No measured browser result.

Broader input group — Window difference. Documented in 1 vendor. This count is excluded from the technique rank.

```js
const check = ({outer, inner}) => outer - inner > 250;
check({"outer": 1300, "inner": 900}); // true
check({"outer": 1300, "inner": 1290}); // false
```

## Check 211

**Worker startup cost is an outlier** · `workerStartup` · Unconfirmed · Lab only

Only compare a stable visible page to a matched local baseline. Scheduling dominates.

Example inputs only. No measured browser result.

```js
const check = ({ms, baseline}) => baseline > 0 && ms > 5 * baseline;
check({"ms": 40, "baseline": 4}); // true
check({"ms": 3, "baseline": 4}); // false
```

## Check 212

**A wrapper depends on a mutable global** · `dependency` · Unconfirmed · Avoid

Use a disposable test realm. Never delete or overwrite live page globals. Compare fixture outcomes.

Example inputs only. No measured browser result.

```js
const check = ({intact, isolated}) => intact !== isolated;
check({"intact": "ok", "isolated": "error"}); // true
check({"intact": "ok", "isolated": "ok"}); // false
```

## Check 213

**Challenge requests motion sensor access** · `motion` · Unconfirmed · Avoid

Permission delegation does not establish that samples were collected. Check whether a non-sensor path exists.

Example inputs only. No measured browser result.

Broader input group — Sensor permission delegation. Documented in 1 vendor. This count is excluded from the technique rank.

```js
const check = ({motionRequired, alternative}) => motionRequired && !alternative;
check({"motionRequired": true, "alternative": false}); // true
check({"motionRequired": false, "alternative": true}); // false
```

## Check 214

**Cleared state restored from another storage area** · `repopulate` · Unconfirmed · Avoid

A privacy regression check. Use disposable test state and honor deletion across stores.

Example inputs only. No measured browser result.

```js
const check = ({cleared, returned}) => cleared && returned;
check({"cleared": true, "returned": true}); // true
check({"cleared": true, "returned": false}); // false
```

## Check 215

**Collector requests high-precision position** · `locationData` · Unconfirmed · Avoid

Do not request precise location just to classify a browser. Audit the required permissions.

Example inputs only. No measured browser result.

```js
const check = ({precise}) => precise;
check({"precise": true}); // true
check({"precise": false}); // false
```

## Check 216

**Collector retains typed or pasted content** · `sensitive` · Unconfirmed · Avoid

Reject content fields at review. Use counts and broad entry modes only.

Example inputs only. No measured browser result.

```js
const check = ({containsText}) => containsText;
check({"containsText": true}); // true
check({"containsText": false}); // false
```

## Check 217

**Extension versions collected** · `extVersion` · Unconfirmed · Avoid

A privacy check on a data schema. Never fetch extension manifests to identify people.

Example inputs only. No measured browser result.

```js
const check = ({versionFields}) => versionFields > 0;
check({"versionFields": 2}); // true
check({"versionFields": 0}); // false
```

## Check 218

**History throttling appears absent** · `history` · Unconfirmed · Avoid

Use stored test results. Never flood history on a visitor page. Treat this as a regression check only.

Example inputs only. No measured browser result.

```js
const check = ({fixtureSubmitted, applied}) => applied === fixtureSubmitted && applied > 0;
check({"fixtureSubmitted": 300, "applied": 300}); // true
check({"fixtureSubmitted": 300, "applied": 190}); // false
```

## Check 219

**Page copy is counted as an agent detector** · `prompt` · Unconfirmed · Avoid

Instructions embedded in a page are not a security boundary. Audit mistaken reliance on them.

Example inputs only. No measured browser result.

```js
const check = ({reliesOnText}) => reliesOnText;
check({"reliesOnText": true}); // true
check({"reliesOnText": false}); // false
```

## Check 220

**Popup allowed without activation** · `popup` · Unconfirmed · Avoid

Check saved fixture observations. Never open unsolicited windows for a probe.

Example inputs only. No measured browser result.

```js
const check = ({activated, opened}) => opened && !activated;
check({"activated": false, "opened": true}); // true
check({"activated": true, "opened": true}); // false
```

## Check 221

**Repeating default media device labels** · `labels` · Unconfirmed · Avoid

Do not inventory labels. Audit whether the implementation records identifying text instead.

Example inputs only. No measured browser result.

```js
const check = ({retainsLabels}) => retainsLabels;
check({"retainsLabels": true}); // true
check({"retainsLabels": false}); // false
```

## Check 222

**Session recorder captures private surfaces** · `replayDom` · Unconfirmed · Avoid

Disable sensitive page replay and verify redaction with a test form. Never store real field contents.

Example inputs only. No measured browser result.

```js
const check = ({capturedSensitive}) => capturedSensitive;
check({"capturedSensitive": true}); // true
check({"capturedSensitive": false}); // false
```

## Check 223

**State spills into an unintended subdomain** · `cookieScope` · Unconfirmed · Avoid

Audit your own cookie scope in a test domain. Do not use a domain ladder to track visitors.

Example inputs only. No measured browser result.

Broader input group — Cookie scope testing. Documented in 1 vendor. This count is excluded from the technique rank.

```js
const check = ({expectedHostOnly, siblingReadable}) => expectedHostOnly && siblingReadable;
check({"expectedHostOnly": true, "siblingReadable": true}); // true
check({"expectedHostOnly": true, "siblingReadable": false}); // false
```
