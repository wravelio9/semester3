import itertools
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

F, W = 20.0, 2 * np.pi * 20.0
VRMS, VP = 5.0, 5.0 * np.sqrt(2)
VLED, IMAX, RINT = 2.0, 20e-3, 0.1
R_TAB = [3, 24, 36, 100, 130, 220, 510]
C_TAB = [1e-6, 3.3e-6, 22e-6]
L_TAB = [2e-6, 5.1e-6, 2e-3, 400e-3]
KEEP = 0.8


def simulate(Rs, L, C, Rb, n=3, vp=VP, phase=0.0, t_end=0.5, dt=25e-6, rc=RINT):
    Rs, L, C, Rb = np.broadcast_arrays(*[np.atleast_1d(np.asarray(x, float)) for x in (Rs, L, C, Rb)])
    R1 = Rs + 2 * RINT
    t = np.arange(int(round(t_end / dt)) + 1) * dt
    vs = vp * np.sin(W * t + phase)
    i, v = np.zeros(Rs.shape), np.zeros(Rs.shape)
    vab, iled, il = (np.zeros((t.size,) + Rs.shape) for _ in range(3))

    def outputs(i, v, on):
        g = np.where(on, n / Rb, 0.0)
        return (v + rc * i + rc * g * VLED) / (1 + rc * g)

    u = outputs(i, v, v > VLED)
    vab[0] = u
    di = (vs[0] - R1 * i - u) / L
    dv = np.zeros(Rs.shape)
    h = dt / 2
    for k in range(1, t.size):
        ci, cv = i + h * di, v + h * dv
        for state in (False, True):
            g = np.where(state, n / Rb, 0.0) * np.ones(Rs.shape)
            m = 1 + rc * g
            a11 = 1 + h / L * (R1 + rc / m); a12 = h / (L * m)
            b1 = ci + h / L * (vs[k] - rc * g * VLED / m)
            a21 = -h / C * (1 - g * rc / m); a22 = 1 + h / C * g / m
            b2 = cv + h / C * g * VLED * (1 - rc * g / m)
            det = a11 * a22 - a12 * a21
            i2, v2 = (b1 * a22 - a12 * b2) / det, (a11 * b2 - a21 * b1) / det
            u2 = (v2 + rc * i2 + rc * g * VLED) / m
            if not state:
                i_n, v_n, u_n, on = i2, v2, u2, u2 > VLED
            else:
                i_n, v_n, u_n = np.where(on, i2, i_n), np.where(on, v2, v_n), np.where(on, u2, u_n)
        i, v, u = i_n, v_n, u_n
        ib = np.where(on, (u - VLED) / Rb, 0.0)
        di, dv = (vs[k] - R1 * i - u) / L, (i - n * ib) / C
        vab[k], iled[k], il[k] = u, ib, i
    return t, vab, iled, il


def metrics(t, vab, iled):
    s = t >= t[-1] - 4 / F - 1e-9
    s[-1] = False
    return dict(peak=iled.max(0) * 1e3, mean=iled[s].mean(0) * 1e3,
                duty=(iled[s] > 0).mean(0) * 100, vmean=vab[s].mean(0),
                vmax=vab[s].max(0), vmin=vab[s].min(0))


def gain(f, Rs, L, C):
    s = 2j * np.pi * f
    zc = RINT + 1 / (s * C)
    return np.abs(zc / (zc + Rs + 2 * RINT + s * L))


def cutoff(Rs, L, C):
    f = np.logspace(0, 6, 6001)
    return f[np.argmax(gain(f, Rs, L, C) < 1 / np.sqrt(2))]


def damping(Rs, L, C):
    return (Rs + 3 * RINT) / 2 * np.sqrt(C / L)


def branch_options():
    single = [((a,), a + RINT) for a in R_TAB]
    pairs = [(p, sum(p) + 2 * RINT) for p in itertools.combinations_with_replacement(R_TAB, 2)]
    return [x for x in single + pairs if x[1] >= 100]


def sweep(keep):
    grid = [(rs, l, c, name, rb) for rs in R_TAB for l in L_TAB for c in C_TAB
            for name, rb in branch_options()]
    rs, l, c, rb = (np.array([g[k] for g in grid], float) for k in (0, 1, 2, 4))
    peak = np.zeros(len(grid))
    for ph in (0.0, np.pi / 2):
        t, vab, i1, _ = simulate(rs + RINT, l, c, rb, n=1, phase=ph, t_end=0.2, dt=50e-6)
        peak = np.maximum(peak, i1.max(0))
    t, vab, i3, _ = simulate(rs + RINT, l, c, rb, n=3, t_end=0.5, dt=50e-6)
    m = metrics(t, vab, i3)
    ok = (peak <= IMAX) & (damping(rs + RINT, l, c) >= 1)
    best = m["mean"][ok].max()
    short = np.where(ok & (m["mean"] >= keep * best))[0]
    g = {k: gain(1e4, rs[k] + RINT, l[k], c[k]) for k in short}
    order = sorted(short, key=lambda k: (round(g[k], 5), -m["mean"][k]))
    return grid, ok, best, [(grid[k], g[k], m["mean"][k], peak[k] * 1e3) for k in order]


