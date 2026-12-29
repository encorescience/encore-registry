"""Loading and measures for Gillespie et al. (2024), eLife 12, RP90944, from DANDI:000629
(neurofeedback cohort) and DANDI:000115 (control cohort).

The files hold raw 30 kHz voltage, port events, position and the behaviour programme's logs, and no
trial table, LFP, SWR times or spikes. This module builds the trials from the logs, puts them on the
clock of the NWB file, reads the parts of the raw voltage the claims need, and detects SWRs.

Where each parameter comes from ("header" is the opening comment of claims/gillespie-2024.yaml):
- SWR_BAND, SMOOTH_SD, SWR_SD, SWR_MIN, V_IMMOBILE, trial selection, tests: the header (Methods,
  Offline SWR detection, Statistical tests; dfa_ripquantpertrial_allphase_NF.m; allrat_lmeplot.m).
- The neurofeedback cue is the one that follows a "riptime" line in the log (time from poke to
  trigger, written only on neurofeedback trials); it is the click for remy and gus, the beep for
  bernard and fievel.
- The public code uses RWstart, RWend and leaveRW, but the trial parser that makes them is not public.
  RWstart is the first beam break of the port visit that ends in reward, "initial center port nosepoke"
  (Methods, Timewise SWR rate quantification). The behaviour programme, whose source is in the logs,
  starts its own clock there (ripstart), lets the nose leave for up to proxTime (200 or 250 ms), and
  locks the rat out after a longer break. start1, the last beam break before reward, is a variant.
- leaveRW is the last beam release at the port before the rat's next port. ASSUMPTION, from "exit from
  the center port" (Methods, same section) and "until the rat leaves the port" (claims header); leave1,
  the first beam release after reward, is kept as the other reading.
- Type 1 of the control cohort is the port whose cue is the beep. ASSUMPTION: the public code calls type 1
  the neurofeedback port, and the control rats have none. It is used only for the 25th percentile of
  speed in fig3bc, where all control trials are the other reading.
- One channel of each tetrode is read, the first not marked bad. Every CA1 tetrode is used, as in the
  paper, in the control sessions, the stable period, the baseline days and the last 10 training days.
- N_TET, BG_LEN, BG_STEP: ASSUMPTIONS made for size (the raw data are 26 TB). In the other days of rising
  threshold, used only for the size of trigger SWRs, SWRs are detected on N_TET CA1 tetrodes evenly
  spaced over the array. The epoch mean and sd are estimated from all port time plus BG_LEN s of every
  BG_STEP s of the rest, weighted by the time each stands for.
- Reference: the corpus callosum tetrode of the same cannula (Methods, Data collection), by the
  location labels can1ref and can2ref.
- PX_CM: 0.2 cm per pixel, the conversion of the control files' run epochs. The neurofeedback files
  give a conversion of 0; their tracked range in pixels is the same.
- SPEED_SD: smoothing of the head position, open in the paper (Figure 3A legend, "smoothed").
  ASSUMPTION, 0.1 s; the unsmoothed speed and 0.25 s are returned beside it, for the speed of a trial
  and for the rule that an SWR starts and ends below V_IMMOBILE.
"""
import re
import struct
import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
import urllib3
from scipy import stats
from scipy.optimize import minimize_scalar
from scipy.signal import butter, resample_poly, sosfiltfilt

API = "https://api.dandiarchive.org/api"
VERSIONS = {"000629": "0.240627.0646", "000115": "0.210914.1732"}
CONTROL = ["jaq", "roquefort", "despereaux", "montague"]
MANIP = ["remy", "gus", "bernard", "fievel"]
RATS = CONTROL + MANIP
FS, LFS = 30000, 1500
SWR_BAND, SMOOTH_SD, SWR_SD, SWR_MIN = (150, 250), 0.004, 2.0, 0.015
V_IMMOBILE, PX_CM = 4.0, 0.2
SPEED_SD = (0.0, 0.1, 0.25)
N_TET, BG_LEN, BG_STEP, PAD = 8, 2.0, 30.0, 1.0
THREADS = 64


# ---------------------------------------------------------------- files
def list_assets():
    rows = []
    for d, v in VERSIONS.items():
        r = requests.get(f"{API}/dandisets/{d}/versions/{v}/assets/?page_size=1000&order=path", timeout=60).json()
        for a in r["results"]:
            ses = a["path"].split("ses-")[1].split("_")[0]
            rows.append(dict(dandiset=d, rat=ses.split("-")[0], ses=int(ses.split("-")[1]), asset=a["asset_id"], size=a["size"]))
    return pd.DataFrame(rows)


def open_nwb(asset):
    return h5py.File(remfile.File(f"{API}/assets/{asset}/download/"), "r")


# ---------------------------------------------------------------- behaviour logs
def parse_log(text):
    """port state lines (ms, input bits, output bits) and messages (ms, name, number) of a log"""
    st = re.findall(r"^(\d+) (\d+) (\d+)[ \r]*$", text, re.M)
    msg = re.findall(r"^(\d+) (UP|DOWN|BEEP|CLICK|LOCKOUT|LOCKEND|CURRENTGOAL IS|riptime =)[ \t]*\[?[ \t]*(\d*)", text, re.M)
    return np.array(st, dtype=np.int64).reshape(-1, 3), [(int(t), k, int(v) if v else -1) for t, k, v in msg]


def states_from_messages(text):
    """early remy logs have no state lines: rebuild them from UP, DOWN, BEEP, CLICK and homeCount"""
    i = 0
    rows, count, last_home, last_port = [], None, None, None
    for ln in text.split("\n"):
        m = re.match(r"^(\d+) (UP|DOWN|BEEP|CLICK|homeCount =)\s*(\d+)", ln)
        if not m:
            continue
        t, k, v = int(m[1]), m[2], int(m[3])
        if k == "UP":
            i |= 1 << (v - 1)
            rows.append((t, i, 0))
            last_home = t if v == 1 else last_home
            last_port = v if v in (2, 3) else last_port
        elif k == "DOWN":
            i &= ~(1 << (v - 1))
            rows.append((t, i, 0))
        elif k in ("BEEP", "CLICK") and v == 1 and last_port:
            rows += [(t, i, 1 << (23 + last_port)), (t + 100, i, 0)]
        elif k == "homeCount =":
            if count is not None and v == count + 1 and last_home:
                rows += [(last_home + 1, i, 1 << 24), (last_home + 2, i, 0)]
            count = v
    rows.sort(key=lambda r: r[0])
    return np.array(rows, dtype=np.int64).reshape(-1, 3)


def edges(st, col, bit):
    """times (s) at which a bit of a state column turns on and off"""
    v = (st[:, col] >> (bit - 1)) & 1
    v0 = np.r_[0, v[:-1]]
    return st[(v == 1) & (v0 == 0), 0] / 1000, st[(v == 0) & (v0 == 1), 0] / 1000


def wells(ctrl):
    return (10, (11, 12), list(range(1, 9))) if ctrl else (1, (2, 3), list(range(8, 16)))


