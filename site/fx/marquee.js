// Spec marquee: two looping rows that speed up and skew with scroll velocity.
// Ported from AnimatedWebs Velocity Marquee; loop rewritten (track holds the list twice, x wraps in [-50%, 0)).
(() => {
  const band = document.querySelector('.marquee');
  if (!band || !window.gsap || !window.ScrollTrigger) return;
  gsap.registerPlugin(ScrollTrigger);

  const BASE = 1.6;      // % of track per second at rest
  const MAX_BOOST = 8;   // top speed multiplier
  const MAX_SKEW = 6;    // degrees
  const wrap = gsap.utils.wrap(-50, 0);
  const clampSkew = gsap.utils.clamp(-MAX_SKEW, MAX_SKEW);
  const clampBoost = gsap.utils.clamp(1, MAX_BOOST);

  gsap.matchMedia().add('(prefers-reduced-motion: no-preference)', () => {
    const rows = [...band.querySelectorAll('[data-marquee]')].map((row) => {
      const track = row.querySelector('.marquee__track');
      const dir = Number(row.dataset.marquee) || 1; // 1 moves left, -1 moves right
      return { dir, x: dir > 0 ? 0 : -50, setX: gsap.quickSetter(track, 'xPercent'), setSkew: gsap.quickSetter(track, 'skewX', 'deg'), track };
    });

    let vel = 0;    // px/s from the last scroll update, decays each frame
    let sign = 1;   // last scroll direction: 1 down, -1 up
    let boost = 1;
    let running = false;

    const tick = (time, dt) => {
      vel *= Math.pow(0.9, dt / 16.67);
      boost += (clampBoost(1 + Math.abs(vel) / 400) - boost) * Math.min(1, dt / 120);
      const step = BASE * boost * sign * (dt / 1000);
      const skew = clampSkew(-vel / 500);
      for (const r of rows) {
        r.x = wrap(r.x - step * r.dir);
        r.setX(r.x);
        r.setSkew(skew);
      }
    };
    const play = (on) => {
      if (on === running) return;
      running = on;
      on ? gsap.ticker.add(tick) : gsap.ticker.remove(tick);
    };

    const st = ScrollTrigger.create({
      trigger: band,
      start: 'top bottom',
      end: 'bottom top',
      onUpdate: (self) => { vel = self.getVelocity(); sign = self.direction; },
      onToggle: (self) => play(self.isActive),
    });
    rows.forEach((r) => r.setX(r.x));
    play(st.isActive);

    return () => {
      play(false);
      rows.forEach((r) => gsap.set(r.track, { clearProps: 'transform' }));
    };
  });
})();
