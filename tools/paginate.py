"""Split the log list into pages of 10, newest first.

The list of entries lives in tools/entries.json (one record per post, newest first).
The front page shows the first 10; older entries go to /page/2/, /page/3/ and so on.

Usage: python3 tools/paginate.py
To add a post: add its record at the top of tools/entries.json, then run this script and tools/seo.py.
"""
import html, json, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(ROOT)
PER_PAGE = 10
DATA = 'tools/entries.json'

index = open('index.html').read()
OL_RE = re.compile(r'(?s)(<ol class="entries" reversed>\n)(.*?)(    </ol>\n)(?:    <nav class="pager".*?</nav>\n)?')

# First run: read the entries from the front page list.
if not os.path.exists(DATA):
    body = OL_RE.search(index).group(2)
    entries = []
    for li in re.findall(r'(?s)<li>(.*?)</li>', body):
        entries.append(dict(
            href=re.search(r'<a href="([^"]+)" tabindex', li).group(1),
            thumb=re.search(r'class="thumb" src="([^"]+)"', li).group(1),
            datetime=re.search(r'<time datetime="([^"]+)"', li).group(1),
            time=html.unescape(re.search(r'<time[^>]*>([^<]+)</time>', li).group(1)),
            title=html.unescape(re.search(r'</time>\s*<a href="[^"]+">(.*?)</a>', li, re.S).group(1)),
            desc=html.unescape(re.search(r'<p>(.*?)</p>', li, re.S).group(1)),
        ))
    json.dump(entries, open(DATA, 'w'), ensure_ascii=False, indent=1)

entries = json.load(open(DATA))
pages = [entries[i:i + PER_PAGE] for i in range(0, len(entries), PER_PAGE)]
total = len(pages)


def items(chunk, prefix):
    out = []
    for e in chunk:
        out.append(f'''      <li>
        <a href="{prefix}{e['href']}" tabindex="-1" aria-hidden="true"><img class="thumb" src="{prefix}{e['thumb']}" alt="" loading="lazy"></a>
        <div class="meta">
          <time datetime="{e['datetime']}">{html.escape(e['time'])}</time>
          <a href="{prefix}{e['href']}">{html.escape(e['title'])}</a>
          <p>{html.escape(e['desc'])}</p>
        </div>
      </li>
''')
    return ''.join(out)


def page_url(n, prefix):
    return f'{prefix}#log' if n == 1 else f'{prefix}page/{n}/'


def pager(n, prefix):
    if total < 2:
        return ''
    parts = []
    if n > 1:
        parts.append(f'<a href="{page_url(n - 1, prefix)}">← Newer</a>')
    parts.append(f'<span>Page {n} of {total}</span>')
    if n < total:
        parts.append(f'<a href="{page_url(n + 1, prefix)}">Older →</a>')
    return '    <nav class="pager" aria-label="Log pages">' + ''.join(parts) + '</nav>\n'


# Front page: the newest 10.
index = OL_RE.sub(lambda m: m.group(1) + items(pages[0], '') + m.group(3) + pager(1, ''), index, count=1)
open('index.html', 'w').write(index)

# Older pages, built on the frame of a post page (head, cover-less band, footer).
frame = open('_template/post.html').read()
head = frame[:frame.index('</head>')]
head = re.sub(r'<title>.*?</title>', '<title>{title}</title>', head)
head = re.sub(r'\n<link rel="canonical"[^\n]*', '', head)
head = re.sub(r'\n<meta name="description"[^\n]*', '', head)
band = re.search(r'(?s)<div class="band">.*?</div>\n</div>\n', frame).group(0)
tail_scripts = ''.join(re.findall(r'<script src="[^"]*ripple\.js"[^>]*></script>\n', frame))

for old in os.listdir('page') if os.path.isdir('page') else []:
    if old.isdigit() and int(old) > total:
        for f in os.listdir(os.path.join('page', old)):
            os.remove(os.path.join('page', old, f))
        os.rmdir(os.path.join('page', old))

for n in range(2, total + 1):
    prefix = '../../'
    title = f'Log, page {n} · Red Seal'
    out = head.replace('{title}', title) + f'<link rel="canonical" href="https://redseal.life/page/{n}/">\n<meta name="robots" content="noindex, follow">\n</head>\n<body>\n'
    out += band + f'''<main class="wrap">

  <section id="log" aria-labelledby="log-h">
    <h2 class="label" id="log-h">Log · page {n} of {total}</h2>
    <ol class="entries">
{items(pages[n - 1], prefix)}    </ol>
{pager(n, prefix)}  </section>

  <footer class="foot">
    <span>Text licensed under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</span>
  </footer>

</main>
{tail_scripts}</body>
</html>
'''
    os.makedirs(f'page/{n}', exist_ok=True)
    open(f'page/{n}/index.html', 'w').write(out)

print(f'{len(entries)} entries, {total} pages')
