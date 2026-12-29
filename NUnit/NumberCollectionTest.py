import unittest
import os
import sys 
sys.path.append(os.pardir)
from NumberCollection import NumberCollection

class NumberCollectionTest(unittest.TestCase):
    def testAdd(self):
        numberCollection: NumberCollection = NumberCollection()

        numberCollection.Add(1)
        numberCollection.Add(2)
        numberCollection.Add(3)

        self.assertEqual(1, numberCollection.number_list[0])
        self.assertEqual(2, numberCollection.number_list[1])
        self.assertEqual(3, numberCollection.number_list[2])

    def testAdd重複チェック(self):
        numberCollection: NumberCollection = NumberCollection()

        numberCollection.Add(1)
        numberCollection.Add(2)
        numberCollection.Add(3)
        numberCollection.Add(3)

        self.assertEqual(1, numberCollection.number_list[0])
        self.assertEqual(2, numberCollection.number_list[1])
        self.assertEqual(3, numberCollection.number_list[2])

    def testマイナス１(self):
        numberCollection1: NumberCollection = NumberCollection()
        numberCollection2: NumberCollection = NumberCollection()

        numberCollection1.Add(1)
        numberCollection1.Add(2)
        numberCollection1.Add(3)
        numberCollection1.Add(4)

        numberCollection2.Add(3)
        numberCollection2.Add(1)

        numberCollection3: NumberCollection = numberCollection1.minus(numberCollection2)

        self.assertEqual(2, len(numberCollection3.number_list))
        self.assertEqual(2, numberCollection3.number_list[0])
        self.assertEqual(4, numberCollection3.number_list[1])

    def testマイナス２(self):
        numberCollection1: NumberCollection = NumberCollection()
        numberCollection2: NumberCollection = NumberCollection()

        numberCollection1.Add(1)
        numberCollection1.Add(2)
        numberCollection1.Add(3)
        numberCollection1.Add(4)

        numberCollection2.Add(5)
        numberCollection2.Add(3)
        numberCollection2.Add(1)

        numberCollection3: NumberCollection = numberCollection1.minus(numberCollection2)

        self.assertEqual(2, len(numberCollection3.number_list))
        self.assertEqual(2, numberCollection3.number_list[0])
        self.assertEqual(4, numberCollection3.number_list[1])

    def testマイナス３(self):
        numberCollection1: NumberCollection = NumberCollection()
        numberCollection2: NumberCollection = NumberCollection()

        numberCollection1.Add(1)
        numberCollection1.Add(2)
        numberCollection1.Add(3)
        numberCollection1.Add(1)

        numberCollection2.Add(5)
        numberCollection2.Add(3)
        numberCollection2.Add(1)

        numberCollection3: NumberCollection = numberCollection1.minus(numberCollection2)

        self.assertEqual(2, numberCollection3.number_list[0])

    def testEqualsAll1(self):
        numberCollection1: NumberCollection = NumberCollection()
        numberCollection2: NumberCollection = NumberCollection()

        numberCollection1.Add(1)
        numberCollection1.Add(3)
        numberCollection1.Add(5)

        numberCollection2.Add(1)
        numberCollection2.Add(3)
        numberCollection2.Add(5)

        self.assertTrue(numberCollection1.EqualsAll(numberCollection2))

    def testEqualsAll2(self):
        numberCollection1: NumberCollection = NumberCollection()
        numberCollection2: NumberCollection = NumberCollection()

        numberCollection1.Add(1)
        numberCollection1.Add(3)
        numberCollection1.Add(5)

        numberCollection2.Add(1)
        numberCollection2.Add(3)
        numberCollection2.Add(5)
        numberCollection2.Add(6)

        self.assertFalse(numberCollection1.EqualsAll(numberCollection2))

    def testDuplicate1(self):
        numberCollection: NumberCollection = NumberCollection()

        numberCollection.Add(1)
        numberCollection.Add(2)
        numberCollection.Add(3)
        numberCollection.Add(3)

        self.assertFalse(numberCollection.isUnique())

    def testDuplicate2(self):
        numberCollection: NumberCollection = NumberCollection()

        numberCollection.Add(1)
        numberCollection.Add(2)
        numberCollection.Add(3)

        self.assertTrue(numberCollection.isUnique())
