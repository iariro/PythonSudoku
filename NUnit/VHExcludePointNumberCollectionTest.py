import unittest
import os
import sys 
sys.path.append(os.pardir)
from NumberTable import NumberTable
from NumberTableFromString import NumberTableFromString
from VHExcludePointNumberCollection import VHExcludePointNumberCollection

class VHExcludePointNumberCollectionTest(unittest.TestCase):
    def testConstructor1(self):
        table: NumberTable = NumberTableFromString(
                [
                    "123|4 6|789",
                    "   |   |   ",
                    "   |   |   ",

                    "   |   |   ",
                    "   |   |   ",
                    "   |   |   ",

                    "   |   |   ",
                    "   |   |   ",
                    "   |   |   "
                ])

        pointNumberCollection: dict[Point, int] = VHExcludePointNumberCollection(table)

        self.assertEqual(1, pointNumberCollection.count())
        for key, value in pointNumberCollection.pointNumberCollection.items():
            self.assertEqual(5, value)

    def testConstructor2(self):
        table: NumberTable = NumberTableFromString(
                [
                    "   | 1 |   ",
                    "   | 2 |   ",
                    "   | 3 |   ",

                    "   | 4 |   ",
                    "   |   |   ",
                    "   | 6 |   ",

                    "   | 7 |   ",
                    "   | 8 |   ",
                    "   | 9 |   "
                ])

        pointNumberCollection: VHExcludePointNumberCollection = VHExcludePointNumberCollection(table)

        self.assertEqual(1, pointNumberCollection.count())
        for key, value in pointNumberCollection.pointNumberCollection.items():
            self.assertEqual(5, value)
