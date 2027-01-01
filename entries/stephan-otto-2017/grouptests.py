"""The paper's group tests on the condition estimates of falsememory.py, one entry per fMRI claim.

Contrasts, samples, covariates, thresholds and regions are those of the claims file
(claims/stephan-otto-2017.yaml), which cites the Methods and Tables 1 to 4. Printed peaks are the
SRI24 and MNI columns of those tables. The readings O1 to O5 are the claims file's:

  O1 duration   (a) impulse, (b) 3.5 s
  O2 space      (a) SRI24, (b) MNI
  O3 variance   (a) unequal, (b) equal
  O4 matching   (a) a listed local maximum carries the region's label, (b) a cluster voxel lies
                within 8 mm of a printed peak
  O5 auditory   (a) LSHS items 4, 5, 7, 9, 10, (b) verbal items 4, 9, 10, (c) non-verbal items 5, 7

Two more choices are assumptions of this attempt, each run both ways: the event clock (4 s earlier,
or as given) and which run was left out for machine errors where the paper's subgroup sizes allow
two (EXCLUDED).
"""

from __future__ import annotations

import itertools
from multiprocessing import get_context

import numpy as np
import pandas as pd
from scipy import stats

import falsememory as fm
import spmlike as spm

# The paper leaves out one encoding run (low imagery) and two recall runs (imagery score 2). Its
# subgroup sizes for hallucination and delusion proneness leave the candidates below; sub-02's
# recall run is cut short. The first option is the assumption, the second the variant.
EXCLUDED = {"01": {"assumed": ["sub-23"], "other candidate": ["sub-20"]},
            "02": {"assumed": ["sub-02", "sub-21"], "other candidate": ["sub-02", "sub-24"],
                   # the four pairs that fit the subgroup sizes and keep sub-02's short run
                   **{f"{a}, {b}": [a, b] for a in ("sub-21", "sub-24") for b in ("sub-25", "sub-26")}}}
AUDITORY = {"sum": ["LSHSvoice_items4910", "LSHSaudit_items57"], "verbal": ["LSHSvoice_items4910"],
            "non-verbal": ["LSHSaudit_items57"]}
CONTRASTS = {
    "P > W": {"PP": 1, "PW": 1, "WW": -1, "WP": -1}, "W > P": {"PP": -1, "PW": -1, "WW": 1, "WP": 1},
    "PP > PW": {"PP": 1, "PW": -1}, "WW > WP": {"WW": 1, "WP": -1}, "WW > PP": {"WW": 1, "PP": -1},
    "WP > WW": {"WP": 1, "WW": -1}, "WP > PP": {"WP": 1, "PP": -1}, "PP > WW": {"PP": 1, "WW": -1}}
FWE = "voxel FWE"

