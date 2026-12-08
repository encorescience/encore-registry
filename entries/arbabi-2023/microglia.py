"""Loading and measures for Arbabi et al. (2023), microglial contamination in Patch-seq data.

The electrophysiology is streamed from DANDI. The paper's per-cell contamination scores, the
Allen metadata sheets and the donor histology it used are read from its code repository at a
pinned commit, and the Scala et al. data from the mini-atlas repository at a pinned commit.
Where a parameter comes from is said where it is set:

- the claims file (claims/arbabi-2023.yaml), whose criteria cite the paper or its code;
- the paper (doi:10.1016/j.isci.2023.107329), cited by section;
- the paper's code (github.com/keon-arbabi/patch-seq-microglia at bb5c0e2), cited by file;
- an assumption, said to be one, with the reason;
- a standard choice, for a detail that cannot change a result.
"""

import io
import logging
import warnings
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd
import requests

DANDI_API = "https://api.dandiarchive.org/api"
# The datasets. The paper cites DANDI:000209 for its human traces (STAR Methods, Electrophysiology
# analyses), but the paper's 278 human cells are in DANDI:000023 (see the notebooks).
MOUSE = ("000020", "0.210913.1639")        # Gouwens et al. 2020, mouse visual cortex
HUMAN_CITED = ("000209", "0.230522.1918")  # the dandiset the paper cites for human traces
HUMAN = ("000023", "0.210914.1900")        # Berg et al. 2021, human cortex, June 2020 release

CODE_COMMIT = "bb5c0e206c6f01a0a5639fa3ef843641ecf4cb7e"
CODE = f"https://raw.githubusercontent.com/keon-arbabi/patch-seq-microglia/{CODE_COMMIT}/"
MINI_ATLAS_COMMIT = "3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9"
MINI_ATLAS = f"https://raw.githubusercontent.com/berenslab/mini-atlas/{MINI_ATLAS_COMMIT}/data/"

HUMAN_TTYPES = {  # 2-variable-analysis.Rmd, the five Berg t-types and their short names
    "Exc L2 LAMP5 LTK": "LTK", "Exc L2-4 LINC00507 GLP2R": "GLP2R",
    "Exc L2-3 LINC00507 FREM3": "FREM3", "Exc L3-4 RORB CARM1P1": "CARM1P1",
    "Exc L3-5 RORB COL22A1": "COL22A1"}


# --- archive -----------------------------------------------------------------------------------

def list_assets(dandiset):
    """Every asset of a pinned dandiset version: path, session and subject ids, size and S3 URL."""
    did, version = dandiset
    url = f"{DANDI_API}/dandisets/{did}/versions/{version}/assets/?page_size=1000"
    rows = []
    while url:
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        page = r.json()
        for a in page["results"]:
            b = a["blob"]
            rows.append(dict(path=a["path"], size=a["size"],
                             url=f"https://dandiarchive.s3.amazonaws.com/blobs/{b[:3]}/{b[3:6]}/{b}"))
        url = page["next"]
    df = pd.DataFrame(rows)
    df["session"] = df.path.str.extract(r"ses-(\d+)")[0].astype("int64")
    df["subject"] = df.path.str.extract(r"sub-(\d+)")[0].astype("int64")
    return df


# --- the paper's tables ------------------------------------------------------------------------

def read_code_csv(path, **kw):
    return pd.read_csv(CODE + path, **kw)


