import unittest
import os
import sys 
sys.path.append(os.pardir)
from NumberTable import NumberTable
from NumberTableFromString import NumberTableFromString
from PointNumberCollectionAndMessage import PointNumberCollectionAndMessage
from SudokuStatus import SudokuStatus
from Block2PairExcludeDecidePointNumberCollection import Block2PairExcludeDecidePointNumberCollection

class Block2PairExcludeDecidePointNumberCollectionTest(unittest.TestCase):
    # |　　９|７６□|　　５|
    # |　　　|３■８|９　　|
    # |　　　|□１　|８　　|
    #
    # □：２，４のみ置ける。
    # ■：２，４，５のみ置ける。
    #
    # □のいずれかに２か４が入らなければならないということは、■に２，４が
    # 入ることはありえない、つまり■に５が確定と判断する。
    def testConstructor(self):
        # 朝日新聞2008/06/07
        table: NumberTable = NumberTableFromString(
                [
                    "   |   |   ",
                    "   |   |   ",
                    "   |5  |   ",

                    "  9|76 |  5",
                    "   |3 8|9  ",
                    "   | 1 |8  ",

                    "   |   |   ",
                    "   |   |   ",
                    "   |9  |   "
                ])

        answer: PointNumberCollectionAndMessage = Block2PairExcludeDecidePointNumberCollection(table)
        self.assertEqual(1, len(answer.pointNumberCollection))
        for point, value in answer.pointNumberCollection.items():
            self.assertEqual(4, point.x)
            self.assertEqual(4, point.y)
            self.assertEqual(5, value)

            self.assertEqual("この区画内で2,4,5-2,4=5となり5確定", answer.message)
