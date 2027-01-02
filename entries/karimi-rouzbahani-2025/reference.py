"""The packages PySpi v1.1.0 calls, run on one epoch, to check pairwise.py against them.

cdt 0.5.23 gives ANM, IGCI, CDS and RECI, and spectral_connectivity 1.1.2 gives GD, PSI, DTF, DCOH, PDCOH
and SGC. They are called as PySpi v1.1.0 calls them (pyspi/statistics/causal.py and spectral.py), including
its replacement of cdt's ANM score. Two things are adapted to current releases and change no formula. cdt's
package file imports torch, which these four scores do not use, so their files are loaded without it; and
numpy.in1d, which spectral_connectivity calls for GD, is now numpy.isin.

scikit-learn's GaussianProcessRegressor used a fixed kernel (constant 1, RBF of length 1) when none was given,
in every release up to 1.8, and so in those that existed when the paper was written. Newer releases fit the
default kernel. The fixed one is therefore passed by name.
"""
import importlib.util
import pathlib
import sys
import types

import numpy as np

np.in1d = np.isin
_root = pathlib.Path(importlib.util.find_spec("cdt").origin).parent
for _n in ("cdt", "cdt.causality", "cdt.causality.pairwise"):
    _m = types.ModuleType(_n)
    _m.__path__ = [str(_root.joinpath(*_n.split(".")[1:]))]
    sys.modules[_n] = _m
_m = types.ModuleType("cdt.causality.pairwise.model")      # the base class, which only loops over pairs
_m.PairwiseModel = object
sys.modules[_m.__name__] = _m

import spectral_connectivity as sc  # noqa: E402
from cdt.causality.pairwise.ANM import normalized_hsic  # noqa: E402
from cdt.causality.pairwise.CDS import CDS  # noqa: E402
from cdt.causality.pairwise.IGCI import IGCI  # noqa: E402
from cdt.causality.pairwise.RECI import RECI  # noqa: E402
from sklearn.gaussian_process import GaussianProcessRegressor  # noqa: E402
from sklearn.gaussian_process.kernels import RBF, ConstantKernel  # noqa: E402

MEASURES = ["ANM", "IGCI", "CDS", "RECI", "GD", "PSI", "DTF", "DCOH", "PDCOH", "SGC"]
BIVARIATE = {"DTF": "directed_transfer_function", "DCOH": "directed_coherence", "PDCOH": "partial_directed_coherence"}


def packages(z):
    """{measure: (source, target) matrix} of the normalised epoch z (contacts, samples); GD and PSI absolute."""
    n = len(z)
    R = {m: np.full((n, n), np.nan) for m in MEASURES}
    spectrum = lambda v: sc.Connectivity.from_multitaper(sc.Multitaper(v.T, sampling_frequency=1))
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            x, y = z[i][:, None], z[j][:, None]
            kernel = ConstantKernel(1.0, "fixed") * RBF(1.0, "fixed")
            gp = GaussianProcessRegressor(kernel=kernel, random_state=42).fit(x, y)
            R["ANM"][i, j] = normalized_hsic(gp.predict(x).reshape(-1, 1) - y, x)
            R["IGCI"][i, j] = np.squeeze(IGCI().predict_proba((x, y)))
            R["CDS"][i, j] = CDS().cds_score(x, y)
            R["RECI"][i, j] = RECI().b_fit_score(x, y)
            c = spectrum(z[[i, j]])
            f = (c.frequencies > 0) & (c.frequencies < .5)
            for m, k in BIVARIATE.items():                  # entry [0, 1] is (target, source)
                R[m][j, i] = np.nanmean(getattr(c, k)()[0, f, 0, 1])
    c = spectrum(z)
    kw = dict(frequencies_of_interest=[0, .5], frequency_resolution=.01)
    R["PSI"] = np.abs(c.phase_slope_index(**kw)[0])
    R["GD"] = np.abs(c.group_delay(**kw)[0][0])
    f = (c.frequencies >= 1e-5) & (c.frequencies <= .5)
    R["SGC"] = np.nanmean(c.pairwise_spectral_granger_prediction()[0, f], 0).T
    return R
