import unittest
import os
import sys 
sys.path.append(os.pardir)
from Block2PuttablePointNumberCollection import Block2PuttablePointNumberCollection
from Horizontal2PuttablePointNumberCollection import Horizontal2PuttablePointNumberCollection
from NumberTable import NumberTable
from NumberAndPoints import NumberAndPoints
from NumberTableFromString import NumberTableFromString
from TwoPuttableExcludePointNumberCollection import TwoPuttableExcludePointNumberCollection

class TowPuttableExcludePointNumberCollectionTest(unittest.TestCase):
    def testConstructor1(self):
        # 朝日新聞2008/06/07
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

        numberAndPointsCollection: Block2PuttablePointNumberCollection = Block2PuttablePointNumberCollection(table)

        self.assertEqual(3, len(numberAndPointsCollection.number_points_list))
        self.assertEqual(2, numberAndPointsCollection.number_points_list[0].number)
        self.assertEqual(2, numberAndPointsCollection.number_points_list[0].count())
        self.assertEqual(3, numberAndPointsCollection.number_points_list[0].get(0).x)
        self.assertEqual(6, numberAndPointsCollection.number_points_list[0].get(0).y)
        self.assertEqual(4, numberAndPointsCollection.number_points_list[0].get(1).x)
        self.assertEqual(6, numberAndPointsCollection.number_points_list[0].get(1).y)

        self.assertEqual(4, numberAndPointsCollection.number_points_list[1].number)
        self.assertEqual(2, numberAndPointsCollection.number_points_list[1].count())
        self.assertEqual(3, numberAndPointsCollection.number_points_list[1].get(0).x)
        self.assertEqual(6, numberAndPointsCollection.number_points_list[1].get(0).y)
        self.assertEqual(4, numberAndPointsCollection.number_points_list[1].get(1).x)
        self.assertEqual(6, numberAndPointsCollection.number_points_list[1].get(1).y)

        self.assertEqual(6, numberAndPointsCollection.number_points_list[2].number)
        self.assertEqual(2, numberAndPointsCollection.number_points_list[2].count())
        self.assertEqual(3, numberAndPointsCollection.number_points_list[2].get(0).x)
        self.assertEqual(6, numberAndPointsCollection.number_points_list[2].get(0).y)
        self.assertEqual(3, numberAndPointsCollection.number_points_list[2].get(1).x)
        self.assertEqual(7, numberAndPointsCollection.number_points_list[2].get(1).y)

        answer: TwoPuttableExcludePointNumberCollection = TwoPuttableExcludePointNumberCollection(numberAndPointsCollection.number_points_list, numberAndPointsCollection.number_points_list)
        self.assertEqual(1, answer.count())
        for point, value in answer.pointNumberCollection.items():
            self.assertEqual(3, point.x)
            self.assertEqual(7, point.y)
            self.assertEqual(6, value)

    def testConstructor2(self):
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

        for numberAndPoints in numberAndPointsCollection.number_points_list:
            pass#print(80, numberAndPoints)

        answer: TwoPuttableExcludePointNumberCollection = TwoPuttableExcludePointNumberCollection(numberAndPointsCollection.number_points_list, numberAndPointsCollection.number_points_list)

        self.assertEqual(1, answer.count())

        for point, value in answer.pointNumberCollection.items():
            self.assertEqual(2, point.x)
            self.assertEqual(5, point.y)
            self.assertEqual(4, value)
