import unittest
import os
import sys 
sys.path.append(os.pardir)
from PointAndNumber import PointAndNumber
from PointAndNumberCollection import PointAndNumberCollection

class PointAndNumberTest(unittest.TestCase):
    def test1(self):
        collection: PointAndNumberCollection = PointAndNumberCollection()

        collection.Add(PointAndNumber(1, 2, 3))
        collection.Add(PointAndNumber(0, 1, 2))

        self.assertEqual(1, collection.index(PointAndNumber(0, 1, 2)))
