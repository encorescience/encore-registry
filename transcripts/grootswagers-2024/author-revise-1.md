# grootswagers-2024 · author-revise-1 · run 52579580765

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/grootswagers-2024/verifier-1-report.md; ls -la entries/grootswagers-2024 entries/grootswagers-2024/* transcripts/grootswagers-2024 questions; git status --short
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 800 more lines not kept]
```

```
<persisted-output>
Output too large (35.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/204d6b10-f9d8-4179-a6f6-05b786db3163/tool-results/b2t4fgjjl.txt

Preview (first 2KB):
Tue Dec 29 18:08:19 UTC 2026
**Verifier report, round 1: doi:10.1371/journal.pcbi.1011760 on ds004357 v1.0.1**

The claims file holds 33 claims, and both notebooks together test all 33. My outcome is "reproduced" for every one. Several hold under only one of the readings their criterion allows, and one changes with the reference used. "Recorded" is the notebook's main analysis. "Deposited" is its variant with sub-07 to sub-16 average-referenced.

## A. Outcomes

Cells are in `reproduce_decoding.ipynb` unless marked S (`reproduce_similarity.ipynb`).

| Claim | Outcome | Reason |
|---|---|---|
| fig2a-features-decodable | reproduced | All eight onsets exist (68 to 96 ms). Reading (b) holds. Reading (a), all below 90 ms, fails because orientation is 92 and 96 ms (cell 15). |
| table1-feature-onsets | reproduced | 8 of 8 are within tolerance. Only SF at 6.67 Hz is not exact: 68 against 72 ms, with BF 10.3 at 68 ms (cell 17). |
| table1-feature-peaks | reproduced | 8 of 8 are within tolerance. Contrast at 20 Hz is 96 against 100 ms (cell 19). |
| fig2a-peak-order | reproduced | The order holds at both rates and in 120 of 120 subsets (cell 21). |
| fig2a-orientation-weakest | reproduced | Orientation has the lowest peak and the latest onset at both rates. All four features have BF > 10 together at 49 and 20 points (cell 23). |
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/204d6b10-f9d8-4179-a6f6-05b786db3163/tool-results/b2t4fgjjl.txt; head -c 24000 $f
```

```
Tue Dec 29 18:08:19 UTC 2026
**Verifier report, round 1: doi:10.1371/journal.pcbi.1011760 on ds004357 v1.0.1**

The claims file holds 33 claims, and both notebooks together test all 33. My outcome is "reproduced" for every one. Several hold under only one of the readings their criterion allows, and one changes with the reference used. "Recorded" is the notebook's main analysis. "Deposited" is its variant with sub-07 to sub-16 average-referenced.

## A. Outcomes

Cells are in `reproduce_decoding.ipynb` unless marked S (`reproduce_similarity.ipynb`).

| Claim | Outcome | Reason |
|---|---|---|
| fig2a-features-decodable | reproduced | All eight onsets exist (68 to 96 ms). Reading (b) holds. Reading (a), all below 90 ms, fails because orientation is 92 and 96 ms (cell 15). |
| table1-feature-onsets | reproduced | 8 of 8 are within tolerance. Only SF at 6.67 Hz is not exact: 68 against 72 ms, with BF 10.3 at 68 ms (cell 17). |
| table1-feature-peaks | reproduced | 8 of 8 are within tolerance. Contrast at 20 Hz is 96 against 100 ms (cell 19). |
| fig2a-peak-order | reproduced | The order holds at both rates and in 120 of 120 subsets (cell 21). |
| fig2a-orientation-weakest | reproduced | Orientation has the lowest peak and the latest onset at both rates. All four features have BF > 10 together at 49 and 20 points (cell 23). |
| fig2a-onset-overlap | reproduced | The three intervals share 72 ms, or 68 to 72 ms with central 95% intervals (cell 25). |
| fig2a-20hz-later-onset | reproduced | Colour and contrast are both 8 ms later at 20 Hz. Colour is later in only 87 of 120 subsets (cell 27). |
| fig2a-peaks-same-across-rates | reproduced | Differences are -4, 0, 0 and 0 ms (cell 29). |
| fig2a-higher-accuracy-667 | reproduced | 6.67 Hz is higher for all four features under both readings (cell 31). |
[... 295 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/204d6b10-f9d8-4179-a6f6-05b786db3163/tool-results/b2t4fgjjl.txt; tail -c +24001 $f; wc attempts/grootswagers-2024-01.yaml claims/grootswagers-2024.yaml; ls executed/ executed/grootswagers-2024 paper; ls attempts | head -80; git diff | head -40
```

```
c 29 17:54 lawlor-2018.yaml
-rw-r--r--  1 runner runner  3176 Dec 29 17:54 le-merre-2026.yaml
-rw-r--r--  1 runner runner  2500 Dec 29 17:54 lecca-2020.yaml
-rw-r--r--  1 runner runner  4339 Dec 29 17:54 lee-2023.yaml
-rw-r--r--  1 runner runner  2594 Dec 29 17:54 lee-2025.yaml
-rw-r--r--  1 runner runner  5145 Dec 29 17:54 lee-2026.yaml
-rw-r--r--  1 runner runner  2385 Dec 29 17:54 lefebvre-2008.yaml
-rw-r--r--  1 runner runner  3302 Dec 29 17:54 lemessurier-2019.yaml
-rw-r--r--  1 runner runner  2005 Dec 29 17:54 lenz-2023.yaml
-rw-r--r--  1 runner runner  1470 Dec 29 17:54 lesica-2007.yaml
drwxr-xr-x  2 runner runner  4096 Dec 29 17:54 li-2016
-rw-r--r--  1 runner runner  1744 Dec 29 17:54 li-2021.yaml
-rw-r--r--  1 runner runner  1257 Dec 29 17:54 li-2022.yaml
-rw-r--r--  1 runner runner  7631 Dec 29 17:54 liao-2023.yaml
-rw-r--r--  1 runner runner  2684 Dec 29 17:54 liu-2024-object.yaml
-rw-r--r--  1 runner runner  2294 Dec 29 17:54 liu-2025.yaml
drwxr-xr-x  2 runner runner  4096 Dec 29 17:54 liu-2026
-rw-r--r--  1 runner runner  8575 Dec 29 17:54 long-2026.yaml
-rw-r--r--  1 runner runner  5857 Dec 29 17:54 longcore-2024.yaml
-rw-r--r--  1 runner runner  3835 Dec 29 17:54 luo-2024.yaml
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/grootswagers-2024-01.yaml; cat executed/grootswagers-2024/result.json | head -60
```

**Agent calls Bash**

```bash
cat entries/grootswagers-2024/features_eeg.py
```

```
<persisted-output>
Output too large (45.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/204d6b10-f9d8-4179-a6f6-05b786db3163/tool-results/b31e2f47o.txt

Preview (first 2KB):
"""Loading and measures for OpenNeuro ds004357 (Grootswagers et al. 2024, features EEG).

Everything is streamed from snapshot 1.0.1 of the dataset into memory. Where a parameter comes from:

- Filters, resampling, epochs: Methods, "EEG recording and preprocessing" (0.1 Hz high pass and 100 Hz low
  pass, EEGLAB default Hamming windowed sinc FIR, zero phase; epochs -100 to 600 ms; 250 Hz), in the order of
  run_preprocessing.m (github.com/Tijl/features-eeg at dfc05dc). The filter lengths are EEGLAB's defaults
  (pop_eegfiltnew: transition band 0.1 Hz for the high pass and 25 Hz for the low pass, order 3.3/(df/fs);
  pop_resample: Kaiser window, beta 5, cutoff 0.9 and transition 0.2 of the new Nyquist frequency). They are
  checked against the authors' own epochs in derivatives/cosmomvpa.
- LDA: CoSMoMVPA's cosmo_classify_lda, the classifier of run_decoding.m, with its default regularisation 0.01
  (the within-class covariance plus 0.01 times its mean variance on the diagonal).
- Folds: leave one sequence out (Methods, "Stimulus feature decoding"); two folds for the variant of the time
  generalisation (run_decoding_timegen.m) and for pairwise decoding (run_make_rdm.m).
- Bayes factors: ttestBF of the R package BayesFactor as called by stats_decoding.m, stats_timegen.m and
  stats_decoding_interactions.m: Cauchy prior of scale sqrt(2)/2 and the complement of a null interval.
[... 26 more lines not kept]
```

```
<persisted-output>
Output too large (39.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/204d6b10-f9d8-4179-a6f6-05b786db3163/tool-results/botluawzw.txt

Preview (first 2KB):
schema_version: 3
id: grootswagers-2024-01
datasets:
  - archive: openneuro
    id: ds004357
    version: 1.0.1
    doi: 10.18112/openneuro.ds004357.v1.0.1
    relation: primary
paper: doi:10.1371/journal.pcbi.1011760
date: 2026-12-29
entry: grootswagers-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
out=len(sys.argv)>2
for i,c in enumerate(nb['cells']):
    print(f"\n=== {i} {c['cell_type']} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    if out:
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain','')
            print('--- out'); print(''.join(t))
E
python3 $TMPDIR/nb.py executed/grootswagers-2024/reproduce_decoding.ipynb o > $TMPDIR/dec.txt; python3 $TMPDIR/nb.py executed/grootswagers-2024/reproduce_similarity.ipynb o > $TMPDIR/sim.txt; wc $TMPDIR/*.txt; cat entries/grootswagers-2024/README.md entries/grootswagers-2024/entry.yaml; ls questions/gro* ; cat questions/README.md
```

```
1847  18508 137819 /tmp/claude-1001/dec.txt
   397   3298  30229 /tmp/claude-1001/sim.txt
  2244  21806 168048 total
# Grootswagers, Robinson, Shatek & Carlson (2024) from ds004357

Tests the findings of [Grootswagers et al. (2024)](https://doi.org/10.1371/journal.pcbi.1011760) on
[OpenNeuro ds004357](https://openneuro.org/datasets/ds004357/versions/1.0.1), snapshot 1.0.1: EEG of 16
people viewing streams of 256 gratings at 6.67 and 20 Hz. Everything is computed from the raw recordings.

| Claims | Outcome |
|---|---|
| Decoding of orientation, spatial frequency, colour and contrast: onsets, peaks, their order, both rates, sensors, double peak, duration, single participants (12) | Reproduced |
| Two stages in the time generalisation | Reproduced; weak for orientation |
| Interactions between features (7) | Reproduced; one of them, no variation with orientation, rests on an assumption about the EEG reference |
| Conjunctions of features: which are decoded, onsets, peaks, order, duration (9) | Reproduced |
| Feature models are orthogonal | Reproduced |
| Behaviour against the feature models (data in the paper's repository) | Reproduced |
| Neural dissimilarity against behaviour: timing and duration (2, with the repository's data) | Reproduced |

Found about the dataset: the event table of sub-02 lists the wrong sequences, so its labels are wrong for
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,1000p entries/grootswagers-2024/features_eeg.py | head -c 29000
```

**Agent calls Bash**

```bash
sed -n 45,1000p entries/grootswagers-2024/features_eeg.py | tail -c +29001
```

```
DATASET, VERSION = "ds004357", "1.0.1"
GRAPHQL = "https://openneuro.org/crn/graphql"
SUBJECTS = list(range(1, 17))
FEATURES = ["ori", "sf", "color", "contrast"]
NAMES = {"ori": "orientation", "sf": "spatial frequency", "color": "colour", "contrast": "contrast"}
RATES = {"6.67 Hz": 0.15, "20 Hz": 0.05}
FS_RAW, FS = 1000, 250
PRE, POST = 25, 150                              # samples before and after onset at 250 Hz
TIMES = np.arange(-PRE, POST) * 4                # -100 to 596 ms
LAMBDA = 0.01
_session = requests.Session()
_session.mount("https://", requests.adapters.HTTPAdapter(pool_maxsize=32, max_retries=5))


# ---------------------------------------------------------------- files
def list_files(tag=VERSION):
    """The snapshot's files: name -> dict(size, id, url)."""
    q = '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'
    r = _session.post(GRAPHQL, json={"query": q % (DATASET, tag)}, timeout=120)
    r.raise_for_status()
[... 669 more lines not kept]
```

```
):
    """Each channel and its `count` nearest neighbours, from the header's electrode directions; flat measures
    distance on the azimuthal equidistant projection, as on a layout."""
    if flat:
        th = np.arccos(np.clip(pos[:, 2], -1, 1))
        az = np.arctan2(pos[:, 1], pos[:, 0])
        pos = np.c_[th * np.cos(az), th * np.sin(az)]
    d = np.linalg.norm(pos[:, None] - pos[None], axis=2)
    np.fill_diagonal(d, -1)
    return np.argsort(d, axis=1, kind="stable")[:, :count + 1]


# ---------------------------------------------------------------- statistics
_bf_tables = {}


def _bf_table(n, interval):
    """log BF against the point null as a function of t, for a Cauchy prior (scale sqrt(2)/2) limited to effect
    sizes outside `interval`, or not limited (None). Numerical integration of the noncentral t likelihood."""
    key = (n, interval)
[... 247 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,340p attempts/grootswagers-2024-01.yaml
```

```
- The paper (Methods, EEG recording and preprocessing) and run_preprocessing.m name no reference
        but the online one, FCz, so the data are used as recorded. The authors' deposited epochs, which
        their decoding scripts read, have an average reference for sub-07 to sub-16; that variant was
        run and gives the same outcome.
      - sub-02 has 60 whole sequences (29 at 6.67 Hz, 31 at 20 Hz) and not 80. Its event rows come from
        the authors' deposited epochs, since its events.tsv lists other sequences.
      - The text says below 90 ms and Table 1 gives 92 and 96 ms for orientation; both readings of the
        criterion are shown.
  - claim: table1-feature-onsets
    outcome: reproduced
    notebook: reproduce_decoding.ipynb
    output: claim:table1-feature-onsets
    measured:
      - 92
      - 68
      - 72
      - 72
      - 96
      - 72
      - 80
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 340,640p attempts/grootswagers-2024-01.yaml
```

```
output: claim:fig4-orientation-above-chance
    notes: Reading (a) holds; the mean is above 0.25 in 12 of 12 subsets (0.256 to 0.266). Reading (b)
      holds in 9 of 12; the others have BF 2.2 (spatial frequency level 1), 3.2 and 7.7 (contrast levels
      2 and 4). Between 10 and 15 of 16 participants are above 0.25 in each subset.
    deviations:
      - Preprocessing and LDA are written in Python after EEGLAB's defaults and cosmo_classify_lda (regularisation
        0.01). The epochs correlate above 0.9999 with the authors' deposited ones under the matching reference.
      - The paper (Methods, EEG recording and preprocessing) and run_preprocessing.m name no reference
        but the online one, FCz, so the data are used as recorded. The authors' deposited epochs, which
        their decoding scripts read, have an average reference for sub-07 to sub-16; that variant was
        run and gives the same outcome.
      - sub-02 has 60 whole sequences (29 at 6.67 Hz, 31 at 20 Hz) and not 80. Its event rows come from
        the authors' deposited epochs, since its events.tsv lists other sequences.
  - claim: s6-interactions-20hz
    outcome: reproduced
    notebook: reproduce_decoding.ipynb
    output: claim:s6-interactions-20hz
    notes: All five interactions have the same direction at 20 Hz and BF > 10 between levels 1 and 4,
      with the contrast window at 100 or 96 ms. Of the absences reported at 6.67 Hz, colour by contrast
      is not absent at 20 Hz (three pairs with BF > 10), and three of the 36 pairs with orientation have
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/dec.txt
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/dec.txt | head -c 29000
```

```
=== 0 markdown 
# Reproducing Grootswagers et al. (2024) from ds004357: decoding

**Paper.** Grootswagers T, Robinson AK, Shatek SM, Carlson TA (2024). Mapping the dynamics of visual feature
coding: Insights into perception and integration. *PLoS Computational Biology* 20(1): e1011760.
[doi:10.1371/journal.pcbi.1011760](https://doi.org/10.1371/journal.pcbi.1011760). The claims file was written
from the version of record (main text, Methods, Table 1, legends) and the paper's code,
[Tijl/features-eeg](https://github.com/Tijl/features-eeg) at commit `dfc05dc`.

**Dataset.** [OpenNeuro ds004357](https://openneuro.org/datasets/ds004357/versions/1.0.1), snapshot 1.0.1,
doi:10.18112/openneuro.ds004357.v1.0.1. The paper names the dataset and no version. 1.0.1 is the most recent
snapshot; it differs from the only other one, 1.0.0, in three text files that now name the paper (shown below).

**What it holds.** Raw EEG of all 16 participants, 127 channels at 1000 Hz, event tables, and the authors' epochs
(`derivatives/cosmomvpa`). Everything here is computed from the raw recordings. The deposited epochs serve to check
the preprocessing, and give the event rows of sub-02, whose event table is wrong (cell `finding-sub02-events`).

**Method.** As the claims file gives it: 0.1 to 100 Hz, 250 Hz, epochs from -100 to 600 ms, regularised LDA on all
channels with one sequence left out, Bayes factors over participants, onset as the first of three consecutive time
points with BF > 10. `features_eeg.py` says where each parameter comes from. No step draws random numbers.
[... 325 more lines not kept]
```

```
.analyse_decoding(cont, ev, np.array([near, flat]))
    rereferenced = fe.average_reference(cont)
    D["deposited"][s] = fe.analyse_decoding(rereferenced, ev, np.array([near, flat])) if s in fe.AVERAGE_REFERENCED else D["recorded"][s]
    at, c = ev.marker.values // 4 + 25, names.index("Oz")
    sd = cont.std(1) * 0.0488281
    rows.append({"sub": s, "epochs 6.67 Hz": D["recorded"][s]["6.67 Hz"]["n_sequences"] * 256, "epochs 20 Hz": D["recorded"][s]["20 Hz"]["n_sequences"] * 256,
                 "channel SD uV, median": np.median(sd), "max": sd.max(), "channel": names[sd.argmax()], "channels > 200 uV": (sd > 200).sum(),
                 "deposited channels": channels[s], "r as recorded": np.corrcoef(cont[c, at], oz[s])[0, 1],
                 "r average ref.": np.corrcoef(rereferenced[c, at], oz[s])[0, 1], "s": time.time() - t0})
    del cont, rereferenced
print(pd.DataFrame(rows).round({"channel SD uV, median": 1, "max": 1, "r as recorded": 6, "r average ref.": 6, "s": 0}).to_string(index=False))
print(f"\n{time.time() - started:.0f} s so far")
--- out
Searchlight neighbours, e.g. {'Oz': ['POO2', 'POO1', 'OI2h', 'OI1h'], 'Cz': ['CCP1h', 'CCP2h', 'FCC1h', 'FCC2h'], 'O9': ['OI1h', 'POO9h', 'PO9', 'O1']}
Filter orders (high pass, low pass, resampling): (33000, 132, 130)

--- out
 sub  epochs 6.67 Hz  epochs 20 Hz  channel SD uV, median          max channel  channels > 200 uV  deposited channels  r as recorded  r average ref.     s
   1           10240         10240              17.100000   109.900002     Fp1                  0                 127       0.999999        0.879925  97.0
   2            7424          7936              19.000000   910.400024   AFF1h                  4                 127       0.999999        0.538678  56.0
[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 $TMPDIR/dec.txt | head -c 29000
```

```
ode directions in the recordings' headers
(the paper's code uses a FieldTrip layout of the same system); distances on a flat projection of them are the
variant.

=== 42 code ['claim:fig2a-central-occipital']
central = [c for c in names if re.fullmatch(r"(O|PO|POO|OI|I)(z|[1-4])h?", c)]
occipital = [c for c in names if re.fullmatch(r"(O|PO|POO|OI|I)(z|\d+)h?", c)]
print("set (a):", central, "\nset (b):", occipital)
second = (TIMES >= 160) & (TIMES <= 200)
sl0 = fe.SEARCHLIGHT[0]
for ref in G:
    for v, neighbours in enumerate(("nearest in space", "nearest on a flat layout")):
        rows = []
        for r in RATES:
            for k, f in enumerate(FEATURES):
                m = G[ref][r, f]["mean"]
                maps = np.mean([D[ref][s][r]["searchlight"][v, k] for s in SUBJECTS], axis=0)
                for label, t in (("first", TIMES[m.argmax()]), ("second", TIMES[second][m[second].argmax()]), ("180 ms", 180)):
                    x = maps[int(np.argmax(TIMES == t)) - sl0]
                    top = np.argsort(-x)[:4]
[... 362 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +87001 $TMPDIR/dec.txt | head -c 26000
```

**Agent calls Bash**

```bash
tail -c +113001 $TMPDIR/dec.txt
```

```
spatial frequency  onset 72 | (a) end 276: True | (b) end 276: True | (c) 0.88 of the points from 100 to 300 ms: True
recorded  20 Hz    contrast           onset 80 | (a) end 240: False | (b) end 324: True | (c) 0.76 of the points from 100 to 300 ms: True
deposited 6.67 Hz  spatial frequency  onset 68 | (a) end 532: True | (b) end 532: True | (c) 0.92 of the points from 70 to 500 ms: True
deposited 6.67 Hz  contrast           onset 72 | (a) end 476: True | (b) end 536: True | (c) 0.93 of the points from 70 to 500 ms: True
deposited 20 Hz    spatial frequency  onset 72 | (a) end 276: True | (b) end 296: True | (c) 0.90 of the points from 100 to 300 ms: True
deposited 20 Hz    contrast           onset 80 | (a) end 232: False | (b) end 324: True | (c) 0.75 of the points from 100 to 300 ms: True


=== 57 markdown 
**Result: reproduced.** Reading (c) holds for both features at both rates: 93% of the points from 70 to 500 ms at 6.67 Hz, and 88% and 76% of those from 100
to 300 ms at 20 Hz, have BF > 10. Reading (a) fails for contrast at 20 Hz, which ends at 240 ms, and reading (b) for
spatial frequency at 6.67 Hz, whose last single point is at 560 ms. The onsets at 20 Hz are 72 and 80 ms, as in Table 1, and
not about 100 ms.

=== 58 markdown 
## Interactions between features (Figure 4)

Decoding of each feature within each level of another, averaged per participant over the five time points centred
on the feature's peak.

[... 342 more lines not kept]
```

```
0                    116
6.67 Hz       orientation x SF  104.0 (104.0, 124.0) 136.0 (136.0, 184.0)         0.5051              28                     0                      0
  20 Hz      colour x contrast   96.0   (96.0, 96.0) 100.0 (100.0, 100.0)         0.5103              17                     0                      0
  20 Hz          SF x contrast   88.0   (88.0, 88.0) 104.0 (104.0, 104.0)         0.5141              25                     0                      0
  20 Hz            SF x colour   96.0  (84.0, 100.0) 124.0 (124.0, 124.0)         0.5318              29                     0                      0
  20 Hz orientation x contrast  128.0  (88.0, 160.0) 116.0 (116.0, 328.0)         0.5035              19                     0                     15
  20 Hz   orientation x colour    NaN     (nan, nan) 108.0  (80.0, 192.0)         0.5017               0                     0                    120
  20 Hz       orientation x SF  120.0 (100.0, 120.0) 112.0 (112.0, 120.0)         0.5037               5                     0                     78

deposited
   rate                         onset onset interval  peak  peak interval  peak accuracy  points BF > 10  of these before 0 ms  subsets without onset
6.67 Hz      colour x contrast   88.0   (88.0, 88.0) 100.0 (100.0, 148.0)         0.5102              38                     0                      0
6.67 Hz          SF x contrast   84.0   (84.0, 84.0) 172.0  (92.0, 176.0)         0.5141              50                     0                      0
6.67 Hz            SF x colour   80.0   (80.0, 80.0) 120.0 (120.0, 124.0)         0.5349              45                     0                      0
6.67 Hz orientation x contrast    NaN     (nan, nan) 100.0  (96.0, 116.0)         0.5018               0                     0                    120
6.67 Hz   orientation x colour    NaN  (92.0, 156.0) 168.0 (168.0, 168.0)         0.5032               2                     0                    118
6.67 Hz       
[... 324 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/sim.txt
```

```
=== 0 markdown 
# Reproducing Grootswagers et al. (2024) from ds004357: behaviour and neural dissimilarity

**Paper.** Grootswagers T, Robinson AK, Shatek SM, Carlson TA (2024). Mapping the dynamics of visual feature
coding: Insights into perception and integration. *PLoS Computational Biology* 20(1): e1011760.
[doi:10.1371/journal.pcbi.1011760](https://doi.org/10.1371/journal.pcbi.1011760). The claims file was written
from the version of record and the paper's code, [Tijl/features-eeg](https://github.com/Tijl/features-eeg) at commit
`dfc05dc`.

**Dataset.** [OpenNeuro ds004357](https://openneuro.org/datasets/ds004357/versions/1.0.1), snapshot 1.0.1,
doi:10.18112/openneuro.ds004357.v1.0.1, the most recent one; the paper names no version (see the header of
`reproduce_decoding.ipynb`, which also has the checks of the recordings).

**Outside input.** The similarity judgements of the 530 online participants are not in the dataset. They are in the
paper's code repository, `data_online_triplets/`, read at commit `dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c`.

| Claim | Data | Status |
|---|---|---|
| methods-models-orthogonal | dataset | tested here |
| fig6b-behaviour-feature-models | elsewhere (the paper's repository) | tested here |
[... 366 more lines not kept]
```

**Agent**

The report is all "reproduced", with requests for extra checks. Next I'll look at the remaining code, the record format and the external sources.

**Agent calls Bash**

```bash
date -u; nproc; free -g | head -2; grep -n "^def \|^SEARCHLIGHT\|^WINDOWS\|^_none" entries/grootswagers-2024/features_eeg.py; awk '/together, kept = /{f=1} f' entries/grootswagers-2024/features_eeg.py
grep -ln "verifications:" attempts/*.yaml | head -400 | tail -3; python - <<'E'
import yaml,glob
n=0
for f in sorted(glob.glob('attempts/*.yaml'),reverse=True):
    d=yaml.safe_load(open(f))
    v=d.get('verifications')
    if v and d['provenance'].get('agent',{}).get('protocol')=='pilot-20' and len(v)==1:
        print(f); print(yaml.safe_dump(v,sort_keys=False)[:3500]); break
E
grep -n "verification" -A60 schemas/*attempt* 2>/dev/null | head -120; ls schemas schema 2>/dev/null
```

**Agent calls Bash**

```bash
grep -n "fig2b-two-stages\|fig3-individual\|fig4-no-orientation\|s6-interactions\|fig2a-central\|disc-prolonged" claims/grootswagers-2024.yaml; for c in fig2b-two-stages fig3-individual-subjects fig4-no-orientation-interactions s6-interactions-20hz fig2a-central-occipital disc-prolonged-decoding; do python - $c <<'E'
import yaml,sys
d=yaml.safe_load(open('claims/grootswagers-2024.yaml'))
for c in d['claims']:
    if c['id']==sys.argv[1]: print('\n##',c['id']); print(c['statement']); print(c.get('criterion'))
E
done
grep -n -i "neighbour\|neighbor\|reference\|fold\|chunk" paper/*.txt | cut -c1-400 | head -40
```

**Agent calls Bash**

```bash
cd $TMPDIR; C=dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c; for u in https://api.github.com/repos/Tijl/features-eeg/git/trees/$C?recursive=1 https://raw.githubusercontent.com/CoSMoMVPA/CoSMoMVPA/master/mvpa/cosmo_chunkize.m https://api.github.com/repos/CoSMoMVPA/CoSMoMVPA/commits/master https://api.github.com/repos/fieldtrip/fieldtrip/commits/master; do curl -sSL -m 60 -w "%{http_code} $u\n" -o "$(basename "${u%%\?*}")" "$u"; done; ls -la; python3 -c "
import json;d=json.load(open('$C'))
for t in d['tree']:
    if not t['path'].startswith('data_online') : print(t['path'],t.get('size'))" | head -80
```

```
Exit code 2
Tue Dec 29 18:09:03 UTC 2026
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           4          14
61:def list_files(tag=VERSION):
70:def _get(url, byte_range=None):
85:def read_text(files, name):
89:def eeg_name(sub, suffix):
93:def read_header(files, sub):
107:def read_markers(files, sub):
116:def read_events_tsv(files, sub):
120:def open_derivative(files, sub):
126:def derivative_events(h):
132:def load_events(files, sub):
150:def download_raw(files, sub, nchan=127, workers=12):
168:def _firws(order, fc, window):
175:def preprocessing_kernel():
188:def preprocess(raw, workers=4):
210:def average_reference(cont):
[... 233 more lines not kept]
```

Result: not kept, because it reads the paper's text.

```
200 https://api.github.com/repos/Tijl/features-eeg/git/trees/dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c?recursive=1
200 https://raw.githubusercontent.com/CoSMoMVPA/CoSMoMVPA/master/mvpa/cosmo_chunkize.m
200 https://api.github.com/repos/CoSMoMVPA/CoSMoMVPA/commits/master
200 https://api.github.com/repos/fieldtrip/fieldtrip/commits/master
total 420
drwx------  3 runner runner    4096 Dec 29 18:08 -home-runner-work--temp
drwx------  3 runner runner    4096 Dec 29 18:08 -home-runner-work-encore-registry-encore-registry
drwx------  6 runner runner    4096 Dec 29 18:10 .
drwxrwxrwt 17 nobody nogroup   4096 Dec 29 18:10 ..
drwxr-xr-x  2 runner runner      40 Dec 29 18:10 bash-edit-diff
-rw-r--r--  1 runner runner   10083 Dec 29 18:10 cosmo_chunkize.m
-rw-r--r--  1 runner runner  137819 Dec 29 18:08 dec.txt
-rw-r--r--  1 runner runner  210012 Dec 29 18:10 dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c
-rw-r--r--  1 runner runner    4936 Dec 29 18:10 master
-rw-r--r--  1 runner runner     374 Dec 29 18:08 nb.py
drwx------  2 runner runner    4096 Dec 29 18:08 plugin-tool-staging
-rw-r--r--  1 runner runner   30229 Dec 29 18:08 sim.txt
.DS_Store 6148
.gitignore 21
README.md 355
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/auth && cd $TMPDIR/auth; B=https://raw.githubusercontent.com/Tijl/features-eeg/dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c
{ for s in $(seq -w 1 16); do echo results/sub-${s}_decoding.mat; echo results/sub-${s}_decoding_interactions.mat; echo results/sub-${s}_decoding_searchlight.mat; done; echo results/stats_decoding_interactions.mat; echo results/stats_decoding.mat; for c in run_searchlight_decoding run_decoding_timegen run_decoding run_preprocessing stats_decoding_interactions plot_decoding_interactions run_decoding_interactions plot_searchlight_maps plot_decoding; do echo code/$c.m; done; } | xargs -P 12 -I{} sh -c 'curl -sSfL -m 120 -o "$(basename {})" '$B'/{} || echo FAIL {}'
ls | wc -l; cat run_searchlight_decoding.m run_decoding_timegen.m run_preprocessing.m; cat stats_decoding_interactions.m; cat ../cosmo_chunkize.m | sed -n 60,330p; python3 -c "
import json
for f in ('master',): print(json.load(open('$TMPDIR/'+f))['sha'])"
```

**Agent calls Bash**

```bash
cat tools/entry.py | grep -n "def \|size\|limit\|MB" | head -80; ls ~/.cache 2>/dev/null; ls -d .venv* entries/.venv* 2>/dev/null; which uv python; ls tools | head -50; sed -n '/"verifications"/,/^    }/p' schemas/attempt.schema.json | head -150
```

```
59
function run_searchlight_decoding(subjectnr)

%%
if ismac
    if isempty(which('cosmo_wtf'))
        addpath('~/CoSMoMVPA/mvpa')
    end
    addpath('~/Dropbox (Personal)/MATLAB/fieldtrip-20171104/')
else %on HPC
    addpath('../CoSMoMVPA/mvpa');
    addpath('../fieldtrip')
    % start cluster, give it a unique directory
    % starting a pool can fail when 2 procs are requesting simultaneous
    % thus try again after a second until success
    pool=[];
    while isempty(pool)
        try
            pc = parcluster('local');
            pc.JobStorageLocation=tempdir;
[... 527 more lines not kept]
```

```
71:MAX_LITERAL_NUMBERS = 200                 # more numbers than this in one literal is "embedded data"
73:EMBEDDED_IMAGE = re.compile(r"data:image/|iVBORw0KGgo|/9j/4AAQ")
76:LONG_LITERAL = re.compile(r"[\[(]\s*(?:-?\d+\.?\d*(?:e-?\d+)?\s*,\s*){%d,}" % MAX_LITERAL_NUMBERS)
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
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
182:def check(entry_dir: Path) -> Report:
475:def _local_data(code: str, start: int) -> bool:
488:def _derivation_checks(report: Report, where, code: str) -> None:
[... 179 more lines not kept]
```

**Agent**

`cosmo_chunkize` settles point 8: with balanced sequences it takes every other one in sequence order, which is exactly what the notebook does. Next, a comparison with the authors' own results.

**Agent calls Bash**

```bash
uv venv -q --python 3.13 $TMPDIR/venv && uv pip install -q --python $TMPDIR/venv/bin/python -r entries/grootswagers-2024/requirements.lock.txt 2>&1 | tail -3
cat > $TMPDIR/look.py <<'E'
import h5py,sys,os,numpy as np
d=os.environ['TMPDIR']+'/auth/'
def show(h,p='',depth=0):
    for k in h:
        if k.startswith('#'): continue
        v=h[k]
        if isinstance(v,h5py.Group):
            print(p+k+'/'); depth<4 and show(v,p+'  ',depth+1)
        else: print(p+k,v.shape,v.dtype)
for f in ['sub-07_decoding.mat','sub-07_decoding_interactions.mat','sub-07_decoding_searchlight.mat','stats_decoding_interactions.mat']:
    print('##',f)
    try:
        with h5py.File(d+f) as h: show(h) if 'stats' not in f else print(list(h['stats']))
    except OSError:
        import scipy.io as s; m=s.loadmat(d+f,squeeze_me=True,struct_as_record=False); print([k for k in m]); 
        r=m.get('res') 
        if r is not None: print(r._fieldnames, r.samples.shape, r.sa._fieldnames, r.a._fieldnames)
        st=m.get('stats')
        if st is not None: print(st._fieldnames, st.soa150._fieldnames, st.soa150.sf.ori._fieldnames, st.soa150.sf.ori.diffbf)
E
$TMPDIR/venv/bin/python -I $TMPDIR/look.py
```

```
## sub-07_decoding.mat
res/
  a/
    fdim/
      labels (1, 1) object
      values (1, 1) object
    meeg (2,) uint64
  fa/
    center_ids (175, 1) float64
    time (175, 1) float64
  sa/
    labels (1, 8) object
    soaduration (1, 8) float64
    subject (1, 8) float64
    targetfeature (1, 8) float64
    targetname (1, 8) object
  samples (175, 8) float64
## sub-07_decoding_interactions.mat
res/
  a/
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t1.py <<'E'
import sys,time,h5py,os
sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np, features_eeg as fe
A=os.environ['TMPDIR']+'/auth/'
t0=time.time(); files=fe.list_files()
s=int(sys.argv[1])
d=fe.open_derivative(files,s); ds=d['ds/samples']; print(s,'deriv',ds.shape,ds.dtype,ds.chunks,ds.compression, files[f'derivatives/cosmomvpa/sub-{s:02d}_task-rsvp_cosmomvpa.mat']['size']/1e9)
t=time.time(); ds[50*(ds.shape[0]//175):50*(ds.shape[0]//175)+4]; print('4 rows',time.time()-t)
ev=fe.load_events(files,s); raw=fe.download_raw(files,s); print('dl',time.time()-t0)
c=fe.preprocess(raw); del raw; print('pp',time.time()-t0)
lev=fe.stimulus_levels(ev)
none=fe._none; nn=np.zeros((0,127,5),np.int64)
h=h5py.File(A+f'sub-{s:02d}_decoding.mat'); a=h['res/samples'][()].T
print('sa',h['res/sa/soaduration'][()],h['res/sa/targetfeature'][()], h5py.File(A+f'sub-{s:02d}_decoding_searchlight.mat')['res/samples'].shape[0]//175)
for name,x in (('rec',c),('avg',fe.average_reference(c))):
    for r,(rate,soa) in enumerate(fe.RATES.items()):
        X,seq=fe.epochs(x,ev,soa); t=time.time()
        acc,_=fe.decode(X,np.arange(256)[None],lev.T[None].copy(),4,np.arange(len(seq)),none,nn[:, :X.shape[3]] ,0,0)
        b=a[4*r:4*r+4]
        print(name,rate,'max|diff|',np.abs(acc[0]-b).max(),'mean|diff|',np.abs(acc[0]-b).mean(),'trials',np.abs(acc[0]-b).max()*256*len(seq),'exact',(np.abs(acc[0]-b)<1e-9).mean(), f'{time.time()-t:.0f}s')
E
for s in 1 9 12; do NUMBA_NUM_THREADS=1 $TMPDIR/venv/bin/python $TMPDIR/t1.py $s > $TMPDIR/t1_$s.txt 2>&1 & done; wait; cat $TMPDIR/t1_*.txt; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "result\|repository" ~/work/encore-registry/encore-registry/claims/grootswagers-2024.yaml | head -30; F=$(python3 -c "import json;print(json.load(open('$TMPDIR/dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c'))['sha'])"); mkdir -p src; cd src; for u in mvpa/cosmo_meeg_chan_neighborhood.m mvpa/cosmo_meeg_chan_neighbors.m mvpa/cosmo_meeg_find_layout.m; do curl -sSfL -O https://raw.githubusercontent.com/CoSMoMVPA/CoSMoMVPA/1dc3bf1d56f7641564e4dc2e9427fd2fd3140c80/$u; done; grep -n "count" cosmo_meeg_chan_neighborhood.m cosmo_meeg_chan_neighbors.m | head -40; curl -sSfL "https://api.github.com/repos/fieldtrip/fieldtrip/git/trees/master:template/layout" | python3 -c "import json,sys; print([t['path'] for t in json.load(sys.stdin)['tree'] if 'eeg' in t['path'].lower() or '1005' in t['path'] or '128' in t['path']])"; ls
```

```
1 deriv (22225, 20480) float64 (1, 6826) gzip 3.566066897
4 rows 0.6986935138702393
dl 9.24060606956482
pp 26.336792469024658
sa [[0.15 0.15 0.15 0.15 0.05 0.05 0.05 0.05]] [[1. 2. 3. 4. 1. 2. 3. 4.]] 127
rec 6.67 Hz max|diff| 0.0010742187499999667 mean|diff| 0.00021470424107143424 trials 10.999999999999659 exact 0.16142857142857142 40s
rec 20 Hz max|diff| 0.0008789062500000333 mean|diff| 0.00022321428571428937 trials 9.000000000000341 exact 0.10857142857142857 4s
avg 6.67 Hz max|diff| 0.004785156250000033 mean|diff| 0.0010800781250000027 trials 49.00000000000034 exact 0.018571428571428572 4s
avg 20 Hz max|diff| 0.004199218749999983 mean|diff| 0.001048130580357142 trials 42.99999999999983 exact 0.02857142857142857 4s
12 deriv (22400, 20480) float64 (1, 6826) gzip 3.592310682
4 rows 0.66587233543396
dl 9.174865245819092
pp 25.121845722198486
sa [[0.15 0.15 0.15 0.15 0.05 0.05 0.05 0.05]] [[1. 2. 3. 4. 1. 2. 3. 4.]] 127
rec 6.67 Hz max|diff| 0.0014648437499999445 mean|diff| 0.0002671595982142901 trials 14.999999999999432 exact 0.11714285714285715 27s
rec 20 Hz max|diff| 0.0016601562500000444 mean|diff| 0.00032128906250000083 trials 17.000000000000455 exact 0.12714285714285714 4s
avg 6.67 Hz max|diff| 0.00390625 mean|diff| 0.0007890625000000014 trials 40.0 exact 0.032857142857142856 4s
avg 20 Hz max|diff| 0.004199218749999956 mean|diff| 0.0009659598214285714 trials 42.999999999999545 exact 0.024285714285714285 4s
9 deriv (22400, 20480) float64 (1, 6826) gzip 3.592977543
4 rows 0.6286106109619141
[... 8 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/src; CS=$(curl -sS https://api.github.com/repos/CoSMoMVPA/CoSMoMVPA/commits/master | python3 -c "import json,sys;print(json.load(sys.stdin)['sha'])"); FT=1dc3bf1d56f7641564e4dc2e9427fd2fd3140c80; echo cosmo $CS ft $FT
for u in cosmo_meeg_chan_neighborhood cosmo_meeg_chan_neighbors cosmo_meeg_find_layout cosmo_chunkize; do curl -sSfL -O https://raw.githubusercontent.com/CoSMoMVPA/CoSMoMVPA/$CS/mvpa/$u.m & done; for l in EEG1005 EEG1010 EEG1020 elec1005 natmeg_customized_eeg1005; do curl -sSfL -O https://raw.githubusercontent.com/fieldtrip/fieldtrip/$FT/template/layout/$l.lay & done; wait
cmp cosmo_chunkize.m ../cosmo_chunkize.m && echo same; sed -n '/function/,$p' cosmo_meeg_chan_neighbors.m | grep -v "^ *%" | head -330; grep -v "^ *%" cosmo_meeg_find_layout.m | head -230; head -4 *.lay; wc -l *.lay
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp.py <<'E'
# authors' interactions BF and searchlight best channels, all offline from their result files
import h5py,os,sys,numpy as np
sys.path.insert(0,'entries/grootswagers-2024'); import features_eeg as fe
A=os.environ['TMPDIR']+'/auth/'
print('channels in searchlight results',[h5py.File(A+f'sub-{s:02d}_decoding_searchlight.mat')['res/samples'].shape[0]//175 for s in range(1,17)])
R=[];sa=None
for s in range(1,17):
    h=h5py.File(A+f'sub-{s:02d}_decoding_interactions.mat'); R.append(h['res/samples'][()].T)
    sa={k:h['res/sa/'+k][()].ravel() for k in ('soaduration','targetfeature','constantfeature','constantfeatlevel')}
R=np.array(R)
for soa,rate in ((.15,'6.67 Hz'),(.05,'20 Hz')):
  for f,b,c in ((2,1,112),(3,1,112),(4,1,96),(1,2,120),(1,3,120),(1,4,120),(3,4,112)):
    i=int(np.argmax(fe.TIMES==c)); x=np.array([R[:,(sa['soaduration']==soa)&(sa['targetfeature']==f)&(sa['constantfeature']==b)&(sa['constantfeatlevel']==l)][:,0,i-2:i+3].mean(1) for l in range(4)]).T
    print(rate,f,'by',b,x.mean(0).round(4),{(p+1,q+1):round(float(fe.bayes_factor((x[:,p]-x[:,q])[:,None],0,fe.TWO_SIDED)[0]),3) for p in range(4) for q in range(p+1,4)})
E
$TMPDIR/venv/bin/python $TMPDIR/cmp.py
```

```
channels in searchlight results [127, 127, 127, 127, 127, 127, 127, 127, 127, 127, 127, 127, 127, 127, 127, 127]
6.67 Hz 2 by 1 [0.3639 0.3542 0.3543 0.3636] {(1, 2): 1.766, (1, 3): 0.377, (1, 4): 0.013, (2, 3): 0.013, (2, 4): 7.234, (3, 4): 2.355}
6.67 Hz 3 by 1 [0.325  0.3243 0.3234 0.3274] {(1, 2): 0.015, (1, 3): 0.02, (1, 4): 0.029, (2, 3): 0.015, (2, 4): 0.066, (3, 4): 0.072}
6.67 Hz 4 by 1 [0.3278 0.3239 0.3237 0.3264] {(1, 2): 0.252, (1, 3): 0.319, (1, 4): 0.022, (2, 3): 0.013, (2, 4): 0.049, (3, 4): 0.068}
6.67 Hz 1 by 2 [0.2591 0.263  0.2663 0.2574] {(1, 2): 0.172, (1, 3): 0.36, (1, 4): 0.018, (2, 3): 0.112, (2, 4): 0.267, (3, 4): 4.906}
6.67 Hz 1 by 3 [0.2606 0.2611 0.2592 0.2613] {(1, 2): 0.017, (1, 3): 0.02, (1, 4): 0.016, (2, 3): 0.045, (2, 4): 0.013, (3, 4): 0.06}
6.67 Hz 1 by 4 [0.2611 0.2583 0.2587 0.2558] {(1, 2): 0.074, (1, 3): 0.042, (1, 4): 0.737, (2, 3): 0.013, (2, 4): 0.038, (3, 4): 0.07}
6.67 Hz 3 by 4 [0.3368 0.3389 0.3351 0.3316] {(1, 2): 0.026, (1, 3): 0.017, (1, 4): 0.042, (2, 3): 0.067, (2, 4): 0.171, (3, 4): 0.044}
20 Hz 2 by 1 [0.3356 0.3264 0.3199 0.3331] {(1, 2): 7.832, (1, 3): 132.661, (1, 4): 0.052, (2, 3): 1.279, (2, 4): 0.731, (3, 4): 15.447}
20 Hz 3 by 1 [0.3083 0.3008 0.304  0.3085] {(1, 2): 1.186, (1, 3): 0.263, (1, 4): 0.013, (2, 3): 0.065, (2, 4): 0.806, (3, 4): 0.471}
20 Hz 4 by 1 [0.2976 0.2927 0.294  0.2947] {(1, 2): 0.168, (1, 3): 0.21, (1, 4): 0.051, (2, 3): 0.02, (2, 4): 0.027, (3, 4): 0.015}
20 Hz 1 by 2 [0.2601 0.2595 0.2589 0.254 ] {(1, 2): 0.015, (1, 3): 0.018, (1, 4): 0.284, (2, 3): 0.015, (2, 4): 0.31, (3, 4): 0.333}
20 Hz 1 by 3 [0.2519 0.257  0.2575 0.2575] {(1, 2): 0.126, (1, 3): 0.721, (1, 4): 0.292, (2, 3): 0.013, (2, 4): 0.013, (3, 4): 0.012}
20 Hz 1 by 4 [0.2623 0.2599 0.2575 0.2531] {(1, 2): 0.078, (1, 3): 0.267, (1, 4): 24.386, (2, 3): 0.036, (2, 4): 1.144, (3, 4): 0.228}
20 Hz 3 by 4 [0.3174 0.3192 0.3107 0.2971] {(1, 2): 0.036, (1, 3): 0.993, (1, 4): 56.047, (2, 3): 5.303, (2, 4): 2555.126, (3, 4): 18.8
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
date -u
cat > $TMPDIR/p1.py <<'E'
# layout neighbours
import os,sys; sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np, features_eeg as fe
files=fe.list_files(); h=fe.read_header(files,1); names=h['names']
for lay in ('EEG1005','elec1005'):
    L={l.split()[5]:tuple(map(float,l.split()[1:3])) for l in open(os.environ['TMPDIR']+f'/src/{lay}.lay') if len(l.split())==6}
    ren={'O9':'I1','O10':'I2'}
    print(lay,'missing',[n for n in names if ren.get(n,n) not in L],'missing w/o rename',[n for n in names if n not in L], 'I1' in names)
    P=np.array([L.get(ren.get(n,n),(np.nan,np.nan)) for n in names]); d=np.linalg.norm(P[:,None]-P[None],axis=2)
    print('ties at 4/5 or 5/6:',[(names[i],np.round(np.sort(d[i])[3:6],5).tolist()) for i in range(127) if np.sort(d[i])[4]-np.sort(d[i])[3]<1e-6 or np.sort(d[i])[5]-np.sort(d[i])[4]<1e-6][:30])
    o=np.argsort(d,1,kind='stable')[:,:5]; near=fe.nearest_channels(h['pos'])
    same=[set(o[i])==set(near[i]) for i in range(127)]; print('same sets as header 5:',sum(same)); 
    for n in ('Oz','O9','O10','POO2','PO4','Iz','Cz'):
        if n in names: print(n,[names[k] for k in o[names.index(n)][1:]],[names[k] for k in near[names.index(n)][1:]])
E
cat > $TMPDIR/p2.py <<'E'
# epochs, streamed by chunk
import sys,time,zlib; sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np, features_eeg as fe, concurrent.futures as cf, resource
files=fe.list_files(); s=int(sys.argv[1]); step=int(sys.argv[2])
t=time.time(); h=fe.open_derivative(files,s); ds=h['ds/samples']; nch=ds.shape[0]//175
print(ds.shape, ds.shuffle, ds.compression_opts, ds.fletcher32, ds.id.get_num_chunks())
i0=ds.id.get_chunk_info_by_coord((0,0)); i1=ds.id.get_chunk_info_by_coord((0,6826)); i3=ds.id.get_chunk_info_by_coord((1,0)); print(i0,i1,i3,time.time()-t)
t=time.time()
for k in range(0,ds.shape[0],nch*step*4):
    [ds.id.get_chunk_info_by_coord((k+c,o)) for c in range(nch) for o in range(0,ds.shape[1],6826)]
print('infos for 1/%d'%(4*step),time.time()-t)
E
cat > $TMPDIR/p3.py <<'E'
# conjunction solver vs exact, and permutation null, one participant
import sys,time; sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np, features_eeg as fe
files=fe.list_files(); s=int(sys.argv[1]); ev=fe.load_events(files,s); raw=fe.download_raw(files,s); c=fe.preprocess(raw); del raw
lev=fe.stimulus_levels(ev); X,seq=fe.epochs(c,ev,0.15); S=len(seq); cells,combos=fe.conjunction_design(lev)
T=[int(np.argmax(fe.TIMES==t)) for t in (100,148)]
fe.decode_conjunctions(X[T[:1]],cells[:1],combos[:1])
t=time.time(); acc,direct=fe.decode_conjunctions(X[T].copy(),cells,combos); print('fast',time.time()-t,direct)
def exact(x,cells,combos):
    out=np.zeros((len(cells),len(combos))); C=x.shape[2]; y=np.r_[np.zeros(32,int),np.ones(32,int)]
    for p in range(len(cells)):
        for q,co in enumerate(combos):
            Z=x[:,np.concatenate([cells[p,k] for k in co])].astype(float); Z=Z-Z.mean((0,1))
            G=np.einsum('sic,sid->scd',Z,Z,optimize=True); m=np.stack([Z[:,:32].sum(1),Z[:,32:].sum(1)],1); npc=32*(S-1)
            M=(m.sum(0)-m)/npc; W=(G.sum(0)-G-npc*np.einsum('skc,skd->scd',M,M))/(2*npc)
            W+=fe.LAMBDA*np.trace(W,axis1=1,axis2=2)[:,None,None]/C*np.eye(C)
            w=np.linalg.solve(W,(M[:,0]-M[:,1])[:,:,None])[:,:,0]
            sc=np.einsum('sic,sc->si',Z,w)-0.5*np.einsum('sc,sc->s',w,M.sum(1))[:,None]
            out[p,q]=((sc>=0)==(y==0)).mean()
    return out
t=time.time(); e=np.array([exact(X[k],cells[:2],combos) for k in T]).transpose(1,2,0); d=acc[:2]-e
print(s,'exact time for 2 of 6 pairs',time.time()-t,'mean diff over 36',np.abs(d.mean(1)).max(),'max single',np.abs(d).max(),'trials',np.abs(d).max()*64*S)
rng=np.random.default_rng(0); L=np.array([rng.permutation(lev[:,0]) for _ in range(40)])
t=time.time(); a,_=fe.decode(X,np.arange(256)[None],L[None],4,np.arange(S),fe._none,np.zeros((0,127,5),np.int64),0,0); print('null 40 targets',time.time()-t,a.mean(),a.max())
E
P=$TMPDIR/venv/bin/python; (time $P $TMPDIR/p1.py) > $TMPDIR/o1 2>&1 & (time $P $TMPDIR/p2.py 1 5) > $TMPDIR/o2 2>&1 & (NUMBA_NUM_THREADS=2 timeout 280 $P $TMPDIR/p3.py 9) > $TMPDIR/o3 2>&1 & wait; cat $TMPDIR/o1 $TMPDIR/o2 $TMPDIR/o3; date -u
```

```
Exit code 143
Command timed out after 1h 0m 0s
Tue Dec 29 18:13:19 UTC 2026
```

**Agent**

That cost an hour: only one of the three scripts had a timeout. From here on every command gets one. First, which script hung?

**Agent calls Bash**

```bash
date -u; pkill -f "$TMPDIR/p[123].py"; cat $TMPDIR/o1; echo; echo ---; cat $TMPDIR/o2; echo ---; cat $TMPDIR/o3; free -g | head -2; uptime
```

```
Tue Dec 29 19:13:24 UTC 2026
EEG1005 missing [] missing w/o rename ['O9', 'O10'] False
ties at 4/5 or 5/6: [('Fz', [0.06247, 0.06247, 0.07512]), ('Pz', [0.06253, 0.06253, 0.07514]), ('Oz', [0.0762, 0.0762, 0.0952]), ('Cz', [0.06529, 0.06529, 0.09001]), ('AFz', [0.06333, 0.06333, 0.09516]), ('CPz', [0.06511, 0.06511, 0.08636])]
same sets as header 5: 85
Oz ['POO1', 'POO2', 'OI1h', 'OI2h'] ['POO2', 'POO1', 'OI2h', 'OI1h']
O9 ['OI1h', 'POO9h', 'O1', 'PO9'] ['OI1h', 'POO9h', 'PO9', 'O1']
O10 ['OI2h', 'POO10h', 'O2', 'PO10'] ['OI2h', 'POO10h', 'PO10', 'O2']
POO2 ['Oz', 'POz', 'O2', 'PO4'] ['Oz', 'POz', 'PO4', 'O2']
PO4 ['PPO6h', 'O2', 'POO2', 'PPO2h'] ['PPO6h', 'POO2', 'O2', 'P4']
Cz ['FCC1h', 'FCC2h', 'CCP1h', 'CCP2h'] ['CCP1h', 'CCP2h', 'FCC1h', 'FCC2h']
elec1005 missing [] missing w/o rename ['O9', 'O10'] False
ties at 4/5 or 5/6: [('C3', [0.06736, 0.06736, 0.09006]), ('Cz', [0.06542, 0.06542, 0.08992]), ('C4', [0.06754, 0.06754, 0.08995]), ('C1', [0.06576, 0.06576, 0.08999]), ('C5', [0.07019, 0.07019, 0.09006]), ('C6', [0.07019, 0.07019, 0.08995]), ('C2', [0.06601, 0.06601, 0.08992])]
same sets as header 5: 86
Oz ['POO1', 'POO2', 'OI2h', 'OI1h'] ['POO2', 'POO1', 'OI2h', 'OI1h']
O9 ['OI1h', 'POO9h', 'O1', 'PO9'] ['OI1h', 'POO9h', 'PO9', 'O1']
O10 ['OI2h', 'POO10h', 'O2', 'PO10'] ['OI2h', 'POO10h', 'PO10', 'O2']
POO2 ['Oz', 'POz', 'O2', 'PO4'] ['Oz', 'POz', 'PO4', 'O2']
PO4 ['PPO6h', 'O2', 'POO2', 'PPO2h'] ['PPO6h', 'POO2', 'O2', 'P4']
Cz ['FCC2h', 'CCP2h', 'FCC1h', 'CCP1h'] ['CCP1h', 'CCP2h', 'FCC1h', 'FCC2h']

[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/grootswagers-2024/features_eeg.py'
s=open(p).read()
a="""                                slhits[v, c] += _small(Zt, first[f], first[f + 1], n, labels[m, q], W, M,
                                                       neighbours[v, c], lam, *work)"""
b="""                                ch = neighbours[v, c]
                                slhits[v, c] += _small(Zt, first[f], first[f + 1], n, labels[m, q], W, M,
                                                       ch[ch >= 0], lam, *work)"""
assert a in s; s=s.replace(a,b)
a="""    neighbours (map, channel, 5) and the time points sl_from to sl_to give the channel searchlights, for set 0."""
assert a in s; s=s.replace(a,"""    neighbours (map, channel, 5), filled with -1 where a channel has fewer, and the time points sl_from to sl_to
    give the channel searchlights, for set 0.""")
open(p,'w').write(s)
E
cat > $TMPDIR/p4.py <<'E'
import sys,time; sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np, features_eeg as fe, fsspec,h5py
files=fe.list_files(); s=int(sys.argv[1]); kind=sys.argv[2]
ev=fe.load_events(files,s); 
u=files[f"derivatives/cosmomvpa/sub-{s:02d}_task-rsvp_cosmomvpa.mat"]["url"]
kw=dict(cache_options={'maxblocks':64}) if kind=='blockcache' else {}
f=fsspec.open(u,block_size=2**22 if kind=='blockcache' else 2**20,cache_type=kind,**kw).open(); h=h5py.File(f,'r'); ds=h['ds/samples']; n=ds.shape[0]//175
for k in (0,50,100):
    t=time.time(); a=ds[n*k:n*(k+1)]; print(s,kind,k,a.shape,round(time.time()-t,1),flush=True)
E
cat > $TMPDIR/p5.py <<'E'
import sys,time,os,h5py; sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np, features_eeg as fe
T=os.environ['TMPDIR']; files=fe.list_files(); s=int(sys.argv[1]); h=fe.read_header(files,s); names=h['names']
L={l.split()[5]:tuple(map(float,l.split()[1:3])) for l in open(T+'/src/EEG1005.lay') if len(l.split())==6}
ren={'O9':'I1','O10':'I2'}; P=np.array([L[ren.get(n,n)] for n in names]); d=np.linalg.norm(P[:,None]-P[None],axis=2)
def nb(k):
    o=np.argsort(d,1,kind='stable'); out=np.full((127,5),-1)
    for i in range(127):
        r=d[i,o[i,k-1]]; m=o[i][d[i,o[i]]<=r+1e-12]; out[i,:len(m)]=m[:5]
    return out
maps=np.array([fe.nearest_channels(h['pos']),nb(5),nb(4)])
print((maps[2]>=0).sum(1).tolist().count(5),'channels with ties')
ev=fe.load_events(files,s); c=fe.preprocess(fe.download_raw(files,s)); lev=fe.stimulus_levels(ev)
a=h5py.File(T+f'/auth/sub-{s:02d}_decoding_searchlight.mat')['res/samples'][()].T.reshape(8,175,127)
t=time.time()
for r,soa in enumerate((.15,.05)):
    X,seq=fe.epochs(c,ev,soa); i0=int(np.argmax(fe.TIMES==96)); 
    _,sl=fe.decode(X[i0:i0+8],np.arange(256)[None],lev.T[None].copy(),4,np.arange(len(seq)),fe._none,maps,0,8)
    b=a[4*r:4*r+4,i0:i0+8]
    for rr in (0,1): print(soa,'vs authors rows of SOA',rr,[round(float(np.abs(sl[m]-a[4*rr:4*rr+4,i0:i0+8]).mean()),5) for m in range(3)])
print(time.time()-t, h5py.File(T+f'/auth/sub-{s:02d}_decoding_searchlight.mat')['res/sa/soaduration'][()])
E
P=$TMPDIR/venv/bin/python; (NUMBA_NUM_THREADS=2 timeout 110 $P $TMPDIR/p5.py 1 > $TMPDIR/o5 2>&1) & (timeout 60 $P $TMPDIR/p4.py 7 readahead > $TMPDIR/o6 2>&1) & (timeout 60 $P $TMPDIR/p4.py 8 blockcache > $TMPDIR/o7 2>&1) & wait; cat $TMPDIR/o[567]; date -u
```

```
6 channels with ties
0.15 vs authors rows of SOA 0 [0.00345, 0.00339, 0.00019]
0.15 vs authors rows of SOA 1 [0.00987, 0.01008, 0.00873]
0.05 vs authors rows of SOA 0 [0.00841, 0.0081, 0.00873]
0.05 vs authors rows of SOA 1 [0.00323, 0.00315, 0.00018]
29.66956877708435 [[0.15 0.15 0.15 0.15 0.05 0.05 0.05 0.05]]
7 readahead 0 (128, 20480) 15.6
7 readahead 50 (128, 20480) 14.2
7 readahead 100 (128, 20480) 13.5
8 blockcache 0 (128, 20480) 1.0
8 blockcache 50 (128, 20480) 1.0
8 blockcache 100 (128, 20480) 1.2
Tue Dec 29 19:14:33 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_helper.py <<'E'
p='entries/grootswagers-2024/features_eeg.py'
s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("""- Onset, peak and jackknife: Methods, "Statistical inference", and stats_decoding.m.
""","""- Onset, peak and jackknife: Methods, "Statistical inference", and stats_decoding.m.
- Reference: the online one, as recorded. The Methods and run_preprocessing.m name no other, and the authors'
  published results (results/ in the paper's repository) have 127 channels for every participant (`published`).
- Searchlight: a channel and its 4 nearest neighbours (Methods; Figure 2A legend). The code's version, a count of 4
  with the channel itself on FieldTrip's layout, is a variant (`layout_neighbours`).
""")
rep("""    return h5py.File(fsspec.open(files[name]["url"], block_size=2 ** 20, cache_type="readahead").open(), "r")
""","""    return h5py.File(fsspec.open(files[name]["url"], block_size=2 ** 22, cache_type="blockcache",
                                 cache_options={"maxblocks": 32}).open(), "r")
""")
rep("""# ---------------------------------------------------------------- statistics
_bf_tables""","""FIELDTRIP = "https://raw.githubusercontent.com/fieldtrip/fieldtrip/1dc3bf1d56f7641564e4dc2e9427fd2fd3140c80/"


def layout_neighbours(names, count):
    \"\"\"The `count` channels nearest to each channel, itself among them, on FieldTrip's EEG1005 layout, as
    CoSMoMVPA's cosmo_meeg_chan_neighbors finds them: distances in the plane, and channels tied for the last place
    all taken. O9 and O10 are looked up as I1 and I2, as run_searchlight_decoding.m does. Filled with -1 to 5.\"\"\"
    rows = [r.split() for r in _get(FIELDTRIP + "template/layout/EEG1005.lay").decode().splitlines()]
    at = {r[5]: (float(r[1]), float(r[2])) for r in rows if len(r) == 6}
    p = np.array([at[{"O9": "I1", "O10": "I2"}.get(n, n)] for n in names])
    d = np.linalg.norm(p[:, None] - p[None], axis=2)
    out = np.full((len(names), 5), -1)
    for c, order in enumerate(np.argsort(d, axis=1, kind="stable")):
        near = order[d[c, order] <= d[c, order[count - 1]] + 1e-12]
        out[c, :len(near)] = near
    return out


# ---------------------------------------------------------------- statistics
_bf_tables""")
rep("""# ---------------------------------------------------------------- one recording
""","""# ---------------------------------------------------------------- checks
def published(name):
    \"\"\"A result file of the paper's repository (results/), at the commit of the code. Used only to compare with.\"\"\"
    url = f"https://raw.githubusercontent.com/{BEHAVIOUR_REPO}/{BEHAVIOUR_COMMIT}/results/{name}"
    return h5py.File(io.BytesIO(_get(url)), "r")


def epoch_agreement(files, sub, cont, ev, times):
    \"\"\"Correlation over all trials of every recorded channel's epochs made here with the authors' deposited ones,
    (time, channel). cont must have the channels of the deposited file, in its order.\"\"\"
    h = open_derivative(files, sub)["ds/samples"]
    n = h.shape[0] // len(TIMES)
    out = []
    for t in times:
        k = int(np.argmax(TIMES == t))
        a = h[n * k:n * (k + 1)][:127]
        b = cont[:127, ev.marker.values // 4 + k - PRE].astype(np.float64)
        a, b = a - a.mean(1, keepdims=True), b - b.mean(1, keepdims=True)
        out.append((a * b).sum(1) / np.sqrt((a ** 2).sum(1) * (b ** 2).sum(1)))
    return np.array(out)


def null_curves(cont, ev, seeds, sub, n=4):
    \"\"\"Time courses at 6.67 Hz with the four classes given to the 256 stimuli at random, `n` for each seed:
    (seed, n, time). The folds, the classifier and the data are those of the main decoding.\"\"\"
    X, seqs = epochs(cont, ev, RATES["6.67 Hz"])
    labels = np.array([np.random.default_rng([seed, sub]).permuted(np.tile(np.repeat(np.arange(4), 64), (n, 1)), axis=1)
                       for seed in seeds]).reshape(-1, 256)
    acc, _ = decode(X, np.arange(256)[None], labels[None].copy(), 4, np.arange(len(seqs)), _none,
                    np.zeros((0, X.shape[3], 5), np.int64), 0, 0)
    return acc[0].reshape(len(seeds), n, -1)


def conjunctions_exact(x, cells, combos, lam=LAMBDA):
    \"\"\"decode_conjunctions at one time point (sequence, stimulus, channel), with each left-out classifier's matrix
    built in full in double precision and solved directly.\"\"\"
    S, _, C = x.shape
    out = np.empty((len(cells), len(combos)))
    npc = 32 * (S - 1)
    for p in range(len(cells)):
        for q, four in enumerate(combos):
            Z = x[:, np.concatenate([cells[p, k] for k in four])].astype(np.float64)
            Z -= Z.mean((0, 1))
            m = np.stack([Z[:, :32].sum(1), Z[:, 32:].sum(1)], axis=1)
            M = (m.sum(0) - m) / npc
            G = np.matmul(Z.transpose(0, 2, 1), Z)
            W = (G.sum(0) - G - npc * np.matmul(M.transpose(0, 2, 1), M)) / (2 * npc)
            W += lam * np.trace(W, axis1=1, axis2=2)[:, None, None] / C * np.eye(C)
            w = np.linalg.solve(W, (M[:, 0] - M[:, 1])[:, :, None])[:, :, 0]
            y = np.matmul(Z, w[:, :, None])[:, :, 0] - 0.5 * (w * M.sum(1)).sum(1)[:, None]
            out[p, q] = ((y >= 0) == (np.arange(64) < 32)).mean()
    return out


# ---------------------------------------------------------------- one recording
""")
rep("""left out and with two folds (odd and even sequences in order of presentation).\"\"\"""","""left out and with two folds. The two folds are every other sequence in order of presentation, which is what
    cosmo_chunkize(ds, 2) gives when every sequence has each class equally often (get_balanced_chunkization).\"\"\"""")
open(p,'w').write(s)
E
python3 $TMPDIR/edit_helper.py
cat > $TMPDIR/pre.py <<'E'
import sys,time,zlib,pickle,os; sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np, features_eeg as fe
files=fe.list_files(); subs=[int(x) for x in sys.argv[1].split(',')]; T=os.environ['TMPDIR']
SEEDS=[zlib.crc32(b"grootswagers-2024/fig3-individual-subjects")+k for k in (0,1000,2000,3000,4000)]
for s,ev,cont,n in fe.recordings(files,subs):
    t=time.time(); lev=fe.stimulus_levels(ev); r={}
    x=fe.average_reference(cont) if s in fe.AVERAGE_REFERENCED else cont
    r['epoch']=fe.epoch_agreement(files,s,x,ev,range(-100,600,80)); t1=time.time()
    del x
    r['null']=fe.null_curves(cont,ev,SEEDS,s); t2=time.time()
    for rate,soa in fe.RATES.items():
        X,seq=fe.epochs(cont,ev,soa); slow=soa>.1
        w=np.zeros((4,len(seq),175,4,128),np.float32) if slow else fe._none
        a,_=fe.decode(X,np.arange(256)[None],lev.T[None].copy(),4,np.arange(len(seq)),w,np.zeros((0,127,5),np.int64),0,0); r[rate]=a[0]
        if slow: r['tg']=fe.generalise(X,np.arange(len(seq)),lev.T.copy(),w).astype(np.float32)
        if slow and s in (6,9):
            c,co=fe.conjunction_design(lev); k=[int(np.argmax(fe.TIMES==v)) for v in (100,148)]
            e=np.stack([fe.conjunctions_exact(X[j],c,co) for j in k],2); f,_=fe.decode_conjunctions(X[k].copy(),c,co); r['exact']=(f-e,len(seq))
    pickle.dump(r,open(T+f'/pre_{s}.pkl','wb'))
    print(s,'min r',r['epoch'].min(),'null',r['null'].mean(),[round(v) for v in (t1-t,t2-t1,time.time()-t2)],flush=True)
E
timeout 170 $TMPDIR/venv/bin/python $TMPDIR/pre.py 2,7; date -u
```

```
2 min r 0.9999965146616545 null 0.25117799415024633 [8, 31, 23]
7 min r 0.9999951601030167 null 0.25151529017857144 [7, 6, 21]
Tue Dec 29 19:17:11 UTC 2026
```

**Agent**

Correlation is at least 0.999995 on every channel and time tested. I'll run the other 14 participants now, and write the notebook's code edits in the same step.

**Agent calls Bash**

```bash
P=$TMPDIR/venv/bin/python; for g in 1,3,4,5,6,8,10 9,11,12,13,14,15,16; do NUMBA_NUM_THREADS=2 timeout 900 $P $TMPDIR/pre.py $g > $TMPDIR/pre_${g%%,*}.log 2>&1 & done; wait; cat $TMPDIR/pre_*.log; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_nb.py <<'E'
import json
P='entries/grootswagers-2024/reproduce_decoding.ipynb'
nb=json.load(open(P)); C=nb['cells']
src=lambda i:''.join(C[i]['source'])
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,s.count(a),a); C[i]['source']=(s.replace(a,b)).splitlines(True)
# 1 imports
rep(1,"import re\nimport time\nimport warnings\n","import base64\nimport io\nimport re\nimport time\nimport warnings\nimport zlib\n")
rep(1,"import pandas as pd\n","import pandas as pd\nfrom IPython.display import display\n")
# 9 main loop
rep(9,"""flat = fe.nearest_channels(header[1]["pos"], flat=True)
print(""","""layout5, layout4 = fe.layout_neighbours(names, 5), fe.layout_neighbours(names, 4)
print(""")
rep(9,"""print("Filter orders""","""listed = lambda m, c: [names[k] for k in m[c] if k >= 0 and k != c]
print("channels with the same 5-channel set on FieldTrip's EEG1005 layout:", sum(set(a) == set(b) for a, b in zip(near, layout5)), "of", len(names))
print("The neighbours of the occipital channels, from the electrode directions | on FieldTrip's layout | by the code's count of 4, the channel itself included:")
for c, name in enumerate(names):
    if re.fullmatch(r"(O|PO|POO|OI|I)(z|\\d+)h?", name):
        print(f"  {name:7s}", listed(near, c), "|", listed(layout5, c), "|", listed(layout4, c))
print("Filter orders""")
s=src(9); s=s.replace("np.array([near, flat])","MAPS").replace('D = {"recorded": {}, "deposited": {}}','''MAPS = np.array([near, layout5, layout4])
SEEDS = [zlib.crc32(b"grootswagers-2024/fig3-individual-subjects") + k for k in (0, 1000, 2000, 3000, 4000)]
CHECK_TIMES = range(-100, 600, 80)
D = {"recorded": {}, "deposited": {}}
AGREE, NULL, EXACT = {}, {}, {}''').replace('''    del cont, rereferenced
''','''    AGREE[s] = fe.epoch_agreement(files, s, rereferenced if s in fe.AVERAGE_REFERENCED else cont, ev, CHECK_TIMES)
    NULL[s] = fe.null_curves(cont, ev, SEEDS, s)
    if s in (6, 9):                  # the recordings with the largest artefacts: the conjunction solver against an exact one
        X, _ = fe.epochs(cont, ev, RATES["6.67 Hz"])
        cells, combos = fe.conjunction_design(levels)
        for t in (100, 148):
            k = int(np.argmax(TIMES == t))
            EXACT[s, t] = D["recorded"][s]["6.67 Hz"]["conjunctions"][:, :, k] - fe.conjunctions_exact(X[k], cells, combos)
        del X
    del cont, rereferenced
''')
C[9]['source']=s.splitlines(True)
rep(10,"sub-09 has a channel with a standard deviation of thousands of\nmicrovolts.","Five recordings have a channel with a standard deviation of thousands of\nmicrovolts.")
def cell(kind,text,tag=None):
    c={'cell_type':kind,'metadata':({'tags':[tag]} if tag else {}),'source':text.strip('\n').splitlines(True)}
    if kind=='code': c|={'execution_count':None,'outputs':[]}
    return c
new=[cell('markdown','''
### Three checks of the preprocessing, the classifier and the reference

The epochs made here against the authors' deposited ones, for every recorded channel at nine times; the fast solver of
the conjunction classifiers against an exact one; and the decoding against the authors' own results for each
participant, which are in the paper's repository (`results/`). Those results are used only to compare with. No number
of a claim comes from them.
'''),
cell('code','''
r = np.array([AGREE[s] for s in SUBJECTS])
print("Epochs here against the deposited ones (sub-07 to sub-16 after the average reference), correlation over all trials,", r.shape[2], "channels at", list(CHECK_TIMES), "ms")
print("lowest per participant:", {s: round(float(v.min()), 6) for s, v in zip(SUBJECTS, r)}, "| lowest of all:", round(float(r.min()), 6))
print("\\nConjunction solver against exact LDA at 6.67 Hz, 6 conjunctions of 36 contrasts, accuracy difference:")
for (s, t), d in EXACT.items():
    print(f"  sub-{s:02d} at {t} ms: largest for one contrast {np.abs(d).max():.5f} ({np.abs(d).max() * 64 * D['recorded'][s]['6.67 Hz']['n_sequences']:.0f} trials), "
          f"largest for the mean of 36 {np.abs(d.mean(1)).max():.6f}")
''','sanity'),
cell('code','''
# The authors' results for each participant: their accuracy minus the accuracy here, mean absolute difference.
rows, theirs = [], []
sl = slice(*fe.SEARCHLIGHT)
for s in SUBJECTS:
    main = fe.published(f"sub-{s:02d}_decoding.mat")["res/samples"][()].T.reshape(2, 4, 175)
    search = fe.published(f"sub-{s:02d}_decoding_searchlight.mat")["res/samples"][()].T
    n = search.shape[1] // 175
    search = search.reshape(2, 4, 175, n)[:, :, sl]
    inter = fe.published(f"sub-{s:02d}_decoding_interactions.mat")["res"]
    sa = {k: inter["sa/" + k][()].ravel() for k in ("soaduration", "targetfeature", "constantfeature", "constantfeatlevel")}
    theirs.append({(r, FEATURES[int(f) - 1], FEATURES[int(b) - 1], int(l)): x for r, soa in RATES.items() for f, b, l, d, x in
                   zip(sa["targetfeature"], sa["constantfeature"], sa["constantfeatlevel"], sa["soaduration"], inter["samples"][()].T) if np.isclose(d, soa)})
    diff = lambda ref: np.mean([np.abs(D[ref][s][r]["main"] - main[i]).mean() for i, r in enumerate(RATES)])
    maps = [np.mean([np.abs(D["recorded"][s][r]["searchlight"][v] - search[i]).mean() for i, r in enumerate(RATES)]) for v in range(3)] if n == 127 else [np.nan] * 3
    rows.append({"sub": s, "channels in their results": n, "decoding, as recorded": diff("recorded"), "average ref.": diff("deposited") if s in fe.AVERAGE_REFERENCED else np.nan,
                 "searchlight, main": maps[0], "5 on the layout": maps[1], "the code's 4": maps[2]})
t = pd.DataFrame(rows)
print(t.round(5).to_string(index=False))
later = t[t["sub"] > 6]
print("\\nsub-07 to sub-16: nearer to the authors' results as recorded in", int((later["decoding, as recorded"] < later["average ref."]).sum()), "of", len(later),
      "| mean difference as recorded", round(later["decoding, as recorded"].mean(), 5), "with the average reference", round(later["average ref."].mean(), 5))
''','finding-results-reference'),
cell('markdown','''
The authors' results settle which reference the paper's analyses used. Their channel searchlight has 127 channels for every
participant, where the deposited epochs of sub-07 to sub-16 have 128, and for each of those ten participants their
accuracies are nearer to those made here from the data as recorded. So the reported results come from data against the online
reference, and not from the deposited epochs of those participants. `recorded` is therefore the paper's method, and `deposited` shows
what a user of the deposited epochs would find. The searchlight results also show that the count of 4 in the paper's code
includes the channel itself.
''')]
prest='''
print("\\nPoints with BF > 10 before stimulus onset (time in ms: BF, mean accuracy):")
for ref in G:
    for (r, f), g in G[ref].items():
        k = np.where((TIMES < 0) & (g["bf"] > 10))[0]
        if len(k):
            print(f"  {ref} {r} {NAMES[f]}:", {int(TIMES[i]): (round(float(g["bf"][i]), 1), round(float(g["mean"][i]), 4)) for i in k})
'''
C[13]['source']=(src(13).rstrip('\n')+'\n'+prest.strip('\n')).splitlines(True)
C13b=cell('markdown',"@@PRESTIM@@")
# 21: exact match counts are after all timing -> conj peaks cell (93)
C[93]['source']=(src(93).rstrip('\n')+'''
cells_of_table = [(G, TABLE1_ONSET, "onset"), (G, TABLE1_PEAK, "peak"), (J, CONJ_ONSET, "onset"), (J, CONJ_PEAK, "peak")]
for ref in J:
    equal = [sum(T[ref][k][what] == (v[0] if isinstance(v, tuple) else v) for k, v in e.items()) for T, e, what in cells_of_table]
    print(f"{ref}: times of Table 1 matched exactly in this notebook: {sum(equal)} of {sum(len(e) for _, e, _ in cells_of_table)} "
          f"(feature onsets, feature peaks, conjunction onsets, conjunction peaks: {equal})")''').splitlines(True)
# 42 searchlight
rep(42,'enumerate(("nearest in space", "nearest on a flat layout"))','enumerate(("nearest by the recordings\' electrode directions", "nearest on FieldTrip\'s layout", "the code\'s count of 4 on that layout, the channel itself included"))')
rep(42,'q[~q["in (b)"]].round(4).to_string(index=False)','"          peaks whose best channel is outside (a): " + str(q[~q["in (a)"]][["rate", "feature", "peak", "best"]].values.tolist()))')
s=src(42); s=s.replace('.tolist()))"','.tolist()))'); C[42]['source']=s.splitlines(True)
rep(41,"Neighbours are the four channels nearest to each channel by the electrode directions in the recordings' headers\n(the paper's code uses a FieldTrip layout of the same system); distances on a flat projection of them are the\nvariant.",
"Neighbours are the four channels nearest to each channel by the electrode directions in the recordings' headers.\nTwo variants use FieldTrip's EEG1005 layout, as the paper's code does: the four nearest there, and the code's own set, a count of\n4 that includes the channel itself.")
# 49 null reference
C[49]['source']=(src(49).rstrip('\n')+'''

# How often reading (b)'s single point turns up where nothing is expected: the same test-time windows, with the training
# window (as long as the stage's) slid through the time before the stimulus.
print("\\nReference for reading (b), training windows that end before the stimulus:")
for f in FEATURES:
    for j in (1, 2):
        got = []
        for i in (1, 2):
            n = int(stage[i].sum())
            for a in range(int((TIMES < 0).sum()) - n + 1):
                x = TG["recorded", "loso"][f][:, a:a + n][:, :, stage[j]]
                b = fe.bayes_factor(x.reshape(len(x), -1), 0.25, fe.TWO_SIDED)
                below = int(((x.mean(0).ravel() < 0.25) & (b > 10)).sum())
                got.append((x.mean() < 0.25 and below > 0, below))
        print(f"  {NAMES[f]:18s} test stage {j}: {sum(g[0] for g in got)} of {len(got)} windows meet reading (b) below chance; most such points in one window {max(g[1] for g in got)}")''').splitlines(True)
# 53 FP
C[53]['source']=(src(53).rstrip('\n')+'''
own = {NAMES[f]: [int(TIMES[D["recorded"][s]["6.67 Hz"]["main"][k].argmax()]) for s in SUBJECTS] for k, f in enumerate(FEATURES)}
print("participants whose own highest accuracy lies at 90 to 130 ms:", {k: sum(90 <= v <= 130 for v in x) for k, x in own.items()}, "of 16")
print("\\nHow often the rule passes by chance: the four classes given to the 256 stimuli at random, 4 time courses per participant and seed")
for label, rule in (("legend's rule", marked_legend), ("code's rule", marked_code)):
    rate = [float(np.mean([shows(rule(x)) for s in SUBJECTS for x in NULL[s][i]])) for i in range(len(SEEDS))]
    print(f"  {label}: share that show a feature, claim's seed {rate[0]:.3f} | the five seeds {[round(v, 3) for v in rate]} | all {np.mean(rate):.3f}")''').splitlines(True)
# 79 explicit list
rep(79,'''    m, bf = describe("recorded", "20 Hz", f, by)''','''    m, bf = describe("recorded", "20 Hz", f, by)
    found = {f"{a}-{b}": (float(f"{v:.3g}"), round(float(m[a - 1] - m[b - 1]), 4)) for (a, b), v in bf.items() if v > 10}
    print("          pairs with BF > 10 (BF, difference):", found or "none")''')
# 73 authors' BF
C[73]['source']=(src(73).rstrip('\n')+'''

# The same test on the authors' own accuracies for each participant (results/sub-*_decoding_interactions.mat).
hits, top = 0, (0,)
for f, by in COMBOS:
    c = int(np.argmax(TIMES == CENTRE["6.67 Hz"][f]))
    bf = pair_bf(np.array([[p["6.67 Hz", f, by, l][c - 2:c + 3].mean() for l in range(4)] for p in theirs]))
    hits += sum(v > 10 for v in bf.values())
    top = max(top, *((round(v, 2), NAMES[f] + " by " + NAMES[by], p) for p, v in bf.items()))
print(f"authors' results: pairs with BF > 10: {hits} of 36 | largest {top}")''').splitlines(True)
# 107 arrays
arr=cell('markdown','''
### Accuracies of every participant

The next cell attaches the accuracies behind this notebook's Bayes factors, onsets and intervals to its output, as a
compressed numpy file (type `application/x-npz`, base64), so that they can be computed again without the recordings.
''')
arr2=cell('code','''
buffer = io.BytesIO()
np.savez_compressed(buffer, times=TIMES, subjects=SUBJECTS,
                    main=np.array([[D["recorded"][s][r]["main"] for r in RATES] for s in SUBJECTS], np.float32),
                    conjunctions=np.array([[D["recorded"][s][r]["conjunctions"].mean(1) for r in RATES] for s in SUBJECTS], np.float32),
                    interactions=np.array([[[window_means("recorded", r, f, by) for by in FEATURES if by != f] for f in FEATURES] for r in RATES], np.float32))
text = (f"Attached: {len(buffer.getvalue()) / 1024:.0f} kB. main (participant, rate, feature, time), conjunctions, mean of 36 contrasts (participant, rate, pair, time), "
        f"interactions (rate, feature, other feature, participant, level), as recorded. Rates {list(RATES)}, features {FEATURES}, pairs {PAIR_NAMES}.")
display({"text/plain": text, "application/x-npz": base64.b64encode(buffer.getvalue()).decode()}, raw=True)
''')
out=[]
for i,c in enumerate(C):
    if i==107: out+=[arr,arr2]
    out.append(c)
    if i==10: out+=new
    if i==13: out.append(C13b)
nb['cells']=out
for k,c in enumerate(out):
    c.pop('id',None) if nb.get('nbformat_minor',0)<5 else c.setdefault('id',f'cell-r1-{k}')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
P='entries/grootswagers-2024/reproduce_similarity.ipynb'
nb=json.load(open(P)); C=nb['cells']
rep(1,"import time\nimport warnings\n","import base64\nimport io\nimport time\nimport warnings\n")
rep(1,"import pandas as pd\n","import pandas as pd\nfrom IPython.display import display\n")
C[15]['source']=(src(15).rstrip('\n')+'''
for ref in Q:
    print(f"{ref}: of these four times of Table 1, matched exactly: {sum(Q[ref][r][what] == v for (r, what), v in PAPER_T.items())}")
buffer = io.BytesIO()
np.savez_compressed(buffer, times=TIMES, subjects=SUBJECTS, r=np.array([[D["recorded"][s][q]["r"] for q in RATES] for s in SUBJECTS], np.float32))
display({"text/plain": f"Attached to this output: every participant's correlations as a numpy file (type application/x-npz, base64), r (participant, rate, "
         f"model: {FEATURES} and behaviour, time), {len(buffer.getvalue()) / 1024:.0f} kB", "application/x-npz": base64.b64encode(buffer.getvalue()).decode()}, raw=True)''').splitlines(True)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
cp entries/grootswagers-2024/*.ipynb $TMPDIR/ && python3 -c "
import json
for f in ('decoding','similarity'):
    n=json.load(open(f'entries/grootswagers-2024/reproduce_{f}.ipynb')); print(n['nbformat'],n['nbformat_minor'],len(n['cells']),n['cells'][0].keys())
e=json.load(open('executed/grootswagers-2024/reproduce_decoding.ipynb')); print(len(e['cells']))"; tail -c 200 entries/grootswagers-2024/reproduce_decoding.ipynb; python3 $TMPDIR/edit_nb.py && git diff --stat
```

```
1 min r 0.9999644490070052 null 0.25235041852678575 [13, 39, 50]
3 min r 0.9999869042622411 null 0.25181450892857143 [13, 11, 42]
4 min r 0.9999925337499199 null 0.25102279575892855 [13, 12, 42]
5 min r 0.9999583071332814 null 0.2514582589285715 [12, 12, 43]
6 min r 0.9999291351191036 null 0.2511876395089286 [12, 12, 69]
8 min r 0.9999960716296723 null 0.2502932756696428 [14, 10, 43]
10 min r 0.9999867816900208 null 0.2507678013392857 [11, 8, 42]
9 min r 0.9999731671377198 null 0.25052946428571427 [13, 39, 84]
11 min r 0.9999902847247266 null 0.25150181361607143 [13, 12, 42]
12 min r 0.9999894271384264 null 0.24984453125 [13, 12, 42]
13 min r 0.9999925198456941 null 0.25122413504464286 [13, 12, 43]
14 min r 0.9999916920815188 null 0.2518775111607143 [13, 12, 44]
15 min r 0.9999250771840403 null 0.25138917410714284 [12, 12, 43]
16 min r 0.9999788674081216 null 0.2529740513392857 [10, 12, 38]
Tue Dec 29 19:27:30 UTC 2026
```

```
4 5 109 dict_keys(['cell_type', 'id', 'metadata', 'source'])
4 5 22 dict_keys(['cell_type', 'id', 'metadata', 'source'])
109
 "(cell `finding-sidecars`)."
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
 entries/grootswagers-2024/features_eeg.py          |  88 ++++++++-
 entries/grootswagers-2024/reproduce_decoding.ipynb | 212 +++++++++++++++++++--
 .../grootswagers-2024/reproduce_similarity.ipynb   |  11 +-
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fixnull.py <<'E'
p='entries/grootswagers-2024/features_eeg.py'
s=open(p).read()
i=s.index("def null_curves("); j=s.index("def conjunctions_exact(")
s=s[:i]+'''def null_curves(cont, ev, seeds, sub):
    """Time courses at 6.67 Hz with the stimuli of every sequence put in a random order of its own, so that labels say
    nothing about the EEG: (seed, feature, time). One set of labels for all sequences would not do, since responses to
    the same stimulus repeat across sequences. Folds and classifier are those of the main decoding."""
    X, seqs = epochs(cont, ev, RATES["6.67 Hz"])
    labels = stimulus_levels(ev).T[None].copy()
    out = []
    for seed in seeds:
        rng = np.random.default_rng([seed, sub])
        for q in range(len(seqs)):
            X[:, q] = X[:, q][:, rng.permutation(256)]
        acc, _ = decode(X, np.arange(256)[None], labels, 4, np.arange(len(seqs)), _none,
                        np.zeros((0, X.shape[3], 5), np.int64), 0, 0)
        out.append(acc[0])
    return np.array(out)


'''+s[j:]
open(p,'w').write(s)
p='entries/grootswagers-2024/reproduce_decoding.ipynb'; s=open(p).read()
a="the four classes given to the 256 stimuli at random, 4 time courses per participant and seed"; assert a in s
s=s.replace(a,"the stimuli of every sequence in a random order, 4 time courses per participant and seed"); open(p,'w').write(s)
E
python3 $TMPDIR/fixnull.py
cat > $TMPDIR/pn.py <<'E'
import sys,time,zlib,pickle,os; sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np, features_eeg as fe
files=fe.list_files(); T=os.environ['TMPDIR']
SEEDS=[zlib.crc32(b"grootswagers-2024/fig3-individual-subjects")+k for k in (0,1000,2000,3000,4000)]
for s,ev,cont,n in fe.recordings(files,[int(x) for x in sys.argv[1].split(',')]):
    t=time.time(); r=fe.null_curves(cont,ev,SEEDS,s); np.save(T+f'/null_{s}.npy',r); print(s,r.mean().round(5),r.max().round(4),round(time.time()-t),flush=True)
E
cat > $TMPDIR/nums.py <<'E'
import pickle,os,sys; sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np, features_eeg as fe
T=os.environ['TMPDIR']; R={s:pickle.load(open(T+f'/pre_{s}.pkl','rb')) for s in fe.SUBJECTS}; TI=fe.TIMES
for s in (6,9): d,S=R[s]['exact']; print('exact',s,np.abs(d).max((0,1)),np.abs(d).max()*64*S,np.abs(d.mean(1)).max())
for r in fe.RATES:
    for k,f in enumerate(fe.FEATURES):
        x=np.array([R[s][r][k] for s in fe.SUBJECTS]); b=fe.bayes_factor(x,.25,fe.ABOVE); i=np.where((b>10)&(TI<0))[0]
        print(r,f,{int(TI[q]):(round(float(b[q]),1),round(float(x.mean(0)[q]),4)) for q in i}, '90-130 own',sum(90<=TI[v.argmax()]<=130 for v in x))
TG=np.array([R[s]['tg'] for s in fe.SUBJECTS],float); st={1:(TI>=90)&(TI<=130),2:(TI>=160)&(TI<=200)}
for k,f in enumerate(fe.FEATURES):
    for j in (1,2):
        g=[]
        for i in (1,2):
            n=int(st[i].sum())
            for a in range(25-n+1):
                x=TG[:,k,a:a+n][:,:,st[j]]; b=fe.bayes_factor(x.reshape(16,-1),.25,fe.TWO_SIDED); m=int(((x.mean(0).ravel()<.25)&(b>10)).sum()); g.append((x.mean()<.25 and m>0,m))
        print('tg',f,j,sum(q[0] for q in g),len(g),max(q[1] for q in g))
E
P=$TMPDIR/venv/bin/python; for g in 1,2,3,4,5,6,7,8 9,10,11,12,13,14,15,16; do NUMBA_NUM_THREADS=2 timeout 700 $P $TMPDIR/pn.py $g > $TMPDIR/pn_${g%%,*}.log 2>&1 & done; timeout 300 $P $TMPDIR/nums.py; wait; cat $TMPDIR/pn_*.log; date -u
```

```
exact 6 [0.00039063 0.00039063] 1.0000000000000853 1.085069444444537e-05
exact 9 [0.00117187 0.00117188] 3.0000000000001137 5.4253472222223764e-05
6.67 Hz ori {} 90-130 own 8
6.67 Hz sf {-100: (118.6, 0.2536), -76: (69.8, 0.254), -52: (14.1, 0.2524)} 90-130 own 15
6.67 Hz color {} 90-130 own 16
6.67 Hz contrast {} 90-130 own 16
20 Hz ori {} 90-130 own 11
20 Hz sf {} 90-130 own 16
20 Hz color {} 90-130 own 16
20 Hz contrast {} 90-130 own 16
tg ori 1 0 31 0
tg ori 2 0 31 0
tg sf 1 0 31 0
tg sf 2 0 31 0
tg color 1 0 31 0
tg color 2 0 31 0
tg contrast 1 12 31 1
tg contrast 2 0 31 0
1 0.25056 0.2685 51
2 0.24896 0.2698 18
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fp.py <<'E'
import os,sys,json; sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np, features_eeg as fe
TIMES=fe.TIMES; T=os.environ['TMPDIR']; nb=json.load(open('entries/grootswagers-2024/reproduce_decoding.ipynb'))
s=[''.join(c['source']) for c in nb['cells'] if 'def marked_legend' in ''.join(c['source'])][0]; exec(s[:s.index('for ref in D:')])
N=[np.load(T+f'/null_{k}.npy') for k in fe.SUBJECTS]
for r in (marked_legend,marked_code): print(r.__name__,[round(float(np.mean([shows(r(x)) for n in N for x in n[i]])),4) for i in range(5)])
E
cat > $TMPDIR/smoke.py <<'E'
import json,os,sys,time,numpy as np; sys.path.insert(0,'entries/grootswagers-2024')
import matplotlib; matplotlib.use('Agg')
import features_eeg as fe, IPython.display as ID
T=os.environ['TMPDIR']; shown=[]; ID.display=lambda d,raw=False: (shown.append(d),print(d['text/plain']))
which=sys.argv[1]; orig_rec=fe.recordings; cache={}
def recordings(files,subjects=fe.SUBJECTS):
    s,ev,cont,n=next(orig_rec(files,[2])); 
    for s in subjects: yield s,ev,cont.copy(),n
fe.recordings=recordings
rng=np.random.default_rng(1)
def jitter(o):
    if isinstance(o,dict): return {k:jitter(v) for k,v in o.items()}
    if isinstance(o,np.ndarray) and o.dtype.kind=='f': return o+rng.normal(0,.004,o.shape)
    return o
def cached(name):
    f=getattr(fe,name)
    def g(cont,*a,**k):
        key=(name,cont.shape[0]); 
        if key not in cache: cache[key]=f(cont,*a,**k)
        return jitter(cache[key])
    setattr(fe,name,g)
for n in ('analyse_decoding','analyse_similarity','null_curves'): cached(n)
fe.epoch_agreement=lambda *a: np.ones((9,127))
nb=json.load(open(f'entries/grootswagers-2024/reproduce_{which}.ipynb')); G={'__name__':'nb'}; G['TIMES']=fe.TIMES; t=time.time(); bad=0
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    src=''.join(c['source']); tag=c['metadata'].get('tags',[''])[0]
    if tag in ('finding-sub02-events','finding-sidecars'): continue
    if tag=='finding-derivative-reference': src='channels={s:128 for s in SUBJECTS}; oz={s:np.random.rand(len(events[s]) if s==2 else 15360) for s in SUBJECTS}'
    print(f'##### {i} {tag} {time.time()-t:.0f}s',flush=True)
    try: exec(compile(src,f'cell{i}','exec'),G)
    except Exception as e:
        import traceback; traceback.print_exc(limit=-3,file=sys.stdout); bad+=1
        if bad>3: break
print('bad',bad,[len(d.get('application/x-npz','')) for d in shown])
E
P=$TMPDIR/venv/bin/python; (NUMBA_NUM_THREADS=2 timeout 420 $P $TMPDIR/smoke.py decoding > $TMPDIR/s1 2>&1)& (NUMBA_NUM_THREADS=2 timeout 420 $P $TMPDIR/smoke.py similarity > $TMPDIR/s2 2>&1)& timeout 60 $P $TMPDIR/fp.py; wait; grep -n "#####\|Error\|bad" $TMPDIR/s1 $TMPDIR/s2 | tail -70; date -u
```

```
marked_legend [0.0625, 0.0625, 0.0938, 0.0625, 0.1094]
marked_code [0.0, 0.0, 0.0469, 0.0312, 0.0312]
/tmp/claude-1001/s1:4:ModuleNotFoundError: No module named 'IPython'
/tmp/claude-1001/s2:4:ModuleNotFoundError: No module named 'IPython'
Tue Dec 29 19:33:00 UTC 2026
```

**Agent**

`display` is already built into notebooks, so I can drop that import. I'll supply a stand-in for it in the smoke script.

**Agent calls Bash**

```bash
python3 - <<'E'
for f in ('decoding','similarity'):
    p=f'entries/grootswagers-2024/reproduce_{f}.ipynb'; s=open(p).read(); a='    "from IPython.display import display\\n",\n'; assert s.count(a)==1; open(p,'w').write(s.replace(a,''))
import os; p=os.environ['TMPDIR']+'/smoke.py'; s=open(p).read()
s=s.replace('import features_eeg as fe, IPython.display as ID','import features_eeg as fe').replace("ID.display=lambda","disp=lambda").replace("G['TIMES']=fe.TIMES","G['display']=disp"); open(p,'w').write(s)
E
P=$TMPDIR/venv/bin/python; (NUMBA_NUM_THREADS=2 timeout 420 $P $TMPDIR/smoke.py decoding > $TMPDIR/s1 2>&1)& (NUMBA_NUM_THREADS=2 timeout 420 $P $TMPDIR/smoke.py similarity > $TMPDIR/s2 2>&1)& wait; grep -n "#####\|Error\|bad" $TMPDIR/s1 $TMPDIR/s2 | tail -70; date -u
```

```
/tmp/claude-1001/s1:1:##### 1  0s
/tmp/claude-1001/s1:17:    4501300  sub-16/eeg/sub-16_task-rsvp_events.tsv        SHA256E-s4501300--739d89853857b8d43dd3882c25c5868d524ba507f9c6dcfce2d973098eebad1b.tsv
/tmp/claude-1001/s1:51:      21118  sub-07/eeg/sub-07_task-rsvp_eeg.vhdr          SHA256E-s21118--db7390537755e3e2e5857461f03a40cd44b647de89f8244dd8885bad8c13016a.vhdr
/tmp/claude-1001/s1:78:##### 3 sanity 2s
/tmp/claude-1001/s1:107:##### 6 finding-derivative-reference 10s
/tmp/claude-1001/s1:108:##### 9 sanity 10s
/tmp/claude-1001/s1:150:##### 12 sanity 310s
/tmp/claude-1001/s1:159:##### 13 finding-results-reference 310s
/tmp/claude-1001/s1:179:##### 15 sanity 315s
/tmp/claude-1001/s1:202:##### 17  320s
/tmp/claude-1001/s1:242:##### 20 claim:fig2a-features-decodable 320s
/tmp/claude-1001/s1:247:##### 23 claim:table1-feature-onsets 320s
/tmp/claude-1001/s1:272:##### 26 claim:table1-feature-peaks 320s
/tmp/claude-1001/s1:295:##### 29 claim:fig2a-peak-order 320s
/tmp/claude-1001/s1:300:##### 32 claim:fig2a-orientation-weakest 320s
/tmp/claude-1001/s1:305:##### 35 claim:fig2a-onset-overlap 320s
/tmp/claude-1001/s1:310:##### 38 claim:fig2a-20hz-later-onset 320s
/tmp/claude-1001/s1:315:##### 41 claim:fig2a-peaks-same-across-rates 320s
/tmp/claude-1001/s1:318:##### 44 claim:fig2a-higher-accuracy-667 320s
/tmp/claude-1001/s1:327:##### 47 claim:fig2a-central-occipital 320s
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
p='entries/grootswagers-2024/reproduce_decoding.ipynb'; nb=json.load(open(p))
c=nb['cells'][47]; s=''.join(c['source']); a='"best"]].values.tolist()))'; print(s.count(a)); s=s.replace(a,'"best"]].values.tolist())'); 
print(s[-600:])
c['source']=s.splitlines(True); json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code': 
        try: compile(''.join(c['source']),str(i),'exec')
        except SyntaxError as e: print(i,e)
E
cat > $TMPDIR/sl.py <<'E'
import sys,os; sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np, features_eeg as fe
T=os.environ['TMPDIR']; files=fe.list_files(); h=fe.read_header(files,1); M=np.array([fe.nearest_channels(h['pos']),fe.layout_neighbours(h['names'],5),fe.layout_neighbours(h['names'],4)])
ts=[96,100,112,120,124,160,164,168,172,176,180,196]; k=[int(np.argmax(fe.TIMES==t)) for t in ts]
for s,ev,cont,n in fe.recordings(files,[int(x) for x in sys.argv[1].split(',')]):
    out=[]; lev=fe.stimulus_levels(ev)
    for x in ([cont,fe.average_reference(cont)] if s>6 else [cont]):
        for soa in (.15,.05):
            X,q=fe.epochs(x,ev,soa); X=X[k].copy(); out.append(fe.decode(X,np.arange(256)[None],lev.T[None].copy(),4,np.arange(len(q)),fe._none,M,0,len(k))[1])
    np.save(T+f'/sl_{s}.npy',np.array(out if s>6 else out*2).reshape(2,2,3,4,len(k),127)); print(s,flush=True)
E
P=$TMPDIR/venv/bin/python; for g in 1,2,3,4,5,6,7,8 9,10,11,12,13,14,15,16; do NUMBA_NUM_THREADS=2 timeout 800 $P $TMPDIR/sl.py $g > $TMPDIR/sl_${g%%,*}.log 2>&1 & done
sed -n 108,240p $TMPDIR/s1 | cut -c1-330; sed -n '405,437p;481,492p;536,558p;692,700p' $TMPDIR/s1 | cut -c1-400; wait; cat $TMPDIR/sl_*.log | tr '\n' ' '; date -u
```

```
1
180 ms"]
        first = q[(q.peak == "first") & (q.rate == "6.67 Hz")]
        print(f"\n{ref}, {neighbours}: best channel in (a) {q['in (a)'].sum()} of 16, in (b) {q['in (b)'].sum()} of 16; first peak at 6.67 Hz (a) "
              f"{first['in (a)'].sum()} (b) {first['in (b)'].sum()} of 4; variant at 180 ms (a) {t[t.peak == '180 ms']['in (a)'].sum()} (b) {t[t.peak == '180 ms']['in (b)'].sum()} of 8")
        print(t.round(4).to_string(index=False) if v == 0 else "          peaks whose best channel is outside (a): " + str(q[~q["in (a)"]][["rate", "feature", "peak", "best"]].values.tolist()))
##### 9 sanity 10s
Searchlight neighbours, e.g. {'Oz': ['POO2', 'POO1', 'OI2h', 'OI1h'], 'Cz': ['CCP1h', 'CCP2h', 'FCC1h', 'FCC2h'], 'O9': ['OI1h', 'POO9h', 'PO9', 'O1']}
channels with the same 5-channel set on FieldTrip's EEG1005 layout: 85 of 127
The neighbours of the occipital channels, from the electrode directions | on FieldTrip's layout | by the code's count of 4, the channel itself included:
  O1      ['OI1h', 'POO9h', 'POO1', 'PO3'] | ['PO3', 'POO9h', 'POO1', 'OI1h'] | ['PO3', 'POO9h', 'POO1']
  Oz      ['POO2', 'POO1', 'OI2h', 'OI1h'] | ['POO1', 'POO2', 'OI1h', 'OI2h'] | ['POO1', 'POO2', 'OI1h', 'OI2h']
  O2      ['OI2h', 'POO10h', 'POO2', 'PO4'] | ['PO4', 'POO10h', 'POO2', 'OI2h'] | ['PO4', 'POO10h', 'POO2']
  PO7     ['POO9h', 'PPO9h', 'O1', 'P7'] | ['PPO9h', 'PPO5h', 'POO9h', 'PO9'] | ['PPO9h', 'PPO5h', 'POO9h']
  PO3     ['PPO5h', 'POO1', 'O1', 'P3'] | ['PPO5h', 'O1', 'POO1', 'PPO1h'] | ['PPO5h', 'O1', 'POO1']
  POz     ['PPO2h', 'PPO1h', 'POO2', 'POO1'] | ['PPO1h', 'PPO2h', 'POO1', 'POO2'] | ['PPO1h', 'PPO2h', 'POO1']
  PO4     ['PPO6h', 'POO2', 'O2', 'P4'] | ['PPO6h', 'O2', 'POO2', 'PPO2h'] | ['PPO6h', 'O2', 'POO2']
  PO8     ['POO10h', 'PPO10h', 'O2', 'P8'] | ['PPO10h', 'PPO6h', 'POO10h', 'PO10'] | ['PPO10h', 'PPO6h', 'POO10h']
  PO9     ['POO9h', 'PPO9h', 'P9', 'O9'] | ['POO9h', 'PPO9h', 'PO7', 'O9'] | ['POO9h', 'PPO9h', 'PO7']
  O9      ['OI1h', 'POO9h', 'P
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/slc.py <<'E'
import os,sys,re,pickle; sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np, features_eeg as fe, h5py
T=os.environ['TMPDIR']; names=fe.read_header(fe.list_files(),1)['names']; S=np.array([np.load(T+f'/sl_{s}.npy') for s in fe.SUBJECTS]) # sub,ref,rate,map,feat,time,ch
ts=[96,100,112,120,124,160,164,168,172,176,180,196]; k=[int(np.argmax(fe.TIMES==t)) for t in ts]
A=np.array([h5py.File(T+f'/auth/sub-{s:02d}_decoding_searchlight.mat')['res/samples'][()].T.reshape(2,4,175,127)[:,:,k] for s in fe.SUBJECTS])
d=lambda r,m: np.abs(S[:,r,:,m]-A).mean((1,2,3,4))
for m in range(3): print('map',m,'rec',d(0,m).round(5).tolist())
print('code4 avg ref 7-16',d(1,2)[6:].round(5).tolist())
P={s:pickle.load(open(T+f'/pre_{s}.pkl','rb')) for s in fe.SUBJECTS}
print('main rec',[round(float(np.mean([np.abs(P[s][r]-h5py.File(T+f'/auth/sub-{s:02d}_decoding.mat')['res/samples'][()].T.reshape(2,4,175)[i]).mean() for i,r in enumerate(fe.RATES)])),5) for s in fe.SUBJECTS])
a_=[n for n in names if re.fullmatch(r"(O|PO|POO|OI|I)(z|[1-4])h?",n)]; b_=[n for n in names if re.fullmatch(r"(O|PO|POO|OI|I)(z|\d+)h?",n)]
pk=[[[(124,168),(112,172),(112,164),(96,168)],[(120,168),(112,160),(112,176),(96,160)]],[[(124,168),(112,172),(112,164),(96,168)],[(120,196),(112,160),(112,176),(100,160)]]]
for ref in (0,1):
    for m in range(3):
        best=[(r,f,j,names[S[:,ref,r,m,f,ts.index(pk[ref][r][f][j])].mean(0).argmax()]) for r in (0,1) for f in range(4) for j in (0,1)]
        b180=[names[S[:,ref,r,m,f,ts.index(180)].mean(0).argmax()] for r in (0,1) for f in range(4)]
        print(ref,m,'a',sum(x[3] in a_ for x in best),'b',sum(x[3] in b_ for x in best),[x for x in best if x[3] not in a_],'180',sum(x in a_ for x in b180),sum(x in b_ for x in b180))
E
timeout 100 $TMPDIR/venv/bin/python $TMPDIR/slc.py; date -u
```

```
map 0 rec [0.00313, 0.00321, 0.00342, 0.00283, 0.00278, 0.00289, 0.0029, 0.00293, 0.00283, 0.0032, 0.00303, 0.00275, 0.00306, 0.00283, 0.00287, 0.00343]
map 1 rec [0.00313, 0.00301, 0.003, 0.00256, 0.00266, 0.00272, 0.00269, 0.0027, 0.00265, 0.00308, 0.00271, 0.0026, 0.00276, 0.00268, 0.00266, 0.00309]
map 2 rec [0.00019, 0.00023, 0.00022, 0.00022, 0.00025, 0.00021, 0.00022, 0.00024, 0.00024, 0.00027, 0.00023, 0.00025, 0.00022, 0.00023, 0.00029, 0.00021]
code4 avg ref 7-16 [0.00429, 0.00466, 0.0043, 0.00493, 0.00468, 0.00411, 0.00508, 0.00523, 0.00458, 0.00554]
main rec [0.00022, 0.00026, 0.00025, 0.00026, 0.00028, 0.00027, 0.00024, 0.00023, 0.00025, 0.0003, 0.00024, 0.00029, 0.00025, 0.00026, 0.00031, 0.00024]
0 0 a 15 b 16 [(1, 0, 1, 'O9')] 180 7 8
0 1 a 15 b 16 [(1, 0, 1, 'O9')] 180 7 8
0 2 a 15 b 16 [(0, 0, 1, 'POO9h')] 180 7 8
1 0 a 15 b 16 [(1, 0, 1, 'O10')] 180 7 8
1 1 a 15 b 16 [(1, 0, 1, 'O10')] 180 7 8
1 2 a 15 b 15 [(1, 0, 1, 'P5')] 180 7 8
Tue Dec 29 19:42:35 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_text.py <<'E'
import json,re
P='entries/grootswagers-2024/reproduce_decoding.ipynb'
nb=json.load(open(P)); C=nb['cells']; get=lambda c:''.join(c['source'])
def rep(a,b):
    hit=[c for c in C if a in get(c)]; assert len(hit)==1 and get(hit[0]).count(a)==1,(len(hit),a)
    hit[0]['source']=get(hit[0]).replace(a,b).splitlines(True)
def result(tag,text):
    i=[k for k,c in enumerate(C) if tag in c['metadata'].get('tags',[])][-1]+1
    assert get(C[i]).startswith('**Result'),(tag,get(C[i])[:50]); C[i]['source']=text.strip('\n').splitlines(True)
rep("points with BF > 10. `features_eeg.py` says where each parameter comes from. No step draws random numbers.",
"points with BF > 10. `features_eeg.py` says where each parameter comes from. No result draws random numbers. One check does, the rate at\nwhich the rule for single participants passes by chance; it uses the seed of its claim, fig3-individual-subjects, and four more.")
rep("the preprocessing, and give the event rows of sub-02, whose event table is wrong (cell `finding-sub02-events`).",
"the preprocessing, and give the event rows of sub-02, whose event table is wrong (cell `finding-sub02-events`). The authors' own results\nfor each participant, in the paper's repository, are compared with those here and give no number of a claim.")
rep("Preprocessing, then all decoding for one recording at a time. `recorded` is the main analysis: the data as\nrecorded, against the online reference, since the Methods and the code name no other reference.",
"Preprocessing, then all decoding for one recording at a time. `recorded` is the main analysis: the data as\nrecorded, against the online reference, since the Methods and the code name no other reference and the authors' published\nresults agree with it (cell `finding-results-reference`).")
rep("sub-01\nto sub-06 as recorded. The paper's decoding scripts read the deposited epochs.","sub-01\nto sub-06 as recorded. The paper's decoding scripts name the deposited files as their input.")
rep("@@PRESTIM@@","""Three points before the stimulus have BF > 10, all for spatial frequency at 6.67 Hz: -100, -76 and -52 ms, with BF 119, 70 and 14 and accuracies of 0.252 to
0.254, against 0.381 at the peak. They are single points, so the onset rule (three in a row, searched from -100 ms) passes over them and gives
68 ms. The previous stimulus of the sequence begins 150 ms before each onset at this rate, so this period is not free of stimulation. What causes
the three points was not tested.""")
result('claim:fig2a-central-occipital',"""
**Result: reproduced.** Under reading (b), all channels with occipital labels, the best channel is in the set for every feature, peak and
rate. Under reading (a), the channels near the midline, it is in the set for 15 of 16; the exception is the second peak of orientation at
20 Hz (O9), where accuracy is 0.257 at most. The most frequent best channels are POO2 and PO4. With the data as recorded, neighbours from
FieldTrip's layout and the code's count of 4 give the same counts, 15 and 16; with the code's count the exception is the second peak of orientation at 6.67 Hz
(POO9h). With the deposited referencing the counts are the same but for the code's count of 4, where the second peak of orientation at 20 Hz is at P5, outside both sets.
""")
result('claim:fig2b-two-stages',"""
**Result: reproduced, under the more lenient of the two readings.** Reading (b) asks each block for a mean on the expected side and at least one point there with BF > 10, and all
four features meet it. Reading (a), a test of the block means, holds for spatial frequency and contrast only, which alone would be a partial
reproduction. For colour the block trained on the first stage and tested on the second has a mean below chance with BF 8.2 (the other direction has BF 440). For
orientation neither block between the stages passes (BF 0.45 and 1.3), and with training on the first stage 9 of 16 participants are below chance. So
below-chance generalisation in both directions is firmly supported for spatial frequency and contrast, less so for colour, and only weakly for orientation. Reading (b)
is not met by chance alone here: with training before the stimulus, no window meets it for three features, and for contrast 12 of 31 overlapping windows do, for one test stage, each with a single
point, while the blocks between the stages have 15 to 110 such points. Two folds, as in the paper's code, give the same counts.
""")
rep("60 for orientation. The legend's rule is lenient: it also marks 17% to 46% of the points after 400 ms.",
"60 for orientation (lowest 0.03), and the participant's own highest accuracy lies at 90 to 130 ms in 15, 16 and 16 participants for spatial frequency, colour and\ncontrast and in 8 for orientation. The criterion does not judge \"similar temporal dynamics\"; these numbers support it for the three strong features and\nnot for orientation. The legend's rule is lenient for single points: it also marks 17% to 46% of the points after 400 ms. As a rule for a participant it passes by\nchance in 6% of time courses with shuffled stimuli (6% to 11% over the five seeds), far below the 15 of 16 found for orientation.") if any("60 for orientation. The legend's rule" in get(c) for c in C) else rep("0.60 for orientation. The legend's rule is lenient: it also marks 17% to 46% of the points after 400 ms.","@@")
rep("**Result: reproduced.** Reading (c) holds for both features at both rates:","**Result: reproduced, under one of the three readings.** Reading (c), more than half of the points in the stated range, holds for both features at both rates:")
rep("not about 100 ms.\n" if any("not about 100 ms.\n" in get(c) for c in C) else "and\nnot about 100 ms.","and\nnot about 100 ms. The threshold of half is the registry's and not the paper's, and the end times the paper states are not recovered in every case.")
result('claim:fig4-no-orientation-interactions',"""
**Result: reproduced, for the data as recorded.** None of the 36 pairs has BF > 10, with the orientation window at 120 or 124 ms. The largest is spatial
frequency decoding between orientations 2 and 4, BF 6.9, a difference of 0.0095. The authors' own accuracies for each participant give the same: none of 36, the largest BF 7.2 for the same pair.

This outcome depends on the reference. With the average reference of the deposited epochs (sub-07 to sub-16) that pair has BF 12.6 (a difference of 0.010), and
the claim would not be reproduced. The recorded reference is the paper's: the Methods and the preprocessing script name no other, and the authors' published results
have 127 channels and agree with the data as recorded (cell `finding-results-reference`). The effect is small either way, and close to the
threshold. At 20 Hz, which does not decide, three of the 36 pairs have BF > 10.
""")
result('claim:s6-interactions-20hz',"""
**Result: reproduced, for the five interactions the criterion names.** At 20 Hz all five have the direction seen at 6.67 Hz, each with BF > 10 between levels 1 and 4, with the
contrast window at 100 or 96 ms. The outcome does not cover the absences reported at 6.67 Hz, and not all of those carry over. At 20 Hz colour decoding varies with contrast (BF 54, 2470
and 18 for levels 1-4, 2-4 and 3-4), spatial frequency decoding varies with orientation (BF 120 and 15 for levels 1-3 and 3-4), and orientation decoding varies with
contrast (BF 20 for levels 1-4). If "the same trend" were read to include the absences, it would not hold for these three.
""")
rep("**Result: reproduced.** All twelve peaks are equal to Table 1, among them the eight that decide.",
"**Result: reproduced.** All twelve peaks are equal to Table 1, among them the eight that decide. Over the 37 times of Table 1 tested in this notebook, the data as recorded\nmatch 35 exactly and the deposited referencing 31.")
rep("conjugate","conjugate") if False else None
rep("| fig4-no-orientation-interactions | reproduced, on an assumption about the reference |","| fig4-no-orientation-interactions | reproduced; depends on the EEG reference |")
rep("| fig2b-two-stages | reproduced |\n","| fig2b-two-stages | reproduced, under the lenient reading |\n") if False else None
i=[k for k,c in enumerate(C) if get(c).startswith('## Summary')][0]; s=get(C[i])
s=s.replace("| fig2b-two-stages | reproduced |","| fig2b-two-stages | reproduced; weak for orientation |").replace("| s6-interactions-20hz | reproduced |","| s6-interactions-20hz | reproduced, for the five interactions named |").replace("| disc-prolonged-decoding | reproduced |","| disc-prolonged-decoding | reproduced, under one of three readings |")
j=s.index("**How the analysis differs"); s=s[:j]+"""**How the analysis differs from the paper's.** The preprocessing and the classifier are written in Python after
EEGLAB and CoSMoMVPA. The epochs agree with the authors' deposited ones on every recorded channel at the nine times compared, the Bayes factors with values documented for
the R package, and the decoding with the authors' published accuracies for each participant. The data are used as recorded for every participant, as the
authors' published results were, while the authors' deposited epochs have an average reference for ten of the sixteen. Both were run. They give the same outcome for every claim
here except fig4-no-orientation-interactions. Searchlight neighbours come from the electrode
directions in the recordings' headers; FieldTrip's layout and the code's smaller neighbourhood are variants with the same outcome.

**What was found about the dataset.** The event table of sub-02 lists the wrong sequences (cell `finding-sub02-events`): with its
labels nothing can be decoded from that recording. The deposited epochs of sub-07 to sub-16 have an average reference and a second channel
called Cz that nothing documents (cell `finding-derivative-reference`), and they are not the epochs behind the paper's published results
(cell `finding-results-reference`). The EEG sidecar gives 63 channels and a Cz reference
(cell `finding-sidecars`).
"""
C[i]['source']=s.rstrip('\n').splitlines(True)
t=json.dumps(nb,ensure_ascii=False); assert '@@' not in t, t[t.index('@@')-300:t.index('@@')+50]
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
P='entries/grootswagers-2024/reproduce_similarity.ipynb'; nb=json.load(open(P)); C=nb['cells']
rep("are equal to Table 1 at both rates, also with the deposited\nreferencing.","are equal to Table 1 at both rates, also with the deposited\nreferencing. With the 37 times in `reproduce_decoding.ipynb`, the data as recorded match 39 of 41 exactly and the deposited referencing 35.")
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
cp entries/grootswagers-2024/reproduce_decoding.ipynb $TMPDIR/dec_before_text.ipynb; python3 $TMPDIR/edit_text.py && python3 $TMPDIR/nb.py entries/grootswagers-2024/reproduce_decoding.ipynb > $TMPDIR/src.txt; grep -n -A9 "^\*\*Result: reproduced.*By the legend\|Reading (c), more\|participants show spatial" $TMPDIR/src.txt | cut -c1-260; grep -c "—\|rather" $TMPDIR/src.txt
python3 - <<'E'
p='entries/grootswagers-2024/README.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("Reproduced; one of them, no variation with orientation, rests on an assumption about the EEG reference","Reproduced; one of them, no variation with orientation, holds for the data as recorded and not with the average reference of the deposited epochs")
r("Reproduced; weak for orientation","Reproduced under the more lenient of two readings; weak for orientation")
r("the deposited epochs of sub-07 to sub-16 have an average reference that nothing documents;","the deposited epochs of sub-07 to sub-16 have an average reference that nothing documents, and are not the\nones behind the paper's published results;")
r("and the preprocessing against the authors' epochs.","the preprocessing against the authors' epochs, and the\ndecoding against the authors' published results for each participant.")
open(p,'w').write(s)
p='entries/grootswagers-2024/entry.yaml'; s=open(p).read(); s=s.replace("runtime_minutes: 35","runtime_minutes: 45"); open(p,'w').write(s)
E
sed -n 5,30p entries/grootswagers-2024/README.md; timeout 100 python tools/entry.py check entries/grootswagers-2024 | tail; date -u
```

```
740:**Result: reproduced.** By the legend's rule all 16 participants show spatial frequency, colour and contrast, and 15 show orientation (not sub-08), so
741-reading (b) holds and reading (a), all 16 for all four, does not. The code's rule gives 14 for orientation. The time
742-courses of single participants correlate with the mean of the others at a median of 0.88 to 0.93 for the three strong features and
743-0.60 for orientation (lowest 0.03), and the participant's own highest accuracy lies at 90 to 130 ms in 15, 16 and 16 participants for spatial frequency, colour and
744-contrast and in 8 for orientation. The criterion does not judge "similar temporal dynamics"; these numbers support it for the three strong features and
745-not for orientation. The legend's rule is lenient for single points: it also marks 17% to 46% of the points after 400 ms. As a rule for a participant it passes by
746-chance in 6% of time courses with shuffled stimuli (6% to 11% over the five seeds), far below the 15 of 16 found for orientation.
747-
748-=== 60 markdown 
749-### Claim disc-prolonged-decoding
--
768:**Result: reproduced, under one of the three readings.** Reading (c), more than half of the points in the stated range, holds for both features at both rates: 93% of the points from 70 to 500 ms at 6.67 Hz, and 88% and 76% of those from 100
769-to 300 ms at 20 Hz, have BF > 10. Reading (a) fails for contrast at 20 Hz, which ends at 240 ms, and reading (b) for
770-spatial frequency at 6.67 Hz, whose last single point is at 560 ms. The onsets at 20 Hz are 72 and 80 ms, as in Table 1, and
771-not about 100 ms. The threshold of half is the registry's and not the paper's, and the end times the paper states are not recovered in every case.
772-
773-=== 63 markdown 
774-## Interactions between features (Figure 4)
775-
776-Decoding of each feature within each level of another, averaged per participant over the five time points centred
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; timeout 7100 python tools/entry.py all entries/grootswagers-2024 > $TMPDIR/run.log 2>&1; echo exit $?; tail -15 $TMPDIR/run.log; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import re,os
from ruamel.yaml import YAML
E
grep -n "ruamel\|yaml.safe_dump\|width" tools/*.py | head; python -c "import ruamel.yaml" 2>&1; cat > $TMPDIR/rec.py <<'E'
import yaml,re
P='attempts/grootswagers-2024-01.yaml'; D=yaml.safe_load(open(P)); O={o['claim']:o for o in D['outcomes']}
REPO='https://github.com/Tijl/features-eeg at commit dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c'
D['inputs']+= [
 {'what':"The authors' own results for each participant, results/sub-*_decoding.mat, sub-*_decoding_searchlight.mat and sub-*_decoding_interactions.mat, from the paper's code repository. Used only to compare with, and to establish which EEG reference the reported analyses used. No number of an outcome comes from them.",'source':REPO},
 {'what':"FieldTrip's EEG1005 channel layout, template/layout/EEG1005.lay. Used only for the variants of fig2a-central-occipital that take neighbours as the paper's code does.",'source':'https://github.com/fieldtrip/fieldtrip at commit 1dc3bf1d56f7641564e4dc2e9427fd2fd3140c80'}]
OLD="The epochs correlate above 0.9999 with the authors' deposited ones under the matching reference."
NEW="On all 127 channels at nine times the epochs correlate at 0.9999 or more with the authors' deposited ones under the matching reference."
REF="The paper (Methods, EEG recording and preprocessing) and run_preprocessing.m name no reference but the online one, FCz, so the data are used as recorded. The authors' published results for each participant (results/ in the paper's repository) have 127 channels and agree with the data as recorded. The authors' deposited epochs have an average reference for sub-07 to sub-16; that variant was run and gives the same outcome."
n=m=0
for o in D['outcomes']:
    for i,d in enumerate(o.get('deviations',[])):
        d=re.sub(r'\s+',' ',d)
        if OLD in d: d=d.replace(OLD,NEW); n+=1
        if d.startswith('The paper (Methods, EEG recording'): d=REF; m+=1
        o['deviations'][i]=d
print(n,m)
def note(c,add): O[c]['notes']=O[c]['notes'].rstrip()+' '+add
note('table1-feature-onsets','Three single points before the stimulus also have BF > 10 for spatial frequency at 6.67 Hz (-100, -76 and -52 ms, BF 119, 70 and 14, accuracy 0.254 at most). They are not consecutive, so they do not set the onset. Their cause was not tested.')
O['fig2a-central-occipital']['notes']="Under reading (b) the best channel is in the set for all 16 maps (four features, two peaks, two rates). Under reading (a) it is for 15; at the second peak of orientation at 20 Hz it is O9 (accuracy 0.257). At 180 ms, the code's time, 7 of 8 are in set (a) and 8 of 8 in set (b). Neighbours from FieldTrip's layout, and the code's count of 4 with the channel itself included, give the same counts."
O['fig2a-central-occipital']['deviations'][-1]="The Methods say the nearest 4 neighbouring channels (Stimulus feature decoding) and not from which positions. The electrode directions in the recordings' headers are used. FieldTrip's EEG1005 layout, which the code uses, is a variant, with 4 neighbours and with the code's count of 4, which includes the channel itself. The last agrees with the authors' published searchlight results to 0.0003 or better on average. All give the same outcome."
O['fig2b-two-stages']['notes']="The outcome rests on reading (b), the more lenient, under which all four features show the whole pattern. Under reading (a) only spatial frequency and contrast do, which alone would be partially reproduced. The blocks between the stages have means of 0.248 and 0.248 for orientation (BF 0.45 and 1.3), 0.221 and 0.209 for spatial frequency, 0.244 and 0.232 for colour (BF 8.2 and 440) and 0.236 and 0.223 for contrast. Below-chance generalisation in both directions is firm for spatial frequency and contrast and weak for orientation, where 9 of 16 participants are below chance with training on the first stage. With training before the stimulus no window meets reading (b) for three features, and 12 of 31 overlapping windows do for contrast at one test stage, each with a single point. Two folds, as in run_decoding_timegen.m, give the same counts."
d=O['fig2b-two-stages']['deviations']; d[-1]="The Methods imply one sequence left out and the code uses two folds. The two folds here are every other sequence in order of presentation, which is what cosmo_chunkize gives when every sequence holds each class equally often (get_balanced_chunkization in CoSMoMVPA). The variant agrees with the main result."
note('fig3-individual-subjects',"With the stimuli of every sequence shuffled, the legend's rule passes in 6% of time courses under the claim's seed (6%, 6%, 9%, 6% and 11% over the five seeds), and the code's rule in 0% to 5%. The criterion does not judge similar temporal dynamics. A participant's own highest accuracy lies at 90 to 130 ms in 15, 16 and 16 participants for spatial frequency, colour and contrast and in 8 for orientation, so that part holds for the three strong features and is not shown for orientation.")
note('disc-prolonged-decoding',"The outcome rests on reading (c) alone, whose threshold of half the points is the registry's. The end times the paper states are not recovered in every case.")
x=O['fig4-no-orientation-interactions']; x.pop('assumed')
x['notes']="As recorded, none of the 36 pairs has BF > 10, with the orientation window at 120 or 124 ms. The largest is spatial frequency decoding between orientation levels 2 and 4, BF 6.9, difference 0.0095. The authors' own accuracies for each participant also give none of 36, with BF 7.2 for the same pair. The outcome depends on the reference. With the average reference of the deposited epochs (sub-07 to sub-16) that pair has BF 12.6, difference 0.010, and the claim would be not reproduced. At 20 Hz, which does not decide, three pairs have BF > 10."
x['deviations'][-1]="The data are used against the online reference for all participants. The Methods (EEG recording and preprocessing) and run_preprocessing.m name no re-reference. The authors' published results settle it. Their channel searchlight has 127 channels for every participant, where the deposited epochs of sub-07 to sub-16 have 128, and their accuracies for those ten participants are nearer to the ones here as recorded in each. In round 1 this was recorded as an assumption. The average reference of the deposited epochs was run as a variant and gives the other outcome."
O['s6-interactions-20hz']['notes']="The outcome covers the five interactions the criterion names. All five have the same direction at 20 Hz and BF > 10 between levels 1 and 4, with the contrast window at 100 or 96 ms. The absences reported at 6.67 Hz do not all carry over and do not decide. At 20 Hz colour decoding varies with contrast (BF 54, 2470 and 18 for levels 1-4, 2-4 and 3-4), spatial frequency decoding with orientation (BF 120 and 15 for levels 1-3 and 3-4), and orientation decoding with contrast (BF 20 for levels 1-4)."
note('table1-conjunction-peaks',"Over the 37 times of Table 1 in this notebook the data as recorded match 35 exactly and the deposited referencing 31; with the four behaviour times, 39 and 35 of 41.")
for o in ('table1-conjunction-onsets',): note(o,"The solver of these classifiers was compared with an exact LDA for sub-06 and sub-09 at 100 and 148 ms; single contrasts differ by 3 trials at most and the mean of the 36 by 0.00006 at most.")
F=D['findings']
F[1]['statement']=F[1]['statement'].rstrip()+" The paper's published results come from epochs with 127 channels for every participant, so they were not computed from these files for sub-07 to sub-16."
F[5]={'kind':'code_mismatch','notebook':'reproduce_decoding.ipynb','output':'finding-results-reference','statement':"The decoding scripts read the deposited epochs, but the results published in the same repository were not computed from the deposited files of sub-07 to sub-16. Those files have 128 channels and an average reference, while the published searchlight results have 127 channels for every participant, and the published accuracies of those ten participants are nearer to the ones from the data as recorded. Running the scripts on the deposited epochs changes one outcome, whether spatial frequency decoding varies with orientation (largest BF 6.9 as recorded, 12.6 with the average reference). Question for the authors. Were the deposited epochs of these participants made again after the analyses?"}
F[7]['statement']=re.sub(r'\s+',' ',F[7]['statement']).replace("No outcome here depends on either.","The searchlight script passes a neighbour count of 4, which in CoSMoMVPA includes the channel itself, where the Methods say 4 neighbours and the legend of Figure 2A a window of 5 channels. No outcome here depends on these.")
# round 1
R={}
for l in open('transcripts/grootswagers-2024/verifier-1-report.md'):
    k=re.match(r'\| ([a-z0-9-]+) \| (reproduced|partially_reproduced|not_reproduced|blocked) \| (.*) \|$',l.strip())
    if k: R[k[1]]=(k[2],k[3])
assert list(R)==list(O) or set(R)==set(O),set(O)^set(R)
RESP={
'table1-feature-onsets':"Agreed. The three points with BF > 10 before the stimulus for spatial frequency at 6.67 Hz (problem 10) are now listed with their times and Bayes factors, and discussed.",
'table1-feature-peaks':"Agreed. The accuracies of every participant are now attached to the notebook's output, so that peaks, onsets and Bayes factors can be computed again.",
'fig2a-central-occipital':"Agreed. The code's neighbour count of 4 (problem 7) and FieldTrip's layout are now run as variants, the neighbour lists are printed, and the counts are the same.",
'fig2b-two-stages':"Agreed. The conclusion and notes now say that the outcome rests on the lenient reading (problem 3), that both directions are firm for spatial frequency and contrast only, and how often the reading is met with training before the stimulus. The two folds were checked against the source of cosmo_chunkize and are the same (problem 8).",
'fig3-individual-subjects':"Agreed. The rate at which the rule passes by chance is now computed on the recordings with shuffled stimuli (problem 5), and the notes say that similar temporal dynamics is not judged and not shown for orientation.",
'disc-prolonged-decoding':"Agreed. The conclusion and notes now say that only the registry's threshold is met and that the stated end times are not recovered in every case (problem 4).",
'fig4-no-orientation-interactions':"Outcome kept. The conclusion states the dependence on the reference and the counts of exact matches to Table 1 are printed (problem 1). The authors' published results for each participant were then compared. They have 127 channels and agree with the data as recorded, so the reference is no longer recorded as an assumption.",
's6-interactions-20hz':"Outcome kept. The conclusion and notes now say that it covers the five named interactions only, and list the pairs that differ at 20 Hz with their Bayes factors (problem 2).",
'table1-conjunction-onsets':"Agreed. The solver is now compared with an exact LDA on the recordings of sub-06 and sub-09, and the epochs with the authors' on every channel at nine times.",
'fig6d-neural-behaviour-timing':"Agreed. Every participant's correlations are now attached to the notebook's output.",
}
prob={'fig4-no-orientation-interactions':" Problem 1 of the report adds that the outcome depends on the reference, that the recorded reference is the better main analysis, and that the conclusion should state this sensitivity.",
's6-interactions-20hz':" Problem 2 of the report adds that the absences reported at 6.67 Hz do not all hold at 20 Hz, and that \"Reproduced\" covers only the five named interactions.",
'fig2b-two-stages':" Problem 3 of the report adds that the result rests on the lenient reading (b), and that below-chance transfer in both directions is firmly supported only for SF and contrast.",
'disc-prolonged-decoding':" Problem 4 of the report adds that it is met only by the registry's own threshold of more than half the points."}
D['verifications']=[{'date':'2026-12-29','kind':'agent','by':'verifier-1 (claude-opus-5-6, separate run)','reviewed':"Round 1, commit 7ff75767. The executed notebooks without their conclusions and summary, the helper module and the claims file (transcripts/grootswagers-2024/verifier-1-report.md).",
 'results':[{'claim':c,'agrees':R[c][0]==O[c]['outcome'],'outcome':R[c][0],'reason':R[c][1]+prob.get(c,''),**({'response':RESP[c]} if c in RESP else {})} for c in O]}]
keys=list(D); 
class Dm(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
open(P,'w').write(yaml.dump(D,Dumper=Dm,sort_keys=False,allow_unicode=True,width=110))
print(keys,sum(not r['agrees'] for r in D['verifications'][0]['results']))
E
grep -n "git log\|model:" transcripts/grootswagers-2024/verifier-1.md | head -5; head -12 transcripts/grootswagers-2024/verifier-1.md; grep -h -A4 "^verifications" attempts/*.yaml | grep "by:\|reviewed" | sort | uniq -c | sort -rn | head -5; cp attempts/grootswagers-2024-01.yaml $TMPDIR/rec_orig.yaml; $TMPDIR/venv/bin/python -c "import yaml" 2>&1; python $TMPDIR/rec.py; git diff --stat; grep -n -i "—\|rather" attempts/grootswagers-2024-01.yaml | head
```

```
Tue Dec 29 19:43:31 UTC 2026
exit 0
Installed kernelspec registry-grootswagers-2024 in executed/grootswagers-2024/.venv/share/jupyter/kernels/registry-grootswagers-2024
0 error(s)
pass  reproduce_decoding.ipynb  (3104 s)
pass  reproduce_similarity.ipynb  (1385 s)
Tue Dec 29 20:58:39 UTC 2026
```

```
tools/author_notes.py:105:    path(key).write_text(yaml.safe_dump(body, sort_keys=False, allow_unicode=True, width=100))
tools/author_notes.py:114:        print(yaml.safe_dump({"notes": load(paper_records.resolve(argv[1]))}, sort_keys=False, allow_unicode=True))
tools/authors.py:96:                   + yaml.safe_dump({"schema_version": 1, "papers": dict(sorted(known.items()))}, sort_keys=False,
tools/authors.py:97:                                    allow_unicode=True, width=120))
tools/build_reuse_targets.py:146:                            + yaml.safe_dump(body, sort_keys=False, width=100, allow_unicode=True))
tools/build_reuse_targets.py:153:    reuse_path.write_text(HEADER + yaml.safe_dump({"schema_version": 1, "papers": listed}, sort_keys=False,
tools/build_reuse_targets.py:154:                                                  width=110, allow_unicode=True))
tools/build_site.py:112:               f'<path d="{MARK_LOOP}" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/>'
tools/build_site.py:113:               f'<path class="tick" d="{MARK_TICK}" fill="none" stroke-width="3.4" stroke-linecap="round" '
tools/build_site.py:119:    return (f'<g transform="translate({cx - 6.72:.2f} {cy - 6.72:.2f}) scale(.42)" stroke-width="3.6">'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import ruamel.yaml
ModuleNotFoundError: No module named 'ruamel'
# grootswagers-2024 · verifier-1 · run 52563898645

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

[... 26 more lines not kept]
```

**Agent**

Both notebooks passed, in 52 and 23 minutes. Next, I'll check every changed conclusion against the new outputs, and confirm the unchanged cells gave the same numbers as before.

**Agent calls Bash**

```bash
python3 $TMPDIR/nb.py executed/grootswagers-2024/reproduce_decoding.ipynb o > $TMPDIR/dec2.txt; python3 $TMPDIR/nb.py executed/grootswagers-2024/reproduce_similarity.ipynb o > $TMPDIR/sim2.txt
strip(){ sed -E '/^=== [0-9]+/d' $1; }; diff <(strip $TMPDIR/dec.txt) <(strip $TMPDIR/dec2.txt) | grep '^[<>]' | grep -v '^> *\(import\|from\)' | cut -c1-420 > $TMPDIR/d.txt; wc $TMPDIR/d.txt; grep '^<' $TMPDIR/d.txt | head -90
```

```
527  8581 59758 /tmp/claude-1001/d.txt
< the preprocessing, and give the event rows of sub-02, whose event table is wrong (cell `finding-sub02-events`).
< points with BF > 10. `features_eeg.py` says where each parameter comes from. No step draws random numbers.
< 
< --- out
< recorded, against the online reference, since the Methods and the code name no other reference. `deposited` is
< to sub-06 as recorded. The paper's decoding scripts read the deposited epochs.
< flat = fe.nearest_channels(header[1]["pos"], flat=True)
<     D["recorded"][s] = fe.analyse_decoding(cont, ev, np.array([near, flat]))
<     D["deposited"][s] = fe.analyse_decoding(rereferenced, ev, np.array([near, flat])) if s in fe.AVERAGE_REFERENCED else D["recorded"][s]
<    1           10240         10240              17.100000   109.900002     Fp1                  0                 127       0.999999        0.879925  97.0
<    2            7424          7936              19.000000   910.400024   AFF1h                  4                 127       0.999999        0.538678  56.0
<    3           10240         10240              20.700001  1378.300049   AFF1h                  2                 127       0.999999        0.826116  71.0
<    4           10240         10240              17.299999    80.500000     AF8                  0                 127       0.999999        0.841434  76.0
<    5           10240         10240              15.700000   117.099998     AF7                  0                 127       0.999993        0.801769  78.0
<    6           10240         10240              21.799999 12153.599609  PPO10h                  3                 127       0.999999        0.590076  75.0
<    7           10240         10240              22.100000  4880.000000     FT9                  1                 128       0.906803        0.999999 147.0
<    8           10240         10240              57.099998   785.099976     PO9                  2                 128       0.834528        0.999999 151.
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "lowest per part\|largest for one\|nearer to the authors\|Points with BF > 10 before\|^  recorded 6.67\|^  deposited 6.67\|nearest\|code's count of 4 on\|outside (a):\|windows meet\|own highest accuracy lies at 90\|rule: share\|authors' results: pairs\|pairs with BF > 10 (BF\|matched exactly\|^Attached\|notebook time\|same 5-channel\| s so far" dec2.txt sim2.txt | cut -c1-600; sed -n '/channels in their results/,/^sub-07/p' dec2.txt; diff <(sed -E '/^=== /d' sim.txt) <(sed -E '/^=== /d' sim2.txt) | grep '^[<>]' | cut -c1-250
```

```
dec2.txt:347:near = fe.nearest_channels(header[1]["pos"])
dec2.txt:352:print("channels with the same 5-channel set on FieldTrip's EEG1005 layout:", sum(set(a) == set(b) for a, b in zip(near, layout5)), "of", len(names))
dec2.txt:386:print(f"\n{time.time() - started:.0f} s so far")
dec2.txt:389:channels with the same 5-channel set on FieldTrip's EEG1005 layout: 85 of 127
dec2.txt:430:3075 s so far
dec2.txt:451:print("lowest per participant:", {s: round(float(v.min()), 6) for s, v in zip(SUBJECTS, r)}, "| lowest of all:", round(float(r.min()), 6))
dec2.txt:454:    print(f"  sub-{s:02d} at {t} ms: largest for one contrast {np.abs(d).max():.5f} ({np.abs(d).max() * 64 * D['recorded'][s]['6.67 Hz']['n_sequences']:.0f} trials), "
dec2.txt:458:lowest per participant: {1: 0.999964, 2: 0.999997, 3: 0.999987, 4: 0.999993, 5: 0.999958, 6: 0.999929, 7: 0.999995, 8: 0.999996, 9: 0.999973, 10: 0.999987, 11: 0.99999, 12: 0.999989, 13: 0.999993, 14: 0.999992, 15: 0.999925, 16: 0.999979} | lowest of all: 0.999925
dec2.txt:461:  sub-06 at 100 ms: largest for one contrast 0.00039 (1 trials), largest for the mean of 36 0.000011
dec2.txt:462:  sub-06 at 148 ms: largest for one contrast 0.00039 (1 trials), largest for the mean of 36 0.000011
dec2.txt:463:  sub-09 at 100 ms: largest for one contrast 0.00117 (3 trials), largest for the mean of 36 0.000054
dec2.txt:464:  sub-09 at 148 ms: largest for one contrast 0.00117 (3 trials), largest for the mean of 36 0.000054
dec2.txt:487:print("\nsub-07 to sub-16: nearer to the authors' results as recorded in", int((later["decoding, as recorded"] < later["average ref."]).sum()), "of", len(later),
dec2.txt:508:sub-07 to sub-16: nearer to the authors' results as recorded in 10 of 10 | mean difference as recorded 0.00026 with the average reference 0.00114
dec2.txt:600:print("\nPoints with BF > 10 before stimulus onset (time in ms: BF, mean accuracy):")
dec2.txt:634:Points with BF > 10 before stimulus onset (time in ms: BF, mean accuracy):
dec2.txt:635
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; date -u; grep -n "^recorded  6.67 Hz  spatial frequency  onset\|^recorded  20 Hz    contrast  \|^recorded  6.67 Hz  contrast     .*onset" dec2.txt
python3 - <<'E'
import re,os
T=os.environ['TMPDIR']
def blocks(f):
    out={};k=None;o=False
    for l in open(f):
        m=re.match(r"=== \d+ (\w+) (.*)",l)
        if m: k=m[2].strip(); o=False; continue
        if l.startswith('--- out'): o=True; continue
        if o and k and ('claim:' in k or 'sanity' in k): out.setdefault(k,[]).append(re.sub(r' +',' ',l.rstrip()))
    return out
for a,b in (('dec','dec2'),('sim','sim2')):
    A,B=blocks(f'{T}/{a}.txt'),blocks(f'{T}/{b}.txt')
    for k in A:
        if 'claim' not in k: continue
        x=[l for l in A[k] if l and l not in B[k]]; y=[l for l in B[k] if l and l not in A[k]]
        if x: print('\n##',k); [print(' -',l[:330]) for l in x[:20]]; [print(' +',l[:330]) for l in y[:22]]
E
sed -n '/^recorded$/,/^deposited$/p' dec2.txt | head -24; grep -n "111\|0.18 \|largest BF" dec2.txt | grep -v "print\|SHA" | head
```

```
Tue Dec 29 20:58:58 UTC 2026
1050:recorded  20 Hz    contrast           first 0.3139 at 96 ms | second 0.2798 at 148 ms | lowest between 0.2692 | pattern: True
1339:recorded  6.67 Hz  spatial frequency  onset 68 | (a) end 496: True | (b) end 560: False | (c) 0.94 of the points from 70 to 500 ms: True
1340:recorded  6.67 Hz  contrast           onset 72 | (a) end 476: True | (b) end 536: True | (c) 0.93 of the points from 70 to 500 ms: True
1342:recorded  20 Hz    contrast           onset 80 | (a) end 240: False | (b) end 324: True | (c) 0.76 of the points from 100 to 300 ms: True

## ['claim:fig2a-central-occipital']
 - recorded, nearest in space: best channel in (a) 15 of 16, in (b) 16 of 16; first peak at 6.67 Hz (a) 4 (b) 4 of 4; variant at 180 ms (a) 7 (b) 8 of 8
 - recorded, nearest on a flat layout: best channel in (a) 15 of 16, in (b) 16 of 16; first peak at 6.67 Hz (a) 4 (b) 4 of 4; variant at 180 ms (a) 7 (b) 8 of 8
 - Empty DataFrame
 - Columns: [rate, feature, peak, ms, best, accuracy, next, in (a), in (b), best in (a)]
 - Index: []
 - deposited, nearest in space: best channel in (a) 15 of 16, in (b) 16 of 16; first peak at 6.67 Hz (a) 4 (b) 4 of 4; variant at 180 ms (a) 7 (b) 8 of 8
 - deposited, nearest on a flat layout: best channel in (a) 15 of 16, in (b) 16 of 16; first peak at 6.67 Hz (a) 4 (b) 4 of 4; variant at 180 ms (a) 7 (b) 8 of 8
 - Empty DataFrame
 - Columns: [rate, feature, peak, ms, best, accuracy, next, in (a), in (b), best in (a)]
 - Index: []
 + recorded, nearest by the recordings' electrode directions: best channel in (a) 15 of 16, in (b) 16 of 16; first peak at 6.67 Hz (a) 4 (b) 4 of 4; variant at 180 ms (a) 7 (b) 8 of 8
 + recorded, nearest on FieldTrip's layout: best channel in (a) 15 of 16, in (b) 16 of 16; first peak at 6.67 Hz (a) 4 (b) 4 of 4; variant at 180 ms (a) 7 (b) 8 of 8
 +  peaks whose best channel is outside (a): [['20 Hz', 'orientation', 'second', 'O9']]
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/final_text.py <<'E'
import json
P='entries/grootswagers-2024/reproduce_decoding.ipynb'
nb=json.load(open(P)); C=nb['cells']; get=lambda c:''.join(c['source'])
def rep(a,b):
    hit=[c for c in C if a in get(c)]; assert len(hit)==1 and get(hit[0]).count(a)==1,(len(hit),a)
    hit[0]['source']=get(hit[0]).replace(a,b).splitlines(True)
rep("93% of the points from 70 to 500 ms at 6.67 Hz, and 88%","93% or more of the points from 70 to 500 ms at 6.67 Hz, and 88%")
rep("(BF 120 and 15 for levels 1-3 and 3-4)","(BF about 120 and 15 for levels 1-3 and 3-4)")
rep("it uses the seed of its claim, fig3-individual-subjects, and four more.","it uses the seed of its claim, fig3-individual-subjects, and four more.\nThe classifiers run in single precision, so the last digits of accuracies and Bayes factors differ a little between processors.")
rep("where the second peak of orientation at 20 Hz is at P5, outside both sets.","where the second peak of orientation at 20 Hz is at P5, outside both sets.\nWith that referencing and that count together the claim would be partially reproduced.")
rep("FieldTrip's layout and the code's smaller neighbourhood are variants with the same outcome.","FieldTrip's layout and the code's smaller neighbourhood are variants with the same outcome for the data as recorded.")
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
p='entries/grootswagers-2024/entry.yaml'; s=open(p).read(); s=s.replace("runtime_minutes: 45","runtime_minutes: 52"); open(p,'w').write(s)
p=__import__('os').environ['TMPDIR']+'/rec.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("and the code's count of 4 with the channel itself included, give the same counts.","and the code's count of 4 with the channel itself included, give the same counts for the data as recorded. With the code's count and the deposited referencing together one of the 16 (orientation, second peak at 20 Hz, P5) is outside both sets, which would be partially reproduced.")
r("All give the same outcome.\"","For the data as recorded all give the same outcome.\"")
r("(BF 120 and 15 for levels","(BF about 120 and 15 for levels")
r("and the counts are the same.\"","and the counts are the same for the data as recorded.\"")
r("'by':'verifier-1 (claude-opus-5-6, separate run)'","'by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)'")
s=s.replace("# round 1\n","O['disc-prolonged-decoding']['notes']=O['disc-prolonged-decoding']['notes'].replace('is 0.93 and 0.93 from','is 0.94 and 0.93 from')\nassert '0.94 and 0.93' in O['disc-prolonged-decoding']['notes']\n# round 1\n")
open(p,'w').write(s)
E
python3 $TMPDIR/final_text.py; cp $TMPDIR/rec_orig.yaml attempts/grootswagers-2024-01.yaml; python $TMPDIR/rec.py
cp -r executed/grootswagers-2024/*.ipynb executed/grootswagers-2024/result.json $TMPDIR/src/ ; timeout 100 python tools/entry.py check entries/grootswagers-2024 | tail -5
python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/grootswagers-2024-01.yaml')); b=yaml.safe_load(open(__import__('os').environ['TMPDIR']+'/rec_orig.yaml'))
for x,y in zip(a['outcomes'],b['outcomes']):
    assert x['claim']==y['claim'] and x['outcome']==y['outcome'] and x.get('measured')==y.get('measured')
print([ (o['claim']) for o in a['outcomes'] if o.get('assumed')], [f['kind'] for f in a['findings']]); print(yaml.safe_dump(a['verifications'],allow_unicode=True,width=160)[:3000])
E
sed -n 1,80p attempts/grootswagers-2024-01.yaml; date -u
```

```
23 22
['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings', 'verifications'] 0
0 error(s)
[] ['metadata_error', 'metadata_insufficient', 'metadata_error', 'data_missing', 'data_missing', 'code_mismatch', 'paper_inconsistency', 'code_mismatch']
- by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)
  date: '2026-12-29'
  kind: agent
  results:
  - agrees: true
    claim: fig2a-features-decodable
    outcome: reproduced
    reason: All eight onsets exist (68 to 96 ms). Reading (b) holds. Reading (a), all below 90 ms, fails because orientation is 92 and 96 ms (cell 15).
  - agrees: true
    claim: table1-feature-onsets
    outcome: reproduced
    reason: '8 of 8 are within tolerance. Only SF at 6.67 Hz is not exact: 68 against 72 ms, with BF 10.3 at 68 ms (cell 17).'
    response: Agreed. The three points with BF > 10 before the stimulus for spatial frequency at 6.67 Hz (problem 10) are now listed with their times and Bayes factors,
      and discussed.
  - agrees: true
    claim: table1-feature-peaks
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; timeout 5700 python tools/entry.py all entries/grootswagers-2024 > $TMPDIR/run2.log 2>&1; echo exit $?; tail -4 $TMPDIR/run2.log; date -u
```

```
Tue Dec 29 20:59:46 UTC 2026
exit 0
Installed kernelspec registry-grootswagers-2024 in executed/grootswagers-2024/.venv/share/jupyter/kernels/registry-grootswagers-2024
0 error(s)
pass  reproduce_decoding.ipynb  (3080 s)
pass  reproduce_similarity.ipynb  (1366 s)
Tue Dec 29 22:14:11 UTC 2026
```

**Agent**

Both passed, with 40 minutes to spare. The last checks: are the outputs identical to the previous run that I checked the text against, and are the record, entry and working tree clean?

**Agent calls Bash**

```bash
for f in decoding similarity; do python3 $TMPDIR/nb.py $TMPDIR/src/reproduce_$f.ipynb o > $TMPDIR/a_$f; python3 $TMPDIR/nb.py executed/grootswagers-2024/reproduce_$f.ipynb o > $TMPDIR/b_$f; echo "== $f"; diff $TMPDIR/a_$f $TMPDIR/b_$f | grep '^[<>]' | grep -v ' s$\| s so far\|notebook time' | cut -c1-230 | head -40; done
timeout 100 python tools/entry.py check entries/grootswagers-2024 | tail -3; timeout 100 python tools/entry.py handover entries/grootswagers-2024 | tail -3
grep -n "o - \|—" attempts/grootswagers-2024-01.yaml entries/grootswagers-2024/README.md | head -3; grep -n -iw "rather" attempts/grootswagers-2024-01.yaml entries/grootswagers-2024/* | head -3
git status --short | grep -v '^??'; git diff --stat; date -u
```

```
== decoding
> The classifiers run in single precision, so the last digits of accuracies and Bayes factors differ a little between processors.
< 
< --- out
> 
> --- out
< --- out
< 
<    1           10240         10240              17.100000   109.900002     Fp1                  0                 127       0.999999        0.879925 125.0
<    2            7424          7936              19.000000   910.400024   AFF1h                  4                 127       0.999999        0.538678  76.0
<    3           10240         10240              20.700001  1378.300049   AFF1h                  2                 127       0.999999        0.826116  97.0
<    4           10240         10240              17.299999    80.500000     AF8                  0                 127       0.999999        0.841434 100.0
>    1           10240         10240              17.100000   109.900002     Fp1                  0                 127       0.999999        0.879925 123.0
>    2            7424          7936              19.000000   910.400024   AFF1h                  4                 127       0.999999        0.538678  75.0
>    3           10240         10240              20.700001  1378.300049   AFF1h                  2                 127       0.999999        0.826116  95.0
>    4           10240         10240              17.299999    80.500000     AF8                  0                 127       0.999999        0.841434  99.0
<    7           10240         10240              22.100000  4880.000000     FT9                  1                 128       0.906803        0.999999 194.0
<    8           10240         10240              57.099998   785.099976     PO9                  2                 128       0.834528        0.999999 200.0
<    9           10240         10240              27.200001  7593.899902     TP9                  1                 128       0.188600        0.999992 221.0
<   10           10240         10240              17.299999    98.699997     AF7            
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
ls entries/grootswagers-2024/__pycache__ && rm -r entries/grootswagers-2024/__pycache__; git status --short entries attempts questions claims
```

```
features_eeg.cpython-313.pyc
 M attempts/grootswagers-2024-01.yaml
 M entries/grootswagers-2024/README.md
 M entries/grootswagers-2024/entry.yaml
 M entries/grootswagers-2024/features_eeg.py
 M entries/grootswagers-2024/reproduce_decoding.ipynb
 M entries/grootswagers-2024/reproduce_similarity.ipynb
```

**Agent**

# Round 1 revision, grootswagers-2024-01

**Outcomes:** none changed. All 33 claims stay "reproduced", and the verifier gave the same outcome for each. The full re-run passed (51 and 23 minutes), the entry check gives 0 errors, and I checked the rewritten conclusions against the new outputs. The round is recorded under `verifications`; nothing is committed.

## The EEG reference is no longer an assumption
`fig4-no-orientation-interactions` rested on assuming the data were used as recorded. The authors' own per-participant results, in the paper's repository, settle this:
- **Channels:** their searchlight results have 127 channels for everyone, while the deposited epochs of sub-07 to sub-16 have 128.
- **Accuracies:** for all ten of those participants, their accuracies are closer to ours as recorded.
- **Same test on their data:** it also finds 0 of 36 pairs, with a largest BF of 7.2 (ours is 6.9).

I removed `assumed` and rewrote finding 6, which had asked the authors about the reference. It now says the published results did not come from the deposited files. The conclusion still says the claim would fail with the average reference (BF 12.6). These files are used only for comparison, and round 2 should check this step.

## Replies to the verifier's points
| Point | Change |
|---|---|
| 1. Reference | Sensitivity stated; exact Table 1 matches printed (39 of 41 as recorded, 35 with the deposited reference) |
| 2. 20 Hz interactions | Limited to the five named interactions; the pairs that differ at 20 Hz are listed |
| 3. Two stages | Says it rests on the lenient reading and is weak for orientation; a pre-stimulus comparison was added |
| 4. Prolonged decoding | Says only the registry's own threshold is met |
| 5. Figure 3 rule | Passes by chance in 6% of shuffled time courses (6 to 11% over five seeds); similar dynamics not shown for orientation |
| 6. sub-02 events | No change needed |
| 7. Neighbour count | The code's count of 4 and FieldTrip's layout were run; same outcome as recorded |
| 8. Two folds | Match the `cosmo_chunkize` source |
| 9. Solver | Within 3 trials of an exact LDA for sub-06 and sub-09 |
| 10. Pre-stimulus points | Located at -100, -76 and -52 ms; cause not tested |

I also added the neighbour lists and attached every participant's accuracies to the notebook output.

One new sensitivity: with the code's neighbour count and the average reference together, `fig2a-central-occipital` would be only partially reproduced. The notebook and record say so.

## Not done
- **Epoch agreement at every time point:** checked on all 127 recorded channels at nine times (lowest correlation 0.9999). The full comparison would stream over 50 GB more.
- **S1 to S8 Figs:** the image files were not supplied, and I did not open the repository's versions.
- **Questions for a reader:** none added, as the verifier found no misreading of the paper.

The decoding notebook now takes about 51 minutes, close to the 60-minute limit. `tools/runner/chain.sh` was already modified when I started, and I left it alone.

## End of run

49 turns, 247 minutes, $11.06 at API prices, result: success.
