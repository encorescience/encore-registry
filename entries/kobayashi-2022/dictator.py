"""Loading and behaviour for OpenNeuro ds004128 (Kobayashi, Kable, Hsu & Jenkins 2022).

Everything is streamed into memory. The dataset's files are opened at the address pinned to snapshot 1.0.0
(docs/archives/openneuro.md) and checked against the MD5 in their git-annex key. The OSF project the paper and the
dataset's README name (osf.io/qkrhm) holds the independent ratings, the post-scan ratings and the authors' own
normalised RSA maps; its files are read at version 1 and checked against their SHA-256.

Where the choices come from
- choice frequency, one choice per participant, recipient and payoff, the last one with a response: the paper's code,
  choicecorr_permutation.m, which writes each choice into a table with one cell for each of those and skips trials
  without a response. `per_trial=True` counts every trial instead.
- permutation test, 9,999 iterations, P = (count + 1) / 10,000: Methods, Behavioral Data Analysis, and the code.
- seeds: docs/protocol.md, zlib.crc32(b"<paper>/<claim>").
"""
import gzip
import hashlib
import io
import json
import re
import time
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor

import nibabel as nib
import numpy as np
import pandas as pd

DATASET, VERSION, PAPER = "ds004128", "1.0.0", "kobayashi-2022"
OSF_PROJECT = "qkrhm"
OSF_SHA256 = {  # version 1 of each
    "wc.txt": "9865c28ab8e2505c3495859eddcce3ead69bed1f44216e28eb04c9368c61165a",
    "targetratings_postscan.csv": "ad5440f6572ba436cafc250358b4b5fc76c0ec34e2c7f8c5a2632a30d9e040e0",
    "README.txt": "951518cade73422b87c4590c2beab456ab1964b9fc064fdf0aa939207d1b1508"}
SEED_STEPS = (0, 1000, 2000, 3000, 4000)
ADV, DIS, EQ = ["20-5", "15-9", "14-6"], ["5-20", "9-15", "6-14"], ["5-5", "15-15"]

# The line shown for each recipient. The paper gives two in full ("Occupation: Nurse", "Nationality: Japanese");
# the others are put together from the attributes and names of Methods, Recipient Identities (an assumption).
SHOWN = {
    "accountant": ("Occupation", "Accountant"), "surgeon": ("Occupation", "Surgeon"), "lawyer": ("Occupation", "Lawyer"),
    "nurse": ("Occupation", "Nurse"), "stay-at-homeparent": ("Occupation", "Stay-at-home parent"),
    "olympicathlete": ("Occupation", "Olympic athlete"), "farmer": ("Occupation", "Farmer"),
    "japanese": ("Nationality", "Japanese"), "irish": ("Nationality", "Irish"), "british": ("Nationality", "British"),
    "spanish": ("Nationality", "Spanish"), "greek": ("Nationality", "Greek"), "jewish": ("Ethnicity", "Jewish"),
    "arab": ("Ethnicity", "Arab"), "mentaldisability": ("Medical history", "Mental disability"),
    "elderly": ("Age demographic", "Elderly"), "drugaddiction": ("Psychiatric history", "Drug addiction"),
    "homeless": ("Housing status", "Homeless"), "welfarerecipient": ("Financial status", "Welfare recipient"),
    "prisoninmate": ("Legal status", "Prison inmate")}


def seed(claim, step=0):
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + step


def fetch(url, tries=5):
    """The bytes at an address, tried again after a dropped connection; a missing file is an error at once."""
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=180) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (403, 404) or k == tries - 1:
                raise
        except Exception:
            if k == tries - 1:
                raise
        time.sleep(3 * (k + 1))


# --- OpenNeuro ------------------------------------------------------------------------------------------------------

def snapshot():
    """{filename: {size, id, url}} of the pinned snapshot, and the tags of every published snapshot."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed directory id urls } }'
         ' dataset(id: "%s") { snapshots { tag } } }' % (DATASET, VERSION, DATASET))
    request = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                                     {"Content-Type": "application/json"})
    d = json.loads(fetch(request))["data"]
    files = {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0])
             for f in d["snapshot"]["files"] if not f["directory"]}
    return files, [s["tag"] for s in d["dataset"]["snapshots"]]


def read(files, name):
    """A file's bytes, checked against the checksum in its id (git-annex MD5, or git blob SHA-1)."""
    b, key = fetch(files[name]["url"]), files[name]["id"]
    m = re.match(r"MD5E-s\d+--([0-9a-f]{32})", key)
    found = hashlib.md5(b).hexdigest() if m else hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()
    if found != (m[1] if m else key):
        raise ValueError(f"{name}: checksum {found} is not that of the snapshot, {key}")
    return b


def http_status(url):
    """Status and S3 error code of an address, reading at most its first bytes."""
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"Range": "bytes=0-99"}), timeout=60) as r:
            return r.status, ""
    except urllib.error.HTTPError as e:
        found = re.search(r"<Code>(.*?)</Code>", e.read().decode("utf-8", "replace"))
        return e.code, found[1] if found else ""


def nifti(b):
    return nib.Nifti1Image.from_bytes(gzip.decompress(b))


