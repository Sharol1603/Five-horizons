/* =====================================================================
   FIVE HORIZONS — fx.js  (destination pages)
   One canvas particle scene per destination:
   bali = fireflies · tokyo = sakura / autumn leaves · paris = champagne sparkles
   newyork = rising window lights · rome = golden dust
   Exposed controls:  FX.setMode('autumn'|'sakura')  FX.boost(true|false)
   ===================================================================== */
(function () {
  'use strict';
  var cv = document.getElementById('fx');
  if (!cv || (window.FH && window.FH.reduce)) return;
  var ctx = cv.getContext('2d');
  var dest = document.body.getAttribute('data-dest');
  var W = 0, H = 0, dpr = Math.min(window.devicePixelRatio || 1, 2), P = [], mode = 'sakura', boosted = false, running = true;
  var rnd = function (a, b) { return a + Math.random() * (b - a); };

  function resize() {
    W = window.innerWidth; H = window.innerHeight;
    cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    var base = Math.round(W * H / 24000);
    var n = Math.max(22, Math.min(base, 80));
    if (dest === 'paris' && boosted) n *= 2;
    while (P.length < n) P.push(make(true));
    P.length = n;
  }

  /* ---------- particle factories ---------- */
  function make(initial) {
    var y = initial ? rnd(0, H) : -20;
    switch (dest) {
      case 'tokyo':
        return { x: rnd(0, W), y: y, s: rnd(6, 13), vy: rnd(.35, 1), sw: rnd(.6, 1.6), ph: rnd(0, 6.28), rot: rnd(0, 6.28), vr: rnd(-.02, .02), a: rnd(.5, .95) };
      case 'bali':
        return { x: rnd(0, W), y: rnd(0, H), s: rnd(1.2, 3.4), vx: rnd(-.15, .15), vy: rnd(-.25, .1), ph: rnd(0, 6.28), sp: rnd(.01, .035), hue: Math.random() < .7 ? 'a' : 'b' };
      case 'paris':
        return { x: rnd(0, W), y: rnd(0, H), s: rnd(2, 7), ph: rnd(0, 6.28), sp: rnd(.015, .05), vy: rnd(-.08, .12), rose: Math.random() < .3 };
      case 'newyork':
        return { x: rnd(0, W), y: initial ? rnd(0, H) : H + 10, w: rnd(2, 5), h: rnd(3, 8), vy: -rnd(.15, .6), ph: rnd(0, 6.28), sp: rnd(.01, .04), c: ['#ffd23f', '#4da3ff', '#ffffff', '#ff8f6b'][Math.floor(rnd(0, 4))] };
      default: /* rome */
        return { x: rnd(0, W), y: rnd(0, H), s: rnd(.8, 2.6), vx: rnd(.05, .3), vy: rnd(-.12, .12), ph: rnd(0, 6.28), sp: rnd(.01, .03) };
    }
  }

  /* ---------- drawers ---------- */
  function petal(p) {
    p.y += p.vy; p.ph += .02; p.x += Math.sin(p.ph) * p.sw; p.rot += p.vr;
    if (p.y > H + 20 || p.x < -30 || p.x > W + 30) { Object.assign(p, make(false)); p.x = rnd(0, W); }
    ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.rot); ctx.globalAlpha = p.a;
    var pal = mode === 'sakura' ? ['#ffb7d1', '#ff8fb8', '#ffd9e6'] : ['#e8632b', '#c9381c', '#f2a03d'];
    ctx.fillStyle = pal[Math.floor(p.s) % 3];
    ctx.beginPath();
    if (mode === 'sakura') { ctx.ellipse(0, 0, p.s, p.s * .55, 0, 0, 6.283); }
    else { /* maple-ish diamond leaf */ ctx.moveTo(0, -p.s); ctx.lineTo(p.s * .7, 0); ctx.lineTo(0, p.s * 1.1); ctx.lineTo(-p.s * .7, 0); ctx.closePath(); }
    ctx.fill(); ctx.restore();
  }
  function firefly(p) {
    p.ph += p.sp; p.x += p.vx + Math.sin(p.ph) * .25; p.y += p.vy + Math.cos(p.ph * .8) * .2;
    if (p.x < -10) p.x = W + 10; if (p.x > W + 10) p.x = -10; if (p.y < -10) p.y = H + 10; if (p.y > H + 10) p.y = -10;
    var a = .25 + .75 * Math.max(0, Math.sin(p.ph)), col = p.hue === 'a' ? '242,184,75' : '95,211,154';
    var g = ctx.createRadialGradient(p.x, p.y, 0, p.x, p.y, p.s * 7);
    g.addColorStop(0, 'rgba(' + col + ',' + a + ')'); g.addColorStop(1, 'rgba(' + col + ',0)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(p.x, p.y, p.s * 7, 0, 6.283); ctx.fill();
  }
  function sparkle(p) {
    p.ph += p.sp; p.y += p.vy; if (p.y < -10) p.y = H + 10; if (p.y > H + 10) p.y = -10;
    var k = Math.max(0, Math.sin(p.ph)); if (k < .02) return;
    var s = p.s * (boosted ? 1.5 : 1) * k, col = p.rose ? '242,155,176' : '255,226,160';
    ctx.save(); ctx.translate(p.x, p.y); ctx.globalAlpha = k; ctx.fillStyle = 'rgb(' + col + ')'; ctx.shadowColor = 'rgba(' + col + ',.9)'; ctx.shadowBlur = 12;
    ctx.beginPath(); ctx.moveTo(0, -s * 2); ctx.quadraticCurveTo(0, 0, s * 2, 0); ctx.quadraticCurveTo(0, 0, 0, s * 2); ctx.quadraticCurveTo(0, 0, -s * 2, 0); ctx.quadraticCurveTo(0, 0, 0, -s * 2); ctx.fill(); ctx.restore();
  }
  function windowLight(p) {
    p.ph += p.sp; p.y += p.vy; if (p.y < -12) { Object.assign(p, make(false)); }
    var a = Math.max(0, Math.sin(p.ph)) * .8; if (a < .03) return;
    ctx.globalAlpha = a; ctx.fillStyle = p.c; ctx.shadowColor = p.c; ctx.shadowBlur = 10; ctx.fillRect(p.x, p.y, p.w, p.h); ctx.shadowBlur = 0; ctx.globalAlpha = 1;
  }
  function dust(p) {
    p.ph += p.sp; p.x += p.vx; p.y += p.vy + Math.sin(p.ph) * .15; if (p.x > W + 10) p.x = -10;
    var a = .2 + .5 * Math.abs(Math.sin(p.ph));
    ctx.fillStyle = 'rgba(241,207,138,' + a + ')'; ctx.beginPath(); ctx.arc(p.x, p.y, p.s, 0, 6.283); ctx.fill();
  }
  var draw = { tokyo: petal, bali: firefly, paris: sparkle, newyork: windowLight, rome: dust }[dest] || dust;

  function frame() {
    if (!running) return;
    ctx.clearRect(0, 0, W, H);
    for (var i = 0; i < P.length; i++) draw(P[i]);
    requestAnimationFrame(frame);
  }

  document.addEventListener('visibilitychange', function () { running = !document.hidden; if (running) frame(); });
  var rt; window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(resize, 150); });
  resize(); frame();

  window.FX = {
    setMode: function (m) { mode = m; },
    boost: function (on) { boosted = !!on; resize(); }
  };
})();