# claim: run, contrast, voxel threshold, and clusters of regions. A region is (name, atlas labels,
# printed SRI24 peak, printed MNI peak).
PRESENCE = {
    "table1-pictures-over-words": ("01", "P > W", FWE, None, [
        ("Fusiform L", ["Fusiform_L"], (-27, -70, -16), (-30, -73, -6)),
        ("Fusiform R", ["Fusiform_R"], (24, -64, -13), (28, -72, -6)),
        ("Lingual R/L", ["Lingual_L", "Lingual_R"], (-3, -85, -19), (-4, -89, -6)),
        ("Mid. occipital L", ["Occipital_Mid_L"], (-33, -82, -4), (-37, -82, 11))]),
    "table1-words-over-pictures": ("01", "W > P", 3.0, None, [
        ("Supramarginal R", ["SupraMarginal_R"], (57, -49, 32), (62, -40, 45)),
        ("Inf. parietal R", ["Parietal_Inf_R"], (45, -52, 44), (49, -41, 59))]),
    "table1-encoding-pictures-loc": ("01", "PP > PW", 3.0, None, [
        ("LOC L", [], (-39, -64, -13), (-43, -66, -4)),
        ("LOC R", [], (36, -64, -13), (38, -66, -3))]),
    "table1-encoding-words-over-pictures": ("01", "WW > PP", 3.0, None, [
        ("Ant. cingulate R", ["Cingulum_Ant_R"], (12, 23, 26), (13, 32, 20)),
        ("Med. sup. frontal L", ["Frontal_Sup_Medial_L"], (-6, 23, 32), (6, 33, 27)),
        ("Precuneus R/L", ["Precuneus_R", "Precuneus_L"], (3, -73, 26), (-5, -67, 43)),
        ("Mid. temporal R", ["Temporal_Mid_R"], (48, -61, 2), (52, -59, 13)),
        ("Angular R", ["Angular_R"], (48, -70, 20), (52, -65, 36)),
        ("Inf. parietal R", ["Parietal_Inf_R"], (39, -52, 35), (42, -43, 49)),
        ("Mid. temporal L", ["Temporal_Mid_L"], (-63, -34, -7), (-69, -34, -5)),
        ("Angular L (not judged)", ["Angular_L"], (-45, -67, 20), (-50, -62, 35))]),
    "table1-false-memory-over-pp": ("01", "WP > PP", 3.0, None, [
        ("Supramarginal R", ["SupraMarginal_R"], (57, -49, 29), (63, -41, 41)),
        ("Sup. parietal R", ["Parietal_Sup_R"], (36, -67, 41), (39, -57, 60))]),
    "table2-imagery-wp-ww": ("01", "WP > WW", 4.0, "imagery", [
        ("Amygdala R", ["Amygdala_R"], (30, -1, -13), (33, -1, -19)),
        ("Amygdala L", ["Amygdala_L"], (-27, -4, -13), (-29, -4, -19)),
        ("Inf. occipital L", ["Occipital_Inf_L"], (-39, -67, -22), (-43, -71, -14))]),
    "table2-imagery-wp-pp": ("01", "WP > PP", 4.0, "imagery", [
        ("Amygdala L", ["Amygdala_L"], (-30, -7, -16), (-33, -8, -21)),
        ("Insula R", ["Insula_R"], (39, -10, 11), (42, -5, 11)),
        ("Inf. occipital L", ["Occipital_Inf_L"], (-39, -70, -25), (-43, -75, -16)),
        ("Precuneus R/L", ["Precuneus_R", "Precuneus_L"], (3, -67, 5), (3, -65, 18))]),
    "table3-recall-pp-pw": ("02", "PP > PW", 3.9, None, [
        ("Calcarine/lingual L", ["Calcarine_L", "Lingual_L"], (-6, -88, -16), (-7, -91, -1)),
        ("Caudate R", ["Caudate_R"], (6, 11, 2), (7, 14, -5)),
        ("Caudate L", ["Caudate_L"], (-9, 2, 8), (-10, 6, 4)),
        ("Precuneus L", ["Precuneus_L"], (-6, -79, 23), (-7, -73, 41)),
        ("Inf. parietal L", ["Parietal_Inf_L"], (-42, -67, 35), (-46, -59, 52)),
        ("Angular L", ["Angular_L"], (-39, -67, 23), (-43, -61, 38))]),
    "table3-recall-pp-ww": ("02", "PP > WW", 4.0, None, [
        ("Caudate L", ["Caudate_L"], (-15, -4, 23), (-16, 3, 23)),
        ("Caudate R", ["Caudate_R"], (9, -4, 14), (10, 2, 13)),
        ("Calcarine/lingual L", ["Calcarine_L", "Lingual_L"], (-6, -88, -16), (-7, -91, -1))]),
    "table4-imagery-pp-ww": ("02", "PP > WW", 3.8, "imagery", [
        ("Precentral L", ["Precentral_L"], (-30, -43, 50), (-33, -31, 64)),
        ("Postcentral L", ["Postcentral_L"], (-30, -43, 50), (-33, -31, 64))]),
    "table4-imagery-wp-ww": ("02", "WP > WW", 4.0, "imagery", [
        ("Mid. frontal L", ["Frontal_Mid_L"], (-36, 17, 38), (-39, 28, 35)),
        ("Inf. parietal L", ["Parietal_Inf_L"], (-36, -64, 38), (-40, -55, 55)),
        ("Sup. parietal L", ["Parietal_Sup_L"], (-21, -70, 38), (-23, -61, 56)),
        ("Inf. parietal R", ["Parietal_Inf_R"], (30, -61, 29), (32, -53, 44)),
        ("Sup. parietal R", ["Parietal_Sup_R"], (27, -64, 41), (29, -54, 59))]),
    "table4-imagery-wp-pp": ("02", "WP > PP", 4.0, "imagery", [
        ("Inf. parietal L", ["Parietal_Inf_L"], (-36, -61, 38), (-40, -52, 54)),
        ("Sup. parietal L", ["Parietal_Sup_L"], (-24, -67, 38), (-27, -58, 56))]),
}
# Items the criteria count: several regions of one printed cluster count once, by any of them.
ITEMS = {"table1-encoding-words-over-pictures": [["Ant. cingulate R", "Med. sup. frontal L"], ["Precuneus R/L"],
                                                 ["Mid. temporal R", "Angular R", "Inf. parietal R"], ["Mid. temporal L"]],
         "table3-recall-pp-pw": [["Calcarine/lingual L"], ["Caudate R"], ["Caudate L"], ["Precuneus L"],
                                 ["Inf. parietal L", "Angular L"]]}
