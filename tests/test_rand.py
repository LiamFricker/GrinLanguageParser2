from gram.rand import GramRand

import unittest
import random

class TestGramGramRand(unittest.TestCase):

    def test_GramRandInitiallyGivesRandomNumbers(self) -> None:
        random.seed(48)
        GramRand.setRandom(True)
        randInt = GramRand.getRandom(100)
        self.assertEqual(randInt, 70)

    def test_GramRandGivesHardCodedNumbers(self) -> None:
        GramRand.setRandom(False)
        randInt = GramRand.getRandom(100)
        self.assertEqual(randInt, 0)

    def test_GramRandGivesMultipleHardCodedNumbers(self) -> None:
        GramRand.setRandom(False)
        randInt = GramRand.getRandom(100)
        randInt += GramRand.getRandom(100)
        randInt += GramRand.getRandom(100)
        self.assertEqual(randInt, 3)
