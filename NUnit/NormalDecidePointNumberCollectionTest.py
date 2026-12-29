import unittest
import os
import sys 
sys.path.append(os.pardir)
from NumberTable import NumberTable
from NumberTableFromString import NumberTableFromString
from NormalDecidePointNumberCollection import NormalDecidePointNumberCollection

class NormalDecidePointNumberCollectionTest(unittest.TestCase):
    def testConstructor(self):
        table: NumberTable = NumberTableFromString(
                [
                    " 48|  6|  9",
                    "  3|   |   ",
                    " 1 |   |   ",

                    "   |   |   ",
                    "   |   |   ",
                    "7  |   |   ",

                    "   |   |   ",
                    "   |   |   ",
                    "2  |   |   "
                ])

        pointNumberCollection: dict[Point, int] = NormalDecidePointNumberCollection(table).pointNumberCollection

        self.assertEqual(1, len(pointNumberCollection))
        for point, value in pointNumberCollection.items():
            self.assertEqual(5, value)
