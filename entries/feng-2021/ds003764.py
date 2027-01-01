"""Streaming access to OpenNeuro ds003764, version 1.0.5 (doi:10.18112/openneuro.ds003764.v1.0.5).

The archive's API lists this snapshot wrongly (many directories return the files of another one), so the
snapshot's files are taken from its git tag instead. The tag's tree holds the small files, and for every large
file a link that names its size and MD5. The S3 object version with that size and MD5 is then read by its
versionId, never by the unversioned key, and the MD5 of what was read is checked. Everything stays in memory.

Outside resources, pinned by MD5 below: the AAL2 atlas (the paper's ROI atlas, "Rolls et al., 2015", Methods,
Univariate activation analysis, last paragraph) and the MNI152NLin2009cAsym template of TemplateFlow with its
tissue priors (a standard choice for the normalization; the paper used the MNI template of SPM12)."""
import collections, gzip, hashlib, io, re, tarfile, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
import nibabel as nib
import numpy as np
import pandas as pd

DATASET, VERSION = "ds003764", "1.0.5"
TAG = f"https://codeload.github.com/OpenNeuroDatasets/{DATASET}/tar.gz/refs/tags/{VERSION}"
BUCKET = "https://s3.amazonaws.com/openneuro.org"
AAL2 = ("https://www.gin.cnrs.fr/wp-content/uploads/aal2_for_SPM12.tar.gz", "0a913bcc934dfa2d571b3f27e6bbf48d")
TEMPLATE = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-02_"
TEMPLATE_MD5 = {"T1w": "fd572b03d10cc9ead895bcc0a183542a",
                "label-GM_probseg": "9e38c9dbb352625abc89e23449114705",
                "label-WM_probseg": "c4124028b3829bd059722b7aa02c02d2",
                "label-CSF_probseg": "7a36780a3efdb8f73fcb3c96ee101f9c",
                "desc-brain_mask": "8c65c6e5da2c361baa571cb39431f34c"}
SUBJECTS = [f"sub-{i:02d}" for i in range(1, 61)]

def fetch(url, md5=None, tries=5):
    """The bytes at url, with a check of their MD5."""
    for k in range(tries):
        try:
            b = urllib.request.urlopen(url, timeout=90).read()
            if md5 and hashlib.md5(b).hexdigest() != md5: raise IOError(f"MD5 differs: {url}")
            return b
        except Exception as e:
            error = e; time.sleep(3*(k+1))
    raise error

class Snapshot:
    """The files of the pinned snapshot. `large`: path -> (S3 versionId, md5, size); `small`: path -> bytes."""
    def __init__(self):
        self.large, self.small, keys = {}, {}, {}
        with tarfile.open(fileobj=io.BytesIO(fetch(TAG))) as t:
            for m in t.getmembers():
                p = m.name.partition("/")[2]
                if m.issym(): keys[p] = re.match(r"MD5E-s(\d+)--([0-9a-f]{32})", m.linkname.split("/")[-1]).groups()
                elif m.isfile(): self.small[p] = t.extractfile(m).read()
        ns = "{http://s3.amazonaws.com/doc/2006-03-01/}"; seen = collections.defaultdict(list); mark = ""; self.n_versions = 0
        while True:
            r = ET.fromstring(fetch(f"{BUCKET}?versions&prefix={DATASET}/{mark}"))
            for v in r.findall(ns+"Version"):
                g = lambda k: v.find(ns+k).text
                seen[g("Key").partition("/")[2]].append((g("VersionId"), g("ETag").strip('"'), int(g("Size")))); self.n_versions += 1
            if r.find(ns+"IsTruncated").text != "true": break
            q = urllib.parse.quote; mark = f"&key-marker={q(r.find(ns+'NextKeyMarker').text)}&version-id-marker={q(r.find(ns+'NextVersionIdMarker').text)}"
        for p, (size, md5) in keys.items():
            hit = [v for v in seen[p] if v[1] == md5 and v[2] == int(size)]
            if not hit: raise IOError(f"no S3 version of {p} has the snapshot's MD5")
            self.large[p] = hit[0]
    def url(self, path): return f"{BUCKET}/{DATASET}/{urllib.parse.quote(path)}?versionId={self.large[path][0]}"
    def read(self, path): return self.small[path] if path in self.small else fetch(self.url(path), self.large[path][1])
    def links(self, subject):
        """(url, md5) of a subject's six BOLD runs, in block order, and T1."""
        f = [f"{subject}/ses-01/func/{subject}_ses-01_task-categorization_run-0{r}_bold.nii" for r in range(1, 7)]
        return [(self.url(p), self.large[p][1]) for p in f+[f"{subject}/ses-01/anat/{subject}_ses-01_T1w.nii"]]
    def excel(self, path): return pd.read_excel(io.BytesIO(self.read(path)))
    def brain_map(self, name):
        """A deposited statistic map (derivatives/Brain_maps): data with NaN as 0, affine, header description."""
        i = nib.Nifti1Image.from_bytes(self.read(f"derivatives/Brain_maps/{name}.nii"))
        return np.nan_to_num(np.asarray(i.dataobj, dtype=float)), i.affine, i.header["descrip"].item().decode()

