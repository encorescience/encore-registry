"""Loading and measures for Schwab et al. 2020 (doi:10.1371/journal.pbio.3000829) on DANDI:000947
and DRYAD:0cfxpnvxm.

Where the parameters come from
------------------------------
Unless a function says otherwise, every window, threshold and test is the one the claims file gives
(claims/schwab-2020.yaml, its header "UNITS" and "DETECTION" and each criterion), which cites the
Methods or the deposited MATLAB scripts. Taken from elsewhere, or assumed:

- Units over several files. The deposit names a unit recorded in several files "A/B" (field `fname`);
  its trials are pooled over those files, as its rows of `evt_spkt` show.
- Sort code. Two units of Isis have different sort codes in RespSDFIncr and RespISIIncr; the one of
  RespISIIncr is used, as it leaves no two records with the same file, channel and code.
- Smoothing kernel cut at 5 SDs (a standard choice). Spikes and intervals are taken from the whole spike train, so
  the functions have no edges at -1500 and +1000 ms. For the ISI function this is an assumption that changes some
  outcomes, as the deposit's functions are made from the spikes in the window only. How they are made was found by trying
  rules on the deposit's own trial spike times until its stored functions came out (`window_functions`; the notebook's cell
  finding-deposit-methods shows the match). window=True applies that rule to 000947, and five outcomes rest on it, also an
  assumption, as the rule comes from the deposit and not from the paper's text.
- Trend of the control period: over the 700 ms before the median cue, as the Methods and the claims file say. The
  deposit's stored fits run from -1500 ms to the cue (`detect`, fit='all'), which changes some outcomes too.
- Return to the home key: the `return_stop_time` column where a session has it. The 87 sessions of
  Gaia without it use the start of the next trial, which the animal starts from the home key
  (assumption; in the other sessions it follows the return by a median of 0.46 s).
- Burst search: the published surprise method of Legendy and Salcman as Wichmann and Soares use it
  (the Methods' references 102 and 54), written here from its description: runs of intervals shorter
  than half the mean interval, the end moved to the largest surprise (up to 10 more intervals), then
  the start. An assumption in its details, as the paper gives no code.
- Surprise S = -log(P): P is the chance that a Poisson train has as many spikes as the burst, or more, in the burst's
  duration, which is Legendy and Salcman's definition of the measure (the Methods' reference 102). "log" is read as
  the natural logarithm, its usual meaning without a base and that of MATLAB's `log`, the language of the paper's
  scripts. Both are assumptions, as the paper gives no code; base 10 and a count of intervals are variants
  (`bursts_pauses`).
- Minimum detectable correlation c0: the paper gives no time course for the imposed correlation. `c0` puts it on a
  number of neighbouring 1 ms lags. The number is found from the deposit alone: `stored_counts` recovers the expected
  coincidence count of each deposited pair, and the notebook takes, per period, the number of lags whose simulated
  c0 at those counts is nearest to the c0 stored for the same pairs (assumption).
- Search for the trough of an action potential from 0.4 ms before to 1.4 ms after the stored spike time, as the
  troughs lie 0.5 to 1.2 ms after it (`_width`; a choice, as the paper gives none; other windows are shown).
- Surrogates of the burst analysis: trials shuffled within a recording, aligned to movement onset (assumption,
  the better supported reading by the claims file).
"""
import hashlib, json, time, zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

import h5py
import numba as nb
import numpy as np
import pandas as pd
import remfile
import requests
import scipy.io as sio
from scipy import stats

DANDISET, VERSION = '000947', '0.261214.1219'
DRYAD_ID, DRYAD_VERSION = '0cfxpnvxm', '79104'
# Dryad files need a token, so they are staged before a run in /tmp/dryad/<id>/<version id>/, where docs/archives/dryad.md has
# notebooks read them in place. It is the one local path used, and `sha256` lets the notebooks check each file read.
DRYAD = str(Path('/', 'tmp', 'dryad', DRYAD_ID, DRYAD_VERSION)) + '/'
API = 'https://api.dandiarchive.org/api'
AREAS = ('GPi', 'VLa')
KERNEL = np.exp(-.5 * (np.arange(-125, 126) / 25) ** 2)          # Gaussian, SD 25 ms (Methods)
KERNEL /= KERNEL.sum()
THRESHOLD = stats.norm.ppf(1 - .001 / (700 / 70))                # PeriEventChange_SDF_pctchng.m
PAD = 200


def seed(claim, k=0):
    """The seed of a claim (docs/protocol.md): crc32 of its name, plus 1000 k for the extra runs."""
    return zlib.crc32(f'schwab-2020/{claim}'.encode()) + 1000 * k


# ---------------------------------------------------------------- loading: 000947
def assets(version=VERSION):
    r = requests.get(f'{API}/dandisets/{DANDISET}/versions/{version}/assets/?page_size=1000', timeout=60)
    r.raise_for_status()
    return r.json()['results']


def open_nwb(asset):
    b = asset['blob']
    return h5py.File(remfile.File(f'https://dandiarchive.s3.amazonaws.com/blobs/{b[:3]}/{b[3:6]}/{b}'), 'r')


def _text(d):
    v = d[()]
    return np.array([x.decode() if isinstance(x, bytes) else x for x in v]) if d.dtype == object else v


def _units(g, sorted_only=False):
    u = {c: _text(g[c]) for c in g if isinstance(g[c], h5py.Dataset) and c not in ('spike_times', 'spike_times_index')}
    end = g['spike_times_index'][()].astype(int)
    start = np.r_[0, end[:-1]]
    if 'sort_label' not in u:                                      # sorted units of the older version, without sort codes
        return []
    keep = np.where(u['sort_label'] != 'unsorted')[0] if sorted_only else np.arange(len(end))
    if len(keep) == 0:
        return []
    st = g['spike_times'][start[keep[0]]:end[keep[-1]]]
    off = start[keep[0]]
    return [dict(ch=int(u['channel_ids'][i]) if np.isfinite(u['channel_ids'][i]) else -1, sort=str(u['sort_label'][i]),
                 loc=str(u['location'][i]), quality=str(u.get('unit_quality_post_sorting', ['']*len(end))[i]),
                 site=str(u['recording_site_unit_id'][i]) if 'recording_site_unit_id' in u else '',
                 spikes=np.sort(st[start[i] - off:end[i] - off]), curated=not sorted_only) for i in keep]


def read_session(asset):
    """Units, trials and electrodes of one file, without its traces. A file without the curated `units` table gives the
    sorted units of `processing/ecephys/units` (marked curated=False)."""
    for attempt in range(5):
        try:
            f = open_nwb(asset)
            s = dict(name=asset['path'].split('_ses-')[1].split('_')[0].replace('pre-MPTP-', '').replace('-', '_'),
                     asset=asset, start=f['session_start_time'][()].decode())
            s['has_units'] = 'units' in f
            s['units'] = (_units(f['units']) if 'units' in f else
                          _units(f['processing/ecephys/units'], True) if 'processing/ecephys/units' in f else [])
            g = f.get('intervals/trials')
            s['trials'] = pd.DataFrame({c: _text(g[c]) for c in g}) if g is not None else None
            e = f['general/extracellular_ephys/electrodes']
            s['electrodes'] = pd.DataFrame({c: _text(e[c]) for c in ('channel_ids', 'location', 'electrode_type')})
            raw = f['acquisition/ElectricalSeries']
            s['rate'] = float(raw['starting_time'].attrs['rate'])
            s['duration'] = raw['data'].shape[0] / s['rate']
            s['holds'] = sorted({f'{a}/{b}' for a in ('acquisition', 'processing', 'intervals', 'stimulus/presentation', 'analysis')
                                 if a in f for b in f[a]} | {'electrodes: ' + c for c in e}
                                | {'trials: ' + c for c in (g if g is not None else [])}
                                | {'units: ' + c for c in (f['units'] if 'units' in f else [])})
            return s
        except Exception:
            if attempt == 4:
                raise
            time.sleep(2 + 3 * attempt)


