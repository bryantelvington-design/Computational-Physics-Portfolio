''' Example Code '''

import numpy as np # Numpy library for math and arrays
import matplotlib.pyplot as plt # For PLOTTING

x = np.linspace(0, 1, 10)
y = x**2

plt.plot(x, y, 'b-', lw=4)
