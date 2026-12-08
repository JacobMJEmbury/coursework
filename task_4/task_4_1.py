# Adapting the 3.1 to this and then building on it...

import numpy as np
import matplotlib.pyplot as plt

# q_1 and q_2 are set as static positions in the Born-Oppnheimer approx. The nuclei are treated as fixed point charges as much more heavy than electrons...

# Sample for r_1 and r_2 pairs (positions of each electron - in 3D)... So then we can put this into psi with thetas and get our psi...

def psi(r_1, q_1, r_2, q_2, theta_1, theta_2, theta_3):
    r_1, r_2, q_1, q_2 = np.array(r_1), np.array(r_2), np.array(q_1), np.array(q_2)
    # r_1, q_1, r_2, q_2 ::::::::::::: These are 3D vectors each... REMEM!!!! Dont screq this up in passes...
    # Wavefunction for this system
    return (np.exp(-theta_1*(cart_to_polar(r_1 - q_1) + cart_to_polar(r_2 - q_2))) + np.exp(-theta_1*(cart_to_polar(r_1 - q_2) + cart_to_polar(r_2-q_1))))*np.exp(-theta_2/(1 + theta_3*cart_to_polar(r_2-r_1)))

def cart_to_polar(r_vector):
    return np.sqrt((r_vector[0]**2 + r_vector[1]**2 + r_vector[2]**2))


# Now need to use a 3D matropolis sampler - for each x,y,z...
# -> I think need to be careful here - these points need to be independant of one another... This is something that I need to figure out in the code...
# * fundementally building this from the backbone of my task 2 code...

def Prob(r_1, q_1, r_2, q_2, theta_1, theta_2, theta_3):
    return np.abs(psi(r_1, q_1, r_2, q_2, theta_1, theta_2, theta_3))**2

# Linear congruential generator... (wikipedia table used to selct... https://en.wikipedia.org/wiki/Linear_congruential_generator)
def generate_cong(I_n, a = 1664525, c = 1013904223, m = 2**(32)):
    # I_n is the prev value
    # a is the multiplier
    # c is increment
    # m is the number of possible numbers

    I_n_1 = np.float64((a*(I_n) + c) % m)
    x_n_1 = I_n_1 / m

    return I_n_1, x_n_1

def guassian(x, mu, sigma, A=1): # Define A = 1 so can be directly compared to the probability...
    return A*np.exp(-(x-mu)**2/(2*sigma**2))

# Define a guassian with rejection sampling...
# Run a test on the sigma to determine optimum step size...

def sampling_guassian(I_prev, mu, sigma):
    # Define the range for the guassian over range_min_max
    half_range_min_max = 4*sigma

    I_u_new, u_i = generate_cong(I_prev)
    x_i = (mu - half_range_min_max) + (2*half_range_min_max*u_i) # Start from 4 sig out of the guassian's mu, then take the random selection to a point inside the 8sig range of the guassian...

    I_p_new, p_i = generate_cong(I_u_new) # p.d.f so can only be up to 1 - which it is...

    if p_i <= guassian(x_i, mu, sigma):
        return x_i, I_p_new

    else:
        # Recursively call the function again if it fails until we get a valid sample for the gaussian...
        return sampling_guassian(I_p_new, mu, sigma)


# NOTE: Now r_pos is a 3D vector (x,y,z) and so is sigma, and so is counts for each respective dimension...
def metropolis_step(r_pos_1, r_pos_2, I_prev, sigma, N_burn, theta_1, theta_2, theta_3, q_1, q_2, total_counts = 0, accepted_counts = 0):
    r_pos_both_dash = np.zeros((2, 3)) # Each electron pos (r_1, r_2) has a col - so row holds x, y, z...

    r_pos_both = [r_pos_1, r_pos_2]
    r_pos_both = np.array(r_pos_both)

    for ind1, r_pos in enumerate(r_pos_both):
        for ind2, coord in enumerate(r_pos):
            r_pos_both_dash[ind1, ind2], I_prev = sampling_guassian(I_prev, mu=coord, sigma=sigma[ind1, ind2])

    P = Prob(r_pos_both[0], q_1, r_pos_both[1], q_2, theta_1, theta_2, theta_3)
    P_dash = Prob(r_pos_both_dash[0], q_1, r_pos_both_dash[1], q_2, theta_1, theta_2, theta_3)

    frac = P_dash / P

    total_counts += 1

    if frac >= 1:
        r_pos_both = r_pos_both_dash
        if total_counts >= N_burn:
            accepted_counts += 1
        return r_pos_both, I_prev, total_counts, accepted_counts
    else:
        I_prev, u = generate_cong(I_prev)
        if u < frac:
            r_pos_both = r_pos_both_dash
            if total_counts >= N_burn:
                accepted_counts += 1
            return r_pos_both, I_prev, total_counts, accepted_counts
        else:
            r_pos_both = r_pos_both
            return r_pos_both, I_prev, total_counts, accepted_counts


