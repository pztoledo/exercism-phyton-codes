"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""

EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 10


def bake_time_remaining(elapsed_bake_time):
    """Calculate the bake time remaining.

    Take the number of minutes the lasagna has been in the oven and
    return how many minutes it still needs to bake, based on
    `EXPECTED_BAKE_TIME`.

    :param elapsed_bake_time: int - baking time already elapsed, in minutes.
    :return: int - remaining bake time in minutes.
    """

    return EXPECTED_BAKE_TIME - elapsed_bake_time


def preparation_time_in_minutes(number_of_layers):
    """Calculate the preparation time in minutes.

    Multiply the number of layers by the preparation time per layer
    (2 minutes) and return the result.

    :param number_of_layers: int - number of layers to be added.
    :return: int - total preparation time in minutes.
    """

    return number_of_layers * 2


def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the total elapsed cooking time.

    Add the preparation time (2 minutes per layer) to the time the
    lasagna has already spent baking.

    :param number_of_layers: int - number of layers in the lasagna.
    :param elapsed_bake_time: int - minutes the lasagna has been baking.
    :return: int - total minutes spent preparing and baking.
    """

    return (number_of_layers * 2) + elapsed_bake_time
