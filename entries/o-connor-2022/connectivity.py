"""Group measures for O'Connor et al. (2022): network connectomes, seed maps, graphs and spectra.

Every function takes the run summaries made by mesoscale.process. "M" and "O" numbers are those of
the claims file's header. A `Reading` names one choice for each detail the paper leaves open; its
defaults are the readings the claims file marks (a), or the nearest that can be run.

- O2. The dorsal projection has 30 areas per hemisphere in the nine networks, 60 over both, as many
  as the paper gives "per hemisphere"; leaving out four gives its 56. So the regions here are the 60
  minus the two smallest areas of each hemisphere (VISpl and AUDv), both hemispheres kept apart.
  `lr="mean"` averages each region over the hemispheres (O2 b).
- Graphs need the same nodes in every graph. The nodes are the regions with enough tissue in every
  session (an assumption: the paper had all 56 in view); `nodes="own"` uses each run's own regions.
- Welch's t-test with Bonferroni correction (Figure 6 legend, M7).
"""
from dataclasses import dataclass, replace
from functools import lru_cache

import networkx as nx
import numpy as np
import pandas as pd
from scipy import stats

from mesoscale import BANDS, NETWORKS, SEEDS

GROUPS = ("SLC anest", "SLC awake", "PV", "SOM", "VIP")
AWAKE = GROUPS[1:]
NETS = tuple(NETWORKS)
SMALLEST = ("VISpl", "AUDv")
MEASURES = ("efficiency", "transitivity", "modularity", "cpl")
FAMILY = {"panel": {"wake": 6, "type": 20}, "band": {"wake": 3, "type": 10},
          "figure": {"wake": 104, "type": 104}}   # O7 a, b, c: numbers of comparisons


@dataclass(frozen=True)
class Reading:
    signal: str = "main"         # O3, O4, O5 and the mask: a key of mesoscale.VARIANTS
    lr: str = "apart"            # O2
    nodes: str = "common"
    runs: str = "main"           # O16 and the SLC mice: main, all_slc, low_motion
    unit: str = "run"            # O6: run or mouse
    family: str = "panel"        # O7
    threshold: str = "own"       # O8: own or pooled
    strength: str = "abs"        # O9: abs or signed
    community: str = "greedy"    # O10: greedy, louvain or allen
    path: str = "mean_lcc"       # O11: mean_lcc, mean_pairs, connected or median_lcc
    seed: str = "pixel"          # O12: pixel or region
    places: str = "networks"     # O13: networks or midpoint
    average: str = "r"           # O14: r or z


BASE = Reading()
SIGNAL = {"dF/F (O3 b)": dict(signal="dff"), "order 2 zero-phase filter (O4 b)": dict(signal="filter_b"),
          "global signal after the filter (O5)": dict(signal="gsr_after"),
          "every pixel in the frame (mask)": dict(signal="frame")}
RUNS = {"SLC03 and SLC08 included": dict(runs="all_slc"),
        "without the 4 runs of most motion (O16 b)": dict(runs="low_motion")}
MAP_READINGS = {"main": {}, **SIGNAL, **RUNS, "region-mean seed (O12 b)": dict(seed="region"),
                "halves at the midpoint (O13 b)": dict(places="midpoint"),
                "maps averaged as z (O14 b)": dict(average="z")}
NET_READINGS = {"main": {}, **SIGNAL, **RUNS, "hemispheres averaged (O2 b)": dict(lr="mean")}
GRAPH_READINGS = {
    "main": {}, **SIGNAL, **RUNS, "hemispheres averaged (O2 b)": dict(lr="mean"),
    "each run's own regions": dict(nodes="own"), "one graph per mouse (O6 b)": dict(unit="mouse"),
    "Bonferroni within a band (O7 b)": dict(family="band"),
    "Bonferroni over the figure (O7 c)": dict(family="figure"),
    "pooled threshold (O8 b)": dict(threshold="pooled"), "signed strength (O9 b)": dict(strength="signed"),
    "Louvain communities (O10 b)": dict(community="louvain"),
    "Allen networks as communities (O10 c)": dict(community="allen"),
    "CPL median of means (O11 b)": dict(path="median_lcc"),
    "CPL over joined pairs (O11 ii)": dict(path="mean_pairs"),
    "CPL of connected graphs only (O11 iii)": dict(path="connected")}


def reading(**change):
    return replace(BASE, **change)


def group_of(session):
    s, state = session.split("_")
    return f"SLC {state}" if s.startswith("SLC") else s[:3].rstrip("0123456789")


