"""Loading and models for Keren et al. (2021), eLife 10:e62051, on OpenNeuro ds003709.

Where each choice comes from (letters are those of the opening comment of claims/keren-2021.yaml):
- Models (M): Equations 2 to 8, Supplementary file 2. E of the Primacy model is 0 on trial 1 (deposited notebook
  mturk_lta_indiv, cell 5). `decay` is Equations S1 and S2 with t_max = 30.
- Fit (F): Equation 13, ratings with t >= 11, lambda_xi = 10, lambda_beta = 100, betas >= 0. The minimum is found by a
  projected Gauss-Newton method on all participants together, from three starts of xi, with a search of xi over a grid
  for each participant given the group means. The claims file calls the optimizer a standard choice.
- Code variant: `fullcode`, `streamcode`. As tensorflow_rldm_models does, ratings are carried forward to unrated trials,
  the sum runs over the last 10 trials with the current one weighted by gamma, and the group penalty is added once for
  every fitted trial (create_graph and train in models.py), which multiplies it by the number of trials.
- Streaming error (S) and test (W): one-sided signed-rank test, normal approximation with continuity correction, the form
  that gives the z-values of Table 1.
- Lab mood ratings are slider values from 72 to 952 with no stated scale (assumption). The paper's mood runs from 0 to 1 (Figure 2B)
  and Equation 14 has the targets of the task at 0% and 100% of the mood scale. The online tables record a slider from 0 to 1 with
  targets 0 and 1. The lab equivalent is (value - 72) / 880, which maps the ends of the slider to 0 and 1, and it is used for
  every claim (LAB). Variant: value / 1000. The deposited preprocessing notebook writes targets of 0.07 and 0.955, the
  lab task's 70 and 955 divided by 1000, which speaks for it, but no code for the lab ratings is deposited.
- Mixed models: Equation 17, REML as nlme's default, unstructured random effects.
"""

import collections, hashlib, io, json, time, zipfile, zlib
import numpy as np, numba as nb, pandas as pd, requests
import openpyxl
from scipy.optimize import minimize
from scipy.stats import wilcoxon

DATASET, VERSION = "ds003709", "1.0.0"
PAPER = "keren-2021"
OSF = "https://files.osf.io/v1/resources/vw7sz/providers/osfstorage/"
FOLDERS = {
    "random": "5f404e5a746a8101231a4d65",
    "structured": "5f404e6b746a8101141a6906",
    "adaptive": "5f404e7ff5791500d8ea897c",
}
OSF_DIGEST = "bb3fa3dc21ccef38ee12f252d40c8f4096bb3590d829f7b955c2c57ddf016dc9"  # sha256 of the sorted "name sha256" lines of the 230 behavioral files
FIG4 = {
    "3dMVM_MoodQ_EV_LTAvsRut+tlrc.HEAD": (
        "https://osf.io/download/cepg9/",
        "1b846ce5b65cddf766f6d9ce143ef3a33494838cb1a312d0df2c2cd7a1f9ebb5",
    ),
    "3dMVM_MoodQ_LTAw_06302019+tlrc.HEAD": (
        "https://osf.io/download/n8ymk/",
        "df6cbcf4548cbe12260586159bcef7d53e060e7724c578cb540aaa6defbddc7b",
    ),
    "3dMVM_MoodQ_EV_LTAvsRut+tlrc.BRIK": (
        "https://osf.io/download/qp9uy/",
        "3293a3f828ba775a2ad90715e74e717c779b1b20caa02f18eec11db654c7d524",
    ),
    "3dMVM_MoodQ_LTAw_06302019+tlrc.BRIK": (
        "https://osf.io/download/fh7qg/",
        "cd5882dd2e00549e852627c10c7e5e6ae567f96d2c378598de4f1010ea677a5b",
    ),
}
SCALES = {"(x-72)/880": (72.0, 880.0), "x/1000": (0.0, 1000.0)}
LAB = "(x-72)/880"
SCRIPTS = {  # the paper's deposited fMRI scripts
    "afni_proc": ("5f40e20df5791500e1eacce7", "99389739a908412689f6fe035490ed922a647a87d059c0bf5737594af680f363"),
    "3dMVM": ("5f40e20dbacde8013d33c45d", "2d849c919c60420ac33a9415b17e8eb6a8cb8377c082018ce11a49a6b69b08ed"),
}
CODE = {  # the paper's deposited modeling notebooks
    "mturk_preprocessing": ("5f404b04bacde8012233fbb7", "b85ba8d8cb72f663b7903728a97188aa699f782270ecd50dd35968e4793e2994"),
    "mturk_lta_indiv": ("5f404b04f5791500cfea9ee1", "0e8140e9617be8dead6c83e59cf2b993a2e6032c872327239ef36efd9feb16e0"),
    "mturk_rutledge_indiv": ("5f404b04bacde80123340c0d", "d09641421cad6d5106d4a594a907fe3e9008c455c4ee55739b4292c57c64b815"),
}


