// All visible labels use the page language. The live output is mathematical.
(() => {
  const el = id => document.getElementById(id);
  const knob = el("knob");
  function update() {
    const n = Number(knob.value);
    if (el("order-value")) {
      const split = el("split");
      if (Number(el("order-value").textContent) !== n) {
        split.max = n - 2;
        split.value = Math.floor(n/2);
      }
      const k = Number(split.value), l = n - k, c = (k-1)*(l-1);
      el("order-value").textContent = n;
      el("group-value").textContent = k;
      el("result").textContent = k + " + " + l + " = " + n + " · c = " + c;
      el("dim").textContent = n*n;
      el("tangent").textContent = n*n+c;
      el("multiplicity").textContent = c <= 30 ? String(2**c) : "2^" + c;
    } else if (el("error")) {
      const u = n/100;
      el("error").textContent = (1 - 17*u/25).toFixed(4);
      el("retained").textContent = (u/5).toFixed(4);
      el("result").textContent = "u = " + u.toFixed(2);
    } else if (el("bars")) {
      const delta = n === 5 ? 1 : 5*n;
      const prob = Array.from({length:25}, (_, k) =>
        (1+Math.cos(0.27 + 2*Math.PI*k*delta/25))/25).sort((a,b) => b-a);
      const score = prob.reduce((s,v,i) =>
        s+Math.abs(v-prob[i-i%5+2]),0);
      el("bars").replaceChildren(...prob.map(v => {
        const bar = document.createElement("i");
        bar.style.height = (1250*v) + "%";
        return bar;
      }));
      el("result").textContent = "k = " + n + " / 5    ·    R = " + score.toFixed(5);
    } else {
      const x = 1+n%2;
      el("first").textContent = "(" + x + ", " + x + ")";
      el("second").textContent = "(" + x + ", " + (3-x) + ")";
      el("seen1").textContent = el("seen2").textContent = String(x);
      el("result").textContent = "t = " + n;
    }
  }
  if (el("split")) el("split").addEventListener("input", update);
  knob.addEventListener("input", update);
  update();
})();
