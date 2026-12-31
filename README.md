# thefirstbeast sources

Run `python3 build.py` (needs the Python `markdown` package) to produce dist/ (published to the main branch) and preview/.
Pages are in src/ as Markdown with a JSON front-matter line.

lastmod.json records the date each page's source last changed; build.py updates it and uses it for the sitemap, so commit it with every change.
