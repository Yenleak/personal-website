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

    panel.querySelectorAll('a, .lang-btn').forEach(function (el) {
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
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  function initImageFallback() {
    document.querySelectorAll('.tl-photo img, .hero-photo img').forEach(function (img) {
      function fail() {
        var photo = img.parentElement;
        if (photo) photo.classList.add('img-missing');
        img.remove();
      }
      // An eager image may already have failed before this script ran.
      // (Lazy images are skipped: some browsers report them "complete" before loading.)
      if (img.loading !== 'lazy' && img.complete && img.naturalWidth === 0) fail();
      else img.addEventListener('error', fail);
    });
  }

  document.addEventListener('DOMContentLoaded', function () {
    window.YS.i18n.init();
    initMenu();
    initScrollSpy();
    initReveal();
    initToTop();
    initImageFallback();
  });
})();
