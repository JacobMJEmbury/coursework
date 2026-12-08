# VMC coursework: chat export, Tue 8 Dec 19:46 to 22:43

Follows `VMC chat export 2026-12-08 1945.md` (same folder). Paste or attach this to carry on in a new chat. Deadline **Fri 11 Dec 17:00** (Canvas: `CID_Project2_Report.pdf` + `CID_Project2_Code.zip`); own target Thu 10 Dec. The B2 galaxy lab write-up is due the same day.

Earlier handoffs in this folder, oldest first: `VMC_coursework_handoff_2026-12-02.md`, `VMC chat export 2026-12-07.md`, `Call brief 2026-12-07 2240.md`, `VMC chat export 2026-12-08 0100.md`, `VMC chat export 2026-12-08 1345.md`, `VMC chat export 2026-12-08 1945.md`.
Linked docs: "H2 VMC results vs expected: why" https://claude.ai/artifact/4JLiJgQkzMv5snFj5qMBXP ; "Coursework Plan to 11 Dec" https://claude.ai/artifact/LFNBzgaW1ohraSALHura1e ; Ch12 Minimisation revision page https://claude.ai/artifact/MD2Rktixbp4vBFyekJihVR .

## Working rules (unchanged)
- Claude writes nothing in the coursework folder except `Claude outputs/`. Code goes in chat for Jacob to paste: line numbers, before and after, and an explanation of each change.
- Check the actual saved file before answering a code question; say when the saved file differs from what he describes. Never make numbers up: compute them from his code and data.
- Report text in his own words (TurnItIn). Give facts, numbers, plans and critiques, not paste-ready paragraphs. LaTeX fixes: formatting only, flag content issues separately.
- Blunt and honest; no baseless "it's all fine".

## State of the folder at 22:43 (checked)
- Git: last commits `f96bdd8 12.0` (20:07) and `8fa4b93 12.0`. Uncommitted: `task_4/task_4_1.py` (22:43 save) and `data/morse_fit_decent_results_from_pen_run.txt` (22:39). **Commit both.**
- **Energies file:** the overnight 20-separation results now live in `data/task_4_ground_energys_PROPER.txt`, byte-identical to `Claude outputs/RESTORE task_4_ground_energys.txt`. Checked: all 20 rows filled; the theta means and stds match the last 100 steps of every `decent_trace_for_d...` file to within 7e-16; the energies are confirmed by the accidental rerun reproducing d = 0.5 and 0.684 to every digit. Minimum d = 1.4211, E = -1.137170 +/- 0.001534.
- `data/task_4_ground_energys.txt` now holds **only the d = 10 row** (20:30). Rename it to `task_4_ground_energys_d10.txt`. Line 509 still writes to `task_4_ground_energys.txt`, so any future scan writes there, not to `_PROPER`.
- `task_4_1.py` settings: `run_main = False` (line 594); line 654 loads `_PROPER.txt`; `run_2 = True` (line 656); `d_ref_range = [0.7, 2.5]` (line 669); `results3 = results.copy()` before the mask (line 672); plot block lines ~692-706; prints D, r0 and `red chi sq` (line 700). `run3` (Hessian errors) and `run4` (density figure) still `pass`. Lines 323-324 (`i_j_pairs`) unused. Line 646 comment says "10 random seeds" for a list of 9 (4 descent + 5 long run).
- `task_3/task_3_optimise_sig.py` still shows as deleted in git (exists as `task_3optimise_sig.py`).

## What happened this session
1. The accidental full scan (started ~19:20 when the d = 1.4 test block was uncommented with `run_main = True`) was stopped; the overwritten energies file was restored from the RESTORE copy into `_PROPER.txt` (Jacob renamed the file; first rename caught the broken 2-row version, then he copied the good file over it at 20:11).
2. **d = 10 validation run** (one separation, 300 descent steps, 5 x 400,000 long run): E = **-0.999941 +/- 0.000035 Ha** (sigma/sqrt(N), N = 39,800); std of E_L = 3.514e-5 x sqrt(39800) = **0.0070 Ha**. Versus 2E_single = -1.0000: 5.9e-5 above, 1.7 sigma, agrees. theta1 = 1.000515 (std 2.7e-7), theta2 = 0.99662, theta3 = 1.00271; theta2*theta3 ~ 1.0 (not the cusp 1/2: electrons ~10 bohr apart, r12 factor irrelevant).
   - Write-up point: E_L std at d = 10 is ~0.007 Ha vs ~0.31 Ha at d = 1.421 (0.00153 x 199.5): ~40x smaller because the ansatz is nearly exact there (zero-variance property). Supports "the remaining error at the bond is the ansatz".
   - Earlier note "d = 10 gives -1.0001" was at fixed theta = (1, 0, any); this run includes the optimisation. Quote whichever is described.
