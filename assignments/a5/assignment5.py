import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import *

def drop(h_i, dt, m, C_d, r, A, rho):
    # Initial conditions
    t = 0.0
    y = h_i
    v = 0.0
    g = -9.81
    a = g
    
    t_values = [t]
    y_values = [y]
    v_values = [v]
    a_values = [a]
    
    while y > 0:
      
      #Acceleration due to drag
      F_d = 0.5 * rho * v**2 * A * C_d / m
      
      # Net Acceleration g + F_d
      a = g + F_d # Newton's second law
      
      y = y + v * dt
      v = v + a * dt
      t = t + dt
      
      t_values.append(t)
      y_values.append(y)
      v_values.append(v)
      a_values.append(a)
  
      print(f"t:{t:.2f},    y:{y:.2f},     v:{v:.2f}")
    
    print(f"The ball hit the ground at approximately {t:.2f} seconds")
    return t_values, y_values, v_values, a_values
    
def plot_drop(t_values, y_values, v_values, a_values, object_name, h_i):
    
    # Figure 1: Position and Velocity
    fig1, (ax1, ax2) = plt.subplots(2, 1, sharex=True, figsize=(11, 7), dpi=200)
    fig1.suptitle(f"Height & Velocity of a {object_name} dropped from Cable Mountain", fontsize=14,fontweight="bold")

    # Top: Position
    ax1.set_title("Vertical Height over Time", fontsize=16)
    ax1.plot(t_values, y_values, color="blue")
    ax1.set_ylabel("Position ($m$)")
    ax1.set_xlim(0, max(t_values) + 0.1)
    #ax1.set_ylim(0, h_i + (h_i / 100))
    ax1.grid()

    # Bottom: Velocity
    ax2.set_title("Vertical Speed over Time", fontsize=16)
    ax2.plot(t_values, v_values, "-", color="green")
    ax2.set_xlabel("Time ($s$)") 
    ax2.set_ylabel("Velocity ($m/s$)")
    ax2.grid()
    
    fig1.tight_layout()

    # Optional plot for Acceleration (Figure 2 & 4)

    fig2 = plt.figure(figsize=(8, 4), dpi = 200)
    plt.suptitle(f"Acceleration of a {object_name} dropped from Cable Mountain", fontsize=10, fontweight="bold")
    
    plt.title("Vertical Acceleration over Time", fontsize=10)
    plt.plot(t_values, a_values, "-", color="red")
    plt.xlabel("Time ($s$)")
    plt.ylabel("Acceleration ($m/s^2$)")
    plt.grid()
    
    fig2.tight_layout()
    plt.show()
    
##
# Constant Values

C_d = 0.47             # drag coefficient for a sphere
h_i_feet = 2000.0      # initial height (feet)
h_i = h_i_feet / 3.281 # initial height (meters)
dt  = 0.1              # time step (seconds)
rho = 1.167            # air density (kg/m^3)

##
# Parameters for the NBA Basketball

m_bb_lb = 1.375           # mass (pounds)
m_bb = m_bb_lb / 2.205    # mass (kilograms)
r_bb = 0.12                # radius (meters)
A_bb = np.pi * r_bb**2     # cross-sectional area (meters^2)
bb_string = (f"{m_bb_lb} lb Basket Ball")

print("NBA Basketball")

t_bb, y_bb, v_bb, a_bb = drop(h_i, dt, m_bb, C_d, r_bb, A_bb, rho)
plot_drop(t_bb, y_bb, v_bb, a_bb, bb_string, h_i)

##
# Parameters for the bowling ball

m_bwl_lbs = 13.0            # mass (pounds)
m_bwl = m_bwl_lbs / 2.205   # mass (kilograms)
r_bwl_i = 8.5/2             # radius in inches - 8.5 inch diameter
r_bwl = r_bwl_i/39.37       # radius (meters) 
A_bwl = np.pi * r_bwl**2    # cross-sectional area (meters^2)

bwl_string = (f"{m_bwl_lbs} lb Bowling Ball")
print(f"\n{m_bwl_lbs} lb Bowling Ball")

t_bwl, y_bwl, v_bwl, a_bwl = drop(h_i, dt, m_bwl, C_d, r_bwl, A_bwl, rho)
plot_drop(t_bwl, y_bwl, v_bwl, a_bwl, bwl_string, h_i)