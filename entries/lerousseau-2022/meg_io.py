"""Stream and preprocess the MEG of OPENNEURO:ds003922, snapshot 1.0.1, without writing files to disk.

Every recording is read from the address the snapshot gives (an S3 object version), in pieces, and is
reduced as it arrives. Steps and where they come from ("Methods" is the paper's):

* Maxwell filter (SSS), then ICA for blinks and heartbeat, then 1 to 40 Hz, then 250 Hz
  (Methods, MEG data preprocessing). Here the data are brought to 250 Hz first, with an
  anti-alias filter that is flat to 45 Hz, and the other steps follow. All but the ICA fit are
  linear, so the order changes the result only within the filters' ripple.
* SSS with MNE's maxwell_filter in place of MaxFilter, with the dataset's own fine calibration
  and cross-talk files. Noisy sensors are found with MNE's find_bad_channels_maxwell, because
  the files mark none. Origin 0, 0, 40 mm in head coordinates is MaxFilter's default. Head
  positions are not aligned between blocks, as the paper mentions no alignment.
* ICA. The number and choice of components are not in the paper. A standard automatic choice is
  used: components for 99% of the variance, fitted outside stretches that exceed the paper's
  peak-to-peak limits, and the components that correlate with the heartbeat and with blinks (MNE's
  default thresholds), at most two of each. The labels of the auxiliary channels do not match what
  they hold: the channel named EOG063 carries the heartbeat and EOG062 follows the frontal sensors,
  while ECG064 is the clearest heartbeat in nobody. The channels are used for what they hold
  (ROLE). Blinks are also sought with the frontal magnetometers MEG0121 and MEG1411, in everyone.
  The two participants without these channels get a heartbeat signal built from the magnetometers.
* Epochs, peak-to-peak limits and the mapping to 102 virtual magnetometers: Methods, MEG data
  processing and evoked activity, paragraph 1.
"""
import io
import json
import os
import re
import struct
import tempfile
import warnings
import zlib
from concurrent.futures import ThreadPoolExecutor

import mne
import numpy as np
import pandas as pd
import requests
from mne._fiff.meas_info import read_meas_info
from mne._fiff.open import fiff_open
from scipy.signal import firwin, upfirdn

from mcd import CODE_SEQ, FIRST

mne.set_log_level("ERROR")
DATASET, TAG = "ds003922", "1.0.1"
SF = 250.0
DEC = 4
# Epoch kept in memory, in samples of 4 ms from the trigger: -200 ms to 1920 ms. It holds both
# readings of the epoch's zero (the trigger, and the first sound or flash 58 to 118 ms later).
PRE, POST = 50, 480
SEED = zlib.crc32(b"lerousseau-2022/epochs-kept")
_session = requests.Session()
_session.mount("https://", requests.adapters.HTTPAdapter(pool_connections=32, pool_maxsize=32,
                                                         max_retries=5))


ROLE = {"EOG062": "eog", "EOG063": "ecg"}   # what the channels hold, whatever their type says


def list_files(tag=TAG):
    q = ('{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed id urls}}}'
         % (DATASET, tag))
    r = _session.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}


def get_bytes(f, a=None, z=None):
    h = {} if a is None else {"Range": f"bytes={a}-{z - 1}"}
    for k in range(5):
        try:
            r = _session.get(f["urls"][0], headers=h, timeout=120)
            r.raise_for_status()
            if a is None or len(r.content) == z - a:
                return r.content
        except requests.RequestException:
            if k == 4:
                raise
    raise IOError("short read: " + f["filename"])


def read_table(f, sep="\t"):
    return pd.read_csv(io.BytesIO(get_bytes(f)), sep=sep, encoding="utf-8-sig")


def _memfile(data, suffix):
    """A path to an in-memory file, for the two MNE readers that take only paths with a suffix.
    The bytes stay in memory; the path is a symbolic link to them."""
    fd = os.memfd_create("x" + suffix)
    os.write(fd, data)
    link = os.path.join(tempfile.mkdtemp(), "x" + suffix)
    os.symlink(f"/proc/self/fd/{fd}", link)
    return link, fd


