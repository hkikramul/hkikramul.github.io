/* Interactive layer for the BSF border killings analysis.
   The page is complete without this script; it adds metric switches and
   tooltips to the yearly chart, pan/zoom and case pop-ups to the map, and
   sortable columns to the data table. */
(function () {
  'use strict';
  var dataEl = document.getElementById('bk-data');
  if (!dataEl || !window.SVGElement) return;
  var D = JSON.parse(dataEl.textContent);
  var bn = D.lang === 'bn';
  var DIG = '০১২৩৪৫৬৭৮৯';
  function num(v) { var s = Number(v).toLocaleString('en-US'); return bn ? s.replace(/\d/g, function (d) { return DIG[d]; }) : s; }
  function yl(y) { return bn ? String(y).replace(/\d/g, function (d) { return DIG[d]; }) : String(y); }
  function el(tag, attrs, parent) {
    var e = document.createElementNS('http://www.w3.org/2000/svg', tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function txt(tag, attrs, s, parent) { var e = el(tag, attrs, parent); e.textContent = s; return e; }

  /* ---------- Yearly chart ---------- */
  var box = document.getElementById('bk-chart');
  var ctl = document.getElementById('bk-ctl');
  var key = document.getElementById('bk-key');
  var title = document.getElementById('bk-f1-title');
  var f2 = document.getElementById('bk-f2');
  var metric = 'k', idx = -1, svg, tip;
  var cap1 = document.querySelector('#bk-f1 figcaption'), cap2 = f2 && f2.querySelector('figcaption'), capK = cap1 && cap1.innerHTML;
  var Y = D.Y;

  function series() {
    var out = [{ id: 'od', v: D.OD[metric] }, { id: 'ask', v: D.ASK[metric] }];
    if (metric === 'k') out.push({ id: 'gov', v: D.GOV, dash: '6 4' });
    return out;
  }

  function legend() {
    key.innerHTML = '';
    series().forEach(function (s) {
      var span = document.createElement('span');
      var i = document.createElement('i');
      i.style.background = s.dash ? 'repeating-linear-gradient(90deg,' + D.col[s.id] + ' 0 6px,transparent 6px 10px)' : D.col[s.id];
      span.appendChild(i);
      span.appendChild(document.createTextNode(D.names[s.id]));
      key.appendChild(span);
    });
  }

  var geom = {};
  function draw() {
    var W = Math.max(300, box.clientWidth || 640);
    var small = W < 520;
    var H = small ? 300 : 360;
    var pl = small ? 34 : 44, pr = 12, pt = 18, pb = 30;
    var iw = W - pl - pr, ih = H - pt - pb;
    var S = series();
    var max = 0;
    S.forEach(function (s) { s.v.forEach(function (v) { if (v != null && v > max) max = v; }); });
    var step = max > 120 ? 40 : 20;
    max = Math.ceil(max / step) * step;
    function X(i) { return pl + iw * i / (Y.length - 1); }
    function Yv(v) { return pt + ih * (1 - v / max); }
    geom = { X: X, Yv: Yv, pl: pl, iw: iw, W: W };

    svg = el('svg', { viewBox: '0 0 ' + W + ' ' + H, width: W, height: H, role: 'img', tabindex: '0', 'font-family': 'system-ui,sans-serif', 'font-size': small ? 12 : 13, fill: '#3b5148' });
    svg.setAttribute('aria-label', D.ui.title[metric] + '. ' + D.ui.hint);
    for (var v = 0; v <= max; v += step) {
      el('line', { x1: pl, x2: W - pr, y1: Yv(v), y2: Yv(v), stroke: '#c9d1cc', 'stroke-width': v ? 1 : 1.5 }, svg);
      txt('text', { x: pl - 6, y: Yv(v) + 4, 'text-anchor': 'end' }, num(v), svg);
    }
    var every = small ? 10 : 5;
    Y.forEach(function (y, i) {
      if ((i % every === 0 && y !== 2025) || y === 2026) txt('text', { x: X(i), y: H - 8, 'text-anchor': 'middle' }, yl(y) + (y === 2026 ? '*' : ''), svg);
    });
    // part-year band
    el('rect', { x: X(Y.length - 1) - iw / (Y.length - 1) / 2, y: pt, width: iw / (Y.length - 1) / 2, height: ih, fill: '#d5dcd8', opacity: 0.6 }, svg);
    el('line', { id: 'bk-x', y1: pt, y2: pt + ih, stroke: '#171914', 'stroke-width': 1, opacity: 0 }, svg);
    S.slice().reverse().forEach(function (s) {
      var d = '', pen = false;
      s.v.forEach(function (v, i) {
        if (v == null) { pen = false; return; }
        d += (pen ? 'L' : 'M') + X(i).toFixed(1) + ',' + Yv(v).toFixed(1); pen = true;
      });
      var p = el('path', { d: d, fill: 'none', stroke: D.col[s.id], 'stroke-width': 2.5, 'stroke-linejoin': 'round' }, svg);
      if (s.dash) p.setAttribute('stroke-dasharray', s.dash);
      s.v.forEach(function (v, i) {
        if (v != null) el('circle', { cx: X(i), cy: Yv(v), r: 3, fill: D.col[s.id], stroke: '#f5f7f3', 'stroke-width': 1.5, 'data-s': s.id, 'data-i': i }, svg);
      });
    });
    // peak label
    var od = D.OD[metric], pk = od.indexOf(Math.max.apply(null, od));
    txt('text', { x: X(pk) + 8, y: Yv(od[pk]) + 4, 'font-weight': 700, fill: '#203d34' }, yl(Y[pk]) + ': ' + num(od[pk]), svg);

    box.innerHTML = '';
    box.appendChild(svg);
    tip = document.createElement('div');
    tip.className = 'bk-tip';
    tip.hidden = true;
    tip.setAttribute('aria-live', 'polite');
    box.appendChild(tip);

    svg.addEventListener('pointermove', function (e) { pickX(e.clientX); });
    svg.addEventListener('pointerdown', function (e) { pickX(e.clientX); });
    svg.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') hide(); });
    svg.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
        e.preventDefault();
        show(Math.max(0, Math.min(Y.length - 1, (idx < 0 ? Y.length - 1 : idx) + (e.key === 'ArrowRight' ? 1 : -1))));
      } else if (e.key === 'Escape') hide();
    });
    svg.addEventListener('blur', hide);
    if (idx >= 0) show(idx);
  }

  function pickX(cx) {
    var r = svg.getBoundingClientRect();
    var x = (cx - r.left) * geom.W / r.width;
    show(Math.max(0, Math.min(Y.length - 1, Math.round((x - geom.pl) / geom.iw * (Y.length - 1)))));
  }

  function show(i) {
    idx = i;
    var line = svg.querySelector('#bk-x');
    line.setAttribute('x1', geom.X(i)); line.setAttribute('x2', geom.X(i)); line.setAttribute('opacity', 0.4);
    Array.prototype.forEach.call(svg.querySelectorAll('circle'), function (c) { c.setAttribute('r', +c.getAttribute('data-i') === i ? 5.5 : 3); });
    var y = Y[i];
    var h = '<b>' + yl(y) + (y === 2026 ? ' · ' + D.part : '') + '</b>';
    series().forEach(function (s) {
      var v = s.v[i];
      h += '<br><i style="background:' + D.col[s.id] + '"></i>' + D.names[s.id] + ': ' + (v == null ? D.gap : num(v));
    });
    tip.innerHTML = h;
    tip.hidden = false;
    var r = svg.getBoundingClientRect();
    var px = geom.X(i) * r.width / geom.W;
    var tw = tip.offsetWidth;
    var left = px + 14 + tw > r.width ? px - 14 - tw : px + 14;
    tip.style.transform = 'translate(' + Math.max(0, left) + 'px,8px)';
  }
  function hide() {
    idx = -1;
    if (!tip) return;
    tip.hidden = true;
    var line = svg.querySelector('#bk-x'); if (line) line.setAttribute('opacity', 0);
    Array.prototype.forEach.call(svg.querySelectorAll('circle'), function (c) { c.setAttribute('r', 3); });
  }

  if (box && ctl) {
    ['k', 'i', 'a'].forEach(function (m) {
      var b = document.createElement('button');
      b.type = 'button';
      b.textContent = D.met[m];
      b.setAttribute('aria-pressed', m === metric);
      b.addEventListener('click', function () {
        metric = m;
        Array.prototype.forEach.call(ctl.children, function (x) { x.setAttribute('aria-pressed', x === b); });
        title.textContent = D.ui.title[m];
        if (cap1 && cap2) cap1.innerHTML = m === 'k' ? capK : cap2.innerHTML;
        legend(); draw();
      });
      ctl.appendChild(b);
    });
    ctl.hidden = false;
    document.getElementById('bk-hint').hidden = false;
    if (f2) f2.hidden = true; // the switch above now covers injured and abducted
    legend(); draw();
    var rw = 0;
    if (window.ResizeObserver) new ResizeObserver(function () { var w = box.clientWidth; if (Math.abs(w - rw) > 8) { rw = w; draw(); } }).observe(box);
  }

  /* ---------- Case map ---------- */
  var mbox = document.getElementById('bk-mapbox');
  var map = document.getElementById('bk-map');
  var list = document.getElementById('bk-cases');
  if (mbox && map && list) {
    var vb0 = map.getAttribute('viewBox').split(' ').map(Number);
    var vb = vb0.slice();
    var pop = null, current = -1;
    function setVB() { map.setAttribute('viewBox', vb.join(' ')); }
    function clamp() {
      vb[2] = Math.min(vb0[2], Math.max(vb0[2] / 8, vb[2]));
      vb[3] = vb[2] * vb0[3] / vb0[2];
      vb[0] = Math.min(vb0[0] + vb0[2] - vb[2], Math.max(vb0[0], vb[0]));
      vb[1] = Math.min(vb0[1] + vb0[3] - vb[3], Math.max(vb0[1], vb[1]));
    }
    function zoom(f, cx, cy) {
      if (cx == null) { cx = vb[0] + vb[2] / 2; cy = vb[1] + vb[3] / 2; }
      var nw = vb[2] / f, nh = vb[3] / f;
      vb = [cx - (cx - vb[0]) / f, cy - (cy - vb[1]) / f, nw, nh];
      clamp(); setVB();
    }
    function toSvg(e) {
      var r = map.getBoundingClientRect();
      return [vb[0] + (e.clientX - r.left) / r.width * vb[2], vb[1] + (e.clientY - r.top) / r.height * vb[3]];
    }
    var z = document.createElement('div');
    z.className = 'bk-zoom';
    [['+', D.ui.zin, function () { zoom(1.6); }], ['−', D.ui.zout, function () { zoom(1 / 1.6); }], ['⟲', D.ui.reset, function () { vb = vb0.slice(); setVB(); }]].forEach(function (b) {
      var x = document.createElement('button');
      x.type = 'button'; x.textContent = b[0]; x.title = b[1]; x.setAttribute('aria-label', b[1]);
      x.addEventListener('click', b[2]);
      z.appendChild(x);
    });
    mbox.appendChild(z);
    var hint = document.createElement('p');
    hint.className = 'bk-hint'; hint.textContent = D.ui.maphint;
    mbox.parentNode.insertBefore(hint, mbox.nextSibling);

    map.addEventListener('wheel', function (e) {
      if (!e.ctrlKey && !e.metaKey && vb[2] === vb0[2] && e.deltaY > 0) return;
      e.preventDefault();
      var p = toSvg(e);
      zoom(e.deltaY < 0 ? 1.25 : 0.8, p[0], p[1]);
    }, { passive: false });

    // drag to pan, pinch to zoom
    var pts = {}, last = null, pinch = null, moved = 0;
    map.addEventListener('pointerdown', function (e) {
      if (e.target.closest && e.target.closest('.bk-dot')) { moved = 0; return; }
      map.setPointerCapture(e.pointerId);
      pts[e.pointerId] = [e.clientX, e.clientY]; moved = 0;
      var ids = Object.keys(pts);
      if (ids.length === 1) last = [e.clientX, e.clientY];
      if (ids.length === 2) { var a = pts[ids[0]], b = pts[ids[1]]; pinch = Math.hypot(a[0] - b[0], a[1] - b[1]); }
      map.classList.add('drag');
    });
    map.addEventListener('pointermove', function (e) {
      if (!pts[e.pointerId]) return;
      pts[e.pointerId] = [e.clientX, e.clientY];
      var ids = Object.keys(pts), r = map.getBoundingClientRect();
      if (ids.length === 2 && pinch) {
        var a = pts[ids[0]], b = pts[ids[1]], d = Math.hypot(a[0] - b[0], a[1] - b[1]);
        var p = toSvg({ clientX: (a[0] + b[0]) / 2, clientY: (a[1] + b[1]) / 2 });
        zoom(d / pinch, p[0], p[1]); pinch = d;
      } else if (ids.length === 1 && last) {
        var dx = (e.clientX - last[0]) / r.width * vb[2], dy = (e.clientY - last[1]) / r.height * vb[3];
        moved += Math.abs(e.clientX - last[0]) + Math.abs(e.clientY - last[1]);
        vb[0] -= dx; vb[1] -= dy; clamp(); setVB();
        last = [e.clientX, e.clientY];
      }
    });
    function up(e) { delete pts[e.pointerId]; if (!Object.keys(pts).length) { last = null; pinch = null; map.classList.remove('drag'); } }
    map.addEventListener('pointerup', up);
    map.addEventListener('pointercancel', up);

    function openCase(i, fromList) {
      var li = document.getElementById('bk-case-' + i);
      if (!li) return;
      current = i;
      Array.prototype.forEach.call(map.querySelectorAll('.bk-dot'), function (d) { d.classList.toggle('on', +d.getAttribute('data-i') === i); });
      Array.prototype.forEach.call(list.children, function (x) { x.classList.toggle('on', x === li); });
      if (!pop) {
        pop = document.createElement('div');
        pop.className = 'bk-pop';
        pop.setAttribute('role', 'dialog');
        pop.setAttribute('aria-live', 'polite');
        mbox.appendChild(pop);
      }
      pop.innerHTML = '<span>' + num(i + 1) + '. </span>' + li.innerHTML;
      var c = document.createElement('button');
      c.type = 'button'; c.textContent = '×'; c.setAttribute('aria-label', D.ui.close);
      c.addEventListener('click', closeCase);
      pop.appendChild(c);
      if (fromList) {
        var dot = map.querySelector('.bk-dot[data-i="' + i + '"] circle');
        if (dot) {
          var cx = +dot.getAttribute('cx'), cy = +dot.getAttribute('cy');
          vb = [cx - vb0[2] / 4, cy - vb0[3] / 4, vb0[2] / 2, vb0[3] / 2]; clamp(); setVB();
        }
        mbox.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
      }
    }
    function closeCase() {
      if (pop) { pop.remove(); pop = null; }
      var dot = map.querySelector('.bk-dot[data-i="' + current + '"]');
      Array.prototype.forEach.call(map.querySelectorAll('.bk-dot.on'), function (d) { d.classList.remove('on'); });
      Array.prototype.forEach.call(list.children, function (x) { x.classList.remove('on'); });
      if (dot) dot.focus();
      current = -1;
    }
    Array.prototype.forEach.call(map.querySelectorAll('.bk-dot'), function (d) {
      d.setAttribute('tabindex', '0');
      d.setAttribute('role', 'button');
      var t = d.querySelector('title');
      d.setAttribute('aria-label', t ? t.textContent : '');
      d.addEventListener('click', function () { if (moved < 6) openCase(+d.getAttribute('data-i'), false); });
      d.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); openCase(+d.getAttribute('data-i'), false); } });
    });
    list.addEventListener('click', function (e) {
      if (e.target.closest('a')) return;
      var li = e.target.closest('li'); if (li) openCase(+li.getAttribute('data-i'), true);
    });
    mbox.addEventListener('keydown', function (e) { if (e.key === 'Escape' && pop) closeCase(); });
  }

  /* ---------- Sortable table ---------- */
  var table = document.getElementById('bk-table');
  if (table) {
    var ths = table.tHead.rows[0].cells;
    Array.prototype.forEach.call(ths, function (th, col) {
      var b = document.createElement('button');
      b.type = 'button';
      b.textContent = th.textContent;
      b.setAttribute('aria-label', D.ui.sort + ': ' + th.textContent);
      th.textContent = ''; th.appendChild(b);
      b.addEventListener('click', function () {
        var dir = th.getAttribute('aria-sort') === 'descending' ? 'ascending' : 'descending';
        Array.prototype.forEach.call(ths, function (x) { x.removeAttribute('aria-sort'); });
        th.setAttribute('aria-sort', dir);
        var body = table.tBodies[0];
        var rows = Array.prototype.slice.call(body.rows);
        rows.sort(function (r1, r2) {
          var a = r1.cells[col].getAttribute('data-v'), c = r2.cells[col].getAttribute('data-v');
          if (a === '' && c === '') return 0;
          if (a === '') return 1;   // blanks always last
          if (c === '') return -1;
          return dir === 'ascending' ? a - c : c - a;
        });
        rows.forEach(function (r) { body.appendChild(r); });
      });
    });
  }
})();
