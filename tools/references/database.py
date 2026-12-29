"""Translate the compact, language-independent lesson inputs into the corresponding SQL tables."""


def rows(cursor, *columns):
    names = tuple(column[0] for column in cursor.description)
    if names != columns:
        raise ValueError(f"Expected {columns}, received {names}")
    return cursor.fetchall()


def records(table):
    return "[" + ", ".join(" ".join(map(str, row)) for row in table) + "]"


def exams(db, query, data):
    db.executescript("""
        CREATE TABLE Students(student_id INTEGER PRIMARY KEY, student_name TEXT);
        CREATE TABLE Subjects(subject_name TEXT PRIMARY KEY);
        CREATE TABLE Examinations(student_id INTEGER, subject_name TEXT);
    """)
    ids, names, courses, events = data.split("|")
    db.executemany("INSERT INTO Students VALUES(?,?)", zip(map(int, ids.split()), names.split(), strict=True))
    db.executemany("INSERT INTO Subjects VALUES(?)", ((x,) for x in courses.split()))
    pairs = [] if events == "[]" else events.split()
    db.executemany("INSERT INTO Examinations VALUES(?,?)", zip(map(int, pairs[::2]), pairs[1::2], strict=True))
    return records(rows(db.execute(query), "student_id", "student_name", "subject_name", "attended_exams"))


FIXTURES = {421: exams}