def load_dandi(version=VERSION, workers=8, mark=True):
    """Every pre-MPTP session (the paper studied neurologically normal animals), by name (G_140511_1). mark adds reaction
    times and valid trials."""
    a = [x for x in assets(version) if 'pre-MPTP' in x['path']]
    with ProcessPoolExecutor(workers) as ex:
        S = list(ex.map(read_session, a))
    for s in S if mark else []:
        s['trials'] = mark_trials(s['trials'])
    return {s['name']: s for s in S}


def _outlier(x, groups):
    out = np.zeros(len(x), bool)
    for g in groups:
        if g.sum():
            m = x[g].mean()
            out[g] = abs(x[g] - m) > 6 * np.median(abs(x[g] - m))      # Methods, Behavior; Matlab TRIM
    return out


def mark_trials(t):
    """Adds rt and md (s), d (0 left, 1 right), error, and valid (a: mean and difference over all trials of the
    file) and valid_b (per direction). valid_c is valid with the trials whose movement starts before the cue counted
    as errors."""
    if t is None:
        return None
    t = t.copy()
    t['rt'] = t.movement_start_time - t.cue_onset_time
    t['md'] = t.movement_stop_time - t.movement_start_time
    t['d'] = (t.target == 'Right').astype(int)
    e = t.error_onset_time.notna() if 'error_onset_time' in t else pd.Series(False, index=t.index)
    t['error'] = e | ~np.isfinite(t.rt + t.md)
    ok = ~t.error.values
    rt, md, d = t.rt.values, t.md.values, t.d.values
    t['valid'] = ok & ~_outlier(rt, [ok]) & ~_outlier(md, [ok])
    early = ok & ~(rt <= 0)
    t['valid_c'] = early & ~_outlier(rt, [early]) & ~_outlier(md, [early])
    g = [ok & (d == k) for k in (0, 1)]
    t['valid_b'] = ok & ~_outlier(rt, g) & ~_outlier(md, g)
    return t


# ---------------------------------------------------------------- loading: Dryad
def dryad_digests():
    out, url = {}, f'/api/v2/versions/{DRYAD_VERSION}/files'
    while url:
        j = requests.get('https://datadryad.org' + url, timeout=60).json()
        for f in j['_embedded']['stash:files']:
            out[f['path']] = (f['digestType'], f['digest'])
        url = j['_links'].get('next', {}).get('href')
    return out


def sha256(name):
    return hashlib.sha256(open(DRYAD + name, 'rb').read()).hexdigest()


def mat(name):
    return sio.loadmat(DRYAD + name, squeeze_me=True, struct_as_record=False)


def mat_table(name, var):
    import matio                                                    # MATLAB `table` objects
    return matio.load_from_mat(DRYAD + name, variable_names=[var])[var]


def load_list():
    """The paper's records as its scripts keep them (not VLp, no missing SDF), in one dict of arrays; axis 1 is
    direction (0 left, 1 right)."""
    keys = ['animal', 'row', 'fname', 'ch', 'sort', 'sort_sdf', 'area', 'n', 'rt', 'rasters', 'sdf', 'isi', 'inc', 'dec',
            'inc_mag', 'dec_mag', 'slope', 'slope_lo', 'slope_hi', 'fit_n']
    o = {k: [] for k in keys}
    for a, f in (('G', 'Gaia_Analy.mat'), ('I', 'Isis_Analy.mat')):
        x = mat(f)
        s, q = x['RespSDFIncr'], x['RespISIIncr']
        for i in range(len(s.fname)):
            if s.unit_type[i] == 'VLp' or np.isnan(s.evt_sdf[i, :, 0]).any():
                continue
            c = [s.CntlSlope[i, d] for d in (0, 1)]
            v = dict(animal=a, row=i, fname=str(s.fname[i]), ch=int(s.Uchan[i]), sort=str(q.Usort[i]), sort_sdf=str(s.Usort[i]),
                     area=str(s.unit_type[i]), n=[np.atleast_2d(s.evt_spkt[i, d]).shape[0] for d in (0, 1)],
                     rt=[np.atleast_1d(s.rt[i, d]) for d in (0, 1)],
                     rasters=[np.atleast_2d(s.evt_spkt[i, d]) for d in (0, 1)], sdf=s.evt_sdf[i], isi=q.evt_sdf[i],
                     inc=s.on_ind[i] - 1500, dec=q.on_ind[i] - 1500, inc_mag=s.mean_change[i], dec_mag=q.mean_change[i],
                     slope=[k.B[1] for k in c], slope_lo=[k.BINT[1, 0] for k in c], slope_hi=[k.BINT[1, 1] for k in c],
                     fit_n=[int(round(k.STATS[1] * (1 - k.STATS[0]) / k.STATS[0] + 2)) for k in c])
            for k in keys:
                o[k].append(v[k])
    for k in keys:
        o[k] = o[k] if k in ('fname', 'rt', 'rasters') else np.array(o[k])
    return o


def link(L, S):
    """For each record of the paper's list, its unit in 000947 in each of its files (None where absent)."""
    out = []
    for i in range(len(L['fname'])):
        r = []
        for f in L['fname'][i].split('/'):
            u = [u for u in S[f]['units'] if u['ch'] == L['ch'][i] and u['sort'] == L['sort'][i]] if f in S else []
            r.append((f, u[0] if len(u) == 1 else None))
        out.append(r)
    return out


def records(L, S, links):
    """Records of the paper's list whose unit is found in 000947 in every one of its files."""
    R = []
    for i, l in enumerate(links):
        if all(u is not None for _, u in l) and all(S[f]['trials'] is not None for f, _ in l):
            R.append(dict(animal=L['animal'][i], area=L['area'][i], ch=int(L['ch'][i]), files=[f for f, _ in l],
                          spikes=[u['spikes'] for _, u in l], index=i, loc=[u['loc'] for _, u in l]))
    return R


def records_own(S):
    """The variant of the header (UNITS): every pre-MPTP unit of 000947 labelled GPi or VLa with at least 10 valid
    trials and a mean rate of at least 30 (GPi) or 1 (VLa) spikes/s. Units that share `recording_site_unit_id` are one."""
    g = {}
    for f, s in S.items():
        for u in s['units']:
            if u['loc'] in AREAS and s['trials'] is not None:
                g.setdefault((f[0], u['loc'], u['site'] or f'{f}-{u["ch"]}{u["sort"]}'), []).append((f, u))
    R = []
    for (a, loc, _), l in g.items():
        n = sum(S[f]['trials'].valid.sum() for f, _ in l)
        rate = sum(len(u['spikes']) for _, u in l) / sum(S[f]['duration'] for f, _ in l)
        if n >= 10 and rate >= (30 if loc == 'GPi' else 1):
            R.append(dict(animal=a, area=loc, ch=l[0][1]['ch'], files=[f for f, _ in l], spikes=[u['spikes'] for _, u in l],
                          loc=[loc] * len(l), quality=l[0][1]['quality']))
    return R


# ---------------------------------------------------------------- peri-movement activity
def peri(st, on):
    """Summed spike count, summed current interval (ms) and number of trials with an interval, per ms from -1700 to
    +1200 ms around the times `on`."""
    m = 2501 + 2 * PAD
    cnt, isi, n = np.zeros(m), np.zeros(m), np.zeros(m)
    rel = (np.arange(m) - 1500 - PAD) / 1000
    for o in on:
        k = np.round((st[np.searchsorted(st, o + rel[0]):np.searchsorted(st, o + rel[-1])] - o) * 1000).astype(int) + 1500 + PAD
        np.add.at(cnt, k[(k >= 0) & (k < m)], 1)
        if len(st) > 1:
            j = np.searchsorted(st, o + rel, side='right')
            v = (j > 0) & (j < len(st))
            isi[v] += (st[j[v]] - st[j[v] - 1]) * 1000
            n[v] += 1
    return cnt, isi, n


