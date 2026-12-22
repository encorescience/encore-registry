"""The three-layer model of Cecchini et al. (Eqs. 2 to 4), after the paper's MATLAB code.

Source: script_runModel.m and f_loadStimuli.m of
https://github.com/gloriacec/Model_ConsequenceBasedDecisionMaking at commit
067034d3b3de29e9ab290f1f1c01e206debfeddc. Kept from the code: step 0.1 ms, 2000 ms per trial, rates held
at zero for the first 500 steps, a decision not before 1000 steps, noise added as sigma * randn / tau
per step, noise of Eq. 2 divided by (t + 1) squared, a random choice when no threshold is reached.

Changed for speed only: the rates stop at the decision, as nothing later uses them; the intended
decision stops once its noise is spent and it is within 1e-6 of 0 or 1 (it is then on its attractor), and
is read at that point where the code reads it at the end of the trial. `simulate(..., full=True)` runs
every step; the notebook compares the two.

Readings the paper leaves open (claims file, fig7a, fig7b):
- scaling "code": each pair centred on 0.5, input = alpha + s * beta, with beta = 0.055 - 2.5 alpha
  (0.1 for the alpha of 2.5.1, -0.018); "text": the scaling of 2.5.1, alpha = -0.018 with beta between 0
  and 0.1, on the stimuli as shown ("raw") or centred as in the code ("centred"). In the fits, "tied" keeps
  the code's relation while beta varies, alpha = (0.055 - beta) / 2.5 (`alpha_of`). The paper's text fixes
  alpha (2.5.1), and the claims file follows it, so "tied" is a variant taken from the code.
- reward term "code": 0.2 times the sign of the change in mean stimulus, and for the last trial of the
  sign of the obtained stimulus minus the mean; "text": the change in mean stimulus (2.3.3), which
  leaves the last trial undefined, so that trial takes the obtained stimulus minus the mean.

Assumed: the initial bias of nH 0 blocks is 1 (always aim for the larger), as the paper states none. The code
accepts 0.3 to 0.7 only; the check in model.ipynb gives the RTs for 0.5, 0.7 and 1.
"""
import numba as nb
import numpy as np
from llvmlite import ir
from numba.extending import intrinsic
from numba.np.random._constants import fi_double, ki_double, wi_double

ALPHA, GAIN = -0.018, {0: 0.0, 1: 0.3, 2: 0.19}
DT, STEPS, TAU_PSI = 0.1, 20000, 10.0
F_MAX, KK, THETA, W_P, W_M = 0.04, 0.022, 0.015, 1.4, 1.5


# Speed: the generator is NumPy's PCG64 and its ziggurat normal, written out so that a draw is not a call into NumPy, and
# the sigmoid is read from a table. `same_draws` compares the draws with NumPy's (model.ipynb, sanity).
KI, WI, FI = (np.array(x) for x in (ki_double, wi_double, fi_double))
_U = np.uint64
PCG_MULTIPLIER = 0x2360ED051FC65DA44385DF649FCCF645
U_MIN, U_N = -16.0, 1024  # table of the sigmoid from -16 to 16, 1024 points per unit: value, slope, half the curvature
_S = 1.0 / (1.0 + np.exp(-(U_MIN + np.arange(32 * U_N + 1) / U_N)))
SIGMOID = F_MAX * np.c_[_S, _S * (1 - _S), _S * (1 - _S) * (1 - 2 * _S) / 2]


@intrinsic
def _pcg(typingctx, high, low, inc_high, inc_low):
    """One step of PCG64 in 128-bit arithmetic: the new state (high, low) and the 64 bits drawn."""
    u8 = nb.types.uint64
    sig = nb.types.UniTuple(u8, 3)(u8, u8, u8, u8)

    def codegen(context, b, signature, args):
        big, word = ir.IntType(128), ir.IntType(64)
        join = lambda h, l: b.or_(b.shl(b.zext(h, big), big(64)), b.zext(l, big))
        x = b.add(b.mul(join(args[0], args[1]), big(PCG_MULTIPLIER)), join(args[2], args[3]))
        h, l = b.trunc(b.lshr(x, big(64)), word), b.trunc(x, word)
        v, k = b.xor(h, l), b.lshr(h, word(58))
        out = b.or_(b.lshr(v, k), b.shl(v, b.and_(b.sub(word(64), k), word(63))))
        return context.make_tuple(b, signature.return_type, (h, l, out))
    return sig, codegen


