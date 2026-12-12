/* Capability layer for running inside Claude artifacts: saving files, autosave to the viewer's account,
   stored pictures. Everything degrades to plain-browser behaviour when the runtime is absent. */
window.WP = window.WP || {};
(function (WP) {
  'use strict';
  const C = { downloads: null, db: null, user: null, assets: null, uid: null, ready: null, lastPage: {}, lastMeta: null, queue: Promise.resolve(), dirty: false, status: '' };

  C.inArtifact = () => !!(window.claude && typeof window.claude.use === 'function');
  function use(name) {
    try { if (!C.inArtifact()) return Promise.resolve(null); return Promise.resolve(window.claude.use(name)).catch(() => null); }
    catch (e) { return Promise.resolve(null); }
  }

  /** Resolve the capabilities once. Never blocks the editor: callers await this when they need it. */
  C.init = function () {
    if (C.ready) return C.ready;
    C.ready = (async () => {
      if (!C.inArtifact()) return C;
      const [downloads, db, user, assets] = await Promise.all([use('downloads'), use('db'), use('user'), use('assets')]);
      C.downloads = downloads; C.db = db; C.user = user; C.assets = assets;
      if (db && user) { try { C.uid = await user.id(); } catch (e) { C.uid = null; } }
      return C;
    })();
    return C.ready;
  };
  C.canAutosave = () => !!(C.db && C.uid);
  C.projectDoc = () => C.db.doc('data/users/' + C.uid + '/project');

  /** Hand a generated file to the viewer. Resolves 'saved'; throws with a readable message otherwise. */
  C.saveFile = async function (blob, filename) {
    if (C.inArtifact()) {
      const d = C.downloads || (await use('downloads'));
      if (!d) throw new Error('Saving files is not available in this view. Open the designer in its own tab on claude.ai, signed in as its owner.');
      try { await d.save({ filename, data: blob }); return 'saved'; }
      catch (e) {
        const code = e && e.code;
        if (code === 'declined') throw new Error('Download cancelled.');
        if (code === 'too_large') throw new Error('That file is too large for this destination. Try the 150 DPI proof instead.');
        if (code === 'host_unavailable') throw new Error('This app cannot save files. Open the designer in a desktop browser to download.');
        throw new Error((e && e.message) || 'The file could not be saved.');
      }
    }
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = filename;
    document.body.appendChild(a); a.click();
    setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 1500);
    return 'saved';
  };

  /** Store a picture as an asset of the artifact; null when that is not possible. */
  C.storeImage = async function (file) {
    if (!C.assets) return null;
    try { const a = await C.assets.upload(file); return a && a.url ? { url: a.url, id: a.id } : null; }
    catch (e) { return null; }
  };

  /** Load the viewer's saved issue: { issue, savedAt } or null. */
  C.load = async function () {
    if (!C.canAutosave()) return null;
    const base = C.projectDoc();
    const snap = await base.get();
    if (!snap.exists) return null;
    const meta = Object.assign({}, snap.data());
    const pagesSnap = await base.collection('pages').get();
    const byId = {};
    pagesSnap.docs.forEach((d) => { const data = d.data() || {}; byId[d.id] = { id: d.id, blocks: Array.isArray(data.blocks) ? data.blocks : [] }; });
    const order = Array.isArray(meta.pages) ? meta.pages : Object.keys(byId);
    const issue = Object.assign({}, meta, { pages: order.map((id) => byId[id]).filter(Boolean) });
    const savedAt = meta.savedAt || 0;
    delete issue.savedAt;
    C.lastPage = {}; issue.pages.forEach((p) => { C.lastPage[p.id] = JSON.stringify(p); });
    C.lastMeta = metaString(issue);
    return { issue, savedAt };
  };
  function metaString(issue) { const m = Object.assign({}, issue, { pages: issue.pages.map((p) => p.id) }); delete m.savedAt; return JSON.stringify(m); }

  /** Save what changed since the last save: one document per page plus one for the issue. Serialised. */
  C.save = function (issue) {
    if (!C.canAutosave()) return Promise.resolve(false);
    C.pending = issue; C.dirty = true;
    C.queue = C.queue.then(async () => {
      if (!C.dirty) return true;
      C.dirty = false;
      const snapshot = JSON.parse(JSON.stringify(C.pending));
      const base = C.projectDoc(); const pages = base.collection('pages');
      let tooBig = null;
      for (const p of snapshot.pages) {
        const json = JSON.stringify(p);
        if (C.lastPage[p.id] === json) continue;
        try { await pages.doc(p.id).set({ id: p.id, blocks: p.blocks, savedAt: Date.now() }); C.lastPage[p.id] = json; }
        catch (e) { if (e && e.code === 'invalid_argument' && json.length > 200000) tooBig = snapshot.pages.indexOf(p) + 1; else throw e; }
      }
      for (const id of Object.keys(C.lastPage)) if (!snapshot.pages.find((p) => p.id === id)) { try { await pages.doc(id).delete(); } catch (e) { /* ignore */ } delete C.lastPage[id]; }
      const ms = metaString(snapshot);
      if (ms !== C.lastMeta) { const m = JSON.parse(ms); m.savedAt = Date.now(); await base.set(m); C.lastMeta = ms; }
      if (tooBig) throw new Error('Page ' + tooBig + ' is too large to save to your account (a very big picture). Download the project file to keep it.');
      return true;
    });
    return C.queue;
  };

  WP.cloud = C;
})(window.WP);
