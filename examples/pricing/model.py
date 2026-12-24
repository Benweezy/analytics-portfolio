"""Reproducible discount scenarios with synthetic orders."""
import argparse
import sqlite3
from contextlib import closing
from decimal import Decimal
from pathlib import Path


def baseline():
    segments = [('Retail', 100, 60), ('Employer', 80, 65), ('Partner', 50, 20)]
    with closing(sqlite3.connect(':memory:')) as db:
        db.execute('CREATE TABLE orders(id INTEGER PRIMARY KEY, units INT, segment TEXT, price INT, cost INT)')
        db.executemany('INSERT INTO orders VALUES(?,?,?,?,?)',
                       ((i + 1, 10 + i % 13, *segments[i % 3]) for i in range(90)))
        return db.execute(Path(__file__).with_name('analysis.sql').read_text()).fetchall()


def scenario(discount=5, lift=10):
    discount, lift = Decimal(str(discount)) / 100, Decimal(str(lift)) / 100
    if not 0 <= discount <= 1 or lift < -1:
        raise ValueError('Discount must be 0 to 100 and lift at least -100.')
    for name, sales, cost in baseline():
        original = sales - cost
        margin = sales * (1 - discount) - cost
        threshold = original / margin - 1 if margin > 0 else None
        yield name, margin * (1 + lift) - original, threshold


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--discount', type=Decimal, default=5)
    parser.add_argument('--lift', type=Decimal, default=10)
    args = parser.parse_args()
    for name, change, threshold in scenario(args.discount, args.lift):
        needed = 'unreachable' if threshold is None else f'{threshold:.1%}'
        print(f'{name:10}  Profit change (USD) {change:+,.2f}  Break-even lift {needed}')
