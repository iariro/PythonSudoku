import unittest
import os
import sys 
sys.path.append(os.pardir)
from NumberTable import NumberTable
from NumberTableFromString import NumberTableFromString
from PointAndNumber import PointAndNumber
from PointAndNumberCollection import PointAndNumberCollection
from SudokuDocument import SudokuDocument

class SuudokuDocumentTest(unittest.TestCase):
    def testConstructor1(self):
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

        kaitou: PointAndNumberCollection = PointAndNumberCollection()

        kaitou.Add(PointAndNumber(6, 1, 5))

        document: SudokuDocument = SudokuDocument()
        document.construct(table, kaitou, "title")

        expectedString: string = '<sudoku>' + \
            '<mondai title="title">' + \
                '<line>5    6  9</line>' + \
                '<line>  3    8 </line>' + \
                '<line> 1 5     </line>' + \
                '<line>  9 6   5</line>' + \
                '<line> 6 3 8 7 </line>' + \
                '<line>7   1 8  </line>' + \
                '<line>     3 1 </line>' + \
                '<line> 4    2  </line>' + \
                '<line>2  9    4</line>' + \
              '</mondai>' + \
              '<kaitou>' + \
                '<put x="6" y="1" number="5" />' + \
              '</kaitou>' + \
            '</sudoku>'

        self.assertEqual(expectedString, document.tostring())

    def TestConstructor2(self):
        xml: str = '<?xml version=¥"1.0¥" encoding=¥"UTF-8¥"?>' + \
            '<sudoku>' + \
                '<mondai title=¥"abc¥">' + \
                    '<line>5    6  9</line>' + \
                    '<line>  3    8 </line>' + \
                    '<line> 1 5     </line>' + \
                    '<line>  9 6   5</line>' + \
                    '<line> 6 3 8 7 </line>' + \
                    '<line>7   1 8  </line>' + \
                    '<line>     3 1 </line>' + \
                    '<line> 4    2  </line>' + \
                    '<line>2  9    4</line>' + \
                '</mondai>' + \
                '<kaitou>' + \
                    '<put x="6" y="1" number="5"/>' + \
                '</kaitou>' + \
            '</sudoku>'

        document: SudokuDocument = SudokuDocument()

        document.fromstring(xml)

        self.assertEqual("abc", document.Title)

        table: NumberTable = document.getNumberTable()
        self.assertEqual(5, table[0, 0])
        self.assertEqual(0, table[1, 0])

        kaitou: PointAndNumberCollection = document.Kaitou

        self.assertEqual(6, kaitou[0].x)
        self.assertEqual(1, kaitou[0].y)
        self.assertEqual(5, kaitou[0].number)

    def TestConstructor3(self):
        xml: string = '<?xml version="1.0" encoding="UTF-8"?>' + \
            '<sudokuTable>' + \
            '  <number x="0" y="0¥ number="5" />' + \
            '  <number x="0" y="5¥ number="7" />' + \
            '  <number x="0" y="8¥ number="2" />' + \
            '  <number x="1" y="2¥ number="1" />' + \
            '  <number x="1" y="4¥ number="6" />' + \
            '  <number x="1" y="7¥ number="4" />' + \
            '  <number x="2" y="1¥ number="3" />' + \
            '  <number x="2" y="3¥ number="9" />' + \
            '  <number x="3" y="2¥ number="5" />' + \
            '  <number x="3" y="4¥ number="3" />' + \
            '  <number x="3" y="8¥ number="9" />' + \
            '  <number x="4" y="3¥ number="6" />' + \
            '  <number x="4" y="5¥ number="1" />' + \
            '  <number x="5" y="0¥ number="6" />' + \
            '  <number x="5" y="4¥ number="8" />' + \
            '  <number x="5" y="6¥ number="3" />' + \
            '  <number x="6" y="5¥ number="8" />' + \
            '  <number x="6" y="7¥ number="2" />' + \
            '  <number x="7" y="1¥ number="8" />' + \
            '  <number x="7" y="4¥ number="7" />' + \
            '  <number x="7" y="6¥ number="1" />' + \
            '  <number x="8" y="0¥ number="9" />' + \
            '  <number x="8" y="3¥ number="5" />' + \
            '  <number x="8" y="8¥ number="4" />' + \
            '</sudokuTable>'

        document: SudokuDocument = SudokuDocument()

        document.fromstring(xml)

        self.assertEqual(None, document.Title)

        table: NumberTable = document.NumberTable
        self.assertEqual(5, table.table[0][0])
        self.assertEqual(0, table.table[1][0])

        kaitou: PointAndNumberCollection = document.Kaitou

        self.assertEqual(0, len(kaitou))
