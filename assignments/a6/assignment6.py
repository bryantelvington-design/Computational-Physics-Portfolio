import numpy as np
import matplotlib.pyplot as plt
from atmosphere import air_properties

def drop(h, dt, m, C_d, r, A, object_name="object"):
    # Initial conditions
    t = 0.0
    y = h  # Assign y to the starting height h
    v = 0.0
    g = -9.81
    a = g
    
    # Call initial atmosphere variables with starting y value for height
    T_Celcius, p, density = air_properties(y)

    capacity = 1000
    
    t_values = np.zeros(1000)
    y_values = np.zeros(1000)
    v_values = np.zeros(1000)
    a_values = np.zeros(1000)
    d_values = np.zeros(1000)
  
    i = 0
    while y > 0:
        # Update atmospheric properties based on current height y
        T_Celcius, p, density = air_properties(y)
      
        # Acceleration due to drag
        F_d = 0.5 * density * v**2 * A * C_d # Drag Force
        a_d = F_d / m # Force = m*a, so we solve for a to obtain the acceleraion value due to drag.
      
        # Conditional net acceleration
        if v < 0:
            a = g + a_d
        else:
            a = g - a_d
      
        y = y + v * dt
        v = v + a * dt
        t = t + dt
      
        i += 1
        
        if i >= capacity: # will double the number of zeros within each array if needed.
            # np.pad adds more zeros/positions within the array 
            ## ie: numpy.pad(array, pad_width, mode='constant'
            ### Where pad_width represents the quantity of array positions added to the end of the array. 
            ### and mode='constant' being the default value which fills those new positions with zeros
            t_values = np.pad(t_values, (0, capacity), mode='constant')
            y_values = np.pad(y_values, (0, capacity), mode='constant')
            v_values = np.pad(v_values, (0, capacity), mode='constant')
            a_values = np.pad(a_values, (0, capacity), mode='constant')
            d_values = np.pad(d_values, (0, capacity), mode='constant')
            capacity *= 2
        
        t_values[i] = t
        y_values[i] = y
        v_values[i] = v
        a_values[i] = a
        d_values[i] = density
    
    #Array slicing --> used to truncate the array and remove any unused zeros at the end of the array
    t_values = t_values[:i + 1]   #:i+1 is needed to stop at array position i PLUS 1 more position since python won't include the final array position otherwise.
    y_values = y_values[:i + 1]
    v_values = v_values[:i + 1]
    a_values = a_values[:i + 1]
    # d_values = d_values[:i + 1]
    
    print(f"\n         Number of time steps: {len(t_values)}")
    
    print(f"\nThe {object_name} hit the ground at approximately {t:.2f} seconds")
    return t_values, y_values, v_values, a_values
    
    
def plot_drop(t_values, y_values, v_values, a_values, object_name, h):
    h_km = h / 1000.0  # Compute height in kilometers
    
    # Figure 1: Position and Velocity
    fig1, (ax1, ax2) = plt.subplots(2, 1, sharex=True, figsize=(11, 7), dpi=200)
    fig1.suptitle(f"Height & Velocity of a {object_name} dropped from {h_km:.0f} kilometers", fontsize=14, fontweight="bold")

    # Top: Position (converted to km)
    ax1.set_title("Vertical Height over Time", fontsize=16)
    ax1.plot(t_values, np.array(y_values) / 1000, color="blue")
    ax1.set_ylabel("Position ($km$)")
    ax1.set_xlim(0, max(t_values))
    ax1.grid(True)

    # Bottom: Velocity
    ax2.set_title("Vertical Speed over Time", fontsize=16)
    ax2.plot(t_values, v_values, "-", color="green")
    ax2.set_xlabel("Time ($s$)") 
    ax2.set_ylabel("Velocity ($m/s$)")
    ax2.grid(True)
    
    fig1.tight_layout()
    plt.show()

# Constants
C_d = 0.45             # Drag coefficient for a sphere
h_i = 50_000     # Initial height (meters)
dt = 0.1               # Time step (seconds)

# NBA BasketballParameters
m_bb_lb = 1.375           # Mass (pounds)
m_bb = m_bb_lb / 2.205    # Mass (kilograms)
r_bb = 0.12               # Radius (meters)
A_bb = np.pi * r_bb**2    # Cross-sectional area (meters^2)
bb_string = f"{m_bb_lb} lb Basketball"

print("\n##NBA Basketball##")

t_bb, y_bb, v_bb, a_bb = drop(h_i, dt, m_bb, C_d, r_bb, A_bb, object_name=bb_string)
plot_drop(t_bb, y_bb, v_bb, a_bb, bb_string, h_i)

# Find minimum velocity (maximum downward speed)
min_velocity_bb = np.argmin(v_bb)
max_speed_bb = -v_bb[min_velocity_bb]
t_max_speed_bb = t_bb[min_velocity_bb]

print(f"\nMax speed of the {bb_string} = {max_speed_bb:.2f} m/s")
print(f"\nThe {bb_string} reached its maximum speed at: {t_max_speed_bb:.2f} seconds")

# Bowling Ball Parameters
m_bwl_lbs = 13.0           # Mass (pounds)
m_bwl = m_bwl_lbs / 2.205  # Mass (kilograms)
r_bwl_i = 8.5 / 2          # Radius in inches - 8.5 inch diameter
r_bwl = r_bwl_i / 39.37    # Radius (meters) 
A_bwl = np.pi * r_bwl**2   # Cross-sectional area (meters^2)

bwl_string = f"{m_bwl_lbs} lb Bowling Ball"
print(f"\n##{bwl_string}##")

t_bwl, y_bwl, v_bwl, a_bwl = drop(h_i, dt, m_bwl, C_d, r_bwl, A_bwl, object_name=bwl_string)
plot_drop(t_bwl, y_bwl, v_bwl, a_bwl, bwl_string, h_i)

# Find minimum velocity (maximum downward speed)
min_velocity_bwl = np.argmin(v_bwl)
max_speed_bwl = -v_bwl[min_velocity_bwl]
t_max_speed_bwl = t_bwl[min_velocity_bwl]

print(f"\nMax speed of the {bwl_string} = {max_speed_bwl:.2f} m/s")
print(f"\nThe {bwl_string} reached its maximum speed at: {t_max_speed_bwl:.2f} seconds")