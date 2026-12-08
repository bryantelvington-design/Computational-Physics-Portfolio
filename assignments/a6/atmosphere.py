import numpy as np

def air_properties(h):
    '''
    Takes the altitude in meters as input:  h
    Returns a tuple consisting of the following 3 atmospheric properties:
        Temperature in Celsius
        Pressure in Pascals
        Density in kg/m**3
    Equations are taken from:
        https://www.grc.nasa.gov/WWW/K-12/airplane/atmosmet.html
    '''
    if h > 25000:
        # Upper Stratosphere
        T_Celsius = -131.21 + 0.00299 * h
        T_Kelvin = T_Celsius + 273.1
        p = 2.488 * (T_Kelvin / 216.6)**(-11.388)
    elif 11000 < h <= 25000:
        # Lower Stratosphere
        T_Celsius = -56.46
        T_Kelvin = T_Celsius + 273.1
        p = 22.65 * np.exp(1.73 - 0.000157 * h)
    else:
        # Troposphere
        h = max(0, h) #Negative heights make no sense in this model, keep that in mind when analyzing results
        T_Celsius = 15.04 - 0.00649 * h
        T_Kelvin = T_Celsius + 273.1
        p = 101.29 * (T_Kelvin / 288.08)**(5.256)
    
    density = p / (0.2869 * T_Kelvin)
    
    return T_Celsius, p, density
