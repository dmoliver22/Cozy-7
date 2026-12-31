/* Renders one page ("sheet") of an issue to DOM in true physical units (mm / pt).
   The same renderer is used for the editor canvas (scaled with CSS transform), thumbnails and print.
   Typefaces come from the issue's design (designs.js) through roles and CSS custom properties. */
window.WP = window.WP || {};
(function (WP) {
  'use strict';
  const esc = WP.esc;

  function textLines(raw, issue, pi) { return WP.tokens(raw, issue, pi).split(/\r?\n/); }
  function inlineHTML(raw, issue, pi) { return textLines(raw, issue, pi).map(esc).join('<br>'); }
  function smallcapsHTML(raw, issue, pi) { return textLines(raw, issue, pi).map((l) => esc(WP.titleCase(l))).join('<br>'); }
  function wordsHTML(raw, issue, pi) { return textLines(raw, issue, pi).map((l) => esc(WP.titleWords(l))).join('<br>'); }
  const smallcapsDesign = (issue) => !!WP.designOf(issue).smallcaps;
  function paragraphsHTML(raw, issue, pi, opts) {
    const lines = textLines(raw, issue, pi).filter((l) => l.trim().length);
    return lines.map((l, i) => `<p${i === 0 && opts.dropcap ? ' class="dropcap"' : ''}>${esc(l)}</p>`).join('');
  }

  function styleText(b, issue, extra) {
    const s = [];
    if (b.font) s.push(`font-family:${WP.fontOf(b.font, issue)}`);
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

  /** Fitted headlines: the size in points at which a line of type fills a width in mm. Measured on a canvas, so the typeface must have loaded (see WP.loadDesignFonts). */
  let ruler = null;
  WP.fitSize = function (line, mm, font, weight, italic, spacing) {
    ruler = ruler || document.createElement('canvas').getContext('2d');
    ruler.font = `${italic ? 'italic ' : ''}${weight || 700} 200px ${font}`;
    const w = ruler.measureText(line).width / 200 + (spacing || 0) * Math.max(0, [...line].length - 1);
    return w > 0 ? Math.floor(mm / WP.PT_TO_MM / w * 0.997 * 10) / 10 : 20;
  };
  /** Ask the browser for the faces that fitted lines are measured with. */
  WP.loadDesignFonts = (issue) => Promise.all((WP.designOf(issue).load || []).map((f) => document.fonts.load(f).catch(() => null)));
  const TIGHT = -0.018; // the letter-spacing of fitted lines, in em (paper.css: .fit-line)

  const EOT = '<div class="eot"></div>'; // zero-height end marker used to detect text overflow
  const R = {};

  R.masthead = (b, issue, pi) => {
    if (b.style === 'poster') {
      const font = WP.fontOf('masthead', issue), name = WP.tokens(b.title, issue, pi), land = WP.titleCase(issue.destination);
      const size = WP.fitSize(`${name} ${land}`, b.w, font, 800, false, TIGHT);
      return `<div class="masthead mh-poster" style="--mh-ink:${WP.colorOf(b.color || 'ink', issue)};--mh-bg:transparent"><div class="fit-line" style="font-family:${font};font-weight:800;font-size:${size}pt">${esc(name)} <span style="color:${WP.colorOf('accent', issue)}">${esc(land)}</span></div>
        <div class="mh-line"><span>${inlineHTML(b.left, issue, pi)}</span><span>${inlineHTML(b.tagline, issue, pi)}</span><span>${inlineHTML(b.right, issue, pi)}</span></div>${EOT}</div>`;
    }
    const accent = WP.colorOf('accent', issue);
    const ink = b.invert ? '#fff' : WP.colorOf(b.color || 'ink', issue);
    const style = b.style || 'classic';
    const titleFont = style === 'blackletter' ? WP.fontOf('blackletter', issue) : style === 'modern' ? WP.fontOf('label', issue) : WP.fontOf('masthead', issue);
    const weight = style === 'edition' ? 700 : style === 'modern' ? 700 : style === 'blackletter' ? 700 : 900; // 'classic' and 'wordmark' are black
    const bar = style === 'edition' ? wordsHTML : inlineHTML; // the edition nameplate sets its small lines in small capitals
    const edition = style === 'edition' ? `<div class="mh-edline">${wordsHTML(b.edition, issue, pi)}</div>` : '';
    return `<div class="masthead mh-${esc(style)}${b.invert ? ' invert' : ''}" style="--mh-ink:${ink};--mh-bg:${b.invert ? accent : 'transparent'};--accent:${accent}">
      <div class="mh-title" style="font-family:${titleFont};font-weight:${weight};font-size:${b.titleSize}pt">${inlineHTML(b.title, issue, pi)}</div>${edition}
      <div class="mh-bar"><span class="mh-left">${bar(b.left, issue, pi)}</span><span class="mh-tag">${bar(b.tagline, issue, pi)}</span><span class="mh-right">${bar(b.right, issue, pi)}</span></div>${EOT}
    </div>`;
  };

  R.sectionhead = (b, issue, pi) => {
    const col = WP.colorOf(b.color, issue), accent = WP.colorOf('accent', issue);
    const style = b.style || 'rules';
    const filled = style === 'banner' || style === 'tab';
    const bg = filled ? (b.color === 'paper' ? accent : col) : 'transparent';
    const fg = filled ? '#fff' : col;
    const sub = b.sub ? `<div class="sh-sub" style="color:${style === 'tab' ? col : fg};font-size:${Math.max(6.5, b.size * 0.45).toFixed(1)}pt">${inlineHTML(b.sub, issue, pi)}</div>` : '';
    return `<div class="sectionhead sh-${esc(style)}" style="--sh:${col};--sh-bg:${bg};--accent:${accent};text-align:${b.align}">
      <div class="sh-text" style="font-family:${WP.fontOf(b.font, issue)};font-size:${b.size}pt;color:${fg}"><span>${inlineHTML(b.text, issue, pi)}</span></div>${sub}${EOT}
    </div>`;
  };

  R.folio = (b, issue, pi) => {
    const col = WP.colorOf(b.color, issue);
    const sc = b.style === 'smallcaps';
    const txt = sc ? smallcapsHTML : inlineHTML;
    if (b.style === 'poster' && pi % 2 === 1) b = { ...b, left: b.right, right: b.left };   // left-hand pages: the page number sits at the outer edge, where the thumb is
    return `<div class="folio rule-${esc(b.rule)}${sc ? ' folio-smallcaps' : ''}${b.style === 'poster' ? ' folio-poster' : ''}" style="font-size:${b.size}pt;color:${col};--rule:${col}">
      <span class="f-left">${txt(b.left, issue, pi)}</span><span class="f-center">${txt(b.center, issue, pi)}</span><span class="f-right">${txt(b.right, issue, pi)}</span></div>`;
  };

  R.edition = (b, issue, pi) => {
    const col = WP.colorOf(b.color, issue);
    return `<div class="edition ed-${esc(b.style || 'inline')}" style="text-align:${b.align};--ed:${col}">
      <span class="ed-num" style="${b.nudge ? `margin-left:${+b.nudge}em;` : ''}font-family:${WP.fontOf(b.font, issue)};font-size:${b.size}pt;color:${col}">${inlineHTML(b.number, issue, pi)}</span><span class="ed-text" style="font-size:${(b.size * 0.3).toFixed(1)}pt">${inlineHTML(b.text, issue, pi)}</span>${EOT}</div>`;
  };

  const redWords = (html, issue) => html.replace(/\[red\]/g, `<span style="color:${WP.colorOf('accent', issue)}">`).replace(/\[\/\]/g, '</span>');
  R.fitted = (b, issue, pi) => {
    const font = WP.fontOf(b.font, issue);
    // a line that starts with = keeps the size of the line before it; [red]…[/] colours part of a line
    let last = 0;
    const lines = textLines(b.text, issue, pi).map((raw) => {
      const same = raw.startsWith('='); const l = same ? raw.slice(1) : raw;
      const plain = l.replace(/\[red\]|\[\/\]/g, '');
      last = same && last ? last : WP.fitSize(plain, b.w, font, b.weight, b.italic, TIGHT);
      if (b.maxSize && last > b.maxSize) last = b.maxSize;
      const html = redWords(esc(l), issue);
      return `<div class="fit-line" style="font-size:${last}pt">${html}</div>`;
    }).join('');
    const s = [`font-family:${font}`, `line-height:${b.leading || 0.92}`, `font-weight:${b.weight || 700}`, `text-align:${b.align || 'left'}`, `color:${WP.colorOf(b.color, issue)}`, b.italic ? 'font-style:italic' : ''].join(';');
    return `<div class="headline text-content" style="${s}">${lines}${EOT}</div>`;
  };
  R.headline = (b, issue, pi) => b.fit ? R.fitted(b, issue, pi) : R.plainHeadline(b, issue, pi);
  R.plainHeadline = (b, issue, pi) => `<div class="headline text-content" style="${styleText(b, issue)}">${redWords(inlineHTML(b.text, issue, pi), issue)}${EOT}</div>`;
  R.deck = (b, issue, pi) => `<div class="deck text-content" style="${styleText(b, issue)}">${inlineHTML(b.text, issue, pi)}${EOT}</div>`;
  R.byline = (b, issue, pi) => `<div class="byline text-content" style="${styleText(b, issue)}">${inlineHTML(b.text, issue, pi)}${EOT}</div>`;
  R.kicker = (b, issue, pi) => {
    const style = b.style || (b.rule ? 'rule' : 'plain');
    const col = WP.colorOf(b.color, issue);
    const extra = style === 'tab' ? `background:${col};color:#fff` : '';
    return `<div class="kicker k-${esc(style)}" style="--k:${col};text-align:${b.align || 'left'}"><div class="text-content" style="${styleText(b, issue, extra)}">${inlineHTML(b.text, issue, pi)}${EOT}</div></div>`;
  };

  R.dateline = (b, issue, pi) => {
    const col = WP.colorOf(b.color, issue);
    const accent = WP.colorOf('accent', issue);
    const style = b.style || 'bar';
    const sc = style === 'smallcaps';
    const txt = sc ? smallcapsHTML : inlineHTML;
    return `<div class="dateline dl-${esc(style)}" style="font-size:${b.size}pt;--dl:${col};--accent:${accent};text-align:${b.align}">
      <span class="dl-place">${txt(b.place, issue, pi)}</span><span class="dl-sep">${sc ? '·' : '—'}</span><span class="dl-date">${txt(b.date, issue, pi)}</span></div>`;
  };

  R.body = (b, issue, pi) => {
    const style = styleText(b, issue, `column-count:${b.columns};column-gap:${b.gutter}mm;column-fill:${b.fill || 'balance'};text-align:${b.justify ? 'justify' : b.align || 'left'};--pgap:${b.gap === undefined ? 0.9 : b.gap}em` +
      (b.columnRules ? `;column-rule:0.2mm solid ${WP.colorOf(b.color, issue)}` : '') + (b.hyphens === false ? ';hyphens:manual;-webkit-hyphens:manual' : '') + (b.hang ? `;--hang:${+b.hang}em` : ''));
    return `<div class="body-text text-content${b.indent ? ' indent' : ''}${b.hang ? ' hang' : ''}" lang="en" style="${style}">${paragraphsHTML(b.text, issue, pi, b)}${EOT}</div>`;
  };

  R.pullquote = (b, issue, pi) => {
    const col = WP.colorOf(b.color, issue), accent = WP.colorOf('accent', issue);
    return `<div class="pullquote pq-${esc(b.style)}" style="--pq:${col};--accent:${accent};text-align:${b.align}">
      <div class="pq-text text-content" style="font-family:${WP.fontOf(b.font, issue)};font-size:${b.size}pt;color:${col}">${inlineHTML(b.text, issue, pi)}</div>
      ${b.attribution ? `<div class="pq-attr">${(smallcapsDesign(issue) ? wordsHTML : inlineHTML)(b.attribution, issue, pi)}</div>` : ''}${EOT}</div>`;
  };

  R.stat = (b, issue, pi) => `<div class="stat" style="text-align:${b.align}">
      <div class="stat-num" style="font-size:${b.size}pt;color:${WP.colorOf(b.color, issue)}">${inlineHTML(b.number, issue, pi)}${b.unit ? `<span class="stat-unit">${inlineHTML(b.unit, issue, pi)}</span>` : ''}</div>
      <div class="stat-label">${(smallcapsDesign(issue) ? wordsHTML : inlineHTML)(b.label, issue, pi)}</div>${EOT}</div>`;

  const TREATMENTS = {
    none: '',
    engraving: 'filter:grayscale(1) contrast(1.12) brightness(1.02);',
    bw: 'filter:grayscale(1) contrast(1.38) brightness(1.02);',
    duotone: 'filter:grayscale(1) contrast(1.15);'
  };
  R.image = (b, issue, pi, opts) => {
    const treatment = b.treatment || (b.grayscale ? 'bw' : 'none');
    const accent = WP.colorOf('accent', issue);
    const inner = b.src
      ? `<img src="${b.src}" alt="" draggable="false" style="object-fit:${b.fit};object-position:${b.posX}% ${b.posY}%;${TREATMENTS[treatment] || ''}">` +
        (treatment === 'duotone' ? `<div class="duo" style="background:${accent}"></div>` : '')
      : `<div class="img-placeholder"><div><strong>${b.placeholder ? esc(b.placeholder) : 'Picture'}</strong><br>${b.w.toFixed(0)} × ${b.h.toFixed(0)} mm<br>${WP.px300(b.w)} × ${WP.px300(b.h)} px at 300 DPI<br><em>${opts && opts.mode === 'edit' ? 'Drop a file here or use the panel →' : 'No picture placed'}</em></div></div>`;
    const credit = smallcapsDesign(issue) ? wordsHTML : inlineHTML;
    const cap = b.showCaption ? `<div class="img-caption" style="font-size:${b.captionSize}pt"><span class="cap">${inlineHTML(b.caption, issue, pi)}</span>${b.credit ? ` <span class="credit">${credit(b.credit, issue, pi)}</span>` : ''}</div>` : '';
    return `<div class="image-block"><div class="img-frame" style="${b.src && b.fit === 'cover' ? 'background:none;' : ''}${b.border ? `border:${b.border}mm solid #000;` : ''}">${inner}</div>${cap}</div>`;
  };

  R.rule = (b, issue) => {
    const col = WP.colorOf(b.color, issue);
    const t = b.thickness;
    if (b.orientation === 'v') return `<div class="rule-v" style="border-left:${t}mm ${b.style} ${col};${b.style === 'double' ? `border-left-width:${t * 3}mm;` : ''}"></div>`;
    return `<div class="rule-h" style="border-top:${t}mm ${b.style} ${col};${b.style === 'double' ? `border-top-width:${t * 3}mm;` : ''}"></div>`;
  };

  const SHAPES = { rect: '', circle: 'border-radius:50%;', arch: 'border-radius:50% 50% 0 0 / 100% 100% 0 0;', pill: 'border-radius:999mm;' };
  R.box = (b, issue) => {
    const bc = WP.colorOf(b.borderColor, issue);
    let bg = `background:${b.fillAccent ? WP.colorOf('accent', issue) : b.fill};`;
    if (b.pattern === 'dots') bg += `background-image:radial-gradient(${bc}33 0.35mm, transparent 0.4mm);background-size:2.5mm 2.5mm;`;
    if (b.pattern === 'lines') bg += `background-image:repeating-linear-gradient(45deg,${bc}22 0 0.3mm,transparent 0.3mm 2.2mm);`;
    if (b.pattern === 'rules') bg += `background-image:repeating-linear-gradient(0deg,${bc}2a 0 0.25mm,transparent 0.25mm 4mm);`;
    return `<div class="box frame-${esc(b.frame)}" style="${bg}${SHAPES[b.shape] || ''}${b.border ? `border:${b.border}mm solid ${bc};` : ''}--bc:${bc}"></div>`;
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
    // rotate: turn the block about its centre (180 prints a quiz's answers upside down). The overflow check undoes it while measuring.
    const rot = Number(b.rotate) || 0;
    if (rot) { el.style.transform = `rotate(${rot}deg)`; el.dataset.rot = String(rot); }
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
    sheet.style.cssText = `width:${f.w}mm;height:${f.h}mm;${WP.designVars(issue)}`;
    sheet.dataset.page = pi;
    const d = WP.designOf(issue);
    sheet.dataset.design = d.key;
    sheet.dataset.caps = d.smallcaps ? 'small' : 'caps';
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
    const turned = [...sheetEl.querySelectorAll('.blk[data-rot]')];
    turned.forEach((el) => { el.style.transform = 'none'; });   // measure rotated blocks upright
    sheetEl.querySelectorAll('.blk').forEach((el) => {
      const marker = el.querySelector('.eot');
      if (!marker) return;
      const er = el.getBoundingClientRect(), mr = marker.getBoundingClientRect();
      let over = mr.bottom > er.bottom + tol || mr.left >= er.right - tol;
      const first = marker.parentElement.firstElementChild;
      if (!over && first && first !== marker && first.tagName !== 'BR' && getComputedStyle(first).display !== 'inline') {   // the box of a line break, or of a coloured word, says nothing about the fit
        const fr = first.getBoundingClientRect(); if (fr.top < er.top - tol) over = true; }
      if (over) out.push(el.dataset.id);
    });
    // single-line blocks (datelines, kickers, mastheads, stats) do not wrap: text wider than the box is clipped, so flag that too
    sheetEl.querySelectorAll('.blk').forEach((el) => {
      if (out.includes(el.dataset.id)) return;
      if (el.scrollWidth > el.clientWidth + 2) out.push(el.dataset.id);
    });
    // a right-aligned or centred dateline spills out to the left, where scrollWidth cannot see it: compare its parts with the box
    sheetEl.querySelectorAll('.blk .dateline').forEach((dl) => {
      const el = dl.closest('.blk');
      if (out.includes(el.dataset.id)) return;
      const er = el.getBoundingClientRect();
      if ([...dl.children].some((c) => { const r = c.getBoundingClientRect(); return r.left < er.left - tol || r.right > er.right + tol; })) out.push(el.dataset.id);
    });
    turned.forEach((el) => { el.style.transform = `rotate(${el.dataset.rot}deg)`; });
    return out;
  };
})(window.WP);