def ivp_check(Rs, L, C, Rb, n=3, t_end=0.5):
    R1 = Rs + 2 * RINT

    def u_of(i, v):
        u = v + RINT * i
        g = n / Rb
        return np.where(u > VLED, (u + RINT * g * VLED) / (1 + RINT * g), u)

    def f(t, y):
        u = u_of(y[0], y[1])
        return [(VP * np.sin(W * t) - R1 * y[0] - u) / L,
                (y[0] - n * max(0.0, (u - VLED) / Rb)) / C]
    te = np.arange(int(t_end / 25e-6) + 1) * 25e-6
    s = solve_ivp(f, (0, te[-1]), [0, 0], method="Radau", t_eval=te, rtol=1e-8, atol=1e-10, max_step=1e-3)
    return te, np.maximum(0, (u_of(*s.y) - VLED) / Rb)


def bridge(Rs, L, C, rc, Rb, n=3, vd=0.7, t_end=1.0, dt=5e-6):
    N = int(round(t_end / dt)); t = np.arange(N + 1) * dt
    vs = np.abs(VP * np.sin(W * t)) - 2 * vd
    i = v = 0.0; vab = np.zeros(N + 1); ib = np.zeros(N + 1); R1 = Rs + 2 * RINT
    g = n / Rb
    for k in range(1, N + 1):
        i = max(0.0, (i + dt / L * (vs[k] - v)) / (1 + dt / L * (R1 + rc)))
        u = v + rc * i
        if u > VLED:
            u = (u + rc * g * VLED) / (1 + rc * g)
        ib[k] = max(0.0, (u - VLED) / Rb); vab[k] = u
        v += dt / C * (i - n * ib[k])
    return t, vab, ib


def quasi_static(Rtot, vp=VP):
    th = np.arccos(VLED / vp)
    return (vp - VLED) / Rtot * 1e3, (vp * np.sin(th) - VLED * th) / (np.pi * Rtot) * 1e3, th / np.pi * 100


