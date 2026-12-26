"""Load SPARC:330 (Ussing chamber recordings of human colon) and measure the responses to distension.

Every file is one tissue: short circuit current (Isc, "Channel 1" to "Channel 7", uA per cm2), pump
pressure ("Channel 8", mmHg) and typed comments, every 0.1 s. Files are streamed from the public bucket
at the pinned version, reduced to 1 s means as they load, and never written to disk.

Where each parameter comes from:

- Event marks. The Legend sheet deposited with each recording defines them: the comment that starts a
  stimulus, "max" (the maximum of the response, "amplitude is calculated als delta of uA at application
  start to maximum"), "corr" or "korr" (a point as long before the onset as the maximum is after it, whose
  drift to the onset is subtracted from the amplitude), and "Integral end" (the "end of secretion
  response", with "?" when estimated).
- A1, A2 (claims file, open A): Isc at the maximum, or at the end of the 60 s application, minus Isc before
  the onset. "Before" is the mean of the last 10 s, the claims file's standard choice.
- A1 uses the depositors' "max" mark for the time of the maximum. `d_a1auto` finds the maximum without it.
- d_a1corr is A1 with the drift correction of the Legend. The paper does not mention it, so it is
  a variant.
- Standard choices that cannot matter much: 1 s bins; Isc at a mark is the mean of the 3 s around it; A2 is
  the mean of seconds 55 to 60; the automatic maximum is taken on a 5 s running mean, up to the marked end or
  600 s or the next stimulus or drug.
- Duration without the depositors' marks (`back0`, `back5`, `back10`): the time from the onset until the 10 s running mean
  of Isc, after its maximum in the first 600 s, is back at the value before the onset plus 0, 5 or 10% of the
  amplitude. The Methods speak of "basal Isc values" and give no threshold, so three are shown. It is infinite when Isc is not
  back before the next stimulus, drug or buffer change. No outcome rests on it.
- Conditions are read from the comments in order. A buffer change back to Krebs or a washout removes the drugs,
  but a tissue is only "naive" (drug-free, the control of open B) before its first drug or buffer change.
"""
import hashlib
import base64
import io
import json
import re
import warnings
from concurrent.futures import ProcessPoolExecutor
from urllib.parse import quote

import fsspec
import numpy as np
import pandas as pd
from python_calamine import CalamineWorkbook
from scipy import stats

BUCKET = "https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com/330/"
MANIFEST_VERSION = "NlNRAW7DItyZqiYVRtMUNlK9lCE_d4IR"  # version 1, doi:10.26275/pa9i-likc


def read(url):
    for attempt in range(4):
        try:
            with fsspec.open(url, block_size=2**20) as f:
                return f.read()
        except Exception:
            if attempt == 3:
                raise


def manifest():
    """The pinned version's files, path -> entry (size, s3VersionId, sha256)."""
    m = json.loads(read(f"{BUCKET}manifest.json?versionId={MANIFEST_VERSION}"))
    return {f["path"]: f for f in m["files"]}


def fetch(entry):
    """A file's bytes at its pinned version, checked against the manifest's SHA-256."""
    b = read(f"{BUCKET}{quote(entry['path'])}?versionId={entry['s3VersionId']}")
    if base64.b64encode(hashlib.sha256(b).digest()).decode() != entry["sha256"]:
        raise ValueError("checksum differs: " + entry["path"])
    return b


def sheet(entry, **kw):
    return pd.read_excel(io.BytesIO(fetch(entry)), engine="calamine", **kw)


def data_paths(files):
    """Recordings: files under primary/sub-* that are not legends ("Tabelle1" is a legend under another name)."""
    return [p for p in files if "/primary/sub-" in p and not re.search(r"legend|tabelle1", p, re.I)]