def window_functions(trials):
    """The mean SDF and ISI function as the deposit's stored ones are made, from the spikes between -1500 and +1000 ms alone.
    `trials` holds each trial's spike times in samples (0 to 2500, 1500 is movement onset), as the deposit stores them. A
    trial has no interval before its first spike and after its last. There it takes one value, the mean over time of the
    across-trial mean of the intervals. Both functions are smoothed with their ends mirrored."""
    x = np.arange(2501)
    cnt, V = np.zeros(2501), np.full((len(trials), 2501), np.nan)
    for q, s in enumerate(trials):
        s = np.round(s[np.isfinite(s)]).astype(int)
        s = s[(s >= 0) & (s <= 2500)]
        np.add.at(cnt, s, 1)
        if len(s) > 1:
            j = np.searchsorted(s, x, side='right')
            v = (j > 0) & (j < len(s))
            V[q, v] = np.diff(s)[j[v] - 1]
    mirrored = lambda y: np.convolve(np.pad(y, 125, 'reflect'), KERNEL, 'valid')
    if not np.isfinite(V).any():
        return mirrored(cnt / len(trials) * 1000), np.full(2501, np.nan)
    fill = np.nanmean(np.nanmean(V, 0))
    return mirrored(cnt / len(trials) * 1000), mirrored(np.where(np.isfinite(V), V, fill).mean(0))


def smooth(x):
    return np.convolve(x, KERNEL, 'same')[PAD:-PAD]


def detect(y, n_cue, fit='control'):
    """One significant elevation of the function y (2501 samples from -1500 ms), or nan. n_cue is the 1-based sample
    of the median cue. fit='control' removes the linear trend of the 700 ms control period (claims file, DETECTION);
    fit='all' the trend from -1500 ms to the cue, the period of the fits stored in the deposit. Returns onset and
    offset (ms, as the scripts give them: 1-based sample minus 1500), and the mean change over the run."""
    if not np.isfinite(y).all() or n_cue < 700:
        return np.nan, np.nan, np.nan
    t = np.arange(1, len(y) + 1) / 1000
    p = slice(n_cue - 700, n_cue) if fit == 'control' else slice(0, n_cue)
    b = np.polyfit(t[p], y[p], 1)
    z = y - np.polyval(b, t)
    c = z[n_cue - 700:n_cue]
    z = z - c.mean()
    thr = THRESHOLD * c.std(ddof=1)
    if not thr > 0:
        return np.nan, np.nan, np.nan
    above = z[n_cue - 1:n_cue + 700] > thr
    run = np.where(np.convolve(above, np.ones(70), 'valid') > 69.5)[0]
    if not len(run):
        return np.nan, np.nan, np.nan
    on = run[0] + n_cue                                            # 1-based
    rest = z[on:]                                                  # data(on_ind+1:end)
    q = np.where(np.convolve(abs(rest) < thr, np.ones(70), 'valid') > 69.5)[0]
    sw = np.where((rest < 0) & (abs(rest) > thr))[0]
    ends = [q[0] + 1 + on] if len(q) else []
    ends += [sw[0] + 1 + on] if len(sw) else []
    off = min(ends) if ends else len(z)
    return on - 1500., off - 1500., z[on - 1:off].mean()


def activity(R, S, valid='valid', cue='dir', fit='control', window=False):
    """The same dict of arrays as load_list, computed from the spike times and trials of 000947. window=True makes the mean
    functions as the deposit's are made (window_functions)."""
    N = len(R)
    o = dict(animal=np.array([r['animal'] for r in R]), area=np.array([r['area'] for r in R]),
             n=np.zeros((N, 2), int), sdf=np.full((N, 2, 2501), np.nan), isi=np.full((N, 2, 2501), np.nan),
             med_cue=np.full((N, 2), np.nan), counts=[])
    for i, r in enumerate(R):
        cues = [[], []]
        rel = [[], []]
        for d in (0, 1):
            C, I, M = 0, 0, 0
            for f, st in zip(r['files'], r['spikes']):
                t = S[f]['trials']
                t = t[t[valid] & (t.d == d)]
                on = t.movement_start_time.values
                c, k, m = peri(st, on)
                C, I, M = C + c, I + k, M + m
                cues[d].append(t.rt.values)
                rel[d] += [st[(st >= x - 1.5) & (st < x + 1)] - x for x in on]
            cues[d] = np.concatenate(cues[d])
            o['n'][i, d] = len(cues[d])
            if len(cues[d]):
                o['sdf'][i, d] = smooth(C / len(cues[d]) * 1000)
                ok = M > 0
                if ok.sum() > 10:
                    x = np.arange(len(M))
                    o['isi'][i, d] = smooth(np.interp(x, x[ok], I[ok] / M[ok]))
        for d in (0, 1):
            c = cues[d] if cue == 'dir' else np.concatenate(cues)
            o['med_cue'][i, d] = np.median(c) if len(c) else np.nan
        o['counts'].append(rel)
    o['rasters'] = [[_raster(x) for x in rel] for rel in o['counts']]
    del o['counts']
    for i in range(N) if window else []:
        for d in (0, 1):
            if o['n'][i, d]:
                o['sdf'][i, d], o['isi'][i, d] = window_functions(o['rasters'][i][d])
    return redetect(o, fit)


def _raster(rel):
    """Trials by spikes, in samples as in the deposit (1500 is movement onset), padded with nan."""
    m = max([len(x) for x in rel] + [1])
    out = np.full((len(rel), m), np.nan)
    for k, x in enumerate(rel):
        out[k, :len(x)] = x * 1000 + 1500
    return out


def redetect(o, fit='control', n_cue=None):
    N = len(o['area'])
    r = {k: np.full((N, 2), np.nan) for k in ('inc', 'dec', 'inc_off', 'dec_off', 'inc_mag', 'dec_mag')}
    nc = np.round(1500 - 1000 * o['med_cue']) if n_cue is None else n_cue
    for i in range(N):
        for d in (0, 1):
            if np.isfinite(nc[i, d]):
                for k, f in (('inc', 'sdf'), ('dec', 'isi')):
                    r[k][i, d], r[k + '_off'][i, d], r[k + '_mag'][i, d] = detect(o[f][i, d], int(nc[i, d]), fit)
    return {**o, **r, 'n_cue': nc}


def slopes(o, period):
    """Slope (spikes/s2) of a linear regression of the mean SDF on time at 1 ms steps, and its 95% CI."""
    N = len(o['area'])
    b, lo, hi = (np.full((N, 2), np.nan) for _ in range(3))
    for i in range(N):
        for d in (0, 1):
            n = int(o['n_cue'][i, d])
            p = slice(n - 700, n) if period == 'control' else slice(0, n)
            y = o['sdf'][i, d][p]
            r = stats.linregress(np.arange(len(y)) / 1000, y)
            h = stats.t.ppf(.975, len(y) - 2) * r.stderr
            b[i, d], lo[i, d], hi[i, d] = r.slope, r.slope - h, r.slope + h
    return b, lo, hi


