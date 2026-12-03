/* =====================================================================
   FIVE HORIZONS — home.js
   collage mouse-parallax · mood picker · scroll-driven flight path
   ===================================================================== */
(function () {
  'use strict';
  var d = document, FH = window.FH || {}, $ = FH.$, $$ = FH.$$, reduce = FH.reduce;

  /* ---- collage: prints drift with the pointer, each at its own depth ---- */
  var collage = $('.collage');
  if (collage && !reduce) {
    var prints = $$('.print', collage), tx = 0, ty = 0, cx = 0, cy = 0;
    window.addEventListener('pointermove', function (e) {
      if (e.pointerType !== 'mouse') return;
      tx = (e.clientX / window.innerWidth - .5) * 2; ty = (e.clientY / window.innerHeight - .5) * 2;
    });
    (function loop() {
      cx += (tx - cx) * .07; cy += (ty - cy) * .07;
      prints.forEach(function (p) {
        var depth = parseFloat(p.getAttribute('data-depth')) || 10;
        p.style.setProperty('--mx', (cx * depth).toFixed(2) + 'px'); p.style.setProperty('--my', (cy * depth).toFixed(2) + 'px');
      });
      requestAnimationFrame(loop);
    })();
  }

  /* ---- mood picker: highlight the matching boarding pass ---- */
  var moods = $$('.mood'), tickets = $$('.ticket');
  moods.forEach(function (m) {
    m.addEventListener('click', function () {
      var on = m.getAttribute('aria-pressed') !== 'true', target = m.getAttribute('data-target');
      moods.forEach(function (x) { x.setAttribute('aria-pressed', 'false'); });
      tickets.forEach(function (t) { t.classList.remove('dim', 'hit'); });
      if (on) {
        m.setAttribute('aria-pressed', 'true');
        tickets.forEach(function (t) { t.classList.add(t.getAttribute('data-slug') === target ? 'hit' : 'dim'); });
        var hit = $('.ticket.hit'); if (hit && window.innerWidth < 960) hit.scrollIntoView({ behavior: 'smooth', block: 'center' });
      }
    });
  });

  /* ---- flight path: a dashed route through the five tickets, plane follows scroll ---- */
  var route = $('.route'), svg = $('.route-svg'), plane = $('.plane');
  if (route && svg && plane) {
    var path = $('path', svg), len = 0;
    var build = function () {
      if (window.innerWidth <= 960) return;
      var rb = route.getBoundingClientRect(), pts = tickets.map(function (t) {
        var b = t.getBoundingClientRect(); return [b.left - rb.left + b.width / 2, b.top - rb.top + b.height * .32];
      });
      svg.setAttribute('viewBox', '0 0 ' + rb.width + ' ' + rb.height);
      var dd = 'M' + pts[0][0] + ' ' + pts[0][1];
      for (var i = 1; i < pts.length; i++) {
        var a = pts[i - 1], b = pts[i], mx = (a[0] + b[0]) / 2;
        dd += ' C' + mx + ' ' + (a[1] - 90) + ' ' + mx + ' ' + (b[1] + 90) + ' ' + b[0] + ' ' + b[1];
      }
      path.setAttribute('d', dd); len = path.getTotalLength(); move();
    };
    var move = function () {
      if (!len || window.innerWidth <= 960) return;
      var rb = route.getBoundingClientRect(), vh = window.innerHeight;
      var p = Math.max(0, Math.min(1, (vh * .75 - rb.top) / (rb.height * .9 + vh * .2)));
      var l = p * len, pt = path.getPointAtLength(l), pt2 = path.getPointAtLength(Math.min(len, l + 2));
      var ang = Math.atan2(pt2.y - pt.y, pt2.x - pt.x) * 180 / Math.PI;
      plane.style.transform = 'translate(' + pt.x + 'px,' + pt.y + 'px) rotate(' + ang + 'deg)';
    };
    window.addEventListener('scroll', move, { passive: true });
    window.addEventListener('resize', build);
    window.addEventListener('load', build); build();
  }
})();