def seed(claim, add=0):
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + add


def get(url, tries=8, **kw):
    """The bytes at a URL, read into memory. OSF answers 429 when asked too often, so waits grow to a minute."""
    for k in range(tries):
        try:
            r = requests.get(url, timeout=180, **kw)
            r.raise_for_status()
            return r.content
        except requests.RequestException as e:
            err = e
            time.sleep(min(60, 3 * 2**k))
    raise err


def files():
    """{path: (pinned url, id, size)} of every file of the snapshot"""
    q = (
        '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed directory id urls } } }'
        % (DATASET, VERSION)
    )
    for k in range(6):
        try:
            r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
            r.raise_for_status()
            L = r.json()["data"]["snapshot"]["files"]
            break
        except (requests.RequestException, TypeError, KeyError) as e:
            err = e
            time.sleep(5 * 2**k)
    else:
        raise err
    return {f["filename"]: (f["urls"][0], f["id"], f["size"]) for f in L if not f["directory"]}


def tsv(F, name):
    return pd.read_csv(io.BytesIO(get(F[name][0])), sep="\t", na_values="n/a")


def events(F):
    """{subject: events table}"""
    from concurrent.futures import ThreadPoolExecutor

    names = sorted(n for n in F if n.endswith("_events.tsv"))
    with ThreadPoolExecutor(8) as p:
        return dict(zip([n.split("/")[0] for n in names], p.map(lambda n: tsv(F, n), names)))


def adolescents(E):
    """trial values and ratings of each adolescent, from the events tables. A is the outcome received (amount_change)."""
    out = {}
    for s, e in sorted(E.items()):
        t = e[e.trial_phase == "GetAnswer"].sort_values("trial_number")
        h = e[e.trial_phase == "TrialHappiness"].dropna(subset=["slider_response"])
        A = np.where(
            t.outcome == "Certain",
            t.certain_amount,
            np.where(t.outcome == "Outcome1", t.outcome1_amount, t.outcome2_amount),
        ).astype(float)
        assert np.allclose(A, t.amount_change)
        r = np.full(len(t), np.nan)
        r[h.trial_number.astype(int).values - 1] = h.slider_response.values
        o = t[["outcome1_amount", "outcome2_amount"]].values
        out[s] = dict(H=o.max(1), L=o.min(1), C=t.certain_amount.values, A=A, g=(t.outcome != "Certain").values, r=r)
    return out


def online():
    """the tables of the online samples, {(sample, file name): table}, and the digest of their checksums"""
    out, lines = {}, []
    for sample, folder in FOLDERS.items():
        z = zipfile.ZipFile(io.BytesIO(get(OSF + folder + "/?zip=")))
        for m in z.namelist():
            b = z.read(m)
            if not b:
                continue
            n = m.split("/")[-1]
            lines.append(n + " " + hashlib.sha256(b).hexdigest())
            out[sample, n] = pd.read_excel(io.BytesIO(b)) if n.endswith("xlsx") else pd.read_csv(io.BytesIO(b))
        time.sleep(5)
    return out, hashlib.sha256("\n".join(sorted(lines)).encode()).hexdigest()


