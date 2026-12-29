import unittest
import os
import sys
sys.path.append(os.pardir)
from NumberTableFromString import NumberTableFromString

class BruteForceRecursiveTest(unittest.TestCase):
    def test朝日新聞20080607All(self):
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

        # DateTime start = DateTime.Now;

        result: SouatariResult = BruteForceRecursive.ResolveAll(table)

        end: DateTime = DateTime.Now

        print(f"{end - start}秒 count={result.count} ResolveAll")

        Assert.AreEqual(1, result.numberTable.Count);

        table2: NumberTable = result.numberTable[0];

        Assert.IsTrue(answer.Compare(table));
        Assert.AreEqual(5, table2[0, 0]);
        Assert.AreEqual(2, table2[1, 0]);
        Assert.AreEqual(7, table2[2, 0]);

    # 朝日新聞2008/06/07
    def test朝日新聞20080607(self):
        answer: NumberTable = NumberTableFromString(
                {
                    "527|836|149",
                    "693|124|587",
                    "814|597|623",

                    "189|762|435",
                    "462|358|971",
                    "735|419|862",

                    "958|243|716",
                    "341|675|298",
                    "276|981|354"
                });

        table: NumberTable = NumberTableFromString(
                {
                    "5  |  6|  9",
                    "  3|   | 8 ",
                    " 1 |5  |   ",

                    "  9| 6 |  5",
                    " 6 |3 8| 7 ",
                    "7  | 1 |8  ",

                    "   |  3| 1 ",
                    " 4 |   |2  ",
                    "2  |9  |  4"
                });

        start: DateTime = DateTime.Now

        result: SouatariResult = BruteForceRecursive.Resolve(table)

        end: DateTime = DateTime.Now

        print(f"{(end - start)}秒 count={result.count} Resolve")

        Assert.AreEqual(1, result.numberTable.Count);

        table2: NumberTable = result.numberTable[0]

        Assert.IsTrue(answer.Compare(table));
        Assert.AreEqual(5, table2[0, 0]);
        Assert.AreEqual(2, table2[1, 0]);
        Assert.AreEqual(7, table2[2, 0]);

    # ナンプレメイト201401-2
    def testナンプレメイト201401_2(self):
        table: NumberTable = NumberTableFromString(
                [
                    " 1 |7 6| 9 ",
                    "  6| 54|1 7",
                    "5 7|1  | 8 ",

                    " 7 |  8|9  ",
                    " 8 |   | 6 ",
                    "  3|5  | 1 ",

                    " 4 |  1|6 8",
                    "1 2|68 |3  ",
                    " 3 |9 5| 7 "
                ])

        start: DateTime = DateTime.Now;

        result: SouatariResult = BruteForceRecursive.ResolveAll(table)

        print(f"Count={result.numberTable.Count}")

        Assert.IsTrue(result.numberTable.Count > 1);
