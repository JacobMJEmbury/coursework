# Choose a eigenfunction to test with:
# Choose n = 0 for ease...
# Hence psi = (1)exp[-x**2/2]


'''
Take the n = 0 ground state and then found the 2nd derivitive numerically 3 diff ways (forward, central 3 point, central 5 point)
Errors cancel for the central difference ones - look at proof...
Find the local energy of the ground state (n=0) - then average over this for linspace x values from -4 to 4 over 1000 points
We compared this local energy at each x value to the actual value at n = 0 which is 0.5
Then averaged over the error in the 1000 points
Plotted this on Log log axis and obtained the V curves...
We found the gradient of the strait part on the right - this is each methods order...
We found the minimum of the V
We found the 5 point central diff had the lowest error average and chose to use this method in further calcs with the optimial h being ____

On the right each sloped the same - this was because of truncation error...
-> As we decrease h - we get a smaller truncation error which goes down quicker for the 5 point - until we reach the turning point
-> Turning point is where smaller truncation error we obtain from decreasing h is then starts to be overpowered the subtraction of nearly equal things in the numerator - then by dividing by a very small number squared yeilds an increase in the round off error (10**-16 - double precision)...
-> each psi carries round off of 10**-16... By dividing by h**2 we multiply this 10**-16 error by the 1/h**2 means this increases as we decrease h on the order of -2...

'''

import numpy as np
import matplotlib.pyplot as plt
# choose x in range [-4, 4] as on desmos we get most of distribution that has non-negligable gradient in this region 
# Define float64 so we have high resolution for checking the small difference errors in our approx. methods

x = np.float64(np.linspace(-4, 4, 1000))

def psi(x):
    return np.float64(np.exp(-(x**2)/2))

# Define LHS of equation
n = 0 # Define n = 0 (as mentioned above)
energy = np.float64(n + 1/2) # Energy should be equal to this at every point x...

# Define three difference methods - this took a long ass time to do - INCLUDE IN REPORT THE EQUATIONS?
# ASK: Should i include equations for difference method i chose?

def forward_difference(x, h):
    y_double_d = np.float64(np.zeros(len(x)))
    y_2h = psi(x+2*h)
    y_h = psi(x+h)
    y = psi(x)

    y_double_d = (y_2h - 2*y_h + y)/h**2

    return y_double_d


def central_difference_3_points(x, h):
    y_double_d = np.float64(np.zeros(len(x)))
    y_plus_h = psi(x+h)
    y_minus_h = psi(x-h)
    y = psi(x)

    y_double_d = (y_plus_h - 2*y + y_minus_h)/h**2

    return y_double_d


def central_difference_5_points(x, h):
    y_double_d = np.float64(np.zeros(len(x)))
    y_plus_2h = psi(x+2*h)
    y_plus_h = psi(x+h)
    y_minus_h = psi(x-h)
    y_minus_2h = psi(x-2*h)
    y = psi(x)

    y_double_d = (-(30)*y + (16)*(y_plus_h+y_minus_h) - (y_plus_2h+y_minus_2h))/(12*h**2)

    return y_double_d


# Compare the difference methods to the true value of energy and average over all the points in x range...

def check_error(x, energy, method):
    E_calc = (1/psi(x))*(-1/2)*(method) + (1/2)*(x**2)
    E_error = np.abs(E_calc - energy)

    average_error = np.sum(E_error) / len(E_error)
    return average_error

methods = [forward_difference, central_difference_3_points, central_difference_5_points]
#hs = np.linspace(1, 10**(-15), 10000) # This is so stupid - wont yeild good results for what trying to do...
hs = np.logspace(-15, 0, 1000) # FIX: this spreads points evenly in log h
errors = np.zeros((len(hs), 3))

# Iterate through all the methods and print out the h for the lowest error... (along with the error itself...)
for index, method in enumerate(methods):
    errors[:, index] = [check_error(x, energy, method(x, h)) for h in hs]


    min_index = np.argmin(errors[:, index])
    print("METHOD: ", method, "h size:", hs[min_index], "error:", errors[min_index, index])

    #plt.plot(error_by_h[:, 0], error_by_h[:, 1])
    '''    
    plt.loglog(hs, errors)
    plt.show()
    plt.plot((hs), np.log10(errors))
    min_index = np.argmin(errors)
    print("METHOD: ", method, "h size:", hs[min_index], "error:", errors[min_index])
    plt.show()
    '''