def notebook(name):
    """the cells of one of the paper's deposited notebooks, checked by sha256"""
    i, h = CODE[name]
    b = get(OSF + i)
    assert hashlib.sha256(b).hexdigest() == h, "the notebook has changed"
    return json.loads(b)["cells"]


def script(name):
    """the text of one of the paper's deposited fMRI scripts, checked by sha256"""
    i, h = SCRIPTS[name]
    b = get(OSF + i)
    assert hashlib.sha256(b).hexdigest() == h, "the script has changed"
    return b.decode()


def printed_weights(name):
    """the table of fitted weights a deposited notebook prints, which leaves out the middle rows, indexed by participant number"""
    for c in notebook(name):
        for o in c.get("outputs", []):
            t = "".join(o.get("data", {}).get("text/plain", []))
            if "gamma" in t and "m_0" in t:
                L = [x.split() for x in t.splitlines()]
                return pd.DataFrame({int(x[0]): dict(zip(L[0], map(float, x[1:]))) for x in L[1:] if x and x[0].isdigit()}).T


def adults(T):
    """{sample: {file: trial values and ratings}} of the online tables that hold ratings"""
    out = collections.defaultdict(dict)
    for (g, n), d in sorted(T.items()):
        if "happySlider.response" not in d:
            continue
        t = d[d.outcome.notna()]
        w, l, c = [t[k].values.astype(float) for k in ("winAmount", "loseAmount", "certainAmount")]
        o = t.outcome.values
        out[g][n] = dict(
            H=np.maximum(w, l),
            L=np.minimum(w, l),
            C=c,
            A=np.where(o == "certain", c, np.where(o == "win", w, l)),
            g=o != "certain",
            r=t["happySlider.response"].values.astype(float),
        )
    return dict(out)


def rated(d):
    return d["r"][~np.isnan(d["r"])]


# --- models -------------------------------------------------------------------
def regs(D, model, cert0=True, decay=None):
    """The regressors [participant, trial, term] of a model for a list of participants.
    cert0: whether E and R are 0 on trials where the certain amount was chosen (claims file, M, readings i and ii)."""
    X = []
    for d in D:
        H, L, C, A, g = [d[k] for k in "HLCAg"]
        T = len(A)
        g = g.astype(float)
        prev = np.r_[0, A[:-1]]
        avg = np.r_[0, np.cumsum(A)[:-1] / np.arange(1, T)]
        win = (A == H) * g
        p = (np.r_[0, np.cumsum(win)[:-1]] + 5) / (np.r_[0, np.cumsum(g)[:-1]] + 10)
        mid = (H + L) / 2
        z = g if cert0 else np.ones(T)
        if model == "primacy":
            X.append(np.c_[avg, A - avg])
        elif model == "recency":
            X.append(np.c_[C * (1 - g), mid * g, (A - mid) * g])
        elif model == "dyn":
            E = p * H + (1 - p) * L
            X.append(np.c_[C * (1 - g), E * g, (A - E) * g])
        elif model == "nocert":
            X.append(np.c_[mid * z, (A - mid) * z])
        elif model == "outexp":
            X.append(np.c_[C * (1 - g), prev * z, (A - prev) * z])
        elif model == "dynnocert":
            E = p * H + (1 - p) * L
            X.append(np.c_[E * z, (A - E) * z])
        elif model == "prim_g":
            X.append(np.c_[avg * g, (A - avg) * g])
        elif model == "prim_gC":
            X.append(np.c_[C * (1 - g), avg * g, (A - avg) * g])
        elif model == "legend":
            inc = np.cumsum(A) / np.arange(1, T + 1)
            X.append(np.c_[inc, A - inc])
        elif model == "decay":
            E = np.zeros(T)
            for t in range(1, T + 1):
                n = min(t, 30)
                i = np.arange(t - n + 1, t + 1)
                w = np.exp((i - i[-1]) * np.log(decay))
                w /= w.sum()
                E[t - 1] = (w * A[i - 1]).sum() / n
            X.append(np.c_[E, A - E])
        else:
            raise ValueError(model)
    return np.array(X)


