import unittest
import os
import sys 
sys.path.append(os.pardir)
from PointAndNumberCollection import PointAndNumberCollection
from PointAndNumber import PointAndNumber

class PointAndNumberCollectionTest(unittest.TestCase):
    def testRemoveAt(self):
        pointAndNumberCollection: PointAndNumberCollection = PointAndNumberCollection()
        pointAndNumberCollection.Add(PointAndNumber(1, 2, 3))
        pointAndNumberCollection.Add(PointAndNumber(4, 5, 6))
        pointAndNumberCollection.Add(PointAndNumber(7, 8, 9))
        pointAndNumberCollection.RemoveAt(4, 5)

        self.assertEqual(2, len(pointAndNumberCollection.pointAndNumber))
        self.assertEqual(1, pointAndNumberCollection.get(0).x)
        self.assertEqual(2, pointAndNumberCollection.get(0).y)
        self.assertEqual(3, pointAndNumberCollection.get(0).number)
        self.assertEqual(7, pointAndNumberCollection.get(1).x)
        self.assertEqual(8, pointAndNumberCollection.get(1).y)
        self.assertEqual(9, pointAndNumberCollection.get(1).number)
