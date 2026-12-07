# VMC coursework: chat export, Mon 7 Dec 2026 (13:48 to 22:30)

Paste this into a new chat to carry on. It follows on from `VMC_coursework_handoff_2026-12-02.md` (same folder) and the "Coursework Plan to 11 Dec" doc (https://claude.ai/artifact/LFNBzgaW1ohraSALHura1e). Deadline Fri 11 Dec 17:00; aiming for Thu 10 Dec.

## Working rules (unchanged)
- Claude writes nothing in the coursework folder except `Claude outputs/`. Code changes are handed over in chat as before/after lines for Jacob to paste. Copy his Task 3 code line for line when porting; add nothing extra.
- Always check the actual code before answering a code question; don't answer from memory.
- Report text must be in Jacob's own words. Be blunt and honest.

## Where things stand at 22:30
- **Task 3 (hydrogen): code done, results saved.** Write-up not started.
- **Task 4 (H2): code ported and running.** The 300-step d = 1.4 test descent has run. The full separation scan (20 separations, 0.5 to 4) was set up at 22:23; when the file runs, the test descent runs first (~16 min), then the scan (~6 h). No `task_4_ground_energys.txt` exists yet. The Morse fit is still broken and is Jacob's next job (he is deriving the gradient himself).
- Git: last commit 9.0 (4 Dec). Today's work is uncommitted. `task_3_1_optimise_sig.py` has been renamed `task_3/task_3_optimise_sig.py`.

## Task 3: final results (all from Jacob's runs)
| Item | Value | Source |
|---|---|---|
| Radial chi-squared, thinning 20 | theta = 2: 0.928 (nu 66, p = 0.64); theta = 1: 1.384 (nu 66, p = 0.021) | first run, 16:47 |
| Radial chi-squared, thinning 40 | theta = 2: 0.864; theta = 1: 1.265 | rerun; **nu not yet read off, needed for p-values** |
| Laplacian check, theta = 1 | mean relative error 5.2e-8; max 1.7e-3 (sample nearest nucleus) | first run |
| Laplacian error vs r | falls as ~r^-5 near nucleus (slope about -4.8 between r = 0.1 and 0.3, read off plot; fit it in code over ~0.1 to 0.8), minimum ~1e-10 at r = 1 to 2, slow rise to ~4e-10 at r = 10 (round-off) | `diff_error_plot_his_task3.png` |
| Effect of stencil on energy | at most half the mean relative error, ~2.6e-8 | E_L = -1/2 lap(psi)/psi - 1/r |
| Gradient descent | theta0 = 2.2795 (2 pi x LCG(327)), alpha = 0.1, tol 1e-6, 10 seeds, 22,000 steps; converged in 114 steps to theta = 1.0000096 | predicted ~112 steps; offset ~tol/alpha = 1e-5 |
| Final energy, fixed theta, fresh seeds | E = -0.50000004 +/- 4.3e-8 (0.85 sigma from -0.5) | `data/best_energy_and_theta_forH.txt`, `data/optimal_theta.txt` |
| sigma (3D) | 1.5714 per coordinate at theta = 1, target 0.234; rerun after the acceptance-count fix gave the same value | `data/optimised_sigmas_task_3.txt` |
| Density plot | 5M samples (10 seeds, thinning 20), 500 bins, range +/-3 (cuts ~1.9% of samples; +/-4 cuts 0.3%) | `histogram2Dplot.png` |

Figures in the coursework root: `diff_error_plot_his_task3.png`, `convergence_plot.png` (energy vs theta), `histogram2Dplot.png`.

### Task 3 code tidy-ups still to do (none stop it running)
- Replace `main_run = True / if main_run == True:` with `if __name__ == "__main__":` (marker must be able to run it with no edits).
- Bare `savefig` filenames (lines ~408, 434, 471): files land in whatever folder you run from.
- Axis labels: r in bohr, E in hartree; spelling "relative", "descent".
- Bin centres in the Laplacian plot: geometric mean `np.sqrt(r_edges[:-1]*r_edges[1:])`; empty-bin "Mean of empty slice" warnings are harmless.
- Comments: "every 20th" (thinning is now a parameter, default 40); wrong reasoning in the "why recompute the energy" comment; 0.234 citation -> Roberts, Gelman and Gilks (1997).

### Task 3 report points (explanations from today, for Jacob to write in his own words)
- Laplacian: lead with the plot, not the single mean (the few cusp samples dominate it). Quote the r^-5 scaling (h^4/r^5 from the h^4 psi^(6) term with psi ~ 1 - theta r near the cusp), the ~1e-10 minimum (same as Task 2.1, justifies reusing h), and the energy effect. Don't put Poisson error bars on it: the error is a deterministic function of r. Say in the caption the leftmost bins hold few samples.
- Chi-squared: quote chi-squared_nu, nu and p for both theta. Thinning 20 left correlation that inflated chi-squared (theta = 1, p = 0.02); thinning 40 brought both within the 5% level. More samples would not fix correlation-driven inflation.
- Descent: each step multiplies (theta - 1) by (1 - alpha); stopping rule leaves theta ~tol/alpha above 1; energy is quadratic at the minimum so this offset costs ~1e-10.
- Why recompute at fixed theta: descent energies are short noisy runs at a moving theta with reused seeds; not "the sampler hadn't settled" (burn-in handles that).
- 0.234 is the high-dimension limit (Roberts, Gelman and Gilks 1997); in 3D the optimum is somewhat higher, efficiency is flat for ~0.15 to 0.5, so call it a rule of thumb.
- The final error bar is tiny because E_L is almost constant at theta = 1 (zero-variance property).

## Task 4 (H2): what was done today
Changes Jacob pasted into `task_4/task_4_1.py` (ported from Task 3):
1. `generate_samples`: per-seed acceptance counters, `np.mean` of per-seed rates.
2. `laplacian`: integer stencil weights (-30, 16, -1)/(12h^2) in both electron blocks.
3. `average_energy(theta_1, theta_2, theta_3, q_1, q_2, samples, h)`: takes samples.
4. `get_ground_E_by_d`: samples once per separation, then `average_energy` and `draw_histogram(d, samples)` reuse them.
5. `draw_histogram(dist, samples)`: no longer reruns the descent and sampling.
6. Main block at the bottom: d = 1.4 test descent, then the scan call.

New file `task_4/task_4_optimise_sig.py`: sigma scan (0.5 to 3, 50 values, 4 seeds, 22,000 steps, theta = (1,1,1), d = 1.4, target 0.234). Result **sigma = 1.112** for all six coordinates, saved to `data/optimised_sigmas_task_4.txt` (three copies; loaded with `np.full((2, 3), ...)`). If rerun, line 28 must save `np.array([value])`.

Claude's checks on copies of Jacob's functions (not his folder):
- Acceptance at d = 1.4: sigma 1.571 gives 8 to 11%; 1.1 gives ~17%; 0.9 gives ~25% (at theta = 1.2, 0.5, 0.5). The Task 3 sigma is too big in 6D.
- Runtime: ~0.85 s per 22,000-step chain per seed; ~3.3 s per descent step with 4 seeds.
- One sigma for all six coordinates is fine: Metropolis is exact for any sigma, electrons are identical, and the cloud is roughly isotropic (slightly wider along the bond).

### d = 1.4 test descent (300 steps)
- Settings: alpha = 0.1, theta0 = (1, 1, 1), sigma = 1.112, 4 seeds, 22,000 steps per seed, thinning 50 (hard-coded on line 361).
- Thetas at the end: about 1.18, 0.45, 1.09. theta_2 x theta_3 ~ 0.49, close to the electron-electron cusp value 0.5.
- Energy trace (`theta_1_fig.png`, energy vs step): drifts from about -1.10/-1.12 to about -1.14 and looks flat from ~step 150. Step-to-step scatter ~+/-0.01 to 0.015 = statistical noise of ~1,800 samples per step, not lack of convergence. The window averages have not been computed yet (results were only printed).
- theta_2 and theta_3 wander along a flat valley (energy depends mainly on theta_2 theta_3), so they never settle to a point; the energy is insensitive to this. Judge convergence on the energy, quote thetas as mean +/- plain standard deviation over the averaging window (not standard error: successive steps are correlated).

### Scan as set up (lines 620 to 634, saved 22:23)
- d from 0.5 to 4, 20 separations; 300 descent steps; alpha 0.1; theta0 (1,1,1); long_run_N = 400,000; thinning 50; N_metropolis_samples = 22,000 (must be passed; default is 220,000).
- Seeds: 9 values `[34, -61, 78, -7, 53, -45, 91, -14, -88]`: first 4 for the descent, 5 for the long run.
- Saves `data/task_4_ground_energys.txt` (d, theta1-3, E, error) after every separation (checkpoint; unfinished rows are zeros). A new run overwrites it: rename before rerunning. Density plots go to `data/density_plot_for<d>.png`.
- Estimated time: ~18 min per separation, ~6 h total (plus 16 min for the test descent if it is still live).

### Suggested before the scan (not yet in the code)
- Line 492: average thetas over the last 100 steps, not 20.
- Line 361: thinning 20 in the descent (Metropolis steps are the cost either way; thinning 50 throws away samples and makes the gradient ~1.6x noisier).
- 200 steps per separation if the running average is flat by ~150 (scan ~4 h); ~12 separations over 0.8 to 3 is enough since the Morse fit only uses up to ~2.5.
- Comment out the d = 1.4 test (lines 608 to 618) once its plot is kept.
- Running average for the convergence plot: `np.convolve(results[:, 3], np.ones(20)/20, mode="valid")` plotted against `np.arange(19, len(results))`.

## Task 4: still to do, in order
1. Let the scan finish (check the saved file; drop all-zero rows before fitting).
2. Morse fit (Jacob deriving): gradient = -(2/nu) sum_i (E_i - V_i)/sigma_i^2 * dV_i/dp, partials multiplied inside the sum (currently `common_term + wrt_X`, wrong); results array sized (max_steps, 3); load `task_4_ground_energys.txt` instead of rerunning the scan (line ~566); load E_single from `data/best_energy_and_theta_forH.txt`; its own small alpha (~1e-6) or Newton.
3. Fit range up to ~2.5, justified; quote reduced chi-squared of the fit.
4. Errors: Hessian of the full chi-squared at the minimum; covariance = 2 H^-1; errors = sqrt of diagonal.
5. Compare r0 with ~1.4 and D with ~0.17; expect D ~0.14 (ansatz variational bias).
6. Report figures: Morse fit with points; one convergence plot at d = 1.4 (with running average); 2 or 3 density plots.
7. Optional validation: d = 10 should give ~-1.000.
8. Tidy: stale comments on lines ~415 ("div by theta", not done) and ~576 ("FIX THETA SCALING"); density filenames `f"{dist:.2f}"`; `if __name__ == "__main__":` guard; `task_4_optimise_sig.py` line 20 citation.

## Then
Write up Task 3 and Task 4, then the rest of the report (6 pages at 12 pt; ~2.5 pages left for Tasks 3 to 4, abstract, conclusion, references).

## AI-use statement: add from today
- Claude ran copies of Jacob's Task 3 and Task 4 functions to check sigma (3D recheck and 6D acceptance), runtimes and the end-to-end Task 3 pipeline.
- Claude supplied the before/after lines Jacob pasted (Laplacian error binning/plot, descent and final-energy fixes, Task 4 porting of the Task 3 changes, sample reuse in the scan, sigma-script fixes).
- Claude read and interpreted the Laplacian error plot and the d = 1.4 energy trace.
- The Morse partials were derived with Claude on 28 Nov; Jacob is re-deriving the fit gradient himself.

## One-liner: how to say the descent has converged
Single-step energies scatter by ~0.01 Ha (statistical noise from ~1,800 samples per step), so convergence is judged by comparing window-averaged energies, e.g. steps 150 to 200 against 250 to 300: if they agree to within ~0.002 Ha (well inside the scatter) the energy has stopped drifting, and the remaining motion of theta_2 and theta_3 is along a flat valley that does not change the energy. **Compute these two window means before quoting this; they have not been checked yet.**
