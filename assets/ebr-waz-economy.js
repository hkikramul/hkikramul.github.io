/* Local, illustrative budget calculations only. No data are collected. */
(() => {
  const fmt = n => new Intl.NumberFormat('bn-BD', {maximumFractionDigits: 2}).format(n);
  const crore = n => fmt(n / 10000000) + ' কোটি টাকা';
  document.querySelectorAll('[data-waz-calc]').forEach(el => {
    const controls = el.querySelector('[data-waz-controls]');
    const inputs = Array.from(el.querySelectorAll('[data-waz-input]'));
    if (!controls || !inputs.length) return;
    const update = () => {
      const v = Object.fromEntries(inputs.map(input => [input.dataset.wazInput, Number(input.value)]));
      inputs.forEach(input => {
        const out = el.querySelector('[data-waz-out="' + input.dataset.wazInput + '"]');
        if (out) out.textContent = fmt(v[input.dataset.wazInput]);
      });
      const total = v.count * v.cost;
      const totalOut = el.querySelector('[data-waz-total]');
      if (totalOut) totalOut.textContent = crore(total);
      if (Number.isFinite(v.pct)) {
        const welfare = total * v.pct / 100;
        const event = total - welfare;
        el.querySelector('[data-waz-result="event"]').textContent = crore(event);
        el.querySelector('[data-waz-result="welfare"]').textContent = crore(welfare);
        el.querySelector('[data-waz-bar="event"]').style.width = (100-v.pct) + '%';
        el.querySelector('[data-waz-bar="welfare"]').style.width = v.pct + '%';
      }
    };
    inputs.forEach(input => input.addEventListener('input', update));
    update();
    controls.hidden = false;
  });
})();
