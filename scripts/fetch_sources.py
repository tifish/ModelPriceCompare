"""Fetch named official sources concurrently without shell-embedded Python.

Usage: python -X utf8 scripts/fetch_sources.py OUTPUT_DIR [--from-previous DIR] [name=HTTPS_URL ...]
Writes a sources.json manifest to OUTPUT_DIR so subsequent runs can reuse --from-previous DIR.
Any failed source makes the command fail; inspect retry errors in the metadata.
"""

import argparse
import concurrent.futures
import json
from pathlib import Path

from fetch_official import fetch

MANIFEST_NAME = 'sources.json'


def validate_source(name, url):
    if not isinstance(name, str) or not isinstance(url, str):
        raise ValueError('Sources must be safe-name=https://official-source')
    if not name or not name.replace('-', '').isalnum() or not url.startswith('https://'):
        raise ValueError(f'Invalid source entry: {name}={url}')
    return name, url


def load_previous_sources(previous_dir):
    manifest_path = Path(previous_dir) / MANIFEST_NAME
    if not manifest_path.is_file():
        raise ValueError(f'Previous source manifest not found: {manifest_path}')
    try:
        data = json.loads(manifest_path.read_text(encoding='utf-8'))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(f'Failed to read {manifest_path}: {error}') from error
    raw_sources = data.get('sources') if isinstance(data, dict) else None
    if not isinstance(raw_sources, dict) or not raw_sources:
        raise ValueError(f'Invalid or empty "sources" mapping in {manifest_path}')
    return [validate_source(name, url) for name, url in raw_sources.items()]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output_dir', type=Path)
    parser.add_argument('--from-previous', type=Path, metavar='DIR',
                        help='Load name=url sources from DIR/sources.json before applying positional overrides/additions')
    parser.add_argument('sources', nargs='*')
    args = parser.parse_args()
    source_map = {}
    if args.from_previous:
        try:
            for name, url in load_previous_sources(args.from_previous):
                source_map[name] = url
        except ValueError as error:
            parser.error(str(error))
    for source in args.sources:
        name, separator, url = source.partition('=')
        if not separator:
            parser.error('Sources must be safe-name=https://official-source')
        try:
            name, url = validate_source(name, url)
        except ValueError:
            parser.error('Sources must be safe-name=https://official-source')
        source_map[name] = url
    if not source_map:
        parser.error('Provide at least one name=https://official-source or --from-previous DIR')
    sources = list(source_map.items())
    args.output_dir.mkdir(parents=True, exist_ok=True)
    manifest = dict(sources=dict(sources), results={})

    def retrieve(source):
        name, url = source
        content, metadata = fetch(url)
        (args.output_dir / (name + '.txt')).write_text(content, encoding='utf-8')
        return dict(name=name, request_url=url, characters=len(content), **metadata)

    failed = False
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        futures = {pool.submit(retrieve, source): source[0] for source in sources}
        for future in concurrent.futures.as_completed(futures):
            name = futures[future]
            try:
                result = future.result()
                manifest['results'][name] = result
                print(json.dumps(result, ensure_ascii=False))
            except Exception as error:
                failed = True
                result = dict(name=name, request_url=source_map[name], error=str(error))
                manifest['results'][name] = result
                print(json.dumps(result, ensure_ascii=False))
    (args.output_dir / MANIFEST_NAME).write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + '\n',
        encoding='utf-8',
    )
    return int(failed)


if __name__ == '__main__':
    raise SystemExit(main())
