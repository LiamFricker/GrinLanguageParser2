class VariableSymbol:
    """Represents a variable symbol. It stores a string for its variable name"""
    def __init__(self, var:str):
        """Initializes the variable symbol with a string to represent the variable"""
        self._var = var
    def getVar(self):
        """Returns variable name"""
        return self._var
    def getSentenceFragment(self):
        """Since a symbol cannot contain a 'space', it is used as a delimiter to represent
         a variable vs a terminator. The generator yields a variable with a space delimiter. """
        yield " " + self.getVar()