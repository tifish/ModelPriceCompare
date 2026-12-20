"""Inspect fetched HTML without shell-embedded parsing or executing page scripts.

Usage: python -X utf8 scripts/inspect_sources.py SOURCE_DIR [--previous DIR] [--output PATH]
       python -X utf8 scripts/inspect_sources.py [SOURCE_DIR] --list-previous PARENT_DIR
Writes readable .clean files and prints (or writes UTF-8) bounded text diffs and model links.
Embedded pricing data still needs separate inspection in the original source.
"""

import argparse
import difflib
import html
import io
import os
import re
import stat
import sys
from html.parser import HTMLParser
from pathlib import Path


class SourceText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.links = set()
        self.skip = 0
        self.in_pre = False

    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.skip += 1
        if tag == 'pre':
            self.in_pre = True
        if tag == 'a':
            self.links.update(value for key, value in attrs if key == 'href' and value)

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.skip = max(0, self.skip - 1)
        if tag == 'pre':
            self.in_pre = False

    def handle_data(self, data):
        # Google AI Studio serves complete Markdown documents in a single <pre>.
        # Other oversized text nodes may be hydration data, kept in the raw file.
        if self.skip:
            return
        data = data.strip()
        if data and (self.in_pre or len(data) < 1500):
            self.parts.append(data)


def readable(text):
    if '<html' not in text.lower() and '<!doctype' not in text.lower():
        return text, set()
    parser = SourceText()
    parser.feed(text)
    return '\n'.join(parser.parts), parser.links


def is_empty_spa_shell(raw, text=None):
    lower = raw.lower()
    if '<html' not in lower and '<!doctype' not in lower:
        return False
    if '<table' in lower or 'doctable' in lower:
        return False
    if text is None:
        text, _ = readable(raw)
    if len(text.strip()) >= 100:
        return False
    return bool(re.search(r'<div\s+id=["\'](?:root|app|__next)["\']\s*>\s*</div>', lower))


def extract_html_tables(raw):
    return re.findall(r'<table\b.*?</table>', raw, re.S)


def extract_html_table_texts(raw):
    return [
        re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', table))).strip()
        for table in extract_html_tables(raw)
    ]


def extract_kimi_doctables(raw):
    calls = []
    for match in re.finditer(r'_jsx\(DocTable,\{', raw):
        start = match.start()
        depth = 0
        end = None
        for index in range(start + 4, len(raw)):
            char = raw[index]
            if char == '(':
                depth += 1
            elif char == ')':
                depth -= 1
                if depth == 0:
                    end = index + 1
                    break
        if end is not None:
            calls.append(raw[start:end])
    if calls:
        return calls
    return [raw[max(0, m.start() - 50):m.start() + 6500] for m in re.finditer('DocTable', raw)]


def _stdout_file_stat():
    try:
        info = os.fstat(sys.stdout.fileno())
    except (AttributeError, OSError, ValueError, io.UnsupportedOperation):
        return None
    return info if stat.S_ISREG(info.st_mode) else None


def _is_same_target(path, output_path, stdout_stat):
    if output_path is not None and path.resolve() == output_path:
        return True
    if stdout_stat is not None:
        try:
            return os.path.samestat(stdout_stat, path.stat())
        except OSError:
            return False
    return False


SNAPSHOT_KEYWORDS = (
    'openai', 'claude', 'anthropic', 'deepseek', 'zai', 'glm',
    'gemini', 'kimi', 'mimo', 'xai', 'grok', 'fx', 'fed',
)


