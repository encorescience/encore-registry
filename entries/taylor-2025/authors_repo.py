"""The authors' repository of Taylor et al. (2025), read at the commit the claims file cites.

https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa, commit cb102ba93b93bb3aa8ae1e5c411bbb7ff503814a (the paper's link). The
server refused every request (HTTP 403) in the first two author runs of this attempt, answered in the third, and refused
again when the entry was executed for the third round of verification, so it is asked several times, and `load` returns None when it refuses: the sections that need it then say that they were not run.
The archive of the commit is one file of 49 MB; it is read in memory.

What is used, and for what:
- Arial-Lgt.ttf, the stimulus font: the planned distances and the letter sizes are calculated from it (M of the claims file);
- stim_sim/ot_geom and stim_sim/jacc_geom, the geometric variants the authors calculated from that font at 75 pixels with
  their own optimiser (G); stim_sim/frequency and stim_sim/phonology, the control RDMs (Supplement D);
  stim_sim/ANNs, the layer RDMs of the six networks (Supplement G);
- as checks only, never for an outcome: rdm_data (their neural RDMs), noise_ceiling, stim_sim/preregistered,
  stim_sim/complexity and preprocessing_metadata.csv.
"""
import io
import time
import zipfile

import numpy as np
import pandas as pd
import requests

COMMIT = "cb102ba93b93bb3aa8ae1e5c411bbb7ff503814a"
URL = f"https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa/archive/{COMMIT}.zip"
LETTERS = list("abcdefghijklmnopqrstuvwxyzäöüß")
PAIRS = [(i, j) for i in range(30) for j in range(i)]
NETWORKS = [f"{a}_{t}" for a in ("resnet50", "cornet-z") for t in ("letters", "imagenet", "imagenet_letters")]


class Repo:
    def __init__(self, data):
        self.zip = zipfile.ZipFile(io.BytesIO(data))
        self.names = {n.split("/", 1)[1]: n for n in self.zip.namelist() if "/" in n}

    def read(self, path):
        return self.zip.read(self.names[path])

    def table(self, path):
        return pd.read_csv(io.BytesIO(self.read(path)))

    def pairs(self, path, table=None):
        """The last column of a table of letter pairs, in the order of PAIRS (the row letter first, as in the files)."""
        d = self.table(path) if table is None else table
        at = {(a, b): v for a, b, v in zip(d.char1, d.char2, d.iloc[:, -1])}
        return np.array([at[LETTERS[i], LETTERS[j]] for i, j in PAIRS], float)

    def geometry(self):
        """The eight variants of each distance and Gromov-Wasserstein distance, with the names of letter_models.VARIANTS."""
        out = {}
        for m, folder, stem in (("W", "ot_geom", "ot"), ("J", "jacc_geom", "jacc")):
            for v in ("-", "R", "S", "T", "RS", "RT", "ST", "RST"):
                f = f"{stem}_T{int('T' in v)}_S{int('S' in v)}_R{int('R' in v)}_Flr0_Fud0.csv"
                out[f"{m} {v}"] = self.pairs(f"stim_sim/{folder}/{f}")
        out["G-W"] = self.pairs("stim_sim/ot_geom/ot_pgw.csv")
        return pd.DataFrame(out)

    def networks(self):
        """{network: {layer: 435 correlation distances}}, layers in order; the files hold correlations."""
        res = [f"layer{a}.{b}" for a, n in enumerate((3, 4, 6, 3), 1) for b in range(n)]
        return {n: {l: 1 - self.pairs(f"stim_sim/ANNs/{n}/{l}.csv") for l in (res if n.startswith("resnet") else ["V1", "V2", "V4", "IT"])}
                for n in NETWORKS}

    def neural(self, folder, subs):
        """Their neural RDMs of one window, participants x 435, unranked, as labelled in the files."""
        return np.array([self.pairs(f"rdm_data/{folder}/sub-{s:02d}.csv") for s in subs])


def load(tries=4, wait=30):
    """The repository at COMMIT, or None when the server refuses every try."""
    for k in range(tries):
        try:
            r = requests.get(URL, timeout=300)
            if r.ok and r.content[:2] == b"PK":
                return Repo(r.content)
            why = f"HTTP {r.status_code}"
        except requests.RequestException as e:
            why = type(e).__name__
        print(f"the authors' repository answered {why} (try {k + 1} of {tries})")
        if k + 1 < tries:
            time.sleep(wait)
    return None