@nb.njit(cache=True, nogil=True, inline="always")
def _next(st):
    st[_U(0)], st[_U(1)], r = _pcg(st[_U(0)], st[_U(1)], st[_U(2)], st[_U(3)])
    return r


@nb.njit(cache=True, nogil=True, inline="always")
def _uniform(st):
    return (_next(st) >> _U(11)) * (1.0 / 9007199254740992.0)


@nb.njit(cache=True, nogil=True)
def _normal_tail(st, i, x, neg):
    """The rare branch of the ziggurat. Returns whether a value was accepted, and the value."""
    i = np.int64(i)
    if i == 0:
        while True:
            xx = -0.27366123732975828 * np.log1p(-_uniform(st))
            yy = -np.log1p(-_uniform(st))
            if yy + yy > xx * xx:
                v = 3.6541528853610088 + xx
                return True, -v if neg else v
    return (FI[i - 1] - FI[i]) * _uniform(st) + FI[i] < np.exp(-0.5 * x * x), x


@nb.njit(cache=True, nogil=True, inline="always")
def _normal(st):
    while True:
        r = _next(st)
        i = r & _U(0xFF)
        r >>= _U(8)
        sign, m = r & _U(1), (r >> _U(1)) & _U(0x000FFFFFFFFFFFFF)
        x = np.float64(np.int64(m)) * WI[i] * (1.0 - 2.0 * np.float64(np.int64(sign)))
        if m < KI[i]:
            return x
        ok, x = _normal_tail(st, i, x, ((m >> _U(8)) & _U(1)) == _U(1))
        if ok:
            return x


@nb.njit(cache=True, nogil=True, inline="always")
def _rate(u):
    """F_MAX / (1 + exp(-u)): second-order expansion at the nearest point of the table (error below 1e-13)."""
    z = (u - U_MIN) * U_N + 0.5
    if z < 0 or z >= 32 * U_N:
        return F_MAX / (1.0 + np.exp(-u))
    k = np.int64(z)
    h, i = (z - 0.5 - k) * (1.0 / U_N), _U(k)
    return SIGMOID[i, _U(0)] + h * (SIGMOID[i, _U(1)] + h * SIGMOID[i, _U(2)])


def _state(rng):
    x = rng.bit_generator.state["state"]
    return np.array([v >> k & 0xFFFFFFFFFFFFFFFF for v in (x["state"], x["inc"]) for k in (64, 0)], np.uint64)


@nb.njit(cache=True, nogil=True)
def _draws(st, n):
    return np.array([_normal(st) for _ in range(n)]), np.array([_uniform(st) for _ in range(5)])


def same_draws(rng, n=1_000_000):
    """Whether the generator above gives NumPy's own normal and uniform draws."""
    a = _draws(_state(rng), n)
    return bool((a[0] == rng.standard_normal(n)).all() and (a[1] == rng.random(5)).all())


