"""The criteria of the BOLD claims (claims/dabbagh-2024.yaml) as functions, so that each can be applied to several readings.

Every function takes maps or p-values and returns (outcome, rows); a row is (quantity, measured, paper, tolerance), with
None for the paper's value where the claim prints none. The notebooks apply them to the main analysis and to the variants
in spinal_report.VARIANTS. A variant never decides an outcome: that is the main analysis under the claim's own seed.
"""
import numpy as np
from scipy import stats

import spinal_bold as sb
import spinal_data as sd
import spinal_report as sr

QUADRANTS = {"left dorsal": "dl", "right dorsal": "dr", "left ventral": "vl", "right ventral": "vr"}
HORNS = {"left dorsal": "dh_left", "right dorsal": "dh_right", "left ventral": "vh_left", "right ventral": "vh_right"}


def grade(full, partial):
    return "reproduced" if full else "partially_reproduced" if partial else "not_reproduced"


def fits(rows):
    return all(sr.within(v, paper, tolerance) for _, v, paper, tolerance in rows if paper is not None)


def horn_test(claim, maps, c6, extra=0):
    """randomise in the left dorsal horn of C6: t, uncorrected p, corrected p."""
    return sb.group_test(maps[:, sr.mask("dh_left", "C6", c6)], sr.rng(claim, extra))


def fig3_average(beta, c6, extra=0):
    t, _, p = horn_test("fig3-average-response", beta["average"], c6, extra)
    rows = [("largest t", t.max(), 4.51, 0.45), ("voxels, corrected p < 0.05", int((p < 0.05).sum()), 61, 6.1)]
    return grade((p < 0.05).any() and fits(rows), (p < 0.05).any()), rows


def fig3_days(beta, c6, extra=0):
    rows, on = [], []
    for d, paper in (("01", (3.58, 0.36, 2, 0.2)), ("02", (4.50, 0.45, 48, 4.8))):
        t, _, p = horn_test("fig3-daywise-responses", beta[d], c6, extra)
        rows += [(f"Day {d[1]}, largest t", t.max(), *paper[:2]), (f"Day {d[1]}, voxels", int((p < 0.05).sum()), *paper[2:])]
        on.append((p < 0.05).any())
    return grade(all(on) and fits(rows), any(on)), rows


def fig3_overlap(beta, c6, extra=0):
    one, two = (horn_test("fig3-no-overlap-across-days", beta[d], c6, extra)[2] < 0.05 for d in sd.SESSIONS)
    rows = [("Day 1 voxels", int(one.sum()), None, None), ("Day 2 voxels", int(two.sum()), None, None), ("on both days", int((one & two).sum()), 0, 0)]
    return ("cannot be decided" if not (one.any() and two.any()) else grade(not (one & two).any(), False)), rows


def fig3_caudal(beta, c6, extra=0):
    z = sr.coordinates()[2][sr.mask("dh_left", "C6", c6)]
    one, two = (z[horn_test("fig3-day1-more-caudal", beta[d], c6, extra)[2] < 0.05] for d in sd.SESSIONS)
    rows = [("Day 1 voxels", len(one), None, None), ("Day 1 median z", np.median(one) if len(one) else np.nan, None, None),
            ("Day 2 voxels", len(two), None, None), ("Day 2 median z", np.median(two) if len(two) else np.nan, None, None)]
    if not (len(one) and len(two)):
        return "no voxel to compare", rows
    return grade(one.max() < two.min(), np.median(one) < np.median(two)), rows


def quadrants(voxels, c6):
    """Per segment: voxels once each, sum of the quadrants, and counts by quadrant. `voxels`: boolean over stored voxels."""
    out = {}
    for s in sb.SEGMENTS:
        each = {q: int((voxels & sr.mask(m, s, c6)).sum()) for q, m in QUADRANTS.items()}
        out[s] = dict(once=int((voxels & sr.mask("cord", s, c6)).sum()), total=sum(each.values()), **each)
    return out