def generate_N_metropolis_points(N, N_burn, sigma, I_prev, theta_1, theta_2, theta_3, q_1, q_2, r_pos_both0, total_counts = 0, accepted_counts = 0):
    q_1, q_2 = np.array(q_1), np.array(q_2)
    
    samples = np.zeros((N, 2, 3))
    r_pos_both = r_pos_both0

    if N_burn >= N:
        return "this is not gunna work"

    for point in range(0, N):
        r_pos_both, I_prev, total_counts, accepted_counts = metropolis_step(r_pos_both[0], r_pos_both[1], I_prev, sigma, N_burn, theta_1, theta_2, theta_3, q_1, q_2, total_counts, accepted_counts)
        samples[point, :, :] = r_pos_both

    return samples[N_burn:, :, :], total_counts, accepted_counts # Clip the burn

# Note: N needs to be 20x larger than actual N as to avoid correlation we only take the 20th value every time...
def generate_samples(N_burn, sigma, theta_1, theta_2, theta_3, q_1, q_2, r_pos_both0, seeds, N=220000, thinning_sample_factor=50): # Function to generate independant samples
    total_counts = np.zeros(len(seeds))
    accepted_counts = np.zeros(len(seeds))
    samples = []

    for i, seed in enumerate(seeds):
        sample, total_counts[i], accepted_counts[i] = generate_N_metropolis_points(N=N, N_burn=N_burn, sigma=sigma, I_prev=seed, theta_1=theta_1, theta_2=theta_2, theta_3=theta_3,q_1=q_1, q_2=q_2, r_pos_both0=r_pos_both0, total_counts=0, accepted_counts=0)
        
        #### COME BACK!!!! is 20 still good enough here... In 6D we take more N samples so should this change to account for this...
        samples.append(sample[::thinning_sample_factor]) # Take every 20th sample for more non-correlated random samples

    samples = np.concatenate(samples)
    acceptance_rate_for_sigma_vector = np.mean(accepted_counts/(total_counts-N_burn))

    return samples, acceptance_rate_for_sigma_vector

#print(generate_samples(N_burn=2000, sigma=[1,2,1.5], theta=np.pi, r_pos0=[1,1,1], seeds=[1,2,-1,-2], N=220000))

# Load in the optimised sigmas
# _____________________________________________

import os
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")

base_case_optimised_sigmas = np.loadtxt(os.path.join(path, "optimised_sigmas_task_3.txt"))

# Now I need to compare with the actual prob distribution
# _____________________________________________


#### NOTE:
# -> This cant be done! Like in the way we did earlier it wont work cus there isnt the same symmetry in r to just do the intergration over and compare for each bin...
# -> This could theoretically be done for this using the trap rule again - but like that would be crazy cus we have to intergrate over q_1, q_2, theta_1, theta_2, theta_3 
# which would take a long time, be very inefficient and not very accurate... Ref the order of error in diff dimensiosn from the notes on this... as we keep increasing to N 
# dimensions i think i remember it gets really bad for trap rule - when compared to metropolis intergration - which is circular cus thats what we doin...

'''
def trap_intergration(rs, ys): # POINTS HAS FORM HERE x, y(x)
    h = (rs[1] - rs[0]) # Assume equal h
    return h*(-0.5*(ys[-1] + ys[0]) + np.sum(ys))

def check_samples_confirm(N_burn, sigma, theta, r_pos0, seeds):
    N_bins = 100
    bins = np.zeros((N_bins, 2))

    # if theta = 1 then we get basically all area between [0, 10]
    # However if theta = 0.05 then we need to increase upper limit to capture all area...
    upper_limit = 10/theta

    # Define centre point of each bin... Bounds from desmos...
    bins[:, 0] = np.linspace(0, upper_limit, N_bins) # Define bins in range of numbers...

    delta_r = np.abs((bins[1, 0] - bins[0, 0]))

    samples, _ = generate_samples(N_burn, sigma, theta, r_pos0, seeds)

    # Put number of values into bins...
    for pos in samples:
        val = np.sqrt(np.sum(pos**2))
        result = np.argmin(np.abs(bins[:, 0] - val))
        bins[result, 1] += 1

    # NOW NEED TO COMPARE SAMPLES TO THE EXPECTED DISTRIBUTION FROM rho(x):

    # Need to approximately normalise over a large range...
    # Choose a wide range to get 99.999% of area...
    rs = np.linspace(0, 10/theta, 1000)

    #IMPORTANT: To find the prob in a region (or the whole of r - which is what we tryin to do here) we need to intergrate over the entire 3D region in polar space...
    # So we do the surface area multipled by the psi**2 (prob) and then we intergrate over all of these shells w.r.t r...
    # This was missed initially and too a while to debug so mention in report???
    shell_areas = (4*np.pi*rs**2)*Prob(theta, rs)

    # Intergrate over the whole thing to produce a normalisation for P_x
    # HENCE: (produce norm const A)
    A = trap_intergration(rs, shell_areas)

    # print(A)

    rs = np.linspace(bins[0:, 0]-delta_r/2, bins[0:, 0]+delta_r/2, 20)
    shell_areas = (4*np.pi*rs**2)*Prob(theta, rs)

    prob = [trap_intergration(rs[:, i], shell_areas[:, i]) for i in range(N_bins)]

    # Now we can do P_x*delta_x = (P_x / A) * len(samples) = Expected val
    E = (prob / A) * len(samples)

    sigma_2 = E

    #print(E>=5) This makes a mask...
    mask = (E>=5) # Cauchran threashold
    #print(mask.sum(), N_bins)

    # WHAT IS THE 1 free prarm from the v in the red chi sq???

    red_chi_sq = (1/(mask.sum()-1))*np.sum(((bins[mask, 1] - E[mask])**2)/(sigma_2[mask]))

    return red_chi_sq

'''

