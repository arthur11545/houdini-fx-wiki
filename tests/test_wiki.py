from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from hooks import wiki
from scripts.validate_notes import validate
from scripts.check_node_links import audit as audit_node_links
from pygments.lexers import get_lexer_by_name
from pygments.token import Name, Keyword

class WikiTests(unittest.TestCase):
    def setUp(self):
        wiki.on_config({'docs_dir': str(ROOT / 'docs')})

    def test_all_note_metadata_and_links(self):
        errors, count = validate()
        self.assertEqual(errors, [])
        self.assertGreaterEqual(count, 10)

    def test_node_mentions_are_linked(self):
        self.assertEqual(audit_node_links(), [])

    def test_node_link_audit_catches_repeated_mentions_and_skips_ui(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            notes = root / 'docs/notes/solaris-usd'
            notes.mkdir(parents=True)
            (notes / 'prune.md').write_text('---\ntitle: Prune\nnode_type: lop/prune\n---\n# Prune\nPrune edits visibility.', encoding='utf-8')
            (notes / 'ramp.md').write_text('---\ntitle: Ramp Parameter\nnode_type: vop/rampparm\naliases: [Ramp]\n---\n# Ramp Parameter\n', encoding='utf-8')
            page = notes / 'example.md'
            page.write_text('---\ntitle: Example\n---\n# Example\nPrune then Prune.\n[Prune](prune.md)\n```vex\nPrune\n```', encoding='utf-8')
            self.assertEqual(len(audit_node_links(root)), 2)
            page.write_text('---\ntitle: Example\n---\n# Example\n[Prune](prune.md) then [Prune](prune.md). Ramp 參數', encoding='utf-8')
            self.assertEqual(audit_node_links(root), [])

    def test_recursive_nav_includes_new_subcategory(self):
        with TemporaryDirectory() as folder:
            docs = Path(folder)
            for category in wiki.CATEGORIES:
                (docs / 'notes' / category).mkdir(parents=True)
                (docs / 'notes' / category / 'index.md').write_text('# Index', encoding='utf-8')
            sub = docs / 'notes/sop/attributes'
            sub.mkdir()
            (sub / 'example.md').write_text('---\ntitle: Example\n---\n# Example', encoding='utf-8')
            config = wiki.on_config({'docs_dir': str(docs)})
            self.assertIn('notes/sop/attributes/example.md', str(config['nav']))

    def test_project_review_index_is_counted_as_a_note(self):
        with TemporaryDirectory() as folder:
            docs = Path(folder)
            review = docs / 'notes/project-log/example/index.md'
            review.parent.mkdir(parents=True)
            review.write_text('---\ntitle: Example Review\nnote_id: project-example-review\ncategory: project-log\n---\n# Example Review', encoding='utf-8')
            found = wiki.collect(docs)
            self.assertEqual([n['note_id'] for n in found], ['project-example-review'])

    def test_project_pages_show_only_cards_video_and_effect_links(self):
        wiki.NOTES = [
            {'title': 'Test Project', 'note_id': 'project-test-review', 'category': 'project-log', 'path': 'notes/project-log/test/index.md'},
            {'title': 'Smoke 1', 'note_id': 'project-test-smoke', 'category': 'project-log', 'path': 'notes/project-log/test/smoke-01.md'},
        ]
        landing = SimpleNamespace(file=SimpleNamespace(src_uri='notes/project-log/index.md'), meta={})
        cards = wiki.on_page_markdown('{{ project_cards }}', landing, {}, [])
        self.assertIn('Test Project', cards)
        self.assertIn('href="test/"', cards)
        review = SimpleNamespace(file=SimpleNamespace(src_uri='notes/project-log/test/index.md'), meta={'video': '../../../assets/videos/test/final.mp4'})
        rendered = wiki.on_page_markdown('# Test Project\n{{ project_video }}\n{{ project_effects }}', review, {}, [])
        self.assertIn('controls preload="metadata"', rendered)
        self.assertIn('[Smoke 1](smoke-01.md)', rendered)

    def test_notes_do_not_append_related_section(self):
        page = SimpleNamespace(file=SimpleNamespace(src_uri='notes/vop/pc-filter.md'), meta=next(n for n in wiki.NOTES if n['note_id'] == 'vop-pc-filter'))
        rendered = wiki.on_page_markdown('# PC Filter\n', page, {}, [])
        self.assertNotIn('相關筆記', rendered)
        self.assertNotIn('note-meta', rendered)

    def test_only_vop_notes_have_io_sections(self):
        for path in (ROOT / 'docs/notes').rglob('*.md'):
            meta, body = wiki.read_note(path)
            if meta.get('category') != 'vop':
                self.assertNotIn('## Input', body, str(path))
                self.assertNotIn('## Output', body, str(path))
                self.assertNotIn('io-grid', body, str(path))
        _, vop = wiki.read_note(ROOT / 'docs/notes/vop/bind.md')
        self.assertIn('## Input', vop)
        self.assertIn('## Output', vop)

    def test_home_totals_and_recent_dates(self):
        page = SimpleNamespace(file=SimpleNamespace(src_uri='index.md'), meta={})
        rendered = wiki.on_page_markdown('{{ note_count }} {{ category_count }}\n{{ recent_updated }}', page, {}, [])
        self.assertTrue(rendered.startswith(f'{len(wiki.NOTES)} {len(wiki.CATEGORIES)}'))
        self.assertNotIn('{{', rendered)

    def test_vex_has_attribute_and_type_highlighting(self):
        tokens = list(get_lexer_by_name('vex').get_tokens('vector g = @P; i@class = 2;'))
        self.assertIn((Keyword.Type, 'vector'), tokens)
        self.assertIn((Name.Variable, '@P'), tokens)
        self.assertIn((Name.Variable, 'i@class'), tokens)

if __name__ == '__main__':
    unittest.main()
