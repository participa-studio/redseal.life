// Shows the log 5 entries at a time inside the Log section of the front page.
// Without JavaScript every entry stays visible.
(function () {
  var PER = 5;
  var list = document.querySelector('#log .entries');
  var nav = document.querySelector('#log .pager');
  if (!list || !nav) return;
  var items = Array.prototype.slice.call(list.children);
  var total = Math.ceil(items.length / PER);
  if (total < 2) return;
  var page = 1;

  function button(label, name, target) {
    var b = document.createElement('button');
    b.type = 'button';
    b.textContent = label;
    b.setAttribute('aria-label', name);
    b.title = name;
    b.addEventListener('click', function () {
      show(target);
      document.getElementById('log').scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
    return b;
  }

  function show(n) {
    page = n;
    items.forEach(function (li, i) { li.hidden = i < (n - 1) * PER || i >= n * PER; });
    nav.textContent = '';
    var group = document.createElement('span');
    group.className = 'pages';
    if (n > 1) group.appendChild(button('←←←', 'Newer entries', n - 1));
    var here = document.createElement('span');
    here.textContent = 'Page ' + n + ' of ' + total;
    group.appendChild(here);
    if (n < total) group.appendChild(button('→→→', 'Older entries', n + 1));
    nav.appendChild(group);
    var all = document.createElement('a');
    all.href = 'log/';
    all.textContent = 'List all';
    nav.appendChild(all);
    nav.hidden = false;
  }

  show(1);
})();
