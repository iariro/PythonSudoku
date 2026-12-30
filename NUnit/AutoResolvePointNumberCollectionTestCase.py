import unittest
import os
import sys 
sys.path.append(os.pardir)
from AutoSpecifyData import AutoSpecifyData
from AutoResolvePointNumberCollection import AutoResolvePointNumberCollection
from NumberTable import NumberTable
from NumberTableFromString import NumberTableFromString
from SudokuStatus import SudokuStatus

class AutoResolvePointNumberCollectionTest(unittest.TestCase):
    #  ６は■の２カ所にしか入らない。
    #
    #  |　　　|　　６|　　　|
    #  |　　　|　　　|　　　|
    #  |　　　|　　　|　　　|
    #  |　　　|　６　|　　　|
    #  |　　　|　　　|　　　|
    #  |　　　|　　　|　　　|
    #  |　　　|■　３|　　　|
    #  |　　　|■　　|　　　|
    #  |　　　|９　　|　　　|
    #
    #  また、□の２カ所には２か４が入りうる。
    #
    #  |　　　|□□３|　　　|
    #  |　４　|　　　|２　　|
    #  |２　　|９　　|　　４|
    #
    #  □のいずれかに２か４が入らなければならないということは、これに重なる
    #  ■に６が入ることはありえない、つまり、□に重ならない方の■に６が確定
    #  と判断する。
    def _test二箇所置ける除外_縦横(self):
        table: NumberTable = NumberTableFromString(
                [
                    "   |  6|   ",
                    "   |   |   ",
                    "   |   |   ",

                    "   | 6 |   ",
                    "   |   |   ",
                    "   |   |   ",

                    "   |  3|   ",
                    " 4 |   |2  ",
                    "2  |9  |  4"
                ])

        autoSpecifyData: AutoSpecifyData = AutoResolvePointNumberCollection().Get(table)
        pointNumberCollection: dict[Point, int] = autoSpecifyData.point_and_numbers

        self.assertEqual(1, len(pointNumberCollection))

        for point, value in pointNumberCollection.items():
            self.assertEqual(6, value)
            self.assertEqual(3, point.x)
            self.assertEqual(7, point.y)

    # 朝日新聞2008/06/07
    def test朝日新聞20080607_1(self):
        answer: NumberTable = NumberTableFromString(
                [
                    "527|836|149",
                    "693|124|587",
                    "814|597|623",

                    "189|762|435",
                    "462|358|971",
                    "735|419|862",

                    "958|243|716",
                    "341|675|298",
                    "276|981|354"
                ])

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

        pointNumberCollection: dict[Point, int]

        loop: bool = True

        count: int = 0

        while (loop and table.getStatus() == SudokuStatus.Continue):
            autoSpecifyData: AutoSpecifyData = AutoResolvePointNumberCollection().Get(table)
            pointNumberCollection = autoSpecifyData.point_and_numbers

            if (len(pointNumberCollection) > 0):
                for point in pointNumberCollection:
                    if table.table[point.x][point.y] == 0:
                        count += 1
                        table.table[point.x][point.y] = pointNumberCollection[point]

                if (answer.Compare(table) == False):
                    table.Dump()
                    self.fail("間違い")
            else:
                loop = False

        # table.Dump()

        self.assertEqual(57, count)
        self.assertEqual(SudokuStatus.Complete, table.getStatus())

    def _test100yen_20140614_752(self):
        answer: NumberTable = NumberTableFromString(
                [
                    "318|256|497",
                    "267|349|185",
                    "495|781|236",

                    "152|497|368",
                    "973|618|524",
                    "684|532|719",

                    "739|825|641",
                    "521|964|873",
                    "846|173|952"
                ])

        table: NumberTable = NumberTableFromString(
                [
                    " 1 2   97",
                    "2   4  8 ",
                    "  5 8    ",
                    "1  4    8",
                    " 73 1 52 ",
                    "     2  9",
                    "    2 6  ",
                    "52  6    ",
                    "8  1 3  2"
                ])

        pointNumberCollection: dict[Point, int]

        loop: bool = True
        count: int = 0

        while (loop and table.getStatus() == SudokuStatus.Continue):
            autoSpecifyData: AutoSpecifyData = AutoResolvePointNumberCollection().Get(table)
            print(autoSpecifyData)
            pointNumberCollection = autoSpecifyData.point_and_numbers

            if (len(pointNumberCollection) > 0):
                for point in pointNumberCollection:
                    if table.table[point.x][point.y] == 0:
                        count += 1
                        table.table[point.x][point.y] = pointNumberCollection[point]

                if (answer.Compare(table) == False):
                    table.Dump()
                    self.fail("間違い")
                    loop = False
            else:
                loop = False

        # table.Dump()

        self.assertEqual(53, count)
        self.assertEqual(SudokuStatus.Complete, table.getStatus())

    def _testGendai_20140816_23(self):
        answer: NumberTable = NumberTableFromString(
                [
                    "175|839|246",
                    "238|546|197",
                    "496|127|385",

                    "951|762|438",
                    "724|398|561",
                    "683|415|972",

                    "817|954|623",
                    "569|273|814",
                    "342|681|759"
                ])

        table0: NumberTable = NumberTableFromString(
                [
                    "1 5|839|  6|",
                    "2  | 4 | 9 |",
                    "   | 27|   |",
                    "   |   | 3 |",
                    "724| 9 |56 |",
                    " 83|   |   |",
                    "   |95 |6  |",
                    " 6 | 7 |  4|",
                    "3  |  1|7 9|"
                ])

        pointNumberCollection: dict[Point, int] 

        loop: bool = True

        count: int = 0

        for i in range(81):
            table: NumberTable = NumberTable()
            table.set_table2(table0)

            if (table.table[i // 9][i % 9] == 0):
                table.table[i // 9][i % 9] = answer.table[i // 9][i % 9]

                for j in range(i + 1, 81): # + 1
                    if (table.table[j // 9][j % 9] == 0):
                        table.table[j // 9][j % 9] = answer.table[j // 9][j % 9]

                        while (loop and table.getStatus() == SudokuStatus.Continue):
                            autoSpecifyData: AutoSpecifyData = AutoResolvePointNumberCollection().Get(table)
                            print(autoSpecifyData)
                            pointNumberCollection = autoSpecifyData.point_and_numbers

                            if (len(pointNumberCollection) > 0):
                                for point in pointNumberCollection:
                                    if table.table[point.x][point.y] == 0:
                                        count += 1
                                        table.table[point.x][point.y] = pointNumberCollection[point]
                                        table.Dump()
                                        print()

                                if (answer.Compare(table) == False):
                                    table.Dump()
                                    self.fail("間違い")
                                if count > 99:
                                    self.fail("多分だめ")
                                    loop = False
                            else:
                                loop = False

                        if (SudokuStatus.Complete == table.getStatus()):
                            print(f"{i}:{table.table[i // 9][i % 9]} {j}:{table.table[j // 9][j % 9]}")

                        table.table[j // 9][j % 9] = 0
                table.table[i // 9][i % 9] = 0