# --- fit ----------------------------------------------------------------------
@nb.njit(nogil=True, cache=False, fastmath=False)
def ewma(X, g, win, off, Z, dZ):
    T, P = X.shape
    if win == 0:
        for v in range(P):
            z = 0.0
            d = 0.0
            for t in range(T):
                d = z + g * d
                z = g * z + X[t, v]
                Z[t, v] = z
                dZ[t, v] = d
    else:
        for v in range(P):
            for t in range(T):
                z = 0.0
                d = 0.0
                w = g if off else 1.0
                k = 1 if off else 0
                for h in range(win):
                    if t - h < 0:
                        break
                    z += w * X[t - h, v]
                    d += k * w / g * X[t - h, v]
                    w *= g
                    k += 1
                Z[t, v] = z
                dZ[t, v] = d


@nb.njit(nogil=True, cache=False)
def solve(A, b, q):
    # Cholesky with jitter, small systems; returns solution of first q dims (b may be matrix)
    L = np.zeros((q, q))
    for i in range(q):
        for j in range(i + 1):
            s = A[i, j]
            for k in range(j):
                s -= L[i, k] * L[j, k]
            if i == j:
                L[i, i] = np.sqrt(max(s, 1e-14))
            else:
                L[i, j] = s / L[j, j]
    x = b.copy()
    for c in range(b.shape[1]):
        for i in range(q):
            s = x[i, c]
            for k in range(i):
                s -= L[i, k] * x[k, c]
            x[i, c] = s / L[i, i]
        for i in range(q - 1, -1, -1):
            s = x[i, c]
            for k in range(i + 1, q):
                s -= L[k, i] * x[k, c]
            x[i, c] = s / L[i, i]
    return x


@nb.njit(nogil=True, cache=False)
def sse(X, y, idx, m, th, win, off, Z, dZ, r):
    S = X.shape[0]
    P = X.shape[2]
    out = np.zeros(S)
    for s in range(S):
        g = 1 / (1 + np.exp(-th[s, P + 1]))
        ewma(X[s], g, win, off, Z[s], dZ[s])
        for k in range(m):
            if np.isnan(y[s, k]):
                r[s, k] = 0.0
                continue
            p = th[s, 0]
            for v in range(P):
                p += th[s, 1 + v] * Z[s, idx[s, k], v]
            r[s, k] = p - y[s, k]
            out[s] += r[s, k] ** 2
    return out


@nb.njit(nogil=True, cache=False)
def pen(th, lam):
    S, q = th.shape
    o = 0.0
    for v in range(1, q):
        m = th[:, v].mean()
        o += lam[v] * ((th[:, v] - m) ** 2).mean()
    return o