ABSENCE = {
    "table1-encoding-words-none": ("01", ["WW > WP"], None),
    "table1-false-memory-none-over-ww": ("01", ["WP > WW"], None),
    "table2-imagery-correct-none": ("01", ["PP > PW", "WW > WP", "WW > PP"], "imagery"),
    "encoding-hallucination-none": ("01", ["WP > WW", "WP > PP"], "hallucination"),
    "encoding-delusion-none": ("01", ["WP > WW", "WP > PP"], "delusion"),
    "table3-recall-ww-none": ("02", ["WW > WP", "WW > PP"], None),
    "table3-recall-false-none": ("02", ["WP > WW", "WP > PP"], None),
    "table4-imagery-correct-none": ("02", ["PP > PW", "WW > WP", "WW > PP"], "imagery"),
    "recall-hallucination-none": ("02", ["WP > WW", "WP > PP"], "hallucination"),
    "recall-delusion-none": ("02", ["WP > WW", "WP > PP"], "delusion"),
}


class Study:
    """The participants' scores, the first-level results and the atlas labels."""

    def __init__(self, participants, runs, templates):
        self.people, self.runs = participants, runs
        self.labels = {s: (t["labels"], t["names"]) for s, t in templates.items()}

    def sample(self, run, excluded="assumed"):
        return [s for s in fm.SUBJECTS if s not in EXCLUDED[run][excluded]]

    def groups(self, subjects, kind):
        """1 for the high and 0 for the low group, NaN for neither (Methods, Scales)."""
        p = self.people.loc[subjects]
        if kind == "imagery":
            return p.VisScore_high
        score = p.LSHS_14 if kind == "hallucination" else p.DELUproneness
        return pd.Series(np.select([score >= 6, score <= 2], [1.0, 0.0], np.nan), p.index)

    def covariates(self, subjects, kind, auditory):
        p = self.people.loc[subjects]
        columns = [p.Sex, p.IQverbal]
        if kind in ("imagery", "delusion"):
            columns.append(p[AUDITORY[auditory]].sum(axis=1))
        if kind in ("imagery", "hallucination"):
            columns.append(p.DELUproneness)
        if kind in ("hallucination", "delusion"):
            columns.append(p.VisualScore)
        c = np.stack([np.asarray(x, float) for x in columns], 1)
        return c - c.mean(0)

    def contrast_image(self, subject, run, space, design, weights, by_trials=False):
        """One participant's contrast on the full grid, NaN outside the analysed voxels. Event types
        a participant lacks are left out of their side; None when a side has none left."""
        result = self.runs[subject, run]
        entry = result["spaces"][space]
        betas = entry["betas"][design]
        out = 0
        for sign in (1, -1):
            side = [c for c, w in weights.items() if w == sign and c in betas]
            if not side:
                return None
            w = np.array([result["trials"][c] if by_trials else 1.0 for c in side], float)
            out = out + sign * sum(wi * betas[c] for wi, c in zip(w / w.sum(), side))
        image = np.full(int(np.prod(fm.GRID_SHAPE)), np.nan, np.float32)
        image[entry["voxels"]] = out
        return image

    def test(self, run, contrast, kind=None, design="impulse", space="SRI24", variance="unequal",
             auditory="sum", excluded="assumed", by_trials=False):
        """The one-sample test (kind None) or the high > low test of one subgroup pair."""
        subjects = self.sample(run, excluded)
        if kind:
            g = self.groups(subjects, kind)
            subjects = list(g[g.notna()].index)
        images = {s: self.contrast_image(s, run, space, design, CONTRASTS[contrast], by_trials) for s in subjects}
        subjects = [s for s in subjects if images[s] is not None]
        y = np.stack([images[s] for s in subjects])
        mask = np.isfinite(y).all(0)
        y = y[:, mask].astype(float)
        covariates = self.covariates(subjects, kind, auditory)
        if kind:
            g = self.groups(subjects, kind).values
            x = np.hstack([np.stack([g == 1, g == 0], 1).astype(float), covariates])
            c = np.array([1.0, -1.0] + [0.0] * covariates.shape[1])
            result = spm.group_test(y, x, c, mask.reshape(fm.GRID_SHAPE), g if variance == "unequal" else None)
            result["n_groups"] = (int((g == 1).sum()), int((g == 0).sum()))
        else:
            x = np.hstack([np.ones((len(y), 1)), covariates])
            result = spm.group_test(y, x, np.array([1.0] + [0.0] * covariates.shape[1]), mask.reshape(fm.GRID_SHAPE))
            result["n_groups"] = (len(y),)
        return result

    def spheres(self, claim, design="impulse", space="SRI24", auditory="sum", radius=8.0):
        """The contrast averaged within 8 mm of each printed peak, one value per participant, tested
        with the claim's own model without any search over voxels (equal variances)."""
        run, contrast, _, kind, regions = PRESENCE[claim]
        subjects = self.sample(run)
        if kind:
            g = self.groups(subjects, kind)
            subjects = list(g[g.notna()].index)
        images = {s: self.contrast_image(s, run, space, design, CONTRASTS[contrast]) for s in subjects}
        subjects = [s for s in subjects if images[s] is not None]
        covariates = self.covariates(subjects, kind, auditory)
        mm = np.stack(np.meshgrid(*fm.GRID, indexing="ij")).reshape(3, -1)
        rows = []
        for name, _, sri, mni in regions:
            ball = np.linalg.norm(mm - np.array(sri if space == "SRI24" else mni, float)[:, None], axis=0) <= radius
            v = np.array([np.nanmean(images[s][ball]) for s in subjects], float)
            if kind:
                g = self.groups(subjects, kind).values
                x, c = np.hstack([np.stack([g == 1, g == 0], 1).astype(float), covariates]), np.array([1.0, -1.0] + [0.0] * covariates.shape[1])
                detail = f"high {v[g == 1].mean():.2f}, low {v[g == 0].mean():.2f}"
            else:
                x, c = np.hstack([np.ones((len(v), 1)), covariates]), np.array([1.0] + [0.0] * covariates.shape[1])
                detail = f"{int((v > 0).sum())} of {len(v)} participants above 0"
            pinv = np.linalg.pinv(x)
            r, df = v - x @ pinv @ v, len(v) - np.linalg.matrix_rank(x)
            t = (c @ pinv @ v) / np.sqrt((r @ r) / df * (c @ pinv @ pinv.T @ c))
            rows.append({"region": name, "O1 duration": design, "O5 auditory": auditory if kind else "", "T": round(t, 2),
                         "df": df, "p_one_sided": float(stats.t.sf(t, df)), "values": detail})
        return pd.DataFrame(rows)

    def similarity(self, run, weights, design="3.5 s", space="SRI24"):
        """Correlation of each participant's contrast map with the mean map of the others."""
        images = np.stack([self.contrast_image(s, run, space, design, weights) for s in fm.SUBJECTS])
        images = images[:, np.isfinite(images).all(0)].astype(float)
        images = images / images.std(1, keepdims=True)
        total = images.sum(0)
        return pd.Series([np.corrcoef(i, total - i)[0, 1] for i in images], fm.SUBJECTS)

    def label(self, space, mm):
        labels, names = self.labels[space]
        index = tuple(np.round((np.asarray(mm) - fm.GRID_AFFINE[:3, 3]) / 3).astype(int))
        return names.get(int(labels[index]), "none")

    def cluster_table(self, result, threshold, space, sign=1):
        rows = []
        for c in spm.clusters(result, threshold, fm.GRID_AFFINE, sign):
            rows.append({"voxels": c["size"], "p_FWE": c["p"], "peak_T": c["peaks"][0]["t"],
                         "peaks": "; ".join(f"({', '.join(str(int(v)) for v in k['mm'])}) {self.label(space, k['mm'])}" for k in c["peaks"])})
        return pd.DataFrame(rows, columns=["voxels", "p_FWE", "peak_T", "peaks"])


