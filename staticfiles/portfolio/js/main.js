(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const editing = document.body.classList.contains('editing');

  // Split the name into letters for the entrance animation
  const nameEl = $('[data-split]');
  if (nameEl && !editing) {
    const text = nameEl.textContent.trim();
    nameEl.setAttribute('aria-label', text);
    nameEl.innerHTML = [...text].map((c, i) =>
      c === ' ' ? '<span class="sp" aria-hidden="true"></span>' : `<span class="ch" aria-hidden="true" style="--i:${i}">${c}</span>`).join('');
  }

  // Typing roles
  const typed = $('#typed');
  let roles = ['software'];
  try { roles = JSON.parse($('#roles-data').textContent); } catch (e) {}
  if (typed) {
    if (reduced || editing) typed.textContent = roles[0];
    else {
      let r = 0, c = 0, del = false;
      const tick = () => {
        const word = roles[r];
        typed.textContent = word.slice(0, c);
        if (!del && c === word.length) { del = true; return setTimeout(tick, 1400); }
        if (del && c === 0) { del = false; r = (r + 1) % roles.length; }
        c += del ? -1 : 1;
        setTimeout(tick, del ? 28 : 65);
      };
      setTimeout(tick, 1400);
    }
  }

  // Scroll progress, cursor glow, nav menu
  const bar = $('#progress');
  const timeline = $('#timeline'), fill = $('#line');
  const onScroll = () => {
    const h = document.documentElement;
    bar.style.width = (h.scrollTop / (h.scrollHeight - h.clientHeight || 1)) * 100 + '%';
    if (timeline) {
      const r = timeline.getBoundingClientRect();
      const p = Math.min(1, Math.max(0, (innerHeight * .7 - r.top) / r.height));
      fill.style.height = p * 100 + '%';
    }
  };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  const glow = $('#glow');
  addEventListener('pointermove', e => { glow.style.transform = `translate(${e.clientX - 210}px,${e.clientY - 210}px)`; });

  const burger = $('#burger'), menu = $('#menu');
  burger.addEventListener('click', () => {
    const open = menu.classList.toggle('open');
    burger.setAttribute('aria-expanded', open);
  });
  $$('#menu a').forEach(a => a.addEventListener('click', () => { menu.classList.remove('open'); burger.setAttribute('aria-expanded', false); }));

  // Reveal on scroll + count-up numbers
  const countUp = el => {
    const end = parseFloat(el.dataset.count), dec = +el.dataset.dec || 0;
    if (reduced) { el.textContent = end.toFixed(dec); return; }
    const t0 = performance.now(), dur = 1600;
    const step = t => {
      const k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3);
      el.textContent = (end * e).toFixed(dec);
      if (k < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  const io = new IntersectionObserver(entries => entries.forEach(en => {
    if (!en.isIntersecting) return;
    en.target.classList.add('in');
    $$('[data-count]', en.target).forEach(countUp);
    io.unobserve(en.target);
  }), { threshold: .15 });
  $$('.reveal').forEach(el => io.observe(el));

  // 3D tilt + moving highlight on cards
  if (!reduced && !editing) $$('.tilt').forEach(card => {
    card.addEventListener('pointermove', e => {
      const b = card.getBoundingClientRect();
      const x = (e.clientX - b.left) / b.width, y = (e.clientY - b.top) / b.height;
      card.style.transform = `perspective(900px) rotateY(${(x - .5) * 8}deg) rotateX(${(.5 - y) * 8}deg) translateY(-4px)`;
      card.style.setProperty('--mx', x * 100 + '%'); card.style.setProperty('--my', y * 100 + '%');
    });
    card.addEventListener('pointerleave', () => { card.style.transform = ''; });
  });

  // Contact form (AJAX; falls back to a normal POST without JS)
  const form = $('#contact-form'), status = $('#status');
  form.addEventListener('submit', async e => {
    e.preventDefault();
    status.className = 'status'; status.textContent = 'Sending…';
    try {
      const res = await fetch(form.action, { method: 'POST', body: new FormData(form), headers: { 'X-Requested-With': 'XMLHttpRequest' } });
      if (res.ok) { form.reset(); status.className = 'status ok'; status.textContent = 'Message sent. Thank you, I will reply soon.'; }
      else { status.className = 'status err'; status.textContent = 'Please check your name, email and message, then send again.'; }
    } catch { status.className = 'status err'; status.textContent = 'Could not send. Check your connection and try again.'; }
  });

  // Hidden editor shortcut: Ctrl+Shift+E opens the login page
  addEventListener('keydown', e => {
    if (e.ctrlKey && e.shiftKey && e.key.toLowerCase() === 'e') { e.preventDefault(); location.href = '/login/'; }
  });
})();
