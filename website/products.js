(() => {
  const form = document.getElementById("products");
  const fields = [...form.querySelectorAll("input")];
  const cells = document.querySelectorAll(".product-demo span");
  const status = document.getElementById("comparison");
  function update() {
    const valid = fields.every(field => field.validity.valid);
    const [a,b,c,d,e,f,g,h] = fields.map(field => field.valueAsNumber);
    const regular = [a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h];
    const entrywise = [a*e,b*f,c*g,d*h];
    const differences = regular.map((value, i) => value !== entrywise[i]);
    const count = differences.filter(Boolean).length;
    [...regular, ...entrywise].forEach((value, i) => {
      cells[i].textContent = valid ? value : "–";
      cells[i].classList.toggle("different", valid && differences[i%4]);
    });
    status.textContent = !valid ? status.dataset.invalid :
      count ? status.dataset.different + " · " + count : status.dataset.equal;
  }
  form.addEventListener("input", update);
  form.addEventListener("submit", event => event.preventDefault());
  form.addEventListener("reset", () => requestAnimationFrame(update));
  document.getElementById("same").addEventListener("click", () => {
    [1,2,0,3,4,6,0,3].forEach((value, i) => fields[i].value = value);
    update();
  });
  form.hidden = false;
  update();
})();