3. **Electron-swap symmetry check** = psi(r1, r2) == psi(r2, r1) at one fixed configuration (swapping the arguments), not swapping sampler start positions. Notes only record "OK" with no numbers; rerun before quoting. Suggested snippet (inside a `'''` test block): fixed q's at +/-0.7, ra = (0.3, -0.5, 0.2), rb = (-1.1, 0.4, 0.6), th = (1.18, 0.50, 1.08); print psi and compute_local_energy both ways (psi should match exactly, E_L to ~1e-10 from stencil round-off).
4. **Energy is for the whole molecule**, not per electron: `compute_local_energy` (line 328) = -1/2 lap(psi)/psi (both electrons) - 4 e-n terms + 1/r12 + 1/d.
5. **Descent sample count:** per descent step 4 seeds x (22,000 - 2,000)/50 = **1,600 samples** (lines 648/650, 489, 110, 122; thinning default 50 at line 358). Long run 5 seeds x (400,000 - 2,000)/50 = 39,800.

## Morse fit: final numbers (verified independently)
Claude reran every range on a copy with Jacob's own functions and checked each against an independent Levenberg-Marquardt minimisation: **his gradient descent reaches the chi2 minimum to >= 4 s.f. in every range** (worth one line in the report). Errors from the Gauss-Newton Hessian (covariance = inverse of J^T W J).

| Range | Points | nu | D | r0 | chi2_nu | p |
|---|---|---|---|---|---|---|
| 0.5-4 | 20 | 17 | 0.14893 | 1.3927 | 32.03 | 8e-105 |
| 0.6-3.9 | 18 | 15 | 0.14279 | 1.3991 | 8.38 | 1.5e-19 |
| 0.6-3.0 | 13 | 10 | 0.14132 | 1.4116 | 4.46 | 2.5e-6 |
| 0.6-2.5 | 10 | 7 | 0.14136 | 1.4098 | 5.96 | 6.0e-7 |
| 0.7-3.9 | 17 | 14 | 0.14232 | 1.3961 | 8.62 | 4.7e-19 |
| 0.7-3.0 | 12 | 9 | 0.13957 | 1.4074 | 1.32 | 0.22 |
| **0.7-2.5** | **9** | **6** | **0.13889 +/- 0.00079** | **1.4127 +/- 0.0042** | **0.737** | **0.62** |
| 0.9-2.5 | 8 | 5 | 0.13903 | 1.4143 | 0.842 | 0.52 |

- 0.7-2.5 also: a = 1.1359 +/- 0.0100, D-a correlation 0.72. Jacob's 21:07 run: D = 0.1388820, a = 1.135822, r0 = 1.412770, chi2_nu = 0.7367.
- **An earlier printout of Jacob's had wrong labels**: runs labelled "[0.6, 3]" and "[0.6, 2.5]" were actually lower cut 0.7 (no grid point at 0.6 or 0.7: a 0.6 cut keeps d = 0.684, a 0.7 cut drops it; that point takes chi2_nu from 6.0 to 0.74). A "[0.6, 3.9]" printout had D = 0.14231 (matches 0.7-3.9) but r0 = 1.40254 (matches no range; likely a copy slip). His later printout (0.5-4, 0.6-3, 0.6-2.5, 0.9-2.5) is correctly labelled and matches.
- p = P(chi2 >= chi2_nu * nu) for nu = points - 3 (chi2.sf). Wording: p > 0.05 means no evidence against the Morse form over that range (fail to reject), not proof it is right; p is not the probability the model is true. Caveats, one clause each: range chosen after looking at chi2 (so p = 0.62 is optimistic), and it assumes the naive error bars are right (underestimated at small d). 0.9-2.5 is the robustness check: D and r0 agree with 0.7-2.5 within errors.
- Why D shrinks as the range narrows (0.149 -> 0.139): the 0.5-4 fit is forced to follow the 1/d wall and the power-law tail; chi2_nu = 32 means the Morse form does not describe those points, so its extra depth is a fitting artefact. The gap to ~0.17 is the ansatz.

### Morse plot (data/morse_fit_plot.png, 22:39)
Looks right (fitted green, excluded red, curve). Still to do: axis labels "d (bohr)", "E (hartree)"; dashed line `plt.axhline(2*E_single, linestyle="--")`; caption must say error bars (0.0003-0.002 Ha) are smaller than the markers; line ~703 plots all 20 points green with excluded red on top (cleaner: index with the mask). Ideally hollow markers for excluded points.

