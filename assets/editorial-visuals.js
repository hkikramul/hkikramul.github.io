/* Progressive enhancement: static figures remain readable without JavaScript. */
(() => {
  document.querySelectorAll('[data-ev-calculator="reliability"]').forEach(el => {
    const q = s => el.querySelector(s);
    const r = q('[data-ev-r]'), k = q('[data-ev-k]');
    if (!r || !k) return;
    const update = () => {
      const initial = Number(r.value), count = Number(k.value);
      const after = count * initial / (1 + (count - 1) * initial);
      q('[data-ev-r-out]').textContent = initial.toFixed(2);
      q('[data-ev-k-out]').textContent = String(count);
      q('[data-ev-before]').textContent = initial.toFixed(2);
      q('[data-ev-after]').textContent = after.toFixed(2);
      q('[data-ev-bar-before]').style.width = (initial * 100) + '%';
      q('[data-ev-bar-after]').style.width = (after * 100) + '%';
    };
    r.addEventListener('input', update);
    k.addEventListener('input', update);
    q('.ev-controls').hidden = false;
    update();
  });
})();

/* Illustrative citizen-burden calculator; no data is collected or transmitted. */
(() => {
  document.querySelectorAll('[data-ev-calculator="burden"]').forEach(el => {
    const q = s => el.querySelector(s);
    const inputs = Array.from(el.querySelectorAll('input[data-burden]'));
    const fmt = n => '৳' + n.toLocaleString(el.lang === 'bn' ? 'bn-BD' : 'en-US', {maximumFractionDigits: 2});
    const update = () => {
      const v = {};
      inputs.forEach(input => {
        const n = Number(input.value);
        v[input.dataset.burden] = Number.isFinite(n) ? Math.max(0, n) : 0;
        q('[data-burden-out="' + input.dataset.burden + '"]').textContent = v[input.dataset.burden].toLocaleString(el.lang === 'bn' ? 'bn-BD' : 'en-US');
      });
      const amounts = {travel:v.visits*v.fare, lost:v.visits*v.income, other:v.fees};
      const total = Object.values(amounts).reduce((a,b)=>a+b,0);
      q('[data-burden-total]').textContent = fmt(total);
      const scale = 10*(v.fare+v.income)+v.fees;
      el.querySelectorAll('[data-projection-cost]').forEach(out => {
        const visits = Number(out.dataset.projectionCost);
        const estimate = visits*(v.fare+v.income)+v.fees;
        out.textContent = fmt(estimate);
        const bar = q('[data-projection-bar="'+visits+'"]');
        if (bar) bar.style.width = (scale ? 100*estimate/scale : 0) + '%';
      });
      Object.entries(amounts).forEach(([key, value]) => {
        q('[data-burden-amount="' + key + '"]').textContent = fmt(value);
        const width = (total ? 100*value/total : 0) + '%';
        q('[data-burden-bar="' + key + '"]').style.width = width;
        const stack = q('[data-burden-stack="' + key + '"]');
        if (stack) stack.style.width = width;
      });
    };
    inputs.forEach(input => input.addEventListener('input', update));
    q('.ev-controls').hidden = false;
    update();
  });
})();