# theta = np.pi
# print(check_samples_confirm(N_burn=2000, sigma=base_caseoptimised_sigmas/theta, theta=theta, r_pos0=[1,2,1.5], seeds=[1,2,-1,-2,3,4,-4]))

# Now we need to create the function for doing the laplacian to then use in H to solve for E_l... 
# _____________________________________________

def laplacian(r_pos_1, r_pos_2, q_1, q_2, theta_1, theta_2, theta_3, h):

    sum = 0

    # central difference 5 points

    # Incredibly inefficient method but its late and i cba

    x, y, z = r_pos_1
    wrt_x_plus_2h = psi([x+2*h, y, z], q_1, r_pos_2, q_2, theta_1, theta_2, theta_3)
    wrt_x_plus_h = psi([x+1*h, y, z], q_1, r_pos_2, q_2, theta_1, theta_2, theta_3)
    wrt_x_minus_h = psi([x-1*h, y, z], q_1, r_pos_2, q_2, theta_1, theta_2, theta_3)
    wrt_x_minus_2h = psi([x-2*h, y, z], q_1, r_pos_2, q_2, theta_1, theta_2, theta_3)

    wrt_y_plus_2h = psi([x, y+2*h, z], q_1, r_pos_2, q_2, theta_1, theta_2, theta_3)
    wrt_y_plus_h = psi([x, y+h, z], q_1, r_pos_2, q_2, theta_1, theta_2, theta_3)
    wrt_y_minus_h = psi([x, y-h, z], q_1, r_pos_2, q_2, theta_1, theta_2, theta_3)
    wrt_y_minus_2h = psi([x, y-2*h, z], q_1, r_pos_2, q_2, theta_1, theta_2, theta_3)

    wrt_z_plus_2h = psi([x, y, z+2*h], q_1, r_pos_2, q_2, theta_1, theta_2, theta_3)
    wrt_z_plus_h = psi([x, y, z+h], q_1, r_pos_2, q_2, theta_1, theta_2, theta_3)
    wrt_z_minus_h = psi([x, y, z-h], q_1, r_pos_2, q_2, theta_1, theta_2, theta_3)
    wrt_z_minus_2h = psi([x, y, z-2*h], q_1, r_pos_2, q_2, theta_1, theta_2, theta_3)

    y = psi(r_pos_1, q_1, r_pos_2, q_2, theta_1, theta_2, theta_3)

    y_double_d_wrt_x = (-(30)*y + (16)*(wrt_x_plus_h+wrt_x_minus_h) - (1)*(wrt_x_plus_2h+wrt_x_minus_2h))/(12*h**2)
    y_double_d_wrt_y = (-(30)*y + (16)*(wrt_y_plus_h+wrt_y_minus_h) - (1)*(wrt_y_plus_2h+wrt_y_minus_2h))/(12*h**2)
    y_double_d_wrt_z = (-(30)*y + (16)*(wrt_z_plus_h+wrt_z_minus_h) - (1)*(wrt_z_plus_2h+wrt_z_minus_2h))/(12*h**2)

    sum += (y_double_d_wrt_x + y_double_d_wrt_y + y_double_d_wrt_z)


    x, y, z = r_pos_2
    
    wrt_x_plus_2h = psi(r_pos_1, q_1, [x+2*h, y, z], q_2, theta_1, theta_2, theta_3)
    wrt_x_plus_h = psi(r_pos_1, q_1, [x+h, y, z], q_2, theta_1, theta_2, theta_3)
    wrt_x_minus_h = psi(r_pos_1, q_1, [x-h, y, z], q_2, theta_1, theta_2, theta_3)
    wrt_x_minus_2h = psi(r_pos_1, q_1, [x-2*h, y, z], q_2, theta_1, theta_2, theta_3)

    wrt_y_plus_2h = psi(r_pos_1, q_1, [x, y+2*h, z], q_2, theta_1, theta_2, theta_3)
    wrt_y_plus_h = psi(r_pos_1, q_1, [x, y+h, z], q_2, theta_1, theta_2, theta_3)
    wrt_y_minus_h = psi(r_pos_1, q_1, [x, y-h, z], q_2, theta_1, theta_2, theta_3)
    wrt_y_minus_2h = psi(r_pos_1, q_1, [x, y-2*h, z], q_2, theta_1, theta_2, theta_3)

    wrt_z_plus_2h = psi(r_pos_1, q_1, [x, y, z+2*h], q_2, theta_1, theta_2, theta_3)
    wrt_z_plus_h = psi(r_pos_1, q_1, [x, y, z+h], q_2, theta_1, theta_2, theta_3)
    wrt_z_minus_h = psi(r_pos_1, q_1, [x, y, z-h], q_2, theta_1, theta_2, theta_3)
    wrt_z_minus_2h = psi(r_pos_1, q_1, [x, y, z-2*h], q_2, theta_1, theta_2, theta_3)

    y = psi(r_pos_1, q_1, r_pos_2, q_2, theta_1, theta_2, theta_3)

    y_double_d_wrt_x = (-(30)*y + (16)*(wrt_x_plus_h+wrt_x_minus_h) - (1)*(wrt_x_plus_2h+wrt_x_minus_2h))/(12*h**2)
    y_double_d_wrt_y = (-(30)*y + (16)*(wrt_y_plus_h+wrt_y_minus_h) - (1)*(wrt_y_plus_2h+wrt_y_minus_2h))/(12*h**2)
    y_double_d_wrt_z = (-(30)*y + (16)*(wrt_z_plus_h+wrt_z_minus_h) - (1)*(wrt_z_plus_2h+wrt_z_minus_2h))/(12*h**2)

    sum += (y_double_d_wrt_x + y_double_d_wrt_y + y_double_d_wrt_z)

    return sum


