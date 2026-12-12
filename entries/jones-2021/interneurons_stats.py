"""Feature tables and the paper's tests for Aery Jones et al. (2021) on DANDI:000165.

Builds, from the per-session outputs of `interneurons.process_session`, one table per feature of
the paper's rest family (24 comparisons, Figures 2-4, S2-S3) and run family (36 comparisons,
Figures 5, 6, S4-S5), and runs Method M of the claims file on each: the per-genotype treatment
LMM with its F test, the between-genotype likelihood ratio test, and Holm-Bonferroni across the
family (Quantification and statistical analysis, paragraphs 2 and 3).

The log transform is open (claims file, Method M): reading (a) logs a feature when the residuals
from the animal x treatment means are right skewed, taken here as skewness above 0.5 (an
assumption: the Methods say the errors were checked visually and give no threshold; 0.5 is the
usual bound for a moderate skew); reading (b) logs every feature (code runcalcLMM_figs.m). Values
that reach 0 or below are shifted to a minimum of 0.001 before the log (code calcLMM.m).
"""
import numpy as np
import pandas as pd

import interneurons as J

GROUPS = ["PV", "SST", "PS", "EV"]
PAIRS = [("PV", "SST"), ("PV", "PS"), ("SST", "PS")]


def zscore_sg(results, sessions):
    """SWR-triggered SG power z-scored per site. Vehicle sessions use their own immobility
    windows; CNO sessions use those of the most recent earlier vehicle session of the same mouse
    (Methods, paragraph 3, "the vehicle epoch recorded the day before"); a CNO session with no
    earlier vehicle session uses its own. Also the code's variant: every session by its own."""
    hc = sessions[sessions.kind == "HomeCage"]
    ref_of = {}
    for subj, g in hc.groupby("subject"):
        g = g.sort_values("sesn")
        last_veh = None
        for i, row in g.iterrows():
            if row.treat == 0:
                last_veh = i
                ref_of[i] = i
            else:
                ref_of[i] = last_veh if last_veh is not None else i
    parts = []
    idx = {p: i for i, p in enumerate(sessions.path)}
    for i, row in hc.iterrows():
        r = results[i]
        if "sg_swr" not in r or len(r["sg_swr"]) == 0:
            continue
        regions = r["meta"]["sites"]
        site_reg = {}
        for reg, key in (("CA1", "CA1-sr"), ("CA3", "CA3"), ("DG", "DG")):
            for c in regions.get(key, []):
                site_reg[str(c)] = reg
        ref = results[ref_of[i]]["sg_ref"]
        own = r["sg_ref"]
        size = r["swr"]["size"].values  # the SWRs of sg_swr, in the same order (for the 5 SD variant)
        for c in r["sg_swr"].columns:
            p = r["sg_swr"][c].values
            m, s = ref.get(c, own[c])
            m0, s0 = own[c]
            parts.append(pd.DataFrame(dict(value=(p - m) / s, value_own=(p - m0) / s0, region=site_reg.get(c),
                                           animal=row.subject, group=row.group, treat=row.treat, cohort=row.cohort,
                                           session=row.path, sex=row.sex, ref_own=ref_of[i] == i, size=size)))
    return pd.concat(parts, ignore_index=True)


def coh_table(results, sessions):
    parts = []
    for i, row in sessions[sessions.kind == "HomeCage"].iterrows():
        r = results[i]
        for reg, arr in r.get("coh_swr", {}).items():
            v = np.asarray(arr).ravel()
            parts.append(pd.DataFrame(dict(value=v, region=reg, animal=row.subject, group=row.group, treat=row.treat,
                                           cohort=row.cohort, session=row.path, sex=row.sex)))
    return pd.concat(parts, ignore_index=True)


def run_tables(results, sessions):
    bins = J.stack(results, sessions, "bins")
    mua, mom = [], []
    for i, row in sessions[sessions.kind == "LinearTrack"].iterrows():
        r = results[i]
        base = dict(animal=row.subject, group=row.group, treat=row.treat, cohort=row.cohort, session=row.path, sex=row.sex)
        for reg, v in r.get("mua", {}).items():
            mua.append(pd.DataFrame(dict(value=v, region=reg, **base)))
        for feat, m in r.get("freq", {}).items():
            mom.append(dict(feature=feat, **m, **base))
    return bins, pd.concat(mua, ignore_index=True), pd.DataFrame(mom)


