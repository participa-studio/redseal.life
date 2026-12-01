"""Write the log list on the front page from tools/entries.json (newest first).

Every entry is in the page; logpages.js shows 10 at a time inside the Log section,
with Newer / Older buttons. Without JavaScript the full list shows.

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
index = OL_RE.sub(lambda m: m.group(1) + items(entries, '') + m.group(3) + '    <nav class="pager" aria-label="Log pages" hidden></nav>\n', index, count=1)
open('index.html', 'w').write(index)

# Older separate pages are no longer used: the log pages itself on the front page (logpages.js).
import shutil
if os.path.isdir('page'):
    shutil.rmtree('page')

print(f'{len(entries)} entries, {total} pages')
