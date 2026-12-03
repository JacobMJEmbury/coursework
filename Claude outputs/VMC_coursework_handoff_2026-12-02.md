# VMC coursework handoff — Jacob Embury, Computational Physics Project 2

**Written:** Wed 2 Dec 2026, about 18:00 (London). **Deadline:** Fri 11 Dec 2026, 17:00.
**Purpose:** paste or attach this file in a new chat so the assistant can carry on with no other context.
**How it was made:** from one long working session (chat + voice call) on 2 Dec, checked by two independent passes against the project script, the guidelines PDF and the code as it stood at 15:29 that day. "I" in Part B is the checking pass, not Jacob.

## Read this first: status in ten lines

1. Project 2, Variational Quantum Monte Carlo. Report limit is **six pages at 12 pt including everything**; 75% of the marks are for results and understanding, allocated task by task; only what is in the report counts.
2. Script sections 2.1 and 2.2 (Jacob calls them "task 1 and 2") have working code and results: `task_2/task_2_1.py` and `task_2/task_2_2.py`.
3. **Section 2.2 numbers and the histogram figure come from a run with seed 89 duplicated.** Replace one 89, rerun (40–50 min), then quote one consistent set of numbers.
4. Key 2.2 result: the energy offsets from n + ½ are the 5-point stencil bias, −(h⁴/180)⟨p⁶⟩, matched to within 2 standard errors for every n (A5, B3).
5. New on 2 Dec: the sampler-validation histogram figure (2×2 grid plus a wide n = 4 panel) now exists (`figure_2_2_hist.png`).
6. `task_3/task_3_1.py` (hydrogen) **does not run as it stands** (A6 item 4).
7. **Task 4 (H₂) has no results at all** and its Morse fit is broken (A6 items 1–3). This is the critical path.
8. Report writing has only just started: an introduction draft exists with feedback outstanding (B4). Plans for sections 1.1, units, 2.1 and 2.2 are in B3.
9. Extensions only after Tasks 3 and 4 are written up; shortlist in B6.
10. Jacob's folder is **read-only** for the assistant, the report must be in his own words, and he wants blunt, honest feedback (B1).

**Contents.** Part A: A1 project at a glance · A2 what the script asks · A3 folder map · A4 code state · A5 results so far · A6 bugs and loose ends · A7 discrepancies. Part B: B1 working rules · B2 report structure · B3 section plans (1.1, units, 2.1, 2.2) · B4 introduction draft · B5 Tasks 3–4 · B6 extensions · B7 references · B8 linked docs · B9 open items · B10 corrections.

---

# Part A — Brief, rules, code state and results

## A1. Project at a glance

Sources: `Computational_Physics_Projects_2026_Guidelines.pdf` (4 pp.) and `project2_Variational_QMC (2).pdf` (script pp. 8–11). Session notes dated Wed 2 Dec 2026.

| Item | Fact (source) |
|---|---|
| Module | Computational Physics 2026–27, lecturers James Owen and Boris Leistedt (both PDFs). Only one of Projects 1–3 is required. |
| Project | Project 2: Variational Quantum Monte Carlo (VMC); key topic Monte Carlo integration. |
| Weighting | Coursework = 50 % of module; exam 4 Jan 2027 (notes only; not in the PDFs). |
| Deadline | Friday 11 December 2026, 17:00. Late: pass mark only up to 24 h, zero after 24 h, unless mitigating circumstances lodged. Strict timekeeping. Jacob intends to submit Thu 10 Dec (notes). |
| Report file | Single PDF `CID_ProjectX_Report.pdf` (8-digit CID; X = 2), Canvas report link; checked by TurnItIn. A report TurnItIn cannot read (handwritten, text as images) is treated as not submitted; submitting a preliminary version early is recommended. |
| Code file | All code in one ZIP `CID_ProjectX_Code.zip`, separate Canvas link; checked by code-similarity software. |
| Length/font | **Six pages maximum including everything** (figures, captions, appendices, references); **12 pt**. Smaller font or > 6 pages ⇒ zero for presentation. Canvas templates match the rules (differ from lab templates). LaTeX recommended. |
| Marking | Organisation 10 %, Presentation 15 %, Results and understanding 75 %. Results marks are allocated per task in the script; give "evidence" of the "outcome" of each task. |
| What earns marks | Only the report. Code and its output earn nothing unless the numbers/plots appear in the report. No code blocks in the report (not marked); no raw printout. |
| Required elements | Abstract; aims; numerical methods; validation; results summary; discussion; conclusion. State methods not fully defined in the script and justify choices with results. |
| Figures | Numbered and referenced in text; labelled axes; legend if needed; fonts not tiny; meaningful captions (the PDF gives a long example); do not shrink to fit. Rubric also covers axis significant figures, sig. figs of results/errors, table and equation formatting, citations. |
| Extensions (extra work) | Paraphrase: only for students who have completed all tasks; extra work using techniques from the notes (non-examinable sections allowed) not used in the main tasks counts as further evidence of understanding. No percentage is stated in the PDF. |
| Extensions (deadline) | "the lecturers are not able to grant extensions"; mitigating circumstances go through the Department (Request for Mitigation Form, contact Senior Tutor first). |
| Plagiarism | Report text, code, results and plots must be his own; any help from others must be clearly acknowledged; no pre-packaged code for the main tasks; previous cohorts' submissions are in the checkers' databases. (Notes: AI help should be acknowledged; check departmental AI guidance.) |
| Reproducibility | ZIP must contain everything needed to run; README advised; running must be trivial for the marker, no "comment out line 15, uncomment line 27" instructions. |

## A2. What the script explicitly asks, section by section

Sections 3–4 are already in atomic units.

**§1.1 (eqs 1–4)** — written answers, no code:
- [ ] Why Monte Carlo integration is a good choice for eq. 1.
- [ ] What issues Newton–Cotes methods would face.
- [ ] Show analytically that eq. 1 becomes eq. 2: $\langle H\rangle\approx\frac1{N_s}\sum_i E_l(\mathbf R^{(i)})$, $\mathbf R^{(i)}\sim\rho$, with $\rho=|\psi|^2/\int|\psi|^2$ (eq. 3) and $E_l=H\psi/\psi$ (eq. 4).

**§2 (eqs 5–12)** — written answer:
- [ ] Dimensions of each variable/constant in eq. 5: $-\frac{\hbar^2}{2m_e}\psi''+\frac12m_e\omega^2x^2\psi=E\psi$.
- [ ] Rewrite in dimensionless form with natural units to obtain eq. 6: $H=-\frac12\frac{d^2}{dx^2}+\frac12x^2$.
- Given: $\psi_n=H_n(x)e^{-x^2/2}$, $E_n=n+\frac12$ (eq. 7); $H_0=1$, $H_1=2x$, $H_2=4x^2-2$, $H_3=8x^3-12x$, $H_4=16x^4-48x^2+12$ (eqs 8–12).

**§2.1 (eq. 13)** $E_l=-\frac1{2\psi}\psi''+\frac12x^2$:
- [ ] Investigate the effect of step size on the finite-difference error.
- [ ] Compare different-order approximations to the second derivative.

**§2.2 (eqs 2, 3, 7)** verify that $\psi_n$ have the correct energies:
- [ ] Generate $N_s$ samples from $\rho(x)$; any RNG method, but **explain why that method was chosen**.
- [ ] **Demonstrate the sampling algorithm works as intended.**
- [ ] Evaluate $E_l(x^{(i)})$; average per eq. 2.

**§3 / 3.1 Hydrogen (eqs 14–16)** $H=-\frac12\nabla^2-\frac1r$, ansatz $\psi=e^{-\theta r}$ (eq. 15), nucleus fixed at origin (Born–Oppenheimer):
- [ ] Minimise $\langle H\rangle$ w.r.t. $\theta$ with a course minimisation algorithm.
- [ ] Laplacian = sum of 3 second derivatives; **verify the 3D Laplacian implementation**.
- [ ] **Verify sampling from $\rho(\mathbf R;\theta)$ works in 3 variables.**
- Optional gradient (eq. 16): $\partial_\theta\langle H\rangle\approx\frac{2}{N_s}\sum_i\big(E_l(\mathbf R^{(i)})-\langle H\rangle\big)\frac{\partial_\theta\psi(\mathbf R^{(i)};\theta)}{\psi(\mathbf R^{(i)};\theta)}$.
- [ ] After optimising, compute the energy at fixed $\theta$; **say why this is necessary**.
- Reference: at the optimum the energy should be exactly −0.5.
- [ ] Plot the ground-state number density projected on the x–y plane as a 2D histogram (drop z; colour = counts).

