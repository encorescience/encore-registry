"""Loading and measures for Scala, Kobak et al. (2021) on DANDI:000008 and DANDI:000035.

Where each parameter comes from:

- Feature extraction is the paper's own code, read at run time from the mini-atlas repository
  at commit MINI_ATLAS (code/ephys_extractor.py, code/ephys_features.py, and the functions
  extract_spike_features and get_cell_features of code/preprocess-ephys-files.ipynb, cells 16
  and 20). The claims file names this code (ed4-example-cell). Only calls removed from current
  numpy, scipy and pandas are renamed (np.float to float, cumtrapz to cumulative_trapezoid,
  six.iteritems kept through the six package); nothing else is changed.
- The stimulus window 0.1 to 0.7 s and the 10 kHz filter are the code's defaults
  (preprocess-ephys-files.ipynb, cell 16; cell_features_nwb in cell 23 calls
  extract_spike_features without passing its computed filter, so 10 kHz is used).
- Sweeps are ordered by sweep number and the step current is read at sample 12000 of each
  stimulus series, as get_time_voltage_current_currindex0 (cell 3) does; the 0 pA sweep is the
  IZeroClampSeries, which has no stimulus series.
- The 17 features, the four log transforms, and the ephys representation (standardize, all PCs,
  scale by the s.d. of PC1) are from the claims file's opening comment (Methods, t-SNE
  visualization; code phenotype-tsne.ipynb).
- Layer boundaries 0.07, 0.29, 0.73 of normalized depth: Fig. 1b legend and
  data/m1_nissl_layer_boundaries.csv.
- The family of a t-type: the claims file's rule (opening comment and fig4c criterion): the
  first word of an inhibitory name, else the first two letters of the second, L6b t-types
  counted with CT, "L5 PT" with ET. The family vector of families.ipynb (cell 7) differs for the
  L6b and NP types (the notebook's FAM_CODE, a variant); the paper does not mention L6b.
"""
import io, json, re, sys, types, time, warnings, zlib
import numpy as np
import pandas as pd
import requests

DANDISETS = {"000008": "0.211014.0809", "000035": "0.211014.0808"}
MINI_ATLAS = "3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9"
RAW = f"https://raw.githubusercontent.com/berenslab/mini-atlas/{MINI_ATLAS}/"
API = "https://api.dandiarchive.org/api"

FEATURES_17 = ['AP threshold (mV)', 'AP amplitude (mV)', 'AP width (ms)', 'Afterhyperpolarization (mV)',
               'Upstroke-to-downstroke ratio', 'ISI adaptation index', 'Max number of APs', 'Rheobase (pA)',
               'Sag ratio', 'Latency (ms)', 'ISI coefficient of variation', 'AP coefficient of variation',
               'Input resistance (MOhm)', 'Membrane time constant (ms)', 'Resting membrane potential (mV)',
               'Rebound (mV)', 'AP amplitude adaptation index']
LOG_FEATURES = ['AP coefficient of variation', 'ISI coefficient of variation', 'ISI adaptation index',
                'Latency (ms)']
LAYER_BOUNDS = (0.07, 0.29, 0.73)


def seed(paper_claim):
    return zlib.crc32(paper_claim.encode())


def rng(claim, offset=0):
    return np.random.default_rng(seed(f"scala-2021/{claim}") + offset)


# ----------------------------------------------------------------------------- archive
def list_assets(ds):
    url = f"{API}/dandisets/{ds}/versions/{DANDISETS[ds]}/assets/?page_size=1000"
    out = []
    while url:
        r = requests.get(url, timeout=60).json()
        out += r["results"]
        url = r["next"]
    return pd.DataFrame(out)


def version_info(ds, version=None):
    return requests.get(f"{API}/dandisets/{ds}/versions/{version or DANDISETS[ds]}/info/", timeout=60).json()


def s3_url(asset_id):
    return requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True, timeout=60).url


def open_nwb(asset_id):
    import h5py, remfile, pynwb
    f = h5py.File(remfile.File(s3_url(asset_id)), "r")
    io_ = pynwb.NWBHDF5IO(file=f, load_namespaces=True)
    return io_.read(), io_, f


META_FIELDS = ['cell_id', 'slice_id', 'targeted_layer', 'inferred_layer', 'exon_reads', 'intron_reads',
               'intergenic_reads', 'sequencing_batch', 'number_of_genes_detected', 'RNA_family', 'RNA_type',
               'RNA_type_confidence', 'RNA_type_top3', 'ALM_VISp_top3', 'cortical_thickness_4x',
               'cortical_thickness_um']


