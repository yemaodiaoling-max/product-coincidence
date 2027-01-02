(() => {
  const el = id => document.getElementById(id);
  function refresh() {
    const n = Number(el("n").value);
    const k = Number(el("k").value);
    const r = Math.min(n, Number(el("r").value));
    el("r").max = n;
    el("r").value = r;
    const lo = Math.max(0, r-k), hi = Math.min(n+k, r+3*k);
    for (const id of ["n", "r", "k"]) el(id+"v").textContent = el(id).value;
    const coord = x => 15 + 290*x/(n+k);
    el("span-rank").setAttribute("d", "M"+coord(lo)+" 18H"+coord(hi));
    el("limit").textContent = n+k;
    el("interval").textContent = lo === hi ? "s = "+lo : lo+" ≤ s ≤ "+hi;
  }
  for (const id of ["n", "r", "k"]) el(id).addEventListener("input", refresh);
  refresh();
})();