# ---------------------------------------------------------------- statistics
def ranksum(x, y):
    """Wilcoxon rank sum as MATLAB's ranksum gives it (normal approximation, ties and continuity corrected)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    x, y = x[np.isfinite(x)], y[np.isfinite(y)]
    if len(x) == 0 or len(y) == 0:
        return np.nan, np.nan
    u = stats.mannwhitneyu(x, y, method='asymptotic')
    z = stats.norm.isf(u.pvalue / 2) * np.sign(u.statistic - len(x) * len(y) / 2)
    return float(z), float(u.pvalue)


def signrank(x):
    r = stats.wilcoxon(x, method='approx')
    return float(abs(r.zstatistic) * np.sign(np.median(x))), float(r.pvalue)


def chi2(table):
    t = np.asarray(table, float)
    t = t[t.sum(1) > 0][:, t.sum(0) > 0]
    r = stats.chi2_contingency(t, correction=False)
    return float(r.statistic), float(r.pvalue)


def chi2_equal(a, b):
    return tuple(map(float, stats.chisquare([a, b]))) if a + b else (np.nan, np.nan)


def forms(o):
    """Form of each unit-direction: 0 none, 1 increase only, 2 decrease only, 3 both, increase first, 4 both, decrease
    first."""
    i, d = np.isfinite(o['inc']), np.isfinite(o['dec'])
    return np.where(i & ~d, 1, np.where(d & ~i, 2, np.where(i & d, np.where(o['inc'] < o['dec'], 3, 4), 0)))


def lat(o, area, what, dirs=(0, 1)):
    m = o['area'] == area
    x = np.concatenate([o[k][m][:, list(dirs)].ravel() for k in what])
    return x[np.isfinite(x)]


def baseline(o):
    b = o['sdf'][:, :, :1200]
    return b.mean(2), b.std(2, ddof=1)


def directional(o, alpha=.005):
    """FigS6_S8.m, "Test for directionality": spike counts per trial in 300 ms from the unit's earliest onset, left
    against right by rank sum; preferred direction, sign of its change and its latency."""
    N = len(o['area'])
    early = np.nanmin(np.c_[o['inc'], o['dec'], np.full(N, np.inf)], 1)
    p, pref, sign, lt, det = np.full(N, np.nan), np.zeros(N, int), np.zeros(N), np.full(N, np.nan), np.zeros(N)
    for i in np.where(np.isfinite(early))[0]:
        w0 = early[i] + 1500
        k, ch = [], []
        for d in (0, 1):
            r = o['rasters'][i][d]
            k.append(((r >= w0) & (r < w0 + 300)).sum(1))
            ch.append(k[d].mean() / .3 - (r < w0).sum(1).mean() / (w0 / 1000))
        p[i] = ranksum(*k)[1] if len(k[0]) and len(k[1]) and np.ptp(np.concatenate(k)) else 1.
        pref[i] = int(abs(ch[0]) < abs(ch[1]))
        sign[i] = np.sign(ch[pref[i]])
        a, b = o['inc'][i, pref[i]], o['dec'][i, pref[i]]
        lt[i] = b if np.isnan(a) else a if np.isnan(b) else (b if sign[i] < 0 else a)
        det[i] = np.nan if np.isnan(lt[i]) else (1 if lt[i] == a else -1)
    return dict(responsive=np.isfinite(early), p=p, sig=p < alpha, pref=pref, sign=sign, latency=lt, detected=det)


def ten_percent(o):
    """Fig2_3_S8_S9.m, "FIGURE S8D-F": onsets at 10% of the peak change."""
    N = len(o['area'])
    out = {k: np.full((N, 2), np.nan) for k in ('inc', 'dec')}
    reset = 0
    t = np.arange(1, 2502) / 1000
    for i in range(N):
        for d in (0, 1):
            if not (np.isfinite(o['inc'][i, d]) or np.isfinite(o['dec'][i, d])):
                continue
            y = o['sdf'][i, d]
            b1, b0 = np.polyfit(t[:1000], y[:1000], 1)
            if b0 + b1 * 1.5 < 0:
                b1 = b0 / 1500
                reset += 1
            z0 = y - b0 - b1 * t
            for k, z in (('inc', z0), ('dec', -z0)):
                if np.isfinite(o[k][i, d]):
                    on = int(o[k][i, d]) + 1500                    # 1-based
                    x = z[on - 1:]
                    pad = np.r_[x[69::-1], x, x[:-71:-1]]
                    w = np.lib.stride_tricks.sliding_window_view(pad, 141).max(1)
                    mx = np.where(x == w[:len(x)])[0]
                    if not len(mx):
                        continue
                    m = min(mx[0] + 1 + on, len(z))
                    neg = np.where(z[:m] < 0)[0]
                    if not len(neg):
                        continue
                    mn = neg[-1] + 1
                    q = np.where(z[mn - 1:m] < .1 * z[m - 1])[0]
                    if len(q) and q[-1] + 1 + mn + 1 > 1190:
                        out[k][i, d] = q[-1] + 1 + mn + 1 - 1500
    return out, reset


# ---------------------------------------------------------------- action potential width
def _fir(rate, cut):
    from scipy.signal import firwin
    return firwin(501, cut, fs=rate, pass_zero=False)


def _waves(job):
    """Mean and single-spike waveforms of the units of one file, from the raw trace high-pass filtered at 300 Hz
    (Methods) and from the stored 200 Hz trace. Reads, for each unit, the raw chunk with most of its spikes."""
    asset, units, cut = job
    for attempt in range(4):
        try:
            f = open_nwb(asset)
            es = f['acquisition/ElectricalSeries']
            data, rate = es['data'], es['starting_time'].attrs['rate']
            ids = [str(x) for x in _text(f['general/extracellular_ephys/electrodes/channel_ids'])]
            cols = {ids[e]: k for k, e in enumerate(es['electrodes'][()])}
            size = data.chunks[0]
            nchunk = data.shape[0] // size
            cache, out = {}, []
            b = _fir(rate, cut)
            for key, ch, st in units:
                if str(ch) not in cols or nchunk == 0:
                    out.append((key, None))
                    continue
                c = np.bincount((st * rate // size).astype(int), minlength=nchunk)[:nchunk]
                have = [k for k in cache if c[k] >= 30]
                k = max(have, key=lambda q: c[q]) if have else int(np.argmax(c))
                if k not in cache:
                    cache[k] = data[k * size:(k + 1) * size]
                x = np.convolve(cache[k][:, cols[str(ch)]].astype(float), b, 'same')
                s = np.round(st * rate).astype(int) - k * size
                s = s[(s > 60) & (s < size - 80)]
                s = s[np.linspace(0, len(s) - 1, min(len(s), 1000)).astype(int)] if len(s) else s
                if len(s) < 5:
                    out.append((key, None))
                    continue
                out.append((key, np.array([x[q - 30:q + 60] for q in s])))
            return [(k, None if w is None else widths(w, rate)) for k, w in out]
        except Exception:
            if attempt == 3:
                raise
            time.sleep(3)


def _width(w, rate, how, up=8):
    """ms from minimum to maximum of one waveform (rows are waveforms, with the spike time at sample 30
    of 90). The minimum is searched from 0.4 ms before to 1.4 ms after the spike time, the maximum over the whole cut (1.2
    ms before to 2.5 ms after)."""
    from scipy.signal import resample
    w = resample(w, w.shape[1] * up, axis=1)
    lo, hi = 20 * up, 64 * up
    mn = lo + np.argmin(w[:, lo:hi], 1)
    if how == 'after':
        q = np.where(np.arange(w.shape[1])[None] >= mn[:, None], w, -np.inf)
    else:
        q = w
    return abs(np.argmax(q, 1) - mn) / (rate * up) * 1000


def widths(w, rate):
    m = w.mean(0, keepdims=True)
    return dict(n=len(w), mean_after=_width(m, rate, 'after')[0], mean_any=_width(m, rate, 'any')[0],
                single_after=_width(w, rate, 'after').mean(), single_any=_width(w, rate, 'any').mean(),
                wave=m[0], up=bool(m[0].max() > -m[0].min()))


def ap_widths(R, S, cut=300, workers=6):
    jobs = {}
    for i, r in enumerate(R):
        k = int(np.argmax([len(s) for s in r['spikes']]))
        jobs.setdefault(r['files'][k], []).append((i, r['ch'], r['spikes'][k]))
    out = {}
    with ProcessPoolExecutor(workers) as ex:
        for l in ex.map(_waves, [(S[f]['asset'], u, cut) for f, u in jobs.items()]):
            out.update(dict(l))
    return out


# ---------------------------------------------------------------- cross-correlations
@nb.njit(nogil=True, cache=False)
def _ccf_counts(g, v, L, lag, buf):
    """Coincidences of VLa spikes v at lags -lag..lag after GPi spikes g (sample numbers from lag to L-lag-1). buf is
    zero on entry and on return."""
    out = np.zeros(2 * lag + 1)
    if len(v) <= len(g):
        for i in g:
            buf[i] += 1
        for t in v:
            for k in range(2 * lag + 1):
                out[k] += buf[t - (k - lag)]
        for i in g:
            buf[i] = 0
    else:
        for i in v:
            buf[i] += 1
        for t in g:
            for k in range(2 * lag + 1):
                out[k] += buf[t + (k - lag)]
        for i in v:
            buf[i] = 0
    return out


@nb.njit(nogil=True, cache=False)
def _jit(x, kind, W, off, lo, hi, out):
    for j in range(len(x)):
        if kind == 0:
            out[j] = off + (x[j] - off) // W * W + np.random.randint(0, W)
        else:
            q = x[j] + np.random.randint(-W // 2, W // 2 + 1)
            out[j] = min(max(q, lo), hi)


@nb.njit(nogil=True, cache=False)
def _ccf_pair(g, v, L, norm, nsur, kind, both, seed_, lag):
    """The CCF and nsur jittered CCFs, normalised by GPi spikes times VLa rate. kind 0: each spike drawn again in its
    fixed 20 ms window; 1: moved by up to 10 ms. both: jitter both trains, else the GPi train only."""
    np.random.seed(seed_)
    buf = np.zeros(L + 100, np.uint8)
    real = _ccf_counts(g, v, L, lag, buf) / norm
    sur = np.zeros((nsur, 2 * lag + 1))
    g2, v2 = g.copy(), v.copy()
    for s in range(nsur):
        _jit(g, kind, 20, 40, 40, L - 1, g2)
        if both:
            _jit(v, kind, 20, 40, 40, L - 1, v2)
        sur[s] = _ccf_counts(g2, v2, L, lag, buf) / norm
    return real, sur


PERIODS = ('whole', 'rest', 'movement')
WINDOW = dict(rest=(-1.5, -1.0), movement=(-.2, .3))              # s from movement onset (Methods)


def shared(a, b):
    return [(f, a['files'].index(f), b['files'].index(f)) for f in a['files'] if f in b['files']]


def make_pairs(R, kind='GPi-VLa'):
    P = []
    for i, a in enumerate(R):
        for j, b in enumerate(R):
            if kind == 'GPi-VLa':
                ok = a['area'] == 'GPi' and b['area'] == 'VLa'
            else:
                ok = i < j and a['area'] == b['area'] == 'GPi' and a['ch'] != b['ch']
            if ok and shared(a, b):
                P.append((i, j))
    return P


def series(R, S, i, j, period, dirs=(0, 1), null=False):
    """Spike samples (1 ms) of the two units over the files they share, laid end to end with zeros between files or
    trials, the length, and the time covered (ms). null=True pairs trains that cannot be synchronous: the VLa train
    is taken from the next trial, or, for whole recordings, moved by half the recording, end to start."""
    a, b = R[i], R[j]
    g, v, pos, T = [], [], 40, 0
    for f, x, y in shared(a, b):
        if period == 'whole':
            D = int(np.ceil(S[f]['duration'] * 1000 / 20)) * 20
            seg = [(0., D)]
        else:
            t = S[f]['trials']
            t = t[t.valid & t.d.isin(dirs)]
            seg = [(o + WINDOW[period][0], 500) for o in t.movement_start_time.values]
        gs, vs = a['spikes'][x], b['spikes'][y]
        if null and period == 'whole':
            vs = np.sort((vs + D / 2000) % (D / 1000))
        for k, (s0, D) in enumerate(seg):
            for l, st, s0 in ((g, gs, s0), (v, vs, seg[(k + null) % len(seg)][0])):
                q = st[np.searchsorted(st, s0):np.searchsorted(st, s0 + D / 1000)]
                l.append(np.minimum(((q - s0) * 1000).astype(np.int64), D - 1) + pos)
            pos += D + 40                                          # keeps the 20 ms windows aligned
            T += D
    cat = lambda l: np.concatenate(l) if l else np.zeros(0, np.int64)
    return cat(g), cat(v), pos + 40, T


def eligible(g, v, T, kind='GPi-VLa'):
    if T == 0:
        return False
    return (len(g) >= 100 and len(v) >= 100 and len(g) / T * 1000 >= 30
            and len(v) / T * 1000 >= (1 if kind == 'GPi-VLa' else 30))


def ccfs(R, S, P, period, seed_, dirs=(0, 1), jitter=0, both=True, nsur=400, kind='GPi-VLa', threads=4,
         null=False):
    """CCFs (pairs by 41 lags) and jittered CCFs (pairs by surrogates by lags), both minus the mean of the surrogates,
    for the pairs that meet the rate and count rules; and those pairs with their counts."""
    seeds = np.random.default_rng(seed_).integers(0, 2 ** 32, len(P))
    def one(k):
        g, v, L, T = series(R, S, *P[k], period, dirs, null)
        if not eligible(g, v, T, kind):
            return None
        norm = len(g) * len(v) / T
        real, sur = _ccf_pair(g, v, L, norm, nsur, jitter, both, int(seeds[k]), 20)
        m = sur.mean(0)
        return (real - m, (sur - m).astype(np.float32), norm, len(g), len(v), T)
    with ThreadPoolExecutor(threads) as ex:
        r = list(ex.map(one, range(len(P))))
    keep = [k for k, x in enumerate(r) if x is not None]
    return dict(pairs=[P[k] for k in keep], index=np.array(keep), ccf=np.array([r[k][0] for k in keep]),
                sur=np.array([r[k][1] for k in keep]), lam=np.array([r[k][2] for k in keep]),
                n=np.array([r[k][3:] for k in keep]))


def smooth2(x):
    """2 ms moving average along the last axis, as Fig4_S10to13.m does it (each sample with the one before)."""
    return (x + np.roll(x, 1, -1)) / 2


def peaks(c, lags=slice(20, 31), keep=None):
    """Signed peak, the surrogates' absolute peaks, and their 95th percentile per pair."""
    k = np.ones(len(c['ccf']), bool) if keep is None else keep
    x = smooth2(c['ccf'][k])[:, lags]
    s = np.abs(smooth2(c['sur'][k])[:, :, lags]).max(2)
    pk = x[np.arange(len(x)), np.abs(x).argmax(1)]
    return pk, s, np.percentile(s, 95, axis=1, method='hazen')


