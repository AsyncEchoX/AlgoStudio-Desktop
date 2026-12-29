"""Build a local, read-only companion for the 2026-12-29 AlgoStudio course collection."""
from __future__ import annotations
import argparse
import base64
from collections import Counter, defaultdict
import csv
import gzip
import hashlib
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent


def collect(project: Path, work: Path, gson: Path | None):
    data = work / 'data'
    data.mkdir()
    if not gson:
        home = Path(os.environ.get('GRADLE_USER_HOME', Path.home()/'.gradle'))
        jars = list((home/'caches/modules-2/files-2.1/com.google.code.gson/gson/2.12.1').glob('*/gson-2.12.1.jar'))
        if len(jars) != 1:
            raise SystemExit('Use --gson to specify the existing Gson 2.12.1 jar from the storage module.')
        gson = jars[0]
    if not gson.is_file():
        raise SystemExit('No Gson jar at the specified path.')
    roots = [project / f'algo-{module}/build/classes/java/main' for module in ('core','engine','library')]
    resources = project / 'algo-library/build/resources/main'
    if not all(path.is_dir() for path in roots) or not (resources/'catalog.properties').is_file():
        raise SystemExit('Build :algo-library:classes and :algo-storage:classes first.')
    cp = os.pathsep.join(str(p.resolve()) for p in [work, *roots, resources, gson])
    def jdk(name):
        binary = name + ('.exe' if os.name == 'nt' else '')
        if os.environ.get('JAVA_HOME'):
            return str(Path(os.environ['JAVA_HOME'])/'bin'/binary)
        return shutil.which(binary) or binary
    subprocess.run([jdk('javac'), '--release', '21', '-encoding', 'UTF-8', '-proc:none',
                    '-d', work, '-classpath', cp, HERE/'RecordedLessons.java', HERE/'BoardData.java'], cwd=work, check=True)
    subprocess.run([jdk('java'), '-Dfile.encoding=UTF-8', '-Xmx1100m', '-classpath', cp,
                    'cn.algostudio.library.RecordedLessons', data], cwd=work, check=True)
    return data


def script_value(obj):
    value = json.dumps(obj, ensure_ascii=False, separators=(',', ':'))
    return value.replace('<', '\\u003c').replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')


def pack(project, data, z):
    op = re.findall(r'\b([A-Z_]+)\("([^"]+)"\)',
                    (project/'algo-core/src/main/java/cn/algostudio/core/Op.java').read_text('utf-8'))
    index = json.loads((data/'index.json').read_bytes())
    assert [label for name, label in op] == index['ops']
    opkey = {name: i for i, (name, _) in enumerate(op)}
    trace = defaultdict(list)
    reports = project/'docs/reports'
    for file in [reports/'native-events.zip', *sorted((reports/'expansion').glob('*.zip'))]:
        with ZipFile(file) as native, native.open('expected.tsv') as buf:
            for row in csv.DictReader(io.TextIOWrapper(buf, encoding='utf-8'), delimiter='\t'):
                seq = trace[(row['lesson'], int(row['sample']))]
                assert len(seq) + 1 == int(row['step'])
                seq.append([int(row[k+'_line']) for k in ('java', 'cpp', 'python')] + [opkey[row['op']]])
    assert len(trace) == 12921 and sum(map(len, trace.values())) == 940142
    ranked = sorted((r for r in index['catalog'] if r['rank']), key=lambda r: r['rank'])
    extras = sorted((r for r in index['catalog'] if not r['rank']), key=lambda r: r['topic'])
    assert [r['rank'] for r in ranked] == list(range(1, 1161)) and len(extras) == 33
    result, names, totals = {}, set(), Counter()
    diagrams = {}
    assert len(z.namelist()) == len(set(z.namelist())) == 50543
    for row in ranked + extras:
        first = row['ids'][0]
        b = (data/(first+'.json')).read_bytes()
        payload = json.loads(b)
        assert [m['id'] for m in payload['methods']] == row['ids']
        assert re.fullmatch('[a-zA-Z0-9-]+', row['slug'])
        for m in payload['methods']:
            key = m['id']
            base = 'AlgoStudio-Exercises/'+key+'/'
            assert key not in names
            names.add(key)
            if 'article' in m:
                assert m['article'][1].startswith('https://programmercarl.com/')
                totals['articles'] += 1
            if 'sql' in m:
                assert '~~~sql\n'+m['sql']+'\n~~~' in z.read(base+'README.md').decode()
                totals['sql'] += 1
            for src, lang, ext in zip(m['sources'], ('java','cpp','python'), ('java','cpp','py'), strict=True):
                exported = z.read(base+lang+'/solution/Solution.'+ext).decode()
                assert src['code'].rstrip('\n') == exported.rstrip('\n'), (key, lang)
                totals['listings'] += 1
            board_file = (data/'boards'/(key+'.json')).read_bytes()
            diagrams[key] = base64.b64encode(gzip.compress(board_file, compresslevel=8, mtime=0)).decode('ascii')
            boards = json.loads(board_file)
            assert len(boards) == len(m['samples'])
            for i, ex in enumerate(m['samples'], start=1):
                words, frames, signature = boards[i-1]
                assert words and len(frames) == len(ex['trace']) and re.fullmatch('[0-9a-f]{64}', signature)
                totals['questions'] += sum(item[2] is not None for item in frames)
                for ext in ('in','out'):
                    assert ex[ext] == z.read(base+f'cases/{i:02}.{ext}').decode().removesuffix('\n'), (key,i,ext)
                expected = trace.pop((key, i))
                for step, item in zip(ex['trace'], expected, strict=True):
                    assert step[:4] == item, (key, i, step[:4], item)
                    assert all(str(line) in src['notes'] for src,line in zip(m['sources'],step[:3],strict=True))
                totals['steps'] += len(expected)
                totals['cases'] += 1
        digest = gzip.compress(b, compresslevel=7, mtime=0)
        result[first] = base64.b64encode(digest).decode('ascii')
        assert gzip.decompress(base64.b64decode(result[first])) == b
    assert not trace and len(names) == 2470
    assert totals == Counter(articles=698, listings=7410, steps=940142, cases=12921, sql=42, questions=322610), totals
    index['catalog'] = ranked + extras
    print(dict(totals))
    return ('const {catalog,ops,stride,kinds,shapes,marks}='+script_value(index)+';\nconst encoded='
            +script_value(result)+';\nconst pictures='+script_value(diagrams)+';\n')


def main():
    if not __debug__:
        raise SystemExit('Please run with Python assertions enabled.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project', type=Path)
    parser.add_argument('exercises', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--gson', type=Path)
    args = parser.parse_args()
    if args.output.exists():
        raise SystemExit('Choose a new output path.')
    project = args.project.resolve()
    with ZipFile(args.exercises) as z, tempfile.TemporaryDirectory(prefix='algo-reader-') as temp:
        data = collect(project, Path(temp), args.gson)
        script = pack(project, data, z)
    html = (HERE/'page.html').read_text('utf-8')
    for marker, name in [('__CSS__','style.css'), ('__SCRIPT__','app.js'), ('__DECODER__','decode.js'), ('__VISUAL__','visual.js'), ('__DIAGRAMS__','diagram.js')]:
        assert html.count(marker) == 1
        html = html.replace(marker, (HERE/name).read_text('utf-8'))
    assert html.count('__DATA__') == 1
    html = html.replace('__DATA__', script)
    assert html.count('</script>') == 1
    binary = html.encode('utf-8')
    with args.output.open('xb') as out:
        out.write(binary)
    print(hashlib.sha256(binary).hexdigest(), args.output)


if __name__ == '__main__':
    main()