def human_cells():
    """Berg cells with the paper's score, joined as 2-variable-analysis.Rmd does.

    Returns all 278 scored cells; `in_pathology` marks the cells whose donor is in
    pathology_scoring.csv, the inner merge that script makes before its donor and tissue analyses.
    """
    scores = read_code_csv("output/human_qcMetrics.csv")[["sample_id", "Microglia"]]
    meta = read_code_csv("data/patchseq/20200625_patchseq_metadata_human.csv")
    meta = meta.rename(columns={"transcriptomics_sample_id": "sample_id",
                                "corresponding_AIT2.3.1_alias": "cluster_label"})
    df = meta.merge(scores, on="sample_id")
    df["ttype"] = df.cluster_label.map(HUMAN_TTYPES)
    df["age_years"] = pd.to_numeric(df.age.str.replace(" yrs", ""), errors="coerce")
    patho = read_code_csv("data/patchseq/pathology_scoring.csv")
    patho["donor_id"] = patho.donor_id.str.extract(r"(H\d+\.\d+.\d+)")[0]
    patho = patho.rename(columns={"Iba1 Cortex": "iba1", "GFAP Cortex": "gfap"})[["donor_id", "iba1", "gfap"]]
    df = df.merge(patho, on="donor_id", how="left", indicator=True)
    df["in_pathology"] = df.pop("_merge") == "both"
    # Methods, Associations, and the code: low is a score of 1 or less, high above 1
    for m in ("iba1", "gfap"):
        df[m + "_bin"] = np.where(df[m].isna(), None, np.where(df[m] <= 1, "Low", "High"))
    return df


def mouse_cells():
    """Gouwens cells with the paper's score, t-types aggregated as 2-variable-analysis.Rmd does.

    The t-type is the subclass with the first marker gene (`Sst Hpse Sema3c` becomes `Sst Hpse`);
    t-types with fewer than 20 cells, and cells without a t-type, are dropped (`kept`).
    """
    scores = read_code_csv("output/mouse_qcMetrics.csv")[["sample_id", "Microglia"]]
    meta = read_code_csv("data/patchseq/20200711_patchseq_metadata_mouse.csv")
    meta = meta.rename(columns={"transcriptomics_sample_id": "sample_id"})
    df = meta.merge(scores, on="sample_id")
    label = df["T-type Label"].fillna("")
    df["subclass"] = label.str.extract(r"^(\w+)")[0]
    # R's separate(into = c("subclass", "second")) splits on non-alphanumerics and keeps two words
    words = label.str.split(r"[^A-Za-z0-9]+")
    df["ttype"] = words.str[0].fillna("") + " " + words.str[1].fillna("NA")
    counts = df.ttype.value_counts()
    small = set(counts[counts < 20].index)
    df["kept"] = ~df.ttype.isin(small | {"", " NA", " "}) & (label != "")
    df["age_days"] = df.age.map(_mouse_age)
    return df


def _mouse_age(a):
    # 2-variable-analysis.Rmd maps "10 wks" to P70, "9 wks" to P90 and "6 wks" to P60 (sic)
    fixed = {"10 wks": "P70", "9 wks": "P90", "6 wks": "P60"}
    a = fixed.get(a, a)
    try:
        return float(str(a).replace("P", ""))
    except ValueError:
        return np.nan


def scala_cells():
    """Scala et al. cells with the paper's score, joined and typed as 2-variable-analysis-scala.Rmd does."""
    scores = read_code_csv("output/scala_qcMetrics.csv")[["sample_id", "Microglia"]]
    meta = pd.read_csv(MINI_ATLAS + "m1_patchseq_meta_data.csv", sep="\t")
    df = meta.merge(scores, left_on="Cell", right_on="sample_id", how="left")
    top = df["ALM/VISp top-3"].fillna("").str.split(" ,").str[0].str.split(r" \(").str[0].str.strip()
    df["top_cluster"] = top
    exc = top.str.contains(r"L\d")
    df["class"] = np.where(exc, "Glutamatergic", "GABAergic")
    parts = top.str.replace("/", ".", regex=False).str.split(" ")
    exc_type = parts.str[0].fillna("") + " " + parts.str[1].fillna("NA") + " " + parts.str[2].fillna("NA")
    words = top.str.split(r"[^A-Za-z0-9]+")
    inh_type = words.str[0].fillna("") + " " + words.str[1].fillna("NA")
    df["ttype"] = np.where(exc, exc_type, inh_type)
    df["subclass"] = np.where(exc, parts.str[0].fillna("") + " " + parts.str[1].fillna("NA"), words.str[0])
    counts = df.ttype.value_counts()
    small = set(counts[counts < 10].index)  # Methods, and the code: t-types under 10 cells dropped
    df["kept"] = ~df.ttype.isin(small | {"", "NA NA", " NA"}) & (top != "")
    df["depth_from_pia_um"] = pd.to_numeric(df["Soma depth (µm)"], errors="coerce")
    df = df.rename(columns={"Mouse": "donor_id", "Mouse age": "age", "Mouse gender": "sex"})
    return df


