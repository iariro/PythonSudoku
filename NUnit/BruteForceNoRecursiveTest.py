import unittest
import os
import sys
sys.path.append(os.pardir)
from BruteForceNoRecursive import BruteForceNoRecursive

class BruteForceNoRecursiveTest(unittest.TestCase):
    def dump(self, table: list[list[int]]):
        for i in range(9):
            for j in range(9):
                if (table[i][j] > 0):
                    print(table[i][j], end='')
                else:
                    print(' ', end='')
            print()
        print()

    def test1(self):
        table: list[list[int]] = [
            [ 0, 0, 0, 0, 8, 0, 0, 9, 0 ],
            [ 0, 0, 2, 0, 0, 4, 1, 0, 0 ],
            [ 0, 7, 0, 5, 0, 0, 0, 0, 8 ],

            [ 0, 2, 0, 9, 0, 0, 0, 0, 7 ],
            [ 0, 0, 5, 0, 0, 0, 4, 0, 0 ],
            [ 1, 0, 0, 0, 0, 7, 0, 3, 0 ],

            [ 3, 0, 0, 0, 0, 6, 0, 8, 0 ],
            [ 0, 0, 9, 2, 0, 0, 5, 0, 0 ],
            [ 0, 4, 0, 0, 1, 0, 0, 0, 0 ]
        ]

        self.dump(table)
        table2: list[list[int]] = BruteForceNoRecursive().Resolve(table)
        self.dump(table2)