def ks_right(x, y_sorted):
    """One-sided two-sample KS statistic, large when x lies to the right of y."""
    x = np.sort(x)
    Fy = np.searchsorted(y_sorted, x, side='left') / len(y_sorted)
    return max(0., (Fy - np.arange(len(x)) / len(x)).max())


def ks_left(x, y_sorted):
    """The one-sided statistic the other way, large when x lies to the left of y."""
    x = np.sort(x)
    return max(0., (np.arange(1, len(x) + 1) / len(x) - np.searchsorted(y_sorted, x, side='right') / len(y_sorted)).max())


def ks_permutation(x, sur, two_sided=False):
    """Statistical testing, paragraph 2: x (n) against surrogates (n by sets). p is the share of control statistics
    above the test statistic. The Methods' statistic is one-sided, for a shift to the right; two_sided takes the larger of the
    two directions."""
    x = x[np.isfinite(x)]
    n = sur.shape[1]
    allv = np.sort(sur[:, :-1].ravel())
    allv = allv[np.isfinite(allv)]
    test = max(ks_right(x, allv), ks_left(x, allv)) if two_sided else ks_right(x, allv)
    full = np.sort(sur.ravel())
    full = full[np.isfinite(full)]
    N = len(full)
    ctl = np.zeros(n)
    for k in range(n):
        q = np.sort(sur[:, k])
        q = q[np.isfinite(q)]
        m = len(q)
        cnt = np.searchsorted(full, q, side='left') - np.searchsorted(q, q, side='left')
        ctl[k] = max(0., (cnt / (N - m) - np.arange(m) / m).max())
        if two_sided:
            below = np.searchsorted(full, q, side='right') - np.searchsorted(q, q, side='right')
            ctl[k] = max(ctl[k], (np.arange(1, m + 1) / m - below / (N - m)).max())
    return test, float((ctl > test).mean()), np.percentile(ctl, 95)


def shifted_band(sur, sel=slice(None)):
    """2.5th and 97.5th percentiles of surrogate averages (sets by samples), each moved by the 2.5th or 97.5th
    percentile over sets of their largest excess in `sel` (Statistical testing, paragraph 1; the scripts)."""
    lo, hi = np.percentile(sur, [2.5, 97.5], axis=0, method='hazen')
    return (lo + np.percentile((sur - lo)[:, sel].min(1), 2.5, method='hazen'),
            hi + np.percentile((sur - hi)[:, sel].max(1), 97.5, method='hazen'))