# Need to verify the implementation of the laplacian is correct... I guess just compare at say 100 points and calc the error from that?
# _____________________________________________

# Did proof on my ipad that: (ref in the paper): LAPLACIAN(e**(-theta*r)) = exp(-theta*r)[theta**2 - (2*theta)/r]

# Again this is rough to do - not very simple to just check against the obvious answer for the 1d r case from 3.1...

'''
def check_lapacian(theta, x, y, z, h):
    r = cart_to_polar([x, y, z])
    expected_lap = np.float64(np.exp(-theta*r)*(theta**2 - (2*theta)/r))
    actual_lap = np.float64(laplacian(theta, x, y, z, h))

    return actual_lap, expected_lap

    
def check_lap_on_N_points(theta, h, optimised_sigmas):
    samples, _ = generate_samples(N_burn=2000, sigma=optimised_sigmas, theta=theta, r_pos0=[1,1,1], seeds=[1,2,-1,-2], N=220000)

    results = np.zeros(len(samples))

    for index, sample in enumerate(samples):
        acc, exp = check_lapacian(theta, sample[0], sample[1], sample[2], h)
        psi_val = np.float64(psi(theta, cart_to_polar(sample)))

        # Create the ratio in the difference from the abs(actual value - obtained value) / psi value - this should account for the difference for varying vals of psi causing differences in the like differences in error...
        results[index] = (np.abs(acc-exp)/psi_val)

    # Average over the ratio differences...
    avg_diff = (1/(len(results)))*np.sum(results)
    return avg_diff

'''

h_optimised = 0.0026146732118010867


# Solve the E_l

def compute_local_energy(theta_1, theta_2, theta_3, q_1, q_2, r_pos_1, r_pos_2, h):
    r_pos_1, r_pos_2, q_1, q_2 = np.array(r_pos_1), np.array(r_pos_2), np.array(q_1), np.array(q_2)
    psi_local = psi(r_pos_1, q_1, r_pos_2, q_2, theta_1, theta_2, theta_3)
    i_j_pairs = [[1,1],[1,2],[2,1],[2,2]]
    i_j_pairs = np.array(i_j_pairs)

    # More efficient to manually sum these instead of tragic double loop...
    sum = (1/cart_to_polar(r_pos_1-q_1)) + (1/cart_to_polar(r_pos_1-q_2)) + (1/cart_to_polar(r_pos_2-q_1)) + (1/cart_to_polar(r_pos_2-q_2))
    return (1/psi_local)*((-1/2)*laplacian(r_pos_1, r_pos_2, q_1, q_2, theta_1, theta_2, theta_3, h)) - sum + 1/cart_to_polar(r_pos_1-r_pos_2) + 1/cart_to_polar(q_1-q_2)


# then average over them

def average_energy(theta_1, theta_2, theta_3, q_1, q_2, samples, h):
    results = np.zeros(len(samples))

    for index, sample in enumerate(samples):
        r_pos_1, r_pos_2 = sample
        results[index] = compute_local_energy(theta_1, theta_2, theta_3, q_1, q_2, r_pos_1, r_pos_2, h)

    mean_energy = (1/(len(results)))*np.sum(results)
    sample_varience = (1/(len(results)-1))*(np.sum((results - mean_energy)**2))
    varience_of_mean = (1/len(results))*(sample_varience)

    return mean_energy, np.sqrt(varience_of_mean)


# Do gradient decent on the three set of thetas for a given seperation...

# Now I can take the stuff i did in 3.1 and adjust for the three theta_1, theta_2 and theta_3... Same equation still applies but we def the vvector ass not 1D with just theta but in 3D...

