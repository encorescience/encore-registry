"""Python port of the model code of Mackevicius, Happ & Fee (2020), Supplementary Code 1.

Supplementary Code 1 is a zip of MATLAB code (M. Happ 2020), published with the article as
``41467_2020_18732_MOESM5_ESM.zip``. ``load_code_zip`` streams it over HTTP into memory, checks its
sha256 and returns a ``zipfile.ZipFile``; nothing is written to disk. Paths below are relative to
the zip's top folder ``NIf Paper - code to publish - Sept2020/``.

The model claims use no recorded data: none of CRCNS am-4 (``crcns:am-4/unversioned``) or CRCNS am-3
(``crcns:am-3/unversioned``) is read.

Where each part comes from (file and line of the MATLAB code):

NIf model (folder "Vanilla NIf Model")
- ``nif_inputs`` follows NIf_mainScript_getOrderNumbers.m lines 21-163: 100 neurons and 100
  inputs (l.40-41), inputs 91-100 are onset units (l.76), each syllable pattern keeps
  round(0.2*90) = 18 of inputs 1-90 at uniform random strength (l.122-127, randsample and rand),
  30 ms syllables and 70 ms gaps (l.80-81), the pattern sequence repeated 25 times
  (simLength = 2500*numPatt ms, l.28, 130-131), singing from testT = 2000*numPatt+1 (l.29) with only
  the onset inputs at strength 0.5 (l.84, 145-147), W0 = 0.075*rand (l.133), WB lognormal(0, 0.25)
  minus its mean, onset columns set to the absolute value of their column mean (l.136-141), and
  the rate-adaptation offset frAdapt (l.156-163; NIf_runModel_noTSNE.m l.20-27).
  For the NIf-to-HVC run (folder "NIf to HVC Model", NIf_mainScript_outputAltDiff.m) the
  differences are: 2 patterns (l.24), splitT = 3 (l.30), tauAdapt 25 (l.60-62), singing input
  strength 2 (l.84); ``nif_inputs(..., variant="altdiff")`` and ``run_nif(..., variant="altdiff")``.
- ``run_nif`` follows NIf_runModel_noTSNE.m lines 12-127 with dYdt.m, wUpdate.m and
  switchState.m: anti-Hebbian phase (eta_neg 0.05) from step splitT to splitOffT = 100*numPatt+1,
  then Hebbian (eta_pos 0.01) until testT, then no learning; tau 10 ms, adaptation time
  constant 125 ms with coefficient epsIntAdapt 10, normalization 0.75, activity cap theta 0.5,
  weight bound 1, Y and A reset at every step with mod(t,100) == 95.
  One change: MATLAB integrates each 1 ms step with ode45. Within a step every term of dYdt but
  the leak is held fixed (p.A, p.B, p.posY, p.intAdapt are set before the call), so the ODE is
  dY/dt = (c - Y)/tau with c constant and its exact solution Y(1) = c + (Y0 - c) exp(-1/tau) is
  used. This is checked against the saved runs (delOutput.mat etc. hold W0, WB, B and A).
- ``generate_order_data`` ports generateOrderData.m (same rule in test_clust_ids.m): ensembles are
  the sets of neurons whose mean of 4*A (the activity is doubled in the main script, l.191-192,
  and again in generateOrderData.m l.8-9) exceeds 0.25 in each 100 ms block of the last
  ``nblk`` blocks of tutoring (l.12-16); a block forms a new ensemble unless its membership
  agrees with an earlier one on more than 80% of the 100 neurons (l.30-33). Each 100 ms block
  of tutoring and singing gets the ensemble with the largest summed activity, if that is at least
  half the smallest ensemble size (l.54-102). The tutoring timeline drops its first 20 blocks
  (l.104). generateOrderData.m hard-codes 8 ensemble blocks, 80 tutoring and 20 singing blocks,
  which fits 4 patterns; for numPatt patterns these are scaled to 2*numPatt, 20*numPatt and
  5*numPatt blocks, and the dropped part to 5*numPatt blocks (a choice made here; the claims file
  sets the 2*numPatt). orderData(1) is NaN when the tutoring order is not fixed (l.146 overwrites
  l.143's 0 with str2double('')); orderData(2) is 0 when the singing order is not fixed.
  Where MATLAB would stop with an error (fewer non-silent singing blocks than ensembles), the
  sequence is built from what is there.

HVC model (folders "NIf to HVC Model", "Rhythmic HVC Stimulation", "Sporadic HVC Simulations")
- ``hvc_iter`` ports HVCIter.m (the three copies are identical): binary neurons, adaptation
  y += (x - y)/tau with strength alpha, feed-forward inhibition beta, recurrent inhibition gamma,
  STDP plus heterosynaptic LTD (Fiete et al. 2010), weights clipped to [0, wmax], zero diagonal.
- These scripts use only rand, so MATLAB's draws are reproduced exactly: ``MatRand`` gives
  rand(m, n) after rng(seed) (Mersenne twister) as numpy's RandomState(seed).random_sample, taken
  in column-major order. Checked here against the saved sporadic runs.
- ``alt_diff`` ports AlternatingDifferentiation_nifHVC.m lines 17-155 (seed 9038, 100 neurons,
  10 seed neurons, 500 protosyllable iterations then 2000 splitting iterations of 100 steps,
  gamma ramp 0.18*sigmf(t, [1/200 500]), wmax 1 then 2); ``find_latency`` ports findLatency.m and
  the Specific1/Specific2/Shared split of plotAlternating.m l.30-36, with the splitting-stage
  parameters of AlternatingDifferentiation_nifHVC.m l.250-263 (more than 2 firings at one latency
  of 1-10 steps after a seed group's onsets).
- ``nif_to_hvc`` ports nifToHVC_process.m (10 ms then 10-neuron averages of the singing activity,
  threshold 0.05, every 10th step kept); ``sortby_corr`` ports sortbyCorr.m. The scripts write
  ``ordering = flipud(sortbyCorr(p.W))``, but sortbyCorr returns a row vector and flipud of a row
  vector leaves it as it is, so the ordering is sortbyCorr's own; the saved ``ordering`` of
  customOutput.mat agrees with that (checked in the notebook).
- ``rhythmic_stim`` ports hvc_RhythmicStim.m (seed 9038, the ISI cases of l.25-62, 1000
  protosyllable iterations).
- ``sporadic_run`` ports HVCModel_sporadicSims.m (seed = run index, 360000 steps, pin 0.001,
  stimulation at trialTimes.mat, a single pulse ('300') or four pulses 10 steps apart ('4x50'),
  100 steps saved after each of the last 100 stimulation times).
- ``chain_length_v3`` ports findChainLength_v3.m: for each of the last 10 saved trials, the
  number of steps until the first silent step (from step 1 for '300', from step 31, the last
  pulse, for '4x50'); NaN when activity never stops in the window. One step is one burst, 10 ms
  (hvc_RhythmicStim.m l.23).
"""
import hashlib
import io
import zipfile

