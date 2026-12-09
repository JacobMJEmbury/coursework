# VMC coursework: chat export, Wed 9 Dec 01:18 to 13:35 (figures session)

Follows `VMC chat export 2026-12-09 0115.md` (same folder). Paste or attach this to carry on in a new chat. Deadline **Fri 11 Dec 17:00** (Canvas: `CID_Project2_Report.pdf` + `CID_Project2_Code.zip`); own target Thu 10 Dec.

## Working rules (unchanged)
- Claude writes nothing in the coursework folder except `Claude outputs/`. Code goes in chat for Jacob to paste: line numbers, before and after, and an explanation of each change.
- Check the saved files before answering; compute numbers from his code and data, never guess.
- Report text in Jacob's own words. Previews in `Claude outputs/PREVIEW ...png` are for checking only; report figures must come from his own runs.
- **Breach to fix:** at 02:02 Claude ran `py_compile` on `task_3_1.py`, which wrote `task_3/__pycache__/task_3_1.cpython-310.pyc` into his folder (still there). Harmless, but delete it and keep all `__pycache__` out of the code zip. Syntax checks since then use `ast.parse` (writes nothing).

## The five report figures
1. Finite-difference error vs h (`task_2/task_2_1.py` -> `figure_2_1.png`, folder root)
2. Five-panel sampler histogram n = 0-4 (`task_2/task_2_2.py` -> `figure_2_2_hist.png`, root)
3. H projected density (`task_3/task_3_1.py` -> `histogram2Dplot.png`, root)
4. H2 projected density at one separation (`task_4/task_4_1.py`, run_main with d = 1.43 -> `data/density_plot_for1.43.png`)
5. Morse fit (`task_4/task_4_1.py`, run_2 -> `data/morse_fit_plot.png`)
Dropped: Laplacian median/mean relative error plot (`diff_error_plot_his_task3.png`); give its numbers in one sentence instead. Not used: `figure_2_2.png` (acceptance vs sigma), `convergence_plot.png`, `theta_1_fig.png`.

## Units (how they were derived; checked against the project script)
- **Task 2 (natural units).** x = x0 xi in eq. 5; divide by hbar*omega; both prefactors become 1 when **x0 = sqrt(hbar/(m_e omega))**, energy unit **hbar*omega** -> eq. 6, eigenvalues n + 1/2. Dimensions: [x] L, [m_e] M, [omega] T^-1, [hbar] ML^2T^-1, [E] ML^2T^-2, [psi] L^-1/2. So x, h, proposal sigma in x0; E, E_L, FD error in hbar*omega; rho(x) in 1/x0.
- **Tasks 3-4 (atomic units).** r = a0 rho; kinetic prefactor hbar^2/(m_e a0^2) = Coulomb prefactor e^2/(4 pi eps0 a0) gives **a0 = 4 pi eps0 hbar^2/(m_e e^2) = 0.529 Angstrom** (Bohr radius) and **E_h = 27.21 eV** (hartree) -> eq. 14; every Coulomb term in eq. 17 scales the same way. Lengths (d, r0, x, y) in a0; energies (E, D, E_single) in E_h; theta (H atom), theta1, theta3 in 1/a0; **theta2 dimensionless** (code line 72: exp(-theta2/(1+theta3 r12))); Morse a in 1/a0; projected density in a0^-2 (integrates to 1 electron for H, 2 for H2). Script values -0.5, ~1.4, ~0.17 are already in these units (1.4 a0 = 0.74 Angstrom; 0.17 E_h = 4.6 eV).
- Log-log axes: label the quantity with its units (the ticks show h itself), never "Log(h)". "Counts" is acceptable for raw histograms if the caption gives bin width and sample number.

## Jacob's chosen figure style (his decisions; do not re-argue)
- No titles (captions instead); panel labels "n = k" kept.
- figsize (6, 4.2) for single figures, axis labels 13 pt, ticks 8 pt (Fig. 2: 7 x 4.8 in, 13 pt, ticks 10). Colour bars "Counts". Morse keeps red/green points; y-label "Ground state energy ($E_h$)", x-label "Internuclear Separation $d$ ($a_0$)". Fig. 1 y-label "Mean |E - 1/2| (hbar omega)", x-label "Step size h (x0)". All save with dpi=300, bbox_inches="tight".
- Claude's one standing caveat: the report is two-column. A 6 in figure placed at \columnwidth (~3.4 in) is shrunk to ~57%: 13 pt -> ~7 pt, 8 pt ticks -> ~4.5 pt (too small). Either use `figure*` at full width or raise the ticks to ~12-13. Check with \showthe\columnwidth / 72.27.