class Feature:
    """One comparison of a family: a table, the value column, and an optional row filter."""

    def __init__(self, name, table, value="value", where=None, moments=False):
        self.name, self.table, self.value, self.where, self.moments = name, table, value, where, moments

    def data(self):
        d = self.table
        if self.where is not None:
            d = d[self.where(d)]
        return d


def _cells(feat, groups, log, shift=None):
    """Cells of the groups named; the log shift is taken over the feature's rows of every group unless given."""
    d = feat.data()
    if feat.moments:
        return J.cells_from_moments(d, groups, log=log)
    if shift is None:
        shift = J.log_shift(d[feat.value].values) if log else 0.0
    shift = shift if log else 0.0
    return J.cells(d, feat.value, groups, log=log, shift=shift)


def skew(feat, groups):
    d = feat.data()
    d = d[d.group.isin(groups)]
    if feat.moments:
        return J.skew_moments(d, groups)
    return J.skewness_within(d, feat.value)


def run_family(features, groups=GROUPS, pairs=PAIRS, readings=("a", "b"), skew_threshold=0.5):
    """Treatment tests per group and genotype tests per pair, for each log reading."""
    rows = []
    for f0 in features:
        full = f0.data()  # the feature's rows, filtered once
        shift = None if f0.moments else J.log_shift(full[f0.value].values)  # over every group, as before
        for gset in [[g] for g in groups] + [list(p) for p in pairs]:
            d = full[full.group.isin(gset)]
            if d.empty:
                continue
            if len(gset) == 2 and not all(d.group.eq(g).any() for g in gset):
                continue
            f = Feature(f0.name, d, f0.value, None, f0.moments)
            sk = skew(f, gset)
            for rd in readings:
                log = (sk > skew_threshold) if rd == "a" else True
                c = _cells(f, gset, log, shift)
                if c.animal.nunique() < 2:
                    continue
                try:
                    if len(gset) == 1:
                        r = J.lmm_treatment(c)
                        rows.append(dict(feature=f.name, test=gset[0], reading=rd, log=bool(log), skew=sk, coef=r["coef"],
                                         stat=r["F"], p=r["p"], N=r["N"], animals=r["animals"],
                                         veh_mean=_raw_mean(f, gset, 0), cno_mean=_raw_mean(f, gset, 1)))
                    else:
                        r = J.lmm_genotype(c)
                        rows.append(dict(feature=f.name, test=f"{gset[0]} vs {gset[1]}", reading=rd, log=bool(log), skew=sk,
                                         coef=r["coef"][gset[1]] - r["coef"][gset[0]], stat=r["LR"], p=r["p"], p_df5=r["p_df5"],
                                         N=int(c.n.sum()), animals=c.animal.nunique()))
                except Exception as ex:  # a failed fit is reported, never replaced
                    rows.append(dict(feature=f.name, test="+".join(gset), reading=rd, error=repr(ex)))
    return holm_family(pd.DataFrame(rows))


def holm_family(res):
    """Holm-Bonferroni across the features of a family, per test and log reading."""
    res = res.copy()
    res["sig"] = False
    for (t, rd), g in res.groupby(["test", "reading"]):
        ok = g.p.notna()
        res.loc[g.index[ok], "sig"] = J.holm(g.p[ok].values)
        res.loc[g.index, "family_size"] = ok.sum()
    return res


def _raw_mean(f, gset, treat):
    """Mean over animals of each animal's mean (raw scale)."""
    d = f.data()
    d = d[d.group.isin(gset) & (d.treat == treat)]
    if f.moments:
        g = d.groupby("animal")[["s1", "n"]].sum()
        return float((g.s1 / g.n).mean()) if len(g) else np.nan
    return float(d.groupby("animal")[f.value].mean().mean()) if len(d) else np.nan


def lookup(res, feature, test, reading):
    r = res[(res.feature == feature) & (res.test == test) & (res.reading == reading)]
    return r.iloc[0] if len(r) else None


def effect(res, feature, test, reading, direction=None):
    """'up', 'down' or 'none' after Holm; direction of the coefficient for significant effects."""
    r = lookup(res, feature, test, reading)
    if r is None or not np.isfinite(r.p):
        return "missing"
    if not r.sig:
        return "none"
    return "up" if r.coef > 0 else "down"
