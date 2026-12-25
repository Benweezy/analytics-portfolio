"""Weekly handling cost reconciliation with synthetic records. Python 3.9+ with sqlite3."""
import csv
import sqlite3
import argparse
from pathlib import Path
ROOT = Path(__file__).resolve().parent

def read_csv(path):
    with path.open(newline='', encoding='utf-8-sig') as f:
        return list(csv.reader(f))[1:]

def report(query='solution.sql', extra=None, root=ROOT):
    db = sqlite3.connect(':memory:')
    try:
        db.executescript("""
        CREATE TABLE loads(ticket TEXT NOT NULL, plant TEXT NOT NULL, material TEXT NOT NULL, tons INTEGER NOT NULL CHECK(typeof(tons)='integer' AND tons>0));
        CREATE TABLE rates(material TEXT PRIMARY KEY, cents_per_ton INTEGER NOT NULL CHECK(typeof(cents_per_ton)='integer' AND cents_per_ton>=0));
        """)
        for name in ('loads_a.csv', 'loads_b.csv'):
            db.executemany('INSERT INTO loads VALUES(?,?,?,?)', read_csv(root/name))
        db.executemany('INSERT INTO rates VALUES(?,?)', read_csv(root/'rates.csv'))
        if extra is not None:
            db.execute("INSERT INTO rates VALUES('C',?)", (extra,))
        if db.execute("""SELECT ticket FROM
            (SELECT DISTINCT * FROM loads) GROUP BY ticket HAVING count(*)>1""").fetchone():
            raise ValueError('Conflicting ticket versions. Check source records.')
        result = db.execute((root/query).read_text(encoding='utf-8'))
        return [x[0] for x in result.description], result.fetchall()
    finally:
        db.close()

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('query', nargs='?', default='solution.sql')
    parser.add_argument('--c-cents', type=int, help='Hypothetical rate for C, cents per ton')
    args = parser.parse_args()
    headings, rows = report(args.query, args.c_cents)
    print(*headings, sep=' | ')
    for row in rows:
        print(*row, sep=' | ')
