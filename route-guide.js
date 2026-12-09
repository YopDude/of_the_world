(() => {
  const $ = (s) => document.querySelector(s);
  let data, currentCat, uid = 0;

  const el = (tag, className, text) => {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text != null) node.textContent = text;
    return node;
  };

  // Resolve a "routes" value to an array of category IDs (or null for all routes).
  // The Tips tab is a separate view, not a route category.
  const TIPS_ID = "tips";
  const allTabs = () => [
    ...data.categories,
    ...(data.tips && data.tips.length ? [{ id: TIPS_ID, name: "Tips", short: "Tips" }] : []),
  ];

  const resolveRoutes = (r) => {
    if (r == null) return null;
    if (Array.isArray(r)) return r;
    return (data.routeSets && data.routeSets[r]) || [r];
  };

  // Flatten items visible for one category ID; nested blocks intersect route lists.
  function flattenRoute(items, catId, inherited) {
    const out = [];
    for (const item of items) {
      const own = resolveRoutes(item.routes);
      const allowed = own && inherited
        ? own.filter((id) => inherited.includes(id))
        : (own || inherited);
      if (allowed && !allowed.includes(catId)) continue;

      if (item.type === "block") {
        out.push(...flattenRoute(item.items || [], catId, allowed));
      } else {
        out.push(item);
      }
    }
    return out;
  }

  function createNoteUI(item) {
    const id = "note" + (++uid);
    const btn = el("button", "info", "i");
    const panel = el("div", "note");

    btn.type = "button";
    btn.setAttribute("aria-controls", id);
    btn.setAttribute("aria-expanded", "false");
    btn.setAttribute("aria-label", "Show note");
    btn.title = item.notes.join(" ");

    panel.id = id;
    panel.hidden = true;
    if (item.notes.length > 1) {
      const ul = el("ul");
      item.notes.forEach((n) => ul.append(el("li", null, n)));
      panel.append(ul);
    } else {
      panel.textContent = item.notes[0];
    }

    btn.onclick = () => {
      panel.hidden = !panel.hidden;
      btn.setAttribute("aria-expanded", String(!panel.hidden));
    };
    return [btn, panel];
  }

function createStepLi(item) {
  const li = el("li", "step");
  const body = el("div", "body");

  li.append(el("span", "sq"));

  if (item.tag) body.append(el("span", "tag", item.tag));

  if (item.icon) {
    const img = el("img", "step-ico");
    img.src = item.icon;
    img.alt = "";
    body.append(img);
  }

  body.append(el("span", "txt", item.text));

  if (item.notes && item.notes.length) {
    body.append(...createNoteUI(item));
  }

  li.append(body);
  return li;
}

  function createStrategyLi(item) {
    const li = el("li", "strategy");
    const details = el("details", "strat");
    const ul = el("ul", "tips");

    details.append(el("summary", null, item.title || "Strategy"));
    for (const tip of item.items || []) {
      ul.append(
        tip.type === "heading"
          ? el("li", "heading h" + (tip.level || 2), tip.text)
          : createStepLi(tip)
      );
    }
    details.append(ul);
    li.append(details);
    return li;
  }

  function syncOpenStates() {
    const showNotes = $("#allnotes").checked;
    const openStrat = $("#allstrat").checked;

    document.querySelectorAll(".note").forEach((panel) => {
      panel.hidden = !showNotes;
      const btn = document.querySelector(`[aria-controls="${panel.id}"]`);
      if (btn) btn.setAttribute("aria-expanded", String(showNotes));
    });
    document.querySelectorAll("#route details.strat").forEach((d) => {
      d.open = openStrat;
    });
  }

  function render() {
    const list = $("#route");
    list.textContent = "";
    let splitCount = 0;
    let stepCount = 0;
    let pending = [];

    const addItem = (item) => {
      if (item.type === "heading") {
        list.append(el("li", "heading h" + (item.level || 1), item.text));
      } else if (item.type === "end") {
        list.append(el("li", "end", item.text || "End of run"));
      } else if (item.type === "strategy") {
        list.append(createStrategyLi(item));
      } else {
        stepCount++;
        list.append(createStepLi(item));
      }
    };

    // A milestone ends its segment: render its heading above the steps leading into it.
    const flushSegment = (milestone) => {
      if (milestone) {
        splitCount++;
        const li = el("li", "milestone");
        if (milestone.icon) {
          const img = el("img", "ico");
          img.src = milestone.icon;
          img.alt = "";
          li.append(img);
        }
        li.append(el("span", "n", "Split " + splitCount), el("span", "t", milestone.text));
        if (milestone.notes && milestone.notes.length) {
          li.append(...createNoteUI(milestone));
        }
        list.append(li);
      }
      pending.forEach(addItem);
      pending = [];
    };

    for (const item of flattenRoute(data.route, currentCat.id, null)) {
      if (item.type === "milestone") flushSegment(item);
      else pending.push(item);
    }
    flushSegment(null);

    $("#meta").textContent = `${splitCount} splits, ${stepCount} steps`;
    syncOpenStates();
  }

  function renderTips() {
    const view = $("#tipsView");
    view.textContent = "";
    for (const tip of data.tips || []) {
      const card = el("section", "tip");
      card.append(el("h2", null, tip.title));
      if (tip.text) card.append(el("p", null, tip.text));
      if (tip.items && tip.items.length) {
        const ul = el("ul");
        tip.items.forEach((t) => ul.append(el("li", null, t)));
        card.append(ul);
      }
      view.append(card);
    }
  }

  function selectCategory(id, fromHash) {
    const tabs = allTabs();
    currentCat = tabs.find((c) => c.id === id) || tabs[0];
    const isTips = currentCat.id === TIPS_ID;
    $("#tipsView").hidden = !isTips;
    $("#routeView").hidden = isTips;
    document.querySelectorAll(".tab").forEach((btn) => {
      const selected = btn.dataset.id === currentCat.id;
      btn.setAttribute("aria-selected", selected);
      btn.tabIndex = selected ? 0 : -1;
    });
    $("main").setAttribute("aria-labelledby", "t-" + currentCat.id);
    if (isTips) {
      renderTips();
    } else {
      $("#summary").textContent = currentCat.summary || "";
      $("#summary").hidden = !currentCat.summary;
      $("#xsum").textContent = "Export splits for " + currentCat.name;
      render();
    }

    if (!fromHash) {
      try {
        history.replaceState(null, "", "#" + currentCat.id);
      } catch (_) {
        location.hash = currentCat.id;
      }
    }
  }

  function start(loadedData) {
    data = loadedData;
    $("#game").textContent = data.game || "Route";
    $("#sub").textContent = data.title || "";
    document.title = [data.game, data.title].filter(Boolean).join(" - ") || "Route";

    const nav = $("#tabs");
    nav.textContent = "";
    allTabs().forEach((cat) => {
      const btn = el("button", "tab px");
      btn.type = "button";
      btn.id = "t-" + cat.id;
      btn.dataset.id = cat.id;
      btn.setAttribute("role", "tab");
      btn.setAttribute("aria-label", cat.name);
      btn.title = cat.name;
      btn.append(
        el("span", "tab-full", cat.name),
        el("span", "tab-short", cat.short || cat.name)
      );
      btn.onclick = () => selectCategory(cat.id);
      nav.append(btn);
    });

    selectCategory(location.hash.slice(1), true);
  }

  $("#tabs").addEventListener("keydown", (e) => {
    const tabs = allTabs();
    const idx = tabs.indexOf(currentCat);
    const delta = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
    if (!delta) return;
    e.preventDefault();
    const next = tabs[(idx + delta + tabs.length) % tabs.length];
    selectCategory(next.id);
    $("#t-" + next.id).focus();
  });

  for (const id of ["allnotes", "allstrat"]) {
    $("#" + id).addEventListener("change", () => {
      syncOpenStates();
      try {
        localStorage.setItem(id, $("#" + id).checked ? "1" : "");
      } catch (_) {}
    });
  }

  // ---------- Icons & split exports ----------
  function b64(bytes) {
    let out = "";
    for (let i = 0; i < bytes.length; i += 0x8000) {
      out += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000));
    }
    return btoa(out);
  }

  async function iconBytes(path) {
    try {
      const res = await fetch(path);
      if (res.ok) return new Uint8Array(await res.arrayBuffer());
    } catch (_) {}
    return null;
  }

  const splitsFor = (cat) => flattenRoute(data.route, cat.id, null).filter((i) => i.type === "milestone");
  const escXml = (s) => String(s)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
  const safeFile = (s) => s.replace(/[\\/:*?"<>|]/g, "_");

  async function buildLss(cat) {
    let xml =
      '<?xml version="1.0" encoding="UTF-8"?>\n' +
      '<Run version="1.7.0">\n' +
      "  <GameIcon />\n" +
      `  <GameName>${escXml(data.game)}</GameName>\n` +
      `  <CategoryName>${escXml(cat.name)}</CategoryName>\n` +
      "  <LayoutPath></LayoutPath>\n" +
      '  <Metadata>\n    <Run id="" />\n    <Platform usesEmulator="False"></Platform>\n    <Region></Region>\n    <Variables />\n  </Metadata>\n' +
      "  <Offset>00:00:00</Offset>\n" +
      "  <AttemptCount>0</AttemptCount>\n" +
      "  <AttemptHistory />\n" +
      "  <Segments>\n";

    for (const split of splitsFor(cat)) {
      const bytes = split.icon && await iconBytes(split.icon);
      xml +=
        "    <Segment>\n" +
        `      <Name>${escXml(split.text)}</Name>\n` +
        `      ${bytes ? `<Icon><![CDATA[${b64(bytes)}]]></Icon>` : "<Icon />"}\n` +
        '      <SplitTimes>\n        <SplitTime name="Personal Best" />\n      </SplitTimes>\n' +
        "      <BestSegmentTime />\n" +
        "      <SegmentHistory />\n" +
        "    </Segment>\n";
    }
    return xml + "  </Segments>\n  <AutoSplitterSettings />\n</Run>\n";
  }

  function buildLibreSplit(cat) {
    const dir = ($("#libdir").value.trim() || "icons").replace(/[\\/]+$/, "");
    const zero = "00:00:00.000000";
    return JSON.stringify(
      {
        title: `${data.game} - ${cat.name}`,
        attempt_count: 0,
        start_delay: 0,
        splits: splitsFor(cat).map((s) => {
          const entry = { title: s.text };
          if (s.icon) entry.icon = `${dir}/${s.icon.split("/").pop()}`;
          return Object.assign(entry, { time: zero, best_time: zero, best_segment: zero });
        }),
      },
      null,
      4
    ) + "\n";
  }

  const CRC_TABLE = (() => {
    const table = [];
    for (let n = 0; n < 256; n++) {
      let c = n;
      for (let k = 0; k < 8; k++) c = (c & 1) ? (0xedb88320 ^ (c >>> 1)) : (c >>> 1);
      table[n] = c >>> 0;
    }
    return table;
  })();

  const crc32 = (bytes) => {
    let crc = ~0;
    for (const b of bytes) crc = CRC_TABLE[(crc ^ b) & 255] ^ (crc >>> 8);
    return (~crc) >>> 0;
  };

  // Stored ZIP archive (no compression needed for small PNGs/JSON/XML).
  function buildZip(entries) {
    const enc = new TextEncoder();
    const parts = [];
    const centralDir = [];
    let offset = 0;

    for (const [name, bytes] of entries) {
      const nameBytes = enc.encode(name);
      const crc = crc32(bytes);
      const localHdr = new DataView(new ArrayBuffer(30));
      const cdHdr = new DataView(new ArrayBuffer(46));

      localHdr.setUint32(0, 0x04034b50, true);
      localHdr.setUint16(4, 20, true);
      localHdr.setUint16(6, 0x800, true);
      localHdr.setUint16(12, 0x21, true);
      localHdr.setUint32(14, crc, true);
      localHdr.setUint32(18, bytes.length, true);
      localHdr.setUint32(22, bytes.length, true);
      localHdr.setUint16(26, nameBytes.length, true);
      parts.push(localHdr, nameBytes, bytes);

      cdHdr.setUint32(0, 0x02014b50, true);
      cdHdr.setUint16(4, 20, true);
      cdHdr.setUint16(6, 20, true);
      cdHdr.setUint16(8, 0x800, true);
      cdHdr.setUint16(14, 0x21, true);
      cdHdr.setUint32(16, crc, true);
      cdHdr.setUint32(20, bytes.length, true);
      cdHdr.setUint32(24, bytes.length, true);
      cdHdr.setUint16(28, nameBytes.length, true);
      cdHdr.setUint32(42, offset, true);
      centralDir.push(cdHdr, nameBytes);

      offset += 30 + nameBytes.length + bytes.length;
    }

    const eocd = new DataView(new ArrayBuffer(22));
    const cdSize = centralDir.reduce((sum, p) => sum + p.byteLength, 0);
    eocd.setUint32(0, 0x06054b50, true);
    eocd.setUint16(8, entries.length, true);
    eocd.setUint16(10, entries.length, true);
    eocd.setUint32(12, cdSize, true);
    eocd.setUint32(16, offset, true);

    return new Blob([...parts, ...centralDir, eocd], { type: "application/zip" });
  }

  function downloadFile(name, payload, mimeType) {
    const a = el("a");
    a.href = URL.createObjectURL(payload instanceof Blob ? payload : new Blob([payload], { type: mimeType }));
    a.download = name;
    document.body.append(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 2000);
  }

  async function collectIconEntries() {
    const seen = new Set();
    const out = [];
    for (const c of data.categories) {
      for (const s of splitsFor(c)) {
        if (s.icon && !seen.has(s.icon)) {
          seen.add(s.icon);
          const bytes = await iconBytes(s.icon);
          if (bytes) out.push([s.icon.split("/").pop(), bytes]);
        }
      }
    }
    return out;
  }

  const baseFileName = (c) => safeFile(`${data.game} - ${c.name}`);

  $("#x-ls").onclick = async () => downloadFile(`${baseFileName(currentCat)}.lss`, await buildLss(currentCat), "application/xml");
  $("#x-lb").onclick = () => downloadFile(`${baseFileName(currentCat)}.json`, buildLibreSplit(currentCat), "application/json");
  $("#x-ico").onclick = async () => downloadFile("icons.zip", buildZip(await collectIconEntries()));
  $("#x-all").onclick = async () => {
    const enc = new TextEncoder();
    const entries = [];
    for (const c of data.categories) {
      entries.push(
        [`livesplit/${baseFileName(c)}.lss`, enc.encode(await buildLss(c))],
        [`libresplit/${baseFileName(c)}.json`, enc.encode(buildLibreSplit(c))]
      );
    }
    for (const [name, bytes] of await collectIconEntries()) {
      entries.push([`icons/${name}`, bytes]);
    }
    downloadFile("splits-all-categories.zip", buildZip(entries));
  };

  $("#libdir").addEventListener("input", () => {
    try {
      localStorage.setItem("libdir", $("#libdir").value);
    } catch (_) {}
  });

  addEventListener("hashchange", () => data && selectCategory(location.hash.slice(1), true));

  (async () => {
    try {
      for (const id of ["allnotes", "allstrat"]) {
        $("#" + id).checked = !!localStorage.getItem(id);
      }
      $("#libdir").value = localStorage.getItem("libdir") || "";
    } catch (_) {}

    const res = await fetch("route.json", { cache: "no-cache" });
    if (!res.ok) throw new Error(`Failed to load route.json (${res.status})`);
    start(await res.json());
  })();
})();
