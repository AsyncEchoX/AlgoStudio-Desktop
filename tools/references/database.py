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


def matrix(data):
    if data == "[]":
        return []
    return [tuple(map(int, row.split())) for row in data.split(";")]


def triangles(db, query, data):
    # The trainer accepts repeated rows, too. Preserve their multiplicity.
    from collections import Counter
    db.execute("CREATE TABLE Triangle(x INTEGER, y INTEGER, z INTEGER)")
    triples = matrix(data)
    db.executemany("INSERT INTO Triangle VALUES(?, ?, ?)", triples)
    result = rows(db.execute(query), "x", "y", "z", "triangle")
    if Counter(row[:3] for row in result) != Counter(triples):
        raise ValueError("The query must preserve each side triple")
    values = {}
    for x, y, z, answer in result:
        if values.setdefault((x, y, z), answer) != answer:
            raise ValueError("Repeated rows disagree")
    return "[" + ", ".join(values[row] for row in triples) + "]"


def values(text):
    return [] if text == "[]" else text.split()


def department_employees(db, data):
    db.executescript("""
        CREATE TABLE Department(id INTEGER PRIMARY KEY, name TEXT);
        CREATE TABLE Employee(id INTEGER PRIMARY KEY, name TEXT, salary INTEGER, departmentId INTEGER);
    """)
    ids, names, staff, wages, assignments = map(values, data.split("|"))
    db.executemany("INSERT INTO Department VALUES(?,?)", zip(map(int, ids), names, strict=True))
    employees = zip(staff, map(int, wages), map(int, assignments), strict=True)
    db.executemany("INSERT INTO Employee VALUES(?,?,?,?)", ((i, *e) for i, e in enumerate(employees, 1)))


def highest(db, query, data):
    department_employees(db, data)
    return records(rows(db.execute(query), "Department", "Employee", "Salary"))


def salaries(db, data):
    db.execute("CREATE TABLE Employee(id INTEGER PRIMARY KEY, salary INTEGER)")
    db.executemany("INSERT INTO Employee VALUES(?,?)", enumerate(map(int, values(data)), 1))


def nullable_scalar(cursor, column):
    [(answer,)] = rows(cursor, column)
    return "null" if answer is None else str(answer)


def second_salary(db, query, data):
    salaries(db, data)
    return nullable_scalar(db.execute(query), "SecondHighestSalary")


def consecutive(db, query, data):
    db.execute("CREATE TABLE Logs(id INTEGER PRIMARY KEY, num INTEGER)")
    db.executemany("INSERT INTO Logs VALUES(?,?)", enumerate(map(int, values(data)), 1))
    return records(rows(db.execute(query), "ConsecutiveNums"))


def processing(db, query, data):
    db.execute("""
        CREATE TABLE Activity(
            machine_id INTEGER, process_id INTEGER, activity_type TEXT, timestamp REAL,
            PRIMARY KEY(machine_id, process_id, activity_type)
        )
    """)
    events = [(m, p, {0: "start", 1: "end"}[kind], millis / 1000)
              for m, p, kind, millis in matrix(data)]
    db.executemany("INSERT INTO Activity VALUES(?,?,?,?)", events)
    result = rows(db.execute(query), "machine_id", "processing_time")
    return records((machine, f"{seconds:.3f}") for machine, seconds in result)


def top_three(db, query, data):
    department_employees(db, data)
    return records(rows(db.execute(query), "Department", "Employee", "Salary"))


def active(db, query, data):
    db.execute("""
        CREATE TABLE Events(
            business_id INTEGER, event_type TEXT, occurrences INTEGER,
            PRIMARY KEY(business_id, event_type)
        )
    """)
    ids, events, counts = map(values, data.split("|"))
    db.executemany("INSERT INTO Events VALUES(?,?,?)", zip(map(int, ids), events, map(int, counts), strict=True))
    return records(rows(db.execute(query), "business_id"))


def products(db, query, data):
    db.execute("CREATE TABLE Activities(sell_date TEXT, product TEXT)")
    dates, labels = map(values, data.split("|"))
    db.executemany("INSERT INTO Activities VALUES(?,?)", zip(dates, labels, strict=True))
    return records(rows(db.execute(query), "sell_date", "num_sold", "products"))


def last_passenger(db, query, data):
    db.execute("""
        CREATE TABLE Queue(person_id INTEGER PRIMARY KEY, person_name TEXT, weight INTEGER, turn INTEGER UNIQUE)
    """)
    ids, names, weights, turns = map(values, data.split("|"))
    db.executemany("INSERT INTO Queue VALUES(?,?,?,?)",
                   zip(map(int, ids), names, map(int, weights), map(int, turns), strict=True))
    return nullable_scalar(db.execute(query), "person_name")


def football(db, query, data):
    db.executescript("""
        CREATE TABLE Teams(team_id INTEGER PRIMARY KEY, team_name TEXT);
        CREATE TABLE Matches(
            match_id INTEGER PRIMARY KEY, host_team INTEGER, guest_team INTEGER,
            host_goals INTEGER, guest_goals INTEGER
        );
    """)
    ids, names, matches = data.split("|")
    db.executemany("INSERT INTO Teams VALUES(?,?)", zip(map(int, values(ids)), values(names), strict=True))
    db.executemany("INSERT INTO Matches VALUES(?,?,?,?,?)",
                   ((i, *row) for i, row in enumerate(matrix(matches), 1)))
    return records(rows(db.execute(query), "team_id", "team_name", "num_points"))