## Overnight run (finished ~03:23)
- New: `figure_2_1.png` 02:51, `figure_2_2.png` 02:57, `figure_2_2_hist.png` 03:01, `histogram2Dplot.png` 03:23, `data/density_plot_for1.43.png` 03:15, `data/morse_fit_plot.png` 03:16, `data/decent_trace_for_d1.43`, `data/newton_mehtod.txt`.
- Task 3 rerun (main_run True) rewrote `optimal_theta.txt` / `best_energy_and_theta_forH.txt` at 03:00 (deterministic seeds; values unchanged: theta = 1.0000096, E = -0.50000004 +/- 4.3e-8).
- Morse refit identical: D 0.1388820, a 1.135822, r0 1.412770, chi2_red 0.736709. Newton now reaches |delta| = 2.5e-12 at step 7 (D 0.1388878, a 1.1359207, r0 1.4127401, chi2_red 0.7366926).
- d = 1.43 run (thinning 1): theta1 1.17914, theta2 0.50757, theta3 1.08107, E = -1.138194. **Its error bar (2.2e-4) is invalid** (strongly correlated samples) -- do not quote.
- **`data/task_4_ground_energys.txt` was overwritten** (it held the d = 10 validation: E = -0.999941 +/- 0.000035, theta1 1.000515). Recover: first copy the current file to `data/task_4_ground_energys_d1.43.txt`, then `git checkout HEAD -- data/task_4_ground_energys.txt`.

## Figure review of the overnight output (13:31)
- Fig. 1: correct labels/units; fine.
- Fig. 2: **supylabel "Counts" overlaps the n = 2 tick labels and supxlabel overlaps the n = 4 ticks**, because `fig.tight_layout()` (line ~379) runs before `fig.supxlabel/supylabel` (381-382). Fix: move `fig.tight_layout()` to after the two sup-labels, just before savefig. Replot needs a rerun (histogram data not saved).
- Fig. 3 (H): smooth, correct units. Good.
- Fig. 5 (Morse): correct orientation and units. Good.
- **Fig. 4 (H2 d = 1.43): grainy.** Cause, measured: with sigma = 1.112 (all components) the Metropolis acceptance at these thetas is **17%** (83% of steps repeat the previous configuration) and the integrated autocorrelation time of x1 is **~32 steps** (ACF < 0.05 after ~55). So thinning 1 just duplicates points: 2M stored configs are only ~60k independent ones, ~14% noise per peak bin at 150 bins. More bins with correlated samples cannot fix it.
- Fix agreed in chat (run5 block, see below): re-sample at the saved d = 1.43 thetas only (no gradient descent), 5 seeds x 1,000,000 steps, thinning 10, ~7 min; **use both the (x, y) and (x, z) projections of both electrons** (exactly the same distribution by cylindrical symmetry of the ansatz about the bond/x axis; say so in the caption); **80 bins over +/-3 (0.075 a0)**; save the samples. Preview (2 of 5 seeds, 0.75M steps each) in `Claude outputs/PREVIEW H2 d1.43 80 bins xy+xz ...png` already looks clean; final run has ~3.3x the steps.
- Separate issue to check against the report: if the report says the task-4 proposal width was tuned to ~44% acceptance, that is not true at the bond length (17%). Either correct the statement or justify.

## run5 block (given in chat; flags run_main/run_2/run3/run4 = False)
Loads `data/task_4_ground_energys_d1.43.txt` (after the copy above), sigmas from `optimised_sigmas_task_4.txt`, seeds [53, -45, 91, -14, -88], `generate_samples(..., 1000000, 10)`, np.save samples to `data/H2_density_samples_d1.43.npy`, hist2d of concatenated (x1,x2,x1,x2) vs (y1,y2,z1,z2), 80 bins, +/-3, his style (6 x 4.2, 13/8 pt, "Counts"), saves `data/density_plot_for1.43.png`.

## Run commands (each in its own terminal, from the coursework folder)
`cd ~/Desktop/coursework && python3 task_2/task_2_1.py` (and task_2_2, task_3_1, task_4_1). Relative savefig paths assume the coursework folder as working directory. Stop everything: `pkill -f task_`. Python reads a script once at start: edits after launch do not apply.
Speeds (Claude's test VM; Jacob's Mac similar for task 4, ~2x faster for task 3): task 2 ~76k steps/s, task 3 ~30k steps/s, task 4 ~12k steps/s; task-4 local energy ~0.35 ms each.

## Still to do
1. Fig. 2 tight_layout fix + rerun task_2_2 (~10-15 min); quote chi2_red from this run (printed).
2. H2 density: copy/restore files as above, add run5, run (~7 min).
3. Decide figure widths vs columns (see caveat).
4. Captions: Fig. 1 (n = 0, 1000 points on [-4, 4], slopes 1/2/4 and -2, optimum h and errors from his printout); Fig. 2 (200,000 samples per n, bin width 0.121 x0, chi2 in table); Fig. 3 (5M samples, 150 bins on +/-3, bin 0.04 a0, theta); Fig. 4 (d, samples, bins, xz+xy symmetry); Fig. 5 (error bars 0.0003-0.0023 E_h smaller than markers, 9 fitted points 0.7 <= d <= 2.5, chi2_red 0.737, nu 6, parameters with errors).
5. Delete the pycache file Claude created; commit (last commit 13.0, many files modified); everything from the 0115 export's to-do list still open.

## AI-use statement: add from this session
- Claude derived/checked the unit conventions (natural units, atomic units) against the script, reviewed all five figures, suggested axis labels, bin widths, sample sizes, figure sizes and fonts, and wrote example plotting code (density normalisation, run5/run6 blocks) and preview images.
- Claude measured sampler timings, acceptance (17%) and autocorrelation time (~32 steps) for the H2 sampler and proposed using the (x, z) projection by symmetry.
