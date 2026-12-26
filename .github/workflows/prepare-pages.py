"""Build the approved, static portfolio with domain-correct SEO metadata."""
from pathlib import Path
from shutil import copytree, copy2
from urllib.parse import urlsplit
from xml.sax.saxutils import escape
import re
import sys

root = Path(__file__).resolve().parents[1]
out = Path(sys.argv[2]).resolve()
base = sys.argv[1].rstrip('/') + '/'
assert urlsplit(base).scheme == 'https' and urlsplit(base).netloc, "An HTTPS Pages URL is required"
assert not out.exists(), "Output directory must not already exist"
out.mkdir(parents=True)
for path in root.iterdir():
    if path.is_dir() and (path.name.endswith('-images') or path.name == 'fonts'):
        copytree(path, out / path.name)
    elif path.is_file() and (path.suffix in {'.html', '.svg'} or path.name == '.nojekyll'):
        copy2(path, out / path.name)
pages = sorted(out.glob('*.html'))
for page in pages:
    source = page.read_text(encoding='utf-8')
    # Only host-sensitive SEO tag lines; CSS, JavaScript and body remain unchanged.
    lines = source.splitlines(keepends=True)
    for i, line in enumerate(lines):
        if ('rel="canonical"' in line or 'property="og:url"' in line or
            'property="og:image"' in line or 'name="twitter:image"' in line or
            'type="application/ld+json"' in line):
            lines[i] = line.replace('"./', '"' + base)
    page.write_text(''.join(lines), encoding='utf-8')
urls = [base if page.name == 'index.html' else base + page.name for page in pages]
(out / 'sitemap.xml').write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join('  <url><loc>'+escape(url)+'</loc></url>\n' for url in urls) +
    '</urlset>\n', encoding='utf-8')
(out / 'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'sitemap.xml\n', encoding='utf-8')
print(f"Prepared {len(pages)} portfolio pages at {base}")