def scala_ephys():
    """The original authors' electrophysiology features, as 4a-ephys-analysis-scala.Rmd reads them."""
    return pd.read_csv(MINI_ATLAS + "m1_patchseq_ephys_features.csv")


# --- electrophysiology -------------------------------------------------------------------------

def _quiet():
    warnings.filterwarnings("ignore")
    logging.disable(logging.WARNING)


def _long_square_features(ds, reading):
    """IPFX long-square features of one cell under reading F-a or F-b (claims file header).

    F-a follows 4b-ephys-analysis.ipynb (process_dataset_sweeps and extract_features): failed
    sweeps dropped, passed current-clamp long squares, SpikeFeatureExtractor(filter=1),
    SpikeTrainFeatureExtractor(baseline_interval=0.05), LongSquareAnalysis(subthresh_min_amp=-100).
    F-b uses the IPFX class defaults (filter 10 kHz, baseline interval 0.1 s), with the same
    subthreshold minimum of -100 pA, which IPFX itself assigns when it finds no coarse long squares.
    Features follow the paper's tables: the first spike of the rheobase sweep for threshold, trough
    and width, the hero sweep for adaptation (Methods; 4a-ephys-analysis.Rmd).
    """
    from ipfx.epochs import get_stim_epoch
    from ipfx.feature_extractor import SpikeFeatureExtractor, SpikeTrainFeatureExtractor
    import ipfx.stimulus_protocol_analysis as spa
    from ipfx.utilities import drop_failed_sweeps

    drop_failed_sweeps(ds)
    t = ds.filtered_sweep_table(stimuli=ds.ontology.long_square_names)
    t = t[(t["passed"] == True) & (t["clamp_mode"] == "CurrentClamp")]  # noqa: E712
    good = []
    for i in t.sweep_number:
        try:
            ds.sweep_set(i).sweeps[0]
            good.append(i)
        except Exception:
            pass
    ss = ds.sweep_set(good)
    ss.select_epoch("recording")
    ss.align_to_start_of_epoch("experiment")
    a, b = get_stim_epoch(ss.i[0])
    start, end = ss.t[0][a], ss.t[0][b]
    if reading == "F-a":
        sfx = SpikeFeatureExtractor(start=start, end=end, filter=1)
        stfx = SpikeTrainFeatureExtractor(start=start, end=end, baseline_interval=0.05)
    else:
        sfx = SpikeFeatureExtractor(start=start, end=end)
        stfx = SpikeTrainFeatureExtractor(start=start, end=end)
    r = spa.LongSquareAnalysis(sfx, stfx, subthresh_min_amp=-100.0).analyze(ss)
    rheo = r["rheobase_sweep"]
    spike = r["spikes_set"][rheo.name].iloc[0]
    hero = r["hero_sweep"]
    sweeps = r["sweeps"]
    return dict(input_resistance=float(r["input_resistance"]), rheobase_i=float(r["rheobase_i"]),
                v_baseline=float(r["v_baseline"]), sag=float(r["sag"]),
                fi_fit_slope=float(r["fi_fit_slope"]), rheo_threshold_v=float(spike["threshold_v"]),
                rheo_trough_v=float(spike["trough_v"]), rheo_width=float(spike["width"]),
                hero_adapt=float(hero["adapt"]) if hero is not None and "adapt" in hero else np.nan,
                n_long_squares=len(good),
                fi=[(float(a), float(rt)) for a, rt in zip(sweeps.stim_amp, sweeps.avg_rate)])