def dedup_emails(db, query, data):
    db.execute("CREATE TABLE Person(id INTEGER PRIMARY KEY, email TEXT NOT NULL)")
    ids, emails = map(values, data.split("|"))
    db.executemany("INSERT INTO Person VALUES(?,?)", zip(map(int, ids), emails, strict=True))
    # Check the table itself. Printing the right subset without deleting the other rows is insufficient.
    if db.execute(query).description is not None:
        raise ValueError("Expected a statement deleting duplicate rows")
    return records(rows(db.execute("SELECT id, email FROM Person ORDER BY id"), "id", "email"))


def rising(db, query, data):
    db.execute("CREATE TABLE Weather(id INTEGER PRIMARY KEY, recordDate TEXT UNIQUE, temperature INTEGER)")
    ids, dates, temps = map(values, data.split("|"))
    db.executemany("INSERT INTO Weather VALUES(?,?,?)", zip(map(int, ids), dates, map(int, temps), strict=True))
    return records(rows(db.execute(query), "id"))


def rank_scores(db, query, data):
    from decimal import Decimal
    db.execute("CREATE TABLE Scores(id INTEGER PRIMARY KEY, score NUMERIC)")
    scores = (str(Decimal(x).scaleb(-2)) for x in values(data))
    db.executemany("INSERT INTO Scores VALUES(?,?)", enumerate(scores, 1))
    return records((f"{Decimal(str(score)):.2f}", rank)
                   for score, rank in rows(db.execute(query), "score", "rank"))


def nth_salary(db, query, data):
    wages, n = data.split("|")
    salaries(db, wages)
    return nullable_scalar(db.execute(query, {"n": int(n)}), "NthHighestSalary")


def above_manager(db, query, data):
    db.execute("CREATE TABLE Employee(id INTEGER PRIMARY KEY, name TEXT, salary INTEGER, managerId INTEGER)")
    ids, names, wages, managers = map(values, data.split("|"))
    bosses = (int(m) or None for m in managers)
    db.executemany("INSERT INTO Employee VALUES(?,?,?,?)", zip(map(int, ids), names, map(int, wages), bosses, strict=True))
    return records(rows(db.execute(query), "Employee"))


def closest_points(db, query, data):
    import math
    # SQLite distributions do not all enable the optional math extension.
    db.create_function("sqrt", 1, lambda v: math.sqrt(v) if v is not None else None, deterministic=True)
    db.execute("CREATE TABLE Point2D(x INTEGER, y INTEGER, PRIMARY KEY(x,y))")
    db.executemany("INSERT INTO Point2D VALUES(?,?)", matrix(data))
    [(answer,)] = rows(db.execute(query), "shortest")
    return f"{answer:.2f}"


def managers(db, query, data):
    db.execute("CREATE TABLE Employee(id INTEGER PRIMARY KEY, name TEXT, department TEXT, managerId INTEGER)")
    ids, names, depts, managers = map(values, data.split("|"))
    db.executemany("INSERT INTO Employee VALUES(?,?,?,?)",
                   zip(map(int, ids), names, depts, (int(m) or None for m in managers), strict=True))
    return records(rows(db.execute(query), "name"))


def movie_rating(db, query, data):
    from datetime import datetime
    db.executescript("""
        CREATE TABLE Movies(movie_id INTEGER PRIMARY KEY, title TEXT);
        CREATE TABLE Users(user_id INTEGER PRIMARY KEY, name TEXT);
        CREATE TABLE MovieRating(
            movie_id INTEGER, user_id INTEGER, rating INTEGER, created_at TEXT,
            PRIMARY KEY(movie_id, user_id)
        );
    """)
    titles, names, ratings = data.split("|")
    db.executemany("INSERT INTO Movies VALUES(?,?)", enumerate(values(titles), 1))
    db.executemany("INSERT INTO Users VALUES(?,?)", enumerate(values(names), 1))
    db.executemany("INSERT INTO MovieRating VALUES(?,?,?,?)",
                   ((m, u, rating, datetime.strptime(str(ymd), "%Y%m%d").date().isoformat())
                    for m, u, rating, ymd in matrix(ratings)))
    return records(rows(db.execute(query), "results"))


def first_logins(db, query, data):
    db.execute("CREATE TABLE Traffic(user_id INTEGER, activity TEXT, activity_date TEXT)")
    ids, kinds, dates = map(values, data.split("|"))
    names = ("login", "logout", "jobs", "groups", "homepage")
    db.executemany("INSERT INTO Traffic VALUES(?,?,?)",
                   zip(map(int, ids), (names[int(k)] for k in kinds), dates, strict=True))
    return records(rows(db.execute(query), "login_date", "user_count"))


def median_employee(db, query, data):
    db.execute("CREATE TABLE Employee(id INTEGER PRIMARY KEY, company TEXT, salary INTEGER)")
    ids, companies, wages = map(values, data.split("|"))
    db.executemany("INSERT INTO Employee VALUES(?,?,?)", zip(map(int, ids), companies, map(int, wages), strict=True))
    return records(rows(db.execute(query), "id", "company", "salary"))


FIXTURES = {
    421: exams,
    715: triangles,
    739: highest,
    749: second_salary,
    752: consecutive,
    863: processing,
    885: top_three,
    907: active,
    908: products,
    972: last_passenger,
    993: football,
    1050: dedup_emails,
    1053: rising,
    1055: rank_scores,
    1056: nth_salary,
    1057: above_manager,
    1086: closest_points,
    1120: managers,
    1132: movie_rating,
    1141: first_logins,
    1150: median_employee,
}
