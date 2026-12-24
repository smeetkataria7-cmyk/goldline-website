(function () {
  // Mobile menu
  var toggle = document.querySelector('.menu-toggle');
  var header = document.querySelector('.site-header');
  if (toggle && header) {
    toggle.addEventListener('click', function () {
      var open = header.classList.toggle('nav-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      document.body.classList.toggle('no-scroll', open);
    });
  }

  // Prefill the enquiry form from ?item= or ?need=
  var params = new URLSearchParams(location.search);
  var item = params.get('item'), need = params.get('need');
  var ta = document.querySelector('.js-enquiry textarea');
  if (ta && (item || need)) {
    ta.value = (item ? item + ' × ' : '') + (need || '');
    var f = document.querySelector('.js-enquiry');
    if (f && document.body.classList.contains('page-contact')) setTimeout(function () { f.scrollIntoView({ block: 'start' }); }, 50);
  }

  // Enquiry forms: validate, then hand off to the visitor's email app.
  // TODO for production: post to a form service / CRM instead of mailto.
  document.querySelectorAll('.js-enquiry').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var msg = form.querySelector('.form-msg');
      var missing = Array.prototype.filter.call(form.querySelectorAll('[required]'), function (el) { return !el.value.trim(); });
      form.querySelectorAll('.invalid').forEach(function (el) { el.classList.remove('invalid'); });
      if (missing.length) {
        missing.forEach(function (el) { el.classList.add('invalid'); });
        missing[0].focus();
        msg.textContent = 'Please fill in the highlighted fields.';
        msg.className = 'form-msg full error';
        return;
      }
      var lines = [];
      Array.prototype.forEach.call(form.elements, function (el) {
        if (el.name && el.value.trim()) lines.push(el.name + ': ' + el.value.trim());
      });
      var subject = 'Website enquiry' + (form.Company && form.Company.value ? ' – ' + form.Company.value : '');
      location.href = 'mailto:' + form.dataset.to + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.join('\n'));
      msg.textContent = 'Thank you. Your email app should open with the enquiry ready to send. If it does not, call 022 4213 1000 or write to ' + form.dataset.to + '.';
      msg.className = 'form-msg full ok';
    });
  });

  // Cartridge finder → enquiry
  var finder = document.querySelector('.js-finder');
  if (finder) finder.addEventListener('submit', function (e) {
    e.preventDefault();
    var q = [finder.brand.value, finder.model.value && ('printer ' + finder.model.value), finder.kind.value, finder.qty.value && ('qty ' + finder.qty.value)].filter(Boolean).join(', ');
    location.href = 'contact.html?need=' + encodeURIComponent('Cartridges for: ' + q);
  });
})();
