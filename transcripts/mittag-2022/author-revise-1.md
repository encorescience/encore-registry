# mittag-2022 · author-revise-1 · run 51942506776

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; cat docs/protocol.md; ls -R entries/mittag-2022 transcripts/mittag-2022 paper questions | head -80
```

**Agent calls Bash**

```bash
cat transcripts/mittag-2022/verifier-1-report.md
```

```
## A. Outcomes

The claims file has 21 claims. The notebook tests 1 and treats 20 as blocked. I agree with that split.

| Claim | Outcome | Reason |
|---|---|---|
| sec32-reliable-assr | **reproduced**, for the one infant tested only | Cell 18, all temporal sensors, average over 110 epochs. Reading (a): z = 10.9 (null 95th percentile 7.2) with the -0.2 to 0 s baseline, and 1.87 (0.95) with -1 to 0 s. Reading (b): r = 0.036 (0.017) and 0.065 (0.024). All p = 0.005 and hold for five seeds; r peaks at the 40 ms lag (cell 20). The level is an assumption, the response is weak, and "high" signal-to-noise is not shown (B1 to B4). |
| fig2c-auditory-cortex-maximum | blocked, data_missing | Needs a grand average over infants in source space. The archive has one infant and only a README under `derivatives/freesurfer`. |
| fig3-theta-reduced-at-risk | blocked, data_missing | One infant, no risk label. |
| disc41-theta-reduced-at-both-ages | blocked, data_missing | No groups, and no second infant or age. |
| table2-alpha-beta-no-group-difference | blocked, data_missing | No groups. |
| table2-gamma-no-group-difference | blocked, data_missing | No groups. |
| disc41-no-hemisphere-effect | blocked, data_missing | The hemisphere term needs the full model over infants. Cell 26 gives left and right values for one infant, which cannot test it. |
| fig4-at-risk-left-theta-words-understood | blocked, data_missing | No CDI scores, one infant. |
| fig4-control-right-theta-words-understood | blocked, data_missing | Same. |
| fig4-control-theta-gestures | blocked, data_missing | Same. |
| fig4-at-risk-left-theta-late-gestures | blocked, data_missing | Same. |
| disc43-gesture-correlation-counts | blocked, data_missing | Same. |
| disc43-gesture-means-similar | blocked, data_missing | No CDI scores. |
| fig4-control-left-theta-combined-words | blocked, data_missing | No CDI scores, one infant. |
[... 66 more lines not kept]
```

```
<persisted-output>
Output too large (50.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1a5ecd8a-6b1c-4927-a62b-e71a97cbb1fe/tool-results/bql8m5hbl.txt

Preview (first 2KB):
Sat Dec 26 11:51:29 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,420p docs/protocol.md
```

```
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,900p docs/protocol.md; git ls-files | grep -i mittag; ls -la entries/mittag-2022 paper; nproc; free -g
```

```
the notes. The outcome is the one under the claim's own seed: the criterion
  is applied as it is written. When the five do not all give that outcome,
  set `seed_sensitive: true` on the outcome (step 5).
- **Put loading and reusable measures in a helper module**, so later notebooks
  on the dataset can import it. Say in its docstring where a parameter comes
  from: the claim's criterion (which cites the paper or its code), the
  passage of the paper it was taken from (author, step 1.6), an assumption
  (say what and why), or a standard choice for a detail that cannot change a
  result (say so).
- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
  Aim for under ten minutes, and keep every notebook under sixty in your own
  run. The verifier's re-run and the pull request's checks allow eighty, as a
  download from the archive can be slower there; that margin is not for
  using. If the analysis
  runs many small model fits, limit linear-algebra threads to one.
- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
  with the agent itself. Read a large file as a stream (decompress and iterate
  over it, or read the slices needed), not whole into memory; hold one large
  file's contents at a time; and run in parallel only as many as fit. A run
  that exhausts the memory ends the whole job, with nothing saved: on
[... 417 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/mittag-2022-01.yaml entries/mittag-2022/README.md entries/mittag-2022/entry.yaml entries/mittag-2022/requirements.in; ls -la executed executed/mittag-2022 2>&1 | head -30; ls questions | head
```

```
schema_version: 3
id: mittag-2022-01
datasets:
  - archive: openneuro
    id: ds004229
    version: 1.0.3
    doi: 10.18112/openneuro.ds004229.v1.0.3
    relation: primary
paper: doi:10.3390/ijerph19031180
date: 2026-12-26
entry: mittag-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 345 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/mittag-2022/amnoise.py
```

```
"""Load and analyse the amplitude-modulated noise MEG recording of OPENNEURO:ds004229 (1.0.3).

The dataset is the example recording of Mittag, Larson, Taulu, Clarke and Kuhl (2022),
doi:10.3390/ijerph19031180. Everything is streamed from the pinned snapshot into memory; nothing is
written to disk.

Where each parameter comes from ("Methods" are the paper's):
- tSSS window 8 s, correlation limit 0.95; median head position; two magnetometer and two
  gradiometer cardiac projectors: Methods 2.6, paragraph 1.
- Flat channel limits (1e-13 T/m, 1e-15 T): Methods 2.5.
- Wavelets 2 to 80 Hz in 0.5 Hz steps, each of fixed 1 s duration, 40 ms lag, z-score against the
  baseline, the six bands: Methods 2.6, paragraph 4.
- Baseline (-0.2, 0 s): Methods 2.6, paragraph 3, where it is given for the noise covariance
  (reading O2a of the claims file). The second window (-1, 0 s) is reading O2b.
- Stimulus: 0.3 s constant envelope, 6 s of modulation rising linearly from 2 to 80 Hz, 0.3 s
  constant envelope: Methods 2.4.
- Assumption: "fixed duration of 1 s" is n_cycles / frequency = 1 s, the time window of a Morlet
  wavelet in MNE-Python, so that its Gaussian has a standard deviation of 1 / (2 pi) s. The variant
  is a kernel 1 s long in all (standard deviation 0.1 s, cut at 5 standard deviations each side).
- Assumption: the modulation is a full-depth sinusoid and starts at its maximum; the dataset holds no
[... 416 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/mittag-2022/reproduce_mittag_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n#### {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags')}"); print(''.join(c['source']))
E
```

```
#### 0 markdown 297b3cd9 None
# Reproducing Mittag et al. (2022) from OPENNEURO:ds004229

**Paper.** Mittag M, Larson E, Taulu S, Clarke M, Kuhl PK (2022). Reduced Theta Sampling in Infants at Risk for
Dyslexia across the Sensitive Period of Native Phoneme Learning. *Int. J. Environ. Res. Public Health* 19(3), 1180.
[doi:10.3390/ijerph19031180](https://doi.org/10.3390/ijerph19031180). The claims file was written from the version of
record (PMC8835181).

**Dataset.** [OPENNEURO:ds004229](https://openneuro.org/datasets/ds004229/versions/1.0.3), snapshot 1.0.3,
doi:10.18112/openneuro.ds004229.v1.0.3. The paper cites no version, and does not cite the dataset (its data statement
says the data are available on request), so the most recent snapshot is used. The four snapshots hold the same recording; 1.0.2 and 1.0.3 add the
calibration and cross-talk files, which this analysis needs. The `id` (checksum) of every file is printed below.

**What the dataset holds.** One recording of one infant with the paper's stimulus, and an empty-room recording. It has no
second infant, no risk group, no language scores and no parent data, so one claim of 21 can be tested, on one infant.

| Claim | Status |
|---|---|
| sec32-reliable-assr | tested, on one infant |
| fig2c-auditory-cortex-maximum | blocked: data missing |
[... 436 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,140p claims/mittag-2022.yaml; cat transcripts/mittag-2022/author-report.md
```

```
# Claims for Mittag, Larson, Taulu, Clarke & Kuhl (2022), "Reduced Theta Sampling in Infants at
# Risk for Dyslexia across the Sensitive Period of Native Phoneme Learning", Int. J. Environ. Res.
# Public Health 19(3), 1180, doi:10.3390/ijerph19031180.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4). The reader saw only the title and
# description of the dataset on the archive, and none of its data.
#
# Text read: the version of record as served by Europe PMC (PMC8835181, open access JATS), full
# text with Methods, tables and figure legends (paper/10.3390-ijerph19031180.txt). The text cites
# no supplement and none is recorded for it. No PDF was supplied, so the figures were not seen, and
# nothing here is read off a figure.
#
# Code: the paper links to no analysis code, so none was read. The Methods name MNE-Python 0.19.2,
# MaxFilter, FreeSurfer and statsmodels.
#
# The data the paper used. Final sample of 53 infants from English-speaking homes: 24 at 6 months
# (12 at risk for dyslexia, 12 control) and 29 at 12 months (14 at risk, 15 control). Three of the
# infants recruited (31 and 48) took part at both ages; whether they are in the final sample is not
# said. Risk means a biological parent with diagnosed dyslexia and a further
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/mittag-2022/result.json executed/mittag-2022/.clean-run.json; python3 - <<'E'
import json
nb=json.load(open('executed/mittag-2022/reproduce_mittag_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    t=''.join(''.join(o.get('text',o.get('data',{}).get('text/plain',''))) for o in c['outputs'])
    print(f"\n#### {i}\n"+t)
E
```

```
{
 "entry": "mittag-2022",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_mittag_2022.ipynb",
   "ok": true,
   "seconds": 395,
   "error": null
  }
 ]
}
{
 "entry": "mittag-2022",
 "hash": "3072b329f01635f2b33e8db540bfade931839943d4ec3b97158332529692dc07",
 "finished": 1798284390,
 "results": [
  {
   "notebook": "reproduce_mittag_2022.ipynb",
   "ok": true,
[... 357 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/2.4/,/3. Results/p' paper/*.txt | cut -c1-6000 | head -120; ls executed/mittag-2022/.venv/bin | head -20; python tools/entry.py --help; cat questions/README.md | head -40; grep -ln "verifications:" attempts/*.yaml | head -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/mittag-2022 && python3 - <<'E'
p='amnoise.py'; s=open(p).read()
old=s[s.index("def epochs_array("):s.index("def epoch_noise(")]
new='''def sensor_data(raw):
    """The 306 MEG channels at 200 Hz, and their info.

    In fT (magnetometers) and fT/cm (gradiometers), so that power does not underflow in float32."""
    low = raw.copy().pick("meg").resample(FS)
    data = low.get_data()
    data *= np.where([n.endswith("1") for n in low.ch_names], 1e15, 1e13)[:, None]
    return data, low.info


def epochs_array(data, onsets):
    """Epochs (n, sensors, time) from TMIN to TMAX around onsets in seconds, of 200 Hz data."""
    n = int(round((TMAX - TMIN) * FS)) + 1
    starts = np.round((np.asarray(onsets) + TMIN) * FS).astype(int)
    keep = (starts >= 0) & (starts + n <= data.shape[1])
    epochs = np.stack([data[:, s:s + n] for s in starts[keep]])
    return detrend(epochs, axis=-1).astype(np.float32), keep


def empty_room(url, raw, cal, ctc):
    """The empty-room recording, with the tSSS settings of the infant's and no movement to correct.

    MNE-Python gives it the head position and the coils of the infant's recording (raw), so that the same
    expansion is applied to both."""
    empty = load_raw(url)
    empty = mne.preprocessing.maxwell_filter_prepare_emptyroom(empty, raw=raw, emit_warning=False)
    empty.notch_filter([60, 120, 180], picks="meg")
    empty.pick("meg").resample(FS_SSS)
    return mne.preprocessing.maxwell_filter(empty, st_duration=8.0, st_correlation=0.95,
                                            calibration=cal, cross_talk=ctc)


'''
s=s.replace(old,new)
s=s.rstrip()+'''


def ridge_bands(line, rate):
    """Mean along the ridge within each band: (..., sweep time) to (..., band)."""
    return np.stack([line[..., (rate >= lo) & (rate <= hi)].mean(-1) for lo, hi in BANDS.values()], -1)


def _pseudo_piece(onset_sets):
    data, stim, sets = (_SHARED[k] for k in ("data", "stim", "sets"))
    times = TIMES[::4]
    out = []
    for onsets in onset_sets:
        power = tfr(epochs_array(data, onsets)[0].mean(0))
        bands = {}
        for label, window in BASELINES.items():
            values = ridge_bands(*ridge(zscore(power, times, window), times))
            bands.update({(label, name): values[index].mean(0) for name, index in sets.items()})
        out.append((summarise(power, stim, sets, times), bands))
    return out


def pseudo_onsets(onsets, count, rng, last):
    """The real onsets, each moved by its own random time of up to 5 s either way (the stimuli are 8.6
    to 10.6 s apart), kept where a whole epoch fits."""
    moved = np.asarray(onsets) + rng.uniform(-5, 5, (count, len(onsets)))
    return np.clip(moved, -TMIN, last - TMAX - 0.01)


def pseudo_test(data, onsets, sets, count, seed):
    """The measures of evoked_test, and z per band, for the real onsets and for pseudo-triggers."""
    stim = tfr(envelope(TIMES)[None])[0]
    moved = pseudo_onsets(onsets, count, np.random.default_rng(seed), data.shape[1] / FS)
    _SHARED.update(data=data, stim=stim, sets=sets)
    real = _pseudo_piece([onsets])[0]
    null = [row for part in _parallel(_pseudo_piece, np.array_split(moved, WORKERS)) for row in part]
    _SHARED.clear()
    return real, null, moved


def _ridge_power_piece(signs):
    x = _SHARED["epochs"]
    return [ridge_bands(*ridge(tfr(np.tensordot(row, x, 1) / len(x)), TIMES[::4])) for row in signs]


def ridge_snr(epochs, count, seed):
    """Power of the average along the modulation rate, per sensor and band, over the mean power there of
    sign-flipped averages: 1 is noise alone. Returns the ratio, and that of each sign-flipped average."""
    signs = sign_flips(len(epochs), count, np.random.default_rng(seed))
    real = ridge_bands(*ridge(tfr(epochs.mean(0)), TIMES[::4]))
    _SHARED.update(epochs=epochs)
    null = np.array([v for part in _parallel(_ridge_power_piece, np.array_split(signs, WORKERS)) for v in part])
    _SHARED.clear()
    return real / null.mean(0), null / null.mean(0)


def detection_rate(epochs, wave, sizes, count, seed):
    """How often evoked_test's rule finds a wave of a given size, in averages that hold no response.

    Each of count sign-flipped averages gets the wave added at each size, and is compared with the 95th
    percentile of count other sign-flipped averages."""
    rng = np.random.default_rng(seed)
    times, stim = TIMES[::4], tfr(envelope(TIMES)[None])[0]
    sets = {"set": np.arange(epochs.shape[1])}
    averages = lambda: np.tensordot(sign_flips(len(epochs), count, rng), epochs, 1) / len(epochs)
    measure = lambda x: np.array([list(summarise(tfr(a), stim, sets, times).values()) for a in x])
    level = np.quantile(measure(averages()), 0.95, axis=0)      # (baseline, reading)
    hosts, rows = averages(), []
    for size in sizes:
        found = measure(hosts + (size * wave).astype(np.float32))
        found = (found > level) & (found > 0)
        rows.append(dict(size=size, **{f"({'ab'[k]}) {label}": found[:, b, k].mean()
                                       for b, label in enumerate(BASELINES) for k in (0, 1)},
                         all_four=found.all((1, 2)).mean()))
    return pd.DataFrame(rows)


def moved_reference(z, times, stim, sets):
    """Both measures of each sensor set, and the same with the ridge and the stimulus TFR moved by 1 to
    5 s within the sweep, wrapping round, in 0.25 s steps."""
    f, on = band_mask(times, 4, 80)
    t = np.arange(AM_START, AM_START + AM_LENGTH - 1e-9, 0.02)
    use = modulation_rate(t) >= 4
    fi = np.round((modulation_rate(t[use]) - FREQS[0]) / 0.5).astype(int)
    part = stim[f][:, on]
    step = times[1] - times[0]

    def at(shift):
        u = AM_START + (t[use] - AM_START + shift) % AM_LENGTH
        line = z[:, fi, np.round((u + LAG - times[0]) / step).astype(int)]
        other = stim.copy()
        other[np.ix_(f, on)] = np.roll(part, int(round(shift / step)), axis=1)
        return line.mean(1), correlation(z, other, f, on)
    real, moved = at(0), [at(s) for s in np.arange(1, 5.01, .25)]
    return {name: [(real[k][i].mean(), np.mean([m[k][i].mean() for m in moved]),
                    np.max([m[k][i].mean() for m in moved])) for k in (0, 1)] for name, i in sets.items()}
'''
open(p,'w').write(s)
E
mkdir -p $TMPDIR/dev; echo $TMPDIR
cat > $TMPDIR/dev/prep.py <<'E'
import sys,time,resource; sys.path.insert(0,sys.argv[1])
import amnoise as A, numpy as np, mne, os
out=os.path.dirname(os.path.abspath(__file__))
t=time.time(); say=lambda *a: print(round(time.time()-t),*a,flush=True)
files=A.list_files(); events=A.read_tsv(files.url["sub-102/meg/sub-102_task-amnoise_events.tsv"])
raw=A.load_raw(files.url[A.MEG]); say('loaded')
cal=A.read_calibration(files.url["sub-102/meg/sub-102_acq-calibration_meg.dat"]); ctc=A.read_crosstalk(files.url["sub-102/meg/sub-102_acq-crosstalk_meg.fif"])
E_URL=files.url["sub-emptyroom/ses-20000101/meg/sub-emptyroom_ses-20000101_task-noise_meg.fif"]
er=A.empty_room(E_URL,raw.copy().crop(0,1),cal,ctc); say('empty',er)
pos=A.head_positions(raw); say('pos')
plain=A.maxwell(raw,None,cal,ctc,sss=False) if False else None
clean=A.maxwell(raw,pos,cal,ctc); say('sss')
A._SHARED.clear()
import copy
_mt=A.median_transform
pl=A.maxwell(raw,pos,cal,ctc,sss=False); say('plain')
del raw
pd_,info=A.sensor_data(pl); del pl
pe,_=A.epochs_array(pd_,events.onset); del pd_
proj,beats=A.cardiac_projectors(clean); clean.pick('meg')
d,info=A.sensor_data(clean); un,_=A.epochs_array(d,events.onset); del d
clean.del_proj(); clean.add_proj(proj).apply_proj(); d,info=A.sensor_data(clean); ep,_=A.epochs_array(d,events.onset); del clean
er.del_proj(); er.add_proj(proj).apply_proj(); e,_=A.sensor_data(er)
np.savez(out+'/d.npz',ep=ep,un=un,pe=pe,cont=d.astype(np.float32),er=e.astype(np.float32),onset=events.onset.values)
mne.io.write_info(out+'/x-info.fif',info)
say('done',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
cd ../..; time executed/mittag-2022/.venv/bin/python $TMPDIR/dev/prep.py entries/mittag-2022 2>&1 | tail -30; date -u
```

```
/tmp/claude-1001
25 loaded
38 empty <Raw | 306 x 48800 (122.0 s), ~114.3 MiB, data loaded>
171 pos
306 sss
349 plain
369 done 8.634868

real	6m11.368s
user	18m31.192s
sys	0m34.474s
Sat Dec 26 11:59:10 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/common.py <<'E'
import sys,time,os; sys.path.insert(0,'entries/mittag-2022')
import amnoise as A, numpy as np, pandas as pd, mne, zlib
A.WORKERS=2
pd.set_option("display.width",220); pd.set_option("display.max_columns",40)
o=os.path.dirname(os.path.abspath(__file__)); D=np.load(o+'/d.npz'); info=mne.io.read_info(o+'/x-info.fif')
SEED=zlib.crc32(b"mittag-2022/sec32-reliable-assr")
sets,kinds=A.sensor_sets(info); temporal=np.concatenate([sets["Left temporal"],sets["Right temporal"]])
nl=len(sets["Left temporal"])
local={"all temporal":np.arange(len(temporal)),"left temporal":np.arange(nl),"right temporal":np.arange(nl,len(temporal)),"MEG2421":np.where(temporal==sets["MEG2421"][0])[0]}
t0=time.time()
E
cat > $TMPDIR/dev/a.py <<'E'
from common import *
cont=D['cont'][temporal]; on=D['onset']
real,null,moved=A.pseudo_test(cont,on,local,200,SEED+3)
for key in real[0]:
    for k in (0,1):
        n=np.array([x[0][key][k] for x in null]); print(key,'ab'[k],np.round([real[0][key][k],n.mean(),np.quantile(n,.95),n.max(),(1+(n>=real[0][key][k]).sum())/201],3))
for key in real[1]:
    n=np.array([x[1][key] for x in null]); print(key,'bands',real[1][key].round(2),'95',np.quantile(n,.95,axis=0).round(2),'p',((1+(n>=real[1][key]).sum(0))/201).round(3))
print(time.time()-t0)
ep=D['ep'][:,temporal]
r,n=A.ridge_snr(ep,100,SEED+4)
for name,i in local.items(): print(name,'snr',r[i].mean(0).round(2),r[i].mean().round(2),'95',np.quantile(n[:,i].mean(1),.95,axis=0).round(2),np.quantile(n[:,i].mean((1,2)),.95).round(2))
print(time.time()-t0)
E
cat > $TMPDIR/dev/b.py <<'E'
from common import *
er=D['er'][temporal]; print('er s',er.shape[1]/200)
ep=D['ep']; pe=D['pe']
g=kinds[temporal]=='grad'
for nm,x in (('after',ep),('before',pe)): print(nm,'noise',np.median(A.epoch_noise(x[:,kinds=='grad'])))
rows=[]
starts=np.random.default_rng(SEED+5).uniform(2.5,er.shape[1]/200-8.52-9*9.7,10)
for s in starts:
    e,_=A.epochs_array(er,s+9.7*np.arange(10)); t=A.evoked_test(e,{"all temporal":local["all temporal"]},[SEED],count=100); rows.append(((t.value>t.null_95)&(t.value>0)).values)
print('er holds',np.array(rows).astype(int).tolist(),time.time()-t0)
u=A.TIMES-A.LAG
wave=np.where((u>=A.AM_START)&(u<A.AM_START+A.AM_LENGTH),2*A.envelope(u)-1,0)
idx=np.array([i for i in sets["Right temporal"] if kinds[i]=="grad"][:13])
print(A.detection_rate(ep[:,idx],wave,(0,.05,.1,.15,.2,.3,.5),100,SEED+6)); print(time.time()-t0)
E
P=executed/mittag-2022/.venv/bin/python
( $P $TMPDIR/dev/a.py > $TMPDIR/dev/a.log 2>&1 & $P $TMPDIR/dev/b.py > $TMPDIR/dev/b.log 2>&1 & wait ); cat $TMPDIR/dev/a.log $TMPDIR/dev/b.log
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/c.py <<'E'
from common import *
ep=D['ep']; noise=A.epoch_noise(ep[:,kinds=='grad']); order=np.argsort(noise)
print('noise top',np.sort(noise)[::-1][:15].round())
co=A.TIMES[::8]; stim8=A.tfr(A.envelope(A.TIMES)[None],step=8)[0]
x=ep[:,temporal]; cuts=[0,60,70,80,90,100,105,107,109,110]; tot=0
for a,b in zip(cuts[:-1],cuts[1:]):
    tot=tot+A.single_trial_power(x[order[a:b]])*(b-a)
    for lab,w in A.BASELINES.items():
        ref=A.moved_reference(A.zscore(tot/b,co,w),co,stim8,{"all temporal":local["all temporal"]})["all temporal"]
        print(b,lab,'z,moved mean,max',np.round(ref[0],3),'r',np.round(ref[1],3))
print(time.time()-t0)
E
cat > $TMPDIR/dev/d.py <<'E'
from common import *
ep=D['ep']; pe=D['pe']; k=kinds[temporal]
v={'mag':(ep[:,temporal[k=='mag']]),'grad':ep[:,temporal[k=='grad']],'before tSSS':pe[:,temporal]}
for n,x in v.items():
    print(n,x.shape); print(A.evoked_test(x,{"all":np.arange(x.shape[1])},[SEED]).drop(columns='seed').round(3).to_string())
print(time.time()-t0)
E
P=executed/mittag-2022/.venv/bin/python
( $P $TMPDIR/dev/c.py > $TMPDIR/dev/c.log 2>&1 & $P $TMPDIR/dev/d.py > $TMPDIR/dev/d.log 2>&1 & wait ); cat $TMPDIR/dev/c.log $TMPDIR/dev/d.log
```

```
('-0.2 to 0 s', 'all temporal') a [1.0909e+01 4.3260e+00 5.6400e+00 7.0710e+00 5.0000e-03]
('-0.2 to 0 s', 'all temporal') b [0.036 0.    0.011 0.016 0.005]
('-0.2 to 0 s', 'left temporal') a [1.1408e+01 4.2970e+00 6.0500e+00 7.5480e+00 5.0000e-03]
('-0.2 to 0 s', 'left temporal') b [ 0.035 -0.     0.014  0.027  0.005]
('-0.2 to 0 s', 'right temporal') a [1.041e+01 4.355e+00 6.265e+00 8.142e+00 5.000e-03]
('-0.2 to 0 s', 'right temporal') b [0.038 0.    0.014 0.018 0.005]
('-0.2 to 0 s', 'MEG2421') a [1.3226e+01 4.2590e+00 9.0720e+00 2.1628e+01 2.0000e-02]
('-0.2 to 0 s', 'MEG2421') b [0.016 0.001 0.055 0.081 0.264]
('-1 to 0 s', 'all temporal') a [1.865 0.606 0.906 1.034 0.005]
('-1 to 0 s', 'all temporal') b [0.065 0.    0.015 0.023 0.005]
('-1 to 0 s', 'left temporal') a [1.918 0.607 0.96  1.117 0.005]
('-1 to 0 s', 'left temporal') b [ 0.063 -0.     0.019  0.041  0.005]
('-1 to 0 s', 'right temporal') a [1.812 0.606 0.979 1.151 0.005]
('-1 to 0 s', 'right temporal') b [0.067 0.001 0.02  0.034 0.005]
('-1 to 0 s', 'MEG2421') a [3.572 0.598 1.646 2.635 0.005]
('-1 to 0 s', 'MEG2421') b [0.179 0.001 0.06  0.111 0.005]
('-0.2 to 0 s', 'all temporal') bands [ 7.09 10.72  8.48  7.86  8.69 14.53] 95 [10.75 10.5   7.86  7.81  6.79  6.76] p [0.169 0.05  0.025 0.055 0.02  0.005]
('-0.2 to 0 s', 'left temporal') bands [13.15  5.7   8.3   7.6   9.5  15.86] 95 [13.7  12.79  7.91  8.83  8.34  7.31] p [0.065 0.308 0.055 0.085 0.03  0.005]
('-0.2 to 0 s', 'right temporal') bands [ 1.02 15.73  8.65  8.13  7.89 13.19] 95 [11.17 12.7   9.33  8.78  7.85  7.59] p [0.756 0.03  0.08  0.085 0.055 0.005]
('-0.2 to 0 s', 'MEG2421') bands [ 7.19 46.02 15.51 11.72  3.8  10.06] 95 [17.85 30.64 19.24 20.82 15.04 13.58] p [0.239 0.03  0.09  0.134 0.393 0.129]
[... 23 more lines not kept]
```

```
noise top [579. 524. 480. 469. 467. 458. 435. 429. 425. 420. 414. 409. 407. 404.
 391.]
60 -0.2 to 0 s z,moved mean,max [0.937 1.08  1.672] r [-0.006 -0.004  0.003]
60 -1 to 0 s z,moved mean,max [-0.034  0.013  0.125] r [-0.008 -0.003  0.006]
70 -0.2 to 0 s z,moved mean,max [2.291 2.462 3.067] r [-0.006 -0.004  0.002]
70 -1 to 0 s z,moved mean,max [0.272 0.308 0.461] r [-0.009 -0.003  0.011]
80 -0.2 to 0 s z,moved mean,max [1.249 1.263 1.693] r [-0.003 -0.001  0.005]
80 -1 to 0 s z,moved mean,max [-0.022  0.026  0.133] r [-0.008  0.     0.01 ]
90 -0.2 to 0 s z,moved mean,max [-0.514 -0.588  0.324] r [-0.002 -0.     0.014]
90 -1 to 0 s z,moved mean,max [-0.688 -0.685 -0.518] r [-0.001 -0.     0.019]
100 -0.2 to 0 s z,moved mean,max [ 0.63  -0.019  0.686] r [ 0.005 -0.     0.011]
100 -1 to 0 s z,moved mean,max [-0.42  -0.502 -0.381] r [ 0.005 -0.     0.014]
105 -0.2 to 0 s z,moved mean,max [2.453 1.45  4.486] r [ 0.007 -0.001  0.035]
105 -1 to 0 s z,moved mean,max [ 0.029 -0.231  0.212] r [ 0.016 -0.003  0.037]
107 -0.2 to 0 s z,moved mean,max [3.609 1.863 5.142] r [ 0.014 -0.002  0.037]
107 -1 to 0 s z,moved mean,max [ 0.125 -0.185  0.293] r [ 0.021 -0.003  0.04 ]
109 -0.2 to 0 s z,moved mean,max [5.302 2.316 5.379] r [ 0.026 -0.004  0.031]
109 -1 to 0 s z,moved mean,max [ 0.162 -0.198  0.148] r [ 0.026 -0.003  0.032]
110 -0.2 to 0 s z,moved mean,max [7.449 3.687 6.706] r [ 0.028 -0.005  0.022]
110 -1 to 0 s z,moved mean,max [0.514 0.088 0.423] r [ 0.025 -0.004  0.024]
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/e.py <<'E'
from common import *
from scipy.signal import hilbert
from scipy.fft import rfft,irfft,next_fast_len
ep=D['ep']; pe=D['pe']; un=D['un']; T=A.TIMES
on=(T>=A.AM_START)&(T<A.AM_START+A.AM_LENGTH)
def mf(avg,lo,hi,lags):
    # complex matched filter to the modulation, over the part of the sweep with rate lo..hi; fraction of variance
    rate=A.modulation_rate(T); out=[]
    u0=T-A.AM_START; phase=2*np.pi*(2*u0+78*u0**2/12)
    use=np.where(on&(rate>=lo)&(rate<=hi))[0]
    c=np.exp(-1j*phase[use])*np.hanning(len(use))**.5
    for L in lags:
        x=avg[...,use+L]; x=x-x.mean(-1,keepdims=True)
        out.append(np.abs(x@c)**2/len(use)**2)
    return np.array(out) # lag,sensor
lags=np.arange(-40,61,2) #5ms samples
oth=np.setdiff1d(np.arange(306),temporal)
rng=np.random.default_rng(1)
fl=A.sign_flips(110,60,rng)
for nm,x in (('after',ep),('noproj',un),('before',pe)):
  for lo,hi in ((4,80),(4,30),(30,80)):
    m=mf(x.mean(0),lo,hi,lags)
    nul=np.array([mf(np.tensordot(s,x,1)/110,lo,hi,lags) for s in fl[:30]]) if (lo,hi)==(4,80) else None
    for sn,ix in (('temporal',temporal),('other',oth)):
        w=(1/x[:,ix].var((0,2))) # noise-weighted
        c=(m[:,ix]*w).mean(1); b=np.argmax(c)
        extra='' 
        if nul is not None:
            nn=(nul[:,:,ix]*w).mean(2); extra=f'null mean {nn.mean():.2e} max95 {np.quantile(nn.max(1),.95):.2e}'
        print(nm,lo,hi,sn,'peak lag ms',lags[b]*5,f'{c[b]:.2e}','profile',' '.join(f'{l*5}:{v/c.max():.2f}' for l,v in zip(lags[::2],c[::2])),extra,flush=True)
print(time.time()-t0)
E
timeout 170 executed/mittag-2022/.venv/bin/python $TMPDIR/dev/e.py
```

```
after 4 80 temporal peak lag ms 40 7.57e-06 profile -200:0.08 -180:0.10 -160:0.16 -140:0.09 -120:0.10 -100:0.13 -80:0.13 -60:0.12 -40:0.12 -20:0.18 0:0.25 20:0.23 40:1.00 60:0.24 80:0.22 100:0.13 120:0.10 140:0.16 160:0.19 180:0.14 200:0.14 220:0.08 240:0.20 260:0.16 280:0.16 300:0.14 null mean 1.07e-06 max95 2.48e-06
after 4 80 other peak lag ms 40 2.16e-06 profile -200:0.45 -180:0.42 -160:0.60 -140:0.56 -120:0.65 -100:0.42 -80:0.69 -60:0.56 -40:0.52 -20:0.41 0:0.59 20:0.71 40:1.00 60:0.78 80:0.61 100:0.56 120:0.62 140:0.60 160:0.65 180:0.41 200:0.60 220:0.48 240:0.65 260:0.51 280:0.71 300:0.36 null mean 1.24e-06 max95 2.36e-06
after 4 30 temporal peak lag ms 60 3.14e-05 profile -200:0.19 -180:0.23 -160:0.27 -140:0.26 -120:0.25 -100:0.33 -80:0.37 -60:0.26 -40:0.23 -20:0.28 0:0.28 20:0.45 40:0.83 60:1.00 80:0.69 100:0.30 120:0.27 140:0.49 160:0.61 180:0.52 200:0.41 220:0.39 240:0.46 260:0.43 280:0.31 300:0.26 
after 4 30 other peak lag ms 70 1.73e-05 profile -200:0.45 -180:0.45 -160:0.44 -140:0.58 -120:0.63 -100:0.57 -80:0.48 -60:0.46 -40:0.48 -20:0.52 0:0.52 20:0.54 40:0.70 60:0.96 80:0.93 100:0.65 120:0.55 140:0.74 160:0.92 180:0.75 200:0.57 220:0.75 240:0.92 260:0.74 280:0.56 300:0.56 
after 30 80 temporal peak lag ms 40 3.63e-06 profile -200:0.14 -180:0.15 -160:0.17 -140:0.14 -120:0.17 -100:0.14 -80:0.18 -60:0.15 -40:0.20 -20:0.19 0:0.49 20:0.48 40:1.00 60:0.42 80:0.33 100:0.25 120:0.16 140:0.31 160:0.19 180:0.21 200:0.18 220:0.12 240:0.25 260:0.16 280:0.22 300:0.22 
after 30 80 other peak lag ms 50 1.46e-06 profile -200:0.51 -180:0.42 -160:0.64 -140:0.59 -120:0.60 -100:0.64 -80:0.62 -60:0.62 -40:0.46 -20:0.44 0:0.66 20:0.73 40:0.98 60:0.75 80:0.63 100:0.53 120:0.63 140:0.74 160:0.65 180:0.53 200:0.50 220:0.50 240:0.52 260:0.51 280:0.58 300:0.55 
noproj 4 80 temporal peak lag ms 40 5.73e-06 profile -200:0.07 -180:0.12 -160:0.22 -140:0.28 -120:0.25 -100:0.14 -80:0.17 -60:0.12 -40:0.15 -20:0.23 0:0.30 20:0.20 40:1.00 60:0.44 80:0.29 100:0.21 120:0.20 140:0.17 160:
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/f.py <<'E'
from common import *
import json
f=A.list_files(); print(A.read_bytes(f.url["README"]).decode()); print(A.read_bytes(f.url["CHANGES"]).decode()); print(A.read_bytes(f.url["dataset_description.json"]).decode())
c=json.loads(A.read_bytes(f.url["sub-102/meg/sub-102_coordsystem.json"])); print(json.dumps(c)[:1800])
p={d['ident']:d['r'] for d in info['dig'] if d['kind']==1}; print({k:v.round(4) for k,v in p.items()})
fs,_=mne.io.read_fiducials(os.path.join(os.path.dirname(mne.__file__),'data/fsaverage/fsaverage-fiducials.fif')); q={d['ident']:d['r'] for d in fs}
for n,z in (('infant',p),('fsaverage',q)): print(n,np.linalg.norm(z[1]-z[3])*1000)
print(mne.bem.fit_sphere_to_headshape(info,units='mm',verbose='ERROR') )
print(f.loc[[i for i in f.index if 'emptyroom' in i],'size'])
E
executed/mittag-2022/.venv/bin/python $TMPDIR/dev/f.py
grep -n "verifications:" -A45 attempts/alasfour-2024-01.yaml | cut -c1-500
python3 - <<'E'
import json,glob
s=json.load(open([f for f in glob.glob('schemas/*') if 'attempt' in f][0]))
def find(o,k):
    if isinstance(o,dict):
        if k in o: return o[k]
        for v in o.values():
            r=find(v,k)
            if r: return r
print(json.dumps(find(s,'verifications'),indent=1)[:4500])
E
grep -n "2.03\|2021\|Mittag" paper/*.txt | cut -c1-300 | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/mittag-2022/amnoise.py'; s=open(p).read()
s=s.replace('''    empty = load_raw(url)
    empty = mne.preprocessing.maxwell_filter_prepare_emptyroom(empty, raw=raw, emit_warning=False)
''','''    empty = mne.preprocessing.maxwell_filter_prepare_emptyroom(load_raw(url), raw=_crop(raw, 0, 1)[0],
                                                               emit_warning=False)
''')
s=s.rstrip()+'''


LAGS = np.arange(-0.2, 0.3001, 0.01)


def chirp_match(averages, lags=LAGS):
    """Power of each average (..., time) at the phase of the modulation, 4 to 80 Hz, by lag: (lag, ...).

    The average is multiplied by the complex modulation (Methods 2.4) moved by the lag, and summed. The
    rate changes by 13 Hz per second, so the match falls off within about 20 ms of the true lag, far
    more sharply than the TFR. A constant phase between sound and response does not matter."""
    u = TIMES - AM_START
    use = np.where((u >= 0) & (u < AM_LENGTH) & (modulation_rate(TIMES) >= 4))[0]
    wave = np.exp(-2j * np.pi * (2 * u[use] + 78 * u[use] ** 2 / (2 * AM_LENGTH))) * np.sqrt(np.hanning(len(use)))
    out = []
    for shift in np.round(np.asarray(lags) * FS).astype(int):
        x = averages[..., use + shift]
        out.append(np.abs((x - x.mean(-1, keepdims=True)) @ wave) ** 2)
    return np.array(out)


def lag_profile(epochs, groups, count, seed):
    """chirp_match of the average, over the mean of sign-flipped averages (1 is noise alone), averaged over
    the sensors of each group; and the 95th percentile of the largest value over lags when flipped."""
    signs = sign_flips(len(epochs), count, np.random.default_rng(seed))
    null = np.stack([chirp_match(np.tensordot(row, epochs, 1) / len(epochs)) for row in signs])
    noise = null.mean((0, 1))
    real = chirp_match(epochs.mean(0)) / noise
    return {name: (real[:, i].mean(1), np.quantile((null[:, :, i] / noise[i]).mean(2).max(1), .95))
            for name, i in groups.items()}
'''
open(p,'w').write(s)
E
cat > $TMPDIR/dev/g.py <<'E'
from common import *
other=np.setdiff1d(np.arange(306),temporal); G={"temporal":temporal,"other":other}
for nm in ('ep','pe'):
    pr=A.lag_profile(D[nm],G,100,SEED+7)
    for k,(v,q) in pr.items(): print(nm,k,'peak',A.LAGS[v.argmax()].round(3),v.max().round(2),'95 of max',q.round(2),dict(zip(A.LAGS[18:30].round(2),v[18:30].round(2))))
# simulate: known lag
u=A.TIMES-.04; w=np.where((u>=.3)&(u<6.3),2*A.envelope(u)-1,0); m=A.chirp_match(w[None])[:,0]; print('sim',A.LAGS[m.argmax()],(m/m.max()).round(2)[18:32])
print(time.time()-t0)
E
cat > $TMPDIR/dev/h.py <<'E'
from common import *
A.WORKERS=3
r2,null=A.locking_null(D['ep'],[sets["Left hemisphere"],sets["Right hemisphere"]],200,SEED+1)
z=(null-null.mean(0))/null.std(0); zr=(r2-null.mean(0))/null.std(0)
sat=null.min(0)>.99
fw=np.array([(1+(z[:,~sat].max(1)>=v).sum())/201 for v in zr.ravel()]).reshape(r2.shape)
for c in (0,1):
  for h in (0,1):
    for b,band in enumerate(A.BANDS): print(c,h,band,r2[h,b,c].round(3),null[:,h,b,c].mean().round(3),np.quantile(null[:,h,b,c],.95).round(3),'min',null[:,h,b,c].min().round(3),'p',round((1+(null[:,h,b,c]>=r2[h,b,c]).sum())/201,3),'fw',fw[h,b,c].round(3),sat[h,b,c])
print(time.time()-t0)
E
P=executed/mittag-2022/.venv/bin/python
( $P $TMPDIR/dev/g.py > $TMPDIR/dev/g.log 2>&1 & $P $TMPDIR/dev/h.py > $TMPDIR/dev/h.log 2>&1 & wait ); cat $TMPDIR/dev/g.log $TMPDIR/dev/h.log
```

```
ep temporal peak 0.04 7.35 95 of max 2.09 {np.float64(-0.02): np.float64(1.15), np.float64(-0.01): np.float64(1.41), np.float64(0.0): np.float64(1.81), np.float64(0.01): np.float64(1.53), np.float64(0.02): np.float64(1.59), np.float64(0.03): np.float64(3.92), np.float64(0.04): np.float64(7.35), np.float64(0.05): np.float64(4.31), np.float64(0.06): np.float64(1.76), np.float64(0.07): np.float64(1.98), np.float64(0.08): np.float64(1.66), np.float64(0.09): np.float64(0.92)}
ep other peak 0.04 1.89 95 of max 1.79 {np.float64(-0.02): np.float64(0.7), np.float64(-0.01): np.float64(0.95), np.float64(0.0): np.float64(1.0), np.float64(0.01): np.float64(1.0), np.float64(0.02): np.float64(1.17), np.float64(0.03): np.float64(1.55), np.float64(0.04): np.float64(1.89), np.float64(0.05): np.float64(1.64), np.float64(0.06): np.float64(1.31), np.float64(0.07): np.float64(1.3), np.float64(0.08): np.float64(1.08), np.float64(0.09): np.float64(0.94)}
pe temporal peak 0.01 5.22 95 of max 2.63 {np.float64(-0.02): np.float64(1.5), np.float64(-0.01): np.float64(1.29), np.float64(0.0): np.float64(2.23), np.float64(0.01): np.float64(5.22), np.float64(0.02): np.float64(4.9), np.float64(0.03): np.float64(1.6), np.float64(0.04): np.float64(1.98), np.float64(0.05): np.float64(1.75), np.float64(0.06): np.float64(1.24), np.float64(0.07): np.float64(0.83), np.float64(0.08): np.float64(1.35), np.float64(0.09): np.float64(0.62)}
pe other peak 0.01 8.25 95 of max 2.26 {np.float64(-0.02): np.float64(1.76), np.float64(-0.01): np.float64(1.64), np.float64(0.0): np.float64(3.56), np.float64(0.01): np.float64(8.25), np.float64(0.02): np.float64(7.66), np.float64(0.03): np.float64(1.88), np.float64(0.04): np.float64(1.42), np.float64(0.05): np.float64(1.95), np.float64(0.06): np.float64(1.52), np.float64(0.07): np.float64(1.03), np.float64(0.08): np.float64(1.35), np.float64(0.09): np.float64(1.15)}
sim 0.0400000000000002 [0.   0.   0.   0.   0.   0.31 1.   0.31 0.   0.   0.   0.   0.   0.  ]
20.98648786544
[... 25 more lines not kept]
```

**Agent**

Analysis is settled, so I'm editing the notebook now.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit.py <<'E'
import json
P='entries/mittag-2022/reproduce_mittag_2022.ipynb'
nb=json.load(open(P)); C={c['id']:c for c in nb['cells']}
def src(i): return ''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(True)
def rep(i,*prs):
    s=src(i)
    for a,b in prs:
        assert s.count(a)==1,(i,a,s.count(a)); s=s.replace(a,b)
    put(i,s)
def after(i,cid,kind,s,tags=None):
    c={'cell_type':kind,'id':cid,'metadata':({'tags':tags} if tags else {}),'source':s.splitlines(True)}
    if kind=='code': c.update(execution_count=None,outputs=[])
    k=[x['id'] for x in nb['cells']].index(i); nb['cells'].insert(k+1,c); C[cid]=c
T=['claim:sec32-reliable-assr']

put('84127dd4','''files = A.list_files()
print(A.read_tsv(files.url["participants.tsv"]).to_string(index=False))
print("Units of age:", json.loads(A.read_bytes(files.url["participants.json"]))["age"]["Units"])
readme = A.read_bytes(files.url["README"]).decode()
print([l for l in readme.splitlines() if "infant subject" in l])
print("Papers of the authors that the README cites:", [l[-45:] for l in readme.splitlines() if l.startswith("- Mittag")])
marks = json.loads(A.read_bytes(files.url["sub-102/meg/sub-102_coordsystem.json"]))["AnatomicalLandmarkCoordinates"]
print("Distance between the ear landmarks: %.1f cm" % (100 * np.linalg.norm(np.subtract(marks["LPA"], marks["RPA"]))))
adult, _ = mne.io.read_fiducials(str(Path(mne.__file__).parent / "data/fsaverage/fsaverage-fiducials.fif"))
ears = {d["ident"]: d["r"] for d in adult}
print("The same in fsaverage, the adult template head of MNE-Python: %.1f cm" % (100 * np.linalg.norm(ears[1] - ears[3])))''')
rep('1206c94b',("import zlib\n","import zlib\nfrom pathlib import Path\n"))
after('84127dd4','b1c0a001','markdown','''The age of 15 years does not fit an infant, and the ears are 10.7 cm apart where the adult template has 16.5 cm. Fifteen months
does not fit either, as the paper's infants were 6 or 12 months old. The recording is taken as that of an infant, as the README says. The age
group is unknown, and the README cites two papers of the authors, so the files do not show that this infant is in the final sample of 53.''')
after('fbe421f7','b1c0a002','markdown','''The silence is 2.03 to 4.02 s, about two to four times what Methods 2.4 gives (1 to 1.2 s), and no interval fits the paper's value. The dataset does
not say why. The analysis uses the recorded onsets, and both baselines of the claim (-0.2 to 0 s and -1 to 0 s) lie inside the shortest silence. That the sound
lasts 6.6 s, as in the paper, is supported by the response to its end (shown below).''')
rep('08b3ad70',
 ("clean = A.maxwell(raw, positions, calibration, crosstalk)\ndel raw\n",
  '''clean = A.maxwell(raw, positions, calibration, crosstalk)
empty = A.empty_room(files.url["sub-emptyroom/ses-20000101/meg/sub-emptyroom_ses-20000101_task-noise_meg.fif"], raw, calibration, crosstalk)
data, _ = A.sensor_data(A.maxwell(raw, positions, calibration, crosstalk, sss=False))
before_sss, _ = A.epochs_array(data, events.onset)
del raw, data
'''),
 ("unprojected, info, kept = A.epochs_array(clean, events.onset)\n","data, info = A.sensor_data(clean)\nunprojected, _ = A.epochs_array(data, events.onset)\ndel data\n"),
 ("epochs, info, kept = A.epochs_array(clean, events.onset)\ndel clean\nsets, kinds = A.sensor_sets(info)\n",
  '''data, info = A.sensor_data(clean)
epochs, _ = A.epochs_array(data, events.onset)
sets, kinds = A.sensor_sets(info)
temporal = np.concatenate([sets["Left temporal"], sets["Right temporal"]])
continuous = data[temporal].astype(np.float32)
del clean, data
empty.del_proj()
empty.add_proj(projectors).apply_proj()
empty_data = A.sensor_data(empty)[0][temporal]
del empty
'''),
 ('print("Sensors:"','''print("The same before tSSS and movement compensation, median: %.0f" % np.median(A.epoch_noise(before_sss[:, kinds == "grad"])))
print("Empty-room recording: %.0f s" % (empty_data.shape[1] / A.FS))
print("Sensors:"'''))
rep('db442d6c',
 ('for side in ("Left", "Right"):\n    index','for step, source in (("after tSSS", epochs), ("before", before_sss)):\n  for side in ("Left", "Right"):\n    index'),
 ("x = sosfiltfilt(sos, epochs[:, index], axis=-1)","x = sosfiltfilt(sos, source[:, index], axis=-1)"),
 ("rows.append(dict(side=side","rows.append(dict(data=step, side=side"))
s=src('db442d6c').splitlines(True)
put('db442d6c',''.join(s))
rep('c2305852',("In the left temporal gradiometers the response","After tSSS, in the left temporal gradiometers the response"))
after('c2305852','b1c0a003','markdown','''### Is the response the infant's, or the equipment's?

The response along the sweep is about twice as strong before tSSS as after it (variants below), so interference locked to the sound has to be ruled
out. The time-frequency maps cannot do this, as they are too blurred in time to tell a lag of 10 ms from one of 40 ms. The average is therefore matched with the
modulation itself, phase included, moved by a lag. The match is given over that of sign-flipped averages (1 is noise). This check is not in the paper.''')
after('b1c0a003','b1c0a004','code','''delayed = A.TIMES - 0.04
known = np.where((delayed >= A.AM_START) & (delayed < A.AM_START + A.AM_LENGTH), 2 * A.envelope(delayed) - 1, 0)
print("A made signal with a lag of 40 ms is matched best at %.0f ms" % (1000 * A.LAGS[A.chirp_match(known[None])[:, 0].argmax()]))
groups = {"temporal": temporal, "all other": np.setdiff1d(np.arange(len(kinds)), temporal)}
shown = (A.LAGS > -0.015) & (A.LAGS < 0.085)
rows, best = {}, []
for step, x in (("before tSSS", before_sss), ("after tSSS", epochs)):
    for name, (profile, limit) in A.lag_profile(x, groups, 100, SEED + 7).items():
        rows[step, name] = profile[shown]
        best.append(dict(data=step, sensors=name, best_lag_ms=1000 * A.LAGS[profile.argmax()], match=profile.max(), flipped_95_of_largest=limit))
print("\\nLag of the best match, of lags from -200 to 300 ms:")
print(pd.DataFrame(best).round(2).to_string(index=False))
print("\\nMatch by lag (ms):")
print(pd.DataFrame(rows, index=(1000 * A.LAGS[shown]).round().astype(int)).T.round(1).to_string())''',['finding-sound-interference'])
after('b1c0a004','b1c0a005','markdown','''Before tSSS the signal locked to the modulation lags the sound by 10 to 20 ms and is stronger outside the temporal sensors than in them. tSSS, which removes what comes from
outside the head, takes it away, so it is consistent with interference from the equipment that plays the sound. After tSSS the lag is 40 ms, the lag the paper uses, and
the match is 7.4 times noise in the temporal sensors against 1.9 in the others. That is what a response of the brain would give. Data without tSSS are not used for the claim.''')

rep('34dca5d5',('temporal = np.concatenate([sets["Left temporal"], sets["Right temporal"]])\n',''))
rep('eadac949',("The z-score along the sweep in each band, and","The z-score along the sweep in each band, with the mean and the largest value when the ridge is moved by 1 to 5 s within the sweep (wrapping round), and"))
rep('b8f453e8',
 ("    for name, index in local.items():\n        rows.append({\"baseline\": label, \"sensors\": name, **{b:","    for name, index in local.items():\n        rows.append({\"baseline\": label, \"sensors\": name, \"ridge\": \"in place\", **{b:"),
 ("for b, (lo, hi) in A.BANDS.items()}})\nprint(pd.DataFrame(rows).round(2).to_string(index=False))\n",
  '''for b, (lo, hi) in A.BANDS.items()}})
        moved = np.array([np.roll(A.ridge(z[label], times, lag=0.04)[0][index].mean(0) * 0 + ROLLED, 0) for ROLLED in [0]])
'''))
# write this cell cleanly instead
put('b8f453e8','''times = A.TIMES[::4]
stimulus = A.tfr(A.envelope(A.TIMES)[None])[0]
z = {k: A.zscore(A.tfr(epochs[:, temporal].mean(0)), times, w) for k, w in A.BASELINES.items()}
sweep_times = np.arange(A.AM_START, A.AM_START + A.AM_LENGTH - 1e-9, 0.02)
rate = A.modulation_rate(sweep_times)
f_index = np.round((rate - A.FREQS[0]) / 0.5).astype(int)
rows = []
for label in z:
    def along(shift):
        t = A.AM_START + (sweep_times - A.AM_START + shift) % A.AM_LENGTH + A.LAG
        return A.ridge_bands(z[label][:, f_index, np.round((t - times[0]) / 0.02).astype(int)], rate)
    real, moved = along(0), np.array([along(s) for s in np.arange(1, 5.01, .25)])
    for name, index in local.items():
        m = moved[:, index].mean(1)
        for what, values in (("in place", real[index].mean(0)), ("moved, mean", m.mean(0)), ("moved, largest", m.max(0))):
            rows.append({"baseline": label, "sensors": name, "ridge": what, **dict(zip(A.BANDS, values))})
print(pd.DataFrame(rows).round(2).to_string(index=False))
rows = []
for lag in (-1, -.5, -.2, -.1, 0, .04, .1, .2, .5, 1):
    f, on = A.band_mask(times, 4, 80, lag=lag)
    moved = A.tfr(A.envelope(A.TIMES - lag)[None])[0]
    r = A.correlation(z["-1 to 0 s"], moved, f, on)
    rows.append({"lag_s": lag, **{name: r[index].mean() for name, index in local.items()}})
print("\\nMean r with the stimulus TFR moved by a lag, baseline -1 to 0 s:")
print(pd.DataFrame(rows).round(3).to_string(index=False))''')
after('b8f453e8','b1c0a006','markdown','''### How strong is it?

The paper calls the signal-to-noise ratio high and gives no number. Here it is the power of the average along the modulation rate, over the mean power there of 100
sign-flipped averages. A value of 1 is noise alone, and 2 means that response and noise are equal.''')
after('b1c0a006','b1c0a007','code','''ratio, flipped = A.ridge_snr(epochs[:, temporal], 100, SEED + 4)
rows = []
for name, index in local.items():
    for what, v in (("recording", ratio[index].mean(0)), ("flipped, 95th percentile", np.quantile(flipped[:, index].mean(1), .95, axis=0))):
        rows.append({"sensors": name, "average": what, **dict(zip(A.BANDS, v))})
    rows[-2]["mean of bands"] = ratio[index].mean()
    rows[-1]["mean of bands"] = np.quantile(flipped[:, index].mean((1, 2)), .95)
print(pd.DataFrame(rows).round(2).to_string(index=False))''',T)
after('b1c0a007','b1c0a008','markdown','''### Negative controls

First, the same average is taken at false triggers in the infant's recording: each onset is moved by its own random time of up to 5 s either way, 200 times. Second, the
main test is run on the empty-room recording, processed the same way, in 10 sets of 10 epochs that differ in their start. That recording is short, so it is a weaker check.''')
after('b1c0a008','b1c0a009','code','''t0 = time.time()
real, false, moved = A.pseudo_test(continuous, events.onset, local, 200, SEED + 3)
level = own.set_index(["baseline", "sensors", "reading"]).null_95
rows = []
for baseline, sensors in real[0]:
    for k, reading in enumerate(("(a) z along the sweep", "(b) r with the stimulus")):
        v, n = real[0][baseline, sensors][k], np.array([row[0][baseline, sensors][k] for row in false])
        rows.append(dict(reading=reading, baseline=baseline, sensors=sensors, value=v, false_mean=n.mean(), false_95=np.quantile(n, .95), false_max=n.max(),
                         p=(1 + (n >= v).sum()) / (1 + len(n)), false_above_flip_level=(n > level[baseline, sensors, reading]).mean()))
print("False triggers in the infant's recording")
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("\\nz along the sweep by band, all temporal sensors, against false triggers")
for baseline in A.BASELINES:
    v, n = real[1][baseline, "all temporal"], np.array([row[1][baseline, "all temporal"] for row in false])
    print(pd.DataFrame({"z": v, "false_95": np.quantile(n, .95, axis=0), "p": (1 + (n >= v).sum(0)) / (1 + len(n))}, index=list(A.BANDS)).round(3).T.to_string(), " baseline", baseline)
starts = np.random.default_rng(SEED + 5).uniform(-A.TMIN, empty_data.shape[1] / A.FS - A.TMAX - 0.02 - 9 * 9.7, 10)
passed = []
for start in starts:
    room, _ = A.epochs_array(empty_data, start + 9.7 * np.arange(10))
    test = A.evoked_test(room, {"all temporal": local["all temporal"]}, [SEED], count=100)
    passed.append(((test.value > 0) & (test.value > test.null_95)).values)
passed = np.array(passed)
print(f"\\nEmpty room: {passed.sum()} of {passed.size} single tests hold; sets in which all four hold: {passed.all(1).sum()} of {len(passed)}")
print(f"{time.time() - t0:.0f} s")''',T)
rep('a7079569',("The cleanest 60 epochs (the paper's minimum), no cardiac projectors,","Magnetometers or gradiometers alone (the paper does not say which it used), the cleanest 60 epochs (the paper's minimum), no cardiac projectors,"),
 ("The claim's seed, all temporal sensors.","The claim's seed, all temporal sensors.\nThe data before tSSS are shown last. They hold the interference seen above, so they are not counted."))
rep('8fba0b64',
 ('    "cleanest 60 epochs"','''    "magnetometers only": A.evoked_test(epochs[:, temporal], {"all temporal": np.where(kinds[temporal] == "mag")[0]}, [SEED]),
    "gradiometers only": A.evoked_test(epochs[:, temporal], {"all temporal": np.where(kinds[temporal] == "grad")[0]}, [SEED]),
    "cleanest 60 epochs"'''),
 ('print(f"{time.time() - t0:.0f} s")','''interference = A.evoked_test(before_sss[:, temporal], {"all temporal": local["all temporal"]}, [SEED])
print("\\nBefore tSSS and movement compensation (with interference, not counted):")
print(interference[["reading", "baseline", "value", "null_95", "p"]].round(3).to_string(index=False))
print(f"{time.time() - t0:.0f} s")'''))
put('f7121b7d','''### Single epochs (reading O1b)

The TFR of each epoch, then averaged. Sign changes do nothing to single-epoch power, so the reference here is the same two measures with
the modulation moved by 1 to 5 s within the sweep, wrapping round. The epochs are added from the cleanest up, to show what the largest ones do.''')
put('b37edac6','''t0 = time.time()
coarse = A.TIMES[::8]
stim8 = A.tfr(A.envelope(A.TIMES)[None], step=8)[0]
order = np.argsort(noise)
print("Peak-to-peak of the ten largest epochs (fT/cm):", noise[order][::-1][:10].round().astype(int).tolist(), "; median", round(float(np.median(noise))))
rows, total, cuts = [], 0, [0, 60, 70, 80, 90, 100, 105, 107, 109, 110]
for a, b in zip(cuts[:-1], cuts[1:]):
    total = total + A.single_trial_power(epochs[order[a:b]][:, temporal]) * (b - a)
    for label, window in A.BASELINES.items():
        for name, ((zv, zm, zx), (rv, rm, rx)) in A.moved_reference(A.zscore(total / b, coarse, window), coarse, stim8, local).items():
            rows.append(dict(cleanest_epochs=b, baseline=label, sensors=name, z=zv, z_moved_mean=zm, z_moved_max=zx, z_holds=zv > max(zx, 0),
                             r=rv, r_moved_mean=rm, r_moved_max=rx, r_holds=rv > max(rx, 0)))
single = pd.DataFrame(rows)
print("\\nAll temporal sensors, by number of epochs kept")
print(single[single.sensors == "all temporal"].drop(columns="sensors").sort_values(["baseline", "cleanest_epochs"]).round(3).to_string(index=False))
print("\\nBy sensors, all 110 epochs and the cleanest 60")
print(single[single.cleanest_epochs.isin([60, 110]) & (single.sensors != "all temporal")].round(3).to_string(index=False))
print(f"{time.time() - t0:.0f} s")''')
put('8120ff65','''### Locking per hemisphere and band

The variance of the stimulus TFR explained by all sensors of a hemisphere, as the paper's locking measure is defined, for both
croppings (O3). With about 150 predictors it is far above zero for noise too, so it is shown beside 200 sign-flipped averages (the claim's second
generator). Where flipped averages explain more than 0.99 on average, the measure is saturated: any data fit the stimulus, and the row says nothing about the response.
The last column corrects for the number of tests that are not saturated, by the largest standardized value among them in each flipped average.''')
put('a61aaae9','''t0 = time.time()
hemispheres = [sets["Left hemisphere"], sets["Right hemisphere"]]
r2, null = A.locking_null(epochs, hemispheres, 200, SEED + 1)
saturated = null.mean(0) > 0.99
centre, spread = null.mean(0), null.std(0)
largest = ((null - centre) / spread)[:, ~saturated].max(1)
rows = []
for h, side in enumerate(("left", "right")):
    for b, (band, (lo, hi)) in enumerate(A.BANDS.items()):
        for c, crop in enumerate(("whole sweep", "rate in band")):
            n, v = null[:, h, b, c], r2[h, b, c]
            f, on = A.band_mask(A.TIMES[::8], lo, hi, bool(c))
            rows.append(dict(cropping=crop, hemisphere=side, band=band, sensors=len(hemispheres[h]), samples=int(f.sum() * on.sum()), r2=v, r=np.sqrt(v), flipped_mean=n.mean(),
                             flipped_95=np.quantile(n, .95), p=(1 + (n >= v).sum()) / (1 + len(n)), saturated=saturated[h, b, c],
                             p_corrected=np.nan if saturated[h, b, c] else (1 + (largest >= (v - centre[h, b, c]) / spread[h, b, c]).sum()) / (1 + len(n))))
table = pd.DataFrame(rows).sort_values(["cropping", "hemisphere"], ascending=[False, True], kind="stable")
print(table.round(3).to_string(index=False))
use = table[~table.saturated]
print("Not saturated:", use.groupby("cropping").size().to_dict(), "; of these p < 0.05:", use[use.p < .05].groupby("cropping").size().to_dict(), "; corrected p < 0.05:", int((use.p_corrected < .05).sum()))
print(f"{time.time() - t0:.0f} s")''')
put('039d8ee1','''### How small a response would this analysis find?

The stimulus modulation, delayed by 40 ms, is added at several sizes to 100 sign-flipped averages of 13 right temporal gradiometers, which hold no response of their own.
The table gives the share of them in which each test holds, against the level from 100 other sign-flipped averages.''')
put('eb58fc76','''index = np.array([i for i in sets["Right temporal"] if kinds[i] == "grad"][:13])
print("Share of averages in which the test holds, by the amplitude added (fT/cm):")
print(A.detection_rate(epochs[:, index], known, (0, .05, .1, .15, .2, .3, .5), 100, SEED + 6).round(2).to_string(index=False))''')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
git diff --quiet entries/mittag-2022/reproduce_mittag_2022.ipynb && python3 $TMPDIR/dev/edit.py && git diff --stat
```

```
entries/mittag-2022/amnoise.py                  | 149 +++++++++++-
 entries/mittag-2022/reproduce_mittag_2022.ipynb | 290 +++++++++++++++++++-----
 2 files changed, 381 insertions(+), 58 deletions(-)
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/mittag-2022; time python tools/entry.py run entries/mittag-2022 2>&1 | tail -30
cat > $TMPDIR/dev/show.py <<'E'
import json,sys
nb=json.load(open('executed/mittag-2022/reproduce_mittag_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code' or i in (1,3,4,5): continue
    t=''.join(''.join(o.get('text',o.get('data',{}).get('text/plain','')) or o.get('traceback','')) for o in c['outputs'])
    print(f"\n#### {i} {c['id']}\n"+t)
E
python3 $TMPDIR/dev/show.py > $TMPDIR/dev/out.txt; wc $TMPDIR/dev/out.txt; date -u
```

```
0 error(s)
Installed kernelspec registry-mittag-2022 in executed/mittag-2022/.venv/share/jupyter/kernels/registry-mittag-2022
pass  reproduce_mittag_2022.ipynb  (965 s)

real	16m12.387s
user	50m11.019s
sys	2m19.273s
  410  4657 34150 /tmp/claude-1001/dev/out.txt
Sat Dec 26 12:23:43 UTC 2026
```

**Agent calls Bash**

```bash
cat $TMPDIR/dev/out.txt
```

```
<persisted-output>
Output too large (33.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1a5ecd8a-6b1c-4927-a62b-e71a97cbb1fe/tool-results/bi6u0vvyb.txt

Preview (first 2KB):
#### 6 84127dd4
participant_id  age  sex  hand
       sub-102 15.0  NaN   NaN
 sub-emptyroom  NaN  NaN   NaN
Units of age: years
['This dataset contains MEG data from a single infant subject. For more']
Papers of the authors that the README cites: ['8. https://doi.org/10.1016/j.nicl.2021.102578', ' 1180. https://doi.org/10.3390/ijerph19031180']
Distance between the ear landmarks: 10.7 cm
The same in fsaverage, the adult template head of MNE-Python: 16.5 cm


#### 8 fbe421f7
110 stimuli; codes [1] ['auditory']
Onset to onset: min 8.63, median 9.69, max 10.62 s
Less the 6.6 s stimulus, the silence is 2.03 to 4.02 s
Intervals within 7.6 to 7.8 s, as the Methods' 1 to 1.2 s of silence would give: 0
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^Peak-to-peak of each/,/^#### 27/p' $TMPDIR/dev/out.txt | head -165 | cut -c1-230
```

```
Peak-to-peak of each epoch, 2 to 80 Hz, median gradiometer (fT/cm): min 203, median 229, max 579
The same before tSSS and movement compensation, median: 451
Empty-room recording: 122 s
Sensors: {'MEG2421': 1, 'Left temporal': 39, 'Left hemisphere': 144, 'Right temporal': 39, 'Right hemisphere': 156} ; at the midline, in neither hemisphere: 6
336 s


#### 16 db442d6c
      data  side     window_s  rms_fT_cm  flipped_95
after tSSS  Left    -0.5 to 0        5.0         5.9
after tSSS  Left 0.05 to 0.25        7.1         5.8
after tSSS  Left  0.25 to 0.5       12.2         6.0
after tSSS  Left       3 to 6        5.0         5.4
after tSSS  Left   6.4 to 6.6        6.2         6.2
after tSSS  Left 6.65 to 6.85        9.5         6.0
after tSSS  Left     7 to 7.5        5.2         5.7
after tSSS Right    -0.5 to 0        3.9         4.5
after tSSS Right 0.05 to 0.25        5.8         4.6
after tSSS Right  0.25 to 0.5        5.5         4.6
after tSSS Right       3 to 6        4.1         4.3
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^#### /{p=0} /^#### (3[0-9]|4[0-9]|2[89]) /{p=1} p' $TMPDIR/dev/out.txt | cut -c1-230 | head -100
```

```
#### 29 b1c0a009
False triggers in the infant's recording
                reading    baseline        sensors  value  false_mean  false_95  false_max     p  false_above_flip_level
  (a) z along the sweep -0.2 to 0 s   all temporal 10.909       4.326     5.640      7.071 0.005                   0.000
(b) r with the stimulus -0.2 to 0 s   all temporal  0.036       0.000     0.011      0.016 0.005                   0.000
  (a) z along the sweep -0.2 to 0 s  left temporal 11.408       4.297     6.050      7.548 0.005                   0.000
(b) r with the stimulus -0.2 to 0 s  left temporal  0.035      -0.000     0.014      0.027 0.005                   0.020
  (a) z along the sweep -0.2 to 0 s right temporal 10.410       4.355     6.265      8.142 0.005                   0.005
(b) r with the stimulus -0.2 to 0 s right temporal  0.038       0.000     0.014      0.018 0.005                   0.000
  (a) z along the sweep -0.2 to 0 s        MEG2421 13.226       4.259     9.072     21.628 0.020                   0.015
(b) r with the stimulus -0.2 to 0 s        MEG2421  0.016       0.001     0.055      0.081 0.264                   0.030
  (a) z along the sweep   -1 to 0 s   all temporal  1.865       0.606     0.906      1.034 0.005                   0.045
(b) r with the stimulus   -1 to 0 s   all temporal  0.065       0.000     0.015      0.023 0.005                   0.000
  (a) z along the sweep   -1 to 0 s  left temporal  1.918       0.607     0.960      1.117 0.005                   0.010
(b) r with the stimulus   -1 to 0 s  left temporal  0.063      -0.000     0.019      0.041 0.005                   0.015
  (a) z along the sweep   -1 to 0 s right temporal  1.812       0.606     0.979      1.151 0.005                   0.065
(b) r with the stimulus   -1 to 0 s right temporal  0.067       0.001     0.020      0.034 0.005                   0.005
  (a) z along the sweep   -1 to 0 s        MEG2421  3.572       0.598     1.646      2.635 0.005                   0.040
(b) r 
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^#### /{p=0} /^#### (3[0-9]|4[0-9]) /{p=1} p' $TMPDIR/dev/out.txt | cut -c1-230 | tail -n +101; grep -nE "^[0-9]+ s$" $TMPDIR/dev/out.txt
```

```
90   -1 to 0 s -0.688        -0.685       -0.518    False -0.001        -0.000        0.019    False
             100   -1 to 0 s -0.420        -0.502       -0.381    False  0.005        -0.000        0.014    False
             105   -1 to 0 s  0.029        -0.231        0.212    False  0.016        -0.003        0.037    False
             107   -1 to 0 s  0.125        -0.185        0.293    False  0.021        -0.003        0.040    False
             109   -1 to 0 s  0.162        -0.198        0.148     True  0.026        -0.003        0.032    False
             110   -1 to 0 s  0.514         0.088        0.423     True  0.025        -0.004        0.024     True

By sensors, all 110 epochs and the cleanest 60
 cleanest_epochs    baseline        sensors      z  z_moved_mean  z_moved_max  z_holds      r  r_moved_mean  r_moved_max  r_holds
              60 -0.2 to 0 s  left temporal  1.091         0.649        1.527    False  0.004        -0.006        0.005    False
              60 -0.2 to 0 s right temporal  0.784         1.510        2.071    False -0.016        -0.002        0.007    False
              60 -0.2 to 0 s        MEG2421  0.818        -0.544        2.260    False  0.018        -0.008        0.033    False
              60   -1 to 0 s  left temporal -0.096        -0.140       -0.010    False  0.000        -0.006        0.008    False
              60   -1 to 0 s right temporal  0.028         0.166        0.266    False -0.016         0.000        0.010    False
              60   -1 to 0 s        MEG2421  0.425         0.190        0.629    False  0.026        -0.001        0.043    False
             110 -0.2 to 0 s  left temporal  7.883         4.352        7.941    False  0.018        -0.005        0.027    False
             110 -0.2 to 0 s right temporal  7.015         3.022        5.471     True  0.037        -0.006        0.017     True
             110 -0.2 to 0 s        MEG2421 15.554         5.179       11.531     True  0.091        -0.00
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A9 "^#### 27" $TMPDIR/dev/out.txt; grep -n -A8 "^Holds, of" $TMPDIR/dev/out.txt; grep -n -A24 "^Peak-to-peak of the ten" $TMPDIR/dev/out.txt | cut -c1-200
cat > $TMPDIR/dev/edit2.py <<'E'
exec(open(__import__('os').environ['TMPDIR']+'/dev/edit.py').read().split("put('84127dd4'")[0])
rep('b8f453e8',("print(pd.DataFrame(rows).round(2).to_string(index=False))","print(pd.DataFrame(rows).to_string(index=False, float_format=\"%.2f\"))"))
put('7a4245e6','''**Result: reproduced for the one infant in the dataset, as a response that can be detected and is weak, on an assumption about what counts as reliable.** This says
nothing about "all infants", and does not support "high signal-to-noise ratio".

*The response.* Over all temporal sensors the average over 110 epochs is above its baseline along the modulation rate (mean z of 10.9 or 1.87, by baseline) and correlates
positively with the stimulus TFR (r of 0.036 or 0.065). All four values are above the 95th percentile of sign-flipped averages, under all five seeds, and so
are all 28 tests of the main analysis and the variants on all temporal sensors, magnetometers alone and gradiometers alone among them. At MEG2421, the paper's example sensor, three of the four values
hold and r with the -0.2 to 0 s baseline does not (0.016, p of 0.41).

*Controls.* All four values are above the largest of 200 averages at false triggers in the same recording. In the empty-room recording all four tests held together in 0 of 10 sets, with 4 of 40 single tests.
Matched with the modulation itself, the response in the temporal sensors lags the sound by 40 ms and is 7.4 times noise, against 1.9 in the other sensors.
The signal before tSSS lags by 10 to 20 ms and is stronger outside the temporal sensors, so the paper's tSSS step is needed to keep interference out of the result.

*Being above zero is not enough.* This is the criterion's reading (a) as it stands, and z along the sweep is above zero in every sign-flipped average too (all temporal sensors). The comparison
with noise is what carries the result, and it is an assumption of this attempt.

*Signal-to-noise ratio.* The power along the modulation rate is 1.72 times that of noise over the temporal sensors (1.13 is the 95th percentile of noise), so the response has less power than the noise left in the average
of 110 epochs. At MEG2421 it is 3.33 times. The paper gives no level for high, but these values and an r below 0.07 do not show one.

*The outcome depends on the order of averaging.* With the TFR taken of single epochs (O1b), both measures are above the largest value for a moved stimulus with all 110 epochs, but only by a little (r of 0.028 against 0.022, and 0.025 against 0.024), and not in the left temporal sensors.
Without the single largest epoch r is below it with both baselines, and with the cleanest 60 epochs r is below zero. That reading alone would not support the claim. The average over
epochs is adopted because the claim is about an evoked, steady-state response, which that average isolates.

*Locking per hemisphere.* The paper's own measure hardly separates this infant's response from noise. With the whole sweep, 7 of 12 values have p below 0.05 without correction, and one (left low gamma) after correction for the 16 tests that are
not saturated. At theta it is 0.96 (left, p of 0.31) and 0.98 (right, p of 0.05) where sign-flipped averages give 0.94 and 0.95, so nearly all of its value comes from the number of sensors. With the times cropped to the rate in the band, 8 of 12 values
are saturated and carry no information, and none of the other 4 has p below 0.05.

*Sensitivity.* In averages without a response, a modulation of 0.2 fT/cm in 13 gradiometers is found by all four tests in 97% of cases, and one of 0.1 fT/cm in 11%.

The dataset does not say whether this infant is in the paper's final sample.''')
rep('8982af47',("This one map does not bear on the claim:","This one sensor map does not bear on the claim. A source map of this infant could be made with a template head from elsewhere, but one infant cannot decide a claim about the average over infants. In the sensors,"))
rep('cabcb04b',("| sec32-reliable-assr | Reproduced, in one infant, resting on an assumption |","| sec32-reliable-assr | Reproduced for the one deposited infant, as a weak response, resting on an assumption |"),
 ("the average over epochs, are assumptions.","the average over epochs, are assumptions. With single epochs the claim would not be supported."),
 ("The infant's age is given as 15 years.","The infant's age is given as 15 years, and the files do not show that the infant is in the paper's final sample."),
 ("holds no heartbeats.","holds no heartbeats. Before tSSS the recording holds a signal locked to the sound with a lag of 10 to 20 ms, consistent with interference from the equipment."))
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
python3 $TMPDIR/dev/edit2.py; sed -i 's/runtime_minutes: 8/runtime_minutes: 16/' entries/mittag-2022/entry.yaml
sed -i 's/^description: Tests/&/' entries/mittag-2022/entry.yaml; git diff entries/mittag-2022/entry.yaml | tail -5
```

```
184:#### 27 b1c0a007
185-       sensors                  average  theta 4-7  alpha 8-12  low beta 13-25  high beta 25-35  low gamma 35-50  high gamma 50-80  mean of bands
186-  all temporal                recording       2.42        2.12            1.35             1.48             1.58              1.35           1.72
187-  all temporal flipped, 95th percentile       1.54        1.46            1.22             1.23             1.17              1.15           1.13
188- left temporal                recording       3.37        1.17            1.43             1.42             1.89              1.21           1.75
189- left temporal flipped, 95th percentile       1.64        1.57            1.24             1.25             1.19              1.19           1.12
190-right temporal                recording       1.47        3.08            1.27             1.54             1.26              1.49           1.69
191-right temporal flipped, 95th percentile       1.58        1.53            1.35             1.32             1.28              1.24           1.18
192-       MEG2421                recording       2.72        9.24            1.39             2.48             1.97              2.17           3.33
193-       MEG2421 flipped, 95th percentile       3.27        2.50            1.99             1.68             1.91              1.59           1.41
301:Holds, of the 28 tests on all temporal sensors: 28
302-Value above zero: 28
303-
304-Before tSSS and movement compensation (with interference, not counted):
305-                reading    baseline  value  null_95     p
306-  (a) z along the sweep -0.2 to 0 s 21.390    5.971 0.005
307-(b) r with the stimulus -0.2 to 0 s  0.091    0.013 0.005
308-  (a) z along the sweep   -1 to 0 s  5.201    0.862 0.005
309-(b) r with the stimulus   -1 to 0 s  0.128    0.018 0.005
314:Peak-to-peak of the ten largest epochs (fT/cm): [579, 524, 480, 469, 467, 458, 435, 429, 425, 420] ; median 229
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit3.py <<'E'
import re
exec(open(__import__('os').environ['TMPDIR']+'/dev/edit.py').read().split("put('84127dd4'")[0])
s=src('7a4245e6')
s=re.sub(r'(?m)^\*[A-Z][^*\n]*\* ','',s).replace("7.4 times noise","7.35 times noise").replace("an r below 0.07 do not","a mean r of 0.036 or 0.065 do not")
s=s.replace("This is the criterion's reading (a) as it stands, and z along the sweep is above zero in every sign-flipped average too (all temporal sensors).","Reading (a) of the criterion asks only for z above zero, and z along the sweep is above zero in every sign-flipped average too (all temporal sensors).")
put('7a4245e6',s); rep('b1c0a005',("7.4 times noise","7.35 times noise"))
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n'); print(s)
p='entries/mittag-2022/README.md'; r=open(p).read()
def R(a,b):
    global r
    assert r.count(a)==1,a; r=r.replace(a,b)
R("Reproduced in the one infant there is, on an assumption about the level","Reproduced for the one deposited infant only, as a weak response, on an assumption about the level")
R("sign of half the epochs is changed at random.","""sign of half the epochs is changed at random. The response passes that level and lags the sound by 40 ms, but its power along the
modulation rate is only 1.72 times that of noise, so the paper's "high signal-to-noise ratio" is not supported. The outcome also
depends on taking the time-frequency response of the average over epochs. Taken of single epochs, it rests on the largest epochs.""")
R("and the time-frequency code\nagainst signals of known content.","""the time-frequency code
against signals of known content, false triggers and the empty-room recording as negative controls, and the lag of the response
before and after tSSS. Before tSSS the recording holds a signal locked to the sound with a lag of 10 to 20 ms on all sensors,
consistent with interference from the equipment.""")
R("about eight minutes","about sixteen minutes"); R("(about\n  8 GB at its peak)","(about\n  9 GB at its peak)")
open(p,'w').write(r)
E
python3 $TMPDIR/dev/edit3.py; cat entries/mittag-2022/README.md | sed -n 8,35p
python tools/entry.py check entries/mittag-2022
grep -nE "—|\brather\b" entries/mittag-2022/*.{ipynb,py,md,yaml}
```

```
**Result: reproduced for the one infant in the dataset, as a response that can be detected and is weak, on an assumption about what counts as reliable.** This says
nothing about "all infants", and does not support "high signal-to-noise ratio".

Over all temporal sensors the average over 110 epochs is above its baseline along the modulation rate (mean z of 10.9 or 1.87, by baseline) and correlates
positively with the stimulus TFR (r of 0.036 or 0.065). All four values are above the 95th percentile of sign-flipped averages, under all five seeds, and so
are all 28 tests of the main analysis and the variants on all temporal sensors, magnetometers alone and gradiometers alone among them. At MEG2421, the paper's example sensor, three of the four values
hold and r with the -0.2 to 0 s baseline does not (0.016, p of 0.41).

All four values are above the largest of 200 averages at false triggers in the same recording. In the empty-room recording all four tests held together in 0 of 10 sets, with 4 of 40 single tests.
Matched with the modulation itself, the response in the temporal sensors lags the sound by 40 ms and is 7.35 times noise, against 1.9 in the other sensors.
The signal before tSSS lags by 10 to 20 ms and is stronger outside the temporal sensors, so the paper's tSSS step is needed to keep interference out of the result.

Reading (a) of the criterion asks only for z above zero, and z along the sweep is above zero in every sign-flipped average too (all temporal sensors). The comparison
with noise is what carries the result, and it is an assumption of this attempt.

The power along the modulation rate is 1.72 times that of noise over the temporal sensors (1.13 is the 95th percentile of noise), so the response has less power than the noise left in the average
of 110 epochs. At MEG2421 it is 3.33 times. The paper gives no level for high, but these values and a mean r of 0.036 or 0.065 do not show one.

With the TFR taken of single epochs (O1b), both measures are above 
[... 33 more lines not kept]
```

**Agent**

The notebook, README and conclusions now match the first run's numbers. I'm starting the final clean run (about 16 minutes) and writing the attempt record while it goes.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/mittag-2022/amnoise.py'; s=open(p).read()
a='''- The calibration and cross-talk files deposited'''
assert s.count(a)==1
s=s.replace(a,'''- Not in the paper, added as controls: averages at false triggers, the empty-room recording, the match with
  the modulation by lag, the power ratio to sign-flipped averages, and the detection rate of an added signal.
'''+a)
open(p,'w').write(s)
E
time python tools/entry.py all entries/mittag-2022 2>&1 | tail -5; cp $TMPDIR/dev/out.txt $TMPDIR/dev/out1.txt; python3 $TMPDIR/dev/show.py > $TMPDIR/dev/out.txt; diff $TMPDIR/dev/out1.txt $TMPDIR/dev/out.txt | grep -v " s$" | head -60; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/rec.py <<'E'
import yaml,re
P='attempts/mittag-2022-01.yaml'
class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
dump=lambda d: yaml.dump(d,Dumper=D,sort_keys=False,width=100,allow_unicode=True)
raw=open(P).read(); d=yaml.safe_load(raw)
print('roundtrip same:',dump(d)==raw)
O={o['claim']:o for o in d['outcomes']}
o=O['sec32-reliable-assr']
o['notes']=("Reproduced for the one infant in the dataset only, as a response that can be detected and is weak. It says nothing about the other 52 infants, "
"and it does not support high signal-to-noise ratio. A reading is taken to hold when its value is above zero and above the 95th percentile of 200 averages with the "
"sign of half the epochs changed. In the average of 110 epochs over all 78 temporal sensors, z along the modulation rate (4 to 80 Hz, 40 ms lag) is 10.91 with the "
"-0.2 to 0 s baseline (95th percentile 7.18) and 1.87 with -1 to 0 s (0.95), and r with the stimulus TFR is 0.036 (0.017) and 0.065 (0.024). All four hold under all five "
"seeds, with p of 0.005; the values do not depend on the seed, and the 95th percentiles range over 7.18 to 7.67, 0.91 to 0.98, 0.016 to 0.018 and 0.023 to 0.026. They hold in 28 of 28 tests on "
"all temporal sensors, which cover the main analysis, magnetometers alone, gradiometers alone, the cleanest 60 epochs, no cardiac projectors, amplitude in place of power, and wavelets 1 s long in all. "
"At MEG2421, the sensor of Figure 2B, three of four hold (r with the short baseline is 0.016, p of 0.41). "
"Controls. All four values are above the largest of 200 averages at false triggers (7.07, 1.03, 0.016 and 0.023). In the empty-room recording 4 of 40 single tests hold, and all four together in 0 of 10 sets. "
"Matched with the modulation itself, the response in temporal sensors lags the sound by 40 ms at 7.35 times noise (1.89 in other sensors). Before tSSS the signal lags by 10 to 20 ms and is stronger in the other sensors, consistent with interference, which tSSS removes. "
"z above zero, which is all that reading (a) of the criterion asks, does not separate a response from noise, as it is above zero in every sign-flipped average. "
"The power along the modulation rate is 1.72 times that of noise over temporal sensors (95th percentile of noise 1.13) and 3.33 times at MEG2421. The paper gives no level for high. "
"The outcome depends on taking the TFR of the average (O1a). With single epochs (O1b) and all 110 epochs, r is 0.028 and 0.025 against 0.022 and 0.024 for the best moved stimulus, and left temporal sensors do not pass. "
"Without the single largest epoch r is below that reference with both baselines, and with the cleanest 60 epochs it is -0.006 and -0.008. O1b alone would not support the claim. "
"The locking of all sensors of a hemisphere has p below 0.05 in 7 of 12 hemisphere and band pairs with the whole sweep, and in 1 after correction for 16 tests. With cropped times 8 of 12 values are saturated and none of the other 4 has p below 0.05. "
"Question for the paper's authors. How was a reliable response judged in each infant, was the TFR taken of the average or of single epochs, and is sub-102 in the final sample, in which age group?")
v=o['deviations']
def dev(start,new):
    k=[i for i,x in enumerate(v) if x.startswith(start)]; assert len(k)==1,start; v[k[0]]=new
dev('One infant of 53',"One infant of 53. The dataset does not say whether this infant is in the final sample, and its README cites two papers of the authors. The age given (15 years) fits neither an infant nor the paper's age groups. The ear landmarks are 10.7 cm apart, against 16.5 cm in an adult template.")
dev('Assumption. The TFR is taken',"Assumption. The TFR is taken of the average over epochs (O1a), as the claim is about an evoked steady-state response (Results 3.2). The TFR of single epochs (O1b) is shown. It passes its reference only with the largest epochs included, so it would not support the claim.")
dev('The baselines are',[x for x in v if x.startswith('The baselines are')][0]+" No silence fits the paper's 1 to 1.2 s.")
v.append("Sensor type is open in the paper. Magnetometers and gradiometers are pooled, and each alone gives the same outcome.")
v.append("Controls that are not in the paper were added after verification round 1. They are false triggers, the empty-room recording, the lag of the match with the modulation, the power ratio to noise and the detection rate of an added signal. They do not decide the outcome.")
n=O['fig2c-auditory-cortex-maximum']; n['notes']=n['notes'].replace("The paper says the data are","A source map of this infant could be made with a template head from elsewhere, but one infant cannot decide the claim. The paper says the data are")
f=d['findings']
assert f[2]['output']=='finding-age'
f[2]['statement']+=" The ear landmarks are 10.7 cm apart, against 16.5 cm in an adult template head, which fits an infant."
assert '0.96 (left)' in f[6]['statement']; f[6]['statement']=f[6]['statement'].replace("0.94 and 0.96","0.94 and 0.95")
f.append(dict(kind='other',about='data',severity='minor',versions=['1.0.0','1.0.1','1.0.2','1.0.3'],
 statement="Before tSSS, the recording holds a signal locked to the sound's modulation with a lag of 10 to 20 ms, stronger outside the temporal sensors (8.3 times noise) than in them (5.2 times). It is consistent with interference from the equipment that plays the sound. After tSSS the lag is 40 ms and the response is mainly in temporal sensors. The dataset does not mention it, and an analysis without tSSS would overstate the response (z of 5.20 against 1.87 with the -1 to 0 s baseline).",
 notebook='reproduce_mittag_2022.ipynb',output='finding-sound-interference'))
# verification round 1, reasons from the report's table
rep=open('transcripts/mittag-2022/verifier-1-report.md').read()
rows=re.findall(r'(?m)^\| ([a-z0-9-]+) \| (\**\w.*?) \| (.*) \|$',rep); assert len(rows)==21
res=[]
prev=None
for c,out,reason in rows:
    if reason=='Same.': reason='Same (as for the claim before it). '+prev
    else: prev=reason
    r=dict(claim=c,agrees=True,outcome='reproduced' if 'reproduced' in out else 'blocked',reason=reason,response='No change of outcome.')
    res.append(r)
R={r['claim']:r for r in res}
R['sec32-reliable-assr']['reason']="Reproduced, for the one infant tested only. "+R['sec32-reliable-assr']['reason']
R['sec32-reliable-assr']['response']=("No change of outcome. B1, the outcome is now worded as one deposited infant, the age cell prints the ear distance beside an adult template and the two papers the README cites, and the authors are asked about the sample and age. "
"B2, the notebook gives the power along the sweep over noise (1.72 times) and says that high signal-to-noise ratio is not supported. "
"B3, z in the band table and for single epochs now has references (moved ridge, false triggers), and the conclusion says that reading (a) as written is met by noise. This is not a misreading of the paper, so no question was added for a reader. "
"B4, epochs are added from the cleanest up. Without the single largest one r falls below its reference with both baselines, and the conclusion states that O1b alone would not support the claim. "
"B5, the MEG2421 exception is stated with its p. B6 and B7, saturated rows are labelled, sign flips went from 40 to 200, and p is given with and without correction (7 of 12 and 1). "
"B8, the notebook discusses the silent interval. B9, no change, as the variant without projectors holds. B10, the detection rate is measured on averages without a response (97% at 0.2 fT/cm), and false triggers and the empty room are negative controls. "
"B11, magnetometers alone and gradiometers alone are run over all temporal sensors and hold. B12, no change is possible, and it stays disclosed. "
"For section C, noise and evoked size before and after tSSS are printed. That comparison showed interference locked to the sound before tSSS, so the lag of the response was measured (40 ms after tSSS), and a finding was added.")
R['fig2c-auditory-cortex-maximum']['response']="No change of outcome. The notes now say that a source map of this infant with an outside template would not decide the claim."
R['disc41-no-hemisphere-effect']['response']="No change of outcome. The values for one infant are now shown with 200 sign-flipped averages and a label on saturated rows."
d['verifications']=[dict(date='2026-12-26',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed="Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module amnoise.py and the claims file, with the paper's full text. The verifier queried the OpenNeuro API for the 1.0.3 file list, read its small metadata files, and tested evoked_test, tfr, ridge and correlation on synthetic data. It did not run the recording.",results=res)]
open(P,'w').write(dump(d))
E
python3 $TMPDIR/dev/rec.py; python tools/entry.py check entries/mittag-2022; grep -nE "—|\brather\b" attempts/mittag-2022-01.yaml; git diff --stat; sed -n '/^verifications/,$p' attempts/mittag-2022-01.yaml | head -80
```

```
Installed kernelspec registry-mittag-2022 in executed/mittag-2022/.venv/share/jupyter/kernels/registry-mittag-2022
0 error(s)
pass  reproduce_mittag_2022.ipynb  (957 s)

real	16m12.635s
user	50m10.208s
sys	2m20.764s
45c45
---
140c140
---
145,168c145,168
< -0.2 to 0 s   all temporal       in place       7.09       10.72        8.480000             7.86         8.690000             14.53
< -0.2 to 0 s   all temporal    moved, mean       0.84        4.59        5.850000             3.94         5.410000              7.31
< -0.2 to 0 s   all temporal moved, largest       4.34        8.22        8.950000             6.13         7.960000             11.66
< -0.2 to 0 s  left temporal       in place      13.15        5.70        8.300000             7.60         9.500000             15.86
< -0.2 to 0 s  left temporal    moved, mean       2.46        5.86        5.460000             4.13         4.970000              7.71
< -0.2 to 0 s  left temporal moved, largest       7.11       12.40        9.750000             7.12         8.710000             14.97
< -0.2 to 0 s right temporal       in place       1.02       15.73        8.650000             8.13         7.890000             13.19
< -0.2 to 0 s right temporal    moved, mean      -0.77        3.31        6.240000             3.74         5.860000              6.91
[... 48 more lines not kept]
```

```
roundtrip same: True
0 error(s)
 attempts/mittag-2022-01.yaml                    | 228 ++++++++++++++--
 entries/mittag-2022/README.md                   |  16 +-
 entries/mittag-2022/amnoise.py                  | 151 ++++++++++-
 entries/mittag-2022/entry.yaml                  |   2 +-
 entries/mittag-2022/reproduce_mittag_2022.ipynb | 339 ++++++++++++++++++------
 5 files changed, 623 insertions(+), 113 deletions(-)
verifications:
  - date: '2026-12-26'
    kind: agent
    by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
    reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed,
      the helper module amnoise.py and the claims file, with the paper's full text. The verifier queried
      the OpenNeuro API for the 1.0.3 file list, read its small metadata files, and tested evoked_test,
      tfr, ridge and correlation on synthetic data. It did not run the recording.
    results:
      - claim: sec32-reliable-assr
        agrees: true
        outcome: reproduced
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
P='attempts/mittag-2022-01.yaml'; src=open(os.environ['TMPDIR']+'/dev/rec.py').read()
import yaml
exec(src.split("O={o['claim']")[0])
O={o['claim']:o for o in d['outcomes']}
n=O['fig3-theta-reduced-at-risk']; assert '0.944 and 0.956' in n['notes']
n['notes']=n['notes'].replace('0.944 and 0.956','0.944 and 0.954')
for r in d['verifications'][0]['results']:
    r['reason']=r['reason'].replace('Same (as for the claim before it). ','Same. ')
open(P,'w').write(dump(d))
E
grep -n "0.956\|0.94 and" attempts/mittag-2022-01.yaml | cut -c1-160
executed/mittag-2022/.venv/bin/python - <<'E'
import sys; sys.path.insert(0,'entries/mittag-2022')
import amnoise as A
for v in ("1.0.0","1.0.1","1.0.2","1.0.3"): print(v,A.list_files(v).loc[A.MEG,'id'][:40])
E
python tools/entry.py check entries/mittag-2022; python tools/entry.py all entries/mittag-2022 2>&1 | tail -3
python3 - <<'E'
import yaml,collections
d=yaml.safe_load(open('attempts/mittag-2022-01.yaml')); print(collections.Counter(o['outcome'] for o in d['outcomes']),len(d['findings']),len(d['verifications'][0]['results']))
E
rm -r $TMPDIR/dev; git status --short; date -u
```

```
roundtrip same: True
112:      r2 of 0.956 (left) and 0.976 (right), against means of 0.944 and 0.954 for sign-flipped averages.
299:      of a hemisphere is 0.96 (left) and 0.98 (right), while sign-flipped averages give 0.94 and 0.95,
1.0.0 SHA256E-s1714250058--9776105e52877190a63
1.0.1 SHA256E-s1714250058--9776105e52877190a63
1.0.2 SHA256E-s1714250058--9776105e52877190a63
1.0.3 SHA256E-s1714250058--9776105e52877190a63
0 error(s)
0 error(s)
pass  reproduce_mittag_2022.ipynb  (957 s, reused)
reused the executed copies of 2026-12-26 12:40 UTC: nothing the run reads has changed since (hash d6403ab6e1d2). Nothing was executed and no environment was built; --fresh runs it again.
Counter({'blocked': 20, 'reproduced': 1}) 9 21
 M attempts/mittag-2022-01.yaml
 M entries/mittag-2022/README.md
 M entries/mittag-2022/amnoise.py
 M entries/mittag-2022/entry.yaml
 M entries/mittag-2022/reproduce_mittag_2022.ipynb
?? .bash_profile
?? .bashrc
?? .gitconfig
[... 9 more lines not kept]
```

**Agent**

The round-1 revision of `mittag-2022-01` is finished, and no outcome changed. The clean re-run passed in 957 s, the entry checks report 0 errors, and the conclusions match the new numbers. Nothing is committed.

## Outcomes
- **`sec32-reliable-assr`:** still reproduced, on an assumption. It is now worded as a weak but detectable response in the one deposited infant. The notebook no longer treats the paper's "high signal-to-noise ratio" as an open question and says it is not supported.
- **The other 20 claims:** still blocked as `data_missing`. The verifier agreed with all 21 outcomes.

## What the new outputs show
- **Signal-to-noise:** power along the modulation rate is 1.72 times noise over the temporal sensors.
- **Negative controls:** all four main values exceed the largest of 200 averages at false triggers. In the empty-room recording, the four tests never passed together in 10 sets.
- **Single epochs:** this reading passes only because of the largest epochs. Without the single largest one, the correlation falls below its reference, so this reading alone would not support the claim.
- **Sensor type:** magnetometers alone and gradiometers alone both pass.
- **Detection limit:** an added signal of 0.2 fT/cm is found in 97% of averages, and one of 0.1 fT/cm in 11%.
- **Locking per hemisphere:** rows that carry no information are now labelled. Of 12 whole-sweep values, 7 have p below 0.05, and 1 does after correction.
- **Infant's identity and silent interval:** both are now discussed. The ears are 10.7 cm apart, against 16.5 cm in an adult template.

## Added beyond the report
Before tSSS (the paper's interference-removal step), the recording holds a signal locked to the sound with a 10 to 20 ms lag, strongest outside the temporal sensors. This looks like interference from the sound equipment. After tSSS the lag is 40 ms and the response is mainly temporal, which supports the outcome. I recorded this as a new minor finding, number 9, at the end of the list.

## Not done
- **Cardiac projectors:** unchanged, because the result holds without them.
- **Decision rule fixed on faulty code:** this can't be verified after the fact, so it stays disclosed.
- **Sample membership and age group:** only the paper's authors can say whether this infant is in the final sample. The question is in the claim's notes.
- **Question for a reader:** none added, because the verifier found no misreading of the paper.

The notebook now takes 16 minutes instead of about 7, mostly from the added controls. That is over the ten-minute aim but well under the limit.

`git status` also lists untracked files such as `.bashrc`, `.mcp.json` and `scripts`. I did not create them, and most look like sandbox placeholders, so the commit should include only the five modified files.

## End of run

28 turns, 50 minutes, $2.45 at API prices, result: success.