def either(judge):
    """A claim judged under reading (a), the quadrant sum, and (b), each voxel once: the better outcome; rows of (a) unless
    only (b) reaches it."""
    (a, rows_a), (b, rows_b) = judge("total"), judge("once")
    order = ["not_reproduced", "partially_reproduced", "reproduced"]
    return (b, rows_b) if order.index(b) > order.index(a) else (a, rows_a)


def fig4_order(got):
    paper = {"C5": (1140, 114), "C6": (674, 67.4), "C7": (604, 60.4), "C8": (62, 6.2)}
    def judge(key):
        rows = [(f"active voxels in {s}", got[s][key], *paper[s]) for s in paper]
        n = [r[1] for r in rows]
        ordered = n[0] > n[1] > n[2] > n[3]
        return grade(ordered and fits(rows), ordered), rows
    return either(judge)


def fig4_left(got):
    def judge(key):
        share = lambda s, q: 100 * got[s][q] / max(got[s][key], 1)
        rows = [("C6 left dorsal (%)", share("C6", "left dorsal"), 61.3, 6.13), ("C6 right dorsal (%)", share("C6", "right dorsal"), 38.4, 3.84),
                ("C5 left dorsal (%)", share("C5", "left dorsal"), 50.1, 5.01), ("C5 right dorsal (%)", share("C5", "right dorsal"), 34.5, 3.45)]
        leads = all(share(s, "left dorsal") > max(share(s, q) for q in list(QUADRANTS)[1:]) for s in ("C5", "C6"))
        second = all(share(s, "left dorsal") > share(s, "right dorsal") > share(s, "left ventral") + share(s, "right ventral") for s in ("C5", "C6"))
        left = [share(s, "left dorsal") for s in ("C6", "C5", "C7", "C8")]
        return grade(leads and second and left[0] > left[1] > max(left[2:]) and fits(rows), leads), rows
    return either(judge)


def fig4_elsewhere(got):
    def judge(key):
        rows = [("C7 right ventral (%)", 100 * got["C7"]["right ventral"] / max(got["C7"][key], 1), 45.4, 4.54),
                ("C8 right dorsal (%)", 100 * got["C8"]["right dorsal"] / max(got["C8"][key], 1), 56.5, 5.65)]
        top = [got[s][q] > max(got[s][o] for o in QUADRANTS if o != q) for s, q in (("C7", "right ventral"), ("C8", "right dorsal"))]
        return grade(all(top) and fits(rows), any(top)), rows
    return either(judge)


def table1_days(each):
    """`each`: quadrants() of Day 1 and of Day 2."""
    def judge(key):
        rows, top = [], []
        for name, got, paper in zip(("Day 1", "Day 2"), each, ((65, 6.5, 83.1, 8.31), (332, 33.2, 66.3, 6.63))):
            c = got["C6"]
            rows += [(f"{name}, active C6 voxels", c[key], *paper[:2]), (f"{name}, left dorsal (%)", 100 * c["left dorsal"] / max(c[key], 1), *paper[2:])]
            top.append(c["left dorsal"] > max(c[q] for q in list(QUADRANTS)[1:]))
        return grade(all(top) and fits(rows), any(top)), rows
    return either(judge)


def horns(voxels, c6):
    return {s: {h: int((voxels & sr.mask(m, s, c6)).sum()) for h, m in HORNS.items()} for s in sb.SEGMENTS}


def fig5a(voxels, c6):
    got = horns(voxels, c6)
    c, every = got["C6"], {h: sum(got[s][h] for s in got) for h in HORNS}
    leads = every["left dorsal"] > max(every[h] for h in list(HORNS)[1:])
    ventral = c["left ventral"] + c["right ventral"]
    full = leads and c["left dorsal"] > 0.5 * sum(c.values()) and 0 < c["right dorsal"] < c["left dorsal"] and ventral == 0
    rows = [(f"all segments, {h}", every[h], None, None) for h in HORNS] + [(f"C6, {h}", c[h], None, None) for h in HORNS]
    return grade(full, leads and c["left dorsal"] > max(c[h] for h in list(HORNS)[1:])), rows