def cell_features(url, readings=("F-a", "F-b"), keep_spikes_at=None):
    """Stream one NWB file into memory and return its QC and long-square features.

    The seal resistance and recording date are IPFX's cell QC features (qc_feature_extractor,
    from the last cell-attached seal test sweep and the session start), as the paper's tables
    have them (qc_seal_gohm, qc_recording_date; 4b-ephys-analysis.ipynb). A failed extraction is
    returned with its error, not replaced by a value. `keep_spikes_at` lists step amplitudes (pA)
    for which the spike times of the F-a analysis are also returned.
    """
    _quiet()
    from ipfx.dataset.create import create_ephys_data_set
    from ipfx.qc_feature_extractor import cell_qc_features

    out = dict(url=url)
    r = requests.get(url, timeout=600)
    r.raise_for_status()
    raw = r.content
    ds = create_ephys_data_set(nwb_file=io.BytesIO(raw))
    try:
        qc, _ = cell_qc_features(ds)
        out["seal_gohm"] = qc.get("seal_gohm")
        out["recording_date"] = qc.get("recording_date")
    except Exception as e:  # recorded, not replaced
        out["qc_error"] = repr(e)
    for reading in readings:
        try:
            ds = create_ephys_data_set(nwb_file=io.BytesIO(raw))
            f = _long_square_features(ds, reading)
            for k, v in f.items():
                out[f"{reading}:{k}"] = v
        except Exception as e:
            out[f"{reading}:error"] = repr(e)
    if keep_spikes_at:
        out["spikes"] = _spike_times(create_ephys_data_set(nwb_file=io.BytesIO(raw)), keep_spikes_at)
    return out


def _spike_times(ds, amps):
    """Spike times (s from stimulus onset) and stimulus duration of the F-a long squares at `amps` pA."""
    from ipfx.epochs import get_stim_epoch
    from ipfx.feature_extractor import SpikeFeatureExtractor
    from ipfx.utilities import drop_failed_sweeps

    drop_failed_sweeps(ds)
    t = ds.filtered_sweep_table(stimuli=ds.ontology.long_square_names)
    t = t[(t["passed"] == True) & (t["clamp_mode"] == "CurrentClamp")]  # noqa: E712
    out = {}
    for _, row in t.iterrows():
        amp = round(float(row["stimulus_amplitude"]))
        if amp not in amps or amp in out:
            continue
        ss = ds.sweep_set([row.sweep_number])
        ss.select_epoch("recording")
        ss.align_to_start_of_epoch("experiment")
        a, b = get_stim_epoch(ss.i[0])
        start, end = ss.t[0][a], ss.t[0][b]
        sp = SpikeFeatureExtractor(start=start, end=end, filter=1).process(ss.t[0], ss.v[0], ss.i[0])
        times = sp["threshold_t"].values - start if len(sp) else np.array([])
        out[amp] = dict(times=[float(x) for x in times], duration=float(end - start))
    return out


def features_for(urls, workers=3, **kw):
    """cell_features for many files, `workers` at a time (each holds one file in memory)."""
    with ProcessPoolExecutor(workers) as ex:
        futs = [ex.submit(cell_features, u, **kw) for u in urls]
        return [f.result() for f in futs]


# --- statistics --------------------------------------------------------------------------------

def _design(df, fixed):
    """Fixed-effect design: numeric terms are standardised (R's scale()) when named `scale(x)`."""
    import patsy
    data = df.copy()
    terms = []
    for term in fixed:
        if term.startswith("scale("):
            col = term[6:-1]
            z = f"z_{col}"
            data[z] = (data[col] - data[col].mean()) / data[col].std()
            terms.append(z)
        elif not pd.api.types.is_numeric_dtype(data[term]):
            terms.append(f"C({term})")
        else:
            terms.append(term)
    rhs = " + ".join(terms) if terms else "1"
    return data, rhs