def events(snap):
    """One row per sound trial, from the 360 *_events.tsv files: sub, block, group (0 II, 1 RB), item (sound 1 to
    40), category, onset and feedback onset (s), resp (0 none), acc, rt (ms)."""
    rows = []
    for s in SUBJECTS:
        for r in range(1, 7):
            e = pd.read_csv(io.BytesIO(snap.small[f"{s}/ses-01/func/{s}_ses-01_task-categorization_run-0{r}_events.tsv"]), sep="\t")
            a = e[e.trial_type == "sound"].reset_index(drop=True); f = e[e.trial_type == "feedback"].reset_index(drop=True)
            if len(a) != len(f) or (a.item != f.item).any(): raise ValueError(f"{s} run {r}: sounds and feedback do not pair")
            rows.append(pd.DataFrame(dict(sub=s, block=r, group=(a.structure == "rb").astype(int), item=a.item, category=a.category, onset=a.onset,
                feedback=f.onset, resp=a["stim.RESP"].astype(int), acc=a["stim.ACC"].astype(int), rt=a["stim.RT"]*1000)))
    return pd.concat(rows, ignore_index=True)

def sounds(snap):
    """Modulation frequencies of the 40 sounds of each structure from codes/generate_sounds (item order), as the
    authors' generator computes them: temporal = 4 (10/4)^x Hz, spectral = 0.25 (1.33/0.25)^y cyc/oct, with x and y
    the coordinates on the normalized 0 to 1 space. Returns {0: II, 1: RB} tables."""
    o = {}
    for g, n in enumerate(("ii", "rb")):
        a = np.array([l.split() for l in snap.read(f"codes/generate_sounds/stim_{n}_forty.txt").decode().splitlines() if l.strip()], float)
        o[g] = pd.DataFrame(dict(category=a[:, 0].astype(int), x=a[:, 1], y=a[:, 2], temporal=4*(10/4)**a[:, 1], spectral=.25*(1.33/.25)**a[:, 2]), index=range(1, 41))
    return o

def aal2():
    """AAL2 label volume, affine and {number: name}."""
    t = tarfile.open(fileobj=io.BytesIO(fetch(*AAL2))); i = nib.Nifti1Image.from_bytes(gzip.decompress(t.extractfile("aal/aal2.nii.gz").read()))
    return np.asarray(i.dataobj).astype(np.int16), i.affine, {int(l.split()[0]): l.split()[1] for l in t.extractfile("aal/aal2.nii.txt").read().decode().splitlines() if l.strip()}

def template_image(kind): return nib.Nifti1Image.from_bytes(gzip.decompress(fetch(f"{TEMPLATE}{kind}.nii.gz", TEMPLATE_MD5[kind])))
