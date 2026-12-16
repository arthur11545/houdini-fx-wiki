"""Build navigation and home lists from Markdown. Never rewrite note files."""
from pathlib import Path
from datetime import date
import html
import os
import re
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from hooks.vex import VexLexer
from pygments.lexers import _lexer_cache
from pygments.lexers._mapping import LEXERS
LEXERS['VexLexer'] = ('hooks.vex', 'VEX', ('vex',), ('*.vfl',), ())
_lexer_cache['VEX'] = VexLexer

NOTES = []
CATEGORIES = {}

def read_note(path):
    text = path.read_text(encoding='utf-8')
    match = re.match(r'\A---\s*\n(.*?)\n---\s*\n', text, re.S)
    meta = yaml.safe_load(match.group(1)) if match else {}
    return meta or {}, text[match.end():] if match else text

def collect(docs):
    notes = []
    for path in sorted((docs / 'notes').rglob('*.md')):
        meta, _ = read_note(path)
        if path.name != 'index.md' or len(path.relative_to(docs / 'notes').parts) > 2:
            notes.append(dict(meta, path=path.relative_to(docs).as_posix()))
    return notes

def on_config(config):
    global NOTES, CATEGORIES
    docs = Path(config['docs_dir'])
    CATEGORIES = yaml.safe_load((ROOT / 'data/categories.yml').read_text(encoding='utf-8'))
    NOTES = collect(docs)

    def branch(folder):
        entries = []
        if (folder / 'index.md').exists():
            entries.append({'總覽': (folder / 'index.md').relative_to(docs).as_posix()})
        for path in sorted(folder.iterdir()):
            if path.is_dir():
                entries.append({path.name: branch(path)})
            elif path.suffix == '.md' and path.name != 'index.md':
                meta, _ = read_note(path)
                entries.append({meta.get('title', path.stem): path.relative_to(docs).as_posix()})
        return entries

    config['nav'] = [{'首頁': 'index.md'}]
    for key, label in CATEGORIES.items():
        config['nav'].append({label: branch(docs / 'notes' / key)})
    config['nav'].append({'使用指南': [{'開始使用': 'guide/index.md'}, {'筆記規範': 'guide/writing.md'}]})
    return config

def relative(source, target):
    return os.path.relpath(target, Path(source).parent.as_posix()).replace('\\', '/')

def listing(notes, source, dated=None):
    if not notes:
        return '*目前尚無筆記。*'
    rows = []
    for note in notes:
        stamp = f" · {note[dated]}" if dated else ''
        rows.append(f"- [{note['title']}]({relative(source, note['path'])}){stamp} — {note.get('summary', '')}")
    return '\n'.join(rows)

def project_cards(source):
    projects = [n for n in NOTES if n['path'].startswith('notes/project-log/') and n['path'].endswith('/index.md')]
    cards = []
    for note in projects:
        title = html.escape(note['title'])
        cover = note.get('cover')
        picture = ''
        if cover:
            asset = (Path(note['path']).parent / cover).as_posix()
            picture = f'<img src="{html.escape(relative(source, asset), quote=True)}" alt="{title} 縮圖" loading="lazy">'
        page_url = relative(source, note['path']).removesuffix('index.md')
        cards.append(f'<a class="project-card" href="{html.escape(page_url, quote=True)}">{picture}<span>{title}</span></a>')
    return '<div class="project-grid">' + ''.join(cards) + '</div>'

def on_page_markdown(markdown, page, config, files):
    source = page.file.src_uri
    if source == 'index.md':
        cards = []
        for key, label in CATEGORIES.items():
            count = sum(n['category'] == key for n in NOTES)
            cards.append(f'- **[{label}](notes/{key}/index.md)**\n\n    {count:02d} 篇筆記')
        markdown = markdown.replace('{{ note_count }}', str(len(NOTES)))
        markdown = markdown.replace('{{ category_count }}', str(len(CATEGORIES)))
        markdown = markdown.replace('{{ category_cards }}', '\n\n'.join(cards))
        for token, field in [('recent_added', 'created'), ('recent_updated', 'updated')]:
            ordered = sorted(NOTES, key=lambda n: (str(n[field]), n['title']), reverse=True)[:5]
            markdown = markdown.replace('{{ ' + token + ' }}', listing(ordered, source, field))
        markdown = markdown.replace('{{ favorites }}', listing([n for n in NOTES if n.get('favorite')], source))
    if '{{ category_notes }}' in markdown:
        prefix = str(Path(source).parent).replace('\\', '/') + '/'
        markdown = markdown.replace('{{ category_notes }}', listing([n for n in NOTES if n['path'].startswith(prefix)], source))
    if '{{ project_cards }}' in markdown:
        markdown = markdown.replace('{{ project_cards }}', project_cards(source))
    if '{{ project_effects }}' in markdown:
        folder = str(Path(source).parent).replace('\\', '/') + '/'
        effects = [n for n in NOTES if n['path'].startswith(folder) and n['path'] != source]
        markdown = markdown.replace('{{ project_effects }}', '\n'.join(f'- [{n["title"]}]({relative(source, n["path"])})' for n in effects))
    if '{{ project_video }}' in markdown:
        video = page.meta.get('video')
        poster = page.meta.get('cover')
        poster_attr = f' poster="{html.escape(poster, quote=True)}"' if poster else ''
        player = f'<video class="project-video" controls preload="metadata"{poster_attr}><source src="{html.escape(video, quote=True)}" type="video/mp4">您的瀏覽器不支援影片播放。</video>' if video else ''
        markdown = markdown.replace('{{ project_video }}', player)
    if page.meta.get('note_id') and page.meta.get('category') != 'project-log':
        meta = page.meta
        info = f"<div class='note-meta'><span>{html.escape(CATEGORIES.get(meta['category'], meta['category']))}</span><span>更新 {meta['updated']}</span><span>{html.escape(meta.get('status', '待確認'))}</span></div>\n\n"
        markdown = re.sub(r'(^# .+\n)', lambda m: m.group(1) + '\n' + info, markdown, count=1, flags=re.M)
        related_ids = set(meta.get('related', []))
        related = [n for n in NOTES if n['note_id'] in related_ids or meta['note_id'] in n.get('related', [])]
        if related:
            markdown += '\n\n## 相關筆記\n\n' + listing(related, source) + '\n'
    return markdown
