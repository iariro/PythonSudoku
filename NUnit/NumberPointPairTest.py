import unittest
import os
import sys 
sys.path.append(os.pardir)
from NumberAndPoints import NumberAndPoints
from NumberPointPair import NumberPointPair
from Point import Point

class NumberPointPairTest(unittest.TestCase):
    def testIsAnyDuplicate(self):
        numberAndPoints1: NumberAndPoints = NumberAndPoints(1)
        numberAndPoints1.Add(Point(1, 1))
        numberAndPoints1.Add(Point(1, 2))

        numberAndPoints2: NumberAndPoints = NumberAndPoints(2)
        numberAndPoints2.Add(Point(1, 1))
        numberAndPoints2.Add(Point(1, 2))

        numberPointPair: NumberPointPair = NumberPointPair(numberAndPoints1, numberAndPoints2)

        self.assertTrue(numberPointPair.IsDiffNumAndPointIsSame(3, Point(1, 1)))
        self.assertTrue(numberPointPair.IsDiffNumAndPointIsSame(3, Point(1, 2)))
        self.assertFalse(numberPointPair.IsDiffNumAndPointIsSame(3, Point(1, 3)))