@nb.njit(nogil=True, cache=False)
def newton(X, y, idx, m, th, lam, win, off, maxit, tol):
    S, T, P = X.shape
    q = P + 2
    Z = np.zeros((S, T, P))
    dZ = np.zeros((S, T, P))
    r = np.zeros((S, m))
    f = sse(X, y, idx, m, th, win, off, Z, dZ, r).sum() + pen(th, lam)
    mu = 1e-3
    D = 2 * lam / S
    small = 0
    for it in range(maxit):
        A = np.zeros((S, q, q))
        G = np.zeros((S, q))
        act = np.zeros((S, q), nb.boolean)
        mean = np.zeros(q)
        for v in range(q):
            mean[v] = th[:, v].mean()
        J = np.zeros(q)
        for s in range(S):
            g = 1 / (1 + np.exp(-th[s, q - 1]))
            dg = g * (1 - g)
            for k in range(m):
                if np.isnan(y[s, k]):
                    continue
                J[0] = 1.0
                d = 0.0
                for v in range(P):
                    J[1 + v] = Z[s, idx[s, k], v]
                    d += th[s, 1 + v] * dZ[s, idx[s, k], v]
                J[q - 1] = d * dg
                for a in range(q):
                    G[s, a] += 2 * J[a] * r[s, k]
                    for b in range(a + 1):
                        A[s, a, b] += 2 * J[a] * J[b]
            for a in range(q):
                for b in range(a):
                    A[s, b, a] = A[s, a, b]
                G[s, a] += D[a] * (th[s, a] - mean[a])
            for v in range(1, P + 1):
                act[s, v] = (th[s, v] <= 0) and G[s, v] > 0
        ok = False
        for tr in range(12):
            Sm = np.zeros((q, q))
            bm = np.zeros((q, 1))
            W = np.zeros((S, q, q + 1))
            for v in range(1, q):
                Sm[v, v] = S * D[v] + 1e-12
            Sm[0, 0] = 1.0
            for s in range(S):
                M = A[s].copy()
                B = np.zeros((q, q + 1))
                for a in range(q):
                    M[a, a] += D[a] + mu * (A[s, a, a] + 1e-8)
                for a in range(q):
                    B[a, q] = -G[s, a]
                    if a > 0:
                        B[a, a] = D[a]
                    if act[s, a]:
                        M[a, :] = 0.0
                        M[:, a] = 0.0
                        M[a, a] = 1.0
                        B[a, :] = 0.0
                W[s] = solve(M, B, q)
                for a in range(1, q):
                    if act[s, a]:
                        continue
                    for b in range(1, q):
                        Sm[a, b] -= D[a] * W[s, a, b]
                    bm[a, 0] += D[a] * W[s, a, q]
            dm = solve(Sm, bm, q)
            new = th.copy()
            for s in range(S):
                for a in range(q):
                    st = W[s, a, q]
                    for b in range(1, q):
                        st += W[s, a, b] * dm[b, 0]
                    new[s, a] += st
                for v in range(1, P + 1):
                    if new[s, v] < 0:
                        new[s, v] = 0.0
                new[s, q - 1] = min(max(new[s, q - 1], -12.0), 12.0)
            f2 = sse(X, y, idx, m, new, win, off, Z, dZ, r).sum() + pen(new, lam)
            if f2 <= f:
                ok = True
                break
            mu = mu * 6 if mu > 1e-6 else 1e-5
        if not ok:
            sse(X, y, idx, m, th, win, off, Z, dZ, r)
            break
        imp = f - f2
        f = f2
        th = new
        mu = max(mu * 0.2, 1e-9)
        small = small + 1 if imp < tol * (1e-6 + f) else 0
        if small >= 2:
            break
    return th, f


@nb.njit(nogil=True, cache=False)
def gridsearch(X, y, idx, m, th, lam, win, off, grid, changed):
    # for the current group means, the best xi of each subject with exact bounded ridge for mu and beta
    S, T, P = X.shape
    q = P + 2
    D = lam / S
    mean = np.zeros(q)
    out = th.copy()
    for v in range(q):
        mean[v] = th[:, v].mean()
    Z = np.zeros((T, P))
    dZ = np.zeros((T, P))
    n = 0
    for s in range(S):
        def_ = np.inf
        cur = 0.0
        for gi in range(-1, grid.shape[0]):
            xi = th[s, q - 1] if gi < 0 else grid[gi]
            ewma(X[s], 1 / (1 + np.exp(-xi)), win, off, Z, dZ)
            if gi < 0:
                o = 0.0
                for k in range(m):
                    if np.isnan(y[s, k]):
                        continue
                    p = th[s, 0]
                    for v in range(P):
                        p += th[s, 1 + v] * Z[idx[s, k], v]
                    o += (p - y[s, k]) ** 2
                for v in range(1, q):
                    o += D[v] * (th[s, v] - mean[v]) ** 2
                cur = o
                def_ = o * (1 - 1e-7) - 1e-12
                continue
            N = np.zeros((P + 1, P + 1))
            c = np.zeros(P + 1)
            yy = 0.0
            J = np.ones(P + 1)
            for k in range(m):
                if np.isnan(y[s, k]):
                    continue
                for v in range(P):
                    J[1 + v] = Z[idx[s, k], v]
                yy += y[s, k] ** 2
                for a in range(P + 1):
                    c[a] += J[a] * y[s, k]
                    for b in range(P + 1):
                        N[a, b] += J[a] * J[b]
            pc = D[q - 1] * (xi - mean[q - 1]) ** 2
            for v in range(1, P + 1):
                N[v, v] += D[v]
                c[v] += D[v] * mean[v]
                pc += D[v] * mean[v] ** 2
            for sub in range(2**P):
                M = N.copy()
                cc = np.zeros((P + 1, 1))
                cc[:, 0] = c
                for v in range(P):
                    if (sub >> v) & 1:
                        M[1 + v, :] = 0.0
                        M[:, 1 + v] = 0.0
                        M[1 + v, 1 + v] = 1.0
                        cc[1 + v, 0] = 0.0
                b = solve(M, cc, P + 1)[:, 0]
                if b[1:].min() < 0:
                    continue
                o = yy + pc
                for a in range(P + 1):
                    o -= 2 * c[a] * b[a]
                    for d in range(P + 1):
                        o += b[a] * N[a, d] * b[d]
                if o < def_:
                    def_ = o
                    out[s, : P + 1] = b
                    out[s, q - 1] = xi
        if def_ < cur * (1 - 1e-7) - 1e-12:
            n += 1
    changed[0] = n
    return out