def match_regions(study, result, threshold, space, regions):
    """Whether each region is found, by O4 (a) and O4 (b), in clusters with FWE p < 0.05; and the
    lowest p of any cluster within 8 mm of the printed peak."""
    found = {}
    all_clusters = spm.clusters(result, threshold, fm.GRID_AFFINE)
    for name, labels, sri, mni in regions:
        peak = np.array(sri if space == "SRI24" else mni, float)
        near = [c for c in all_clusters if np.linalg.norm(c["mm"] - peak, axis=1).min() <= 8]
        by_label = any(c["p"] < 0.05 and any(study.label(space, k["mm"]) in labels for k in c["peaks"]) for c in all_clusters)
        found[name] = {"a": by_label, "b": any(c["p"] < 0.05 for c in near), "near_p": min([c["p"] for c in near], default=np.nan)}
    return found


def verdict(claim, found, how):
    """The criterion's outcome for one reading, and how many of its items are found."""
    regions = [r[0] for r in PRESENCE[claim][4]]
    if claim == "table1-encoding-pictures-loc":
        left, right = found["LOC L"]["b"], np.isfinite(found["LOC R"]["near_p"])
        n, total = int(left) + int(right), 2
    else:
        items = ITEMS.get(claim, [[r] for r in regions])
        n, total = sum(any(found[r][how] for r in item) for item in items), len(items)
    return ("reproduced" if n == total else "partially_reproduced" if n else "not_reproduced"), n, total