def surface(beta, c6):
    """Group t and the place of every voxel of the dilated C6 mask."""
    from scipy import ndimage
    inside = sr.mask("dilated", "C6", c6)
    x, y, z = sr.coordinates()[:, inside]
    whole = sb.masks()["cord"]
    core = np.stack([ndimage.binary_erosion(whole[:, :, k]) for k in range(whole.shape[2])], axis=2)
    region = np.where(~whole[x, y, z - sb.Z0], "outside", np.where(~core[x, y, z - sb.Z0], "outermost layer", "inside"))
    maps = beta["average"][:, inside]
    return dict(t=stats.ttest_1samp(maps, 0).statistic, region=region, x=x, y=y, z=z, **{q: sr.mask(m, "C6", c6)[inside] for q, m in QUADRANTS.items()})


def fig5b(s, on):
    """`s`: surface(), `on`: active voxels of the same mask."""
    best, out = s["t"].argmax(), s["region"] == "outside"
    dorsal = s["left dorsal"] | s["right dorsal"]
    ventral = int((on & out & (s["left ventral"] | s["right ventral"])).sum())
    full, place = [], []
    for at in (out, out | (s["region"] == "outermost layer")):                       # readings (a) and (b) of the surface
        place.append(bool(at[best] and dorsal[best]))
        full.append(place[-1] and (on & at & s["left dorsal"]).any() and (on & at & s["right dorsal"]).any() and ventral == 0)
    rows = [("largest t", s["t"][best], None, None), ("its z", s["z"][best], None, None), ("active outside, left dorsal", int((on & out & s["left dorsal"]).sum()), None, None),
            ("active outside, right dorsal", int((on & out & s["right dorsal"]).sum()), None, None), ("active outside, ventral", ventral, None, None)]
    return grade(any(full), any(place)), rows


# ---------------------------------------------------------------- reliability

ICC_PAPER = {
    "table1-icc-dorsal-horn-poor": {("beta", "peak"): (0.20, 0.28), ("beta", "top 10%"): (0.20, 0.28), ("beta", "average"): (0.03, 0.30),
                                    ("z", "peak"): (0.24, 0.27), ("z", "top 10%"): (0.17, 0.29), ("z", "average"): (0.10, 0.29)},
    "table1-icc-dilated-dorsal-fair": {("beta", "peak"): (0.53, 0.19), ("beta", "top 10%"): (0.59, 0.17), ("beta", "average"): (0.23, 0.28)},
    "table1-icc-ventral-horn-poor": {("beta", "peak"): (0.18, 0.28), ("beta", "top 10%"): (0.17, 0.29), ("beta", "average"): (0.17, 0.28)},
    "table1-icc-dilated-ventral": {("beta", "peak"): (0.53, 0.28), ("beta", "top 10%"): (0.45, 0.16), ("beta", "average"): (0.41, 0.23)},
    "contralateral-regressor-no-icc-gain": {("beta", "peak"): (0.11, 0.29), ("beta", "top 10%"): (0.08, 0.29), ("beta", "average"): (-0.07, 0.30),
                                            ("z", "peak"): (0.11, 0.30), ("z", "top 10%"): (0.06, 0.30), ("z", "average"): (0.025, 0.305)},
}
TOP = ("beta", "top 10%")


def icc_rows(claim, pairs, region, c6):
    """`pairs`: {kind: (Day 1 maps, Day 2 maps)}."""
    inside = sr.mask(region, "C6", c6)
    got = {(kind, m): v for kind, (a, b) in pairs.items() for m, v in sr.iccs(a, b, inside).items()}
    return got, [(f"{kind}, {m}", got[kind, m], *paper) for (kind, m), paper in ICC_PAPER[claim].items()]


def icc_poor(claim, pairs, region, c6):
    got, rows = icc_rows(claim, pairs, region, c6)
    tops = [v for (kind, m), v in got.items() if m == "top 10%" and (kind, m) in ICC_PAPER[claim]]
    return grade(all(r[1] < 0.4 for r in rows) and fits(rows), all(v < 0.4 for v in tops)), rows