import numpy as np
import scipy.io as sio

ZIP_URL = ("https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-020-18732-x/"
           "MediaObjects/41467_2020_18732_MOESM5_ESM.zip")
ZIP_SHA256 = "98a2fbccf92f807565ddd51a7fd76a9271182cfcee154166d3e96b17a278843e"
TOP = "NIf Paper - code to publish - Sept2020/"
DATASET = "crcns:am-4/unversioned"   # named for the record; the model claims read none of it


def load_code_zip(url=ZIP_URL):
    """Stream Supplementary Code 1 into memory, check its sha256, return (ZipFile, sha256)."""
    import requests
    r = requests.get(url, timeout=300)
    r.raise_for_status()
    sha = hashlib.sha256(r.content).hexdigest()
    if sha != ZIP_SHA256:
        raise ValueError(f"sha256 {sha} does not match {ZIP_SHA256}")
    return zipfile.ZipFile(io.BytesIO(r.content)), sha


def read_mat(zf, name, variable_names=None):
    """Read a .mat member of the zip from memory (scipy.io.loadmat; none of them is v7.3)."""
    with zf.open(TOP + name) as f:
        return sio.loadmat(io.BytesIO(f.read()), variable_names=variable_names)


def read_text(zf, name):
    return zf.read(TOP + name).decode("latin-1")


# ---------------------------------------------------------------- MATLAB rand
class MatRand:
    """MATLAB rand after rng(seed) with the default Mersenne twister: rand(m, n) equals
    numpy RandomState(seed).random_sample(m*n) laid out column-major."""

    def __init__(self, seed):
        self.rs = np.random.RandomState(seed)

    def rand(self, m, n):
        return self.rs.random_sample(m * n).reshape(n, m).T

    def rand_bool_ge(self, m, n, thresh, chunk=20000):
        """rand(m, n) >= thresh, drawn in column chunks to save memory (same stream)."""
        out = np.empty((m, n), dtype=bool)
        for s in range(0, n, chunk):
            e = min(n, s + chunk)
            out[:, s:e] = self.rs.random_sample(m * (e - s)).reshape(e - s, m).T >= thresh
        return out


# ---------------------------------------------------------------- NIf model
NIF_PARAMS = dict(N=100, NB=100, pattSparse=0.2, tau=10.0, theta=0.5, epsIntAdapt=10.0,
                  adaptScale=0.75, tauAdapt=125.0, etaWpos=0.01, etaWneg=0.05, wMax=1.0,
                  W0scale=0.075, syll_len=30, isi_len=70, testInputStr=0.5, splitT=2,
                  onsets=(90, 100))   # 0-based slice of onset inputs 91..100
ALTDIFF_CHANGES = dict(tauAdapt=25.0, testInputStr=2.0, splitT=3)


def nif_params(variant="vanilla"):
    p = dict(NIF_PARAMS)
    if variant == "altdiff":
        p.update(ALTDIFF_CHANGES)
    return p