def loc_sides(found):
    """The sides that count for table1-encoding-pictures-loc, and the reading of "bilateral" each meets:
    the left must pass FWE; the right counts (a) with any cluster, as in Table 1, or (b) when it passes."""
    right = found["LOC R"]
    return (["left, FWE p < 0.05"] if found["LOC L"]["b"] else []) + (
        ["right, bilateral (a) and (b)"] if right["b"] else ["right, bilateral (a) only"] if np.isfinite(right["near_p"]) else [])


_context = {}


def _presence_job(job):
    study = _context["study"]
    claim, clock, excluded, design, space, variance, auditory, threshold = job
    run, contrast, u, kind, regions = PRESENCE[claim]
    name = design if clock == "4 s earlier" else design + ", times as given"
    result = study.test(run, contrast, kind, name, space, variance or "unequal", auditory or "sum", excluded)
    u = threshold or u
    if u == FWE:
        u = spm.voxel_threshold(0.05, result["df"], result["resels"], int(result["mask"].sum()))
    found = match_regions(study, result, u, space, regions)
    rows = []
    for how in ("a", "b"):
        if claim == "table1-encoding-pictures-loc" and how == "a":
            continue
        outcome, n, total = verdict(claim, found, how)
        rows.append({"claim": claim, "clock": clock, "excluded": excluded, "O1 duration": design, "O2 space": space,
                     "O3 variance": variance or "", "O5 auditory": auditory or "", "O4 matching": how,
                     "T": round(float(u), 2), "n": "/".join(map(str, result["n_groups"])), "df": result["df"],
                     "found": f"{n}/{total}", "outcome": outcome,
                     "regions": ", ".join(loc_sides(found) if claim == "table1-encoding-pictures-loc" else [r for r in found if found[r][how]]),
                     "near_p": {r: found[r]["near_p"] for r in found}})
    return rows


def _absence_job(job):
    study = _context["study"]
    claim, contrast, clock, excluded, design, space, variance, auditory, direction = job
    run, _, kind = ABSENCE[claim]
    name = design if clock == "4 s earlier" else design + ", times as given"
    result = study.test(run, contrast, kind, name, space, variance or "unequal", auditory or "sum", excluded)
    table = study.cluster_table(result, 3.0, space, 1 if direction == "stated" else -1)
    row = {"claim": claim, "contrast": contrast, "direction": direction, "clock": clock, "excluded": excluded,
           "O1 duration": design, "O2 space": space, "O3 variance": variance or "", "O5 auditory": auditory or "",
           "n": "/".join(map(str, result["n_groups"])), "significant": int((table.p_FWE < 0.05).sum())}
    if len(table):
        top = table.sort_values("p_FWE").iloc[0]
        row.update({"largest": int(top.voxels), "p_FWE": float(top.p_FWE), "peak_T": round(float(top.peak_T), 2), "peaks": top.peaks})
    return [row]


def _readings(kind, auditory=True):
    clocks, excluded = ("4 s earlier", "as given"), ("assumed", "other candidate")
    base = [clocks, excluded, ("impulse", "3.5 s"), ("SRI24", "MNI")]
    if kind:
        base += [("unequal", "equal"), tuple(AUDITORY) if auditory else (None,)]
    else:
        base += [(None,), (None,)]
    return itertools.product(*base)


def run_all(study, processes=4):
    """Every reading of every fMRI claim. Returns the presence and absence tables."""
    _context["study"] = study
    presence = [(c, *r, None) for c, spec in PRESENCE.items() for r in _readings(spec[3])]
    absence = [(c, contrast, *r, d) for c, (_, contrasts, kind) in ABSENCE.items() for contrast in contrasts
               for r in _readings(kind, kind != "hallucination") for d in ("stated", "reverse")]
    with get_context("fork").Pool(processes) as pool:
        a = [row for rows in pool.map(_presence_job, presence, chunksize=4) for row in rows]
        b = [row for rows in pool.map(_absence_job, absence, chunksize=4) for row in rows]
    return pd.DataFrame(a), pd.DataFrame(b)


