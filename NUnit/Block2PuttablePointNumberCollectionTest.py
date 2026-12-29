import unittest
import os
import sys 
sys.path.append(os.pardir)
from Block2PuttablePointNumberCollection import Block2PuttablePointNumberCollection
from NumberTable import NumberTable
from NumberTableFromString import NumberTableFromString

class Block2PuttablePointNumberCollectionTest(unittest.TestCase):
    def testConstructor(self):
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

        numberAndPointsCollection: list[NumberAndPoints] = Block2PuttablePointNumberCollection(table)

        self.assertEqual(3, len(numberAndPointsCollection.numberAndPointsList))

        self.assertEqual(2, numberAndPointsCollection.numberAndPointsList[0].number)
        self.assertEqual(2, numberAndPointsCollection.numberAndPointsList[0].count())
        self.assertEqual(3, numberAndPointsCollection.numberAndPointsList[0].get(0).x)
        self.assertEqual(6, numberAndPointsCollection.numberAndPointsList[0].get(0).y)
        self.assertEqual(4, numberAndPointsCollection.numberAndPointsList[0].get(1).x)
        self.assertEqual(6, numberAndPointsCollection.numberAndPointsList[0].get(1).y)

        self.assertEqual(4, numberAndPointsCollection.numberAndPointsList[1].number)
        self.assertEqual(2, numberAndPointsCollection.numberAndPointsList[1].count())
        self.assertEqual(3, numberAndPointsCollection.numberAndPointsList[1].get(0).x)
        self.assertEqual(6, numberAndPointsCollection.numberAndPointsList[1].get(0).y)
        self.assertEqual(4, numberAndPointsCollection.numberAndPointsList[1].get(1).x)
        self.assertEqual(6, numberAndPointsCollection.numberAndPointsList[1].get(1).y)

        self.assertEqual(6, numberAndPointsCollection.numberAndPointsList[2].number)
        self.assertEqual(2, numberAndPointsCollection.numberAndPointsList[2].count())
        self.assertEqual(3, numberAndPointsCollection.numberAndPointsList[2].get(0).x)
        self.assertEqual(6, numberAndPointsCollection.numberAndPointsList[2].get(0).y)
        self.assertEqual(3, numberAndPointsCollection.numberAndPointsList[2].get(1).x)
        self.assertEqual(7, numberAndPointsCollection.numberAndPointsList[2].get(1).y)
