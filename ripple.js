// Thin ripples on the page, like drops on still water: one when the page opens, then only where visitors touch or move the mouse.
// White in dark mode, a soft grey in light mode. Skipped for visitors who ask for reduced motion.
(function () {
  if (!window.matchMedia || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  var canvas = document.createElement('canvas');
  canvas.className = 'ripples';
  canvas.setAttribute('aria-hidden', 'true');
  document.body.appendChild(canvas);
  var ctx = canvas.getContext('2d');
  var dpr = Math.min(window.devicePixelRatio || 1, 2);
  var dark = window.matchMedia('(prefers-color-scheme: dark)');
  var w = 0, h = 0, drops = [], next = 0;

  function size() {
    w = window.innerWidth; h = window.innerHeight;
    canvas.width = w * dpr; canvas.height = h * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }

  function isDark() {
    var t = document.documentElement.getAttribute('data-theme');
    return t ? t === 'dark' : dark.matches;
  }

  function frame(t) {
    if (!next) {
      // One drop when the page opens; after that only touch and mouse stir the water.
      next = 1;
      drops.push({ x: w * (0.3 + Math.random() * 0.4), y: h * (0.25 + Math.random() * 0.3), born: t + 400, life: 6000 });
    }
    ctx.clearRect(0, 0, w, h);
    var d = isDark();
    ctx.strokeStyle = d ? '#ffffff' : '#7d8a8e';
    ctx.lineWidth = 1;
    var peak = d ? 0.4 : 0.3;
    var reach = Math.min(Math.max(w, h) * 0.3, 320);
    drops = drops.filter(function (p) {
      var age = (t - p.born) / p.life;
      if (age >= 1) return false;
      if (age < 0) return true;
      for (var k = 0; k < 3; k++) {
        var r = age * reach * (p.scale || 1) - k * 14;
        if (r <= 0) continue;
        ctx.globalAlpha = peak * (1 - age) * (1 - k * 0.28);
        ctx.beginPath();
        ctx.arc(p.x, p.y, r, 0, Math.PI * 2);
        ctx.stroke();
      }
      return true;
    });
    ctx.globalAlpha = 1;
    requestAnimationFrame(frame);
  }

  // Visitors can stir the water too. The canvas never catches clicks (pointer-events: none),
  // and these listeners only watch, so links and buttons work exactly as before.
  var lastMove = 0, lx = -999, ly = -999;
  window.addEventListener('pointerdown', function (e) {
    drops.push({ x: e.clientX, y: e.clientY, born: performance.now(), life: 4200, scale: 0.8 });
  }, { passive: true });
  window.addEventListener('pointermove', function (e) {
    if (e.pointerType === 'touch') return; // a finger scrolling should not leave a trail
    var t = performance.now();
    var dx = e.clientX - lx, dy = e.clientY - ly;
    if (t - lastMove < 260 || dx * dx + dy * dy < 3600) return;
    lastMove = t; lx = e.clientX; ly = e.clientY;
    drops.push({ x: e.clientX, y: e.clientY, born: t, life: 2600, scale: 0.35 });
  }, { passive: true });

  size();
  window.addEventListener('resize', size);
  requestAnimationFrame(frame);
})();
