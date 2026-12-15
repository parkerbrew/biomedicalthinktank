// Biomedical Think-Tank | site behavior
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Mobile navigation
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.textContent = open ? 'Close' : 'Menu';
    });
  }

  // Header hairline once the page scrolls
  var header = document.querySelector('.site-header');
  function onScroll() { if (header) header.classList.toggle('scrolled', window.scrollY > 8); }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Footer year
  var years = document.querySelectorAll('[data-year]');
  for (var i = 0; i < years.length; i++) years[i].textContent = new Date().getFullYear();

  // Funnel bars draw in once, when they reach the viewport
  var funnels = document.querySelectorAll('.funnel, .track-steps');
  if ('IntersectionObserver' in window && !reduce) {
    var fio = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); fio.unobserve(e.target); }
      });
    }, { threshold: 0.35 });
    funnels.forEach(function (f) { fio.observe(f); });
  } else {
    funnels.forEach(function (f) { f.classList.add('in'); });
  }


  // Forms: partner-type questions, preselect from ?type=, file size check, single submit
  var form = document.querySelector('[data-form]');
  if (form) {
    var typeRadios = form.querySelectorAll('input[name="fi-radio-partner_type"]');
    function showType(key) {
      var sets = form.querySelectorAll('fieldset[data-for]');
      for (var s2 = 0; s2 < sets.length; s2++) { var off = sets[s2].getAttribute('data-for') !== key; sets[s2].hidden = off; sets[s2].disabled = off; }
    }
    typeRadios.forEach(function (r) {
      r.addEventListener('change', function () { showType(r.getAttribute('data-type')); });
    });
    var m = /[?&]type=([a-z]+)/.exec(location.search);
    if (m) {
      var pre = form.querySelector('input[name="fi-radio-partner_type"][data-type="' + m[1] + '"]');
      if (pre) { pre.checked = true; showType(m[1]); }
    }
    var hiddenSets = form.querySelectorAll('fieldset[data-for][hidden]');
    for (var h = 0; h < hiddenSets.length; h++) hiddenSets[h].disabled = true;
    // Reset the button if the visitor comes back with the Back button
    window.addEventListener('pageshow', function () {
      var b = form.querySelector('button[type=submit]');
      if (b) { b.disabled = false; b.textContent = 'Send'; }
    });
    var err = form.querySelector('.form-error');
    var btn = form.querySelector('button[type=submit]');
    function fail(msg) {
      var mail = form.getAttribute('data-email');
      err.textContent = msg + ' ';
      if (mail) {
        var a = document.createElement('a');
        a.href = 'mailto:' + mail; a.textContent = mail;
        err.appendChild(document.createTextNode('You can also email us at '));
        err.appendChild(a);
        err.appendChild(document.createTextNode('.'));
      }
      err.hidden = false;
      if (btn) { btn.disabled = false; btn.textContent = 'Send'; }
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      err.hidden = true;
      var files = form.querySelectorAll('input[type=file]');
      for (var f = 0; f < files.length; f++) {
        var mb = Number(files[f].getAttribute('data-maxmb') || 25);
        if (files[f].files[0] && files[f].files[0].size > mb * 1024 * 1024) {
          fail('That file is larger than ' + mb + ' MB. Attach a smaller PDF or Word file, or leave it off and mention it in your note.');
          files[f].focus();
          return;
        }
      }
      var next = form.getAttribute('data-next') || 'thanks.html';
      var hp = form.querySelector('input[name="_honey"]');
      if (hp && hp.value) { location.href = next; return; }
      if (btn) { btn.disabled = true; btn.textContent = 'Sending'; }
      var fd = new FormData(form);
      fd.delete('_honey');
      // The backend accepts names with letters, numbers, spaces, periods, hyphens, underscores and straight apostrophes
      var nm = fd.get('fi-sender-fullName');
      if (typeof nm === 'string') {
        fd.set('fi-sender-fullName', nm.replace(/[\u2018\u2019\u02BC]/g, "'").replace(/[^\p{L}\p{M}\p{N} .'_-]/gu, ' ').replace(/\s+/g, ' ').trim());
      }
      var id = form.getAttribute('data-forminit');
      var send = (window.Forminit)
        ? new window.Forminit().submit(id, fd)
        : fetch('https://forminit.com/f/' + id, { method: 'POST', body: fd, headers: { 'Accept': 'application/json' } })
            .then(function (r) { return r.json().then(function (j) { return r.ok ? { data: j.data || j } : { error: j.error || j }; }); });
      Promise.resolve(send).then(function (res) {
        if (res && !res.error) { location.href = next; return; }
        if (window.console && res && res.error) console.error('Form error:', res.error);
        fail('Your form did not go through. Please check your entries and try again.');
      }).catch(function () {
        fail('Your form did not go through. Please try again in a minute.');
      });
    });
  }

  // Pathways: hovering or focusing a row swaps the preview panel
  var paths = document.querySelector('[data-paths]');
  if (paths) {
    var links = paths.querySelectorAll('.path-list a');
    var cards = paths.querySelectorAll('.preview > div');
    function show(idx) {
      for (var j = 0; j < links.length; j++) {
        links[j].classList.toggle('on', j === idx);
        cards[j].classList.toggle('on', j === idx);
        cards[j].setAttribute('aria-hidden', j === idx ? 'false' : 'true');
      }
    }
    links.forEach(function (a, idx) {
      a.addEventListener('mouseenter', function () { show(idx); });
      a.addEventListener('focus', function () { show(idx); });
    });
    show(0);
  }

})();
