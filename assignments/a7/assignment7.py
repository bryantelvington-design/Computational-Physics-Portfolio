import numpy as np
import matplotlib.pyplot as plt

def nuclear_decay(N_p_initial, lam_p, lam_d, dt, t_max):
    times = np.arange(0, t_max, dt)
    
    # Arrays to hold the history of N_p and N_d for plotting
    N_p_arr = np.zeros(len(times))
    N_d_arr = np.zeros(len(times))
    N_g_arr = np.zeros(len(times)) 
    
    N_p = N_p_initial
    N_d = 0
    N_g = 0  
    p_p = lam_p * dt
    p_d = lam_d * dt
    
    for i in range(len(times)):
        # Record the values at the current time step
        N_p_arr[i] = N_p
        N_d_arr[i] = N_d
        N_g_arr[i] = N_g 
        
        p_decays = 0
        d_decays = 0
        
        # Generate probabilities for each currently existing parent nucleus
        for o in range(int(N_p)):
            r = np.random.rand()
            if r < p_p:
                p_decays += 1
                
        for q in range(int(N_d)):
            r = np.random.rand()
            if r < p_d:
                d_decays += 1
        # Nuclei counts update
        N_p -= p_decays
        N_d += p_decays - d_decays
        N_g += d_decays
        print(N_p, N_d, N_g)  # Print the current counts of parent, daughter, and granddaughter nuclei

    return times, N_p_arr, N_d_arr, N_g_arr

# Parameters from the assignment instructions
N_p_initial = 1000  # initial parent nuclei
lam_p = 1.0         # Decay constant (lambda) = 1 sec^-1\
lam_d = 1           # Decay constant (lambda) = 0.5 sec^-1
dt = 0.01           # Time step = 0.01 sec
t_max = 6.0         # Total simulation time = 6 sec

times, N_p_mc, N_d_mc, N_g_mc = nuclear_decay(N_p_initial, lam_p, lam_d, dt, t_max)

# Expected half-life and the theoretical curve
half_life = np.log(2) / lam_p
N_p_theoretical = N_p_initial * np.exp(-lam_p * times)

print(f"Expected half-life: {half_life:.3f} seconds")

# Plotting the results
fig, ax = plt.subplots(figsize=(8, 6))

ax.plot(times, N_p_mc, label='Number of Parent Nuclei $N_p$', color='blue')
ax.plot(times, N_d_mc, label='Number of Daughter Nuclei $N_d$', color='red')
ax.plot(times, N_g_mc, label='Number of Granddaughter Nuclei $N_g$', color='green')
ax.plot(times, N_p_theoretical, label='Expected $N_p(t) = N_de^{-\lambda t}$', color='black', linestyle='--')

ax.set_xlabel("Time ($s$)", fontsize=12, fontweight='bold')
ax.set_ylabel("Number of Nuclei", fontsize=12, fontweight='bold')
ax.set_title("Nuclear Decay Simulation", fontsize=14, fontweight='bold')
ax.grid()
ax.legend()

plt.show()