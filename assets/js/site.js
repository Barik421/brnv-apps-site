(function () {
  'use strict';
  var canHover = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fx = canHover && !reduced;

  /* Reveal on scroll */
  var rev = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !reduced) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -10% 0px' });
    rev.forEach(function (el) { io.observe(el); });
  } else { rev.forEach(function (el) { el.classList.add('in'); }); }

  /* Preselect project type from "Discuss" links */
  var sel = document.getElementById('project-type');
  document.querySelectorAll('a[data-type]').forEach(function (a) {
    a.addEventListener('click', function () { if (sel) sel.value = a.getAttribute('data-type'); });
  });

  /* Contact form via Web3Forms (15 s timeout, mailto fallback with the request prefilled) */
  var form = document.getElementById('contact-form');
  if (form) {
    var err = document.getElementById('form-error'), errText = document.getElementById('form-error-text');
    var mail = document.getElementById('form-mailto'), ok = document.getElementById('form-ok');
    var btn = form.querySelector('button[type=submit]'), label = btn.textContent;
    function showErr(msg, withMail, data) {
      errText.textContent = msg;
      if (withMail && data) {
        var body = 'Name: ' + data.name + '\nEmail: ' + data.email + '\nProject type: ' + data.project_type + '\n\n' + data.message;
        mail.href = 'mailto:mbrnvwork@gmail.com?subject=' + encodeURIComponent(data.subject) + '&body=' + encodeURIComponent(body);
        mail.classList.remove('hidden');
      } else { mail.classList.add('hidden'); }
      err.classList.remove('hidden');
    }
    form.addEventListener('input', function () { err.classList.add('hidden'); });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.checkValidity()) { showErr(window.BRNV.formInvalid, false); return; }
      var data = {};
      new FormData(form).forEach(function (v, k) { data[k] = v; });
      if (data.botcheck) return;
      if (sel) data.project_type = sel.options[sel.selectedIndex].text;
      data.replyto = data.email;
      btn.disabled = true; btn.textContent = window.BRNV.sending;
      var ctrl = 'AbortController' in window ? new AbortController() : null;
      var timer = setTimeout(function () { if (ctrl) ctrl.abort(); }, 15000);
      fetch(form.action, {
        method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify(data), signal: ctrl ? ctrl.signal : undefined
      }).then(function (r) { return r.json().then(function (j) { if (!r.ok || !j.success) throw new Error(j.message || 'fail'); }); })
        .then(function () { form.reset(); err.classList.add('hidden'); ok.classList.remove('hidden'); ok.classList.add('flex'); })
        .catch(function () { showErr(window.BRNV.formErr, true, data); })
        .then(function () { clearTimeout(timer); btn.disabled = false; btn.textContent = label; });
    });
  }

  /* Text Shortcuts concept demo: ";sig" expands into full text */
  document.querySelectorAll('.sc-demo').forEach(function (d) {
    var typed = d.querySelector('.sc-typed'), caret = d.querySelector('.sc-caret'), out = d.querySelector('.sc-out');
    var word = d.getAttribute('data-typed');
    function final() { typed.textContent = ''; caret.style.display = 'none'; out.classList.remove('hidden'); }
    if (reduced) { final(); return; }
    var running = false;
    function cycle() {
      typed.textContent = ''; out.classList.add('hidden'); caret.style.display = '';
      var i = 0;
      (function type() {
        if (i < word.length) { typed.textContent += word[i++]; setTimeout(type, 140); return; }
        setTimeout(function () {
          final();
          setTimeout(cycle, 3200);
        }, 450);
      })();
    }
    var io2 = new IntersectionObserver(function (es) {
      if (es[0].isIntersecting && !running) { running = true; cycle(); io2.disconnect(); }
    });
    io2.observe(d);
  });

  if (!fx) return;

  /* Cursor trail: replaces the system cursor (except over form fields) */
  document.documentElement.classList.add('fx-cursor');
  var N = 10, dots = [], mx = -100, my = -100, moved = false;
  for (var i = 0; i < N; i++) {
    var d = document.createElement('div'), s = i === 0 ? 10 : Math.max(3, 8 - i * 0.5);
    d.className = 'trail-dot'; d.style.width = d.style.height = s + 'px'; d.style.opacity = '0';
    if (i === 0) { d.style.background = '#F2F0FF'; d.style.boxShadow = '0 0 0 2px rgba(127,119,221,.55)'; d.style.zIndex = '10000'; }
    d.setAttribute('aria-hidden', 'true'); document.body.appendChild(d);
    dots.push({ el: d, x: -100, y: -100, s: s });
  }
  var overField = false;
  window.addEventListener('mousemove', function (e) {
    mx = e.clientX; my = e.clientY; moved = true;
    overField = !!(e.target.closest && e.target.closest('input,textarea,select'));
  }, { passive: true });
  document.addEventListener('mouseleave', function () { moved = false; dots.forEach(function (o) { o.el.style.opacity = '0'; }); });
  (function loop() {
    if (moved) {
      var lx = mx, ly = my;
      dots.forEach(function (o, k) {
        if (k === 0) { o.x = mx; o.y = my; } else { o.x += (lx - o.x) * 0.38; o.y += (ly - o.y) * 0.38; }
        o.el.style.transform = 'translate3d(' + (o.x - o.s / 2) + 'px,' + (o.y - o.s / 2) + 'px,0)';
        o.el.style.opacity = overField ? '0' : (k === 0 ? '1' : String(((N - k) / N) * 0.6));
        lx = o.x; ly = o.y;
      });
    }
    requestAnimationFrame(loop);
  })();

  /* Headings: letters react to the cursor (hero + every section title) */
  document.querySelectorAll('#hero-headline, main h2').forEach(function (h) {
    var text = h.textContent.replace(/\s+/g, ' ').trim();
    h.setAttribute('aria-label', text);
    h.innerHTML = text.split(' ').map(function (w) {
      return '<span class="hero-word" aria-hidden="true">' + w.split('').map(function (c) { return '<span class="hero-char">' + c + '</span>'; }).join('') + '</span>';
    }).join(' ');
    var chars = h.querySelectorAll('.hero-char');
    h.addEventListener('mousemove', function (e) {
      chars.forEach(function (c) {
        var r = c.getBoundingClientRect();
        var dist = Math.hypot(e.clientX - (r.left + r.width / 2), e.clientY - (r.top + r.height / 2));
        var k = Math.max(0, 1 - dist / 90);
        c.style.transform = k ? 'translateY(' + (-8 * k).toFixed(1) + 'px)' : '';
        c.style.color = k > 0.35 ? '#A9A3E8' : '';
      });
    });
    h.addEventListener('mouseleave', function () { chars.forEach(function (c) { c.style.transform = ''; c.style.color = ''; }); });
  });

  /* Product cards tilt + reflection */
  document.querySelectorAll('.tilt').forEach(function (card) {
    var glare = card.querySelector('.glare');
    card.addEventListener('mousemove', function (e) {
      var r = card.getBoundingClientRect(), px = (e.clientX - r.left) / r.width, py = (e.clientY - r.top) / r.height;
      card.style.transform = 'perspective(1100px) rotateX(' + ((0.5 - py) * 4).toFixed(2) + 'deg) rotateY(' + ((px - 0.5) * 4).toFixed(2) + 'deg)';
      if (glare) { glare.style.opacity = '1'; glare.style.background = 'radial-gradient(circle at ' + px * 100 + '% ' + py * 100 + '%, rgba(169,163,232,.14), transparent 55%)'; }
    });
    card.addEventListener('mouseleave', function () { card.style.transform = ''; if (glare) glare.style.opacity = '0'; });
  });
})();
