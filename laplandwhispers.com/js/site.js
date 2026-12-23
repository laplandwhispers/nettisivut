/* Lapland Whispers – behaviour for the static pages. No dependencies. */
(function () {
  'use strict';
  var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Texts the script writes, in the language of the page.
  var MSG = {
    en: ['Back to the page', 'Please add your name.', 'Please check your email address, so we can reply.', 'Tell us a little about what you have in mind.', 'Sending…', 'Thank you. Your request has reached us and we will reply personally, usually within a day.', 'That did not go through. Please try again, or write to bookings@laplandwhispers.com.'],
    fi: ['Takaisin sivulle', 'Lisää nimesi.', 'Tarkista sähköpostiosoite, jotta voimme vastata.', 'Kerro hieman, mitä sinulla on mielessä.', 'Lähetetään…', 'Kiitos. Kyselysi on perillä, ja vastaamme henkilökohtaisesti, yleensä vuorokauden kuluessa.', 'Lähetys ei onnistunut. Yritä uudelleen tai kirjoita osoitteeseen bookings@laplandwhispers.com.'],
    ja: ['ページに戻る', 'お名前をご入力ください。', 'お返事できるよう、メールアドレスをご確認ください。', 'お考えの内容を少しお聞かせください。', '送信中…', 'ありがとうございます。お問い合わせを受け取りました。通常1日以内に、私たちが直接お返事します。', '送信できませんでした。もう一度お試しいただくか、bookings@laplandwhispers.com までメールをお送りください。'],
    zh: ['返回页面', '请填写您的姓名。', '请检查您的电子邮箱，以便我们回复。', '请简单介绍一下您的想法。', '正在发送…', '谢谢。我们已收到您的咨询，通常会在一天内亲自回复。', '发送未成功。请重试，或写信至 bookings@laplandwhispers.com。'],
    ko: ['페이지로 돌아가기', '이름을 입력해 주세요.', '답변을 드릴 수 있도록 이메일 주소를 확인해 주세요.', '어떤 계획이신지 간단히 알려주세요.', '보내는 중…', '감사합니다. 문의가 잘 도착했습니다. 보통 하루 안에 저희가 직접 답해 드립니다.', '전송되지 않았습니다. 다시 시도하시거나 bookings@laplandwhispers.com으로 메일을 보내주세요.'],
    ar: ['العودة إلى الصفحة', 'يرجى إضافة اسمكم.', 'يرجى التحقق من البريد الإلكتروني كي نتمكن من الرد.', 'أخبرونا قليلًا بما تفكرون فيه.', 'جارٍ الإرسال…', 'شكرًا لكم. وصلنا طلبكم وسنردّ عليكم شخصيًا، عادةً خلال يوم واحد.', 'لم يتم الإرسال. حاولوا مرة أخرى أو راسلونا على bookings@laplandwhispers.com.']
  };
  var lang = (document.documentElement.lang || 'en').slice(0, 2);
  var TEXT = MSG[lang] || MSG.en;

  // Language menu: close on Escape or a click elsewhere.
  var menu = document.querySelector('details.hd-lang');
  if (menu) {
    document.addEventListener('click', function (e) { if (menu.open && !menu.contains(e.target)) menu.open = false; });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && menu.open) { menu.open = false; menu.querySelector('summary').focus(); }
    });
  }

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
    mute.textContent = TEXT[0];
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
      if (!name.value.trim()) { say(TEXT[1]); name.focus(); return; }
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email.value.trim())) { say(TEXT[2]); email.focus(); return; }
      if (msg && msg.required && !msg.value.trim()) { say(TEXT[3]); msg.focus(); return; }
      var data = { kind: form.getAttribute('data-enquiry'), page: location.pathname, lang: lang };
      Array.prototype.forEach.call(form.elements, function (el) { if (el.name) data[el.name] = el.value; });
      form.setAttribute('aria-busy', 'true'); say(TEXT[4]);
      fetch(form.action, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) })
        .then(function (r) { if (!r.ok) throw new Error(String(r.status)); return r.json(); })
        .then(function () {
          form.removeAttribute('aria-busy');
          Array.prototype.forEach.call(form.querySelectorAll('div, button, .note'), function (el) { el.hidden = true; el.style.display = 'none'; });
          say(TEXT[5]);
        })
        .catch(function () {
          form.removeAttribute('aria-busy');
          say(TEXT[6]);
        });
    });
  });
})();