@nb.njit(cache=True, fastmath=True, nogil=True)
def _trial(st, l_big, l_small, psi0, tau, delta, sigma, s_psi, full):
    """RT (ms), whether the larger was chosen, whether no decision was reached, final intention."""
    psi, a, b, t = psi0, 0.0, 0.0, 0
    decided, rt, big = False, STEPS * DT, False
    c, d, settled = DT / tau, sigma / tau, False
    while t < STEPS - 1:
        t += 1  # MATLAB index; the time of step t is t * DT
        psi_t = psi
        if not settled:
            time = t * DT + 1.0
            psi = psi_t + DT / TAU_PSI * (-4.0 * psi_t * (psi_t - 1.0) * (psi_t - 0.5)) \
                + s_psi * _normal(st) / (time * time) / TAU_PSI
            if not full and t > 1000 and min(abs(psi), abs(psi - 1.0)) < 1e-6:
                settled, psi = True, float(round(psi))
                if not decided:  # the input is now constant: the same two equations, in a short loop
                    la, lb = (l_big, l_small) if psi_t > 0.5 else (l_small, l_big)
                    la, lb = (la - THETA) / KK, (lb - THETA) / KK
                    wp, wm = W_P / KK, W_M / KK
                    while t < STEPS - 1:
                        if abs(a - b) > delta:
                            return t * DT, a > b, False, psi
                        fa = _rate(la + wp * a - wm * b)
                        fb = _rate(lb + wp * b - wm * a)
                        a += c * (fa - a) + d * _normal(st)
                        b += c * (fb - b) + d * _normal(st)
                        t += 1
                    return STEPS * DT, _uniform(st) < 0.5, True, psi
        if t < 500:  # the code sets both rates to zero before each of these steps
            a = b = 0.0
        if not decided or full:
            if not decided and t > 1000 and abs(a - b) > delta:
                decided, rt, big = True, t * DT, a > b
                if not full:
                    if settled:
                        break
                    continue
            if t >= 499 or full:
                ia = (1.0 - psi_t) * l_small + psi_t * l_big + W_P * a - W_M * b
                ib = (1.0 - psi_t) * l_big + psi_t * l_small + W_P * b - W_M * a
                a, b = (a + c * (_rate((ia - THETA) / KK) - a) + d * _normal(st),
                        b + c * (_rate((ib - THETA) / KK) - b) + d * _normal(st))
        elif settled:
            break
    if not decided:
        big = _uniform(st) < 0.5
    return rt, big, not decided, float(round(psi))


@nb.njit(cache=True, nogil=True)
def _block(st, M, dS, nH, G, phi0, k, tau, delta, sigma, s_psi, alpha, beta, centred, sign_reward, full,
           RT, BIG, UND, PF, PHI):
    phi = phi0.copy()
    n = nH + 1
    # smallest and largest episode totals over all choice sequences
    for e in range(len(M)):
        lo, hi = 1e9, -1e9
        for s in range(2 ** n):
            m, tot = M[e], 0.0
            for j in range(n):
                c = 1.0 if (s >> j) & 1 else -1.0
                tot += m + c * dS[e] / 2
                m -= c * G
            lo, hi = min(lo, tot), max(hi, tot)
        m, tot, und = M[e], 0.0, False
        start = phi.copy()
        for j in range(n):
            PHI[e, j] = start[j]
            base = 0.5 if centred else m
            lb, ls = (base + dS[e] / 2) * beta + alpha, (base - dS[e] / 2) * beta + alpha
            rt, big, undecided, psi = _trial(st, lb, ls, start[j], tau, delta, sigma, s_psi, full)
            i = e * n + j
            RT[i], BIG[i], UND[i] = rt, big, undecided
            got = 0.0 if undecided else m + (dS[e] / 2 if big else -dS[e] / 2)
            und |= undecided
            tot += got
            nxt = m - (G if big else -G)
            r = (got - m) if j == n - 1 else (nxt - m)
            if sign_reward:
                r = 0.2 * np.sign(r)
            phi[j] = start[j] + k * r * (2 * psi - 1) * start[j] ** 2 * (1 - start[j]) ** 2
            m = nxt
        PF[e] = 0.0 if und else (tot - lo) / (hi - lo)


