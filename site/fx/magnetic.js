/* Magnetic Pill: pull buttons toward the pointer. Ported from AnimatedWebs. */
(function () {
  if (!window.gsap) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  if (!matchMedia('(pointer: fine)').matches) return;

  var BTN_PULL = 10, LABEL_PULL = 16;

  document.querySelectorAll('.btn--primary, .btn--ghost, .btn--outline').forEach(function (btn) {
    if (btn.classList.contains('btn--nav') || btn.closest('.nav')) return;

    // wrap loose text nodes only; existing child elements stay untouched
    var label = document.createElement('span');
    label.className = 'btn__label';
    Array.from(btn.childNodes).forEach(function (n) { if (n.nodeType === 3 || n.nodeType === 1) label.appendChild(n); });
    btn.appendChild(label);
    btn.classList.add('is-magnetic');

    var ease = 'power3.out', d = 0.5;
    var bx = gsap.quickTo(btn, 'x', { duration: d, ease: ease });
    var by = gsap.quickTo(btn, 'y', { duration: d, ease: ease });
    var lx = gsap.quickTo(label, 'x', { duration: d, ease: ease });
    var ly = gsap.quickTo(label, 'y', { duration: d, ease: ease });
    var el = { duration: 0.9, ease: 'elastic.out(1,0.4)' };
    var bo = gsap.quickTo(btn, 'x', el), bo2 = gsap.quickTo(btn, 'y', el);
    var lo = gsap.quickTo(label, 'x', el), lo2 = gsap.quickTo(label, 'y', el);
    var rect;

    function track(e) {
      var px = e.clientX - rect.left, py = e.clientY - rect.top;
      btn.style.setProperty('--mx', px + 'px');
      btn.style.setProperty('--my', py + 'px');
      var nx = (px / rect.width - 0.5) * 2, ny = (py / rect.height - 0.5) * 2;
      bx(nx * BTN_PULL); by(ny * BTN_PULL);
      lx(nx * LABEL_PULL); ly(ny * LABEL_PULL);
    }

    btn.addEventListener('pointerenter', function (e) { rect = btn.getBoundingClientRect(); track(e); });
    btn.addEventListener('pointermove', function (e) { if (rect) track(e); });
    btn.addEventListener('pointerleave', function () {
      rect = null;
      bo(0); bo2(0); lo(0); lo2(0);
    });
  });
})();
