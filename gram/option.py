from typing import Iterable

from gram.termsym import TerminalSymbol
from gram.varsym import VariableSymbol

class Option:
    """Represents an option which stores a weight as well as a sequence of symbols"""
    def __init__(self, weight:int, symbols:str):
        """Initializes the weight and calls _parseSymbols to initialize the symbols"""
        self._weight = weight
        self._symbols = self._parseSymbols(symbols)

    def getWeight(self) -> int:
        """returns the weight"""
        return self._weight

    def _parseSymbols(self, symbols) -> (list[TerminalSymbol | VariableSymbol]):
        """Takes in a string and returns a list of symbols"""
        symList = []
        symbols = symbols.split(" ")
        for s in symbols:
            # Check if empty
            if s:
                if s[0] == "[" and s[-1] == "]":
                    symList.append(VariableSymbol(s[1:-1]))
                else:
                    symList.append(TerminalSymbol(s))

        return symList

    def generateSentenceFragments(self) -> Iterable[str]:
        """Yields a sequence of terminal symbols and variables."""
        for s in self._symbols:
            yield next(s.getSentenceFragment())