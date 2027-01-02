"""Loading OpenNeuro ds005114 (snapshot 1.0.0) for Cavanagh et al. (2019): tables, events, behavior, exclusions.

Where a choice comes from is said where it is made. "Claims X" is the shared method X of
claims/cavanagh-2019-joint.yaml, which cites the paper's Methods or its scripts; the same scripts are in the
snapshot's code/ folder (s1 = code/s1_DPX_Load_Data.m and so on).
"""
import io
import re
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
import scipy.io as sio

DATASET, VERSION = "ds005114", "1.0.0"
PAPER = "cavanagh-2019-joint"
_QUERY = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
          '{ filename size annexed directory id urls } } }' % (DATASET, VERSION))
_files = None


def files():
    """{path: file record} of the pinned snapshot, from OpenNeuro's GraphQL API."""
    global _files
    if _files is None:
        for attempt in range(6):
            try:
                r = requests.post("https://openneuro.org/crn/graphql", json={"query": _QUERY}, timeout=120)
                r.raise_for_status()
                listing = r.json()["data"]["snapshot"]["files"]
                break
            except Exception:
                if attempt == 5:
                    raise
                time.sleep(5 * (attempt + 1))
        _files = {f["filename"]: f for f in listing if not f["directory"]}
    return _files


def fetch(url, size=None):
    """The bytes at a pinned URL, in memory, with retries and a check of the length."""
    for attempt in range(6):
        try:
            r = requests.get(url, timeout=300)
            r.raise_for_status()
            if size is not None and len(r.content) != size:
                raise IOError(f"got {len(r.content)} of {size} bytes")
            return r.content
        except Exception:
            if attempt == 5:
                raise
            time.sleep(5 * (attempt + 1))


def read(path):
    f = files()[path]
    return fetch(f["urls"][0], f["size"])


def read_mat(path):
    return sio.loadmat(io.BytesIO(read(path)), squeeze_me=True, struct_as_record=False)


def seed(claim):
    """The protocol's seed of a claim."""
    return zlib.crc32(f"{PAPER}/{claim}".encode())


# --------------------------------------------------------------------------------------------- participants
NO_LOC, PRIOR_INJURY = [3004, 3056], [3024, 3053]  # Claims A (s2)


def participants():
    return pd.read_csv(io.BytesIO(read("participants.tsv")), sep="\t")


def tables():
    """One row per participant of code/BigAgg_4DPX.mat, the table the authors' scripts load (s1)."""
    m = read_mat("code/BigAgg_4DPX.mat")
    d, n, q, t = m["DEMO"], m["NP"], m["QUEX"], m["TBIfields"]
    b = pd.DataFrame({
        "id": d.ID[:, 0].astype(int), "ursi": d.URSI[:, 0].astype(int), "control": d.Group_CTL1[:, 0],
        "female": d.Sex_F1, "age": d.Age, "education": d.YrsEd,
        "TOPF": n.TOPF_Score, "WAIS Coding": n.Coding, "WAIS Span": n.SPAN.Tot,
        "HVLT-R Trials 1 to 3": np.mean([n.HVLT.T1, n.HVLT.T2, n.HVLT.T3], axis=0),
        "HVLT-R Delay Recall": n.HVLT.DelayRecall,
        "days": t.DaysSinceInjury, "GCS": t.Glasgow, "LOC_min": t.LOCtime[:, 0], "LOM": t.LOM[:, 0]})
    for s in (1, 2, 3):
        for name, a in {"BDI": q.BDI, "NSI": q.NSI.tot, "FrSBe": q.FRSBE.Tot_Now, "Rivermead": q.RPQ,
                        "NSI somatic": q.NSI.somatic, "NSI cognitive": q.NSI.cog,
                        "NSI affective": q.NSI.emo}.items():
            b[f"{name}_{s}"] = a[:, s - 1]
    b["mtbi"] = (b.id % 2 == 0).astype(int)  # s1: odd is control, even is mTBI
    return b


QUEX = ["BDI", "NSI", "FrSBe", "Rivermead", "NSI somatic", "NSI cognitive", "NSI affective"]


def exclude(b):
    """Claims A: the exclusions that hold for everything, and session 3 of 3034."""
    late = b.id[b.days > 14].tolist()
    k = b[~b.id.isin(NO_LOC + PRIOR_INJURY + late)].copy()
    k.loc[k.id == 3034, [f"{q}_3" for q in QUEX]] = np.nan
    return k, late


