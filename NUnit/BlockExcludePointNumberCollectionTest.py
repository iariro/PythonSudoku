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

        (pointNumberCollection, message) = BlockExcludePointNumberCollection(table)

        self.assertEqual(1, len(pointNumberCollection))

        for key, value in pointNumberCollection.items():
            self.assertEqual(5, value)
