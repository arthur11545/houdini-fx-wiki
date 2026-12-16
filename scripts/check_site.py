"""Check generated links, local assets, search data, and representative features."""
from html.parser import HTMLParser
from pathlib import Path
import json
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site'

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        for attr in (['src'] if tag in {'script', 'img', 'iframe'} else ['href'] if tag in {'a', 'link'} else []):
            if attr in values:
                self.links.append((tag, attr, values[attr], values.get('rel', '')))

def check():
    errors = []
    for path in SITE.rglob('*.html'):
        if path.name == '404.html':
            continue  # MkDocs' root-relative 404 URLs are resolved at the Pages mount.
        parser = Links()
        parser.feed(path.read_text(encoding='utf-8'))
        for tag, attr, value, rel in parser.links:
            url = urlsplit(value)
            if url.scheme or url.netloc:
                if tag in {'img', 'script', 'iframe'} or (tag == 'link' and rel == 'stylesheet'):
                    errors.append(f'{path}: external runtime dependency {value}')
                continue
            if not url.path:
                continue
            target = (path.parent / unquote(url.path)).resolve()
            if not target.is_relative_to(SITE.resolve()):
                errors.append(f'{path}: link outside site: {value}')
            elif not target.exists():
                errors.append(f'{path}: missing asset or page: {value}')
    index = json.loads((SITE / 'search/search_index.json').read_text(encoding='utf-8'))
    searchable = json.dumps(index, ensure_ascii=False)
    for word in ['xyzdist', 'primuv', '點', '梯度', 'Wedge']:
        if word not in searchable:
            errors.append(f'Search index missing {word}')
    home = (SITE / 'index.html').read_text(encoding='utf-8')
    if '{{ note_count }}' in home or '{{ category_cards }}' in home:
        errors.append('Home placeholders not rendered')
    note = (SITE / 'notes/vop/xyz-distance/index.html').read_text(encoding='utf-8')
    for marker in ['glightbox', 'content.code.copy']:
        if marker not in note:
            errors.append(f'Note missing feature marker {marker}')
    for heading in ['VEX 對應寫法', '官方文件連結', '適用 Houdini 版本', '相關筆記']:
        if heading in note:
            errors.append(f'Note still shows removed heading {heading}')
    runtime = json.loads(re.search(r'<script id="__config" type="application/json">(.*?)</script>', note).group(1))
    if runtime['translations']['clipboard.copy'] != '複製':
        errors.append('Copy button translation is not Traditional Chinese')
    return errors, len(index['docs'])

if __name__ == '__main__':
    problems, entries = check()
    for problem in problems:
        print('ERROR:', problem)
    print(f'Checked generated site and {entries} search entries; {len(problems)} error(s).')
    sys.exit(bool(problems))
