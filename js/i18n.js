/* i18n: language detection, dictionary loading, text swapping (FR-02, FR-03, FR-13) */
(function () {
  'use strict';

  var STORAGE_KEY = 'lang';
  var SUPPORTED = ['kk', 'ru', 'en'];
  var DEFAULT_LANG = 'kk';
  var ATTRS = [
    ['data-i18n-alt', 'alt'],
    ['data-i18n-aria', 'aria-label'],
    ['data-i18n-placeholder', 'placeholder'],
    ['data-i18n-href', 'href']
  ];

  var dictionaries = {};   // lang -> flat { "a.b.c": "text" }
  var pending = {};        // lang -> Promise while loading
  var loaded = {};         // lang -> true once its JSON file is merged
  var currentLang = DEFAULT_LANG;
  var requested = DEFAULT_LANG; // last language the visitor asked for

  /* Turn nested JSON into a flat map of dotted keys. */
  function flatten(obj, prefix, out) {
    out = out || {};
    Object.keys(obj).forEach(function (key) {
      var value = obj[key];
      var path = prefix ? prefix + '.' + key : key;
      if (value && typeof value === 'object') flatten(value, path, out);
      else if (typeof value === 'string') out[path] = value;
    });
    return out;
  }

  /* The Kazakh text written in index.html is the built-in fallback.
     Capture it before anything is replaced, so switching back to Kazakh
     always works even if content/kk.json cannot be loaded. */
  function snapshotFallback() {
    var dict = {};
    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      dict[el.getAttribute('data-i18n')] = el.textContent;
    });
    ATTRS.forEach(function (pair) {
      document.querySelectorAll('[' + pair[0] + ']').forEach(function (el) {
        var value = el.getAttribute(pair[1]);
        if (value !== null) dict[el.getAttribute(pair[0])] = value;
      });
    });
    var desc = document.querySelector('meta[name="description"]');
    if (desc) dict['meta.description'] = desc.getAttribute('content');
    return dict;
  }

  function detectLanguage() {
    var param = new URLSearchParams(window.location.search).get('lang');
    if (param && SUPPORTED.indexOf(param) !== -1) return param;
    var stored = null;
    try {
      stored = window.localStorage.getItem(STORAGE_KEY);
    } catch (e) { /* storage may be blocked (private mode) */ }
    if (stored && SUPPORTED.indexOf(stored) !== -1) return stored;
    return DEFAULT_LANG;
  }

  function loadDictionary(lang) {
    if (loaded[lang]) return Promise.resolve(dictionaries[lang]);
    if (pending[lang]) return pending[lang];
    pending[lang] = fetch('content/' + lang + '.json', { cache: 'no-cache' })
      .then(function (res) {
        if (!res.ok) throw new Error('HTTP ' + res.status);
        return res.json();
      })
      .then(function (json) {
        // Merge over the existing dictionary (for kk: over the HTML snapshot).
        var flat = flatten(json, '');
        var base = dictionaries[lang] || {};
        Object.keys(flat).forEach(function (k) { base[k] = flat[k]; });
        dictionaries[lang] = base;
        loaded[lang] = true;
        return base;
      })
      .finally(function () { delete pending[lang]; });
    return pending[lang];
  }

  function t(key, fallback) {
    var dict = dictionaries[currentLang] || dictionaries[DEFAULT_LANG] || {};
    return Object.prototype.hasOwnProperty.call(dict, key) ? dict[key] : fallback;
  }

  function applyDict(dict) {
    // textContent only: dictionary text is never parsed as HTML (NFR-05).
    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      var key = el.getAttribute('data-i18n');
      if (Object.prototype.hasOwnProperty.call(dict, key)) el.textContent = dict[key];
    });
    ATTRS.forEach(function (pair) {
      document.querySelectorAll('[' + pair[0] + ']').forEach(function (el) {
        var key = el.getAttribute(pair[0]);
        if (!Object.prototype.hasOwnProperty.call(dict, key)) return;
        // URLs from content files must be https (never javascript:, data:, ...)
        if (pair[1] === 'href' && !/^https:\/\//i.test(dict[key])) return;
        el.setAttribute(pair[1], dict[key]);
      });
    });
    if (dict['meta.title']) document.title = dict['meta.title'];
    var desc = document.querySelector('meta[name="description"]');
    if (desc && dict['meta.description']) desc.setAttribute('content', dict['meta.description']);
  }

  function updateChrome(lang, updateUrl) {
    document.documentElement.lang = lang;
    document.querySelectorAll('.lang-btn').forEach(function (btn) {
      btn.setAttribute('aria-pressed', btn.getAttribute('data-lang') === lang ? 'true' : 'false');
    });
    if (updateUrl === false) return;
    try {
      var url = new URL(window.location.href);
      url.searchParams.set('lang', lang);
      window.history.replaceState(null, '', url);
    } catch (e) { /* history API unavailable */ }
  }

  function showBanner(show) {
    var banner = document.getElementById('i18nBanner');
    if (banner) banner.hidden = !show;
  }

  // persist=false is used for the Kazakh fallback after a failed load, so a
  // temporary network error does not overwrite the visitor's saved choice.
  function render(lang, persist) {
    currentLang = lang;
    applyDict(dictionaries[lang]);
    updateChrome(lang, persist !== false);
    if (persist === false) return;
    try {
      window.localStorage.setItem(STORAGE_KEY, lang);
    } catch (e) { /* ignore */ }
    document.dispatchEvent(new CustomEvent('langchange', { detail: { lang: lang } }));
  }

  function setLanguage(lang) {
    if (SUPPORTED.indexOf(lang) === -1) return Promise.resolve();
    requested = lang;
    // Kazakh can render immediately from the HTML snapshot.
    if (dictionaries[lang]) render(lang);
    return loadDictionary(lang)
      .then(function () {
        // Ignore late responses if the visitor already chose another language.
        if (requested !== lang) return;
        showBanner(false);
        render(lang);
      })
      .catch(function () {
        if (requested === lang && lang !== DEFAULT_LANG) {
          // Requested language unavailable: stay on Kazakh fallback.
          render(DEFAULT_LANG, false);
          showBanner(true);
        }
        // kk.json failure is harmless: the HTML snapshot is complete.
      });
  }

  function init() {
    dictionaries[DEFAULT_LANG] = snapshotFallback();

    document.querySelectorAll('.lang-btn').forEach(function (btn) {
      btn.addEventListener('click', function () {
        setLanguage(btn.getAttribute('data-lang'));
      });
    });

    var close = document.getElementById('bannerClose');
    if (close) close.addEventListener('click', function () { showBanner(false); });

    setLanguage(detectLanguage());
  }

  window.YS = window.YS || {};
  window.YS.i18n = {
    init: init,
    setLanguage: setLanguage,
    t: t,
    getLanguage: function () { return currentLang; }
  };
})();
