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

  // Greyed-out arrows hold the place of the missing direction, so the arrows never move.
  function off(label) {
    var b = document.createElement('button');
    b.type = 'button';
    b.textContent = label;
    b.disabled = true;
    b.setAttribute('aria-hidden', 'true');
    b.tabIndex = -1;
    return b;
  }

  function show(n) {
    page = n;
    items.forEach(function (li, i) { li.hidden = i < (n - 1) * PER || i >= n * PER; });
    // The last entry shown on the page drops its dashed line: the pager's own line follows.
    items.forEach(function (li) { li.classList.remove('last-shown'); });
    var shown = items.filter(function (li) { return !li.hidden; });
    if (shown.length) shown[shown.length - 1].classList.add('last-shown');
    nav.textContent = '';
    var group = document.createElement('span');
    group.className = 'pages';
    group.appendChild(n > 1 ? button('←←←', 'Newer entries', n - 1) : off('←←←'));
    var here = document.createElement('span');
    here.textContent = 'Page ' + n + ' of ' + total;
    group.appendChild(here);
    group.appendChild(n < total ? button('→→→', 'Older entries', n + 1) : off('→→→'));
    nav.appendChild(group);
    var all = document.createElement('a');
    all.href = 'log/';
    all.textContent = 'All posts';
    nav.appendChild(all);
    nav.hidden = false;
  }

  show(1);
})();
