// Use an isolated, disposable page with one button. No network requests.
async function measure(button, markers = {}) {
  const report = {};
  const read = (key, fn) => {
    try { report[key] = fn(); } catch { report[key] = null; }
  };
  const n = navigator;
  const deadline = task => Promise.race([task, new Promise(resolve => setTimeout(resolve, 2400))]);
  const moving = [];
  const clicks = [];
  let downs = [], moves = 0;
  button.addEventListener("pointermove", e => {
    moves++;
    if (e.getCoalescedEvents) moving.push(...e.getCoalescedEvents());
  });
  button.addEventListener("pointerdown", e => {
    if (e.pointerType === "mouse") downs.push({time:e.timeStamp, pressure:e.pressure});
  });
  button.addEventListener("click", e => {
    const r = button.getBoundingClientRect();
    clicks.push({trusted:e.isTrusted, moves, pointer:e.detail > 0,
      elapsed:downs.length ? e.timeStamp - downs.at(-1).time : null,
      center:Math.abs(e.clientX - r.left - r.width/2) <= .03*r.width &&
             Math.abs(e.clientY - r.top - r.height/2) <= .03*r.height,
      inside:e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom});
    moves = 0;
  });
  // Short public lists. Supply your own local fixture markers for compatibility tests.
  const legacy = markers.events ?? ["driver-evaluate", "webdriver-evaluate", "driver-command", "webdriverCommand"];
  if (new Set(legacy).size !== 4 || legacy.length !== 4) throw new Error("Expected four distinct test event names");
  const globals = markers.globals ?? /^(cdc_|__webdriver|__pw_|callPhantom|phantom$|_phantom$)/i;
  const attributes = markers.attributes ?? ["webdriver", "driver"];
  const events = new Set();
  for (const type of legacy) addEventListener(type, () => events.add(type), true);

  read("driver", () => ({declared:n.webdriver}));
  read("headless", () => ({marked:/headless/i.test(n.userAgent)}));
  read("globals", () => ({present:Object.getOwnPropertyNames(window).some(k => globals.test(k))}));
  read("attributes", () => ({marker:attributes.some(k => document.documentElement.hasAttribute(k))}));
  read("mock", () => ({present:Object.hasOwn(window, "generateFunctionMocks")}));
  read("own", () => ({shadow:["webdriver","languages","hardwareConcurrency","platform","userAgent"].some(k => Object.hasOwn(n,k))}));
  read("setter", () => {
    const d = Object.getOwnPropertyDescriptor(Object.getPrototypeOf(n),"webdriver");
    return d ? {unexpected:typeof d.get !== "function" || !!d.set} : null;
  });
  read("receiver", () => {
    const get = Object.getOwnPropertyDescriptor(Object.getPrototypeOf(n),"platform").get;
    try { get.call({}); return {accepted:true}; } catch { return {accepted:false}; }
  });
  read("wrap", () => ({wrapper:!Function.prototype.toString.call(document.createElement).includes("[native code]")}));
  read("trace", () => ({getter:!!Object.getOwnPropertyDescriptor(Error, "prepareStackTrace")?.get}));
  read("pdf", () => ({enabled:n.pdfViewerEnabled, plugins:n.plugins.length}));
  read("lang", () => ({same:n.languages.length ? n.languages[0] === n.language : null}));
  read("hints", () => ({empty:n.userAgentData.brands.length === 0}));
  read("permission", () => ({denied:Notification.permission === "denied"}));
  try {
    const p = await deadline(n.permissions.query({name:"notifications"}));
    if (p) read("permstate", () => ({state:p.state}));
  } catch { /* no comparable permission */ }
  read("zero", () => ({outerWidth,outerHeight}));
  read("outer", () => ({x:innerWidth-outerWidth,y:innerHeight-outerHeight}));
  read("viewport", () => ({width:innerWidth,height:innerHeight}));
  read("fullscreen", () => ({both:innerWidth === screen.width && innerHeight === screen.height}));
  read("available", () => ({x:screen.availWidth-screen.width,y:screen.availHeight-screen.height}));
  read("pixelratio", () => ({delta:Math.abs(devicePixelRatio - Math.round(devicePixelRatio))}));
  read("pointer", () => ({touchOnly:n.maxTouchPoints>0 && matchMedia("(pointer: coarse)").matches,
                            fine:matchMedia("(pointer: fine)").matches}));
  read("color", () => ({color:screen.colorDepth, pixel:screen.pixelDepth}));
  read("contrast", () => ({light:matchMedia("(prefers-color-scheme:light)").matches,
                             dark:matchMedia("(prefers-color-scheme:dark)").matches}));
  read("geometry", () => {
    const el = document.createElement("div");
    el.style.cssText = "position:fixed;top:20.25px;left:10.5px;width:100px;height:32px";
    document.body.append(el);
    try { return {error:Math.abs(el.getBoundingClientRect().y-20.25)}; }
    finally { el.remove(); }
  });
  read("translate", () => ({missing:!("hrefTranslate" in HTMLAnchorElement.prototype)}));
  read("transform", () => ({present:typeof XSLTProcessor !== "undefined"}));
  read("gpu", () => {
    const gl = document.createElement("canvas").getContext("webgl");
    const ext = gl.getExtension("WEBGL_debug_renderer_info");
    return ext ? {software:/swiftshader|llvmpipe|softpipe|software rasterizer/i.test(gl.getParameter(ext.UNMASKED_RENDERER_WEBGL))} : null;
  });
  function draw() {
    const c = document.createElement("canvas");
    c.width=64; c.height=36;
    const g=c.getContext("2d");
    g.fillStyle="#287899"; g.fillRect(0,0,64,36);
    g.fillStyle="#f68"; g.beginPath(); g.arc(25,14,9,0,2*Math.PI); g.fill();
    return () => g.getImageData(0,0,64,36).data;
  }
  try {
    const a=draw(), first=a(), again=a(), fresh=draw()();
    const differs = b => first.some((v,i) => v !== b[i]);
    report.readback = {different:differs(again)};
    if (!report.readback.different) report.redraw={different:differs(fresh)};
    report.solid={same:first[0]===first[(14*64+25)*4]};
  } catch { /* unavailable canvas */ }
  read("storage", () => {
    const key = "fixture-" + crypto.randomUUID();
    try { sessionStorage.setItem(key,"ok"); return {matches:sessionStorage.getItem(key)==="ok"}; }
    finally { sessionStorage.removeItem(key); }
  });
  read("media", () => {
    let tripped=false;
    document.createElement("video").canPlayType({trim(){tripped=true;return "";}});
    return {tripped};
  });
  function snapshot(nav, intl) {
    return [nav.userAgent, nav.platform, nav.hardwareConcurrency, nav.deviceMemory,
            nav.languages?.join(","), intl.DateTimeFormat().resolvedOptions().timeZone];
  }
  const page=snapshot(n,Intl);
  function compare(source, values) {
    if (!values) return;
    ["ua","platform","cpu","memory","languages","zone"].forEach((key,i) => {
      if (page[i] != null && values[i] != null) report[source+"_"+key] = {same:page[i]===values[i]};
    });
  }
  const frame=document.createElement("iframe");
  frame.hidden=true;
  document.body.append(frame);
  try {
    const other=frame.contentWindow;
    compare("frame",snapshot(other.navigator,other.Intl));
    read("bridge",()=>({same:other===Reflect.get(frame,"contentWindow")}));
  } finally {frame.remove();}
  let worker, url;
  try {
    url=URL.createObjectURL(new Blob(["postMessage(("+snapshot.toString()+")(navigator,Intl))"],{type:"text/javascript"}));
    worker=new Worker(url);
    compare("worker",await deadline(new Promise(resolve=>{
      worker.onmessage=e=>resolve(e.data);
      worker.onerror=()=>resolve(null);
    })));
  } catch { /* worker unavailable */ }
  finally {worker?.terminate(); if(url) URL.revokeObjectURL(url);}
  return function finish() {
    report.listeners={count:events.size};
    const pointer=clicks.filter(c=>c.pointer);
    if (pointer.length >= 3 && downs.length >= 3) {
      report.pressure={allZero:downs.every(d=>d.pressure===0)};
      report.click={trusted:pointer.every(c=>c.trusted)};
      report.center={repeated:pointer.every(c=>c.center)};
      report.travel={max:Math.max(...pointer.map(c=>c.moves))};
      report.offtarget={outside:pointer.some(c=>!c.inside)};
      report.hold={longest:Math.max(...pointer.map(c=>c.elapsed))};
      report.coalesced={empty:moving.length===0};
    }
    if (clicks.length>pointer.length) report.keyboard={trusted:clicks.at(-1).trusted};
    // Exercise each sensor after taking the natural sample.
    button.click();
    report.script={trusted:clicks.at(-1).trusted};
    events.clear();
    for (const type of legacy) document.dispatchEvent(new Event(type,{bubbles:true}));
    report.listenerControl={count:events.size};
    return report;
  };
}
