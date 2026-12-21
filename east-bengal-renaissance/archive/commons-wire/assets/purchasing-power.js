/* The Commons Wire: purchasing-power data story. Progressive enhancement:
   the page reads fully without this script. Adds tooltips on charts, a pay
   calculator and an editable family basket. */
(function () {
  var D;
  try { D = JSON.parse(document.getElementById('pp-data').textContent); } catch (e) { return; }
  var bn = D.lang === 'bn';
  var DIG = '০১২৩৪৫৬৭৮৯';
  function fmt(x, d) {
    var s = Number(x).toLocaleString('en-US', { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 });
    return bn ? s.replace(/[0-9]/g, function (c) { return DIG[c]; }) : s;
  }
  function tk(x) { return bn ? fmt(x) + ' টাকা' : 'Tk ' + fmt(x); }
  function pct(x) { return fmt(x) + '%'; }
  function parse(v) {
    v = String(v).replace(/[০-৯]/g, function (c) { return DIG.indexOf(c); }).replace(/[^0-9.]/g, '');
    var n = parseFloat(v); return isFinite(n) && n >= 0 ? n : 0;
  }
  function out(root, key, txt) { var el = root.querySelector('[data-o="' + key + '"]'); if (el) el.textContent = txt; }

  /* Tooltips */
  document.querySelectorAll('.pp-chart').forEach(function (box) {
    var tip = document.createElement('div');
    tip.className = 'pp-tip'; tip.hidden = true; tip.setAttribute('role', 'status');
    box.appendChild(tip);
    var hint = box.parentNode.querySelector('.pp-hint'); if (hint) hint.hidden = false;
    function show(el) {
      tip.textContent = el.getAttribute('data-tip'); tip.hidden = false;
      var b = box.getBoundingClientRect(), r = el.getBoundingClientRect();
      var x = r.left + r.width / 2 - b.left, y = r.top - b.top;
      var w = tip.offsetWidth, h = tip.offsetHeight;
      x = Math.max(0, Math.min(b.width - w, x - w / 2));
      y = y - h - 8; if (y < 0) y = r.bottom - b.top + 8;
      tip.style.transform = 'translate(' + x + 'px,' + y + 'px)';
    }
    function hide() { tip.hidden = true; }
    box.querySelectorAll('.pp-hit').forEach(function (el) {
      var t = el.querySelector('title'); if (t) t.remove();
      el.addEventListener('pointerenter', function () { show(el); });
      el.addEventListener('pointerleave', hide);
      el.addEventListener('focus', function () { show(el); });
      el.addEventListener('blur', hide);
      el.addEventListener('click', function () { show(el); });
    });
    var hits = Array.prototype.slice.call(box.querySelectorAll('.pp-hit'));
    box.addEventListener('keydown', function (e) {
      var i = hits.indexOf(document.activeElement); if (i < 0) return;
      if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
        e.preventDefault();
        var n = hits[(i + (e.key === 'ArrowRight' ? 1 : hits.length - 1)) % hits.length];
        n.focus();
      } else if (e.key === 'Escape') hide();
    });
  });

  /* Pay calculator */
  var calc = document.getElementById('pp-calc');
  if (calc) {
    calc.hidden = false;
    var pay = document.getElementById('pp-pay');
    var run = function () {
      var p = parse(pay.value), need = p * D.pf, got = p * D.wf;
      out(calc, 'need', tk(Math.round(need)));
      out(calc, 'got', tk(Math.round(got)));
      out(calc, 'short', tk(Math.round(need - got)));
    };
    pay.addEventListener('input', run); run();
  }

  /* Editable basket */
  var ctl = document.getElementById('pp-bctl');
  var tbl = document.querySelector('.pp-basket');
  if (ctl && tbl) {
    ctl.hidden = false;
    var rows = Array.prototype.slice.call(tbl.querySelectorAll('tbody tr'));
    rows.forEach(function (tr) {
      var td = tr.querySelector('td.q');
      var unit = td.textContent.replace(/^[\d০-৯,.\s]+/, '');
      var name = tr.querySelector('th').textContent;
      td.innerHTML = '';
      var inp = document.createElement('input');
      inp.type = 'number'; inp.min = '0'; inp.step = 'any'; inp.inputMode = 'decimal';
      inp.value = td.getAttribute('data-q'); inp.setAttribute('aria-label', name + ' (' + unit + ')');
      td.appendChild(inp); td.appendChild(document.createTextNode(' ' + unit));
      inp.addEventListener('input', update);
    });
    var own = document.getElementById('pp-own');
    ctl.querySelectorAll('input[name="pp-inc"]').forEach(function (r) { r.addEventListener('change', update); });
    ['pp-own0', 'pp-own1'].forEach(function (id) { document.getElementById(id).addEventListener('input', update); });
    function update() {
      var t0 = 0, t1 = 0;
      rows.forEach(function (tr) {
        var q = parse(tr.querySelector('td.q input').value);
        var c0 = q * parseFloat(tr.getAttribute('data-p0')), c1 = q * parseFloat(tr.getAttribute('data-p1'));
        tr.querySelector('.c0').textContent = fmt(Math.round(c0));
        tr.querySelector('.c1').textContent = fmt(Math.round(c1));
        t0 += c0; t1 += c1;
      });
      document.getElementById('pp-t0').textContent = fmt(Math.round(t0));
      document.getElementById('pp-t1').textContent = fmt(Math.round(t1));
      document.getElementById('pp-tc').textContent = t0 > 0 ? (t1 >= t0 ? '+' : '−') + pct(Math.abs(t1 / t0 - 1) * 100) : '–';
      var mode = (ctl.querySelector('input[name="pp-inc"]:checked') || {}).value || 'mw';
      own.hidden = mode !== 'own';
      var i0 = 8000, i1 = mode === 'mw17' ? 17000 : 12500;
      if (mode === 'own') { i0 = parse(document.getElementById('pp-own0').value); i1 = parse(document.getElementById('pp-own1').value); }
      out(ctl, 'sh0', i0 > 0 ? pct(t0 / i0 * 100) : '–');
      out(ctl, 'sh1', i1 > 0 ? pct(t1 / i1 * 100) : '–');
    }
    update();
  }
})();
