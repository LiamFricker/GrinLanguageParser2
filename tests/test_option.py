from gram.option import Option
from gram.termsym import TerminalSymbol
from gram.varsym import VariableSymbol

import unittest

def termsymComparison(first: TerminalSymbol, second: TerminalSymbol) -> bool:
    """TerminalSymbols are equal checker"""
    return first._term == second._term

def varsymComparison(first: VariableSymbol, second: VariableSymbol) -> bool:
    """VariableSymbols are equal checker"""
    return first.getVar() == second.getVar()

class TestGramOptionClass(unittest.TestCase):

    def test_OptionInitializesCorrectlyWithTerm(self) -> None:
        O = Option(1, "Boo")
        T = TerminalSymbol("Boo")
        self.assertEqual(termsymComparison(O._symbols[0], T) and O._weight == 1, True)

    def test_OptionInitializesCorrectlyWithVar(self) -> None:
        O = Option(1, "[Boo]")
        V = VariableSymbol("Boo")
        self.assertEqual(varsymComparison(O._symbols[0], V) and O._weight == 1, True)

    def test_OptionInitializesCorrectlyWithNothing(self) -> None:
        O = Option(3, "")
        self.assertEqual((O._symbols,O._weight), ([], 3))

    def test_OptionInitializesCorrectlyWithNothingButSpaces(self) -> None:
        O = Option(3, "       ")
        self.assertEqual((O._symbols,O._weight), ([], 3))

    def test_OptionInitializesCorrectlyWithTermAndVarAndTermAndVar(self) -> None:
        O = Option(5, "Boo [Boo] Boo [Boo]")

        T = TerminalSymbol("Boo")
        V = VariableSymbol("Boo")
        T1 = TerminalSymbol("Boo")
        V1 = VariableSymbol("Boo")
        TV = termsymComparison(O._symbols[0], T) and varsymComparison(O._symbols[1], V)
        T1V1 = termsymComparison(O._symbols[2], T1) and varsymComparison(O._symbols[3], V1)
        self.assertEqual(TV and T1V1 and O._weight == 5, True)

    def test_OptionInitializesCorrectlyWithSpacesBreakingSymbols(self) -> None:
        O = Option(3, " Terms    Terms  ")
        T = TerminalSymbol("Terms")
        T1 = TerminalSymbol("Terms")
        TT1 = termsymComparison(O._symbols[0], T) and termsymComparison(O._symbols[1], T1)
        self.assertEqual((TT1, O._weight), (True, 3))

    def test_OptionGetWeightReturnsWeight(self) -> None:
        O = Option(3, " Terms    Terms  ")
        self.assertEqual(O.getWeight(), 3)

    def test_OptionGenerateOptionsReturnsFragments(self) -> None:
        O = Option(5, "Boo [Boo] Boo [Boo]")
        sentence = ""
        for s in O.generateSentenceFragments():
            sentence += s
        self.assertEqual(sentence, "Boo BooBoo Boo")