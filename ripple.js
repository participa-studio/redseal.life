// Thin white ripples spreading slowly across the cover photo, like drops on still water.
// Skipped for visitors who ask their system for reduced motion.
(function () {
  var cover = document.querySelector('.cover');
  if (!cover || !window.matchMedia || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  var canvas = document.createElement('canvas');
  canvas.className = 'ripples';
  canvas.setAttribute('aria-hidden', 'true');
  cover.appendChild(canvas);
  var ctx = canvas.getContext('2d');
  var dpr = Math.min(window.devicePixelRatio || 1, 2);
  var w = 0, h = 0, drops = [], last = 0, next = 0;

  function size() {
    w = cover.clientWidth; h = cover.clientHeight;
    canvas.width = w * dpr; canvas.height = h * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }

  function drop(t) {
    drops.push({ x: Math.random() * w, y: h * (0.25 + Math.random() * 0.7), born: t, life: 5200 + Math.random() * 2000 });
  }

  function frame(t) {
    if (!last) { last = t; next = t + 400; }
    if (t > next) { drop(t); next = t + 1600 + Math.random() * 2400; }
    ctx.clearRect(0, 0, w, h);
    ctx.strokeStyle = '#fff';
    ctx.lineWidth = 1;
    drops = drops.filter(function (d) {
      var age = (t - d.born) / d.life;
      if (age >= 1) return false;
      var reach = Math.min(w, h) * 0.45;
      for (var k = 0; k < 3; k++) {
        var r = age * reach - k * 14;
        if (r <= 0) continue;
        ctx.globalAlpha = 0.55 * (1 - age) * (1 - k * 0.28);
        ctx.beginPath();
        ctx.arc(d.x, d.y, r, 0, Math.PI * 2);
        ctx.stroke();
      }
      return true;
    });
    ctx.globalAlpha = 1;
    requestAnimationFrame(frame);
  }

  size();
  window.addEventListener('resize', size);
  requestAnimationFrame(frame);
})();