def simulate(rng, M, dS, nH, runs, tau, delta, sigma, k=0.0, s_psi=0.4, phi0=None, alpha=ALPHA, beta=0.1,
             centred=True, reward="code", full=False):
    """Repeated runs of a block. Returns arrays by run: RT, larger chosen, undecided, PF, phi."""
    n, E = nH + 1, len(M)
    phi0 = np.full(n, 1.0 if nH == 0 else 0.5) if phi0 is None else np.asarray(phi0, float)
    RT, PF, PHI = np.empty((runs, E * n)), np.empty((runs, E)), np.empty((runs, E, n))
    BIG, UND = np.empty((runs, E * n), bool), np.empty((runs, E * n), bool)
    st = _state(rng)
    for r in range(runs):
        _block(st, np.asarray(M, float), np.asarray(dS, float), nH, GAIN[nH], phi0, k, tau, delta, sigma,
               s_psi, alpha, beta, centred, reward == "code", full, RT[r], BIG[r], UND[r], PF[r], PHI[r])
    full_state = rng.bit_generator.state  # leave the generator where the draws ended
    full_state["state"]["state"] = int(st[0]) << 64 | int(st[1])
    rng.bit_generator.state = full_state
    return dict(RT=RT, big=BIG, undecided=UND, PF=PF, phi=PHI)


def optimal(sim, nH):
    """Whether each episode followed the optimal strategy; an undecided trial makes it not optimal."""
    n = nH + 1
    b = sim["big"].reshape(len(sim["big"]), -1, n)
    want = np.r_[np.zeros(nH, bool), True]
    return (b == want).all(2) & ~sim["undecided"].reshape(b.shape).any(2)


@nb.njit(cache=True, nogil=True)
def psi_end(rng, psi0, s_psi, runs):
    """Final intended decision of Eq. 2 for repeated runs."""
    out = np.empty(runs)
    for r in range(runs):
        psi = psi0
        for t in range(1, STEPS):
            time = t * DT + 1.0
            psi += DT / TAU_PSI * (-4.0 * psi * (psi - 1.0) * (psi - 0.5)) \
                + s_psi * rng.standard_normal() / (time * time) / TAU_PSI
        out[r] = psi
    return out


# ---------------------------------------------------------------- learning time and fits
@nb.njit(cache=True, nogil=True)
def learn_times(opt, dS, drop):
    """Learning point per run: number of the episode that starts the streak, nan when the rule is
    never met. Rule as cdm.learn_point with hard episodes removed; `drop` marks episodes left out."""
    out = np.full(len(opt), np.nan)
    ix = np.empty(opt.shape[1], np.int64)
    for r in range(len(opt)):
        n = 0
        for e in range(opt.shape[1]):
            if dS[e] > 0.011 and not drop[r, e]:
                ix[n] = e
                n += 1
        for i in range(n - 9):
            s = 0
            for j in range(i, i + 10):
                s += opt[r, ix[j]]
            if s < 9:
                continue
            q = 0
            for j in range(i + 10, n):
                q += opt[r, ix[j]]
            if n == i + 10 or q >= 0.75 * (n - i - 10):
                out[r] = ix[i] + 1
                break
    return out


def sim_learn(sim, nH, dS):
    """Learning points of simulated runs (nan when not learned); undecided episodes left out."""
    und = sim["undecided"].reshape(len(sim["PF"]), -1, nH + 1).any(2)
    return learn_times(optimal(sim, nH), np.asarray(dS, float), und)


@nb.njit(cache=True, nogil=True)
def _ks_shift(x, y, shifts):
    """Smallest Kolmogorov-Smirnov distance of sorted samples x + shift and y, and that shift."""
    best, arg, n, m = 2.0, 0.0, len(x), len(y)
    for s in shifts:
        i = j = 0
        d = 0.0
        while i < n and j < m:
            v = min(x[i] + s, y[j])
            while i < n and x[i] + s <= v:
                i += 1
            while j < m and y[j] <= v:
                j += 1
            d = max(d, abs(i / n - j / m))
        if d < best - 1e-12:
            best, arg = d, s
    return best, arg


