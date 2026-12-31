import unittest
import os
import sys 
sys.path.append(os.pardir)
from MondaiLevel import MondaiLevel
from MondaiStatistics import MondaiStatistics
from NumberTable import NumberTable
from NumberTableFromString import NumberTableFromString
from SpecifyType import SpecifyType
from SudokuStatus import SudokuStatus

class MondaiStatisticsTest(unittest.TestCase):
    def test1(self):
        table: NumberTable = NumberTableFromString(
                [
                    "5  |  6|  9",
                    "  3|   | 8 ",
                    " 1 |5  |   ",

                    "  9| 6 |  5",
                    " 6 |3 8| 7 ",
                    "7  | 1 |8  ",

                    "   |  3| 1 ",
                    " 4 |   |2  ",
                    "2  |9  |  4"
                ])

        statistics: MondaiStatistics = MondaiStatistics(table)

        self.assertEqual(3, len(statistics.results))

        self.assertEqual(SpecifyType.単純確定, statistics.results[0].type)
        self.assertEqual(37, statistics.results[0].count)

        self.assertEqual(SpecifyType.縦横消去法確定, statistics.results[1].type)
        self.assertEqual(20, statistics.results[1].count)

        self.assertEqual(SpecifyType.二箇所置ける除外, statistics.results[2].type)
        self.assertEqual(2, statistics.results[2].count)

        self.assertEqual(24, statistics.fixedCount)
        self.assertEqual(57, statistics.unfixedCount)

        self.assertEqual(MondaiLevel.高, statistics.mondaiLevel)
