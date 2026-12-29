"""Prepare one isolated repeat of archived playbacks, using a verified Windows build."""
import argparse
import csv
import hashlib
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / 'docs/reports'
CHECKS = runpy.run_path(str(ROOT / 'tools/verify-replays.py'))
require = CHECKS['require']
PARTS = 8
HISTORICAL = ('1120', '52549810499', '0dfb1b83cf05f7fa665c4e73ceb9c807963e9887')
FULL = ('1160', '52572310802', 'b8ac4f643e5aef063ba5f61cb7a3b7380ee8bfdc')


def verify_build(directory, build=HISTORICAL):
    """Pin the actual contents of the download to the recorded source and package."""
    base, package_run, source = build
    with (REPORTS / 'windows' / base / 'package.tsv').open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    files = {row['file']: row for row in rows}
    require(len(rows) == len(files) == 5 and all(
        r['commit'] == source and r['run'] == package_run for r in rows), 'unexpected package receipt')
    names = {'AlgoStudio-Windows-x64.zip', 'AlgoStudio-Setup-1.3.0-x64.exe',
             'AlgoStudio-Exercises.zip', 'SHA256SUMS.txt'}
    require(names <= files.keys(), 'incomplete build receipt')
    for name in sorted(names):
        p, meta = directory / name, files[name]
        require(p.is_file() and p.stat().st_size == int(meta['bytes']), (name, 'length'))
        with p.open('rb') as f:
            require(hashlib.file_digest(f, 'sha256').hexdigest() == meta['sha256'], (name, 'SHA-256'))
    print('Matched all four files from', source, 'run', package_run)


def batches():
    previous = CHECKS['read'](REPORTS / 'handoff/playback.tsv')
    others = CHECKS['read'](REPORTS / 'windows/520/other-playback.tsv')
    require(len(previous) == 1301 and len(others) == 117 and previous.keys().isdisjoint(others),
            'incorrect playback checkpoints')
    items = [r for r in (previous | others).values() if int(r['gaps_gt50_ms'])]
    require(len(items) == 527, 'unexpected retry count')
    # Consecutive slices keep resize and theme transitions in the original order.
    chunks = [items[i*len(items)//PARTS:(i+1)*len(items)//PARTS] for i in range(PARTS)]
    require(sum(chunks, []) == items, 'missing or reordered playback')
    return chunks


def full_gaps():
    """Retest every first-pass gap above 50 ms, including isolated extreme delays."""
    current = CHECKS['read'](REPORTS / 'codetop-playback.tsv')
    extra = CHECKS['read'](REPORTS / 'other-playback.tsv')
    repeats = CHECKS['read'](REPORTS / 'repeated-playback.tsv')
    resources = ROOT / 'algo-library/src/main/resources'
    for name, column, total, rows in (('solutions.tsv', 1, 2437, current), ('codetop-extra.tsv', 0, 33, extra)):
        lessons = [line.split('\t')[column] for line in (resources / name).read_text('utf-8').splitlines()]
        expected = {(lang, lesson) for lesson in lessons for lang in ('Java', 'C++', 'Python')}
        require(len(lessons) == len(set(lessons)) == total and expected == rows.keys(),
                ('expected all lessons in all three languages', name))
    require(current.keys().isdisjoint(extra), 'overlap between ranked and extra lessons')
    first = current | extra
    CHECKS['verify'](first, repeats, {}, False)
    items = [r for r in first.values() if int(r['gaps_gt50_ms'])]
    require(items, 'no further replay needed')
    return items


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('part', choices=[*map(str, range(1, PARTS+1)), 'final'])
    parser.add_argument('directory', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    final = args.part == 'final'
    verify_build(args.directory, FULL if final else HISTORICAL)
    selected = full_gaps() if final else batches()[int(args.part)-1]
    with args.output.open('x', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=CHECKS['HEADER'], delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(selected)
    print('Group', args.part, 'has', len(selected), 'playbacks')


if __name__ == '__main__':
    main()
