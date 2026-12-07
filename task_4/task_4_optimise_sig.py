import numpy as np
from task_4_1 import generate_samples

# Now I need to optimise for the best sigmas...
# _____________________________________________

def optimise_sigma(N_burn, seeds):
    sigma = np.linspace(0.5, 3, 50)
    acceptance_rates = np.zeros((len(sigma), 7))

    theta_1, theta_2, theta_3 = 1, 1, 1

    for index, sig in enumerate(sigma):
        sig_arr = np.full((2, 3), sig)
        # Here the function is actually symetric in r so the sigma should be the same for all three directions...
        _, acc_rates = generate_samples(N_burn, sig_arr, theta_1, theta_2, theta_3, q_1=np.array([0.7, 0, 0]), q_2=np.array([-0.7, 0, 0]), r_pos_both0=np.array([[1,1,1],[2,2,2]]), seeds=seeds, N=22000, thinning_sample_factor=50)
        acceptance_rates[index, 0] = (acc_rates)
        acceptance_rates[index, 1], acceptance_rates[index, 2], acceptance_rates[index, 3], acceptance_rates[index, 4], acceptance_rates[index, 5], acceptance_rates[index, 6] = sig, sig, sig, sig, sig, sig

    # In for high dimensional ND the optimal acceptance rate is 0.234 (source: gelman, robers, gilts... 1997)
    return acceptance_rates[np.argmin(np.abs(acceptance_rates[:, 0] - 0.234)), 1]

seeds = [63, -72, -94, 89]
optimised_sigmas_task_3 = optimise_sigma(2000, seeds)

import os
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
np.savetxt(os.path.join(path, "optimised_sigmas_task_4.txt"), optimised_sigmas_task_3)
