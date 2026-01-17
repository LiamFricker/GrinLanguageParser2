from typing import Iterable
from gram.option import Option
from gram.rand import GramRand

class Rule:
    """Represents a rule block that ids itself based on its stored variable name and
       stores a list of options to randomly generate on command.
    """
    def __init__(self):
        """Initializes the rule. All values are set to base values."""
        self._variable = ""
        self._options = []
        self._weightMax = 0

    def getVariable(self) -> str:
        """Returns the rule variable"""
        return self._variable

    def setVariable(self, var:str) -> None:
        """Sets the rule variable"""
        self._variable = var

    def optionAdd(self, option:str) -> None:
        """Takes in a str representing an option and splits it along
           its weight and sequence of symbols.
        """
        try:
            split = option.index(" ", 1)
            tempWeight = int(option[0:split+1])
            self._options.append(Option(tempWeight, option[split+1:]))
            self._weightMax += tempWeight
        except ValueError:
            #If Index cannot find a space, the whole line must be the weight.
            tempWeight = int(option[0:])
            self._options.append(Option(tempWeight, ""))
            self._weightMax += tempWeight

    def selectRandomWeightedOption(self) -> Option:
        """Returns the index of the option that was selected randomly
           by weight."""
        randInt = GramRand.getRandom(self._weightMax)
        i = 0
        for o in self._options:
            i += o.getWeight()
            if randInt < i:
                return o

    def generateSentenceFragments(self) -> Iterable[str]:
        """Yields a sequence of sentence fragments from a random option"""
        for sf in self.selectRandomWeightedOption().generateSentenceFragments():
            yield sf