def _pieces(f, size=8 << 20, threads=8):
    """Yield the file's bytes in order, a few ranges ahead of the reader."""
    n = f["size"]
    starts = list(range(0, n, size))
    with ThreadPoolExecutor(threads) as ex:
        todo = []
        it = iter(starts)
        for s in it:
            todo.append(ex.submit(get_bytes, f, s, min(n, s + size)))
            if len(todo) >= threads:
                yield todo.pop(0).result()
        for t in todo:
            yield t.result()


def _info(head):
    """MNE info from the bytes before the first data buffer."""
    head = bytearray(head)
    pos = 0
    while pos < len(head):
        kind, _, size, nxt = struct.unpack(">iiii", head[pos:pos + 16])
        if kind == 101:  # directory pointer: none, so that MNE scans the tags
            head[pos + 16:pos + 20] = struct.pack(">i", -1)
        pos = nxt if nxt > 0 else pos + 16 + size
    head += struct.pack(">iiii", 108, 0, 0, -1)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        # mne.io.read_info takes only paths; these are the two functions it calls
        fid, tree, _ = fiff_open(io.BytesIO(bytes(head)), preload=True)
        return read_meas_info(fid, tree)[0]


def stream_raw(f):
    """Read one recording. Returns a 250 Hz RawArray of the 306 MEG channels, the
    photodiode (MISC005) at 1 kHz, and a dict of the EOG and ECG channels at 50 Hz, if there are any."""
    h = firwin(161, 90.0, fs=1000.0).astype(np.float32)  # flat to 45 Hz, above 70 dB down from 125 Hz
    half = len(h) // 2
    buf, pos, info, out, auxs = bytearray(), 0, None, [], []
    pend, npend, carry = [], 0, None

    def flush(last=False):
        nonlocal carry, pend, npend
        if not npend:
            return
        x = np.concatenate(pend, axis=1)
        pend, npend = [], 0
        x = np.concatenate([carry, x], axis=1)
        if last:
            x = np.concatenate([x, np.repeat(x[:, -1:], half, 1)], axis=1)
        nout = (x.shape[1] - 2 * half - 1) // DEC + 1
        y = upfirdn(h, x, 1, DEC, axis=1)  # output k sits at input DEC * k
        k0 = 2 * half // DEC               # first output that uses a full window
        out.append(y[:, k0:k0 + nout].astype(np.float32))
        carry = x[:, nout * DEC:]

    for p in _pieces(f):
        buf += p
        while len(buf) - pos >= 16:
            kind, typ, size, nxt = struct.unpack(">iiii", buf[pos:pos + 16])
            if len(buf) - pos < 16 + size:
                break
            if kind == 300:
                if info is None:
                    info = _info(buf[:pos])
                    meg = mne.pick_types(info, meg=True)
                    cal = np.array([c["cal"] * c["range"] for c in info["chs"]], np.float64)
                    bio = [i for i, c in enumerate(info["ch_names"]) if c in ROLE or c == "ECG064"]
                    auxi = [info["ch_names"].index("MISC005")] + bio
                dt = {3: ">i4", 4: ">f4", 2: ">i2", 16: ">i2"}[typ]
                a = np.frombuffer(bytes(buf[pos + 16:pos + 16 + size]), dt).reshape(-1, len(cal)).T
                x = (a[meg] * cal[meg, None]).astype(np.float32)
                auxs.append((a[auxi] * cal[auxi, None]).astype(np.float32))
                if carry is None:
                    carry = np.repeat(x[:, :1], half, 1)
                pend.append(x)
                npend += x.shape[1]
                if npend >= 40000:
                    flush()
            pos += 16 + size
            if nxt > 0 and info is None and nxt != pos:
                raise IOError("unexpected tag order in " + f["filename"])
        if info is not None:
            del buf[:pos]
            pos = 0
    flush(last=True)
    auxs = np.concatenate(auxs, 1)
    low = firwin(201, 20.0, fs=1000.0)
    extra = {(ROLE.get(info["ch_names"][c], "misc"), info["ch_names"][c]): np.convolve(auxs[1 + i], low, "same")[::DEC * 5]
             for i, c in enumerate(bio)}
    inf = mne.pick_info(info, meg)
    with inf._unlock():
        inf["sfreq"] = SF
        inf["lowpass"] = 90.0
        inf["projs"] = []
    return mne.io.RawArray(np.concatenate(out, 1).astype(np.float64), inf), auxs[0], extra