def parse_trials(text, ctrl):
    """one row per rewarded home poke, times on the log's clock"""
    st, msg = parse_log(text)
    if len(st) < 50:
        st = states_from_messages(text)
    home, cw, arms = wells(ctrl)
    hp = edges(st, 2, 25)[0]
    cu = {w: edges(st, 1, w) for w in cw}
    cp = {w: edges(st, 2, 26 + i)[0] for i, w in enumerate(cw)}
    ap = {w: edges(st, 2, 17 + i)[0] for i, w in enumerate(arms)}
    pokes = sorted([(t, w) for w in [home, *cw, *arms] for t in edges(st, 1, w)[0]])
    lock = np.array([m[0] / 1000 for m in msg if m[1] == "LOCKOUT"])
    cues = [(m[0] / 1000, m[1]) for m in msg if m[1] in ("BEEP", "CLICK") and m[2] == 1]
    ct = np.array([c[0] for c in cues])
    goals = [(m[0] / 1000, m[2]) for m in msg if m[1] == "CURRENTGOAL IS"]
    rip, ript = (np.array([m[k] for m in msg if m[1].startswith("riptime")], float) for k in (0, 2))
    rip = rip / 1000
    end = st[-1, 0] / 1000 + 1
    out = []
    for i, h in enumerate(hp):
        nx = hp[i + 1] if i + 1 < len(hp) else end
        r = dict(start=h, next=nx, cue="", near_rip=False, RWstart=np.nan, RWend=np.nan, leaveRW=np.nan, leave1=np.nan,
                 start1=np.nan, pokes=0, away=np.nan, riptime=np.nan, port=0, arm=0, goal=0, rewarded=0, lock=np.nan)
        j = np.where((ct > h) & (ct < nx))[0]
        lk = np.where((lock > h) & (lock < nx))[0]
        if len(lk):
            r["lock"] = lock[lk[0]]
        inside = [(t, w) for t, w in pokes if h < t < nx]
        r["visits"] = [arms.index(w) + 1 for t, w in inside if w in arms]
        if len(j) and not (len(lk) and lock[lk[0]] < ct[j[0]]):
            tc, r["cue"] = cues[j[0]]
            r["near_rip"] = bool(len(rip) and np.abs(rip - tc).min() < 0.5)
            r["riptime"] = ript[np.abs(rip - tc).argmin()] / 1000 if r["near_rip"] else np.nan
            pw = [(p[(p > tc - 0.5) & (p < tc + 1.5)], w) for w, p in cp.items()]
            pw = [(p[0], w) for p, w in pw if len(p)]
            if pw:
                p, w = pw[0]
                r["RWend"], r["port"] = p, w
                wu = [(t, x) for t, x in inside if t <= p and x != home]
                k = len(wu) - 1
                while k > 0 and wu[k - 1][1] == w:
                    k -= 1
                if wu and wu[k][1] == w:
                    r["RWstart"], r["start1"], r["pokes"] = wu[k][0], wu[-1][0], len(wu) - k
                    off = cu[w][1]
                    r["away"] = max([t - off[off < t].max() for t, _ in wu[k + 1:] if (off < t).any()], default=0.0)
                o = [t for t, x in pokes if p < t <= nx + 1e-6 and x != w]
                o = o[0] if o else nx
                dn = cu[w][1]
                dn = dn[(dn > p) & (dn <= o)]
                if len(dn):
                    r["leaveRW"], r["leave1"] = dn[-1], dn[0]
                a = [(t, x) for t, x in inside if t > p and x in arms]
                if a and not (len(lk) and lock[lk[0]] < a[0][0]):
                    r["arm"] = arms.index(a[0][1]) + 1
                    q = ap[a[0][1]]
                    r["rewarded"] = int(((q >= a[0][0] - 0.05) & (q < a[0][0] + 1.5)).any())
                g = [x for t, x in goals if p <= t < nx]
                if g and g[0] in arms:
                    r["goal"] = arms.index(g[0]) + 1
        out.append(r)
    t = pd.DataFrame(out)
    trig = edges(st, 2, 30)[0]
    return t, st, trig


def beam_onsets(ev, a, b):
    """beam-on times of an event series within an epoch, without pulses shorter than 3 ms"""
    t, d = ev
    q = (t >= a) & (t <= b)
    t, d = t[q], d[q]
    return t[np.where((d[:-1] == 1) & (d[1:] == 0) & (np.diff(t) > 0.003))[0]]


def align(st, events, ctrl, a, b):
    """log clock to NWB clock, from the home and center port beams: the offset that most pairs of
    beam times share (20 ms), in windows of 5 min"""
    home, cw, _ = wells(ctrl)
    L = [edges(st, 1, w)[0] for w in (home, *cw)]
    N = [beam_onsets(events[k], a, b) for k in ("homebeam", "Rbeam", "Wbeam")]

    def mode(ls, lo=-np.inf, hi=np.inf, w=0.02):
        d = np.concatenate([(n[None, :] - x[:, None]).ravel() for x, n in zip(ls, N)])
        d = np.sort(d[(d > lo) & (d < hi)])
        if not len(d):
            return 0.0, 0
        j = np.searchsorted(d, d + w, side="right") - np.arange(len(d))
        i = j.argmax()
        return np.median(d[i:i + j[i]]), j[i]

    o0, _ = mode([x[::4] for x in L])
    first, last = min(x[0] for x in L if len(x)), max(x[-1] for x in L if len(x))
    X, Y = [], []
    for c in np.arange(first, last + 300, 300):
        w = [x[(x >= c) & (x < c + 300)] for x in L]
        n = sum(map(len, w))
        if n < 8:
            continue
        o, k = mode(w, o0 - 2, o0 + 2)
        if k < 0.4 * n and n >= 15:
            o, k = mode(w)
        if k >= 0.4 * n:
            X.append(c + 150)
            Y.append(o)
    if len(X) < 0.5 * (last - first) / 300:
        # the two clocks run at different rates in a few epochs: follow the offset in steps of 1 min
        cs = np.arange(first, last + 60, 60)
        w = [[x[(x >= c) & (x < c + 60)] for x in L] for c in cs]
        n = np.array([sum(map(len, q)) for q in w])
        seed = [mode(q, w=0.1) if 15 <= k else (0, 0) for q, k in zip(w, n)]
        i0 = int(np.argmax([k / m if m >= 15 else 0 for (_, k), m in zip(seed, n)]))
        got = {i0: seed[i0][0]}
        for step in (1, -1):
            o, i, miss = seed[i0][0], i0 + step, 1
            while 0 <= i < len(cs):
                p, k = mode(w[i], o - 0.6 * miss, o + 0.6 * miss, 0.1) if n[i] >= 5 else (0, 0)
                if n[i] >= 5 and k >= 0.4 * n[i]:
                    got[i] = o = p
                    miss = 0
                i, miss = i + step, miss + 1
        X, Y = [cs[i] + 30 for i in sorted(got)], [got[i] for i in sorted(got)]
        X, Y = [X[0] - 600, *X, X[-1] + 600], [Y[0] - 0.0, *Y, Y[-1]]
        X, Y = np.array(X), np.array(Y)
        rate = True
    else:
        X, Y, rate = np.array(X), np.array(Y), False

    def f(t):
        t = np.asarray(t, float)
        if not len(X):
            return t + o0
        return t + (np.interp(t, X, Y) if rate or np.ptp(Y) < 1 else Y[np.abs(np.nan_to_num(t)[..., None] - X).argmin(-1)])
    res = []
    for x, n in zip(L, N):
        if len(x) and len(n):
            j = np.searchsorted(n, f(x))
            res.append(np.minimum(np.abs(n[np.clip(j, 0, len(n) - 1)] - f(x)), np.abs(n[np.clip(j - 1, 0, len(n) - 1)] - f(x))))
    res = np.concatenate(res)
    return f, dict(within10ms=(res < 0.01).mean(), within50ms=(res < 0.05).mean(), drift=np.ptp(Y) if len(Y) else np.nan)


