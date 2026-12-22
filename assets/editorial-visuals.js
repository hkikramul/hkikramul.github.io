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