# the bounds of the time shift added to the model's RT are not stated: two readings
SHIFTS = {w: np.array(sorted(np.arange(-w, w + 1.0, 20.0), key=abs)) for w in (1000, 200)}
TAUS = np.arange(25.0, 96.0, 7.0)


def alpha_of(beta, tied):
    """Offset of the stimuli: -0.018 (2.5.1), or tied to beta as in script_runModel.m, beta = 0.055 - 2.5 alpha."""
    return (0.055 - beta) / 2.5 if tied else ALPHA


def delta_of(tau):
    return 2.57e-4 * tau + 0.0076


def rt_grid(rng, pool, M, dS, taus, betas, centred, runs=1, tied=False):
    """Step 1 simulations: sorted RT and VD of a 100-trial nH 0 block for each (tau, beta). One run per point, as
    2.5.1 says ("We ran 100-trial simulations ... for each combination"); more runs are a variant."""
    keys = [(t, b) for t in taus for b in betas]

    def one(a):
        (t, b), g = a
        s = simulate(g, M, dS, 0, runs, t, delta_of(t), 0.001, beta=b, alpha=alpha_of(b, tied), centred=centred)
        return np.sort(s["RT"].ravel()), s["big"][:, dS < 0.011].mean()
    return dict(zip(keys, pool.map(one, zip(keys, rng.spawn(len(keys))))))


def fit_rt(rt, vd, grid, shifts):
    """Step 1: the (tau, beta) with the smallest KSD + 0.4 |VD difference|."""
    y, best = np.sort(rt), None
    for (t, b), (x, v) in grid.items():
        ks, s = _ks_shift(x, y, shifts)
        m = ks + 0.4 * abs(v - vd)
        if best is None or m < best["M"] - 1e-12:
            best = dict(M=m, tau=t, beta=b, ks=ks, shift=s, vd_sim=v)
    return best


def learning_grid(rng, pool, M, dS, tau, beta, phi0, ks, centred, reward, runs=50, s_psi=0.6, tied=False):
    """Step 3 simulations: for each k, mean PF over the first five episodes and learning points."""
    def one(a):
        k, g = a
        s = simulate(g, M, dS, 1, runs, tau, delta_of(tau), 0.001, k=k, s_psi=s_psi, phi0=phi0, beta=beta,
                     alpha=alpha_of(beta, tied), centred=centred, reward=reward)
        return s["PF"][:, :5].mean(0), sim_learn(s, 1, dS)
    return dict(zip(ks, pool.map(one, zip(ks, rng.spawn(len(ks))))))


def tl_difference(tl, sims, unlearned, n=50):
    """|participant - model mean| in episodes. `unlearned`: "above" sets no learning to n + 1, "out" leaves
    such runs out of the mean (no learning on both sides is then a difference of 0, on one side of n)."""
    if unlearned == "above":
        return abs((n + 1 if np.isnan(tl) else tl) - np.where(np.isnan(sims), n + 1, sims).mean())
    if np.isnan(sims).all():
        return 0.0 if np.isnan(tl) else float(n)
    return float(n) if np.isnan(tl) else abs(tl - np.nanmean(sims))


def fit_k(pf5, tl, grid, unlearned="above", unit="episodes", kmax=3.0):
    """Step 3: the k with the smallest L + 0.1 I. pf5 is the PF of the first five episodes."""
    best = None
    for k, (pf, sims) in grid.items():
        if k > kmax + 1e-9:
            continue
        d = tl_difference(tl, sims, unlearned)
        # a simulated data set can have no decision in all five episodes; then only the learning time counts
        mse = np.nanmean((pf - pf5) ** 2) if np.isfinite(pf5).any() else 0.0
        c = (d if unit == "episodes" else d / 50) + 0.1 * mse
        if best is None or c < best["cost"] - 1e-12:
            best = dict(cost=c, k=k, gf_pf=1 - mse, gf_tl=1 - d / 50, tl_sim=np.nanmean(sims) if
                        (~np.isnan(sims)).any() else np.nan, learned=float((~np.isnan(sims)).mean()))
    return best