def load_behaviour(row):
    """trials and epochs of one session, on the NWB clock"""
    ctrl = row["rat"] in CONTROL
    with open_nwb(row["asset"]) as f:
        ep = f["intervals/epochs"]
        tag, a, b = ep["tags"][()].astype(str), ep["start_time"][()], ep["stop_time"][()]
        num = [int(t[:2]) for t in tag]
        be = f["processing/behavior/behavioral_events"]
        ev = {k: (be[k]["timestamps"][()], be[k]["data"][()]) for k in ("homebeam", "Rbeam", "Wbeam")}
        info = dict(n_event_series=len(be), arm_beams=sum(bool(re.fullmatch(r"arm\dbeam", k)) for k in be),
                    home_events=len(ev["homebeam"][0]), home_short=float((np.diff(ev["homebeam"][0]) < 0.001).mean()),
                    start=f["session_start_time"][()].decode()[:10], first_epoch=pd.Timestamp(a[0], unit="s").date().isoformat())
        ge = f["general/extracellular_ephys"]
        info["ca1"] = sum(ge[k].attrs.get("location") in ("ca1", "Cornu ammonis 1 (CA1)") for k in ge if k != "electrodes")
        tk = f["processing/tasks"]
        task = {int(e): tk[k]["task_name"][0].decode() for k in tk for e in tk[k]["task_epochs"][()].ravel()}
        af = f["processing/associated_files"]
        logs = {k: (str(af[k].attrs["content"]), str(af[k].attrs["task_epochs"])) for k in af if re.search(r"_r\d$", k, re.I)}
    T, E = [], []
    for k, (text, te) in logs.items():
        n = int(te.strip().strip(","))
        i = num.index(n)
        t, st, trig = parse_trials(text, ctrl)
        g, q = align(st, ev, ctrl, a[i], b[i])
        for c in ("start", "next", "RWstart", "start1", "RWend", "leaveRW", "leave1", "lock"):
            t[c] = g(t[c].values)
        trig = g(trig)
        t["trig"] = [trig[(trig >= x) & (trig <= y)].tolist() for x, y in zip(t.start, t.next)]
        rate = t.groupby("cue").near_rip.sum()
        nf = "" if ctrl or not t.near_rip.any() else rate.idxmax()
        t["type"] = np.where(t.cue == "", 0, np.where(t.cue == (nf or "BEEP"), 1, 2))
        t["trial"] = np.arange(len(t))
        t["ep"] = n
        T.append(t)
        E.append(dict(ep=n, tag=str(tag[i]), task=task.get(n, ""), t0=a[i], t1=b[i], nf_cue=nf, nf_port=int(t[(t.cue == nf) & (t.port > 0)].port.mode().iloc[0]) if nf else 0, n_trig=len(trig),
                      program=(re.findall(r"^#<(.*?)>", text, re.M) or [""])[0], prox=(re.findall(r"^#int proxTime *= *(\d+)", text, re.M) or [""])[0],
                      thresh_lines=sorted({x.strip()[:90] for x in re.findall(r"^.*thresh.*$", text, re.M | re.I)}), state_lines=int((st[:, 2] > 0).any() and len(re.findall(r'^\d+ \d+ \d+[ \r]*$', text[:300000], re.M)) > 20), **q, **info))
    T, E = pd.concat(T, ignore_index=True), pd.DataFrame(E)
    for d in (T, E):
        d.insert(0, "rat", row["rat"])
        d.insert(1, "ses", row["ses"])
    pre = T.RWend - T.RWstart
    T["valid"] = (T.type > 0) & (pre > 0)      # header, Trials: no lockout, or lockout after a successful visit
    T["nolock"] = T.valid & T.lock.isna()
    T["pre"], T["post"], T["post1"] = pre, T.leaveRW - T.RWend, T.leave1 - T.RWend
    return T, E


def survey(row):
    """what one file says of itself: epoch tags, task descriptions, conversion of the position series, NaN position
    timestamps, and event series in which over half the intervals are below 1 ms (of those with over 100 events)"""
    with open_nwb(row["asset"]) as f:
        ep = f["intervals/epochs"]
        tag, a = ep["tags"][()].astype(str), ep["start_time"][()]
        tk = f["processing/tasks"]
        task = {int(e): f"{tk[k]['task_name'][0].decode()}, {tk[k]['task_description'][0].decode()}" for k in tk for e in tk[k]["task_epochs"][()].ravel()}
        run = [t for t in tag if re.search(r"_r\d", t, re.I)]
        ps = f["processing/behavior/position"]
        conv, nans = {}, []
        for k in ps:
            t = ps[k]["timestamps"][()]
            nans.append(int(np.isnan(t).sum()))
            e = tag[np.abs(a - np.nanmin(t)).argmin()]
            conv.setdefault("run" if e in run else "sleep", set()).add(float(ps[k]["data"].attrs["conversion"]))
        be = f["processing/behavior/behavioral_events"]
        ev = {k: be[k]["timestamps"][()] for k in be}
        short = [float((np.diff(t) < 0.001).mean()) for t in ev.values() if len(t) > 100]
        return dict(rat=row["rat"], ses=row["ses"], first_tag=str(tag[0]), tags=" ".join(tag), run_tasks=sorted({task.get(int(t[:2]), "none") for t in run}),
                    conv_run=sorted(conv.get("run", ())), conv_sleep=sorted(conv.get("sleep", ())), nan_series=sum(n > 0 for n in nans), nan_max=max(nans),
                    home_events=len(ev["homebeam"]), short_series=sum(v > 0.5 for v in short), series=len(short))