def fisher(r):
    with np.errstate(all="ignore"):
        return np.arctanh(np.clip(r, -0.999999, 0.999999))


def nanmean(a, axis=0):
    a = np.asarray(a, float)
    n = np.isfinite(a).sum(axis)
    return np.where(n > 0, np.nansum(a, axis) / np.maximum(n, 1), np.nan)


def welch(a, b, m=1):
    """Welch's t-test: difference of means, its 95% interval, t, p and p x m (Bonferroni)."""
    a, b = (np.asarray(v, float) for v in (a, b))
    a, b = a[np.isfinite(a)], b[np.isfinite(b)]
    r = stats.ttest_ind(a, b, equal_var=False)
    ci = r.confidence_interval()
    return dict(diff=a.mean() - b.mean(), low=ci.low, high=ci.high, t=r.statistic, df=r.df,
                p=r.pvalue, p_corr=min(1.0, r.pvalue * m), n=(len(a), len(b)))


class Study:
    """All run summaries, with the group measures under any reading."""

    def __init__(self, runs, atlas):
        self.runs = sorted(runs, key=lambda o: (o["session"], o["run"]))
        self.atlas = atlas
        self.names = [r[:-2] for r in atlas["regions"]]
        self.net = np.array(atlas["network"])
        self.half = len(self.names) // 2
        have = {}
        for o in self.runs:
            have.setdefault(o["session"][:5], set()).add(o["session"][6:])
        self.unpaired = {m for m, v in have.items() if m.startswith("SLC") and len(v) < 2}
        paired = [o for o in self.runs if o["session"][:5] not in self.unpaired]
        self.most_motion = {(o["session"], o["run"])
                            for o in sorted(paired, key=lambda o: -o["fd_mean"])[:4]}
        self.sets = {"all_slc": self.runs, "main": paired,
                     "low_motion": [o for o in paired
                                    if (o["session"], o["run"]) not in self.most_motion]}

    def select(self, R, group=None):
        return [o for o in self.sets[R.runs] if group is None or group_of(o["session"]) == group]

    # ---------------------------------------------------------- connectomes
    def _conn(self, o, R, band):
        return o["conn" if R.lr == "apart" else "conn_lr"][R.signal, band]

    def _keep(self, R):
        names = np.array(self.names if R.lr == "apart" else self.names[:self.half])
        return ~np.isin(names, SMALLEST)

    @lru_cache(None)
    def networks(self, R, band, group):
        """Runs x 9 x 9 network values: mean Fisher z over the region pairs (M4)."""
        net = self.net if R.lr == "apart" else self.net[:self.half]
        keep, out = self._keep(R), []
        for o in self.select(R, group):
            z = fisher(self._conn(o, R, band)).astype(float)
            np.fill_diagonal(z, np.nan)
            z[~keep] = np.nan
            z[:, ~keep] = np.nan
            out.append([[nanmean(z[np.ix_(net == a, net == b)].ravel()) for b in NETS] for a in NETS])
        return np.array(out, float)

    def network_table(self, R, band, group):
        return nanmean(self.networks(R, band, group))

    @lru_cache(None)
    def nodes(self, R):
        """Regions present in every session (tissue mask, or the frame mask for that variant)."""
        mask = "frame" if R.signal == "frame" else "tissue"
        ok = np.all([o["has_region"][mask] for o in self.select(R)], 0)
        if R.lr == "mean":
            ok = np.all([o["has_region"][mask][:self.half] | o["has_region"][mask][self.half:]
                         for o in self.select(R)], 0)
        return ok & self._keep(R)

    # ---------------------------------------------------------- graphs
    @lru_cache(None)
    def matrices(self, R, band):
        """[(group, mouse, connectome)]: one per run, or per mouse and state from the mean z."""
        ok, out = self.nodes(R), []
        for o in self.select(R):
            C = self._conn(o, R, band)
            k = ok if R.nodes == "common" else self._keep(R) & np.isfinite(C).any(0)
            out.append((group_of(o["session"]), o["session"], C[np.ix_(k, k)].astype(float), k))
        if R.unit == "mouse":
            by = {}
            for g, s, C, k in out:
                by.setdefault((g, s), []).append((fisher(C), k))
            out = [(g, s, np.tanh(np.mean([c for c, _ in v], 0)), v[0][1]) for (g, s), v in by.items()]
        return out

    @lru_cache(None)
    def graphs(self, R, band, pct=60):
        """Graph measures of every connectome (M6), as a table."""
        R = replace(R, family="panel")
        mats = self.matrices(replace(R, threshold="own", strength="abs", community="greedy",
                                     path="mean_lcc"), band)
        value = np.abs if R.strength == "abs" else np.asarray
        cut = None
        if R.threshold == "pooled":
            cut = np.percentile(np.concatenate([value(C[np.triu_indices(len(C), 1)])
                                                for _, _, C, _ in mats]), pct)
        net = self.net if R.lr == "apart" else self.net[:self.half]
        rows = []
        for i, (g, s, C, k) in enumerate(mats):
            rows.append(dict(group=g, session=s, **measures(
                value(C), pct, cut, R.community, R.path, net[k], seed=i)))
        return pd.DataFrame(rows)

    # ---------------------------------------------------------- seed maps
    @lru_cache(None)
    def seed_maps(self, R, band, seed, group, kind="r"):
        """Runs x pixels: the map of each run."""
        i = SEEDS.index(seed)
        key = {"r": "seed_r" if R.seed == "pixel" else "seed_r_region", "cov": "seed_cov"}[kind]
        return np.array([o[key][R.signal, band][i] for o in self.select(R, group)], float)

    @lru_cache(None)
    def seed_map(self, R, band, seed, group, kind="r"):
        """Group map: the mean over runs, of pixels on tissue in at least half of them (M5)."""
        m = self.seed_maps(R, band, seed, group, kind)
        n = np.isfinite(m).mean(0)
        v = np.tanh(nanmean(fisher(m))) if R.average == "z" and kind == "r" else nanmean(m)
        return np.where(n >= 0.5, v, np.nan)

    @lru_cache(None)
    def place(self, R, seed, name):
        """Pixels of a place in a map (O13)."""
        A = self.atlas
        s = A["seeds"][seed]
        if name == "seed":
            return s["region"]
        if name == "homologue":
            return s["homologue"]
        net_of = {a: n for n, v in NETWORKS.items() for a in v}
        net = np.array([net_of.get(a, "") for a in A["pix_area"]])
        if name == "visual":
            return net == "V"
        lo, hi = A["pix_ap"].min(), A["pix_ap"].max()
        front = (np.isin(net, ["M", "AC", "PL"]) if R.places == "networks"
                 else A["pix_ap"] < (lo + hi) / 2)
        back = (np.isin(net, ["V", "RS", "PPA"]) if R.places == "networks"
                else A["pix_ap"] >= (lo + hi) / 2)
        if name == "lateral anterior":
            if R.places == "networks":
                m = net == "M"
            else:
                lat = np.abs(A["pix_ml"])
                m = front & (lat > np.median(lat[front]))
        else:
            m = {"anterior": front, "posterior": back}[name]
        return m & ~s["region"] & ~s["homologue"]

    def at(self, R, m, seed, name):
        return float(np.nanmean(m[..., self.place(R, seed, name)]))

    def region_values(self, m):
        """Mean of a map in each region (NaN where the map has fewer than 5 pixels)."""
        out = []
        for k in self.atlas["member"]:
            v = m[k]
            out.append(np.nanmean(v) if np.isfinite(v).sum() >= 5 else np.nan)
        return np.array(out)

    def seed_regions(self, seed):
        """Regions (both hemispheres) that make up a seed."""
        area = {"retrosplenial": NETWORKS["RS"], "somatosensory": ["SSp-bfd"], "visual": ["VISp"]}[seed]
        return np.isin(self.names, area)

    def symmetry(self, m, seed):
        """Pearson's r between left and right region means, the seed's own pairs left out."""
        v, own = self.region_values(m), self.seed_regions(seed)[:self.half]
        a, b = v[:self.half][~own], v[self.half:][~own]
        ok = np.isfinite(a) & np.isfinite(b)
        return stats.pearsonr(a[ok], b[ok])

    def bilateral(self, R, m, seed):
        """fig4-seed-maps-bilateral, both conditions for one state map."""
        v, own = self.region_values(m), self.seed_regions(seed)
        rest = np.nanmean(v[~own])
        s, h = self.at(R, m, seed, "seed"), self.at(R, m, seed, "homologue")
        r, p = self.symmetry(m, seed)
        return dict(at_seed=s, at_homologue=h, rest=rest, r=r, p=p,
                    peaks=s > rest and h > rest, symmetric=r > 0 and p < 0.05)

    def by_mouse(self, R, band, seed, name, kind="r"):
        """Awake minus anesthetized at a place, for each mouse imaged in both states."""
        out = {}
        for state in ("awake", "anest"):
            for o, m in zip(self.select(R, f"SLC {state}"),
                            self.seed_maps(R, band, seed, f"SLC {state}", kind)):
                out.setdefault(o["session"][:5], {}).setdefault(state, []).append(self.at(R, m, seed, name))
        return {k: np.mean(v["awake"]) - np.mean(v["anest"]) for k, v in out.items() if len(v) == 2}

    # ---------------------------------------------------------- spectra
    @lru_cache(None)
    def spectra(self, R, group, signal="main", norm="low"):
        """Runs x frequency: power averaged over regions, divided by the group's mean low-frequency
        power (M9). O15: `low` is the lowest bin at or above 0.008 Hz, `band` the infra-slow mean."""
        f = self.runs[0]["freq"]
        keep = self._keep(BASE)
        P = np.array([nanmean(o["power"][signal][:, keep], 1) for o in self.select(R, group)])
        mean = P.mean(0)
        lo, hi = BANDS["infraslow"]
        if norm == "low":
            return P / mean[np.flatnonzero(f >= lo)[0]]
        return P / mean[(f >= lo) & (f <= hi)].mean()


