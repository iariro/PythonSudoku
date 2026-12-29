import unittest
import os
import sys 
sys.path.append(os.pardir)
from BlockVHExcludePointNumberCollection import BlockVHExcludePointNumberCollection
from NumberTable import NumberTable
from NumberTableFromString import NumberTableFromString
from PointNumberCollectionAndMessage import PointNumberCollectionAndMessage 

class BlockVHExcludePointNumberCollectionTest(unittest.TestCase):
    def test1(self):
        table: NumberTable = NumberTableFromString(
                [
                    "   |83 |   |",
                    "   | 4 |   |",
                    "   | 2 |   |",
                    "   |   |   |",
                    "724| 9 |56 |",
                    "   |   |   |",
                    "   | 5 |   |",
                    "   | 7 |   |",
                    "   |  1|   |"
                ])

        pointNumberCollection: PointNumberCollectionAndMessage = BlockVHExcludePointNumberCollection(table)

        self.assertEqual(1, pointNumberCollection.count())
        self.assertEqual("3,3に1が4の列に限定され3,4は3に確定", pointNumberCollection.message)

    def test2(self):
        table: NumberTable = NumberTableFromString(
                [
                    "   | 7 |   |",
                    "   | 2 |   |",
                    "   | 4 |   |",

                    "8  |   |   |",
                    "342| 9 |57 |",
                    "   |   |  1|",

                    "   | 5 |   |",
                    "   | 6 |   |",
                    "   |   |   |"
                ])

        pointNumberCollection: PointNumberCollectionAndMessage = BlockVHExcludePointNumberCollection(table)

        self.assertEqual(1, pointNumberCollection.count())
        self.assertEqual("3,3に1が4の行に限定され4,3は3に確定", pointNumberCollection.message)