def load_recording(entry):
    """One recording, as 1 s means, with its comments placed by row (some files restart their clock)."""
    rows = CalamineWorkbook.from_filelike(io.BytesIO(fetch(entry))).get_sheet_by_index(0).to_python(
        skip_empty_area=False)
    # Header: the first of the leading rows that names channels.
    h = next(i for i, r in enumerate(rows[:12]) if any(re.fullmatch(r"Channel \d", str(c).strip()) for c in r))
    header = [str(c).strip() for c in rows[h]]
    chan = {int(c[-1]): j for j, c in enumerate(header) if re.fullmatch(r"Channel \d", c)}
    named_pressure = 8 in chan
    if not named_pressure:  # one file leaves the pressure column's header out: it is the third column
        chan[8] = 2
    ncol = max(chan.values()) + 1
    main = next(j for k, j in chan.items() if k != 8)
    num = (int, float)
    body = [r for r in rows if isinstance(r[0], num) and not isinstance(r[0], bool)]
    nonnumeric = len(rows) - len(body)
    units = [str(r[main]).strip() for r in rows if str(r[0]).strip() == "UnitName="]
    x = np.array([[v if isinstance(v, num) else np.nan for v in r[:ncol]] for r in body], float)
    comments = [(i, str(c).strip()) for i, r in enumerate(body) for c in r[ncol:]
                if isinstance(c, str) and c.strip()]
    step = np.diff(x[:, 0])
    breaks = np.where(np.abs(step - 0.1) > 0.02)[0] + 1
    n = len(x) // 10
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        sec = lambda j: np.nanmean(x[: n * 10, j].reshape(n, 10), axis=1).astype("f4")
        isc = {k: sec(j) for k, j in chan.items() if k != 8}
        pmax = np.nanmax(x[: n * 10, chan[8]].reshape(n, 10), axis=1).astype("f4")
    p = entry["path"].split("/")
    return dict(path=entry["path"], subject=p[2], sample=p[3], isc=isc, pressure=sec(chan[8]), pmax=pmax,
                comments=comments, breaks=[int(b) for b in breaks], step=float(np.median(step)), header=header,
                nonnumeric=nonnumeric, units=units, named_pressure=named_pressure, seconds=n,
                trace_hash=hashlib.md5(np.nan_to_num(x[:, main]).tobytes()).hexdigest())


def load_all(files, workers=4):
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(load_recording, [files[p] for p in data_paths(files)], chunksize=4))


# --- comments -> events -------------------------------------------------------------------------------

DRUGS = [("TTX", r"\bttx\b"), ("piroxicam", r"piroxicam"), ("neostigmine", r"neostigmin"),
         ("conotoxin", r"conotoxin"), ("tropisetron", r"tropisetron"), ("gadolinium", r"gadolinium"),
         ("atropine", r"atropin|\batr\b"), ("forskolin", r"forskolin"), ("cilansetron", r"cilansetron"),
         ("PGE2", r"pge2"), ("PGD2", r"\bpgd2?\b"), ("kainate", r"kainat"), ("ampa", r"\bampa\b"),
         ("cyclothiazide", r"cyclothiazid"), ("caraway", r"k.mmel|\bhk\b"), ("peppermint", r"pfefferminz|\bhl\b")]


