/* Proof of Work site: progress tracking, mobile menu, TOC scroll-spy, brief filters, brief checklists. Vanilla JS, no deps. */
(function () {
  'use strict';
  var KEY = 'pow-progress-v1';
  var TOTAL = 9;

  function load() {
    try {
      var raw = window.localStorage.getItem(KEY);
      var v = raw ? JSON.parse(raw) : [];
      return Array.isArray(v) ? v : [];
    } catch (e) { return []; }
  }
  function save(list) {
    try { window.localStorage.setItem(KEY, JSON.stringify(list)); } catch (e) { /* storage blocked */ }
  }

  var done = load();

  function render() {
    var n = done.length;
    var pct = Math.max(Math.round((n / TOTAL) * 100), 0);
    document.querySelectorAll('[data-chap]').forEach(function (el) {
      el.classList.toggle('is-done', done.indexOf(el.getAttribute('data-chap')) !== -1);
    });
    document.querySelectorAll('[data-progress-count]').forEach(function (el) {
      el.textContent = n + ' of ' + TOTAL;
    });
    document.querySelectorAll('[data-progress-bar]').forEach(function (el) {
      el.style.width = (n === 0 ? 2 : pct) + '%';
    });
    document.querySelectorAll('input[data-mark]').forEach(function (box) {
      box.checked = done.indexOf(box.getAttribute('data-mark')) !== -1;
    });
  }

  document.querySelectorAll('input[data-mark]').forEach(function (box) {
    box.addEventListener('change', function () {
      var id = box.getAttribute('data-mark');
      done = done.filter(function (x) { return x !== id; });
      if (box.checked) done.push(id);
      save(done);
      render();
    });
  });
  render();

  /* Mobile menu */
  var burger = document.querySelector('.burger');
  var menu = document.getElementById('mobile-menu');
  if (burger && menu) {
    burger.addEventListener('click', function () {
      var open = menu.classList.toggle('open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  /* TOC scroll-spy */
  var links = Array.prototype.slice.call(document.querySelectorAll('.toc a[href^="#"]'));
  if (links.length && 'IntersectionObserver' in window) {
    var map = {};
    links.forEach(function (a) { map[decodeURIComponent(a.getAttribute('href').slice(1))] = a; });
    var obs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting && map[en.target.id]) {
          links.forEach(function (a) { a.classList.remove('active'); });
          map[en.target.id].classList.add('active');
        }
      });
    }, { rootMargin: '-10% 0px -75% 0px' });
    Object.keys(map).forEach(function (id) {
      var h = document.getElementById(id);
      if (h) obs.observe(h);
    });
  }

  /* Brief filters */
  var list = document.getElementById('brief-list');
  if (list) {
    var state = { level: 'all', lane: 'all' };
    var cards = Array.prototype.slice.call(list.querySelectorAll('.brief-card'));
    var empty = document.getElementById('brief-empty');
    var apply = function () {
      var shown = 0;
      cards.forEach(function (c) {
        var okL = state.level === 'all' || c.getAttribute('data-level') === state.level;
        var okN = state.lane === 'all' || (' ' + c.getAttribute('data-lanes') + ' ').indexOf(' ' + state.lane + ' ') !== -1;
        var show = okL && okN;
        c.hidden = !show;
        if (show) shown++;
      });
      if (empty) empty.hidden = shown !== 0;
    };
    document.querySelectorAll('.chips').forEach(function (group) {
      var kind = group.getAttribute('data-filter');
      group.addEventListener('click', function (e) {
        var b = e.target.closest('button[data-value]');
        if (!b) return;
        state[kind] = b.getAttribute('data-value');
        group.querySelectorAll('button').forEach(function (x) {
          x.setAttribute('aria-pressed', x === b ? 'true' : 'false');
        });
        apply();
      });
    });
  }
  /* Brief acceptance criteria: checked state is saved per brief in this browser only */
  var crit = document.querySelector('.crit[data-brief]');
  if (crit) {
    var ckey = 'pow-brief-' + crit.getAttribute('data-brief');
    var boxes = Array.prototype.slice.call(crit.querySelectorAll('input[data-crit]'));
    var cload = function () {
      try {
        var v = JSON.parse(window.localStorage.getItem(ckey) || '[]');
        return Array.isArray(v) ? v : [];
      } catch (e) { return []; }
    };
    var csave = function () {
      var on = boxes.filter(function (b) { return b.checked; }).map(function (b) { return b.getAttribute('data-crit'); });
      try { window.localStorage.setItem(ckey, JSON.stringify(on)); } catch (e) { /* storage blocked */ }
    };
    var cshow = function () {
      var n = boxes.filter(function (b) { return b.checked; }).length;
      document.querySelectorAll('[data-crit-count]').forEach(function (el) { el.textContent = n + ' of ' + boxes.length; });
      document.querySelectorAll('[data-crit-bar]').forEach(function (el) {
        el.style.width = (n === 0 ? 2 : Math.round((n / boxes.length) * 100)) + '%';
      });
      document.querySelectorAll('[data-crit-all]').forEach(function (el) {
        el.textContent = n === boxes.length ? 'Clear all' : 'Mark complete';
      });
    };
    var saved = cload();
    boxes.forEach(function (b) {
      b.checked = saved.indexOf(b.getAttribute('data-crit')) !== -1;
      b.addEventListener('change', function () { csave(); cshow(); });
    });
    document.querySelectorAll('[data-crit-all]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var all = boxes.every(function (b) { return b.checked; });
        boxes.forEach(function (b) { b.checked = !all; });
        csave();
        cshow();
      });
    });
    cshow();
  }
})();
