import numpy as np
import matplotlib.pyplot as plt

t1 = np.linspace(0, 0.1, 1001)  # Array of 1001 time values
t2 = np.linspace(0, 0.1, 10)    # Array of 10 time values

A = 170                         # Amplitude in Volts
f = 60                          # Frequency in Hz
w = 2*(np.pi)*f                 # Angular Velocity (omega)

V_1001 = A * np.sin(w * t1)     # Voltage Calculation (1001 time values)
V_10 = A * np.sin(w * t2)       # Voltage Calculation (10 time values)


plt.figure(figsize=(10,6), dpi=100)

plt.plot(t1,V_1001, "-", linewidth = 2.5, color = [0, .8, 1],\
            label = '1001 Values')            # 1001 time values  - plot
            
plt.plot(t2, V_10, "--o", linewidth = 1.5, color = [1, 0.5, 0],\
            label = '10 Values')              # 10 time values    - plot
            
plt.xlabel ('Time (s)', fontsize =20)
plt.xticks(np.linspace(0.0, 0.10, 11), fontsize=12)
plt.xlim (0,0.1)

plt.ylabel ('Voltage (V)', fontsize=20)
plt.yticks(np.linspace(-200, 200, 17), fontsize=12)                         # found a cleaner way to lay this out online instead of listing each number
plt.ylim (-200,200)


plt.grid(True, alpha=0.4)
plt.legend(loc='lower center', bbox_to_anchor=(0.5, 1), fontsize=12)  # bbox_to_anchor determines the (x,y) coordinate to place the "lower center" coordinate of the legend while aligning itself from 0 to 1, with 0.5 being half of the graph's width.
                                                                      # Similarly the y (voltage) location ranging from 0 to 1 (on graph), values <= 1 place it above the graph. Googled this and watched a video to figure out how it worked.
plt.tight_layout()

plt.savefig('myplot.png', dpi = 300)
plt.show()
