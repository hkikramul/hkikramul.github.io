(() => {
  const slider = document.getElementById('lasso-penalty');
  const value = document.getElementById('lambda-value');
  if (!slider || !value) return;
  const rows = Array.from(document.querySelectorAll('.coefficient'));
  const render = () => {
    const lambda = Number(slider.value);
    value.textContent = lambda.toFixed(2);
    rows.forEach(row => {
      const coef = Math.max(0, Number(row.dataset.coef) - lambda);
      row.querySelector('.coef-fill').style.width = (coef * 100).toFixed(2) + '%';
      row.querySelector('output').textContent = coef.toFixed(2);
    });
  };
  slider.addEventListener('input', render);
  render();
})();