def classify(text):
    """(kind, detail) of one comment, without its "#n" channel tag."""
    t = re.sub(r"\s+", " ", text.lower())
    if re.search(r"int(egral|\.)? ?(end|ende)\b|\bin end\b", t):
        return "end", {"estimated": "?" in t}
    if re.search(r"\b(corr|korr)\b", t):
        return "corr", {}
    if re.search(r"el\. ?stim", t):
        return "efs", {}
    if re.search(r"\bmaxc?\b|\bma$|\b[a-z]\d+ m$", t):
        return "max", {}
    if re.search(r"amilorid", t):
        return "amiloride", {}
    if "calibration" in t or "stalled" in t:
        return "note", {}
    if re.search(r"(buffer|buffe|krebs|chlorid|hepes)", t) and re.search(r"change|krebs|clamp", t):
        if re.search(r"bicarbon|bicabon", t):
            return "buffer", {"buffer": "Cl/HCO3-free"}
        if re.search(r"chlorid|\bcl\b", t):
            return "buffer", {"buffer": "Cl-free"}
        return "buffer", {"buffer": "Krebs"}
    if re.search(r"wash ?out", t):
        return "washout", {}
    for name, rx in DRUGS:
        if re.search(rx, t):
            dose = re.search(r"(\d+)\s*(nm|µm|mm)\b", t)
            return "drug", {"drug": name, "dose": dose.group(0).replace(" ", "") if dose else ""}
    if "filt" in t:  # no comment of version 1 names a filter; kept apart from a new mount
        return "filter", {}
    if re.search(r"mount|insert|remov", t):
        return "mount", {}
    m = re.search(r"(-?\d+(?:[.,]\d+)?) ?mm?hg", t)
    if m:
        side = "serosal" if re.search(r"\bser", t) else "mucosal" if re.search(r"\bmuc", t) else ""
        mode = ("pulse" if "puls" in t else "fast" if "fast" in t or "5000" in t else
                "slow" if "slow" in t or re.search(r"\b(500|250)\b", t) else "standard")
        # codes run into the pressure in one comment ("n320mmHg" is n3, 20 mmHg)
        run_in = re.search(r"\b[a-z](\d)(\d\d)mmhg", t)
        return "pressure", {"mmHg": float(run_in.group(2) if run_in else m.group(1).replace(",", ".")), "side": side, "mode": mode}
    return "other", {}


def parse(rec):
    """The comments of one recording as (row, channel, kind, detail, text), in order."""
    out = []
    for row, text in rec["comments"]:
        parts = re.findall(r"#\s*([\d*])\s*([^#]*)", text) or [("*", text)]
        for ch, t in parts:
            kind, detail = classify(t)
            out.append((row, ch, kind, detail, t.strip()))
    return out


def _running(x, w=5):
    return pd.Series(x).rolling(w, center=True, min_periods=1).mean().to_numpy()


def _back(isc, t0, stop, base):
    """Seconds from the onset until Isc is back at base plus 0, 5 and 10% of the amplitude; no comment is used but the next event's."""
    w = _running(isc[int(t0):int(stop)], 10)
    if len(w) < 60 or not np.isfinite(w).any() or not np.nanmax(w[:600]) > base:
        return [np.nan] * 3
    j = int(np.nanargmax(w[:600]))
    out = []
    for f in (0, 0.05, 0.1):
        below = np.where(w[j:] <= base + f * (w[j] - base))[0]
        out.append(float(j + below[0]) if len(below) else np.inf)
    return out