def stored_counts():
    """Per period, for the deposited pairs with a CCF: the expected number of coincidences per 1 ms lag, (GPi spikes)(VLa
    rate), and the stored c0. A surrogate CCF is a count divided by that number, so its values at one lag differ
    between surrogates by multiples of its inverse, which gives the number. c0 is stored before pairs above 0.3 are left out, for
    more pairs than have a CCF; those at or below 0.3 are as many and in the same order. Also the largest departure from a multiple."""
    x, y = mat('Data_Fig4_S10.mat'), mat('Data_S11.mat')
    out = {}
    for e, p in enumerate(PERIODS):
        c = x['CCF'][e]
        k = np.isfinite(c).all(0) & (np.abs(c).sum(0) > 0)
        v = np.sort(x['cCCF'][e][k, 20].astype(float), 1)                # pairs by surrogates, at lag 0
        d = np.diff(v, axis=1)
        d[d < 1e-8] = np.inf
        step = np.array([np.median(q[q < 1.5 * q.min()]) for q in d])
        m = (v - v[:, :1]) / step[:, None]
        z = y['c0'][e][y['c0'][e] <= .3]
        assert len(z) == k.sum()
        out[p] = 1 / step, z, float(np.abs(m - np.round(m)).max())
    return out


def c0(lam, seed_, shape=2, nsim=400):
    """Minimum reliably detectable correlation of each pair (Methods, Spike and rate correlations, paragraph 3). The
    coincidences of Poisson trains in a 1 ms lag bin are Poisson with mean lam = (GPi spikes)(VLa rate), so the 400
    simulated CCFs are drawn as such counts, which is the simulation without its spike times. The correlation p
    is imposed on `shape` neighbouring 1 ms lags (an assumption: the paper gives no time course; with 2, the peak after
    the 2 ms average is p). Lowest p, on a grid of 0.0025, for which the 5th percentile of the simulated peaks exceeds the
    95th of the uncorrelated ones."""
    rng = np.random.default_rng(seed_)
    out = np.full(len(lam), np.nan)
    def pk(l, p):
        m = np.full(12, l)
        m[5:5 + shape] *= 1 + p
        x = rng.poisson(m, (nsim, 12)) / l - 1
        return np.abs((x[:, 1:] + x[:, :-1]) / 2).max(1)
    for i, l in enumerate(lam):
        q = np.percentile(pk(l, 0.), 95)
        ok = lambda p: np.percentile(pk(l, p), 5) > q
        p = .02
        while p < 5 and not ok(p):
            p += max(.02, .05 * p)
        f = max(p - max(.03, .1 * p), 0)
        while f < p and not ok(f):
            f += .0025
        out[i] = f
    return out


# ---------------------------------------------------------------- noise correlations
def noise_corr(R, S, P, seed_, zmax='signed', nsur=400):
    """Correlations over trials of z-scored spike counts, per pair, target and period (rest, movement), with
    surrogates that shuffle the trials of one unit within each file; and the mean count per trial of the sparser unit. nan
    where a unit has fewer than 10 spikes."""
    rng = np.random.default_rng(seed_)
    nc = np.full((len(P), 2, 2), np.nan)
    sc = np.full((len(P), 2, 2, nsur), np.nan)
    low = np.full((len(P), 2, 2), np.nan)
    for k, (i, j) in enumerate(P):
        for d in (0, 1):
            on, lab = [], []
            X = [[], []]
            for q, (f, x, y) in enumerate(shared(R[i], R[j])):
                t = S[f]['trials']
                o = t.movement_start_time.values[t.valid.values & (t.d.values == d)]
                lab += [q] * len(o)
                for u, st in ((0, R[i]['spikes'][x]), (1, R[j]['spikes'][y])):
                    X[u].append(np.array([[np.searchsorted(st, o + WINDOW[p][1]) - np.searchsorted(st, o + WINDOW[p][0])]
                                          for p in ('rest', 'movement')])[:, 0])
            lab = np.array(lab)
            A, B = (np.concatenate(x, 1).astype(float) for x in X)
            for w in (0, 1):
                a, b = A[w], B[w]
                low[k, d, w] = min(a.mean(), b.mean()) if len(a) else np.nan
                if a.sum() < 10 or b.sum() < 10 or len(a) < 5 or a.std() == 0 or b.std() == 0:
                    continue
                za, zb = (a - a.mean()) / a.std(ddof=1), (b - b.mean()) / b.std(ddof=1)
                ok = (za <= 3) & (zb <= 3) if zmax == 'signed' else (abs(za) <= 3) & (abs(zb) <= 3)
                za, zb, l = za[ok], zb[ok], lab[ok]
                if za.std() == 0 or zb.std() == 0:
                    continue
                nc[k, d, w] = np.corrcoef(za, zb)[0, 1]
                key = rng.random((nsur, len(l))) + l[None]
                perm = np.argsort(key, 1)
                order = np.argsort(l, kind='stable')
                z = np.empty((nsur, len(l)))
                z[:, order] = zb[perm]
                za = (za - za.mean()) / za.std()
                sc[k, d, w] = (z - z.mean(1, keepdims=True)) @ za / len(l) / zb.std()
    return nc, sc, low


# ---------------------------------------------------------------- bursts and pauses
def _segments(s):
    """Rest: everything but 0.4 s before movement onset to 0.8 s after the return to the home key (Methods). Gives
    start, end and the movement onset that ends each segment (nan for the last)."""
    t = s['trials']
    on = t.movement_start_time.values
    if 'return_stop_time' in t:
        back = t.return_stop_time.values.copy()
    else:
        back = np.r_[t.start_time.values[1:], t.stop_time.values[-1]].astype(float)
    alt = t.stop_time.values
    back = np.where(np.isfinite(back), back, alt)
    keep = np.isfinite(on)                                         # an error trial without a movement has no exclusion
    on, back = on[keep], back[keep]
    a = np.r_[0., back + .8]
    b = np.r_[on - .4, s['duration']]
    m = np.r_[on, np.nan]
    ok = b - a > .1
    return a[ok], b[ok], m[ok]


@nb.njit(cache=False)
def _logsf(n, mu):
    """-ln P(X >= n), X Poisson with mean mu."""
    if mu <= 0:
        return 700.
    lt = -mu + n * np.log(mu)
    for k in range(2, n + 1):
        lt -= np.log(k)
    s, t, k = 1., 1., n
    while True:
        k += 1
        t *= mu / k
        s += t
        if t < 1e-12 * s or k > n + 2000:
            break
    return min(-(lt + np.log(s)), 700.)


@nb.njit(cache=False)
def _bursts(isi, rate, cut, fac, min_spikes, extra):
    """Start and end interval numbers of bursts. S for m intervals of total T: m + extra or more spikes in T at
    `rate`."""
    N, out, n = len(isi), [], 0
    thr = 1 / (fac * rate)
    cs = np.zeros(N + 1)
    for i in range(N):
        cs[i + 1] = cs[i] + isi[i]
    S = lambda a, b: _logsf(b - a + 1 + extra, rate * (cs[b + 1] - cs[a]))
    k = min_spikes - 1                                              # intervals of the shortest burst
    while n + k <= N:
        q = n
        while q < N and isi[q] < thr:
            q += 1
        if q - n < k:
            n = max(q, n) + 1
            continue
        e = n + k - 1
        while e + 1 < q and S(n, e + 1) >= S(n, e):
            e += 1
        best, be = S(n, e), e
        for p in range(e + 1, min(e + 11, q)):
            v = S(n, p)
            if v > best:
                best, be = v, p
        e, a = be, n
        while e - a + 1 > k and S(a + 1, e) >= S(a, e):
            a += 1
        if S(a, e) >= cut:
            out.append((a, e))
        n = e + 1
    return out


def bursts_pauses(st, s, log='ln', count='spikes'):
    """Bursts (first and last spike time), pauses (start and end) of one unit in one file at rest, and the movement
    onset that ends the segment each lies in. log: 'ln' or 'log10' in S = -log(P).
    count: the n of "n or more spikes in the time of the burst", its 'spikes' (Legendy and Salcman's definition) or its
    'intervals' (one fewer)."""
    cut = 5. * (1 if log == 'ln' else np.log(10))
    A, B, M = _segments(s)
    segs = [st[np.searchsorted(st, a):np.searchsorted(st, b)] for a, b in zip(A, B)]
    T = (B - A).sum()
    n = sum(map(len, segs))
    e = np.zeros((0, 4))
    if n < 20:
        return e, e, 0.
    rate = n / T
    bu, pa = [], []
    for x, a, m in zip(segs, A, M):
        if len(x) < 3:
            continue
        i = np.diff(x)
        for p, q in _bursts(i, rate, cut, 2., 3, int(count == 'spikes')):
            bu.append((x[p], x[q + 1], m, a))
        for p in np.where((i >= .1) & (i * rate >= cut))[0]:       # P(no spike in the interval) = exp(-rate T)
            pa.append((x[p], x[p + 1], m, a))
    return (np.array(bu) if bu else e), (np.array(pa) if pa else e), rate