# ---------------------------------------------------------------- raw voltage by range requests
class _Reader:
    """file object for h5py that reads 64 KB blocks over HTTP and logs the reads"""
    B = 65536

    def __init__(self, asset, pool=None):
        self.pool = pool
        r = requests.get(f"{API}/assets/{asset}/download/", headers={"Range": "bytes=0-0"}, timeout=60)
        self.url, self.n = r.url.split("?")[0].replace("https://", "http://"), int(r.headers["Content-Range"].split("/")[1])
        self.p, self.c, self.log = 0, {}, []

    def seek(self, o, w=0):
        self.p = o if w == 0 else (self.p + o if w == 1 else self.n + o)
        return self.p

    def tell(self):
        return self.p

    def read(self, n=-1):
        a, b = self.p, min(self.p + (n if n >= 0 else self.n), self.n)
        self.log.append((a, b - a))
        i0, i1 = a // self.B, (b - 1) // self.B
        miss = [i for i in range(i0, i1 + 1) if i not in self.c]
        if n > 4096 and self.pool:      # data, not an index node: read ahead
            miss += [i for i in range(i1 + 1, min(i1 + 25, self.n // self.B)) if i not in self.c]
        load = lambda i: (i, _get(self.url, i * self.B, min(self.B, self.n - i * self.B)))
        self.c.update((self.pool.map if self.pool and len(miss) > 1 else map)(load, miss))
        self.p = b
        d = b"".join(self.c[i] for i in range(i0, i1 + 1))
        return d[a - i0 * self.B:b - i0 * self.B]

    def readinto(self, b):
        d = self.read(len(b))
        b[:len(d)] = d
        return len(d)

    def flush(self):
        pass


_pool = {}


def _get(url, offset, n):
    pm = _pool.setdefault("pm", urllib3.PoolManager(maxsize=THREADS + 8, block=False))
    for k in range(7):
        try:
            r = pm.request("GET", url, headers={"Range": f"bytes={offset}-{offset + n - 1}"},
                           timeout=urllib3.Timeout(connect=5, read=30), retries=False)
            if r.status == 206 and len(r.data) == n:
                return r.data
        except urllib3.exceptions.HTTPError:
            pass
        time.sleep(0.2 * 2 ** k)
    raise IOError(f"no answer for {n} bytes at {offset}")


class Chunks:
    """addresses of the chunks of an uncompressed dataset, from its version 1 B-tree, so that many
    slices can be read at once (h5py reads one at a time)"""

    def __init__(self, reader, ds):
        self.url, self.nd, self.cs, self.shape = reader.url, ds.ndim, ds.chunks[0], ds.shape
        assert ds.compression is None and all(c == 1 for c in ds.chunks[1:])
        reader.log.clear()
        ds[(0,) * ds.ndim]
        B = reader.B
        self.root = next(o for o, n in reader.log if reader.c[o // B][o % B:o % B + 4] == b"TREE")

    def locate(self, rows, pool, cols=None):
        """fill self.map for the chunks that overlap the row intervals"""
        W, ks, self.map = np.array(rows), 8 + 8 * (self.nd + 1), {}
        size, level = 24 + 64 * 8 + 65 * ks, [self.root]
        need = lambda lo, hi: bool(((W[:, 0] <= hi) & (W[:, 1] >= lo)).any())
        while level:
            nxt = []
            for b in pool.map(lambda o: _get(self.url, o, size), level):
                assert b[:4] == b"TREE"
                n = struct.unpack("<H", b[6:8])[0]
                key = [struct.unpack(f"<{self.nd}Q", b[24 + i * (ks + 8) + 8:24 + i * (ks + 8) + 8 + 8 * self.nd]) for i in range(n + 1)]
                for i in range(n):
                    o = 24 + i * (ks + 8) + ks
                    child = struct.unpack("<Q", b[o:o + 8])[0]
                    if b[5] == 0:
                        if need(key[i][0], key[i][0] + self.cs - 1) and (cols is None or key[i][1] in cols):
                            self.map[(key[i][0] // self.cs, *key[i][1:])] = child
                    elif need(key[i][0], key[i + 1][0] + self.cs - 1):
                        nxt.append(child)
            level = nxt

    def read(self, a, b, dtype, *col):
        out, w = [], np.dtype(dtype).itemsize
        while a < b:
            r = a // self.cs
            e = min((r + 1) * self.cs, b)
            out.append(_get(self.url, self.map[(r, *col)] + w * (a - r * self.cs), w * (e - a)))
            a = e
        return np.frombuffer(out[0] if len(out) == 1 else b"".join(out), dtype)


# ---------------------------------------------------------------- SWRs
_sos = butter(4, SWR_BAND, btype="band", fs=LFS, output="sos")
_g = np.exp(-0.5 * (np.arange(-24, 25) / (SMOOTH_SD * LFS)) ** 2)
_g /= _g.sum()


def to_lfp(x):
    """30 kHz integers to 1500 Hz (mean of 4 samples, then a low-pass filter and every 5th sample)"""
    x = x[:len(x) // 4 * 4]
    y = x[::4].astype(np.float32)
    for k in (1, 2, 3):
        y += x[k::4]
    return resample_poly(y / 4, 1, 5)


def spaced(n, k):
    """k positions evenly spaced over n"""
    return np.unique(np.round(np.linspace(0, n - 1, min(n, k))).astype(int))


def consensus(lfp):
    """tetrodes x time, 1500 Hz: root of the smoothed sum (Methods) and median (figure legend) of ripple power,
    and the sum over N_TET evenly spaced tetrodes"""
    p = sosfiltfilt(_sos, lfp, axis=-1) ** 2
    sm = lambda x: np.sqrt(np.maximum(np.convolve(x, _g, mode="same"), 0)).astype(np.float32)
    return sm(p.sum(0)), sm(np.median(p, 0)), sm(p[spaced(len(p), N_TET)].sum(0))


def detect(z):
    """events of a trace in sd: start and end where it crosses the mean, size as the highest
    threshold held for SWR_MIN (Methods, "maximum threshold value at which the event would have been detected")"""
    w = int(np.ceil(SWR_MIN * LFS))
    d = np.diff(np.r_[0, (z > SWR_SD).astype(int), 0])
    on, off = np.where(d == 1)[0], np.where(d == -1)[0]
    k = (off - on) >= w
    below, ev = np.where(z <= 0)[0], []
    for i in on[k]:
        q = np.searchsorted(below, i)
        a = below[q - 1] + 1 if q > 0 else 0
        b = below[q] if q < len(below) else len(z)
        if ev and a <= ev[-1][0]:
            continue
        ev.append((a, b, np.lib.stride_tricks.sliding_window_view(z[a:b], w).min(1).max()))
    return np.array(ev, float).reshape(-1, 3)


def merge(iv):
    out = []
    for a, b in sorted(iv):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def plan(tr, a, b, full):
    """time to read in an epoch: the port visits of valid trials (or, for epochs used only for trigger
    size, the last 4 s before each neurofeedback reward), and a sample of the rest"""
    v = tr[tr.valid]
    visits = merge([(max(a, x - PAD), min(b, y + PAD)) for x, y in zip(v.RWstart, v.leaveRW.fillna(v.RWend))])
    port = visits if full else merge([(max(a, y - 4), min(b, y + PAD)) for y, t in zip(v.RWend, v.type) if t == 1])
    bg = [(t, t + BG_LEN) for t in np.arange(a + 1, b - BG_LEN - 1, BG_STEP) if full is False or not any(x < t + BG_LEN and y > t for x, y in visits)]
    return port, bg


def pick_channels(f, n_tet, rank=0):
    """(tetrode, channel, reference channel) of up to n_tet CA1 tetrodes: the first good channel of
    each, or the one after it (rank 1), used to see what the choice of channel does"""
    g = f["general/extracellular_ephys"]
    loc = {int(k): g[k].attrs.get("location") for k in g if k != "electrodes"}
    bad, nt = g["electrodes/bad_channel"][()], g["electrodes/ntrode_id"][()]
    first = {k: next((i for i in np.where(nt == k + 1)[0] if not bad[i]), None) for k in loc}
    ca1 = sorted(k for k, v in loc.items() if v in ("ca1", "Cornu ammonis 1 (CA1)") and first[k] is not None)
    ref = {k: np.where(nt == k + 1)[0][0] if first[k] is None else first[k] for k, v in sorted(loc.items(), key=lambda x: x[1]) if v in ("can1ref", "can2ref")}
    use = [ca1[i] for i in spaced(len(ca1), n_tet)]
    good = lambda k: [i for i in np.where(nt == k + 1)[0] if not bad[i]]
    side = lambda k: ([r for r in ref if (r < 15) == (k < 15)] or list(ref))[0]
    return [(k, int(good(k)[min(rank, len(good(k)) - 1)]), int(ref[side(k)])) for k in use], len(ca1)


def head_speed(ts, xy, sd):
    """speed (cm/s) of the mean of the two LEDs, on a 30 Hz grid, after gaussian smoothing of position"""
    ok = np.isfinite(ts)
    ts, xy = ts[ok], xy[ok]
    ts, i = np.unique(ts, return_index=True)
    grid = np.arange(ts[0], ts[-1], 1 / 30)
    p = np.array([np.interp(grid, ts, xy[i, c]) for c in range(2)]) * PX_CM
    if sd > 0:
        k = np.arange(-int(4 * sd * 30) - 1, int(4 * sd * 30) + 2) / 30
        w = np.exp(-0.5 * (k / sd) ** 2)
        p = np.array([np.convolve(np.pad(x, len(k) // 2, mode="edge"), w / w.sum(), mode="valid") for x in p])
    v = np.r_[0, np.hypot(*np.diff(p, axis=1)) * 30]
    return grid, v


def open_voltage(row):
    """thread pool, file, voltage chunks, and a function that turns a time into a sample index"""
    pool = ThreadPoolExecutor(THREADS)
    rd = _Reader(row["asset"], pool)
    f = h5py.File(rd, "r")
    volt, ts = Chunks(rd, f["acquisition/e-series/data"]), Chunks(rd, f["acquisition/e-series/timestamps"])
    ts.locate([(0, ts.shape[0])], pool)
    stamp = lambda i: ts.read(i, i + 1, "<f8")[0]
    s_i = np.array(sorted(k[0] for k in ts.map))[::16] * ts.cs
    s_t = np.array(list(pool.map(stamp, s_i)))

    def sample(t):
        """sample index of a time: from the anchor before it, then corrected with the timestamps themselves"""
        j = max(np.searchsorted(s_t, t, side="right") - 1, 0)
        i = s_i[j] + (t - s_t[j]) * FS
        for _ in range(3):
            i = int(np.clip(round(i), 0, ts.shape[0] - 1))
            e = t - stamp(i)
            if abs(e) < 1 / FS:
                break
            i = i + e * FS
        else:                       # a gap in the timestamps: bisect for the last sample at or before t
            lo, hi = int(s_i[j]), int(s_i[j + 1]) if j + 1 < len(s_i) else ts.shape[0] - 1
            while hi - lo > 1:
                m = (lo + hi) // 2
                lo, hi = (m, hi) if stamp(m) <= t else (lo, m)
            i, e = lo, t - stamp(lo)
        return i, abs(e)
    sample.anchors = s_i, s_t
    return pool, rd, f, volt, sample


def timestamp_rates(f, anchors):
    """seconds of timestamps per 60 s of samples at 30 kHz, for every epoch of a file: the median over the steps
    between timestamps read at regular sample counts"""
    (i, t), ep, out = anchors, f["intervals/epochs"], []
    for tag, a, b in zip(ep["tags"][()].astype(str), ep["start_time"][()], ep["stop_time"][()]):
        k = (t >= a) & (t <= b)
        step = np.diff(t[k]) / (np.diff(i[k]) / FS) * 60
        out.append(dict(tag=tag, steps=len(step), span=float(np.median(step)) if len(step) else np.nan))
    return pd.DataFrame(out)


def load_swrs(job):
    """SWRs, trial speeds and epoch statistics of one session. job: (row, trials, epochs, {ep: full})"""
    row, T, E, full = job
    t_run = time.time()
    pool, rd, f, volt, sample = open_voltage(row)
    chans, n_ca1 = pick_channels(f, 99 if any(full.values()) else N_TET)
    cols = sorted({c for _, c, _ in chans} | {r for _, _, r in chans})
    ps = f["processing/behavior/position"]
    series = {k: ps[k]["timestamps"][0] for k in ps}
    plans = {e.ep: plan(T[T.ep == e.ep], e.t0, e.t1, full[e.ep]) for e in E.itertuples() if e.ep in full}
    keys = [(e, i, iv) for e, (p, g) in plans.items() for i, iv in enumerate(list(p) + list(g))]
    found = list(pool.map(sample, [t for k in keys for t in k[2]]))
    where = {k[:2]: (found[2 * n][0], found[2 * n + 1][0]) for n, k in enumerate(keys)}
    # stretches with samples missing (a gap in the timestamps) are left out, and their trials with them
    miss = {k[:2]: abs((where[k[:2]][1] - where[k[:2]][0]) / FS - (k[2][1] - k[2][0])) for k in keys}
    lost = {k[0]: [q[2] for q in keys if q[0] == k[0] and miss[q[:2]] > 0.1] for k in keys}
    keep = {e: ([iv for iv in p if iv not in lost[e]], [iv for iv in g if iv not in lost[e]]) for e, (p, g) in plans.items() if e in lost}
    where = {(k[0], (list(keep[k[0]][0]) + list(keep[k[0]][1])).index(k[2])): where[k[:2]] for k in keys if k[2] not in lost[k[0]]}
    plans, gaps = keep, max(v for v in miss.values() if v <= 0.1)
    clock_err = max(max(found[2 * n][1], found[2 * n + 1][1]) for n, k in enumerate(keys) if miss[k[:2]] <= 0.1)   # largest distance (s) between a wanted time and its sample
    volt.locate(list(where.values()), pool, set(cols))
    swr, eps, trs = [], [], []
    nbytes = sum(2 * (b - a) * len(cols) for a, b in where.values())
    lfp = {(k, c): pool.submit(lambda k=k, c=c: to_lfp(volt.read(*where[k], "<i2", c))) for k in where for c in cols}
    for e in E.itertuples():
        if e.ep not in full:
            continue
        port, bg = plans[e.ep]
        iv = list(port) + list(bg)
        traces = []
        for i in range(len(iv)):
            X = {c: lfp.pop(((e.ep, i), c)).result() for c in cols}
            traces.append(consensus(np.array([X[c] - X[r] for _, c, r in chans])))
        # head speed
        k = min(series, key=lambda s: abs(series[s] - e.t0))
        d, pt = ps[k]["data"][()].astype(float)[:, -4:], ps[k]["timestamps"][()]
        xy = np.c_[(d[:, 0] + d[:, 2]) / 2, (d[:, 1] + d[:, 3]) / 2]
        sp = {sd: head_speed(pt, xy, sd) for sd in SPEED_SD}
        v = T[(T.ep == e.ep) & T.valid]
        q = v[["ep", "trial"]].copy()
        for sd, (g, s) in sp.items():
            q[f"v{sd}"] = [s[(g >= x) & (g < y)].mean() if ((g >= x) & (g < y)).any() else np.nan for x, y in zip(v.RWstart, v.RWend)]
        q["lost"] = [any(x < b and y > a for a, b in lost[e.ep]) for x, y in zip(v.RWstart, v.leaveRW.fillna(v.RWend))]
        trs.append(q)
        g, s = sp[0.1]
        # epoch mean and sd: port time and the rest, each weighted by the time it stands for
        cut, np_ = int(0.1 * LFS), len(port)
        t_port = sum(b - a for a, b in port) if full[e.ep] else 0.0
        w = t_port / (e.t1 - e.t0)
        still = [np.interp(a + np.arange(len(tr[0])) / LFS, g, s) < V_IMMOBILE for (a, _), tr in zip(iv, traces)]

        def moments(which, only_still):
            m = []
            for sel in (range(np_), range(np_, len(iv))):
                x = np.concatenate([traces[i][which][cut:-cut][still[i][cut:-cut]] if only_still else traces[i][which][cut:-cut] for i in sel] or [np.zeros(0)])
                m.append((len(x), x.mean(dtype=float) if len(x) else 0.0, (x.astype(float) ** 2).mean() if len(x) else 0.0, len(x) / max(1, sum(len(traces[i][which][cut:-cut]) for i in sel))))
            wp, wb = (w * m[0][3], (1 - w) * m[1][3]) if only_still else (w, 1 - w)
            mu = (wp * m[0][1] + wb * m[1][1]) / (wp + wb)
            return mu, np.sqrt((wp * m[0][2] + wb * m[1][2]) / (wp + wb) - mu ** 2)
        st = {"sum": (0, *moments(0, False)), "median": (1, *moments(1, False)), "immobile": (0, *moments(0, True)), "eight": (2, *moments(2, False))}
        for name, (which, mu, sd) in st.items():
            for (a, _), tr in zip(port, traces[:np_]):
                ev = detect((tr[which] - mu) / sd)
                # start and end in immobility (header, SWRs), by each smoothing of the speed
                slow = [(np.interp(a + ev[:, :2] / LFS, *sp[k]) < V_IMMOBILE).all(1) for k in SPEED_SD]
                swr += [(e.ep, name, a + x / LFS, a + y / LFS, size, *map(bool, q)) for (x, y, size), *q in zip(ev, *slow)]
        eps.append(dict(ep=e.ep, full=full[e.ep], n_ca1=n_ca1, n_used=len(chans), read_s=sum(b - a for a, b in iv), port_s=t_port,
                        mean=st["sum"][1], sd=st["sum"][2], mean_still=st["immobile"][1], sd_still=st["immobile"][2], clock_err=clock_err, gap_s=gaps,
                        speed_cover=float((min(g[-1], e.t1) - max(g[0], e.t0)) / (e.t1 - e.t0))))
    rates = timestamp_rates(f, sample.anchors)
    f.close()
    pool.shutdown()
    S, P, R = pd.DataFrame(swr, columns=["ep", "det", "t0", "t1", "size", "still0", "still", "still25"]), pd.DataFrame(eps), pd.concat(trs)
    for x in (S, P, R, rates):
        x.insert(0, "rat", row["rat"])
        x.insert(1, "ses", row["ses"])
    return S, P, R, nbytes, rates


def full_epoch(row, T, e, rank=0):
    """one run epoch read in full, without sampling: mean and sd of the ripple trace over every sample, and SWRs that
    start before and after reward on valid trials. rank 1 takes the next good channel of each tetrode"""
    pool, rd, f, volt, sample = open_voltage(row)
    chans, _ = pick_channels(f, 99, rank)
    cols = sorted({c for _, c, _ in chans} | {r for _, _, r in chans})
    i0, i1 = sample(e.t0)[0], sample(e.t1)[0]
    volt.locate([(i0, i1)], pool, set(cols))
    step, pad, out = 60 * FS, FS, []
    for i in range(i0, i1 - step // 60, step):
        a, b = max(i0, i - pad), min(i1, i + step + pad)
        X = dict(zip(cols, pool.map(lambda c: to_lfp(volt.read(a, b, "<i2", c)), cols)))
        y = consensus(np.array([X[c] - X[r] for _, c, r in chans]))[0]
        out.append(y[(i - a) // 20:(min(i + step, i1) - a) // 20])
    y = np.concatenate(out)
    ps = f["processing/behavior/position"]
    k = min(ps, key=lambda k: abs(ps[k]["timestamps"][0] - e.t0))
    d, pt = ps[k]["data"][()].astype(float)[:, -4:], ps[k]["timestamps"][()]
    g, v = head_speed(pt, np.c_[(d[:, 0] + d[:, 2]) / 2, (d[:, 1] + d[:, 3]) / 2], 0.1)
    ev = detect((y - y.mean(dtype=float)) / y.std(dtype=float))
    ev = ev[(np.interp(e.t0 + ev[:, :2] / LFS, g, v) < V_IMMOBILE).all(1)]
    t = np.sort(e.t0 + ev[:, 0] / LFS)
    q = T[T.valid]
    n = lambda a, b: int((np.searchsorted(t, b) - np.searchsorted(t, a)).sum())
    f.close()
    pool.shutdown()
    return dict(mean=float(y.mean(dtype=float)), sd=float(y.std(dtype=float)), pre=n(q.RWstart, q.RWend), post=n(q.RWend, q.leaveRW.fillna(q.RWend)),
                hours=len(y) / LFS / 3600, GB=2 * (i1 - i0) * len(cols) / 1e9)


# ---------------------------------------------------------------- which epochs
PAPER_NF = dict(remy=(1892, 2022, 37), gus=(684, 640, 14), bernard=(1157, 1201, 18), fievel=(1602, 1552, 26))
PAPER_CTRL = dict(jaq=(2490, 24), roquefort=(2629, 32), despereaux=(2027, 23), montague=(3021, 33))


def stable_start(T):
    """per manipulation rat, the first session of the stable period: the files do not mark it, so it is
    the start whose trials up to the last session come closest to the paper's counts (Figure 2C), as
    the claims header prescribes ("The trial and epoch counts above say which holds")"""
    out, rows = {}, []
    for r in MANIP:
        c = T[(T.rat == r) & T.valid].groupby(["ses", "type"]).size().unstack(fill_value=0)[::-1].cumsum()
        d = np.abs(np.log(c[1] / PAPER_NF[r][0])) + np.abs(np.log(c[2] / PAPER_NF[r][1]))
        out[r] = int(d.idxmin())
        rows.append(c.assign(rat=r, misfit=d).reset_index())
    return out, pd.concat(rows)


def label_epochs(T, E, start):
    """role of each run epoch: stable, control, baseline (pretraining and the first 5 days with
    neurofeedback, reading (i) of fig2s1b-faster-than-predicted), rising (the days between), or
    no clock (log that could not be put on the NWB clock)"""
    role = []
    for e in E.itertuples():
        nf_days = sorted(E[(E.rat == e.rat) & (E.nf_cue != "")].ses.unique())
        if e.within50ms < 0.85:
            role.append("no clock")
        elif e.rat in CONTROL:
            role.append("control")
        elif e.ses >= start[e.rat]:
            role.append("stable")
        elif e.nf_cue == "" or e.ses in nf_days[:5]:
            role.append("baseline")
        else:
            role.append("rising")
    return np.array(role)


def jobs(A, T, E):
    """one job per session. An epoch is read in full unless it is one of the days of rising threshold before the last
    10 training days (those 10 are a variant of the stable period, so every port visit in them is needed)"""
    late = {(r, s) for r in MANIP for s in sorted(E[(E.rat == r) & (E.nf_cue != "")].ses.unique())[-10:]}
    out = []
    for r in A.to_dict("records"):
        e = E[(E.rat == r["rat"]) & (E.ses == r["ses"]) & (E.role != "no clock")]
        if len(e):
            out.append((r, T[(T.rat == r["rat"]) & (T.ses == r["ses"])], e, {x.ep: x.role != "rising" or (x.rat, x.ses) in late for x in e.itertuples()}))
    return sorted(out, key=lambda j: -sum(j[3].values()))


# ---------------------------------------------------------------- tables
DELAY = dict(remy=0.075, gus=0.100, bernard=0.050, fievel=0.050)    # detection to trigger (Methods; ratoffset in dfa_ripquantpertrial_allphase_NF.m)


def phases(T):
    """task phase of each trial without a lockout that reached an arm (label_trial_interval.m), by goal block of an epoch:
    0 before the first visit to the goal (-0.2 when the arm was already visited in the block), then the
    number of goal visits so far, plus 0.5, 0.3 or 0.8 for a visit to a neighbour, the previous goal or another arm.
    block counts the goal blocks of the epoch from 1"""
    out = []
    for _, d in T[T.nolock & (T.arm > 0) & (T.goal > 0)].sort_values(["rat", "ses", "ep", "trial"]).groupby(["rat", "ses", "ep"]):
        block, last, prev = 0, None, None
        for i, a, g in zip(d.index, d.arm, d.goal):
            if g != last:
                prev, last, block, hits, seen = last, g, block + 1, 0, set()
            if a == g:
                hits += 1
                ph = float(hits)
            elif hits == 0:
                ph = -0.2 if a in seen else 0.0
            else:
                ph = hits + (0.5 if abs(a - g) == 1 else 0.3 if a == prev else 0.8)
            seen.add(a)
            out.append((i, ph, block))
    q = pd.DataFrame(out, columns=["i", "phase", "block"]).set_index("i")
    return T.join(q)


def tables(T, E, S, R, det="sum", shift=True, leave="post", roles=("stable", "control"), still="still", start="RWstart"):
    """per-trial table and per-SWR table. An SWR belongs to a period when its start falls in it (header, SWRs).
    supra marks an SWR that contains an online trigger; shift takes off the rat's detection delay first.
    still names the speed smoothing of the immobility rule; start the beginning of the pre-reward period"""
    e = E[E.role.isin(roles)].sort_values(["rat", "ses", "ep"])[["rat", "ses", "ep", "role"]].copy()
    e["order"] = e.groupby("rat").cumcount() + 1
    D = T[T.valid].merge(e, on=["rat", "ses", "ep"]).merge(R, on=["rat", "ses", "ep", "trial"], how="left")
    D = D[~D.lost.fillna(False).astype(bool)].sort_values(["rat", "ses", "ep", "trial"]).reset_index(drop=True)
    D["post"], D["pre"] = D[leave].where(D[leave] > 0), D.RWend - D[start]
    s = S[(S.det == det) & S[still]]
    s = {k: v for k, v in s.groupby(["rat", "ses", "ep"])}
    out = []
    for k, d in D.groupby(["rat", "ses", "ep"]):
        q = s.get(k)
        if q is None:
            continue
        q = q.sort_values("t0").drop_duplicates("t0")
        t0, t1, z = q.t0.values, q.t1.values, q["size"].values
        trig = np.sort(np.concatenate([np.asarray(x, float) for x in d.trig] or [[]])) - (DELAY.get(k[0], 0) if shift else 0)
        sup = np.searchsorted(trig, t1, side="right") > np.searchsorted(trig, t0, side="left")
        for i, a, b, p in zip(d.index, d[start], d.RWend, d.post):
            for per, x, y in (("pre", a, b), ("post", b, b + p if np.isfinite(p) else b)):
                for j in range(np.searchsorted(t0, x), np.searchsorted(t0, y)):
                    out.append((i, per, t0[j] - b, t1[j] - b, z[j], sup[j]))
    W = pd.DataFrame(out, columns=["i", "period", "t", "t_end", "size", "supra"])
    c = lambda q: D.index.map(q.groupby("i").size()).fillna(0).astype(int)
    D["n_pre"], D["n_post"] = c(W[W.period == "pre"]), c(W[W.period == "post"])
    D["n_pre_x"] = c(W[(W.period == "pre") & ~W.supra])
    D["n_both"] = (D.n_pre + D.n_post).where(D.post.notna())
    D["n_post"] = D.n_post.where(D.post.notna())
    D["r_pre"], D["r_post"], D["r_pre_x"] = D.n_pre / D.pre, D.n_post / D.post, D.n_pre_x / D.pre
    D["both"] = D.pre + D.post
    D["r_both"], D["r_diff"] = D.n_both / D.both, D.r_post - D.r_pre
    W = W.join(D[["rat", "ses", "ep", "order", "type", "trial", "pre", "post"]], on="i")
    return D, W


def timecourse(D, W, drop="none", width=0.5, span=20):
    """SWR rate in bins around reward, mean over the trials that cover the bin (dfs_rips_vsctrlrats.m part 5).
    drop: "trigger" leaves out the trigger SWR of neurofeedback trials, "supra" every suprathreshold SWR.
    Returns {(rat, type): (centres, rate, trials)}; type 0 is all trials of a control rat"""
    edge = np.arange(-span, span + width / 2, width)
    W = W[~W.supra] if drop == "supra" else W[~(W.supra & (W.type == 1) & W.rat.isin(MANIP) & (W.period == "pre"))] if drop == "trigger" else W
    D, out = D[D.post.notna()], {}
    for rat in RATS:
        for ty in ((0,) if rat in CONTROL else (1, 2)):
            d = D[(D.rat == rat) & ((D.type == ty) | (ty == 0))]
            w = W[W.i.isin(d.index)]
            n = ((edge[1:, None] > -d.pre.values) & (edge[:-1, None] < d.post.values)).sum(1)
            h = np.histogram(w.t, edge)[0]
            out[rat, ty] = (edge[:-1] + width / 2, h / np.maximum(n, 1) / width, n)
    return out


# ---------------------------------------------------------------- statistics (header, Tests; allrat_lmeplot.m)
def ranksum(a, b):
    """MATLAB ranksum for large samples: normal approximation with tie and continuity correction"""
    return stats.mannwhitneyu(a, b, alternative="two-sided", method="asymptotic", use_continuity=True).pvalue


def fdr(p):
    return stats.false_discovery_control(np.array(p, float), method="bh")


def _lmm(y, x, g, w=None, phi=None):
    """maximum likelihood fit of y ~ 1 + x + (1|g); w are known precision weights, phi a known residual
    variance. Returns coefficient of x, its standard error, the variance ratio, and all coefficients."""
    n, X = len(y), np.c_[np.ones(len(y)), x]
    w = np.ones(n) if w is None else w
    ids = [np.where(g == k)[0] for k in np.unique(g)]
    S = [(w[i].sum(), X[i].T @ w[i], X[i].T @ (w[i][:, None] * X[i]), X[i].T @ (w[i] * y[i]), w[i] @ y[i], w[i] @ y[i] ** 2) for i in ids]

    def fit(r):      # r = var(group) / var(residual)
        A, b, yy, ld = np.zeros((2, 2)), np.zeros(2), 0.0, 0.0
        for sw, xw, xx, xy, sy, s2 in S:
            k = r / (1 + r * sw)
            A += xx - k * np.outer(xw, xw)
            b += xy - k * xw * sy
            yy += s2 - k * sy ** 2
            ld += np.log1p(r * sw)
        beta = np.linalg.solve(A, b)
        q = yy - b @ beta
        return beta, A, q, ld

    def nll(lr):
        _, _, q, ld = fit(np.exp(lr))
        return 0.5 * (ld + (n * np.log(q / n) if phi is None else q / phi))
    grid = np.linspace(-25, 10, 71)
    v = [nll(l) for l in grid]
    k = int(np.argmin(v))
    o = minimize_scalar(nll, bounds=(grid[max(k - 1, 0)], grid[min(k + 1, 70)]), method="bounded", options=dict(xatol=1e-8))
    beta, A, q, _ = fit(np.exp(o.x))
    s2 = q / n if phi is None else phi
    return beta[1], np.sqrt(s2 * np.linalg.inv(A)[1, 1]), np.exp(o.x), beta


def lme(y, cohort, rat):
    """fitlme(Variable ~ Cohort + (1|Indiv)), maximum likelihood, t test with n - 2 degrees of freedom"""
    y, cohort, rat = np.asarray(y, float), np.asarray(cohort, float), np.asarray(rat)
    b, se, _, _ = _lmm(y, cohort, rat)
    return b, 2 * stats.t.sf(abs(b / se), len(y) - 2)


def plme(y, cohort, rat):
    """fitglme(..., 'Distribution', 'Poisson') with its default method, maximum pseudo likelihood:
    a weighted linear mixed model on the working response, repeated until it settles"""
    y, x, g = np.asarray(y, float), np.asarray(cohort, float), np.asarray(rat)
    eta = np.log(y + 0.5)
    ids, inv = np.unique(g, return_inverse=True)
    old = np.inf
    for _ in range(200):
        mu = np.exp(np.clip(eta, -20, 20))
        z = eta + (y - mu) / mu
        b, se, r, beta = _lmm(z, x, g, w=mu, phi=1.0)
        res = z - beta[0] - beta[1] * x
        sw, sr = np.bincount(inv, mu), np.bincount(inv, mu * res)
        eta = beta[0] + beta[1] * x + (r * sr / (1 + r * sw))[inv]
        if abs(b - old) < 1e-9:
            break
        old = b
    return b, 2 * stats.t.sf(abs(b / se), len(y) - 2)


def compare(D, col, model="linear", types=(1, 2)):
    """the paper's tests of one measure. D: rows with rat, type (1 NF, 2 delay; control any) and col.
    Returns per-rat medians and corrected ranksum p, and the two cohort models"""
    D = D[np.isfinite(D[col].astype(float))]
    c = D[D.rat.isin(CONTROL)]
    nf, dl = D[D.rat.isin(MANIP) & (D.type == types[0])], D[D.rat.isin(MANIP) & (D.type == types[1])]
    p = fdr([ranksum(nf[nf.rat == r][col], dl[dl.rat == r][col]) for r in MANIP])
    med = lambda d, rs: np.array([d[d.rat == r][col].median() for r in rs])
    mean = lambda d, rs: np.array([d[d.rat == r][col].mean() for r in rs])
    tab = pd.DataFrame(dict(NF_n=[(nf.rat == r).sum() for r in MANIP], delay_n=[(dl.rat == r).sum() for r in MANIP],
                            NF_median=med(nf, MANIP), delay_median=med(dl, MANIP), NF_mean=mean(nf, MANIP), delay_mean=mean(dl, MANIP), p_corrected=p), index=MANIP)
    ctl = pd.DataFrame(dict(n=[(c.rat == r).sum() for r in CONTROL], median=med(c, CONTROL), mean=mean(c, CONTROL)), index=CONTROL)
    fit = lme if model == "linear" else plme
    coh = {}
    for name, d in (("NF", nf), ("delay", dl)):
        q = pd.concat([c, d])
        coh[name] = fit(q[col], q.rat.isin(MANIP), q.rat)
    inset = dict(NF_over_delay=med(nf, MANIP).mean() / med(dl, MANIP).mean(), NF_over_control=med(nf, MANIP).mean() / med(c, CONTROL).mean(),
                 delay_over_control=med(dl, MANIP).mean() / med(c, CONTROL).mean())
    return dict(rats=tab, control=ctl, cohort=coh, inset=inset)


def show(title, r):
    print(title)
    print(r["rats"].to_string(float_format=lambda v: f"{v:.4g}"))
    print("  control:", "; ".join(f"{k} n {v['n']:.0f} median {v['median']:.3g} mean {v['mean']:.3g}" for k, v in r["control"].iterrows()))
    for k, (b, p) in r["cohort"].items():
        print(f"  {k} against control: cohort effect {b:+.4g}, p = {p:.3g}")
    print("  inset ratios:", ", ".join(f"{k} {v:.2f}" for k, v in r["inset"].items()))


def pearson(a, b):
    r = stats.pearsonr(np.asarray(a, float), np.asarray(b, float))
    return r.statistic, r.pvalue


def sign_test(x):
    """two-sided sign test against 0.5; values equal to 0.5 are left out (MATLAB signtest)"""
    x = np.asarray(x, float)
    x = x[np.isfinite(x) & (x != 0.5)]
    return stats.binomtest(int((x > 0.5).sum()), len(x)).pvalue if len(x) else 1.0


def brief(name, r):
    """one line per variant: corrected NF against delay p per rat (sign of the difference in means), cohort p, inset ratios"""
    t = r["rats"]
    s = " ".join(f"{k}{'+' if v.NF_mean > v.delay_mean else '-'}{v.p_corrected:.2g}" for k, v in t.iterrows())
    c = " ".join(f"{k}/control{'+' if b > 0 else '-'}{p:.2g}" for k, (b, p) in r["cohort"].items())
    print(f"  {name:26s} {s} | {c} | " + " ".join(f"{k.replace('_over_', '/')} {v:.2f}" for k, v in r["inset"].items()))


# ---------------------------------------------------------------- measures of single claims
def size_fold(D, W, rat):
    """fig2s1d: per epoch, NF over delay rate of pre-reward SWRs in 1 sd bins from 2 sd, suprathreshold SWRs left out;
    mean over the epochs that fill the bin on both types, bins with more than 5 epochs, up to 14 sd"""
    edge, F = np.arange(2, 15), []
    w = W[(W.rat == rat) & (W.period == "pre") & ~W.supra]
    for o, d in D[D.rat == rat].groupby("order"):
        a, b = (np.histogram(w[(w.order == o) & (w.type == t)]["size"], edge)[0] / max(d[d.type == t].pre.sum(), 1e-9) for t in (1, 2))
        F.append(np.divide(a, b, out=np.full(len(a), np.nan), where=(a > 0) & (b > 0)))
    F = np.array(F)
    n = np.isfinite(F).sum(0)
    ok = n > 5
    return pd.DataFrame(dict(bin=edge[:-1][ok], fold=np.nanmean(F[:, ok], 0), epochs=n[ok]))


def after_trigger(D, W, rat):
    """fig2s1g: rate in 0.5 s bins after the largest pre-reward SWR of delay trials that hold a suprathreshold SWR and
    have more than 2 s left (dfs_rips_vsctrlrats.m part 9)"""
    x = W[(W.rat == rat) & (W.type == 2) & (W.period == "pre")]
    edge, H, I = np.arange(0, 10.5, 0.5), [], []
    groups = x[x.i.isin(x[x.supra].i.unique())].groupby("i")
    for _, q in groups:
        big = q.loc[q["size"].idxmax(), "t"]
        if -big > 2:
            H.append(np.histogram(q.t[q.t >= big] - big, edge)[0] * 2.0)
            I.append(edge[1:] <= -big)
    H, I = np.array(H), np.array(I)
    n = I.sum(0)
    m = np.array([H[I[:, b], b].mean() if n[b] > 10 else np.nan for b in range(20)])
    se = np.array([H[I[:, b], b].std(ddof=1) / np.sqrt(n[b]) if n[b] > 10 else np.nan for b in range(20)])
    return edge[:-1], m, se, n, len(groups)


def add_trigger_size(D, W):
    """size of the last SWR before reward on each trial (dfs_rips_timecourse.m part 1)"""
    last = W[W.period == "pre"].sort_values("t").groupby("i").tail(1).set_index("i")["size"]
    return D.assign(trigger=last.reindex(D.index))


def wait_prediction(base, later, W, periods):
    """fig2s1b: occurrence rate of SWRs by size (1 sd bins, at least 10 events) in the baseline trials; for each later
    trial the actual wait and 1 / rate, for the rate of the trigger's bin and of its bin or larger"""
    edge = np.arange(0, 40)
    total = base.pre.sum() + (base.post.fillna(0).sum() if "post" in periods else 0)
    n = np.histogram(W[W.i.isin(base.index) & W.period.isin(periods)]["size"], edge)[0]
    rate = n / total
    x = later[later.trigger.notna()]
    k = np.minimum(np.digitize(x.trigger, edge) - 1, len(n) - 1)
    ok = n[k] >= 10
    return x.pre.values[ok], 1 / rate[k[ok]], 1 / np.cumsum(rate[::-1])[::-1][k[ok]], len(later), n


def smooth(v, w=200):
    return pd.Series(v).rolling(w, center=True, min_periods=1).mean().values


def behaviour_fractions(T, E, roles=("stable", "control")):
    """per epoch and trial type, the measures of Figure 5 (dfs_ripcontent_vsctrlrats.m part 5; header, Goals and trial kinds)"""
    t = T[T.phase.notna()].merge(E[E.role.isin(roles)][["rat", "ses", "ep"]])
    f = (t.phase % 1).round(6)
    t["repeat"], t["err"] = t.phase > 1, (f > 0) & (f < 0.85)
    out, div = [], lambda a, b: a / b if b else np.nan
    for (r, s, e), d in t.groupby(["rat", "ses", "ep"]):
        for ty in ((0,) if r in CONTROL else (1, 2)):
            k = (d.type == ty) | (ty == 0)
            out.append(dict(rat=r, ses=s, ep=e, type=ty or 1, search=div((k & ~d["repeat"] & ~d.err).sum(), (k & ~d["repeat"]).sum()),
                            accuracy=div((k & d["repeat"] & ~d.err).sum(), (k & d["repeat"]).sum()),
                            redundant=div((k & ~d["repeat"] & d.err).sum(), (~d["repeat"] & d.err).sum()),
                            errors=div((k & d["repeat"] & d.err).sum(), (d["repeat"] & d.err).sum())))
    return pd.DataFrame(out)


def speed_quartiles(D, v, all_control=False):
    """fig3bc: NF trials above their 75th percentile of speed, delay trials below their 25th, control trials below the
    25th percentile of type 1 trials (dfs_rips_vsctrlrats.m part 8), or of all control trials"""
    D, out = D[D[v].notna()], []
    for r in RATS:
        d = D[D.rat == r]
        if r in CONTROL:
            out.append(d[d[v] < np.percentile(d[(d.type == 1) | all_control][v], 25)])
        else:
            a, b = d[d.type == 1], d[d.type == 2]
            out += [a[a[v] > np.percentile(a[v], 75)], b[b[v] < np.percentile(b[v], 25)]]
    return pd.concat(out)
