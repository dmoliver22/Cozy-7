/* The editor: canvas, selection, drag/resize, inline editing, panels, undo, autosave. */
window.WP = window.WP || {};
(function (WP) {
  'use strict';
  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.from((r || document).querySelectorAll(s));
  const h = (tag, attrs, ...kids) => {
    const e = document.createElement(tag);
    if (attrs) for (const [k, v] of Object.entries(attrs)) {
      if (k === 'class') e.className = v; else if (k === 'style') e.style.cssText = v; else if (k.startsWith('on')) e.addEventListener(k.slice(2), v);
      else if (k === 'html') e.innerHTML = v; else if (v !== false && v != null) e.setAttribute(k, v === true ? '' : v);
    }
    for (const k of kids.flat()) if (k != null) e.append(k.nodeType ? k : document.createTextNode(String(k)));
    return e;
  };

  const S = { issue: null, cur: 0, sel: null, zoom: 0.5, guides: true, snap: true, newsprint: true, undo: [], redo: [], snapshot: null, clipboard: null, editing: null, drag: null, saveTimer: null, commitTimer: null, thumbTimer: null };
  const dom = {};
  const pxmm = () => WP.PX_PER_MM * S.zoom;
  const page = () => S.issue.pages[S.cur];
  const selected = () => (S.sel && page() ? page().blocks.find((b) => b.id === S.sel) : null);

  /* ---------------- toast & modal ---------------- */
  function toast(msg, ms) {
    const t = h('div', { class: 'toast' }, msg);
    dom.toasts.append(t);
    requestAnimationFrame(() => t.classList.add('show'));
    setTimeout(() => { t.classList.remove('show'); setTimeout(() => t.remove(), 300); }, ms || 2600);
  }
  function modal(title, body, buttons, opts) {
    closeModal();
    const box = h('div', { class: 'modal' + (opts && opts.wide ? ' wide' : '') },
      h('div', { class: 'modal-head' }, h('h2', null, title), h('button', { class: 'icon-btn', title: 'Close', onclick: closeModal }, '✕')),
      h('div', { class: 'modal-body' }, body),
      buttons && buttons.length ? h('div', { class: 'modal-foot' }, buttons.map((bt) => h('button', { class: 'btn ' + (bt.cls || ''), onclick: () => { const r = bt.onclick && bt.onclick(); if (r !== false) closeModal(); } }, bt.label))) : null);
    const back = h('div', { class: 'modal-back', onclick: (e) => { if (e.target === back) closeModal(); } }, box);
    document.body.append(back); dom.modal = back;
  }
  function closeModal() { if (dom.modal) { dom.modal.remove(); dom.modal = null; } }

  /* ---------------- history & persistence ---------------- */
  function snapshot() { return JSON.stringify(S.issue); }
  function commit() {
    clearTimeout(S.commitTimer); S.commitTimer = null;
    const now = snapshot();
    if (now === S.snapshot) return;
    S.undo.push(S.snapshot); if (S.undo.length > 80) S.undo.shift();
    S.redo.length = 0; S.issue.edited = true; S.snapshot = snapshot();
    updateHistoryButtons(); autosave();
  }
  function commitSoon() { clearTimeout(S.commitTimer); S.commitTimer = setTimeout(commit, 450); }
  function undo() { if (S.commitTimer) commit(); if (!S.undo.length) return; S.redo.push(S.snapshot); S.snapshot = S.undo.pop(); S.issue = JSON.parse(S.snapshot); afterRestore('Undo'); }
  function redo() { if (!S.redo.length) return; S.undo.push(S.snapshot); S.snapshot = S.redo.pop(); S.issue = JSON.parse(S.snapshot); afterRestore('Redo'); }
  function afterRestore(label) {
    S.cur = Math.min(S.cur, S.issue.pages.length - 1); if (!selected()) S.sel = null;
    renderAll(); updateHistoryButtons(); autosave(); toast(label);
  }
  function updateHistoryButtons() { dom.undoBtn.disabled = !S.undo.length; dom.redoBtn.disabled = !S.redo.length; }
  function autosave() {
    clearTimeout(S.saveTimer);
    S.saveTimer = setTimeout(async () => {
      const at = Date.now();
      const local = await WP.storage.save(S.issue, at);
      let cloud = false, err = null;
      if (WP.cloud.canAutosave()) { try { cloud = await WP.cloud.save(S.issue); } catch (e) { err = (e && e.message) || 'Could not save to your account'; } }
      const t = new Date(at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
      dom.saveState.textContent = err ? '⚠ ' + err : cloud ? `Saved to your account · ${t}` : local ? `Saved in this browser · ${t}` : 'Not autosaved here — use Save to download your project file';
      dom.saveState.classList.toggle('bad', !!err || (!cloud && !local));
      dom.saveState.title = dom.saveState.textContent;
    }, 400);
  }
  function applyIssue(issue) {
    finishEdit(); S.issue = issue; S.cur = 0; S.sel = null; S.undo = []; S.redo = []; S.snapshot = snapshot();
    renderAll(); zoomFit(true); updateHistoryButtons(); offerWrittenIssue();
    WP.loadDesignFonts(issue).then(() => { if (S.issue === issue) { renderCanvas(); renderThumbs(); } });   // fitted headlines need their typeface before they are measured
  }
  function saveProjectFile() {
    WP.storage.download(S.issue).then(() => toast('Project file saved')).catch((e) => toast(e.message || 'Could not save the file'));
  }

  /* ---------------- rendering ---------------- */
  function renderAll() { if (!S.issue) return; renderCanvas(); renderThumbs(); renderProps(); renderTopbar(); }

  function renderTopbar() {
    dom.issueNo.value = S.issue.issueNo; dom.destination.value = S.issue.destination;
    dom.zoomLabel.textContent = Math.round(S.zoom * 100) + '%';
    dom.pageLabel.textContent = `Page ${S.cur + 1} of ${S.issue.pages.length}`;
    dom.guidesBtn.classList.toggle('on', S.guides); dom.snapBtn.classList.toggle('on', S.snap); dom.newsprintBtn.classList.toggle('on', S.newsprint);
    dom.formatLabel.textContent = `${WP.fmt(S.issue).name} ${WP.fmt(S.issue).w} × ${WP.fmt(S.issue).h} mm`;
  }

  function renderCanvas() {
    if (!S.issue) return; // a resize can arrive while the saved issue is still loading
    const f = WP.fmt(S.issue), k = pxmm();
    dom.pageWrap.style.width = f.w * k + 'px'; dom.pageWrap.style.height = f.h * k + 'px';
    const sheet = WP.renderSheet(S.issue, S.cur, { mode: 'edit', newsprint: S.newsprint });
    sheet.style.transform = `scale(${S.zoom})`;
    dom.sheet = sheet;
    dom.pageWrap.replaceChildren(sheet, dom.overlay);
    renderGuides(); renderSelection(); markOverflows();
  }
  function markOverflows() {
    $$('.blk.overflow', dom.sheet).forEach((e) => e.classList.remove('overflow'));
    WP.findOverflows(dom.sheet).forEach((id) => { const e = $(`.blk[data-id="${id}"]`, dom.sheet); if (e) e.classList.add('overflow'); });
  }
  function renderGuides() {
    const g = WP.grid(S.issue), k = pxmm();
    dom.guides.replaceChildren();
    if (!S.guides) return;
    dom.guides.append(h('div', { class: 'g-margin', style: `left:${g.m * k}px;top:${g.m * k}px;width:${g.inner * k}px;height:${g.innerH * k}px` }));
    for (let i = 0; i < g.n; i++) dom.guides.append(h('div', { class: 'g-col', style: `left:${g.x(i) * k}px;top:${g.m * k}px;width:${g.cw * k}px;height:${g.innerH * k}px` }));
  }
  function renderSelection() {
    const b = selected(), k = pxmm();
    dom.selbox.replaceChildren(); dom.selbox.style.display = 'none';
    if (!b) return;
    dom.selbox.style.display = 'block';
    dom.selbox.style.cssText += `;display:block;left:${b.x * k}px;top:${b.y * k}px;width:${b.w * k}px;height:${b.h * k}px`;
    dom.selbox.classList.toggle('locked', !!b.locked);
    const label = `${WP.BLOCKS[b.type].label} · ${b.w.toFixed(1)} × ${b.h.toFixed(1)} mm${b.locked ? ' · locked' : ''}`;
    dom.selbox.append(h('div', { class: 'sel-label' }, label));
    if (!b.locked) ['n', 's', 'e', 'w', 'ne', 'nw', 'se', 'sw'].forEach((d) => dom.selbox.append(h('div', { class: 'handle h-' + d, 'data-dir': d })));
  }
  function liveUpdateBlock(b) {
    const el = $(`.blk[data-id="${b.id}"]`, dom.sheet);
    if (el) { el.style.left = b.x + 'mm'; el.style.top = b.y + 'mm'; el.style.width = b.w + 'mm'; el.style.height = b.h + 'mm'; }
    renderSelection();
  }

  function renderThumbs() {
    dom.thumbs.replaceChildren();
    S.issue.pages.forEach((p, i) => dom.thumbs.append(makeThumb(i)));
    const n = S.issue.pages.length;
    dom.pageCount.textContent = `${n} page${n === 1 ? '' : 's'}`;
    dom.pageCount.classList.toggle('bad', n % 4 !== 0);
    dom.pageCount.title = n % 4 ? 'Newspapers print in multiples of four pages' : 'Multiple of four: good';
  }
  function makeThumb(i) {
    const f = WP.fmt(S.issue); const tw = 150; const k = tw / (f.w * WP.PX_PER_MM);
    const sheet = WP.renderSheet(S.issue, i, { mode: 'thumb', newsprint: S.newsprint }); sheet.style.transform = `scale(${k})`;
    const wrap = h('div', { class: 'thumb-sheet', style: `width:${tw}px;height:${f.h * WP.PX_PER_MM * k}px` }, sheet);
    const t = h('div', { class: 'thumb' + (i === S.cur ? ' current' : ''), 'data-i': i, onclick: () => goPage(i) },
      wrap,
      h('div', { class: 'thumb-foot' }, h('span', null, i + 1),
        h('span', { class: 'thumb-tools' },
          h('button', { class: 'icon-btn', title: 'Move up', onclick: (e) => { e.stopPropagation(); movePage(i, -1); } }, '↑'),
          h('button', { class: 'icon-btn', title: 'Move down', onclick: (e) => { e.stopPropagation(); movePage(i, 1); } }, '↓'),
          h('button', { class: 'icon-btn', title: 'Apply a template', onclick: (e) => { e.stopPropagation(); goPage(i); templateChooser(); } }, '▤'),
          h('button', { class: 'icon-btn', title: 'Duplicate page', onclick: (e) => { e.stopPropagation(); duplicatePage(i); } }, '⧉'),
          h('button', { class: 'icon-btn danger', title: 'Delete page', onclick: (e) => { e.stopPropagation(); deletePage(i); } }, '✕'))));
    return t;
  }
  function refreshThumb(i) {
    clearTimeout(S.thumbTimer);
    S.thumbTimer = setTimeout(() => { const old = $(`.thumb[data-i="${i}"]`, dom.thumbs); if (old) old.replaceWith(makeThumb(i)); }, 120);
  }

  /* ---------------- pages ---------------- */
  function goPage(i) { finishEdit(); blurFields(); S.cur = WP.clamp(i, 0, S.issue.pages.length - 1); S.sel = null; renderAll(); }
  function addPages(n, templateKey) {
    for (let i = 0; i < n; i++) { S.issue.pages.splice(S.cur + 1 + i, 0, { id: WP.uid(), blocks: [] }); WP.applyTemplate(S.issue, S.cur + 1 + i, templateKey || 'blank'); }
    commit(); goPage(S.cur + 1); toast(`${n} page${n > 1 ? 's' : ''} added`);
  }
  function duplicatePage(i) { const copy = WP.deepClone(S.issue.pages[i]); copy.id = WP.uid(); copy.blocks.forEach((b) => (b.id = WP.uid())); S.issue.pages.splice(i + 1, 0, copy); commit(); goPage(i + 1); }
  function deletePage(i) {
    if (S.issue.pages.length <= 1) return toast('An issue needs at least one page');
    modal('Delete page ' + (i + 1) + '?', h('p', null, 'This removes the page and everything on it. You can undo with Ctrl+Z.'),
      [{ label: 'Cancel' }, { label: 'Delete page', cls: 'danger', onclick: () => { S.issue.pages.splice(i, 1); commit(); goPage(Math.min(i, S.issue.pages.length - 1)); } }]);
  }
  function movePage(i, d) { const j = i + d; if (j < 0 || j >= S.issue.pages.length) return; const [p] = S.issue.pages.splice(i, 1); S.issue.pages.splice(j, 0, p); commit(); goPage(j); }

  function templateChooser() {
    const list = h('div', { class: 'tpl-grid' });
    const secSel = h('select', null, Object.keys(WP.SECTIONS).filter((s) => s !== 'NEXT MONTH').map((s) => h('option', { value: s }, s)));
    Object.entries(WP.TEMPLATES).forEach(([key, t]) => {
      const preview = h('div', { class: 'tpl-preview' });
      const tmp = WP.deepClone(S.issue); tmp.pages[S.cur] = { id: 'x', blocks: [] }; WP.applyTemplate(tmp, S.cur, key, WP.templateOptions(key, 'HISTORY', S.cur, S.issue));
      const f = WP.fmt(tmp); const k = 110 / (f.w * WP.PX_PER_MM);
      const sh = WP.renderSheet(tmp, S.cur, { mode: 'thumb' }); sh.style.transform = `scale(${k})`;
      preview.style.height = f.h * WP.PX_PER_MM * k + 'px'; preview.append(sh);
      list.append(h('div', { class: 'tpl', onclick: () => { WP.applyTemplate(S.issue, S.cur, key, WP.templateOptions(key, secSel.value, S.cur, S.issue)); S.sel = null; commit(); renderAll(); closeModal(); toast(`Template "${t.name}" applied to page ${S.cur + 1}`); } },
        preview, h('div', { class: 'tpl-name' }, t.name), h('div', { class: 'tpl-desc' }, t.desc)));
    });
    modal(`Choose a template for page ${S.cur + 1}`, h('div', null,
      h('p', { class: 'muted' }, 'Applying a template replaces everything on this page (undo with Ctrl+Z). Section name for the template: ', secSel), list), [{ label: 'Cancel' }], { wide: true });
  }

  /* ---------------- blocks ---------------- */
  function blurFields() { const a = document.activeElement; if (a && a !== document.body && !a.isContentEditable && dom.props.contains(a)) a.blur(); }
  function select(id) { if (S.editing && S.editing !== id) finishEdit(); blurFields(); S.sel = id; renderSelection(); renderProps(); $$('.blk.selected', dom.sheet).forEach((e) => e.classList.remove('selected')); const e = id && $(`.blk[data-id="${id}"]`, dom.sheet); if (e) e.classList.add('selected'); }
  function addBlock(type, at) {
    const g = WP.grid(S.issue);
    const b = WP.newBlock(type, S.issue);
    if (at) { b.x = at.x; b.y = at.y; } else { b.x = g.m; b.y = WP.clamp(g.m + 60 + page().blocks.length * 6, g.m, g.bottom - b.h); }
    if (type === 'image' && at && at.w) { b.w = at.w; b.h = at.h; }
    if (b.type === 'kicker' || b.type === 'sectionhead') { const sec = $('.sectionhead .sh-text', dom.sheet); void sec; }
    b.x = WP.clamp(b.x, 0, g.pageW - b.w); b.y = WP.clamp(b.y, 0, g.pageH - b.h);
    page().blocks.push(b); commit(); renderCanvas(); refreshThumb(S.cur); select(b.id);
    return b;
  }
  function deleteBlock(id) { const i = page().blocks.findIndex((b) => b.id === id); if (i < 0) return; page().blocks.splice(i, 1); if (S.sel === id) S.sel = null; commit(); renderCanvas(); refreshThumb(S.cur); renderProps(); }
  function duplicateBlock(id) { const b = page().blocks.find((x) => x.id === id); if (!b) return; const c = WP.deepClone(b); c.id = WP.uid(); c.x = Math.min(c.x + 5, WP.fmt(S.issue).w - c.w); c.y = Math.min(c.y + 5, WP.fmt(S.issue).h - c.h); c.locked = false; page().blocks.push(c); commit(); renderCanvas(); refreshThumb(S.cur); select(c.id); }
  function reorder(id, where) {
    const arr = page().blocks, i = arr.findIndex((b) => b.id === id); if (i < 0) return;
    const [b] = arr.splice(i, 1);
    const j = where === 'front' ? arr.length : where === 'back' ? 0 : WP.clamp(i + (where === 'up' ? 1 : -1), 0, arr.length);
    arr.splice(j, 0, b); commit(); renderCanvas(); refreshThumb(S.cur); select(id);
  }
  function updateBlock(b, key, value, opts) {
    b[key] = value;
    if (b.type === 'wordsearch' && (key === 'words' || key === 'size')) b.grid = null;
    liveRerenderBlock(b);
    if (opts && opts.soon) commitSoon(); else commit();
    refreshThumb(S.cur);
  }
  function liveRerenderBlock(b) {
    const old = $(`.blk[data-id="${b.id}"]`, dom.sheet);
    const fresh = WP.renderBlock(b, S.issue, S.cur, { mode: 'edit' });
    if (old) { fresh.classList.toggle('selected', S.sel === b.id); old.replaceWith(fresh); } else dom.sheet.append(fresh);
    renderSelection(); markOverflows();
  }

  /* ---------------- geometry: snapping ---------------- */
  function snapCandidates(excludeId) {
    const g = WP.grid(S.issue);
    const xs = [g.m, g.right], ys = [g.m, g.bottom, g.pageH / 2];
    for (let i = 0; i < g.n; i++) { xs.push(g.x(i), g.x(i) + g.cw); }
    page().blocks.forEach((b) => { if (b.id === excludeId) return; xs.push(b.x, b.x + b.w); ys.push(b.y, b.y + b.h); });
    return { xs, ys };
  }
  function snapValue(v, cands, thr) { let best = null, bd = thr; for (const c of cands) { const d = Math.abs(c - v); if (d < bd) { bd = d; best = c; } } return best; }
  function showSnapLines(x, y) {
    dom.snaplines.replaceChildren();
    const k = pxmm();
    if (x != null) dom.snaplines.append(h('div', { class: 'snap-v', style: `left:${x * k}px` }));
    if (y != null) dom.snaplines.append(h('div', { class: 'snap-h', style: `top:${y * k}px` }));
  }

  /* ---------------- pointer interaction ---------------- */
  function clientToMM(e) { const r = dom.pageWrap.getBoundingClientRect(); return { x: (e.clientX - r.left) / pxmm(), y: (e.clientY - r.top) / pxmm() }; }

  function onPointerDown(e) {
    if (e.button !== 0) return;
    const handle = e.target.closest('.handle');
    const blkEl = e.target.closest('.blk');
    if (S.editing) { if (blkEl && blkEl.dataset.id === S.editing) return; finishEdit(); }
    blurFields();
    if (handle) {
      const b = selected(); if (!b || b.locked) return;
      S.drag = { mode: 'resize', dir: handle.dataset.dir, id: b.id, start: clientToMM(e), orig: { x: b.x, y: b.y, w: b.w, h: b.h }, moved: false };
    } else if (blkEl) {
      const id = blkEl.dataset.id; const b = page().blocks.find((x) => x.id === id);
      if (S.sel !== id) select(id);
      if (!b || b.locked) return;
      S.drag = { mode: 'move', id, start: clientToMM(e), orig: { x: b.x, y: b.y, w: b.w, h: b.h }, moved: false, pointer: { x: e.clientX, y: e.clientY } };
    } else { select(null); return; }
    e.preventDefault();
  }
  function onPointerMove(e) {
    const d = S.drag; if (!d) return;
    const b = page().blocks.find((x) => x.id === d.id); if (!b) return;
    const p = clientToMM(e); const dx = p.x - d.start.x, dy = p.y - d.start.y;
    if (!d.moved && Math.hypot(dx, dy) * pxmm() < 3) return;
    if (!d.moved) { try { dom.pageWrap.setPointerCapture(e.pointerId); } catch (err) { /* ignore */ } }
    d.moved = true;
    const g = WP.grid(S.issue); const f = WP.fmt(S.issue);
    const thr = WP.clamp(7 / pxmm(), 0.4, 3);
    const c = snapCandidates(b.id);
    let sx = null, sy = null;
    if (d.mode === 'move') {
      let x = d.orig.x + dx, y = d.orig.y + dy;
      if (S.snap && !e.altKey) {
        const l = snapValue(x, c.xs, thr), r = snapValue(x + b.w, c.xs, thr);
        if (l != null && (r == null || Math.abs(l - x) <= Math.abs(r - (x + b.w)))) { x = l; sx = l; } else if (r != null) { x = r - b.w; sx = r; }
        const t = snapValue(y, c.ys, thr), bo = snapValue(y + b.h, c.ys, thr);
        if (t != null && (bo == null || Math.abs(t - y) <= Math.abs(bo - (y + b.h)))) { y = t; sy = t; } else if (bo != null) { y = bo - b.h; sy = bo; }
      } else { x = WP.round(x, 0.5); y = WP.round(y, 0.5); }
      if (e.shiftKey) { if (Math.abs(dx) > Math.abs(dy)) y = d.orig.y; else x = d.orig.x; }
      b.x = WP.round(WP.clamp(x, 0, f.w - b.w), 0.05); b.y = WP.round(WP.clamp(y, 0, f.h - b.h), 0.05);
    } else {
      let { x, y, w, h: hh } = d.orig; const dir = d.dir; const min = 3;
      if (dir.includes('e')) { let r = x + w + dx; if (S.snap && !e.altKey) { const s = snapValue(r, c.xs, thr); if (s != null) { r = s; sx = s; } } w = Math.max(min, r - x); }
      if (dir.includes('s')) { let bo = y + hh + dy; if (S.snap && !e.altKey) { const s = snapValue(bo, c.ys, thr); if (s != null) { bo = s; sy = s; } } hh = Math.max(min, bo - y); }
      if (dir.includes('w')) { let l = x + dx; if (S.snap && !e.altKey) { const s = snapValue(l, c.xs, thr); if (s != null) { l = s; sx = s; } } l = Math.min(l, x + w - min); w = x + w - l; x = l; }
      if (dir.includes('n')) { let t = y + dy; if (S.snap && !e.altKey) { const s = snapValue(t, c.ys, thr); if (s != null) { t = s; sy = s; } } t = Math.min(t, y + hh - min); hh = y + hh - t; y = t; }
      if (e.shiftKey && dir.length === 2) { const ar = d.orig.w / d.orig.h; hh = w / ar; }
      b.x = WP.round(WP.clamp(x, 0, f.w), 0.05); b.y = WP.round(WP.clamp(y, 0, f.h), 0.05); b.w = WP.round(Math.min(w, f.w - b.x), 0.05); b.h = WP.round(Math.min(hh, f.h - b.y), 0.05);
    }
    showSnapLines(sx, sy);
    liveUpdateBlock(b);
    void g;
  }
  function onPointerUp(e) {
    const d = S.drag; if (!d) return; S.drag = null; dom.snaplines.replaceChildren();
    try { dom.pageWrap.releasePointerCapture(e.pointerId); } catch (err) { /* ignore */ }
    if (d.moved) { const b = page().blocks.find((x) => x.id === d.id); if (b) liveRerenderBlock(b); commit(); refreshThumb(S.cur); renderProps(); }
  }
  function onDblClick(e) {
    let blkEl = e.target.closest && e.target.closest('.blk');
    if (!blkEl) { const hit = document.elementFromPoint(e.clientX, e.clientY); blkEl = hit && hit.closest && hit.closest('.blk'); }
    if (!blkEl) return;
    const b = page().blocks.find((x) => x.id === blkEl.dataset.id); if (!b) return;
    if (b.type === 'image') { dom.imgInput.dataset.target = b.id; dom.imgInput.click(); return; }
    startEdit(b.id);
  }

  /* ---------------- inline text editing ---------------- */
  const EDIT_TARGET = { body: '.body-text', headline: '.headline', deck: '.deck', byline: '.byline', kicker: '.kicker .text-content', sectionhead: '.sh-text', pullquote: '.pq-text' };
  function startEdit(id) {
    const b = page().blocks.find((x) => x.id === id); if (!b || !EDIT_TARGET[b.type]) return;
    if (S.editing) finishEdit();
    const blkEl = $(`.blk[data-id="${id}"]`, dom.sheet); const t = blkEl && $(EDIT_TARGET[b.type], blkEl); if (!t) return;
    if (b.type === 'body') t.innerHTML = String(b.text).split(/\r?\n/).filter((l) => l.trim()).map((l, i) => `<p${i === 0 && b.dropcap ? ' class="dropcap"' : ''}>${WP.esc(l)}</p>`).join('') || '<p><br></p>';
    else t.innerHTML = String(b.text).split(/\r?\n/).map(WP.esc).join('<br>');
    t.contentEditable = 'true'; t.spellcheck = true; t.focus();
    const range = document.createRange(); range.selectNodeContents(t); range.collapse(false); const sel = window.getSelection(); sel.removeAllRanges(); sel.addRange(range);
    blkEl.classList.add('editing'); S.editing = id;
    t.addEventListener('blur', finishEdit, { once: true });
    t.addEventListener('keydown', (ev) => { if (ev.key === 'Escape') { ev.preventDefault(); t.blur(); } ev.stopPropagation(); });
    t.addEventListener('input', () => { markOverflows(); });
    dom.editHint.classList.add('show');
  }
  function finishEdit() {
    const id = S.editing; if (!id) return; S.editing = null; dom.editHint.classList.remove('show');
    const b = page().blocks.find((x) => x.id === id);
    const blkEl = $(`.blk[data-id="${id}"]`, dom.sheet); const t = blkEl && $(EDIT_TARGET[b ? b.type : ''], blkEl);
    if (!b || !t) return;
    let text;
    if (b.type === 'body') text = Array.from(t.querySelectorAll('p, div')).map((p) => p.innerText.replace(/\n+$/, '')).filter((l) => l.trim()).join('\n') || t.innerText.trim();
    else text = t.innerText.replace(/\n+$/, '');
    t.contentEditable = 'false';
    if (text !== b.text) { b.text = text; commit(); refreshThumb(S.cur); }
    liveRerenderBlock(b); renderProps();
  }

  /* ---------------- keyboard ---------------- */
  function onKey(e) {
    if (S.editing) return;
    const tag = (e.target.tagName || '').toLowerCase();
    const inField = tag === 'input' || tag === 'textarea' || tag === 'select' || e.target.isContentEditable;
    const mod = e.ctrlKey || e.metaKey;
    if (mod && e.key.toLowerCase() === 'z') { e.preventDefault(); if (e.shiftKey) redo(); else undo(); return; }
    if (mod && e.key.toLowerCase() === 'y') { e.preventDefault(); redo(); return; }
    if (mod && e.key.toLowerCase() === 's') { e.preventDefault(); saveProjectFile(); return; }
    if (mod && e.key.toLowerCase() === 'p') { e.preventDefault(); exportDialog(); return; }
    if (inField) { if (e.key === 'Escape') e.target.blur(); return; }
    if (dom.modal) { if (e.key === 'Escape') closeModal(); return; }
    const b = selected();
    if (mod && e.key.toLowerCase() === 'd' && b) { e.preventDefault(); duplicateBlock(b.id); return; }
    if (mod && e.key.toLowerCase() === 'c' && b) { S.clipboard = WP.deepClone(b); toast('Copied'); return; }
    if (mod && e.key.toLowerCase() === 'x' && b) { S.clipboard = WP.deepClone(b); deleteBlock(b.id); toast('Cut'); return; }
    if (mod && e.key.toLowerCase() === 'v' && S.clipboard) { const c = WP.deepClone(S.clipboard); c.id = WP.uid(); c.locked = false; page().blocks.push(c); commit(); renderCanvas(); refreshThumb(S.cur); select(c.id); return; }
    if (mod && e.key.toLowerCase() === 'a') { return; }
    if (e.key === 'Escape') { select(null); return; }
    if ((e.key === 'Delete' || e.key === 'Backspace') && b) { e.preventDefault(); deleteBlock(b.id); return; }
    if ((e.key === 'Enter' || e.key === 'F2') && b) { e.preventDefault(); startEdit(b.id); return; }
    if (e.key === 'PageDown') { e.preventDefault(); goPage(S.cur + 1); return; }
    if (e.key === 'PageUp') { e.preventDefault(); goPage(S.cur - 1); return; }
    if (e.key === '+' || e.key === '=') { setZoom(S.zoom * 1.15); return; }
    if (e.key === '-' || e.key === '_') { setZoom(S.zoom / 1.15); return; }
    if (e.key === '0') { zoomFit(); return; }
    if (b && !b.locked && /^Arrow/.test(e.key)) {
      e.preventDefault(); const step = e.shiftKey ? 5 : e.altKey ? 0.1 : 1; const f = WP.fmt(S.issue);
      if (e.key === 'ArrowLeft') b.x -= step; if (e.key === 'ArrowRight') b.x += step; if (e.key === 'ArrowUp') b.y -= step; if (e.key === 'ArrowDown') b.y += step;
      b.x = WP.round(WP.clamp(b.x, 0, f.w - b.w), 0.1); b.y = WP.round(WP.clamp(b.y, 0, f.h - b.h), 0.1);
      liveUpdateBlock(b); commitSoon(); refreshThumb(S.cur); syncGeometryInputs(b);
    }
  }

  /* ---------------- zoom ---------------- */
  function setZoom(z) { S.zoom = WP.clamp(z, 0.1, 4); renderCanvas(); dom.zoomLabel.textContent = Math.round(S.zoom * 100) + '%'; }
  function zoomFit(width) {
    const f = WP.fmt(S.issue); const r = dom.canvas.getBoundingClientRect();
    const kw = (r.width - 64) / (f.w * WP.PX_PER_MM), kh = (r.height - 64) / (f.h * WP.PX_PER_MM);
    setZoom(width ? kw : Math.min(kw, kh));
    dom.canvas.scrollTop = 0;
  }

  /* ---------------- properties panel ---------------- */
  function renderProps() {
    const b = selected();
    dom.props.replaceChildren();
    if (!b) { renderIssueProps(); return; }
    const def = WP.BLOCKS[b.type]; const g = WP.grid(S.issue);
    dom.propsTitle.textContent = def.label;
    const head = h('div', { class: 'prop-actions' },
      h('button', { class: 'btn sm' + (b.locked ? ' on' : ''), title: 'Lock position and size', onclick: () => { b.locked = !b.locked; commit(); renderCanvas(); renderProps(); } }, b.locked ? '🔒 Locked' : '🔓 Lock'),
      h('button', { class: 'btn sm', title: 'Duplicate (Ctrl+D)', onclick: () => duplicateBlock(b.id) }, 'Duplicate'),
      h('button', { class: 'btn sm danger', title: 'Delete (Del)', onclick: () => deleteBlock(b.id) }, 'Delete'));
    dom.props.append(head);
    if (WP.TEXT_TYPES.includes(b.type)) dom.props.append(h('p', { class: 'hint' }, 'Tip: double-click the block on the page to edit the text in place.'));

    // Geometry
    const geo = h('div', { class: 'prop-group' }, h('h3', null, 'Position & size (mm)'));
    const row = h('div', { class: 'geo-row' });
    ['x', 'y', 'w', 'h'].forEach((k) => {
      const inp = h('input', { type: 'number', step: '0.5', value: b[k].toFixed(1), 'data-geo': k, disabled: b.locked });
      inp.addEventListener('change', () => { const v = parseFloat(inp.value); if (isNaN(v)) return; const f = WP.fmt(S.issue); b[k] = WP.round(v, 0.05); if (k === 'w' || k === 'h') b[k] = Math.max(1, b[k]); b.x = WP.clamp(b.x, 0, f.w - 1); b.y = WP.clamp(b.y, 0, f.h - 1); liveRerenderBlock(b); commit(); refreshThumb(S.cur); });
      row.append(h('label', null, { x: 'X', y: 'Y', w: 'W', h: 'H' }[k], inp));
    });
    geo.append(row);
    if (!b.locked) {
      const spans = h('div', { class: 'span-row' }, h('span', { class: 'lbl' }, 'Width in columns'));
      for (let n = 1; n <= g.n; n++) spans.append(h('button', { class: 'btn xs', onclick: () => { const col = nearestColumn(b.x); b.x = g.x(Math.min(col, g.n - n)); b.w = g.w(n); liveRerenderBlock(b); commit(); refreshThumb(S.cur); syncGeometryInputs(b); } }, n));
      geo.append(spans);
      geo.append(h('div', { class: 'span-row' }, h('span', { class: 'lbl' }, 'Align to'),
        h('button', { class: 'btn xs', onclick: () => { b.x = g.m; after(); } }, 'Left margin'),
        h('button', { class: 'btn xs', onclick: () => { b.x = (g.pageW - b.w) / 2; after(); } }, 'Centre'),
        h('button', { class: 'btn xs', onclick: () => { b.x = g.right - b.w; after(); } }, 'Right margin'),
        h('button', { class: 'btn xs', onclick: () => { b.y = g.m; after(); } }, 'Top'),
        h('button', { class: 'btn xs', onclick: () => { b.y = g.bottom - b.h; after(); } }, 'Bottom')));
      geo.append(h('div', { class: 'span-row' }, h('span', { class: 'lbl' }, 'Layer'),
        h('button', { class: 'btn xs', title: 'Bring forward', onclick: () => reorder(b.id, 'up') }, '▲'),
        h('button', { class: 'btn xs', title: 'Send backward', onclick: () => reorder(b.id, 'down') }, '▼'),
        h('button', { class: 'btn xs', title: 'Bring to front', onclick: () => reorder(b.id, 'front') }, '⤒ Front'),
        h('button', { class: 'btn xs', title: 'Send to back', onclick: () => reorder(b.id, 'back') }, '⤓ Back')));
    }
    function after() { b.x = WP.round(b.x, 0.05); b.y = WP.round(b.y, 0.05); liveRerenderBlock(b); commit(); refreshThumb(S.cur); syncGeometryInputs(b); }
    dom.props.append(geo);

    // Image upload
    if (b.type === 'image') {
      const grp = h('div', { class: 'prop-group' }, h('h3', null, 'Picture'));
      const info = b.src ? `${b.naturalW} × ${b.naturalH} px · prints at about ${Math.round(WP.effectiveDPI(b))} DPI` : `Needs about ${WP.px300(b.w)} × ${WP.px300(b.h - (b.showCaption ? 8 : 0))} px for 300 DPI`;
      const dpi = b.src ? WP.effectiveDPI(b) : 300;
      grp.append(h('div', { class: 'span-row' },
        h('button', { class: 'btn sm', onclick: () => { dom.imgInput.dataset.target = b.id; dom.imgInput.click(); } }, b.src ? 'Replace image…' : 'Choose image…'),
        b.src ? h('button', { class: 'btn sm', onclick: () => { b.src = null; b.naturalW = b.naturalH = 0; updateBlock(b, 'src', null); renderProps(); } }, 'Remove') : null));
      grp.append(h('p', { class: 'hint' + (dpi < 150 ? ' bad' : dpi < 220 ? ' warn' : '') }, info));
      grp.append(h('p', { class: 'hint' }, 'You can also drag a picture file from your computer onto the frame.'));
      dom.props.append(grp);
    }

    // Type fields
    const fields = h('div', { class: 'prop-group' }, h('h3', null, 'Content & style'));
    def.fields.forEach((f) => fields.append(fieldControl(b, f)));
    if (b.type === 'wordsearch') {
      const ws = WP.generateWordSearch(b.words, b.size, b.seed);
      fields.append(h('div', { class: 'span-row' }, h('button', { class: 'btn sm', onclick: () => { b.seed = (b.seed | 0) + 1; b.grid = null; updateBlock(b, 'seed', b.seed); renderProps(); } }, 'Shuffle grid'),
        h('span', { class: 'hint' }, `${ws.placed.length} words placed${ws.missed.length ? `, could not fit: ${ws.missed.join(', ')}` : ''}`)));
    }
    if (b.type === 'folio') fields.append(h('div', { class: 'span-row' }, h('button', { class: 'btn sm', onclick: () => { S.issue.pages.forEach((p, i) => { if (i === S.cur) return; p.blocks = p.blocks.filter((x) => x.type !== 'folio'); const c = WP.deepClone(b); c.id = WP.uid(); p.blocks.unshift(c); }); commit(); renderThumbs(); toast('Header/footer copied to every page'); } }, 'Copy this header/footer to all pages')));
    if (b.type === 'masthead') fields.append(h('p', { class: 'hint' }, 'The title, tagline, issue number and destination come from the Issue settings (click an empty part of the page). {title}, {issue}, {destination}, {date}, {price} and {page} are replaced automatically.'));
    dom.props.append(fields);
  }
  function nearestColumn(x) { const g = WP.grid(S.issue); let best = 0, bd = 1e9; for (let i = 0; i < g.n; i++) { const d = Math.abs(g.x(i) - x); if (d < bd) { bd = d; best = i; } } return best; }
  function syncGeometryInputs(b) { $$('[data-geo]', dom.props).forEach((inp) => { inp.value = b[inp.dataset.geo].toFixed(1); }); }

  function fieldControl(b, [key, label, type, opt]) {
    const wrap = h('label', { class: 'field f-' + type }, h('span', null, label));
    const isNum = typeof WP.BLOCKS[b.type].defaults[key] === 'number';
    if (type === 'select' && key === 'font') opt = WP.fontOptions(S.issue);
    if (type === 'select' && key === 'weight') opt = WP.headWeights(S.issue);
    let inp;
    if (type === 'textarea') { inp = h('textarea', { rows: key === 'text' ? 7 : 3 }); inp.value = b[key] ?? ''; inp.addEventListener('input', () => updateBlock(b, key, inp.value, { soon: true })); }
    else if (type === 'text') { inp = h('input', { type: 'text' }); inp.value = b[key] ?? ''; inp.addEventListener('input', () => updateBlock(b, key, inp.value, { soon: true })); }
    else if (type === 'number') { inp = h('input', { type: 'number', min: opt.min, max: opt.max, step: opt.step }); inp.value = b[key]; inp.addEventListener('input', () => { const v = parseFloat(inp.value); if (!isNaN(v)) updateBlock(b, key, WP.clamp(v, opt.min, opt.max), { soon: true }); }); }
    else if (type === 'range') { inp = h('input', { type: 'range', min: opt.min, max: opt.max, step: opt.step }); inp.value = b[key]; inp.addEventListener('input', () => updateBlock(b, key, parseFloat(inp.value), { soon: true })); }
    else if (type === 'checkbox') { inp = h('input', { type: 'checkbox' }); inp.checked = !!b[key]; inp.addEventListener('change', () => updateBlock(b, key, inp.checked)); wrap.classList.add('inline'); }
    else if (type === 'select') { inp = h('select', null, opt.map(([v, l]) => h('option', { value: v }, l))); inp.value = String(b[key]); inp.addEventListener('change', () => updateBlock(b, key, isNum ? Number(inp.value) : inp.value)); }
    else if (type === 'colorhex') { inp = h('input', { type: 'color' }); inp.value = /^#[0-9a-f]{6}$/i.test(b[key]) ? b[key] : '#efe8d8'; inp.addEventListener('input', () => updateBlock(b, key, inp.value, { soon: true })); }
    else if (type === 'color') {
      const named = ['ink', 'accent', 'grey', 'paper'];
      const sel = h('select', null, [['ink', 'Ink (black)'], ['accent', 'Accent colour'], ['grey', 'Grey'], ['paper', 'Paper (white)'], ['custom', 'Custom…']].map(([v, l]) => h('option', { value: v }, l)));
      const pick = h('input', { type: 'color', value: /^#/.test(b[key] || '') ? b[key] : '#000000' });
      const isCustom = !named.includes(b[key]); sel.value = isCustom ? 'custom' : b[key]; pick.style.display = isCustom ? '' : 'none';
      sel.addEventListener('change', () => { if (sel.value === 'custom') { pick.style.display = ''; updateBlock(b, key, pick.value); } else { pick.style.display = 'none'; updateBlock(b, key, sel.value); } });
      pick.addEventListener('input', () => updateBlock(b, key, pick.value, { soon: true }));
      inp = h('span', { class: 'color-pair' }, sel, pick);
    }
    wrap.append(inp);
    return wrap;
  }

  /** A miniature front page rendered in a design, for the design cards. */
  function designPreview(designKey, format, width) {
    const tmp = WP.buildDefaultIssue ? WP.defaultIssue(format || S.issue.format, designKey) : null;
    if (S.issue) ['title', 'tagline', 'issueNo', 'destination', 'date', 'price', 'accent'].forEach((k) => { tmp[k] = S.issue[k]; });
    tmp.pages.push({ id: 'x', blocks: [] }); WP.applyTemplate(tmp, 0, 'front', {});
    const f = WP.fmt(tmp); const k = width / (f.w * WP.PX_PER_MM);
    const sh = WP.renderSheet(tmp, 0, { mode: 'thumb', newsprint: true }); sh.style.transform = `scale(${k})`;
    return h('div', { class: 'design-preview', style: `width:${width}px;height:${(f.h * WP.PX_PER_MM * k).toFixed(0)}px` }, sh);
  }
  /** Two cards, one per design. onpick(key) is called when one is chosen. */
  function designCards(current, format, onpick, width) {
    return h('div', { class: 'design-cards' }, WP.DESIGN_LIST.map((d) => h('div', { class: 'design-card' + (d.key === current ? ' on' : ''), role: 'button', tabindex: 0, title: d.desc, 'aria-label': `Design ${d.order}: ${d.name}`, 'aria-pressed': d.key === current ? 'true' : 'false',
      onclick: () => onpick(d.key), onkeydown: (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); onpick(d.key); } } },
      designPreview(d.key, format, width || 120),
      h('div', { class: 'design-name' }, `${d.order}. ${d.name}`),
      h('div', { class: 'design-line' }, d.line))));
  }
  function switchDesign(key) {
    if (!S.issue || key === S.issue.design) return;
    finishEdit(); WP.applyDesign(S.issue, key); commit(); renderAll();
    toast(`Design switched to ${WP.DESIGNS[key].name}. Typefaces, rules, labels and pictures follow; your layout and text stay. Re-apply the Front page template to get this design's front.`, 6000);
  }

  function renderIssueProps() {
    const I = S.issue; const f = WP.fmt(I);
    dom.propsTitle.textContent = 'Issue & page settings';
    const grp = (title, ...kids) => h('div', { class: 'prop-group' }, h('h3', null, title), ...kids);
    const text = (key, label, onchange) => { const inp = h('input', { type: 'text', value: I[key] ?? '' }); inp.addEventListener('input', () => { I[key] = inp.value; commitSoon(); renderCanvas(); renderTopbar(); scheduleThumbs(); }); return h('label', { class: 'field' }, h('span', null, label), inp); };
    const num = (key, label, min, max, step) => { const inp = h('input', { type: 'number', value: I[key], min, max, step }); inp.addEventListener('change', () => { const v = parseFloat(inp.value); if (isNaN(v)) return; I[key] = WP.clamp(v, min, max); commit(); renderAll(); }); return h('label', { class: 'field' }, h('span', null, label), inp); };

    // Page controls
    const pg = grp(`This page (${S.cur + 1} of ${I.pages.length})`,
      h('div', { class: 'span-row' },
        h('button', { class: 'btn sm', onclick: templateChooser }, '▤ Apply template…'),
        h('button', { class: 'btn sm', onclick: () => duplicatePage(S.cur) }, 'Duplicate'),
        h('button', { class: 'btn sm danger', onclick: () => deletePage(S.cur) }, 'Delete')),
      h('div', { class: 'span-row' },
        h('button', { class: 'btn sm', onclick: () => addPages(1) }, '+ Add a page after this'),
        h('button', { class: 'btn sm', onclick: () => addPages(4) }, '+ Add 4 pages')),
      h('p', { class: 'hint' + (I.pages.length % 4 ? ' bad' : '') }, I.pages.length % 4 ? `${I.pages.length} pages: newspapers print in multiples of four.` : `${I.pages.length} pages: a multiple of four, as printers require.`));
    if ((WP.LIBRARY || []).length) dom.props.append(grp('Written issues', libraryCards({ compact: true }), h('p', { class: 'hint' }, 'Click a design to open the issue in it; this replaces what is on screen.')));
    dom.props.append(pg);

    const d = WP.designOf(I);
    dom.props.append(grp('Design', designCards(d.key, I.format, switchDesign), h('p', { class: 'hint' }, d.desc)));

    const edSel = editionSelect(WP.editionOf(I), true);
    edSel.addEventListener('change', () => {
      const e = WP.EDITIONS.find((x) => x.key === edSel.value); if (!e) return;
      WP.applyEdition(I, e); commit(); renderAll();
      toast(`Edition ${e.no} · ${e.name}: number, destination, date and colour set. Templates you apply from now on use ${e.name}'s places.`, 5000);
    });
    dom.props.append(grp('Issue', h('label', { class: 'field' }, h('span', null, 'Edition'), edSel),
      text('title', 'Newspaper title'), text('tagline', 'Tagline'), text('issueNo', 'Issue number'), text('destination', 'Destination'), text('date', 'Issue date'), text('price', 'Price'),
      h('p', { class: 'hint' }, 'Use {title}, {tagline}, {issue}, {issue2}, {destination}, {date}, {price}, {page} and {pages} inside any text and they fill in automatically.')));

    // Accent colour
    const acc = h('input', { type: 'color', value: I.accent }); acc.addEventListener('input', () => { I.accent = acc.value; commitSoon(); renderCanvas(); scheduleThumbs(); });
    const presets = h('div', { class: 'swatches' }, WP.ACCENT_PRESETS.map((p) => h('button', { class: 'swatch' + (p.hex.toLowerCase() === I.accent.toLowerCase() ? ' on' : ''), title: p.name, style: `background:${p.hex}`, onclick: () => { I.accent = p.hex; acc.value = p.hex; commit(); renderCanvas(); scheduleThumbs(); renderProps(); } })));
    dom.props.append(grp('Accent colour', h('p', { class: 'hint' }, 'One colour per destination gives each edition its own character. Used for kickers, tags and highlights.'), h('div', { class: 'span-row' }, acc, presets)));

    // Format
    const fsel = h('select', null, Object.values(WP.FORMATS).map((x) => h('option', { value: x.key }, `${x.name} — ${x.w} × ${x.h} mm (${x.inches})`)));
    fsel.value = I.format;
    fsel.addEventListener('change', () => {
      const to = WP.FORMATS[fsel.value];
      modal(`Switch to ${to.name}?`, h('p', null, `Every block on every page will be scaled to fit ${to.w} × ${to.h} mm. Check text sizes afterwards. You can undo with Ctrl+Z.`),
        [{ label: 'Cancel', onclick: () => { fsel.value = I.format; } }, { label: 'Switch format', cls: 'primary', onclick: () => { finishEdit(); WP.rescaleIssue(I, to.key); commit(); renderAll(); zoomFit(); } }]);
    });
    dom.props.append(grp('Page format (PRINTNEWSPAPER)', h('label', { class: 'field' }, h('span', null, 'Format'), fsel),
      h('p', { class: 'hint' }, `${f.name}: ${f.w} × ${f.h} mm · ${f.inches} · ${f.px} at 300 DPI. Single pages, not spreads.`),
      num('margin', 'Safe margin (mm) — printer asks for 10', 5, 30, 1), num('columns', 'Column grid', 1, 12, 1), num('gutter', 'Column gutter (mm)', 2, 15, 0.5)));

    const np = h('input', { type: 'checkbox', checked: S.newsprint }); np.addEventListener('change', () => { S.newsprint = np.checked; renderCanvas(); renderThumbs(); renderTopbar(); });
    dom.props.append(grp('Preview', h('label', { class: 'field inline' }, h('span', null, 'Show newsprint tint on screen (the PDF stays white)'), np)));
  }
  function scheduleThumbs() { clearTimeout(S.thumbTimer); S.thumbTimer = setTimeout(renderThumbs, 300); }

  /* ---------------- images & files ---------------- */
  async function placeImage(file, blockId, at) {
    try {
      const img = await WP.storage.readImage(file);
      let b = blockId && page().blocks.find((x) => x.id === blockId);
      if (!b) {
        const g = WP.grid(S.issue); const w = g.w(Math.min(2, g.n)); const hh = Math.min(w * img.naturalH / img.naturalW + 8, g.innerH - 20);
        b = addBlock('image', { x: at ? WP.clamp(at.x, 0, g.pageW - w) : g.x(0), y: at ? WP.clamp(at.y, 0, g.pageH - hh) : g.m + 20, w, h: hh });
      }
      b.src = img.src; b.naturalW = img.naturalW; b.naturalH = img.naturalH; delete b.assetId;
      if (WP.cloud.inArtifact()) {
        await WP.cloud.init();
        const stored = await WP.cloud.storeImage(file);
        if (stored) { b.src = stored.url; b.assetId = stored.id; }
      }
      updateBlock(b, 'src', b.src); select(b.id); renderProps();
      const dpi = Math.round(WP.effectiveDPI(b));
      toast(dpi < 200 ? `Image placed. Only about ${dpi} DPI at this size: it may print soft.` : `Image placed (about ${dpi} DPI).`);
    } catch (e) { toast(e.message || 'Could not read that image'); }
  }
  async function openProjectFile(file) {
    try {
      const data = WP.migrate(await WP.storage.readFile(file));
      if (!data.pages || !Array.isArray(data.pages)) throw new Error('Not a World Post project file.');
      applyIssue(data); autosave(); toast(`Opened ${file.name}`);
    } catch (e) { toast(e.message || 'Could not open that file'); }
  }
  function onDrop(e) {
    e.preventDefault(); dom.canvas.classList.remove('dropping');
    const files = Array.from(e.dataTransfer.files || []); if (!files.length) return;
    const json = files.find((f) => /\.json$/i.test(f.name)); if (json) return openProjectFile(json);
    const img = files.find((f) => /^image\//.test(f.type)); if (!img) return toast('Drop an image file (JPG, PNG, WebP) or a .json project');
    const blkEl = e.target.closest && e.target.closest('.blk-image');
    placeImage(img, blkEl ? blkEl.dataset.id : null, clientToMM(e));
  }
  function onPaste(e) {
    if (S.editing) return; const tag = (document.activeElement.tagName || '').toLowerCase(); if (tag === 'input' || tag === 'textarea') return;
    const item = Array.from(e.clipboardData.items || []).find((i) => /^image\//.test(i.type));
    if (item) { e.preventDefault(); placeImage(item.getAsFile(), S.sel && selected().type === 'image' ? S.sel : null); }
  }

  /* ---------------- export & preflight ---------------- */
  function preflightList(items) {
    if (!items.length) return h('p', { class: 'ok' }, '✔ No problems found. The issue is ready to export.');
    const counts = { error: 0, warn: 0, info: 0 }; items.forEach((i) => counts[i.level]++);
    const ul = h('ul', { class: 'preflight' }, items.map((it) => h('li', { class: it.level, onclick: () => { if (it.page != null) { goPage(it.page); if (it.blockId) select(it.blockId); closeModal(); } } },
      h('span', { class: 'pf-level' }, it.level === 'error' ? 'Fix' : it.level === 'warn' ? 'Check' : 'Note'), it.page != null ? h('span', { class: 'pf-page' }, `p. ${it.page + 1}`) : null, h('span', null, it.msg))));
    return h('div', null, h('p', { class: 'muted' }, `${counts.error} to fix · ${counts.warn} to check · ${counts.info} notes. Click an item to jump to it.`), ul);
  }
  function preflightDialog() { finishEdit(); modal('Preflight check', preflightList(WP.preflight(S.issue)), [{ label: 'Close' }], { wide: true }); }
  function exportDialog() {
    finishEdit();
    const items = WP.preflight(S.issue); const f = WP.fmt(S.issue);
    const spec = WP.specText(S.issue);
    const inArt = WP.cloud.inArtifact();
    const dpiSel = h('select', null, [['300', 'Print quality · 300 DPI (large file)'], ['200', 'Standard · 200 DPI'], ['150', 'Proof · 150 DPI (small file)']].map(([v, l]) => h('option', { value: v }, l)));
    const bar = h('div', { class: 'bar' }); const ptext = h('span', { class: 'ptext' });
    const progress = h('div', { class: 'progress' }, h('div', { class: 'track' }, bar), ptext);
    const buildBtn = h('button', { class: 'btn primary' }, inArt ? 'Build & save PDF' : 'Build PDF here');
    const pngBtn = h('button', { class: 'btn' }, `PNG of page ${S.cur + 1} (300 DPI)`);
    let busy = false;
    const setProgress = (frac, text) => { progress.style.display = 'flex'; bar.style.width = Math.round(frac * 100) + '%'; ptext.textContent = text; };
    async function run(task) {
      if (busy) return; busy = true; buildBtn.disabled = pngBtn.disabled = true;
      try { await task(); }
      catch (e) { toast((e && e.message) || 'Export failed'); }
      finally { busy = false; buildBtn.disabled = pngBtn.disabled = false; progress.style.display = 'none'; }
    }
    buildBtn.onclick = () => run(async () => {
      const dpi = Number(dpiSel.value) || 300; const n = S.issue.pages.length;
      const blob = await WP.buildRasterPDF(S.issue, { dpi, onProgress: (i) => setProgress(i / n, `Rendering page ${i + 1} of ${n} at ${dpi} DPI…`) });
      setProgress(1, `PDF ready (${(blob.size / 1048576).toFixed(1)} MB). Saving…`);
      await WP.cloud.saveFile(blob, WP.storage.filename(S.issue, 'pdf'));
      toast('PDF saved');
    });
    pngBtn.onclick = () => run(async () => {
      setProgress(0.3, `Rendering page ${S.cur + 1} at 300 DPI…`);
      const blob = await WP.pagePNG(S.issue, S.cur, 300);
      setProgress(1, 'Saving…');
      await WP.cloud.saveFile(blob, `world-post-issue-${S.issue.issueNo || '000'}-page-${String(S.cur + 1).padStart(2, '0')}.png`);
      toast('PNG saved');
    });
    const body = h('div', { class: 'export' },
      h('div', { class: 'spec' },
        h('table', null, [['Format', `${f.name} (portrait)`], ['Page size', `${f.w} × ${f.h} mm · ${f.inches}`], ['At 300 DPI', f.px + ' per page'], ['Pages', `${S.issue.pages.length}${S.issue.pages.length % 4 ? ' ⚠ not a multiple of four' : ''}, single pages in order`], ['Safe margin', `${S.issue.margin} mm on all sides, no bleed`]].map(([k, v]) => h('tr', null, h('th', null, k), h('td', null, v)))),
        h('button', { class: 'btn sm', onclick: () => { navigator.clipboard.writeText(spec).then(() => toast('Specification copied')).catch(() => toast('Could not copy')); } }, 'Copy specification text')),
      h('h3', null, 'Make the PDF'),
      inArt
        ? h('p', { class: 'muted' }, `Every page is rendered here in your browser as a high-resolution image and packed into one PDF at exactly ${f.w} × ${f.h} mm, pages in order. 300 DPI prints crisply on newsprint; use a lower setting for a quick proof. A 16-page issue takes about a minute.`)
        : h('ol', { class: 'steps' },
          h('li', null, h('b', null, 'Open the print dialog'), ' with the button below (Google Chrome or Microsoft Edge).'),
          h('li', null, 'Destination: ', h('b', null, 'Save as PDF'), '. The paper size is set by the document to ', h('b', null, `${f.w} × ${f.h} mm`), '.'),
          h('li', null, 'More settings: Margins ', h('b', null, 'None'), ', Scale ', h('b', null, '100%'), ', ', h('b', null, 'Background graphics ON'), ', headers and footers OFF.'),
          h('li', null, 'Or build an image-based PDF right here with the button below.')),
      h('div', { class: 'span-row export-actions' }, dpiSel, buildBtn, pngBtn),
      progress,
      inArt ? null : h('p', { class: 'hint' }, 'The print dialog gives vector text. For an exact, automated export with 300 DPI PNGs, run the export script described in the README.'),
      h('h3', null, 'Preflight'), preflightList(items));
    const buttons = [{ label: 'Save project file (.json)', onclick: () => { saveProjectFile(); return false; } }];
    if (!inArt) buttons.push({ label: 'Open print dialog → Save as PDF', cls: 'primary', onclick: () => { setTimeout(() => WP.printIssue(S.issue), 50); } });
    buttons.push({ label: 'Close' });
    modal('Export print-ready PDF', body, buttons, { wide: true });
  }

  /** A drop-down of the planned editions; with `own`, a first entry for a destination typed by hand. */
  function editionSelect(current, own) {
    const opts = (own ? [h('option', { value: '' }, 'Your own destination (type it below)')] : []).concat(WP.EDITIONS.map((e) => h('option', { value: e.key }, e.label)));
    const sel = h('select', { 'aria-label': 'Edition' }, opts); sel.value = current ? current.key : (own ? '' : WP.EDITIONS[0].key);
    return sel;
  }
  function newIssueDialog() {
    const cur = WP.editionOf(S.issue);
    const pick = { design: S.issue ? S.issue.design : WP.DEFAULT_DESIGN, format: S.issue ? S.issue.format : 'broadsheet', edition: cur ? cur.key : WP.EDITIONS[0].key };
    const esel = editionSelect(cur, false); esel.addEventListener('change', () => { pick.edition = esel.value; });
    const fsel = h('select', null, Object.values(WP.FORMATS).map((x) => h('option', { value: x.key }, `${x.name} — ${x.w} × ${x.h} mm`)));
    fsel.value = pick.format; fsel.addEventListener('change', () => { pick.format = fsel.value; });
    const cardsHost = h('div', null);
    const drawCards = () => cardsHost.replaceChildren(designCards(pick.design, pick.format, (k) => { pick.design = k; drawCards(); }, 150));
    drawCards();
    const go = () => resetIssue(pick.design, pick.format, pick.edition);
    const library = (WP.LIBRARY || []).length ? h('div', { class: 'library' },
      h('h3', null, 'Open a written issue'),
      libraryCards({ format: () => pick.format, after: closeModal }),
      h('h3', null, 'Or start a blank issue')) : null;
    modal('New issue', h('div', null,
      h('p', { class: 'muted' }, 'Either opens in place of the issue on screen; save your project file first if you want to keep it.'),
      library,
      h('label', { class: 'field' }, h('span', null, 'Edition'), esel),
      cardsHost,
      h('label', { class: 'field' }, h('span', null, 'Page format'), fsel)),
      [{ label: 'Cancel' }, { label: 'Save current file, then new', onclick: () => { WP.storage.download(S.issue).then(go).catch((e) => toast(e.message || 'Could not save the file')); } }, { label: 'New issue', cls: 'primary', onclick: go }], { wide: true });
  }
  /** The written issues: one card per issue with the edition's colour and number, and a button for each design it can open in. */
  function libraryCards(opts) {
    const o = Object.assign({ format: null, compact: false, after: null }, opts || {});
    const curDesign = S.issue ? S.issue.design : WP.DEFAULT_DESIGN;
    const fmt = () => (typeof o.format === 'function' ? o.format() : o.format) || (S.issue ? S.issue.format : 'broadsheet');
    return h('div', { class: 'lib-cards' + (o.compact ? ' compact' : '') }, (WP.LIBRARY || []).map((e) => {
      const ed = WP.EDITIONS.find((x) => x.key === e.edition);
      const designs = Object.keys(e.files).map((k) => {
        const d = WP.DESIGNS[k]; const name = d ? d.name : k;
        return h('button', { class: 'btn sm' + (k === curDesign ? ' primary' : ''), title: `Open ${e.title} in the ${name} design`, onclick: () => { openLibraryIssue(e, k, fmt()); if (o.after) o.after(); } }, o.compact ? name : 'Open in ' + name);
      });
      return h('div', { class: 'lib-card' },
        h('div', { class: 'lib-swatch', style: `background:${ed ? ed.accent : '#444'}` }, ed ? ed.no.slice(-2) : '·'),
        h('div', { class: 'lib-text' }, h('b', null, e.title), h('p', { class: 'muted' }, e.note)),
        h('div', { class: 'lib-designs' }, designs));
    }));
  }
  function libraryDialog() {
    finishEdit();
    if (!(WP.LIBRARY || []).length) { toast('No written issues yet'); return; }
    modal('Written issues', h('div', null,
      h('p', { class: 'muted' }, 'Issues that have been researched, written and laid out, all 16 pages. Pick the design to open one in; you can switch designs afterwards in the issue settings. Opening replaces what is on screen, so save your project file first if you want to keep it.'),
      libraryCards({ after: closeModal })),
      [{ label: 'Save current file first', onclick: () => { saveProjectFile(); return false; } }, { label: 'Close' }], { wide: true });
  }
  /** True for an issue whose front page still carries the template's placeholder headline: nothing written yet. */
  function isBlankIssue(issue) {
    const p = issue && issue.pages && issue.pages[0];
    return !!(p && p.blocks.some((b) => b.type === 'headline' && /Headline of the story people will tell|The night a volcano swallowed/.test(String(b.text || ''))));
  }
  /** While a blank template is on screen and a written issue exists, say so above the page. */
  function offerWrittenIssue() {
    const n = dom.notice; if (!n || !S.issue) return;
    const I = S.issue; const ed = WP.editionOf(I);
    const lib = WP.LIBRARY || [];
    const entry = lib.find((e) => ed && e.edition === ed.key) || lib[0];
    if (!entry || !isBlankIssue(I) || S.noticeDismissed) { n.hidden = true; return; }
    n.replaceChildren(h('span', { class: 'lib-mark' }),
      h('span', null, h('b', null, entry.title), ' is written and laid out. The page on screen is still the blank template.'),
      h('button', { class: 'btn sm primary', onclick: () => openLibraryIssue(entry, I.design, I.format) }, `Open it in ${WP.designOf(I).name}`),
      h('button', { class: 'btn sm', onclick: libraryDialog }, 'Choose a design'),
      h('button', { class: 'btn xs', title: 'Hide this', onclick: () => { S.noticeDismissed = true; n.hidden = true; } }, '✕'));
    n.hidden = false;
  }
  /** Load one of the written issues that ship with the designer, in the design (and page size) the user picked. */
  async function openLibraryIssue(entry, design, format) {
    const file = entry.files[design] || Object.values(entry.files)[0];
    try {
      const res = await fetch(file, { cache: 'no-cache' });
      if (!res.ok) throw new Error(`Could not load ${entry.title} (${res.status})`);
      let data = WP.migrate(await res.json());
      if (!data.pages || !Array.isArray(data.pages)) throw new Error('That issue file is not valid.');
      S.libraryRevision = data.library ? data.library.revision : null;
      if (format && data.format !== format) data = WP.rescaleIssue(data, format);
      applyIssue(data); autosave();
      const frames = data.pages.flatMap((pg) => pg.blocks || []).filter((b) => b.type === 'image');
      const empty = frames.filter((b) => !b.src).length;
      toast(`${entry.title} opened in the ${WP.designOf(data).name} design. ` + (empty
        ? `${empty} of its ${frames.length} picture frames are still waiting for their pictures; each names the file chosen for it.`
        : 'Every picture frame carries a sourced picture or a drawing made for the issue.'), 6000);
    } catch (e) { toast(e.message || 'Could not open that issue'); }
  }
  /** The library entry an issue on screen came from: by its stamp, or, for copies saved before stamps existed, by its edition. */
  function libraryEntryOf(issue) {
    const lib = WP.LIBRARY || []; if (!issue) return null;
    if (issue.library && issue.library.key) return lib.find((e) => e.key === issue.library.key) || null;
    const ed = WP.editionOf(issue);
    return (ed && lib.find((e) => e.edition === ed.key)) || null;
  }
  /** True when an issue is a copy of a library issue whose published file is now a different revision. */
  function isStaleLibraryCopy(issue) {
    if (!libraryEntryOf(issue) || !S.libraryRevision) return false;
    return !(issue.library && issue.library.revision === S.libraryRevision);
  }
  /** A restored copy of a written issue may be older than the file now published with the designer: load the new version,
      or offer it when the copy has edits of its own (or predates the revision stamps, so that edits cannot be ruled out). */
  async function refreshFromLibrary() {
    const entry = libraryEntryOf(S.issue); if (!entry || isBlankIssue(S.issue)) return false;
    const file = entry.files[S.issue.design] || Object.values(entry.files)[0];
    let data = null;
    try { const res = await fetch(file, { cache: 'no-cache' }); if (res.ok) data = await res.json(); } catch (e) { /* offline: keep the copy */ }
    if (!data || !Array.isArray(data.pages) || !data.library) return false;
    S.libraryRevision = data.library.revision;
    const have = S.issue.library && S.issue.library.revision;
    if (have === data.library.revision || S.issue.declinedRevision === data.library.revision) return false;
    let fresh = WP.migrate(data);
    if (S.issue.format && fresh.format !== S.issue.format) fresh = WP.rescaleIssue(fresh, S.issue.format);
    const load = () => { applyIssue(fresh); autosave(); };
    if (have && !S.issue.edited) {
      load(); toast(`${entry.title} was republished since you last opened it: the new version is now on screen.`, 7000); return true;
    }
    modal(`A newer version of ${entry.title}`,
      h('p', null, `${entry.title} has been republished since this copy was saved${S.issue.edited ? ', and this copy has edits of your own' : ''}. Load the new version, or keep this copy?`),
      [{ label: 'Keep this copy', onclick: () => { S.issue.declinedRevision = data.library.revision; autosave(); } },
       { label: 'Load the new version', cls: 'primary', onclick: load }]);
    return false;
  }
  function resetIssue(design, format, edition) {
    applyIssue(WP.buildDefaultIssue(format || (S.issue ? S.issue.format : 'broadsheet'), design || (S.issue ? S.issue.design : WP.DEFAULT_DESIGN), edition));
    autosave(); toast(`New 16-page issue: ${S.issue.issueNo} · ${WP.titleCase(S.issue.destination)} in the ${WP.designOf(S.issue).name} design`);
  }

  function helpDialog() {
    const rows = [['Double-click a text block', 'Edit text in place (Esc to finish)'], ['Double-click an image', 'Choose a picture'], ['Drag / drag handles', 'Move / resize (Shift: keep direction or ratio, Alt: no snapping)'], ['Arrow keys', 'Nudge 1 mm (Shift 5 mm, Alt 0.1 mm)'], ['Delete', 'Remove block'], ['Ctrl+D', 'Duplicate block'], ['Ctrl+C / X / V', 'Copy, cut, paste blocks (also across pages); paste a picture from the clipboard'], ['Ctrl+Z / Ctrl+Shift+Z', 'Undo / redo'], ['Ctrl+S', 'Download project file'], ['Ctrl+P', 'Export PDF'], ['Issue settings → Edition', 'Pick one of the twelve planned editions: number, destination, date and colour fill in'], ['Issue settings → Design', 'Switch between the four designs at any time'], ['Page Up / Page Down', 'Previous / next page'], ['+ / − / 0', 'Zoom in / out / fit']];
    modal('Keyboard & mouse', h('table', { class: 'keys' }, rows.map(([k, v]) => h('tr', null, h('td', null, h('kbd', null, k)), h('td', null, v)))), [{ label: 'Close' }]);
  }

  /* ---------------- boot ---------------- */
  function bindDom() {
    Object.assign(dom, {
      canvas: $('#canvas'), pageWrap: $('#page-wrap'), overlay: $('#overlay'), guides: $('#guides'), snaplines: $('#snaplines'), selbox: $('#selbox'),
      thumbs: $('#thumbs'), pageCount: $('#page-count'), props: $('#props'), propsTitle: $('#props-title'), toasts: $('#toasts'), editHint: $('#edit-hint'),
      undoBtn: $('#undo'), redoBtn: $('#redo'), zoomLabel: $('#zoom-label'), pageLabel: $('#page-label'), formatLabel: $('#format-label'), saveState: $('#save-state'),
      guidesBtn: $('#toggle-guides'), snapBtn: $('#toggle-snap'), newsprintBtn: $('#toggle-newsprint'), issueNo: $('#issue-no'), destination: $('#destination'),
      imgInput: $('#img-input'), fileInput: $('#file-input'), palette: $('#palette'), notice: $('#notice')
    });
    dom.pageWrap.addEventListener('pointerdown', onPointerDown);
    dom.pageWrap.addEventListener('pointermove', onPointerMove);
    dom.pageWrap.addEventListener('pointerup', onPointerUp);
    dom.pageWrap.addEventListener('pointercancel', onPointerUp);
    dom.pageWrap.addEventListener('dblclick', onDblClick);
    dom.canvas.addEventListener('pointerdown', (e) => { if (e.target === dom.canvas) select(null); });
    dom.canvas.addEventListener('dragover', (e) => { e.preventDefault(); dom.canvas.classList.add('dropping'); });
    dom.canvas.addEventListener('dragleave', () => dom.canvas.classList.remove('dropping'));
    dom.canvas.addEventListener('drop', onDrop);
    dom.canvas.addEventListener('wheel', (e) => { if (!e.ctrlKey && !e.metaKey) return; e.preventDefault(); setZoom(S.zoom * (e.deltaY < 0 ? 1.1 : 1 / 1.1)); }, { passive: false });
    document.addEventListener('keydown', onKey);
    document.addEventListener('paste', onPaste);
    dom.undoBtn.onclick = undo; dom.redoBtn.onclick = redo;
    $('#zoom-in').onclick = () => setZoom(S.zoom * 1.15); $('#zoom-out').onclick = () => setZoom(S.zoom / 1.15); $('#zoom-fit').onclick = () => zoomFit(); $('#zoom-width').onclick = () => zoomFit(true);
    dom.guidesBtn.onclick = () => { S.guides = !S.guides; renderGuides(); renderTopbar(); };
    dom.snapBtn.onclick = () => { S.snap = !S.snap; renderTopbar(); };
    dom.newsprintBtn.onclick = () => { S.newsprint = !S.newsprint; renderCanvas(); renderThumbs(); renderTopbar(); };
    $('#prev-page').onclick = () => goPage(S.cur - 1); $('#next-page').onclick = () => goPage(S.cur + 1);
    $('#btn-issues').onclick = libraryDialog; $('#btn-new').onclick = newIssueDialog; $('#btn-open').onclick = () => dom.fileInput.click(); $('#btn-save').onclick = saveProjectFile;
    $('#btn-preflight').onclick = preflightDialog; $('#btn-export').onclick = exportDialog; $('#btn-help').onclick = helpDialog;
    $('#btn-template').onclick = templateChooser; $('#btn-add-page').onclick = () => addPages(1); $('#btn-add-4').onclick = () => addPages(4);
    dom.issueNo.addEventListener('input', () => { S.issue.issueNo = dom.issueNo.value; commitSoon(); renderCanvas(); scheduleThumbs(); });
    dom.destination.addEventListener('input', () => { S.issue.destination = dom.destination.value; commitSoon(); renderCanvas(); scheduleThumbs(); });
    dom.imgInput.addEventListener('change', () => { const f = dom.imgInput.files[0]; if (f) placeImage(f, dom.imgInput.dataset.target || null); dom.imgInput.value = ''; });
    dom.fileInput.addEventListener('change', () => { const f = dom.fileInput.files[0]; if (f) openProjectFile(f); dom.fileInput.value = ''; });
    window.addEventListener('resize', () => renderCanvas());
    window.addEventListener('beforeunload', () => { if (S.commitTimer) commit(); });

    // Block palette
    const groups = {};
    Object.entries(WP.BLOCKS).forEach(([type, d]) => { (groups[d.group] = groups[d.group] || []).push([type, d]); });
    Object.entries(groups).forEach(([g, items]) => {
      dom.palette.append(h('div', { class: 'pal-group' }, g));
      const row = h('div', { class: 'pal-row' });
      items.forEach(([type, d]) => row.append(h('button', { class: 'pal-btn', title: 'Add ' + d.label, onclick: () => addBlock(type) }, h('span', { class: 'pal-icon' }, d.icon), h('span', null, d.label))));
      dom.palette.append(row);
    });
  }

  async function boot() {
    // Headless / clean print mode: index.html?print=1 with an injected issue (export script) or the autosaved issue.
    if (/[?&]print=1/.test(location.search)) {
      const injected = window.__WP_PRINT_ISSUE__;
      const issue = injected ? WP.migrate(injected) : (await WP.storage.load());
      document.body.classList.add('print-mode');
      if (!issue) { document.body.textContent = 'No issue to print.'; return; }
      await WP.preparePrint(issue);
      document.documentElement.dataset.printReady = '1';
      return;
    }
    bindDom();
    let saved = null;
    try { saved = await WP.storage.load(); } catch (e) { /* ignore */ }
    S.issue = saved && saved.issue ? WP.migrate(saved.issue) : WP.buildDefaultIssue('broadsheet');
    if (!S.issue.pages.length) S.issue = WP.buildDefaultIssue('broadsheet');
    S.snapshot = snapshot();
    renderAll(); updateHistoryButtons(); offerWrittenIssue();
    requestAnimationFrame(() => zoomFit(true));
    document.fonts && Promise.all([WP.loadDesignFonts(S.issue), document.fonts.ready]).then(() => { renderCanvas(); renderThumbs(); });
    const inArt = WP.cloud.inArtifact();
    dom.saveState.textContent = saved ? 'Restored your last session' : inArt ? 'New issue' : 'New issue · autosaves in this browser';
    if (saved) { try { await refreshFromLibrary(); } catch (e) { /* keep the restored copy */ } }
    if (!saved && (WP.LIBRARY || []).length) {
      // first visit: show the newest written issue, not an empty template
      await openLibraryIssue(WP.LIBRARY[WP.LIBRARY.length - 1], S.issue.design, S.issue.format);
      setTimeout(() => toast('Double-click any text to edit it. Written issues is in the top bar; New starts a blank issue.', 6000), 600);
    } else if (!saved) setTimeout(() => toast('Welcome. Double-click any text to edit it. Click an empty part of the page for issue settings.', 5000), 600);
    if (inArt) {
      dom.saveState.textContent += ' · connecting to your account…';
      WP.cloud.init().then(async () => {
        if (!WP.cloud.canAutosave()) { dom.saveState.textContent = 'Not signed in to autosave · use Save to download your project file'; return; }
        let remote = null;
        try { remote = await WP.cloud.load(); } catch (e) { dom.saveState.textContent = 'Could not reach your saved issue yet'; return; }
        const localAt = saved ? saved.savedAt || 0 : 0;
        if (remote && remote.issue.pages.length && isBlankIssue(remote.issue) && !isBlankIssue(S.issue)) {
          // the account holds only an untouched template while a written issue is on screen: keep the written one
          autosave(); dom.saveState.textContent = 'Connected to your account · saves on every change';
        } else if (remote && remote.issue.pages.length && remote.issue.library && isStaleLibraryCopy(remote.issue) && !remote.issue.edited) {
          // the account holds an older, unedited copy of a written issue that has since been republished: keep the new version and let it replace the copy
          // (a copy saved before revision stamps existed cannot be told from an edited one, so it goes through the choice below)
          autosave(); dom.saveState.textContent = 'Connected to your account · saves on every change';
        } else if (remote && remote.issue.pages.length) {
          const edited = S.undo.length > 0;
          const when = new Date(remote.savedAt || 0).toLocaleString();
          if (!edited && remote.savedAt >= localAt) { applyIssue(WP.migrate(remote.issue)); dom.saveState.textContent = 'Loaded the issue saved to your account'; toast('Loaded the issue saved to your account'); if (isStaleLibraryCopy(S.issue)) refreshFromLibrary(); }
          else if (remote.savedAt > localAt || edited) {
            modal('A saved copy exists in your account', h('p', null, `Your account holds an issue saved ${when}. Load it, or keep what is on screen now (it will replace the saved copy at the next change)?`),
              [{ label: 'Keep this one' }, { label: 'Load saved copy', cls: 'primary', onclick: () => { applyIssue(WP.migrate(remote.issue)); if (isStaleLibraryCopy(S.issue)) setTimeout(refreshFromLibrary, 50); } }]);
          } else dom.saveState.textContent = 'Connected to your account · saves on every change';
        } else dom.saveState.textContent = 'Connected to your account · saves on every change';
      });
    }
  }
  WP.editor = { boot, state: S, addBlock, goPage, exportDialog, startEdit, finishEdit, select };
  document.addEventListener('DOMContentLoaded', boot);
})(window.WP);
