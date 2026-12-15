/* Sourced 1971 killing-fields map, East Bengal Renaissance. Reads the page language (bn/en). */
(function () {
  'use strict';
  var base = new URL('.', document.currentScript.src).href;
  var E = document.documentElement.lang === 'en';
  var $ = function (id) { return document.getElementById(id); };
  if (!$('kf-map') || typeof L === 'undefined') return;
  var BND = '০১২৩৪৫৬৭৮৯';
  var num = function (n) { var s = Number(n).toLocaleString('en-IN'); return E ? Number(n).toLocaleString('en-GB') : s.replace(/\d/g, function (d) { return BND[d]; }); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]; }); };
  var T = E ? {
    sites: function (n, v) { return num(n) + ' sites shown · ' + num(v) + ' with a death toll'; },
    load: 'Loading map…', fail: 'The map data did not load. All sites are in the table below.',
    killed: 'Killed (source)', none: 'No number in any source', range: 'Sources give different numbers',
    type: 'Type', date: 'Date', perp: 'Held responsible', loc: 'Location', place: 'Kind of place', accts: 'Source accounts',
    nonum: 'No number given', src: 'Source', row: 'See this site in the table', dist: ' district', upz: ' upazila',
    P: {exact: 'Coordinates given in the source', locality: 'Village, union or town named (point at its centre)', upazila: 'Within the upazila (not the exact spot)', district: 'District only (point near the district centre)'},
    tip: function (d, c) { return d + ': ' + num(c) + ' sourced sites'; }
  } : {
    sites: function (n, v) { return num(n) + 'টি স্থান দেখানো হচ্ছে · ' + num(v) + 'টিতে নিহতের সংখ্যা'; },
    load: 'মানচিত্র লোড হচ্ছে…', fail: 'মানচিত্রের ডেটা লোড হয়নি। সব স্থান নিচের সারণিতে আছে।',
    killed: 'নিহত (সূত্রে)', none: 'কোনো সূত্রে সংখ্যা নেই', range: 'সূত্রভেদে আলাদা সংখ্যা',
    type: 'ধরন', date: 'তারিখ', perp: 'দায়ী', loc: 'অবস্থান', place: 'স্থানের ধরন', accts: 'সূত্রের বিবরণ',
    nonum: 'সংখ্যা উল্লেখ নেই', src: 'সূত্র', row: 'সারণিতে এই স্থান দেখুন', dist: ' জেলা', upz: ' উপজেলা',
    P: {exact: 'সূত্রে দেওয়া স্থানাঙ্ক', locality: 'নামের গ্রাম, ইউনিয়ন বা শহর (বিন্দু তার কেন্দ্রে)', upazila: 'উপজেলার ভেতরে (হুবহু ঘটনাস্থল নয়)', district: 'শুধু জেলা (বিন্দু জেলার মাঝামাঝি)'},
    tip: function (d, c) { return d + ': সূত্রসহ ' + num(c) + 'টি স্থান'; }
  };
  var RED = '#b3261e', AMB = '#e08a1e';
  var status = $('kf-status'); status.textContent = T.load;
  var get = function (f) { return fetch(base + f).then(function (r) { if (!r.ok) throw new Error(f); return r.json(); }); };
  Promise.all([get('districts.json'), get(E ? 'sites-en.json' : 'sites.json'), get(E ? 'sources-en.json' : 'sources.json')]).then(function (res) {
    var D = res[0], S = res[1], SRC = res[2], sel = null, marks = {};
    var map = L.map('kf-map', {preferCanvas: true, zoomSnap: 0.25, minZoom: 6, maxZoom: 13, scrollWheelZoom: false});
    map.attributionControl.setPrefix('<a href="https://leafletjs.com">Leaflet</a>').addAttribution('© geoBoundaries (CC BY 4.0) · Overture Maps, © OpenStreetMap (ODbL)');
    var rend = L.canvas({padding: 0.3});
    var dl = L.geoJSON(D, {renderer: rend, style: {color: '#8c9792', weight: 0.8, fillColor: '#fbfaf5', fillOpacity: 1},
      onEachFeature: function (f, l) { var p = f.properties; l.bindTooltip(esc(T.tip(E ? p.e : p.d, p.c)), {sticky: true}); }}).addTo(map);
    map.fitBounds(dl.getBounds(), {padding: [6, 6]});
    map.setMaxBounds(dl.getBounds().pad(0.4));
    var layer = L.layerGroup().addTo(map);
    var style = function (s, on) {
      var c = 'v' in s ? RED : AMB, dist = s.p === 'district';
      return {renderer: rend, radius: on ? 9 : ('v' in s ? 6.5 : 5.5), color: on ? '#111' : (dist ? '#20211e' : '#fff'), weight: on ? 3 : (dist ? 2 : 1), fillColor: c, fillOpacity: 0.92, opacity: 1};
    };
    S.sort(function (a, b) { return ('v' in a) - ('v' in b); });
    S.forEach(function (s) {
      var m = L.circleMarker([s.y, s.x], style(s, false));
      m.bindTooltip(esc(s.n) + ('v' in s ? ' · ' + esc(s.v) : ''), {direction: 'top', offset: [0, -4]});
      m.on('click', function () { open(s); });
      marks[s.id] = m;
    });
    var src = function (k) { var x = SRC[k]; return x ? '<a href="#ref' + x[2] + '">[' + x[2] + ']</a> ' + esc(x[0]) : esc(k); };
    function open(s) {
      if (sel) marks[sel.id].setStyle(style(sel, false));
      sel = s; marks[s.id].setStyle(style(s, true)); marks[s.id].bringToFront();
      var where = [s.p === 'locality' && s.via ? s.via : '', s.u ? s.u + T.upz : '', s.d + T.dist].filter(Boolean).map(esc).join(', ');
      var vals = (s.acc || []).filter(function (a) { return 'a' in a; });
      var h = '<h3>' + esc(s.n) + '</h3><p>' + where + '</p><dl>' +
        '<dt>' + T.killed + '</dt><dd>' + ('v' in s ? '<strong>' + esc(s.v) + '</strong>' + (vals.length > 1 && s.vmin !== s.vmax ? ' (' + T.range + ')' : '') : T.none) + '</dd>' +
        (s.ty && s.ty.length ? '<dt>' + T.type + '</dt><dd>' + esc(s.ty.join(', ')) + '</dd>' : '') +
        (s.date ? '<dt>' + T.date + '</dt><dd>' + esc(s.date) + '</dd>' : '') +
        (s.perp && s.perp.length ? '<dt>' + T.perp + '</dt><dd>' + esc(s.perp.join('; ')) + '</dd>' : '') +
        '<dt>' + T.loc + '</dt><dd>' + T.P[s.p] + '</dd><dt>' + T.place + '</dt><dd>' + esc(s.k) + '</dd></dl>' +
        '<p><strong>' + T.accts + '</strong></p>' + (s.acc || []).map(function (a) {
          return '<div class="kf-acc">' + (a.t ? esc(a.t) : T.nonum) + (a.date ? ' · ' + esc(a.date) : '') + (a.perp ? '<br>' + T.perp + ': ' + esc(a.perp) : '') + (a.note ? '<br>' + esc(a.note) : '') + '<br>' + T.src + ': ' + src(a.s) + '</div>';
        }).join('') + '<p><a href="#site-' + s.id + '">' + T.row + '</a></p>';
      var c = $('kf-card'); c.innerHTML = h; c.hidden = false;
    }
    var ds = $('kf-dist'), tl = $('kf-toll');
    var names = {};
    S.forEach(function (s) { names[s.d] = 1; });
    Object.keys(names).sort(function (a, b) { return a.localeCompare(b, E ? 'en' : 'bn'); }).forEach(function (d) { var o = document.createElement('option'); o.textContent = d; ds.appendChild(o); });
    function draw(fit) {
      var F = S.filter(function (s) { return (!ds.value || s.d === ds.value) && (!tl.checked || 'v' in s); });
      layer.clearLayers(); F.forEach(function (s) { marks[s.id].addTo(layer); });
      status.textContent = T.sites(F.length, F.filter(function (s) { return 'v' in s; }).length);
      if (fit) {
        if (ds.value && F.length) map.flyToBounds(L.latLngBounds(F.map(function (s) { return [s.y, s.x]; })).pad(0.3), {maxZoom: 10, duration: 0.5});
        else if (!ds.value) map.flyToBounds(dl.getBounds(), {duration: 0.5});
      }
    }
    ds.addEventListener('change', function () { draw(true); });
    tl.addEventListener('change', function () { draw(false); });
    document.querySelector('.kf-controls').hidden = false;
    draw(false);
  }).catch(function () { status.textContent = T.fail; });
})();
