/* Deterministic word-search generator (seeded), used by the Games block. */
window.WP = window.WP || {};
(function (WP) {
  'use strict';
  function rng(seed) { // mulberry32
    let a = (seed >>> 0) || 1;
    return function () {
      a |= 0; a = (a + 0x6D2B79F5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  const DIRS = [[1, 0], [0, 1], [1, 1], [-1, 0], [0, -1], [-1, -1], [1, -1], [-1, 1]];

  /** Returns { rows: ['ABC..', ...], placed: [...], missed: [...] } */
  WP.generateWordSearch = function (wordsText, size, seed) {
    size = Math.max(5, Math.min(30, size | 0 || 12));
    const rand = rng((seed | 0) * 7919 + size);
    const words = String(wordsText || '').split(/[,\n;]+/).map((w) => w.toUpperCase().replace(/[^A-Z]/g, '')).filter((w) => w.length >= 2 && w.length <= size);
    words.sort((a, b) => b.length - a.length);
    const grid = Array.from({ length: size }, () => Array(size).fill(''));
    const placed = [], missed = [];
    for (const word of words) {
      let ok = false;
      for (let attempt = 0; attempt < 400 && !ok; attempt++) {
        const [dx, dy] = DIRS[Math.floor(rand() * DIRS.length)];
        const x0 = Math.floor(rand() * size), y0 = Math.floor(rand() * size);
        const xe = x0 + dx * (word.length - 1), ye = y0 + dy * (word.length - 1);
        if (xe < 0 || ye < 0 || xe >= size || ye >= size) continue;
        let fits = true;
        for (let i = 0; i < word.length; i++) {
          const c = grid[y0 + dy * i][x0 + dx * i];
          if (c && c !== word[i]) { fits = false; break; }
        }
        if (!fits) continue;
        for (let i = 0; i < word.length; i++) grid[y0 + dy * i][x0 + dx * i] = word[i];
        placed.push(word); ok = true;
      }
      if (!ok) missed.push(word);
    }
    const letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
    for (let y = 0; y < size; y++) for (let x = 0; x < size; x++) if (!grid[y][x]) grid[y][x] = letters[Math.floor(rand() * 26)];
    return { rows: grid.map((r) => r.join('')), placed, missed, size };
  };
})(window.WP);