def nif_inputs(rng, numPatt, variant="vanilla"):
    """Draw one run's random inputs (patterns, W0, WB) from a numpy Generator.

    MATLAB's randsample/rand/lognrnd(randn) streams are not reproduced (lognrnd uses randn,
    which numpy cannot match), so the draws come from the claim's generator."""
    P = nif_params(variant)
    N, NB = P["N"], P["NB"]
    o0, o1 = P["onsets"]
    nfree = o0                      # inputs 1..90 can carry a pattern
    k = int(round(P["pattSparse"] * nfree))
    amps = np.zeros((NB, numPatt))
    for j in range(numPatt):
        on = rng.choice(nfree, size=k, replace=False)
        a = rng.random(NB)          # rand(p.NB,1), only the kept rows matter
        amps[on, j] = a[on]
        amps[o0:o1, j] = 1.0
    W0 = P["W0scale"] * rng.random((N, N))
    WB = rng.lognormal(0.0, 0.25, size=(N, NB))
    WB = WB - WB.mean()
    WB[:, o0:o1] = np.abs(WB[:, o0:o1].mean(axis=0))[None, :]
    return dict(amps=amps, W0=W0, WB=WB, numPatt=numPatt, variant=variant)


def build_B(amps, numPatt, P):
    """Input matrix B (NB x T) as in the main script l.114-147."""
    NB = amps.shape[0]
    syll, block = P["syll_len"], P["syll_len"] + P["isi_len"]
    T = 2500 * numPatt
    core = np.zeros((NB, numPatt * block))
    for j in range(numPatt):
        core[:, j * block:j * block + syll] = amps[:, j:j + 1]
    B = np.tile(core, (1, T // (numPatt * block)))
    testT = 2000 * numPatt + 1
    o0, o1 = P["onsets"]
    L = T + 1 - testT
    onsetB = B[o0:o1, :L].copy()
    B[:, testT - 1:] = 0
    B[o0:o1, testT - 1:] = P["testInputStr"] * onsetB
    return B


def fr_adapt(WB, B, numPatt):
    """frAdapt of NIf_runModel_noTSNE.m l.20-27 (stimTS + splitOffTS - 1, 1-based)."""
    cols = np.array([numPatt * 100 + k * 100 for k in range(numPatt)])  # 0-based
    onto = WB @ B[:, cols]
    avg = onto.mean(axis=1)
    return avg * (avg >= 0)


def run_nif(W0, WB, B, numPatt, variant="vanilla", keep_Y=False):
    """Simulate the NIf network; returns dict with A (N x T), final W, and optionally Y."""
    P = nif_params(variant)
    N = W0.shape[0]
    T = B.shape[1]
    tau = P["tau"]
    decay = np.exp(-1.0 / tau)
    testTS = 2000 * numPatt + 1
    splitTS = P["splitT"]
    splitOffTS = numPatt * 100 + 1
    theta = P["theta"]
    eps = P["epsIntAdapt"]
    tauI = P["tauAdapt"]
    aS = P["adaptScale"]
    wMax = P["wMax"]
    W = W0.copy()
    frA = fr_adapt(WB, B, numPatt)
    WBB = np.ascontiguousarray((WB @ B).T)   # feed-forward drive, one row per step
    A = np.zeros((T, N))                     # rows are steps; transposed on return
    Y = np.zeros((T, N)) if keep_Y else None
    y_prev = np.zeros(N)
    a_prev = np.zeros(N)
    intA = np.zeros(N)
    etaP, etaN = P["etaWpos"], 0.0     # 'train' state at start (switchState.m)
    Wpos = np.maximum(W, 0)
    Wneg = np.minimum(W, 0)
    crit = np.empty((N, N))
    adapt_off = aS * frA
    for ti in range(2, T + 1):         # MATLAB 1-based step index
        pA = a_prev                    # p.A = A(:,ti-1), taken before any reset
        if ti == testTS:
            etaP, etaN = 0.0, 0.0
            intA = np.zeros(N)
            y_prev = np.zeros(N)
            # A(:,ti-1) = 0 does not change p.A, already set
        elif ti == splitTS:
            etaP, etaN = 0.0, P["etaWneg"]
        elif ti == splitOffTS:
            etaP, etaN = P["etaWpos"], 0.0
        intA = intA + (1.0 / tauI) * (eps * pA - intA)
        posY = np.maximum(y_prev, 0)
        c = Wpos @ pA + Wneg @ posY + WBB[ti - 2] - intA - adapt_off
        y = c + (y_prev - c) * decay
        a = np.clip(y, 0, theta)
        A[ti - 1] = a
        if keep_Y:
            Y[ti - 1] = y
        if etaP != 0 or etaN != 0:
            if etaP != 0:
                Pp = (y > 0).astype(float)
                if (y == 0).any():     # general wUpdate.m criterion
                    Z = (y == 0).astype(float)
                    Nn = (y < 0).astype(float)
                    crit[:] = np.outer(Pp, Pp + Z - Nn) + np.outer(Z - Nn, Pp)
                else:                  # same values when no y is exactly 0
                    np.multiply.outer(Pp, 3 * Pp - 1, out=crit)
                    crit -= Pp[None, :]
                W += etaP * crit
            else:
                py = np.maximum(y, 0)
                W += -etaN * np.multiply.outer(py, py)
            np.clip(W, -wMax, wMax, out=W)
            W.flat[::N + 1] = 0
            np.maximum(W, 0, out=Wpos)
            np.minimum(W, 0, out=Wneg)
        if ti % 100 == 95:
            y = np.zeros(N)
            a = np.zeros(N)
            A[ti - 1] = 0
            if keep_Y:
                Y[ti - 1] = 0
        y_prev, a_prev = y, a
    out = dict(A=A.T.copy(), W=W)
    if keep_Y:
        out["Y"] = Y.T.copy()
    return out


def sortby_corr(W):
    """sortbyCorr.m (0-based permutation). flipud of its row-vector output is a no-op."""
    D = W @ W.T + W.T
    me = [0]
    togo = list(range(1, D.shape[0]))
    for _ in range(D.shape[0] - 1):
        nxt = int(np.argmax(D[me[-1], togo]))
        me.append(togo.pop(nxt))
    return np.array(me)


def generate_order_data(tutorActivity, songActivity, numPatt=4):
    """Port of generateOrderData.m. Input: the main script's 2*A arrays (tutoring, singing).

    Returns a dict: orderData (list, as the MATLAB row), clusters (list of index arrays),
    tutor timeline tET and song timeline sET (non-silent blocks, 1-based ensemble labels)."""
    tut = 2 * np.asarray(tutorActivity, float)
    song = 2 * np.asarray(songActivity, float)
    N = tut.shape[0]
    nblk = 2 * numPatt
    ntut = 20 * numPatt
    nsong = 5 * numPatt
    ndrop = 5 * numPatt
    cd = tut[:, -nblk * 100:]
    clusters = []
    for b in range(nblk):
        avg = cd[:, b * 100:(b + 1) * 100].sum(axis=1) / 100
        cid = np.flatnonzero(avg > 0.25)
        if b == 0:
            clusters.append(cid)
            continue
        nc = np.zeros(N); nc[cid] = 1
        sims = []
        for oc in clusters:
            ov = np.zeros(N); ov[oc] = 1
            sims.append(np.sum(ov == nc) / 100)
        if max(sims) <= 0.8:
            clusters.append(cid)
    nC = len(clusters)
    sizes = [len(c) for c in clusters]
    smallest = min(sizes)
    M = np.zeros((N, nC))
    for j, c in enumerate(clusters):
        M[c, j] = 1

    def timeline(act, nb):
        tl = np.zeros(nb, dtype=int)
        for i in range(nb):
            avg = act[:, i * 100:(i + 1) * 100].sum(axis=1) / 100
            s = avg @ M
            s[s < 0.5 * smallest] = 0
            j = int(np.argmax(s))
            tl[i] = j + 1 if s[j] > 0 else 0
        return tl

    tTL = timeline(tut, ntut)
    sTL = timeline(song, nsong)
    tET = tTL[ndrop:]
    tET = tET[tET != 0]
    sET = sTL[sTL != 0]

    def consistent(seq):
        for c in range(1, nC + 1):
            idx = np.flatnonzero(seq == c)
            if idx.size == 0:
                continue
            if idx.max() + 1 <= len(seq) - 1:
                nxt = seq[idx + 1]
            else:
                nxt = seq[idx[:-1] + 1]
            if nxt.size == 0:
                continue   # MATLAB gives 0/0 = NaN, which is neither > 0 nor < 1
            for d in range(1, nC + 1):
                pr = np.sum(nxt == d) / len(nxt)
                if 0 < pr < 1:
                    return False
        return True

    def seqnum(seq):
        s = "".join(str(int(v)) for v in seq[:nC])
        return float(s) if s else np.nan

    od1 = seqnum(tET) if consistent(tET) else np.nan
    od2 = (seqnum(sET) if len(sET) else np.nan) if consistent(sET) else 0.0
    return dict(orderData=[od1, od2] + sizes, clusters=clusters, tET=tET, sET=sET,
                tutor_timeline=tTL, song_timeline=sTL, n_clusters=nC)


def classify_run(od, numPatt):
    """Success readings and failure kinds for one generate_order_data result.

    (a) number of ensembles == numPatt and orderData(2) non-zero (fixed singing order);
    (b) number of ensembles == numPatt and every ensemble appears in the singing timeline;
    (c) orderData(1) is a valid tutoring sequence (not NaN), the number of ensembles is numPatt
        and no ensemble is missing from singing (b with a fixed tutoring order).
    Failure kinds: deletion, an ensemble of tutoring absent in singing; improvisation, singing
    blocks matched to no ensemble while activity is present (see ``improvised_blocks``);
    duplication, more ensembles than syllables in tutoring."""
    nC = od["n_clusters"]
    present = set(int(v) for v in od["sET"])
    allin = present >= set(range(1, nC + 1))
    a = (nC == numPatt) and (od["orderData"][1] not in (0.0,)) and not np.isnan(od["orderData"][1])
    b = (nC == numPatt) and allin
    c = b and not np.isnan(od["orderData"][0])
    return dict(a=a, b=b, c=c, n_clusters=nC, missing=sorted(set(range(1, nC + 1)) - present),
                duplication=nC > numPatt, deletion=not allin)


def improvised_blocks(songActivity2A, clusters, thresh=0.25):
    """Singing blocks with an active set (mean 4*A > thresh, the ensemble rule) that agrees with
    no tutoring ensemble on more than 80% of neurons (the merge rule of generateOrderData.m)."""
    song = 2 * np.asarray(songActivity2A, float)
    N = song.shape[0]
    out = []
    for i in range(song.shape[1] // 100):
        avg = song[:, i * 100:(i + 1) * 100].sum(axis=1) / 100
        cid = np.flatnonzero(avg > thresh)
        if cid.size == 0:
            continue
        nc = np.zeros(N); nc[cid] = 1
        sims = []
        for oc in clusters:
            ov = np.zeros(N); ov[oc] = 1
            sims.append(np.sum(ov == nc) / 100)
        if max(sims) <= 0.8:
            out.append((i, cid))
    return out


def ensemble_sets_by_block(act2A, nblocks_from_end=None, thresh=0.25):
    """Distinct active sets (rule of generateOrderData.m l.12-37) over all 100 ms blocks of a
    2*A array; used for the singing phase."""
    act = 2 * np.asarray(act2A, float)
    N = act.shape[0]
    nb = act.shape[1] // 100
    sets = []
    for i in range(nb):
        avg = act[:, i * 100:(i + 1) * 100].sum(axis=1) / 100
        cid = np.flatnonzero(avg > thresh)
        if cid.size == 0:
            continue
        nc = np.zeros(N); nc[cid] = 1
        new = True
        for oc in sets:
            ov = np.zeros(N); ov[oc] = 1
            if np.sum(ov == nc) / 100 > 0.8:
                new = False
                break
        if new:
            sets.append(cid)
    return sets


def syllable_map(od, numPatt):
    """Ensembles assigned to each tutor syllable in the stable part of tutoring (timeline blocks
    5*numPatt onwards, as generateOrderData.m l.104 scaled): dict syllable (1-based) ->
    {ensemble label: number of blocks}."""
    tl = od["tutor_timeline"]
    out = {}
    for i in range(5 * numPatt, len(tl)):
        s = i % numPatt + 1
        if tl[i]:
            out.setdefault(s, {})
            out[s][int(tl[i])] = out[s].get(int(tl[i]), 0) + 1
    return out


def failure_kinds(od, song2A, numPatt):
    """Fig. 9 kinds, defined here from the code's ensemble rule:
    deletion, tutoring forms one ensemble per syllable and at least one of them is never the
    best match of a singing block; improvisation, a singing block's active set (the ensemble
    rule) agrees with no tutoring ensemble on more than 80% of neurons; duplication, a tutor
    syllable is matched by two or more ensembles, each in at least two blocks."""
    cl = classify_run(od, numPatt)
    imp = improvised_blocks(song2A, od["clusters"])
    smap = syllable_map(od, numPatt)
    dup = any(sum(1 for v in d.values() if v >= 2) >= 2 for d in smap.values())
    return dict(deletion=(od["n_clusters"] == numPatt) and bool(cl["missing"]),
                improvisation=len(imp) > 0, duplication=dup,
                imp_sizes=sorted(set(len(c) for _, c in imp)))


def draw_batch(seed, numPatts=(3, 4, 5), nruns=100, variant="vanilla"):
    """Inputs for ``nruns`` runs at each numPatt, drawn in that order from one Generator."""
    rng = np.random.default_rng(seed)
    return [nif_inputs(rng, nP, variant) for nP in numPatts for _ in range(nruns)]


def nif_one_run(args):
    """Worker: run one NIf simulation from drawn inputs and classify it."""
    inp = args
    numPatt = inp["numPatt"]
    P = nif_params(inp["variant"])
    B = build_B(inp["amps"], numPatt, P)
    res = run_nif(inp["W0"], inp["WB"], B, numPatt, inp["variant"])
    A = res["A"]
    testT = 2000 * numPatt + 1
    tut2 = 2 * A[:, :testT - 1]
    song2 = 2 * A[:, testT - 1:]
    od = generate_order_data(tut2, song2, numPatt)
    cl = classify_run(od, numPatt)
    fk = failure_kinds(od, song2, numPatt)
    cl.update({"kind_" + k: v for k, v in fk.items()})
    cl["orderData"] = od["orderData"]
    cl["numPatt"] = numPatt
    return cl


# ---------------------------------------------------------------- HVC model
def hvc_iter(w, inp, n, tau, alpha, beta, gamma, eta, epsilon, wmax, m):
    """HVCIter.m. inp: n x nsteps input (float). Returns (w, xdyn bool n x nsteps)."""
    nsteps = inp.shape[1]
    Wmax = wmax * m
    w = w.copy()
    xdyn = np.zeros((n, nsteps), dtype=bool)
    oldx = np.zeros(n)
    oldy = np.zeros(n)
    offdiag = (~np.eye(n, dtype=bool)).astype(float)
    learn = eta > 0
    for t in range(nsteps):
        y = oldy + 1.0 / tau * (-oldy + oldx)
        Anet = w @ oldx - beta * oldx.sum() - alpha * y + inp[:, t]
        Anet[Anet < 0] = 0
        x = (Anet - gamma * Anet.sum()) > 0
        xf = x.astype(float)
        if learn:
            dS = eta * (np.outer(xf, oldx) - np.outer(oldx, xf))
            ws = w + dS
            pre = eta * np.maximum(0, ws.sum(axis=0) - Wmax)
            post = eta * np.maximum(0, ws.sum(axis=1) - Wmax)
            dwt = dS - epsilon * (pre[None, :] + post[:, None])
            w = w + dwt
            np.clip(w, 0, wmax, out=w)
            w *= offdiag
        oldx = xf
        oldy = y
        xdyn[:, t] = x
    return w, xdyn


def sigmf(x, a, c):
    return 1.0 / (1.0 + np.exp(-a * (np.asarray(x, float) - c)))


HVC_FIXED = dict(beta=0.115, eta=0.025, epsilon=0.2, k=10, HowClamped=10.0, HowOn=10.0,
                 gammaSplit=0.18, wmaxStart=1.0, wmaxSplit=2.0, nstepsSubsong=1000)


def _subsong(mr, n, pin, k):
    H = HVC_FIXED
    isOnset = mr.rand(1, H["nstepsSubsong"])[0] > 0.9
    Inp = -H["HowClamped"] * np.ones((k, H["nstepsSubsong"]))
    Inp[:, isOnset] = H["HowOn"]
    bd = (mr.rand(n, H["nstepsSubsong"]) >= (1 - pin)).astype(float)
    bd[:k] = Inp
    return bd, isOnset


def alt_diff(nifOut2, seed=9038, nIterProto=500, nIterSplit=2000, progress=None):
    """AlternatingDifferentiation_nifHVC.m l.17-155. Returns dict with wProto, xdynProto,
    wSplit1 (iteration nIterProto+492), xdynSplit1, wSplit2, xdynSplit2, AltInput."""
    H = HVC_FIXED
    n, nsteps, trainint, pin, k = 100, 100, 10, 0.01, H["k"]
    alpha, tau, gammaStart, mStart = 30.0, 4.0, 0.01, 10.0
    Wmax = mStart * H["wmaxStart"]
    mSplit = Wmax / H["wmaxSplit"]
    nPlotSplit1 = 492
    gammas = np.r_[np.full(nIterProto, gammaStart),
                   H["gammaSplit"] * sigmf(np.arange(1, nIterSplit + 1), 1 / 200, 500)]
    wmaxs = np.r_[np.full(nIterProto, H["wmaxStart"]), np.full(nIterSplit, H["wmaxSplit"])]
    ms = np.r_[np.full(nIterProto, mStart), np.full(nIterSplit, mSplit)]
    mr = MatRand(seed)
    sub, _ = _subsong(mr, n, pin, k)
    Psyl = -H["HowClamped"] * np.ones((k, nsteps))
    Psyl[:, (np.arange(1, nsteps + 1) % trainint) == 1] = H["HowOn"]
    Alt = H["HowOn"] * np.asarray(nifOut2, float)
    Alt[Alt < 1] = -H["HowClamped"]
    mr = MatRand(seed)
    w0 = 2 * mr.rand(n, n) * Wmax / n
    w, _ = hvc_iter(w0, sub, n, tau, alpha, H["beta"], gammas[0], 0.0, 0.0, wmaxs[0], ms[0])
    out = dict(AltInput=Alt)
    for t in range(1, nIterProto + nIterSplit + 1):
        bd = (mr.rand(n, nsteps) >= (1 - pin)).astype(float)
        bd[:k] = Psyl if t <= nIterProto else Alt
        w, xd = hvc_iter(w, bd, n, tau, alpha, H["beta"], gammas[t - 1], H["eta"],
                         H["epsilon"], wmaxs[t - 1], ms[t - 1])
        if t == nIterProto:
            out["wProto"], out["xdynProto"] = w, xd
        if t == nIterProto + nPlotSplit1:
            out["wSplit1"], out["xdynSplit1"] = w, xd
        if t == nIterProto + nIterSplit:
            out["wSplit2"], out["xdynSplit2"] = w, xd
        if progress and t % 500 == 0:
            progress(t)
    return out


def find_latency(xsort, groups, thres=2, candLat=range(1, 11)):
    """findLatency.m. groups: list of (neuron ids 0-based, onset steps 1-based).
    Returns per group (mode latency, FireDur bool) for every neuron."""
    n, nsteps = xsort.shape
    candLat = list(candLat)
    res = []
    for nids, tind in groups:
        nF = np.zeros((n, len(candLat)))
        for li, lat in enumerate(candLat):
            ti = np.minimum(nsteps, np.asarray(tind) + lat - 1) - 1
            tI = np.zeros(nsteps); tI[ti] = 1
            nF[:, li] = xsort @ tI
        mode = np.array(candLat)[np.argmax(nF, axis=1)]
        fd = nF.max(axis=1) > thres
        res.append((mode, fd))
    return res


def onset_groups(nifOut2):
    """Seed-neuron groups and onset steps (1-based) from a processed NIf output: columns with
    any active seed are grouped by their pattern of active seeds."""
    X = np.asarray(nifOut2) > 0
    pats = {}
    for c in range(X.shape[1]):
        if X[:, c].any():
            key = tuple(np.flatnonzero(X[:, c]))
            pats.setdefault(key, []).append(c + 1)
    return sorted(pats.items(), key=lambda kv: kv[1][0])


def split_sets(xdyn, nifOut2, k=10, thres=2):
    """Neurons specific to one seed group or shared (plotAlternating.m l.30-36), among non-seed
    neurons. Seed groups are the patterns of active seeds in nifOut2 (``onset_groups``); with two
    groups, as in the shipped nifOut2.mat, spec1/spec2/shared are plotAlternating's Specific1,
    Specific2 and Shared. With more groups, a neuron is specific when it fires (findLatency
    FireDur) after exactly one group and shared when after two or more."""
    groups = onset_groups(nifOut2)
    if len(groups) < 2:
        e = np.array([], dtype=int)
        return dict(groups=groups, spec=[e for _ in groups], spec1=e, spec2=e, shared=e)
    lat = find_latency(xdyn.astype(float), [(np.array(g), t) for g, t in groups], thres=thres)
    FD = np.array([fd for _, fd in lat])            # groups x neurons
    ns = np.arange(xdyn.shape[0]) >= k
    nfire = FD.sum(axis=0)
    spec = [np.flatnonzero(FD[i] & (nfire == 1) & ns) for i in range(len(groups))]
    shared = np.flatnonzero((nfire >= 2) & ns)
    return dict(groups=groups, spec=spec, spec1=spec[0], spec2=spec[1], shared=shared,
                modes=[m for m, _ in lat])


def nif_to_hvc(A, ordering, singTS):
    """nifToHVC_process.m. ordering 0-based, singTS 0-based column indices."""
    x = A[np.asarray(ordering)][:, singTS]
    notDS = x[:, :1000].reshape(100, 100, 10).mean(axis=2)          # 10-step means
    notDS2 = notDS.reshape(10, 10, 100).mean(axis=1)                 # 10-neuron means
    out = (notDS2 >= 0.05).astype(float)
    mask = np.zeros_like(out); mask[:, ::10] = 1
    return out * mask


RHYTHMIC_CASES = {50: (100, 100, 0.01, 4, 10), 100: (100, 100, 0.01, 4, 10),
                  150: (100, 100, 0.01, 4, 6), 200: (200, 120, 0.01, 10, 7),
                  250: (200, 120, 0.01, 12, 6), 300: (200, 120, 0.02, 12, 5)}


def rhythmic_stim(ISI, seed=9038, nIterProto=1000):
    """hvc_RhythmicStim.m (protosyllable stage; returns w and xdyn of the last protosyllable
    iteration, as the script plots, plus the parameters used)."""
    H = HVC_FIXED
    n, nsteps, gammaStart, tau, mStart = RHYTHMIC_CASES[ISI]
    trainint = ISI // 10
    pin, k, alpha = 0.01, H["k"], 30.0
    Wmax = mStart * H["wmaxStart"]
    mr = MatRand(seed)
    sub, _ = _subsong(mr, n, pin, k)
    Psyl = -H["HowClamped"] * np.ones((k, nsteps))
    Psyl[:, (np.arange(1, nsteps + 1) % trainint) == 1] = H["HowOn"]
    mr = MatRand(seed)
    w0 = 2 * mr.rand(n, n) * Wmax / n
    w, _ = hvc_iter(w0, sub, n, tau, alpha, H["beta"], gammaStart, 0.0, 0.0, H["wmaxStart"], mStart)
    for t in range(1, nIterProto + 1):
        bd = (mr.rand(n, nsteps) >= (1 - pin)).astype(float)
        bd[:k] = Psyl
        w, xd = hvc_iter(w, bd, n, tau, alpha, H["beta"], gammaStart, H["eta"], H["epsilon"],
                         H["wmaxStart"], mStart)
    return dict(w=w, xdyn=xd, n=n, tau=tau, alpha=alpha, gamma=gammaStart, m=mStart,
                trainint=trainint)


def pulse_readout(w, n, tau, alpha, gamma, m, wmax=1.0, k=10, npulse=10, gap=100):
    """Chain length after single pulses to the seed neurons, weights frozen and no background
    input (a readout defined here): ``npulse`` pulses ``gap`` steps apart; for each, the
    findChainLength_v3 rule (steps until the first silent step)."""
    H = HVC_FIXED
    T = npulse * gap
    inp = np.zeros((n, T))
    inp[:k] = -H["HowClamped"]
    inp[:k, ::gap] = H["HowOn"]
    _, xd = hvc_iter(w, inp, n, tau, alpha, H["beta"], gamma, 0.0, 0.0, wmax, m)
    L = []
    for i in range(npulse):
        s = xd[:, i * gap:(i + 1) * gap].sum(axis=0)
        off = np.flatnonzero(s[1:] == 0)
        L.append(off[0] + 1 if off.size else np.nan)
    return np.array(L, float), xd


def chain_length_v3(lagData, stim):
    """findChainLength_v3.m on one run's lagData (n x 100 x 100): last 10 trials."""
    ts0 = 0 if stim == "300" else 30
    out = []
    ntr = lagData.shape[2]
    for tr in range(ntr - 10, ntr):
        act = np.asarray(lagData[:, ts0:, tr], float)
        act[act < 0] = 0
        s = act.sum(axis=0)
        off = np.flatnonzero(s[1:] == 0)
        out.append(off[0] + 1 if off.size else np.nan)
    return np.array(out, float)


def sporadic_run(seed, trialTimes, stim):
    """HVCModel_sporadicSims.m for one run (seed = runIdx). Returns lagData (n x 100 x 100)."""
    H = HVC_FIXED
    n, nsteps, pin, k = 100, 360000, 0.001, H["k"]
    alpha, tau, gamma, mStart = 30.0, 12.0, 0.01, 5.0
    Wmax = mStart * H["wmaxStart"]
    trialTimes = np.asarray(trialTimes).ravel().astype(int)
    mr = MatRand(seed)
    sub, _ = _subsong(mr, n, pin, k)
    Psyl = -H["HowClamped"] * np.ones((k, nsteps))
    if stim == "300":
        Psyl[:, trialTimes - 1] = H["HowOn"]
    else:
        for d in (0, 10, 20, 30):
            Psyl[:, trialTimes - 1 + d] = H["HowOn"]
    mr = MatRand(seed)
    w0 = 2 * mr.rand(n, n) * Wmax / n
    w, _ = hvc_iter(w0, sub, n, tau, alpha, H["beta"], gamma, 0.0, 0.0, H["wmaxStart"], mStart)
    bd = mr.rand_bool_ge(n, nsteps, 1 - pin).astype(float)
    bd[:k] = Psyl
    del Psyl
    w, xd = hvc_iter(w, bd, n, tau, alpha, H["beta"], gamma, H["eta"], H["epsilon"],
                     H["wmaxStart"], mStart)
    keys = trialTimes[-100:]
    lag = np.zeros((n, 100, 100), dtype=np.uint8)
    for i, kt in enumerate(keys):
        if 1 < kt < nsteps:
            lag[:, :, i] = xd[:, kt - 1:kt + 99]
    return lag


# ---------------------------------------------------------------- parallel tasks
def sporadic_task(args):
    """(seed, trialTimes, stim) -> dict(seed, stim, lag, lengths)."""
    seed, tt, stim = args
    lag = sporadic_run(seed, tt, stim)
    return dict(seed=seed, stim=stim, lag=lag, lengths=chain_length_v3(lag, stim))


def rhythmic_task(args):
    """(ISI, seed) -> chain lengths of the single-pulse readout and of the last protosyllable
    iteration (steps from each pulse to the first silent step, at most the period)."""
    ISI, seed = args
    r = rhythmic_stim(ISI, seed)
    L, _ = pulse_readout(r["w"], r["n"], r["tau"], r["alpha"], r["gamma"], r["m"])
    xd = r["xdyn"]
    P = r["trainint"]
    inproto = []
    for s0 in range(0, xd.shape[1] - P + 1, P):
        s = xd[:, s0:s0 + P].sum(axis=0)
        off = np.flatnonzero(s[1:] == 0)
        inproto.append(off[0] + 1 if off.size else P)
    return dict(ISI=ISI, seed=seed, readout=L, inproto=np.array(inproto, float))


def altdiff_task(args):
    """('saved', nifOut2, hvc_seed) or ('rerun', nif_seed, hvc_seed): run the HVC model (and
    for 'rerun' first the 2-pattern NIf model and nifToHVC_process) and split the neurons."""
    kind = args[0]
    out = dict(kind=kind)
    if kind == "saved":
        nifOut2, hseed = args[1], args[2]
    else:
        nseed, hseed = args[1], args[2]
        rng = np.random.default_rng(nseed)
        inp = nif_inputs(rng, 2, "altdiff")
        P = nif_params("altdiff")
        B = build_B(inp["amps"], 2, P)
        res = run_nif(inp["W0"], inp["WB"], B, 2, "altdiff")
        order = sortby_corr(res["W"])
        nifOut2 = nif_to_hvc(res["A"], order, np.arange(4000, 5000))
        out["nif_seed"] = nseed
        od = generate_order_data(2 * res["A"][:, :4000], 2 * res["A"][:, 4000:], 2)
        out["nif_n_clusters"] = od["n_clusters"]
    out["hvc_seed"] = hseed
    out["nifOut2"] = nifOut2
    r = alt_diff(nifOut2, seed=hseed)
    for key in ("xdynProto", "xdynSplit1", "xdynSplit2"):
        s = split_sets(r[key], nifOut2)
        out[key] = dict(n_spec=[len(x) for x in s["spec"]], n_shared=len(s["shared"]),
                        groups=[(list(map(int, g)), list(map(int, t))) for g, t in s["groups"]])
    s = split_sets(r["xdynSplit2"], nifOut2)
    out["final"] = s
    return out
