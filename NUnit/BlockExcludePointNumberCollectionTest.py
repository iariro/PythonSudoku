import unittest
import os
import sys 
sys.path.append(os.pardir)
from NumberTable import NumberTable
from NumberTableFromString import NumberTableFromString
from BlockExcludePointNumberCollection import BlockExcludePointNumberCollection

class BlockExcludePointNumberCollectionTest(unittest.TestCase):
    def testConstructor(self):
        table: NumberTable = NumberTableFromString(
                    [
                        "123|   |   ",
                        "4 6|   |   ",
                        "789|   |   ",

                        "   |   |   ",
                        "   |   |   ",
                        "   |   |   ",

                        "   |   |   ",
                        "   |   |   ",
                        "   |   |   "
                    ])

        pointNumberCollection: BlockExcludePointNumberCollection = BlockExcludePointNumberCollection(table)

        self.assertEqual(1, pointNumberCollection.count())

        for key, value in pointNumberCollection.pointNumberCollection.items():
            self.assertEqual(5, value)
