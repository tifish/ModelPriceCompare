"""Inspect fetched HTML without shell-embedded parsing or executing page scripts.

Usage: python -X utf8 scripts/inspect_sources.py SOURCE_DIR [--previous DIR] [--output PATH]
Writes readable .clean files and prints (or writes UTF-8) bounded text diffs and model links.
Embedded pricing data still needs separate inspection in the original source.
"""

import argparse
import difflib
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source_dir', type=Path)
    parser.add_argument('--previous', type=Path)
    parser.add_argument('--previous-name', action='append', default=[], metavar='CURRENT=OLD',
                        help='Map renamed source snapshots explicitly')
    parser.add_argument('--output', type=Path,
                        help='Write UTF-8 inspection summary to a file instead of stdout')
    args = parser.parse_args()
    names = dict(item.split('=', 1) for item in args.previous_name)
    output_path = args.output.resolve() if args.output else None
    stdout_stat = None if output_path else _stdout_file_stat()
    lines = []

    def emit(*parts):
        lines.append(' '.join(str(part) for part in parts))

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
        previous = args.previous / (names.get(path.stem, path.stem) + '.txt') if args.previous else None
        if previous and previous.exists():
            old_raw = previous.read_text(encoding='utf-8')
            emit('Full source unchanged:', old_raw == raw)
            old_tables = re.findall(r'<table\b.*?</table>', old_raw, re.S)
            tables = re.findall(r'<table\b.*?</table>', raw, re.S)
            if old_tables or tables:
                emit('HTML tables unchanged:', old_tables == tables)
            if 'DocTable' in raw:
                chunks = lambda s: [s[max(0, m.start()-50):m.start()+6500] for m in re.finditer('DocTable', s)]
                emit('Embedded DocTable sections unchanged:', chunks(old_raw) == chunks(raw))
            old, _ = readable(old_raw)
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
