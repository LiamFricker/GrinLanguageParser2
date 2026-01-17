from gram.grammar import Grammar
from gram.rule import Rule
from gram.option import Option
from gram.termsym import TerminalSymbol
from gram.varsym import VariableSymbol

from gram.rand import GramRand

from typing import Iterable
import unittest

def lineReturnIterable(testText: str) -> Iterable[str]:
    """Test Double for Grammar Text Parser"""
    for t in testText.split("\n"):
        yield t

def ruleComparison(first: Rule, second: Rule) -> bool:
    """Rules are equal checker """
    if first._variable == second._variable:
        f = first._options
        s = second._options
        for i in range(len(f)):
            if not optionComparison(f[i], s[i]):
                return False
        return True
    return False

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

class TestGramGrammarClass(unittest.TestCase):

    def test_GrammarInitializesCorrectly(self) -> None:
        textText = "{\nBoo\n1 Me\n}"
        G = Grammar(lineReturnIterable(textText))
        R = Rule()
        R.setVariable("Boo")
        R.optionAdd("1 Me")

        self.assertEqual(ruleComparison(G._rules[0], R), True)

    def test_GrammarHandlesMultipleRules(self) -> None:
        textText = "{\nBoo\n1 Me\n}\n{\nBoo\n3 Me\n}"
        G = Grammar(lineReturnIterable(textText))
        R = Rule()
        R.setVariable("Boo")
        R.optionAdd("1 Me")

        R2 = Rule()
        R2.setVariable("Boo")
        R2.optionAdd("3 Me")

        self.assertEqual(ruleComparison(G._rules[0], R) and ruleComparison(G._rules[1], R2), True)

    def test_GrammarIgnoresComments(self) -> None:
        textText = "KADSLKDSKLASD\n{\nBoo\n1 Me\n}\nADSHSDHASDH\n{\nBoo\n1 Me\n}\nSAJFKJASFJFASKJFSA"
        G = Grammar(lineReturnIterable(textText))
        R = Rule()
        R.setVariable("Boo")
        R.optionAdd("1 Me")

        self.assertEqual(ruleComparison(G._rules[0], R) and ruleComparison(G._rules[1], R), True)

    def test_GrammarFindRuleFindsRule(self) -> None:
        textText = "{\nBoo\n1 Me\n}"
        G = Grammar(lineReturnIterable(textText))
        R = Rule()
        R.setVariable("Boo")
        R.optionAdd("1 Me")
        R_found = G.findRule("Boo")

        self.assertEqual(ruleComparison(R_found, R), True)

    def test_GrammarFindRuleFindsRuleWithMultipleRules(self) -> None:
        textText = "{\nBooer\n1 Me\n}\n{\nBoo\n5 Me\n}\n{\nBoop\n3 Me\n}"
        G = Grammar(lineReturnIterable(textText))
        R = Rule()
        R.setVariable("Boo")
        R.optionAdd("5 Me")
        R_found = G.findRule("Boo")

        self.assertEqual(ruleComparison(R_found, R), True)

    def test_GrammarGenerateSentenceGeneratesASentence(self) -> None:
        textText = "{\nBoo\n1 Boo\n}"

        GramRand.setRandom(False)

        G = Grammar(lineReturnIterable(textText))
        sentence = G.generateSentence("Boo")

        self.assertEqual(sentence, "Boo")

    def test_GrammarGenerateSentenceGeneratesARandomSentence(self) -> None:
        textText = "{\nBoo\n1 Boo\n1 Booer\n3 Booest\n}"

        GramRand.setRandom(False)

        G = Grammar(lineReturnIterable(textText))
        sentence = G.generateSentence("Boo")
        sentence += G.generateSentence("Boo")
        sentence += G.generateSentence("Boo")

        self.assertEqual(sentence, "BooBooerBooest")

    def test_GrammarGenerateSentenceGeneratesEmptySentence(self) -> None:
        textText = "{\nBoo\n1\n1\n3\n}"

        GramRand.setRandom(False)

        G = Grammar(lineReturnIterable(textText))
        sentence = G.generateSentence("Boo")
        sentence += G.generateSentence("Boo")
        sentence += G.generateSentence("Boo")

        self.assertEqual(sentence, "")

    def test_GrammarGenerateSentenceHandlesVariables(self) -> None:
        textText = "{\nBooer\n1 [Boop] Me\n}\n{\nBoo\n5 Me [Booer]\n}\n{\nBoop\n3 Boop\n}"
        G = Grammar(lineReturnIterable(textText))

        GramRand.setRandom(False)

        G = Grammar(lineReturnIterable(textText))
        sentence = G.generateSentence("Boo")

        self.assertEqual(sentence, "Me Boop Me")