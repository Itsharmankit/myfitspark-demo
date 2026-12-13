// FitSpark site behaviour, shared by every page. Each block checks that its elements exist.
// SplitText: page headline reveal. Flip: lineup tab underline. ScrollToPlugin: in-page links.
// ScrollTrigger: the one reveal ([data-reveal]) and the product page section bar.
(() => {
  const root = document.documentElement;
  const $$ = s => [...document.querySelectorAll(s)];
  const reduce = () => window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- Forms with no backend yet: explain instead of pretending to send ----------
  $$('form[data-endpoint]').forEach(form => form.addEventListener('submit', e => {
    e.preventDefault();
    const help = form.querySelector('.form__help');
    const bad = [...form.elements].filter(el => el.willValidate && !el.checkValidity());
    [...form.elements].forEach(el => el.willValidate && el.setAttribute('aria-invalid', !el.checkValidity()));
    if (bad.length) {
      help.classList.add('is-error');
      help.textContent = `Please fill in ${bad.map(el => form.querySelector(`label[for="${el.id}"]`).textContent.toLowerCase()).join(', ')}.`;
      bad[0].focus();
      return;
    }
    if (!form.dataset.endpoint) {
      help.classList.remove('is-error');
      help.innerHTML = 'This form is not connected yet. Please write to <a class="text-link" href="mailto:support@myfitspark.com">support@myfitspark.com</a> or call +91 88825 55953.';
    }
  }));

  // ---------- Cart, kept in this browser until checkout is connected ----------
  // Without the catalog (or without JS) every Add to cart is a plain link to the product page.
  const CAT = window.FS_CATALOG || {};
  const KEY = 'fs-cart';
  const read = () => { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch { return {}; } };
  const write = c => { try { localStorage.setItem(KEY, JSON.stringify(c)); } catch { /* private mode: cart lasts for this page only */ } };
  const inr = n => '₹' + n.toLocaleString('en-IN');
  const motion = () => window.gsap && !reduce();

  function paintCount() {
    const n = Object.values(read()).reduce((a, b) => a + b, 0);
    $$('[data-cart-count]').forEach(el => { el.textContent = n; el.hidden = !n; });
    $$('.nav__cart').forEach(a => a.setAttribute('aria-label', `Cart, ${n} item${n === 1 ? '' : 's'}`));
  }
  function setQty(slug, q) {
    const c = read();
    if (q > 0) c[slug] = q; else delete c[slug];
    write(c);
    paintCount();
  }

  const toast = document.createElement('div');
  toast.className = 'toast';
  toast.setAttribute('role', 'status');
  document.body.append(toast);
  let toastTimer;
  function announce(slug) {
    toast.innerHTML = `<span>${CAT[slug].name} is in your cart.</span> <a class="text-link" href="./cart.html">View cart</a>`;
    toast.classList.add('is-on');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toast.classList.remove('is-on'), 4000);
  }

  function bump() {
    if (motion()) gsap.fromTo('.nav__cart', { scale: 1 }, { scale: 1.25, duration: 0.15, yoyo: true, repeat: 1, ease: 'power2.out' });
  }
  // Flip.fit: a copy of the product photo flies from the button's card into the cart icon
  function fly(btn) {
    const cart = $$('.nav__cart').find(el => el.offsetParent);
    const scope = btn.closest('.card, .col, .tile, .phero, .hero');
    const src = (scope && scope.querySelector('img')) || document.querySelector('.phero__media img');
    if (!motion() || !cart || !src || !src.complete) return bump();
    const r = src.getBoundingClientRect();
    const ghost = src.cloneNode();
    ghost.removeAttribute('loading');
    ghost.alt = '';
    ghost.className = 'fly';
    Object.assign(ghost.style, { left: `${r.left}px`, top: `${r.top}px`, width: `${r.width}px`, height: `${r.height}px` });
    document.body.append(ghost);
    gsap.to(ghost, { opacity: 0.4, duration: 0.7, ease: 'power2.in' });
    Flip.fit(ghost, cart, { scale: true, duration: 0.7, ease: 'power3.in', onComplete: () => { ghost.remove(); bump(); } });
  }

  $$('[data-add]').forEach(btn => btn.addEventListener('click', e => {
    const slug = btn.dataset.add;
    if (!CAT[slug]) return;
    e.preventDefault();
    const c = read();
    setQty(slug, (c[slug] || 0) + 1);
    if (btn.dataset.go === 'cart') { location.href = './cart.html'; return; }
    fly(btn);
    announce(slug);
  }));

  // Cart page
  const list = document.querySelector('[data-cart-list]');
  function totals() {
    const items = Object.entries(read()).filter(([s]) => CAT[s]);
    const sum = items.reduce((a, [s, q]) => a + CAT[s].price * q, 0);
    document.querySelector('[data-cart-empty]').hidden = items.length > 0;
    document.querySelector('[data-cart-summary]').hidden = !items.length;
    document.querySelector('[data-cart-subtotal]').textContent = inr(sum);
    document.querySelector('[data-cart-total]').textContent = inr(sum);
    items.forEach(([s, q]) => {
      const li = list.querySelector(`[data-line="${s}"]`);
      if (!li) return;
      li.querySelector('.qty__n').textContent = q;
      li.querySelector('.line__total').textContent = inr(CAT[s].price * q);
      li.querySelector('[data-step="-1"]').disabled = q <= 1;
    });
  }
  function renderCart() {
    list.innerHTML = Object.entries(read()).filter(([s]) => CAT[s]).map(([s, q]) => {
      const p = CAT[s];
      return `<li class="line" data-line="${s}">
        <a class="line__media" href="${p.url}" tabindex="-1" aria-hidden="true"><img src="${p.img}" alt=""></a>
        <div class="line__info">
          <h2 class="line__name"><a class="name-link" href="${p.url}">${p.name}</a></h2>
          <p class="line__price num">${inr(p.price)} each</p>
          <div class="qty" role="group" aria-label="Quantity of ${p.name}">
            <button class="qty__btn" type="button" data-step="-1" aria-label="One fewer">&minus;</button>
            <output class="qty__n num" aria-live="polite">${q}</output>
            <button class="qty__btn" type="button" data-step="1" aria-label="One more">+</button>
          </div>
        </div>
        <p class="line__total num">${inr(p.price * q)}</p>
        <button class="line__remove" type="button" data-remove>Remove</button>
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
      if (step) { setQty(slug, (read()[slug] || 0) + Number(step.dataset.step)); totals(); return; }
      if (!e.target.closest('[data-remove]')) return;
      const drop = () => {
        const state = motion() ? Flip.getState('.line') : null;
        li.remove();
        setQty(slug, 0);
        totals();
        if (state) Flip.from(state, { duration: 0.4, ease: 'power2.out' }); // the rows below slide up into the gap
        (list.querySelector('[data-remove]') || document.querySelector('[data-cart-empty] a')).focus();
      };
      if (motion()) gsap.to(li, { opacity: 0, x: -32, duration: 0.25, ease: 'power2.in', onComplete: drop });
      else drop();
    });
    document.querySelector('[data-checkout]').addEventListener('click', () => {
      document.querySelector('[data-checkout-help]').textContent = 'Online checkout is not connected yet. To order, call +91 88825 55953 or write to support@myfitspark.com.';
    });
  }
  paintCount();
  window.addEventListener('storage', e => { if (e.key === KEY) { paintCount(); if (list) renderCart(); } });

  // ---------- Preloader and page transitions (one curtain; the head script decides if it starts down) ----------
  let smooth = null; // Lenis, once created below; paused while the curtain covers the page
  const lift = () => requestAnimationFrame(() => {
    if (smooth) smooth.start();
    root.classList.remove('is-covered', 'is-loading');
    root.classList.add('is-lifted');
  });
  if (root.classList.contains('is-loading')) {
    const bar = document.querySelector('.curtain__bar');
    const done = () => {
      if (bar) { bar.style.animation = 'none'; bar.style.transition = 'transform 0.3s'; bar.style.transform = 'scaleX(1)'; }
      try { sessionStorage.setItem('fs-seen', '1'); } catch { /* private mode: preloader may show again */ }
      setTimeout(lift, 350);
    };
    const ready = new Promise(r => document.readyState === 'complete' ? r() : addEventListener('load', r, { once: true }));
    Promise.race([Promise.all([ready, new Promise(r => setTimeout(r, 900))]), new Promise(r => setTimeout(r, 3500))]).then(done);
  } else if (root.classList.contains('is-covered')) lift();
  addEventListener('pageshow', e => { if (e.persisted) lift(); }); // back button restores the page as it was left: covered

  document.addEventListener('click', e => {
    const a = e.target.closest('a[href]');
    if (!a || e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || reduce()) return;
    if (a.target && a.target !== '_self' || a.hasAttribute('download')) return;
    const url = new URL(a.href, location.href);
    if (url.origin !== location.origin || url.pathname === location.pathname || root.classList.contains('is-covered')) return;
    e.preventDefault();
    try { sessionStorage.setItem('fs-nav', '1'); } catch { /* no transition on the next page, nothing else */ }
    root.classList.remove('is-lifted');
    void document.querySelector('.curtain').offsetWidth; // restart from below
    root.classList.add('is-covered');
    setTimeout(() => { location.href = url.href; }, 500);
  });

  if (!window.gsap) { root.classList.remove('js'); return; } // CDN failed: every panel stays visible
  gsap.registerPlugin(ScrollTrigger, ScrollToPlugin, SplitText, Flip);

  // Smooth scroll: GSAP's ticker drives Lenis (autoRaf off, or the page scrolls twice a frame). Off for reduced motion.
  const lenis = window.Lenis && !reduce() ? new Lenis({ autoRaf: false, lerp: 0.1 }) : null;
  if (lenis) {
    smooth = lenis;
    if (root.classList.contains('is-covered')) lenis.stop();
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add(t => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
  }
  // Triggers are measured before lazy images and fonts settle; measure again once they have.
  window.addEventListener('load', () => ScrollTrigger.refresh());
  document.fonts.ready.then(() => ScrollTrigger.refresh());

  const stickyOffset = () => ['.nav', '.subnav']
    .map(s => document.querySelector(s))
    .filter(el => el && getComputedStyle(el).position === 'sticky')
    .reduce((h, el) => {
      const navHidden = document.querySelector('.nav--hidden');
      if (el === navHidden) return h;
      return Math.max(h, (navHidden ? 0 : parseFloat(getComputedStyle(el).top)) + el.offsetHeight); // stuck bars stack by their top, not their sum
    }, 0);

  // The floating bar goes clear and white while it sits over a photo hero.
  const nav = document.querySelector('.nav');
  const photoHero = document.querySelector('main > .hero:first-child, main > .story--page:first-child');
  if (nav && photoHero) ScrollTrigger.create({
    trigger: photoHero, start: 'top bottom', end: () => `bottom ${nav.offsetHeight + 24}px`,
    toggleClass: { targets: nav, className: 'nav--over' },
  });
  // Hide-on-scroll: away while reading down, back on the first scroll up; never while it holds focus.
  if (nav) {
    ScrollTrigger.create({
      onUpdate: self => {
        const hide = self.direction === 1 && self.scroll() > 240 && getComputedStyle(nav).position === 'sticky' && !nav.matches(':focus-within');
        nav.classList.toggle('nav--hidden', hide);
      },
    });
    nav.addEventListener('focusin', () => nav.classList.remove('nav--hidden'));
  }
  // Lazy images above the target can load mid-glide and move it, so land exactly at the end.
  const settle = target => {
    const el = typeof target === 'string' ? document.querySelector(target) : target;
    const drift = el.getBoundingClientRect().top - stickyOffset();
    if (Math.abs(drift) > 2) lenis ? lenis.scrollTo(lenis.scroll + drift, { immediate: true }) : window.scrollBy(0, drift);
  };
  const glide = target => lenis
    ? lenis.scrollTo(target, { offset: -stickyOffset(), duration: 1.1, onComplete: () => settle(target) })
    : gsap.to(window, {
    duration: reduce() ? 0 : 0.9, ease: 'power3.inOut',
    scrollTo: { y: target, offsetY: stickyOffset(), autoKill: true },
    onComplete: () => settle(target),
  });

  // ---------- Homepage lineup tabs ----------
  const tabs = $$('.tab');
  const panels = $$('.panel');
  const bar = document.querySelector('.tabs__bar');

  function select(name, { focus = false } = {}) {
    const tab = tabs.find(t => t.dataset.tab === name);
    const panel = panels.find(p => p.dataset.panel === name);
    if (!tab || !panel) return;
    const barState = Flip.getState(bar);
    tabs.forEach(t => {
      const on = t === tab;
      t.setAttribute('aria-selected', on);
      t.tabIndex = on ? 0 : -1;
    });
    panels.forEach(p => p.classList.toggle('is-active', p === panel));
    tab.appendChild(bar);
    const d = reduce() ? 0 : 0.45;
    Flip.from(barState, { duration: d, ease: 'power3.inOut' });
    if (d) gsap.fromTo(panel.querySelectorAll('.col'), { autoAlpha: 0, y: 16 },
      { autoAlpha: 1, y: 0, duration: 0.4, stagger: 0.06, ease: 'power2.out', overwrite: true });
    if (focus) tab.focus();
  }

  if (tabs.length) {
    select(tabs.find(t => t.getAttribute('aria-selected') === 'true').dataset.tab);
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => select(t.dataset.tab));
      t.addEventListener('keydown', e => {
        const step = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
        let next = step ? (i + step + tabs.length) % tabs.length : null;
        if (e.key === 'Home') next = 0;
        if (e.key === 'End') next = tabs.length - 1;
        if (next === null) return;
        e.preventDefault();
        select(tabs[next].dataset.tab, { focus: true });
      });
    });
  }

  $$('[data-tab-link]').forEach(a => a.addEventListener('click', e => {
    e.preventDefault();
    select(a.dataset.tabLink);
    glide('#lineup');
  }));

  // ---------- In-page links (product section bar, policy contents) ----------
  $$('a[data-scroll]').forEach(a => a.addEventListener('click', e => {
    const target = document.querySelector(a.getAttribute('href'));
    if (!target) return;
    e.preventDefault();
    glide(target);
    history.replaceState(null, '', a.getAttribute('href'));
  }));

  // Product pages: mark the section in view in the sticky bar
  $$('.subnav__links a').forEach(a => {
    const section = document.querySelector(a.getAttribute('href'));
    if (!section) return;
    ScrollTrigger.create({
      trigger: section, start: () => `top ${stickyOffset() + 1}px`, end: 'bottom top',
      onToggle: self => self.isActive ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'),
    });
  });

  // ---------- Motion that only runs when the reader allows it ----------
  const mm = gsap.matchMedia();
  const STACK = '(prefers-reduced-motion: no-preference) and (min-width: 60.01rem) and (min-height: 37.5rem)';
  const TRACK = STACK;
  // One review card arrives: it rises, the avatar pops, the bubble springs from its corner, then the words land
  const popChat = (el, vars) => gsap.timeline(vars)
    .to(el, { opacity: 1, y: 0, duration: 0.6, ease: 'power3.out' })
    .from(el.querySelector('.chat__avatar'), { scale: 0, duration: 0.45, ease: 'back.out(2)' }, '-=0.35')
    .from(el.querySelector('.chat__bubble'), { scale: 0.6, opacity: 0, duration: 0.55, ease: 'back.out(1.6)' }, '-=0.3')
    .from(el.querySelector('.chat__bubble p'), { opacity: 0, y: 8, duration: 0.4, ease: 'power2.out' }, '-=0.2');
  mm.add('(prefers-reduced-motion: no-preference)', () => {
    const title = document.querySelector('.hero__title, .page-title');
    const follow = $$('.hero__lede, .hero .actions, .phead .lede, .phead .actions');
    document.fonts.ready.then(() => {
      if (title) SplitText.create(title, {
        type: 'lines', mask: 'lines', linesClass: 'split-line', autoSplit: true,
        onSplit: self => gsap.from(self.lines, { yPercent: 110, duration: 1, delay: title.matches('.hero__title') ? 0.7 : 0, stagger: 0.08, ease: 'power4.out' }),
      });
      // Section headings rise line by line as they reach the reader
      $$('.section-title:not(.visually-hidden), .story__title').forEach(h => SplitText.create(h, {
        type: 'lines', mask: 'lines', linesClass: 'split-line', autoSplit: true,
        onSplit: self => gsap.from(self.lines, { yPercent: 110, duration: 1, stagger: 0.1, ease: 'power4.out', scrollTrigger: { trigger: h, start: 'top 90%', once: true } }),
      }));
      if (follow.length) gsap.from(follow, { autoAlpha: 0, y: 16, duration: 0.7, delay: document.querySelector('.hero__title') ? 1 : 0.35, stagger: 0.12, ease: 'power2.out' });
    });

    // Homepage hero: a dark curtain lifts, the photo settles from a zoom, then follows the pointer a little and drifts on scroll
    function heroIntro(photo) {
      const hero = photo.parentElement;
      gsap.timeline({ defaults: { ease: 'power3.inOut' } })
        .to('.hero__curtain', { yPercent: -100, duration: 1.1 })
        .fromTo(photo, { scale: 1.3, transformOrigin: '30% 40%' }, { scale: 1, duration: 2.6, ease: 'power2.out' }, 0.1);
      gsap.fromTo(photo, { yPercent: 0 }, { yPercent: 10, ease: 'none', scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom top', scrub: true } });
      if (!matchMedia('(pointer: fine)').matches) return;
      const toX = gsap.quickTo(photo, 'x', { duration: 1.2, ease: 'power3.out' });
      const toY = gsap.quickTo(photo, 'y', { duration: 1.2, ease: 'power3.out' });
      hero.addEventListener('pointermove', e => {
        const r = hero.getBoundingClientRect();
        toX(((e.clientX - r.left) / r.width - 0.5) * -36);
        toY(((e.clientY - r.top) / r.height - 0.5) * -24);
      });
      hero.addEventListener('pointerleave', () => { toX(0); toY(0); });
    }
    // Photo heroes: the picture settles from a slight zoom, then drifts slower than the page (parallax)
    $$('.hero__photo, .story__photo').forEach(photo => {
      const frame = photo.parentElement;
      if (photo.matches('.hero__photo')) return heroIntro(photo);
      if (photo.matches('.story--page .story__photo')) gsap.fromTo(photo, { scale: 1.15 }, { scale: 1, duration: 2.4, ease: 'power2.out' });
      else gsap.set(photo, { scale: 1.2 }); // mid-page photos drift both ways, so they need room above and below
      gsap.fromTo(photo, { yPercent: frame.matches('.hero, .story--page') ? 0 : -8 }, {
        yPercent: 12, ease: 'none',
        scrollTrigger: { trigger: frame, start: frame.matches('.hero, .story--page') ? 'top top' : 'top bottom', end: 'bottom top', scrub: true },
      });
    });
    if (document.querySelector('.hero__copy')) gsap.to('.hero__copy', {
      y: -60, opacity: 0, ease: 'none',
      scrollTrigger: { trigger: '.hero', start: 'center center', end: 'bottom top', scrub: true },
    });

    // Product hero: the product rises into its stage, then floats gently
    const stage = document.querySelector('.phero__media img');
    if (stage) {
      gsap.timeline()
        .from(stage, { scale: 0.85, y: 40, opacity: 0, duration: 1.2, ease: 'power3.out' })
        .to(stage, { y: -10, duration: 2.6, ease: 'sine.inOut', yoyo: true, repeat: -1 });
      gsap.from('.phero__copy > :not(h1)', { opacity: 0, y: 16, duration: 0.7, delay: 0.3, stagger: 0.07, ease: 'power2.out' });
    }

    // Product and story photos open from the bottom edge up as they arrive
    $$('.feature__img, .story__card .story__media').forEach(el => gsap.fromTo(el, { clipPath: 'inset(100% 0% 0% 0%)' }, {
      clipPath: 'inset(0% 0% 0% 0%)', duration: 1.3, ease: 'power4.out',
      scrollTrigger: { trigger: el, start: 'top 85%', once: true },
    }));

    // Buyer reviews: each card rises in turn, the avatar pops, the bubble springs from its corner, then the words land
    const chats = $$('.chat');
    if (chats.length && !matchMedia(TRACK).matches) { // on wide screens the review track pops them in sideways instead
      gsap.set(chats, { opacity: 0, y: 40 });
      ScrollTrigger.batch(chats, {
        start: 'top 85%', once: true,
        onEnter: els => els.forEach((el, i) => popChat(el, { delay: i * 0.15 })),
      });
    }

    // The one reveal: cards and tiles rise in groups, their photos settling from a zoom
    const reveal = $$('[data-reveal]').filter(el => !(el.matches('.feature') && matchMedia(STACK).matches)); // stacked features move by sticking instead
    if (reveal.length) {
      gsap.set(reveal, { opacity: 0, y: 60 }); // opacity, not autoAlpha: lazy images inside visibility:hidden never load
      ScrollTrigger.batch(reveal, {
        start: 'top 88%', once: true,
        onEnter: els => {
          gsap.to(els, { opacity: 1, y: 0, duration: 0.9, stagger: 0.12, ease: 'power3.out' });
          gsap.from(els.map(el => el.querySelector('.card__media img, .video__thumb img')).filter(Boolean),
            { scale: 1.12, duration: 1.4, stagger: 0.12, ease: 'power3.out' });
        },
      });
    }
  });

  // Reviews as a horizontal track: the section stays on screen while scrolling down slides the cards sideways (sticky stage)
  mm.add(TRACK, () => {
    const section = document.querySelector('.quotes');
    const row = section && section.querySelector('.chats');
    if (!row) return;
    section.classList.add('is-track');
    const stage = section.querySelector('.container');
    const inner = () => { const cs = getComputedStyle(stage); return stage.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight); };
    const travel = () => { const last = row.lastElementChild; return Math.max(0, last.offsetLeft + last.offsetWidth - inner()); }; // the last card stops at the content edge, not the window edge
    const size = () => section.style.setProperty('--track-h', `${innerHeight + travel()}px`);
    size();
    ScrollTrigger.addEventListener('refreshInit', size);
    const slide = gsap.to(row, {
      x: () => -travel(), ease: 'none',
      scrollTrigger: { trigger: section, start: 'top top', end: 'bottom bottom', scrub: 0.6, invalidateOnRefresh: true },
    });
    // Cards already in view when the section arrives pop in turn; the rest pop as the track brings them in
    const cards = [...row.querySelectorAll('.chat')];
    const seen = cards.filter(el => el.offsetLeft < inner() * 0.92);
    gsap.set(cards, { opacity: 0, y: 40 });
    ScrollTrigger.create({ trigger: section, start: 'top 70%', once: true, onEnter: () => seen.forEach((el, i) => popChat(el, { delay: i * 0.15 })) });
    cards.filter(el => !seen.includes(el)).forEach(el =>
      ScrollTrigger.create({ trigger: el, containerAnimation: slide, start: 'left 92%', once: true, onEnter: () => popChat(el) }));
    return () => { section.classList.remove('is-track'); section.style.removeProperty('--track-h'); ScrollTrigger.removeEventListener('refreshInit', size); };
  });

  // Product features as stacked cards: each sticks under the bars and the next slides over it (desktop only)
  mm.add(STACK, () => {
    const cards = $$('.features .feature');
    if (cards.length < 2) return;
    const wrap = cards[0].parentElement;
    const top = () => `top ${stickyOffset() + 24}px`;
    wrap.classList.add('is-stacked');
    // Cards stick under the bars (CSS position: sticky); one taller than the space left could never be seen whole, so cap it
    const room = () => {
      wrap.style.setProperty('--stack-top', `${stickyOffset() + 24}px`);
      wrap.style.setProperty('--stack-room', `${innerHeight - stickyOffset() - 48}px`);
    };
    room();
    ScrollTrigger.addEventListener('refreshInit', room);
    cards.slice(0, -1).forEach((card, i) => {
      gsap.to(card, { scale: 0.92, ease: 'none', scrollTrigger: { trigger: cards[i + 1], start: 'top bottom', end: top, scrub: true } });
    });
    return () => { wrap.classList.remove('is-stacked'); ScrollTrigger.removeEventListener('refreshInit', room); };
  });

  // Cards and lineup columns: the product turns toward the pointer (mouse and trackpad only)
  mm.add('(prefers-reduced-motion: no-preference) and (hover: hover) and (pointer: fine)', () => {
    const off = [];
    $$('.card, .col').forEach(box => {
      const img = box.querySelector('.card__media img, .col__img');
      if (!img) return;
      gsap.set(img, { transformPerspective: 900 });
      const rx = gsap.quickTo(img, 'rotationX', { duration: 0.6, ease: 'power3' });
      const ry = gsap.quickTo(img, 'rotationY', { duration: 0.6, ease: 'power3' });
      const sc = gsap.quickTo(img, 'scale', { duration: 0.6, ease: 'power3' });
      const move = e => {
        const r = box.getBoundingClientRect();
        ry(((e.clientX - r.left) / r.width - 0.5) * 16);
        rx(((e.clientY - r.top) / r.height - 0.5) * -16);
        sc(1.06);
      };
      const leave = () => { rx(0); ry(0); sc(1); };
      box.addEventListener('pointermove', move);
      box.addEventListener('pointerleave', leave);
      off.push(() => { box.removeEventListener('pointermove', move); box.removeEventListener('pointerleave', leave); });
    });
    return () => off.forEach(f => f());
  });

  // Hero clip: plays unless the visitor prefers less motion; the button pauses it either way
  const clip = document.querySelector('.hero__video');
  const clipBtn = document.querySelector('.hero__toggle');
  if (clip && clipBtn) {
    const set = play => {
      if (play) clip.play().catch(() => {}); else clip.pause();
      clipBtn.textContent = play ? 'Pause video' : 'Play video';
    };
    clipBtn.hidden = false;
    clipBtn.addEventListener('click', () => set(clip.paused));
    set(!matchMedia('(prefers-reduced-motion: reduce)').matches);
  }

  // Creator videos play in place; a modified click still opens YouTube
  $$('.video__thumb[data-yt]').forEach(a => a.addEventListener('click', e => {
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
    e.preventDefault();
    const f = document.createElement('iframe');
    f.className = 'video__frame';
    f.src = `https://www.youtube-nocookie.com/embed/${a.dataset.yt}?autoplay=1&rel=0`;
    f.title = a.closest('.video').querySelector('.video__title').textContent;
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    f.allowFullscreen = true;
    a.replaceWith(f);
    f.focus();
  }));
})();
