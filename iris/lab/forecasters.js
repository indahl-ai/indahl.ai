// Live training bars for the LAB "Qubit forecasters" section. Reads /iris/lab/forecasters.json (relayed from quantumqubitforecast.com/train).
// One row per run: name, progress bar (animated while running), training-loss sparkline. Numbers and fixed words only. Refreshes every 60 s.
(function () {
  var box = document.getElementById('forecasters-live'); if (!box) return;
  var NS = 'http://www.w3.org/2000/svg', W = 640, ROW = 34;
  var COL = { running: '#2f7de1', clean: '#2e9e5b', stopped: '#9a9a9a', discarded: '#c0504d' };
  function el(n, a, t) { var e = document.createElementNS(NS, n); for (var k in a) e.setAttribute(k, a[k]); if (t != null) e.textContent = t; return e; }
  function short(s) { return s.replace(/^ibm_kingston /, 'kingston ').replace(/ \(IBM's daily published figure\)/, ', IBM figure').replace(/ \(our own measurements\)/, ', our runs'); }
  function draw(d) {
    var runs = (d.runs || []).filter(function (r) { return r.status !== 'discarded'; });
    runs.sort(function (a, b) { return (a.status === 'running' ? 0 : 1) - (b.status === 'running' ? 0 : 1); });
    var svg = el('svg', { viewBox: '0 0 ' + W + ' ' + (runs.length * ROW + 24), width: '100%', role: 'img', 'aria-label': 'Live training progress' });
    runs.forEach(function (r, i) {
      var y = i * ROW + 4, c = COL[r.status] || '#666', tot = r.total || 1, f = Math.max(0, Math.min(1, (r.step || 0) / tot));
      svg.appendChild(el('text', { x: 0, y: y + 11, 'font-size': 11, fill: '#222' }, short(r.name).slice(0, 78)));
      svg.appendChild(el('rect', { x: 0, y: y + 15, width: 400, height: 10, rx: 3, fill: '#e6e6e6' }));
      var bar = el('rect', { x: 0, y: y + 15, width: Math.max(2, 400 * f), height: 10, rx: 3, fill: c });
      svg.appendChild(bar);
      if (r.status === 'running') {
        var pulse = el('rect', { x: 0, y: y + 15, width: 40, height: 10, rx: 3, fill: '#ffffff', opacity: 0.35 });
        pulse.appendChild(el('animate', { attributeName: 'x', from: 0, to: Math.max(0, 400 * f - 40), dur: '1.6s', repeatCount: 'indefinite' }));
        svg.appendChild(pulse);
        bar.appendChild(el('animate', { attributeName: 'opacity', values: '1;0.6;1', dur: '2s', repeatCount: 'indefinite' }));
      }
      svg.appendChild(el('text', { x: 408, y: y + 24, 'font-size': 10, fill: c }, r.status + ' ' + (r.step || 0) + '/' + tot));
      var pts = (r.train || []).filter(function (p) { return p[1] != null; });
      if (pts.length > 1) {
        var xs = pts.map(function (p) { return p[0]; }), ys = pts.map(function (p) { return p[1]; });
        var x0 = Math.min.apply(null, xs), x1 = Math.max.apply(null, xs), y0 = Math.min.apply(null, ys), y1 = Math.max.apply(null, ys);
        var path = pts.map(function (p, j) { return (j ? 'L' : 'M') + (520 + 110 * (p[0] - x0) / ((x1 - x0) || 1)).toFixed(1) + ' ' + (y + 26 - 18 * (p[1] - y0) / ((y1 - y0) || 1)).toFixed(1); }).join(' ');
        svg.appendChild(el('path', { d: path, fill: 'none', stroke: c, 'stroke-width': 1.4 }));
      }
    });
    svg.appendChild(el('text', { x: 0, y: runs.length * ROW + 20, 'font-size': 10, fill: '#666' }, 'bar = training steps done; line = training loss; updated ' + (d.updated || '').replace('T', ' ').replace('Z', ' UTC')));
    box.textContent = ''; box.appendChild(svg);
  }
  function load() { fetch('/iris/lab/forecasters.json', { cache: 'no-store' }).then(function (r) { return r.json(); }).then(draw).catch(function () { box.textContent = 'Live feed unavailable right now.'; }); }
  load(); setInterval(load, 60000);
})();
