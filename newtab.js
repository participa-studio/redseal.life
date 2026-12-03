/* Links to other sites open in a new tab; links within redseal.life stay in the same tab. */
document.querySelectorAll('a[href]').forEach(function (a) {
  if (a.hostname && a.hostname !== location.hostname && /^https?:$/.test(a.protocol)) {
    a.target = '_blank';
    a.rel = 'noopener';
  }
});
