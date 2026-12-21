"""
This module simplifies the pac man game for undranstanding bool function in python
"""
def eat_ghost(power_pellet, touching_ghost):
    """if Pac-Man is able to eat a ghost

    Parameters:
        power_pellet (bool): Pac-Man has a power pellet active
        ghost_touching (bool): Pac-Man is touching a ghost

    Return:
        Pac-Man is able to eat a ghost

    """

    return power_pellet and touching_ghost


def score(power_pellet, dot):
    """ if Pac-Man is scoring

    Parameters :
        power_pellet (bool): Pac-Man has a power pellet active
        dot (bool): Pac-Man is touching a dot

    Return :
        if Pac-Man is touching a power pellet or a dot

    """

    return power_pellet or dot


def lose(power_pellet, touching_ghost):
    """if Pac-Man is able to eat a ghost
    
        Parameters:
            power_pellet (bool): Pac-Man has a power pellet active
            ghost_touching (bool): Pac-Man is touching a ghost
    
        Return:
            Pac-Man is touching a ghost and does not have a power pellet active
    
        """

    return not(power_pellet) and touching_ghost


def win(dot, power_pellet, touching_ghost):
    """if Pac-Man is able to eat a ghost

    Parameters:
        power_pellet (bool): Pac-Man has a power pellet active
        ghost_touching (bool): Pac-Man is touching a ghost

    Return:
        Pac-Man is able to eat a ghost
    """
    return dot and (power_pellet or not touching_ghost)