### Array shapes (for plotting)
- `results` (line 654): (20, 9): col 0 d, 1-3 theta means, 4-6 theta stds, 7 E, 8 error on E. After the mask (line 673): (9, 9) for [0.7, 2.5].
- `results2` (line 686): (steps, 4): D, a, r0, chi2_nu per step; fitted params = last row.

## Task 2.2 chi-squared table: nu and p (computed from the code)
`check_samples_confirm` (task_2_2.py lines 174-226): 100 bins on [-6, 6], keeps bins with expected count E >= 5 (line 219), nu = kept - 1 (line 224). E depends only on n and sample count (20 seeds x (202,000 - 2,000)/20 = 200,000), so nu was computed exactly with his own `P_x` and `trap_intergration`: bins kept 46, 54, 62, 66, 72.

| n | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| chi2_red | 0.819 | 1.123 | 1.146 | 1.052 | 0.775 |
| nu | 45 | 53 | 61 | 65 | 71 |
| p | 0.80 | 0.25 | 0.20 | 0.36 | 0.92 |

The chi2_red values come from the post-fix run in the plan doc; they could not be reverified without a rerun (only saved file `data/red_chi_sqs_by_sig.txt`, 22 Nov, is pre-fix: 0.938, 0.645, 1.338, 1.061, 0.912). **Check the §2.2 histogram figure is from the same post-fix run** (figure files predate the fix).
LaTeX rows given: `$\nu$ & 45 & 53 & 61 & 65 & 71 \\` and `$p$ & 0.80 & 0.25 & 0.20 & 0.36 & 0.92 \\`.

## Figures vs page limit (brief checked)
- **H2 density plot is required**: brief §4.1 "For each atomic distance, plot the projected electron density" (both electrons in one 2D histogram); §3 also asks for the hydrogen x-y density. Guidelines: only what is in the report earns marks. Do one full-width row of 3 panels (d ~ 0.5, 1.42, 4), shared colour bar, caption says the other 17 are in the code output; don't shrink panels (guidelines penalise unreadable figures). Optionally merge the Task 3 hydrogen density in as a 4th panel.
- **Morse fit:** the fit is required and the plot justifies the range; keep.
- **Laplacian error plot is the most cuttable:** brief only asks to "verify" the 3D Laplacian; one sentence with numbers does it (mean relative error 5.2e-8; max 1.7e-3 nearest the nucleus; ~r^-5 near the cusp).
- Priority if short: Morse plot > H2 density (3 panels) > hydrogen density (or merged) > Laplacian plot.

## Task 4 write-up plan
Full plan (sections 1-7 plus "Still to do") was shown in chat at 19:51; it is the 19:45 export's outline plus: start positions (line 482), "the energy converged" framing for fixed 300 steps, alpha = 0.1 justification, thetas at d = 1.421 and 4, 1,600 samples per descent step. Add from tonight: d = 10 result and the variance point, descent-reaches-minimum check, p-values for the fit ranges.

## Still to do
1. Commit (`task_4_1.py`, Morse trace); rename the d = 10 file to `_d10.txt`.
2. Morse plot polish (labels, 2E_single line, caption); paste the Hessian-error section (run3) and save `morse_fit_params.txt` and `morse_fit_covariance.txt` (needed for the extension); the 3-panel density figure (run4).
3. Optional: run the electron-swap snippet so the symmetry validation has numbers.
4. Finish the Task 3 and Task 4 write-ups.
5. Extension: zero-point energy from the Morse constants (finite-difference tridiagonal matrix + inverse power method, mu = m_p/2 ~ 918), validated against exact Morse levels.
6. Tidy: `if __name__ == "__main__":` guards (task_4_optimise_sig.py imports task_4_1); figure labels ("(dimensionless)", "Log(h)", "relitive"); Task 3 sigma-script filename; line 646 comment; unused lines 323-324; README; `raise` instead of "this is not gunna work"; thin the 23 MB Morse trace file; AI-use statement; abstract and conclusion; early Canvas test upload.
7. Find sources for the literature values (exact H2 minimum ~ -1.1745, D_e ~ 0.1745, D_0 ~ 0.1646, curvature ~0.37) before quoting.

## AI-use statement: add from this session
- Claude checked the folder state and caught that the accidental rerun had overwritten the energies file; verified the restored file against the descent traces.
- Claude checked the d = 10 run settings and computed the E_L standard deviation from the saved error.
- Claude reran the Morse fit over all ranges on a copy, checked convergence against an independent minimiser, computed Hessian errors and p-values, and caught mislabelled fit ranges in a printout.
- Claude supplied Morse-plot code (array shapes, skeleton, fixes) and the exchange-symmetry test snippet.
- Claude computed nu (from the code's binning) and p-values for the Task 2.2 chi-squared table.
- Claude checked the project brief for which figures are required.
