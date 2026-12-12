/* Renders one page ("sheet") of an issue to DOM in true physical units (mm / pt).
   The same renderer is used for the editor canvas (scaled with CSS transform), thumbnails and print. */
window.WP = window.WP || {};
(function (WP) {
  'use strict';
  const esc = WP.esc;

  function textLines(raw, issue, pi) { return WP.tokens(raw, issue, pi).split(/\r?\n/); }
  function inlineHTML(raw, issue, pi) { return textLines(raw, issue, pi).map(esc).join('<br>'); }
  function paragraphsHTML(raw, issue, pi, opts) {
    const lines = textLines(raw, issue, pi).filter((l) => l.trim().length);
    return lines.map((l, i) => `<p${i === 0 && opts.dropcap ? ' class="dropcap"' : ''}>${esc(l)}</p>`).join('');
  }

  function styleText(b, issue, extra) {
    const s = [];
    if (b.font) s.push(`font-family:${WP.fontOf(b.font)}`);
    if (b.size) s.push(`font-size:${b.size}pt`);
    if (b.leading) s.push(`line-height:${b.leading}`);
    if (b.align) s.push(`text-align:${b.align}`);
    if (b.color) s.push(`color:${WP.colorOf(b.color, issue)}`);
    if (b.italic) s.push('font-style:italic');
    if (b.weight) s.push(`font-weight:${b.weight}`);
    if (b.upper) s.push('text-transform:uppercase');
    if (extra) s.push(extra);
    return s.join(';');
  }

  const EOT = '<div class="eot"></div>'; // zero-height end marker used to detect text overflow
  const R = {};

  R.masthead = (b, issue, pi) => {
    const accent = WP.colorOf('accent', issue);
    const ink = b.invert ? '#fff' : WP.colorOf(b.color || 'ink', issue);
    const titleFont = b.style === 'blackletter' ? WP.fontOf('blackletter') : b.style === 'modern' ? WP.fontOf('label') : WP.fontOf('headline');
    const weight = b.style === 'blackletter' ? 700 : b.style === 'modern' ? 700 : 900;
    return `<div class="masthead mh-${esc(b.style)}${b.invert ? ' invert' : ''}" style="--mh-ink:${ink};--mh-bg:${b.invert ? accent : 'transparent'};--accent:${accent}">
      <div class="mh-title" style="font-family:${titleFont};font-weight:${weight};font-size:${b.titleSize}pt">${inlineHTML(b.title, issue, pi)}</div>
      <div class="mh-bar"><span class="mh-left">${inlineHTML(b.left, issue, pi)}</span><span class="mh-tag">${inlineHTML(b.tagline, issue, pi)}</span><span class="mh-right">${inlineHTML(b.right, issue, pi)}</span></div>${EOT}
    </div>`;
  };

  R.sectionhead = (b, issue, pi) => {
    const col = WP.colorOf(b.color, issue);
    const bg = b.style === 'banner' ? (b.color === 'paper' ? WP.colorOf('accent', issue) : col) : 'transparent';
    const fg = b.style === 'banner' ? (b.color === 'paper' ? '#fff' : '#fff') : col;
    return `<div class="sectionhead sh-${esc(b.style)}" style="--sh:${col};--sh-bg:${bg};text-align:${b.align}">
      <div class="sh-text" style="font-family:${WP.fontOf(b.font)};font-size:${b.size}pt;color:${fg}">${inlineHTML(b.text, issue, pi)}</div>
      ${b.sub ? `<div class="sh-sub" style="color:${fg};font-size:${Math.max(6.5, b.size * 0.45).toFixed(1)}pt">${inlineHTML(b.sub, issue, pi)}</div>` : ''}${EOT}
    </div>`;
  };

  R.folio = (b, issue, pi) => {
    const col = WP.colorOf(b.color, issue);
    return `<div class="folio rule-${esc(b.rule)}" style="font-size:${b.size}pt;color:${col};--rule:${col}">
      <span class="f-left">${inlineHTML(b.left, issue, pi)}</span><span class="f-center">${inlineHTML(b.center, issue, pi)}</span><span class="f-right">${inlineHTML(b.right, issue, pi)}</span></div>`;
  };

  R.headline = (b, issue, pi) => `<div class="headline text-content" style="${styleText(b, issue)}">${inlineHTML(b.text, issue, pi)}${EOT}</div>`;
  R.deck = (b, issue, pi) => `<div class="deck text-content" style="${styleText(b, issue)}">${inlineHTML(b.text, issue, pi)}${EOT}</div>`;
  R.byline = (b, issue, pi) => `<div class="byline text-content" style="${styleText(b, issue)}">${inlineHTML(b.text, issue, pi)}${EOT}</div>`;
  R.kicker = (b, issue, pi) => `<div class="kicker${b.rule ? ' has-rule' : ''}" style="--k:${WP.colorOf(b.color, issue)}"><div class="text-content" style="${styleText(b, issue)}">${inlineHTML(b.text, issue, pi)}${EOT}</div></div>`;

  R.dateline = (b, issue, pi) => {
    const col = WP.colorOf(b.color, issue);
    const accent = WP.colorOf('accent', issue);
    return `<div class="dateline dl-${esc(b.style)}" style="font-size:${b.size}pt;--dl:${col};--accent:${accent};text-align:${b.align}">
      <span class="dl-place">${inlineHTML(b.place, issue, pi)}</span><span class="dl-sep">—</span><span class="dl-date">${inlineHTML(b.date, issue, pi)}</span></div>`;
  };

  R.body = (b, issue, pi) => {
    const style = styleText(b, issue, `column-count:${b.columns};column-gap:${b.gutter}mm;column-fill:${b.fill || 'balance'};text-align:${b.justify ? 'justify' : 'left'}` +
      (b.columnRules ? `;column-rule:0.2mm solid ${WP.colorOf(b.color, issue)}` : ''));
    return `<div class="body-text text-content${b.indent ? ' indent' : ''}" lang="en" style="${style};--dropfont:${WP.fontOf('headline')}">${paragraphsHTML(b.text, issue, pi, b)}${EOT}</div>`;
  };

  R.pullquote = (b, issue, pi) => {
    const col = WP.colorOf(b.color, issue), accent = WP.colorOf('accent', issue);
    return `<div class="pullquote pq-${esc(b.style)}" style="--pq:${col};--accent:${accent};text-align:${b.align}">
      <div class="pq-text text-content" style="font-family:${WP.fontOf(b.font)};font-size:${b.size}pt;color:${col}">${inlineHTML(b.text, issue, pi)}</div>
      ${b.attribution ? `<div class="pq-attr">${inlineHTML(b.attribution, issue, pi)}</div>` : ''}${EOT}</div>`;
  };

  R.stat = (b, issue, pi) => `<div class="stat" style="text-align:${b.align}">
      <div class="stat-num" style="font-size:${b.size}pt;color:${WP.colorOf(b.color, issue)}">${inlineHTML(b.number, issue, pi)}${b.unit ? `<span class="stat-unit">${inlineHTML(b.unit, issue, pi)}</span>` : ''}</div>
      <div class="stat-label">${inlineHTML(b.label, issue, pi)}</div>${EOT}</div>`;

  R.image = (b, issue, pi, opts) => {
    const inner = b.src
      ? `<img src="${b.src}" alt="" draggable="false" style="object-fit:${b.fit};object-position:${b.posX}% ${b.posY}%;${b.grayscale ? 'filter:grayscale(1);' : ''}">`
      : `<div class="img-placeholder"><div><strong>Image</strong><br>${b.w.toFixed(0)} × ${b.h.toFixed(0)} mm<br>${WP.px300(b.w)} × ${WP.px300(b.h)} px at 300 DPI<br><em>${opts && opts.mode === 'edit' ? 'Drop a file here or use the panel →' : 'No image placed'}</em></div></div>`;
    const cap = b.showCaption ? `<div class="img-caption" style="font-size:${b.captionSize}pt"><span class="cap">${inlineHTML(b.caption, issue, pi)}</span>${b.credit ? ` <span class="credit">${inlineHTML(b.credit, issue, pi)}</span>` : ''}</div>` : '';
    return `<div class="image-block"><div class="img-frame" style="${b.border ? `border:${b.border}mm solid #000;` : ''}">${inner}</div>${cap}</div>`;
  };

  R.rule = (b, issue) => {
    const col = WP.colorOf(b.color, issue);
    const t = b.thickness;
    if (b.orientation === 'v') return `<div class="rule-v" style="border-left:${t}mm ${b.style} ${col};${b.style === 'double' ? `border-left-width:${t * 3}mm;` : ''}"></div>`;
    return `<div class="rule-h" style="border-top:${t}mm ${b.style} ${col};${b.style === 'double' ? `border-top-width:${t * 3}mm;` : ''}"></div>`;
  };

  R.box = (b, issue) => {
    const bc = WP.colorOf(b.borderColor, issue);
    let bg = `background:${b.fill};`;
    if (b.pattern === 'dots') bg += `background-image:radial-gradient(${bc}33 0.35mm, transparent 0.4mm);background-size:2.5mm 2.5mm;`;
    if (b.pattern === 'lines') bg += `background-image:repeating-linear-gradient(45deg,${bc}22 0 0.3mm,transparent 0.3mm 2.2mm);`;
    if (b.pattern === 'rules') bg += `background-image:repeating-linear-gradient(0deg,${bc}2a 0 0.25mm,transparent 0.25mm 4mm);`;
    return `<div class="box frame-${esc(b.frame)}" style="${bg}${b.border ? `border:${b.border}mm solid ${bc};` : ''}--bc:${bc}"></div>`;
  };

  R.wordsearch = (b, issue, pi) => {
    const ws = b.grid && b.grid.rows && b.grid.size === b.size && b.grid.src === b.words ? b.grid : WP.generateWordSearch(b.words, b.size, b.seed);
    const cell = Math.min((b.w - 2) / ws.size, (b.h * 0.62) / ws.size);
    const fontPt = (cell * 0.58) / WP.PT_TO_MM;
    const rows = ws.rows.map((r) => `<tr>${[...r].map((c) => `<td style="width:${cell}mm;height:${cell}mm;font-size:${fontPt.toFixed(1)}pt">${c}</td>`).join('')}</tr>`).join('');
    const list = b.showList ? `<div class="ws-list">${ws.placed.slice().sort().map((w) => `<span>${esc(w)}</span>`).join('')}</div>` : '';
    return `<div class="wordsearch" style="--k:${WP.colorOf(b.color, issue)}">
      <div class="ws-title">${inlineHTML(b.title, issue, pi)}</div>
      ${b.intro ? `<div class="ws-intro">${inlineHTML(b.intro, issue, pi)}</div>` : ''}
      <table class="ws-grid"><tbody>${rows}</tbody></table>${list}${EOT}</div>`;
  };

  /** Render a block element. */
  WP.renderBlock = function (b, issue, pi, opts) {
    const el = document.createElement('div');
    el.className = `blk blk-${b.type}${b.locked ? ' locked' : ''}`;
    el.dataset.id = b.id;
    el.style.left = b.x + 'mm'; el.style.top = b.y + 'mm'; el.style.width = b.w + 'mm'; el.style.height = b.h + 'mm';
    const fn = R[b.type];
    el.innerHTML = fn ? fn(b, issue, pi, opts) : `<div class="unknown">Unknown block: ${esc(b.type)}</div>`;
    return el;
  };

  /** Render a full sheet (page). opts: { mode: 'edit' | 'print' | 'thumb', newsprint: bool } */
  WP.renderSheet = function (issue, pi, opts) {
    opts = opts || {};
    const f = WP.fmt(issue);
    const page = issue.pages[pi];
    const sheet = document.createElement('div');
    sheet.className = 'sheet' + (opts.newsprint && opts.mode !== 'print' ? ' newsprint' : '');
    sheet.style.width = f.w + 'mm'; sheet.style.height = f.h + 'mm';
    sheet.dataset.page = pi;
    if (page) page.blocks.forEach((b) => sheet.appendChild(WP.renderBlock(b, issue, pi, opts)));
    return sheet;
  };

  /** Returns ids of blocks whose content does not fit in their box. The sheet must be in the DOM.
      Each measurable block ends with a zero-height marker; if the marker lands below the box, or in an
      overflow column to the right of it, the text does not fit. */
  WP.findOverflows = function (sheetEl) {
    const out = [];
    const sr = sheetEl.getBoundingClientRect();
    const scale = sheetEl.offsetWidth ? sr.width / sheetEl.offsetWidth : 1;
    const tol = 1.5 * scale;
    sheetEl.querySelectorAll('.blk').forEach((el) => {
      const marker = el.querySelector('.eot');
      if (!marker) return;
      const er = el.getBoundingClientRect(), mr = marker.getBoundingClientRect();
      let over = mr.bottom > er.bottom + tol || mr.left >= er.right - tol;
      const first = marker.parentElement.firstElementChild;
      if (!over && first && first !== marker) { const fr = first.getBoundingClientRect(); if (fr.top < er.top - tol) over = true; }
      if (over) out.push(el.dataset.id);
    });
    return out;
  };
})(window.WP);