def icc_dilated_dorsal(pairs, c6):
    got, rows = icc_rows("table1-icc-dilated-dorsal-fair", pairs, "dl", c6)
    horn = sr.iccs(*pairs["beta"], sr.mask("dh_left", "C6", c6))
    above = {m: got["beta", m] > horn[m] for m in sr.MEASURES}
    return grade(got[TOP] >= 0.4 and all(above.values()) and fits(rows), above["top 10%"]), rows


def icc_dilated_ventral(pairs, c6):
    got, rows = icc_rows("table1-icc-dilated-ventral", pairs, "vr", c6)
    horn = sr.iccs(*pairs["beta"], sr.mask("vh_right", "C6", c6))
    above = {m: got["beta", m] > horn[m] for m in sr.MEASURES}
    return grade(all(above.values()) and fits(rows), above["top 10%"]), rows


def higher(after, before):
    return sd.BANDS.index(sd.band(after)) > sd.BANDS.index(sd.band(before))


def contralateral(without, pairs, c6):
    claim = "contralateral-regressor-no-icc-gain"
    got, rows = icc_rows(claim, pairs, "dh_left", c6)
    before, _ = icc_rows(claim, without, "dh_left", c6)
    return grade(not any(higher(got[k], before[k]) for k in got) and fits(rows), not higher(got[TOP], before[TOP])), rows


def split_half(pairs, c6, paper):
    """`pairs`: per day, the two beta maps. Mean over the days of the ICC of each measure."""
    inside = sr.mask("dh_left", "C6", c6)
    each = [sr.iccs(a, b, inside) for a, b in pairs]
    return [(m, np.mean([e[m] for e in each]), *paper[m]) for m in sr.MEASURES]


def odd_even(pairs, c6):
    rows = split_half(pairs, c6, {"peak": (0.63, 0.16), "top 10%": (0.69, 0.14), "average": (0.52, 0.19)})
    return grade(rows[1][1] >= 0.6 and rows[2][1] >= 0.4 and fits(rows), rows[1][1] >= 0.4), rows


def early_late(pairs, c6):
    rows = split_half(pairs, c6, {"peak": (0.31, 0.25), "top 10%": (0.36, 0.23), "average": (-0.003, 0.307)})
    return grade(all(r[1] < 0.4 for r in rows) and fits(rows), rows[1][1] < 0.4), rows


def dice_group(beta, c6, extra=0):
    one, two = (horn_test("dice-group-level", beta[d], c6, extra)[1] for d in sd.SESSIONS)
    a, b = (np.nan_to_num(sb.dice(one < limit, two < limit)) for limit in (0.01, 0.05))
    rows = [("Dice, p < 0.01", a, 0.009, 0.0009), ("Dice, p < 0.05", b, 0.26, 0.026)]
    return grade(fits(rows), a < b < 0.5), rows


def dice_single(zmap, c6):
    inside = sr.mask("dh_left", "C6", c6)
    on = [np.abs(zmap[d][:, inside]) > 1.96 for d in sd.SESSIONS]
    each = np.nan_to_num([sb.dice(a, b) for a, b in zip(*on)])
    days, overlap = on[0].any(1).astype(int) + on[1].any(1), (on[0] & on[1]).any(1)
    results = []
    for who in (days == 2, days >= 1):                                                # readings (a) and (b)
        rows = [("participants with active voxels", int(who.sum()), 35, 3.5), ("with overlap", int(overlap.sum()), 5, 0.5),
                ("mean Dice, active", each[who].mean(), 0.05, 0.005), ("mean Dice, overlap", each[overlap].mean() if overlap.any() else np.nan, 0.33, 0.033)]
        results.append((grade(fits(rows), overlap.sum() < who.sum() / 2), rows))
    return results[1] if results[1][0] == "reproduced" else results[0]


# ---------------------------------------------------------------- correlations over participants

