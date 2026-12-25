"""Loading of the fly mushroom body recordings of Zenodo doi:10.5281/zenodo.8166598, in memory.

The two files are read from Zenodo and unpacked in memory: `fly_dataset_main.zip`, which is a gzipped tar
and not a zip file, and `fly_supplementary_datasets.tar.gz`, a tar of seven gzipped tars. Every recording
has dF/F per cell and frame in one table per trial, a table of the trials (odor, stimulus latency and
duration, `extratime`, `offset`, seconds per frame `fp`), and a table of p-values per trial and cell.

Calls and sizes ("reading"):
- "criterion": the window is the 2.5 s from odor onset, the background all frames before the onset frame,
  and a response is a window mean above the background mean plus 2.33 SDs (Methods, Analysis of imaging
  data; claim fly-fig1cd-fractions). The size is the window mean of dF/F.
- "code window": the same rule in the window of the authors' code (getCampDataTrialStats): it starts at
  stimulus latency + offset, 0.5 s after onset, and ends stimulus duration + extratime + offset later,
  with the frames before it as background. The table's columns give these, the deposit's README explains them.
  The code (campbell_data_analysis.R:85 and 86): st <- (stimlat+offset)/fp and fin <- st + (stimdur+extratime+offset)/fp,
  both then rounded up.
- "code": the calls of the authors' code (getCampDataSigList): deposited p-value at most 0.01, the window
  above, and a size raised to the threshold where a significant response lies below it (adjustCampNegValues).
  The code (campbell_data_analysis.R:943 and 985): res <- ifelse(vec <= alpha,1,0), and
  if ((sig.cells[x]==1) & (datavec[[1]][x] < datavec[[4]][x]) ) tmp <- datavec[[4]][x].
"""
from __future__ import annotations

import hashlib
import io
import tarfile

import numpy as np
import pandas as pd

import stoch
from web import get

RECORD = "https://zenodo.org/api/records/8166598/files/{}/content"
FILES = {"fly_dataset_main.zip": "ba709dc3129dea4a22e33bef5c9616ce",
         "fly_supplementary_datasets.tar.gz": "e86ac811a54fcd0bd57f7dc2a93317a2"}      # md5
READINGS = ("criterion", "code window", "code")


def fetch(name: str) -> tarfile.TarFile:
    r = get(RECORD.format(name))
    if hashlib.md5(r.content).hexdigest() != FILES[name]:
        raise ValueError(f"{name} is not the file this entry was written for")
    return tarfile.open(fileobj=io.BytesIO(r.content), mode="r:*")


def _recording(tar: tarfile.TarFile) -> dict:
    texts = {m.name.rsplit("/", 1)[-1]: tar.extractfile(m).read() for m in tar if m.isfile() and m.name.endswith(".csv")}
    table = lambda name, **k: pd.read_csv(io.BytesIO(texts[name]), **k)
    head = table("tseries_head.csv")
    p = table("tseries_sigpvals.csv").to_numpy(float)
    data = [table(f"tseries_data{i + 1}.csv", header=None).to_numpy(float) for i in range(len(head))]
    rows = [len(d) for d in data]
    usual = max(set(rows), key=rows.count)                 # trials with another number of cells are left out (the code)
    keep = [i for i, n in enumerate(rows) if n == usual]
    return dict(head=head.iloc[keep].reset_index(drop=True), p=p[keep], data=[data[i] for i in keep],
                dropped=[(i + 1, rows[i]) for i in range(len(rows)) if i not in keep])


def load() -> dict:
    """All eight recordings, by the names the paper's Data Availability statement and Table D use."""
    out = {"main": _recording(fetch("fly_dataset_main.zip"))}
    outer = fetch("fly_supplementary_datasets.tar.gz")
    for m in outer:
        if m.isfile():
            name = m.name.rsplit("/", 1)[-1].removesuffix(".tar.gz")[4:]           # fly_110109_1, fly.110107_1
            inner = tarfile.open(fileobj=io.BytesIO(outer.extractfile(m).read()), mode="r:*")
            out[name] = _recording(inner)
    return out