def find_snapshot_dirs(parent_dir, exclude=None, limit=10):
    excluded = exclude.resolve() if exclude else None
    matches = []
    try:
        entries = list(parent_dir.iterdir())
    except OSError:
        return matches
    for entry in entries:
        try:
            if not entry.is_dir():
                continue
            if excluded is not None and entry.resolve() == excluded:
                continue
            stems = [path.stem for path in sorted(entry.glob('*.txt'))]
            matched = [s for s in stems if any(key in s.lower() for key in SNAPSHOT_KEYWORDS)]
            if len(matched) >= 2:
                matches.append((entry.stat().st_mtime, entry, stems))
        except OSError:
            continue
    matches.sort(key=lambda item: item[0], reverse=True)
    return [(entry, stems) for _, entry, stems in matches[:limit]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source_dir', nargs='?', type=Path)
    parser.add_argument('--previous', type=Path)
    parser.add_argument('--previous-name', action='append', default=[], metavar='CURRENT=OLD',
                        help='Map renamed source snapshots explicitly')
    parser.add_argument('--list-previous', type=Path, metavar='PARENT_DIR',
                        help='List recent snapshot directories under PARENT_DIR (excluding SOURCE_DIR) and exit')
    parser.add_argument('--output', type=Path,
                        help='Write UTF-8 inspection summary to a file instead of stdout')
    args = parser.parse_args()
    if not args.source_dir and not args.list_previous:
        parser.error('Provide SOURCE_DIR or --list-previous PARENT_DIR')
    output_path = args.output.resolve() if args.output else None
    lines = []

    def emit(*parts):
        lines.append(' '.join(str(part) for part in parts))

    if args.list_previous:
        candidates = find_snapshot_dirs(args.list_previous, exclude=args.source_dir)
        if not candidates:
            emit('NO PREVIOUS SNAPSHOT DIRS:', args.list_previous)
        for directory, stems in candidates:
            emit('SNAPSHOT_DIR', directory, f'({len(stems)} files):', ', '.join(stems))
        summary = '\n'.join(lines) + ('\n' if lines else '')
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(summary, encoding='utf-8')
        else:
            sys.stdout.write(summary)
        return

    names = dict(item.split('=', 1) for item in args.previous_name)
    stdout_stat = None if output_path else _stdout_file_stat()

    for path in sorted(args.source_dir.glob('*.txt')):
        if _is_same_target(path, output_path, stdout_stat):
            continue
        try:
            raw = path.read_text(encoding='utf-8')
        except UnicodeDecodeError as error:
            raise ValueError(
                f'Failed to decode {path} as UTF-8 ({error}); '
                f'use --output PATH instead of shell redirection into SOURCE_DIR'
            ) from error
        text, links = readable(raw)
        path.with_suffix('.clean').write_text(text, encoding='utf-8')
        emit('\nSOURCE', path.stem)
        if is_empty_spa_shell(raw, text):
            emit('WARNING: Possible empty client-side SPA shell (verify canonical SSR URL)')
        previous = args.previous / (names.get(path.stem, path.stem) + '.txt') if args.previous else None
        if previous and previous.exists():
            old_raw = previous.read_text(encoding='utf-8')
            emit('Full source unchanged:', old_raw == raw)
            old_tables = extract_html_tables(old_raw)
            tables = extract_html_tables(raw)
            if old_tables or tables:
                tables_unchanged = old_tables == tables
                emit('HTML tables unchanged:', tables_unchanged)
                if not tables_unchanged:
                    emit('HTML table text unchanged:', extract_html_table_texts(old_raw) == extract_html_table_texts(raw))
            if 'DocTable' in raw or 'DocTable' in old_raw:
                emit('Embedded DocTable sections unchanged:',
                     extract_kimi_doctables(old_raw) == extract_kimi_doctables(raw))
            old, _ = readable(old_raw)
            readable_unchanged = old == text
            emit('Readable text unchanged:', readable_unchanged)
            if not readable_unchanged:
                emit(''.join(difflib.unified_diff(old.splitlines(True), text.splitlines(True), n=2)))
        elif previous:
            emit('NO PREVIOUS SNAPSHOT:', previous, '(not verified unchanged)')
        for link in sorted(links):
            if any(term in link for term in ('5-2', '5.2', 'models/overview')):
                emit('MODEL LINK', link)

    summary = '\n'.join(lines) + ('\n' if lines else '')
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(summary, encoding='utf-8')
    else:
        sys.stdout.write(summary)


if __name__ == '__main__':
    main()
