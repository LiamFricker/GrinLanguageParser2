from gram.rule import Rule
from gram.option import Option
from gram.termsym import TerminalSymbol
from gram.varsym import VariableSymbol

from gram.rand import GramRand

import unittest

def optionComparison(first: Option, second: Option) -> bool:
    """Options are equal checker """
    if first._weight == second._weight:
        f = first._symbols
        s = second._symbols
        for i in range(len(f)):
            if type(f[i]) is TerminalSymbol:
                if not termsymComparison(f[i], s[i]):
                    return False
            else:
                if not varsymComparison(f[i], s[i]):
                    return False
        return True
    return False

def termsymComparison(first: TerminalSymbol, second: TerminalSymbol) -> bool:
    """TerminalSymbols are equal checker"""
    return first._term == second._term

def varsymComparison(first: VariableSymbol, second: VariableSymbol) -> bool:
    """VariableSymbols are equal checker"""
    return first.getVar() == second.getVar()

class TestGramRuleClass(unittest.TestCase):

    def test_RuleInitializesCorrectly(self) -> None:
        R = Rule()
        self.assertEqual((R._variable, R._options, R._weightMax), ("", [], 0))

    def test_RuleSetVariableWorks(self) -> None:
        R = Rule()
        R.setVariable("Boo")

        self.assertEqual(R._variable, "Boo")

    def test_RuleOptionAddsWeightCorrectly(self) -> None:
        R = Rule()

        R.optionAdd("1 Me")
        R.optionAdd("1 Me")
        R.optionAdd("3 Me")
        R.optionAdd("1 Me")

        self.assertEqual(R._weightMax, 6)

    def test_RuleOptionAddsOptionCorrectly(self) -> None:
        R = Rule()

        R.optionAdd("1 Me")
        O = Option(1, "Me")
        self.assertEqual(optionComparison(R._options[0], O), True)

    def test_RuleOptionAddsMultipleOptionsCorrectly(self) -> None:
        R = Rule()

        R.optionAdd("1 Me")
        R.optionAdd("3 Me")
        O = Option(1, "Me")
        O2 = Option(3, "Me")
        self.assertEqual(optionComparison(R._options[0], O) and optionComparison(R._options[1], O2), True)

    def test_RuleOptionAddsEmptyOptionCorrectly(self) -> None:
        R = Rule()

        R.optionAdd("1")
        O = Option(1, "")
        self.assertEqual(optionComparison(R._options[0], O), True)

    def test_RuleOptionAddsEmptyOptionWithASpaceCorrectly(self) -> None:
        R = Rule()

        R.optionAdd("1 ")
        O = Option(1, " ")
        self.assertEqual(optionComparison(R._options[0], O), True)

    def test_RuleOptionAddsOptionWithMultipleSymbolsCorrectly(self) -> None:
        R = Rule()

        R.optionAdd("1 Me Me Me")
        O = Option(1, "Me Me Me")
        self.assertEqual(optionComparison(R._options[0], O), True)

    def test_RuleGetVarWorks(self) -> None:
        R = Rule()
        R.setVariable("Boo")
        self.assertEqual(R.getVariable(), "Boo")

    def test_RuleSelectRandomWeightedOptionReturnsDesiredOption(self) -> None:
        R = Rule()
        R.optionAdd("1 Boo Boo Boo")
        GramRand.setRandom(False)
        Orand = R.selectRandomWeightedOption()

        O = Option(1, "Boo Boo Boo")
        self.assertEqual(optionComparison(Orand, O), True)

    def test_RuleSelectRandomWeightedOptionReturnsDesiredOptionWithMultiple(self) -> None:
        R = Rule()
        R.optionAdd("1 Boo Me Boo")
        R.optionAdd("1 Me Boo Boo")
        R.optionAdd("1 Boo Boo Boo")
        GramRand.setRandom(False)
        GramRand.getRandom(10)
        GramRand.getRandom(10)
        Orand = R.selectRandomWeightedOption()

        O = Option(1, "Boo Boo Boo")
        self.assertEqual(optionComparison(Orand, O), True)

    def test_RuleSelectRandomWeightedOptionReturnsDesiredOptionWithVaryingWeights(self) -> None:
        R = Rule()
        R.optionAdd("1 Boo Me Boo")
        R.optionAdd("10 Boo Boo Boo")
        R.optionAdd("3 Me Boo Boo")
        GramRand.setRandom(False)
        GramRand.getRandom(10)
        GramRand.getRandom(10)
        Orand = R.selectRandomWeightedOption()

        O = Option(10, "Boo Boo Boo")
        self.assertEqual(optionComparison(Orand, O), True)

    def test_RuleOptionGeneratesCorrectly(self) -> None:
        R = Rule()

        GramRand.setRandom(False)
        GramRand.getRandom(10)

        R.optionAdd("1 [Boo] Boo")
        R.optionAdd("1 Boo [Boo]")
        R.optionAdd("3 Boo Boo")
        R.optionAdd("1 [Boo] [Boo]")
        sentence = ""
        for s in R.generateSentenceFragments():
            sentence += s
        self.assertEqual(sentence, "Boo Boo")