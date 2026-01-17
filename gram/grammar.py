from typing import Iterable
from gram.rule import Rule

from typing import Iterable

class Grammar:
    """Represents a Grammar File. Stores a collection of rules that form the file
       Can generate a random sentence adhering to the grammatical rules specified
       in the file.
    """
    def __init__(self, lines: Iterable[str]):
        """Initializes the rules to empty then parses the lines of the file to
           fill in the rest of the rules.
        """
        self._rules = []
        self._parseLines(lines)

    def _parseLines(self, lines: Iterable[str]):
        """Takes in a sequence of lines representing a grammar.txt file and parses
           the rules out of them.
         """
        ruleRead = 0
        tempRule = Rule()
        for line in lines:
            if ruleRead:
                if line == "}":
                    self._rules.append(tempRule)
                    ruleRead = 0
                elif ruleRead != 1:
                    tempRule.optionAdd(line)
                else:
                    tempRule.setVariable(line)
                    ruleRead += 1
            else:
                if line == "{":
                    tempRule = Rule()
                    ruleRead = 1


    def findRule(self, varName:str)-> Rule:
        """Finds a rule within the rules stored in this grammar.txt object"""
        for r in self._rules:
            if r.getVariable() == varName:
                return r

    def generateSentence(self, ruleName:str):
        """Generates a sentence from the input rule and the rules specified in
           this object's list of rules parsed from a grammar.txt file.
        """
        sentence = []
        for sf in self.findRule(ruleName).generateSentenceFragments():
            if sf[0] == " ":
                sentence.append(self.generateSentence(sf[1:]))
            else:
                sentence.append(sf)
        return " ".join(sentence)