# Now need to do gradient decent (from fig at bottom) to update thet theta so...
# theta_n+1 = theta_n - alpha*(d/dtheta * <H>) <- given in chap 12
# Alpha is step size...
# we basically keep going until theta_n+1 -> theta_n (converges)
# gunaa reccord theta_n and <H> for each theta... for each one...
# _____________________________________________

def compute_expected_hamiltonian_derivitive_wrt_thetas(theta_1, theta_2, theta_3, q_1, q_2, h, sigmas, seeds, N_burn, r_pos_both0, thinning_sample_factor = 50, N = 220000):

    # Because we use the sample seed - this will compute deterministicly the exactly same results for E_l we used to make the <H>...
    samples, _ = generate_samples(N_burn, sigmas, theta_1, theta_2, theta_3, q_1, q_2, r_pos_both0, seeds, N, thinning_sample_factor)

    N_s = len(samples)

    N_s = len(samples)

    E_l, d_psi_wrt_theta_1_div_psi, d_psi_wrt_theta_2_div_psi, d_psi_wrt_theta_3_div_psi = [], [], [], []

    # Need to hand derive the fraction for psi and then just apply that here below... Ref notes for the report...

    # Iterate through all sampled position combos and input them thru...
    for sample in samples:
        r_1, r_2 = sample

        E_l.append(compute_local_energy(theta_1, theta_2, theta_3, q_1, q_2, r_1, r_2, h))

        first_exp = np.exp(-theta_1*(cart_to_polar(r_1 - q_1)+cart_to_polar(r_2 - q_2)))
        second_exp = np.exp(-theta_1*(cart_to_polar(r_1 - q_2)+cart_to_polar(r_2 - q_1)))

        d_psi_wrt_theta_1_div_psi.append((-(cart_to_polar(r_1-q_1) + cart_to_polar(r_2-q_2))*first_exp-(cart_to_polar(r_1-q_2) + cart_to_polar(r_2-q_1))*second_exp)/(first_exp + second_exp))
        d_psi_wrt_theta_2_div_psi.append((-1/(1+theta_3*cart_to_polar(r_2 - r_1))))
        d_psi_wrt_theta_3_div_psi.append((theta_2/(1+theta_3*cart_to_polar(r_2 - r_1))**2)*cart_to_polar(r_2 - r_1))

    # make them numpy arrs - this is a shitshow... Need to go through and choose numpy return and accpting convension...
    E_l = np.array(E_l)
    d_psi_wrt_theta_1_div_psi, d_psi_wrt_theta_2_div_psi, d_psi_wrt_theta_3_div_psi = np.array(d_psi_wrt_theta_1_div_psi), np.array(d_psi_wrt_theta_2_div_psi), np.array(d_psi_wrt_theta_3_div_psi)
    
    exp_H = (1/N_s)*(np.sum(E_l))

    # Do the like: d<H>/d_theta_i for each theta and then return each in an arr...
    E_l_minus_exp_H = E_l - exp_H

    d_exp_H_wrt_theta_1 = (2/N_s)*np.sum((E_l_minus_exp_H)*d_psi_wrt_theta_1_div_psi)
    d_exp_H_wrt_theta_2 = (2/N_s)*np.sum((E_l_minus_exp_H)*d_psi_wrt_theta_2_div_psi)
    d_exp_H_wrt_theta_3 = (2/N_s)*np.sum((E_l_minus_exp_H)*d_psi_wrt_theta_3_div_psi)

    return np.array([d_exp_H_wrt_theta_1, d_exp_H_wrt_theta_2, d_exp_H_wrt_theta_3]), exp_H

def grad_decent_step(theta_n, expected_hamiltonian_wrt_thetas, alpha):
    return (theta_n - alpha*expected_hamiltonian_wrt_thetas)

def grad_decent(alpha, max_number_of_steps, initial_thetas, h, sigmas, seeds, N_burn, r_pos_both0, q_1, q_2, N = 220000):
    thetas_n_1 = np.full((3),np.inf)
    thetas_n = initial_thetas # this is a 1D array of 3 elements...
    count = 0

    results = np.zeros((max_number_of_steps, 4)) # Store theta_n and Exp_at_theta_n

    #while (np.abs(thetas_n_1-thetas_n) >= error_tolerence): wont work cus now an arr

    for step in range(max_number_of_steps):
        if count != 0:
            thetas_n = thetas_n_1

        # REMEMBER! We scale the base_case optimised sigmas to the specific theta we have... So if theta is larger then we need a smaller step size theta! Hence the div by theta... Look at the optimise_sig for understanding when writing report - initially made mistake of doing times...!
        d_exp_H_by_d_thetas, exp_H = compute_expected_hamiltonian_derivitive_wrt_thetas(thetas_n[0], thetas_n[1], thetas_n[2], q_1, q_2, h, sigmas, seeds, N_burn, r_pos_both0, N = N)
        thetas_n_1 = grad_decent_step(thetas_n, d_exp_H_by_d_thetas, alpha)

        # Note how we store all this data in the same row... Unpack prop!
        results[count, 0], results[count, 1], results[count, 2] = thetas_n
        results[count, 3] = exp_H
        
        count += 1

    # Need to mask the result array incase it converges in less than max_number_of_steps...
    # mask = results[:, 0] > 0 - no need as we will be forced to go throuh max no of steps anyway - pointless
    return results



