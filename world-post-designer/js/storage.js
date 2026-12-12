/* Autosave (IndexedDB, with localStorage fallback) and project import/export. */
window.WP = window.WP || {};
(function (WP) {
  'use strict';
  const DB = 'world-post-designer', STORE = 'kv', KEY = 'autosave';

  function openDB() {
    return new Promise((res, rej) => {
      if (!window.indexedDB) return rej(new Error('no idb'));
      const r = indexedDB.open(DB, 1);
      r.onupgradeneeded = () => r.result.createObjectStore(STORE);
      r.onsuccess = () => res(r.result);
      r.onerror = () => rej(r.error);
    });
  }
  async function idbSet(val) {
    const db = await openDB();
    return new Promise((res, rej) => { const tx = db.transaction(STORE, 'readwrite'); tx.objectStore(STORE).put(val, KEY); tx.oncomplete = res; tx.onerror = () => rej(tx.error); });
  }
  async function idbGet() {
    const db = await openDB();
    return new Promise((res, rej) => { const tx = db.transaction(STORE, 'readonly'); const r = tx.objectStore(STORE).get(KEY); r.onsuccess = () => res(r.result); r.onerror = () => rej(r.error); });
  }

  WP.storage = {
    async save(issue, savedAt) {
      const json = JSON.stringify({ savedAt: savedAt || Date.now(), issue });
      try { await idbSet(json); return 'idb'; }
      catch (e) { try { localStorage.setItem(DB + ':' + KEY, json); return 'local'; } catch (e2) { return null; } }
    },
    /** Returns { issue, savedAt } or null. */
    async load() {
      let v = null;
      try { v = await idbGet(); } catch (e) { /* fall through */ }
      if (!v) { try { v = localStorage.getItem(DB + ':' + KEY); } catch (e) { /* ignore */ } }
      if (!v) return null;
      try { const o = JSON.parse(v); return o && o.issue ? { issue: o.issue, savedAt: o.savedAt || 0 } : (o && o.pages ? { issue: o, savedAt: 0 } : null); } catch (e) { return null; }
    },
    filename(issue, ext) { return `world-post-issue-${issue.issueNo || '000'}-${(issue.destination || 'issue').toLowerCase().replace(/[^a-z0-9]+/g, '-') || 'issue'}.${ext}`; },
    download(issue, filename) {
      const blob = new Blob([JSON.stringify(issue, null, 1)], { type: 'application/json' });
      return WP.cloud.saveFile(blob, filename || this.filename(issue, 'json'));
    },
    readFile(file) {
      return new Promise((res, rej) => {
        const r = new FileReader();
        r.onload = () => { try { res(JSON.parse(r.result)); } catch (e) { rej(new Error('That file is not a valid project file.')); } };
        r.onerror = () => rej(r.error);
        r.readAsText(file);
      });
    },
    readImage(file) {
      return new Promise((res, rej) => {
        if (!/^image\//.test(file.type)) return rej(new Error('Please choose an image file (JPG, PNG, WebP, GIF or SVG).'));
        const r = new FileReader();
        r.onload = () => {
          const img = new Image();
          img.onload = () => res({ src: r.result, naturalW: img.naturalWidth, naturalH: img.naturalHeight });
          img.onerror = () => rej(new Error('That image could not be read.'));
          img.src = r.result;
        };
        r.onerror = () => rej(r.error);
        r.readAsDataURL(file);
      });
    }
  };

  /** Bring an older or partial project up to the current schema. */
  WP.migrate = function (issue) {
    const base = WP.defaultIssue(issue.format);
    for (const k of Object.keys(base)) if (!(k in issue)) issue[k] = base[k];
    if (!WP.DESIGNS[issue.design]) issue.design = WP.DEFAULT_DESIGN;
    if (!Array.isArray(issue.pages)) issue.pages = [];
    issue.pages.forEach((p) => {
      if (!p.id) p.id = WP.uid();
      if (!Array.isArray(p.blocks)) p.blocks = [];
      p.blocks.forEach((b) => {
        const def = WP.BLOCKS[b.type];
        if (!def) return;
        // Files from before the designs existed: keep their look rather than restyle them.
        if (b.type === 'image' && 'grayscale' in b && !('treatment' in b)) { b.treatment = b.grayscale ? 'bw' : 'none'; delete b.grayscale; }
        if (b.type === 'kicker' && 'rule' in b && !('style' in b)) { b.style = b.rule ? 'rule' : 'plain'; delete b.rule; }
        const dd = WP.designOf(issue).blocks[b.type] || {};
        for (const k of Object.keys(def.defaults)) if (!(k in b)) b[k] = WP.deepClone(k in dd ? dd[k] : def.defaults[k]);
        if (!b.id) b.id = WP.uid();
      });
    });
    issue.version = WP.SCHEMA_VERSION;
    return issue;
  };
})(window.WP);
