class TerminalSymbol:
    """Represents a terminal symbol. It stores a string for its terminal symbol"""
    def __init__(self, term: str):
        """Initializes the terminal symbol with a string to represent the terminal symbol"""
        self._term = term

    def getSentenceFragment(self):
        """Yields the terminal symbol when called"""
        yield self._term