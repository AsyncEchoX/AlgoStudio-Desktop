"""Verify the two SQL solutions against their runnable lesson examples in memory."""
from pathlib import Path
import sqlite3

resources = Path(__file__).resolve().parents[1] / 'algo-library/src/main/resources'
db = sqlite3.connect(':memory:')
db.executescript('''
    CREATE TABLE Students(student_id INTEGER PRIMARY KEY, student_name TEXT);
    CREATE TABLE Subjects(subject_name TEXT PRIMARY KEY);
    CREATE TABLE Examinations(student_id INTEGER, subject_name TEXT);
''')
checked = 0
for method in ('exams-aggregate', 'exams-correlated'):
    query = (resources / 'sql' / (method + '.sql')).read_text(encoding='utf-8')
    lesson = (resources / 'lessons' / (method + '.algo')).read_text(encoding='utf-8')
    for line in lesson.splitlines():
        if not line.startswith('case='):
            continue
        data, expected = line[5:].split(' => ', 1)
        ids, names, courses, exams = data.split('|')
        db.executemany('INSERT INTO Students VALUES(?,?)', zip(map(int, ids.split()), names.split()))
        db.executemany('INSERT INTO Subjects VALUES(?)', ((x,) for x in courses.split()))
        pairs = [] if exams == '[]' else exams.split()
        db.executemany('INSERT INTO Examinations VALUES(?,?)', zip(map(int, pairs[::2]), pairs[1::2]))
        rows = [' '.join(map(str, row)) for row in db.execute(query)]
        got = '[' + ', '.join(rows) + ']'
        if got != expected:
            raise ValueError((method, data, expected, got))
        checked += 1
        db.rollback()
db.close()
if checked != 10:
    raise ValueError(f'Expected 10 query cases, got {checked}')
print(f'Passed {checked} SQL query examples.')