# Then repeat doing this for varying seperations?

'''
mean_energy, var_of_mean = average_energy(theta_1=1, theta_2=0, theta_3=0, q_1=[-1, 0, 0], q_2 = [1, 0, 0], h=h_optimised, N=40000, seeds=[1, -1, 2, -2], r_pos_both0=np.array([[-1, 0.3, 0.2],[1, -0.3, 0.1]]), sigma = np.full((2, 3), 0.9), N_burn=2000)
print(mean_energy, var_of_mean)
'''

# Because the prev version of our error tollerence check isnt valid for an array - logic in my statement doesnt work...
# Might be better to plot for each theta and just show convergence by flattening curve for each... maybe showing asymtotic behavior with a degree of certainty... Red chi sq???

'''
results = grad_decent(alpha=0.5, max_number_of_steps=50, initial_thetas=[1, 0.5, 0.2], h=h_optimised, sigmas = np.full((2, 3), 0.9), seeds = [1, 2, -1, -2], N_burn = 2000, r_pos_both0 = np.array([[-1, 0.3, 0.2],[1, -0.3, 0.1]]), q_1 = [0, 1, 0], q_2 = [0, -1, 0], N = 22000)

x_exa = np.linspace(1, len(results[:, 0]), len(results[:, 0]))

import matplotlib.pyplot as plt
plt.plot(x_exa, results[:, 0])
plt.show()

plt.plot(x_exa, results[:, 1])
plt.show()

plt.plot(x_exa, results[:, 2])
plt.show()

plt.plot(x_exa, results[:, 3])
plt.show()
last = 15  # number of steps at the end to average over
stable = results[-last:, :]

print("theta_1 =", stable[:, 0].mean(), "+/-", stable[:, 0].std())
print("theta_2 =", stable[:, 1].mean(), "+/-", stable[:, 1].std())
print("theta_3 =", stable[:, 2].mean(), "+/-", stable[:, 2].std())
print("exp_h at min given above params =", stable[:, 3].mean(), "+/-", stable[:, 3].std()/np.sqrt(last))


'''



# Need to vary the seperation distance d

def get_ground_E_by_d(lower_bound_d, upper_bound_d, number_of_ds, long_run_N, alpha, max_number_of_steps, initial_thetas, h, sigmas, seeds, N_burn, thinning_sample_factor=50, N_metropolis_samples = 220000):
    # Return an array that is N x 6 (theta 1, 2 , 3 and the distance and the ground state energy and error at that distance...)

    ds = np.linspace(lower_bound_d, upper_bound_d, number_of_ds)
    results = np.zeros((len(ds), 9))
    results[:, 0] = ds

    for index, d in enumerate(ds):
        # generate points with d so we get proper sampling sooner and we dont risk encroching past N_burn - if that would actually happen idk but this is a logical assumption
        r_pos_both0 = [[-d/4, 0.4*d, 0.5*d],[d/4, -0.4*d, 0.5*d]]
        r_pos_both0 = np.array(r_pos_both0)

        # Find the ground state energy thetas for this d

        # NOTE: We only do this seperation along the x-axis - as shown in the digram
        q_1, q_2 = [-d/2, 0, 0], [d/2, 0, 0]
        decent_vals = grad_decent(alpha, max_number_of_steps, initial_thetas, h, sigmas, seeds[0:4], N_burn, r_pos_both0, q_1, q_2, N_metropolis_samples)
        # save these
        name = "decent_trace_for_d"+str(d)
        np.savetxt(os.path.join(path, name), decent_vals)

        # LOOK AND REF THE PLOT. The thetas we get dont converge super nicely... Speciifcally for theta_1... So ima just average over the last 20... This is fine cus we reach the best level of convergence in like 20 0.5 steps... Given we will use like 100 this is totally fine and will give the best result...
        theta_1, theta_2, theta_3 = np.mean(decent_vals[-100:, 0]), np.mean(decent_vals[-100:, 1]), np.mean(decent_vals[-100:, 2])
        theta_1_std, theta_2_std, theta_3_std = np.std(decent_vals[-100:, 0]), np.std(decent_vals[-100:, 1]), np.std(decent_vals[-100:, 2])

        # USE DIFFERENT SEEDS AS BEFORE!
        # Now take these optimised thetas and do a long run to get the energy (ground state) and the error
        samples, _ = generate_samples(N_burn, sigmas, theta_1, theta_2, theta_3, q_1, q_2, r_pos_both0, seeds[4:], long_run_N, thinning_sample_factor)
        mean_energy, std = average_energy(theta_1, theta_2, theta_3, q_1, q_2, samples, h)
        draw_histogram(d, samples)

        results[index, 1:4] = theta_1, theta_2, theta_3
        results[index, 4:7] = theta_1_std, theta_2_std, theta_3_std
        results[index, 7:9] = mean_energy, std

        # Save results as we go and overwrite every time... 
        np.savetxt(os.path.join(path, "task_4_ground_energys.txt"), results)
        print("the d = "+str(d)+"is doneeeee")

    return results


