import numpy as np

#Parameters
u0 = 1.257*10**-6   #Tesla m**2/A
I = 1.5             #Amps
L = 0.10            #meters (10cm)
a = 0.03            #meters (3 cm)

x_a = -L/2
x_b = L/2

# Array with the different number of steps (n)
steps = [1, 5, 10, 50, 100, 500, 1000, 5000]

  # This for loop allows us to iterate the calculation over again for each value of n
for n in steps:
            #Calculate delta_x
  dx = (x_b - x_a)/n  # Delta X ( change in x )
  B = 0.0             # Tell computation where to start for initial value of B before summation for each loop
  
  # (midpoint) Riemann Sum for loop
  for i in range(n):
    x = x_a + (i + 0.5) * dx                                            # establish midpoint
    f_x = ((u0 * I * a) / (4 * np.pi)) * (1 / ((a**2 + x**2) ** (3/2))) # where f_x = B --> formula to calculate magnetic field strength given the fixed parameters.
    B += f_x * dx                                                       # add each nth value to the value for B
    
    #Since B is in Teslas, convert to microTeslas
  B_uT = B * 10**6
  
  # Print statement within the first for loop to print for each n-value iteration.
  print(f"{n} steps --> B = {B_uT:.4f} uT") #use f-string to allow print statement to contain evaluated expressions / assignment values, .4f allowing computation to output float value with 4 trailing decimal places
  
print("\n\nAs we reach around a step count of n = 500 steps,\nthe value of B converges (within 5 sig-figs) to 8.5774 uT")