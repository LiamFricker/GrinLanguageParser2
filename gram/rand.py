import random

class GramRand:
    """Class used to represent the random functions needed for the grammar.txt"""
    _randBool = True
    _count = -1

    @staticmethod
    def setRandom(rand_type = True):
        """Method used to turn off randomness and generate a count instead."""
        GramRand._randBool = rand_type
        GramRand._count = -1

    @staticmethod
    def getRandom(rand_max:int) -> int:
        """Returns a random number or a count of each time this method has been used minus one"""
        if GramRand._randBool:
            return random.randint(0, rand_max-1)
        else:
            #This might be better if I used a seeded random.
            GramRand._count += 1
            return GramRand._count % rand_max