def measures(rec, reading="criterion", z=stoch.Z01, alpha=0.01, subtract=False):
    """Calls, sizes, background means and trial odors. Cells x trials. subtract: the size is the window mean minus the
    threshold, as the paper's code has it for the mouse and not for the fly (figb-mouse-more-variable-than-fly)."""
    head, n = rec["head"], min(min(len(d) for d in rec["data"]), rec["p"].shape[1])
    sig, size, base, window = [], [], [], []
    for i, d in enumerate(rec["data"]):
        h = head.iloc[i]
        start = (h.stimlat + (0 if reading == "criterion" else h.offset)) / h.fp
        end = start + (2.5 if reading == "criterion" else h.stimdur + h.extratime + h.offset) / h.fp
        a, b = int(np.ceil(start)), int(np.ceil(end))                   # frames counted from 1, both included
        back = d[:n, :a - 1]
        mean, limit = back.mean(1), back.mean(1) + z * back.std(1, ddof=1)
        value = d[:n, a - 1:b].mean(1)
        call = value > limit if reading != "code" else rec["p"][i, :n] <= alpha
        if reading == "code":
            value = np.where(call & (value < limit), limit, value)
        if subtract:
            value = value - limit
        sig.append(call); size.append(value); base.append(mean); window.append((a, b))
    return dict(sig=np.array(sig).T, size=np.array(size).T, base=np.array(base).T, window=window,
                odor=head["odor"].to_numpy()[:len(sig)])


def responses(rec, reading="criterion", drop=(), **k) -> stoch.Responses:
    m = measures(rec, reading, **k)
    names = [o for o in pd.unique(m["odor"]) if o not in drop]
    keep = np.isin(m["odor"], names)
    index = {o: i for i, o in enumerate(names)}
    return stoch.Responses(m["sig"][:, keep], m["size"][:, keep], np.array([index[o] for o in m["odor"][keep]]), names)


# --- olfactory receptor neurons -------------------------------------------------------------------

DOOR = "https://zenodo.org/api/records/375618/files/Dahaniel/DoOR.data-v2.0.1.zip/content"   # doi:10.5281/zenodo.375618
CAS = {"2-heptanone": "110-43-0", "diethyl-succinate": "123-25-1", "ethyl-lactate": "97-64-3", "ethyloctanoate": "106-32-1",
       "methyloctanoate": "111-11-5", "pentyl-acetate": "628-63-7", "6-methyl-5-hepten-2-one": "110-93-0",
       "alpha-humulene": "6753-98-6", "a-humulene": "6753-98-6", "benzaldehyde": "100-52-7", "hexanal": "66-25-1", "pentanal": "110-62-3"}


def hallem() -> pd.DataFrame:
    """Responses of the receptors of Hallem & Carlson (2006), odor (CAS number) x receptor, as the DoOR
    database keeps them for this study (column Hallem.2006.EN of each receptor's table)."""
    import zipfile
    r = get(DOOR)
    columns = {}
    with zipfile.ZipFile(io.BytesIO(r.content)) as z:
        for name in z.namelist():
            if "data" in name.split("/")[:-1] and name.endswith(".csv"):
                first = z.open(name).readline().decode()
                if "Hallem.2006.EN" in first and "CAS" in first:
                    t = pd.read_csv(z.open(name), sep=";")
                    if "Hallem.2006.EN" in t:
                        columns[name.rsplit("/", 1)[-1][:-4]] = t.drop_duplicates("CAS").set_index("CAS")["Hallem.2006.EN"]
    return pd.DataFrame(columns).dropna(how="all")


def receptor_correlation(table: pd.DataFrame) -> pd.DataFrame:
    """Pearson correlation of odors across receptors, after the scaling of the paper's code: each receptor's
    lowest response is subtracted and its mean set to 100 (campbell_data_analysis.R, "0-mean hallem data
    set", normalizeMat). The row of spontaneous rates (SFR) is left out."""
    x = table.drop(index="SFR")
    x = x - x.min()
    return (x / x.mean() * 100).T.corr()