def fit_lmm(df, y, fixed, random, reml=False):
    """Linear mixed model with random intercepts, as lme4's lmer(y ~ fixed + (1|r) ...).

    One random intercept is fitted with the groups of statsmodels' MixedLM; crossed intercepts
    as variance components over a single group. Fitted by maximum likelihood (REML = FALSE, the
    paper's code) unless `reml`.
    """
    import statsmodels.formula.api as smf
    data, rhs = _design(df, fixed)
    if y.startswith("scale("):
        col = y[6:-1]
        data["_y"] = (data[col] - data[col].mean()) / data[col].std()
    else:
        data["_y"] = data[y]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        if len(random) == 1:
            m = smf.mixedlm(f"_y ~ {rhs}", data, groups=data[random[0]].astype(str))
            fit = _fit(m, reml)
            var_re = {random[0]: float(fit.cov_re.iloc[0, 0])}
        else:
            data["_one"] = 1
            vc = {r: f"0 + C({r})" for r in random}
            m = smf.mixedlm(f"_y ~ {rhs}", data, groups="_one", vc_formula=vc, re_formula="0")
            fit = _fit(m, reml)
            var_re = dict(zip(m.exog_vc.names, (float(v) for v in fit.vcomp)))
    return fit, var_re, m


def _fit(model, reml):
    """Fit by BFGS, then L-BFGS and Powell if it fails (a standard choice of optimiser)."""
    err = None
    for method in ("bfgs", "lbfgs", "powell"):
        try:
            return model.fit(reml=reml, method=method)
        except (np.linalg.LinAlgError, ValueError) as e:
            err = e
    raise err


def r2_nakagawa(fit, var_re, model):
    """Marginal and conditional R2 of Nakagawa and Schielzeth, as MuMIn's r.squaredGLMM for an LMM."""
    fe = fit.fe_params.values
    X = model.exog
    var_f = float(np.var(X @ fe, ddof=1))
    var_r = float(sum(var_re.values()))
    var_e = float(fit.scale)
    total = var_f + var_r + var_e
    return var_f / total, (var_f + var_r) / total


def variance_partition(df, y, fixed, donor, reading):
    """R2 per term (Methods, Quantification): full-model marginal R2 minus a reduced model's.

    Reading R-b (2-variable-analysis.Rmd) drops the term. Reading R-a (the Methods: the term
    "replaced by a random intercept") fits a categorical term as a random intercept crossed with
    donor; a continuous term with a value per cell cannot be a random intercept (lme4 refuses a
    grouping factor with as many levels as observations), so it is dropped, as in R-b. The donor
    share is conditional minus marginal R2 of the full model, and the total is the conditional R2.
    """
    fit, var_re, model = fit_lmm(df, y, fixed, [donor])
    r2m, r2c = r2_nakagawa(fit, var_re, model)
    rows = []
    for term in fixed:
        rest = [t for t in fixed if t != term]
        col = term[6:-1] if term.startswith("scale(") else term
        categorical = not term.startswith("scale(") and not pd.api.types.is_numeric_dtype(df[col])
        if reading == "R-a" and categorical:
            f2, v2, m2 = fit_lmm(df, y, rest, [donor, col])
        else:
            f2, v2, m2 = fit_lmm(df, y, rest, [donor])
        r2m_red, _ = r2_nakagawa(f2, v2, m2)
        rows.append(dict(term=term, r2=100 * (r2m - r2m_red)))
    rows.append(dict(term=donor, r2=100 * (r2c - r2m)))
    rows.append(dict(term="total (conditional R2)", r2=100 * r2c))
    rows.append(dict(term="marginal R2", r2=100 * r2m))
    return pd.DataFrame(rows)


def score_effect(df, feature, random, depth=None, reml=False):
    """Beta, SE and p of the score in scale(feature) ~ 1 + score [+ scale(depth)] + random intercepts.

    The model of 4a-ephys-analysis.Rmd. The score is not standardised. p is the Wald z test of
    statsmodels; lmerTest's Satterthwaite t test differs little at these sample sizes.
    """
    fixed = ["Microglia"] + ([f"scale({depth})"] if depth else [])
    d = df.dropna(subset=[feature, "Microglia"] + ([depth] if depth else []) + list(random))
    fit, _, _ = fit_lmm(d, f"scale({feature})", fixed, list(random), reml=reml)
    return dict(beta=float(fit.fe_params["Microglia"]), se=float(fit.bse["Microglia"]),
                p=float(fit.pvalues["Microglia"]), n=len(d))