def draw_histogram(dist, samples):
    # Plot with a histogram...

    samples_x, samples_y = samples[:, :, 0], samples[:, :, 1]

    # We need to flattern the arrays cus we have 2D arrays still for samples x and samlpes y

    samples_x = samples_x.flatten()
    samples_y = samples_y.flatten()

    #matplotlib.pyplot.hist2d(x, y, bins=10, *, range=None, density=False, weights=None, cmin=None, cmax=None, data=None, **kwargs)

    plt.figure()
    plt.hist2d(samples_x, samples_y, bins=200, range=[[-4, 4], [-4, 4]])
    plt.gca().set_aspect("equal")
    plt.xlabel("x (dimensionless)")
    plt.ylabel("y (dimensionless)")
    plt.colorbar(label="Counts")
    name = "density_plot_for" + str(dist) + ".png"
    plt.savefig(os.path.join(path, name), dpi=300, bbox_inches="tight")
    plt.close()


# Now need to do gradient decent to fit the V_Morse curve to the data I have from get_ground_E_by_d
# This means I have to recalc the red-chi-squared... Then optimise the params using gradient decent to get the lowest red chi squared...

def morse_potential(D, a, r_0, r, E_single):
    return (D*(1-np.exp(-a*(r-r_0)))**2 - D + 2*E_single)

def grad_decent_step_for_morse(params_n, morse_partials_derivitive, alpha):
    return (params_n - alpha*morse_partials_derivitive)


# I derived and actually did this all myself - in the notes and in goodnotes... Im so locked in - ref this in the report!

def partial_of_red_chi_squared_wrt_param(D, a, r_0, dists, energy_form_numerical, sig_2_form_numerical_err, E_single):
    v = len(dists) - 3 # minus 3 as we are are fitting 3 params

    # common term is between all of this - i have been confused by this before - dont question it - weird way of doing it but I didnt want to write out 3 long redundant lines
    common_term = (((energy_form_numerical - morse_potential(D, a, r_0, dists, E_single))/(sig_2_form_numerical_err)**2))

    wrt_D = (1-np.exp(-a*(dists - r_0)))**2 - 1
    wrt_a = (2*D*(dists - r_0)*np.exp(-a*(dists - r_0))*(1-np.exp(-a*(dists - r_0))))
    wrt_r_0 = -2*D*a*(np.exp(-a*(dists - r_0)))*(1 - np.exp(-a*(dists - r_0)))

    return np.array([(-2/(v))*np.sum(common_term*wrt_D), (-2/(v))*np.sum(common_term*wrt_a), (-2/(v))*np.sum(common_term*wrt_r_0)]), v # return nu as well...


def grad_decent_for_morse_fit(alpha, max_number_of_steps, break_if_this, E_single, initial_params, results_from_numerical_approach):
    # Initially set params to max
    params_n_1 = np.full((3), np.inf)
    params_n = initial_params
    count = 0

    results = np.zeros((max_number_of_steps, 4))

    for step in range(max_number_of_steps):
        if count != 0:
            params_n = params_n_1

        # FIX THETA SCALING FOR sigmas ghere!
        partial_update_term, v = partial_of_red_chi_squared_wrt_param(params_n[0], params_n[1], params_n[2], results_from_numerical_approach[:, 0], results_from_numerical_approach[:, 7], results_from_numerical_approach[:, 8], E_single)
        params_n_1 = grad_decent_step_for_morse(params_n, partial_update_term, alpha)

        # save those para
        results[count, 0], results[count, 1], results[count, 2] = params_n
        # save the red as its going so it could be plotted with steps or maybe against params??? Would that be a good plot for report - ask demo.

        v = (len(results_from_numerical_approach[:, 0])-3) # minus 3 as we fit 3 params in the equation - already gone over this and returned somehwere but didnt pass in...
        results[count, 3] = (1/v)*np.sum(((results_from_numerical_approach[:, 7] - morse_potential(params_n[0], params_n[1], params_n[2], results_from_numerical_approach[:, 0], E_single))/(results_from_numerical_approach[:, 8]))**2)

        if count > 0 and np.abs(results[count, 3] - results[count-1, 3]) <= break_if_this:
            break

        count += 1

    return results[:count+1]
    

run_main = False

