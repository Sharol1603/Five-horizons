/* =====================================================================
   FIVE HORIZONS — main.js  (loaded on every page)
   nav · page curtain · reveal-on-scroll · progress bar · scroll-spy
   parallax · live local clock
   ===================================================================== */
(function () {
  'use strict';
  var d = document, root = d.documentElement;
  root.classList.add('js');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, c) { return (c || d).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };

  /* ---- sticky nav: glass background after scrolling, scroll-progress bar ---- */
  var nav = $('.nav'), bar = $('.progress');
  function onScroll() {
    var y = window.scrollY || 0;
    if (nav) nav.classList.toggle('stuck', y > 30);
    if (bar) {
      var h = d.documentElement.scrollHeight - window.innerHeight;
      bar.style.transform = 'scaleX(' + (h > 0 ? Math.min(1, y / h) : 0) + ')';
    }
  }

  /* ---- mobile menu ---- */
  var burger = $('.burger');
  if (burger) {
    burger.addEventListener('click', function () {
      var open = root.classList.toggle('menu-open');
      d.body.classList.toggle('menu-open', open);
      burger.setAttribute('aria-expanded', open);
    });
    $$('.nav-links a').forEach(function (a) { a.addEventListener('click', function () { d.body.classList.remove('menu-open'); }); });
  }

  /* ---- page curtain: a coloured wipe with the destination name ---- */
  var curtain = $('.curtain');
  d.addEventListener('click', function (e) {
    var a = e.target.closest ? e.target.closest('a[href]') : null;
    if (!a || reduce || !curtain) return;
    var href = a.getAttribute('href');
    if (a.target || /^(#|mailto:|tel:|https?:)/.test(href) || e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
    e.preventDefault();
    var label = a.getAttribute('data-name') || '';
    var color = getComputedStyle(a).getPropertyValue('--c').trim();
    if (color) curtain.style.background = color;
    $('span', curtain).innerHTML = label + (a.getAttribute('data-code') ? '<small>' + a.getAttribute('data-code') + '</small>' : '');
    root.classList.add('leaving');
    setTimeout(function () { window.location.href = href; }, 620);
  });
  window.addEventListener('pageshow', function (e) { if (e.persisted) root.classList.remove('leaving'); });

  /* ---- reveal on scroll ---- */
  var revealEls = $$('[data-reveal]');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { var el = en.target; el.classList.add('in'); io.unobserve(el); setTimeout(function () { el.removeAttribute('data-reveal'); }, 1500); } });
    }, { threshold: .15, rootMargin: '0px 0px -6% 0px' });
    revealEls.forEach(function (el) { io.observe(el); });
  } else { revealEls.forEach(function (el) { el.classList.add('in'); }); }

  /* ---- scroll-spy for the dots on the right ---- */
  var dots = $$('.dots a');
  if (dots.length && 'IntersectionObserver' in window) {
    var map = {};
    dots.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { dots.forEach(function (a) { a.classList.remove('on'); }); var a = map[en.target.id]; if (a) a.classList.add('on'); }
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    Object.keys(map).forEach(function (id) { var s = d.getElementById(id); if (s) spy.observe(s); });
  }

  /* ---- gentle parallax ---- */
  var par = $$('[data-parallax]');
  function parallax() {
    if (reduce) return;
    var y = window.scrollY;
    par.forEach(function (el) {
      var f = parseFloat(el.getAttribute('data-parallax')) || .1;
      if (y < window.innerHeight * 1.4) el.style.transform = 'translate3d(0,' + (y * f).toFixed(1) + 'px,0)';
    });
  }

  var ticking = false;
  window.addEventListener('scroll', function () {
    if (ticking) return; ticking = true;
    requestAnimationFrame(function () { onScroll(); parallax(); ticking = false; });
  }, { passive: true });
  onScroll();

  /* ---- live local time at the destination ---- */
  var clocks = $$('[data-tz]');
  function tick() {
    clocks.forEach(function (c) {
      try {
        c.textContent = new Intl.DateTimeFormat([], { hour: '2-digit', minute: '2-digit', hour12: false, timeZone: c.getAttribute('data-tz') }).format(new Date());
      } catch (e) { c.textContent = '--:--'; }
    });
  }
  if (clocks.length) { tick(); setInterval(tick, 15000); }

  /* ---- drag-to-scroll for horizontal rails (facts, museums) ---- */
  $$('.facts, .gallery').forEach(function (rail) {
    var down = false, sx = 0, sl = 0, moved = false;
    rail.addEventListener('pointerdown', function (e) { if (e.pointerType !== 'mouse') return; down = true; moved = false; sx = e.clientX; sl = rail.scrollLeft; });
    window.addEventListener('pointermove', function (e) {
      if (!down) return; var dx = e.clientX - sx;
      if (Math.abs(dx) > 4) { moved = true; rail.classList.add('drag'); }
      rail.scrollLeft = sl - dx;
    });
    window.addEventListener('pointerup', function () { down = false; rail.classList.remove('drag'); });
  });

  /* expose helpers for other scripts */
  window.FH = { reduce: reduce, $: $, $$: $$ };
})();