def responses(rec):
    """One row per stimulus (pressure, EFS or PGE2) with its condition and its response."""
    ev = parse(rec)
    segments = np.concatenate([[0], rec["breaks"], [10**9]])
    rows, active, buffer, naive, tissue, used = [], [], "Krebs", True, 0, False
    history = []
    turned = max([row for row, _, _, _, text in ev if "turned tissue" in text.lower()], default=-1)
    for i, (row, ch, kind, det, text) in enumerate(ev):
        if kind == "mount" and len(rec["isc"]) == 1:  # with two channels, the same tissue moved to another chamber
            if used:
                tissue, used = tissue + 1, False
            active, buffer, naive, history = [], "Krebs", True, []
        stimulus = kind in ("pressure", "efs") or (kind == "drug" and det["drug"] == "PGE2")
        if stimulus and not (rows and rows[-1]["t0"] == row / 10):  # one stimulus has its comment twice
            used = True
            channel = int(ch) if ch.isdigit() and int(ch) in rec["isc"] else next(iter(rec["isc"]))
            isc = rec["isc"][channel]
            t0 = row / 10
            seg_end = segments[np.searchsorted(segments, row, side="right")] / 10
            nxt = next((e for e in ev[i + 1:] if e[0] > row and e[2] in ("pressure", "efs", "drug", "buffer",
                                                                         "washout", "mount")), None)
            stop = min(nxt[0] / 10 if nxt else 1e9, seg_end, len(isc))
            later = [e for e in ev[i + 1:] if e[0] / 10 < stop or (e[2] == "end" and e[0] / 10 <= stop)]
            mx = next((e for e in later if e[2] == "max"), None)
            en = next((e for e in later if e[2] == "end"), None)
            prev = ev[i - 1] if i else None
            co = prev if prev and prev[2] == "corr" and prev[0] / 10 > 0 else None
            at = lambda t, a=1.5, b=1.5: (np.nanmean(isc[max(0, int(round(t - a))):int(round(t + b))])
                                          if t + b <= len(isc) and t - a >= 0 else np.nan)
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                base = np.nanmean(isc[max(0, int(t0) - 10):max(1, int(t0))])
                t_max = mx[0] / 10 if mx else np.nan
                t_end = en[0] / 10 if en else np.nan
                peak = at(t_max) if mx else np.nan
                a2 = np.nanmean(isc[int(t0) + 55:int(t0) + 60]) if stop >= t0 + 60 else np.nan
                lim = int(min(stop, t_end if en else t0 + 600))
                w = _running(isc[int(t0):lim]) if lim > t0 + 5 else np.array([np.nan])
                j = int(np.nanargmax(w)) if np.isfinite(w).any() else 0
                drift = base - at(co[0] / 10, 5, 5) if co else np.nan
                p = rec["pressure"][int(t0) + 5:int(t0) + 55]
                p0 = np.nanmedian(rec["pressure"][max(0, int(t0) - 30):max(1, int(t0) - 3)])
                over = rec["pressure"][int(t0):int(t0) + 120] - p0
                # first rise: Isc leaves the baseline by 3 SD of the 10 s before (5 s mean), a stated assumption
                sd = np.nanstd(isc[max(0, int(t0) - 10):max(1, int(t0))])
                up = np.where(w > base + max(3 * sd, 0.3))[0]
                back = _back(isc, t0, stop, base)
            marks = [e[1] for e in (mx, en, co) if e]
            rows.append(dict(
                subject=rec["subject"], sample=rec["sample"], tissue=f"{rec['sample']}/{tissue}", channel=channel,
                order=len(rows), kind="PGE2" if kind == "drug" else kind, text=text, t0=t0,
                mmHg=det.get("mmHg", np.nan), side=det.get("side", ""), mode=det.get("mode", ""), buffer=buffer,
                drugs="+".join(sorted(set(active))), naive=naive, history=">".join(history),
                t_peak=t_max - t0, t_peak_auto=float(j), duration=t_end - t0, estimated_end=bool(en and en[3]["estimated"]),
                rise=float(up[0]) if len(up) else np.nan, base=base, d_a1=peak - base, d_a2=a2 - base,
                d_a1auto=w[j] - base, d_a1corr=peak - base - drift, corr_lead=t0 - co[0] / 10 if co else np.nan,
                p_level=np.nanmedian(p) - p0 if len(p) else np.nan, p_seconds=float((over > 5).sum()),
                back0=back[0], back5=back[1], back10=back[2],
                marks_elsewhere=sum(c not in (ch, "*") for c in marks), turned_later=row < turned, has_max=mx is not None, has_end=en is not None))
        if kind == "drug":
            label = det["drug"] + ("" if det["drug"] not in ("neostigmine", "conotoxin") else ":" + det["dose"])
            active, naive = active + [label], False
            history = history + [label]
        elif kind == "buffer":
            if not (det["buffer"] == "Krebs" and buffer == "Krebs" and naive):
                naive = False
                history = history + [det["buffer"]]
            buffer, active = det["buffer"], []
        elif kind == "washout":
            active, history = [], history + ["washout"]
    return rows


