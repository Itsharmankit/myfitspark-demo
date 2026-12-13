/* Card-grid glow follows the cursor: sets --gx/--gy on the grid; styles.css draws it in ::after. */
(function () {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches || !matchMedia('(pointer: fine)').matches) return;
  document.querySelectorAll('.cards, .press .vgrid, .chats').forEach(function (grid) {
    var raf = 0, x = 0, y = 0;
    grid.addEventListener('pointermove', function (e) {
      var r = grid.getBoundingClientRect();
      // ::after overhangs the grid by 6% each side and 12% top and bottom, so measure in its box
      x = e.clientX - r.left + r.width * 0.06;
      y = e.clientY - r.top + r.height * 0.12;
      if (raf) return;
      raf = requestAnimationFrame(function () {
        raf = 0;
        grid.style.setProperty('--gx', x + 'px');
        grid.style.setProperty('--gy', y + 'px');
      });
    });
    grid.addEventListener('pointerenter', function () { grid.classList.add('is-glowing'); });
    grid.addEventListener('pointerleave', function () { grid.classList.remove('is-glowing'); });
  });
})();
