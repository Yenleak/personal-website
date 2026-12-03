/* Contact form: validation in current language, mailto compose on success */
(function () {
  'use strict';

  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  var TO = 'y_sailaukhan@kbtu.kz';

  function t(key, fallback) {
    return window.YS && window.YS.i18n ? window.YS.i18n.t(key, fallback) : fallback;
  }

  function setFieldError(input, errorEl, hasError) {
    input.setAttribute('aria-invalid', hasError ? 'true' : 'false');
    errorEl.classList.toggle('show', hasError);
    // Reference the message only while it is visible, otherwise screen
    // readers announce an error on first focus (NFR-03).
    if (hasError) input.setAttribute('aria-describedby', errorEl.id);
    else input.removeAttribute('aria-describedby');
  }

  function initForm() {
    var form = document.getElementById('contactForm');
    if (!form) return;

    form.addEventListener('submit', function (e) {
      e.preventDefault();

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

      var subject = t('con.mailSubject', 'Message from the website');
      var body =
        t('con.mailName', 'Name') + ': ' + name.value.trim() + '\r\n' +
        t('con.mailEmail', 'Email') + ': ' + email.value.trim() + '\r\n\r\n' +
        message.value.trim();

      window.location.href =
        'mailto:' + TO +
        '?subject=' + encodeURIComponent(subject) +
        '&body=' + encodeURIComponent(body);

      // We cannot know whether a mail app opened, so keep the text in the
      // form and show the address as a fallback (FR-11 AC-11d).
      success.classList.add('show');
    });
  }

  document.addEventListener('DOMContentLoaded', initForm);
})();
