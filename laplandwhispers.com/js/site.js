/* Lapland Whispers – behaviour for the static pages. No dependencies. */
(function () {
  'use strict';
  var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Floating request button: appears once the first frame has scrolled away.
  var dock = document.querySelector('.dock');
  var first = document.querySelector('.reel > .fr');
  if (dock && first) {
    var queued = false;
    var place = function () {
      queued = false;
      var on = window.scrollY > first.offsetHeight - 96;
      dock.style.visibility = on ? 'visible' : 'hidden';
      dock.style.opacity = on ? '1' : '0';
    };
    window.addEventListener('scroll', function () { if (!queued) { queued = true; requestAnimationFrame(place); } }, { passive: true });
    place();
  }

  // Film: a silent loop behind the page; the whole film with sound on request.
  var film = document.querySelector('video[data-film]');
  if (film) {
    var stage = film.parentElement;
    var loopSrc = film.getAttribute('src');
    var fullSrc = film.getAttribute('data-full');
    var play = stage.querySelector('button.btn');
    var mute = document.createElement('button');
    mute.type = 'button'; mute.className = 'btn mute';
    mute.textContent = 'Back to the page';
    if (play) mute.style.cssText = play.style.cssText + ';padding:0 18px;background:rgba(6,10,16,0.6)';
    mute.style.display = 'none';
    stage.appendChild(mute);
    if (still) { film.removeAttribute('autoplay'); film.pause(); }
    var quiet = function () {
      stage.classList.remove('sounding'); mute.style.display = 'none';
      film.controls = false; film.muted = true; film.loop = true; film.src = loopSrc;
      if (!still) { var p = film.play(); if (p && p.catch) p.catch(function () {}); }
      if (play) play.focus({ preventScroll: true });
    };
    var sound = function () {
      stage.classList.add('sounding'); mute.style.display = 'inline-flex';
      film.loop = false; film.muted = false; film.controls = true; film.src = fullSrc;
      var p = film.play(); if (p && p.catch) p.catch(function () {});
      stage.scrollIntoView({ block: 'start' });
    };
    if (play) play.addEventListener('click', sound);
    mute.addEventListener('click', quiet);
    film.addEventListener('ended', function () { if (stage.classList.contains('sounding')) quiet(); });
  }

  // Keyboard focus inside the layered frames: bring the frame fully into view.
  document.addEventListener('focusin', function (e) {
    var t = e.target; if (!t || !t.closest || !t.matches || !t.matches(':focus-visible')) return;
    var fr = t.closest('.fr'); if (!fr || getComputedStyle(fr).position !== 'sticky') return;
    var reel = fr.parentElement, rw = reel.clientWidth || 1, rows = 0;
    var base = reel.getBoundingClientRect().top + window.scrollY, el = fr.previousElementSibling;
    while (el) {
      if (el.classList.contains('fr')) { rows += el.offsetWidth / rw; el = el.previousElementSibling; }
      else { base = el.getBoundingClientRect().bottom + window.scrollY; break; }
    }
    var top = base + Math.floor(rows + 0.01) * fr.offsetHeight;
    if (Math.abs(window.scrollY - top) > 4) window.scrollTo(0, top);
  });

  // Request forms.
  var forms = document.querySelectorAll('form[data-enquiry]');
  Array.prototype.forEach.call(forms, function (form) {
    var status = form.querySelector('.status');
    var say = function (text) { status.textContent = text; };
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var name = form.elements.name, email = form.elements.email, msg = form.elements.message;
      if (!name.value.trim()) { say('Please add your name.'); name.focus(); return; }
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email.value.trim())) { say('Please check your email address, so we can reply.'); email.focus(); return; }
      if (msg && msg.required && !msg.value.trim()) { say('Tell us a little about what you have in mind.'); msg.focus(); return; }
      var data = { kind: form.getAttribute('data-enquiry'), page: location.pathname };
      Array.prototype.forEach.call(form.elements, function (el) { if (el.name) data[el.name] = el.value; });
      form.setAttribute('aria-busy', 'true'); say('Sending…');
      fetch(form.action, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) })
        .then(function (r) { if (!r.ok) throw new Error(String(r.status)); return r.json(); })
        .then(function () {
          form.removeAttribute('aria-busy');
          Array.prototype.forEach.call(form.querySelectorAll('div, button, .note'), function (el) { el.hidden = true; el.style.display = 'none'; });
          say('Thank you. Your request has reached us and we will reply personally, usually within a day.');
        })
        .catch(function () {
          form.removeAttribute('aria-busy');
          say('That did not go through. Please try again, or write to bookings@laplandwhispers.com.');
        });
    });
  });
})();
