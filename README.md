# redseal.life

The log of Red Seal, a 1997 Van de Stadt Zeehond (Seal) 36 steel cutter.

## Editing

Edit in **Pages CMS**: https://app.pagescms.org, sign in with GitHub, choose `participa-studio/redseal.life`.

- **Log**: one entry per post. New entry: fill the form, give it the next log number, save. The home page list, the List all page, the sitemap, the RSS feed and the search data update by themselves.
- **Pages**: Galley and Hacks in Progress.
- Photos upload into `images/` (log photos into `images/log/`). Videos go into `media/` and are placed in the text with a line like `{% include video.html src="/media/log/x.mp4" poster="/images/log/x-poster.jpg" label="What it shows" width="720" height="1280" %}`. A YouTube film: `{% include youtube.html id="VIDEO-ID" title="What it shows" tall=true %}`.

GitHub Pages builds the site with Jekyll after every save; changes show in a few minutes.

## Structure

- `_posts/` log entries (front matter fields + text)
- `_layouts/` page frames: `default` (band, menu, footer), `post`, `page`, `hacks`
- `_includes/` the log list, channel icons, SEO tags, video and YouTube blocks
- `_data/seo.yml` keywords on every page
- `index.html` home page; `galley.html`, `hacks.html`, `boat.html`, `log/index.html`
- `style.css` all styles; after a change raise `css_version` in `_config.yml`
- `logpages.js` shows the home log 5 entries at a time; `ripple.js` the water ripples

The data sheet (`boat.html`) is kept up to date from the Notion Vessel Data Sheet and is edited in the file, not in Pages CMS.