def measures(C, pct, cut=None, community="greedy", path="mean_lcc", nets=None, seed=0):
    """Binarize at a percentile of the off-diagonal values and compute the four measures (M6)."""
    v = C[np.triu_indices(len(C), 1)]
    A = C >= (np.percentile(v, pct) if cut is None else cut)
    np.fill_diagonal(A, False)
    G = nx.from_numpy_array(A.astype(int))
    parts = sorted(nx.connected_components(G), key=len, reverse=True)
    if community == "greedy":
        com = nx.community.greedy_modularity_communities(G)
    elif community == "louvain":
        com = nx.community.louvain_communities(G, seed=seed)
    else:
        com = [set(np.flatnonzero(nets == n)) for n in np.unique(nets)]
    H = G.subgraph(parts[0])
    if path == "mean_lcc":
        cpl = nx.average_shortest_path_length(H)
    elif path == "connected":
        cpl = nx.average_shortest_path_length(G) if len(parts) == 1 else np.nan
    else:
        n = G if path == "mean_pairs" else H
        d = [[x for j, x in row.items() if j != i] for i, row in nx.all_pairs_shortest_path_length(n)]
        cpl = (np.mean(np.concatenate([np.array(x, float) for x in d])) if path == "mean_pairs"
               else np.median([np.mean(x) for x in d]))
    return dict(efficiency=nx.global_efficiency(G), transitivity=nx.transitivity(G),
                modularity=nx.community.modularity(G, com), cpl=cpl, components=len(parts),
                density=nx.density(G))