**§4 / 4.1 H₂ (eqs 17–19)** $H=-\frac12\sum_{i=1}^2\nabla_i^2-\sum_{i,j}\frac1{|\mathbf r_i-\mathbf q_j|}+\frac1{|\mathbf r_1-\mathbf r_2|}+\frac1{|\mathbf q_1-\mathbf q_2|}$; ansatz (eq. 18) $\psi=\big[e^{-\theta_1(|\mathbf r_1-\mathbf q_1|+|\mathbf r_2-\mathbf q_2|)}+e^{-\theta_1(|\mathbf r_1-\mathbf q_2|+|\mathbf r_2-\mathbf q_1|)}\big]\,e^{-\theta_2/(1+\theta_3r_{12})}$:
- [ ] Ground-state energy and wavefunction for a range of separations $|\mathbf q_1-\mathbf q_2|$.
- [ ] For each separation, plot projected electron density (both electrons' (x, y) in one 2D histogram; example figure given).
- [ ] Fit energies to Morse (eq. 19): $V(r)=D\big(1-e^{-a(r-r_0)}\big)^2-D+2E_\text{single}$, $E_\text{single}$ = his own hydrogen energy from §3.
- [ ] Bond length = $r_0$, dissociation energy = $D$; compare with experiment ≈ 1.4 and ≈ 0.17; brief comment.

## A3. Folder map

On Jacob's machine: `/Users/jacobembury/Desktop/coursework` (**read-only for Claude**; Jacob edits his own code).

| Path | Contents / status |
|---|---|
| `Computational_Physics_Projects_2026_Guidelines.pdf`, `project2_Variational_QMC (2).pdf` | Rules; script. |
| `figure_2_1.png` | FD error vs h (from `task_2_1.py`). |
| `figure_2_2.png` | Acceptance vs σ for n = 0–4 (from `task_2_2.py`). |
| `figure_2_2_hist.png` | Histogram figure, n = 0–4 (from `task_2_2.py`). |
| `task_2/task_2_1.py` | **Script §2.1** (Jacob calls it "task 1"). |
| `task_2/task_2_2.py` | **Script §2.2** ("task 2"). |
| `task_3/task_3_1.py`, `task_3/task_3_1_optimise_sig.py` | §3.1 hydrogen; 3D σ tuning. |
| `task_4/task_4_1.py` | §4.1 H₂ (functions only). |
| `data/optimised_sigmas_task_3.txt` | 1.5714285714 ×3; written by `task_3_1_optimise_sig.py`, read by `task_3_1.py` and `task_4_1.py`. Current. |
| `data/sigmas_optimised.txt` | σ_opt 1.6939, 1.9694, 2.0612, 2.1531, 2.2449 (same values as current run). **Orphan**: no current file reads or writes it. |
| `data/red_chi_sqs_by_sig.txt` | n, σ_opt, χ²_ν = 0.938, 0.645, 1.338, 1.061, 0.912. **Stale** (differ from the current pasted run); orphan. |
| `Claude outputs/fd_error_vs_h.pdf` | **Claude-made** §2.1 figure (created 30 Nov 2026 per PDF metadata): slopes 1.00/2.00/4.00, h_opt 3.9e-6/1.0e-4/2.6e-3, round-off slope −2. |

Also on Jacob's machine (confirmed by a read-only listing at about 17:30 on 2 Dec): an empty `task_1/` (only `__pycache__`); a git repo whose last commit is "7.0" (1 Dec, 21:47), with today's edits uncommitted; `data/sigmas.txt` (old σ-scan table, 22 Nov); and in `Claude outputs/` the **Claude-written** `fd_error_plot.py` plus three test histogram PNGs from today's session. The three figures were moved from `task_2/` to the folder root today. File times on his machine: `figure_2_1.png` 12:46, `figure_2_2.png` 13:00, `figure_2_2_hist.png` 13:04, `task_2_2.py` 15:29. No file named `task_2_2_ext.py` exists although `task_2_2.py:248` refers to it (deleted in commit 7.0).

## A4. Code state, file by file

Common to all: plain procedural NumPy/matplotlib; module-level code, no `if __name__ == "__main__":`; same LCG `generate_cong` (a = 1664525, c = 1013904223, m = 2³², comment cites Wikipedia; exact in float64); Gaussian proposal `sampling_guassian` by rejection inside ±4σ (recursive; cuts 6.3e-5 of the Gaussian's mass); plain Metropolis (symmetric proposal); figures saved with relative paths (land in the current working directory) except Task 4 (saves to `data/`).

### `task_2/task_2_1.py` (168 lines) — runs as it stands (cheap)
- n = 0, ψ = e^{−x²/2}; `x = linspace(-4,4,1000)` (l.29); `hs = logspace(-15,0,1000)` (l.87).
- `forward_difference` (l.41): (ψ(x+2h) − 2ψ(x+h) + ψ(x))/h². `central_difference_3_points` (l.52). `central_difference_5_points` (l.63): **integer weights** (−30, 16, −1)/(12h²) (l.71).
- `check_error` (l.78): mean over x of |E_L − ½|. Argmin per method printed (l.96); output pasted at l.129–133.
- Plot l.110–118 → `figure_2_1.png`; title "Dependance" (l.110), axis labels "Log(h)"/"Log(errors)" (l.114–115) on log axes.
- `determine_gradient` (l.147): two-endpoint slope between argmin+50 and len−50; round-off slope l.161–165.
- Comment l.123 gives forward error as h·f'' (should be h·f''').

### `task_2/task_2_2.py` (428 lines) — runs as it stands; ~40–50 min (notes)

| Function (line) | Role |
|---|---|
| `hermite`, `psi(n,x)`, `P_x` (7–31) | Unnormalised ψₙ and \|ψₙ\|² |
| `metropolis_step` (67) | One step; per-seed counts; acceptances counted once count ≥ N_burn |
| `generate_N_metropolis_points` (98) | One chain, drops burn-in; returns a string if N_burn ≥ N (l.103) |
| `generate_samples` (125) | One chain per seed, thinning `[::20]` (l.132); writes mean acceptance to `sigma[index,1]` (l.135) |
| `optimise_sigma` (142) | 50 σ in `linspace(0.5,5,50)` (spacing 0.0918); picks acceptance closest to 0.44 |
| `check_samples_confirm` (155) | 100 bin centres `linspace(-6,6,100)`, nearest-centre binning; trapezium normaliser on `linspace(-50,50,1000)`, 20-point trapezium per bin; variance = E; mask E ≥ 5; ν = kept bins − 1; returns `(red_chi_sq, bins, E)` (l.223) |
| `confirm_samples_for_each_n` (227), `optimise_sigma_for_each_n` (237) | Loops over n = 0–4 |
| `generateData` (250), `central_difference_5_points` (255; integer weights l.263) | Samples for energies; stencil |
| `find_local_energies` (267), `average_energies` (273), `find_mean_and_std` (279) | E_L, mean, s/√N |

Parameters: `seeds` (l.296) = 20 entries `[63,-72,-94,89,-30,-38,-43,-65,88,-74,73,89,39,-78,51,8,-92,-93,-77,-45]` — **89 at index 3 and 11**; comment l.295 says "10". `no_of_points = 10000` (l.299), `x0 = -1.5` (l.302), `N_burn = 2000` (l.305), `N = 10000·20/20 + 2000 = 12000` steps per seed (l.311) → 500 thinned per seed, 10 000 per n (energies and σ scan). `N_red_chi = 202000` (l.341) → 10 000 per seed, 200 000 per n. `h = 0.0026146732118010867` (l.383).

Flow: σ scan (l.313) → `figure_2_2.png` (l.322–336) → print σ_opt → χ² for each n (l.345) → histogram figure (l.353–376: 2×2 + full-width n = 4, figsize (7, 4.8), x-limits ±3 for n ≤ 1 and ±4 otherwise, label fontsize 10, tick labelsize 9, titles "n = k" fontsize 12) → `figure_2_2_hist.png` → energies (l.387–404). Output of a full run pasted at l.410–428. No data files are written.

### `task_3/task_3_1.py` (399 lines) — **does not run**

| Function (line) | Role |
|---|---|
| `metropolis_step` (56) | All 3 coordinates proposed at once, per-coordinate σ |
| `generate_samples` (99) | Default N = 220 000 per seed, thinning 20; acceptance totals accumulate across seeds (l.100–109) |
| `check_samples_confirm` (131) | Radial χ² with 4πr² shell factor, bins `linspace(0,10/θ,100)`, E ≥ 5 — defined, never called |
| `laplacian` (195) | 5-point per coordinate, fractional weights −15/6, 4/3, −1/12 (l.216–218) |
| `check_lapacian`, `check_lap_on_N_points` (228–249) | Mean \|Δ∇²ψ\|/ψ vs exact e^{−θr}(θ² − 2θ/r) |
| `compute_energies` (262), `avg_energy_given_theta` (267) | E_L; mean and s/√N |
| `compute_expected_hamiltonian_derivitive_wrt_theta` (290) | Eq. 16 with ∂θψ/ψ = −r (l.308) |
| `grad_decent` (316) | Stops when \|Δθ\| < tol or max steps; σ scaled σ/θ (l.330) |

Also: loads `data/optimised_sigmas_task_3.txt` (l.121); `h_optimised` = §2.1 value (l.251); l.5 "theta = pi for testing" leftover.

Triple-quote trace: l.341–349 is a string holding initial θ (2π·LCG(327) = 2.2795) and the `grad_decent(alpha=0.1, max 100, tol 1e-4, seeds [1,2,-1,-2], N_burn 2000, r0 [1,2,1.5], N=22000)` call. **L.350–353 are live** (`plt.plot(results…)`) ⇒ `NameError`. L.354–362 is a string (includes `optimal_theta = …`); **l.363–367 live** (final fixed-θ run, seeds `[1,2,-1,-2,-3,3,-4]`, N = 85 714 per seed ≈ 29 300 samples); l.368–399 a string (density block: 3 M samples, `hist2d` bins 300, ±2.5, `plt.show()` only). Strings and code are swapped relative to intent.

### `task_3/task_3_1_optimise_sig.py` (29 lines) — **does not run** (imports `task_3_1`, l.2, which executes and crashes)
`optimise_sigma` (l.7): forces θ = 1 (l.8); σ grid `linspace(0.5,3,50)`; `generate_samples(..., N=22000)` with seeds `[1,-1,2,-2]`, r0 [1,2,1.5], N_burn 2000; picks acceptance closest to 0.234; comment l.22 cites "gelman, robers, gilts... 1997". Saves `data/optimised_sigmas_task_3.txt` (l.29). Result 1.5714 = grid point 21.

### `task_4/task_4_1.py` (605 lines) — imports and defines functions; **executes nothing** (only loads the σ file, l.137, and sets `seeds = [1,-1,2,-2,7,17,23,-3]`, l.549)

| Function (line) | Role |
|---|---|
| `psi` (10), `metropolis_step` (63), `generate_samples` (113) | Eq. 18; all six coordinates moved together, σ a 2×3 array; thinning 20; acceptance across seeds |
| `laplacian` (220) | 5-point per coordinate, fractional weights (l.246–248, 272–274); 26 ψ calls, 25 distinct |
| `compute_local_energy` (320), `average_energy` (333) | All Coulomb terms incl. 1/\|q₁−q₂\| |
| `compute_expected_hamiltonian_derivitive_wrt_thetas` (359) | ∂lnψ/∂θ₁ (l.381), −1/(1+θ₃r₁₂) (l.382), θ₂r₁₂/(1+θ₃r₁₂)² (l.383) — correct |
| `grad_decent` (403) | Fixed number of steps, no tolerance |
| `get_ground_E_by_d` (474) | Nuclei at (∓d/2,0,0); descent with seeds[0:4]; θ = mean of last 20 steps (l.492); long run with seeds[4:]; saves `data/task_4_ground_energys.txt` each iteration (l.502) |
| `draw_histogram` (507) | Both electrons, 200 bins, ±4, colourbar; saves `data/density_plot_for{d}.png` |
| `morse_potential` (554), `partial_of_red_chi_squared_wrt_param` (560), `grad_decent_for_morse_fit` (569) | Morse fit (broken, see A6) |

Commented test blocks: l.434–437, l.442–468 (α = 0.5, 50 steps, σ = 0.9 everywhere, mean of last 15).

## A5. Results obtained so far

**§2.1** (pasted output, `task_2_1.py` l.129–133; Claude's PDF gives slopes 1.00/2.00/4.00; notes give fitted 1.000/2.000/3.997):

| Stencil | Order | h_opt (measured) | Min mean error | Model h_opt ≈ ε^{1/(p+2)} | Model min error ≈ ε^{p/(p+2)} |
|---|---|---|---|---|---|
| Forward | 1 | 3.93e-6 | 1.33e-5 | 6.0e-6 | 6.0e-6 |
| 3-point central | 2 | 1.05e-4 | 1.69e-8 | 1.2e-4 | 1.5e-8 |
| 5-point central | 4 | **2.6147e-3** | 3.93e-11 | 2.5e-3 | 3.6e-11 |

ε = 2.2e-16. An independent re-implementation (scratch) reproduces all three h_opt exactly and the minimum errors to within 6 % (3.70e-11 for 5-point; round-off is evaluation-order dependent). Chosen: 5-point, h = 0.0026146732118010867.

**§2.2** (pasted output, `task_2_2.py` l.412–426; this run **includes the duplicated seed 89**):

| n | σ_opt | χ²_ν (200 000 samples) | ⟨E⟩ − (n+½) | s/√N (N = 10 000) | ratio |
|---|---|---|---|---|---|
| 0 | 1.694 | 1.083 | −1.973e-13 | 1.630e-13 | −1.2 |
| 1 | 1.969 | 1.093 | −3.467e-12 | 2.711e-13 | −12.8 |
| 2 | 2.061 | 1.169 | −1.286e-11 | 3.623e-13 | −35.5 |
| 3 | 2.153 | 0.958 | −2.980e-11 | 6.724e-13 | −44.3 |
| 4 | 2.245 | 0.963 | −6.264e-11 | 1.141e-12 | −54.9 |

Interpretation (from notes, checked numerically): offsets are the 5-point truncation bias, $\Delta E=-\frac{h^4}{180}\langle p^6\rangle_n$, $\langle p^6\rangle_n=\frac58(4n^3+6n^2+8n+3)$, from the stencil error $-\frac{h^4}{90}\psi^{(6)}$ and $\int\psi\,\psi^{(6)}=-\langle p^6\rangle$. Recomputed: h⁴/180 = 2.5966e-13.

| n | ⟨p⁶⟩ | Predicted bias | Measured | (Measured − predicted)/(s/√N) |
|---|---|---|---|---|
| 0 | 1.875 | −4.869e-13 | −1.973e-13 | +1.78 |
| 1 | 13.125 | −3.408e-12 | −3.467e-12 | −0.22 |
| 2 | 46.875 | −1.217e-11 | −1.286e-11 | −1.90 |
| 3 | 118.125 | −3.067e-11 | −2.980e-11 | +1.30 |
| 4 | 241.875 | −6.280e-11 | −6.264e-11 | +0.14 |

All within 2 standard errors. Statistical error is tiny because E_L is constant for an exact eigenstate (zero variance); the energy test therefore does not validate the sampler — the histogram/χ² does.

**§3 hydrogen** — none reproducible from current files (script does not run, nothing saved). From notes only:

| Quantity | Value | Provenance |
|---|---|---|
| Laplacian check, mean \|Δ∇²ψ\|/ψ | 1.15e-7 | Comment `task_3_1.py` l.254; the call on l.253 uses θ = π |
| σ per coordinate (θ = 1), target 23.4 % | 1.5714 | `data/optimised_sigmas_task_3.txt` |
| θ after descent (α = 0.1) | 1.0010 in 68 steps | Notes: Claude rerun, 27 Nov |
| E at fixed θ | −0.499985 ± 0.000006 (2.6σ from −0.5) | Notes: 27 Nov; residual autocorrelation ~0.19 after thinning ⇒ error bar ~20 % small |

**§4 H₂** — **no results exist**: no `task_4_ground_energys.txt`, no density plots, no Morse fit. Notes only (27 Nov validation with his functions): electron-swap symmetry OK; helium limit (θ₁ = 27/16, θ₂ = 0) −2.843 ± 0.015 vs −2.848; separation 10 gives −1.0001 vs −1.000. Notes' expectations (not results): D ≈ 0.14, thinning 20 leaves correlation 0.25–0.45, prototype Morse χ²_ν = 28 over 0.8–4.0.

## A6. Known bugs and loose ends

**Critical (wrong numbers, crash, or missing results)**
1. **Task 4 has no results** and is the critical path (75 % results marks are per task; only the report counts).
2. **`task_4_1.py` l.560–567 Morse gradient wrong.** It returns `common_term + wrt_X`, where `common_term` is a scalar and `wrt_X` an array over separations; result has shape (3, N_d), so l.585 fails to broadcast against the 3-vector (or silently mis-broadcasts if N_d = 3). Correct, with $\chi^2_\nu=\frac1\nu\sum_i\frac{(E_i-V_i)^2}{\sigma_i^2}$, ν = N_d − 3:
   $\frac{\partial\chi^2_\nu}{\partial p}=-\frac2\nu\sum_i\frac{E_i-V_i}{\sigma_i^2}\frac{\partial V_i}{\partial p}$, with $\frac{\partial V}{\partial D}=(1-e^{-a(r-r_0)})^2-1$, $\frac{\partial V}{\partial a}=2D(r-r_0)e^{-a(r-r_0)}(1-e^{-a(r-r_0)})$, $\frac{\partial V}{\partial r_0}=-2Da\,e^{-a(r-r_0)}(1-e^{-a(r-r_0)})$ (the three partials in the code, l.563–565, are correct).
3. `grad_decent_for_morse_fit` l.577: `results` has N_d rows but is indexed by step up to `max_number_of_steps` (l.587) ⇒ IndexError when steps > N_d. It also re-runs the whole separation scan (l.575) instead of loading saved data, reuses the VMC α and step count, takes `E_single` as an argument with no source, and gives no parameter errors on r₀, D.
4. **`task_3_1.py` does not run** (NameError at l.350; triple quotes l.341/349/354/362/368/399 out of step); hence `task_3_1_optimise_sig.py` also fails on import. The radial χ² check (l.131) is never called, so no 3D sampling validation number exists.
5. **Duplicated seed 89** (`task_2_2.py` l.296, indices 3 and 11): two identical chains (5 % of samples are copies); expected to inflate χ²_ν by ≈ (18+4)/20 = 1.1 and understate errors. All §2.2 numbers and the histogram were made with it. Comment l.295 says "10".

**Should fix**
6. `task_3_1.py`: final run (l.363) reuses 4 of 7 optimisation seeds and passes σ without /θ; density block (l.384) asks for 3 M samples (comment says 0.3 M; ~60 M pure-Python steps), no savefig, colourbar or units.
7. Acceptance counts carried across seeds in `task_3_1.py` (l.100–109) and `task_4_1.py` (l.114–125): later seeds' burn-in steps counted.
8. First radial bin (`task_3_1.py` l.140, 169) is centred at 0 and integrates over r ∈ [−Δr/2, Δr/2].
9. 6D proposal σ not tuned (`np.full((2,3),0.9)` in test calls; loaded `base_case_optimised_sigmas` unused in Task 4; "FIX THETA SCALING" l.583); thinning 20 in 6D likely insufficient (notes).
10. Stencil weights inconsistent: integer in `task_2_1.py` l.71 and `task_2_2.py` l.263; **fractional** (−15/6, 4/3, −1/12) in `task_3_1.py` l.216–218 and `task_4_1.py` l.246–248, 272–274. Fractional weights sum to −1.4e-16 in float64 ⇒ +1.0e-11 offset per coordinate in E_L (negligible vs statistical errors there, but inconsistent).
11. Reproducibility: no README or per-task entry point; Task 3 needs un-commenting; figures save to the CWD; Task 4 descent has no convergence test.
12. Runtime waste in `task_2_2.py`: `find_mean_and_std` samples twice (l.283, 285); histogram loop (l.357) re-runs the full χ² sampling already done at l.345.

**Cosmetic**
13. `task_2_1.py`: labels "Log(h)"/"Log(errors)" (l.114–115) and the y quantity undefined; "Dependance" (l.110); comment l.123 h·f'' → h·f'''; two-point slopes (l.155, 164) instead of a fit; shadowing `max`/`min`.
14. `task_2_2.py`: `return "this is not gunna work"` (l.103; same in Task 3 l.90, Task 4 l.104) should raise; chat-style pasted comments l.195–212; stale comments l.252 ("x4 … 4 seeds"), l.341 ("10000 x 10"), l.248 (non-existent `task_2_2_ext.py`); `sigmas_opt = red_chi_sqs_by_sig[:,1:3]` (l.379) is a view, so acceptance rates overwrite the χ² column; LCG comment cites Wikipedia.
15. `task_3_1.py` l.5 "theta = pi" leftover; `task_3_1_optimise_sig.py` l.22 citation should be Roberts, Gelman & Gilks (1997) for 0.234.

**Figure problems against the guidelines**
- `figure_2_1.png`: log-log V curves, minima ≈4e-6, 1e-4, 2.6e-3, shared round-off slope −2. Wrong axis labels ("Log(h)"/"Log(errors)"), error quantity undefined, title typo, in-figure title; left half is three overlapping lines over 15 decades (wasted space).
- `figure_2_2.png`: acceptance (%) vs σ, n = 0–4, dashed 44 % and σ_opt lines. Readable; "Sigma" should be σ (proposal width); pink low contrast; in-figure title.
- `figure_2_2_hist.png`: 2×2 + wide n = 4; bars = counts, black line = expected counts; close agreement. No key for bars vs line; χ²_ν not shown; pink low contrast; expected curve is straight segments between bin centres (kinked n = 4 peaks); duplicate-seed run. Fonts ≈ 9–10 pt at 7 in: readable only full-width (`figure*`).

## A7. Discrepancies found between the session notes and the files

1. `data/sigmas_optimised.txt` and `data/red_chi_sqs_by_sig.txt` are not written or read by any current code. Their file dates are 22 Nov (4-seed era); the σ values equal the current run's, the χ² values differ. Treat both as stale.
2. The "gelman, robers, gilts 1997" comment is in `task_3_1_optimise_sig.py` l.22, not `task_3_1.py`.
3. The H₂ Laplacian makes 26 ψ calls (the centre value is evaluated twice; 25 distinct), not 25.
4. The hydrogen Laplacian error of 1.15e-7 was measured with θ = π (the commented call on l.253), not θ = 1.
5. Two Morse-fit defects and three Task 3 defects were found beyond those raised in the session; they are in A6 (items 3, 4 and 6).

---

# Part B — Working rules, report decisions and open items

## B1. How to work with Jacob — working rules

Instructions to the next assistant:

1. **His coursework folder is read-only to you.** On his Mac it is `/Users/jacobembury/Desktop/coursework`. His words: "DO NOT make any changes to the folders I have provided." Read files only. Run tests on copies in your own workspace. Never edit, add or delete anything in his folder.
2. **Hand code over in chat for him to paste.** Write it "in the style I have written my current code": plain procedural numpy/matplotlib, his function and variable names (e.g. `check_samples_confirm`, `sigmas_optimised`, `N_burn`), and his comment style. Do not refactor into classes or bring in new libraries.
3. **Be honest and realistic. Do not reassure him without a reason.** If something is wrong, say so plainly and fairly. If he has not acted on an issue that was raised, raise it again. The duplicated seed (B9 item 2) was raised three times and is still unfixed.
4. **Derivations:** step by step, and justify every substitution. Use precise academic prose ("It follows that", "Hence"), not "it is seen that".
5. **The report must be in his own words.** It goes through TurnItIn, and plagiarism rules apply. Give plans, facts, formulas, corrections and critiques of his drafts. Never write report paragraphs for him to paste.
6. **AI acknowledgement.** The guidelines PDF says "Any help from your colleagues or others must be clearly acknowledged". He should acknowledge AI help in the report and check the department's AI-use guidance. `Claude outputs/fd_error_plot.py` (and `fd_error_vs_h.pdf`) were written by Claude. The PDF also says "No pre-packaged code to perform the main project tasks must be used; it must all be written by you". *Handoff note, not decided on the call:* the 2.1 figure in the report should therefore come from his own `task_2_1.py`, or the help should be acknowledged.
7. **Runtime.** A full run of `task_2_2.py` takes about 40–50 min. It is pure-Python Metropolis, and the σ scan is about 60% of the time. Plan reruns; do not suggest them casually.
8. **Dates.** The deadline is Fri 11 Dec 2026, 17:00. Jacob is aiming for Thu 10 Dec. The exam is on 4 Jan 2027. This session was Wed 2 Dec.

## B2. Report structure agreed

**Hard limits (checked against the guidelines PDF).** Six pages maximum, in 12 pt. The limit covers figures, captions, appendices and references. A smaller font or going over six pages gives zero for presentation. File names: `CID_Project2_Report.pdf` and `CID_Project2_Code.zip`. Marks are Organisation 10%, Presentation 15% and Results & understanding 75%. Only the report is marked: code output that is not in the report earns nothing. No code blocks and no raw printout in the report. Every figure must be numbered, referred to in the text, readable when printed (do not shrink it) and have a meaningful caption.

Jacob writes in LaTeX, apparently with IEEEtran (`\IEEEPARstart`). IEEEtran defaults to 10 pt, so he must set `12pt` explicitly. It is not yet confirmed whether this is the Canvas template.

**Skeleton:**

| Part | Content |
|---|---|
| Abstract | — |
| Introduction | Global aims and techniques, stated once (B4) |
| §1.1 | Theory: why Monte Carlo, the Newton–Cotes problems, derivation of eq. 2 |
| §2 | Oscillator, including units (about four lines) |
| §2.1 / §2.2 | Local energy and step size / sampling and energies |
| §3 | Hydrogen |
| §4 | H₂ and the Morse fit |
| Extension | Only if done (B6) |
| Conclusion | One overall conclusion. No per-task conclusions: each task section ends with a line or two of discussion |
| References | These count toward the six pages |

**Each task section follows the same pattern:** a one-sentence aim; method plus "choices made and parameters chosen" (Jacob's own heading), each with a justification; validation; results with errors; brief discussion.

**"Evidence of the outcome" (guidelines wording).** The *outcome* is the answer to the task. The *evidence* is what shows the marker it is right.
- 2.1: outcome = the 5-point stencil at $h = 2.6\times10^{-3}$; evidence = the log-log error plot and the fitted slopes.
- 2.2: outcome = the five energies with errors; evidence = the histograms against $\rho_n$ and the reduced χ² values.

**Methods the script does not define, each needing a sentence.** The PDF: "State the numerical methods used if not fully defined in the script":
- his own LCG;
- the Gaussian proposal drawn by rejection;
- trapezium integration for the expected bin counts;
- the χ² test with the $E\ge5$ cut;
- thinning plus multiple chains.

**Equations policy.** Standard course methods are named, given their parameters, and cited to the notes or a reference, without derivation. The PDF backs this: "use plain text or reference the lecture notes". The equations that *are* written out:
- the derivation of eq. 2, which the script asks for;
- the three stencil formulas with their leading error terms, plus one sentence saying they come from Taylor expansion about $x$, combining points to cancel lower orders. No full derivations: Jacob derived the forward and 5-point formulas himself but should only state them;
- the stencil-bias formula in 2.2;
- the Morse equation, in the main text. Appendices count toward the page limit, so nothing goes in an appendix.

**Page budget:** §1–2 about 1.5–2 pages, so that §3–4 have room.

**Figures and tables for §1–2:**

| Item | Content | Notes |
|---|---|---|
| Fig. (2.1) | Log-log error vs $h$ for the three stencils | Fix before use: axes say "Log(h)"/"Log(errors)" on log axes → label them $h$ and mean $\lvert E_L-\tfrac12\rvert$; title typo "Dependance" |
| Table (2.1) | For each stencil: fitted slope, measured $h_\text{opt}$ and minimum error, model predictions | Numbers in B3 |
| Fig. (2.2, priority) | Histogram figure (see below) | This is the figure the task asks for ("demonstrate that your random sampling algorithm works") |
| Fig. (2.2, optional) | Acceptance vs σ (`figure_2_2.png`, five curves) | His σ-tuning justification. Drop it first if space is short |
| Table (2.2) | Per $n$: $\sigma_\text{opt}$, reduced χ² (with ν and p), $\langle E\rangle-(n+\tfrac12)$, $\sigma/\sqrt N$, predicted bias | The reduced χ² values are **no longer in the figure titles**, so they go here or in the caption |

**Agreed histogram-figure design (notes §5):**
- Layout: $n=0$–3 in a 2×2 grid, with $n=4$ across the full width underneath. `figsize=(7, 4.8)` in, i.e. full text width and just under half an A4 page. It must span both columns (`figure*`).
- Labels: titles just "n = 0" etc. at fontsize 12; "x (dimensionless)" under every panel; y label "Counts".
- Content: bars = binned counts (100 bins on [−6, 6]); black line = expected counts. The figure is from the full run, about 200 000 samples per $n$.
- x-limits: Jacob's own choice is ±3 for $n=0,1$ and ±4 for $n=2,3,4$. I checked that this cuts at most 0.06% of the probability (worst case $n=4$: 0.060%; there the curve is still 0.56% of its peak at ±4, so ±4.5 is an option). Claude's alternative was $\sqrt{2n+1}+2$.
- Suggested but not adopted: `np.savetxt` of (bin centre, counts, expected) for each $n$, so that restyling needs no rerun.

## B3. Section-by-section content plan

All numbers below come from the **current run, which includes the duplicated seed 89**. They must be replaced by one consistent set from the rerun (B9 item 2).

### §1.1 Calculating ⟨H⟩

**What the script asks** (checked against the PDF): "Why do you think this is a good choice? What issues would Newton-Cotes methods face?" and "show analytically that the expectation value … can be written as eq. 2".

**Points to make:**

- **Monte Carlo** error $\propto N^{-1/2}$ in any dimension $D=Nd$.
- **Newton–Cotes** (fixed-step quadrature, Ch. 5 of the notes: trapezium with global $O(h^2)$, Simpson $O(h^4)$, Romberg built on these, midpoint as the open rule).
  - With $h\propto N^{-1/D}$, an order-$p$ rule has error $\propto N^{-p/D}$. Trapezium gives $N^{-2/D}$ and Simpson $N^{-4/D}$, so Monte Carlo wins above $D=4$ and $D=8$ respectively (set $p/D=\tfrac12$). I checked these crossovers.
  - A grid needs $M^D$ points.
  - The infinite domain must be cut.
  - Most grid points sit where $|\psi|^2\approx0$.
  - The Coulomb cusps break the smoothness the error estimates assume.
- **Derivation of eq. 2.** Write $\psi^*H\psi = |\psi|^2\,(H\psi/\psi)$. Then
  $\langle H\rangle=\int\rho(R)E_L(R)\,dR$ with $\rho=|\psi|^2/\int|\psi|^2$, and the law of large numbers gives $\langle H\rangle\approx N_s^{-1}\sum_i E_L(R^{(i)})$ for $R^{(i)}\sim\rho$. The central limit theorem gives the error $\sigma_{E_L}/\sqrt{N_\text{eff}}$. $E_L$ is unchanged if $\psi$ is rescaled, so the unnormalised Hermite functions are fine.
- **Set-ups worth a clause:** the zero-variance property (leads into 2.2) and the variational principle $\langle H\rangle\ge E_0$ (leads into §3).

### §2 Units (start of §2) — include, about four lines, no table

**What the script asks:** "What are the dimensions of each variable/constant? By using natural units, rewrite the Schrödinger equation in dimensionless form", giving eq. 6.

**Give dimensions (M, L, T), not SI units, in one inline sentence:** $[x]=\mathrm L$, $[m_e]=\mathrm M$, $[\omega]=\mathrm T^{-1}$, $[\hbar]=\mathrm{ML^2T^{-1}}$, $[E]=\mathrm{ML^2T^{-2}}$, $[\psi]=\mathrm L^{-1/2}$ (1D normalisation). $\psi$ appears once in every term, so its dimension cancels and it needs no rescaling.

**Nondimensionalisation** (I verified it symbolically):
1. $-\dfrac{\hbar^2}{2m_e}\dfrac{d^2\psi}{dx^2}+\tfrac12 m_e\omega^2x^2\psi=E\psi$ (eq. 5).
2. Substitute $x=x_0\xi$ with $x_0=\sqrt{\hbar/(m_e\omega)}$ (dimensions: $\sqrt{\mathrm{ML^2T^{-1}}/(\mathrm{M\,T^{-1}})}=\mathrm L$), and $E=\hbar\omega\,\epsilon$. Then $d^2/dx^2=x_0^{-2}\,d^2/d\xi^2$.
3. This gives $-\dfrac{\hbar^2}{2m_e x_0^2}\psi''+\tfrac12 m_e\omega^2x_0^2\xi^2\psi=\hbar\omega\,\epsilon\,\psi$, where $\hbar^2/(m_ex_0^2)=\hbar\omega$ and $m_e\omega^2x_0^2=\hbar\omega$.
4. Divide by $\hbar\omega$: $-\tfrac12\psi''+\tfrac12\xi^2\psi=\epsilon\psi$. This is eq. 6, once $\xi$ is renamed $x$.

**Pitfalls:**
- Jacob originally had the scales inverted: $x_0=\sqrt{1/(m\omega)}$ and $E_0=1/(\hbar\omega)$. He has corrected them. The rule: physical quantity = dimensionless number × a scale that carries the units.
- He may use any symbol for the dimensionless energy, but it must match the script's eq. 6 notation consistently.
- "Why dimensionless?" is **not asked**. At most one clause: quantities become order one in units of $\hbar\omega$ and the oscillator length, so "$h=2.6\times10^{-3}$ is small" means something, and the results hold for any $m_e$ and $\omega$.
- His original reason ("double precision loses accuracy with physical constants") is **wrong**. A double is 64 bits with a 53-bit mantissa (about 16 significant figures), and floating-point error is *relative*. Overflow and underflow are only theoretical risks here ($\hbar^2\sim10^{-68}$ against a limit of about $10^{-308}$), so "avoids the risk of" is the strongest wording allowed.
- Tasks 3–4 are already dimensionless in the script (atomic units: bohr, hartree). No conversion back is needed: the script's comparison values (−0.5, ≈1.4, ≈0.17) are in the same units. State the units once per section.

### §2.1 Local energy and step size

**What the script asks:** "Investigate the impact of step size on the numerical error of the finite difference scheme. How do different order approximations to the second derivative compare?" ($n=0$ only in his code.)

**Jacob's outline:** finite differences; the three formulas; a table of the best $h$ for each method; the plot; slopes tied to the error orders; choose the 5-point stencil and say why.

**Formulas** (I checked the leading terms by series expansion):
- Forward: $\dfrac{f(x+2h)-2f(x+h)+f(x)}{h^2}=f''+h f'''+O(h^2)$.
- 3-point central: $\dfrac{f(x+h)-2f(x)+f(x-h)}{h^2}=f''+\dfrac{h^2}{12}f^{(4)}+O(h^4)$.
- 5-point central (integer weights): $\dfrac{-f(x+2h)+16f(x+h)-30f(x)+16f(x-h)-f(x-2h)}{12h^2}=f''-\dfrac{h^4}{90}f^{(6)}+O(h^6)$.

**Additions agreed on the call:**
- Define the error metric: the mean of $|E_L-\tfrac12|$ over 1000 points with $x\in[-4,4]$, for `h = logspace(-15, 0, 1000)`.
- Mention the round-off slope of −2 (round-off $\sim\varepsilon/h^2$), which explains the V shape.
- Sharpen the "why": round-off grows as $1/h^2$, so a stencil whose optimum sits at larger $h$ suffers less of it.
- Say "accuracy", not "precision".
- **Model to build around:** total error $\approx A h^p + B\varepsilon/h^2$. Minimising gives $h_\text{opt}\propto\varepsilon^{1/(p+2)}$ and minimum error $\propto\varepsilon^{p/(p+2)}$, with $\varepsilon=2.2\times10^{-16}$. The predictions take the prefactors as 1, so they are order-of-magnitude only.

| Stencil | $p$ | Fitted slope | Measured $h_\text{opt}$ | Predicted $h_\text{opt}$ | Measured min error | Predicted min error |
|---|---|---|---|---|---|---|
| Forward | 1 | 1.000 | 3.93e-6 | 6.1e-6 | 1.33e-5 | 6.1e-6 |
| 3-point | 2 | 2.000 | 1.05e-4 | 1.2e-4 | 1.69e-8 | 1.5e-8 |
| 5-point | 4 | 3.997 | 2.6147e-3 | 2.5e-3 | 3.93e-11 | 3.7e-11 |

(I recomputed the predictions. The slopes come from the earlier report-plan analysis; the current code estimates slopes from two end points, see B9.)

**Further lines worth including:**
- Cost: 5 evaluations per second derivative; 13 for the 3D Laplacian and 25 in 6D (shared centre point).
- Robustness: a ρ-weighted error gives $h_\text{opt}=3.3\times10^{-3}$ and minimum $1.2\times10^{-11}$, so the choice is the same.
- The node effect for $n\ge1$ (division by ψ near nodes).
- The curvature at large $h\sim1$ is where the Taylor expansion breaks down, at the width of ψ.

**Pitfall:** the code comment gives the forward-difference error as $hf''$. It is $hf'''$.

### §2.2 Sampling and energies

**What the script asks** (quoted from the PDF): "You may use the random number generation method of your choice, but explain why you chose that particular method. You must also demonstrate that your random sampling algorithm works as intended." Then evaluate $E_L$ at the samples and average, following eq. 2. The script does not prescribe a sampler.

**Why Metropolis (in 1D this is a real choice):**
- *Transformation method:* the CDF of $\rho_n$ has **no closed-form inverse** for any of the five states. Say exactly that, not "no inverse" or "impossible".
  - $n=0$ alone could be done by Box–Muller. Box–Muller is **not in his Ch. 11 notes**, so either leave it out or cite it (B7).
- *Rejection method:* needs a comparison function. With a constant one it needs a finite range, so the tails are cut, and its efficiency collapses in 6D.
- *Main reason:* Metropolis needs only ratios of ρ (no normalisation) and carries over unchanged to 3D and 6D.
- *Cost:* correlated samples, hence burn-in and thinning.
- That ρ is not confined to a finite range is a valid **secondary** point, aimed at rejection specifically. The transformation method has no such problem in principle.

**Call it plain "Metropolis", not "Metropolis–Hastings".** The Gaussian proposal is symmetric, including its ±4σ truncation, which is symmetric about the current point. So the Hastings factor $q(x|x')/q(x'|x)=1$ cancels. One sentence saying so is a nice touch.

**LCG (one or two sentences):**
- Name: linear congruential generator, $I_{k+1}=(aI_k+c)\bmod m$, with $a=1664525$, $c=1013904223$, $m=2^{32}$ (confirmed in the code).
- Exact in float64, because $aI+c<7.2\times10^{15}<2^{53}$.
- The period $2^{32}\approx4.3\times10^9$ far exceeds the draws per chain: at most $2.02\times10^5$ Metropolis steps, i.e. about $1.3$–$1.5\times10^6$ uniforms (see B10).
- Known weakness: successive outputs are correlated (they lie on planes).
- Cite Press et al., *Numerical Recipes*, **not Wikipedia**. The code comment currently cites Wikipedia.

**Proposal:** a Gaussian drawn by rejection inside a ±4σ window (uniform $x$, uniform comparison). This cuts $1-\mathrm{erf}(4/\sqrt2)=6.3\times10^{-5}$ of the proposal's probability. About 31% of attempts are accepted, i.e. about 6.4 uniforms per proposal.

**Parameters, each needing a justification** (values checked in `task_2_2.py`):

| Parameter | Value |
|---|---|
| $x_0$ | −1.5 |
| $N_\text{burn}$ | 2000 |
| Thinning | keep every 20th sample |
| Chains | 20 seeds (one is duplicated, see B9) |
| Energies | 12 000 steps per chain → 500 thinned per chain → 10 000 per $n$ |
| χ²/histogram | `N_red_chi = 202000` steps per chain → 200 000 thinned per $n$ |
| σ scan | 50 values on [0.5, 5], spacing 0.092; pick the one whose post-burn-in acceptance is closest to 44% |

**σ tuning goes inside 2.2 as the justification of σ, not as an extension.**
- Results: $\sigma_\text{opt}=1.69, 1.97, 2.06, 2.15, 2.24$ for $n=0..4$.
- For $n=0$, $\rho_0\propto e^{-x^2}$ is exactly Gaussian with $s=1/\sqrt2$.
  - Theory gives $\sigma_\text{opt}\approx2.4s\approx1.68$–$1.70$.
  - The acceptance is $\alpha(\sigma)=\tfrac{2}{\pi}\arctan(\sqrt2/\sigma)$. I confirmed this by simulation; it gives 44% at σ = 1.71.
  - Measured: $1.69\pm0.05$ (half the grid spacing).
- For $n\ge1$, 44% is a heuristic (multi-lobed densities).
- **Citations:** Gelman, Roberts & Gilks (1996) is the original source for 0.44 and 2.4s. Roberts & Rosenthal (2001), p. 356, has the explicit 1D statement. **Not** Roberts, Gelman & Gilks (1997): that paper is the 0.234 result.

**Validation of the sampler:**
- The histogram figure against $\rho_n$.
- Reduced χ² with ν and p-value:
  - Expected counts come from trapezium integration of ρ over each bin, normalised numerically.
  - Variance = $E$ (Poisson).
  - Bins with $E<5$ are dropped (a stricter form of Cochran's criterion, see B10).
  - ν = bins kept − 1 (the 1 is the fixed total count).
  - Current values: 1.08, 1.09, 1.17, 0.96, 0.96.
- Optional moment checks: $\langle x\rangle=0$, $\langle x^2\rangle_n=n+\tfrac12$, $\langle x^4\rangle_n=\tfrac34(2n^2+2n+1)$. I checked these symbolically.

**Energy results and their interpretation.** For an exact eigenstate $E_L$ is constant (zero variance), so $\sigma/\sqrt N$ is tiny. The offsets are many σ, and that is **expected**: they are the **systematic bias of the 5-point stencil**, not noise. So the energy test cannot validate the sampler; the histogram, χ² and moment checks do that.

**Derivation sketch of the bias** (I verified each step):
1. $\psi''_h=\psi''-\tfrac{h^4}{90}\psi^{(6)}+O(h^6)$. Hence $E_{L,h}=-\tfrac12\psi''_h/\psi+\tfrac12x^2=E_L+\tfrac{h^4}{180}\,\psi^{(6)}/\psi$.
2. Averaging over $\rho=\psi^2/\int\psi^2$: $\langle\psi^{(6)}/\psi\rangle_\rho=\int\psi\psi^{(6)}dx/\int\psi^2dx=-\int(\psi''')^2/\int\psi^2$. This is integration by parts three times; the boundary terms vanish.
3. Since $\langle p^6\rangle=\int\psi(-i\,d/dx)^6\psi/\int\psi^2=-\int\psi\psi^{(6)}/\int\psi^2$, it follows that $\boxed{\Delta E_n=-\tfrac{h^4}{180}\langle p^6\rangle_n}$.
4. In these units $H$ is symmetric under $x\leftrightarrow p$, so $\langle p^6\rangle_n=\langle x^6\rangle_n=\tfrac58(4n^3+6n^2+8n+3)$, i.e. 1.875, 13.125, 46.875, 118.125, 241.875. I checked these symbolically, and also checked $-\int\psi\psi^{(6)}$ directly.
5. $h=0.0026146732$ gives $h^4/180=2.5966\times10^{-13}$.

| $n$ | Measured $\langle E\rangle-(n+\tfrac12)$ | $\sigma/\sqrt N$ | Ratio | Predicted bias | (meas − pred)/σ |
|---|---|---|---|---|---|
| 0 | −1.97e-13 | 1.63e-13 | −1.2 | −4.87e-13 | +1.78 |
| 1 | −3.47e-12 | 2.71e-13 | −12.8 | −3.41e-12 | −0.22 |
| 2 | −1.286e-11 | 3.62e-13 | −35.5 | −1.217e-11 | −1.90 |
| 3 | −2.98e-11 | 6.72e-13 | −44.3 | −3.067e-11 | +1.30 |
| 4 | −6.26e-11 | 1.14e-12 | −54.9 | −6.280e-11 | +0.14 |

All five agree within 2σ.
- *Independent check (mine):* 4×10⁵ exact samples per $n$ (numpy RNG plus rejection, with the same stencil and $h$) reproduce the predictions to within about 2 standard errors at a 6–7× smaller error bar. So the formula is right.
- *Nuances, if space allows:*
  - The bias is negative, so the estimates lie below $n+\tfrac12$. This is a discretisation error, so it does not conflict with the variational principle.
  - The residual per-sample spread of $E_L$ (≈1.6×10⁻¹¹ for $n=0$) is dominated by round-off (∝ε/h²). The x-dependence of the truncation term contributes only ≈3×10⁻¹².
- *History:* an older fractional-weights stencil (−15/6, 4/3, 1/12) added a constant +1×10⁻¹¹ offset, because those weights do not sum to zero in float64. task_2 now uses integer weights. Tasks 3–4 still use fractional weights: negligible there, but inconsistent.

## B4. Introduction draft status

**Jacob's text, v2 (pasted 14:25), reproduced verbatim as his own work:**

> The aim of this computational experiment is to first obtain the expectation value of energy of an electron in a quantum harmonic oscillator for states n=0,1,2,3 and 4. Then, to determine the ground state energy for a Hydrogen atom (H); and finally, to fit a morse potential curve to the data we collect for the dependence of ground state energy of the Hydrogen molecule on a given nuclei separation d.
> In this experiment, Metropolis-Hastings sampling will be used to sample from an ansatz (sample wavefunction) for any given to obtain an efficient approximation of the probability distribution given by the wavefunction. The hamiltonian is then computed with a difference method (used to compute the second order derivatives) to obtain the local energies for these samples. Then Monte Carlo integration is used to average over these local energy's to obtain an expected energy for a given electrons state in the system. Gradient decent is then used to optimise for the parameters in the ansatz, to determine the lowest expected energy state for each system - i.e the ground state.

**Feedback checklist** (v1 had said "Helium atom" for task 4; that is fixed in v2):
1. "Metropolis-Hastings" → plain Metropolis (symmetric proposal).
2. Positions are sampled from $|\psi|^2$, not "from an ansatz". An ansatz is a *trial* wavefunction, and the oscillator states are exact eigenstates, not an ansatz.
3. The minimum of ⟨H⟩ is an upper bound (variational principle): the best approximation within the ansatz. It is exact for hydrogen but not for H₂. Not "i.e. the ground state".
4. "For each system" is wrong. Gradient descent is used only for hydrogen and H₂. The oscillator's role is to **validate** the sampler and local energy against known energies, and the aim should say so.
5. Missing: the name "variational Monte Carlo"; and what the Morse fit is for (bond length and dissociation energy).
6. Wording:
   - a word is missing in "for any given to obtain";
   - write "samples distributed according to $|\psi|^2$", not "efficient approximation of the probability distribution";
   - finite differences evaluate the second derivatives in the kinetic term, which gives the local energy;
   - the mean of the local energies *is* the Monte Carlo estimate of ⟨H⟩;
   - spellings: "energies", "descent", "Morse"; lower-case "hydrogen";
   - drop "(H)" (italic H is the Hamiltonian);
   - "internuclear separation";
   - one tense throughout, and no "we collect";
   - "Then, to determine…" is a sentence fragment.
7. The introduction only names the techniques. The justifications belong in each task section.

**Status:** Jacob was asked to redraft in his own words and paste it back. **Redraft pending.**

## B5. Tasks 3 and 4: what the report will need

**No Task 4 results exist** (no `task_4_ground_energys.txt`, no density plots). `task_3_1.py` currently does not run (B9).

**Script items to cover** (from the PDF):
- §3.1: minimise ⟨H⟩ over θ with a course minimiser; verify the 3D Laplacian; verify 3D sampling; recompute the energy at fixed θ and say why this is necessary (reason from the 27 Nov notes: the energies recorded during the descent come from short runs, at a θ that is still moving, on samples θ was tuned against, so the final value needs a long run at fixed θ with fresh seeds); expect exactly −0.5; x–y density as a 2D histogram.
- §4.1: ground-state energy and wavefunction over a range of separations; projected electron density for each separation; fit eq. 19; $r_0$ = bond length, $D$ = dissociation energy; compare with ≈1.4 and ≈0.17.

**Error and bias sources to discuss:**
- Statistical error, $\sigma/\sqrt{N_\text{eff}}$. Correlation left after thinning makes the naive bars too small:
  - hydrogen: about 0.19 correlation, bars about 20% too small;
  - H₂ (6D) thinned ×20: correlation 0.25–0.45, bars about 40% too small; ×50 is better;
  - Flyvbjerg–Petersen blocking is the standard fix.
- Finite-difference bias: the 5-point Laplacian check against the exact $e^{-\theta r}(\theta^2-2\theta/r)$ gives a mean relative error of 1.15×10⁻⁷, worse than for the oscillator because of the cusp at $r=0$.
- Variational bias of the H₂ ansatz. $D$ is likely about 0.14 against 0.17. This is the ansatz, not noise.
- Morse-model inadequacy at large separation (next paragraph).
- Gradient-descent convergence: H₂ uses a fixed number of steps, with θ averaged over the last 20.

**Validation already available** (run by Claude on 27 Nov with his code):

| Check | Result |
|---|---|
| Hydrogen optimisation | θ = 1.0010 after 68 steps (α = 0.1); E = −0.499985 ± 0.000006, ≈2.5σ from −0.5 |
| H₂ electron swap symmetry | OK |
| Helium limit (θ₁ = 27/16, θ₂ = 0) | −2.843 ± 0.015 vs $-(27/16)^2=-2.848$ |
| Separation 10 | −1.0001 vs −1.000 |
| Analytic ∂lnψ/∂θᵢ for H₂ | Checked correct |

Note on the hydrogen error bar: $E(\theta)=\theta^2/2-\theta$, so the shift from θ = 1.0010 is only 5×10⁻⁷. The θ offset does not explain the ≈2.5σ offset; the error bar being too small (above) partly does.

**Method-choice justification:**
- **Gradient descent for the noisy θ.** It uses the eq. 16 gradient estimate. It converges if $\alpha<2/f''$. For hydrogen $E''=1$, so α = 1 would converge in one step.
- **Newton for the noise-free χ²** of the Morse fit: the objective is deterministic once the data are fixed.

These are method choices inside the tasks, not extensions.

**Morse fit.**
- Eq. 19: $V(r)=D\,(1-e^{-a(r-r_0)})^2-D+2E_\text{single}$. It goes in the main text.
- Fit range: the Morse form fits poorly beyond about 2.5 (prototype reduced χ² = 28 over 0.8–4.0). The fit range must be stated and justified.
- Correct gradient of $\chi^2_\nu=\frac1\nu\sum_i (E_i-V_i)^2/\sigma_i^2$: $\dfrac{\partial\chi^2_\nu}{\partial p}=-\dfrac2\nu\sum_i\dfrac{E_i-V_i}{\sigma_i^2}\dfrac{\partial V_i}{\partial p}$. His code computes `common_term + wrt_X`, which is wrong. I checked the formula against finite differences.
- Partials, with $e_i\equiv e^{-a(r_i-r_0)}$ (correct in his code): $\partial V/\partial D=(1-e)^2-1$, $\partial V/\partial a=2D(1-e)e\,(r-r_0)$, $\partial V/\partial r_0=-2Da\,e(1-e)$.
- The fit currently reuses the VMC α and step count; it needs its own.
- Parameter errors come from the curvature of χ² (Ch. 12).

**Units:** atomic units (bohr, hartree), stated once per section. No conversion back.

**3D acceptance caveat (handoff addition):**
- task 3 tunes σ = 1.5714 per coordinate (at θ = 1, scaled as σ/θ) to 23.4%.
- 0.234 is the d → ∞ limit (Roberts, Gelman & Gilks 1997). Roberts & Rosenthal (2001, p. 356) say it is already close by about five dimensions, and that efficiency is flat for acceptance rates of about 0.15–0.5.
- So in 3D it is a reasonable heuristic, not an exact optimum. Say so.
- The code comment cites "gelman, robers, gilts 1997"; the correct citation is Roberts, Gelman & Gilks 1997.

## B6. Extensions

**Rule (guidelines PDF, exact):** "For those who have completed all the tasks listed in the project: additional work that makes use of computational techniques from the notes (which could include the non-examinable sections) that are not used in the main project tasks will be considered as further evidence for good understanding."
- Extensions come **only after Tasks 3 and 4 are written up**.
- Jacob believes an extension is worth about 25% of the programming marks. **The PDF does not say this**: it gives only 10/15/75.

**Recommended order** (top-10 doc). Costs are rough handoff estimates.
1. **Zero-point vibration from his Morse fit** (Ch. 9.4–9.5 tridiagonal second-derivative eigenproblem; Ch. 6.6 inverse power method).
   - What: solve the 1D nuclear equation with $\mu=m_p/2\approx918$ (atomic units) in his fitted $V$.
   - Validation: the exact Morse levels, $E_v=\omega_e(v+\tfrac12)-\omega_e^2(v+\tfrac12)^2/(4D)$ with $\omega_e=a\sqrt{2D/\mu}$ (ħ = 1).
   - Why it matters: it fixes the $D$ comparison. Eq. 19's $D$ is the well depth (experimental ≈ 0.1745), while the measured $D_0=4.478$ eV ≈ 0.1646. The script's "about 0.17" sits between them; the difference ≈ 0.0099 is the zero-point energy.
   - Cost: small code, but it needs the finished Task 4 fit.
2. **Exact transition-matrix study of the 1D sampler.**
   - What it tests: the 44% rule, which is exactly optimal only for $n=0$. For $x$ at $n\ge1$ the best acceptance is 33–38%.
   - Other findings: burn-in of 2000 is 50–100× what is needed; autocorrelation times of $x$ are 4.5, 6.4, 8.4, 10.7, 11.1 steps for $n=0..4$. My own simulation for $n=0$ at σ = 1.69 gives ≈4.4, consistent.
   - Cost: independent of Tasks 3–4; 1D only.
3. **Cusp condition $\theta_2\theta_3=\tfrac12$.**
   - What: a one-paragraph check. At $r_{12}\to0$, $\partial\ln\psi/\partial r_{12}=\theta_2\theta_3$, and the electron–electron cusp requires ½.
   - Cost: the cheapest of the three.

**Longer list:**
- ODE-stability view of the gradient step (α = 1 converges in one step for hydrogen);
- correlated Richardson extrapolation of the FD bias;
- exact samplers as a benchmark;
- imaginary-time diffusion;
- a quantitative density-plot test;
- the virial theorem;
- one-electron moves;
- older ideas: Metropolis–Hastings with drift, simulated annealing on the Morse fit, a quadratic fit near the minimum, helium + Jastrow, per-coordinate step sizes.

**These do NOT count as extensions** (they are method choices inside the tasks): Newton vs gradient descent for the Morse fit; the autocorrelation and thinning justification; σ tuning.

## B7. References

All of these were given from memory in the session. **Verify before citing.** Where I confirmed one, the source is given.

| Reference | Cited for | Status |
|---|---|---|
| J. Owen & B. Leistedt, Computational Physics 2026–27 lecture notes (Ch. 5, 11, 12) | Standard methods (finite differences, LCG, rejection, Metropolis, MC error, minimisers, χ² fitting) | Course material; check chapter/section numbers |
| Project 2 script, "Variational Quantum Monte Carlo" | Eq. 1–19 | Read: eq. 2 = MC estimate, 3 = ρ, 4 = $E_L$, 5 = SE, 6 = dimensionless H, 7 = eigenstates, 8–12 = Hermite, 13 = 1D $E_L$, 14–16 = hydrogen H, ansatz, gradient, 17–18 = H₂ H, ansatz, 19 = Morse |
| W. H. Press et al., *Numerical Recipes* | LCG constants $a=1664525$, $c=1013904223$, $m=2^{32}$ | **Confirmed** §7.1 "An Even Quicker Generator", p. 284 (Knuth's $a$, Lewis's $c$): https://s3.amazonaws.com/nrbook.com/book_C210_pdf/chap07c.pdf . Edition inferred from the URL as *NR in C*, 2nd ed. (CUP, 1992); check the title page |
| A. Gelman, G. O. Roberts, W. R. Gilks (1996), "Efficient Metropolis jumping rules", *Bayesian Statistics 5*, 599–608 | 44% and 2.4s for 1D | **Confirmed** via the Roberts & Rosenthal (2001) bibliography (secondary source); volume page https://academic.oup.com/book/54042 . Editors and publisher not checked |
| G. O. Roberts, J. S. Rosenthal (2001), *Statistical Science* 16(4), 351–367 | Explicit 1D 0.44 statement (p. 356) | **Confirmed**, https://api.crossref.org/works/10.1214/ss/1015346320 ; p. 356 wording confirmed in the paper text |
| G. O. Roberts, A. Gelman, W. R. Gilks (1997), *Ann. Appl. Probab.* 7(1), 110–120 | 0.234 (Task 3 only) | **Confirmed**, https://api.crossref.org/works/10.1214/aoap/1034625254 |
| N. Metropolis, A. W. Rosenbluth, M. N. Rosenbluth, A. H. Teller, E. Teller (1953), *J. Chem. Phys.* 21(6), 1087–1092 | The Metropolis algorithm | **Confirmed**, https://api.crossref.org/works/10.1063/1.1699114 |
| W. K. Hastings (1970), *Biometrika* 57(1), 97–109 | Hastings factor (the "why not MH" sentence) | **Confirmed**, https://api.crossref.org/works/10.1093/biomet/57.1.97 |
| W. M. C. Foulkes, L. Mitas, R. J. Needs, G. Rajagopal (2001), *Rev. Mod. Phys.* 73(1), 33–83 | VMC background, zero variance | **Confirmed**, https://api.crossref.org/works/10.1103/RevModPhys.73.33 |
| H. Flyvbjerg, H. G. Petersen (1989), *J. Chem. Phys.* 91(1), 461–466 | Errors of correlated data (blocking) | **Confirmed**, https://api.crossref.org/works/10.1063/1.457480 |
| W. G. Cochran (1954), "Some methods for strengthening the common χ² tests", *Biometrics* 10(4), 417–451 | $E\ge5$ rule | **Confirmed**: vol/issue/start page from https://api.crossref.org/works/10.2307/3001616 ; end page 451 and the rule's wording (≥80% of cells with $E\ge5$, none below 1; p. 420) from a secondary source, https://hogenttin.github.io/dsai-glossary/en/cochrans-rules |
| G. E. P. Box, M. E. Muller (1958), *Ann. Math. Statist.* 29(2), 610–611 | Box–Muller, only if mentioned | Added in this handoff (the notes said "cite it" but gave no reference). **Confirmed**, https://api.crossref.org/works/10.1214/aoms/1177706645 |
| Wikipedia (LCG table) | — | **Do not cite**; replace it with Numerical Recipes |
| Experimental H₂ $D_0=4.478$ eV | Extension 1 / Task 4 discussion | No source in the notes; one is needed if this is quoted |

## B8. Linked planning docs and course pages

Claude artifacts in Jacob's account:

| Doc | URL | Use |
|---|---|---|
| VMC report plan: Tasks 1–2 code check and write-up | https://claude.ai/artifact/Aa5SBa7mj6CKawB6cQNfHA | Source of the §1.1 plan and the 2.1 slope/model analysis. **Partly stale:** "h is 10× too big" and "crashes at line 364" are fixed; its χ²/ΔE table is from an old 10-seed, fractional-weight run. Do not quote those numbers |
| VMC extensions: top 10 ideas from the course notes | https://claude.ai/artifact/41xbSkJPDZKjULHfJ2vvQd | Extension shortlist and ordering (B6) |
| VMC report notes: errors, fitting and extension | https://claude.ai/artifact/WbLCNFtSLdzVw8VVRFLuiq | Error analysis, fitting, extension notes |
| Section 2.2 extension: justifying the optimised sigma | https://claude.ai/artifact/3PmTV3RHyKG34gyT5G2Tak | σ-tuning theory (now part of 2.2, not an extension) |
| Task 4 plan, extensions and autocorrelation | https://claude.ai/artifact/5Cj88FwGJ46HZLEACq3gv9 | Task 4 plan, thinning/autocorrelation |
| Variational QMC theory guide by question | https://claude.ai/artifact/JVkL1rjCpGQeNuHifNpFhM | Theory, organised by script question |
| VMC Project practical background | https://claude.ai/artifact/H765uQ5nQ72xVAhGDpdnPw | Background |
| VMC Coursework extensions and report questions | https://claude.ai/artifact/1bqVQ444FireYfdSs3638L | Extensions and report questions |

Course revision pages:

| Chapter | URL |
|---|---|
| Ch3 Fourier | https://claude.ai/artifact/QsjCmvChcC6ddR8ggDvtkS |
| Ch4 Interpolation | https://claude.ai/artifact/Nz7vistGVSjemwfYd6tqp4 |
| Ch5 Numerical Calculus | https://claude.ai/artifact/SmXjUZmRyJS5YFdwsbiXY4 |
| Ch6 Algebraic Equations | https://claude.ai/artifact/73hJMEveKgA1TpCFMHdnWg |
| Ch7 ODE Methods | https://claude.ai/artifact/NAWL8HkNPLDsoVYypMLrjB |
| Ch8 ODE Stability | https://claude.ai/artifact/TS3edUVWzkPo95oDKCeSaN |
| Ch9 Boundary Value ODEs | https://claude.ai/artifact/WRtHnF1c8tQgkkVwJE1wuC |
| Ch10 PDEs | https://claude.ai/artifact/HDzn2DSvZr2yLR85deQgRv |
| Ch11 Monte Carlo | https://claude.ai/artifact/NiN1JyDLh1ut2CTv4UUej5 |
| Ch12 Minimisation | https://claude.ai/artifact/MD2Rktixbp4vBFyekJihVR |

**What the lecture notes cover** (this matters for the "not used in the main tasks" extension rule and for "cite the notes"):
- **Ch. 5:** forward/central first differences, and the 3-point second derivative (error $\tfrac{h^2}{12}f^{(4)}$). It says higher accuracy uses points further out, but **the 5-point formula itself is not given explicitly**, so state it and cite it.
- **Ch. 11:**
  - LCG (formula, period, plane correlation);
  - transformation and rejection methods (efficiency);
  - MC integration (error $V\sigma/\sqrt N$; trapezium $N^{-2/d}$ vs $N^{-1/2}$, equal at $d=4$);
  - importance sampling;
  - Metropolis (acceptance rule, burn-in, proposal width) and the Metropolis–Hastings ratio;
  - **no Box–Muller**.
- **Ch. 12:** χ² fitting (curvature → parameter errors), parabolic method, gradient method (converges if $\alpha<2/f''$), Newton, quasi-Newton (DFP), simulated annealing.
- **Ch. 9.4–9.5** (tridiagonal eigenproblem) and **Ch. 6.6** (inverse power method) are not used in the main tasks, which is why extension 1 qualifies.

## B9. Open items, in priority order

1. **Task 4 — the critical path and the biggest risk to the mark.** Results marks are allocated task by task, only the report counts, and no Task 4 results exist yet. The runs are long.
   - Fix the Morse χ² gradient (B5).
   - Run the separation scan (long run) and save the energies.
   - Make density plots for each separation.
   - Fit eq. 19 with errors on $r_0$ and $D$; state and justify the fit range.
   - Consider thinning ×50 in 6D.
   - Give the fit its own step size and iteration count.
2. **Remove the duplicated seed 89 and rerun `task_2_2.py`.** Every §2.2 number in the report must come from one consistent run, and the current figure and numbers include the duplicate.
   - The problem: `seeds` has 20 entries, with 89 at index 3 and at index 11. So two chains are identical (5% duplicate samples). This inflates the reduced χ² by about (18+4)/20 = 1.1 and makes the error bars about 5% too small.
   - Fix: replace one 89, correct the "10 randomly generated" comment (and the stale "10000 x 10" comment on the `N_red_chi` line), and rerun (40–50 min; it can run while he writes).
   - Then quote σ_opt, the reduced χ² (with ν and p), the energies and the histogram figure from that single run.
3. **Redraft the introduction** using the B4 checklist, in his own words, and get it checked.
4. **Write §1.1, units, §2.1 and §2.2** following B3. Use the numbers from item 2's rerun.
5. **`task_2_1.py` fixes.**
   - Axis labels ($h$ and mean $\lvert E_L-\tfrac12\rvert$, not "Log(…)").
   - Title typo "Dependance".
   - The forward-difference comment should say $hf'''$.
   - Optionally replace the two-end-point slope estimate with a straight-line fit.
6. **`task_3_1.py`.**
   - Make it run: the triple-quote blocks are out of step, so the `grad_decent` call sits inside a string and the next `plt.plot(results…)` raises NameError. `task_3_1_optimise_sig.py` imports it, so it breaks too.
   - Use fresh seeds for the final fixed-θ energy (four of the seven currently reuse optimisation seeds).
   - Remove the `theta = pi` leftover.
   - Reset acceptance totals per seed.
   - Fix the first radial bin, which integrates over negative $r$.
   - Correct the citation comment (Roberts, Gelman & Gilks 1997).
7. **Extension** only after Tasks 3 and 4 are written (B6).
8. **Before submission:**
   - **Code package:** a README and one entry point per task, with no commenting or uncommenting needed; an `if __name__ == "__main__":` guard; `raise` instead of `return "this is not gunna work"`.
   - **Clean-up:** rewrite the pasted-chat-style comments (`task_2_2.py` ≈ lines 195–212); stop `find_mean_and_std` from sampling twice; use integer stencil weights in Tasks 3–4 for consistency.
   - **Submission:** name the files `CID_Project2_Report.pdf` and `CID_Project2_Code.zip`; acknowledge AI help; confirm the Canvas template and 12 pt; test TurnItIn readability early (the PDF recommends a preliminary submission; a Canvas test module exists).

## B10. Corrections found while checking the session notes

1. **LCG "draws per chain (~1.5e5)" is about 10× too low.**
   - Each Metropolis step draws its proposal by rejection: on average $2/0.313\approx6.4$ uniforms, plus at most one for the accept test. The χ² run is 202 000 steps per chain, so about $1.3$–$1.5\times10^6$ uniforms per chain. (The energy run is 12 000 steps, about $8\times10^4$.)
   - The conclusion still holds: the period $2^{32}\approx4.3\times10^9$ far exceeds this.
2. **Extension rule wording.** The notes say "extra credit". The PDF says the work "will be considered as further evidence for good understanding" and gives no mark weight. The "~25%" figure is not in the PDF.
3. **Cochran's rule.** Cochran (1954) allows up to 20% of cells with $E<5$ (none below 1). The code drops every bin with $E<5$, which is a stricter, conservative version. Describe it that way rather than as "Cochran's rule".
4. **Hydrogen offset.** $(0.5-0.499985)/0.000006=2.5\sigma$, not 2.6σ. This is minor, probably rounding of the quoted values.
5. **Additional observation (consistent with A6 item 12).** Each chain is fully determined by (seed, σ, $x_0$), and the energy run, the χ²/histogram run and the σ-scan point at σ_opt all restart from the same seeds and $x_0=-1.5$. So:
   - the 10 000 energy samples are a subset of the 200 000 histogram samples (the first 12 000 steps of each chain);
   - the second sampling in `find_mean_and_std` reproduces identical samples, so the doubled runtime buys nothing.

   This is harmless to the results, but they are not independent sets.

No errors were found in the physics or maths of the session notes. Verified independently by the checking agent:
- the nondimensionalisation;
- all three stencil error terms;
- $\langle x^2\rangle,\langle x^4\rangle,\langle x^6\rangle=\langle p^6\rangle$ for $n=0..4$;
- the bias formula and its predicted values, plus an independent Monte Carlo check;
- the $\varepsilon^{1/(p+2)}$ / $\varepsilon^{p/(p+2)}$ predictions;
- the Monte Carlo vs Newton–Cotes crossovers at $D=4$ and 8;
- the acceptance formula $\tfrac2\pi\arctan(\sqrt2/\sigma)$ and $2.4s\approx1.70$;
- the duplicate-seed factor 1.1;
- the histogram tail fractions;
- the Morse χ² gradient and partials;
- $D_0$, $D_e$ in hartree;
- the helium value $-(27/16)^2$.
