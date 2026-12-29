import unittest
import os
import sys 
sys.path.append(os.pardir)
from NumberTable import NumberTable
from SudokuStatus import SudokuStatus

class NumberTableTest(unittest.TestCase):
    def testインデクサ1(self):
        table: NumberTable = NumberTable()

        table.table[0][0] = 1
        self.assertEqual(1, table.table[0][0])

    def testGetAvailNumbers何もなし(self):
        table: NumberTable = NumberTable()
        table.set_table1(
                [
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0]
                ])

        avail: list[bool]  = table.GetAvailNumbers(0, 0)

        self.assertEqual(9, len(avail))
        self.assertTrue(avail[0])
        self.assertTrue(avail[1])
        self.assertTrue(avail[2])
        self.assertTrue(avail[3])
        self.assertTrue(avail[4])
        self.assertTrue(avail[5])
        self.assertTrue(avail[6])
        self.assertTrue(avail[7])
        self.assertTrue(avail[8])

    def testGetAvailNumbers区画(self):
        table: NumberTable = NumberTable()
        table.set_table1(
                [
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 9, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0]
                ])

        avail: list[bool] = table.GetAvailNumbers(0, 0)

        self.assertEqual(9, len(avail))
        self.assertTrue(avail[0])
        self.assertTrue(avail[1])
        self.assertTrue(avail[2])
        self.assertTrue(avail[3])
        self.assertTrue(avail[4])
        self.assertTrue(avail[5])
        self.assertTrue(avail[6])
        self.assertTrue(avail[7])
        self.assertFalse(avail[8])

    def testGetAvailNumbers縦横(self):
        table: NumberTable = NumberTable()
        table.set_table1(
                [
                    [0, 0, 0, 0, 1, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [2, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0]
                ])

        avail: list[bool] = table.GetAvailNumbers(0, 0)

        self.assertEqual(9, len(avail))
        self.assertFalse(avail[0])
        self.assertFalse(avail[1])
        self.assertTrue(avail[2])
        self.assertTrue(avail[3])
        self.assertTrue(avail[4])
        self.assertTrue(avail[5])
        self.assertTrue(avail[6])
        self.assertTrue(avail[7])
        self.assertTrue(avail[8])

    def testGetAvailNumbers縦横区画(self):
        table: NumberTable = NumberTable()
        table.set_table1(
                [
                    [0, 0, 0, 5, 1, 0, 0, 0, 0],
                    [0, 3, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 4, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [2, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [6, 0, 0, 0, 0, 0, 0, 0, 0]
                ])

        avail: list[bool] = table.GetAvailNumbers(0, 0)

        self.assertEqual(9, len(avail))
        self.assertFalse(avail[0])
        self.assertFalse(avail[1])
        self.assertFalse(avail[2])
        self.assertFalse(avail[3])
        self.assertFalse(avail[4])
        self.assertFalse(avail[5])
        self.assertTrue(avail[6])
        self.assertTrue(avail[7])
        self.assertTrue(avail[8])

    def testGetAvailNumbersすでに数字がある(self):
        table: NumberTable = NumberTable()
        table.set_table1(
                [
                    [1, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0]
                ])

        avail: list[bool] = table.GetAvailNumbers(0, 0)

        self.assertEqual(9, len(avail))
        self.assertFalse(avail[0])
        self.assertFalse(avail[1])
        self.assertFalse(avail[2])
        self.assertFalse(avail[3])
        self.assertFalse(avail[4])
        self.assertFalse(avail[5])
        self.assertFalse(avail[6])
        self.assertFalse(avail[7])
        self.assertFalse(avail[8])

    def testNumberTable違反チェック1(self):
        table: NumberTable = NumberTable()
        table.set_table1(
                [
                    [1, 1, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0]
                ])

        self.assertEqual(SudokuStatus.Duplicate, table.getStatus())

    def testNumberTable違反チェック2(self):
        table: NumberTable = NumberTable()
        table.set_table1(
                [
                    [1, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [1, 0, 0, 0, 0, 0, 0, 0, 0]
                ])

        self.assertEqual(SudokuStatus.Duplicate, table.getStatus())

    def testNumberTable違反チェック3(self):
        table: NumberTable = NumberTable()
        table.set_table1(
                [
                    [1, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 1, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0]
                ])

        self.assertEqual(SudokuStatus.Duplicate, table.getStatus())

    def testNumberTable違反チェック4(self):
        table: NumberTable = NumberTable()
        table.set_table1(
                [
                    [1, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 1, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0]
                ])

        self.assertEqual(SudokuStatus.Continue, table.getStatus())
