"""Reading OSF:6gnr5 and the authors' tables of the two earlier datasets, into memory only."""
import concurrent.futures as cf
import hashlib
import io
import time

import fsspec
import pandas as pd
import requests

DATASET = "osf:6gnr5/2025-07-23T09:27:25.108776"  # the project's last file change, as the registry pins it
NODE = "6gnr5"
API = "https://api.osf.io/v2"

# File, version and SHA-256 of the tables read (targets/osf.json; all files of the project are at version 1).
TABLES = {
    "behaviour": ("BEHAVIORAL MATLAB DATA/HNT_BEHAVIORAL_DATA.csv", 1,
                  "fa4550c15f4905b2f5337442c878dd05c79800447432203e317050e12a94db79"),
    "contingency": ("BEHAVIORAL MATLAB DATA/HNT_CONTINGENCY_DATA.csv", 1,
                    "06decb65a34cee2e503d1311b7adda546135e34d30c485b4d5adf5c48578916b"),
    "questionnaires": ("QUESTIONNAIRE DATABASE/TRICO_QUESTIONNAIRES_DATA.xlsx", 1,
                       "f8093e7b161878c7cd28dcd0f298c33a8d7901b5aa1be840f5c1a578630ff96d"),
}

# Tables of the earlier studies, as the paper's authors deposited them in OSF component ezbrh (claims file, `where`).
# Address, size and MD5 as the OSF API gives them.
PRIOR = {
    "pool": ("https://osf.io/download/ua5fv/", 13880577, "5d4fb48104eff143e9517649cce1a28d", r"\s+"),
    "gera": ("https://osf.io/download/2wcqh/", 570476, "c3bd4fd7af6cfc0c3e8823837eaf4c4e", ","),
}


def get_json(url):
    for attempt in range(6):
        r = requests.get(url, timeout=60)
        if r.ok:
            return r.json()
        time.sleep(2 ** attempt)
    r.raise_for_status()


def list_files(node=NODE):
    """Every file of the project's OSF Storage: {path: (size, version, sha256, download address)}."""
    out, todo = {}, [f"{API}/nodes/{node}/files/osfstorage/?page[size]=100"]
    while todo:
        page = get_json(todo.pop())
        for item in page["data"]:
            a = item["attributes"]
            if a["kind"] == "folder":
                todo.append(item["relationships"]["files"]["links"]["related"]["href"] + "?page[size]=100")
            else:
                out[a["materialized_path"].lstrip("/")] = (
                    a["size"], a["current_version"], a["extra"]["hashes"]["sha256"], item["links"]["download"])
        if page["links"].get("next"):
            todo.append(page["links"]["next"])
    return out


def read_bytes(url, size, digest, algorithm="sha256", version=1):
    """One file at a pinned version, checked against its hash."""
    fs = fsspec.filesystem("http")
    for attempt in range(6):
        try:
            with fs.open(f"{url}?version={version}", block_size=2**20, size=size) as f:
                data = f.read()
            assert hashlib.new(algorithm, data).hexdigest() == digest, "hash differs"
            return data
        except Exception as error:  # OSF answers some requests with a passing 5xx
            last = error
            time.sleep(2 ** attempt)
    raise last


def read_table(files, name, **kwargs):
    path, version, sha = TABLES[name]
    size, current, listed, url = files[path]
    assert (current, listed) == (version, sha), f"{path} has changed since it was pinned"
    data = io.BytesIO(read_bytes(url, size, sha, version=version))
    return pd.read_excel(data, **kwargs) if path.endswith("xlsx") else pd.read_csv(data, **kwargs)


def read_prior(name):
    url, size, md5, sep = PRIOR[name]
    data = read_bytes(url, size, md5, "md5")
    return pd.read_csv(io.BytesIO(data), sep=sep, na_values=["NA", "NaN"], low_memory=False)


def read_raw(files, wanted=".mat", workers=12):
    """The raw task files, one per participant and session, as {path: MATLAB `data` struct}."""
    from scipy.io import loadmat

    def one(path):
        size, version, sha, url = files[path]
        raw = read_bytes(url, size, sha, version=version)
        return path, loadmat(io.BytesIO(raw), squeeze_me=True, struct_as_record=False)
    with cf.ThreadPoolExecutor(workers) as pool:
        return dict(pool.map(one, [p for p in files if p.endswith(wanted)]))