def smooth_rate(st, dur, sd=10):
    n = int(dur * 1000) + 1
    c = np.bincount(np.clip((st * 1000).astype(int), 0, n - 1), minlength=n).astype(np.float32) * 1000
    k = np.exp(-.5 * (np.arange(-5 * sd, 5 * sd + 1) / sd) ** 2)
    from scipy.signal import fftconvolve
    return fftconvolve(c, (k / k.sum()).astype(np.float32), 'same').astype(np.float32)


@nb.njit(nogil=True, fastmath=True, cache=False)
def _ta(rate, ok, idx, out, cnt):
    """Adds rate[i-800:i+801], and ok (1 where the rate counts), over the events whose window lies in the file. An
    empty ok counts every sample."""
    n = 0
    for i in idx:
        if i >= 800 and i + 801 <= len(rate):
            for k in range(1601):
                out[k] += rate[i - 800 + k]
            if len(ok):
                for k in range(1601):
                    cnt[k] += ok[i - 800 + k]
            else:
                n += 1
    if len(ok) == 0:
        cnt += n


EVENTS = ('burst onset', 'burst offset', 'pause onset')


def _event_times(bu, pa):
    return [(bu[:, 0], bu[:, 2], bu[:, 3]), (bu[:, 1], bu[:, 2], bu[:, 3]), (pa[:, 0], pa[:, 2], pa[:, 3])]


def triggered(R, S, P, seed_, log='ln', count='spikes', rest_only=False, surrogate='shuffle', align='movement', nsur=400,
              threads=4, inside=False):
    """Averages of the smoothed VLa rate around the GPi events of each pair, in percent of the pair's mean from -800 to
    -50 ms, and `nsur` surrogates. surrogate='shuffle' puts the events of one rest segment on the VLa train of another
    segment of the file, at the same time from its movement onset (align='movement') or its start (align='start');
    'jitter' moves each event within its 20 ms window. rest_only leaves the VLa rate out of the averages in the movement
    periods that are left out of the search for events. inside drops a shuffled event that lands outside the rest segment it
    is moved to, which happens when that segment is shorter."""
    rate, ev, good_ms = {}, {}, {}
    for i, j in P:
        for f, x, y in shared(R[i], R[j]):
            if (j, f) not in rate:
                rate[j, f] = smooth_rate(R[j]['spikes'][y], S[f]['duration'])
            if (i, f) not in ev:
                ev[i, f] = _event_times(*bursts_pauses(R[i]['spikes'][x], S[f], log, count)[:2])
    seg = {f: _segments(S[f]) for f in {f for _, f in ev}}
    for f, (A, B, _) in seg.items():
        good_ms[f] = np.zeros(int(S[f]['duration'] * 1000) + 1 if rest_only else 0, np.float32)
        if rest_only:
            for a, b in zip(A, B):
                good_ms[f][int(a * 1000):int(b * 1000)] = 1
    if rest_only:
        rate = {k: r * good_ms[k[1]] for k, r in rate.items()}
    seeds = np.random.default_rng(seed_).integers(0, 2 ** 63, len(P))

    def one(k):
        i, j = P[k]
        rng = np.random.default_rng(seeds[k])
        real, cnt = np.zeros((3, 1601)), np.zeros((3, 1601))
        sur, cs = np.zeros((3, nsur, 1601), np.float32), np.zeros((3, nsur, 1601), np.float32)
        for f, _, _ in shared(R[i], R[j]):
            r, ok = rate[j, f], good_ms[f]
            A, B, M = seg[f]
            for e, (t, m, a) in enumerate(ev[i, f]):
                if not len(t):
                    continue
                _ta(r, ok, (t * 1000).astype(np.int64), real[e], cnt[e])
                if surrogate == 'jitter':
                    w = np.floor(t / .02) * .02
                    for q in range(nsur):
                        _ta(r, ok, ((w + rng.random(len(t)) * .02) * 1000).astype(np.int64), sur[e, q], cs[e, q])
                    continue
                ref = M if align == 'movement' else A
                own = np.searchsorted(A, a)
                good = np.where(np.isfinite(ref))[0]
                use = np.isin(own, good)
                rel = t[use] - ref[own[use]]
                pos = np.searchsorted(good, own[use])
                for q in range(nsur):
                    perm = rng.permutation(len(good))
                    to = good[perm[pos]]
                    x = ref[to] + rel
                    if inside:
                        x = x[(x >= A[to]) & (x <= B[to])]
                    _ta(r, ok, (x * 1000).astype(np.int64), sur[e, q], cs[e, q])
        return real, sur, cnt, cs
    keep = {e: [] for e in range(3)}
    T = {e: [] for e in range(3)}
    tot, cn = [np.zeros((nsur, 1601)) for _ in range(3)], [np.zeros((nsur, 1)) for _ in range(3)]
    null = {e: [] for e in range(3)}
    n_all = np.zeros(3, int)
    def add(k, x):
        real, sur, cnt, cs = x
        for e in range(3):
            if cnt[e].min() == 0:
                continue
            n_all[e] += 1
            ta = real[e] / cnt[e]
            b = ta[:751]                                            # -800 to -50 ms
            lo, hi = np.percentile(b, [2.5, 97.5], method='hazen')
            if not b.mean() > .01 or hi - lo > .6 * b.mean():       # below 0.01 spikes/s the unit is silent there
                continue
            keep[e].append(k)
            T[e].append(ta / b.mean() * 100)
            s = sur[e] / np.maximum(cs[e], 1)
            m = s[:, :751].mean(1, keepdims=True)
            good = (m > .01) & (cs[e].min(1, keepdims=True) > 0)
            tot[e] += np.where(good, s / np.where(good, m, 1) * 100, 0)
            cn[e] += good
            sl, sh = np.percentile(s[:, :751], [2.5, 97.5], axis=1, method='hazen')
            w = s[:, 800:901].mean(1)
            null[e].append([(w < sl)[good[:, 0]].mean(), (w > sh)[good[:, 0]].mean()] if good.any() else [np.nan] * 2)
    with ThreadPoolExecutor(threads) as ex:
        for lo in range(0, len(P), 16):                             # holds 16 pairs at a time
            for k, x in zip(range(lo, len(P)), ex.map(one, range(lo, min(lo + 16, len(P))))):
                add(k, x)
    return [dict(event=EVENTS[e], pairs=keep[e], ta=np.array(T[e]), sur=tot[e] / np.maximum(cn[e], 1), n_all=int(n_all[e]), null=np.array(null[e]))
            for e in range(3)]


def first_below(avg, sur):
    """First ms from the event on at which the average is below the shifted band, first above it, and the band. As in
    Fig5_S14.m, whose samples count from 1: the band is shifted over samples 800 to 1601, and the time is the sample
    minus 800, one more than the lag of that sample on its axis."""
    lo, hi = shifted_band(sur, slice(799, None))
    b = np.where(avg[799:] < lo[799:])[0]
    u = np.where(avg[799:] > hi[799:])[0]
    return (int(b[0]) if len(b) else None), (int(u[0]) if len(u) else None), lo, hi


