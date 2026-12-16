"""Validate source metadata and publication boundaries without network access."""
from datetime import date
from pathlib import Path
import re
import subprocess
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from hooks.wiki import read_note

REQUIRED = {'title', 'note_id', 'category', 'summary', 'created', 'updated', 'status'}
REMOVED_SECTIONS = {'VEX 對應寫法', '官方文件連結', '適用 Houdini 版本', '相關筆記'}
SECRET_PATTERNS = [
    re.compile(r'gh[pousr]_[A-Za-z0-9]{30,}'),
    re.compile(r'github_pat_[A-Za-z0-9_]{40,}'),
    re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----'),
    re.compile(r'AKIA[0-9A-Z]{16}'),
]

def validate(root=ROOT):
    errors = []
    docs = root / 'docs'
    categories = yaml.safe_load((root / 'data/categories.yml').read_text(encoding='utf-8'))
    ids, types, notes = {}, {}, []
    for category in categories:
        if not (docs / 'notes' / category / 'index.md').exists():
            errors.append(f'Missing category index: {category}')
    for path in sorted((docs / 'notes').rglob('*.md')):
        if path.name == 'index.md' and len(path.relative_to(docs / 'notes').parts) == 2:
            continue
        rel = path.relative_to(docs).as_posix()
        meta, body = read_note(path)
        missing = REQUIRED - meta.keys()
        if missing:
            errors.append(f'{rel}: missing metadata {sorted(missing)}')
            continue
        for old_field in ('related', 'houdini_version'):
            if old_field in meta:
                errors.append(f'{rel}: obsolete metadata {old_field}')
        identity = meta['note_id']
        if not isinstance(identity, str) or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', identity):
            errors.append(f'{rel}: invalid note_id')
            continue
        if identity in ids:
            errors.append(f'{rel}: duplicate note_id {identity}')
        ids[identity] = rel
        node_type = meta.get('node_type')
        if node_type and node_type in types:
            errors.append(f'{rel}: duplicate node_type {node_type}; update or clarify existing note')
        types[node_type] = rel
        category = meta['category']
        if category not in categories or path.relative_to(docs / 'notes').parts[0] != category:
            errors.append(f'{rel}: category does not match directory')
        try:
            created = date.fromisoformat(str(meta['created']))
            updated = date.fromisoformat(str(meta['updated']))
            if updated < created:
                errors.append(f'{rel}: updated before created')
        except (ValueError, TypeError):
            errors.append(f'{rel}: invalid ISO date')
        for key in ['aliases', 'tags', 'sources']:
            if key in meta and not isinstance(meta[key], list):
                errors.append(f'{rel}: {key} must be a list')
        if not isinstance(meta.get('favorite', False), bool):
            errors.append(f'{rel}: favorite must be boolean')
        if '官方文件已核對' in meta['status']:
            if not meta.get('sources') or not meta.get('verified_on'):
                errors.append(f'{rel}: verified note requires sources and verified_on')
        for url in meta.get('sources', []):
            if not re.match(r'https://[^/]+/', str(url)):
                errors.append(f'{rel}: sources must be HTTPS URLs')
        if category == 'project-log' and path.name == 'index.md':
            for field, suffixes in [('cover', {'.jpg', '.jpeg', '.png', '.webp'}), ('video', {'.mp4'})]:
                asset = meta.get(field)
                if asset:
                    target = (path.parent / str(asset)).resolve()
                    if not target.is_relative_to(docs.resolve()) or not target.is_file() or target.suffix.lower() not in suffixes:
                        errors.append(f'{rel}: {field} must be an existing local {sorted(suffixes)} file in docs')
        if not re.search(r'^# .+', body, re.M):
            errors.append(f'{rel}: missing H1')
        for heading in REMOVED_SECTIONS:
            if re.search(rf'^## {re.escape(heading)}\s*$', body, re.M):
                errors.append(f'{rel}: removed section {heading}')
        notes.append((rel, meta))
    for path in docs.rglob('*'):
        if not path.is_file():
            continue
        if path.suffix.lower() in {'.pem', '.key', '.pfx', '.hip', '.hiplc', '.hipnc', '.bgeo', '.vdb', '.sim'} or path.name.startswith('.env'):
            errors.append(f'Unsafe public file: {path.relative_to(root)}')
        if path.stat().st_size > 20 * 1024 * 1024:
            errors.append(f'Public asset exceeds 20 MiB: {path.relative_to(root)}')
        if path.suffix == '.md':
            body = path.read_text(encoding='utf-8')
            for target in re.findall(r'!\[[^\]]*\]\(([^)]+)\)', body):
                target = target.split(' "', 1)[0].strip('<>')
                if re.match(r'(?:https?:)?//|data:', target):
                    errors.append(f'{path.name}: external image is not allowed')
                elif not (path.parent / target).is_file():
                    errors.append(f'{path.name}: missing image {target}')
    # Scan tracked and unignored files, including scripts and staged content candidates.
    result = subprocess.run(['git', 'ls-files', '-co', '--exclude-standard', '-z'], cwd=root, capture_output=True, check=True)
    paths = set(result.stdout.decode('utf-8').split('\0')) - {''}
    for name in paths:
        path = root / name
        if not path.is_file():
            continue
        if name.split('/')[0] in {'.local', 'private', 'inbox', '.venv', 'site'} or path.name.startswith('.env'):
            errors.append(f'Private path is tracked: {name}')
        try:
            content = path.read_text(encoding='utf-8')
        except UnicodeError:
            continue
        if any(pattern.search(content) for pattern in SECRET_PATTERNS):
            errors.append(f'Potential credential in {name}; inspect locally without printing value')
    return errors, len(notes)

if __name__ == '__main__':
    problems, count = validate()
    for problem in problems:
        print('ERROR:', problem)
    print(f'Validated {count} notes; {len(problems)} error(s).')
    sys.exit(bool(problems))
