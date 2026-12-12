/* In-page rendering of finished pages to pixels (SVG foreignObject → canvas) and a tiny PDF writer.
   Used where the browser's own print dialog is not available (for example inside a sandboxed frame).
   The raster is the browser's own layout engine, so pages look exactly as on the canvas. */
window.WP = window.WP || {};
(function (WP) {
  'use strict';
  let cssPromise = null;
  const blobToDataURL = (blob) => new Promise((res, rej) => { const r = new FileReader(); r.onload = () => res(r.result); r.onerror = () => rej(r.error); r.readAsDataURL(blob); });

  /** paper.css + fonts.css with every font inlined as a data: URI, escaped for XML. Cached. */
  function inlineCss() {
    if (cssPromise) return cssPromise;
    cssPromise = (async () => {
      const [paper, fontsText] = await Promise.all([fetch('css/paper.css').then((r) => r.text()), fetch('css/fonts.css').then((r) => r.text())]);
      let fonts = fontsText;
      const urls = [...new Set([...fonts.matchAll(/url\('([^']+)'\)/g)].map((m) => m[1]))];
      await Promise.all(urls.map(async (u) => {
        const res = await fetch('css/' + u);
        if (!res.ok) throw new Error('Font file missing: ' + u);
        const data = await blobToDataURL(await res.blob());
        fonts = fonts.split(`url('${u}')`).join(`url('${data}')`);
      }));
      return (fonts + '\n' + paper).replace(/&/g, '&amp;').replace(/</g, '&lt;');
    })();
    cssPromise.catch(() => { cssPromise = null; });
    return cssPromise;
  }

  const imageCache = new Map();
  /** Pictures stored outside the page (asset URLs) must be data: URIs inside the SVG. */
  async function inlineImages(sheet) {
    const imgs = [...sheet.querySelectorAll('img')].filter((im) => im.getAttribute('src') && !/^data:/.test(im.getAttribute('src')));
    await Promise.all(imgs.map(async (im) => {
      const src = im.getAttribute('src');
      if (!imageCache.has(src)) {
        imageCache.set(src, fetch(src).then((r) => { if (!r.ok) throw new Error('image'); return r.blob(); }).then(blobToDataURL).catch(() => null));
      }
      const data = await imageCache.get(src);
      if (data) im.setAttribute('src', data); else im.remove();
    }));
  }

  /** Render one page to a canvas at the given DPI. */
  WP.rasterizePage = async function (issue, pi, dpi) {
    const css = await inlineCss();
    const f = WP.fmt(issue);
    const sheet = WP.renderSheet(issue, pi, { mode: 'print' });
    await inlineImages(sheet);
    const html = new XMLSerializer().serializeToString(sheet);
    const Wcss = f.w * 96 / 25.4, Hcss = f.h * 96 / 25.4;
    const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${Wcss}" height="${Hcss}"><foreignObject width="100%" height="100%"><div xmlns="http://www.w3.org/1999/xhtml"><style>${css}</style>${html}</div></foreignObject></svg>`;
    // A data: URL keeps the canvas untainted (a blob: URL does not, in Chromium).
    const url = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg);
    const img = new Image();
    try {
      await new Promise((res, rej) => { img.onload = res; img.onerror = () => rej(new Error(`Page ${pi + 1} could not be rendered.`)); img.src = url; });
      if (img.decode) { try { await img.decode(); } catch (e) { /* drawn anyway */ } }
      const canvas = document.createElement('canvas');
      canvas.width = Math.round(f.w / 25.4 * dpi); canvas.height = Math.round(f.h / 25.4 * dpi);
      const ctx = canvas.getContext('2d');
      ctx.fillStyle = '#ffffff'; ctx.fillRect(0, 0, canvas.width, canvas.height);
      ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
      return canvas;
    } finally { img.src = ''; }
  };

  const canvasToBlob = (canvas, type, quality) => new Promise((res, rej) => canvas.toBlob((b) => (b ? res(b) : rej(new Error('Could not encode the page image.'))), type, quality));

  /** Render every page and build a PDF. onProgress(i, n) is called before each page. Returns a Blob. */
  WP.buildRasterPDF = async function (issue, opts) {
    opts = opts || {};
    const dpi = opts.dpi || 300, quality = opts.quality || 0.9;
    const f = WP.fmt(issue);
    const pages = [];
    for (let i = 0; i < issue.pages.length; i++) {
      if (opts.onProgress) opts.onProgress(i, issue.pages.length);
      const canvas = await WP.rasterizePage(issue, i, dpi);
      const blob = await canvasToBlob(canvas, 'image/jpeg', quality);
      pages.push({ w: canvas.width, h: canvas.height, jpeg: new Uint8Array(await blob.arrayBuffer()) });
      canvas.width = canvas.height = 0;
      await new Promise((r) => setTimeout(r, 0));
    }
    return WP.writePDF(pages, f.w, f.h, { title: `${issue.title} — Issue ${issue.issueNo} ${issue.destination}` });
  };

  /** Minimal PDF writer: one JPEG per page, page boxes in exact millimetres. */
  WP.writePDF = function (pages, wMM, hMM, meta) {
    const enc = new TextEncoder();
    const parts = []; const offsets = []; let length = 0;
    const push = (chunk) => { const b = typeof chunk === 'string' ? enc.encode(chunk) : chunk; parts.push(b); length += b.length; };
    const W = (wMM / 25.4 * 72).toFixed(3), H = (hMM / 25.4 * 72).toFixed(3);
    const n = pages.length;
    const pageId = (i) => 4 + i * 3, contentId = (i) => 5 + i * 3, imageId = (i) => 6 + i * 3;
    const total = 4 + n * 3;
    const hex16 = (s) => '<FEFF' + Array.from(String(s || ''), (c) => c.charCodeAt(0).toString(16).padStart(4, '0')).join('').toUpperCase() + '>';
    const d = new Date(); const pad = (v) => String(v).padStart(2, '0');
    const date = `D:${d.getUTCFullYear()}${pad(d.getUTCMonth() + 1)}${pad(d.getUTCDate())}${pad(d.getUTCHours())}${pad(d.getUTCMinutes())}${pad(d.getUTCSeconds())}Z`;
    const addObj = (id, head, stream) => {
      offsets[id] = length; push(`${id} 0 obj\n`); push(head);
      if (stream) { push('\nstream\n'); push(stream); push('\nendstream'); }
      push('\nendobj\n');
    };
    push('%PDF-1.4\n'); push(new Uint8Array([0x25, 0xe2, 0xe3, 0xcf, 0xd3, 0x0a]));
    addObj(1, '<< /Type /Catalog /Pages 2 0 R >>');
    addObj(2, `<< /Type /Pages /Count ${n} /Kids [${pages.map((_, i) => pageId(i) + ' 0 R').join(' ')}] >>`);
    addObj(3, `<< /Title ${hex16(meta && meta.title)} /Producer (The World Post Designer) /Creator (The World Post Designer) /CreationDate (${date}) >>`);
    pages.forEach((p, i) => {
      addObj(pageId(i), `<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ${W} ${H}] /TrimBox [0 0 ${W} ${H}] /Resources << /XObject << /Im0 ${imageId(i)} 0 R >> /ProcSet [/PDF /ImageC] >> /Contents ${contentId(i)} 0 R >>`);
      const content = enc.encode(`q ${W} 0 0 ${H} 0 0 cm /Im0 Do Q`);
      addObj(contentId(i), `<< /Length ${content.length} >>`, content);
      addObj(imageId(i), `<< /Type /XObject /Subtype /Image /Width ${p.w} /Height ${p.h} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length ${p.jpeg.length} >>`, p.jpeg);
    });
    const xref = length;
    let x = `xref\n0 ${total}\n0000000000 65535 f \n`;
    for (let i = 1; i < total; i++) x += String(offsets[i]).padStart(10, '0') + ' 00000 n \n';
    push(x); push(`trailer\n<< /Size ${total} /Root 1 0 R /Info 3 0 R >>\nstartxref\n${xref}\n%%EOF\n`);
    return new Blob(parts, { type: 'application/pdf' });
  };

  /** One page as a PNG blob at the given DPI. */
  WP.pagePNG = async function (issue, pi, dpi) {
    const canvas = await WP.rasterizePage(issue, pi, dpi || 300);
    const blob = await canvasToBlob(canvas, 'image/png');
    canvas.width = canvas.height = 0;
    return blob;
  };
})(window.WP);