def main():
    out = open("results.txt", "w", encoding="utf-8")

    def say(*a):
        print(*a); print(*a, file=out)

    grid, ok, best, rank = sweep(KEEP)
    say(f"sweep: {len(grid)} designs, {ok.sum()} feasible, best mean {best:.2f} mA, shortlist {len(rank)} (>= {KEEP:.0%} of best)")
    bright = min(rank, key=lambda x: (-round(x[2], 2), x[1]))
    say(f"brightest option: {bright[0]}  gain(10 kHz)={bright[1]:.4f}  mean={bright[2]:.2f}")
    for (rs, l, c, name, rb), g, mean, pk in rank[:6]:
        say(f"  Rs={rs} L={l:g} C={c:g} Rled={'+'.join(map(str, name))}  gain(10 kHz)={g:.4f}  fc={cutoff(rs+RINT,l,c):.0f} Hz  mean={mean:.2f}  peak(1 LED)={pk:.2f}  zeta={damping(rs+RINT,l,c):.2f}")
    (rs, l, c, name, rb), _, _, _ = rank[0]
    Rs = rs + RINT

    def report(label, res):
        t, vab, i = res[:3]
        m = metrics(t, vab, i)
        say(f"{label:34s}" + "  ".join(f"{k}={float(np.ravel(x)[0]):.3f}" for k, x in m.items()))
        return m
    d3 = simulate(Rs, l, c, rb)
    report("chosen, 3 LEDs", d3)
    report("chosen, 2 LEDs", simulate(Rs, l, c, rb, n=2))
    report("chosen, 1 LED", simulate(Rs, l, c, rb, n=1))
    report("chosen, 1 LED, crest switch-on", simulate(Rs, l, c, rb, n=1, phase=np.pi / 2))
    report("chosen, 5 V read as peak", simulate(Rs, l, c, rb, vp=5.0))
    s = d3[0] >= d3[0][-1] - 4 / F - 1e-9; s[-1] = False
    say("DC check: mean v_ab = %.4f V, -(Rs+2r)*3*mean i = %.4f V" %
        (d3[1][s].mean(), -(Rs + 2 * RINT) * 3 * d3[2][s].mean()))
    r3 = Rs + 2 * RINT
    say("quasi-static (peak, mean, duty) 3 LEDs:", "%.3f %.3f %.2f" % quasi_static(rb + 3 * r3))
    say("source: apparent rms current %.2f mA" % (np.sqrt((d3[3][s] ** 2).mean()) * 1e3))
    for f in (20, 1000, 10000):
        say(f"unloaded filter gain at {f} Hz: {gain(f, Rs, l, c):.4f}")
    report("no filter (Rs=0.1, L=2uH, C=1uF)", simulate(RINT, 2e-6, 1e-6, rb))
    report("unfiltered branch 1 LED", simulate(0.0, 2e-6, 1e-6, rb, n=1))
    res = simulate(0.0, 0.4, 7 * 22e-6, rb, rc=RINT / 7, t_end=2.0)
    report("near resonance 400 mH, 7x22 uF", res)

    ref_t, ref = ivp_check(Rs, l, c, rb)
    say("max |trapezoid - Radau| = %.4f uA" % (np.abs(d3[2][:, 0] - ref).max() * 1e6))
    fine = simulate(Rs, l, c, rb, t_end=0.05, dt=3.125e-6)[2][:, 0]
    for q in (16, 8, 4, 2):
        i = simulate(Rs, l, c, rb, t_end=0.05, dt=q * 3.125e-6)[2][:, 0]
        say(f"  dt={q*3.125:.2f} us  max error {np.abs(i - fine[::q]).max()*1e6:.4f} uA")

    nb = 45
    br = bridge(Rs, l, nb * c, RINT / nb, rb)
    report(f"bridge outlook, {nb}x C", br)
    q = br[0] >= br[0][-1] - 4 / F
    say("bridge ripple %.3f V, min LED current %.2f mA" % (np.ptp(br[1][q]), br[2][q].min() * 1e3))

    B, O = "#257de0", "#f47230"
    plt.rcParams.update({"font.size": 8, "font.family": "Arial", "axes.spines.top": False, "axes.spines.right": False,
                         "axes.edgecolor": "#898781", "axes.grid": True, "grid.color": "#e1e0d9", "grid.linewidth": .5,
                         "axes.axisbelow": True, "axes.titlesize": 8, "axes.titleweight": "bold", "axes.titlelocation": "left"})
    fig, ax = plt.subplots(1, 3, figsize=(7.3, 2.15))
    t0 = 0.3
    w = (d3[0] >= t0 - 1e-9) & (d3[0] <= t0 + .1 + 1e-9); x = (d3[0][w] - t0) * 1e3
    vab = d3[1][w, 0]
    ax[0].plot(x, vab, color=B, lw=1.6)
    ax[0].axhline(VLED, color="#52514e", lw=.8, ls="--"); ax[0].text(100, 2.25, "2 V", ha="right", color="#52514e")
    ax[0].fill_between(x, VLED, vab, where=vab > VLED, color=B, alpha=.2, lw=0)
    ax[0].set(title="(a) Voltage $v_{ab}$, table parts only", xlabel="time (ms)", ylabel="V", ylim=(-8, 8))
    ax[1].plot(x, d3[2][w, 0] * 1e3, color=B, lw=1.6)
    ax[1].axhline(20, color="#52514e", lw=.8, ls="--"); ax[1].text(100, 20.4, "20 mA limit", ha="right", color="#52514e")
    ax[1].set(title="(b) Current in one LED", xlabel="time (ms)", ylabel="mA", ylim=(0, 23))
    wb = (br[0] >= .9 - 1e-9); xb = (br[0][wb] - .9) * 1e3
    ax[2].plot(x, vab, color=B, lw=1.6, label="table parts only")
    ax[2].plot(xb[::20], br[1][wb][::20], color=O, lw=1.6, label="with added diode bridge")
    ax[2].axhline(VLED, color="#52514e", lw=.8, ls="--")
    ax[2].set(title="(c) $v_{ab}$ if a bridge is added", xlabel="time (ms)", ylabel="V", ylim=(-8, 11))
    ax[2].legend(frameon=False, loc="upper left", fontsize=7, borderaxespad=0, handlelength=1.4)
    fig.tight_layout(w_pad=1.2); fig.savefig("fig_waveforms.svg"); fig.savefig("fig_waveforms.png", dpi=200)

    pk = d3[2].max()
    assert pk <= IMAX and simulate(Rs, l, c, rb, n=1, phase=np.pi / 2)[2].max() <= IMAX
    assert np.abs(d3[2][:, 0] - ref).max() < 2e-5
    assert d3[1][s].mean() < 0, "a passive network must not give positive mean v_ab"
    say("all self-checks passed")


if __name__ == "__main__":
    main()
