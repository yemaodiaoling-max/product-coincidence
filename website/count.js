// Component count for AB = A ∘ B after omitting scalar equations (Theorem A).
(() => {
  'use strict';
  const byId = id => document.getElementById(id);
  const english = document.documentElement.lang === 'en';
  const matrix = byId('matrix');
  const order = byId('order');
  const language = byId('lang');
  const alternate = language.getAttribute('href').split('#')[0];
  const superscript = '⁰¹²³⁴⁵⁶';
  const permutations = ['012', '021', '102', '120', '201', '210'];
  let n = 4;
  const omitted = new Set();

  function count() {
    const touchedRows = new Set();
    const touchedCols = new Set();
    let orders = n === 3 ? permutations : [];
    for (const k of omitted) {
      const i = Math.floor(k / n);
      const j = k % n;
      touchedRows.add(i);
      touchedCols.add(j);
      // Strict precedence automatically rules out loops and directed cycles.
      orders = orders.filter(p => p.indexOf(i) < p.indexOf(j));
    }
    const r = n - touchedRows.size;
    const s = n - touchedCols.size;
    const extra = orders.length;
    const formula = '2' + superscript[r] + ' + 2' + superscript[s] + ' − 1'
      + (n === 3 ? ' + ' + extra : '');
    return {
      rows: r, cols: s, extra, formula,
      total: 2 ** r + 2 ** s - 1 + extra,
      dimension: n * n + omitted.size,
      removed: omitted.size
    };
  }

  function render(sync = true) {
    // A 6×6 mask exceeds 32 bits. Use exact integer arithmetic below 2^36.
    let mask = 0;
    for (const k of omitted) mask += 2 ** k;
    const hash = '#d' + n + '-' + mask.toString(16);
    language.setAttribute('href', alternate + hash);
    if (sync && location.hash !== hash) {
      try { history.replaceState(history.state, '', hash); }
      catch { /* A local preview may disallow URL updates. */ }
    }
    for (let k = 0; k < matrix.children.length; k++) {
      matrix.children[k].setAttribute('aria-pressed', String(omitted.has(k)));
    }
    byId('extraNote').hidden = n !== 3;
    for (const [id, value] of Object.entries(count())) {
      byId(id).textContent = String(value);
    }
  }

  function build() {
    order.value = String(n);
    matrix.style.setProperty('--n', String(n));
    const buttons = [];
    for (let k = 0; k < n * n; k++) {
      const row = Math.floor(k / n) + 1;
      const col = k % n + 1;
      const button = document.createElement('button');
      button.type = 'button';
      button.textContent = row + ',' + col;
      button.setAttribute('aria-label', english
        ? 'Omit equation in row ' + row + ', column ' + col
        : '删去第' + row + '行第' + col + '列的等式');
      button.addEventListener('click', () => {
        if (!omitted.delete(k)) omitted.add(k);
        render();
      });
      buttons.push(button);
    }
    matrix.replaceChildren(...buttons);
  }

  function restore() {
    const parsed = /^#d([3-6])-([0-9a-f]{1,9})$/i.exec(location.hash);
    const size = parsed ? Number(parsed[1]) : 4;
    const mask = parsed ? parseInt(parsed[2], 16) : 0;
    const valid = mask < 2 ** (size * size);
    n = valid ? size : 4;
    omitted.clear();
    if (valid) {
      for (let k = 0; k < n * n; k++) {
        if (Math.floor(mask / 2 ** k) % 2) omitted.add(k);
      }
    }
    build();
    render(false);
  }

  function preset(k) {
    omitted.clear();
    if (k !== undefined) omitted.add(k);
    render();
  }
  byId('reset').addEventListener('click', () => preset());
  byId('diagonal').addEventListener('click', () => preset(0));
  byId('offdiag').addEventListener('click', () => preset(1));
  order.addEventListener('change', () => {
    n = /^[3-6]$/.test(order.value) ? Number(order.value) : 4;
    build();
    preset();
  });
  window.addEventListener('hashchange', () => {
    if (!location.hash || /^#d[3-6]-/i.test(location.hash)) restore();
  });
  restore();
})();
