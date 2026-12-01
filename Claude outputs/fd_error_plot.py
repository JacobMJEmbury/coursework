"""Report figure for Section 2.1: finite-difference error in the local energy vs step size h.

Reproduces the calculation in task_1/task_2_1.py exactly (n = 0 state, x in [-4, 4],
1000 points, mean |E_L - 1/2|), then fits the slopes with np.polyfit over
explicitly chosen ranges and marks the optimal h for each stencil.
"""
import numpy as np
import matplotlib.pyplot as plt

# ---------------- calculation (same as task_2_1.py) ----------------
x = np.linspace(-4, 4, 1000)
E_exact = 0.5

def psi(x):
    return np.exp(-x**2 / 2)

def forward(x, h):
    return (psi(x + 2*h) - 2*psi(x + h) + psi(x)) / h**2

def central3(x, h):
    return (psi(x + h) - 2*psi(x) + psi(x - h)) / h**2

def central5(x, h):
    return (-(5/2)*psi(x) + (4/3)*(psi(x + h) + psi(x - h))
            - (1/12)*(psi(x + 2*h) + psi(x - 2*h))) / h**2

def mean_abs_error(d2):
    E_L = -0.5 * d2 / psi(x) + 0.5 * x**2
    return np.mean(np.abs(E_L - E_exact))

hs = np.logspace(-15, 0, 1000)
methods = [
    ("Forward difference",  forward,  1, "#257de0", "o"),
    ("3-point central",     central3, 2, "#f47230", "s"),
    ("5-point central",     central5, 4, "#00b894", "^"),
]
eps = np.finfo(float).eps

results = []
for name, f, p, colour, marker in methods:
    err = np.array([mean_abs_error(f(x, h)) for h in hs])
    i_min = np.argmin(err)
    h_opt, e_min = hs[i_min], err[i_min]

    # Truncation fit: from 10*h_opt up to 0.1 (keeps clear of the V and of large-h curvature)
    m_t = (hs > 10*h_opt) & (hs < 1e-1)
    slope_t, icpt_t = np.polyfit(np.log10(hs[m_t]), np.log10(err[m_t]), 1)
    # Round-off fit: from 1e-12 up to h_opt/10
    m_r = (hs > 1e-12) & (hs < h_opt/10)
    slope_r, icpt_r = np.polyfit(np.log10(hs[m_r]), np.log10(err[m_r]), 1)

    h_pred = eps**(1/(p + 2))
    results.append(dict(name=name, p=p, colour=colour, marker=marker, err=err,
                        h_opt=h_opt, e_min=e_min, slope_t=slope_t, slope_r=slope_r,
                        h_pred=h_pred, e_pred=eps**(p/(p + 2)),
                        fit_t=(m_t, slope_t, icpt_t)))

# ---------------- figure ----------------
def sci(v):
    m, e = f"{v:.1e}".split("e")
    return rf"{m}\times10^{{{int(e)}}}"

plt.rcParams.update({
    "font.family": "serif", "mathtext.fontset": "cm", "font.size": 10,
    "axes.labelsize": 11, "legend.fontsize": 8.5,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#666666", "xtick.color": "#444444", "ytick.color": "#444444",
})
fig, ax = plt.subplots(figsize=(6.4, 4.4))

for r in results:
    ax.loglog(hs, r["err"], color=r["colour"], lw=1.6,
              label=fr"{r['name']}: slope ${r['slope_t']:.2f}$ (theory ${r['p']}$), "
                    fr"$h_{{\rm opt}} = {sci(r['h_opt'])}$")
    # optimal-h marker (white ring so it sits cleanly on the curve)
    ax.loglog(r["h_opt"], r["e_min"], marker=r["marker"], ms=7, color=r["colour"],
              mec="white", mew=1.2, ls="none", zorder=5)

# reference line for the round-off branch (eps / h^2 scaling)
h_ref = np.logspace(-14, -7, 2)
ax.loglog(h_ref, 40*eps / h_ref**2, ls="--", lw=1.0, color="#888888",
          label=r"Round-off $\sim\epsilon/h^{2}$ (slope $-2$)")

ax.set_xlabel(r"Step size $h$")
ax.set_ylabel(r"Mean $|E_L - E_0|$ over $x\in[-4,4]$")
ax.set_xlim(1e-15, 1)
ax.set_ylim(1e-12, 1e17)
ax.grid(True, which="major", color="#e6e6e6", lw=0.6)
ax.set_axisbelow(True)

# region labels
ax.text(3e-14, 1e-9, "round-off\ndominated", ha="center", fontsize=8.5,
        color="#666666", style="italic")
ax.text(8e-2, 3e-11, "truncation\ndominated", ha="center", fontsize=8.5,
        color="#666666", style="italic")

ax.legend(loc="upper right", frameon=False, handlelength=1.6)
fig.tight_layout()
fig.savefig("fd_error_vs_h.pdf")
fig.savefig("fd_error_vs_h.png", dpi=300)

# ---------------- numbers for the text ----------------
print(f"{'method':22s} {'trunc slope':>11s} {'round-off slope':>15s} {'h_opt':>10s} "
      f"{'h_pred':>10s} {'E_min':>10s} {'E_pred':>10s}")
for r in results:
    print(f"{r['name']:22s} {r['slope_t']:11.3f} {r['slope_r']:15.3f} {r['h_opt']:10.2e} "
          f"{r['h_pred']:10.2e} {r['e_min']:10.2e} {r['e_pred']:10.2e}")
