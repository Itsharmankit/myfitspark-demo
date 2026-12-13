/* Prism Cards spotlight (ported from AnimatedWebs): sets --mx/--my on .col and .card. */
(function () {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches || !matchMedia('(pointer: fine)').matches) return;
  document.querySelectorAll('.col, .card').forEach(function (el) {
    el.classList.add('has-spotlight');
    var raf = 0, x = 0, y = 0;
    el.addEventListener('pointermove', function (e) {
      var r = el.getBoundingClientRect();
      x = e.clientX - r.left;
      y = e.clientY - r.top;
      if (raf) return;
      raf = requestAnimationFrame(function () {
        raf = 0;
        el.style.setProperty('--mx', x + 'px');
        el.style.setProperty('--my', y + 'px');
      });
    });
  });
})();
