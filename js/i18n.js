/* i18n: language detection, dictionary loading, text swapping */
(function () {
  'use strict';

  var STORAGE_KEY = 'lang';
  var SUPPORTED = ['kk', 'ru', 'en'];
  var dictionaries = {};
  var currentLang = 'kk';

  function detectLanguage() {
    var param = new URLSearchParams(window.location.search).get('lang');
    if (param && SUPPORTED.indexOf(param) !== -1) return param;
    var stored = null;
    try {
      stored = window.localStorage.getItem(STORAGE_KEY);
    } catch (e) { /* storage may be blocked */ }
    if (stored && SUPPORTED.indexOf(stored) !== -1) return stored;
    return 'kk';
  }

  function getDict(lang) {
    return dictionaries[lang] || null;
  }

  function lookup(dict, path) {
    var parts = path.split('.');
    var node = dict;
    for (var i = 0; i < parts.length; i++) {
      if (node && Object.prototype.hasOwnProperty.call(node, parts[i])) {
        node = node[parts[i]];
      } else {
        return null;
      }
    }
    return typeof node === 'string' ? node : null;
  }

  function applyDict(dict) {
    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      var text = lookup(dict, el.getAttribute('data-i18n'));
      if (text !== null) el.textContent = text;
    });
    document.querySelectorAll('[data-i18n-alt]').forEach(function (el) {
      var text = lookup(dict, el.getAttribute('data-i18n-alt'));
      if (text !== null) el.setAttribute('alt', text);
    });
    document.querySelectorAll('[data-i18n-aria]').forEach(function (el) {
      var text = lookup(dict, el.getAttribute('data-i18n-aria'));
      if (text !== null) el.setAttribute('aria-label', text);
    });
    document.querySelectorAll('[data-i18n-placeholder]').forEach(function (el) {
      var text = lookup(dict, el.getAttribute('data-i18n-placeholder'));
      if (text !== null) el.setAttribute('placeholder', text);
    });
    document.querySelectorAll('[data-i18n-href]').forEach(function (el) {
      var url = lookup(dict, el.getAttribute('data-i18n-href'));
      if (url !== null) el.setAttribute('href', url);
    });
  }

  function updateChrome(lang) {
    document.documentElement.lang = lang;
    var dict = getDict(lang) || getDict('kk') || {};
    var title = lookup(dict, 'meta.title');
    if (title) document.title = title;
    var desc = lookup(dict, 'meta.description');
    if (desc) {
      var meta = document.querySelector('meta[name="description"]');
      if (meta) meta.setAttribute('content', desc);
    }
    document.querySelectorAll('.lang-btn').forEach(function (btn) {
      btn.setAttribute('aria-pressed', btn.getAttribute('data-lang') === lang ? 'true' : 'false');
    });
    var url = new URL(window.location.href);
    url.searchParams.set('lang', lang);
    window.history.replaceState(null, '', url);
  }

  function setLanguage(lang) {
    if (SUPPORTED.indexOf(lang) === -1) return;
    currentLang = lang;
    try {
      window.localStorage.setItem(STORAGE_KEY, lang);
    } catch (e) { /* ignore */ }
    var dict = getDict(lang);
    if (dict) applyDict(dict);
    updateChrome(lang);
    document.dispatchEvent(new CustomEvent('langchange', { detail: { lang: lang } }));
  }

  function showBanner() {
    var banner = document.getElementById('i18nBanner');
    if (banner) banner.hidden = false;
  }

  function init() {
    currentLang = detectLanguage();

    SUPPORTED.forEach(function (lang) {
      if (lang === 'kk') return; // Kazakh is the built-in fallback
      fetch('content/' + lang + '.json')
        .then(function (res) {
          if (!res.ok) throw new Error('HTTP ' + res.status);
          return res.json();
        })
        .then(function (data) {
          dictionaries[lang] = data;
          if (currentLang === lang) setLanguage(lang);
        })
        .catch(function () {
          showBanner(); // keep Kazakh fallback text
        });
    });

    updateChrome(currentLang);

    document.querySelectorAll('.lang-btn').forEach(function (btn) {
      btn.addEventListener('click', function () {
        setLanguage(btn.getAttribute('data-lang'));
      });
    });

    var close = document.getElementById('bannerClose');
    if (close) {
      close.addEventListener('click', function () {
        document.getElementById('i18nBanner').hidden = true;
      });
    }

    document.addEventListener('langchange', function () {
      document.dispatchEvent(new CustomEvent('dictchange', { detail: { dict: getDict(currentLang) } }));
    });
  }

  window.YS = window.YS || {};
  window.YS.i18n = {
    init: init,
    setLanguage: setLanguage,
    getDict: getDict,
    getLanguage: function () { return currentLang; }
  };
})();
