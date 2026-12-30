/* Print-ready export (browser print → PDF) and preflight checks. */
window.WP = window.WP || {};
(function (WP) {
  'use strict';

  WP.specText = function (issue) {
    const f = WP.fmt(issue);
    const pages = issue.pages.length;
    return [
      `${issue.title} — ISSUE NO. ${issue.issueNo} · ${issue.destination}`,
      `Print specification for PRINTNEWSPAPER`,
      `Format: ${f.name}, ${f.w} × ${f.h} mm (${f.inches}), portrait`,
      `Pixel size at 300 DPI: ${f.px} per page`,
      `Pages: ${pages}${pages % 4 ? '  ⚠ must be a multiple of four' : ' (multiple of four)'}`,
      `Layout: single pages in reading order, not spreads; no bleed`,
      `Safe margin: ${issue.margin} mm (${(issue.margin / 25.4).toFixed(2)} in) on all sides — all text and essential images kept inside`,
      `File: one print-ready PDF with all pages in order, fonts embedded, images at 300 DPI`
    ].join('\n');
  };

  /** Build the print root with every page at 1:1 scale. */
  WP.buildPrintRoot = function (issue) {
    const root = document.createElement('div');
    root.id = 'print-root';
    issue.pages.forEach((p, i) => root.appendChild(WP.renderSheet(issue, i, { mode: 'print' })));
    return root;
  };

  function pageStyle(issue) {
    const f = WP.fmt(issue);
    const st = document.createElement('style');
    st.id = 'print-page-style';
    st.textContent = `@page { size: ${f.w}mm ${f.h}mm; margin: 0; }`;
    return st;
  }

  /** Render for the headless exporter or the user's print dialog. Resolves when fonts and images are ready. */
  WP.preparePrint = async function (issue) {
    document.getElementById('print-root')?.remove();
    document.getElementById('print-page-style')?.remove();
    document.head.appendChild(pageStyle(issue));
    if (WP.loadDesignFonts) await WP.loadDesignFonts(issue);   // fitted headlines are measured while the pages are built
    const root = WP.buildPrintRoot(issue);
    document.body.appendChild(root);
    document.body.classList.add('printing');
    try { await document.fonts.ready; } catch (e) { /* ignore */ }
    const imgs = [...root.querySelectorAll('img')];
    await Promise.all(imgs.map((im) => im.complete ? null : new Promise((r) => { im.onload = im.onerror = r; })));
    await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
    return root;
  };
  WP.cleanupPrint = function () {
    document.getElementById('print-root')?.remove();
    document.getElementById('print-page-style')?.remove();
    document.body.classList.remove('printing');
  };

  WP.printIssue = async function (issue) {
    await WP.preparePrint(issue);
    const done = () => { WP.cleanupPrint(); window.removeEventListener('afterprint', done); };
    window.addEventListener('afterprint', done);
    window.print();
    setTimeout(() => { if (document.body.classList.contains('printing')) done(); }, 60000);
  };

  /** Preflight: returns [{ level, page, blockId, msg }]. Needs the DOM for overflow measurement. */
  WP.preflight = function (issue) {
    const out = [];
    const f = WP.fmt(issue), m = issue.margin;
    const n = issue.pages.length;
    if (n === 0) out.push({ level: 'error', msg: 'The issue has no pages.' });
    if (n % 4) out.push({ level: 'error', msg: `Page count is ${n}. Newspapers print in multiples of four: add ${4 - (n % 4)} page${4 - (n % 4) > 1 ? 's' : ''} or remove ${n % 4}.` });
    if (![10, 12, 16, 20, 24, 28, 32].includes(n) && n % 4 === 0) out.push({ level: 'info', msg: `${n} pages. Confirm this page count is offered by your printer.` });

    // Off-screen render for measurements.
    const host = document.createElement('div');
    host.style.cssText = 'position:fixed;left:-20000px;top:0;visibility:hidden;pointer-events:none;';
    document.body.appendChild(host);
    issue.pages.forEach((p, pi) => {
      const sheet = WP.renderSheet(issue, pi, { mode: 'print' });
      host.appendChild(sheet);
      const overflow = new Set(WP.findOverflows(sheet));
      const label = WP.BLOCKS;
      let hasFolio = false;
      p.blocks.forEach((b) => {
        const name = (label[b.type] || { label: b.type }).label;
        // A picture marked `fold: true` may run to the inner edge of its page, where it meets its other half on the facing page (a left page has an even number).
        const left = b.fold && pi % 2 === 0 ? 0 : m, right = b.fold && pi % 2 === 1 ? 0 : m;
        const outside = b.x < left - 0.05 || b.y < m - 0.05 || b.x + b.w > f.w - right + 0.05 || b.y + b.h > f.h - m + 0.05;
        const offPage = b.x < 0 || b.y < 0 || b.x + b.w > f.w || b.y + b.h > f.h;
        if (offPage) out.push({ level: 'error', page: pi, blockId: b.id, msg: `${name} extends beyond the page edge and will be cut off.` });
        else if (outside) out.push({ level: b.type === 'box' || b.type === 'rule' ? 'warn' : 'error', page: pi, blockId: b.id, msg: `${name} crosses the ${m} mm safe margin. Keep text and essential images inside it.` });
        if (overflow.has(b.id)) out.push({ level: 'error', page: pi, blockId: b.id, msg: `${name} has more text than fits: trim the text, add columns, reduce the size or enlarge the box.` });
        if (b.type === 'image') {
          if (!b.src) out.push({ level: 'warn', page: pi, blockId: b.id, msg: 'Image frame is empty.' });
          else if (b.naturalW) {
            const eff = Math.round(WP.effectiveDPI(b));
            if (eff < 150) out.push({ level: 'error', page: pi, blockId: b.id, msg: `Image prints at about ${eff} DPI (300 recommended, 200 minimum). Use a larger original or a smaller frame.` });
            else if (eff < 220) out.push({ level: 'warn', page: pi, blockId: b.id, msg: `Image prints at about ${eff} DPI. 300 DPI is recommended for crisp printing.` });
          }
        }
        if (b.type === 'folio') hasFolio = true;
        if (b.type === 'body' && (b.size < 8)) out.push({ level: 'warn', page: pi, blockId: b.id, msg: `Body text is ${b.size} pt. Below 8 pt is hard to read on newsprint.` });
        if (b.type === 'wordsearch') {
          const ws = WP.generateWordSearch(b.words, b.size, b.seed);
          if (ws.missed.length) out.push({ level: 'warn', page: pi, blockId: b.id, msg: `Word search could not fit: ${ws.missed.join(', ')}. Enlarge the grid or remove words.` });
        }
      });
      if (!hasFolio && pi > 0) out.push({ level: 'info', page: pi, msg: 'No page header/footer (folio) on this page. Readers use them to find their way around.' });
      if (!p.blocks.length) out.push({ level: 'warn', page: pi, msg: 'Page is empty.' });
    });
    host.remove();
    const order = { error: 0, warn: 1, info: 2 };
    out.sort((a, b) => order[a.level] - order[b.level] || ((a.page ?? -1) - (b.page ?? -1)));
    return out;
  };

  /** Effective print resolution of an image block, in DPI, at the smaller of the two axes that matter for the chosen fit. */
  WP.effectiveDPI = function (b) {
    if (!b.src || !b.naturalW || !b.naturalH) return 0;
    const capH = b.showCaption ? Math.min(b.h * 0.25, 10) : 0;
    const fw = b.w, fh = Math.max(1, b.h - capH);
    const scaleCover = Math.max(fw / b.naturalW, fh / b.naturalH);     // mm per source pixel
    const scaleContain = Math.min(fw / b.naturalW, fh / b.naturalH);
    const mmPerPx = b.fit === 'contain' ? scaleContain : scaleCover;
    return 25.4 / mmPerPx;
  };
})(window.WP);
