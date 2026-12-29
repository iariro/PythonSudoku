import unittest
import os
import sys 
sys.path.append(os.pardir)
from NumberTable import NumberTable
from NumberTableFromString import NumberTableFromString
from SudokuStatus import SudokuStatus

class NumberTableFromStringTest(unittest.TestCase):
    def testConstructor(self):
        table: NumberTable = NumberTableFromString(
                [
                    "111111111",
                    "222222222",
                    "333333333",
                    "444444444",
                    "555555555",
                    "666666666",
                    "777777777",
                    "888888888",
                    "999999999"
                ])

        self.assertEqual(1, table.table[0][0])
        self.assertEqual(1, table.table[1][0])
        self.assertEqual(2, table.table[0][1])
        self.assertEqual(2, table.table[1][1])