if run_main == True:
    # MAIN CALLING CODE FROM HERE:

    # Gradient decent:

    seeds = [63, -72, -94, 89] # Use 4 random seeds - not that many as this is gunna take a long time...

    # Clac'd from previous section 2.1
    h_optimal = 0.0026146732118010867

    # Get the base case optimal sigmas - not for the right dimensions but
    import os
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
    # Import the optimised sigs from the task_3_1_optimise_sig.py 
    base_case_optimised_sigmas = np.loadtxt(os.path.join(path, "optimised_sigmas_task_4.txt"))

    optimised_sigmas = np.full((2, 3), base_case_optimised_sigmas)

    print(optimised_sigmas)

    N_burn = 2000

    '''

    # Use the sep from thew question - 1.4 - this is what its supposed to be... So?

    results = grad_decent(alpha=0.1, max_number_of_steps=300, initial_thetas=np.array([1, 1, 1]), h=h_optimal, sigmas=optimised_sigmas, seeds=seeds, N_burn=N_burn, r_pos_both0=np.array([[1, 1, 1], [2, 2, 2]]), q_1=np.array([0.7, 0, 0]), q_2=np.array([-0.7, 0, 0]), N = 22000)

    # Plot the graph for gradient decent: (this is a quick plot and will be commented out later)

    x = np.linspace(0, len(results[:, 0]), len(results[:, 0]))

    plt.figure()
    plt.plot(x, results[:, 3])
    plt.savefig("theta_1_fig.png", dpi=300)

    print(results)
    '''

    # Now run the gradient decent algo for all of the different seperations d...
    lower_bound_d = 10
    upper_bound_d = 10
    number_of_ds = 1
    long_run_N = 400000
    alpha = 0.1
    max_number_of_steps = 300 # chosen from the previous run
    initial_thetas = np.array([1, 1, 1])
    h = h_optimal
    sigmas = optimised_sigmas

    seeds = [34, -61, 78, -7, 53, -45, 91, -14, -88] # 10 random seeds

    # Im actually god teir smart - once the decent has ran - it just goes through and does a nice long run like from 3 but for each theta at each d... GIVE ME A MEDAL
    # IT USES NEW SEEDS FROM THE SAME FREEKIN SEEDS PACK... IM NOT ON THIS LEVEL
    results = get_ground_E_by_d(lower_bound_d, upper_bound_d, number_of_ds, long_run_N, alpha, max_number_of_steps, initial_thetas, h, sigmas, seeds, N_burn, thinning_sample_factor=50, N_metropolis_samples = 22000)
    print(results) # this is saved so its fine!


results = np.loadtxt(os.path.join(path, "task_4_ground_energys_PROPER.txt"))

run_2 = True

if run_2 == True:

    # Now write out function for the gradient decent for the morse fit...

    max_number_of_steps = 500000 # ideally cus we can we dont want to break unless we have too... - also we have like no time per one on this cus we just computing a differential and summing so this wont be long - unlike the whole sampling situation before!
    initial_params = np.array([0.17, 1, 1.4])

    # the morse potential fit is shit - doesnt seem to work???
    # doeznt work well for larger d so I am goin to clip in the function... This is from trial and error - come back later and fixc - literature or my code is just wrong?
    
    # EYEBALLED - is there a numerical way to do this
    d_ref_range = [0.7, 2.5]

    mask_for_d_to_stop_weird = (results[:, 0] >= d_ref_range[0]) & (results[:, 0] <= d_ref_range[1])
    results3 = results.copy()
    results = results[mask_for_d_to_stop_weird]

    # 0.1 was way overhsooting - is this val ok?
    alpha_refined = 1*10**(-8)

    # make the fit very good - can afford many iterations
    # this defines the difference we allow... Want it to fit well so 10**-9?
    break_if_this = 1*10**(-9)

    import os
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
    E_single, err_in_E_single = np.loadtxt(os.path.join(path, "best_energy_and_theta_forH.txt"))
    
    results2 = grad_decent_for_morse_fit(alpha_refined, max_number_of_steps, break_if_this, E_single, initial_params, results_from_numerical_approach = results)

    np.savetxt(os.path.join(path, "morse_fit_decent_results_from_pen_run.txt"), results2)

    # Plot the points and fitted function for the morse - [With error bars]

    ds, Es, E_err = results3[:, 0], results3[:, 7], results3[:, 8]
    D, a, r0 = results2[-1, 0], results2[-1, 1], results2[-1, 2]
    ds_lin = np.linspace(0.5, 4, 500)
    V_morse = morse_potential(D, a, r0, ds_lin, E_single)

    print("D diff:" + str(D-0.17) + "r0 diff:" + str(r0-1.4))
    print("D:" + str(D))
    print("r0:" + str(r0))
    print("red chi sq:" + str(results2[-1, 3]))

    plt.plot(ds_lin, V_morse, label="Morse fit")
    plt.xlabel(r"V_{morse} (eV) ")
    plt.ylabel(r"Atomic seperation d (Bohr r_0)")
    plt.errorbar(ds, Es, yerr=E_err, fmt="o", color="green", label="fitted points", capsize=3)
    plt.errorbar(ds[~mask_for_d_to_stop_weird], Es[~mask_for_d_to_stop_weird], yerr=E_err[~mask_for_d_to_stop_weird], fmt="o", color="red", label="not fitted points")
    plt.legend()
    plt.savefig(os.path.join(path, "morse_fit_plot.png"), dpi=300)
    
run3 = False

if run3 == True:
    pass
    # Save the params and their errors worked out with the hessian - check if this method is right - assume its gotta be


run4 = False
if run4 == True:
    pass

    # extension...





'''
If you're short on space, skip the plot and use one sentence instead: give the average energy over steps 150 to 200 and over steps 250 to 300, and say they agree. That backs up the choice without taking up figure space.
'''



    # Set on the long run










