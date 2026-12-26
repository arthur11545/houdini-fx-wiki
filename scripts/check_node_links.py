"""Audit prose node mentions; code, own-page names, and UI fields are excluded."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from hooks.wiki import read_note

# Short labels such as Name, Color, Add, and Group are also ordinary UI words.
# They are linked explicitly during review, rather than guessed by this checker.
SHORT_NAMES = {'Prune', 'Scatter', 'Random', 'Normalize', 'Negate', 'Mix', 'Subtract',
               'Rotate', 'Snippet', 'Circle', 'Wedge', 'Smooth', 'Retime', 'TimeShift',
               'Blast', 'Grid', 'Ramp', 'Multiply', 'Merge', 'Solver'}
UI_PHRASES = ('Add Curl Noise', 'Split per LPE Tag', 'Bind Materials', 'Max Search Distance',
              'Scatter／Fire', 'Merge Style', 'Transform 設定', 'Transform 模式',
              'Trail Length', 'Source Name', 'Var Name', 'Tangent Name', 'Rest Attribute Name',
              'Attribute Name', 'Original Name', 'New Name', 'Field Name', 'Smoke Color',
              'Emission Color', 'Base Color', 'Source Min', 'Destination Min',
              'Fit Range 模式', 'Ramp Default', 'Ramp 參數', 'Translate、Rotate、Scale')
PROTECTED = re.compile(r'```.*?```|<!--.*?-->|!?\[[^\]]*\]\([^)]*\)|https?://\S+', re.S)

def audit(root=ROOT):
    docs = root / 'docs/notes'
    notes = [(p, *read_note(p)) for p in docs.rglob('*.md')]
    labels = {}
    for path, meta, _ in notes:
        if not meta.get('node_type') and path.stem not in {'pop-network', 'for-each-named-primitive'}:
            continue
        title = re.sub(r'（.*?）', '', meta['title'])
        for label in [title] + meta.get('aliases', []):
            if re.fullmatch(r'[A-Z][A-Za-z0-9 -]+', label) and (' ' in label or label in SHORT_NAMES):
                labels.setdefault(label, set()).add(path)
    pattern = re.compile(r'(?<![A-Za-z0-9_])(' + '|'.join(re.escape(s) for s in sorted(labels, key=len, reverse=True)) + r')(?![A-Za-z0-9_])')
    errors = []
    for path, _, body in notes:
        text = PROTECTED.sub('', body)
        for phrase in UI_PHRASES:
            text = text.replace(phrase, '')
        for line in text.splitlines():
            if line.startswith(('# ', '|')):
                continue
            for match in pattern.finditer(line):
                label = match.group()
                if path not in labels[label]:
                    errors.append(f'{path.relative_to(root).as_posix()}: unlinked node {label}')
    return errors

if __name__ == '__main__':
    problems = audit()
    for problem in problems:
        print(problem)
    print(f'Node mention audit: {len(problems)} issue(s).')
    sys.exit(bool(problems))
