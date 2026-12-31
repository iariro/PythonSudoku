import unittest
import os
import sys 
sys.path.append(os.pardir)
from NumberTable import NumberTable
from NumberTableFromString import NumberTableFromString
from Horizontal2PuttablePointNumberCollection import Horizontal2PuttablePointNumberCollection
from TwoPuttableExcludePointNumberCollection import TwoPuttableExcludePointNumberCollection

class Horizontal2PuttablePointNumberCollectionTest(unittest.TestCase):
    def testConstructor(self):
        table: NumberTable = NumberTableFromString(
                [
                    "5  |   |   ",
                    "   |  4|   ",
                    "   |5  |   ",

                    " 2 |   |   ",
                    "  5|   |4  ",
                    "1  |  7| 3 ",

                    "   |4  |2  ",
                    "   |2  |5  ",
                    "24 |  5|   "
                ])

        numberAndPointsCollection: Horizontal2PuttablePointNumberCollection = Horizontal2PuttablePointNumberCollection(table)

        for i in range(len(numberAndPointsCollection.number_points_list)):
            print(numberAndPointsCollection.number_points_list[i])

        answer: PointNumberCollectionAndMessage = TwoPuttableExcludePointNumberCollection(numberAndPointsCollection.number_points_list, numberAndPointsCollection.number_points_list)

        self.assertEqual(1, answer.count())

        for point, value in answer.pointNumberCollection.items():
            self.assertEqual(2, point.x)
            self.assertEqual(5, point.y)
            self.assertEqual(4, value)
