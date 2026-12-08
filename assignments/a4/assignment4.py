import numpy as np
import matplotlib.pyplot as plt

def forces(tot_h, n, area, density):
    dh = tot_h / n
    volume = area * dh
    m = volume * density

    r_e = 6371 * 1000
    G = 6.6743e-11
    m_e = 5.972e24
    period = 86164.0
    omega = (2 * np.pi) / period

    h = np.zeros(n)
    h[0] = tot_h - (dh/2)
    for i in range(1, n):
        h[i] = h[i - 1] - dh

    r = r_e + h
    g = (G * m_e) / (r**2)
    W = m * g
    C = m * (omega**2) * r
    
    F_net = W - C
    
    F = np.zeros(n)
    F[0] = F_net[0]
    for i in range(1, n):
        F[i] = F[i - 1] + F_net[i]

    return h, F

# Parameters
n = 5000
#tot_h = 1 * 1000
#tot_h = 10000 * 1000
tot_h = 144000 * 1000
area = 1.0
density = 7900.0

h, F = forces(tot_h, n, area, density)

F_kN = F / 1e3
h_km = h / 1e3

print(f"\n\nTotal force of block tower on the ground (- meaning downwards): {F[0] / 1e3:.2e} kN ({F[0] / 1e6:.2e} MN)")

plt.figure(figsize=(9, 7))

plt.plot(h_km, F_kN)

plt.title("Vertical Force vs. Height", fontsize = 16)
plt.xlabel("Height from Earth's Surface (km)", fontsize = 16)
plt.ylabel("Force (kN)", fontsize = 16)
plt.grid(True)
plt.show()
plt.tight_layout()

print(f"\n\nWhen the height is 1000 km, the plot looks like a linearly decreasing function.")
print(f"\n\nWhen the height is 10000 km, the plot starts to curve and trend horizontally as the force decreases due to the inverse square law for gravitational force while in competition with the positive centrifugal forces.")
print(f"\n\nWhen the height is 144000 km, the plot looks somewhat parabolic and the force approaches zero as the negative gravitational force becomes counteracted by the positive centrifugal force due to the rotation of Earth.")

# Part 4

# Material: Steel
density_steel = 7900.0  # kg/m^3
max_tensile_steel = 5e9  # 5 GPa in Pa

h_steel, F_steel = forces(tot_h, n, area, density_steel)
min_F_steel = np.min(F_steel)
max_F_steel = abs(min_F_steel)
max_stress_steel = max_F_steel / area  # Stress = Force / Area

print("\n\nFor a tower made of Steel")
print(f"Force on ground: {F_steel[-1]:.2e} N")
print(f"Maximum tensile force: {max_F_steel:.2e} N")
print(f"Maximum stress: {max_stress_steel / 1e9:.2f} GPa")
print(f"Strong enough?: Is {max_stress_steel:.2e} < or = {max_tensile_steel:.2e}?\n\n    No. (Max: 5.0 GPa)\n\n")


# Material: Carbon Nanotubes
density_c = 1300.0    # kg/m^3
max_tensile_c = 130e9  # 130 GPa in Pa

h_c, F_c = forces(tot_h, n, area, density_c)
min_F_c = np.min(F_c)
max_force_c = abs(min_F_c)
max_stress_c = max_force_c / area

print("\nFor a tower made of Carbon nanotubes")
print(f"Force at the ground: {F_c[-1]:.2e} N")
print(f"Maximum tensile force magnitude: {max_force_c:.2e} N")
print(f"Maximum stress: {max_stress_c / 1e9:.2f} GPa")
print(f"Strong enough? Is {max_stress_c:.2e} < or = {max_tensile_c:.2e}? (Max: 130 GPa)\n\n    Yes, in theory.\n\nHowever, this material would be difficult to manufacture in mass, and producing the bulk material without internal defects would be nearly impossible with current technology.")