def region(location):
    s = str(location).strip().lower()
    if s.startswith("colon asc"):
        return "ascending"
    if s.startswith("colon trans"):
        return "transverse"
    if s.startswith("colon desc"):
        return "descending"
    return "sigma" if s == "sigma" else "rectum" if s in ("rektum", "rectum") else "unknown"


def table(recs, samples):
    df = pd.DataFrame([r for rec in recs for r in responses(rec)])
    loc = samples.set_index("sample id")["sample anatomical location"].map(region)
    df["region"] = df["sample"].map(loc)
    # Viability (Methods: "Only tissues exhibiting an EFS-induced increase in Isc"): the first drug-free EFS. Its
    # amplitude is at the depositors' "max" mark; where the mark is missing, Isc must leave the baseline (`rise`).
    # Three tissues were mounted the wrong way round and turned after it, so their response has its sign reversed.
    efs = df[(df.kind == "efs") & df.naive].copy()
    efs["amp"] = np.where(efs.has_max, efs.d_a1 * np.where(efs.turned_later, -1, 1),
                          np.where(efs.rise.notna(), efs.d_a1auto, 0.0))
    efs = efs.sort_values("has_max", ascending=False, kind="stable").drop_duplicates("tissue").set_index("tissue")
    df["efs"] = df["tissue"].map(efs.amp)
    df["viable"] = df["efs"] > 0
    df["region4"] = df["region"].replace({"sigma": "sigma/rectum", "rectum": "sigma/rectum"})
    return df


# --- which distensions are compared ---------------------------------------------------------------------
# Letters are the claims file's open details. B: which distension stands for a tissue. C: how a drug and its
# control are paired. Results rest on tissues whose first treatment is the one named (`history`).

AMPLITUDES = {"A1": "d_a1", "A2": "d_a2", "A1 drift-corrected": "d_a1corr", "A1 without marks": "d_a1auto"}


def per_tissue(d, column, how="B1"):
    """Open B: a tissue's first distension with a value (B1), the mean of its distensions (B2), or all (B3)."""
    d = d.dropna(subset=[column])
    if how == "B3":
        return d
    if how == "B1":
        return d.drop_duplicates("tissue")
    return d.groupby("tissue", sort=False).agg(
        {column: "mean", "region": "first", "region4": "first", "subject": "first"}).reset_index()


def same_tissue(d, column, history, control="last"):
    """Open C1: each tissue's first distension in `history` and its drug-free control (the last one before)."""
    d = d.dropna(subset=[column])
    treated = d[d.history == history].drop_duplicates("tissue").set_index("tissue")
    drug_free = d[d.naive].groupby("tissue")[column].agg(control)
    both = treated.index.intersection(drug_free.index)
    return pd.DataFrame({"control": drug_free[both], "treated": treated.loc[both, column],
                         "subject": treated.loc[both, "subject"], "region4": treated.loc[both, "region4"]})


def other_tissue(d, column, history):
    """Open C2: the control is the mean first drug-free response of the patient's other tissues."""
    d = d.dropna(subset=[column])
    treated = d[d.history == history].drop_duplicates("tissue")
    first = d[d.naive].drop_duplicates("tissue")
    rows = {}
    for r in treated.itertuples():
        c = first[(first.subject == r.subject) & (first.tissue != r.tissue)][column]
        if len(c):
            rows[r.tissue] = dict(control=c.mean(), treated=getattr(r, column), subject=r.subject, region4=r.region4)
    return pd.DataFrame.from_dict(rows, orient="index", columns=["control", "treated", "subject", "region4"])


def three_conditions(d, column, first, second, pairing="C1", control="last"):
    """Control, first treatment, and second treatment, for the tissues that have all three."""
    x = same_tissue(d, column, first, control) if pairing == "C1" else other_tissue(d, column, first)
    z = d[d.history == second].dropna(subset=[column]).drop_duplicates("tissue").set_index("tissue")[column]
    both = x.index.intersection(z.index)
    return x.loc[both].assign(second=z[both])
