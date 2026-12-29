"""Store one incremental run for tools/check-reports.py --native-only.

Use three native-lines report folders for the same set of exported lessons.
Run from the same source checkout. Only debugger evidence enters the ZIP.
"""
import argparse
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

RES = Path(__file__).resolve().parents[2] / 'algo-library/src/main/resources'


def archive(output, reports, baseline=None, only=None):
    expected = reports[0].joinpath('expected.tsv').read_text('utf8')
    if not expected or any((p / 'expected.tsv').read_text('utf8') != expected for p in reports[1:]):
        raise ValueError("The teaching indexes differ or are empty")
    ids = sorted({row.split('\t')[0] for row in expected.splitlines()})
    reused = set()
    if only:
        keep = set(only.split(","))
        if baseline or "" in keep or not keep.issubset(ids):
            raise ValueError("Use --only with existing lesson IDs and without --baseline")
        reused = set(ids) - keep
        ids = sorted(keep)
    if baseline:
        # An unchanged, previously standalone exercise can join a new problem.
        # Its complete teaching sequence must still agree with the original run.
        with ZipFile(baseline) as z, z.open('expected.tsv') as stream:
            previous = {}
            selected = {i.encode() for i in ids}
            for line in stream:
                lesson = line.partition(b'\t')[0]
                if lesson in selected:
                    previous.setdefault(lesson.decode(), []).append(line.decode().rstrip('\r\n'))
        for lesson, records in previous.items():
            if [line for line in expected.splitlines() if line.startswith(lesson + '\t')] != records:
                raise ValueError(f"Changed teaching sequence for {lesson}")
            reused.add(lesson)
        ids = sorted(set(ids) - reused)
        if not ids:
            raise ValueError("No new lessons to archive")

    def incremental(text):
        return ''.join(row for row in text.splitlines(keepends=True) if row.partition('\t')[0] not in reused)

    fingerprint = ['lesson\tjava\tcpp\tpython']
    for lesson in ids:
        sources = (RES / f'lessons/{lesson}.algo', RES / f'cpp/{lesson}.cpp', RES / f'python/{lesson}.py')
        hashes = [sha256(p.read_text('utf8').encode()).hexdigest() for p in sources]
        fingerprint.append('\t'.join([lesson, *hashes]))
    data = {'sources': '\n'.join(fingerprint) + '\n',
            'expected': 'lesson\tsample\tstep\top\tjava_line\tcpp_line\tpython_line\n' + incremental(expected)}
    for folder, lang, hits in zip(reports, ('java', 'cpp', 'python'), ('jdi_hits', 'gdb_hits', 'cpython_hits'), strict=True):
        summary = (folder / 'results.tsv').read_text('utf8')
        rows = summary.splitlines()
        if not rows or hits not in rows[0].split('\t') or any(not line.endswith('\t') for line in rows[1:]):
            raise ValueError(f"Missing or mismatched stops in {folder}")
        data[lang + '-summary'] = incremental(summary)
        events = ''.join(p.read_text('utf8') for p in sorted(folder.glob('batch-*/native.tsv')))
        if not events:
            raise ValueError(f"No events in {folder}")
        data[lang] = 'lesson\tsample\tsource_line\tkind\n' + incremental(events)
    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, 'w') as z:
        for name, body in data.items():
            z.writestr(ZipInfo(name + '.tsv'), body, compress_type=ZIP_DEFLATED, compresslevel=9)
    print(output, len(ids), 'lessons')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    for language in ('java', 'cpp', 'python'):
        parser.add_argument('--' + language, required=True, type=Path)
    parser.add_argument('--baseline', type=Path, help="Omit lessons with the exact same teaching sequence in this archive")
    parser.add_argument('--only', help="Keep these comma-separated lesson IDs for a separate retest archive")
    args = parser.parse_args()
    archive(args.output, [args.java, args.cpp, args.python], args.baseline, args.only)
