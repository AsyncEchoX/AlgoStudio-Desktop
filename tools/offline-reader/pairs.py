"""Find a reproducible comparison of two methods using a common example in the exported reader."""
import argparse
import base64
import csv
import gzip
import io
import itertools
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
TABLE = ROOT / 'docs/reports/portable/method-pairs.tsv'
# Prefer the classroom example in the walkthrough when several traces differ.
EXAMPLES = {614: 5, 783: 4, 1151: 2}
# Pinned facts from docs/METHOD_PRACTICE.md. Even a harmless added event may
# require changing the step number that a learner is told to navigate to.
WALKTHROUGH = {
    614: (5, 'true', (211, 148), [
        (0, 78, '入队', 'q = [3, 0]'), (1, 78, '入栈', 'q = [3, 0]'),
        (0, 80, '出队', 'id = 3'), (1, 80, '出栈', 'id = 0')]),
    865: (1, '3', (13, 13), [
        (0, 8, '读取', 'total = 3'), (1, 8, '读取', 'total = 2'),
        (1, 12, '函数返回', 'total = 3')]),
    641: (1, '7', (48, 47), [
        (0, 46, '计算状态', 'extend = 3'), (1, 46, '函数返回', 'total = 7')]),
    1149: (1, '6', (27, 45), [
        (0, 15, '更新变量', 'water = 4'), (1, 28, '出栈', 'bottom = 4'),
        (1, 29, '选定区间', '增高 = 1'), (1, 29, '选定区间', 'water = 2'),
        (1, 30, '更新变量', 'water = 5')]),
    1151: (2, '[9, 8]', (33, 42), [
        (0, 20, '更新变量', 'delta = -1'), (1, 30, '写入', 'sum[p] = 2')]),
}
OTHER_ANSWERS = {644: [1, 2, 3, 4, 5], 693: [1, 5], 783: [4], 1090: [1, 5]}


def require(condition, why):
    if not condition:
        raise ValueError(why)


def shipped_data(path):
    # Read data literals only. Never execute scripts in an input file.
    prefix = 'const encoded='
    metadata = 'const {catalog,ops,stride,kinds,shapes,marks}='
    labels = None
    with path.open(encoding='utf-8') as page:
        for line in page:
            if line.startswith(metadata) and line.endswith(';\n'):
                labels = json.loads(line[len(metadata):-2])['ops']
            if line.startswith(prefix) and line.endswith(';\n'):
                require(labels, 'Missing event labels')
                return labels, json.loads(line[len(prefix):-2])
    raise ValueError('Missing exported course data')


def verify_walkthrough(rank, methods, labels):
    if rank not in WALKTHROUGH:
        return
    number, answer, lengths, observations = WALKTHROUGH[rank]
    samples = [m['samples'][number - 1] for m in methods]
    require(len({s['in'] for s in samples}) == 1 and all(s['out'] == answer for s in samples),
            (rank, number, 'walkthrough example changed'))
    require(tuple(len(s['trace']) for s in samples) == lengths, (rank, number, 'lengths changed'))
    for side, step, action, value in observations:
        event = samples[side]['trace'][step - 1]
        require(labels[event[3]] == action and value in [v.strip() for v in event[4].split('·')],
                (rank, methods[side]['id'], number, step, 'check the walkthrough'))
    if rank == 641:
        for method, count in zip(methods, (2019, 11411), strict=True):
            large = method['samples'][5]
            require(large['out'] == '4294966767' and len(large['trace']) == count,
                    (rank, 'wide integer example changed'))


def first_difference(left, right, variables=False):
    # Ignore source line numbers. Every method has its own listing.
    for i, (a, b) in enumerate(itertools.zip_longest(left, right), start=1):
        if a is None or b is None or a[3] != b[3] or (variables and a[4] != b[4]):
            return i
    return 0


def examples(method):
    table = {item['in']: (i, item) for i, item in enumerate(method['samples'], start=1)}
    require(len(table) == len(method['samples']), (method['id'], 'duplicate input'))
    return table


def compare(rank, first, second):
    a, b = examples(first), examples(second)
    shared = action_changes = 0
    different = []
    choices = []
    for text, (i, left) in a.items():
        if text not in b:
            continue
        j, right = b[text]
        shared += 1
        if left['out'] != right['out']:
            different.append((i, j))
        x, y = left['trace'], right['trace']
        op = first_difference(x, y)
        action_changes += bool(op)
        display = first_difference(x, y, variables=True)
        if display:
            # Short, informative examples first. Avoid matching by example number alone.
            order = (i != EXAMPLES.get(rank), left['out'] == right['out'], not op, i)
            choices.append((order, (i, j, len(x), len(y), op, display)))
    key = rank, first['id'], second['id']
    require(shared >= 3, (key, 'fewer than three shared inputs'))
    require(choices, (key, 'same actions and variable summaries on all shared inputs'))
    require(different == [(i, i) for i in OTHER_ANSWERS.get(rank, [])],
            (key, different, 'review other valid answers'))
    return (*key, shared, len(different), action_changes, *min(choices)[1])


def build(path):
    groups = {}
    for line in (ROOT / 'algo-library/src/main/resources/solutions.tsv').read_text('utf-8').splitlines():
        rank, lesson, _ = line.split('\t')
        if 501 <= int(rank) <= 1160:
            groups.setdefault(int(rank), []).append(lesson)
    require(list(groups) == list(range(501, 1161)), 'incomplete expansion')
    labels, encoded = shipped_data(path)
    rows = []
    for rank, ids in groups.items():
        data = json.loads(gzip.decompress(base64.b64decode(encoded[ids[0]], validate=True)))
        methods = data['methods']
        require([m['id'] for m in methods] == ids and len(ids) >= 2, (rank, 'method order'))
        verify_walkthrough(rank, methods, labels)
        rows.extend(compare(rank, a, b) for a, b in itertools.combinations(methods, 2))
    require(len(rows) == 678 and sum(r[3] for r in rows) == 3245, 'unexpected pair coverage')
    out = io.StringIO()
    writer = csv.writer(out, delimiter='\t', lineterminator='\n')
    writer.writerow('rank first second common different_outputs different_actions example_1 example_2 '
                    'steps_1 steps_2 first_action_difference first_display_difference'.split())
    writer.writerows(rows)
    return out.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reader', type=Path)
    parser.add_argument('--write', action='store_true', help='update the comparison table')
    args = parser.parse_args()
    actual = build(args.reader)
    if args.write:
        TABLE.write_text(actual, encoding='utf-8', newline='\n')
    require(TABLE.read_text(encoding='utf-8') == actual, 'method-pairs.tsv is stale')
    print('PASS 660 ranks, 678 method pairs, 3245 shared examples')


if __name__ == '__main__':
    main()