def read_events(files, name):
    d = pd.read_csv(io.BytesIO(read(files, name)), sep="\t", keep_default_na=False)
    d["sub"], d["run"] = name.split("/")[0], int(re.search(r"run-(\d)", name)[1])
    d["rec"] = d.recipient.str.lower()
    return d


def load_events(files):
    names = sorted(n for n in files if n.endswith("_events.tsv"))
    with ThreadPoolExecutor(8) as pool:
        return pd.concat(pool.map(lambda n: read_events(files, n), names), ignore_index=True)


def trials(events):
    """One row per trial, from the recipient's presentation."""
    t = events[events.event_type == "Recipient"].copy()
    t["pay"] = t.selfpay.astype(str) + "-" + t.recipientpay.astype(str)
    return t


# --- OSF ------------------------------------------------------------------------------------------------------------

def osf_files():
    """{name: {url, sha256, size}} of the project's data folder, each at version 1."""
    top = json.loads(fetch(f"https://api.osf.io/v2/nodes/{OSF_PROJECT}/files/osfstorage/"))["data"]
    url = next(i for i in top if i["attributes"]["name"] == "data")["relationships"]["files"]["links"]["related"]["href"]
    url, found = url + "?page%5Bsize%5D=100", {}
    while url:
        page = json.loads(fetch(url))
        for i in page["data"]:
            a = i["attributes"]
            found[a["name"]] = dict(url=f"https://osf.io/download/{i['id']}/?version=1", size=a["size"],
                                    sha256=a["extra"]["hashes"]["sha256"])
        url = page["links"].get("next")
    return found


def read_osf(osf, name):
    b = fetch(osf[name]["url"])
    want = OSF_SHA256.get(name, osf[name]["sha256"])
    if hashlib.sha256(b).hexdigest() != want:
        raise ValueError(f"{name}: not the version 1 this entry was written on")
    return b


def ratings(osf):
    """wc.txt: w_behav, c_behav, the independent sample (Jenkins et al. 2018, study 1b); w_MRI, c_MRI, the scanned one."""
    d = pd.read_csv(io.BytesIO(read_osf(osf, "wc.txt")), sep=r"\s+")
    d.index = d.pop("Target").str.lower()
    return d


def post_scan(osf):
    """Ratings of each participant after the scan: two tables, participants by recipients."""
    d = pd.read_csv(io.BytesIO(read_osf(osf, "targetratings_postscan.csv")))
    d.index = "sub-" + d.pop("ID").str.strip()
    out = {}
    for k in ("warmth", "competence"):
        out[k] = d.filter(regex=f"^{k}_")
        out[k].columns = [c.split("_", 1)[1] for c in out[k].columns]
    return out


def osf_choices(osf):
    """The choice logs of the OSF project, one row per trial."""
    names = sorted(n for n in osf if n.startswith("choice_"))

    def one(n):
        d = pd.read_csv(io.BytesIO(read_osf(osf, n)), keep_default_na=False)
        m = re.match(r"choice_(sub-\w+)_run(\d)", n)
        return d.assign(sub=m[1], run=int(m[2]))
    with ThreadPoolExecutor(6) as pool:
        d = pd.concat(pool.map(one, names), ignore_index=True)
    d["rec"], d["button"] = d.Target.str.lower(), d.Choice
    d["selfpay"], d["recipientpay"] = d.You_payoff_L.astype(int), d.Other_payoff_L.astype(int)
    d["pay"] = d.selfpay.astype(str) + "-" + d.recipientpay.astype(str)
    return d


# --- choices --------------------------------------------------------------------------------------------------------

def answered(t, per_trial=False):
    """Trials with a response; one per participant, recipient and payoff (the last), as the paper's code keeps."""
    t = t[t.button.isin(["L", "R"])]
    return t if per_trial else t.drop_duplicates(["sub", "rec", "pay"], keep="last")


def frequency(t, pays, recipients, per_trial=False):
    """Per recipient, how often the varied (left) option was chosen; for two equal allocations, the larger payoff."""
    t = answered(t, per_trial)
    t = t[t.pay.isin(pays)]
    left = t.button == "L"
    hit = left.where(t.selfpay != t.recipientpay, left == (t.selfpay > 10))
    return hit.astype(float).groupby(t.rec).mean().reindex(recipients)


def permutation(y, w, c, s, n=9999):
    """r with warmth and competence, and each P: share of permuted values at or below (lo) and at or above (hi) the
    observed one, and two-tailed; the same permutations serve both correlations and their difference."""
    z = lambda x: (x - x.mean()) / x.std() / np.sqrt(len(x))
    y, w, c = z(np.asarray(y, float)), z(np.asarray(w, float)), z(np.asarray(c, float))
    rng = np.random.default_rng(s)
    yp = y[np.stack([rng.permutation(len(y)) for _ in range(n)])]
    out, null = {}, {}
    for k, obs, perm in (("w", y @ w, yp @ w), ("c", y @ c, yp @ c), ("d", y @ w - y @ c, yp @ w - yp @ c)):
        out[k] = obs
        out[k + "_lo"] = ((perm <= obs + 1e-12).sum() + 1) / (n + 1)
        out[k + "_hi"] = ((perm >= obs - 1e-12).sum() + 1) / (n + 1)
        out[k + "_2"] = ((np.abs(perm) >= abs(obs) - 1e-12).sum() + 1) / (n + 1)
        null[k] = perm
    return out, null
