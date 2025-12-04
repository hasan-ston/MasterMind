import random


def new_code(filename, duplicates, n):
    """
    Creates a random list of n color words from a file.
    Parameters:
    filename (str): The name of the file containing colors
    duplicates (bool): If it is true, allows duplicate colors in the code, otherwise all colors must be unique
    n (int): Number of colors to include

    Returns:
    list: A list of n randomly selected colors (strings )or False if the operation can't be executed
    """

    file = open(filename, 'r')
    colors = []
    for line in file:
        colors.append()

    file.close()

    if not duplicates and n > len(colors):
        return False

    # Edge case
    if len(colors) == 0 or n <= 0:
        return False

    code = []
    if duplicates:
        # Can pick any color from the original list
        for i in range(n):
            color = random.choice(colors)
            code.append(color)
    else:
    # Pick from remaining colors without duplicates
        available_colors = [] # Creating a list that's a copy of the colors file and removing colors as we go.
        for color in colors:
            available_colors.append(color)

        for i in range(n):
            if len(available_colors) == 0:
                return False
            color = random.choice(available_colors)
            code.append(color)
            available_colors.remove(color)

    return code


def score_red(code, guess):
    """
    Scores the number of pegs that are the correct color in the correct position.

    Parameters:
    code (list): The secret code which is a list of color strings
    guess (list): The player's guess as a list of color strings

    Returns:
    list with 2 values:
        - The number of correct colors in the correct positions or -1 if lists have different lengths
        - A list of booleans indicating which positions are correct matches
    """
    if len(code) != len(guess):
        return -1, []

    correct_count = 0
    correct_positions = [] # to return list of booleans

    for i in range(len(code)):
        if code[i] == guess[i]:
            correct_count += 1
            correct_positions.append(True)
        else:
            correct_positions.append(False)

    return correct_count, correct_positions


def score_white(code, guess, redlist):
    """
    Scores the number of pegs that are the correct color but in the wrong position.

    Parameters:
    code (list): The secret code which is a list of color strings
    guess (list): The player's guess as a list of color strings
    redlist (list): A list of booleans indicating which positions have exact matches (from score_red)

    Returns:
    int: The number of correct colors in wrong positions, (i.e white pegs) or '-1' if lists have different lengths

    """
    if len(code) != len(guess) or len(code) != len(redlist):
        return -1

    code_unmatched = []
    guess_unmatched = []

    for i in range(len(code)):
        if not redlist[i]: # Meaning if redlist has true,false, then not redlist is false,true, so it will ignore false(which is actually the correct one)
            code_unmatched.append(code[i])
            guess_unmatched.append(guess[i])

    white_count = 0
    code_temp = [] # creating copy of the list inside code_unmatched
    # here we're checking for each color does it exist in the code, if yes, count it as a white peg and then remove it from this list that we are checking(to avoid counting twice.)
    for color in code_unmatched:
        code_temp.append(color)
    for color in guess_unmatched:
        if color in code_temp:
            white_count += 1
            code_temp.remove(color)

    return white_count

