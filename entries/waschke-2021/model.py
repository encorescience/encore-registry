"""From the single-trial measures of `mavis.exponents` to the quantities the claims are judged on.

`Study` holds, for one reading of the spectra, the table of trials that the main script builds
(MAVIS_reproduce_EEG_tracking_results.m): trials without a spectrum, or with R2 below 0.2 at any electrode,
are dropped at all electrodes.
"""

import numpy as np

from mavis import CENTRAL, OCCIPITAL
from stats import Mixed, coef, resid, z

RADIUS_MM = 95.0     # a variant: current density for positions in mm, the unit FieldTrip assumes ("assuming uV and mm",
                     # ft_scalpcurrentdensity.m); the authors' deposited spectra are in units of a sphere of radius 1


class Study:
    def __init__(self, features, stim, names, reading="main", alpha="script", radius=1.0):
        """`alpha`: script (peak height, else mean linear power, 8 to 12 Hz), wide (peaks from 7 to 13 Hz), or
        one scale (the substitute in log10 units above the aperiodic fit). `radius`: unit of the current density."""
        self.names, self.reading = names, reading
        self.c = [names.index(n) for n in CENTRAL]
        self.o = [names.index(n) for n in OCCIPITAL]
        self.sub, self.dropped = [], []
        for f in features:
            r, t, (aud, vis) = f[reading], f["trials"], stim[f["s"]]
            none = np.isnan(r["exp"]).any(1)
            poor = (r["r2"] < 0.2).any(1)
            k = ~(none | poor)
            self.dropped.append((f["s"], len(t), int(none.sum()), int((poor & ~none).sum()), int(k.sum())))
            peak = r["alpha_peak_wide"] if alpha == "wide" else r["alpha_peak"]
            fill = r["alpha_rel"] if alpha == "one scale" else r["alpha_lin"] / radius ** 4
            self.sub.append(dict(
                s=f["s"], exp=r["exp"][k].astype(float), r2=r["r2"][k], att=t.attention.values[k].astype(float),
                trial=t.trial.values[k].astype(float), correct=np.where(t.correct.values[k], 1.0, -1.0),
                rt=t.rt.values[k], aud=aud[k], vis=vis[k], rest=r["rest"], md=t.md.values[k],
                alpha=np.where(np.isnan(peak[k]), fill[k], peak[k]).astype(float), peak=peak[k].astype(float),
                low=r["low"][k].astype(float),
                low_script=np.where(np.isnan(r["low_peak"][k]), r["low_wide"][k], r["low_peak"][k]).astype(float)))

    def _split(self, values, s):
        return np.stack([values[s["att"] == a].mean(0) for a in (-1, 1)])

    def attention_residuals(self, measure="exp"):
        """participants x (auditory, visual) x electrodes."""
        out = []
        for s in self.sub:
            if measure == "exp":
                q = np.column_stack([resid(s["exp"][:, e], s["aud"], s["vis"], s["alpha"][:, e], s["trial"]) for e in range(64)])
            elif measure == "alpha":
                q = np.column_stack([resid(s["alpha"][:, e], s["exp"][:, e], s["trial"], s["aud"], s["vis"]) for e in range(64)])
            elif measure == "alpha, exponent only":
                q = np.column_stack([resid(s["alpha"][:, e], s["exp"][:, e]) for e in range(64)])
            out.append(self._split(q, s))
        return np.array(out)

    def attention_betas(self):
        """The main script's attention coefficients (visual minus auditory): exponent, alpha power."""
        E, A = [], []
        for s in self.sub:
            t = z(s["trial"]); a = s["att"]
            E.append([coef(s["exp"][:, e], z(s["vis"]), z(s["aud"]), z(s["alpha"][:, e]), t, t * a, a)[-1] for e in range(64)])
            A.append([coef(z(s["alpha"][:, e]), z(s["vis"]), z(s["aud"]), z(s["exp"][:, e]), t, t * a, a)[-1] for e in range(64)])
        return np.array(E), np.array(A)

    def betas(self, which, attention=None, form="a", interaction=False):
        """Single-subject tracking betas, participants x electrodes. `attention`: None, -1 or 1; `form` a: the
        first regression within the trials of that condition; b: over all trials (main script)."""
        out = []
        for s in self.sub:
            other = s["vis"] if which == "aud" else s["aud"]
            inn = np.ones(len(s["att"]), bool) if attention is None else s["att"] == attention
            fit = inn if form == "a" else np.ones(len(inn), bool)
            cols = [other[fit], s["trial"][fit]]
            if attention is None or form == "b":
                cols.append(s["att"][fit])
            if interaction:
                cols.append((other * s["att"])[fit])
            x = z(s[which][inn])
            row = []
            for e in range(64):
                q = resid(s["exp"][fit, e], *cols)
                row.append(float(x @ z(q[inn[fit]]) / (len(x) - 1)))
            out.append(row)
        return np.array(out)

    def table(self):
        """The pooled table of MAVIS_prepare_table.m, less the columns that differ by electrode."""
        cat = lambda k: np.concatenate([s[k] for s in self.sub])
        d = dict(sub=np.repeat(np.arange(len(self.sub)), [len(s["att"]) for s in self.sub]),
                 aud=z(np.concatenate([z(s["aud"]) for s in self.sub])), vis=z(np.concatenate([z(s["vis"]) for s in self.sub])),
                 att=z(cat("att")), trial=cat("trial"), correct=cat("correct"))
        d.update({k: np.concatenate([s[k] for s in self.sub]) for k in ("exp", "peak", "low", "low_script")})
        d["rest"] = z(np.concatenate([np.repeat(s["rest"][None], len(s["att"]), 0) for s in self.sub]))
        return d

    def tracking(self, d, e, terms="attention", scaled=False):
        """The tracking model at one electrode. `terms`: attention, none (no interactions) or performance."""
        one = np.ones(len(d["sub"])); a, v, t = d["aud"], d["vis"], d["att"]
        y, trial = (z(d["exp"][:, e]), z(d["trial"])) if scaled else (d["exp"][:, e], d["trial"])
        X = dict(const=one, aud=a, vis=v, att=t, trial=trial, rest=d["rest"][:, e])
        if terms != "none":
            X.update(aud_att=a * t, vis_att=v * t)
        if terms == "performance":
            X.update(correct=d["correct"], aud_correct=a * d["correct"], vis_correct=v * d["correct"])
        return Mixed(y, np.column_stack(list(X.values())), np.column_stack([one, t]), d["sub"], X)

    def inverted(self, d, e, target, predictor, keep):
        """Stimulus exponent ~ predictor * attention + the other exponent + trial + rest + (1 + attention | sub)."""
        one = np.ones(keep.sum()); t = d["att"][keep]; q = z(predictor[keep])
        other = d["vis" if target == "aud" else "aud"][keep]
        X = dict(const=one, pred=q, att=t, other=other, trial=d["trial"][keep], rest=d["rest"][keep, e], inter=q * t)
        return Mixed(d[target][keep], np.column_stack(list(X.values())), np.column_stack([one, t]), d["sub"][keep], X)
