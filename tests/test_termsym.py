from gram.termsym import TerminalSymbol

import unittest

class TestGramTermClass(unittest.TestCase):

    def test_TerminalSymbolInitializesCorrectly(self) -> None:
        T = TerminalSymbol("Boo")
        self.assertEqual(T._term, "Boo")

    def test_TerminalSymbolGetSentenceFragmentReturnsTerms(self) -> None:
        T = TerminalSymbol("Boo")
        fragment = next(T.getSentenceFragment())
        self.assertEqual(fragment, "Boo")