@nb.njit(nogil=True, cache=False)
def fit(X, y, idx, m, lam, win, off, starts, grid, th0, use0):
    S, T, P = X.shape
    q = P + 2
    best = np.inf
    bth = np.zeros((S, q))
    ch = np.zeros(1, nb.int64)
    for i in range(-1 if use0 else 0, starts.shape[0]):
        if i < 0:
            th = th0.copy()
        else:
            th = np.zeros((S, q))
            th[:, q - 1] = starts[i]
            for s in range(S):
                th[s, 0] = np.nanmean(y[s, :m])
            th[:, 1 : P + 1] = 0.005
        th, f = newton(X, y, idx, m, th, lam, win, off, 200, 1e-9)
        for rep in range(8):
            t2 = gridsearch(X, y, idx, m, th, lam, win, off, grid, ch)
            if ch[0] == 0:
                break
            t2, f2 = newton(X, y, idx, m, t2, lam, win, off, 200, 1e-9)
            if f2 < f - 1e-9 * (1 + f):
                th = t2
                f = f2
            else:
                break
        if f < best:
            best = f
            bth = th
    return bth, best


@nb.njit(nogil=True, cache=False)
def predict(X, th, win, off):
    S, T, P = X.shape
    Z = np.zeros((T, P))
    dZ = np.zeros((T, P))
    o = np.zeros((S, T))
    for s in range(S):
        ewma(X[s], 1 / (1 + np.exp(-th[s, P + 1])), win, off, Z, dZ)
        for t in range(T):
            o[s, t] = th[s, 0]
            for v in range(P):
                o[s, t] += th[s, 1 + v] * Z[t, v]
    return o


ST = np.array([-1.0, 1.0, 2.5])
GR = np.linspace(-6, 8, 29)
N0 = np.zeros((1, 1))


def lamv(P, k=1.0):
    return np.r_[0, [100.0 * k] * P, 10.0 * k]


def data(D, scale):
    """trial index and value of every rating, padded with NaN where a participant has fewer"""
    I = [np.flatnonzero(~np.isnan(d["r"])) for d in D]
    K = max(map(len, I))
    idx = np.zeros((len(D), K), int)
    y = np.full((len(D), K), np.nan)
    for s, (d, i) in enumerate(zip(D, I)):
        idx[s, : len(i)] = i
        y[s, : len(i)] = d["r"][i]
    return idx, (y if scale is None else (y - scale[0]) / scale[1])


def train(D, scale):
    idx, y = data(D, scale)
    return idx, np.where(idx >= 10, y, np.nan), y  # fitted ratings: trials counted from 1 with t >= 11


def full(D, X, scale=None):
    idx, yt, _ = train(D, scale)
    return fit(X, yt, idx, yt.shape[1], lamv(X.shape[2]), 0, 0, ST, GR, N0, False)[0]


def carried(D, T, scale):
    idx, y = data(D, scale)
    Y = np.full((len(D), T), np.nan)
    for s in range(len(D)):
        k = ~np.isnan(y[s])
        Y[s, idx[s][k]] = y[s][k]
        for t in range(1, T):
            if np.isnan(Y[s, t]):
                Y[s, t] = Y[s, t - 1]
    return Y