def read_cell(nwb):
    """Metadata of one file, and its sweeps as (time, voltage matrix, current steps, index of 0 pA)."""
    m = nwb.lab_meta_data["DandiIcephysMetadata"]
    s = nwb.subject
    meta = {k: getattr(m, k, None) for k in META_FIELDS}
    meta.update({k: getattr(m, k) for k in m.fields})       # fields the two dandisets do not share
    meta["metadata_fields"] = list(m.fields)
    meta.update(subject_id=s.subject_id, age=s.age, genotype=s.genotype, sex=s.sex, cre=getattr(s, "cre", None),
                date_of_birth=str(s.date_of_birth), session_start=str(nwb.session_start_time),
                session_id=nwb.session_id, identifier=nwb.identifier)
    acq = sorted(nwb.acquisition.values(), key=lambda x: x.sweep_number)
    stim = {x.sweep_number: x for x in nwb.stimulus.values()}
    n = len(acq[0].data)
    rate = acq[0].rate
    V = np.zeros((n, len(acq)))
    cur, kinds, stim_info = [], [], []
    for j, a in enumerate(acq):
        V[:, j] = a.data[:]
        kinds.append(type(a).__name__)
        if a.sweep_number in stim:
            sd = stim[a.sweep_number].data[:] * stim[a.sweep_number].conversion
            cur.append(float(sd[12000]))
            nz = np.flatnonzero(sd != 0)
            stim_info.append((a.sweep_number, float(sd[12000]), int(nz[0]) if nz.size else -1,
                              int(nz[-1]) if nz.size else -1, float(stim[a.sweep_number].rate)))
        else:
            cur.append(0.0)
            stim_info.append((a.sweep_number, 0.0, -1, -1, np.nan))
    meta.update(n_sweeps=len(acq), rate=rate, samples=n, voltage_unit=acq[0].unit,
                current_unit=next(iter(stim.values())).unit if stim else None,
                starting_times=[float(a.starting_time) for a in acq][:3],
                sweep_kinds=sorted(set(kinds)), v_min=float(V.min()), v_max=float(V.max()))
    t = np.arange(n) / rate
    cur = np.array(cur)
    # for the clock check: the response to the first (most negative) step, in the step window and
    # in the 100 ms before it, each against the first 50 ms
    base = V[: int(0.05 * rate), 0].mean()
    meta.update(defl_step=float(V[int(0.2 * rate):int(0.7 * rate), 0].mean() - base),
                defl_pre=float(V[int(0.05 * rate):int(0.1 * rate), 0].mean() - base),
                defl_post=float(V[int(0.8 * rate):int(0.85 * rate), 0].mean() - base))
    return meta, t, V, cur, stim_info


# ----------------------------------------------------------------------------- the paper's code
_CODE = None


def paper_code():
    """The paper's extraction code at MINI_ATLAS, as a module (see module docstring)."""
    global _CODE
    if _CODE is not None:
        return _CODE
    import scipy.integrate
    if not hasattr(scipy.integrate, "cumtrapz"):
        scipy.integrate.cumtrapz = scipy.integrate.cumulative_trapezoid
    mods = {}
    for name in ["ephys_features", "ephys_extractor"]:
        src = requests.get(RAW + f"code/{name}.py", timeout=60).text
        src = re.sub(r"\bnp\.float\b", "float", src)
        mod = types.ModuleType(name)
        sys.modules[name] = mod
        exec(compile(src, name + ".py", "exec"), mod.__dict__)
        mods[name] = mod
    nb = requests.get(RAW + "code/preprocess-ephys-files.ipynb", timeout=60).json()
    src = "".join(nb["cells"][16]["source"]) + "\n\n" + "".join(nb["cells"][20]["source"])
    src = re.sub(r"\bnp\.float\(", "float(", src)
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from scipy import integrate
    from sklearn import linear_model
    mod = types.ModuleType("scala_extract")
    mod.__dict__.update(np=np, pd=pd, plt=plt, integrate=integrate, efex=mods["ephys_extractor"],
                        ft=mods["ephys_features"], ransac=linear_model.RANSACRegressor())
    exec(compile(src, "preprocess-ephys-files.ipynb", "exec"), mod.__dict__)
    _CODE = mod
    return mod


def cell_features(t, V, cur, ransac_seed=None):
    """The 29 features of one cell with the paper's code. Returns a dict, or None with the error."""
    import matplotlib.pyplot as plt
    code = paper_code()
    from sklearn import linear_model
    code.ransac = linear_model.RANSACRegressor(random_state=ransac_seed)
    i0 = int(np.flatnonzero(cur == 0)[0])
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        df, dfr = code.extract_spike_features(t, cur, V)
        cf = code.get_cell_features(df, dfr, t, cur, V, i0)
    plt.close("all")
    return cf.iloc[0].to_dict()


