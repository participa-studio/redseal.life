# Red Seal

The log and longer stories of Red Seal, a 1997 Seal 36 steel cutter.

Website: https://redseal.life

## How to add a log entry

1. Copy `_template/post.html` to `log/YYYY-MM-DD-short-title/index.html`.
2. Write the title, date, entry number and text. Delete the "Draft" line.
3. Put photos in `images/` and link them as shown in the template.
4. Add the entry at the top of the list in `index.html`.

## Licence

Text is licensed under CC BY 4.0 unless stated otherwise. See `LICENSE.txt`. Photos and the name Red Seal are not covered.

## Search metadata

After adding or changing an entry, run `python3 tools/seo.py`. It rewrites each page's
description, keywords, Open Graph and structured data, and rebuilds `sitemap.xml` and `feed.xml`.
Keywords per entry live in the `EXTRA` table at the top of the script.

## Log pages

The front page holds every entry; `logpages.js` shows 10 at a time inside the Log section,
with Newer / Older buttons. The list lives in `tools/entries.json`, newest first. To add a post,
put its record at the top of that file (add "ig" or "yt" with the post link if it is also on Instagram or YouTube), then run `python3 tools/paginate.py` and `python3 tools/seo.py`.