def maxfilter(raw, cal, ctc, chunks=40):
    """SSS of one block. Returns the data, the info after SSS and the sensors left out as noisy or flat.

    Without movement correction or a temporal window, SSS is one matrix per block. It is computed
    once, by filtering an identity recording, and applied to the data; this equals MNE's output on
    the data to rounding (`check_sss`, whose value for each participant's first block the notebook prints).
    Noisy sensors are searched in 40 stretches of 5 s spread evenly over the block, MNE's own stretch length."""
    kw = dict(origin=(0.0, 0.0, 0.04), coord_frame="head", calibration=cal, cross_talk=ctc,
              bad_condition="ignore")  # one block exceeds MNE's limit of 1000 slightly (1174)
    x, n = raw.get_data(), int(5 * SF)
    st = np.linspace(0, x.shape[1] - n, min(chunks, x.shape[1] // n)).astype(int)
    part = mne.io.RawArray(np.concatenate([x[:, i:i + n] for i in st], 1), raw.info.copy())
    noisy, flat = mne.preprocessing.find_bad_channels_maxwell(part, h_freq=None, **kw)
    bads = sorted(set(noisy) | set(flat))
    info = raw.info.copy()
    info["bads"] = bads
    p = mne.preprocessing.maxwell_filter(mne.io.RawArray(np.eye(306), info), **kw)
    return p.get_data() @ x, p.info, bads


def check_sss(raw, x, bads, cal, ctc):
    """Largest difference between x (the first return of `maxfilter`) and maxwell_filter on the first 20 s,
    relative to the largest value, over magnetometers and over gradiometers (their units differ)."""
    kw = dict(origin=(0.0, 0.0, 0.04), coord_frame="head", calibration=cal, cross_talk=ctc, bad_condition="ignore")
    r = raw.copy().crop(0, 20)
    r.info["bads"] = list(bads)
    d = mne.preprocessing.maxwell_filter(r, **kw).get_data()
    e = np.abs(x[:, :d.shape[1]] - d)
    return [float(e[k].max() / np.abs(d[k]).max()) for k in (mne.pick_types(raw.info, meg="mag"), mne.pick_types(raw.info, meg="grad"))]


def to_virtual_mags(info):
    """Matrix of EvokedArray.as_type("mag"): 306 sensors to 102 virtual magnetometers."""
    e = mne.EvokedArray(np.eye(306), info).as_type("mag", mode="accurate")
    return e.data.astype(np.float32), e.info


def mcd_runs(files, sub, skip=()):
    r = sorted(k for k in files if re.match(rf"{sub}/.*task-mcd_run-\d+_meg\.fif$", k))
    return [k for k in r if k not in skip]


def flashes(diode, samples):
    """Times (ms from the trigger) at which the photodiode leaves its resting level in each trial."""
    out = []
    for i in samples:
        d = diode[max(i, 0):i + 1100]
        d = np.abs(d - np.median(d))
        up = np.flatnonzero((d[1:] > 0.5) & (d[:-1] <= 0.5)) + 1 if d.max() > 0.5 else np.array([], int)
        out.append([int(u) for j, u in enumerate(up) if j == 0 or u - up[j - 1] > 20])
    return out


def rhythm(v, fs):
    """Is a channel a heartbeat? Largest autocorrelation of its 8 to 16 Hz envelope between 0.6 and 1.3 s."""
    e = np.abs(mne.filter.filter_data(np.asarray(v, float), fs, 8.0, 16.0))
    e = np.convolve(e, np.ones(5) / 5, "same")
    e -= e.mean()
    a = np.correlate(e, e, "full")[len(e) - 1:]
    i = int(0.6 * fs)
    w = a[i:int(1.3 * fs) + 1] / a[0]
    return float(w.max()), (i + int(w.argmax())) / fs


def load_subject(sub, files, skip=(), blas=1):
    """All blocks of one participant. Returns a dict: meta has one row per trial with the peak-to-peak
    range of its epoch, -200 to 1800 ms about the first sound or flash (ptp_mag, ptp_grad; Methods, MEG data
    processing, "around the first event") and about the trigger (ptp_mag_trigger, ptp_grad_trigger); X is float16 (trial, 102 virtual magnetometers, time), in fT; low is
    the same without the 1 Hz high-pass, in 125 bins of 16 ms from -200 ms about the first event,
    less the mean before it, in units of 10 fT (slow drifts exceed half precision in fT)."""
    from threadpoolctl import threadpool_limits
    with threadpool_limits(blas), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        pre = f"{sub}/ses-01/meg/{sub}_ses-01_"
        cal, fd1 = _memfile(get_bytes(files[pre + "acq-calibration_meg.dat"]), ".dat")
        ctc, fd2 = _memfile(get_bytes(files[pre + "acq-crosstalk_meg.fif"]), ".fif")
        meta, eps, fit, log, flash, lows, bio = [], [], [], [], [], [], []
        for k in mcd_runs(files, sub, skip):
            raw, diode, ext = stream_raw(files[k])
            n = len(diode)
            x, info, bads = maxfilter(raw, cal, ctc)
            if not log:
                sss = check_sss(raw, x, bads, cal, ctc)
            ranks = int(info["proc_history"][0]["max_info"]["sss_info"]["nfree"])
            slow = mne.filter.filter_data(x, SF, None, 40.0).astype(np.float32)
            x = mne.filter.filter_data(x, SF, 1.0, 40.0).astype(np.float32)
            del raw
            ev = read_table(files[k.replace("_meg.fif", "_events.tsv")])
            s1 = ev["sample"].values
            s = np.round(s1 / DEC).astype(int)
            ok = (s - PRE >= 0) & (s + POST < x.shape[1])
            run = int(re.search(r"run-(\d+)", k).group(1))
            gr, mg = mne.pick_types(info, meg="grad"), mne.pick_types(info, meg="mag")
            up = np.empty((306, 1), np.float32)
            up[gr], up[mg] = 1e12, 1e14
            m = pd.DataFrame(dict(sub=sub, run=run, trial=np.arange(len(ev)), code=ev.value.values))[ok]
            # half precision (relative error 5e-4) in units of 10 fT and 10 fT/cm
            eps.append(np.stack([(x[:, i - PRE:i + POST + 1] * up).astype(np.float16) for i in s[ok]]))
            meta.append(m)
            fit.append(x[:, ::5].copy())
            w = fit[-1].shape[1]         # same length as the MEG, to within one sample
            bio.append({q: np.pad(v, (0, 1), mode="edge")[:w] for q, v in ext.items()})
            # variant without the 1 Hz high-pass: single trials in 16 ms means, -200 to 1800 ms about the
            # first sound or flash, less their mean from -200 to -8 ms (the sensors' offsets are large)
            sl = []
            for c, i in zip(m.code.values, s[ok]):
                j = i - PRE + int(round(FIRST[CODE_SEQ[c % 10]] / DEC))
                e = slow[:, j:j + 500]
                e = e - e[:, :48].mean(1, keepdims=True)
                sl.append(((e * up).reshape(306, 125, 4).mean(-1)).astype(np.float16))
            lows.append(np.stack(sl))
            del slow
            flash.append(dict(run=run, code=m.code.values, onsets=flashes(diode, s1[ok])))
            log.append(dict(sub=sub, run=run, file=k, seconds=n / 1000, events=len(ev), cut=int((~ok).sum()),
                            bads=" ".join(bads), rank=ranks))
        os.close(fd1), os.close(fd2)
        meta = pd.concat(meta, ignore_index=True)
        # ICA on all blocks together
        inf = info.copy()
        with inf._unlock():
            inf["sfreq"] = SF / 5
        cont = mne.io.RawArray(np.concatenate(fit, 1).astype(np.float64), inf)
        del fit
        kinds = sorted(set.intersection(*[set(b) for b in bio]))   # channels every block has
        if kinds:
            e = np.stack([np.concatenate([b[q] - b[q].mean() for b in bio]) for q in kinds])
            cont.add_channels([mne.io.RawArray(e, mne.create_info([q[1] for q in kinds], SF / 5, [q[0] for q in kinds]))],
                              force_update_info=True)
        has = {q[0] for q in kinds}
        ica = mne.preprocessing.ICA(n_components=0.99, method="picard", random_state=SEED, max_iter=500)
        ica.fit(cont, decim=2, reject=dict(mag=2e-11, grad=9e-9), tstep=2.0)
        ecg, es = ica.find_bads_ecg(cont, method="correlation")
        eog, bs = ica.find_bads_eog(cont, ch_name=[q[1] for q in kinds if q[0] == "eog"] + ["MEG0121", "MEG1411"], l_freq=1, h_freq=10)
        ica.exclude = list(dict.fromkeys(list(ecg[:2]) + list(eog[:2])))
        # cleaning as one matrix: apply the ICA to an identity recording, less its offset
        z = mne.EvokedArray(np.zeros((306, 1)), info)
        e = mne.EvokedArray(np.eye(306), info)
        off = ica.apply(z.copy()).data
        C = (ica.apply(e.copy()).data - off).astype(np.float32)
        # what is left: largest correlation of a magnetometer with each channel, before and after
        left = {}
        if kinds:
            a = mne.filter.filter_data(cont.get_data(), SF / 5, 1.0, 16.0)
            z_ = lambda y: (y - y.mean(1, keepdims=True)) / y.std(1, keepdims=True)
            b, mag = z_(a[306:]), mne.pick_types(info, meg="mag")
            for w, y in (("before", a[:306]), ("after", C @ a[:306])):
                r = np.abs(z_(y[mag]) @ b.T / b.shape[1]).max(0)
                left[w] = {q[1]: round(float(v), 2) for q, v in zip(kinds, r)}
            left["sensor"] = {q[1]: info["ch_names"][mag[int(np.abs(z_(a[:306][mag]) @ b[i] / b.shape[1]).argmax())]]
                              for i, q in enumerate(kinds)}
            left["rhythm"] = {q[1]: round(float(np.median([rhythm(x[q], SF / 5)[0] for x in bio])), 2) for q in kinds}
        V, vinfo = to_virtual_mags(info)
        out, p2p = [], []
        first = iter([int(round(FIRST[CODE_SEQ[c % 10]] / DEC)) for c in meta.code.values])
        while eps:
            b = eps.pop(0)
            o = np.empty((len(b), 102, b.shape[2]), np.float16)
            for i, t in enumerate(b):
                c = C @ (t.astype(np.float32) / up)
                # window of the paper's epoch, -200 to 1800 ms, about the first event and about the trigger
                j = next(first)
                r, q = np.ptp(c[:, j:j + PRE + 451], axis=1), np.ptp(c[:, :PRE + 451], axis=1)
                p2p.append((r[gr].max(), r[mg].max(), q[gr].max(), q[mg].max()))
                o[i] = (V @ c) * 1e15
            out.append(o)
        for a, b in zip(("ptp_grad", "ptp_mag", "ptp_grad_trigger", "ptp_mag_trigger"), np.array(p2p).T):
            meta[a] = b
        low = np.concatenate([np.stack([((V @ (C @ (t.astype(np.float32) / up))) * 1e14).astype(np.float16)
                                        for t in b]) for b in lows])
        for l in log:
            l.update(sources=" ".join(q[1] for q in kinds if q[0] != "misc") or "none", left=left, ica_n=int(ica.n_components_), ecg=str([int(i) for i in ecg[:2]]), eog=str([int(i) for i in eog[:2]]))
        maps = ica.get_components()[:, ica.exclude]
    return dict(meta=meta, X=np.concatenate(out), log=log, flash=flash, low=low, info=vinfo, maps=maps, minfo=info,
                sss=sss, scores=dict(ecg=es, eog=bs, blink_channels=[q[1] for q in kinds if q[0] == "eog"] + ["MEG0121", "MEG1411"]),
                exclude=dict(heartbeat=[int(i) for i in ecg[:2]], blink=[int(i) for i in eog[:2]]))


def _work(sub, files, skip):
    import resource
    r = load_subject(sub, files, skip)
    r["peak_gb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6
    return r


def load_all(subs, files, skip=(), workers=2, report=print):
    """load_subject for every participant, two at a time, each in a new process (about 20 minutes).
    The processes are started new and not forked, because a fork of the notebook's kernel, which has several
    threads, can copy a held lock and wait for ever. A process that dies raises an error."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    out = {}
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn"), max_tasks_per_child=1) as pool:
        todo = [pool.submit(_work, s, files, skip) for s in subs]
        while todo:
            r = todo.pop(0).result()     # the future is dropped, so that its data are not kept twice
            s = r["log"][0]["sub"]
            out[s] = r
            report(s, r["X"].shape, f"peak {r['peak_gb']:.1f} GB")
    return out
