# Run one SQLite query against two private in-memory samples, using only JSON on the pipes.
import json
import math
import re
import sqlite3 as db
import sys
import time

ROWS = 200
CELL = 4096
SIZE = 256 * 1024
COMMENT = re.compile(r'\s+|--[^\n]*|/\*.*?\*/', re.S)
PREFIX = re.compile(r'(?:select|with)\b', re.I)
SAFE = frozenset('''
    abs acos acosh asin asinh atan atan2 atanh avg ceil ceiling char coalesce concat concat_ws
    cos cosh count cume_dist date datetime degrees dense_rank exp first_value floor format
    glob group_concat hex if ifnull iif instr json json_array json_array_length json_extract
    json_group_array json_group_object json_object json_quote json_type json_valid julianday
    lag last_value lead length like likelihood likely ln log log10 log2 lower ltrim max min mod
    nth_value ntile nullif octet_length percent_rank pi pow power printf quote radians random
    randomblob rank replace round row_number rtrim sign sin sinh soundex sqrt strftime
    string_agg substr substring sum tan tanh time timediff total trim trunc typeof unicode
    unixepoch unlikely upper zeroblob -> ->>
'''.split())


def sample(sql, tables, case):
    con = db.connect(':memory:', isolation_level=None, cached_statements=0)
    denied = None
    stopped = False

    def authorize(op, first, second, database, origin):
        nonlocal denied
        if op in (db.SQLITE_SELECT, db.SQLITE_RECURSIVE):
            return db.SQLITE_OK
        if op == db.SQLITE_READ and first in tables and database in ('main', None):
            return db.SQLITE_OK
        if op == db.SQLITE_FUNCTION and (second or '').lower() in SAFE:
            return db.SQLITE_OK
        denied = 'function' if op == db.SQLITE_FUNCTION else 'readonly'
        return db.SQLITE_DENY

    def tick():
        nonlocal budget, stopped
        budget -= 1
        if budget <= 0 or time.monotonic() > deadline:
            stopped = True
            return 1
        return 0

    try:
        con.execute('PRAGMA hard_heap_limit=33554432')
        con.execute('PRAGMA temp_store=MEMORY')
        con.execute('PRAGMA trusted_schema=OFF')
        # Definitions and rows come from the built-in fixture. The submitted text is never a script.
        for name, table in tables.items():
            con.execute(table['ddl'])
            rows = table['rows'][case]
            values = ','.join('?' for _ in rows[0])
            con.executemany(f'INSERT INTO {name} VALUES ({values})', rows)
        con.execute('PRAGMA query_only=ON')
        for limit, value in (
            (db.SQLITE_LIMIT_ATTACHED, 0), (db.SQLITE_LIMIT_LENGTH, 262144),
            (db.SQLITE_LIMIT_SQL_LENGTH, 65536), (db.SQLITE_LIMIT_COLUMN, 48),
            (db.SQLITE_LIMIT_VARIABLE_NUMBER, 0), (db.SQLITE_LIMIT_COMPOUND_SELECT, 32),
            (db.SQLITE_LIMIT_EXPR_DEPTH, 150), (db.SQLITE_LIMIT_VDBE_OP, 120000),
            (db.SQLITE_LIMIT_LIKE_PATTERN_LENGTH, 2048), (db.SQLITE_LIMIT_WORKER_THREADS, 0)
        ):
            con.setlimit(limit, value)
        con.set_authorizer(authorize)
        deadline, budget = time.monotonic() + 1.8, 2000
        con.set_progress_handler(tick, 1000)
        cursor = con.execute(sql)
        if cursor.description is None:
            return {'kind': 'readonly'}
        cols = [entry[0] for entry in cursor.description]
        if any(len(label) > CELL for label in cols):
            return {'kind': 'size'}
        size = len(json.dumps(cols, ensure_ascii=False).encode('utf-8'))
        result = []
        for row in cursor:
            if len(result) >= ROWS:
                return {'kind': 'rows', 'table': {'cols': cols, 'rows': result}}
            for value in row:
                if isinstance(value, bytes) or isinstance(value, float) and not math.isfinite(value):
                    return {'kind': 'value'}
                if isinstance(value, str) and len(value) > CELL:
                    return {'kind': 'size'}
            size += len(json.dumps(row, ensure_ascii=False).encode('utf-8'))
            if size > SIZE:
                return {'kind': 'size'}
            result.append(row)
        return {'kind': 'ok', 'table': {'cols': cols, 'rows': result}}
    except (db.Error, MemoryError, OverflowError, ValueError) as exc:
        if stopped:
            return {'kind': 'timeout'}
        if denied:
            return {'kind': denied, 'message': str(exc)[:220]}
        if isinstance(exc, (MemoryError, OverflowError, db.DataError)):
            return {'kind': 'size'}
        return {'kind': 'sql', 'message': str(exc)[:320]}
    finally:
        con.close()


def run():
    request = json.load(sys.stdin)
    sql = request['sql'].lstrip('\ufeff').strip()
    if not sql:
        return [{'kind': 'empty'}] * 2
    start = 0
    while match := COMMENT.match(sql, start):
        start = match.end()
    if '\0' in sql or not PREFIX.match(sql, start):
        return [{'kind': 'readonly'}] * 2
    return [sample(sql, request['tables'], case) for case in range(2)]


try:
    response = run()
    print(json.dumps(response, ensure_ascii=False, allow_nan=False, separators=(',', ':')))
except Exception:
    print('[]')