def by_threshold(study, claim, design, auditory, thresholds=(3.0, 3.5, 4.0), space="SRI24"):
    """How many of a claim's items are found at other voxel thresholds (unequal variances)."""
    run, contrast, own, kind, regions = PRESENCE[claim]
    result = study.test(run, contrast, kind, design, space, auditory=auditory)
    rows = []
    for u in sorted({*thresholds, *([own] if own != FWE else [])}):
        found = match_regions(study, result, u, space, regions)
        rows.append({"O1 duration": design, "O5 auditory": auditory if kind else "", "T": u, "the paper's T": u == own,
                     **{f"found, O4 ({h})": "{1}/{2}".format(*verdict(claim, found, h)) for h in ("a", "b")
                        if not (h == "a" and claim == "table1-encoding-pictures-loc")}})
    return pd.DataFrame(rows)


def outcome(study, claim, design="impulse", excluded="assumed", auditory="sum"):
    """A claim's outcome under the (a) readings of O1 to O5, for another first-level design (such as
    another event shift), another choice of left-out runs or another auditory score, with the numbers
    behind it."""
    if claim in PRESENCE:
        run, contrast, u, kind, regions = PRESENCE[claim]
        result = study.test(run, contrast, kind, design, "SRI24", auditory=auditory, excluded=excluded)
        if u == FWE:
            u = spm.voxel_threshold(0.05, result["df"], result["resels"], int(result["mask"].sum()))
        found = match_regions(study, result, u, "SRI24", regions)
        name, n, total = verdict(claim, found, "b" if claim == "table1-encoding-pictures-loc" else "a")
        return name, f"{n}/{total}"
    run, contrasts, kind = ABSENCE[claim]
    lowest = 1.0
    for contrast in contrasts:
        table = study.cluster_table(study.test(run, contrast, kind, design, "SRI24", auditory=auditory, excluded=excluded), 3.0, "SRI24")
        lowest = min([lowest, *table.p_FWE])
    return ("not_reproduced" if lowest < 0.05 else "reproduced"), f"p {lowest:.2g}"


def _outcome_job(job):
    return outcome(_context["study"], *job)


def outcomes(study, claims, settings, processes=4):
    """outcome() for each claim (rows) and each setting, a dict name -> (design, excluded) or
    (design, excluded, auditory) (columns)."""
    _context["study"] = study
    jobs = [(c, *setting) for c in claims for setting in settings.values()]
    with get_context("fork").Pool(processes) as pool:
        out = pool.map(_outcome_job, jobs, chunksize=2)
    short = {"reproduced": "yes", "partially_reproduced": "part", "not_reproduced": "no"}
    cells = [f"{short[name]} ({detail})" for name, detail in out]
    n = len(settings)
    return pd.DataFrame([cells[i * n:(i + 1) * n] for i in range(len(claims))], index=claims, columns=list(settings))


def coverage(study, claim, radius=8.0):
    """How much of the sphere around each printed SRI24 peak is in the claim's group mask, and how
    many participants' own masks hold the peak voxel."""
    run, contrast, _, kind, regions = PRESENCE[claim]
    result = study.test(run, contrast, kind, "impulse", "SRI24")
    subjects = study.sample(run)
    if kind:
        g = study.groups(subjects, kind)
        subjects = list(g[g.notna()].index)
    masks = {s: np.isin(np.arange(result["mask"].size), study.runs[s, run]["spaces"]["SRI24"]["voxels"]) for s in subjects}
    mm = np.stack(np.meshgrid(*fm.GRID, indexing="ij")).reshape(3, -1)
    rows = []
    for name, _, sri, _ in regions:
        distance = np.linalg.norm(mm - np.array(sri, float)[:, None], axis=0)
        ball, centre = distance <= radius, int(distance.argmin())
        rows.append({"claim": claim, "region": name, "peak": sri, "analysed": int((ball & result["mask"].ravel()).sum()), "of": int(ball.sum()),
                     "peak in mask": bool(result["mask"].ravel()[centre]), "participants with the peak": f"{sum(bool(m[centre]) for m in masks.values())}/{len(masks)}"})
    return pd.DataFrame(rows)
