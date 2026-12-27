"""CCG and MANHATTAN for Panichello et al. (2024), as defined in the header of the claims file from
the Methods ("CCG analysis", "Manhattan distance") and the paper's code (ccgs/analyze_ccgs.m,
xcorr_gm.m, jitter.m).

The jitter correction is exact: jitter.m replaces unit j's spikes in 25 ms window b of trial i by
S(t) n_i(b) / S_b, with S the spike count per 1 ms bin over the trials analysed. To make thousands of
shuffled graphs affordable, a pair is first screened on its raw coincidence counts and the exact
corrected CCG is computed only for candidates. `check_screen` compares this with no screening.
"""
import numba as nb
import numpy as np

NBIN = 900                                  # 500 to 1,400 ms in 1 ms bins (analyze_ccgs.m comments)
LAG = 100
JIT = 25
LOCPAIRS = np.array([(a, b) for a in range(8) for b in range(a + 1, 8)])
# cueAngIdx numbers the locations from -135 degrees; taskCode.m, which the claims file follows, from 0.
TASKCODE = np.array([(k * 45 - 135) % 360 // 45 for k in range(8)])       # taskCode.m number less 1, per cueAngIdx
MATCHED = np.array([(TASKCODE[a] < 4) == (TASKCODE[b] < 4) for a, b in LOCPAIRS])     # taskCode.m's 1-4 and 5-8
MATCHED_FILE = np.array([(a < 4) == (b < 4) for a, b in LOCPAIRS])                    # cueAngIdx's 1-4 and 5-8


def spike_lists(x):
    """Spike bins of every unit and trial from a trials x bins x units raster."""
    ntr, nt, nu = x.shape
    flat = np.flatnonzero(np.ascontiguousarray(x).view(bool))
    tr, u, t = flat // (nt * nu), flat % nu, flat // nu % nt
    o = np.argsort(u * ntr + tr, kind="stable")
    u, tr, t = u[o], tr[o], t[o]
    off = np.zeros(nu * ntr + 1, np.int64)
    np.cumsum(np.bincount(u * ntr + tr, minlength=nu * ntr), out=off[1:])
    return t.astype(np.int16), off


def permutations(counts, nshuf, rng):
    """For each of the 28 pairs of locations, nshuf reassignments of its trials to the two sets."""
    big = 2 * counts.max()
    out = np.zeros((28, big, nshuf), np.uint8)
    for p, (a, b) in enumerate(LOCPAIRS):
        base = np.r_[np.zeros(counts[a], np.uint8), np.ones(counts[b], np.uint8)]
        out[p, :len(base)] = rng.permuted(np.tile(base, (nshuf, 1)), axis=1).T
    return out


@nb.njit(fastmath=True)
def _scale(dst, src, c):
    for x in range(len(dst)):
        dst[x] = src[x] * c


@nb.njit(fastmath=True)
def _axpy4(out, a, b, c, d, va, vb, vc, vd):
    for l in range(len(out)):
        out[l] += va * a[l] + vb * b[l] + vc * c[l] + vd * d[l]


@nb.njit(fastmath=True)
def _jittered(dj, E, nz, nnz, out, l0, l1):
    """Expected coincidences of the jittered trains at lags l0 to l1 - 1 (index 0 is -100 ms)."""
    n = l1 - l0
    o = out[l0:l1]
    o[:] = 0
    for q in range(0, nnz - 3, 4):
        x0, x1, x2, x3 = nz[q], nz[q + 1], nz[q + 2], nz[q + 3]
        i0, i1, i2, i3 = x0 % JIT + l0, x1 % JIT + l0, x2 % JIT + l0, x3 % JIT + l0
        _axpy4(o, E[x0 // JIT, i0:i0 + n], E[x1 // JIT, i1:i1 + n], E[x2 // JIT, i2:i2 + n], E[x3 // JIT, i3:i3 + n],
               dj[x0], dj[x1], dj[x2], dj[x3])
    for q in range(nnz - nnz % 4, nnz):
        x0 = nz[q]
        i0 = x0 % JIT + l0
        e = E[x0 // JIT, i0:i0 + n]
        v = dj[x0]
        for l in range(n):
            o[l] += v * e[l]


@nb.njit(fastmath=True)
def _exact(t, tb, off, ntr, j, k, trials, m, raw, w, out, buf, sd, near=3.5):
    """Exact corrected CCG for units j and k over the given trials. raw holds the coincidence counts.
    Returns 0 not significant, 1 peak within 10 ms only (O5 (b)), 3 also the peak of all lags (O5 (a))."""
    sj, sk, dj, dk = w[0], w[1], w[3], w[4]
    E = w[14:50, :240]
    nz = buf
    sj[:] = 0
    sk[:] = 0
    M = w[5:14]
    M[:, :36] = 0
    for q in range(m):
        i = trials[q]
        a0, a1 = off[j * ntr + i], off[j * ntr + i + 1]
        b0, b1 = off[k * ntr + i], off[k * ntr + i + 1]
        for a in range(a0, a1):
            sj[t[a]] += 1
        for b in range(b0, b1):
            sk[t[b]] += 1
        lo = b0
        for a in range(a0, a1):
            ba = tb[a]
            while lo < b1 and tb[lo] < ba - 4:
                lo += 1
            b = lo
            while b < b1:
                d = tb[b] - ba
                if d > 4:
                    break
                M[d + 4, ba] += 1
                b += 1
    for b in range(36):
        s1 = np.float32(0)
        s2 = np.float32(0)
        for x in range(b * JIT, (b + 1) * JIT):
            s1 += sj[x]
            s2 += sk[x]
        r1 = np.float32(1) / max(s1, np.float32(1))
        r2 = np.float32(1) / max(s2, np.float32(1))
        for x in range(b * JIT, (b + 1) * JIT):
            dj[x] = sj[x] * r1
            dk[x] = sk[x] * r2
    nnz = 0
    for b in range(36):
        first = nnz
        for x in range(b * JIT, (b + 1) * JIT):
            if sj[x] > 0:
                nz[nnz] = x
                nnz += 1
        if nnz > first:
            for d in range(9):
                c = b + d - 4
                if 0 <= c < 36:
                    _scale(E[b, d * JIT:(d + 1) * JIT], dk[c * JIT:(c + 1) * JIT], M[d, b])
                else:
                    E[b, d * JIT:(d + 1) * JIT] = 0
    # lags within 10 ms first; the rest only if the corrected peak still stands out
    _jittered(dj, E, nz, nnz, out, LAG - 10, LAG + 11)
    top = np.float32(0)
    for l in range(1, 11):
        top = max(top, raw[LAG + l] - out[LAG + l], raw[LAG - l] - out[LAG - l])
    if top <= near * sd:
        return 0
    _jittered(dj, E, nz, nnz, out, 1, LAG - 50)
    _jittered(dj, E, nz, nnz, out, LAG + 51, 2 * LAG)
    s = np.float32(0)
    sq = np.float32(0)
    for l in range(51, 100):
        a, b = raw[LAG + l] - out[LAG + l], raw[LAG - l] - out[LAG - l]
        s += a + b
        sq += a * a + b * b
    s /= 98
    if top < 6 * np.sqrt(max(sq / 98 - s * s, np.float32(0))):      # normalisation changes this by under 6%
        return 0
    _jittered(dj, E, nz, nnz, out, 0, 1)
    _jittered(dj, E, nz, nnz, out, LAG - 50, LAG - 10)
    _jittered(dj, E, nz, nnz, out, LAG + 11, LAG + 51)
    _jittered(dj, E, nz, nnz, out, 2 * LAG, 2 * LAG + 1)
    nj = np.float32(0)
    nk = np.float32(0)
    for x in range(NBIN):
        nj += sj[x]
        nk += sk[x]
    # truncated spike counts, as xcorr_gm.m: lag l pairs j at t with k at t + l. Where a count is zero xcorr_gm.m
    # divides 0 by 0. Within the baseline lags that makes the baseline mean NaN, which no peak exceeds, so the
    # CCG is not significant; at a lag of 100 ms the value is left out of the maximum, as MATLAB's max does.
    a, b = nj, nk
    out[LAG] = (raw[LAG] - out[LAG]) / np.sqrt(max(a * b, np.float32(1)))
    for l in range(1, LAG + 1):
        a -= sj[NBIN - l]
        b -= sk[l - 1]
        if a * b < 0.5:                 # no spike left in one train
            if l < LAG:
                return 0
            out[LAG + l] = -1e30
            continue
        out[LAG + l] = (raw[LAG + l] - out[LAG + l]) / np.sqrt(max(a * b, np.float32(1)))
    a, b = nj, nk
    for l in range(1, LAG + 1):
        a -= sj[l - 1]
        b -= sk[NBIN - l]
        if a * b < 0.5:
            if l < LAG:
                return 0
            out[LAG - l] = -1e30
            continue
        out[LAG - l] = (raw[LAG - l] - out[LAG - l]) / np.sqrt(max(a * b, np.float32(1)))
    return _judge(out, 7.0)


@nb.njit
def _judge(c, thr):
    mu = 0.0
    sq = 0.0
    for l in range(51, 100):
        mu += c[LAG + l] + c[LAG - l]
    mu /= 98
    for l in range(51, 100):
        sq += (c[LAG + l] - mu) ** 2 + (c[LAG - l] - mu) ** 2
    sd = np.sqrt(sq / 97)
    best = 0
    for l in range(-10, 11):
        if c[LAG + l] > c[LAG + best]:
            best = l
    if best == 0 or not c[LAG + best] > mu + thr * sd:
        return 0
    top = c[LAG + best]
    for l in range(2 * LAG + 1):
        if c[l] > top:
            return 1
    return 3


@nb.njit(fastmath=True)
def _candidate(raw, screen):
    """Raw-count screen. The jitter correction removes structure slower than 25 ms, so the peak is
    compared with the mean count at 11 to 35 ms, and the noise is taken from differences between
    neighbouring baseline lags. Returns that noise SD, or -1 unless a non-zero lag within 10 ms stands
    `screen` SDs above."""
    local = np.float32(0)
    for l in range(11, 36):
        local += raw[LAG + l] + raw[LAG - l]
    local *= np.float32(0.02)
    top = np.float32(0)
    for l in range(1, 11):
        top = max(top, raw[LAG + l], raw[LAG - l])
    if top <= local:
        return -1.0
    sq = np.float32(0)
    for l in range(51, 99):
        a, b = raw[LAG + l + 1] - raw[LAG + l], raw[LAG - l - 1] - raw[LAG - l]
        sq += a * a + b * b
    sd = np.sqrt(sq / 192)
    return sd if top > local + screen * sd else -1.0


@nb.njit(fastmath=True)
def _add(one, zero, row):
    for s in range(len(row)):
        one[s] += row[s]
        zero[s] += np.uint8(1) - row[s]


@nb.njit(fastmath=True)
def _add_scaled(total, row, c):
    c = np.int32(c)
    for s in range(len(row)):
        total[s] += c * row[s]


@nb.njit(fastmath=True)
def _most(a, b, top_a, top_b):
    for s in range(len(a)):
        top_a[s] = max(top_a[s], a[s])
        top_b[s] = max(top_b[s], b[s])


@nb.njit(parallel=True)
def _graphs(t, tb, off, ntr, loc, pj, pk, elig, perms, nshuf, picks, first, screen, sig, dist, allsig, nchunk, stage, cap, ntot, low):
    npair = len(pj)
    counts = loc[1:] - loc[:-1]
    big = 0
    for c in counts:
        big = max(big, c)
    for ch in nb.prange(nchunk):
        el = np.empty(cap, np.int16)
        eo = np.zeros(ntr + 1, np.int64)
        near_l = np.empty(cap, np.int16)
        near_o = np.zeros(ntr + 1, np.int64)
        n0 = np.zeros((21, nshuf), np.uint16)
        n1 = np.zeros((21, nshuf), np.uint16)
        e1 = np.zeros(nshuf, np.int32)
        raw = np.zeros(2 * LAG + 1, np.float32)
        w = np.zeros((50, NBIN), np.float32)
        out = np.zeros(2 * LAG + 1, np.float32)
        tl = np.zeros(ntr, np.int64)
        buf = np.zeros(NBIN, np.int64)
        idx = np.arange(ntr)
        s8 = np.zeros(8, np.uint8)
        for u in range(ch, npair, nchunk):
            j, k = pj[u], pk[u]
            ne = 0
            nr = 0
            for i in range(ntr):
                a0, a1 = off[j * ntr + i], off[j * ntr + i + 1]
                b0, b1 = off[k * ntr + i], off[k * ntr + i + 1]
                lo = b0
                for a in range(a0, a1):
                    ta = t[a]
                    while lo < b1 and t[lo] < ta - LAG:
                        lo += 1
                    b = lo
                    while b < b1:
                        d = t[b] - ta
                        if d > LAG:
                            break
                        el[ne] = d + LAG
                        ne += 1
                        if -10 <= d <= 10:
                            near_l[nr] = d + 10
                            nr += 1
                        b += 1
                eo[i + 1] = ne
                near_o[i + 1] = nr
            # one CCG over all trials
            raw[:] = 0
            for e in range(ne):
                raw[el[e]] += 1
            sd = _candidate(raw, screen)
            if sd >= 0:
                allsig[u] = _exact(t, tb, off, ntr, j, k, idx, ntr, raw, w, out, buf, sd)
            for c in range(8):
                raw[:] = 0
                for e in range(eo[loc[c]], eo[loc[c + 1]]):
                    raw[el[e]] += 1
                s8[c] = 0
                sd = _candidate(raw, screen)
                if sd >= 0:
                    s8[c] = _exact(t, tb, off, ntr, j, k, idx[loc[c]:loc[c + 1]], counts[c], raw, w, out, buf, sd)
                sig[u, c] = s8[c]
                m = 0
                for l in range(51, 100):
                    m += int(raw[LAG + l] + raw[LAG - l])
                low[u, c] = min(m, 65535)
            for p in range(28):
                a, b = LOCPAIRS[p]
                for o in range(2):
                    bit = 2 if o == 0 else 1            # O5 (a) is bit 2, O5 (b) bit 1
                    x, y = (s8[a] & bit) > 0, (s8[b] & bit) > 0
                    dist[ch, 0, p, o, 0] += (x != y) and elig[u, 0]
                    dist[ch, 0, p, o, 2] += (x != y) and elig[u, 1]
                    dist[ch, 0, p, o, 1] += (x and elig[u, 2 + a]) != (y and elig[u, 2 + b])
                na, nb_ = counts[a], counts[b]
                block = picks[u, p] * nshuf
                n0[:] = 0
                n1[:] = 0
                e1[:] = 0
                for q in range(na + nb_):
                    i = loc[a] + q if q < na else loc[b] + q - na
                    c = eo[i + 1] - eo[i]
                    if c == 0:
                        continue
                    row = perms[p, q, block:block + nshuf]
                    _add_scaled(e1, row, c)
                    for e in range(near_o[i], near_o[i + 1]):
                        _add(n1[near_l[e]], n0[near_l[e]], row)
                etot = eo[loc[a + 1]] - eo[loc[a]] + eo[loc[b + 1]] - eo[loc[b]]
                # largest near count at a non-zero lag, per shuffle and set
                n0[10] = 0
                n1[10] = 0
                for l in range(21):
                    _most(n0[l], n1[l], n0[10], n1[10])
                for s in range(nshuf):
                    r0 = 0
                    r1 = 0
                    for g in range(2):
                        ev = e1[s] if g else etot - e1[s]
                        if ev == 0:
                            continue
                        mu = ev / 201.0
                        top = n1[10, s] if g else n0[10, s]
                        stage[ch, 0] += 1
                        if top <= mu + first * np.sqrt(mu):
                            continue
                        stage[ch, 1] += 1
                        raw[:] = 0
                        m = 0
                        ca = 0
                        cb = 0
                        for q in range(na + nb_):
                            if perms[p, q, block + s] == g:
                                i = loc[a] + q if q < na else loc[b] + q - na
                                tl[m] = i
                                m += 1
                                ca += ntot[j, i]
                                cb += ntot[k, i]
                                for e in range(eo[i], eo[i + 1]):
                                    raw[el[e]] += 1
                        sd = _candidate(raw, screen)
                        if sd < 0:
                            continue
                        stage[ch, 2] += 1
                        v = _exact(t, tb, off, ntr, j, k, tl, m, raw, w, out, buf, sd)
                        if v and min(ca, cb) > 0.9 * m:         # above 1 Hz in this set, O6 (b)
                            v += 4
                        if g:
                            r1 = v
                        else:
                            r0 = v
                    if r0 or r1:
                        for o in range(2):
                            bit = 2 if o == 0 else 1
                            x, y = (r0 & bit) > 0, (r1 & bit) > 0
                            dist[ch, s + 1, p, o, 0] += (x != y) and elig[u, 0]
                            dist[ch, s + 1, p, o, 2] += (x != y) and elig[u, 1]
                            dist[ch, s + 1, p, o, 1] += (x and r0 >= 4) != (y and r1 >= 4)


def eligible(x, cue):
    """The 1 Hz criterion of the CCG analysis per unit, from the unmasked delay raster: column 0 O6 (a),
    all delay trials; columns 2 to 9 O6 (b), each location. Column 1 (O6 (c)) is filled by the caller."""
    n = x.sum(1)                                    # trials x units
    out = np.zeros((x.shape[2], 10), bool)
    out[:, 0] = n.mean(0) / 0.9 > 1
    for c in range(8):
        out[:, 2 + c] = n[cue == c + 1].mean(0) / 0.9 > 1
    return out


def graphs(x, cue, unit_ok, nshuf, rng, independent=False, full=None, first=3.5, screen=4.0, max_pairs=None):
    """x: trials x 900 bins x units (0/1), possibly with spikes outside a state set to zero;
    full: the raster before that, for the 1 Hz criterion. unit_ok: `eligible`. max_pairs: at most this many
    pairs, drawn at random. independent: O7 (b), each pair of units draws its own permutations, from 40
    sets of nshuf for each pair of locations; otherwise O7 (a), one permutation for all pairs.

    Returns the pairs, their significance per location (bit 2 for O5 (a), bit 1 for O5 (b)), the same
    for one CCG over all trials, the coincidences at the baseline lags, and distances [real + shuffles, 28 location pairs, O5, O6]."""
    order = np.argsort(cue, kind="stable")
    ntot = (x if full is None else full)[order].sum(1).T.astype(np.int64)       # units x trials, for O6 (b)
    x, cue = x[order], cue[order]
    ntr, _, nu = x.shape
    counts = np.bincount(cue, minlength=9)[1:]
    loc = np.r_[0, np.cumsum(counts)].astype(np.int64)
    t, off = spike_lists(x)
    pj, pk = np.triu_indices(nu, 1)
    elig = unit_ok[pj] & unit_ok[pk]
    keep = elig.any(1)                             # a pair enters under some reading of O6
    pj, pk, elig = pj[keep], pk[keep], elig[keep]
    if max_pairs and len(pj) > max_pairs:
        s = np.sort(rng.choice(len(pj), max_pairs, replace=False))
        pj, pk, elig = pj[s], pk[s], elig[s]
    mix = rng.permutation(len(pj))                 # spreads slow pairs over threads
    pj, pk, elig = pj[mix], pk[mix], elig[mix]
    blocks = 40 if independent else 1
    perms = permutations(counts, blocks * nshuf, rng)
    picks = rng.integers(0, blocks, (len(pj), 28))
    sig = np.zeros((len(pj), 8), np.uint8)
    allsig = np.zeros(len(pj), np.uint8)
    nchunk = 64
    stage = np.zeros((nchunk, 3), np.int64)
    low = np.zeros((len(pj), 8), np.uint16)
    cap = int((np.diff(off).reshape(nu, ntr).astype(np.int64) ** 2).sum(1).max()) + 1   # most coincidences a pair can have
    dist = np.zeros((nchunk, nshuf + 1, 28, 2, 3), np.int64)
    _graphs(t, t // np.int16(JIT), off, ntr, loc, pj, pk, elig, perms, nshuf, picks, first, screen, sig, dist, allsig, nchunk, stage, cap, ntot, low)
    return {"pj": pj, "pk": pk, "elig": elig, "sig": sig, "all": allsig, "dist": dist.sum(0), "stage": stage.sum(0), "baseline": low}


def match_time(on, cue, rng):
    """Control added here, not in the paper: the same mean time in a state at every cue location. on: trials x
    delay samples, True in the state. At each location whole state periods are dropped at random, as long as the
    mean time per trial stays at or above that of the location with the least. Whole periods are dropped so that
    the lengths of the others, which set how many lags a period can fill, do not change."""
    on = on.copy()
    least = min(on[cue == c].sum(1).mean() for c in range(1, 9))
    for c in range(1, 9):
        rows = np.flatnonzero(cue == c)
        spare = on[rows].sum() - least * len(rows)
        d = np.diff(np.pad(on[rows], ((0, 0), (1, 1))).astype(np.int8), axis=1)
        tr, a = np.nonzero(d == 1)
        b = np.nonzero(d == -1)[1]
        for i in rng.permutation(len(tr)):
            if b[i] - a[i] <= spare:
                on[rows[tr[i]], a[i]:b[i]] = False
                spare -= b[i] - a[i]
    return on


def zdist(dist, which=slice(None)):
    """z of the mean distance over the chosen location pairs against the shuffles, [O5, O6]."""
    d = dist[:, which].mean(1)
    sd = d[1:].std(0, ddof=1)
    return (d[0] - d[1:].mean(0)) / np.where(sd > 0, sd, np.nan)
