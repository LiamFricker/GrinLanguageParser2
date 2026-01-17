from gram.varsym import VariableSymbol

import unittest

class TestGramVarClass(unittest.TestCase):

    def test_VariableSymbolInitializesCorrectly(self) -> None:
        V = VariableSymbol("Boo")
        self.assertEqual(V._var, "Boo")

    def test_VariableSymbolGetVarReturnsVar(self) -> None:
        V = VariableSymbol("Boo")
        self.assertEqual(V.getVar(), "Boo")

    def test_VariableSymbolGetSentenceFragment(self) -> None:
        V = VariableSymbol("Boo")
        self.assertEqual(next(V.getSentenceFragment()), " Boo")