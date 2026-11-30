/* Contact form: validation in current language, mailto compose on success */
(function () {
  'use strict';

  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  var TO = 'y_sailaukhan@kbtu.kz';

  function t(dict, path, fallback) {
    var node = dict;
    var parts = path.split('.');
    for (var i = 0; i < parts.length; i++) {
      if (node && Object.prototype.hasOwnProperty.call(node, parts[i])) {
        node = node[parts[i]];
      } else {
        return fallback;
      }
    }
    return typeof node === 'string' ? node : fallback;
  }

  function setFieldError(input, errorEl, hasError) {
    input.setAttribute('aria-invalid', hasError ? 'true' : 'false');
    errorEl.classList.toggle('show', hasError);
  }

  function initForm() {
    var form = document.getElementById('contactForm');
    if (!form) return;

    form.addEventListener('submit', function (e) {
      e.preventDefault();

      var dict = (window.YS && window.YS.i18n.getDict(window.YS.i18n.getLanguage())) || {};

      var name = document.getElementById('cfName');
      var email = document.getElementById('cfEmail');
      var message = document.getElementById('cfMessage');
      var errName = document.getElementById('errName');
      var errEmail = document.getElementById('errEmail');
      var errMsg = document.getElementById('errMsg');
      var success = document.getElementById('formSuccess');

      var badName = name.value.trim() === '';
      var badEmail = !EMAIL_RE.test(email.value.trim());
      var badMessage = message.value.trim().length < 10;

      setFieldError(name, errName, badName);
      setFieldError(email, errEmail, badEmail);
      setFieldError(message, errMsg, badMessage);
      success.classList.remove('show');

      if (badName || badEmail || badMessage) {
        var firstBad = badName ? name : badEmail ? email : message;
        firstBad.focus();
        return;
      }

      var subject = t(dict, 'con.mailSubject', 'Message from the website');
      var body =
        t(dict, 'con.mailName', 'Name') + ': ' + name.value.trim() + '\n' +
        t(dict, 'con.mailEmail', 'Email') + ': ' + email.value.trim() + '\n\n' +
        message.value.trim();

      window.location.href =
        'mailto:' + TO +
        '?subject=' + encodeURIComponent(subject) +
        '&body=' + encodeURIComponent(body);

      success.classList.add('show');
      form.reset();
    });
  }

  document.addEventListener('DOMContentLoaded', initForm);
})();