def correlations(pairs, bold, effect, needed=None):
    """`pairs`: (name, participants' row numbers, values, direction, (r of beta, r of z)). `bold(kind)`: one value per participant.
    `effect`: True when the paper finds the correlations (reproduced: all p < 0.05 and r within 10%; partial: at least
    `needed`), False for a claim of absence (reproduced: none has p < 0.05)."""
    rows, ps = [], []
    for name, index, values, direction, printed in pairs:
        for kind, paper in zip(("beta", "z"), printed):
            r, p = stats.pearsonr(values, bold(kind)[index], alternative=direction)
            rows.append((f"r of {name} and {kind} (p {p:.3f})", r, paper, abs(paper) / 10))
            ps.append(p)
    hits = sum(p < 0.05 for p in ps)
    return (grade(hits == len(ps) and fits(rows), hits >= needed) if effect else grade(hits == 0, False)), rows


# ---------------------------------------------------------------- Combined Runs

def combined_stronger(combined, single, c6, extra=0):
    rows, sig, more = [], {}, {}
    for d, label, paper in (("average", "average", (6.64, 0.66, 331, 33.1)), ("01", "Day 1", (4.77, 0.48, 94, 9.4)), ("02", "Day 2", (5.55, 0.56, 285, 28.5))):
        (t, _, p), (t1, _, p1) = (horn_test("combined-runs-stronger-response", b[d], c6, extra) for b in (combined, single))
        rows += [(f"{label}, largest t", t.max(), *paper[:2]), (f"{label}, voxels", int((p < 0.05).sum()), *paper[2:])]
        sig[d], more[d] = (p < 0.05).any(), t.max() > t1.max() and (p < 0.05).sum() > (p1 < 0.05).sum()
    return grade(all(sig.values()) and all(more.values()) and fits(rows), more["average"]), rows


def combined_overlap(beta, c6, extra=0, n_perm=5000):
    (_, u1, p1), (_, u2, p2) = (sb.group_test(beta[d][:, sr.mask("dh_left", "C6", c6)], sr.rng("combined-runs-overlap", extra), n_perm) for d in sd.SESSIONS)
    shared = int(((p1 < 0.05) & (p2 < 0.05)).sum())
    values = {"(a) corrected p < 0.05": sb.dice(p1 < 0.05, p2 < 0.05), "(b) uncorrected p < 0.05": sb.dice(u1 < 0.05, u2 < 0.05),
              "(c) uncorrected p < 0.01": sb.dice(u1 < 0.01, u2 < 0.01)}
    values = {k: np.nan_to_num(v) for k, v in values.items()}
    rows = [("voxels on both days", shared, 94, 9.4)] + [(f"Dice {k}", v, 0.80, 0.08) for k, v in values.items()]
    return grade(sr.within(shared, 94, 9.4) and any(sr.within(v, 0.80, 0.08) for v in values.values()), shared > 0), rows


def combined_no_gain(after, before, paper):
    """`after`, `before`: ICC by measure, in the Combined Runs and the Reliability Run."""
    rows = [(k, after[k], *paper[k]) for k in paper]
    poor = all(v < 0.4 for k, v in after.items() if k.startswith(("beta", "z")))
    return grade(not any(higher(after[k], before[k]) for k in paper) and poor and fits(rows), after["beta, top 10%"] < 0.4), rows


# ---------------------------------------------------------------- printing

def show(results, check=None):
    """One line per variant: the outcome the criterion gives and the values behind it. `results`: {variant: (outcome, rows)}.
    `check`: (outcome, rows) of the main reading without spinal_report.DOUBTFUL."""
    def line(name, outcome, rows):
        values = "; ".join(f"{q} {v:d}" if isinstance(v, (int, np.integer)) else f"{q} {v:.3f}" for q, v, *_ in rows)
        print(f"  {name:20s} {outcome:21s} {values}")
    print("the criterion under each reading (the main one decides)")
    for name, result in results.items():
        line(name, *result)
    if check:
        print("check, the main reading without the participant whose cord is hardly found in two slices of C6")
        line(sr.CHECK, *check)