def rheobase_from_counts(current, spike_count, random_state, start=0.1, end=0.7):
    """The rheobase block of get_cell_features (preprocess-ephys-files.ipynb, cell 20),
    repeated on the per-sweep spike counts so that the RANSAC seed can be varied."""
    from sklearn import linear_model
    current = np.asarray(current, float)
    spike_count = np.asarray(spike_count, float)
    keep = current >= 0
    cur, cnt = current[keep], spike_count[keep]
    nz = np.nonzero(cnt)[0]
    if len(nz) == 0:
        return 0.0
    if len(nz) > 4:
        idx = nz[:5]
        counts = [list(cnt[idx]).count(x) for x in cnt[idx]]
        if np.max(counts) < 3:
            r = linear_model.RANSACRegressor(random_state=random_state)
            r.fit(cur[idx].reshape(-1, 1), cnt[idx].reshape(-1, 1) / (end - start))
            slope = r.estimator_.coef_[0][0]
            sub, first = cur[nz[0] - 1], cur[nz[0]]
            rb = -r.predict(np.array([0]).reshape(-1, 1))[0][0] / slope
            if rb < sub or rb > first:
                rb = first
            return float(rb)
    return float(cur[nz[0]])


def _one_file(args):
    """Fetch one file into memory (not to disk), read it, and extract its features."""
    import h5py, pynwb
    asset_id, path, ransac_seed = args
    out = dict(asset_id=asset_id, path=path, error=None)
    try:
        for attempt in range(3):
            try:
                b = requests.get(f"{API}/assets/{asset_id}/download/", timeout=300).content
                break
            except Exception:
                if attempt == 2:
                    raise
                time.sleep(5)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            f = h5py.File(io.BytesIO(b), "r")
            nwb = pynwb.NWBHDF5IO(file=f, load_namespaces=True).read()
            meta, t, V, cur, stim_info = read_cell(nwb)
        out.update(meta)
        out["currents"] = cur.tolist()
        out["stim_info"] = stim_info
        try:
            code = paper_code()
            from sklearn import linear_model
            import matplotlib.pyplot as plt
            code.ransac = linear_model.RANSACRegressor(random_state=ransac_seed)
            i0 = int(np.flatnonzero(cur == 0)[0])
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                df, dfr = code.extract_spike_features(t, cur, V)
                cf = code.get_cell_features(df, dfr, t, cur, V, i0)
            plt.close("all")
            out["features"] = cf.iloc[0].to_dict()
            out["spike_counts"] = dfr["spike_count"].astype(float).tolist()
        except Exception as e:
            out["error"] = f"extraction: {type(e).__name__}: {e}"
    except Exception as e:
        out["error"] = f"read: {type(e).__name__}: {e}"
    return out


def extract_dandiset(ds, ransac_seed, paths=None, processes=4):
    """Read every file of a dandiset (or the given paths) and extract the paper's features.
    Returns (meta, features) DataFrames indexed by the file's cell_id."""
    from multiprocessing import get_context
    import os
    dev = os.environ.get("SCALA_DEV_CACHE")  # development only: reuse an earlier extraction
    if dev and paths is None and os.path.exists(f"{dev}/meta_{ds}.pkl"):
        return pd.read_pickle(f"{dev}/meta_{ds}.pkl"), pd.read_pickle(f"{dev}/feats_{ds}.pkl")
    assets = list_assets(ds)
    if paths is not None:
        assets = assets[assets.path.isin(paths)]
    args = [(a, p, ransac_seed) for a, p in zip(assets.asset_id, assets.path)]
    with get_context("fork").Pool(processes) as pool:
        res = pool.map(_one_file, args, chunksize=1)
    meta = pd.DataFrame([{k: v for k, v in r.items() if k != "features"} for r in res])
    feats = pd.DataFrame([r.get("features", {}) for r in res], index=meta["cell_id"].values)
    meta = meta.set_index("cell_id", drop=False)
    return meta, feats


def _glmnet_shim(x, y, alpha, lambdau, family="gaussian", standardize=False, intr=False, standardize_resp=False):
    """Stand-in for glmnet_python's glmnet, which cannot be installed here (no build for current
    Python). With standardize=False and no intercept, glmnet's gaussian and mgaussian objectives,
    (1/2n)||Y - XB||^2 + lambda[(1 - alpha)/2 ||B||_F^2 + alpha sum_j ||B_j||_2], are those of
    scikit-learn's ElasticNet and MultiTaskElasticNet with alpha = lambda and l1_ratio = alpha."""
    from sklearn.linear_model import ElasticNet, MultiTaskElasticNet
    lam = float(np.atleast_1d(lambdau)[0])
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        if family == "mgaussian":
            m = MultiTaskElasticNet(alpha=lam, l1_ratio=alpha, fit_intercept=False, tol=1e-6, max_iter=10000).fit(x, y)
            return {"beta": [m.coef_[i][:, None] for i in range(m.coef_.shape[0])]}
        m = ElasticNet(alpha=lam, l1_ratio=alpha, fit_intercept=False, tol=1e-6, max_iter=10000).fit(x, np.ravel(y))
        return {"beta": m.coef_[:, None]}