# Plot the 3 curves on one axis and describ them...
max = len(errors[:, 0])
#plt.title("Finite Difference Method Error in Local Energy for Dependance on h")
plt.figure(figsize=(6, 4.2))
plt.loglog(hs[:max], errors[:max, 0], color = "red", label="Forward difference")
plt.loglog(hs, errors[:, 1],  color = "blue", label="Central difference (3 points)")
plt.loglog(hs, errors[:, 2], color = "green", label="Central difference (5 points)")
plt.xlabel(r"Step size $h$ ($x_0$)", fontsize=13)
plt.ylabel(r"Mean $|E_l - \frac{1}{2}|$ ($\hbar\omega$)", fontsize=13)
plt.tick_params(labelsize=8)
plt.grid()
plt.legend()
plt.savefig("figure_2_1.png", dpi=300, bbox_inches="tight")


# Things of note from these graphs:
# -> The derivations for the three solutions give the following big O errs...
# |--> Forward difference: O(h) = h*f''
# |--> Central Difference (3 points) = O(h**2) = (h**2/12) * f''''
# |--> Central Difference (5 points) = O(h**4) = (-1/90)*(h**4)* f''''''

# -> This means as the h decreases, the log_10(h) should scle linearly with h with a gradient of the indicie of each of em'

''' FROM PRINT STATEMENT ABOVE:
METHOD:  <function forward_difference at 0x10b20f600> h size: 3.93182875570577e-06 error: 1.3329416041639674e-05
METHOD:  <function central_difference_3_points at 0x10bdf47c0> h size: 0.00010495932305582266 error: 1.6925891691166316e-08
METHOD:  <function central_difference_5_points at 0x10bdf4860> h size: 0.0026146732118010867 error: 3.928972974742706e-11
'''

# To obtain the minimum error - just took the argmin of the error (this is the turning point on the graph...)
# It is pretty clear that the central difference with 5 points yeilds not only the best error (smallest - by 3 orders) but also the highest h to get there (which is more optimal - EXPLAIN IN LAB SCRIPT...)

# Why do we get like an minimum point - it goes down then goes up...
# -> As we get down to the minimum point we find that because we are using float 64 (which is double precision)
# -> we get to a point where the subtraction between the psi(x) and psi(x+/-h) and psi(x+/- 2h) gets so small that we reach the 10**-16 double precision limit... (negligable difference - computer cant differentiate the numerator well any further)
# -> This error in the double derivitive is then divided by h**2 (a very small number now) - causing the scaling of the error on the LHS to be apporx. -2 (O(h**-2))
# -> I think the small round off value we get has a very large error which is then excentuated by the fact that we divide by h**2 (which is an even smaller number) - blowing up the h approx... That is probs why all 3 lines have the same approx. 2 gradient line as h keeps decreasing...

#### TO COMPARE THE DIFFERENT METHODS ERROR ORDER:
# Now we should obtain the gradient of the linearly decreasing dection from h=1->h=optimal h size to show big O derivations are true...

def determine_gradient(h, errs):
    # We define here a min and max (very rough) - this just clips from the largest h to the min-h value... We get some edge effects (not sure what from - LOOK INTO THIS)... This just means we get a strait line to resolve the big O efficiency... 
    min = (np.argmin(errs)) + 50
    max = len(errs)-50
    #print(min, max)
    # Very rudementary - but doing it manually and quickly - not actual result ill probs mention...
    errs = np.log10(errs[min:max])
    h = np.log10(h[min:max])
    return (errs[-1] - errs[0]) / (h[-1] - h[0])

for i in range(0,3):
    print("The", methods[i], "has error O(h**" + str(determine_gradient(hs, errors[:, i])) + ")")

# Fit only the clearly linear sec - this is because we observe curving 
max = (np.argmin(errors[:, 2])) - 50
errs = np.log10(errors[0:max, 2])
h = np.log10(hs[0:max])
grad =  (errs[-1] - errs[0]) / (h[-1] - h[0])
print("The gradient of the LHS slope (approx equal for all methods):", grad, "hence we get O(h**" + str(grad) + ")")

# Hence I will use the 5 point central difference is the one to use...
# Slopes show is 4th order... h size: 0.0026146732118010867 error: 3.928972974742706e-11
