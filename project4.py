# project4.py
#
# ICS 33 Winter 2025
# Project 4: Still Looking for Something

from typing import Iterable
from gram.grammar import Grammar

from pathlib import Path

def _read_input_file_path() -> Path:
    """Reads the input file path from the standard input"""
    return Path(input())

def _readLines(input_path:str) -> Iterable[str]:
    """
        This method properly parses the lines of a grammar file into
        a sequence of lines that the Grammar Class can read.
    """
    with open(input_path, 'r', encoding = 'utf-8') as the_file:
        line = the_file.readline()
        while line != "":
            if line != '\n':
                if "\n" in line[-1:]:
                    yield line[:-1]
                else:
                    yield line
            line = the_file.readline()

def main() -> None:
    """This is the main method. In this method, the input path is read from method,
       the file is then parsed into lines to be fed into a Grammer Object. The Grammer
       Object will then compose a set of rules. From there the program will ask for
       a number of sentences to output as well as a starting variable for the Grammar
       object to begin generating sentences on. The program will then generate a sentence
       according to the user's and the grammar file's specifications.
    """
    inputFile = _read_input_file_path()
    GrammarObject = Grammar(_readLines(inputFile))
    sentenceCount = int(input())
    startVariable = input()
    for i in range(sentenceCount):
        print(GrammarObject.generateSentence(startVariable))


if __name__ == '__main__':
    main()
