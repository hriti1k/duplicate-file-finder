import unittest,tempfile
from pathlib import Path
from app import find
class Test(unittest.TestCase):
    def test_duplicates(self):
        with tempfile.TemporaryDirectory() as d:
            for n,b in [('a',b'xy'),('b',b'xy'),('c',b'zz')]: (Path(d)/n).write_bytes(b)
            self.assertEqual([[Path(x).name for x in g] for g in find(d)],[['a','b']])
