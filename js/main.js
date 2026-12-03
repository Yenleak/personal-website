/* UI behaviour: mobile menu, scroll spy, reveal, back-to-top, image fallbacks */
(function () {
  'use strict';

  function initMenu() {
    var btn = document.getElementById('menuBtn');
    var panel = document.getElementById('navLinks');
    if (!btn || !panel) return;

    function close() {
      btn.setAttribute('aria-expanded', 'false');
      panel.classList.remove('open');
    }

    btn.addEventListener('click', function () {
      var open = btn.getAttribute('aria-expanded') === 'true';
      btn.setAttribute('aria-expanded', open ? 'false' : 'true');
      panel.classList.toggle('open', !open);
    });

    panel.querySelectorAll('a').forEach(function (el) {
      el.addEventListener('click', close);
    });

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && btn.getAttribute('aria-expanded') === 'true') {
        close();
        btn.focus();
      }
    });
  }

  function initScrollSpy() {
    var links = document.querySelectorAll('.nav-links a');
    var sections = [];
    links.forEach(function (link) {
      var id = link.getAttribute('href').slice(1);
      var section = document.getElementById(id);
      if (section) sections.push({ link: link, section: section });
    });
    if (!sections.length) return;

    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        links.forEach(function (l) { l.classList.remove('active'); });
        sections.forEach(function (item) {
          if (item.section === entry.target) item.link.classList.add('active');
        });
      });
    }, { rootMargin: '-40% 0px -55% 0px' });

    sections.forEach(function (item) { observer.observe(item.section); });
  }

  function initReveal() {
    var items = document.querySelectorAll('.reveal');
    if (!items.length) return;
    if (!('IntersectionObserver' in window)) {
      items.forEach(function (el) { el.classList.add('visible'); });
      return;
    }
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.15 });
    items.forEach(function (el) { observer.observe(el); });
  }

  function initToTop() {
    var btn = document.getElementById('toTop');
    if (!btn) return;
    window.addEventListener('scroll', function () {
      btn.hidden = window.scrollY <= 600;
    }, { passive: true });
    btn.addEventListener('click', function () {
      var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
      // Move keyboard focus back to the top of the page (first header link).
      var brand = document.querySelector('.brand');
      if (brand) brand.focus({ preventScroll: true });
    });
  }

  function initImageFallback() {
    document.querySelectorAll('.tl-photo img, .hero-photo img').forEach(function (img) {
      function fail() {
        var photo = img.parentElement;
        if (photo) {
          photo.classList.add('img-missing');
          photo.setAttribute('role', 'img');
          photo.setAttribute('aria-label', img.alt);
        }
        img.remove();
      }
      // An eager image may already have failed before this script ran.
      // (Lazy images are skipped: some browsers report them "complete" before loading.)
      if (img.loading !== 'lazy' && img.complete && img.naturalWidth === 0) fail();
      else img.addEventListener('error', fail);
    });
  }

  document.addEventListener('DOMContentLoaded', function () {
    // Each feature starts independently: one failure (e.g. i18n.js not
    // uploaded) must not leave the page hidden or the menu broken (FR-13).
    [initReveal, initMenu, initScrollSpy, initToTop, initImageFallback].forEach(function (fn) {
      try { fn(); } catch (e) { console.error(e); }
    });
    if (window.YS && window.YS.i18n) {
      window.YS.i18n.init();
    } else {
      var banner = document.getElementById('i18nBanner');
      if (banner) banner.hidden = false;
    }
  });
})();