def long(k, name):
    """Rows per participant and session of a measure with columns name_1 to name_3."""
    return pd.concat([pd.DataFrame({"y": k[f"{name}_{s}"].values, "mtbi": k.mtbi.values, "session": s,
                                    "id": k.id.values}) for s in (1, 2, 3)], ignore_index=True)


# --------------------------------------------------------------------------------------------- events
BX = [50 + c for c in (7, 12, 19, 25, 31)]  # STEP1, and the codes the claims file gives
# The task program (stimuli/Support Files/DPX_TASK.m with stimuli/DPX_mTBIEEG.m) shows the X probe after the second
# B cue under item 13 ("B2X") and item 12 is "B1Y5", so these are the bX probes the participants saw (a variant)
BX_TASK = [50 + c for c in (7, 13, 19, 25, 31)]


def recordings():
    """One row per recording: participant_id, Original_ID, session and the file paths."""
    p = participants().set_index("participant_id")
    rows = []
    for f in sorted(files()):
        m = re.match(r"(sub-\d+)/ses-0(\d)/eeg/.*_events\.tsv$", f)
        if m:
            stem = f[:-len("events.tsv")]
            rows.append({"sub": m[1], "session": int(m[2]), "id": int(p.Original_ID[m[1]]), "stem": stem,
                         "MB": files()[stem + "eeg.fdt"]["size"] / 1e6, "fdt_id": files()[stem + "eeg.fdt"]["id"]})
    return pd.DataFrame(rows)


def load_events(recs):
    def one(stem):
        return pd.read_csv(io.BytesIO(read(stem + "events.tsv")), sep="\t")
    with ThreadPoolExecutor(12) as ex:
        return dict(zip(recs.stem, ex.map(one, recs.stem)))


def codes(events):
    """Trigger numbers of the stimulus markers ("S 37" is 37); -1 for a boundary, 0 for anything else."""
    v = events.value.astype(str)
    c = pd.to_numeric(v.str.extract(r"^S\s*(\d+)$")[0], errors="coerce").fillna(0).astype(int)
    c[v.str.contains("boundary")] = -1
    return c.values


def trials(events, bx=BX):
    """One row per cue: the cue, its response, the probe and its response, up to the next cue.

    Trigger codes from STEP1 (Claims header). RT is the response trigger minus the probe trigger.
    cue_ok: 1 correct (37), 0 incorrect (38), nan no marked response. probe_ok: 1 correct (41, 43), 0 incorrect
    (42, 44), nan no response.
    """
    c, t = codes(events), events.onset.values.astype(float)
    cues = np.flatnonzero((c >= 1) & (c <= 36))
    ends = np.r_[cues[1:], len(c)]
    rows = []
    for a, b in zip(cues, ends):
        r = {"onset": t[a], "B": c[a] > 6, "cue_ok": np.nan, "probe": "", "probe_ok": np.nan, "rt": np.nan}
        tp = None
        for j in range(a + 1, b):
            if c[j] in (37, 38) and np.isnan(r["cue_ok"]) and tp is None:
                r["cue_ok"] = float(c[j] == 37)
            elif 51 <= c[j] <= 86 and tp is None:
                tp = t[j]
                r["probe"] = "aX" if c[j] == 51 else "aY" if c[j] <= 56 else "bX" if c[j] in bx else "bY"
            elif c[j] in (41, 42, 43, 44) and tp is not None and np.isnan(r["probe_ok"]):
                r["probe_ok"] = float(c[j] in (41, 43))
                r["rt"] = 1000 * (t[j] - tp)
        rows.append(r)
    return pd.DataFrame(rows, columns=["onset", "B", "cue_ok", "probe", "probe_ok", "rt"])


PROBES = ["aX", "aY", "bX", "bY"]


def behavior(tr):
    """Claims B: accuracy and mean RT (ms) per probe type. Trials with a missed cue response or a missed probe
    response count in neither ("Get rid of missed trials", code/BEH_DPX.m, the script that scores behavior, which
    sets them to NaN). RT from correct trials only (Methods, DPX task; BEH_DPX.m). n_ is the number of scored
    probes."""
    out = {}
    tr = tr[tr.cue_ok.notna() & tr.probe_ok.notna()]
    for p in PROBES:
        x = tr[tr.probe == p]
        out[f"acc_{p}"] = x.probe_ok.mean()
        out[f"rt_{p}"] = x.rt[x.probe_ok == 1].mean()
        out[f"n_{p}"] = len(x)
    return out