def fullcode(D, X, scale=None, mult=True, last=None):
    T = X.shape[1]
    Y = carried(D, T, scale)
    ts = np.arange(11, (last or T - 1) + 1)
    I = np.tile(ts, (len(D), 1))
    return fit(X, Y[:, ts], I, len(ts), lamv(X.shape[2], len(ts) if mult else 1), 10, 1, ST, GR, N0, False)[0], Y


def stream(D, X, scale=None, first=11):
    """squared errors [participant, rating] of ratings `first` on, each predicted from the fit to the ratings before it"""
    idx, yt, y = train(D, scale)
    E = np.full(y.shape, np.nan)
    th = N0
    u = False
    for k in range(first - 1, y.shape[1]):
        th, _ = fit(X, yt[:, :k], idx[:, :k], k, lamv(X.shape[2]), 0, 0, ST, GR, th, u)
        u = True
        p = predict(X, th, 0, 0)
        E[:, k] = (p[np.arange(len(D)), idx[:, k]] - y[:, k]) ** 2
    return E


def streamcode(D, X, scale=None, mult=True, pt=None):
    idx, _ = data(D, scale)
    if pt is None:
        pt = idx[0][idx[0] >= 11]
    E = np.zeros((len(D), len(pt) - 1))
    for i in range(len(pt) - 1):
        th, Y = fullcode(D, X, scale, mult, pt[i])
        E[:, i] = (predict(X, th, 10, 1)[:, pt[i + 1]] - Y[:, pt[i + 1]]) ** 2
    return E


def wt(a, b):
    # one-sided: a (Primacy) smaller than b
    r = wilcoxon(b, a, alternative="greater", method="approx", correction=True)
    return r.zstatistic, r.pvalue


MODELS = [
    ("recency", True),
    ("dyn", True),
    ("nocert", True),
    ("nocert", False),
    ("outexp", True),
    ("outexp", False),
    ("dynnocert", True),
    ("dynnocert", False),
]


# --- mixed model --------------------------------------------------------------
def lme(ys, Xs, Zs, reml=True):
    """linear mixed model, unstructured random effects, REML (as nlme's lme): profile over the fixed effects and the residual variance"""
    q = Zs[0].shape[1]
    p = Xs[0].shape[1]
    N = sum(map(len, ys))
    il = np.tril_indices(q)
    ZZ = [Z.T @ Z for Z in Zs]
    ZX = [Z.T @ X for Z, X in zip(Zs, Xs)]
    Zy = [Z.T @ y for Z, y in zip(Zs, ys)]
    XX = sum(X.T @ X for X in Xs)
    Xy = sum(X.T @ y for X, y in zip(Xs, ys))
    yy = sum(y @ y for y in ys)
    ZZ, ZX, Zy = map(np.array, (ZZ, ZX, Zy))

    def core(v):
        L = np.zeros((q, q))
        L[il] = v
        L[np.diag_indices(q)] = np.exp(np.diag(L))
        M = np.eye(q) + L.T @ ZZ @ L
        iM = np.linalg.inv(M)
        K = L @ iM @ L.T
        A = XX - np.einsum("sai,sab,sbj->ij", ZX, K, ZX)
        b = Xy - np.einsum("sai,sab,sb->i", ZX, K, Zy)
        c = yy - np.einsum("sa,sab,sb->", Zy, K, Zy)
        be = np.linalg.solve(A, b)
        rs = c - b @ be
        ld = np.linalg.slogdet(M)[1].sum()
        n = N - p if reml else N
        return n * np.log(rs / n) + ld + (np.linalg.slogdet(A)[1] if reml else 0), be, A, rs / n

    best = None
    for s in (-1.5, 0.0, 1.5):
        v0 = np.zeros(len(il[0]))
        v0[il[0] == il[1]] = s
        r = minimize(lambda v: core(v)[0], v0, method="BFGS", options=dict(maxiter=500, gtol=1e-5))
        if best is None or r.fun < best.fun:
            best = r
    f, be, A, s2 = core(best.x)
    V = s2 * np.linalg.inv(A)
    return be, np.sqrt(np.diag(V)), V, f
