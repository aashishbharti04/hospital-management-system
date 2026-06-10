/* Hospital Management System — progressive enhancement.
   Vanilla JS, no dependencies. Everything degrades gracefully without it. */
(function () {
  'use strict';

  const root = document.documentElement;

  /* --- Theme toggle (persisted + system-aware) --------------------------- */
  const themeToggle = document.getElementById('themeToggle');
  if (themeToggle) {
    themeToggle.addEventListener('click', function () {
      const next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem('theme', next); } catch (e) {}
    });
  }

  /* --- Mobile navigation ------------------------------------------------- */
  const navToggle = document.getElementById('navToggle');
  const navLinks = document.getElementById('navLinks');
  if (navToggle && navLinks) {
    navToggle.addEventListener('click', function () {
      const open = navLinks.classList.toggle('is-open');
      navToggle.setAttribute('aria-expanded', String(open));
    });
    navLinks.addEventListener('click', function (e) {
      if (e.target.closest('a')) {
        navLinks.classList.remove('is-open');
        navToggle.setAttribute('aria-expanded', 'false');
      }
    });
  }

  /* --- Toast auto-dismiss ------------------------------------------------- */
  document.querySelectorAll('.toast').forEach(function (toast) {
    const close = function () {
      toast.style.transition = 'opacity .3s, transform .3s';
      toast.style.opacity = '0';
      toast.style.transform = 'translateX(20px)';
      setTimeout(function () { toast.remove(); }, 300);
    };
    const btn = toast.querySelector('.toast__close');
    if (btn) btn.addEventListener('click', close);
    setTimeout(close, 4500);
  });

  /* --- Password reveal ---------------------------------------------------- */
  document.querySelectorAll('[data-toggle-password]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      const input = document.getElementById(btn.getAttribute('data-toggle-password'));
      if (!input) return;
      const show = input.type === 'password';
      input.type = show ? 'text' : 'password';
      btn.setAttribute('aria-label', show ? 'Hide password' : 'Show password');
    });
  });

  /* --- Button loading state on submit ------------------------------------ */
  document.querySelectorAll('form').forEach(function (form) {
    form.addEventListener('submit', function () {
      const btn = form.querySelector('button[data-loading]');
      if (btn && form.checkValidity()) btn.classList.add('is-loading');
    });
  });

  /* --- Live dashboard stats (graceful, optional) ------------------------- */
  const statGrid = document.getElementById('statGrid');
  if (statGrid && statGrid.dataset.statsUrl) {
    fetch(statGrid.dataset.statsUrl, { headers: { 'Accept': 'application/json' } })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (data) {
        if (!data) return;
        Object.keys(data).forEach(function (key) {
          const el = statGrid.querySelector('[data-stat="' + key + '"]');
          if (el) animateCount(el, parseInt(data[key], 10) || 0);
        });
      })
      .catch(function () { /* silent — server-rendered values already shown */ });
  }

  function animateCount(el, target) {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { el.textContent = target; return; }
    const duration = 700;
    const start = performance.now();
    const from = parseInt(el.textContent, 10) || 0;
    function tick(now) {
      const p = Math.min((now - start) / duration, 1);
      el.textContent = Math.round(from + (target - from) * (1 - Math.pow(1 - p, 3)));
      if (p < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }
})();
