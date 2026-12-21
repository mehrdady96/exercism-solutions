EXPECTED_BAKE_TIME = 40

def bake_time_remaining(time):
    """Remaning time of baking 
    Parameters:

        EXPECTED_BAKE_TIME (constant)= 40 : Fixed amount of minutes for cooking
        time (int) : Amount of time passed

    Returns:
        int: The remaining of time left

    Subtracks the time passed from baking time and finds the remaining time
        
    """
    remaining = EXPECTED_BAKE_TIME - time
    return remaining

def preparation_time_in_minutes(number_of_layers):
    """ Preparation time based on layers
    Parameters:
       number_of_layers (int): number of lasagna layers

    Returns:
        prep_time (int): number of layers multiplied by 2

    Adds 2 minutes to prepraration time by every layer

    """
    prep_time = number_of_layers * 2
    return prep_time

def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the elapsed cooking time.
    
    Parameters:
        number_of_layers (int): The number of layers in the lasagna.
        elapsed_bake_time (int): Time the lasagna has been baking in the oven.
    
    Returns:
        int: The total time elapsed (in minutes) preparing and baking.

    This function takes two integers representing the number of lasagna 
    layers and the time already spent baking the lasagna. It calculates 
    the total elapsed minutes spent cooking (preparing + baking).
    
    """
    prep_time = preparation_time_in_minutes(number_of_layers)
    return prep_time + elapsed_bake_time