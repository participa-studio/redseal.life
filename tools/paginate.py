"""Write the log list on the front page from tools/entries.json (newest first).

Every entry is in the page; logpages.js shows 10 at a time inside the Log section,
with Newer / Older buttons. Without JavaScript the full list shows.

Usage: python3 tools/paginate.py
To add a post: add its record at the top of tools/entries.json, then run this script and tools/seo.py.
"""
import html, json, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(ROOT)
PER_PAGE = 5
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


IG_ICON = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r=".6" class="dot"/></svg>'
YT_ICON = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="5" width="20" height="14" rx="4"/><path d="M10 9.2v5.6l4.8-2.8z"/></svg>'


WEB_ICON = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3c2.6 2.6 3.9 5.6 3.9 9s-1.3 6.4-3.9 9c-2.6-2.6-3.9-5.6-3.9-9S9.4 5.6 12 3z"/></svg>'


def channels(e):
    """Small icons in front of the LOG number for entries also posted on Instagram or YouTube."""
    out = ''
    if e.get('ig'):
        out += f'<a class="ch" href="{e["ig"]}" aria-label="Also on Instagram" title="Also on Instagram">{IG_ICON}</a>'
    if e.get('yt'):
        out += f'<a class="ch" href="{e["yt"]}" aria-label="Also on YouTube" title="Also on YouTube">{YT_ICON}</a>'
    if not out:
        out = '<span class="ch ch-web" role="img" aria-label="Only on this site" title="Only on this site"></span>'
    return out


def items(chunk, prefix):
    out = []
    for e in chunk:
        out.append(f'''      <li>
        <a href="{prefix}{e['href']}" tabindex="-1" aria-hidden="true"><img class="thumb" src="{prefix}{e['thumb']}" alt="" loading="lazy"></a>
        <div class="meta">
          <span class="logline">{channels(e)}<time datetime="{e['datetime']}">{html.escape(e['time'])}</time></span>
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


# All entries on one page: log/index.html, built on the Galley page frame.
frame = open('galley/index.html').read()
head = frame[:frame.index('<header class="cover">')]
head = re.sub(r'<title>.*?</title>', '<title>All log entries · Red Seal</title>', head)
head = head.replace('https://redseal.life/galley/', 'https://redseal.life/log/')
head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Every entry in the log of Red Seal, a 1997 Van de Stadt Zeehond (Seal) 36 steel cutter, newest first.">', head)
band = frame[frame.index('<div class="band">'):frame.index('<main class="wrap">')]
tail = frame[frame.index('  <nav class="nav nav-foot"'):]
body = f'''<main class="wrap">

  <article class="prose">
    <div class="entry-head">
      <h1>The log</h1>
      <p class="standfirst">All {len(entries)} entries, newest first</p>
    </div>
  </article>

  <section class="log-all">
    <ol class="entries" reversed>
{items(entries, '../')}    </ol>
  </section>

'''
open('log/index.html', 'w').write(head + '<body>\n' + band + body + tail)

print(f'{len(entries)} entries, {total} pages')
