// FitSpark site behaviour, shared by every page. Each block checks that its elements exist.
// Everything a shopper needs works without GSAP; the motion at the end only adds to it.
(() => {
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const has = name => typeof window[name] !== 'undefined';
  const plugins = ['ScrollTrigger', 'SplitText', 'Flip'].filter(has);
  if (has('gsap')) gsap.registerPlugin(...plugins.map(n => window[n]));
  const motion = (...need) => has('gsap') && need.every(has) && !calm.matches; // a script that failed to load only costs its own effect

  // ---------- Menu ----------
  const nav = $('.nav');
  const toggle = $('.nav__toggle');
  const openMenu = on => { nav.classList.toggle('nav--open', on); toggle.setAttribute('aria-expanded', on); toggle.textContent = on ? 'Close' : 'Menu'; };
  toggle.addEventListener('click', () => openMenu(!nav.classList.contains('nav--open')));
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('nav--open')) { openMenu(false); toggle.focus(); } });
  document.addEventListener('click', e => { if (!nav.contains(e.target)) openMenu(false); });
  nav.addEventListener('focusout', e => { if (e.relatedTarget && !nav.contains(e.relatedTarget)) openMenu(false); });
  // Away while reading down, back on the first scroll up (wide screens only, see styles.css)
  let lastY = scrollY;
  addEventListener('scroll', () => {
    if (Math.abs(scrollY - lastY) < 4) return;
    nav.classList.toggle('nav--hidden', scrollY > lastY && scrollY > 240 && !nav.matches(':focus-within'));
    lastY = scrollY;
  }, { passive: true });
  nav.addEventListener('focusin', () => nav.classList.remove('nav--hidden'));

  // ---------- Forms: one message under each field, then `sent` (below) does what the form is for ----------
  const problem = el => {
    const label = $(`label[for="${el.id}"]`).textContent.toLowerCase().replace('pin', 'PIN');
    if (el.validity.valueMissing) return el.matches('select') ? 'Choose one.' : `Enter your ${label.replace('how can we help?', 'question')}.`;
    if (el.type === 'email') return 'Enter an email like name@example.com.';
    if (el.type === 'tel') return 'Enter a mobile number of 10 digits or more.';
    if (el.id === 'o-pin') return 'Enter a PIN code of 6 digits.';
    return el.validationMessage;
  };
  const check = el => {
    const bad = !el.checkValidity();
    const note = $(`#${el.id}-err`);
    el.setAttribute('aria-invalid', bad);
    if (bad) el.setAttribute('aria-describedby', note.id); else el.removeAttribute('aria-describedby');
    note.textContent = bad ? problem(el) : '';
    note.hidden = !bad;
    return !bad;
  };
  $$('.form').forEach(form => {
    const fields = $$('input, select, textarea', form);
    form.noValidate = true;
    $('[type="submit"]', form).disabled = false;
    fields.forEach(el => el.addEventListener('change', () => { if (el.getAttribute('aria-invalid') === 'true') check(el); }));
    form.addEventListener('submit', e => {
      e.preventDefault();
      const bad = fields.filter(el => !check(el));
      if (bad.length) return bad[0].focus();
      sent[form.dataset.form](form, name => $(`[name="${name}"]`, form).value.trim());
    });
  });

  // ---------- Cart, kept in this browser ----------
  // Without the catalog (or without JS) every Add to cart is a plain link to the product page.
  const CAT = window.FS_CATALOG || {};
  const KEY = 'fs-cart';
  const MAX = 10;
  const inr = n => '₹' + n.toLocaleString('en-IN');
  let memory = null; // private mode: the cart lasts for this page only
  function read() { // [slug, quantity] pairs, and only products and amounts that make sense
    let c = memory;
    try { c = c || JSON.parse(localStorage.getItem(KEY)); } catch { /* unreadable: start empty */ }
    return Object.entries(c || {}).filter(([s, q]) => Object.hasOwn(CAT, s) && q >= 1).map(([s, q]) => [s, Math.min(MAX, Math.floor(q))]);
  }
  const count = slug => (read().find(([s]) => s === slug) || [0, 0])[1];
  function setQty(slug, q) {
    const c = Object.fromEntries(read());
    if (q > 0) c[slug] = Math.min(MAX, q); else delete c[slug];
    try { localStorage.setItem(KEY, JSON.stringify(c)); } catch { memory = c; }
    paintCount();
  }
  function paintCount() {
    const n = read().reduce((sum, [, q]) => sum + q, 0);
    $$('[data-cart-count]').forEach(el => { el.textContent = n; el.hidden = !n; });
    $$('.nav__cart').forEach(a => a.setAttribute('aria-label', `Cart, ${n} item${n === 1 ? '' : 's'}`));
  }

  const toast = document.createElement('div');
  toast.className = 'toast';
  toast.setAttribute('role', 'status');
  document.body.append(toast);
  let toastTimer;
  const hideLater = () => { clearTimeout(toastTimer); toastTimer = setTimeout(() => toast.classList.remove('is-on'), 6000); };
  function say(text, action) {
    toast.innerHTML = '<span></span>';
    toast.firstChild.textContent = text;
    toast.append(action);
    toast.classList.add('is-on');
    hideLater();
  }
  // Stay while someone is reading or reaching for the action
  ['pointerenter', 'focusin'].forEach(t => toast.addEventListener(t, () => clearTimeout(toastTimer)));
  ['pointerleave', 'focusout'].forEach(t => toast.addEventListener(t, hideLater));
  const viewCart = () => { const a = document.createElement('a'); a.href = './cart.html'; a.textContent = 'View cart'; return a; };

  // Flip.fit: a copy of the product photo flies into the cart, when the cart is on screen to receive it
  function fly(btn) {
    const cart = $('.nav__cart');
    const cell = btn.closest('td');
    const src = cell ? $(`thead th:nth-child(${cell.cellIndex + 1}) img`, cell.closest('table')) : $('img', btn.closest('.card') || $('.gallery__main'));
    const r = src && src.getBoundingClientRect();
    if (!motion('Flip') || !r || !r.width || r.bottom < 0 || r.top > innerHeight || cart.getBoundingClientRect().bottom <= 0) return;
    const ghost = src.cloneNode();
    ghost.removeAttribute('loading');
    ghost.alt = '';
    ghost.className = 'fly';
    Object.assign(ghost.style, { left: `${r.left}px`, top: `${r.top}px`, width: `${r.width}px`, height: `${r.height}px` });
    document.body.append(ghost);
    gsap.to(ghost, { opacity: 0.4, duration: 0.6, ease: 'power2.in' });
    Flip.fit(ghost, cart, { scale: true, duration: 0.6, ease: 'power3.in', onComplete: () => {
      ghost.remove();
      gsap.fromTo('.nav__count', { scale: 1.4 }, { scale: 1, duration: 0.3, ease: 'power3.out' });
    } });
  }

  $$('[data-add]').forEach(btn => btn.addEventListener('click', e => {
    const slug = btn.dataset.add;
    if (!Object.hasOwn(CAT, slug)) return;
    e.preventDefault();
    const full = count(slug) >= MAX;
    if (!full) setQty(slug, count(slug) + 1);
    if (btn.dataset.go === 'cart') { location.href = './cart.html'; return; }
    if (!full) fly(btn);
    say(full ? `Your cart already has ${MAX} of these. Call us for a bigger order.` : `${CAT[slug].name} is in your cart.`, viewCart());
  }));

  // Cart page
  const list = $('[data-cart-list]');
  function totals() {
    const items = read();
    const sum = inr(items.reduce((a, [s, q]) => a + CAT[s].price * q, 0));
    $('[data-cart-empty]').hidden = items.length > 0;
    $('[data-cart-summary]').hidden = !items.length;
    $('[data-cart-subtotal]').textContent = sum;
    $('[data-cart-total]').textContent = sum;
    items.forEach(([s, q]) => {
      const li = $(`[data-line="${s}"]`, list);
      if (!li) return;
      $('.qty__n', li).textContent = q;
      $('.line__total', li).textContent = inr(CAT[s].price * q);
      $('[data-step="-1"]', li).disabled = q <= 1;
      $('[data-step="1"]', li).disabled = q >= MAX;
    });
    const order = ['Hi FitSpark, I would like to order:', ...items.map(([s, q]) => `${q} x ${CAT[s].name}, ${inr(CAT[s].price * q)}`), `Total: ${sum}`].join('\n');
    $('[data-order="whatsapp"]').href = `https://wa.me/?text=${encodeURIComponent(order)}`;
    $('[data-order="email"]').href = `mailto:fitspark@example.com?subject=${encodeURIComponent('Order from the website')}&body=${encodeURIComponent(order)}`;
  }
  function renderCart() {
    list.innerHTML = read().map(([s, q]) => {
      const p = CAT[s];
      return `<li class="line" data-line="${s}">
        <a class="line__media" href="${p.url}" tabindex="-1" aria-hidden="true"><img src="${p.img}" width="600" height="450" alt=""></a>
        <h2 class="line__name"><a href="${p.url}">${p.name}</a> <span class="line__each num">${inr(p.price)} each</span></h2>
        <p class="line__total num">${inr(p.price * q)}</p>
        <div class="line__tools">
          <div class="qty" role="group" aria-label="Quantity of ${p.name}">
            <button class="qty__btn" type="button" data-step="-1" aria-label="One fewer">&minus;</button>
            <output class="qty__n num" aria-live="polite">${q}</output>
            <button class="qty__btn" type="button" data-step="1" aria-label="One more">+</button>
          </div>
          <button class="link-btn" type="button" data-remove aria-label="Remove ${p.name}">Remove</button>
        </div>
      </li>`;
    }).join('');
    totals();
  }
  if (list) {
    renderCart();
    list.addEventListener('click', e => {
      const li = e.target.closest('.line');
      if (!li) return;
      const slug = li.dataset.line;
      const step = e.target.closest('[data-step]');
      if (step) { setQty(slug, count(slug) + Number(step.dataset.step)); totals(); return; }
      if (!e.target.closest('[data-remove]') || !count(slug)) return;
      const had = count(slug);
      setQty(slug, 0); // before the animation, so leaving mid-way still removes it
      const undo = document.createElement('button');
      undo.type = 'button';
      undo.className = 'link-btn';
      undo.textContent = 'Undo';
      undo.addEventListener('click', () => { setQty(slug, had); renderCart(); toast.classList.remove('is-on'); $(`[data-line="${slug}"] [data-remove]`, list).focus(); });
      say(`${CAT[slug].name} was removed.`, undo);
      const drop = () => {
        if (!li.isConnected) return; // undone meanwhile
        const state = motion('Flip') ? Flip.getState('.line') : null;
        li.remove();
        totals();
        if (state) Flip.from(state, { duration: 0.35, ease: 'power2.out' }); // the rows below slide up into the gap
        if (!toast.contains(document.activeElement)) ($('[data-remove]', list) || $('[data-cart-empty] a')).focus();
      };
      if (motion('Flip')) gsap.to(li, { opacity: 0, x: -24, duration: 0.2, ease: 'power2.in', onComplete: drop });
      else drop();
    });
  }
  paintCount();

  // ---------- Demo account, checkout and requests: all of it stays in this browser, and passwords are never kept ----------
  const load = (key, none) => { try { return JSON.parse(localStorage.getItem(key)) || none; } catch { return none; } };
  const save = (key, value) => { try { localStorage.setItem(key, JSON.stringify(value)); } catch { /* private mode: lasts for this page */ } };
  const number = () => `FS-${Math.floor(1e5 + Math.random() * 9e5)}`;
  let user = load('fs-user', {});
  let orders = load('fs-orders', []);
  const bill = (el, items) => {
    el.innerHTML = items.map(([s, q]) => `<div><dt>${q} × ${CAT[s].name}</dt><dd class="num">${inr(CAT[s].price * q)}</dd></div>`).join('')
      + `<div><dt>Shipping</dt><dd>Free</dd></div><div class="summary__total"><dt>Total</dt><dd class="num">${inr(items.reduce((a, [s, q]) => a + CAT[s].price * q, 0))}</dd></div>`;
  };

  function paintAccount() {
    $$('[data-account-link]').forEach(a => { a.textContent = user.on ? 'Account' : 'Log in'; });
    if (!$('[data-account]')) return;
    $('[data-account]').hidden = !user.on;
    $('[data-auth]').hidden = !!user.on;
    $('.page-title').textContent = user.on ? `Hello, ${user.name}` : 'Your account';
    $('[data-account-lede]').textContent = user.on ? user.email : 'You can also order without an account.';
    const mine = orders.filter(o => user.on && o.email === user.email);
    $('[data-orders-none]').hidden = mine.length > 0;
    $('[data-orders]').replaceChildren(...mine.map(o => {
      const li = document.createElement('li');
      li.className = 'post';
      li.innerHTML = '<span class="post__title"></span><span class="post__date"></span>';
      li.firstChild.textContent = o.what;
      li.lastChild.textContent = `${o.id}, ${o.date}, ${o.total}`;
      return li;
    }));
  }
  const logIn = u => { user = { ...u, on: true }; save('fs-user', user); paintAccount(); scrollTo(0, 0); };
  if ($('[data-logout]')) $('[data-logout]').addEventListener('click', () => { user.on = false; save('fs-user', user); paintAccount(); $('#l-email').focus(); });

  const buying = $('[data-checkout]');
  function paintCheckout() {
    const items = read();
    buying.hidden = !items.length;
    $('[data-checkout-empty]').hidden = items.length > 0;
    bill($('[data-bill]'), items);
  }
  if (buying) {
    paintCheckout();
    if (user.on) [['name', user.name], ['email', user.email], ['phone', user.phone]].forEach(([k, v]) => { $(`#o-${k}`).value = v || ''; });
  }

  const sent = {
    login(form, get) {
      const email = get('Email').toLowerCase();
      logIn(user.email === email ? user : { email, name: email.split('@')[0] });
    },
    join(form, get) { logIn({ name: get('Full name'), email: get('Email').toLowerCase(), phone: get('Mobile number') }); },
    request(form, get) {
      $('[data-form-status]', form).textContent = `Thank you. Your request number is ${number()}. This is a demo, so nothing was sent.`;
      form.reset();
    },
    order(form, get) {
      const items = read(); // another tab may have changed the cart
      if (!items.length) return paintCheckout();
      const id = number();
      bill($('[data-placed-bill]'), items);
      $('[data-placed-id]').textContent = `Order ${id}`;
      $('[data-placed-to]').textContent = `Going to ${get('Full name')}, ${get('Address')}, ${get('City')} ${get('PIN code')}. Payment: ${get('Payment')}.`;
      orders = [{ id, email: get('Email').toLowerCase(), date: new Date().toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' }),
        what: items.map(([s, q]) => `${q} × ${CAT[s].name}`).join(', '), total: $('[data-placed-bill] .summary__total dd').textContent }, ...orders];
      save('fs-orders', orders);
      if (!user.on) { user = { name: get('Full name'), email: get('Email').toLowerCase(), phone: get('Mobile number'), on: true }; save('fs-user', user); paintAccount(); } // so "See your orders" has something to show
      items.forEach(([s]) => setQty(s, 0));
      buying.hidden = true;
      $('[data-placed]').hidden = false;
      $('[data-checkout-lede]').textContent = `Thank you, ${get('Full name')}.`;
      const h = $('.page-title');
      h.textContent = 'Order placed';
      scrollTo(0, 0);
      h.focus({ preventScroll: true });
    },
  };
  paintAccount();
  addEventListener('storage', e => { if (e.key === KEY) { paintCount(); if (list) renderCart(); if (buying && $('[data-placed]').hidden) paintCheckout(); } });
  addEventListener('pageshow', e => { if (e.persisted) { paintCount(); if (list) renderCart(); if (buying && $('[data-placed]').hidden) paintCheckout(); } }); // back button shows an old copy of the page

  // ---------- Product photos ----------
  const main = $('.gallery__main img');
  $$('[data-shot]').forEach(a => a.addEventListener('click', e => {
    if (e.metaKey || e.ctrlKey || e.shiftKey) return;
    e.preventDefault();
    main.removeAttribute('srcset');
    main.src = a.href;
    main.alt = main.alt.replace(/(, photo \d)?$/, `, photo ${$$('[data-shot]').indexOf(a) + 1}`);
    $$('[data-shot]').forEach(x => x.toggleAttribute('aria-current', x === a));
    a.setAttribute('aria-current', 'true');
  }));

  // ---------- Compare: on small screens, two models at a time ----------
  $$('[data-compare]').forEach(table => {
    const names = $$('.cmp__model span', table).map(el => el.textContent);
    const shown = names.length > 3 ? [1, 3] : [0, names.length - 1]; // the action cameras open on the i15 and the Dolphin 2.0
    const bar = document.createElement('div');
    bar.className = 'cmp-pick';
    bar.innerHTML = ['Compare', 'With'].map(l => `<label>${l}<select>${names.map((n, i) => `<option value="${i}">${n}</option>`).join('')}</select></label>`).join('');
    const picks = $$('select', bar);
    const paint = () => {
      picks.forEach((p, i) => { p.value = shown[i]; });
      $$('tr', table).forEach(tr => [...tr.cells].slice(1).forEach((c, i) => { c.classList.toggle('is-off', !shown.includes(i)); c.style.order = shown.indexOf(i) + 1; }));
    };
    picks.forEach((p, i) => p.addEventListener('change', () => {
      const v = Number(p.value);
      if (shown[1 - i] === v) shown[1 - i] = shown[i]; // picking the other column's model swaps them
      shown[i] = v;
      paint();
    }));
    table.parentElement.before(bar);
    paint();
  });

  // ---------- Homepage tabs ----------
  const tabs = $$('.tab');
  const bar = $('.tabs__bar');
  function select(tab, focus) {
    const from = motion('Flip') && bar.offsetParent ? Flip.getState(bar) : null;
    tabs.forEach(t => { t.setAttribute('aria-selected', t === tab); t.tabIndex = t === tab ? 0 : -1; });
    $$('.panel').forEach(p => p.classList.toggle('is-active', p.dataset.panel === tab.dataset.tab));
    tab.append(bar);
    if (from) Flip.from(from, { duration: 0.35, ease: 'power3.out' });
    if (focus) tab.focus();
    if (has('ScrollTrigger')) ScrollTrigger.refresh();
  }
  if (tabs.length) {
    select(tabs[0]);
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => select(t));
      t.addEventListener('keydown', e => {
        const to = { ArrowRight: (i + 1) % tabs.length, ArrowLeft: (i + tabs.length - 1) % tabs.length, Home: 0, End: tabs.length - 1 }[e.key];
        if (to === undefined) return;
        e.preventDefault();
        select(tabs[to], true);
      });
    });
  }

  // ---------- Product bar: mark the section in view ----------
  const seen = new IntersectionObserver(es => es.forEach(e => {
    const a = $(`.subnav__links a[href="#${e.target.id}"]`);
    if (e.isIntersecting) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
  }), { rootMargin: '-30% 0px -69% 0px' });
  $$('.subnav__links a').forEach(a => { const s = $(a.hash); if (s) seen.observe(s); });

  // On phones that bar rests while the page's own Add to cart is on screen
  const buy = $('.phero [data-add]');
  if (buy) new IntersectionObserver(([e]) => $('.subnav').classList.toggle('subnav--rest', e.isIntersecting), { threshold: 1 }).observe(buy);

  // ---------- Hero scenes: the next one opens through a circle, from the lens or lamp in it ----------
  const scenes = $$('.hero__scene'), picks = $$('.hero__pick'), pauser = $('.hero__toggle');
  let scene = 0, opening, playing;
  function show(n) {
    if (n === scene) return;
    opening?.progress(1); // a quick second pick finishes the first
    const old = scenes[scene], next = scenes[n];
    scene = n;
    next.classList.add('is-on');
    $$('.hero__item').forEach((x, i) => x.classList.toggle('is-on', i === n));
    picks.forEach((b, i) => b.setAttribute('aria-pressed', i === n));
    const done = () => { old.classList.remove('is-on'); if (has('gsap')) gsap.set([next, old.querySelector('img')], { clearProps: 'all' }); };
    if (!motion()) return done();
    const at = getComputedStyle(next).getPropertyValue('--lens');
    scenes.forEach(x => { x.style.zIndex = x === next ? -1 : -2; });
    opening = gsap.fromTo(next, { clipPath: `circle(0% at ${at})` }, { clipPath: `circle(145% at ${at})`, duration: 1.1, ease: 'power2.inOut', onComplete: done });
    gsap.fromTo('.hero__item.is-on > *', { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.5, delay: 0.35, stagger: 0.08, ease: 'power3.out', clearProps: 'all' });
  }
  // One round on its own, 6 s a scene, with a pause button; a pick ends it
  function play(left) {
    playing = gsap.timeline({ onComplete: () => { show((scene + 1) % scenes.length); if (left > 1) play(left - 1); else stop(); } })
      .fromTo(picks[scene].lastElementChild, { scaleX: 0 }, { scaleX: 1, duration: 6, ease: 'none', clearProps: 'transform' })
      .fromTo(scenes[scene].querySelector('img'), { scale: 1 }, { scale: 1.05, duration: 7, ease: 'none' }, 0);
  }
  function stop() {
    playing?.kill();
    if (has('gsap')) gsap.set('.hero__time', { clearProps: 'all' });
    pauser.hidden = true;
  }
  picks.forEach((b, i) => b.addEventListener('click', () => { stop(); $('.hero__copy').setAttribute('aria-live', 'polite'); show(i); }));
  if (picks.length && motion()) {
    pauser.hidden = false;
    pauser.addEventListener('click', () => { playing.paused(!playing.paused()); pauser.textContent = playing.paused() ? 'Play' : 'Pause'; });
    play(scenes.length);
  }

  // Creator videos play in place; a modified click still opens YouTube
  $$('.video__thumb').forEach(a => a.addEventListener('click', e => {
    if (e.metaKey || e.ctrlKey || e.shiftKey) return;
    e.preventDefault();
    const f = document.createElement('iframe');
    f.className = 'video__frame';
    f.src = `https://www.youtube-nocookie.com/embed/${a.dataset.yt}?autoplay=1&rel=0`;
    f.title = $('.video__title', a.closest('.video')).textContent;
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    f.allowFullscreen = true;
    a.replaceWith(f);
    f.focus();
  }));

  // ---------- Motion, only when the reader allows it ----------
  if (!motion('ScrollTrigger')) return;
  // Smooth scroll: GSAP's ticker drives Lenis, so both move in the same frame. anchors: in-page links glide too.
  if (has('Lenis') && matchMedia('(pointer: fine)').matches) {
    const lenis = new Lenis({ autoRaf: false, lerp: 0.12, anchors: true });
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add(t => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
  }
  // The main heading rises once, except where its words change later (SplitText would put the old ones back)
  const title = $('.hero__title, .page-title:not([data-live]), .story__title');
  if (title && has('SplitText')) document.fonts.ready.then(() => SplitText.create(title, {
    type: 'lines', mask: 'lines', autoSplit: true,
    onSplit: self => gsap.from(self.lines, { yPercent: 105, duration: 0.5, stagger: 0.06, ease: 'power3.out' }),
  }));
  // Cards below the fold fade in as they arrive; whatever is already on screen stays put
  const later = $$('[data-reveal]').filter(el => el.getBoundingClientRect().top > innerHeight);
  if (later.length) {
    gsap.set(later, { opacity: 0 });
    ScrollTrigger.batch(later, { start: 'top 92%', once: true, onEnter: els => gsap.to(els, { opacity: 1, duration: 0.4, ease: 'power2.out', clearProps: 'opacity' }) });
  }
  addEventListener('load', () => ScrollTrigger.refresh());
})();