def components(C, pct):
    """Connected components of a connectome binarized at a percentile."""
    A = C >= np.percentile(C[np.triu_indices(len(C), 1)], pct)
    np.fill_diagonal(A, False)
    return nx.number_connected_components(nx.from_numpy_array(A.astype(int)))


def random_measures(n_nodes, count, pct, rng, community="greedy", path="mean_lcc", nets=None):
    """M8: connectomes with edges from a normal distribution truncated to -1..1, binarized and
    measured as the data are. Its mean 0 and spread 0.3 cannot change the graphs, as the threshold
    is a percentile of each matrix."""
    rows = []
    for k in range(count):
        C = np.zeros((n_nodes, n_nodes))
        i = np.triu_indices(n_nodes, 1)
        C[i] = stats.truncnorm.rvs(-1 / 0.3, 1 / 0.3, scale=0.3, size=len(i[0]), random_state=rng)
        rows.append(measures(C + C.T, pct, None, community, path, nets, seed=k))
    return pd.DataFrame(rows)


def compare(df, a, b, measure, m):
    """Welch's test of one measure between two groups of a graph table."""
    return welch(df[measure][df.group == a], df[measure][df.group == b], m)


def smooth(y, f, width):
    """Running mean over `width` Hz."""
    n = max(1, int(round(width / (f[1] - f[0]))))
    return np.convolve(y, np.ones(n) / n, mode="same")


def sign_runs(y, f, lo, hi):
    """[(sign, from Hz, to Hz)] of consecutive stretches of one sign within lo..hi."""
    k = np.flatnonzero((f >= lo) & (f <= hi))
    s = np.sign(y[k])
    cut = np.flatnonzero(np.diff(s)) + 1
    return [(int(s[g[0]]), round(float(f[k[g[0]]]), 2), round(float(f[k[g[-1]]]), 2))
            for g in np.split(np.arange(len(k)), cut)]
