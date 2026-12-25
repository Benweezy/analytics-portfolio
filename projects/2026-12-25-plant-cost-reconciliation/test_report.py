import unittest
from run import report, ROOT
from tempfile import TemporaryDirectory
from pathlib import Path
import shutil
import sqlite3

class Checks(unittest.TestCase):
    def test_baseline(self):
        self.assertEqual(report('solution.sql')[1], [('North',4,29,6,30600),('South',4,19,0,27000)])
    def test_scenario(self):
        self.assertEqual(report('solution.sql',1500)[1], [('North',4,29,0,39600),('South',4,19,0,27000)])
    def test_zero_price_is_known(self):
        self.assertEqual(report('solution.sql',0)[1][0], ('North',4,29,0,30600))
    def test_bad_inputs(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp)
            for f in ROOT.glob('*.csv'):
                shutil.copy(f,path)
            with (path/'rates.csv').open('a') as f:
                f.write('A,1250\n')
            with self.assertRaises(sqlite3.IntegrityError):
                report('solution.sql',root=path)
            shutil.copy(ROOT/'rates.csv',path)
            with (path/'loads_b.csv').open('a') as f:
                f.write('103,South,A,9\n')
            with self.assertRaises(ValueError):
                report('solution.sql',root=path)

class AuditChecks(unittest.TestCase):
    def test_duplicate(self):
        self.assertEqual(report('duplicates.sql')[1], [('103', 2)])

    def test_unpriced(self):
        self.assertEqual(report('missing.sql')[1], [('104','North','C',6)])

    def test_same_count_different_membership(self):
        raw = report('starter.sql')[1]
        clean = report('solution.sql')[1]
        self.assertEqual(raw, [('North',3,23,30600),('South',5,26,35400)])
        self.assertEqual(sum(r[1] for r in raw), sum(r[1] for r in clean))
        self.assertEqual(sum(r[-1] for r in raw) - sum(r[-1] for r in clean), 8400)
