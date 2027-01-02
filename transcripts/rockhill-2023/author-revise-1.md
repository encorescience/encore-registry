# rockhill-2023 · author-revise-1 · run 53222667819

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git log --oneline | head -3; ls . entries/rockhill-2023 transcripts/rockhill-2023 paper paper/* questions | head -80; cat transcripts/rockhill-2023/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (52.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/895c726c-7fc0-4369-866b-6f91cdee7d29/tool-results/biueohfig.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-21`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 45,330p docs/protocol.md
```

```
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

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,900p docs/protocol.md
```

```
<persisted-output>
Output too large (32.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/895c726c-7fc0-4369-866b-6f91cdee7d29/tool-results/b75a2k3zc.txt

Preview (first 2KB):
   - When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
wc entries/rockhill-2023/* claims/rockhill-2023* questions/rockhill-2023* ; ls attempts | grep rock; ls -la executed | grep -i rock; ls -la executed/rockhill-2023* ; cat entries/rockhill-2023/entry.yaml; cat entries/rockhill-2023/seeg.py; nproc; free -g; df -h .
```

```
<persisted-output>
Output too large (39KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/895c726c-7fc0-4369-866b-6f91cdee7d29/tool-results/bkex6tg2y.txt

Preview (first 2KB):
    60    669   4009 entries/rockhill-2023/README.md
   174   1160   9719 entries/rockhill-2023/bipolar_reference.ipynb
    25    135   1043 entries/rockhill-2023/entry.yaml
  2159  16906 133416 entries/rockhill-2023/reproduce_rockhill_2023.ipynb
     9      9     72 entries/rockhill-2023/requirements.in
  1135   2290  90490 entries/rockhill-2023/requirements.lock.txt
   827   4761  37463 entries/rockhill-2023/seeg.py
   793   9009  57984 claims/rockhill-2023.yaml
wc: 'questions/rockhill-2023*': No such file or directory
  5182  34939 334196 total
rockhill-2023-01.yaml
rockhill-2024-01.yaml
drwxr-xr-x  3 runner runner 4096 Jan  1 23:45 rockhill-2023
total 2276
drwxr-xr-x 3 runner runner    4096 Jan  1 23:45 .
drwxr-xr-x 3 runner runner    4096 Jan  2 00:34 ..
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 372,640p docs/protocol.md | head -c 29000
```

```
input went into it.

### 2. Check the data against its description

Descriptive metadata is often wrong. For every quantity the analysis uses,
check the description against the values: units and ranges, sampling rates,
counts of subjects, sessions, trials and cells, the size of an arena, which
conditions exist. Show that every data stream shares the clock of the trial
tables, using a contrast between conditions where an overall check cannot
tell a response from an offset (with spikes and a trial table only, decoding
a task variable in windows around the trial start does this; for continuous
sessions, decoding the annotations with the labels shifted in time), and name any
session where this could not be established. A description that a check
supports but does not prove is reported as consistent with the data, not as
shown. Where they disagree, trust the data, say so in the notebook,
and record it as a finding. A check that passed is not a finding: the
notebook shows it, and the entry's README says which checks were made.

Show each problem in the data with code. Give it a cell of its own, tagged
`finding-<short-name>`, that loads only what it needs and prints the values
[... 249 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 372,900p docs/protocol.md | tail -c +29001; cat entries/rockhill-2023/entry.yaml entries/rockhill-2023/README.md; nproc; free -g; df -h .
```

```
for each claim; a list of problems, each
   marked as affecting a conclusion or not; and what you could not check and
   what output would have let you.

### Round 2: with the author's conclusions

1. Say whether you agree with each stated outcome, and whether each
   assumption an outcome rests on (`assumed`) is stated and reasonable.
2. Check every sentence of the conclusions and the summary against the
   outputs. Quote any that the numbers do not support.
3. Say which of your earlier points are resolved, and list what remains that
   bears on a conclusion.
4. For each finding the record rates `critical`, say whether the notebook's
   outputs show what it states, and whether `critical` is the rating the
   attempt record's rules give it. Where you would rate it otherwise, give
   your rating.
5. Look at the plots of the claims and of the `critical` and `major`
   findings. Say where one does not agree with the printed numbers, misleads
   (a cut axis, no reference, a label that names the wrong file), or is
   missing although it would show the result or the problem.
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,420p entries/rockhill-2023/seeg.py
```

```
"""Loading and measures for the sEEG keypress data of OpenNeuro ds004473, snapshot 1.0.2.

Rockhill et al. (2023), J. Neural Eng., doi:10.1088/1741-2552/acae0a.

Files are read over HTTP at the addresses the snapshot lists, into memory; nothing is written to
disk. M1 to M13 and O1 to O7 are the numbered methods and open details in the opening comment of
claims/rockhill-2023.yaml, which cites the paper and its code for each.
Code: github.com/alexrockhill/EMU_analysis at commit 588177d184948ffc2b6d454b3c2ce6986b6f64f1.

Where the parameters come from:

- Channels, reference, epochs, frequencies, boxes, excluded contacts: M1, M3, M4, M10, O1, which
  take them from utils.load_raw, params.py and 4_plotting.py.
- Trials: M2. Trials with the wrong key or no key are dropped, as the Methods (Task) say. The
  published code keeps them, and the legend of Figure 1 also asks for a press "within the cue period";
  accuracies are computed for both of these as variants.
- Spectrogram: M4, with the wavelets of mne.time_frequency.morlet (what tfr_array_morlet uses).
  Each trial is convolved within a segment that holds the whole wavelet on either side, which
  gives the values of a transform of the continuous signal without transforming the gaps.
- SVM: M5. The principal components are computed exactly, from the matrix of inner products
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 421,827p entries/rockhill-2023/seeg.py
```

```
i, trials, hit, late, perm_seeds, kinds = job
    sp = spectrograms(_REC, i, trials, ("baseline",) + kinds)
    n = len(trials)
    flat = np.concatenate([sp[k].reshape(n, -1) for k in ("baseline",) + kinds])
    K = flat @ flat.T
    h = np.where(hit)[0]
    res = {"name": _REC.names[i]}
    for j, kind in enumerate(kinds, 1):
        every = np.r_[np.arange(n), np.arange(n) + j * n]
        main = np.r_[h, h + j * n]
        Km = K[np.ix_(main, main)]
        if perm_seeds is None:                     # bipolar: accuracies only
            res[kind] = [svm(Km, len(h), rs)[0] for rs in SPLITS]
            continue
        X = (sp["baseline"][h].reshape(len(h), -1), sp[kind][h].reshape(len(h), -1))
        score, var, maps = [], [], []
        for rs in SPLITS:
            s, v, m = svm(Km, len(h), rs, X=X)
            score.append(s), var.append(v)
            if kind != "go":
[... 387 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 640,720p docs/protocol.md
```

```
notebook in the entry, and `output`, the tag of the cell whose output shows
  the problem (step 2). A `critical` or `major` finding must have one, since
  it tells a data owner that something needs fixing, and the cell is what they
  run to see it and to check their fix. A `minor` finding has one where a few
  lines show it. The cell of a `critical` or `major` finding also draws the
  problem where a plot can show it ("Plots", step 3).

  A finding is about the version of the dataset the attempt read. When it was
  seen in another version, give `versions`: every version it was seen in, as
  the archive names them, including the one the attempt read if it is there
  too. When you looked for it in a later version and it was gone, give
  `fixed_in`, the first such version. The finding stays in the record: the
  dataset's page then shows it as fixed, under the version that had it, and
  it still counts for a paper that used that version. A check that only
  passed in the newer version is not a finding of its own; it is the
  `fixed_in` of the finding it settles. With several datasets, give such a
  finding the one dataset its versions are of.

  A wrong unit is `minor` however large the factor, because the values show
  it. When a finding lists several problems, rate the worst. When the data
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 attempts/rockhill-2023-01.yaml
```

```
schema_version: 3
id: rockhill-2023-01
datasets:
- archive: openneuro
  id: ds004473
  version: 1.0.2
  doi: 10.18112/openneuro.ds004473.v1.0.2
  relation: primary
paper: doi:10.1088/1741-2552/acae0a
date: '2027-01-01'
entry: rockhill-2023
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-21
  runner:
[... 486 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 attempts/rockhill-2023-01.yaml | head -c 29500
```

```
t
    use the seeds of fig8-svm-clusters-agree and the splits those of fig3-accuracy-above-null, not
    this claim's own.
  seed_sensitive: true
- claim: fig9-beta-desynchronization-frontal
  outcome: reproduced
  notebook: reproduce_rockhill_2023.ipynb
  output: claim:fig9-beta-desynchronization-frontal
  notes: Among significant contacts a beta decrease before the keypress is found in 7 sensorimotor
    and 8 inferior frontal contacts, and in 1 contact of the superior frontal label or 5 with the
    middle frontal labels. Every reading and seed gives contacts in all three groups. The superior
    frontal label rests on one contact of Subject 9, and the rostral middle frontal contacts are all
    from Subject 1.
  deviations:
  - Superior frontal is read in two ways; both agree.
  - The label is the closest gray matter label within 2 mm in the patient (Methods, Electrode localization).
    The code's choice by distance on the template brain is not run, as the template is not in the
    dataset.
  - Trials with the wrong key or no key are excluded, as the Methods (Task) say. The published code
    and its stored results keep them.
[... 234 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/src.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); a,b=int(sys.argv[2]),int(sys.argv[3]); mode=sys.argv[4]
for i,c in enumerate(nb['cells'][a:b],a):
    print(f"##### [{i}] {c['cell_type']} {c['metadata'].get('tags','')} id={c.get('id')}")
    if 's' in mode: print(''.join(c['source']))
    if 'o' in mode:
        for o in c.get('outputs',[]):
            if 'text' in o: print('>>',''.join(o['text']))
            elif 'data' in o: print('>>',list(o['data']),''.join(o['data'].get('text/plain',''))[:3000])
E
python3 $TMPDIR/src.py executed/rockhill-2023/reproduce_rockhill_2023.ipynb 0 32 so | head -c 29800
```

```
##### [0] markdown  id=940549e9
# Reproducing Rockhill et al. (2023) from OpenNeuro ds004473

Paper. Rockhill AP, et al. (2023). Stereo-EEG recordings extend known distributions of canonical movement-related oscillations. Journal of Neural Engineering. [doi:10.1088/1741-2552/acae0a](https://doi.org/10.1088/1741-2552/acae0a). The claims file, [`claims/rockhill-2023.yaml`](../../claims/rockhill-2023.yaml), was written from the full text in PubMed Central (PMC9976588) and the code the paper links, [alexrockhill/EMU_analysis](https://github.com/alexrockhill/EMU_analysis) at commit 588177d184948ffc2b6d454b3c2ce6986b6f64f1.

Dataset. [OpenNeuro ds004473](https://openneuro.org/datasets/ds004473/versions/1.0.2), snapshot 1.0.2, [doi:10.18112/openneuro.ds004473.v1.0.2](https://doi.org/10.18112/openneuro.ds004473.v1.0.2). The paper names ds004085, which OpenNeuro redirects to ds004473, and cites no version. Snapshot 1.0.2 is the most recent of three (1.0.0, 1.0.1 and 1.0.2), so it is the one pinned. Files are read over HTTP into memory at the addresses the snapshot lists, which name an object version.

What the dataset holds. Stereo-EEG of eight patients with epilepsy who pressed the left or right arrow key shown on a screen, one recording each at 999.4 Hz, with the trial tables, electrode positions, Freesurfer reconstructions and the authors' own results under `derivatives/analysis_data`. Those results are read for comparison only and decide nothing.

Numbers such as M5 and O1 are the methods and open details listed in the opening comment of the claims file. The analysis is in `seeg.py`. For each contact, the spectrogram around the keypress is classified against the one before the fixation cross with a linear support vector machine (SVM), and the same is done with a second period before the cross as the null. The common spatial pattern analysis (CSP) uses all contacts of a patient together.

Trials. The Methods (Task) exclude trials with the wrong key or no key, and M2 follo
[... 336 more lines not kept]
```

**Agent calls Bash**

```bash
N=executed/rockhill-2023/reproduce_rockhill_2023.ipynb; python3 $TMPDIR/src.py $N 8 38 so | head -c 29800; git status --short; git check-ignore executed
```

```
##### [8] code ['sanity-libraries'] id=0b14b543
# How close is this pipeline to the authors' stored results, and to the libraries they used?
print(f"Stored analysis: {len(names)} contacts, {OLD_COMP} components; epochs (train, test) per subject", {s: v.tolist() for s, v in OLD_N.items()})
print("Epochs of the stored analysis over 2, against trials within 5 mV:", {s: (int(sum(v)) // 2, int(R[s]['keep'].sum())) for s, v in OLD_N.items()})
for k in ("event", "null"):
    r = np.corrcoef(VAR[k][:, 1], OLD[k])[0, 1]
    print(f"{k}: accuracy on the code's trials with 46 components, here against stored: r = {r:.3f}, mean {VAR[k][:, 1].mean():.4f} and {OLD[k].mean():.4f}, mean absolute difference {np.abs(VAR[k][:, 1] - OLD[k]).mean():.4f}")
for s in SUBJECTS:
    print(f"Subject {s}: CSP map here against stored, r = {np.corrcoef(CSP_S[s][..., 0, 0].ravel(), OLD_CSP[s].ravel())[0, 1]:.3f}, mean {CSP_S[s][..., 0, 0].mean():.3f} and {OLD_CSP[s].mean():.3f}")
print(f"Cluster signs here (right-key trials) and stored (all timed trials) agree at {(CLUST['event'][:, 0] == OLD_CLUST).mean():.3f} of points")

# Library comparison on one contact and a few CSP cells of Subject 1
from sklearn.decomposition import PCA
from sklearn.pipeline import make_pipeline
from mne.decoding import CSP
rec = Recording(1)
keep, trials, hit, late = used_trials(rec)
good = trials[hit]
sp = spectrograms(rec, rec.names.index("sub-1_LPM1"), good, ("baseline", "event"))
tf = mne.time_frequency.tfr_array_morlet(rec.x[rec.names.index("sub-1_LPM1")][None, None].astype(float), rec.sf, FREQS[[0, 20, 49]], n_cycles=7, output="power")[0, 0]
[... 379 more lines not kept]
```

**Agent calls Bash**

```bash
N=executed/rockhill-2023/reproduce_rockhill_2023.ipynb; python3 $TMPDIR/src.py $N 8 38 so | tail -c +29801| head -c 29800
```

```
for i in draws[0][s]])
for k, m in (("(a) 925 contacts", SETS["a"]), ("(b) 978 contacts", SETS["b"]), ("(c) five per patient, claim's seed", mine), ("(c) five per patient, the code's seed", five)):
    v = 100 * EXPL[m]; print(f"{k:38s} {v.mean():.1f} +/- {v.std():.1f}%  (paper 60.2 +/- 11.8, tolerance 6.02)")
print("per patient:", {s: round(100 * float(EXPL[subj == s].mean()), 1) for s in SUBJECTS})
fig, a = plt.subplots(figsize=(6, 3)); a.hist(100 * EXPL[SETS["a"]], 40, color=BLUE); a.axvspan(54.18, 66.22, color=ORANGE, alpha=.3, label="paper's mean, tolerance"); a.axvline(100 * EXPL[SETS["a"]].mean(), color="k", label="mean here")
a.set_xlabel("variance explained by 50 components (%)"); a.set_ylabel("contacts"); a.legend(frameon=False); a.set_title("Variance explained, 925 contacts"); plt.show()
>> (a) 925 contacts                       60.6 +/- 11.7%  (paper 60.2 +/- 11.8, tolerance 6.02)
(b) 978 contacts                       61.2 +/- 12.0%  (paper 60.2 +/- 11.8, tolerance 6.02)
(c) five per patient, claim's seed     60.8 +/- 11.0%  (paper 60.2 +/- 11.8, tolerance 6.02)
(c) five per patient, the code's seed  60.3 +/- 11.4%  (paper 60.2 +/- 11.8, tolerance 6.02)
per patient: {1: 57.3, 2: 62.4, 5: 78.5, 6: 50.9, 9: 53.7, 10: 56.5, 11: 66.3, 12: 64.2}

>> ['image/png', 'text/plain'] <Figure size 432x216 with 1 Axes>
##### [30] markdown  id=36a78b64
**Result: reproduced.** Fifty components explain 60.6 +/- 11.7% of the variance over 925 contacts, 61.2 +/- 12.0% over 978 and 60.8 +/- 11.0% over the five contacts per patient of the claim's seed, against 60.2 +/- 11.8% in the paper. All are within tolerance.
##### [31] markdown  id=2ccc01fa
### fig3-accuracy-above-null

> Over contacts, the mean accuracy of classifying movement spectrograms against the inter-trial interval is higher than the mean accuracy of the null classification between two parts of the inter-trial interval.

[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
N=executed/rockhill-2023/reproduce_rockhill_2023.ipynb; python3 $TMPDIR/src.py $N 38 64 so | head -c 29800
```

```
##### [38] code ['claim:fig3-accuracy-distribution-unimodal-skewed'] id=b8b95f56
import diptest
n_test = {s: 2 * int((R[s]["keep"] & R[s]["events"].hit).sum()) - len(seeg._split(int((R[s]["keep"] & R[s]["events"].hit).sum()), SPLIT)[0]) for s in SUBJECTS}
width = np.array([1 / n_test[s] for s in subj])
def test(k, jitter_only=False):
    out = []
    for st in "ab":
        m = SETS[st]; rng = np.random.default_rng(seed("fig3-accuracy-distribution-unimodal-skewed", k))
        x = ACC["event"][m, 0 if jitter_only else k]; d, p = diptest.diptest(x + rng.uniform(-.5, .5, m.sum()) * width[m]); out.append((stats.skew(x), d, p))
    a, b = all(o[0] > 0 for o in out), all(o[2] >= ALPHA for o in out)
    return outcome(a and b, a or b), out
fmt = lambda v: "; ".join(f"({s}) skewness {o[0]:.2f}, dip {o[1]:.4f}, p = {o[2]:.2f}" for s, o in zip("ab", v))
print("test epochs per patient:", n_test); res = seeds_line(test, fmt); print("noise alone changed:"); seeds_line(lambda k: test(k, True), fmt)
m = SETS["a"]; print("skewness per patient:", {s: round(float(stats.skew(ACC["event"][m & (subj == s), 0])), 2) for s in SUBJECTS})
print("contacts above 0.9:", int((ACC["event"][m, 0] > .9).sum()), " above 0.8:", int((ACC["event"][m, 0] > .8).sum()), " highest:", ACC["event"][m, 0].max().round(3))
fig, a = plt.subplots(figsize=(7, 3)); a.hist(ACC["event"][m, 0], np.arange(.3, 1.001, .01), color=BLUE); g = np.linspace(.3, 1, 300); a.plot(g, stats.gaussian_kde(ACC["event"][m, 0])(g) * m.sum() * .01, color=ORANGE, label="smoothed")
a.set_xlabel("movement accuracy"); a.set_ylabel("contacts"); a.legend(frameon=False); a.set_title("One mode with a tail to high accuracies"); plt.show()
>> test epochs per patient: {1: 80, 2: 108, 5: 108, 6: 118, 9: 108, 10: 107, 11: 50, 12: 110}
  seed 0: reproduced             (a) skewness 0.60, dip 0.0087, p = 0.96; (b) skewness 0.63, dip 0.0069, p = 0.99
  seed 1: reproduced             (a) skewness 0.70, dip 0.0075, p = 0.99; (b) skewness 0.69, dip 0.005
[... 298 more lines not kept]
```

**Agent calls Bash**

```bash
N=executed/rockhill-2023/reproduce_rockhill_2023.ipynb; python3 $TMPDIR/src.py $N 38 64 so | tail -c +29801 |head -c 29800
```

```
a s: CSP_S[s][:, :, k, 0].mean())[:2])
    return outcome([11, 12] in (fa, fb), low == [11, 12]), (fa, fb, low)
res = seeds_line(test, lambda v: f"not classified under (a) {v[0]}, under (b) {v[1]}; lowest two means {v[2]}")
print(pd.DataFrame({"mean AUC": {s: CSP_S[s][..., 0, 0].mean() for s in SUBJECTS}, "maximum": {s: CSP_S[s][..., 0, 0].max() for s in SUBJECTS}, "cells passing (a)": {s: int(passes(s, 0, "a").sum()) for s in SUBJECTS},
                    "p against 1%": {s: stats.binomtest(int(passes(s, 0, "a").sum()), 500, .01, alternative="greater").pvalue for s in SUBJECTS}, "stored mean": {s: OLD_CSP[s].mean() for s in SUBJECTS}, "stored maximum": {s: OLD_CSP[s].max() for s in SUBJECTS}}).round(4).to_string())
fig, a = plt.subplots(figsize=(6, 3)); x = np.arange(8); a.scatter(x, [CSP_S[s][..., 0, 0].mean() for s in SUBJECTS], color=BLUE, label="mean"); a.scatter(x, [CSP_S[s][..., 0, 0].max() for s in SUBJECTS], color=ORANGE, label="maximum"); a.axhline(.75, color="k", ls=":"); a.axhline(.5, color="k", lw=.5)
a.set_xticks(x, [f"Sub {s}" for s in SUBJECTS]); a.set_ylabel("AUC over 500 cells"); a.legend(frameon=False); a.set_title("CSP score per patient (dotted: 0.75)"); plt.show()
>>   seed 0: reproduced             not classified under (a) [], under (b) [11, 12]; lowest two means [11, 12]
  seed 1: reproduced             not classified under (a) [], under (b) [11, 12]; lowest two means [11, 12]
  seed 2: reproduced             not classified under (a) [], under (b) [11, 12]; lowest two means [11, 12]
  seed 3: partially_reproduced   not classified under (a) [], under (b) [9, 11, 12]; lowest two means [11, 12]
  seed 4: reproduced             not classified under (a) [], under (b) [11, 12]; lowest two means [11, 12]
    mean AUC  maximum  cells passing (a)  p against 1%  stored mean  stored maximum
1     0.6380   0.9440                275           0.0       0.6313          0.9261
2     0.6156   0.8754                250           0.0       0.6055          0.87
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
N=executed/rockhill-2023/reproduce_rockhill_2023.ipynb; python3 $TMPDIR/src.py $N 64 90 so | head -c 29800
```

```
##### [64] markdown  id=07ba33bc
### fig6-csp-features-match-svm

> The time-frequency features classified above chance by CSP were nearly identical to the features from the SVM coefficient matrices and the cluster permutation analysis.

Source: Results, Support Vector Machine Classification Validation with Common Spatial Pattern Analysis, paragraph 1; Figures 6, 7 and 8. 
##### [65] code ['claim:fig6-csp-features-match-svm'] id=584dc545
def cells(m):
    """A map averaged within the CSP cells: 50 bands, six windows from -0.5 to 0.5 s."""
    out = np.empty((50, 6))
    for b in range(50):
        lo, hi = csp_band(b); r = np.where((ROWS >= lo) & (ROWS < hi))[0]; r = r if len(r) else [np.argmin(np.abs(ROWS - CSP_FREQS[b]))]
        for j, c in enumerate(CT[2:8]): t = (TIMES["event"] >= c - .1) & (TIMES["event"] <= c + .1); out[b, j] = m[r][:, t].mean()
    return out
def test(k):
    v = {}
    for r, who in (("a", SUBJECTS), ("b", [s for s in SUBJECTS if s < 11])):
        c = np.mean([CSP_S[s][:, 2:8, k, 0] for s in who], axis=0); v[r] = [np.corrcoef(c.ravel(), cells(maps(k)[q]).ravel())[0, 1] for q in "ab"]
    return outcome(min(v["a"]) >= .9, min(v["a"]) >= .5), v
res = seeds_line(test, lambda v: "; ".join(f"({r}) with map a {x[0]:.3f}, with map b {x[1]:.3f}" for r, x in v.items()))
[... 245 more lines not kept]
```

**Agent calls Bash**

```bash
N=executed/rockhill-2023/reproduce_rockhill_2023.ipynb; python3 $TMPDIR/src.py $N 64 120 so | tail -c +29801 |head -c 29800
```

```
ier, paragraph 3; Figure 8c and 8d and legend. 
##### [91] code ['claim:fig8cd-consistent-directions'] id=412fc8a1
WANT = {"pre beta": -1, "post low beta": 1, "post high beta": 1, "post gamma": 1, "delta": 1}
def shares(k, how_null="point"): return {(m, n): {b: over(maps(k, how=how_null)[m], box(bx[b])) for b in list(WANT) + ["pre alpha", "ERP"]} for m in "cd" for n, bx in (("O3a", BOXES), ("O3b", BOXES_B))}
def good_(x): return {b: (x[b] - .5) * w > 0 for b, w in WANT.items()}
def test(k, how_null="point"):
    v = shares(k, how_null); o = {}
    for n in ("O3a", "O3b"): g_ = [good_(v[m, n]) for m in "cd"]; o[n] = outcome(all(all(x.values()) for x in g_), sum(g_[0][b] and g_[1][b] for b in WANT) >= 3)
    return (o["O3a"] if len(set(o.values())) == 1 else f"differ {o}"), v
res = seeds_line(test, lambda v: "; ".join(f"{m} {n} " + "/".join(f"{x[b]:.2f}" for b in WANT) for (m, n), x in v.items())); print("  (share positive:", "/".join(WANT), ")")
print("pooled null quantile:", test(0, "pooled")[0]); print(pd.DataFrame(res[0][1]).T.round(3).to_string()); print("rank of delta among the seven boxes, from the highest:", {q: sorted(x.values(), reverse=True).index(x["delta"]) + 1 for q, x in res[0][1].items()})
fig, a = plt.subplots(figsize=(8, 3)); v = res[0][1]; q = np.arange(7)
for (m, n), c, d in zip(v, (BLUE, GREEN, ORANGE, GRAY), (-.24, -.08, .08, .24)): a.scatter(q + d, list(v[m, n].values()), color=c, label=f"map {m}, {n}")
a.axhline(.5, color="k", lw=.7); a.set_xticks(q, v["c", "O3a"], rotation=20); a.set_ylim(0, 1); a.set_ylabel("share positive"); a.legend(frameon=False, fontsize=8, ncol=2); a.set_title("Direction per box (0.5: as many increases as decreases)"); plt.show()
>>   seed 0: reproduced             c O3a 0.27/0.67/0.72/0.80/0.97; c O3b 0.38/0.67/0.65/0.85/0.97; d O3a 0.26/0.66/0.62/0.85/0.94; d O3b 0.38/0.64/0.61/0.87/0.94
  seed 1: reproduced             c O3a 0.30/0.68/0.71/0.76/0.96; c O3b 0.40/0.68/0.67/0.80/0.96; d O3a 0.29/0.71/0.62/0.85/0.94; d O3
[... 258 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/src.py executed/rockhill-2023/bipolar_reference.ipynb 0 20 so | head -c 15000; cat executed/rockhill-2023/result.json executed/rockhill-2023/.clean-run.json
```

```
##### [0] markdown  id=961a3744
# Rockhill et al. (2023), the SVM analysis with a bipolar reference

Paper. Rockhill AP, et al. (2023). Stereo-EEG recordings extend known distributions of canonical movement-related oscillations. Journal of Neural Engineering. [doi:10.1088/1741-2552/acae0a](https://doi.org/10.1088/1741-2552/acae0a). The claims file, [`claims/rockhill-2023.yaml`](../../claims/rockhill-2023.yaml), was written from the full text in PubMed Central (PMC9976588) and the code the paper links, [alexrockhill/EMU_analysis](https://github.com/alexrockhill/EMU_analysis) at commit 588177d184948ffc2b6d454b3c2ce6986b6f64f1.

Dataset. [OpenNeuro ds004473](https://openneuro.org/datasets/ds004473/versions/1.0.2), snapshot 1.0.2, [doi:10.18112/openneuro.ds004473.v1.0.2](https://doi.org/10.18112/openneuro.ds004473.v1.0.2). The paper names ds004085, which OpenNeuro redirects to ds004473, and cites no version. Snapshot 1.0.2 is the most recent of three (1.0.0, 1.0.1 and 1.0.2), so it is the one pinned. Files are read over HTTP into memory at the addresses the snapshot lists, which name an object version.

Numbers such as M5 and O1 are the methods and open details listed in the opening comment of the claims file. The SVM analysis of the main notebook is run here with the average reference and with a bipolar one. The splits of trials are the same as there, the paper's own first. Trials with a voltage range above 5 mV are found with the average reference in both cases, as in the stored rejection masks.

| Claim | Tested |
|---|---|
| bipolar-reference-similar-count | yes |

The other claims are in `reproduce_rockhill_2023.ipynb`, which also checks the data against its description and has the summary of the whole attempt.
##### [1] code  id=bbeae652
from itertools import product
import matplotlib.pyplot as plt
from seeg import *            # sets one linear-algebra thread per process before numpy loads

np.set_printoptions(legacy="1.25")       # print numbers without their ty
[... 160 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 claims/rockhill-2023.yaml
```

```
# Claims for Rockhill et al. (2023), J. Neural Eng., doi:10.1088/1741-2552/acae0a, "Stereo-EEG
# recordings extend known distributions of canonical movement-related oscillations", tested on
# OpenNeuro ds004473.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-01, protocol as stated in docs/protocol.md.
#
# Text read. The full text served by PubMed Central (PMC9976588, JATS, flattened), in
# paper/10.1088-1741-2552-acae0a.txt: abstract, Introduction, Methods, Results, Discussion,
# legends of Figures 1 to 11, Table 1, data and code statement. The text cites no supplement. No
# PDF was supplied, so the figures could not be looked at; values shown only in them (the mean
# accuracies in Figure 3, the accuracies in the titles of Figure 7, the contact counts in Figure
# 4d, the CSP values in Figure 6, the label table in Figure 10) are not known here.
#
# Code read. github.com/alexrockhill/EMU_analysis, the repository the paper links, at commit
# 588177d184948ffc2b6d454b3c2ce6986b6f64f1 (2023-05-23). It holds the BIDS conversion and the
# behavioral summary (-1_convert_to_bids.py), electrode localization and epoch rejection
# (1_preprocess.py), the CSP decoding (2_decoding.py), the SVM and cluster permutation analysis
# (3_PCA_SVM_classifier.py), all figures (4_plotting.py), shared functions (utils.py),
# parameters (params.py), power spectra (psds.py) and leftovers (scratch.py). Since the commit of
# 2022-11-29 (6d87f48), the last before 2023, the SVM and CSP scripts and params.py differ only
[... 378 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; mkdir -p $TMPDIR/emu && cd $TMPDIR/emu && B=https://raw.githubusercontent.com/alexrockhill/EMU_analysis/588177d184948ffc2b6d454b3c2ce6986b6f64f1; for f in 3_PCA_SVM_classifier.py 4_plotting.py utils.py params.py 1_preprocess.py; do curl -sSfLO $B/$f || curl -sSI $B/$f | head -3; done; ls -la; cat 3_PCA_SVM_classifier.py; grep -n "montage\|labels\|template\|trans\|n_comp" 4_plotting.py utils.py 1_preprocess.py | head -120
```

**Agent calls Bash**

```bash
tail -c +29001 claims/rockhill-2023.yaml
```

```
Sat Jan  2 00:35:49 UTC 2027
total 120
drwxr-xr-x 2 runner runner  4096 Jan  2 00:35 .
drwx------ 7 runner runner  4096 Jan  2 00:35 ..
-rw-r--r-- 1 runner runner  9030 Jan  2 00:35 1_preprocess.py
-rw-r--r-- 1 runner runner 11510 Jan  2 00:35 3_PCA_SVM_classifier.py
-rw-r--r-- 1 runner runner 62050 Jan  2 00:35 4_plotting.py
-rw-r--r-- 1 runner runner  1318 Jan  2 00:35 params.py
-rw-r--r-- 1 runner runner 18447 Jan  2 00:35 utils.py
import sys
import os
import os.path as op
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from scipy import stats
from scipy.ndimage import gaussian_filter1d
from sklearn.model_selection import KFold, train_test_split
from sklearn.svm import SVC
[... 353 more lines not kept]
```

```
quote: four patients were classified by alpha power, with one patient’s classification depending
    exclusively on alpha power (Subject 10)
  expected:
    quantity: patients classified by alpha power
    value: 4
    tolerance: 0.5
    unit: patients
  criterion: As fig6-csp-beta-five-patients, for cells from 8 to 15 Hz (the abstract's range; the CSP
    starts at 8 Hz). Exclusively is read as no cell above 15 Hz passing in Subject 10. Cells from
    13 to 15 Hz fall in both bands of the abstract; they are counted for both, and 8 to 13 Hz is a
    variant. Reproduced when, under one reading of O7, four patients pass and Subject 10 passes in
    alpha only. Partially reproduced when one of the two holds.
- id: fig6-csp-subjects-11-12-not-classified
  statement: Subjects 11 and 12 could not be classified effectively with CSP.
  source: Results, Support Vector Machine Classification Validation with Common Spatial Pattern
    Analysis, paragraph 1; Figure 6
  quote: Two patients (Subjects 11 and 12) were not able to be classified effectively using this
    method at all
  criterion: M13. The paper gives no test for this absence. It is judged under O7, (a) the number of
    cells above chance in the patient is not above the 1% expected by chance (one-sided binomial test
[... 375 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/src.py executed/rockhill-2023/reproduce_rockhill_2023.ipynb 111 130 so | tail -c +900; ls executed/rockhill-2023/.venv/bin | head -30; ls summaries queue | grep -i rock; grep -n "verifications" -A60 attempts/rockhill-2024-01.yaml | head -120
```

```
, "a"), who(0, "ERP", -1, "a"); bars({g_: {"positive": (int((up & in_(a)).sum()), int((SETS["a"] & in_(a)).sum())), "negative": (int((dn & in_(a)).sum()), int((SETS["a"] & in_(a)).sum()))} for g_, a in eg("a").items()}, "Significant contacts with an event-related potential")
print("patients, positive and negative:", {g_: (sorted(set(T["sub"][up & in_(a)])), sorted(set(T["sub"][dn & in_(a)]))) for g_, a in eg("a").items()})
for c in (.2, .5): f_ = features(CLUST["event"][:, 0])["ERP"].to_numpy(); print(f"cut-off {c} in place of 1/3:", {g_: (int((sig() & (f_ > c) & in_(a)).sum()), int((sig() & (f_ < -c) & in_(a)).sum())) for g_, a in eg("a").items()})
>>   seed 0: partially_reproduced   O6 a, list a: 10/4/0/1/3/0; O6 a, list b: 10/3/0/1/3/0; O6 b, list a: 13/4/0/1/3/0; O6 b, list b: 13/3/0/1/3/0
  seed 1: partially_reproduced   O6 a, list a: 10/4/0/1/3/0; O6 a, list b: 10/2/0/1/3/0; O6 b, list a: 13/4/0/1/3/0; O6 b, list b: 13/2/0/1/3/0
  seed 2: not_reproduced         O6 a, list a: 11/5/0/0/3/0; O6 a, list b: 11/3/0/0/3/0; O6 b, list a: 13/5/0/0/3/0; O6 b, list b: 13/3/0/0/3/0
  seed 3: partially_reproduced   O6 a, list a: 10/5/0/1/3/0; O6 a, list b: 10/3/0/1/3/0; O6 b, list a: 13/5/0/1/3/0; O6 b, list b: 13/3/0/1/3/0
  seed 4: partially_reproduced   O6 a, list a: 9/4/0/1/3/0; O6 a, list b: 9/3/0/1/3/0; O6 b, list a: 13/4/0/1/3/0; O6 b, list b: 13/3/0/1/3/0
  (frontal +/-, parietal +/-, superior temporal +/-)
with postcentral in parietal: partially_reproduced [10, 4, 0, 2, 3, 0]

>> ['image/png', 'text/plain'] <Figure size 576x216 with 1 Axes>
>> patients, positive and negative: {'frontal': ([2, 5, 9], [1, 2, 5]), 'parietal': ([], [9]), 'superior temporal': ([1, 6], [])}
cut-off 0.2 in place of 1/3: {'frontal': (13, 4), 'parietal': (0, 1), 'superior temporal': (6, 0)}
cut-off 0.5 in place of 1/3: {'frontal': (9, 4), 'parietal': (0, 0), 'superior temporal': (2, 0)}

##### [112] markdown  id=afcce361
**Result: partially reproduced.** Four of the six combinations occur.
[... 261 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/emu; sed -n 55,72p 4_plotting.py; sed -n 175,272p 4_plotting.py; grep -n "def load_raw" -A45 utils.py; cd - >/dev/null
cat > $TMPDIR/ls.py <<'E'
import sys; sys.path.insert(0,'entries/rockhill-2023')
import seeg, collections
f=seeg.files()
print(len(f)); print([n for n in f if 'cvs' in n.lower()][:40])
print(sorted(n for n in f if 'sub-5' in n and ('ieeg/' in n or 'mri/transforms' in n or n.endswith('.json')))[:60])
E
PY=executed/rockhill-2023/.venv/bin/python; $PY $TMPDIR/ls.py
```

```
# get plotting information
subjects_dir = op.join(bids_root, 'derivatives', 'freesurfer-7.3.2')
ieeg_dir = op.join(bids_root, 'derivatives', 'mne-ieeg')
brain_kwargs = dict(cortex='low_contrast', alpha=0.2, background='white',
                    subjects_dir=subjects_dir, units='m')
template_brain_kwargs = dict(
    brain_kwargs, subjects_dir=os.environ['SUBJECTS_DIR'])
lut, colors = mne._freesurfer.read_freesurfer_lut()
cmap = plt.get_cmap('viridis')
template_subjects_dir = op.join(
    os.environ['FREESURFER_HOME'], 'subjects')
template_trans = mne.coreg.estimate_head_mri_t(
    template, template_subjects_dir)

# get svm information
scores, clusters, images, pca_vars, svm_coef = \
    ({event: dict() for event in ('event', 'go_event', 'null')}
            area_contacts[event][area][name] = \
                np.nansum(this_area) / this_area.size

[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/prof.py <<'E'
import sys,time; sys.path.insert(0,'entries/rockhill-2023')
import seeg, numpy as np
from seeg import *
d=stored("n_components_dist","n_components_dist")
print(len(d), list(d)[:12], {k:len(v) for k,v in list(d.items())[:3]})
dr=component_draws()
t=time.time(); rec=Recording(11); print('load',time.time()-t)
keep,trials,hit,late=used_trials(rec)
seeg._REC=rec
t=time.time(); sp=spectrograms(rec,5,trials); print('spec',time.time()-t)
n=len(trials); flat=np.concatenate([sp[k].reshape(n,-1) for k in ("baseline","null","event","go")])
t=time.time(); K=flat@flat.T; print('K',time.time()-t)
t=time.time(); Km=K[:2*n,:2*n]; svm(Km,n); print('svm',time.time()-t)
X=(sp["baseline"].reshape(n,-1),sp["event"].reshape(n,-1))
t=time.time(); svm(Km,n,X=X); print('svm map',time.time()-t)
t=time.time(); clusters(sp["event"]-sp["baseline"],[[1,2],[2,3],[3,4],[4,5],[5,6]]); print('clusters',time.time()-t)
np.savez('/tmp/claude-1001/x.npz') if 0 else None
t=time.time(); r=seeg._components((5,trials[hit],1)); print('components',time.time()-t, len(r[1]), 2*hit.sum())
E
executed/rockhill-2023/.venv/bin/python $TMPDIR/prof.py
```

```
40 ['sub-1_ch-RAHP1', 'sub-1_ch-LBRI6', 'sub-1_ch-LTPO7', 'sub-1_ch-LOFC5', 'sub-1_ch-LPM5', 'sub-2_ch-RMTG4', 'sub-2_ch-LSTG7', 'sub-2_ch-LSTG1', 'sub-2_ch-LACN5', 'sub-2_ch-LPCN6', 'sub-5_ch-LACG1', 'sub-5_ch-RTPL2'] {'sub-1_ch-RAHP1': 257, 'sub-1_ch-LBRI6': 257, 'sub-1_ch-LTPO7': 257}
load 3.3090150356292725
spec 0.8216240406036377
K 0.14212822914123535
svm 0.05107283592224121
svm map 0.04495072364807129
clusters 0.6613357067108154
components 5.440674781799316 154 246
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/prof2.py <<'E'
import sys,time; sys.path.insert(0,'entries/rockhill-2023')
import seeg, numpy as np, cProfile, pstats
from seeg import *
from sklearn.decomposition import PCA
def center(K,tr,te):
    ktr=K[np.ix_(tr,tr)].astype(float); row=ktr.mean(1); m=row.mean()
    kte=K[np.ix_(te,tr)].astype(float)
    return ktr-row[:,None]-row[None]+m, kte-kte.mean(1)[:,None]-row[None]+m
def rpca(G,H,k,rs):
    n=len(G); P=rs.normal(size=(n,k+10)).astype(np.float32).astype(float)
    for i in range(7 if k<.1*n else 4):
        P=linalg.qr(G@P,mode="economic",check_finite=False)[0]
    GP=G@P; R=linalg.cholesky(P.T@GP,check_finite=False)      # M P = Qf R
    W=linalg.solve_triangular(R,P.T,trans=1,check_finite=False).T    # P R^-1
    B=W.T@G
    val,U=linalg.eigh(B@B.T); val,U=val[::-1][:k],U[:,::-1][:,:k]
    load=W@U; s=np.sqrt(val); root=np.sqrt(n-1)
    return (B.T@U)/s*root,(H@load)/s*root,load-load.mean(0),val.sum()/np.trace(G)
rec=Recording(5); keep,trials,hit,late=used_trials(rec); seeg._REC=rec; tr_=trials[hit]
t=time.time(); sp=spectrograms(rec,5,trials); print('spec',time.time()-t,len(trials))
n=len(tr_); X=(sp["baseline"][hit].reshape(n,-1),sp["event"][hit].reshape(n,-1)); flat=np.concatenate(X)
t=time.time(); K=flat@flat.T; print('K',time.time()-t)
tr,te,y=seeg._split(n,99)
t=time.time(); svm(K,n); print('svm exact',time.time()-t)
t=time.time(); svm(K,n,X=X); print('svm exact+map',time.time()-t)
t=time.time(); G,H=center(K,tr,te); print('center',time.time()-t)
for s in range(3):
    t=time.time(); a,b,load,v=rpca(G,H,50,np.random.RandomState([s,7])); print('rpca',time.time()-t)
    t=time.time(); clf=SVC(kernel="precomputed").fit(a@a.T,y[tr]); print('fit',time.time()-t)
    coef=clf.dual_coef_[0]@a[clf.support_]; sc=((b@coef+clf.intercept_[0]>0)==y[te]).mean()
    w=np.zeros(2*n,np.float32); w[tr]=load@coef; m=w@flat
    t=time.time(); p=PCA(50,svd_solver="randomized",whiten=True,random_state=np.random.RandomState([s,7])).fit(flat[tr]); c=SVC(kernel="linear").fit(p.transform(flat[tr]),y[tr]); print('sk',time.time()-t)
    m2=c.coef_[0]@p.components_; print(sc,c.score(p.transform(flat[te]),y[te]),v,p.explained_variance_ratio_.sum(),np.corrcoef(m,m2)[0,1],np.abs(m-m2).max(),np.abs(m2).max())
d=sp["event"][hit]-sp["baseline"][hit]
pr=cProfile.Profile(); pr.enable(); t=time.time(); clusters(d,[[i,2] for i in range(5)]); print('clusters',time.time()-t); pr.disable(); pstats.Stats(pr).sort_stats('tottime').print_stats(8)
pr=cProfile.Profile(); pr.enable(); spectrograms(rec,6,trials); pr.disable(); pstats.Stats(pr).sort_stats('tottime').print_stats(10)
np.save(sys.argv[1]+'/K5.npy',K)
E
executed/rockhill-2023/.venv/bin/python $TMPDIR/prof2.py $TMPDIR 2>&1 | grep -v "^$"
```

```
Sat Jan  2 00:37:02 UTC 2027
spec 1.8495800495147705 282
K 0.17137598991394043
svm exact 0.03705000877380371
svm exact+map 0.04062032699584961
center 0.0015604496002197266
rpca 0.007691621780395508
fit 0.0341031551361084
sk 0.5968611240386963
0.5925925925925926 0.5925925925925926 0.8816864058909175 0.88168633 0.999999950848645 2.4476928778750795e-05 0.049412392435233876
rpca 0.007574558258056641
fit 0.01953577995300293
sk 0.5828335285186768
0.6018518518518519 0.6018518518518519 0.8817702433631612 0.8817703 0.9999999875989084 5.30023046966914e-06 0.05250567028963442
rpca 0.007662296295166016
fit 0.022594928741455078
sk 0.6016552448272705
0.6111111111111112 0.6111111111111112 0.8817641189508071 0.88176423 0.9999842149933837 0.0003514855870954572 0.049501929430041655
clusters 0.8707678318023682
         76232 function calls (76230 primitive calls) in 0.869 seconds
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/prof3.py <<'E'
import sys,time; sys.path.insert(0,'entries/rockhill-2023'); sys.path.insert(0,sys.argv[1])
import numpy as np, seeg
from seeg import *
K=np.load(sys.argv[1]+'/K5.npy'); n=len(K)//2
def center(K,tr,te):
    ktr=K[np.ix_(tr,tr)].astype(float); row=ktr.mean(1); m=row.mean()
    kte=K[np.ix_(te,tr)].astype(float)
    return ktr-row[:,None]-row[None]+m, kte-kte.mean(1)[:,None]-row[None]+m
def rpca(G,H,k,rs,T):
    n=len(G); l=min(k+10,n-1); t=time.perf_counter()
    P=rs.normal(size=(n,l))
    for i in range(7 if k<.1*n else 4):
        P=linalg.qr(G@P,mode="economic",check_finite=False)[0]
    T[0]+=time.perf_counter()-t; t=time.perf_counter()
    S=P.T@(G@P); R=linalg.cholesky(S); W=linalg.solve_triangular(R,P.T,trans=1).T; B=W.T@G
    val,U=linalg.eigh(B@B.T); val,U=val[::-1][:k],U[:,::-1][:,:k]; s=np.sqrt(val); root=np.sqrt(n-1)
    T[1]+=time.perf_counter()-t
    return (B.T@U)/s*root,(H@(W@U))/s*root
tr,te,y=seeg._split(n,99); f=np.arange(len(tr))[:len(tr)//5]; fit=np.arange(len(tr))[len(tr)//5:]
G,H=center(K,tr[fit],tr[f]); print(len(fit))
for k in (1,5,20,50,100,150,200,250,300,len(fit)-12,len(fit)-3):
    T=[0,0]; t=time.perf_counter()
    for r in range(3): a,b=rpca(G,H,k,np.random.RandomState(r),T)
    t1=time.perf_counter()
    for r in range(3): kk=a@a.T; c=SVC(kernel="precomputed").fit(kk,y[tr[fit]])
    t2=time.perf_counter()
    for r in range(3): c2=SVC(kernel="linear").fit(a,y[tr[fit]])
    t3=time.perf_counter()
    s1=c.score(b@a.T,y[tr[f]]); s2=c2.score(b,y[tr[f]])
    print(k,[round(1000*v/3,1) for v in (T[0],T[1],t2-t1,t3-t2)],c.n_iter_,s1,s2)
E
executed/rockhill-2023/.venv/bin/python $TMPDIR/prof3.py $TMPDIR
```

```
346
1 [1.2, 0.5, 2.9, 3.6] [225] 0.4883720930232558 0.4883720930232558
5 [1.4, 0.5, 2.7, 4.3] [960] 0.47674418604651164 0.47674418604651164
20 [2.5, 0.7, 6.5, 8.9] [7353] 0.5813953488372093 0.5813953488372093
50 [3.8, 1.4, 30.4, 30.9] [44913] 0.5348837209302325 0.5348837209302325
100 [9.5, 3.3, 158.4, 120.1] [192349] 0.5697674418604651 0.5697674418604651
150 [14.6, 5.7, 157.8, 119.1] [136238] 0.5465116279069767 0.5465116279069767
200 [18.8, 8.8, 85.4, 60.4] [49238] 0.5813953488372093 0.5813953488372093
250 [23.5, 12.7, 29.9, 33.1] [13948] 0.5697674418604651 0.5697674418604651
300 [29.0, 17.4, 10.0, 18.0] [3396] 0.5116279069767442 0.5116279069767442
334 [33.3, 22.2, 6.2, 16.6] [1329] 0.43023255813953487 0.43023255813953487
343 [32.9, 21.7, 5.0, 15.2] [875] 0.45348837209302323 0.45348837209302323
```

**Agent calls Bash**

```bash
date -u; wc -l tools/entry.py; grep -n "^def \|hash\|stamp\|markdown\|timeout\|fresh" tools/entry.py | head -120; lscpu | head -20
```

```
Sat Jan  2 00:38:27 UTC 2027
795 tools/entry.py
25:`run` builds a fresh virtual environment from the lock file and executes each
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
31:a hash of everything the run read (`hash` prints it) and of each executed
33:so, without executing anything; --fresh executes all the same.
37:markdown cell that begins "**Result:" and everything from the "## Summary"
68:STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/prof4.py <<'E'
import sys,time; sys.path.insert(0,'entries/rockhill-2023')
import numpy as np, seeg
from seeg import *
K=np.load(sys.argv[1]+'/K5.npy'); n=len(K)//2
tr,te,y=seeg._split(n,99); f=np.arange(len(tr))[:len(tr)//5]; fit=np.arange(len(tr))[len(tr)//5:]
a,b,_,_=seeg._pca(K,tr[fit],tr[f],len(fit)-1)
Y=y[tr[fit]]
for k in (50,80,120,160,200,300):
    A=a[:,:k]; B=b[:,:k]; kk=A@A.T; out=[]
    for kw in (dict(),dict(shrinking=False),dict(cache_size=1000)):
        t=time.perf_counter(); c=SVC(kernel="precomputed",**kw).fit(kk,Y); out.append((round(1e3*(time.perf_counter()-t),1),c.n_iter_[0],c.score(B@A.T,y[tr[f]]),len(c.support_)))
    print(k,out)
E
executed/rockhill-2023/.venv/bin/python $TMPDIR/prof4.py $TMPDIR
```

```
50 [(37.9, np.int32(57497), 0.5465116279069767, 269), (39.3, np.int32(19236), 0.5465116279069767, 269), (37.1, np.int32(57497), 0.5465116279069767, 269)]
80 [(99.5, np.int32(117371), 0.5581395348837209, 244), (126.7, np.int32(68833), 0.5581395348837209, 244), (99.3, np.int32(117371), 0.5581395348837209, 244)]
120 [(102.5, np.int32(89716), 0.5348837209302325, 228), (90.4, np.int32(41491), 0.5348837209302325, 228), (102.5, np.int32(89716), 0.5348837209302325, 228)]
160 [(113.1, np.int32(78163), 0.6162790697674418, 214), (88.8, np.int32(38856), 0.6162790697674418, 214), (112.1, np.int32(78163), 0.6162790697674418, 214)]
200 [(135.5, np.int32(89297), 0.5581395348837209, 207), (116.1, np.int32(50510), 0.5581395348837209, 207), (135.0, np.int32(89297), 0.5581395348837209, 207)]
300 [(9.2, np.int32(3309), 0.5232558139534884, 232), (9.9, np.int32(3309), 0.5232558139534884, 232), (9.2, np.int32(3309), 0.5232558139534884, 232)]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/st.py <<'E'
import sys; sys.path.insert(0,'entries/rockhill-2023')
from seeg import *
from scipy.ndimage import gaussian_filter1d
d=stored("n_components_dist","n_components_dist")
def combine(d,step=1):
    g={}
    for v in d.values():
        m=np.median(list(v.values()))
        for k,s in v.items(): g.setdefault(k,[]).append(s-m)
    k=np.array(list(g)); s=np.array([np.median(x) for x in g.values()]); sm=gaussian_filter1d(s,5/step); return k,s,sm,np.array([len(x) for x in g.values()])
k,s,sm,c=combine(d); print(k[sm.argmax()],sm.max(),k[sm>=sm.max()-.01],s[:5],k[-1],c[-1])
print(sorted(zip(-sm,k))[:25])
for st in (2,4,5):
    for o in range(st):
        dd={n:{a:b for a,b in v.items() if (a-1)%st==o} for n,v in d.items()}; k2,_,s2,_=combine(dd,st); print(st,o,k2[s2.argmax()],end='; ')
rng=np.random.default_rng(0); nm=list(d); r=[]
for i in range(300):
    q=rng.choice(len(nm),40); dd={j:d[nm[x]] for j,x in enumerate(q)}; kk,_,sss,_=combine(dd); r.append(kk[sss.argmax()])
print('\nboot',np.percentile(r,[2.5,25,50,75,97.5]),np.mean([(45<=x<=55) for x in r]))
n={s:[c.replace(' ','') for c in channels(s).query('~bad and located').key] for s in SUBJECTS}
dr=component_draws()["code"]; print([f"sub-{s}_ch-{n[s][i]}" for s in SUBJECTS for i in dr[s]]==list(d))
E
executed/rockhill-2023/.venv/bin/python $TMPDIR/st.py
```

```
46 0.01178521982867292 [ 12  13  14  15  16  17  18  19  20  21  22  23  24  25  26  27  28  29
  30  31  32  33  34  35  36  37  38  39  40  41  42  43  44  45  46  47
  48  49  50  51  52  53  54  55  56  57  58  59  60  61  62  63  64  65
  66  67  68  69  70  71  72  73  74  75  76  77  78  79  80  81  82  83
  84  85  86  87  88  89  90  91  92  93  94  95  96  97  98  99 100 101
 102 103 104 105 106 107 108 109 110 111 112 113 114 115 116 117 118 119
 120 121 122 123 124 125 126 127 128 129 130 131 132 133 134 135 136 137
 138 139 140 141 142 143 144 145 146 147 148 149 150 151 152 153 154 155
 156 157] [-0.02637825 -0.02986209 -0.00526316 -0.01196581  0.        ] 378 5
[(np.float64(-0.01178521982867292), np.int64(46)), (np.float64(-0.011784419510072383), np.int64(45)), (np.float64(-0.011728603016401107), np.int64(47)), (np.float64(-0.011719376334347234), np.int64(44)), (np.float64(-0.011628695793522097), np.int64(48)), (np.float64(-0.01159299091570062), np.int64(43)), (np.float64(-0.011504324323471623), np.int64(49)), (np.float64(-0.011417855792290502), np.int64(42)), (np.float64(-0.011374388104145663), np.int64(50)), (np.float64(-0.011316797890486677), np.int64(70)), (np.float64(-0.011311894162035813), np.int64(71)), (np.float64(-0.011279311262656338), np.int64(69)), (np.float64(-0.011258161743119607), np.int64(72)), (np.float64(-0.011254262225882694), np.int64(51)), (np.float64(-0.011214055101114215), np.int64(41)), (np.float64(-0.011211183946420861), np.int64(68)), (np.float64(-0.011154095298999103), np.int64(73)), (np.float64(-0.011153952110145152), np.int64(52)), (np.float64(-0.011126032644906891), np.int64(67)), (np.float64(-0.011076887489180225), np.int64(53)), (np.float64(-0.011037772420011964), np.int64(66)), (np.float64(-0.011021269127693018), np.int64(54)), (np.float64(-0.011004333622718224), np.int64(40)), (np.float64(-0.01100426227140974), np.int64(74)), (np.float64(-0.010981780834771963), np.int64(55))]
2 0 43; 2 1 50; 4 0 41; 4 1 70; 4 2 71; 4 
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/as.py <<'E'
import sys,time; sys.path.insert(0,'entries/rockhill-2023')
import numpy as np, seeg
from seeg import *
K=np.load(sys.argv[1]+'/K5.npy'); n=len(K)//2
tr,te,y=seeg._split(n,99)
def active(Q,ys,al,b,C=1.0,it=30):
    """exact dual optimum by primal-dual active set from a start; None if it does not settle"""
    n=len(ys); c=1/np.diag(Q).mean()
    f=Q@al+b*ys-1; z=al-c*f; seen=None
    for j in range(it):
        U=z>=C; F=(z>0)&~U; iF=np.flatnonzero(F)
        if seen is not None and (F==seen[0]).all() and (U==seen[1]).all(): return al,b,j
        m=len(iF)
        A=np.empty((m+1,m+1)); A[:m,:m]=Q[np.ix_(iF,iF)]; A[:m,m]=A[m,:m]=ys[iF]; A[m,m]=0
        r=np.r_[1-C*Q[iF][:,U].sum(1),-C*ys[U].sum()]
        try: s=linalg.solve(A,r,assume_a="sym",check_finite=False)
        except Exception: return None
        al=np.where(U,C,0.0); al[iF]=s[:m]; b=s[m]
        f=Q@al+b*ys-1; z=al-c*f; seen=(F,U)
    return None
import warnings; warnings.filterwarnings("ignore")
f=np.arange(len(tr))[:len(tr)//5]; fit=np.arange(len(tr))[len(tr)//5:]
a,b,_,_=seeg._pca(K,tr[fit],tr[f],len(fit)-1); Y=y[tr[fit]]; ys=2.*Y-1
ka=a[:,:40]@a[:,:40].T; kb=b[:,:40]@a[:,:40].T; prev=None; T=[0,0]; fail=0; its=[]; bad=0; diff=[]
for k in range(40,345):
    if k%3==0 or 1:
        t=time.perf_counter(); res=None
        if prev is not None: res=active(ka*np.outer(ys,ys),ys,*prev)
        if res is None:
            fail+=1; c=SVC(kernel="precomputed").fit(ka,Y); al=np.zeros(len(Y)); al[c.support_]=np.abs(c.dual_coef_[0]); prev=(al,c.intercept_[0])
        else: prev=res[:2]; its.append(res[2])
        T[0]+=time.perf_counter()-t
        if k%15==0:
            t=time.perf_counter(); c=SVC(kernel="precomputed").fit(ka,Y); T[1]+=time.perf_counter()-t
            d=kb@(prev[0]*ys)+prev[1]; d2=c.decision_function(kb); diff.append(np.abs(d-d2).max()); bad+=((d>0)!=(d2>0)).sum(); print(k,res is None, res and res[2],round(diff[-1],4))
    ka+=np.outer(a[:,k],a[:,k]); kb+=np.outer(b[:,k],a[:,k])
print('time per fit ms',1e3*T[0]/305,'fails',fail,'its',np.mean(its),'bad',bad)
E
OPENBLAS_NUM_THREADS=1 executed/rockhill-2023/.venv/bin/python $TMPDIR/as.py $TMPDIR
```

```
45 True None 0.0
60 True None 0.0
75 True None 0.0
90 True None 0.0
105 True None 0.0
120 True None 0.0
135 True None 0.0
150 True None 0.0
165 True None 0.0
180 True None 0.0
195 True None 0.0
210 False 3 0.0256
225 False 5 0.0084
240 False 6 0.0106
255 False 6 0.0105
270 False 1 0.0086
285 False 5 0.0034
300 False 6 0.0067
315 False 4 0.0045
330 False 2 0.0045
[... 1 more lines not kept]
```

**Agent**

The warm start doesn't settle reliably, so I'm dropping it and keeping scikit-learn's solver. Measuring under the real four-process load where contact time goes, since any saving there counts twice.

**Agent calls Bash**

```bash
cat > $TMPDIR/prof5.py <<'E'
import sys,time; sys.path.insert(0,'entries/rockhill-2023')
import seeg, numpy as np
from seeg import *
rec=Recording(int(sys.argv[1])); keep,trials,hit,late=used_trials(rec); seeg._REC=rec
T={}
def wrap(name):
    f=getattr(seeg,name)
    def g(*a,**k):
        t=time.perf_counter(); r=f(*a,**k); T[name]=T.get(name,0)+time.perf_counter()-t
        return r
    setattr(seeg,name,g)
for q in ("spectrograms","svm","clusters"): wrap(q)
n0=[0]
o=seeg._sums
def cnt(*a): n0[0]+=1; return o(*a)
seeg._sums=cnt
def job(i):
    T.clear(); n0[0]=0; t=time.perf_counter(); seeg._contact((i,trials,hit,late,[seed("fig8-svm-clusters-agree",k) for k in range(5)],("null","event","go"))); return i,time.perf_counter()-t,dict(T),n0[0]
t=time.time()
with mp.get_context("fork").Pool(4) as p: R=p.map(job,range(3,123,10),chunksize=1)
print('wall',time.time()-t,'for',len(R))
for i,w,d,c in R: print(i,round(w,1),{k:round(v,1) for k,v in d.items()},'perms',c)
E
executed/rockhill-2023/.venv/bin/python $TMPDIR/prof5.py 5; date -u
```

```
wall 39.269524812698364 for 12
3 9.4 {'spectrograms': 3.3, 'svm': 1.7, 'clusters': 2.9} perms 2048
13 9.4 {'spectrograms': 3.3, 'svm': 1.7, 'clusters': 2.8} perms 2048
23 9.4 {'spectrograms': 3.3, 'svm': 1.9, 'clusters': 2.8} perms 2048
33 14.7 {'spectrograms': 3.3, 'svm': 1.8, 'clusters': 8.1} perms 6140
43 14.3 {'spectrograms': 3.0, 'svm': 1.8, 'clusters': 8.3} perms 6140
53 14.5 {'spectrograms': 3.1, 'svm': 2.0, 'clusters': 8.0} perms 6140
63 9.5 {'spectrograms': 3.1, 'svm': 2.2, 'clusters': 2.6} perms 2048
73 14.5 {'spectrograms': 3.2, 'svm': 2.1, 'clusters': 8.1} perms 6140
83 8.9 {'spectrograms': 3.0, 'svm': 1.9, 'clusters': 2.7} perms 2048
93 15.5 {'spectrograms': 3.1, 'svm': 1.8, 'clusters': 9.2} perms 10232
103 8.0 {'spectrograms': 3.0, 'svm': 1.8, 'clusters': 1.7} perms 2048
113 10.2 {'spectrograms': 2.6, 'svm': 1.4, 'clusters': 5.0} perms 6140
Sat Jan  2 00:41:19 UTC 2027
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
p='entries/rockhill-2023/seeg.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
rep('''- SVM: M5. The principal components are computed exactly, from the matrix of inner products
  between epochs, and not with scikit-learn's randomized approximation, so they need no seed. The
  notebook compares the two.
''','''- SVM: M5, with the randomized solver it names. The steps of scikit-learn's solver (random start of
  the components sought plus 10, 4 or 7 power iterations) are done on the matrix of inner products
  between epochs, which spans the same space, so the result is that of
  PCA(svd_solver="randomized", whiten=True) with the same random state. The notebook compares the two.
  The paper's code gives the solver no seed; the seeds here are the protocol's. Accuracies with
  exact components are computed as a variant.
''')
rep('''def _pca(K, tr, te, n_comp):
    """Whitened component scores of train and test rows from the inner products K."""
    ktr = K[np.ix_(tr, tr)].astype(float)
    row = ktr.mean(1)
    kc = ktr - row[:, None] - row[None] + row.mean()
    val, vec = linalg.eigh(kc, subset_by_index=[len(tr) - n_comp, len(tr) - 1])
    val, vec = val[::-1], vec[:, ::-1]
    s = np.sqrt(val)
    kte = K[np.ix_(te, tr)].astype(float)
    kte = kte - kte.mean(1)[:, None] - row[None] + row.mean()
    root = np.sqrt(len(tr) - 1)
    return vec * root, kte @ vec / val * root, vec / s, val.sum() / np.trace(kc)


def svm(K, n, random_state=SPLIT, n_comp=N_COMP, X=None):
    """M5 from the inner products of the stacked (baseline, other) epochs. Returns the test
    accuracy, the variance explained, and with X the coefficient map (M7)."""
    tr, te, y = _split(n, random_state)
    a, b, load, var = _pca(K, tr, te, n_comp)
''','''def _centre(K, tr, te):
    """Inner products of train with train and of test with train rows, less the mean of the train rows."""
    ktr = K[np.ix_(tr, tr)].astype(float)
    row = ktr.mean(1)
    kte = K[np.ix_(te, tr)].astype(float)
    return ktr - row[:, None] - row[None] + row.mean(), kte - kte.mean(1)[:, None] - row[None] + row.mean()


def _exact(kc, kte, n_comp):
    """Whitened scores of train and test rows on exact principal components, the components as weights
    of the train rows, and the variance explained."""
    n = len(kc)
    val, vec = linalg.eigh(kc, subset_by_index=[n - n_comp, n - 1])
    val, vec = val[::-1], vec[:, ::-1]
    root = np.sqrt(n - 1)
    return vec * root, kte @ vec / val * root, vec / np.sqrt(val), val.sum() / np.trace(kc)


def _randomized(kc, kte, n_comp, rng):
    """As `_exact`, with the steps of sklearn.utils.extmath.randomized_svd as PCA calls it."""
    n = len(kc)
    q = rng.normal(size=(n, n_comp + 10)).astype(np.float32).astype(float)[:, :n - 1]
    for _ in range(7 if n_comp < 0.1 * n else 4):
        q = linalg.qr(kc @ q, mode="economic", check_finite=False)[0]
    m = kc @ q
    r = linalg.cholesky(q.T @ m, check_finite=False)        # the data times q is orthonormal times r
    w = linalg.solve_triangular(r, q.T, trans=1, check_finite=False).T
    b = w.T @ kc
    val, u = linalg.eigh(b @ b.T, check_finite=False)
    val, u = val[::-1][:n_comp], u[:, ::-1][:, :n_comp]
    load, scale = w @ u, np.sqrt((n - 1) / val)
    return b.T @ u * scale, kte @ load * scale, load - load.mean(0), val.sum() / np.trace(kc)


def svm(K, n, random_state=SPLIT, n_comp=N_COMP, X=None, rng=None):
    """M5 from the inner products of the stacked (baseline, other) epochs. Returns the test
    accuracy, the variance explained, and with X the coefficient map (M7). `rng` is the random state
    of the randomized solver; without it the components are exact."""
    tr, te, y = _split(n, random_state)
    kc, kte = _centre(K, tr, te)
    a, b, load, var = _exact(kc, kte, n_comp) if rng is None else _randomized(kc, kte, n_comp, rng)
''')
# clusters
i=s.index('def _sums(s, limit, q, n):'); j=s.index('# --- one contact ---')
s=s[:i]+'''def _t_at(s, at, q, n):
    v = s.ravel()[at]
    return v / np.sqrt((q[at] - v * v / n) / (n - 1) * n)


def _sums(s, limit, q, n):
    """Clusters of the signed sums s beyond the threshold, each sign apart: labels and summed t."""
    res = []
    for sign in (1, -1):
        mask = sign * s > limit
        at = np.flatnonzero(mask)
        lab, k = ndimage.label(mask)
        res.append((lab, np.bincount(lab.ravel()[at], _t_at(s, at, q, n), k + 1)[1:]))
    return res


def _null(d, flips, limit, q, n, shape, top):
    """The `top` largest of the null values (the largest cluster statistic of each sign flip), exactly,
    and 0 for the rest. The t values of all points beyond the threshold, summed by sign, bound a map's
    largest cluster, so maps are labelled from the highest bound down, until `top` values found are not
    below the next bound."""
    bounds, kept = [], []
    for a in range(0, len(flips), 128):
        for v in flips[a:a + 128] @ d:
            at = np.flatnonzero(np.abs(v) > limit.ravel())
            t = _t_at(v, at, q, n)
            up = t > 0
            bounds.append(max(t[up].sum(), -t[~up].sum()) if at.size else 0.0)
            kept.append((at, t))
    null, order = np.zeros(len(flips)), np.argsort(bounds)[::-1]
    for m, i in enumerate(order):
        if m >= top and np.partition(null[order[:m]], m - top)[m - top] > bounds[i] * (1 + 1e-6):
            break
        at, t = kept[i]
        for sign in (1, -1):
            w = sign * t > 0
            if w.any():
                mask = np.zeros(shape, bool)
                mask.ravel()[at[w]] = True
                lab, _ = ndimage.label(mask)
                null[i] = max(null[i], np.bincount(lab.ravel()[at[w]], sign * t[w]).max())
    return null


def clusters(diff, seeds, n_perm=N_PERM):
    """M8 on trials x 51 x 1000: for each seed, the sign of the significant cluster each point is in,
    or 0. When no cluster's p under the first seed lies between 0.002 and 0.03, another 1023 sign
    flips cannot move one across 0.01 (chance below 1 in 10,000), and the first result is repeated.
    Only p up to 0.03 is needed exactly, so only the highest null values are (`_null`)."""
    n, shape = len(diff), diff.shape[1:]
    d = diff.reshape(n, -1)
    q = np.einsum("ij,ij->j", d, d)
    # |t| > T_THRESH, written for the sum over trials, whose sum of squares a sign flip leaves alone
    limit = np.sqrt(T_THRESH**2 * n * q / (n - 1 + T_THRESH**2)).reshape(shape)
    observed = _sums(d.sum(0).reshape(shape), limit, q, n)
    first = max([np.abs(v).max() for _, v in observed if v.size] or [0])
    top, out = int(0.03 * n_perm) + 2, []
    for s in seeds:
        flips = (np.random.default_rng(s).integers(0, 2, (n_perm - 1, n)) * 2 - 1).astype(np.float32)
        null = np.r_[first, _null(d, flips, limit, q, n, shape, top)]
        sig, close = np.zeros(shape, np.int8), False
        for sign, (lab, stat) in zip((1, -1), observed):
            p = np.array([(null >= abs(v)).mean() for v in stat])
            close |= ((p > 0.002) & (p < 0.03)).any()
            for c in np.where(p <= ALPHA)[0]:
                sig[lab == c + 1] = sign
        out.append(sig)
        if not close and len(out) == 1:
            return out * len(seeds)
    return out


'''+s[j:]
rep('''SPLITS = [SPLIT] + [seed("fig3-accuracy-above-null", k) for k in range(1, 5)]
''','''SEEDS = [seed("fig3-accuracy-above-null", k) for k in range(5)]
SPLITS = [SPLIT] + SEEDS[1:]                 # M5: the paper's split decides, other splits are the seed check


def solver_rng(k, sub, i, kind):
    """Random state of the randomized PCA: the claim's seed k, apart for each contact and comparison."""
    return np.random.RandomState([SEEDS[k], sub, i, ("null", "event", "go").index(kind)])
''')
rep('''            res[kind] = [svm(Km, len(h), rs)[0] for rs in SPLITS]
            continue''','''            res[kind] = [svm(Km, len(h), rs, rng=solver_rng(k, _REC.sub, i, kind))[0] for k, rs in enumerate(SPLITS)]
            continue''')
rep('''        for rs in SPLITS:
            s, v, m = svm(Km, len(h), rs, X=X)''','''        for k, rs in enumerate(SPLITS):
            s, v, m = svm(Km, len(h), rs, X=X, rng=solver_rng(k, _REC.sub, i, kind))''')
rep('''            res[kind + "_variants"] = [svm(Ke, n)[0], svm(Ke, n, n_comp=46)[0], svm(K[np.ix_(t2, t2)], len(t))[0]]
''','''            r0 = lambda: solver_rng(0, _REC.sub, i, kind)
            res[kind + "_variants"] = [svm(Ke, n, rng=r0())[0], svm(Ke, n, n_comp=46, rng=r0())[0],
                                       svm(K[np.ix_(t2, t2)], len(t), rng=r0())[0]]
            # the paper's split with the solver's four other seeds, then with exact components
            res[kind + "_solver"] = [score[0]] + [svm(Km, len(h), rng=solver_rng(k, _REC.sub, i, kind))[0]
                                                  for k in range(1, 5)] + [svm(Km, len(h))[0]]
''')
rep('''        out[kind + "_variants"] = np.array([r[kind + "_variants"] for r in res])
''','''        out[kind + "_variants"] = np.array([r[kind + "_variants"] for r in res])
        out[kind + "_solver"] = np.array([r[kind + "_solver"] for r in res])
''')
i=s.index('def _components(job):'); j=s.index('def component_draws():')
s=s[:i]+'''def _components(job):
    """Median validation accuracy for numbers of components from 1 to two below the rows in a fold, in
    steps of `step`, by unshuffled 5-fold cross-validation within the training rows (the code's search).
    With `rng` the components come from the randomized solver (M5), afresh for every number as in the
    code; without it they are exact."""
    i, trials, step, rng = job
    sp = spectrograms(_REC, i, trials, ("baseline", "event"))
    n = len(trials)
    flat = np.concatenate([sp[k].reshape(n, -1) for k in ("baseline", "event")])
    K = flat @ flat.T
    del sp, flat
    tr, _, y = _split(n, SPLIT)
    folds = np.array_split(np.arange(len(tr)), 5)
    size = len(tr) - max(len(f) for f in folds)
    numbers, acc = np.arange(1, size - 1, step), []
    for f in folds:
        fit = np.setdiff1d(np.arange(len(tr)), f)
        kc, kte = _centre(K, tr[fit], tr[f])
        yf, yv, one = y[tr[fit]], y[tr[f]], []
        if rng is None:
            full = _exact(kc, kte, len(fit) - 1)
        for c in numbers:
            a, b = (full[0][:, :c], full[1][:, :c]) if rng is None else _randomized(kc, kte, c, rng)[:2]
            one.append(SVC(kernel="precomputed").fit(a @ a.T, yf).score(b @ a.T, yv))
        acc.append(one)
    return _REC.names[i], numbers, np.median(acc, axis=0)


def run_components(rec, jobs, procs=4):
    """`_components` for jobs of (channel row, trials, step, random state or None)."""
    global _REC
    _REC = rec
    with mp.get_context("fork").Pool(procs) as pool:
        out = list(pool.imap(_components, jobs, chunksize=1))
    _REC = None
    return out


def combine(curves, step=1):
    """The code's summary of the search, from {contact: (numbers, scores)}: scores less the contact's
    median, the median over contacts, and a Gaussian of SD 5 components. Returns numbers, raw, smoothed."""
    at = {}
    for c, v in curves.values():
        for k, x in zip(c, np.asarray(v) - np.median(v)):
            at.setdefault(int(k), []).append(x)
    k = np.array(sorted(at))
    raw = np.array([np.median(at[c]) for c in k])
    return k, raw, ndimage.gaussian_filter1d(raw, 5 / step)


'''+s[j:]
# positions
rep('''NOT_GRAY = (''','''def info_positions(sub: int) -> pd.DataFrame:
    """Contact positions (m, scanner RAS) as the code takes them: from info.fif, head coordinates, by the
    head-to-MRI transform of mne.coreg.estimate_head_mri_t, which rests on the Talairach transform."""
    from mne._fiff.meas_info import read_meas_info
    from mne._fiff.open import fiff_open
    from mne.io import read_fiducials
    from mne.transforms import get_ras_to_neuromag_trans
    fs = f"derivatives/freesurfer-7.3.2/sub-{sub}/mri/"
    f, tree, _ = fiff_open(io.BytesIO(read(
        f"derivatives/mne-ieeg/sub-{sub}/ieeg/sub-{sub}_task-{TASK}_info.fif")), preload=True)
    info = read_meas_info(f, tree)[0]
    lines = read(fs + "transforms/talairach.xfm").decode().split("Linear_Transform =")[1].replace(";", "").split()
    tal = np.vstack([np.array(lines[:12], float).reshape(3, 4), [0, 0, 0, 1]])       # scanner RAS to MNI, mm
    head = MGHImage.from_bytes(gzip.decompress(read(fs + "aparc+aseg.mgz"))).header
    to_scanner = head.get_vox2ras() @ np.linalg.inv(head.get_vox2ras_tkr())          # surface RAS to scanner RAS
    fid, _ = read_fiducials(os.path.join(os.path.dirname(mne.__file__), "data", "fsaverage", "fsaverage-fiducials.fif"))
    mni = {int(p["ident"]): p["r"] * 1000 for p in fid}                              # 1 LPA, 2 nasion, 3 RPA
    surf = {k: (np.linalg.inv(tal @ to_scanner) @ np.r_[v, 1])[:3] for k, v in mni.items()}
    inv = np.linalg.inv(get_ras_to_neuromag_trans(surf[2] / 1000, surf[1] / 1000, surf[3] / 1000))
    pos = np.array([c["loc"][:3] for c in info["chs"]])
    surface = pos @ inv[:3, :3].T + inv[:3, 3]
    scanner = (surface * 1000) @ to_scanner[:3, :3].T + to_scanner[:3, 3]
    return pd.DataFrame(scanner / 1000, [clean(c) for c in info["ch_names"]], ["x", "y", "z"])


NOT_GRAY = (''')
open(p,'w').write(s)
E
cp entries/rockhill-2023/seeg.py $TMPDIR/seeg_old.py
python3 $TMPDIR/edit.py
cat > $TMPDIR/t1.py <<'E'
import sys,time; sys.path.insert(0,'entries/rockhill-2023'); sys.path.insert(0,sys.argv[1])
import numpy as np, seeg, seeg_old
from seeg import *
m=[]
for s in SUBJECTS:
    c=channels(s); c=c[c.located&c.x.notna()].set_index("key")[["x","y","z"]]; q=info_positions(s).loc[c.index]
    d=1000*np.linalg.norm(c.to_numpy()-q.to_numpy(),axis=1); print(s,len(d),d.max().round(4),np.median(d).round(4))
rec=Recording(11); keep,trials,hit,late=used_trials(rec)
def one(i):
    sp=spectrograms(rec,i,trials[hit],("baseline","event")); d=sp["event"]-sp["baseline"]; S=[[1,i],[2,i],[3,i]]
    t=time.time(); a=clusters(d,S); t1=time.time(); b=seeg_old.clusters(d,S); return i,round(t1-t,2),round(time.time()-t1,2),all((x==y).all() for x,y in zip(a,b)),(a[0]!=0).mean()
with mp.get_context("fork").Pool(4) as p:
    for r in p.imap(one,range(0,120,6)): print(r)
E
executed/rockhill-2023/.venv/bin/python $TMPDIR/t1.py $TMPDIR
```

```
1 119 0.0 0.0
2 121 0.0 0.0
5 123 0.0 0.0
6 124 0.0 0.0
9 124 0.0 0.0
10 123 0.0 0.0
11 125 0.0 0.0
12 119 0.0 0.0
(0, 1.24, 2.06, True, np.float64(0.0))
(6, 3.26, 5.54, True, np.float64(0.0))
(12, 3.04, 6.32, True, np.float64(0.03652941176470588))
(18, 1.08, 2.39, True, np.float64(0.0))
(24, 2.98, 5.79, True, np.float64(0.0))
(30, 0.83, 2.29, True, np.float64(0.0))
(36, 0.81, 1.68, True, np.float64(0.06498039215686274))
(42, 0.87, 2.46, True, np.float64(0.0))
(48, 1.07, 2.0, True, np.float64(0.06674509803921569))
(54, 3.0, 6.11, True, np.float64(0.02643137254901961))
(60, 1.06, 2.26, True, np.float64(0.03215686274509804))
(66, 3.12, 5.71, True, np.float64(0.0))
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t2.py <<'E'
import sys,time; sys.path.insert(0,'entries/rockhill-2023')
import numpy as np, seeg
from seeg import *
S=int(sys.argv[1]); rec=Recording(S); keep,trials,hit,late=used_trials(rec); seeg._REC=rec; h=trials[hit]
def one(j):
    t=time.time(); r=seeg._components(j); return j[0],j[2],j[3] is None,round(time.time()-t,1),len(r[1])
js=[(9,h,7,np.random.RandomState(1)),(50,h,7,np.random.RandomState(1)),(9,h,7,None),(50,h,7,None)]
with mp.get_context("fork").Pool(4) as p:
    for r in p.imap(one,js): print(S,2*len(h),r)
E
for s in 1 6 10; do executed/rockhill-2023/.venv/bin/python $TMPDIR/t2.py $s; done; date -u
```

```
1 396 (9, 7, False, 36.3, 36)
1 396 (50, 7, False, 36.0, 36)
1 396 (9, 7, True, 20.2, 36)
1 396 (50, 7, True, 17.8, 36)
6 588 (9, 7, False, 99.4, 54)
6 588 (50, 7, False, 93.3, 54)
6 588 (9, 7, True, 78.3, 54)
6 588 (50, 7, True, 53.8, 54)
10 532 (9, 7, False, 88.1, 49)
10 532 (50, 7, False, 84.0, 49)
10 532 (9, 7, True, 66.4, 49)
10 532 (50, 7, True, 55.5, 49)
Sat Jan  2 00:47:32 UTC 2027
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ipm.py <<'E'
import sys,time; sys.path.insert(0,'entries/rockhill-2023')
import numpy as np, seeg
from seeg import *
from scipy.linalg import lapack
def svc_dual(k, ys, tol=1e-6):
    n=len(ys); pos=ys>0; half=.5*min(pos.sum(),n-pos.sum())
    Q=k*ys[:,None]*ys; x=np.where(pos,half/pos.sum(),half/(n-pos.sum())); s=1-x; b=0.; g=Q@x-1
    z=np.maximum(g,0)+.5; w=z-g
    for it in range(60):
        g=Q@x-1; rd=g+b*ys-z+w; mu=(x@z+s@w)/(2*n)
        if mu<tol and np.abs(rd).max()<1e-6: return x*ys,b,it
        M=Q.copy(); M.flat[::n+1]+=z/x+w/s
        c,info=lapack.dpotrf(M,lower=1,overwrite_a=1)
        if info: return None
        v=lapack.dpotrs(c,ys,lower=1)[0]; yv=ys@v; rp=ys@x
        def step(rx,rs):     # targets of x*z and s*w
            r=-rd+rx/x-rs/s
            u=lapack.dpotrs(c,r,lower=1)[0]; db=(ys@u+rp)/yv; dx=u-db*v
            return dx,db,(rx-z*dx)/x,(rs+w*dx)/s
        dx,db,dz,dw=step(-x*z,-s*w)
        def big(f=1.):
            a=1/f
            for p,d in ((x,dx),(s,-dx)):
                m=d<0
                if m.any(): a=min(a,(-p[m]/d[m]).min())
            e=1/f
            for p,d in ((z,dz),(w,dw)):
                m=d<0
                if m.any(): e=min(e,(-p[m]/d[m]).min())
            return min(1,f*min(a,e))
        a=big(); m2=((x+a*dx)@(z+a*dz)+(s-a*dx)@(w+a*dw))/(2*n); t=mu*(m2/mu)**3
        dx,db,dz,dw=step(t-x*z-dx*dz,t-s*w+dx*dw)
        a=big(.995); x=x+a*dx; s=s-a*dx; b+=a*db; z=z+a*dz; w=w+a*dw
    return None
if __name__=="__main__":
    K=np.load(sys.argv[1]+'/K5.npy'); n=len(K)//2
    tr,te,y=seeg._split(n,99); f=np.arange(len(tr))[:len(tr)//5]; fit=np.arange(len(tr))[len(tr)//5:]
    kc,kte=seeg._centre(K,tr[fit],tr[f]); a,b,_,_=seeg._exact(kc,kte,len(fit)-1); Y=y[tr[fit]]; ys=2.*Y-1
    for k in (1,2,5,10,30,50,80,120,160,200,250,300,344):
        kk=a[:,:k]@a[:,:k].T; kt=b[:,:k]@a[:,:k].T
        t=time.perf_counter(); r=svc_dual(kk,ys); t1=time.perf_counter(); c=SVC(kernel="precomputed").fit(kk,Y); t2=time.perf_counter()
        if r is None: print(k,'FAIL'); continue
        d=kt@r[0]+r[1]; d2=c.decision_function(kt)
        al=np.zeros(len(Y)); al[c.support_]=c.dual_coef_[0]; obj=lambda q:.5*q@kk@q-np.abs(q).sum()
        print(k,r[2],round(1e3*(t1-t),1),round(1e3*(t2-t1),1),'maxdiff',np.abs(d-d2).max().round(4),'signs',((d>0)!=(d2>0)).sum(),'obj',obj(r[0])-obj(al))
E
executed/rockhill-2023/.venv/bin/python $TMPDIR/ipm.py $TMPDIR
```

```
1 13 18.7 2.9 maxdiff 0.0 signs 0 obj 4.978447122994112e-06
2 15 20.3 2.3 maxdiff 0.0012 signs 0 obj 1.0952176296541438e-05
5 14 19.7 2.7 maxdiff 0.0017 signs 0 obj 0.00024282648752205205
10 14 19.1 3.0 maxdiff 0.001 signs 0 obj 7.883367572958377e-06
30 16 22.5 14.2 maxdiff 0.012 signs 0 obj 2.2715805698680924e-05
50 13 18.1 37.0 maxdiff 0.0084 signs 0 obj -3.923287417251231e-05
80 16 23.0 94.8 maxdiff 0.0262 signs 0 obj -4.671301894632052e-06
120 13 18.6 98.4 maxdiff 0.0204 signs 0 obj 5.013939320974714e-05
160 12 16.4 106.5 maxdiff 0.0222 signs 0 obj 1.6083180781834017e-05
200 10 14.9 130.4 maxdiff 0.0106 signs 0 obj 0.00014586182052767072
250 9 13.8 19.9 maxdiff 0.0276 signs 0 obj 5.897812656563417e-05
300 10 13.8 9.6 maxdiff 0.0232 signs 0 obj 2.72201521456239e-05
344 9 13.7 4.5 maxdiff 0.0178 signs 1 obj 3.446857692823713e-05
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
p='entries/rockhill-2023/seeg.py'; s=open(p).read()
i=s.index('def _components(job):'); j=s.index('def run_components(')
s=s[:i]+'''def _leading(val, vec, kte, n_comp, rng):
    """`_randomized` from the eigenvectors of the train rows' inner products, in whose basis the power
    iterations are multiplications. The start is normal in any orthonormal basis. Scores only."""
    n = len(val)
    size = min(n_comp + 10, n - 1)
    if size == n - 1:                    # the start spans everything, so the components are exact
        return vec[:, :n_comp] * np.sqrt(n - 1), kte @ vec[:, :n_comp] / val[:n_comp] * np.sqrt(n - 1)
    q, turns = rng.normal(size=(n, size)), 7 if n_comp < 0.1 * n else 4
    while turns:
        q = linalg.qr(val[:, None] ** min(turns, 2) * q, mode="economic", overwrite_a=True, check_finite=False)[0]
        turns -= min(turns, 2)
    r = linalg.cholesky(q.T @ (val[:, None] * q), check_finite=False)
    w = linalg.solve_triangular(r, q.T, trans=1, check_finite=False).T
    b = val[:, None] * w
    lam, u = linalg.eigh(b.T @ b, check_finite=False)
    lam, u = lam[::-1][:n_comp], u[:, ::-1][:, :n_comp]
    scale = np.sqrt((n - 1) / lam)
    return vec @ (b @ u * scale), kte @ (vec @ (w @ u * scale))


def svc_dual(k, ys, tol=1e-6):
    """The problem of SVC(kernel="precomputed", C=1) solved by a primal-dual interior-point method
    (Mehrotra's predictor and corrector), whose time does not grow where SVC's iterations do. Returns
    the signed multipliers, the intercept and True, or None when it does not converge."""
    n, pos = len(ys), ys > 0
    q = k * ys[:, None] * ys
    x = np.where(pos, 0.5 * min(pos.sum(), n - pos.sum()) / max(pos.sum(), 1), 0.5 * min(pos.sum(), n - pos.sum()) / max(n - pos.sum(), 1))
    s, b, g = 1 - x, 0.0, q @ x - 1
    z = np.maximum(g, 0) + 0.5
    w = z - g
    for _ in range(60):
        rd = q @ x - 1 + b * ys - z + w
        mu = (x @ z + s @ w) / (2 * n)
        if mu < tol and np.abs(rd).max() < 1e-6:
            return x * ys, b
        m = q.copy()
        m.flat[::n + 1] += z / x + w / s
        c, info = linalg.lapack.dpotrf(m, lower=1, overwrite_a=1)
        if info:
            return None
        v = linalg.lapack.dpotrs(c, ys, lower=1)[0]

        def direction(rx, rs):
            u = linalg.lapack.dpotrs(c, rx / x - rs / s - rd, lower=1)[0]
            db = (ys @ u + ys @ x) / (ys @ v)
            dx = u - db * v
            return dx, db, (rx - z * dx) / x, (rs + w * dx) / s

        def longest(dx, dz, dw):
            return min([1 / 0.995] + [(-p[d < 0] / d[d < 0]).min() for p, d in
                                      ((x, dx), (s, -dx), (z, dz), (w, dw)) if (d < 0).any()])
        dx, db, dz, dw = direction(-x * z, -s * w)
        a = min(1, longest(dx, dz, dw))
        t = ((x + a * dx) @ (z + a * dz) + (s - a * dx) @ (w + a * dw)) ** 3 / (2 * n) ** 3 / mu ** 2
        dx, db, dz, dw = direction(t - x * z - dx * dz, t - s * w + dx * dw)
        a = 0.995 * longest(dx, dz, dw)
        x, s, b, z, w = x + a * dx, s - a * dx, b + a * db, z + a * dz, w + a * dw
    return None


def _components(job):
    """Median validation accuracy for numbers of components from 1 to two below the rows in a fold, in
    steps of `step`, by unshuffled 5-fold cross-validation within the training rows (the code's search).
    With `rng` the components come from the randomized solver (M5), afresh for every number as in the
    code; without it they are exact. Above 20 components the SVM is solved by `svc_dual`; every 20th
    of those fits is repeated with SVC, and the last results count predictions compared and differing."""
    i, trials, step, rng = job
    sp = spectrograms(_REC, i, trials, ("baseline", "event"))
    n = len(trials)
    flat = np.concatenate([sp[k].reshape(n, -1) for k in ("baseline", "event")])
    K = flat @ flat.T
    del sp, flat
    tr, _, y = _split(n, SPLIT)
    folds = np.array_split(np.arange(len(tr)), 5)
    size = len(tr) - max(len(f) for f in folds)
    numbers, acc, compared, differing = np.arange(1, size - 1, step), [], 0, 0
    for f in folds:
        fit = np.setdiff1d(np.arange(len(tr)), f)
        kc, kte = _centre(K, tr[fit], tr[f])
        val, vec = linalg.eigh(kc)
        val, vec = np.maximum(val[::-1], 0), vec[:, ::-1]
        yf, yv, one = y[tr[fit]], y[tr[f]], []
        whole = vec * np.sqrt(len(fit) - 1), kte @ vec[:, :-1] / val[:-1] * np.sqrt(len(fit) - 1)
        for j, c in enumerate(numbers):
            a, b = (whole[0][:, :c], whole[1][:, :c]) if rng is None else _leading(val, vec, kte, c, rng)
            k = a @ a.T
            dual = svc_dual(k, 2.0 * yf - 1) if c > 20 else None
            if dual is not None:
                guess = b @ (a.T @ dual[0]) + dual[1] > 0
            if dual is None or j % 20 == 10:
                check = SVC(kernel="precomputed").fit(k, yf).predict(b @ a.T) == 1
                if dual is None:
                    guess = check
                else:
                    compared, differing = compared + len(yv), differing + int((guess != check).sum())
            one.append((guess == yv).mean())
        acc.append(one)
    return _REC.names[i], numbers, np.median(acc, axis=0), compared, differing


'''+s[j:]
open(p,'w').write(s)
E
python3 $TMPDIR/edit2.py
cat > $TMPDIR/t3.py <<'E'
import sys,time; sys.path.insert(0,'entries/rockhill-2023')
import numpy as np, seeg
from seeg import *
S=6; rec=Recording(S); keep,trials,hit,late=used_trials(rec); seeg._REC=rec; h=trials[hit]
def one(j):
    t=time.time(); r=seeg._components(j); return j[0],j[3] is None,round(time.time()-t,1),len(r[1]),r[3:],r[2][::10]
js=[(9,h,7,np.random.RandomState(1)),(50,h,7,np.random.RandomState(1)),(9,h,7,None),(50,h,7,None)]
with mp.get_context("fork").Pool(4) as p:
    for r in p.imap(one,js): print(*r)
E
executed/rockhill-2023/.venv/bin/python $TMPDIR/t3.py; date -u
```

```
9 False 58.3 54 (1410, 2) [0.4893617  0.4893617  0.53191489 0.55319149 0.5212766  0.5212766 ]
50 False 57.1 54 (1410, 0) [0.4893617  0.67021277 0.65957447 0.61702128 0.65957447 0.69148936]
9 True 32.7 54 (1410, 3) [0.4893617  0.53191489 0.54255319 0.4893617  0.5212766  0.4893617 ]
50 True 31.2 54 (1410, 1) [0.4893617  0.70212766 0.68085106 0.62765957 0.63829787 0.69148936]
Sat Jan  2 00:49:39 UTC 2027
```

**Agent**

My timing script imported numpy before the helper, so each of the four processes ran four threads. Re-timing with that fixed.

**Agent calls Bash**

```bash
sed -i 's/^import numpy as np, seeg/import seeg, numpy as np/' $TMPDIR/t3.py; sed -i 's/^import numpy as np, seeg/import seeg, numpy as np/' $TMPDIR/t2.py; time executed/rockhill-2023/.venv/bin/python $TMPDIR/t3.py; cat > $TMPDIR/t4.py <<'E'
import sys; sys.path.insert(0,'entries/rockhill-2023')
import seeg, numpy as np
from seeg import *
from sklearn.decomposition import PCA
# subspace randomized vs leading: compare distribution of captured variance and of accuracy, and svm(rng) against sklearn
K=np.load(sys.argv[1]+'/K5.npy'); n=len(K)//2; tr,te,y=seeg._split(n,99); kc,kte=seeg._centre(K,tr,te)
val,vec=linalg.eigh(kc); val=np.maximum(val[::-1],0); vec=vec[:,::-1]
for c in (10,50,150,300):
    A=[seeg._randomized(kc,kte,c,np.random.RandomState(r)) for r in range(6)]; B=[seeg._leading(val,vec,kte,c,np.random.RandomState(r)) for r in range(6)]
    cap=lambda a:np.einsum('ij,ij->',a,kc@a)/(len(tr)-1)/np.trace(kc)
    ex=val[:c].sum()/val.sum()
    print(c,'captured exact',ex.round(5),[cap(a[0]).round(5) for a in A[:3]],[cap(b[0]).round(5) for b in B[:3]],'orthonormal',np.abs(B[0][0].T@B[0][0]/(len(tr)-1)-np.eye(c)).max())
    print('  test-score check', np.abs(B[0][1]-kte@np.linalg.pinv(kc)@B[0][0]).max())
E
executed/rockhill-2023/.venv/bin/python $TMPDIR/t4.py $TMPDIR
```

```
9 False 15.1 54 (1410, 0) [0.4893617  0.4787234  0.53191489 0.5212766  0.5212766  0.53191489]
50 False 14.9 54 (1410, 2) [0.4893617  0.67021277 0.68085106 0.62765957 0.63829787 0.69148936]
9 True 10.2 54 (1410, 3) [0.4893617  0.53191489 0.54255319 0.4893617  0.5212766  0.4893617 ]
50 True 10.0 54 (1410, 2) [0.4893617  0.70212766 0.68085106 0.62765957 0.63829787 0.69148936]

real	0m24.244s
user	0m56.353s
sys	0m4.597s
10 captured exact 0.6576 [np.float64(0.6576), np.float64(0.6576), np.float64(0.6576)] [np.float64(0.6576), np.float64(0.6576), np.float64(0.6576)] orthonormal 1.0707598767428889e-14
  test-score check 1.177724584522366e-12
50 captured exact 0.88199 [np.float64(0.88184), np.float64(0.88181), np.float64(0.8818)] [np.float64(0.88172), np.float64(0.88162), np.float64(0.88182)] orthonormal 6.222606858762176e-14
  test-score check 2.8990143619012088e-12
150 captured exact 0.96729 [np.float64(0.96709), np.float64(0.96704), np.float64(0.96708)] [np.float64(0.96707), np.float64(0.96708), np.float64(0.96707)] orthonormal 1.0717000888171073e-13
  test-score check 1.318589681886806e-11
300 captured exact 0.99478 [np.float64(0.99473), np.float64(0.99472), np.float64(0.99471)] [np.float64(0.99473), np.float64(0.99473), np.float64(0.99472)] orthonormal 2.4780487020452415e-13
  test-score check 5.661604518536478e-11
```

**Agent calls Bash**

```bash
curl -sSf https://raw.githubusercontent.com/alexrockhill/EMU_analysis/588177d184948ffc2b6d454b3c2ce6986b6f64f1/-1_convert_to_bids.py | grep -n "RT\|153\|correct\|nan" | head -40; sed -n 1,60p questions/rockhill-2024.yaml; cat questions/README.md | head -60; python3 - <<'E'
import json
d=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else None
import glob; print(glob.glob('schemas/*'))
if d: print(json.dumps(d['properties']['verifications'],indent=1)[:5000])
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/t5.py <<'E'
import sys; sys.path.insert(0,'entries/rockhill-2023')
import seeg, numpy as np, time
from seeg import *
def csp2(C, y, folds):
    auc, acc = [], []
    for tr, te in folds:
        c0, c1 = C[tr[y[tr] == 0]].mean(0, dtype=float), C[tr[y[tr] == 1]].mean(0, dtype=float)
        size, basis = linalg.eigh(c0 + c1, driver="evd", check_finite=False)
        white = basis[:, 1:] / np.sqrt(size[1:])
        val, vec = linalg.eigh(white.T @ c0 @ white, driver="evd", check_finite=False)
        order = np.argsort(np.abs(val - 0.5))[::-1][:4]
        W = (white @ vec[:, order]).astype(np.float32)
        power = np.log(((C @ W) * W).sum(1))
        lda = LinearDiscriminantAnalysis().fit(power[tr], y[tr])
        d = lda.decision_function(power[te])
        auc.append(seeg._auc(y[te], d)), acc.append(((d > 0) == y[te]).mean())
    return auc, acc
rec=Recording(5); keep,trials,hit,late=used_trials(rec); csp_setup(rec,trials[hit]); 
t=time.time(); C=seeg._csp_moments(12); print('moments',time.time()-t); n=C.shape[1]//2; y=np.repeat([0,1],n)
m=0; T=[0,0]
for w in range(10):
    for s in range(3):
        f=list(StratifiedKFold(5,shuffle=True,random_state=s).split(y,y))
        t=time.time(); a=csp_scores(C[w],y,f); T[0]+=time.time()-t; t=time.time(); b=csp2(C[w],y,f); T[1]+=time.time()-t
        m=max(m,np.abs(np.array(a)-np.array(b)).max())
print(T,'max diff',m)
t=time.time(); clockk=None
E
executed/rockhill-2023/.venv/bin/python $TMPDIR/t5.py; date -u
```

```
moments 1.2709012031555176
[2.72611927986145, 1.945486307144165] max diff 0
Sat Jan  2 00:51:05 UTC 2027
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit3.py <<'E'
import json,re,uuid
p='entries/rockhill-2023/seeg.py'; s=open(p).read()
a='''        _, basis = linalg.eigh((c0 + c1) / 2, subset_by_index=[1, len(c0) - 1])   # drop the reference direction
        r0, r1 = basis.T @ c0 @ basis, basis.T @ c1 @ basis
        val, vec = linalg.eigh(r0, r0 + r1)
        order = np.argsort(np.abs(val - 0.5))[::-1][:4]
        W = (basis @ vec[:, order]).astype(np.float32)
        power = np.log(np.einsum("eik,ik->ek", C @ W, W))
'''
b='''        size, basis = linalg.eigh(c0 + c1, driver="evd", check_finite=False)
        white = basis[:, 1:] / np.sqrt(size[1:])                                 # drop the reference direction
        val, vec = linalg.eigh(white.T @ c0 @ white, driver="evd", check_finite=False)
        order = np.argsort(np.abs(val - 0.5))[::-1][:4]
        W = (white @ vec[:, order]).astype(np.float32)
        power = np.log(((C @ W) * W).sum(1))
'''
assert s.count(a)==1; s=s.replace(a,b)
s=s.replace("if dual is None or j % 20 == 10:","if dual is None or j % 40 == 30:").replace("every 20th\n    of those fits is repeated with SVC","about\n    every 40th fit is repeated with SVC")
open(p,'w').write(s)

P='entries/rockhill-2023/reproduce_rockhill_2023.ipynb'; nb=json.load(open(P)); C=nb['cells']
def get(tag=None,start=None):
    r=[c for c in C if (tag and tag in c['metadata'].get('tags',[])) or (start and ''.join(c['source']).startswith(start))]
    assert len(r)==1,(tag,start,len(r)); return r[0]
def sub(c,a,b):
    t=''.join(c['source']); assert t.count(a)==1,(t.count(a),a[:90]); c['source']=t.replace(a,b).splitlines(True)
def cell(kind,text,tags=()):
    c={'cell_type':kind,'id':uuid.uuid5(uuid.NAMESPACE_URL,text[:200]).hex[:8],'metadata':({'tags':list(tags)} if tags else {}),'source':text.splitlines(True)}
    if kind=='code': c.update(execution_count=None,outputs=[])
    return c
h=C[0]
sub(h,"The four other splits use the seeds of fig3-accuracy-above-null plus 1000 to 4000,","The principal components come from the randomized solver M5 names, which the paper's code leaves unseeded; here its random state is the seed of fig3-accuracy-above-null. Seeds 1 to 4 change the split and the solver's state together, to that seed plus 1000 to 4000. The paper's split is also run with the solver's four other seeds and with exact components (fig3-significant-contacts). The cluster test and CSP have seeds of their own,")
sub(h," the sign flips of the cluster test the seeds of"," the sign flips of the cluster test those of")
sub(h,"and the CSP folds the seeds of","and the CSP folds those of")
t=''.join(h['source']); i=t.index("This is the main notebook, with 33"); j=t.index("| Claim | Notebook")
h['source']=(t[:i]+"This is the main notebook, with 33 of the 35 claims. Two claims are in notebooks of their own because they take long to compute, the bipolar reference in `bipolar_reference.ipynb` and the number of principal components in `component_search.ipynb`.\n\n"+t[j:]).splitlines(True)
sub(h,"| pca-optimal-components | none | no, blocked (too large) |","| pca-optimal-components | `component_search.ipynb` | yes |")
c=get('compute'); sub(c,"SVM for every contact (five splits), cluster tests, CSP. About 35 minutes.","SVM for every contact (five splits, and five solver seeds on the paper's split), cluster tests, CSP. About 45 minutes.")
c=[c for c in C if ''.join(c['source']).startswith('names = np.concatenate')][0]
sub(c,'''EXPL = np''','''SOLV = {k: np.concatenate([R[s][k + "_solver"] for s in SUBJECTS]) for k in ("event", "null")}   # the paper's split: solver seeds 0 to 4, exact
EXPL = np''')
c=get('sanity-libraries'); t=''.join(c['source'])
i=t.index("mine = svm(flat @ flat.T"); j=t.index("d = sp[\"event\"] - sp[\"baseline\"]")
c['source']=(t[:i]+'''K = flat @ flat.T
for k in range(5):
    mine = svm(K, len(good), X=X, rng=np.random.RandomState([seeg.SEEDS[k], 1]))
    p = PCA(50, svd_solver="randomized", whiten=True, random_state=np.random.RandomState([seeg.SEEDS[k], 1])).fit(flat[tr])
    c = SVC(kernel="linear").fit(p.transform(flat[tr]), y[tr])
    print(f"LPM 1, randomized PCA, solver seed {k}: accuracy here {mine[0]:.4f}, scikit-learn {c.score(p.transform(flat[te]), y[te]):.4f}; variance {mine[1]:.4f} and {p.explained_variance_ratio_.sum():.4f}; correlation of the coefficient maps {np.corrcoef(c.coef_[0] @ p.components_, mine[2])[0, 1]:.6f}")
mine = svm(K, len(good)); print(f"LPM 1, exact components: accuracy {mine[0]:.4f}, variance {mine[1]:.4f}")
'''+t[j:]).splitlines(True)
k=C.index(c)
C.insert(k+1,cell('code','''# Positions used here (ACPC electrode tables) against those the paper's code uses (info.fif, moved by the head-to-MRI transform)
far = []
for s in SUBJECTS:
    c = CH[s][CH[s].located & CH[s].x.notna()].set_index("key")[["x", "y", "z"]]
    far.append(1000 * np.linalg.norm(c - info_positions(s).loc[c.index], axis=1))
    print(f"Subject {s}: {len(c)} contacts, largest distance between the two positions {far[-1].max():.4f} mm")
''',['sanity-positions']))
c=get('claim:fig3-significant-contacts')
sub(c,'''print("  authors' stored accuracies:"''','''print("paper's split, solver seeds 0 to 4, then exact components:")
solver = [[share(SOLV["event"][SETS[st], j], SOLV["null"][SETS[st], j]) for st in "ab"] for j in range(6)]
for j, v in enumerate(solver): print(f"  {f'solver seed {j}' if j < 5 else 'exact':14s} {outcome(any(abs(x[0] - 41.5) <= 4.15 for x in v), any(x[4] < .01 for x in v)):22s} {fmt(v)}")
for k in ("event", "null"): print(f"  {k}: mean absolute difference between solver seeds {np.mean([np.abs(SOLV[k][:, a] - SOLV[k][:, b]).mean() for a in range(5) for b in range(a)]):.4f}, between splits {np.mean([np.abs(ACC[k][:, a] - ACC[k][:, b]).mean() for a in range(5) for b in range(a)]):.4f}")
print("  authors' stored accuracies:"''')
sub(c,'''lab_.append("stored (a)")''','''for j in range(1, 6): lab_.append(f"solver seed {j} (a)" if j < 5 else "exact PCA (a)"); val.append(solver[j][0][0])
lab_.append("stored (a)")''')
sub(c,"[ORANGE] * 4, s=40)","[ORANGE] * 3 + [GREEN] * 5 + [ORANGE], s=40)")
sub(c,"figsize=(8, 3.2)","figsize=(10, 3.4)")
sub(c,"(blue decides)","(blue decides; gray: other splits; green: other solver runs on the paper's split; orange: other trials)")
c=[c for c in C if ''.join(c['source']).startswith('def who(k, feature')][0]; k=C.index(c)
C.insert(k+1,cell('code','''# How far can the choice between several labels matter? The code keeps, of the gray matter labels within 2 mm, the one nearest on a
# template brain that is not in the dataset. Counts under any choice lie between the contacts whose every candidate label is in the
# group (fewest) and those with one candidate in it (most). Significant contacts.
cand = [[area(q) for q in l if is_gray(q)] for l in T.code_all]
many = np.array([len(set(l)) > 1 for l in cand])
print(f"contacts with more than one gray matter label within 2 mm: {(many & SETS['a']).sum()} of 925; of the significant ones {(many & sig()).sum()} of {sig().sum()}")
def reach(m, areas): v = [(all(q in areas for q in l), any(q in areas for q in l)) for l, x in zip(cand, m) if x and l]; return sum(a for a, _ in v), int((m & in_(areas)).sum()), sum(b for _, b in v)
ROWS_ = {("pre beta", -1): {"sensorimotor": ["precentral", "postcentral"], "inferior frontal": IFG, "superior frontal label": ["superiorfrontal"], "superior and middle frontal": ["superiorfrontal", "rostralmiddlefrontal", "caudalmiddlefrontal"], "frontal": LOBES["a"]["frontal"], "temporal": LOBES["a"]["temporal"]},
         ("post gamma", 1): {l: LOBES["a"][l] for l in ("frontal", "temporal")}, ("pre alpha", 0): {"prefrontal": LOBES["a"]["frontal"], "sensorimotor": LOBES["a"]["sensorimotor"], "middle temporal": ["middletemporal"], "subcortical": SUBCORTICAL, "parietal": LOBES["a"]["parietal"]},
         **{("ERP", s_): {"frontal": LOBES["a"]["frontal"], "parietal": LOBES["a"]["parietal"], "superior temporal": ["superiortemporal"]} for s_ in (1, -1)}}
for (f_, s_), g_ in ROWS_.items():
    m = who(0, f_, s_, "a") if s_ else who(0, f_, 1, "a") | who(0, f_, -1, "a")
    print(f"{f_} {'+' if s_ > 0 else '-' if s_ else 'either'}: fewest / used here / most:", {n: reach(m, a) for n, a in g_.items()}, "of", int((m & np.array([len(l) > 0 for l in cand])).sum()))
''',['sanity-label-choice']))
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')

B='entries/rockhill-2023/bipolar_reference.ipynb'; nb=json.load(open(B)); C=nb['cells']
sub(C[0],"The splits of trials are the same as there, the paper's own first.","The splits of trials and the random states of the PCA solver are the same as there, the paper's own split first.")
json.dump(nb,open(B,'w'),indent=1,ensure_ascii=False); open(B,'a').write('\n')
head=''.join(C[0]['source']); paper=head[head.index('Paper.'):head.index('Numbers such as')]
meta=nb['metadata']
N=[cell('markdown','''# Rockhill et al. (2023), the number of principal components

'''+paper+'''Numbers such as M5 are the methods listed in the opening comment of the claims file. This notebook repeats the search by which the paper chose 50 principal components. Five contacts per patient are drawn, and for every number of components the PCA and the SVM are fitted in five folds within the 80% training trials.

The contacts drawn with the claim's seed decide, with every number of components. Draws under four more seeds show how much the contacts matter, with every third number to keep the run short. The authors' own search is stored in the dataset (`derivatives/analysis_data/n_components_dist.npz`). It is read for comparison only and decides nothing.

| Claim | Tested |
|---|---|
| pca-optimal-components | yes |

The other claims are in `reproduce_rockhill_2023.ipynb`, which also checks the data against its description and has the summary of the whole attempt.
'''),
cell('code','''import seeg                   # first, as it sets one linear-algebra thread per process before numpy loads
from seeg import *
import matplotlib.pyplot as plt

CLAIM, STEP = "pca-optimal-components", 3
BLUE, ORANGE, GRAY, GREEN = "#2166ac", "#d9822b", "#8c8c8c", "#1b7837"
plt.rcParams.update({"figure.dpi": 72, "font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
np.set_printoptions(legacy="1.25")       # print numbers without their type
'''),
cell('code','''# The search for each drawn contact, one recording at a time. A contact drawn twice counts once, as in the code. About 30 minutes.
DRAW = component_draws()                 # {0 to 4: the claim's seeds, "code": the code's seed 33}
CURVES, ROWS_, CHECK = {k: {} for k in range(5)}, [], np.zeros(2, int)
for s in SUBJECTS:
    rec = Recording(s)
    keep, trials, hit, late = used_trials(rec)
    jobs = [(k, i) for k in range(5) for i in sorted(set(DRAW[k][s]))]
    res = run_components(rec, [(i, trials[hit], 1 if k == 0 else STEP, np.random.RandomState([seed(CLAIM, k), s, i])) for k, i in jobs])
    for (k, i), r in zip(jobs, res):
        CURVES[k][r[0]] = r[1:3]
        CHECK += r[3:]
    ROWS_.append({"subject": s, "trials": int(hit.sum()), "contacts, claim's draw": len(set(DRAW[0][s])), "largest number": int(max(CURVES[0][r[0]][0][-1] for (k, i), r in zip(jobs, res) if k == 0)),
                  "in the code's draw": [rec.names[i] for i in DRAW["code"][s]]})
    print(f"Subject {s} done", flush=True)
    del rec
''',['compute']),
cell('markdown','''## Data check

Units, sampling rate, trial timing and trial counts are checked in `reproduce_rockhill_2023.ipynb`. Here the contacts drawn are listed, the code's draw is compared with the contacts in the authors' stored search, and the SVM solver is compared with scikit-learn.
'''),
cell('code','''q = pd.DataFrame(ROWS_).set_index("subject"); print(q.drop(columns="in the code's draw").to_string())
old = {n.replace("_ch-", "_"): (np.array(list(v)), np.array(list(v.values()))) for n, v in stored("n_components_dist", "n_components_dist").items()}
print("the code's draw (seed 33) gives the contacts of the stored search, in order:", sum(q["in the code's draw"], []) == list(old))
print("contacts per draw:", {k: len(v) for k, v in CURVES.items()}, "; stored search:", len(old))
print(f"predictions of validation trials compared between the SVM solver used here and scikit-learn's SVC: {CHECK[0]}, differing {CHECK[1]} ({100 * CHECK[1] / CHECK[0]:.2f}%)")
''',['sanity']),
cell('markdown','''### pca-optimal-components

> In a validation analysis on the training data of five randomly chosen contacts per patient, classification accuracy was highest with 50 principal components.

Source: Methods, Classification, paragraph 1.
'''),
cell('code','''def best(curves, step=1):
    k, raw, smooth = combine(curves, step); near = k[smooth >= smooth.max() - .01]
    return int(k[smooth.argmax()]), k, raw, smooth, near
def told(n): return "reproduced" if abs(n - 50) <= 5 else "not_reproduced"
def spans(k, step=1): g_ = np.split(k, np.flatnonzero(np.diff(k) > step) + 1); return ", ".join(f"{a[0]} to {a[-1]}" for a in g_)
print("paper: 50 components, tolerance 45 to 55")
res = {}
for d in range(5):
    step = 1 if d == 0 else STEP; res[d] = best(CURVES[d], step); n, k, raw, smooth, near = res[d]
    print(f"  seed {d} (every {'' if step == 1 else '3rd '}number): {told(n):15s} highest at {n}; within 0.01 of it: {spans(near, step)}; smoothed value at 50: {np.interp(50, k, smooth) - smooth.max():+.4f} from the highest")
n, k, raw, smooth, near = res[0]
thin = {c: (v[0][::STEP], v[1][::STEP]) for c, v in CURVES[0].items()}; print(f"  seed 0 with every 3rd number, as the other seeds: highest at {best(thin, STEP)[0]}")
o = best(old); print(f"authors' stored search: highest at {o[0]}; within 0.01 of it: {spans(o[4])}; smoothed value at 50: {o[3][o[1] == 50][0] - o[3].max():+.4f} from the highest")
reached = min(v[0][-1] for v in CURVES[0].values()); m = k <= reached; print(f"numbers that every contact of the draw reaches, 1 to {reached}: highest at {k[m][smooth[m].argmax()]}")
rng = np.random.default_rng(seed(CLAIM) + 1)
for t, c in (("claim's draw", CURVES[0]), ("stored search", old)):
    nm = list(c); b = np.array([best({j: c[nm[i]] for j, i in enumerate(rng.integers(0, len(nm), len(nm)))})[0] for _ in range(1000)])
    print(f"contacts of the {t} resampled 1000 times: highest at {np.median(b):.0f} (median), 95% between {np.quantile(b, .025):.0f} and {np.quantile(b, .975):.0f}; between 45 and 55 in {100 * ((b >= 45) & (b <= 55)).mean():.0f}%")
acc = {c: float(np.mean([np.interp(c, *v) for v in CURVES[0].values()])) for c in (1, 5, 10, 20, 50, 100, 150)}; print("mean validation accuracy of the claim's draw by number of components:", {c: round(v, 3) for c, v in acc.items()})
fig, ax = plt.subplots(1, 2, figsize=(12, 3.8))
ax[0].plot(k, raw, color=GRAY, lw=.6, label="median over contacts"); ax[0].plot(k, smooth, color=BLUE, lw=2, label="smoothed (decides)"); ax[0].axvline(n, color=BLUE, ls=":"); ax[0].axhspan(smooth.max() - .01, smooth.max(), color=BLUE, alpha=.12, label="within 0.01 of the highest")
ax[0].set_title(f"The claim's draw: highest at {n}"); ax[0].set_ylabel("validation accuracy less the contact's median")
for d in range(1, 5): ax[1].plot(res[d][1], res[d][3], color=GRAY, lw=1, label="other four draws" if d == 1 else None); ax[1].plot(res[d][0], res[d][3].max(), "o", color=GRAY)
ax[1].plot(k, smooth, color=BLUE, lw=2, label="claim's draw"); ax[1].plot(n, smooth.max(), "o", color=BLUE); ax[1].plot(o[1], o[3], color=GREEN, lw=2, label="authors' stored search"); ax[1].plot(o[0], o[3].max(), "o", color=GREEN); ax[1].set_title("Smoothed curves, dots at the highest point")
for a in ax: a.axvspan(45, 55, color=ORANGE, alpha=.3, label="paper, tolerance"); a.set_xlabel("number of principal components"); a.legend(frameon=False, fontsize=8)
plt.tight_layout(); plt.show()
''',['claim:pca-optimal-components']),
cell('markdown','**Result: TODO.**'),
cell('markdown','''## Summary

| Claim | Outcome |
|---|---|
| pca-optimal-components | TODO |

The full summary is in `reproduce_rockhill_2023.ipynb`.
''')]
json.dump({'cells':N,'metadata':meta,'nbformat':nb['nbformat'],'nbformat_minor':nb['nbformat_minor']},open('entries/rockhill-2023/component_search.ipynb','w'),indent=1,ensure_ascii=False)
open('entries/rockhill-2023/component_search.ipynb','a').write('\n')
p='entries/rockhill-2023/entry.yaml'; s=open(p).read()
s=s.replace("helpers:\n","- path: component_search.ipynb\n  title: Rockhill et al. (2023), the number of principal components\n  runtime_minutes: 30\nhelpers:\n"); open(p,'w').write(s)
E
python3 $TMPDIR/edit3.py && python tools/entry.py check entries/rockhill-2023 | tail -20
# development copies: results cached so that the cheap cells can be re-run
cat > $TMPDIR/dev.py <<'E'
import json,sys,os
T=sys.argv[1]; os.makedirs(T+'/dev',exist_ok=True)
E='entries/rockhill-2023/'
import shutil; shutil.copy(E+'seeg.py',T+'/dev/seeg.py')
for n in ('reproduce_rockhill_2023','bipolar_reference','component_search'):
    nb=json.load(open(E+n+'.ipynb'))
    for c in nb['cells']:
        if 'compute' in c['metadata'].get('tags',[]):
            s=''.join(c['source'])
            if n[0]=='r': s=s.replace("R[s] = run_subject(s)",f"R[s] = cached('{T}/dev/R%d.pkl' % s, lambda: run_subject(s))")
            if n[0]=='b': s=s.replace("AVG[s], BIP[s] = run_reference(s, \"average\"), run_reference(s, \"bipolar\")",f"r_ = pickle.load(open('{T}/dev/R%d.pkl' % s, 'rb')); AVG[s] = {{'names': r_['names'], 'event': r_['event'], 'null': r_['null']}}; del r_; BIP[s] = cached('{T}/dev/B%d.pkl' % s, lambda: run_reference(s, 'bipolar'))")
            if n[0]=='c': s=s.replace("res = run_components(","res = cached('%s/dev/C%%d.pkl' %% s, lambda: run_components("%T).replace("for k, i in jobs])\n","for k, i in jobs]))\n",1)
            s="import pickle, os\ndef cached(p, f):\n    if os.path.exists(p): return pickle.load(open(p, 'rb'))\n    v = f(); pickle.dump(v, open(p, 'wb')); return v\n"+s
            c['source']=s.splitlines(True)
    json.dump(nb,open(f'{T}/dev/{n}.ipynb','w'))
E
python3 $TMPDIR/dev.py $TMPDIR; grep -c cached $TMPDIR/dev/*.ipynb; date -u
```

```
0 error(s)
/tmp/claude-1001/dev/bipolar_reference.ipynb:1
/tmp/claude-1001/dev/component_search.ipynb:1
/tmp/claude-1001/dev/reproduce_rockhill_2023.ipynb:1
Sat Jan  2 00:52:40 UTC 2027
```

**Agent**

Check passes. A one-contact smoke test first, then the development run with cached results, so text and cheap cells can be refined without recomputing.

**Agent calls Bash**

```bash
cat > $TMPDIR/smoke.py <<'E'
import sys,time; sys.path.insert(0,'entries/rockhill-2023')
import seeg, numpy as np
from seeg import *
rec=Recording(11); keep,trials,hit,late=used_trials(rec)
r=run_contacts(rec,trials,hit,late,[seed("fig8-svm-clusters-agree",k) for k in range(5)],pick=[3,40,77,100])
for x in r: print(x["name"],x["event"],x["event_solver"],x["event_variants"],len(x["event_maps"]),x["event_clusters"][0].shape)
b=run_contacts(rec,trials,hit,late,None,("null","event"),pick=[3,40]); print([x["event"] for x in b],[x["event"]==y["event"] and x["null"]==y["null"] for x,y in zip(b,r)])
c=run_components(rec,[(i,trials[hit],3,np.random.RandomState([1,i])) for i in (3,40)]); print([(x[0],x[1][-1],x[2].max(),x[3:]) for x in c])
E
time executed/rockhill-2023/.venv/bin/python $TMPDIR/smoke.py
```

```
sub-11_LTP4 [np.float64(0.56), np.float64(0.48), np.float64(0.58), np.float64(0.46), np.float64(0.56)] [np.float64(0.56), np.float64(0.58), np.float64(0.58), np.float64(0.58), np.float64(0.6), np.float64(0.54)] [np.float64(0.56), np.float64(0.46), np.float64(0.4583333333333333)] 5 (51, 1000)
sub-11_LPH1 [np.float64(0.52), np.float64(0.54), np.float64(0.52), np.float64(0.4), np.float64(0.58)] [np.float64(0.52), np.float64(0.58), np.float64(0.52), np.float64(0.54), np.float64(0.56), np.float64(0.5)] [np.float64(0.52), np.float64(0.48), np.float64(0.5208333333333334)] 5 (51, 1000)
sub-11_LSMA11 [np.float64(0.68), np.float64(0.62), np.float64(0.48), np.float64(0.6), np.float64(0.66)] [np.float64(0.68), np.float64(0.64), np.float64(0.52), np.float64(0.58), np.float64(0.62), np.float64(0.62)] [np.float64(0.68), np.float64(0.62), np.float64(0.5625)] 5 (51, 1000)
sub-11_RAMY14 [np.float64(0.6), np.float64(0.5), np.float64(0.46), np.float64(0.56), np.float64(0.58)] [np.float64(0.6), np.float64(0.54), np.float64(0.56), np.float64(0.56), np.float64(0.54), np.float64(0.54)] [np.float64(0.6), np.float64(0.58), np.float64(0.5833333333333334)] 5 (51, 1000)
[[np.float64(0.56), np.float64(0.48), np.float64(0.58), np.float64(0.46), np.float64(0.56)], [np.float64(0.52), np.float64(0.54), np.float64(0.52), np.float64(0.4), np.float64(0.58)]] [True, True]
[('sub-11_LTP4', np.int64(154), np.float64(0.625), (196, 0)), ('sub-11_LPH1', np.int64(154), np.float64(0.6), (196, 0))]

real	0m17.083s
user	0m33.199s
sys	0m3.486s
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/dev && PATH=$OLDPWD/executed/rockhill-2023/.venv/bin:$PATH; V=executed/rockhill-2023/.venv/bin; time $V/python -m nbconvert --to notebook --execute --allow-errors --ExecutePreprocessor.timeout=7000 --output out_main.ipynb reproduce_rockhill_2023.ipynb 2>&1 | tail -3; date -u; cd  python3 $TMPDIR/src.py $TMPDIR/dev/out_main.ipynb 2 3 o; python3 - $TMPDIR/dev/out_main.ipynb <<'E'
import json,sys
for i,c in enumerate(json.load(open(sys.argv[1]))['cells']):
    for o in c.get('outputs',[]):
        if o['output_type']=='error': print(i,c['metadata'],o['ename'],o['evalue'][:300])
E
```

```
Sat Jan  2 00:53:10 UTC 2027
[NbConvertApp] Converting notebook reproduce_rockhill_2023.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 2270878 bytes to out_main.ipynb

real	56m42.752s
user	204m30.296s
sys	3m1.657s
Sat Jan  2 01:49:53 UTC 2027
##### [2] code ['compute'] id=ee2caa07
>> Subject 1: 119 contacts, seconds for contacts and CSP (239, 73)

>> Subject 2: 121 contacts, seconds for contacts and CSP (364, 93)

>> Subject 5: 123 contacts, seconds for contacts and CSP (360, 96)

>> Subject 6: 124 contacts, seconds for contacts and CSP (391, 105)

>> Subject 9: 124 contacts, seconds for contacts and CSP (387, 97)

[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp.py <<'E'
import json,sys,difflib
def outs(p):
    d={}
    for c in json.load(open(p))['cells']:
        if c['cell_type']=='code':
            k=(c['metadata'].get('tags') or [c['id']])[0]
            d[k]=''.join(''.join(o.get('text','')) for o in c.get('outputs',[])).splitlines()
    return d
a=outs('executed/rockhill-2023/reproduce_rockhill_2023.ipynb'); b=outs(sys.argv[1])
skip={'compute','sanity'}
for k in b:
    if k in skip or a.get(k)==b[k]: print('==' ,k) if a.get(k)==b[k] else None; continue
    print('#####',k)
    old=set(a.get(k,[]))
    for l in b[k]:
        if l not in old: print('  ',l)
E
python3 $TMPDIR/cmp.py $TMPDIR/dev/out_main.ipynb > $TMPDIR/diff.txt; wc -c $TMPDIR/diff.txt; head -c 29000 $TMPDIR/diff.txt
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/diff.txt
```

```
37948 /tmp/claude-1001/diff.txt
== e3b2823e
== 803ab793
== c0aab0c1
##### sanity-libraries
   event: accuracy on the code's trials with 46 components, here against stored: r = 0.953, mean 0.6147 and 0.6162, mean absolute difference 0.0237
   null: accuracy on the code's trials with 46 components, here against stored: r = 0.725, mean 0.5020 and 0.5019, mean absolute difference 0.0294
   LPM 1, randomized PCA, solver seed 0: accuracy here 0.9250, scikit-learn 0.9250; variance 0.5377 and 0.5377; correlation of the coefficient maps 1.000000
   LPM 1, randomized PCA, solver seed 1: accuracy here 0.9000, scikit-learn 0.9000; variance 0.5383 and 0.5383; correlation of the coefficient maps 1.000000
   LPM 1, randomized PCA, solver seed 2: accuracy here 0.8875, scikit-learn 0.8875; variance 0.5374 and 0.5374; correlation of the coefficient maps 1.000000
   LPM 1, randomized PCA, solver seed 3: accuracy here 0.9125, scikit-learn 0.9125; variance 0.5377 and 0.5377; correlation of the coefficient maps 1.000000
   LPM 1, randomized PCA, solver seed 4: accuracy here 0.9000, scikit-learn 0.9000; variance 0.5378 and 0.5378; correlation of the coefficient maps 1.000000
   LPM 1, exact components: accuracy 0.9125, variance 0.5407
##### sanity-positions
   Subject 1: 119 contacts, largest distance between the two positions 0.0000 mm
   Subject 2: 121 contacts, largest distance between the two positions 0.0000 mm
   Subject 5: 123 contacts, largest distance between the two positions 0.0000 mm
   Subject 6: 124 contacts, largest distance between the two positions 0.0000 mm
   Subject 9: 124 contacts, largest distance between the two positions 0.0000 mm
   Subject 10: 123 contacts, largest distance between the two positions 0.0000 mm
[... 256 more lines not kept]
```

```
tal [8, 12], temporal [5, 9] of (20, 42); list b, sensorimotor with sensorimotor: frontal [10, 19], temporal [5, 9] of (20, 42)
     seed 4: differ ['partially_reproduced', 'not_reproduced', 'partially_reproduced', 'not_reproduced'] list a, sensorimotor apart: frontal [7, 15], temporal [5, 9] of (19, 45); list a, sensorimotor with sensorimotor: frontal [9, 22], temporal [5, 9] of (19, 45); list b, sensorimotor apart: frontal [7, 15], temporal [5, 9] of (19, 45); list b, sensorimotor with sensorimotor: frontal [9, 22], temporal [5, 9] of (19, 45)
   list a, sensorimotor apart, frontal: {"(a) share of the feature's contacts": [0.42, 0.33], '(b) rate over the overall rate': [2.3, 1.78], 'n': [8, 15]} -> partially_reproduced
   list a, sensorimotor apart, temporal: {"(a) share of the feature's contacts": [0.26, 0.22], '(b) rate over the overall rate': [0.6, 0.49], 'n': [5, 10]} -> partially_reproduced
   list a, sensorimotor with sensorimotor, frontal: {"(a) share of the feature's contacts": [0.53, 0.48], '(b) rate over the overall rate': [2.61, 2.37], 'n': [10, 22]} -> partially_reproduced
   list a, sensorimotor with sensorimotor, temporal: {"(a) share of the feature's contacts": [0.26, 0.22], '(b) rate over the overall rate': [0.6, 0.49], 'n': [5, 10]} -> partially_reproduced
   list b, sensorimotor apart, frontal: {"(a) share of the feature's contacts": [0.42, 0.33], '(b) rate over the overall rate': [2.4, 1.86], 'n': [8, 15]} -> partially_reproduced
   list b, sensorimotor apart, temporal: {"(a) share of the feature's contacts": [0.26, 0.22], '(b) rate over the overall rate': [0.45, 0.37], 'n': [5, 10]} -> partially_reproduced
   list b, sensorimotor with sensorimotor, frontal: {"(a) share of the feature's contacts": [0.53, 0.48], '(b) rate over the overall rate': [2.72, 2.47], 'n': [10, 22]} -> partially_reproduced
   list b, sensorimotor with sensorimotor, temporal: {"(a) share of the feature's contacts": [0.26, 0.22], '(b) rate over the overall rate': [0.45, 0.3
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t6.py <<'E'
import sys,time; sys.path.insert(0,'entries/rockhill-2023'); sys.path.insert(0,sys.argv[1])
import seeg, seeg_old, numpy as np
from seeg import *
rec=Recording(1); keep,trials,hit,late=used_trials(rec); seeg._REC=rec
def one(i):
    t0=time.time(); sp=spectrograms(rec,i,trials,("baseline","null","event","go")); d=sp["event"]-sp["baseline"]; S=[[1,i],[2,i],[3,i]]
    t=time.time(); a=clusters(d,S); t1=time.time(); b=seeg_old.clusters(d,S); t2=time.time()
    n=len(trials); flat=np.concatenate([sp[k].reshape(n,-1) for k in sp]); K=flat@flat.T; t3=time.time()
    X=(sp["baseline"].reshape(n,-1),sp["event"].reshape(n,-1)); Km=K[:2*n,:2*n]
    for r in range(5): svm(Km,n,X=X,rng=np.random.RandomState(r))
    t4=time.time()
    for r in range(5): svm(Km,n,rng=np.random.RandomState(r))
    t5=time.time()
    for r in range(5): svm(Km,n)
    return [round(x,2) for x in (t-t0,t1-t,t2-t1,t3-t2,t4-t3,t5-t4,time.time()-t5)]
with mp.get_context("fork").Pool(4) as p: R=np.array(p.map(one,range(0,118,10),chunksize=1))
print('spec new old K svm-map svm exact'); print(R.round(2)); print(R.mean(0).round(2))
E
executed/rockhill-2023/.venv/bin/python $TMPDIR/t6.py $TMPDIR
```

```
spec new old K svm-map svm exact
[[1.79 2.53 3.86 0.62 0.33 0.3  0.29]
 [1.79 2.24 3.64 0.65 0.35 0.3  0.19]
 [1.79 0.76 1.27 0.56 0.29 0.25 0.26]
 [1.79 2.37 3.77 0.66 0.44 0.4  0.49]
 [1.64 2.01 4.18 0.57 0.33 0.31 0.21]
 [1.86 2.14 3.7  0.57 0.34 0.34 0.54]
 [1.76 2.   3.68 0.67 0.32 0.31 0.3 ]
 [1.99 0.73 1.22 0.65 0.31 0.29 0.42]
 [1.59 0.63 1.26 0.57 0.34 0.33 0.37]
 [1.62 0.7  1.2  0.58 0.29 0.27 0.26]
 [1.34 0.42 0.78 0.38 0.16 0.15 0.35]
 [1.65 0.41 0.76 0.39 0.17 0.15 0.22]]
[1.72 1.41 2.44 0.57 0.31 0.28 0.32]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit4.py <<'E'
import json,uuid
P='entries/rockhill-2023/reproduce_rockhill_2023.ipynb'; nb=json.load(open(P)); C=nb['cells']
def res(tag,text):
    i=[k for k,c in enumerate(C) if 'claim:'+tag in c['metadata'].get('tags',[])][0]+1
    assert ''.join(C[i]['source']).startswith('**Result:'); C[i]['source']=[text]
def md(text): return {'cell_type':'markdown','id':uuid.uuid5(uuid.NAMESPACE_URL,text).hex[:8],'metadata':{},'source':[text]}
res('table1-response-times',"**Result: partially reproduced.** Seven of eight means are within 10% under each of the three readings. Subject 11 is not, with 0.875 s against 0.595 s. Table 1 is matched in all eight means and SDs when every row is averaged, including the 72 trials of Subject 11 that have no key press and a response time of 0 in the file. The 0.595 s is therefore not a mean of response times. The criterion describes reading (a) as what the code does, but Table 1 holds what averaging every row gives, a variant that does not decide.")
res('pca-variance-explained',"**Result: reproduced.** Fifty components explain 60.4 +/- 11.8% of the variance over 925 contacts, 61.0 +/- 12.1% over 978 and 60.6 +/- 11.0% over the five contacts per patient of the claim's seed, against 60.2 +/- 11.8% in the paper. All are within tolerance.")
res('fig3-accuracy-above-null',"**Result: reproduced.** Mean accuracy is 0.616 for movement and 0.507 for the null over 925 contacts (p = 3e-142), and 0.613 against 0.506 over 978. All five splits give p below 0.001. In seven patients the difference is present alone; in Subject 12 it is not (p = 0.74).")
res('fig3-significant-contacts',"**Result: partially reproduced.** 344 of 925 contacts (37.2%) are significant, and 350 of 978 (35.8%). The first is two contacts short of the tolerance around 41.5% (37.35 to 45.65%), and both are far above the 1% of the null. The outcome is fragile. Three of the four other splits give 38.1 to 43.6% over 925 contacts, within tolerance, and one gives 33.7%. On the paper's own split, the five random states of the PCA solver give 37.1 to 41.0%, three of them within tolerance, and exact components give 36.2%. On the code's trials, which include wrong keys and missed trials, the paper's split gives 42.3%, and the authors' stored accuracies give 382 contacts (41.3%). Table 1's Events Used equal the number of trials with photodiode timing in every patient, so the paper's figure was probably made with those trials. Leaving them out follows the Methods and decides here. A null per patient gives 407 contacts (44.0%). The counts per patient run from 97 in Subject 1 to 3 in Subject 12.")
res('fig3-accuracy-distribution-unimodal-skewed',"**Result: reproduced.** Skewness is 0.56 over 925 contacts and 0.59 over 978, and the dip test does not reject one mode (p = 0.96 and 1.00), under all seeds. The use of the dip test is an assumption. Seven contacts are above 0.9.")
res('fig4-accuracy-by-lobe',"**Result: reproduced.** Mean accuracy is 0.812 in sensorimotor, 0.644 in frontal and 0.590 in temporal contacts, and the order is the same under both averages, both lobe lists and all five splits. Sensorimotor cortex has 12 contacts, from three patients (Subjects 2, 5 and 9).")
res('fig4-temporal-coverage-and-significance',"**Result: reproduced.** Temporal areas have 302 contacts against 118 frontal and 12 sensorimotor ones, and the lowest mean accuracy of the three, yet 67 of 285 temporal contacts (23.5%) are significant against 1% by chance. Both lobe lists and all splits agree. The significant ones come from all eight patients.")
res('fig6-csp-svm-correlation',"**Result: reproduced.** r = 0.927 (p = 9.1e-04) with the 925 contacts and 0.933 (p = 7.0e-04) with all, against 0.966 in the paper. Under all five seeds r is within tolerance with p below 0.001 in at least one contact set; under one seed p is 0.0011 with the 925. The mean CSP score also follows the share of significant contacts (r = 0.933), and leaving out any one patient keeps r at 0.899 or above.")
res('fig6-csp-features-match-svm',"**Result: partially reproduced.** The mean CSP map correlates at 0.915 with the cluster map and at 0.846 with the coefficient map, so only the first reaches 0.9. Leaving out Subjects 11 and 12 changes little, and all seeds agree. The measure and its threshold are assumptions.")
res('fig7-sub1-lpm1',"**Result: reproduced.** All five parts hold under every seed. A negative cluster covers 0.83 of the pre-movement beta box and the whole voltage row, the low-beta rebound is positive in the coefficients but in no positive cluster, the accuracy (0.888) ranks ninth, and the label is white matter. Over the seeds the rank runs from 1 to 20, the last just inside the 20 highest. Much of the rebound (0.45 of its box) does exceed the null of the coefficients, so it is not significant by the cluster test only.")
res('fig8-svm-clusters-agree',"**Result: partially reproduced.** The correlations are 0.829 for the proportion of contacts, 0.658 for the direction and 0.535 for the mean accuracy. None reaches the 0.9 assumed for almost exact, and all reach the 0.5 needed for a partial result, the last by little. The outcome changes with the random draws. Three of the four other seeds put the last correlation at 0.429 to 0.464, which would be not reproduced. With one null quantile over all points it is 0.617 and with all 978 contacts 0.547, both partial. The overlap of the two sets of points per contact has a median Dice value of 0.523. The maps are alike in their main features, but under every reading and seed the correspondence is not almost exact by the measure assumed here.")
res('fig8ab-delta-alpha-beta-prominent',"**Result: reproduced.** In both maps and both summaries delta, alpha and beta are above the frequencies over 30 Hz, for instance 0.67, 0.61 and 0.40 against 0.09 for the means of map b. All seeds and both nulls agree. Pre-movement alpha ranks first of 102 row halves in map b and seventh in map a. Delta after the keypress ranks 15th and seventh, and the voltage row 45th and second.")
res('fig8ab-alpha-most-contacts',"**Result: reproduced.** Pre-movement alpha is above every beta box and the gamma box in both maps under every reading and seed, with a peak of 0.78 against 0.64 in map a and 1.00 against 0.59 in map b. In map a delta (0.91) and the voltage row (1.00) have higher peaks than alpha, so alpha is the most widespread of the oscillations compared, not of all features.")
res('fig8ab-gamma-fewer-locations',"**Result: reproduced.** Gamma is below beta in every map, reading and summary, for instance 0.15 against 0.42 for the boxes in map b. All five seeds agree.")
res('fig8cd-consistent-directions',"**Result: reproduced.** All five directions hold in both maps and with both sets of boxes. In map c the share of positive contacts is 0.27 for beta before the keypress, 0.66 and 0.72 for low and high beta after it, 0.80 for gamma and 0.96 for delta. Delta has the highest share of the seven boxes. All five seeds agree.")
res('fig8cd-alpha-mixed-direction',"**Result: reproduced.** The share of positive contacts in pre-movement alpha is 0.485 in map c and 0.553 in map d, closer to 0.5 than any of the boxes compared, under every seed. By the one third rule, alpha increases in 124 significant contacts and decreases in 90, and the increases lie in 20 labels and the decreases in 18. The range of 0.4 to 0.6 is an assumption.")
res('fig8ef-beta-gamma-highest-accuracy',"**Result: reproduced.** Beta and gamma are above alpha in both maps under every reading, but by little. For the bands over the whole epoch map e gives 0.738 for alpha, 0.742 for beta and 0.758 for gamma, and map f 0.730, 0.737 and 0.790. Under one other seed beta is no longer above alpha with two of the three readings, which would be partially reproduced. The paper gives no test.")
res('fig9-beta-desynchronization-frontal',"**Result: reproduced.** Among significant contacts a beta decrease before the keypress is found in 7 sensorimotor and 8 inferior frontal contacts, and in 1 contact of the superior frontal label or 5 with the middle frontal labels. Every reading and seed gives contacts in all three groups, and so does any choice between several labels (at least 5, 7 and 1). The superior frontal label rests on one contact of Subject 9, and the rostral middle frontal contacts are all from Subject 1.")
res('fig9-gamma-more-frontal-less-temporal',"**Result: partially reproduced.** Gamma is more frontal than the beta decrease (8 of 19 labelled contacts against 15 of 46, 0.42 and 0.33), but it is not less temporal (5 of 19 against 10 of 46, 0.26 and 0.22). Every reading gives this at the claim's seed. When sensorimotor contacts are counted as frontal the difference is small (0.53 and 0.48), and under two other seeds it is gone. The two measures are not independent. The second is the first divided by the lobe's share of all contacts, so they always order gamma and beta alike. The numbers are small, and 23 of the 30 gamma contacts are from Subject 2.")
res('fig9-alpha-distribution',"**Result: reproduced.** Alpha changes before the keypress in 48 prefrontal, 8 sensorimotor, 5 middle temporal, 19 subcortical and 7 parietal significant contacts. Every reading and seed finds contacts in all five groups, and so does any choice between several labels. Over all 925 contacts the sensorimotor ones are mostly decreases, the prefrontal ones mostly increases.")
res('fig9-erp-distribution',"**Result: partially reproduced.** Four of the six combinations occur. Frontal areas have both signs (9 positive, 4 negative), parietal areas have one negative and no positive contact, and superior temporal cortex has three positive and no negative. Counting postcentral as parietal adds no positive contact. Under one other seed the single parietal contact is lost and only three combinations occur. With the labels the code's function finds, two positive contacts are parietal and five combinations occur, which is the same outcome.")
res('fig9-delta-almost-all-areas',"**Result: reproduced.** Delta increases in 28 of the 31 labels (90%) that have any feature, when all 925 contacts are used, which just reaches the 90% assumed. Of the other readings, the closest gives 26 of 29 labels, just under 90%, and the lowest 81%. All seeds agree. The labels without an increase include precentral, with 9 contacts; the other labels with five or more contacts all have one.")
res('fig10-distinct-anatomy-per-feature',"**Result: reproduced.** No two of the nine features have the same set of labels, under both readings, all seeds and with gray matter only. The test is weak. The median overlap (Jaccard) between two features is 0.43 and the highest 0.78, between the delta and the alpha increase.")
res('fig11-cue-locked-more-smeared',"**Result: partially reproduced.** At half the map's maximum the cue map is no wider in time than the movement map (446 samples in both), and at half of each row's maximum it is slightly wider, 769 against 756 samples. Over 1 to 30 Hz it is wider by both measures, by 7 and 29 samples. The result depends on the random draws. Of the four other seeds one gives a wider cue map by both measures, one by one measure and two by neither. The measures are assumptions.")
i=[k for k,c in enumerate(C) if 'sanity-positions' in c['metadata'].get('tags',[])][0]
C.insert(i+1,md("The positions used here and those of the paper's code are the same in every patient, so the labels are taken at the code's places. The randomized PCA gives scikit-learn's accuracy and coefficient map for each random state. One contact's accuracy moves by several percent between random states, so the solver's effect on all contacts is shown under fig3-significant-contacts."))
i=[k for k,c in enumerate(C) if 'sanity-label-choice' in c['metadata'].get('tags',[])][0]
C.insert(i+1,md("One contact in six has more than one gray matter label to choose from. The code measures 2 mm from the contact's voxel and this analysis from the contact itself, so a count used here can fall outside the range. No group that the claims on beta and alpha need is empty under any choice. The one difference that matters is two positive evoked potentials in parietal labels, taken up under fig9-erp-distribution."))
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
python3 $TMPDIR/edit4.py; date -u
```

```
Sat Jan  2 01:51:47 UTC 2027
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; V=executed/rockhill-2023/.venv/bin; for n in component_search bipolar_reference; do date -u; $V/python -m nbconvert --to notebook --execute --allow-errors --ExecutePreprocessor.timeout=7000 --output out_$n.ipynb $n.ipynb 2>&1 | tail -1; done; date -u; python3 $TMPDIR/src.py out_component_search.ipynb 2 7 o; python3 $TMPDIR/src.py out_bipolar_reference.ipynb 6 7 o
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; python3 - <<'E'
import json,base64
for f,tags in (('out_main.ipynb',['claim:fig3-significant-contacts','claim:fig8-svm-clusters-agree','claim:fig11-cue-locked-more-smeared']),('out_component_search.ipynb',['claim:pca-optimal-components'])):
    for c in json.load(open(f))['cells']:
        for t in c['metadata'].get('tags',[]):
            if t in tags:
                for o in c['outputs']:
                    if 'data' in o and 'image/png' in o['data']: open(t.split(':')[1]+'.png','wb').write(base64.b64decode(o['data']['image/png'])); print(t)
E
pwd; ls *.png
```

```
Sat Jan  2 01:51:48 UTC 2027
[NbConvertApp] Writing 127769 bytes to out_component_search.ipynb
Sat Jan  2 02:20:41 UTC 2027
[NbConvertApp] Writing 47770 bytes to out_bipolar_reference.ipynb
Sat Jan  2 02:49:04 UTC 2027
##### [2] code ['compute'] id=b1fa11d7
>> Subject 1 done

>> Subject 2 done

>> Subject 5 done

>> Subject 6 done

>> Subject 9 done

>> Subject 10 done

>> Subject 11 done

[... 67 more lines not kept]
```

```
claim:fig3-significant-contacts
claim:fig8-svm-clusters-agree
claim:fig11-cue-locked-more-smeared
claim:pca-optimal-components
/tmp/claude-1001/dev
fig11-cue-locked-more-smeared.png
fig3-significant-contacts.png
fig8-svm-clusters-agree.png
pca-optimal-components.png
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t7.py <<'E'
import sys,time,pickle; sys.path.insert(0,'entries/rockhill-2023')
import seeg, numpy as np
from seeg import *
for s in (11,2):
    t=time.time(); rec=Recording(s); rec._bipolar(); t0=time.time()
    _,trials,hit,late=used_trials(Recording(s)); t1=time.time()
    pk=range(0,len(rec.names),3 if s==2 else 2)
    r=run_contacts(rec,trials,hit,late,None,("null","event"),pick=pk); dt=time.time()-t1
    o=pickle.load(open(f'{sys.argv[1]}/dev/B{s}.pkl','rb')); e=np.array([x['event'] for x in r]); n=np.array([x['null'] for x in r])
    print(s,len(pk),'of',len(rec.names),'s',round(dt,1),'per channel CPU',round(4*dt/len(pk),2),'equal',(e==o['event'][list(pk)]).mean(),(n==o['null'][list(pk)]).mean(),flush=True)
E
executed/rockhill-2023/.venv/bin/python $TMPDIR/t7.py $TMPDIR; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/pca-optimal-components.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/fig3-significant-contacts.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/fig8-svm-clusters-agree.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/fig11-cue-locked-more-smeared.png"
}
```

```
11 56 of 111 s 25.1 per channel CPU 1.8 equal 0.9928571428571429 1.0
2 34 of 101 s 33.2 per channel CPU 3.9 equal 0.9470588235294117 0.9588235294117647
Sat Jan  2 02:50:56 UTC 2027
```

Result: no output.

Result: no output.

Result: no output.

Result: no output.

**Agent**

Confirmed: the fix halves that notebook's time, and rounding moves only a few single predictions. Checking how the runner handles several notebooks, since the two-hour command limit is close.

**Agent calls Bash**

```bash
sed -n 633,690p tools/entry.py; sed -n 735,795p tools/entry.py
```

```
def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
    if stamp:
        when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(stamp["finished"]))
        for r in stamp["results"]:
            print(f"pass  {r['notebook']}  ({r['seconds']} s, reused)")
        print(f"reused the executed copies of {when}: nothing the run reads has changed since (hash "
              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
        return 0
    (output_dir / STAMP).unlink(missing_ok=True)   # whatever is there is no longer what a run left
    output_dir.mkdir(parents=True, exist_ok=True)
    venv = (output_dir / ".venv").resolve()
    python = venv / "bin" / "python"
    # A kernel of the entry's own environment, under a name no other kernel on the machine has, so
    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
    kernel = f"registry-{entry_dir.name}"
    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
                ["uv", "pip", "install", "--quiet", "--python", str(python),
                 "-r", str(entry_dir / "requirements.lock.txt"), *HARNESS],
[... 99 more lines not kept]
```

**Agent**

The main notebook took 56.7 minutes against a hard 60-minute limit, which is too close. Profiling the current contact loop on a large recording to bring it down safely.

**Agent calls Bash**

```bash
cat > $TMPDIR/prof6.py <<'E'
import sys,time; sys.path.insert(0,'entries/rockhill-2023')
import seeg, numpy as np
from seeg import *
rec=Recording(6); keep,trials,hit,late=used_trials(rec); seeg._REC=rec
T={}
def wrap(name):
    f=getattr(seeg,name)
    def g(*a,**k):
        t=time.perf_counter(); r=f(*a,**k); T[name]=T.get(name,0)+time.perf_counter()-t; return r
    setattr(seeg,name,g)
for q in ("spectrograms","svm","clusters","_randomized","_exact","_split","_centre","_null","SVC"): wrap(q)
def job(i):
    T.clear(); t=time.perf_counter(); r=seeg._contact((i,trials,hit,late,[seed("fig8-svm-clusters-agree",k) for k in range(5)],("null","event","go"))); a=time.perf_counter()-t
    return i,a,dict(T)
t=time.time()
with mp.get_context("fork").Pool(4) as p: R=p.map(job,range(3,123,10),chunksize=1)
print('wall',time.time()-t,'for',len(R))
for i,w,d in R: print(i,round(w,1),{k:round(v,1) for k,v in d.items()})
E
executed/rockhill-2023/.venv/bin/python $TMPDIR/prof6.py
```

```
wall 36.8337664604187 for 12
3 16.6 {'spectrograms': 2.6, '_split': 0.1, '_centre': 0.1, '_randomized': 0.4, 'SVC': 0.0, 'svm': 3.4, '_exact': 0.0, '_null': 8.7, 'clusters': 8.8}
13 9.7 {'spectrograms': 2.6, '_split': 0.1, '_centre': 0.1, '_randomized': 0.4, 'SVC': 0.0, 'svm': 3.7, '_exact': 0.1, '_null': 1.7, 'clusters': 1.7}
23 9.6 {'spectrograms': 2.6, '_split': 0.1, '_centre': 0.1, '_randomized': 0.4, 'SVC': 0.0, 'svm': 3.5, '_exact': 0.0, '_null': 1.8, 'clusters': 1.8}
33 10.6 {'spectrograms': 2.6, '_split': 0.1, '_centre': 0.1, '_randomized': 0.5, 'SVC': 0.0, 'svm': 4.5, '_exact': 0.0, '_null': 1.7, 'clusters': 1.8}
43 15.3 {'spectrograms': 2.3, '_split': 0.0, '_centre': 0.1, '_randomized': 0.4, 'SVC': 0.0, 'svm': 2.9, '_exact': 0.0, '_null': 8.7, 'clusters': 8.8}
53 16.1 {'spectrograms': 2.4, '_split': 0.0, '_centre': 0.1, '_randomized': 0.4, 'SVC': 0.0, 'svm': 3.2, '_exact': 0.0, '_null': 8.9, 'clusters': 9.0}
63 9.2 {'spectrograms': 2.5, '_split': 0.0, '_centre': 0.1, '_randomized': 0.4, 'SVC': 0.0, 'svm': 3.4, '_exact': 0.0, '_null': 1.9, 'clusters': 1.9}
73 8.9 {'spectrograms': 2.4, '_split': 0.0, '_centre': 0.1, '_randomized': 0.4, 'SVC': 0.0, 'svm': 3.2, '_exact': 0.0, '_null': 1.6, 'clusters': 1.6}
83 8.9 {'spectrograms': 2.4, '_split': 0.0, '_centre': 0.1, '_randomized': 0.4, 'SVC': 0.0, 'svm': 3.2, '_exact': 0.0, '_null': 1.9, 'clusters': 1.9}
93 11.0 {'spectrograms': 2.4, '_split': 0.0, '_centre': 0.1, '_randomized': 0.3, 'SVC': 0.0, 'svm': 1.9, '_exact': 0.0, '_null': 5.2, 'clusters': 5.2}
103 9.1 {'spectrograms': 2.4, '_split': 0.0, '_centre': 0.1, '_randomized': 0.4, 'SVC': 0.0, 'svm': 3.3, '_exact': 0.0, '_null': 1.8, 'clusters': 1.8}
113 10.9 {'spectrograms': 2.4, '_split': 0.0, '_centre': 0.1, '_randomized': 0.3, 'SVC': 0.0, 'svm': 2.8, '_exact': 0.0, '_null': 4.2, 'clusters': 4.2}
```

**Agent calls Bash**

```bash
cp entries/rockhill-2023/seeg.py $TMPDIR/seeg_mid.py
cat > $TMPDIR/edit5.py <<'E'
p='entries/rockhill-2023/seeg.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rep('''    bounds, kept = [], []
    for a in range(0, len(flips), 128):
        for v in flips[a:a + 128] @ d:
            at = np.flatnonzero(np.abs(v) > limit.ravel())
            t = _t_at(v, at, q, n)
            up = t > 0
            bounds.append(max(t[up].sum(), -t[~up].sum()) if at.size else 0.0)
            kept.append((at, t))
''','''    bounds, kept, limit = [], [], limit.ravel()
    low = (limit * (1 - 1e-5)).astype(np.float32)           # a quick first pass, then the limit itself
    for a in range(0, len(flips), 128):
        sums = flips[a:a + 128] @ d
        for v, far in zip(sums, np.abs(sums) > low):
            at = np.flatnonzero(far)
            at = at[np.abs(v[at]) > limit[at]]
            t = _t_at(v, at, q, n)
            total, size = t.sum(), np.abs(t).sum()
            bounds.append((size + abs(total)) / 2)          # the larger of the sums over each sign
            kept.append((at, t))
''')
rep('''    Only p up to 0.03 is needed exactly, so only the highest null values are (`_null`)."""''','''    Only p up to 0.03 is needed exactly under the first seed and p up to 0.01 under the others, so only
    the highest null values are (`_null`)."""''')
rep('''    top, out = int(0.03 * n_perm) + 2, []
''','''    out = []
''')
rep('''limit, q, n, shape, top)]''','''limit, q, n, shape, int((ALPHA if out else 0.03) * n_perm) + 2)]''')
open(p,'w').write(s)
E
python3 $TMPDIR/edit5.py
cat > $TMPDIR/t8.py <<'E'
import sys,time; sys.path.insert(0,'entries/rockhill-2023'); sys.path.insert(0,sys.argv[1])
import seeg, seeg_old, seeg_mid, numpy as np
from seeg import *
rec=Recording(6); keep,trials,hit,late=used_trials(rec)
def one(i):
    sp=spectrograms(rec,i,trials[hit],("baseline","event")); d=sp["event"]-sp["baseline"]; S=[[seed("fig8-svm-clusters-agree",k),6,i] for k in range(5)]
    t=time.time(); a=clusters(d,S); t1=time.time(); b=seeg_mid.clusters(d,S); t2=time.time(); c=seeg_old.clusters(d,S[:5]); return i,round(t1-t,2),round(t2-t1,2),round(time.time()-t2,2),all((x==y).all() for x,y in zip(a,b)),all((x==y).all() for x,y in zip(a,c))
with mp.get_context("fork").Pool(4) as p: R=p.map(one,range(3,123,6),chunksize=1)
for r in R: print(r)
print(np.mean([r[1:4] for r in R],0),'all same',all(r[4] and r[5] for r in R))
E
executed/rockhill-2023/.venv/bin/python $TMPDIR/t8.py $TMPDIR; date -u
```

```
(3, 3.95, 4.44, 6.96, True, True)
(9, 0.99, 0.97, 1.49, True, True)
(15, 0.88, 0.89, 1.48, True, True)
(21, 0.95, 0.93, 1.47, True, True)
(27, 0.95, 0.9, 1.36, True, True)
(33, 0.89, 0.93, 1.42, True, True)
(39, 0.95, 0.99, 1.52, True, True)
(45, 4.03, 4.32, 7.39, True, True)
(51, 0.9, 0.88, 1.39, True, True)
(57, 4.48, 4.53, 6.99, True, True)
(63, 1.02, 0.94, 1.44, True, True)
(69, 4.1, 4.44, 7.08, True, True)
(75, 0.83, 0.83, 1.45, True, True)
(81, 3.88, 4.55, 7.46, True, True)
(87, 4.4, 4.56, 6.81, True, True)
(93, 4.08, 3.98, 6.86, True, True)
(99, 3.93, 4.29, 7.33, True, True)
(105, 4.09, 3.52, 4.63, True, True)
(111, 4.28, 4.83, 5.42, True, True)
(117, 4.15, 4.48, 5.21, True, True)
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cp entries/rockhill-2023/seeg.py $TMPDIR/seeg_mid.py
cat > $TMPDIR/edit6.py <<'E'
import json
p='entries/rockhill-2023/seeg.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rep('''    auc, acc = [], []
    for tr, te in folds:
        c0, c1 = C[tr[y[tr] == 0]].mean(0, dtype=float), C[tr[y[tr] == 1]].mean(0, dtype=float)
''','''    auc, acc = [], []
    held = [[C[te[y[te] == k]].sum(0, dtype=float) for k in (0, 1)] for _, te in folds]    # the folds' test sums
    for f, (tr, te) in enumerate(folds):
        c0, c1 = (sum(h[k] for g, h in enumerate(held) if g != f) / (y[tr] == k).sum() for k in (0, 1))
''')
open(p,'w').write(s)
B='entries/rockhill-2023/bipolar_reference.ipynb'; nb=json.load(open(B)); c=nb['cells'][1]; t=''.join(c['source'])
a='''from itertools import product
import matplotlib.pyplot as plt
from seeg import *            # sets one linear-algebra thread per process before numpy loads
'''
assert a in t
c['source']=t.replace(a,'''from itertools import product
import seeg                   # first, as it sets one linear-algebra thread per process before numpy loads
from seeg import *
import matplotlib.pyplot as plt
''').splitlines(True)
json.dump(nb,open(B,'w'),indent=1,ensure_ascii=False); open(B,'a').write('\n')
E
python3 $TMPDIR/edit6.py
cat > $TMPDIR/t9.py <<'E'
import sys,time,pickle; sys.path.insert(0,'entries/rockhill-2023'); sys.path.insert(0,sys.argv[1])
import seeg, seeg_mid, numpy as np
from seeg import *
S=11; R=pickle.load(open(sys.argv[1]+f'/dev/R{S}.pkl','rb'))['csp']
rec=Recording(S); keep,trials,hit,late=used_trials(rec)
t=time.time(); out=run_csp(rec,trials[hit],[seed("fig6-csp-beta-five-patients",k) for k in range(5)]); print('csp',round(time.time()-t),'s (was 56); identical share',(out==R).mean(),'max diff',np.abs(out-R).max())
S=6; R=pickle.load(open(sys.argv[1]+f'/dev/R{S}.pkl','rb'))['csp']
rec=Recording(S); keep,trials,hit,late=used_trials(rec)
t=time.time(); out=run_csp(rec,trials[hit],[seed("fig6-csp-beta-five-patients",k) for k in range(5)],bands=range(0,50,5)); print('csp',round(5*(time.time()-t)),'s estimated (was 105); identical share',(out==R[::5]).mean(),'max diff',np.abs(out-R[::5]).max())
E
executed/rockhill-2023/.venv/bin/python $TMPDIR/t9.py $TMPDIR; date -u
```

```
csp 48 s (was 56); identical share 1.0 max diff 0.0
csp 90 s estimated (was 105); identical share 1.0 max diff 0.0
Sat Jan  2 02:55:13 UTC 2027
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit7.py <<'E'
import json
E='entries/rockhill-2023/'
P=E+'reproduce_rockhill_2023.ipynb'; nb=json.load(open(P)); C=nb['cells']
def sub(c,a,b):
    t=''.join(c['source']); assert t.count(a)==1,(t.count(a),a[:90]); c['source']=t.replace(a,b).splitlines(True)
for c in C:
    t=c['metadata'].get('tags',[])
    if 'claim:fig3-significant-contacts' in t: sub(c,"Share of significant contacts (blue decides; gray: other splits; green: other solver runs on the paper's split; orange: other trials)","Share of significant contacts. Blue decides; gray, other splits;\\ngreen, other PCA runs on the paper's split; orange, other trials or stored results")
S=C[-1]; assert ''.join(S['source']).startswith('## Summary')
sub(S,"| pca-optimal-components | blocked, too large |  |  |","| pca-optimal-components (`component_search.ipynb`) | not reproduced | no | yes |")
sub(S,"| fig8-svm-clusters-agree | not reproduced | yes | yes |","| fig8-svm-clusters-agree | partially reproduced | yes | no |")
sub(S,"| fig11-cue-locked-more-smeared | reproduced | yes | no |","| fig11-cue-locked-more-smeared | partially reproduced | yes | no |")
sub(S,"- The principal components are computed exactly, where scikit-learn's randomized solver gives an approximation that changes from run to run. The comparison above shows both for one contact.","- The randomized PCA solver, which the code runs without a seed, has one here. Its results change from run to run, and the share of significant contacts with them (37.1 to 41.0% on the paper's split). Several outcomes near a threshold can therefore change with a new run of the same analysis, as the last column shows for splits and solver together.")
sub(S,"- The code's choice between several labels by distance on a template brain is not run, because the template is not in the dataset. The labels within 2 mm are used in a variant of fig4-accuracy-by-lobe.","- The code's choice between several labels by distance on a template brain is not run, because the template is not in the dataset. The fewest and most contacts that any choice could give are shown before the claims of Figure 9, and change none of the outcomes checked. The labels within 2 mm are used in a variant of fig4-accuracy-by-lobe.")
sub(S,"- The number of components, 50, is taken from the paper. The search that led to it is not repeated.","- The number of components, 50, is taken from the paper. The search that led to it is repeated in `component_search.ipynb`, where accuracy is almost flat over a wide range around 50.")
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
P=E+'component_search.ipynb'; nb=json.load(open(P)); C=nb['cells']
i=[k for k,c in enumerate(C) if ''.join(c['source']).startswith('**Result: TODO')][0]
C[i]['source']=["**Result: not reproduced.** With the claim's draw of contacts the smoothed validation accuracy is highest at 65 components, outside the 45 to 55 allowed. Four other draws give 25, 37, 37 and 40, also outside. The curve is nearly flat there. From 14 to 126 components it stays within 0.01 of its highest value, and at 50 it is 0.002 below it, so 50 is about as good a choice as the maximum. The authors' stored search, on the contacts of the code's own draw, is highest at 46, inside the tolerance, and within 0.01 of that from 12 to 157. Resampling the contacts moves the maximum between 18 and 111 for the claim's draw and between 25 and 378 for the stored search. Five contacts per patient do not fix where the maximum lies."]
sub(C[i+1],"| pca-optimal-components | TODO |","| pca-optimal-components | not reproduced |")
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
P=E+'README.md'; s=open(P).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rep("Of 35 claims, 34 are\ntested and one is blocked.","All 35 claims are\ntested.")
rep("| Validation accuracy is highest with 50 principal components | Blocked, too large |","| Validation accuracy is highest with 50 principal components | Not reproduced |")
rep("| SVM maps and cluster maps correspond almost exactly | Not reproduced |","| SVM maps and cluster maps correspond almost exactly | Partially reproduced |")
rep("| Locked to the cue, features are more spread in time | Reproduced |","| Locked to the cue, features are more spread in time | Partially reproduced |")
rep("and eight change with the random split or\nfolds.","and nine change with the random split, the\nrandom start of the PCA solver or the folds.")
rep("the clock shared by recording and trial table, the stored rejection masks, and recordings deposited\ntwice.","the clock shared by recording and trial table, the stored rejection masks, the electrode positions\nagainst those the paper's code uses, and recordings deposited twice.")
rep("about 39 minutes.","about 55 minutes.")
rep("about 34 minutes.\n","about 25 minutes.\n- `component_search.ipynb`: the search for the number of principal components, about 30 minutes.\n")
open(P,'w').write(s)
P=E+'entry.yaml'; s=open(P).read(); rep("runtime_minutes: 39","runtime_minutes: 55"); rep("runtime_minutes: 34","runtime_minutes: 25"); open(P,'w').write(s)
open('questions/rockhill-2023.yaml','w').write('''# Questions from attempt rockhill-2023-01 (author, 2027-01-02) about the claims file
# claims/rockhill-2023.yaml, asked under docs/protocol.md, Author, step 1.6, after verification round 1.
# The attempt applied the criterion as written.
dataset: openneuro:ds004473
paper: doi:10.1088/1741-2552/acae0a
questions:
- claim: table1-response-times
  asked: 2027-01-02
  question: The criterion describes reading (a) as "all trials with a response time, as the code has
    it", and keeps the mean over all trials as a variant that does not decide. The code averages the
    column RT over every row it keeps, including rows with no key press, which are stored with a
    response time of 0. Table 1 holds the mean over every row for all eight patients, Subject 11
    included, without the cut to 153 trials. Should the mean over every row of the behavioral table
    be a reading of its own for this claim?
  passage: Table 1, column Response Time, Subject 11, "0.595" with an SD of 0.485; in the code,
    -1_convert_to_bids.py, np.mean(df['RT']) and np.std(df['RT']) after df = df[:153] for Subject 11.
  why: Under the three readings of the criterion seven of eight means match and the claim is partially
    reproduced. Over every row all eight means and all eight SDs match (Subject 11, 0.595 s with an SD
    of 0.485 s, where the first 153 trials give 0.875 s), and it would be reproduced.
''')
E
python3 $TMPDIR/edit7.py; rm $TMPDIR/dev/B*.pkl; python3 $TMPDIR/dev.py $TMPDIR; python tools/entry.py check entries/rockhill-2023 | tail -5
sed -n 60,175p questions/README.md | head -5; python - <<'E'
import yaml
p='attempts/rockhill-2023-01.yaml'; s=open(p).read(); d=yaml.safe_load(s)
for w in (98,99,100): print(w, yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)==s)
E
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; V=executed/rockhill-2023/.venv/bin; date -u; $V/python -m nbconvert --to notebook --execute --allow-errors --ExecutePreprocessor.timeout=7000 --output out_bipolar_reference.ipynb bipolar_reference.ipynb 2>&1 | tail -1; date -u; python3 $TMPDIR/src.py out_bipolar_reference.ipynb 6 7 o | head -20
```

```
0 error(s)
98 False
99 False
100 False
```

```
Sat Jan  2 02:56:18 UTC 2027
[NbConvertApp] Writing 47786 bytes to out_bipolar_reference.ipynb
Sat Jan  2 03:09:36 UTC 2027
##### [6] code ['claim:bipolar-reference-similar-count'] id=b3a269c8
>> split 0, O1 (a): average 344 of 925 (37.2%), bipolar 258 of 769 (33.6%); bipolar against average, (a) count -25.0%, (b) percentage -9.8% -> reproduced
split 0, O1 (b): average 350 of 978 (35.8%), bipolar 275 of 822 (33.5%); bipolar against average, (a) count -21.4%, (b) percentage -6.5% -> reproduced
split 1, O1 (a): average 372 of 925 (40.2%), bipolar 280 of 769 (36.4%); bipolar against average, (a) count -24.7%, (b) percentage -9.5% -> reproduced
split 1, O1 (b): average 385 of 978 (39.4%), bipolar 291 of 822 (35.4%); bipolar against average, (a) count -24.4%, (b) percentage -10.1% -> partially_reproduced
split 2, O1 (a): average 312 of 925 (33.7%), bipolar 262 of 769 (34.1%); bipolar against average, (a) count -16.0%, (b) percentage +1.0% -> reproduced
split 2, O1 (b): average 317 of 978 (32.4%), bipolar 266 of 822 (32.4%); bipolar against average, (a) count -16.1%, (b) percentage -0.2% -> reproduced
split 3, O1 (a): average 403 of 925 (43.6%), bipolar 253 of 769 (32.9%); bipolar against average, (a) count -37.2%, (b) percentage -24.5% -> partially_reproduced
split 3, O1 (b): average 420 of 978 (42.9%), bipolar 259 of 822 (31.5%); bipolar against average, (a) count -38.3%, (b) percentage -26.6% -> not_reproduced
split 4, O1 (a): average 352 of 925 (38.1%), bipolar 298 of 769 (38.8%); bipolar against average, (a) count -15.3%, (b) percentage +1.8% -> reproduced
split 4, O1 (b): average 361 of 978 (36.9%), bipolar 305 of 822 (37.1%); bipolar against average, (a) count -15.5%, (b) percentage +0.5% -> reproduced

mean accuracy, movement and null: {'average': (0.616, 0.507), 'bipolar': (0.613, 0.509)}
null above its own threshold: {'average': '0.97%', 'bipolar': '1.04%'} ; thresholds {'average': 0.63, 'bipolar': 0.638}

per patient, split 0, O1 (a)
       average             
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit8.py <<'E'
import json
E='entries/rockhill-2023/'
B=E+'bipolar_reference.ipynb'; nb=json.load(open(B)); C=nb['cells']
i=[k for k,c in enumerate(C) if ''.join(c['source']).startswith('**Result:')][0]
C[i]['source']=["**Result: reproduced.** With a bipolar reference 258 of 769 channels (33.6%) are significant, against 344 of 925 (37.2%) with the average reference. The percentage is 9.8% lower, just within the 10% allowed, and 6.5% lower with the excluded contacts kept. The count is 25% lower, as there are fewer channels. Over the five splits the percentage differs by -9.8, -9.5, +1.0, -24.5 and +1.8%, so one split gives a partial result. The tolerance is an assumption."]
for c in C:
    if 'compute' in c['metadata'].get('tags',[]): t=''.join(c['source']); assert 'About 16 minutes.' in t; c['source']=t.replace('About 16 minutes.','About 30 minutes.').splitlines(True)
json.dump(nb,open(B,'w'),indent=1,ensure_ascii=False); open(B,'a').write('\n')
for p,a,b in ((E+'seeg.py','j % 40 == 30','j % 120 == 30'),(E+'seeg.py','every 40th fit','every 120th fit'),(E+'README.md','bipolar reference, about 25 minutes','bipolar reference, about 30 minutes'),(E+'entry.yaml','runtime_minutes: 25','runtime_minutes: 30')):
    s=open(p).read(); assert s.count(a)==1,(p,a); open(p,'w').write(s.replace(a,b))
E
python3 $TMPDIR/edit8.py && python tools/entry.py check entries/rockhill-2023 && grep -rn "TODO\|—\|\brather\b" entries/rockhill-2023/*.ipynb entries/rockhill-2023/seeg.py entries/rockhill-2023/README.md questions/rockhill-2023.yaml | head; rm -rf entries/rockhill-2023/__pycache__; git status --short | grep -v "^?? \.\|scripts"; executed/rockhill-2023/.venv/bin/python -c "
import ast;ast.parse(open('entries/rockhill-2023/seeg.py').read())"; sed -n 1,60p entries/rockhill-2023/README.md | tail -18; date -u
```

```
0 error(s)
 M entries/rockhill-2023/README.md
 M entries/rockhill-2023/bipolar_reference.ipynb
 M entries/rockhill-2023/entry.yaml
 M entries/rockhill-2023/reproduce_rockhill_2023.ipynb
 M entries/rockhill-2023/seeg.py
?? entries/rockhill-2023/component_search.ipynb
?? questions/rockhill-2023.yaml
| Locked to the cue, features are more spread in time | Partially reproduced |
| A bipolar reference gives a similar number of significant contacts | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Several outcomes rest on thresholds the paper does not give, and nine change with the random split, the
random start of the PCA solver or the folds. The [attempt record](../../attempts/rockhill-2023-01.yaml) marks them and lists the differences from the
paper's method and the problems found in the dataset.

Checks made on the data: units, sampling rate, trial counts, response times against the event files,
the clock shared by recording and trial table, the stored rejection masks, the electrode positions
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; time python tools/entry.py all entries/rockhill-2023; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/record.py <<'E'
import yaml,re
p='attempts/rockhill-2023-01.yaml'; d=yaml.safe_load(open(p)); O={o['claim']:o for o in d['outcomes']}
old_pc="Principal components are computed exactly, where the code uses scikit-learn's unseeded randomized solver."
new_pc="The randomized PCA solver, which the code leaves unseeded, takes its random state from the seed of fig3-accuracy-above-null. Seeds 1 to 4 change it together with the split."
n=0
for o in O.values():
    dv=o.get('deviations',[])
    for i,x in enumerate(dv):
        if x==old_pc: dv[i]=new_pc; n+=1
        if x.startswith('The label is the closest gray matter label') and o['claim'].startswith('fig9') and 'delta' not in o['claim']:
            dv[i]=x+' The fewest and most contacts any choice could give are shown in the cell sanity-label-choice and do not change the outcome.'
print('replaced',n)
def S(c,**k): O[c].update(k)
def notes(c,t): O[c]['notes']=t
notes('table1-response-times',O['table1-response-times']['notes']+" The criterion describes reading (a) as what the code does, but the code averages every row it keeps, with 0 for rows without a key. A question on this is in questions/rockhill-2023.yaml.")
o=O['pca-optimal-components']; o.pop('blocked_by')
o.update(outcome='not_reproduced',notebook='component_search.ipynb',output='claim:pca-optimal-components',measured=65,
 notes="The smoothed validation accuracy is highest with 65 components for the contacts drawn with the claim's seed, outside the 45 to 55 allowed. By seed the maximum is at 65, 25, 37, 37 and 40. The curve is nearly flat. It stays within 0.01 of its highest value from 14 to 126 components and is 0.002 below it at 50. The authors' stored search, on the code's own draw of contacts, is highest at 46, within tolerance, and the stored analysis used 46. Resampling the contacts moves the maximum between 18 and 111 (95%) for the claim's draw and between 25 and 378 for the stored search, so five contacts per patient do not fix its position. Question for the paper's authors, does the 50 come from another run of the search, whose stored copy gives 46?",
 deviations=["The five contacts per patient are drawn with the claim's seed, and with four more seeds. The code's draw (seed 33) is that of the authors' stored search, which is shown and does not decide.",
  "Under seeds 1 to 4 every third number of components is fitted, to keep the run short. Under the claim's seed every number is.",
  "Above 20 components the SVM is solved with an interior-point method in place of scikit-learn's SVC, for speed. The notebook repeats a sample of the fits with SVC and counts the predictions that differ.",
  "Trials with the wrong key or no key are excluded, as the Methods (Task) say. The published code and its stored results keep them.",
  "The randomized PCA solver, which the code leaves unseeded, has a random state from the claim's seed for each contact."])
O['pca-optimal-components']={k:o[k] for k in ('claim','outcome','notebook','output','measured','notes','deviations')}
S('pca-variance-explained',measured=60.4); notes('pca-variance-explained',"Fifty components explain 60.4 +/- 11.8% of the variance over 925 contacts, 61.0 +/- 12.1% over 978 and 60.6 +/- 11.0% over the five contacts per patient of the claim's seed, against 60.2 +/- 11.8% in the paper. All are within tolerance.")
notes('fig3-accuracy-above-null',"Mean accuracy is 0.616 for movement and 0.507 for the null over 925 contacts (p = 3e-142), and 0.613 against 0.506 over 978. All five splits give p below 0.001. In seven patients the difference is present alone; in Subject 12 it is not (p = 0.74). Over the five splits the movement mean is 0.615 to 0.627 and the null mean 0.499 to 0.508 (925 contacts).")
S('fig3-significant-contacts',measured=37.2); notes('fig3-significant-contacts',"344 of 925 contacts (37.2%) are significant, two contacts short of the tolerance around 41.5% (37.35 to 45.65%), and 350 of 978 (35.8%). Both are far above the 1% of the null. The outcome is fragile. By seed (split and PCA solver together) it is 37.2, 40.2, 33.7, 43.6 and 38.1% of 925, and 35.8, 39.4, 32.4, 42.9 and 36.9% of 978. On the paper's split alone, five random states of the solver give 37.2, 38.6, 37.8, 37.1 and 41.0% of 925, and exact components 36.2%. On the code's trials, which include wrong keys and missed trials, the paper's split gives 42.3%, within tolerance, and the authors' stored accuracies give 382 contacts (41.3%). Table 1's Events Used equal the number of trials with photodiode timing in all eight patients, so the paper's figure was probably made with those trials. A null per patient gives 407 contacts (44.0%). The counts per patient run from 97 in Subject 1 to 3 in Subject 12. Question for the paper's authors, were trials with a wrong key or no key left in the classification, as the code and the stored epochs have it, or excluded as the Methods say?")
notes('fig3-accuracy-distribution-unimodal-skewed',"Skewness is 0.56 over 925 contacts and 0.59 over 978, and the dip test does not reject one mode (p = 0.96 and 1.00), under all seeds. The use of the dip test is an assumption. Seven contacts are above 0.9. Over the seeds skewness is 0.55 to 0.65 and the dip test p 0.85 or more.")
notes('fig4-accuracy-by-lobe',"Mean accuracy is 0.812 in sensorimotor, 0.644 in frontal and 0.590 in temporal contacts, and the order is the same under both averages, both lobe lists and all five splits. Sensorimotor cortex has 12 contacts, from three patients (Subjects 2, 5 and 9).")
notes('fig4-temporal-coverage-and-significance',"Temporal areas have 302 contacts against 118 frontal and 12 sensorimotor ones, and the lowest mean accuracy of the three, yet 67 of 285 temporal contacts (23.5%) are significant against 1% by chance. Both lobe lists and all splits agree. The significant ones come from all eight patients.")
S('fig6-csp-svm-correlation',measured=0.927); notes('fig6-csp-svm-correlation',"r = 0.927 (p = 9.1e-04) with the 925 contacts and 0.933 (p = 7.0e-04) with all, against 0.966 in the paper. Under all five seeds r is within tolerance with p below 0.001 in at least one contact set; under one seed p is 0.0011 with the 925. The mean CSP score also follows the share of significant contacts (r = 0.933), and leaving out any one patient keeps r at 0.899 or above. Over the seeds r is 0.922 to 0.976. The stored results give 0.963.")
notes('fig6-csp-features-match-svm',"The mean CSP map correlates at 0.915 with the cluster map and at 0.846 with the coefficient map, so only the first reaches 0.9. Leaving out Subjects 11 and 12 changes little, and all seeds agree. The measure and its threshold are assumptions. Over the seeds r is 0.806 to 0.857 with map a and 0.907 to 0.916 with map b. Question for the paper's authors, how were the features of Figures 6, 7 and 8 compared?")
notes('fig7-sub1-lpm1',"All five parts hold under every seed. A negative cluster covers 0.83 of the pre-movement beta box and the whole voltage row, the low-beta rebound is positive in the coefficients but in no positive cluster, the accuracy (0.888) ranks ninth, and the label is white matter. Over the seeds the rank is 9, 20, 7, 1 and 5, where 20 is the last that counts. Much of the rebound (0.45 of its box) does exceed the null of the coefficients, so it is not significant by the cluster test only.")
S('fig8-svm-clusters-agree',outcome='partially_reproduced',seed_sensitive=True); notes('fig8-svm-clusters-agree',"The correlations are 0.829 for the proportion of contacts, 0.658 for the direction and 0.535 for the mean accuracy. None reaches the 0.9 assumed for almost exact, and all reach the 0.5 of a partial result, the last by little. By seed the third correlation is 0.535, 0.429, 0.456, 0.511 and 0.464, so three of the five seeds give not reproduced. With one null quantile over all points it is 0.617 and with all 978 contacts 0.547, both partial. The overlap of the two sets of points per contact has a median Dice value of 0.523. Under every reading and seed the correspondence is not almost exact by the measure assumed here. Question for the paper's authors, how was the correspondence of the two analyses judged, and was the null threshold of the coefficients taken per time-frequency point, as in the Results, or over all points, as in the code?")
dv=O['fig8-svm-clusters-agree']['deviations']; i=[k for k,x in enumerate(dv) if x.startswith('Assumed that the null quantile')][0]
dv[i]='Assumed that the null quantile is taken per time-frequency point over the 925 contacts, as the Results (Time-Frequency Dependencies, paragraph 3) say, "at that particular time-frequency point". The code\'s pooled quantile, and the 978 contacts, give the same outcome at the claim\'s seed.'
notes('fig8ab-delta-alpha-beta-prominent',"In both maps and both summaries delta, alpha and beta are above the frequencies over 30 Hz, for instance 0.67, 0.61 and 0.40 against 0.09 for the means of map b. All seeds and both nulls agree. Pre-movement alpha ranks first of 102 row halves in map b and seventh in map a. Delta after the keypress ranks 15th and seventh, and the voltage row 45th and second.")
notes('fig8ab-alpha-most-contacts',"Pre-movement alpha is above every beta box and the gamma box in both maps under every reading and seed, with a peak of 0.78 against 0.64 in map a and 1.00 against 0.59 in map b. In map a delta (0.91) and the voltage row (1.00) have higher peaks than alpha, so alpha is the most widespread of the oscillations compared, not of all features.")
notes('fig8ab-gamma-fewer-locations',"Gamma is below beta in every map, reading and summary, for instance 0.15 against 0.42 for the boxes in map b. All five seeds agree.")
notes('fig8cd-consistent-directions',"All five directions hold in both maps and with both sets of boxes. In map c the share of positive contacts is 0.27 for beta before the keypress, 0.66 and 0.72 for low and high beta after it, 0.80 for gamma and 0.96 for delta. Delta has the highest share of the seven boxes. All five seeds agree.")
notes('fig8cd-alpha-mixed-direction',"The share of positive contacts in pre-movement alpha is 0.485 in map c and 0.553 in map d, closer to 0.5 than any of the boxes compared, under every seed. By the one third rule, alpha increases in 124 significant contacts and decreases in 90, and the increases lie in 20 labels and the decreases in 18. The range of 0.4 to 0.6 is an assumption. Over the seeds the share is 0.485 to 0.550 in map c and 0.523 to 0.577 in map d. Question for the paper's authors, how near to equal is about as many?")
notes('fig8ef-beta-gamma-highest-accuracy',"Beta and gamma are above alpha in both maps under every reading, but by little. For the bands over the whole epoch map e gives 0.738 for alpha, 0.742 for beta and 0.758 for gamma, and map f 0.730, 0.737 and 0.790. The paper gives no test. Under seed 4 readings (b) and (c) are partially reproduced; under the others all three readings are reproduced.")
notes('fig9-beta-desynchronization-frontal',"Among significant contacts a beta decrease before the keypress is found in 7 sensorimotor and 8 inferior frontal contacts, and in 1 contact of the superior frontal label or 5 with the middle frontal labels. Every reading and seed gives contacts in all three groups, and so does any choice between several labels (at least 5, 7 and 1). The superior frontal label rests on one contact of Subject 9, and the rostral middle frontal contacts are all from Subject 1.")
notes('fig9-gamma-more-frontal-less-temporal',"Gamma is more frontal than the beta decrease (8 of 19 labelled contacts against 15 of 46, 0.42 and 0.33), but it is not less temporal (5 of 19 against 10 of 46, 0.26 and 0.22). Every reading gives this at the claim's seed. When sensorimotor contacts are counted as frontal the difference is small (0.53 and 0.48), and it would be not reproduced under two of the other four seeds; the reading with sensorimotor apart gives the same outcome under all five. The two measures always order gamma and beta alike, as the second is the first divided by a constant of the lobe. The numbers are small, and 23 of the 30 gamma contacts are from Subject 2. With gamma at 70 to 140 Hz, or with all contacts, the outcome is the same.")
notes('fig9-alpha-distribution',"Alpha changes before the keypress in 48 prefrontal, 8 sensorimotor, 5 middle temporal, 19 subcortical and 7 parietal significant contacts. Every reading and seed finds contacts in all five groups, and so does any choice between several labels. Over all 925 contacts the sensorimotor ones are mostly decreases, the prefrontal ones mostly increases.")
notes('fig9-erp-distribution',"Four of the six combinations occur. Frontal areas have both signs (9 positive, 4 negative), parietal areas have one negative and no positive contact, and superior temporal cortex has three positive and no negative. Counting postcentral as parietal adds no positive contact. Under one other seed the single parietal contact is lost and only three combinations occur. By seed, 4, 4, 3, 4 and 4 of the six combinations occur. With the labels the code's function finds, two positive contacts are parietal and five combinations occur, the same outcome.")
notes('fig9-delta-almost-all-areas',"Delta increases in 28 of the 31 labels (90%) that have any feature, when all 925 contacts are used, which just reaches the 90% assumed. All seeds agree. The labels without an increase include precentral, with 9 contacts; the other labels with five or more contacts all have one. Of all sampled labels, 26 of 32 (81%) have an increase in a significant contact and 28 of 32 (88%) in any contact; of the labels with any feature, 26 of 29 (just under 90%) and 28 of 31. Question for the paper's authors, which areas are meant by almost all, and out of how many?")
notes('fig10-distinct-anatomy-per-feature',"No two of the nine features have the same set of labels, under both readings, all seeds and with gray matter only. The test is weak. The median overlap (Jaccard) between two features is 0.43 and the highest 0.78, between the delta and the alpha increase.")
S('fig11-cue-locked-more-smeared',outcome='partially_reproduced'); notes('fig11-cue-locked-more-smeared',"At half the map's maximum the cue map is no wider in time than the movement map (446 samples in both), and at half of each row's maximum it is slightly wider, 769 against 756. Over 1 to 30 Hz it is wider by both measures, by 7 and 29 samples. By seed, cue minus movement in samples per row is about 0, -15, -16, 95 and -30 by measure (a) and 13, -3, -32, 0 and 30 by (b). One of the other four seeds gives reproduced, one partially reproduced and two not reproduced. The measures are assumptions. Question for the paper's authors, how was the temporal spread compared?")
notes('bipolar-reference-similar-count',"With a bipolar reference 258 of 769 channels (33.6%) are significant, against 344 of 925 (37.2%) with the average reference. The percentage is 9.8% lower, just within the 10% allowed, and 6.5% lower with the excluded contacts kept. The count is 25% lower, as there are fewer channels. Over the five splits the percentage differs by -9.8, -9.5, +1.0, -24.5 and +1.8%, so one split gives a partial result. The tolerance is an assumption. Question for the paper's authors, how many channels were significant with the bipolar reference, and out of how many?")
F=d['findings']
def fsub(i,a,b): assert a in F[i]['statement'],(i,F[i]['statement']); F[i]['statement']=F[i]['statement'].replace(a,b)
fsub(5,"40.9%","42.3%"); fsub(5,"without these trials 36.4%","without these trials 37.2%")
fsub(6,"over the 153 trials with a key it is 0.875 s.","over the 153 trials with a key, to which the published code cuts this patient, it is 0.875 s.")
F.append({'kind':'methods_unavailable','statement':"Question for the authors on the number of principal components. The stored search (n_components_dist.npz) has its maximum at 46, and the stored analysis used 46, where the paper states 50. Does the 50 come from another run? In the stored search the smoothed accuracy is within 0.01 of its maximum from 12 to 157 components."})
# verification, round 1
T='transcripts/rockhill-2023/verifier-1-report.md'; rep=open(T).read(); tab={}
for l in rep.splitlines():
    m=re.match(r'\| ([a-z0-9-]+) \| (\w+)[^|]*\| (.+) \|$',l)
    if m and m[1] in O: tab[m[1]]=(m[2],m[3])
assert len(tab)==35,len(tab)
M="No change of outcome. The numbers are new, as the PCA now uses the randomized solver of M5 with the protocol's seeds."
extra={'contacts-analyzed':" (Problem 9) O1 in the claims file explains 925 as 979 - 54. One excluded contact, sub-12_LSTGPH6, is already a bad channel, and sub-10_LAH10 is bad and has no position. The actual arithmetic is 978 - 53 = 925.",
'table1-response-times':" (Problem 6) The criterion calls reading (a) \"all trials with a response time, as the code has it\". The code averages every row, including no-key rows stored as RT 0. The published mean therefore comes from rows with no response. This is worth reporting to the authors.",
'pca-optimal-components':" (Problem 1) The stated reason is a scheduling limit and not a size limit. The code's own draw could have been run, and the archive also holds the authors' own search, which is never opened.",
'fig3-accuracy-above-null':" (Problem 10) The clock check does not verify Subject 12. The notebook says so. Subject 12 adds 1 significant contact of 104.",
'fig3-significant-contacts':" (Problem 2) Exact PCA replaces the randomized solver of M5, and its effect is checked on one contact only. The claim misses its tolerance by about 9 contacts of 925, so solver noise could change the outcome. (Problem 3) Excluding wrong-key and no-key trials follows the Methods and M2, so the choice is legitimate. On the code's trials the result is 378 of 925 (40.9%), within tolerance, and so are four of the five splits. The partial outcome should be reported with this.",
'fig4-accuracy-by-lobe':" (Problem 7) The code breaks ties between labels by distance on the template brain. This variant was not run and this is not stated.",
'fig5-unlabelled-contacts':" (Problem 11) Electrode positions are assumed to match the segmentation. They come from the ACPC electrode table, while the code uses the positions in info.fif. No comparison is shown.",
'fig6-csp-beta-five-patients':" (Problem 5) Seed 2 gives reproduced.",'fig6-csp-alpha-four-patients':" (Problem 5) Seeds 1 and 3 give reproduced.",
'fig8-svm-clusters-agree':" (Problem 4) The third correlation is 0.498 against a limit of 0.5. The pooled null quantile gives 0.540 and the 978 contacts 0.505, both partial. M7 makes the per-point quantile the main one, so I keep not_reproduced. \"Almost exact\" fails in every reading.",
'fig8ef-beta-gamma-highest-accuracy':" (Problem 5) Seed 3 gives partial.",
'fig9-beta-desynchronization-frontal':" (Problem 7) Claims that rest on single contacts, such as superior frontal beta (n = 1), were not checked with the code's choice between labels.",
'fig9-gamma-more-frontal-less-temporal':" (Problem 8) The two measures are the same test, as measure (b) is measure (a) divided by a constant per lobe. Also, 24 of the 31 significant gamma contacts come from Subject 2.",
'fig9-erp-distribution':" (Problem 5) Seed 2 gives not reproduced.",'fig11-cue-locked-more-smeared':" (Problem 5) Seed 2 gives not reproduced and seed 3 gives partial.",
'bipolar-reference-similar-count':" (Problem 5) Split 2 gives partial and split 3 gives not reproduced."}
resp={c:"No change." for c in ('table1-task-accuracy','table1-events-used')}
resp.update({'contacts-analyzed':"No change. The count of 978 less 53 is in the output and in the findings. It explains the code and does not bear on a reading of the paper, so no question was asked.",
'table1-response-times':"No change of outcome. The conclusion now says what the code averages, the finding on Table 1 names the code's cut, and a question for a reader is in questions/rockhill-2023.yaml.",
'pca-optimal-components':"Changed from blocked to not_reproduced. The search was run in a new notebook, component_search.ipynb, with every number of components for the claim's draw and every third under four more seeds. The maximum is at 65. The authors' stored search is opened and its maximum recomputed (46). The outcome is new and was not seen by the verifier.",
'pca-variance-explained':M,'fig3-accuracy-above-null':M,
'fig3-significant-contacts':"No change of outcome. The randomized solver of M5 is now the one used, written so that it gives scikit-learn's result for the same random state (shown). The notebook gives the count for all contacts under five random states of the solver on the paper's split (37.1 to 41.0%) and with exact components (36.2%). The result is now 344 of 925 (37.2%), two contacts short of the tolerance. The conclusion calls it fragile and gives the result on the code's trials (42.3%) and the match of Table 1 to them.",
'fig3-accuracy-distribution-unimodal-skewed':M,'fig4-accuracy-by-lobe':M+" The template is not in the dataset, so the code's choice cannot be run. The record and the summary said so. The notebook now counts the contacts with more than one gray matter label (144 of 925).",
'fig4-temporal-coverage-and-significance':M,'fig5-unlabelled-contacts':"No change of outcome. The comparison was added. The two sets of positions agree to 0.0000 mm in all eight patients.",
'fig6-csp-beta-five-patients':"No change. The outcome was already marked seed_sensitive and assumed, and the notes give the number under each seed.",'fig6-csp-alpha-four-patients':"No change. The outcome was already marked seed_sensitive and assumed, and the notes give the number under each seed.",
'fig6-csp-subjects-11-12-not-classified':"No change.",'fig6-csp-svm-correlation':M,'fig6-csp-features-match-svm':M,'fig7-sub1-lpm1':M,'fig7-sub5-rpls4':"No change of outcome or of the cluster results. The coefficient map now rests on the randomized PCA.",'fig7-sub10-lacing6':"No change of outcome or of the cluster results. The coefficient map now rests on the randomized PCA.",
'fig8-svm-clusters-agree':"Changed from not_reproduced to partially_reproduced. With the randomized solver that M5 names, the third correlation is 0.535 at the claim's seed with the per-point quantile, above the 0.5 of a partial result. The criterion is applied as written. The outcome is now marked seed_sensitive, as three of the other four seeds give 0.429 to 0.464. Almost exact still fails in every reading. The verifier's outcome was given on the earlier numbers.",
'fig8ef-beta-gamma-highest-accuracy':M+" The conclusion and the notes name the one seed that now gives partial (seed 4), and the outcome is marked seed_sensitive.",
'fig9-beta-desynchronization-frontal':M+" The notebook now gives the fewest and most contacts per group under any choice between several labels. All three groups keep at least one.",
'fig9-gamma-more-frontal-less-temporal':M+" The conclusion now says that the two measures cannot disagree, and that 23 of the 30 gamma contacts are from Subject 2.",
'fig9-alpha-distribution':M+" Any choice between several labels leaves contacts in all five groups.",
'fig9-erp-distribution':M+" The outcome was already marked seed_sensitive. With the labels of the code's function five of the six combinations occur, the same outcome.",
'fig11-cue-locked-more-smeared':"Changed from reproduced to partially_reproduced. With the randomized solver that M5 names, the cue map is wider by measure (b) only. The outcome stays marked seed_sensitive, and the conclusion gives the result of the other seeds. The verifier's outcome was given on the earlier numbers.",
'bipolar-reference-similar-count':M+" The percentage is now 9.8% below that of the average reference, just within the 10%. The outcome was already marked seed_sensitive. One split gives partial and none not reproduced."})
res=[]
for o in d['outcomes']:
    c=o['claim']; v,r=tab[c]
    res.append({'claim':c,'agrees':c!='pca-optimal-components','outcome':v,'reason':r.replace('−','-').replace('`','')+extra.get(c,''),'response':resp.get(c,M)})
d['outcomes']=[O[o['claim']] for o in d['outcomes']]
import datetime
d['verifications']=[{'date':datetime.date(2027,1,2),'kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 'reviewed':"Round 1. The first executed notebooks with the conclusion cells and the summary removed, the helper module and the claims file, with the paper. The verifier decided each outcome from the printed outputs. All 35 were those of the record at that time, but it did not accept too_large as the reason for blocking pca-optimal-components. It compared the SVM with scikit-learn, the cluster test with MNE and the AUC with scikit-learn on synthetic data, compared the parameters with the linked code, and found no leakage. It did not download the dataset or re-run the notebooks, and had no figures. Where it asked for outputs that could be made, they were added (the component search, the solver's effect over all contacts, the contacts with more than one label, the agreement of electrode positions). The template brain's segmentation is not in the dataset, so the code's choice of label is bounded and not run. Cell numbers in its reasons are those of the stripped copy. In the response to round 1 the PCA was changed from exact components to the randomized solver of M5, which moved most numbers a little and two outcomes. The bipolar notebook now uses one linear-algebra thread per process, as the main one did. Its report is transcripts/rockhill-2023/verifier-1-report.md.",
 'results':res}]
open(p,'w').write(yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True))
from collections import Counter; print(Counter(o['outcome'] for o in d['outcomes']),sum(bool(o.get('seed_sensitive')) for o in d['outcomes']))
E
python $TMPDIR/record.py; date -u; git diff --stat; python - <<'E'
import json,yaml
from jsonschema import Draft202012Validator as V
import datetime
d=yaml.safe_load(open('attempts/rockhill-2023-01.yaml'))
j=json.loads(json.dumps(d,default=str))
print([e.message[:200] for e in V(json.load(open('schemas/attempt.schema.json'))).iter_errors(j)][:5])
E
```

```
Sat Jan  2 03:10:43 UTC 2027
Installed kernelspec registry-rockhill-2023 in executed/rockhill-2023/.venv/share/jupyter/kernels/registry-rockhill-2023
0 error(s)
pass  reproduce_rockhill_2023.ipynb  (3188 s)
pass  bipolar_reference.ipynb  (1700 s)
pass  component_search.ipynb  (1728 s)

real	110m38.122s
user	397m50.454s
sys	8m31.356s
Sat Jan  2 05:01:22 UTC 2027
```

```
replaced 26
Counter({'reproduced': 24, 'partially_reproduced': 9, 'not_reproduced': 2}) 9
Sat Jan  2 05:01:22 UTC 2027
 attempts/rockhill-2023-01.yaml                     | 1118 +++++++++++++-------
 entries/rockhill-2023/README.md                    |   23 +-
 entries/rockhill-2023/bipolar_reference.ipynb      |    9 +-
 entries/rockhill-2023/entry.yaml                   |    7 +-
 .../rockhill-2023/reproduce_rockhill_2023.ipynb    |  152 ++-
 entries/rockhill-2023/seeg.py                      |  289 ++++-
 6 files changed, 1074 insertions(+), 524 deletions(-)
[]
```

**Agent**

All three notebooks passed in 111 minutes, with about 25 minutes left. Checking that the final outputs match the development numbers behind the conclusions, and looking at the final plots.

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp2.py <<'E'
import json,sys
def outs(p):
    d={}
    for i,c in enumerate(json.load(open(p))['cells']):
        if c['cell_type']=='code':
            k=(c['metadata'].get('tags') or [c['id']])[0]
            d[k]=''.join(''.join(o.get('text','')) for o in c.get('outputs',[]))
    return d
D=sys.argv[1]+'/dev/'
for n,f in (('reproduce_rockhill_2023','out_main'),('bipolar_reference','out_bipolar_reference'),('component_search','out_component_search')):
    a,b=outs(f'executed/rockhill-2023/{n}.ipynb'),outs(D+f+'.ipynb'); print(n)
    for k in a:
        if k!='compute' and a[k]!=b.get(k):
            s=set(b.get(k,'').splitlines()); print('  differs',k,[l for l in a[k].splitlines() if l not in s][:12])
E
python $TMPDIR/cmp2.py $TMPDIR; python tools/entry.py check entries/rockhill-2023; python tools/entry.py run entries/rockhill-2023 | tail -2; rm -rf entries/rockhill-2023/__pycache__
python - <<'E'
import json,base64,os
T=os.environ['TMPDIR']
for f,t in (('reproduce_rockhill_2023','claim:fig3-significant-contacts'),('bipolar_reference','claim:bipolar-reference-similar-count'),('component_search','claim:pca-optimal-components')):
    for c in json.load(open(f'executed/rockhill-2023/{f}.ipynb'))['cells']:
        if t in c['metadata'].get('tags',[]):
            for o in c['outputs']:
                if 'image/png' in o.get('data',{}): open(f'{T}/final_{f}.png','wb').write(base64.b64decode(o['data']['image/png']))
E
ls tests scripts | head; grep -n "—\|\brather\b" attempts/rockhill-2023-01.yaml | head; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/final_reproduce_rockhill_2023.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/final_bipolar_reference.png"
}
```

```
reproduce_rockhill_2023
  differs sanity ["EDF units: {'On/Off', 'uV'}"]
bipolar_reference
  differs claim:bipolar-reference-similar-count ['split 0, O1 (a): average 343 of 925 (37.1%), bipolar 258 of 769 (33.6%); bipolar against average, (a) count -24.8%, (b) percentage -9.5% -> reproduced', 'split 0, O1 (b): average 349 of 978 (35.7%), bipolar 275 of 822 (33.5%); bipolar against average, (a) count -21.2%, (b) percentage -6.2% -> reproduced', 'split 1, O1 (a): average 371 of 925 (40.1%), bipolar 280 of 769 (36.4%); bipolar against average, (a) count -24.5%, (b) percentage -9.2% -> reproduced', 'split 1, O1 (b): average 384 of 978 (39.3%), bipolar 291 of 822 (35.4%); bipolar against average, (a) count -24.2%, (b) percentage -9.8% -> reproduced', 'split 2, O1 (a): average 314 of 925 (33.9%), bipolar 262 of 769 (34.1%); bipolar against average, (a) count -16.6%, (b) percentage +0.4% -> reproduced', 'split 2, O1 (b): average 318 of 978 (32.5%), bipolar 266 of 822 (32.4%); bipolar against average, (a) count -16.4%, (b) percentage -0.5% -> reproduced', 'split 3, O1 (a): average 412 of 925 (44.5%), bipolar 253 of 769 (32.9%); bipolar against average, (a) count -38.6%, (b) percentage -26.1% -> not_reproduced', 'split 3, O1 (b): average 419 of 978 (42.8%), bipolar 259 of 822 (31.5%); bipolar against average, (a) count -38.2%, (b) percentage -26.5% -> not_reproduced', 'split 4, O1 (a): average 353 of 925 (38.2%), bipolar 298 of 769 (38.8%); bipolar against average, (a) count -15.6%, (b) percentage +1.5% -> reproduced', 'split 4, O1 (b): average 362 of 978 (37.0%), bipolar 305 of 822 (37.1%); bipolar against average, (a) count -15.7%, (b) percentage +0.2% -> reproduced', "mean accuracy, movement and null: {'average': (0.615, 0.507), 'bipolar': (0.613, 0.509)}", '12           2      104           2       84']
component_search
  differs sanity ["predictions of validation trials compared between the SVM solver used here and scikit-learn's SVC: 102311, differing 65 (0.06%)"]
0 er
[... 13 more lines not kept]
```

Result: no output.

Result: no output.

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
1. **Primary Request and Intent**
   I am the author of reproduction attempt `rockhill-2023-01` (entry `entries/rockhill-2023`, repo ` branch `attempt/rockhill-2023`). The task is the revision after verification **round 1**, following docs/protocol.md step 6 ("Hand over for verification"), using `transcripts/rockhill-2023/verifier-1-report.md`. Required:
   - For each point in the report, fix it or say why not. Add the outputs and plots it asked for, and look at each plot added or changed.
   - Re-run with `python tools/entry.py all entries/rockhill-2023` and make every conclusion match the new numbers.
   - Record the round under `verifications` in `attempts/rockhill-2023-01.yaml`.
   - Put claims-file misreadings in `questions/rockhill-2023.yaml`, and do not change claims.
   - Do not commit or push.
   - The final message is a short report: what changed in the outcomes, what was added or corrected, and anything not done and why.

2. **Key Technical Concepts**
   - Gram-matrix (inner-product) implementation of scikit-learn's randomized PCA, linear SVM, cluster permutation test, CSP, FreeSurfer labels.
   - `entry.py` rules: each notebook must take under 60 min. The `.clean-run.json` stamp depends on a hash of every entry file, so **any edit to a file under `entries/rockhill-2023/` invalidates the executed copies, and there is no time left to re-run (about 1 h 51 min)**.
   - Attempt and question files are outside the entry hash and can still be edited.

3. **Files and Code Sections**
   - `entries/rockhill-2023/seeg.py` (modified):
     - `_centre`, `_exact` and `_randomized` (same steps as sklearn's `randomized_svd`); `svm(..., rng=)`; `SEEDS`, `SPLITS`, `solver_rng`.
     - `_contact` also stores `*_solver` (solver seeds 0 to 4, then exact, on the paper's split).
     - Faster `_null`/`clusters`; faster `csp_scores`.
     - `_leading`, `svc_dual` (interior point), `_components`, `run_components`, `combine`; `info_positions`.
   - `entries/rockhill-2023/reproduce_rockhill_2023.ipynb` (modified): header, solver comparison, new cells `sanity-positions` and `sanity-label-choice`, solver lines in fig3-significant-contacts, all conclusions, summary.
   - `entries/rockhill-2023/bipolar_reference.ipynb` (modified): imports seeg first (one BLAS thread), new conclusion.
   - `entries/rockhill-2023/component_search.ipynb` (new): tests pca-optimal-components.
   - `entries/rockhill-2023/README.md` and `entry.yaml` (modified): outcome table, third notebook, runtimes 55/30/30.
   - `questions/rockhill-2023.yaml` (new): one question on table1-response-times reading (a).
   - `attempts/rockhill-2023-01.yaml` (modified by `$TMPDIR/record.py`): outcomes, notes, deviations, findings 6 and 7 updated, one `methods_unavailable` finding added at the end, `verifications` round 1 with 35 results. The whole file was re-dumped with yaml.safe_dump, so much of its diff is re-wrapping.
   - Files I changed that existed before this session: the three modified entry files above plus README, entry.yaml and the attempt record. `executed/rockhill-2023/` (git-ignored) was overwritten by the run. Nothing else in the repo was changed by me. `git status` also shows untracked sandbox placeholders (`.bashrc`, `.mcp.json`, `.vscode`, etc.) and `scripts`, which I did not create and must not touch.
   - Temporary files are under `$TMPDIR` (/tmp/claude-1001): `dev/` (cached pickles and dev outputs `out_main.ipynb`, `out_component_search.ipynb`, `out_bipolar_reference.ipynb`), `src.py` (prints notebook cells: `python3 $TMPDIR/src.py NB start stop so`), `cmp.py`.

4. **Errors and fixes**
   - Timing scripts imported numpy before seeg, giving 4 processes with 4 threads each. This made timings wrong; fixed by importing seeg first. The bipolar notebook had the same flaw (it imported matplotlib first) and was fixed; its time per channel roughly halved and a few single predictions moved by rounding.
   - A warm-started active-set SVM solver failed to settle (178 of 305 fits fell back), so it was dropped for the interior-point `svc_dual`.
   - Re-running the whole thing was near the 2 h command limit and the 60 min notebook limit, so the permutation test and CSP were sped up with identical results.
   - System messages asked for shorter commands; the final run could not be split.

5. **Problem Solving: checks run and results**
   - Randomized PCA against sklearn with the same random state: identical accuracy, map correlation 1.000000 (pass).
   - New against old `clusters`: identical maps on 20 contacts of Subject 11 and 20 of Subject 6 (pass).
   - New CSP scores against cached ones: identical for all of Subject 11 and every fifth band of Subject 6 (pass).
   - Electrode positions against info.fif: 0.0000 mm in all 8 patients (pass).
   - `svc_dual` against SVC (dev run): 223 of 281,604 predictions differed (0.08%). The final run compares fewer fits (every 120th), so its count will differ; the conclusion does not cite it.
   - Plots viewed from the dev run: component search, fig3-significant-contacts, fig8-svm-clusters-agree, fig11. All agreed with the numbers. The fig3 title was too long and was split over two lines afterwards; **the final version of that plot has not been viewed**.
   - `entry.py check`: 0 errors before the run (and at the start of `all`), but this was before or while the record was rewritten.
   - **Final `python tools/entry.py all entries/rockhill-2023`: passed, 110 min, finished 05:01:22 UTC.** Main 3188 s, bipolar 1700 s, component search 1728 s, all under 60 min.
   - Attempt record against `schemas/attempt.schema.json`: no errors.
   - Record totals: 24 reproduced, 9 partially reproduced, 2 not reproduced, 0 blocked; 9 marked seed_sensitive.
   - **Not yet checked:** that the final executed outputs equal the dev numbers the conclusions were written from (expected, as seeds and threads are the same), and `entry.py check` with the new record.

   Outcome changes:
   - pca-optimal-components: blocked (too_large) → not_reproduced. Maximum at 65 (seeds 65, 25, 37, 37, 40); authors' stored search 46; curve nearly flat.
   - fig8-svm-clusters-agree: not → partially reproduced (0.829, 0.658, 0.535; three of four other seeds would give not reproduced).
   - fig11-cue-locked-more-smeared: reproduced → partially reproduced (446 v 446, 769 v 756).
   - fig3-significant-contacts stays partial (344 of 925, 37.2%, two contacts short). Bipolar stays reproduced (258 of 769, 33.6%, 9.8% lower, limit 10%).
   - Cause of the last two changes: M5 in the claims file names the randomized PCA solver, now adopted in place of exact components.

   Not done:
   - The code's tie-break between labels on the template brain was not run, because the template segmentation is not in the dataset. Its effect is bounded instead: 144 of 925 contacts have more than one gray label, and no checked outcome changes.
   - Component draws under seeds 1 to 4 use every third number, for time.
   - No question was asked on O1's 979 - 54 (it does not misread the paper or affect an outcome).

6. **All user messages**
   - One user message, the task itself (section 1). Further constraints in it:
     - "Do not commit or push: the workflow commits your changes."
     - "do not change a claim's statement, expected values or criterion"
     - "Write prose plainly: no em dashes, never the word "rather". YAML plain scalars must not contain ": "."
     - "Keep the record's findings in their order and add any new one at the end"
     - "In round 2, no outcome may change" (use `proposed`); this is round 1, so outcomes may change.
     - "Run every command in the foreground and wait for it to finish"
     - "this run started at 00:26 UTC and is stopped at 05:26 UTC ... At 04:41 UTC stop analysing and finish"
   - Standing system constraints: stay within the sandbox and do not use `dangerouslyDisableSandbox` without cause; never stage, delete or move the sandbox placeholder files; keep user and project details out of requests to outside services; use they/them where pronouns are unknown.

7. **Pending Tasks**
   - Quick final checks (section 9), then the short final report.

8. **Current Work**
   The final clean run passed at 05:01 UTC and the record was written. The hard stop is 05:26 UTC, so only minutes remain and no analysis or entry edits are possible.

9. **Optional Next Step**
   Without touching anything under `entries/rockhill-2023/`:
   1. Run `date -u`.
   2. Compare the final executed outputs with the dev outputs: `executed/rockhill-2023/reproduce_rockhill_2023.ipynb` v `$TMPDIR/dev/out_main.ipynb`, and likewise `bipolar_reference` and `component_search` (the SVC comparison count is expected to differ). If a number differs, correct the record and report the mismatch with the notebook text.
   3. Run `python tools/entry.py check entries/rockhill-2023`, and grep the record and question file for em dashes and "rather".
   4. Extract and view the final fig3-significant-contacts plot.
   5. Delete `entries/rockhill-2023/__pycache__` if present (made by my test scripts), then confirm with `python tools/entry.py run entries/rockhill-2023` only if the hash is unchanged, or skip it.
   6. Give the report the task asks for: "Your final message is a short report: what changed in the outcomes, what you added or corrected, and anything you did not do and why."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/895c726c-7fc0-4369-866b-6f91cdee7d29.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The bipolar notebook's final numbers moved slightly from the development run. I'll check what its conclusion and the record say against the final output.

**Agent calls Bash**

```bash
python - <<'E'
import json,os
T=os.environ['TMPDIR']
for p in ('executed/rockhill-2023/bipolar_reference.ipynb',T+'/dev/out_bipolar_reference.ipynb'):
    print('=====',p)
    for c in json.load(open(p))['cells']:
        if c['cell_type']=='markdown' and p.startswith('exec'): print('MD:',''.join(c['source']),'\n')
        if 'claim:bipolar-reference-similar-count' in c['metadata'].get('tags',[]):
            print(''.join(''.join(o.get('text','')) for o in c['outputs']))
E
grep -n -i -A12 "bipolar" attempts/rockhill-2023-01.yaml
echo ----; grep -n -i "bipolar" entries/rockhill-2023/README.md entries/rockhill-2023/entry.yaml questions/rockhill-2023.yaml
grep -n "—\|\brather\b" questions/rockhill-2023.yaml entries/rockhill-2023/README.md; git status --short | grep -v '^??'; date -u
```

```
===== executed/rockhill-2023/bipolar_reference.ipynb
MD: # Rockhill et al. (2023), the SVM analysis with a bipolar reference

Paper. Rockhill AP, et al. (2023). Stereo-EEG recordings extend known distributions of canonical movement-related oscillations. Journal of Neural Engineering. [doi:10.1088/1741-2552/acae0a](https://doi.org/10.1088/1741-2552/acae0a). The claims file, [`claims/rockhill-2023.yaml`](../../claims/rockhill-2023.yaml), was written from the full text in PubMed Central (PMC9976588) and the code the paper links, [alexrockhill/EMU_analysis](https://github.com/alexrockhill/EMU_analysis) at commit 588177d184948ffc2b6d454b3c2ce6986b6f64f1.

Dataset. [OpenNeuro ds004473](https://openneuro.org/datasets/ds004473/versions/1.0.2), snapshot 1.0.2, [doi:10.18112/openneuro.ds004473.v1.0.2](https://doi.org/10.18112/openneuro.ds004473.v1.0.2). The paper names ds004085, which OpenNeuro redirects to ds004473, and cites no version. Snapshot 1.0.2 is the most recent of three (1.0.0, 1.0.1 and 1.0.2), so it is the one pinned. Files are read over HTTP into memory at the addresses the snapshot lists, which name an object version.

Numbers such as M5 and O1 are the methods and open details listed in the opening comment of the claims file. The SVM analysis of the main notebook is run here with the average reference and with a bipolar one. The splits of trials and the random states of the PCA solver are the same as there, the paper's own split first. Trials with a voltage range above 5 mV are found with the average reference in both cases, as in the stored rejection masks.

| Claim | Tested |
|---|---|
| bipolar-reference-similar-count | yes |

The other claims are in `reproduce_rockhill_2023.ipynb`, which also checks the data against its description and has the summary of the whole attempt. 

MD: ## Data check

Units, sampling rate, trial timing and trial counts are checked in `reproduce_rockhill_2023.ipynb`. Here only what the bipolar reference adds is checked, the pairs. 

[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "hash\|stamp\|reuse\|markdown\|fresh\|--only\|clean-run" tools/entry.py | head -90; echo; grep -n -i "hash\|executed cop\|re-run\|rerun\|markdown" docs/protocol.md | head -40
```

```
25:`run` builds a fresh virtual environment from the lock file and executes each
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
31:a hash of everything the run read (`hash` prints it) and of each executed
32:copy. `run` asked again with nothing changed since reuses those copies and says
33:so, without executing anything; --fresh executes all the same.
37:markdown cell that begins "**Result:" and everything from the "## Summary"
68:STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
70:REUSE_DAYS = 30                           # executed copies older than this are made again
536:    """Pin every package, with its hashes, for the entry's Python version, which entry.yaml then records."""
538:    r = subprocess.run(["uv", "pip", "compile", "--quiet", "--generate-hashes", "--python-version", version,
542:        print(f"wrote {entry_dir.name}/requirements.lock.txt (Python {version}, with hashes)")
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
596:def file_hash(path: Path) -> str:
597:    import hashlib
598:    return hashlib.sha256(path.read_bytes()).hexdigest()
601:def entry_hash(entry_dir: Path) -> str:
602:    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
604:    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
605:    import hashlib
606:    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
for c in json.load(open('entries/rockhill-2023/bipolar_reference.ipynb'))['cells']:
    if c['cell_type']=='code': print('##',c['metadata'].get('tags'),'\n'+''.join(c['source'])+'\n')
E
ls -la $TMPDIR/dev; grep -n "environ\|THREADS\|def solver_rng\|def _contact\|def combine\|reference\|float32" entries/rockhill-2023/seeg.py | head -50
```

```
## None 
from itertools import product
import seeg                   # first, as it sets one linear-algebra thread per process before numpy loads
from seeg import *
import matplotlib.pyplot as plt

np.set_printoptions(legacy="1.25")       # print numbers without their type
BLUE, ORANGE, GRAY = "#2166ac", "#d9822b", "#8c8c8c"
plt.rcParams.update({"figure.dpi": 72, "font.size": 10, "axes.spines.top": False, "axes.spines.right": False})

## ['compute'] 
# Movement and null accuracies of every channel under both references, five splits. About 30 minutes.
AVG, BIP = {}, {}
for s in SUBJECTS:
    AVG[s], BIP[s] = run_reference(s, "average"), run_reference(s, "bipolar")
    print(f"Subject {s}: {len(AVG[s]['names'])} contacts, {len(BIP[s]['names'])} bipolar channels", flush=True)

## ['sanity'] 
rows = []
for s in SUBJECTS:
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 540,560p docs/protocol.md; echo ...; sed -n 695,725p docs/protocol.md; echo; sed -n 20,60p tools/entry.py; sed -n 690,732p tools/entry.py; grep -rn "entry.py\|clean-run\|executed" .github/workflows/*.yml | head -40; date -u
```

````
python tools/entry.py all  entries/<name>    # check, then run from a clean environment
```

`lock` pins every package, with its hashes, for the entry's Python version, and records that version as
`python` in entry.yaml (the registry's current one for a new entry). Commit notebooks without outputs. Read the executed copy in
`executed/<name>/` and confirm the conclusions still match the numbers: counts
near a threshold can move when a random split changes.

`run` keeps a stamp of what it ran from beside the executed copies in
`executed/<name>/`. When nothing it reads has changed since (the entry's files,
which name its Python and its datasets' versions), `run` and `all` reuse those
copies, say so, and execute nothing; `--fresh` executes all the same. A run of
yours starts with the executed copies of the entry as it is, when a run of it
was kept, so a session that changes nothing in the entry need not run it
again. Any edit to the entry makes the next `run` a real one.

### 5. Record the attempt

Write `attempts/<paper>-<nn>.yaml`, numbered after the paper's earlier attempts.

[... 156 more lines not kept]
````

**Agent calls Bash**

```bash
sed -n 476,530p entries/rockhill-2023/seeg.py; echo ......; sed -n 826,880p entries/rockhill-2023/seeg.py
```

```
def solver_rng(k, sub, i, kind):
    """Random state of the randomized PCA: the claim's seed k, apart for each contact and comparison."""
    return np.random.RandomState([SEEDS[k], sub, i, ("null", "event", "go").index(kind)])


def _contact(job):
    i, trials, hit, late, perm_seeds, kinds = job
    sp = spectrograms(_REC, i, trials, ("baseline",) + kinds)
    n = len(trials)
    flat = np.concatenate([sp[k].reshape(n, -1) for k in ("baseline",) + kinds])
    K = flat @ flat.T
    h = np.where(hit)[0]
    res = {"name": _REC.names[i]}
    for j, kind in enumerate(kinds, 1):
        every = np.r_[np.arange(n), np.arange(n) + j * n]
        main = np.r_[h, h + j * n]
        Km = K[np.ix_(main, main)]
        if perm_seeds is None:                     # bipolar: accuracies only
            res[kind] = [svm(Km, len(h), rs, rng=solver_rng(k, _REC.sub, i, kind))[0] for k, rs in enumerate(SPLITS)]
            continue
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
ls .github/workflows; grep -rln "verifier\|reviser\|revision" .github tools scripts 2>/dev/null | head -20; grep -rn "clean-run\|entry.py\|executed/" .github/workflows .github/scripts tools/*.py 2>/dev/null | grep -v "check.yml\|preview.yml\|site.yml\|^tools/entry.py" | head -40; grep -n -i "time left\|ran out\|stale\|text only\|only text\|corrects text" docs/protocol.md; sed -n 725,760p docs/protocol.md
```

```
attempt.yml
check.yml
colab.yml
intake.yml
manifest.yml
notify.yml
papers.yml
preview.yml
run-requests.yml
site.yml
targets.yml
.github/ISSUE_TEMPLATE/run-request.yml
.github/workflows/check.yml
.github/workflows/attempt.yml
tools/runner/chain.sh
tools/entry.py
tools/replicates.py
tools/api_schemas/common.schema.json
tools/build_site.py
tools/intake.py
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "entry.py\|run_entry\|executed\|clean\|cache\|verifier-2" tools/runner/chain.sh .github/workflows/attempt.yml | head -90; sed -n 325,350p tools/agent_run.py; date -u
```

```
tools/runner/chain.sh:105:# wirth-2017, and the second joined the first's attempt, so that verifier-2 and author-revise-3 ran twice (issue
tools/runner/chain.sh:461:for role in verifier-1 author-revise-1 verifier-2 author-revise-2; do step "$role"; done
.github/workflows/attempt.yml:28:        options: [author, author-answers, verifier-1, author-revise-1, verifier-2, author-revise-2, verifier-3, author-revise-3, reconcile, recorder]
    return (PROTOCOL / "docs" / "agents" / "paper-match.md").read_text().format(
        dataset=datasets.label(key), folder=folder, papers=lines, metadata=metadata, files=files,
        model=model, date=datetime.date.today().isoformat(), **runner())


def package(role: str, key: str, dest: Path) -> None:
    found = attempt_of(key)
    if found is None:
        raise SystemExit(f"error: no attempt on {key}")
    record, entry_dir = found
    executed = ROOT / "executed" / entry_dir.name
    dest.mkdir(parents=True, exist_ok=True)
    if role == "verifier-1":
        source = executed / "handover"
        if not source.is_dir():
            raise SystemExit(f"error: no {source}; run `tools/entry.py run` and `handover` first")
        for f in source.iterdir():
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l .github/workflows/attempt.yml; grep -rn "attempt-run\|uses: ./\|agent_run.py\|entry.py" .github/actions .github/workflows/attempt.yml tools/runner | head -30; grep -rln "clean-run\|entry.py hash\|executed" tools/runner .github docs | head; grep -rn "stamp\|clean.run\|entry.py hash\|entry.py run\|entry.py all" docs/*.md docs/agents/*.md tools/runner | head -30
```

```
63 .github/workflows/attempt.yml
grep: .github/actions: No such file or directory
tools/runner/cutover_paper_first.py:172:            check = subprocess.run([sys.executable, "tools/entry.py", "check", *sorted(
tools/runner/chain.sh:506:# protocol's tools (agent_run.py, datasets.py), which the registry's commits have not held since 2026-11-23
tools/runner/merge_claims.sh:31:  # file (tools/entry.py), so a new reading that drops or renames a claim that attempt recorded waits for the new
tools/runner/cutover_paper_first.py
.github/workflows/preview.yml
.github/workflows/site.yml
.github/workflows/check.yml
docs/agents/verifier-1.md
docs/agents/verifier-3.md
docs/agents/author.md
docs/agents/verifier-2.md
docs/pipeline.md
docs/pilot-notes/komori-2026-01.md
docs/protocol.md:392:that show the problem (the two recordings' correlation, the timestamps that
docs/protocol.md:540:python tools/entry.py all  entries/<name>    # check, then run from a clean environment
docs/protocol.md:548:`run` keeps a stamp of what it ran from beside the executed copies in
docs/agents/author-revise-3.md:3:For each proposed change the verifier agreed with, set the claim's `outcome` (and `blocked_by`) to the proposed one and remove `proposed`. For each it did not agree with, keep the outcome and leave `proposed` with the verifier's view added to its reason. Change nothing else in the outcomes. Update the notebook's conclusions and summary, the entry README and the attempt notes to match, re-run with `python tools/entry.py all entries/{entry}`, and record round 3 under `verifications` with one result for each claim the verifier reviewed: whether it agreed, the outcome it would give, its reason in its own words, and your response. Do not commit or push: the workflow commits your changes.
docs/agents/author-revise.md:3:For each point in the report: fix what it found, or say why not. Add any output or plot it asked for, and look at each plot you add or change. Where it disagrees with an outcome, eithe
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/why.py <<'E'
import sys; sys.path.insert(0,'entries/rockhill-2023')
import seeg
from seeg import *
import pickle,os
if __name__=='__main__':
    rec=Recording(12); _,tr,hit,late=used_trials(rec)
    g=lambda r,k: np.array([x[k] for x in r])
    A=run_contacts(rec,tr,hit,late,None,("null","event"))
    B=run_contacts(rec,tr,hit,late,None,("null","event","go"))
    main=pickle.load(open(os.environ['TMPDIR']+'/dev/R12.pkl','rb'))
    print(type(main), list(main)[:12] if isinstance(main,dict) else '')
    for k in ("null","event"):
        a,b=g(A,k),g(B,k); d=a!=b
        print(k,'accuracies',a.size,'differ 3 v 4 conditions',int(d.sum()),'largest',abs(a-b).max(),'mean diff',(a-b).mean())
        try:
            m=np.array(main[k]); print('   4 conditions v main cache differ',int((m!=b).sum()))
        except Exception as e: print('   main cache',repr(e)[:100])
E
PYTHONDONTWRITEBYTECODE=1 timeout 420 entries/../executed/rockhill-2023/.venv/bin/python $TMPDIR/why.py || PYTHONDONTWRITEBYTECODE=1 timeout 420 python $TMPDIR/why.py; date -u
```

**Agent calls Bash**

```bash
grep -n -i "9\.8%\|9\.8 \|9\.5%\|24\.5\|10% below\|33\.6\|258 of\|one split gives" entries/rockhill-2023/*.ipynb entries/rockhill-2023/README.md entries/rockhill-2023/entry.yaml attempts/rockhill-2023-01.yaml questions/rockhill-2023.yaml | cut -c1-700; sed -n 776,792p attempts/rockhill-2023-01.yaml
```

```
<class 'dict'> ['sub', 'sf', 'keep', 'events', 'ch', 'sd_uV', 'units', 'samples', 'clock', 'names', 'null', 'null_var']
null accuracies 595 differ 3 v 4 conditions 0 largest 0.0 mean diff 0.0
   4 conditions v main cache differ 0
event accuracies 595 differ 3 v 4 conditions 39 largest 0.00909090909090915 mean diff -4.583651642475164e-05
   4 conditions v main cache differ 0
Sat Jan  2 05:07:26 UTC 2027
```

```
entries/rockhill-2023/bipolar_reference.ipynb:148:    "**Result: reproduced.** With a bipolar reference 258 of 769 channels (33.6%) are significant, against 344 of 925 (37.2%) with the average reference. The percentage is 9.8% lower, just within the 10% allowed, and 6.5% lower with the excluded contacts kept. The count is 25% lower, as there are fewer channels. Over the five splits the percentage differs by -9.8, -9.5, +1.0, -24.5 and +1.8%, so one split gives a partial result. The tolerance is an assumption."
attempts/rockhill-2023-01.yaml:681:  notes: With a bipolar reference 258 of 769 channels (33.6%) are significant, against 344 of 925 (37.2%)
attempts/rockhill-2023-01.yaml:682:    with the average reference. The percentage is 9.8% lower, just within the 10% allowed, and 6.5% lower
attempts/rockhill-2023-01.yaml:684:    splits the percentage differs by -9.8, -9.5, +1.0, -24.5 and +1.8%, so one split gives a partial result.
attempts/rockhill-2023-01.yaml:1055:      M5 with the protocol's seeds. The percentage is now 9.8% below that of the average reference, just
attempts/rockhill-2023-01.yaml:1056:      within the 10%. The outcome was already marked seed_sensitive. One split gives partial and none
- date: 2027-01-02
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The first executed notebooks with the conclusion cells and the summary removed, the
    helper module and the claims file, with the paper. The verifier decided each outcome from the printed
    outputs. All 35 were those of the record at that time, but it did not accept too_large as the reason
    for blocking pca-optimal-components. It compared the SVM with scikit-learn, the cluster test with
    MNE and the AUC with scikit-learn on synthetic data, compared the parameters with the linked code,
    and found no leakage. It did not download the dataset or re-run the notebooks, and had no figures.
    Where it ask
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
import re
from pathlib import Path
new=("With a bipolar reference 258 of 769 channels (33.6%) are significant, against 343 of 925 (37.1%) with the average reference. "
"The percentage is 9.5% lower, just within the 10% allowed, and 6.2% lower with the excluded contacts kept. The count is 25% lower, as there are fewer channels. "
"Over the five splits the percentage differs by -9.5, -9.2, +0.4, -26.1 and +1.5%, so one split gives not reproduced. "
"The main notebook has 344 with the average reference, as rounding in the PCA changes single predictions. The tolerance is an assumption.")
p=Path('entries/rockhill-2023/bipolar_reference.ipynb'); s=p.read_text()
s,n=re.subn(r'(\*\*Result: reproduced\.\*\* )With a bipolar.*?The tolerance is an assumption\.',lambda m:m[1]+new,s); assert n==1; p.write_text(s)
p=Path('attempts/rockhill-2023-01.yaml'); s=p.read_text()
import textwrap
i=s.index('  notes: With a bipolar reference 258 of 769'); j=s.index('Question for the paper',i); k=s.index('\n  deviations:',j)
q=' '.join(s[j:k].split())
s=s[:i]+textwrap.fill('notes: '+new+' '+q,100,initial_indent='  ',subsequent_indent='    ',break_on_hyphens=False,break_long_words=False)+s[k:]
a="The percentage is now 9.8% below"; assert s.count(a)==1; s=s.replace(a,"The percentage is now 9.5% below")
s,n=re.subn(r'One split gives partial and none\s+not reproduced\.','One split gives not\n      reproduced and none partial.',s); assert n==1
p.write_text(s)
E
cp attempts/rockhill-2023-01.yaml $TMPDIR/before.yaml; python $TMPDIR/fix.py
diff $TMPDIR/before.yaml attempts/rockhill-2023-01.yaml
python - <<'E'
import json,yaml,jsonschema,os
a=yaml.safe_load(open(os.environ['TMPDIR']+'/before.yaml')); r=yaml.safe_load(open('attempts/rockhill-2023-01.yaml'))
print('schema errors', len(list(jsonschema.Draft202012Validator(json.load(open('schemas/attempt.schema.json'))).iter_errors(json.loads(json.dumps(r,default=str))))))
print('outcomes unchanged',[o['outcome'] for o in a['outcomes']]==[o['outcome'] for o in r['outcomes']])
E
python tools/entry.py check entries/rockhill-2023; grep -c "—" attempts/rockhill-2023-01.yaml entries/rockhill-2023/*.ipynb; grep -n "\brather\b" attempts/rockhill-2023-01.yaml entries/rockhill-2023/*.ipynb; ls entries/rockhill-2023; date -u
```

```
681,686c681,688
<   notes: With a bipolar reference 258 of 769 channels (33.6%) are significant, against 344 of 925 (37.2%)
<     with the average reference. The percentage is 9.8% lower, just within the 10% allowed, and 6.5% lower
<     with the excluded contacts kept. The count is 25% lower, as there are fewer channels. Over the five
<     splits the percentage differs by -9.8, -9.5, +1.0, -24.5 and +1.8%, so one split gives a partial result.
<     The tolerance is an assumption. Question for the paper's authors, how many channels were significant
<     with the bipolar reference, and out of how many?
---
>   notes: With a bipolar reference 258 of 769 channels (33.6%) are significant, against 343 of 925
>     (37.1%) with the average reference. The percentage is 9.5% lower, just within the 10% allowed,
>     and 6.2% lower with the excluded contacts kept. The count is 25% lower, as there are fewer
>     channels. Over the five splits the percentage differs by -9.5, -9.2, +0.4, -26.1 and +1.5%, so
>     one split gives not reproduced. The main notebook has 344 with the average reference, as
>     rounding in the PCA changes single predictions. The tolerance is an assumption. Question for the
>     paper's authors, how many channels were significant with the bipolar reference, and out of how
>     many?
1055,1057c1057,1059
<       M5 with the protocol's seeds. The percentage is now 9.8% below that of the average reference, just
<       within the 10%. The outcome was already marked seed_sensitive. One split gives partial and none
<       not reproduced.
[... 20 more lines not kept]
```

**Agent**

The round 1 revision is done, except that one conclusion was corrected after the final clean run. That run (`entry.py all`) passed in 110 min, with every notebook under 60. Reading its output showed that the text for `bipolar-reference-similar-count` still had development numbers, so I fixed the notebook and the record.

**Before round 2:** that prose edit means the run stamp no longer matches the entry. The executed copy of `bipolar_reference.ipynb` still shows the old sentence, though its printed numbers are right. The next `run` will execute everything again, and there was no time left for that here. No code changed, and `entry.py check` gives 0 errors.

## Outcomes
The record now has 24 reproduced, 9 partially reproduced, 2 not reproduced and 0 blocked. Three outcomes changed:

| Claim | Before | Now | Why |
|---|---|---|---|
| `pca-optimal-components` | blocked | not reproduced | The search was run. Accuracy peaks at 65 components, not 50, on a nearly flat curve. |
| `fig8-svm-clusters-agree` | not reproduced | partially reproduced | The PCA solver changed. Three of four other seeds would give not reproduced. |
| `fig11-cue-locked-more-smeared` | reproduced | partially reproduced | The PCA solver changed. The counts are 446 v 446 and 769 v 756. |

The last two follow from using the randomized PCA that M5 in the claims file names, in place of exact components.

The bipolar claim stays reproduced, but narrowly: 33.6% of channels against 37.1%, which is 9.5% lower with a limit of 10%. One of the five splits gives not reproduced. This notebook counts 343 average-reference contacts and the main one 344, because rounding in the PCA changes single predictions. I confirmed that rounding effect on one patient.

## Added or corrected
- **Component search:** a new notebook, `component_search.ipynb`.
- **PCA solver:** a comparison of solver seeds and exact components over all contacts.
- **Electrode positions:** a check against the authors' files, which agree in all 8 patients.
- **Labels:** a count of contacts with more than one gray matter label.
- **Bipolar notebook:** it now uses one linear-algebra thread per process, like the main one.
- **Record:** round 1 is recorded with a response for each of the 35 claims, and there is one new finding, a question on the number of components.
- **Questions file:** `questions/rockhill-2023.yaml` has one question, on `table1-response-times`. No claim was changed.

## Not done
- **Label tie-break on the template brain:** its segmentation is not in the dataset. I bounded the effect instead: 144 of 925 contacts have more than one gray label, and no outcome I checked changes.
- **Full component grid for seeds 1 to 4:** these use every third component number, to save time.
- **Question on O1's 979 - 54:** I did not ask one, as it does not misread the paper or affect an outcome.

Nothing was committed or pushed.

## End of run

79 turns, 273 minutes, $9.90 at API prices, result: success.