def paper_module(name):
    """A module of the paper's code (code/<name>.py at MINI_ATLAS), executed as it is, except that
    sparseRRR's glmnet import is replaced by _glmnet_shim."""
    src = requests.get(RAW + f"code/{name}.py", timeout=60).text
    src = src.replace("import glmnet_python\n", "").replace("from glmnet import glmnet\n", "")
    mod = types.ModuleType(name)
    mod.glmnet = _glmnet_shim
    import matplotlib
    matplotlib.use("Agg")
    exec(compile(src, name + ".py", "exec"), mod.__dict__)
    return mod


# ----------------------------------------------------------------------------- the paper's tables
def mini_atlas_csv(name, **kw):
    return pd.read_csv(RAW + "data/" + name, **kw)


def code_outputs(notebook, cell):
    """The text outputs stored in cell `cell` (from 0) of the code's notebook code/<notebook> at
    MINI_ATLAS, as the paper's authors ran it; for reference only, never a measured value."""
    c = requests.get(RAW + "code/" + notebook, timeout=120).json()["cells"][cell]
    return " | ".join("".join(o.get("text", [])).strip().replace("\n", " | ")
                      for o in c.get("outputs", []) if o.get("text"))


def reference_10x():
    """The reduced 10x v2 reference (Yao et al. 2021) as the paper's code reads it
    (10X_cells_v2_AIBS.pickle), streamed from the zip of Zenodo record 5118962."""
    import pickle, zipfile, remfile
    z = zipfile.ZipFile(remfile.File("https://zenodo.org/records/5118962/files/reduced-allen-data.zip"))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return pickle.loads(z.read("10X_cells_v2_AIBS.pickle"))


def code_family(name):
    """Family of a t-type name by the claims file's rule: the first word for inhibitory types,
    else the first two letters of the second word, as families.ipynb (cell 7) computes it; the
    L6b types are CT, as the claims file says (the code sets the last five reference clusters to
    CT, which is not the same; see module docstring), and the files' "PT" is the paper's ET."""
    w = name.split()
    if w[0] == "L6b":
        return "CT"
    f = w[0] if w[0][1] not in "2456" else w[1][:2]
    return "ET" if f == "PT" else f


# ----------------------------------------------------------------------------- tables
def layer_of(depth_norm):
    b = LAYER_BOUNDS
    if not np.isfinite(depth_norm):
        return None
    return "1" if depth_norm < b[0] else "2/3" if depth_norm < b[1] else "5" if depth_norm < b[2] else "6"


def ephys_matrix(feat):
    """The 17 features with the four log transforms, rows with all 17 finite."""
    X = feat[FEATURES_17].astype(float).copy()
    for c in LOG_FEATURES:
        X[c] = np.log(X[c])
    X = X.replace([np.inf, -np.inf], np.nan).dropna()
    return X


def ephys_representation(X, n_pcs=None):
    """Standardize, all principal components (or the first n_pcs), scaled by the s.d. of PC1."""
    Z = (X.values - X.values.mean(0)) / X.values.std(0)
    U, s, Vt = np.linalg.svd(Z, full_matrices=False)
    P = U * s
    P = P / P[:, 0].std()
    if n_pcs:
        P = P[:, :n_pcs]
    return pd.DataFrame(P, index=X.index)


def knn_predict(P, labels, k=10):
    """Leave-one-out kNN majority label, as get_family_confusion (phenotype-tsne.ipynb): the
    cell itself left out (kneighbors() without a query), ties go to the first label in numpy's
    sort order."""
    from sklearn.neighbors import NearestNeighbors
    nn = NearestNeighbors(n_neighbors=k).fit(np.asarray(P))
    _, ind = nn.kneighbors()
    lab = np.asarray(labels, dtype=object)
    pred = []
    for row in ind:
        u, c = np.unique(lab[row].astype(str), return_counts=True)
        pred.append(u[np.argmax(c)])
    return np.array(pred, dtype=object)


def confusion(true, pred, rows, cols=None):
    cols = cols or rows
    M = pd.DataFrame(0.0, index=rows, columns=cols)
    for t_, p_ in zip(true, pred):
        if t_ in rows and p_ in cols:
            M.loc[t_, p_] += 1
    return M.div(M.sum(1).replace(0, np.nan), axis=0)