def pause_burst_xcorr(R, S, log='ln', count='spikes', lag=500):
    """Per GPi unit, the correlation coefficient at each lag of its pause onsets with its burst offsets, both smoothed
    with a Gaussian of SD 10 ms and with their means removed (the normalisation is not given in the paper)."""
    from scipy.signal import fftconvolve
    out, who = [], []
    for i, r in enumerate(R):
        if r['area'] != 'GPi':
            continue
        num, va, vb = np.zeros(2 * lag + 1), 0., 0.
        for f, st in zip(r['files'], r['spikes']):
            bu, pa, _ = bursts_pauses(st, S[f], log, count)
            if len(bu) and len(pa):
                x, y = smooth_rate(bu[:, 1], S[f]['duration']), smooth_rate(pa[:, 0], S[f]['duration'])
                x, y = x - x.mean(), y - y.mean()
                c = fftconvolve(y, x[::-1], 'full')
                m = len(x) - 1
                num += c[m - lag:m + lag + 1]
                va += (x ** 2).sum()
                vb += (y ** 2).sum()
        if va > 0:
            out.append(num / np.sqrt(va * vb))
            who.append(i)
    return np.array(out), who


# ---------------------------------------------------------------- behaviour, EMG, simulations
def two_way(df, value):
    """Two-way ANOVA (type III, sum contrasts) of animal, direction and their interaction."""
    import statsmodels.formula.api as smf
    from statsmodels.stats.anova import anova_lm
    d = df[['animal', 'direction']].assign(y=df[value]).dropna()
    m = smf.ols('y ~ C(animal, Sum) * C(direction, Sum)', d).fit()
    t = anova_lm(m, typ=3).iloc[1:4]
    return {k: (float(f), float(p)) for k, f, p in zip(('animal', 'direction', 'interaction'), t['F'], t['PR(>F)'])}, int(m.df_resid)


def isoutlier(x):
    """MATLAB's default: more than 3 scaled median absolute deviations from the median."""
    m = np.nanmedian(x)
    return abs(x - m) > 3 * 1.4826 * np.nanmedian(abs(x - m))


def load_emg(animal):
    x = mat(f'S3_EMGdata_NHP_{animal}.mat')
    t = mat_table(f'S3_EMGdata_NHP_{animal}.mat', 'evts_tab')
    return np.asarray(x['cum_emg'], float), [str(n).strip() for n in x['EMG_NAMES']], np.asarray(x['perimvt_t'], float), t


def emg_onsets(y, t, cue):
    """Onset (ms) of the increase of one mean EMG trace by the paper's two rules for neurons: (a) first ms of a 70 ms run
    above the control mean plus 3.72 control SDs, the control period being the trace up to the median cue (`cue`, ms)
    after its trend is removed; (b) last crossing of 10% of the peak change before the peak. Searched from the cue to
    +200 ms; the peak is the largest value in that time."""
    ms = np.arange(np.ceil(t[0] * 1000), np.floor(t[-1] * 1000) + 1)
    z = np.interp(ms, t * 1000, y)
    c = ms <= cue
    z = z - np.polyval(np.polyfit(ms[c], z[c], 1), ms)
    z = z - z[c].mean()
    s = (ms >= cue) & (ms <= 200)
    zs, m = z[s], ms[s]
    run = np.where(np.convolve(zs > THRESHOLD * z[c].std(ddof=1), np.ones(70), 'valid') > 69.5)[0]
    pk = int(np.argmax(zs))
    low = np.where(zs[:pk] < .1 * zs[pk])[0]
    return (m[run[0]] if len(run) else np.nan), (m[low[-1] + 1] if len(low) and low[-1] + 1 < len(m) else np.nan)


def table_s5():
    out = {}
    with h5py.File(DRYAD + 'Data_S5.mat') as f:
        for k in ('baseline_sdf', 'baseline_isi'):
            g = f[k]
            ty = np.array([''.join(map(chr, f[r][()].ravel())) for r in g['unit_type'][()].ravel()])
            out[k] = pd.DataFrame(dict(area=ty, mean=g['baseline_mean'][()].ravel(), sd=g['baseline_sd'][()].ravel()))
    return out


def table_s7():
    out = {}
    with h5py.File(DRYAD + 'Data_S7.mat') as f:
        for k in ('sdf_incr', 'isi_incr', 'sdf_decr'):
            g = f[k]
            d = {c: g[c][()].ravel() for c in g if c != 'unit_type'}
            d['area'] = np.array([''.join(map(chr, f[r][()].ravel())) for r in g['unit_type'][()].ravel()])
            out[k] = pd.DataFrame(d)
    return out


@nb.njit(parallel=True, cache=False)
def _found(c, x, shift, thr):
    """Whether each simulated trace has 70 samples in a row above thr control SDs (rows; shift added to the test)."""
    out = np.zeros(len(c), np.bool_)
    for i in nb.prange(len(c)):
        m = c[i].mean()
        s = 0.
        for v in c[i]:
            s += (v - m) ** 2
        lim = m + thr * np.sqrt(s / (c.shape[1] - 1)) - shift[i]
        n = 0
        for v in x[i]:
            n = n + 1 if v > lim else 0
            if n == 70:
                out[i] = True
                break
    return out


def simulate_detection(ratio, seed_, sizes, runs=100):
    """FigS5.m: fraction of simulated responses detected, per unit (rows) and size. ratio is each unit's control mean
    over its SD; the trace is in units of the SD, which leaves the detection unchanged."""
    from scipy.interpolate import CubicSpline
    k = np.r_[np.arange(0, 1501, 25), np.arange(1525, 2501, 25)]
    W = CubicSpline(k, np.eye(len(k)))(np.arange(2501)).astype(np.float32)
    step = W[:, 61:].sum(1)                                         # response to a unit step at the points after 1500
    Wc, Wt = W[499:1199].T, W[1499:2200].T
    rng = np.random.default_rng(seed_)
    out = np.zeros((len(ratio), len(sizes)), np.float32)
    for i, r in enumerate(ratio):
        z = rng.standard_normal((len(sizes) * runs, len(k)), np.float32)
        a = np.repeat(np.asarray(sizes) * r, runs).astype(np.float32)
        z[:, 61:] += a[:, None]
        out[i] = _found(z @ Wc, z @ Wt, np.zeros(len(a), np.float32), THRESHOLD).reshape(len(sizes), runs).mean(1)
    return out


# ---------------------------------------------------------------- the paper's units in both datasets
def subset(o, m):
    """The units m (a mask) of a dict of arrays from activity() or load_list()."""
    n = len(o['area'])
    return {k: (v[m] if isinstance(v, np.ndarray) and len(v) == n else
                [x for x, q in zip(v, m) if q] if isinstance(v, list) and len(v) == n else v) for k, v in o.items()}


def _run(job):
    R, S, kw = job
    return activity(R, S, **kw)


def activities(jobs, S, workers=4):
    """activity() for several (records, options), in parallel."""
    slim = {f: dict(trials=s['trials']) for f, s in S.items()}
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(_run, [(R, slim, kw) for R, kw in jobs]))


# ---------------------------------------------------------------- summaries of the pair analyses
def summary(ccf, sur, lags=slice(20, 31), keep=None):
    """What the CCF claims use, of one period: signed peaks, their surrogates, 95th percentiles, KS test, significant
    pairs, and the population mean with its shifted band."""
    c = dict(ccf=ccf, sur=sur)
    pk, su, q = peaks(c, lags, keep)
    k = np.ones(len(ccf), bool) if keep is None else keep
    sig = np.abs(pk) > q
    st, p, _ = ks_permutation(np.abs(pk), su)
    m = ccf[k].mean(0)
    band = shifted_band(sur[k].mean(0, dtype=float))
    chance = (su > q[:, None]).mean(0)                             # each surrogate set in the place of the data
    return dict(n=len(pk), peak=pk, q95=q, sig=sig, ks=st, p=p, mean=m, lo=band[0], hi=band[1], raw=sur[k].mean(0, dtype=float),
                out=int(((m < band[0]) | (m > band[1])).sum()), chance95=np.percentile(chance, 95), r=np.corrcoef(np.abs(pk), q)[0, 1], keep=k)


def load_ccf(name, ccf, sur):
    """Stored CCFs and surrogates (pairs by lags; pairs by sets by lags) per period, without empty pairs."""
    x = mat(name)
    out = {}
    for e, p in enumerate(PERIODS):
        c, s = x[ccf][e].T, x[sur][e].transpose(0, 2, 1)
        k = np.isfinite(c).all(1) & (np.abs(c).sum(1) > 0)
        out[p] = dict(ccf=c[k], sur=s[k].astype(np.float32), keep=k)
    return out
