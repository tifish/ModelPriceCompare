import unittest
import subprocess
import sys
import tempfile
from pathlib import Path

from inspect_sources import (
    extract_html_table_texts,
    extract_html_tables,
    extract_kimi_doctables,
    is_empty_spa_shell,
    readable,
)


class SourceInspectionTests(unittest.TestCase):
    def test_renamed_and_missing_snapshots_are_explicit(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            current, old = root / 'current', root / 'old'
            current.mkdir()
            old.mkdir()
            (current / 'claude.txt').write_text('模型 $8', encoding='utf-8')
            (old / 'anthropic.txt').write_text('模型 $8', encoding='utf-8')
            command = [sys.executable, '-X', 'utf8', str(Path(__file__).with_name('inspect_sources.py')),
                       str(current), '--previous', str(old)]
            missing = subprocess.run(command, capture_output=True, encoding='utf-8', check=True)
            self.assertIn('NO PREVIOUS SNAPSHOT:', missing.stdout)
            mapped = subprocess.run(command + ['--previous-name', 'claude=anthropic'],
                                    capture_output=True, encoding='utf-8', check=True)
            self.assertIn('Full source unchanged: True', mapped.stdout)
            self.assertNotIn('NO PREVIOUS SNAPSHOT:', mapped.stdout)

    def test_unicode_prices_links_and_script_exclusion(self):
        text, links = readable('''<!doctype html><html><style>hidden</style>
<a href="/models/fable-5-2/overview">模型 “Fable”</a>
<table><tr><td>$0.20</td><td>$8</td><td>$40</td></tr></table>
<script>throw new Error("must not run");</script></html>''')
        self.assertIn('模型 “Fable”', text)
        self.assertIn('$0.20\n$8\n$40', text)
        self.assertNotIn('hidden', text)
        self.assertNotIn('must not run', text)
        self.assertEqual(links, {'/models/fable-5-2/overview'})

    def test_markdown_is_preserved(self):
        source = '| 模型 | 价格 |\r\n| Fable | $8 |\n'
        self.assertEqual(readable(source), (source, set()))

    def test_google_markdown_wrapper_preserves_long_pricing_content(self):
        pricing = ('# Gemini API pricing\n\n' + 'Earlier pricing sections\n' * 100
                   + '## Gemini 4 Hydrogen\n{% tab title=&quot;Standard&quot; %}\n'
                   + '* Input price\n* $1.50\n* Context caching price\n* $0.075')
        page = ('<!doctype html><html><div>' + 'hydration payload ' * 100
                + '</div><pre>' + pricing + '</pre></html>')
        text, _ = readable(page)
        self.assertEqual(text, pricing.replace('&quot;', '"'))

    def test_output_option_inside_source_dir_writes_utf8_and_skips_self(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'sample.txt').write_text('价格 $10', encoding='utf-8')
            summary = root / 'inspect_summary.txt'
            summary.write_bytes(b'\xff\xfe')
            command = [sys.executable, '-X', 'utf8', str(Path(__file__).with_name('inspect_sources.py')),
                       str(root), '--output', str(summary)]
            subprocess.run(command, capture_output=True, encoding='utf-8', check=True)
            content = summary.read_text(encoding='utf-8')
            self.assertIn('SOURCE sample', content)
            self.assertNotIn('SOURCE inspect_summary', content)
            self.assertFalse((root / 'inspect_summary.clean').exists())
            self.assertEqual((root / 'sample.clean').read_text(encoding='utf-8'), '价格 $10')

    def test_direct_stdout_redirection_inside_source_dir_skips_target(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'sample.txt').write_text('price $5', encoding='utf-8')
            redirected = root / 'redirected.txt'
            command = [sys.executable, '-X', 'utf8', str(Path(__file__).with_name('inspect_sources.py')),
                       str(root)]
            with redirected.open('wb') as handle:
                handle.write(b'\xff\xfe')
                handle.flush()
                handle.seek(0)
                subprocess.run(command, stdout=handle, stderr=subprocess.PIPE, check=True)
            content = redirected.read_text(encoding='utf-8')
            self.assertIn('SOURCE sample', content)
            self.assertNotIn('SOURCE redirected', content)
            self.assertFalse((root / 'redirected.clean').exists())

    def test_non_utf8_source_file_reports_path_and_output_hint(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            bad = root / 'bom_redirect.txt'
            bad.write_bytes(b'\xff\xfe')
            command = [sys.executable, '-X', 'utf8', str(Path(__file__).with_name('inspect_sources.py')),
                       str(root)]
            result = subprocess.run(command, capture_output=True, encoding='utf-8')
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('bom_redirect.txt', result.stderr)
            self.assertIn('--output', result.stderr)

    def test_list_previous_finds_snapshot_dirs_and_excludes_current(self):
        import os
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            current = root / 'current'
            older = root / 'snap-old'
            newer = root / 'snap-new'
            unrelated = root / 'unrelated'
            for folder in (current, older, newer, unrelated):
                folder.mkdir()
            (current / 'openai-pricing.txt').write_text('x', encoding='utf-8')
            (current / 'fx.txt').write_text('x', encoding='utf-8')
            (older / 'anthropic.txt').write_text('x', encoding='utf-8')
            (older / 'fed.txt').write_text('x', encoding='utf-8')
            (newer / 'claude-pricing.txt').write_text('x', encoding='utf-8')
            (newer / 'fx.txt').write_text('x', encoding='utf-8')
            (unrelated / 'notes.txt').write_text('x', encoding='utf-8')
            os.utime(older, (1000, 1000))
            os.utime(newer, (2000, 2000))
            command = [sys.executable, '-X', 'utf8', str(Path(__file__).with_name('inspect_sources.py')),
                       str(current), '--list-previous', str(root)]
            result = subprocess.run(command, capture_output=True, encoding='utf-8', check=True)
            lines = [line for line in result.stdout.splitlines() if line.startswith('SNAPSHOT_DIR ')]
            self.assertEqual(len(lines), 2)
            self.assertIn('snap-new', lines[0])
            self.assertIn('claude-pricing, fx', lines[0])
            self.assertIn('snap-old', lines[1])
            self.assertIn('anthropic, fed', lines[1])
            self.assertNotIn('current', result.stdout)
            self.assertNotIn('unrelated', result.stdout)

    def test_html_table_text_distinguishes_attribute_churn_from_price_changes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            current, old = root / 'current', root / 'old'
            current.mkdir()
            old.mkdir()
            old_html = '<!doctype html><html><body><table><tr><td id="a1">$8</td></tr></table></body></html>'
            same_text_html = '<!doctype html><html><body><table><tr><td id="b2">$8</td></tr></table></body></html>'
            changed_price_html = '<!doctype html><html><body><table><tr><td id="b2">$9</td></tr></table></body></html>'
            (old / 'claude.txt').write_text(old_html, encoding='utf-8')
            (current / 'claude.txt').write_text(same_text_html, encoding='utf-8')
            command = [sys.executable, '-X', 'utf8', str(Path(__file__).with_name('inspect_sources.py')),
                       str(current), '--previous', str(old)]
            attr_only = subprocess.run(command, capture_output=True, encoding='utf-8', check=True)
            self.assertIn('HTML tables unchanged: False', attr_only.stdout)
            self.assertIn('HTML table text unchanged: True', attr_only.stdout)
            (current / 'claude.txt').write_text(changed_price_html, encoding='utf-8')
            price_changed = subprocess.run(command, capture_output=True, encoding='utf-8', check=True)
            self.assertIn('HTML tables unchanged: False', price_changed.stdout)
            self.assertIn('HTML table text unchanged: False', price_changed.stdout)
            self.assertEqual(len(extract_html_tables(old_html)), 1)
            self.assertEqual(extract_html_table_texts(old_html), ['$8'])

    def test_kimi_doctable_extraction_ignores_trailing_prose_and_catches_price_edits(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            current, old = root / 'current', root / 'old'
            current.mkdir()
            old.mkdir()
            table_v1 = '_jsx(DocTable,{columns:[{title:_jsx(Tooltip,{children:`Cached Input`})}],rows:[[`kimi-k3.1-pro`,`$2.00`]]})'
            table_v2 = '_jsx(DocTable,{columns:[{title:_jsx(Tooltip,{children:`Cached Input`})}],rows:[[`kimi-k3.1-pro`,`$2.50`]]})'
            (old / 'kimi.txt').write_text(f'<script>{table_v1},`Old timeout note`</script>', encoding='utf-8')
            (current / 'kimi.txt').write_text(f'<script>{table_v1},`New 900s timeout note`</script>', encoding='utf-8')
            command = [sys.executable, '-X', 'utf8', str(Path(__file__).with_name('inspect_sources.py')),
                       str(current), '--previous', str(old)]
            prose_only = subprocess.run(command, capture_output=True, encoding='utf-8', check=True)
            self.assertIn('Embedded DocTable sections unchanged: True', prose_only.stdout)
            (current / 'kimi.txt').write_text(f'<script>{table_v2},`New 900s timeout note`</script>', encoding='utf-8')
            price_changed = subprocess.run(command, capture_output=True, encoding='utf-8', check=True)
            self.assertIn('Embedded DocTable sections unchanged: False', price_changed.stdout)
            self.assertEqual(extract_kimi_doctables(f'<script>{table_v1}</script>'), [table_v1])

    def test_empty_spa_shell_warning_detects_root_only_html(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            shell = '<!doctype html><html><head><title>App</title></head><body><div id="root"></div><script src="/a.js"></script></body></html>'
            ssr = '<!doctype html><html><body><div id="root"></div><table><tr><td>$1</td></tr></table></body></html>'
            md = '# Pricing\n\n$1 per 1M tokens'
            self.assertTrue(is_empty_spa_shell(shell, readable(shell)[0]))
            self.assertTrue(is_empty_spa_shell(shell))
            self.assertFalse(is_empty_spa_shell(ssr, readable(ssr)[0]))
            self.assertFalse(is_empty_spa_shell(ssr))
            self.assertFalse(is_empty_spa_shell(md, readable(md)[0]))
            self.assertFalse(is_empty_spa_shell(md))
            (root / 'mimo.txt').write_text(shell, encoding='utf-8')
            command = [sys.executable, '-X', 'utf8', str(Path(__file__).with_name('inspect_sources.py')), str(root)]
            result = subprocess.run(command, capture_output=True, encoding='utf-8', check=True)
            self.assertIn('WARNING: Possible empty client-side SPA shell', result.stdout)

    def test_previous_comparison_reports_readable_text_unchanged_explicitly(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            current, old = root / 'current', root / 'old'
            current.mkdir()
            old.mkdir()
            (old / 'gemini.txt').write_text(
                '<!doctype html><html><script nonce="aaa"></script><pre># Pricing\n$1.50</pre></html>',
                encoding='utf-8',
            )
            (current / 'gemini.txt').write_text(
                '<!doctype html><html><script nonce="bbb"></script><pre># Pricing\n$1.50</pre></html>',
                encoding='utf-8',
            )
            command = [sys.executable, '-X', 'utf8', str(Path(__file__).with_name('inspect_sources.py')),
                       str(current), '--previous', str(old)]
            same = subprocess.run(command, capture_output=True, encoding='utf-8', check=True)
            self.assertIn('Full source unchanged: False', same.stdout)
            self.assertIn('Readable text unchanged: True', same.stdout)
            (current / 'gemini.txt').write_text(
                '<!doctype html><html><script nonce="bbb"></script><pre># Pricing\n$2.00</pre></html>',
                encoding='utf-8',
            )
            changed = subprocess.run(command, capture_output=True, encoding='utf-8', check=True)
            self.assertIn('Readable text unchanged: False', changed.stdout)
            self.assertIn('-$1.50', changed.stdout)
            self.assertIn('+$2.00', changed.stdout)


if __name__ == '__main__':
    unittest.main()
