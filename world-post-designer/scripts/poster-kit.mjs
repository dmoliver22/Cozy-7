// Small helpers for the page files of the Poster design (issues/<issue>/pages/pNN.mjs). Everything is in millimetres and points.
// A page file:  export default [ fol('Four minutes. Read it slowly.'), head(['One line', '=and another'], 10, 18, 312, 60), … ]
// head(): each line is fitted to the width; a line that starts with "=" keeps the size of the line above; [red]…[/] colours words.
export const INK = '#141211', RED = '#B5121B', CREAM = '#faf4e6', WHITE = '#ffffff';
export const fol = (mood, o = {}) => ['folio', { x: 10, y: 10, w: 312, h: 7, center: mood, ...o }];
export const flood = (x, y, w, h, fill = INK, o = {}) => ['box', { x, y, w, h, fill, ...o }];
export const head = (text, x, y, w, h, o = {}) => ['headline', { text: Array.isArray(text) ? text.join('\n') : text, x, y, w, h, ...o }];
export const set = (text, x, y, w, h, size, o = {}) => ['headline', { text: Array.isArray(text) ? text.join('\n') : text, x, y, w, h, size, fit: false, ...o }];   // headline face at a fixed size, wraps
export const deck = (text, x, y, w, h, size, o = {}) => ['deck', { text, x, y, w, h, size, ...o }];
export const text = (t, x, y, w, h, columns, o = {}) => ['body', { text: Array.isArray(t) ? t.join('\n') : t, x, y, w, h, columns, ...o }];
export const note = (t, x, y, w, h, o = {}) => ['body', { text: Array.isArray(t) ? t.join('\n') : t, x, y, w, h, columns: 1, font: 'label', size: 8.4, leading: 1.35, indent: false, gap: 0, hyphens: false, ...o }];
export const pic = (img, x, y, w, h, o = {}) => ['image', { img, x, y, w, h, caption: '', credit: '', ...o }];
export const rule = (x, y, w, o = {}) => ['rule', { x, y, w, h: 1, thickness: 0.25, color: INK, ...o }];
