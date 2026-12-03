/* =====================================================================
   FIVE HORIZONS — dest.js  (destination pages)
   month planner · bucket-list ring · place tilt · food bursts
   + each destination's signature moment
   ===================================================================== */
(function () {
  'use strict';
  var d = document, FH = window.FH || {}, $ = FH.$, $$ = FH.$$, reduce = FH.reduce;
  var slug = d.body.getAttribute('data-dest');

  /* ---------------- When-to-go planner ---------------- */
  var bars = $$('.bar');
  if (bars.length) {
    var panel = $('.plan-panel'), pTag = $('.tag', panel), pMonth = $('h3', panel), pNote = $('p', panel);
    var CATS = { prime: 'Prime time', lively: 'Lively & busy', calm: 'Calm & quiet', none: 'Not covered in guide' };
    var pick = function (b, user) {
      bars.forEach(function (x) { x.setAttribute('aria-selected', x === b); });
      pTag.textContent = CATS[b.dataset.cat]; pTag.style.setProperty('--col', getComputedStyle(b).getPropertyValue('--col'));
      pTag.style.background = getComputedStyle(b).getPropertyValue('--col');
      pMonth.textContent = b.dataset.month; pNote.textContent = b.dataset.note;
      if (user && !reduce) { panel.classList.remove('swap'); void panel.offsetWidth; panel.classList.add('swap'); }
    };
    bars.forEach(function (b) {
      b.addEventListener('click', function () { pick(b, true); });
      b.addEventListener('mouseenter', function () { if (matchMedia('(hover:hover)').matches) pick(b, true); });
    });
    var nowIdx = new Date().getMonth(); bars[nowIdx].classList.add('now');
    pick(bars[nowIdx], false);
  }

  /* ---------------- Bucket list + progress ring ---------------- */
  var todo = $('.todo');
  if (todo) {
    var key = 'fh-bucket-' + slug, boxes = $$('input', todo), fg = $('.ring .fg'), count = $('.ring b'), msg = $('.ring-card p');
    var saved = []; try { saved = JSON.parse(localStorage.getItem(key) || '[]'); } catch (e) {}
    var msgs = ['Tick off what you dream of doing.', 'A good start — the story is beginning.', 'Halfway through the chapter!', 'Almost a local now.', 'Chapter complete. Time to book the flight.'];
    var paint = function () {
      var done = boxes.filter(function (b) { return b.checked; }).length, n = boxes.length;
      fg.style.strokeDashoffset = 502.6 * (1 - done / n);
      count.innerHTML = done + '<small>/ ' + n + '</small>';
      msg.textContent = msgs[done === 0 ? 0 : done === n ? 4 : Math.min(3, Math.ceil(done / n * 3))];
      boxes.forEach(function (b) { b.closest('li').classList.toggle('done', b.checked); });
      try { localStorage.setItem(key, JSON.stringify(boxes.map(function (b, i) { return b.checked ? i : -1; }).filter(function (i) { return i >= 0; }))); } catch (e) {}
    };
    boxes.forEach(function (b, i) { b.checked = saved.indexOf(i) > -1; b.addEventListener('change', paint); });
    $('.ring-card button').addEventListener('click', function () { boxes.forEach(function (b) { b.checked = false; }); paint(); });
    paint();
  }

  /* ---------------- Place cards: spotlight + tilt ---------------- */
  $$('.place').forEach(function (c) {
    c.addEventListener('pointermove', function (e) {
      var r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
      c.style.setProperty('--mx', (x * 100) + '%'); c.style.setProperty('--my', (y * 100) + '%');
      if (!reduce && e.pointerType === 'mouse') c.style.transform = 'perspective(800px) rotateX(' + ((.5 - y) * 8) + 'deg) rotateY(' + ((x - .5) * 10) + 'deg) translateY(-6px)';
    });
    c.addEventListener('pointerleave', function () { c.style.transform = ''; });
    c.addEventListener('click', function () { c.classList.toggle('open'); });
  });

  /* ---------------- Food: emoji burst ---------------- */
  $$('.dish').forEach(function (b) {
    b.addEventListener('click', function (e) {
      if (reduce) return;
      var em = b.getAttribute('data-emoji') || '✨', r = b.getBoundingClientRect(), cx = r.left + r.width / 2, cy = r.top + r.height / 2;
      for (var i = 0; i < 10; i++) {
        var s = d.createElement('span'); s.className = 'burst'; s.textContent = em; s.style.left = cx + 'px'; s.style.top = cy + 'px';
        d.body.appendChild(s);
        var a = Math.random() * 6.283, dist = 60 + Math.random() * 110;
        s.animate([{ transform: 'translate(-50%,-50%) scale(.4)', opacity: 1 }, { transform: 'translate(calc(-50% + ' + Math.cos(a) * dist + 'px), calc(-50% + ' + (Math.sin(a) * dist - 40) + 'px)) scale(1.3) rotate(' + (Math.random() * 360) + 'deg)', opacity: 0 }], { duration: 900 + Math.random() * 400, easing: 'cubic-bezier(.2,.8,.2,1)' }).onfinish = function () { this.effect.target.remove(); };
      }
    });
  });

  /* ================= SIGNATURE MOMENTS ================= */

  /* Bali — sunrise slider over Mount Batur */
  var sl = $('#sunrise');
  if (sl) {
    var scene = $('.scene'), cap = $('.cap', scene);
    var caps = ['Before dawn — the trail is dark and quiet.', 'The first colour touches the crater rim…', 'Gold spills over the volcano.', 'Sunrise. This is why you climbed.'];
    var upd = function () {
      var t = sl.value / 100; scene.style.setProperty('--t', t);
      cap.textContent = caps[Math.min(3, Math.floor(t * 4))];
    };
    sl.addEventListener('input', upd); upd();
  }

  /* Tokyo — season switch (also drives the falling petals) */
  var sbtn = $$('.seasons button');
  if (sbtn.length) {
    sbtn.forEach(function (b) {
      b.addEventListener('click', function () {
        sbtn.forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
        var m = b.getAttribute('data-mode');
        $$('.season-card').forEach(function (c) { c.classList.toggle('on', c.getAttribute('data-mode') === m); });
        d.querySelector('.season-view').style.setProperty('--sc', m === 'sakura' ? '#ff8fb8' : '#f0803c');
        d.querySelector('.moment').style.setProperty('--sc', m === 'sakura' ? '#ff8fb8' : '#f0803c');
        if (window.FX) window.FX.setMode(m);
      });
    });
  }

  /* Paris — City of Light switch */
  var lsw = $('#lights');
  if (lsw) {
    var tb = $('.tower-box'), lt = $('#lights-text');
    lsw.addEventListener('click', function () {
      var on = lsw.getAttribute('aria-pressed') !== 'true';
      lsw.setAttribute('aria-pressed', on); tb.classList.toggle('on', on);
      lt.textContent = on ? 'Lights on — Paris after dark' : 'Lights off — tap to switch on';
      if (window.FX) window.FX.boost(on);
    });
  }

  /* New York — borough buttons */
  var bor = $$('.boroughs button');
  if (bor.length) {
    var out = $('.boroughs p');
    bor.forEach(function (b) {
      b.addEventListener('click', function () {
        bor.forEach(function (x) { x.classList.toggle('on', x === b); });
        out.textContent = b.textContent + ' — one of the five boroughs that make up New York.';
      });
    });
  }

  /* Rome — toss a coin in the fountain */
  var coinBtn = $('#toss');
  if (coinBtn) {
    var fountain = $('.fountain'), coin = $('.coin', fountain), outp = $('.wish output');
    var wishes = ['May your next plate be carbonara.', 'May every road lead you back to Rome.', 'May your gelato never melt.', 'May the Colosseum greet you at golden hour.', 'May you always find a table in Trastevere.', 'May your suitcase have room for one more souvenir.'];
    coinBtn.addEventListener('click', function () {
      var dx = 120 + Math.random() * Math.min(260, fountain.clientWidth * .45);
      coin.style.setProperty('--dx', dx + 'px'); coin.classList.remove('fly'); void coin.offsetWidth; coin.classList.add('fly');
      setTimeout(function () {
        var r = d.createElement('i'); r.className = 'ripple';
        r.style.left = (coin.offsetLeft + dx) + 'px'; r.style.top = (coin.offsetTop + 30) + 'px'; fountain.appendChild(r);
        setTimeout(function () { r.remove(); }, 1900);
        outp.textContent = wishes[Math.floor(Math.random() * wishes.length)];
      }, 1250);
    });
  }
})();
