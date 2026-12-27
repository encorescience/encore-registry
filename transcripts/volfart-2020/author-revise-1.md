# volfart-2020 · author-revise-1 · run 51899493874

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls -la entries/volfart-2020 transcripts/volfart-2020 questions paper paper/* | head -80; wc docs/protocol.md; cat transcripts/volfart-2020/verifier-1-report.md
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

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat attempts/volfart-2020-01.yaml; cat entries/volfart-2020/README.md entries/volfart-2020/entry.yaml; cat questions/volfart-2020.yaml; ls executed/volfart-2020 transcripts/volfart-2020
```

**Agent calls Bash**

```bash
cat claims/volfart-2020.yaml
```

```
<persisted-output>
Output too large (38.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c8b07cf-c8ad-4bea-9c14-1e52c7fef46a/tool-results/bu4qg1v0l.txt

Preview (first 2KB):
schema_version: 3
id: volfart-2020-01
datasets:
- archive: dryad
  id: m8t391m
  version: '55448'
  doi: 10.5061/dryad.m8t391m
  relation: primary
paper: doi:10.1371/journal.pbio.3000659
date: '2026-12-26'
entry: volfart-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 37 more lines not kept]
```

```
<persisted-output>
Output too large (62.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c8b07cf-c8ad-4bea-9c14-1e52c7fef46a/tool-results/bmn1mll7r.txt

Preview (first 2KB):
# Claims for Volfart et al. (2020), PLoS Biology,
# "Neurophysiological evidence for crossmodal (face-name) person-identity representation in the
# human left ventral temporal cortex", doi:10.1371/journal.pbio.3000659.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record, JATS XML from PubMed Central (PMC7159237), flattened: main text,
# Materials and methods, and the legends of the supplement (S1 to S9 Fig; the article has no other
# supplement). No PDF was supplied and no figure image was opened; no number below is read from a
# figure.
#
# Code read. The paper links no analysis script of its own. It links the toolbox it used, Letswave 5
# (github.com/NOCIONS/Letswave5, commit d56679cf) and its successor Letswave 6
# (github.com/NOCIONS/letswave6, commit 7932ccfd). Read there: LW_SNR.m, LW_FFT.m, LW_chunkepochs.m
# and RLW_SNR.m, and by the second reader RLW_FFT.m. They settle two points the Methods leave open.
# The Z-score divides by the sample standard deviation (Matlab std, n - 1). The extremes left out of a
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/volfart-2020/facename.py; python3 - <<'E'
import json
nb=json.load(open('entries/volfart-2020/reproduce_volfart_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags')}\n"+''.join(c['source']))
E
```

```
<persisted-output>
Output too large (62.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c8b07cf-c8ad-4bea-9c14-1e52c7fef46a/tool-results/bwrq5a9yj.txt

Preview (first 2KB):
"""Load DRYAD:m8t391m (Volfart et al. 2020) and compute the paper's frequency-tagging measures.

Where each parameter comes from
- Bin numbers. The scalp epochs hold 15,235 samples at 256 Hz and the SEEG epochs 30,471 at 512 Hz
  (about 59.5 s, 34 identity cycles; Methods, EEG analysis, and the deposit's headers), so harmonic h of
  the identity change (0.571 Hz) is FFT bin 34 h and harmonic h of the base rate is bin 238 h.
- Chunks of 31 bins summed over six harmonics, then the baseline: claims file, opening comment (Methods,
  Experiment 1, EEG analysis). Baseline readings Ba and Bb, Z-score readings Za and Zb, noise readings and
  the amplitude scale S are the claims file's open details B, Z, N and S.
- Sample standard deviation (n - 1): claims file, "Code read" (Letswave).
- SEEG Z-score, bins 2 to 12 on each side, thresholds 3.1 and 1.65: claims file (Methods, Intracerebral
  EEG analysis).
- ROIs: claims file, opening comment (Results).
- Greenhouse-Geisser correction when Mauchly's test has p < 0.05. The paper says "when sphericity was
  violated" (Methods, Statistical testing) and does not name the test or its level; Mauchly's test at 0.05
  is the standard choice. Uncorrected and corrected p are both returned.
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 20,330p attempts/volfart-2020-01.yaml
```

```
runner:
    platform: GitHub Actions
    url: https://github.com/encorescience/encore-registry/actions/runs/51894049107
outcomes:
- claim: exp1-scalp-harmonics
  outcome: reproduced
  notebook: reproduce_volfart_2020.ipynb
  output: claim:exp1-scalp-harmonics
  notes: Harmonics 3 to 6 have Z of 4.52 to 6.02 with bins 1 to 11 (Za) and 4.45 to 5.38 with bins 2 to
    12 (Zb). Harmonics 1 and 2, which the paper does not list, are also above 1.65 (2.72 and 2.47; 2.41
    and 2.27). Harmonics 3 and 4 are above the printed levels of p < 0.01 and p < 0.05.
  deviations:
  - The files hold one average per participant and condition, so averaging over sequences and identities
    is the authors' (open detail A, reading a only) and the preprocessing is theirs (open detail P does
    not arise).
- claim: exp1-topography
  outcome: reproduced
  notebook: reproduce_volfart_2020.ipynb
  output: claim:exp1-topography
  notes: The largest channel of the group map is PO11 on the left (1.25 uV) and PO12 on the right (1.27
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,700p attempts/volfart-2020-01.yaml; cat entries/volfart-2020/README.md entries/volfart-2020/entry.yaml; cat questions/volfart-2020.yaml; ls -R executed/volfart-2020 transcripts/volfart-2020
```

```
- The files hold one average per participant and condition, so averaging over sequences and identities
    is the authors' (open detail A, reading a only) and the preprocessing is theirs (open detail P does
    not arise).
- claim: exp2-face-name-exceeds-sum-left
  outcome: reproduced
  notebook: reproduce_volfart_2020.ipynb
  output: claim:exp2-face-name-exceeds-sum-left
  notes: Left ROI 0.333 uV, t = 2.69, p = 0.015 (Ba) and 0.335 uV, t = 2.71, p = 0.014 (Bb). Right ROI
    0.217 uV, t = 1.47, p = 0.158 and 0.221 uV, t = 1.52, p = 0.144. The two hemispheres do not differ
    from each other in this (interaction p = 0.29).
  deviations:
  - The files hold one average per participant and condition, so averaging over sequences and identities
    is the authors' (open detail A, reading a only) and the preprocessing is theirs (open detail P does
    not arise).
- claim: exp2-unexplained-share
  outcome: reproduced
  notebook: reproduce_volfart_2020.ipynb
  output: claim:exp2-unexplained-share
  measured:
  - 68.3
[... 353 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 38,330p entries/volfart-2020/facename.py
```

```
ROOT = os.path.join(os.sep, "tmp", "dryad", DATASET, VERSION, "")
ZIP = ROOT + "FaceNameAssociation_Metadata.zip"
TOP = "FaceNameAssociation_Metadata/"
CONDITIONS = ["FaceName", "FaceOnly", "NameOnly"]
CYCLE, BASE = 34, 238  # FFT bins of 0.571 Hz and 4 Hz
N_BINS = 9 * BASE + 40  # amplitude bins kept (to about 36.7 Hz)
THRESH = {"p<0.05": 1.65, "p<0.01": 2.33, "p<0.001": 3.1}

ROI1 = {"LOT": ["P9", "PO9", "PO11"], "MID": ["Oz", "Oiz", "Iz"], "ROT": ["P10", "PO10", "PO12"]}
ROI2 = {"LOT": ["I1", "POI1", "PO11", "PO9", "P9"], "ROT": ["I2", "POI2", "PO12", "PO10", "P10"]}


# ---------------------------------------------------------------- loading
def digest(name):
    with open(ROOT + name, "rb") as f:
        return hashlib.file_digest(f, "md5").hexdigest()


def archive():
    return zipfile.ZipFile(ZIP)
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 20,330p claims/volfart-2020.yaml
```

```
#
# Data the paper used, as it reports them.
# Experiment 1, scalp EEG. 12 participants, 128-channel Biosemi ActiveTwo, 512 Hz, one condition
#   (Face Name), four base identities (B. Pitt, J. Depp, D. Trump, V. Putin), eight sequences of 60 s
#   (two per identity) with 2 s of fade-in and 2 s of fade-out.
# Experiment 2a, scalp EEG. 22 participants recorded, 20 analysed (one male and one female excluded
#   for artifacts), same system, two base identities (D. Trump, V. Putin) by three conditions, Face
#   Name (FN), Face Only (FO) and Name Only (NO), each sequence presented twice (12 sequences).
# Experiment 2b, intracerebral EEG (SEEG). 7 epileptic patients, 512 Hz, the same three conditions,
#   6 sequences (one session) or 12 (two sessions, 4 patients); 196 contacts in the left ventral
#   anterior temporal lobe (ATL) and 41 in the left posterior temporal lobe (PTL).
# In all of them stimuli appear at 4 Hz and the identity changes every 7th stimulus (4/7 = 0.571
# Hz). The printed harmonics (6F = 23.994 Hz, 9F = 35.991 Hz) put the real base rate at 3.999 Hz.
# Also measured: detection of colour changes of the fixation cross, and a questionnaire on the faces.
#
# Methods common to the scalp claims (Methods, Experiment 1, EEG analysis; Experiment 2a was analysed
# "exactly as in Experiment 1"). Band-pass 0.1 to 100 Hz (fourth-order zero-phase Butterworth), notch
# 0.5 Hz wide at 50 Hz and harmonics, downsampling to 256 Hz, epochs, common average reference. Each
# epoch is cropped from 2 s after onset to an integer number of 0.571 Hz cycles (printed as "15.235
# bins", that is 15,235 samples or 59.5 s, 34 cycles). Epochs are averaged, then an FFT gives the
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,900p claims/volfart-2020.yaml | cut -c1-1200
```

```
<persisted-output>
Output too large (30KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c8b07cf-c8ad-4bea-9c14-1e52c7fef46a/tool-results/bxo5sg016.txt

Preview (first 2KB):
    sixth identity-oddball harmonics and the first nine base harmonics are significant.
  source: Results, Experiment 2a (scalp EEG), paragraph 2
  quote: The first six oddball harmonics (0.571 Hz, 1.714 Hz, and so forth; p < 0.001 for the second to
    the sixth harmonic) and the first nine consecutive base harmonics (4 Hz, 7.998 Hz, and so forth; all
    p -values < 0.001) were taken into consideration
  statistics:
  - about: second to sixth identity-oddball harmonics against surrounding bins
    test: Z-score
    p: 0.001
    p_relation: "<"
    n: 20 participants, grand average over conditions
  - about: first nine base harmonics against surrounding bins
    test: Z-score
    p: 0.001
    p_relation: "<"
    n: 20 participants, grand average over conditions
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - > $TMPDIR/nb.txt <<'E'
import json,glob
nb=json.load(open((glob.glob('executed/volfart-2020/*.ipynb')+['entries/volfart-2020/reproduce_volfart_2020.ipynb'])[0]))
for i,c in enumerate(nb['cells']):
    print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags')}\n"+''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- out'); print(''.join(o.get('text',o.get('data',{}).get('text/plain',[]))))
E
wc $TMPDIR/nb.txt; head -c 28000 $TMPDIR/nb.txt
```

```
1315 13268 86102 /tmp/claude-1001/nb.txt

##### 0 markdown None
# Reproducing Volfart et al. (2020) from Dryad m8t391m

**Paper.** Volfart A, Jonas J, Maillard L, Colnat-Coulbois S, Rossion B (2020). Neurophysiological evidence for
crossmodal (face-name) person-identity representation in the human left ventral temporal cortex. *PLoS Biology*.
[doi:10.1371/journal.pbio.3000659](https://doi.org/10.1371/journal.pbio.3000659). The claims file was written from
the version of record (JATS XML from PubMed Central, with the legends of S1 to S9 Fig).

**Dataset.** [DRYAD:m8t391m](https://doi.org/10.5061/dryad.m8t391m), version 55448. The paper cites the DOI without a
version, and this is the only version Dryad lists. Files read, with the MD5 the file list gives:
`FaceNameAssociation_Metadata.zip` (2290c92cb29a0120b56687dbf0d77dbe) and
`README_for_FaceNameAssociation_Metadata.txt` (e180fbc990bd3519839a49f451672525). They are read in place from the
staged copy, as Dryad needs a token (docs/archives/dryad.md).

**What the dataset holds.** One averaged, preprocessed scalp epoch per participant (Experiment 1) or per participant
and condition (Experiment 2a), and SEEG epochs by patient and condition (Experiment 2b). The SEEG signals of four of
the seven patients are empty and those of a fifth are cut to a quarter of their length (shown below).

[... 472 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
s=open('$TMPDIR/nb.txt').read(); print(s[28000:57500])"
```

```
out
--- Ba: means (LOT, MID, ROT), SD and SE over participants, doubled amplitude: [1.086 0.655 1.123], [0.48 0.41 0.48], [0.14 0.12 0.14]
    Sa (doubled): [1.086 0.655 1.123] ; within 10% of the printed means [1.09  0.654 1.12 ]: [True, True, True]
    Sb (not doubled): [0.543 0.327 0.562] ; within 10% of the printed means [1.09  0.654 1.12 ]: [False, False, False]
    ROI: F(2,22) = 14.053, p = 0.0001169; Mauchly p = 0.5, GG epsilon = 0.885, GG p = 0.0002484; p used = 0.0001169
    LOT - MID: +0.431 uV [+0.184, +0.678], t = 3.84, Bonferroni p = 0.0083 (raw 0.0028), positive in 10 of 12
    ROT - MID: +0.468 uV [+0.290, +0.647], t = 5.77, Bonferroni p = 0.0004 (raw 0.0001), positive in 12 of 12
    LOT - ROT: -0.038 uV [-0.255, +0.180], t = -0.38, Bonferroni p = 1.0000 (raw 0.7101), positive in 5 of 12
--- Bb: means (LOT, MID, ROT), SD and SE over participants, doubled amplitude: [1.088 0.654 1.126], [0.48 0.4  0.49], [0.14 0.12 0.14]
    Sa (doubled): [1.088 0.654 1.126] ; within 10% of the printed means [1.09  0.654 1.12 ]: [True, True, True]
    Sb (not doubled): [0.544 0.327 0.563] ; within 10% of the printed means [1.09  0.654 1.12 ]: [False, False, False]
    ROI: F(2,22) = 13.946, p = 0.0001225; Mauchly p = 0.497, GG epsilon = 0.885, GG p = 0.00026; p used = 0.0001225
    LOT - MID: +0.433 uV [+0.185, +0.682], t = 3.84, Bonferroni p = 0.0083 (raw 0.0028), positive in 10 of 12
    ROT - MID: +0.471 uV [+0.292, +0.651], t = 5.79, Bonferroni p = 0.0004 (raw 0.0001), positive in 12 of 12
    LOT - ROT: -0.038 uV [-0.259, +0.183], t = -0.38, Bonferroni p = 1.0000 (raw 0.7130), positive in 5 of 12
      P01   P02   P03   P04   P05   P06   P07   P08   P09   P10   P11   P12
LOT  0.45  1.84  1.12  0.81  0.90  0.88  0.75  1.27  1.74  1.50  1.43  0.34
MID  0.57  0.85  0.88  0.95  0.35  0.68 -0.04  0.72  1.35  1.06  0.34  0.12
ROT  0.80  1.91  1.37  1.58  0.64  0.77  0.61  0.78  1.80  1.57  1.05  0.62

[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
s=open('$TMPDIR/nb.txt').read(); print(s[57500:])"
```

```
"])], v[ix(fn.ROI2["ROT"])]
        out.append((stats.f_oneway(l, r).pvalue, stats.ttest_rel(l, r).pvalue))
    a, b = zip(*out)
    print(f"{label:36s} (a) one-way ANOVA p by condition {np.round(a, 3)} {'no difference' if min(a) >= 0.05 else 'difference'}; (b) paired p {np.round(b, 3)}")

for k in NOISE:
    noise_lines([noise(AMP2[:, i], *k) for i in range(3)], str(k))
print("\nVariant, not a reading of the claims file: SD around 0.571 Hz in the baseline-corrected grand average")
for b, r in product(["Ba", "Bb"], ["Za", "Zb"]):
    v1 = fn.noise_sd(fn.whole_corrected(AMP1.mean(0), b), fn.CYCLE, r)
    F, p = stats.f_oneway(*[v1[ix(e)] for e in fn.ROI1.values()])
    noise_lines([fn.noise_sd(fn.whole_corrected(AMP2[:, i].mean(0), b), fn.CYCLE, r) for i in range(3)], f"{b} {r}, Exp. 1 F = {F:.3f}, p = {p:.3f}")
--- out
('sum', 'Za', 'participants')        (a) one-way ANOVA p by condition [0.1   0.177 0.046] difference; (b) paired p [0.059 0.029 0.011]
('sum', 'Za', 'grand')               (a) one-way ANOVA p by condition [0.453 0.478 0.406] no difference; (b) paired p [0.538 0.377 0.276]
('sum', 'Zb', 'participants')        (a) one-way ANOVA p by condition [0.102 0.308 0.063] no difference; (b) paired p [0.06  0.073 0.008]
('sum', 'Zb', 'grand')               (a) one-way ANOVA p by condition [0.553 0.971 0.181] no difference; (b) paired p [0.629 0.972 0.134]
('0.571 Hz', 'Za', 'participants')   (a) one-way ANOVA p by condition [0.19  0.043 0.009] difference; (b) paired p [0.08  0.    0.021]
('0.571 Hz', 'Za', 'grand')          (a) one-way ANOVA p by condition [0.227 0.006 0.043] difference; (b) paired p [0.246 0.016 0.081]
('0.571 Hz', 'Zb', 'participants')   (a) one-way ANOVA p by condition [0.206 0.043 0.013] difference; (b) paired p [0.079 0.002 0.016]
[... 387 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 345,420p claims/volfart-2020.yaml; grep -n "roi-noise-equal" -A28 claims/volfart-2020.yaml | tail -30
```

```
n: 20 participants, grand average over conditions
  criterion: The amplitude spectrum averaged over the 128 channels, three conditions and 20 participants,
    with the Z-score at each harmonic. Reproduced when oddball harmonics 2 to 6 and base harmonics 1 to 9
    all have Z > 3.1; partially reproduced when all have Z > 1.65. Open details Z, A and P.
- id: exp2-scalp-harmonics-by-condition
  statement: Averaged over all electrodes, more identity-oddball harmonics are significant in the Face
    Name condition (second to sixth) than in Face Only (fifth and sixth) and Name Only (none).
  source: Results, Experiment 2a, Comparison between Face Name and control conditions, paragraph 1
  quote: In the Face Name condition, clear oddball responses were found at the second, third, fourth,
    fifth, and sixth harmonics ... In the Face Only condition, only the fifth and sixth oddball harmonics
    reached significance (respectively, p < 0.01 and p < 0.05), while in the Name Only condition, no
    oddball harmonic reached significance.
  statistics:
  - about: Face Name, second harmonic
    test: Z-score
    p: 0.05
    p_relation: "<"
    n: 20 participants, grand average
  - about: Face Name, third to fifth harmonics
    test: Z-score
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "noise\|standard deviation\|z-score\|average of all\|whole scalp\|all electrodes\|sphericity\|ICA\b\|independent comp" paper/*.txt | cut -c1-900; ls -la /tmp/dryad/m8t391m/55448; grep -rl "claims\?:.*verif" docs | head; ls tools; grep -ln "verifications:" attempts/*.yaml | head -3
```

Result: not kept, because it reads the paper's text.

**Agent**

The one outcome the verifier disagrees on is `exp2-roi-noise-equal`. It also asked for several extra outputs, so I'll look at the raw headers and test those on the staged data.

**Agent calls Bash**

```bash
date -u; grep -n "id: exp2-roi-noise-equal" -A24 claims/volfart-2020.yaml; grep -n "S1 Fig" claims/volfart-2020.yaml
awk 'NR==63||NR==205||NR==259||NR==377||NR==199||NR==113||NR==115' paper/*.txt
cat > $TMPDIR/h.py <<'E'
import sys; sys.path.insert(0,'entries/volfart-2020')
import facename as fn, scipy.io, io, numpy as np
z=fn.archive()
def show(o,ind=0,maxn=60):
    for f in o._fieldnames:
        v=getattr(o,f)
        if hasattr(v,'_fieldnames'): print(' '*ind+f+':'); show(v,ind+2)
        elif isinstance(v,np.ndarray) and v.dtype==object: print(' '*ind+f, 'objarray',v.shape, [getattr(q,'_fieldnames',q) for q in v[:1]])
        else: print(' '*ind+f, repr(v)[:300])
for part in ["Experiment_1_Scalp-EEG/P01/","Experiment_2_Scalp-EEG/FaceName/","Experiment_2_Scalp-EEG/FaceOnly/"]:
    ns=[n for n in z.namelist() if part in n]
    print(part,ns[:4])
fol=fn.scalp_folders(z,"Experiment_2_Scalp-EEG")
for c in fn.CONDITIONS:
    n=fn.members(z,f"{fn.TOP}{fol[0]}/{c}/",".lw5")[0]
    h=scipy.io.loadmat(io.BytesIO(z.read(n)),struct_as_record=False,squeeze_me=True)["header"]
    print('=====',n); print(h._fieldnames)
    if c=='FaceName':
        show(h)
        for s in h.history: print('  STEP'); show(s,4)
    else:
        for s in h.history: print('  ',s.description,{f:repr(getattr(s,f))[:200] for f in s._fieldnames if f!='description'})
    e=h.events; print(len(e), e[0]._fieldnames, {k:set(repr(getattr(x,k)) for x in e) if k in('epoch','code') else None for k in e[0]._fieldnames})
E
python -c "import h5py" 2>&1; ls ~/.venv .venv 2>/dev/null; ls executed; python tools/entry.py --help | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  (uv venv -p 3.13 $TMPDIR/env && VIRTUAL_ENV=$TMPDIR/env uv pip install -r entries/volfart-2020/requirements.lock.txt) 2>&1 | tail -3; time $TMPDIR/env/bin/python $TMPDIR/h.py 2>&1 | cut -c1-700 | head -230
```

```
+ python-dateutil==4.0.0
 + scipy==1.18.1
 + tzdata==2026.6
Experiment_1_Scalp-EEG/P01/ ['FaceNameAssociation_Metadata/Experiment_1_Scalp-EEG/P01/', 'FaceNameAssociation_Metadata/Experiment_1_Scalp-EEG/P01/avgep epbin rr fix icfilt chansel epmrg ds256 notch-4 BUT_bpf S01.lw5', 'FaceNameAssociation_Metadata/Experiment_1_Scalp-EEG/P01/avgep epbin rr fix icfilt chansel epmrg ds256 notch-4 BUT_bpf S01.mat']
Experiment_2_Scalp-EEG/FaceName/ []
Experiment_2_Scalp-EEG/FaceOnly/ []
===== FaceNameAssociation_Metadata/Experiment_2_Scalp-EEG/S09/FaceName/avgep epbin_FaceName rr fix icfilt chansel epmrg ds256 notch-4 BUT_bpf S09.lw5
['filetype', 'name', 'tags', 'history', 'datasize', 'xstart', 'ystart', 'zstart', 'xstep', 'ystep', 'zstep', 'filename_spl', 'chanlocs', 'filename_bss', 'displaydata', 'events']
filetype 'time_amplitude'
name 'C:\\Users\\volfart\\Desktop\\Famous_Mix_CONTROL\\BDF Files\\S09_GD_FamMixControl.bdf'
tags objarray (0,) []
history objarray (23,) [['description', 'date', 'index']]
datasize array([    1,   132,     1,     1,     1, 15235], dtype=uint16)
xstart 2
ystart 0
zstart 0
xstep 0.00390625
ystep 1
zstep 1
filename_spl 'biosemi_spline_128.spl'
[... 163 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/load.py <<'E'
import sys; sys.path.insert(0,'entries/volfart-2020')
import facename as fn, scipy.io, io, numpy as np, pickle, os
T=os.environ['TMPDIR']; z=fn.archive()
def raw(folder,c=None):
    part=f"{fn.TOP}{folder}/"+(f"{c}/" if c else "")
    return scipy.io.loadmat(io.BytesIO(z.read(fn.members(z,part,".mat")[0])))["data"].squeeze().astype(np.float32), fn.read_header(z,fn.members(z,part,".lw5")[0])
d={}
for f in fn.scalp_folders(z,"Experiment_1_Scalp-EEG"): d[f[-3:],'FaceName']=raw(f)
for f in fn.scalp_folders(z,"Experiment_2_Scalp-EEG"):
    for c in fn.CONDITIONS: d[f[-3:],c]=raw(f,c)
pickle.dump(d,open(T+'/d.pkl','wb'))
E
cat > $TMPDIR/x1.py <<'E'
import sys; sys.path.insert(0,'entries/volfart-2020')
import facename as fn, numpy as np, pickle, os
np.set_printoptions(precision=2,suppress=True,linewidth=200)
d=pickle.load(open(os.environ['TMPDIR']+'/d.pkl','rb'))
P=[k for k in d if k[0][0]=='S' and k[1]=='FaceName']
print('order of rank deficiency');
for k,(x,h) in d.items():
    if k[1]=='FaceName':
        s=np.linalg.svd(x[:128].astype(float)-0,compute_uv=False)
        s=s/s[0]; print(k[0], 'interp',len(h['interpolated']),'rank',int((s>2e-6).sum()), s[-14:]*1e6)
for p in P[:3]:
    seq,cop=fn.sequences(d[p][1]); print(p,cop,[ (len(c),int((c==5).sum()),int((c==12).sum()),int((c==13).sum()),int((c==20).sum()),round(t[c==5][0],2),int((c==8).sum()),int((c==9).sum())) for c,t in seq])
# grand spectra for whole-scalp Z
A1=np.stack([fn.amplitude(d[k][0].astype(float)) for k in d if k[0][0]=='P'])
A2=np.stack([np.stack([fn.amplitude(d[(p[0],c)][0].astype(float)) for c in fn.CONDITIONS]) for p in P])
np.savez(os.environ['TMPDIR']+'/amp.npz',A1=A1,A2=A2)
E
E=$TMPDIR/env/bin/python; $E $TMPDIR/load.py && $E $TMPDIR/x1.py
```

```
order of rank deficiency
P01 interp 4 rank 123 [7848.5  7772.43 7742.39 7633.04 7597.42 7572.22 7545.49 7406.29 7278.24    0.02    0.01    0.01    0.01    0.01]
P02 interp 2 rank 125 [16928.51  9790.14  8869.81  8610.97  8565.74  8341.47  8323.85  8225.62  8175.26  8037.03  7832.36     0.02     0.01     0.01]
P03 interp 0 rank 127 [8469.88 8428.84 8381.97 8340.72 8310.55 8192.4  8154.21 8126.63 8066.72 8032.3  7979.96 7935.22 7868.46    0.01]
P04 interp 3 rank 124 [8416.67 8268.52 8223.23 8207.96 8118.27 8040.56 8002.31 7963.54 7836.85 7740.88    0.02    0.01    0.01    0.01]
P05 interp 4 rank 123 [10728.51 10681.27 10603.44 10467.49 10354.48 10287.71 10166.41 10075.1  10018.46     0.02     0.01     0.01     0.01     0.01]
P06 interp 1 rank 126 [10217.92 10112.3   9990.69  9912.52  9830.83  9722.94  9677.77  9611.37  9529.43  9492.38  9382.04  9312.11     0.02     0.01]
P07 interp 0 rank 127 [14744.21 14558.76 14373.21 13981.09 13640.57 13482.42 13248.4  12996.14 12627.31 12260.9  11676.65  8367.09  5724.74     0.01]
P08 interp 1 rank 126 [38461.75 37509.99 36755.   35102.82 34824.42 33040.61 32173.42 30684.83 27754.45  9995.4   9650.89  9486.89     0.02     0.01]
P09 interp 0 rank 127 [23990.62 23523.36 23366.96 23177.08 22998.   22436.09 22122.95 21793.37 20977.92  8375.61  8221.13  8159.37  8017.88     0.01]
P10 interp 0 rank 127 [19733.03 19062.75 17567.29 16311.14 14974.8  12122.94 10555.61  9666.71  9427.71  9259.05  9185.75  9030.75  8852.86     0.01]
P11 interp 1 rank 126 [22109.35 21523.27 20776.54 20052.   19642.45 18871.52 18392.87 17805.83 16158.77 15256.79  9810.08  8956.51     0.02     0.01]
P12 interp 0 rank 127 [24580.3  23973.26 23365.72 22697.37 22308.91 22025.38 21239.36 20043.95 19200.82 12127.04 10962.21 10599.94 10357.15     0.02]
S09 interp 0 rank 127 [25074.33 24702.19 24260.78 23544.81 22632.22 21709.02 20446.42 10335.06  9646.83  9391.01  9322.46  9274.18  9117.52     0.01]
S10 interp 0 rank 127 [11435.21 11349.7  11263.18 11144.25 11023.18
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
export E=$TMPDIR/env/bin/python OPENBLAS_NUM_THREADS=1
cat > $TMPDIR/a.py <<'E'
import sys; sys.path.insert(0,'entries/volfart-2020')
import numpy as np, pickle, os
d=pickle.load(open(os.environ['TMPDIR']+'/d.pkl','rb'))
for k,(x,h) in d.items():
    if k[1]=='FaceName':
        s=np.linalg.svd(x.astype(float)[:, ::4],compute_uv=False)
        print(k[0],'interp',len(h['interpolated']),'missing dims (132) beyond reference+interp', 132-int((s>1e-7*s[0]).sum())-1-len(h['interpolated']), (s[-8:]/s[0]*1e6).round(3))
E
cat > $TMPDIR/b.py <<'E'
import sys; sys.path.insert(0,'entries/volfart-2020')
import facename as fn, numpy as np, os, pickle
from itertools import product
from scipy import stats
np.set_printoptions(precision=2,suppress=True,linewidth=200)
q=np.load(os.environ['TMPDIR']+'/amp.npz'); A1,A2=q['A1'],q['A2']
d=pickle.load(open(os.environ['TMPDIR']+'/d.pkl','rb'))
def hz(a,r): return fn.harmonic_z(a,34,6,r)
B1=np.stack([fn.amplitude(d[k][0].astype(float)) for k in d if k[0][0]=='P']) # all 132
Pp=[k[0] for k in d if k[0][0]=='S' and k[1]=='FaceName']
B2=np.stack([np.stack([fn.amplitude(d[(p,c)][0].astype(float)) for c in fn.CONDITIONS]) for p in Pp])
sets={'E1':(A1,B1)}; 
for i,c in enumerate(fn.CONDITIONS): sets[c]=(A2[:,i],B2[:,i])
sets['all2']=(A2.mean(1),B2.mean(1))
for n,(a,b) in sets.items():
    for r in ['Za','Zb']:
        print(n,r,'grand128',hz(a.mean((0,1)),r),'| 132',hz(b.mean((0,1)),r),'| per channel mean',hz(a.mean(0),r).mean(1),'| per participant mean',hz(a.mean(1),r).mean(1),'| part x chan',hz(a,r).mean((1,2)))
lab=d[('P01','FaceName')][1]['labels'][:128]; ix=lambda l:[lab.index(c) for c in l]
def test(v1,v2):
    F,p=stats.f_oneway(*[v1[ix(e)] for e in fn.ROI1.values()])
    pp=[stats.f_oneway(v[ix(fn.ROI2['LOT'])],v[ix(fn.ROI2['ROT'])]).pvalue for v in v2]
    return f'F={F:.3f} p={p:.3f} | {np.round(pp,3)}'
for bins,av in product(['Za','Zb'],['part','grand']):
    def f(amp):
        a=amp.mean(0) if av=='grand' else amp
        s=np.mean([fn.noise_sd(a,h*34,bins) for h in range(1,7)],0)
        return s if av=='grand' else s.mean(0)
    print('mean of six per-harmonic SDs',bins,av,test(f(A1),[f(A2[:,i]) for i in range(3)]))
E
cat > $TMPDIR/c.py <<'E'
import sys; sys.path.insert(0,'entries/volfart-2020')
import facename as fn, numpy as np
z=fn.archive(); n=round(8*7/3.999*2048); h=fn.seeg_header(z,"P6","FaceName"); L=h["labels"]
for c in fn.CONDITIONS:
    x=fn.load_seeg(z,"P6",c)[1].mean(0)[:, :n]; a=np.abs(np.fft.rfft(x,axis=-1))/n
    s=sum(a[:,8*k-15+(0):8*k+16] if 8*k>=15 else np.c_[np.full((len(a),15-8*k),np.nan),a[:, :8*k+16]] for k in range(1,7))
    # single-harmonic, near bins only
    s2=sum(a[:,8*k-7:8*k+8] for k in range(1,7)); 
    nb=np.r_[1:6,9:14]; zz=(s2[:,7]-s2[:,nb].mean(1))/s2[:,nb].std(axis=1,ddof=1)
    # 22 bins from harmonics 2.. where full
    s3=sum(a[:,8*k-12:8*k+13] for k in range(2,7)); b=np.r_[0:11,14:25]; z3=(s3[:,12]-s3[:,b].mean(1))/s3[:,b].std(axis=1,ddof=1)
    print(c,n,{l:(round(float(zz[L.index(l)]),2),round(float(z3[L.index(l)]),2)) for l in ["TM'2","TM'3"]},(zz>3.1).sum(),(z3>3.1).sum())
E
cat > $TMPDIR/m.py <<'E'
import sys; sys.path.insert(0,'entries/volfart-2020')
import facename as fn, numpy as np, pickle, os
np.set_printoptions(precision=2,suppress=True,linewidth=200)
d=pickle.load(open(os.environ['TMPDIR']+'/d.pkl','rb')); fs=256
lab=d[('P01','FaceName')][1]['labels'][:128]
def clean(x):
    f=np.fft.rfft(x[:128],axis=-1); f[:, ::34]=0
    fr=np.arange(f.shape[1])*fs/x.shape[1]; f[:,(fr<0.5)|(fr>12)]=0
    return np.fft.irfft(f,x.shape[1],axis=-1)
def ev(x,ts,w=(-0.2,1.0)):
    out=[]
    for t in ts:
        a=int(round((t-2+w[0])*fs)); b=a+int((w[1]-w[0])*fs)
        if a>=0 and b<=x.shape[1]: out.append(x[:,a:b])
    return np.array(out)
C={k:clean(v[0]) for k,v in d.items()}
# Experiment 1 template: responses at code 8 of every sequence
def erp(k,seqs,code): return ev(C[k],np.concatenate([t[c==code] for c,t in seqs]))
T=[]
for k in d:
    if k[0][0]=='P':
        s,_=fn.sequences(d[k][1]); T.append(erp(k,s,8).mean(0))
T=np.array(T); g=T.mean(0); g=g-g[:, :51].mean(1,keepdims=True)
i=np.unravel_index(np.abs(g).argmax(),g.shape); print('E1 colour-change ERP peak',lab[i[0]],i[1]/fs-.2,g[i], 'E1 GFP',g.std(0)[::16])
g/=np.linalg.norm(g)
# leave-one-out check in E1, then score each sequence x condition in E2
P=[k[0] for k in d if k[0][0]=='S' and k[1]=='FaceName']; S=np.zeros((20,12,3))
rng=np.random.default_rng(0)
for a,p in enumerate(P):
    s,_=fn.sequences(d[p,'FaceName'][1])
    for j,(c,t) in enumerate(s):
        for q,co in enumerate(fn.CONDITIONS):
            e=ev(C[p,co],t[c==8]); S[a,j,q]=(e*g).sum((1,2)).mean()
print('mean score, sequence position x condition (FN,FO,NO)'); print(S.mean(0)); print('t over participants'); print(S.mean(0)/(S.std(0,ddof=1)/20**.5))
print('winner per participant:'); 
for a,p in enumerate(P): print(p,S[a].argmax(1))
E
(for s in a b c m; do $E $TMPDIR/$s.py > $TMPDIR/$s.out 2>&1 & done; wait); for s in a b c m; do echo "== $s"; cat $TMPDIR/$s.out; done; date -u
```

```
== a
P01 interp 4 missing dims (132) beyond reference+interp 0 [7.253907e+03 7.138898e+03 6.177806e+03 1.500000e-02 7.000000e-03
 7.000000e-03 6.000000e-03 5.000000e-03]
P02 interp 2 missing dims (132) beyond reference+interp 0 [8.189404e+03 7.996252e+03 7.943363e+03 7.684016e+03 4.672827e+03
 1.700000e-02 1.000000e-02 9.000000e-03]
P03 interp 0 missing dims (132) beyond reference+interp 0 [7.593253e+03 7.498591e+03 7.459719e+03 7.406944e+03 7.369748e+03
 7.314794e+03 7.073039e+03 1.400000e-02]
P04 interp 3 missing dims (132) beyond reference+interp 0 [7.778071e+03 7.760450e+03 7.572656e+03 7.544854e+03 1.700000e-02
 9.000000e-03 9.000000e-03 8.000000e-03]
P05 interp 4 missing dims (132) beyond reference+interp 0 [9.527769e+03 9.403948e+03 9.367472e+03 1.500000e-02 1.300000e-02
 1.300000e-02 1.100000e-02 8.000000e-03]
P06 interp 1 missing dims (132) beyond reference+interp 0 [9.222450e+03 9.158238e+03 9.145754e+03 8.971079e+03 8.877519e+03
 8.683647e+03 1.700000e-02 9.000000e-03]
P07 interp 0 missing dims (132) beyond reference+interp 0 [1.0812235e+04 1.0703733e+04 1.0417692e+04 1.0114084e+04 9.5413130e+03
 6.9089260e+03 4.7567140e+03 8.0000000e-03]
P08 interp 1 missing dims (132) beyond reference+interp 0 [2.8077147e+04 2.6784264e+04 2.4372605e+04 8.6689940e+03 8.3929310e+03
 8.2168730e+03 1.9000000e-02 1.2000000e-02]
P09 interp 0 missing dims (132) beyond reference+interp 0 [2.0363412e+04 2.0306979e+04 1.9518821e+04 7.9246830e+03 7.7376850e+03
 7.6256140e+03 7.5815420e+03 1.3000000e-02]
P10 interp 0 missing dims (132) beyond reference+interp 0 [9.067601e+03 8.259970e+03 8.108852e+03 7.889989e+03 7.841917e+03
[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import re
s=open('attempts/adams-2017-01.yaml').read(); i=s.index('verifications:'); print(s[i:i+3500])
E
grep -n "verifications" -A60 $(ls schemas/*attempt* schema/*attempt* 2>/dev/null | head -1) | head -110
grep -n "def handover" -A45 tools/entry.py
cat > $TMPDIR/n.py <<'E'
import sys; sys.path.insert(0,'entries/volfart-2020')
import facename as fn, scipy.io, io, re
z=fn.archive(); out=[]
for n in z.namelist():
    if n.endswith('.lw5'):
        h=scipy.io.loadmat(io.BytesIO(z.read(n)),struct_as_record=False,squeeze_me=True)["header"]
        out.append(bool(re.search(r'[SP]\d\d?_[A-Z]{2}_|_[A-Z]{2}[_.]',str(h.name))))
print('headers whose name has a two-letter token after the subject code', sum(out), 'of', len(out))
E
$TMPDIR/env/bin/python $TMPDIR/n.py; tail -5 attempts/volfart-2020-01.yaml
```

```
verifications:
- date: '2026-12-03'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed, the
    helper module tappy.py and the claims file, with the paper's full text. The verifier re-ran parts of
    the analysis (evaluate and welch_anova on pure-noise features, a hand-written Welch ANOVA, synthetic
    separable data) and checked the nqmitcsxpd file list. It had no attempt record. Its report is
    transcripts/adams-2017/verifier-1-report.md.
  results:
  - claim: table3-all-participants
    agrees: true
    outcome: reproduced
    reason: Cell 16 gives 217 participants, 162 PD, 55 non-PD; Mild 64, Medium 70, Severe 24. All are
      within tolerance (Mild 64 against 68 +/- 6.8).
    response: No change.
  - claim: table3-analysis-subset
    agrees: true
    outcome: reproduced
    reason: Cell 18 gives 53 / 20 / 33, 26 M / 27 F, tremors 10, sidedness 7/8/5. This holds under O6 a
[... 143 more lines not kept]
```

**Agent**

The headers of 63 of 93 files have what look like initials after the subject code. I won't put that in the public record, but I'll mention it in my report. Now the edits to the helper and notebook.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json,re
p='entries/volfart-2020/facename.py'; s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R('''        "latency": np.array([float(e.latency) for e in events]),
    }
''','''        "latency": np.array([float(e.latency) for e in events]),
        "epoch": np.array([int(e.epoch) for e in events], int),
    }


def _flat(value, path=""):
    if hasattr(value, "_fieldnames"):
        return {k: v for f in value._fieldnames for k, v in _flat(getattr(value, f), f"{path}.{f}").items()}
    if isinstance(value, np.ndarray) and value.dtype == object:
        return {k: v for i, e in enumerate(value) for k, v in _flat(e, f"{path}[{i}]").items()}
    return {path: value.tolist() if isinstance(value, np.ndarray) else value}


def header_values(z, folder, condition):
    """Every value stored in a scalp header, by its path: all fields, all history settings, all events. For
    comparing headers; the text fields hold paths on the authors' computers, so they are not printed."""
    name = members(z, f"{TOP}{folder}/{condition}/", ".lw5")[0]
    return _flat(scipy.io.loadmat(io.BytesIO(z.read(name)), struct_as_record=False, squeeze_me=True)["header"])
''')
R('"""The Letswave header, without its `name` field (a path on the authors\' computer, not used here)."""',
  '"""The parts of the Letswave header the analysis uses. header_values() gives all of it."""')
R('''    h.update(amp=amplitude(scalp),''','''    s = np.linalg.svd(x[:, ::4], compute_uv=False)
    h.update(rank=int((s > 1e-6 * s[0]).sum()), amp_eog=amplitude(x[128:]), amp=amplitude(scalp),''')
open(p,'w').write(s)

p='entries/volfart-2020/reproduce_volfart_2020.ipynb'; nb=json.load(open(p)); C=nb['cells']
src=lambda i:''.join(C[i]['source'])
def put(i,t): C[i]['source']=t.splitlines(True)
def rep(i,a,b):
    t=src(i); assert t.count(a)==1,(i,t.count(a),a); put(i,t.replace(a,b))
def new(kind,t,tags=None,like=None):
    c={'cell_type':kind,'metadata':{'tags':tags} if tags else {},'source':t.splitlines(True)}
    if kind=='code': c.update(outputs=[],execution_count=None)
    return c
# ICA
put(5,src(5)+'''
extra = {h["key"]: 131 - len(h["interpolated"]) - h["rank"] for h in files1 + files2["FaceName"]}
print("Independent channels missing from the 132 beyond the reference and the interpolated ones:", Counter(extra.values()))''')
# event condition
put(8,'''same = sum(len({str(flat(files2[c][i])) for c in fn.CONDITIONS}) == 1 for i in range(len(P2)))
print("Experiment 2a participants whose three condition files hold the same event list:", same, "of", len(P2))
print("Distinct sequences in each list:", Counter(len(fn.sequences(h)[0]) for h in files2["FaceName"]), "(4 per condition x 3 conditions)")
print("Values of the events' epoch field over all files:", sorted({int(e) for c in fn.CONDITIONS for h in files2[c] for e in h["epoch"]}))
differ, fields = Counter(), 0
for folder in fn.scalp_folders(z, "Experiment_2_Scalp-EEG"):
    a, b, c = [fn.header_values(z, folder, k) for k in fn.CONDITIONS]
    fields += len(a)
    differ.update([re.sub(r"\\d+", "#", k) for k in a.keys() | b.keys() | c.keys() if not str(a.get(k)) == str(b.get(k)) == str(c.get(k))])
print("Values compared over the whole headers (name, all history settings, all events):", fields, "; that differ between a participant's three conditions:", dict(differ))
print("The 12 sequences in stored order (colour changes, key presses, seconds of the first colour change):")
for h in files2["FaceName"][:3]:
    print("  ", h["key"], [(int((q == 8).sum()), int((q == 9).sum()), round(float(t[q == 8][0]), 1)) for q, t in fn.sequences(h)[0]])''')
put(9,'''In Experiment 2a the headers of a participant's three condition files are the same in every value, including the file
name field, the settings of every processing step and the events. The `epoch` field is 1 throughout. The condition is
given only by the folder and the file name. Each file carries the events of all 12 sequences in one stored order, with no
mark of which sequence belongs to which condition, and the dataset does not give the order of conditions. Behaviour cannot be split by condition.

### SEEG files
''')
rep(7,"The event codes have no description","Every header lists an ICA step, where the README names nine participants. The signals do not tell for whom components\nwere removed, as none lacks more independent channels than the reference and the interpolated channels explain.\n\nThe event codes have no description")
C[18+0]  # lowpass
low=new('markdown','''The coordinates of TB'4 of P1 and TM'1 of P2 are exchanged between the paper and the files, and the data do not settle
which is right. No claim that could be tested uses them. The deposited SEEG is low-pass filtered at 30 Hz, where the paper
says that no further preprocessing was applied. The harmonics of the SEEG analysis lie below 30 Hz (3.43 Hz for the
identity change, 24 Hz for the base rate), so the filter does not bear on them.''')
# scale evidence
rep(27,"The paper does not state the scale.","The paper does not state the scale.")
# noise
rep(47-0,"nothing to correct","nothing to correct")
put(49,'''**Result: partially reproduced, resting on how the noise is measured.** The readings disagree. Around 0.571 Hz alone all four readings
find no difference in Face Name (p = 0.19 to 0.35) and a difference in Face Only (p = 0.006 to 0.043) and Name Only (p = 0.009 to 0.043). In the
chunk summed over six harmonics three of four find no difference in any condition (smallest p = 0.063) and the fourth finds one in Name Only (p = 0.046).
So Face Name shows no difference in all eight readings, and the other two conditions in only some.

The assumption is the noise around 0.571 Hz alone. The paper defines the noise by "the bins surrounding the identity-oddball frequency" (Results,
Experiment 1) and the S1 Fig legend says "around the identity-oddball frequency". It is also the reading that comes nearest to the F printed for Experiment 1 (0.912 against 0.935). It
gives the same outcome with both sets of bins and both orders of averaging. The other reading has support too, as the paper offers the noise check for the summed response, and under it the claim
would be reproduced in three of four versions. The criterion does not define a partial outcome; it is used here because the absence holds in one condition of three.
No reading gives the printed range (0.30 to 0.98). The baseline-corrected variant finds no difference, but it is not a reading of the claims file and does not decide.
''' + src(49).split("printed range (0.30 to 0.98).")[1])
# seeg
rep(58,"The SEEG procedure is run below on P3 and P7, and on P6 as deposited, to show what can be seen.","The SEEG procedure is run below on P3 and P7. P6 is treated apart, at its own sampling rate.")
rep(59,'for p in ["P3", "P7", "P6"]:','for p in ["P3", "P7"]:')
rep(59,'''{"P3": "F'", "P6": "TM'"}''','''{"P3": "F'"}''')
put(60,'''# P6 over 8 whole identity cycles at its true sampling rate (2,048 Hz): harmonic h of 0.571 Hz is bin 8 h, of 4 Hz bin 56 h.
# Neighbouring identity harmonics are 8 bins apart, so the paper's 22 bins (2 to 12 on each side) include them, and harmonic 1 has too few
# bins below it. Two substitutes are shown, neither the paper's measure: (i) harmonics 2 to 6 with the 22 bins, neighbours included;
# (ii) harmonics 1 to 6 with the 10 bins that lie 2 to 6 away.
labels = fn.seeg_header(z, "P6", "FaceName")["labels"]
n = round(8 * 7 / 3.999 * 2048)
for c in fn.CONDITIONS:
    x = fn.load_seeg(z, "P6", c)[1].mean(0)[:, :n]
    a = np.abs(np.fft.rfft(x, axis=-1)) / n
    b = fn.zscore(fn.chunk_sum(a, 56, 6), reading="Zb")
    print(c, f"{n} samples, {n / 2048:.2f} s; base-rate Z > 3.1 on {int((b > 3.1).sum())} contacts; largest:", [(labels[i], round(float(b[i]), 1)) for i in np.argsort(-b)[:4]])
    one = fn.zscore(sum(a[:, 8 * h - 12: 8 * h + 13] for h in range(2, 7)), 12, "Zb")
    s = sum(a[:, 8 * h - 6: 8 * h + 7] for h in range(1, 7))
    near = fn.around(s, 6, 2, 6)
    two = (s[:, 6] - near.mean(-1)) / near.std(axis=-1, ddof=1)
    print("    identity change:", {k: f"(i) {one[labels.index(k)]:.2f}, (ii) {two[labels.index(k)]:.2f}" for k in ["TM'2", "TM'3"]})''')
rep(61,'''Five of the seven ATL contacts are in P1, P2 and P5, whose files are empty. The other
  two, TM'2 and TM'3 of P6, do not respond in the deposited files (Face Name Z = 1.19 and -0.55), which hold a quarter of each sequence and an uneven number of cycles, so this says nothing about the paper's result. In
  P3''','''Five of the seven ATL contacts are in P1, P2 and P5, whose files are empty. The other
  two, TM'2 and TM'3 of P6, cannot be tested. The deposited 14.9 s hold 8 whole identity cycles, so the harmonics are 8 bins apart and the paper's 22 surrounding bins run into the neighbouring harmonics. In
  P3''')
rep(62,"| exp2-roi-noise-equal | reproduced (assumption: noise measure) |","| exp2-roi-noise-equal | partially reproduced (assumption: noise measure) |")
rep(62,"**What was found about the dataset.**","""The averages over the whole scalp give Z-scores that differ from the paper's printed levels, and no variant tried recovers them, while the values for the ROIs and for
individual participants match closely. The paper's whole-scalp spectrum was probably computed in a way it does not describe. The four claims with amplitudes in
microvolts rest on the doubled scale, which all 12 printed means fit. Mauchly's test at 0.05 decides when the Greenhouse-Geisser correction is used, a standard choice; every
repeated-measures ANOVA prints both p-values, and none crosses 0.05 between them.

**What was found about the dataset.**""")
var=new('code','''# Variants of the whole-scalp Z-scores, none of them the criterion's: other channels, and other orders of averaging.
def scalp_variants(amp, eog):
    return {"128 channels (criterion)": lambda r: fn.harmonic_z(amp.mean((0, 1)), fn.CYCLE, 6, r),
            "132 channels, with the EOG": lambda r: fn.harmonic_z(np.concatenate([amp, eog], 1).mean((0, 1)), fn.CYCLE, 6, r),
            "Z per channel, then averaged": lambda r: fn.harmonic_z(amp.mean(0), fn.CYCLE, 6, r).mean(1),
            "Z per participant, then averaged": lambda r: fn.harmonic_z(amp.mean(1), fn.CYCLE, 6, r).mean(1)}

EOG1 = np.stack([h["amp_eog"] for h in files1])
EOG2 = np.stack([np.stack([h["amp_eog"] for h in files2[c]]) for c in fn.CONDITIONS], 1)
SETS = {"Experiment 1": (AMP1, EOG1, "ns ns <.01 <.05 <.001 <.001"), "Experiment 2a, all conditions": (AMP2.mean(1), EOG2.mean(1), "not given, then <.001 x 5"),
        "Face Name": (AMP2[:, 0], EOG2[:, 0], "ns <.05 <.001 <.001 <.001 <.01"), "Face Only": (AMP2[:, 1], EOG2[:, 1], "ns ns ns ns <.01 <.05"),
        "Name Only": (AMP2[:, 2], EOG2[:, 2], "ns x 6")}
for title, (a, e, printed) in SETS.items():
    print(f"--- {title}; printed p at harmonics 1 to 6: {printed}")
    for name, f in scalp_variants(a, e).items():
        print(f"    {name:34s} Za {f('Za').round(2)}  Zb {f('Zb').round(2)}")''',['whole-scalp-variants'])
varmd=new('markdown','''**The whole-scalp Z-scores against the printed levels.** PLACEHOLDER''')
C[42:42]=[]  # keep
i41=41
md=src(41); head,tail=md.split("### exp2-scalp-face-name-larger and exp2-scalp-controls-equal")
put(41,head.rstrip()+"\n")
C[42:42]=[new('markdown',"The verifier of round 1 asked how these Z-scores change with the channels and the order of averaging.\n") if False else var,varmd,new('markdown',"### exp2-scalp-face-name-larger and exp2-scalp-controls-equal"+tail)]
C.insert(19,low)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
cp -r entries/volfart-2020 $TMPDIR/bak; python3 $TMPDIR/edit.py && git diff --stat; python3 -c "
import json;nb=json.load(open('entries/volfart-2020/reproduce_volfart_2020.ipynb'));print(all('id' in c for c in nb['cells']),nb['nbformat_minor'],[c.get('id') for c in nb['cells']][:3])"
```

```
entries/volfart-2020/facename.py                  |  21 +++-
 entries/volfart-2020/reproduce_volfart_2020.ipynb | 128 ++++++++++++++++++----
 2 files changed, 125 insertions(+), 24 deletions(-)
False 5 ['c000', 'c001', 'c002']
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
p='entries/volfart-2020/reproduce_volfart_2020.ipynb';nb=json.load(open(p))
n=0
for c in nb['cells']:
    if 'id' not in c: c['id']=f'r1-{n}'; n+=1
nb['cells']=[{k:c[k] for k in ('cell_type','execution_count','id','metadata','outputs','source') if k in c} for c in nb['cells']]
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
git diff --stat; time python tools/entry.py run entries/volfart-2020 2>&1 | tail -15
cat > $TMPDIR/dump.py <<'E'
import json
nb=json.load(open('executed/volfart-2020/reproduce_volfart_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags')}\n"+(''.join(c['source']) if c['cell_type']=='markdown' else ''))
    for o in c.get('outputs',[]): print(''.join(o.get('text',o.get('traceback',[]))),end='')
E
cp $TMPDIR/nb.txt $TMPDIR/nb_old.txt; python3 $TMPDIR/dump.py > $TMPDIR/new.txt
for t in finding-ica finding-event-condition whole-scalp-variants seeg-p6-cycles; do grep -n -A32 "code \['$t" $TMPDIR/new.txt | cut -c1-900; done
```

```
entries/volfart-2020/facename.py                  |  21 +++-
 entries/volfart-2020/reproduce_volfart_2020.ipynb | 132 ++++++++++++++++++----
 2 files changed, 129 insertions(+), 24 deletions(-)
Installed kernelspec registry-volfart-2020 in executed/volfart-2020/.venv/share/jupyter/kernels/registry-volfart-2020
pass  reproduce_volfart_2020.ipynb  (57 s)

real	0m58.718s
user	2m31.822s
sys	0m4.163s
88:##### 5 code ['finding-ica-history']
89-
90-Files whose header lists an ICA step: 32 of 32
91-7. Filtered with an ICA to correct for eye movements (3 subjects (P01, P02, P12) in Experiment 1, 6 subjects (S10, S15, S16, S26, S29, S20) in Experiment 2)
92-Independent channels missing from the 132 beyond the reference and the interpolated ones: Counter({0: 32})
93-
94-##### 6 code ['finding-event-codes']
95-
96-Header P01 : events 16256 ; sequences in the list 64 ; distinct 8
97-Codes in all scalp files: {4: 167143, 5: 27732, 8: 6065, 9: 6156, 12: 73, 13: 32, 20: 53}
98-Words 'code', 'event' or 'trigger' in the README: []
[... 121 more lines not kept]
```

**Agent**

The outputs answer the verifier's questions. I'll compare the headers in parallel to cut the runtime, fill in the placeholder text, then update the record and README.

**Agent calls Bash**

```bash
cat > $TMPDIR/e2.py <<'E'
import json
p='entries/volfart-2020/facename.py'; s=open(p).read()
i=s.index('def header_values('); j=s.index('def amplitude(')
s=s[:i]+'''def header_differences(folder):
    """Compare every value of a participant's three condition headers: all fields, all history settings, all events.
    Returns the number of values and the paths of those that differ. Only paths within the header are returned, as
    the text fields hold paths on the authors' computers."""
    with archive() as z:
        a, b, c = [_flat(scipy.io.loadmat(io.BytesIO(z.read(members(z, f"{TOP}{folder}/{k}/", ".lw5")[0])),
                                          struct_as_record=False, squeeze_me=True)["header"]) for k in CONDITIONS]
    keys = a.keys() | b.keys() | c.keys()
    return len(keys), [k for k in keys if not str(a.get(k)) == str(b.get(k)) == str(c.get(k))]


def compare_headers(folders, workers=4):
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(header_differences, folders))


'''+s[j:]
s=s.replace("header_values() gives all of it","header_differences() reads all of it")
open(p,'w').write(s)
p='entries/volfart-2020/reproduce_volfart_2020.ipynb'; nb=json.load(open(p))
by=lambda t:next(c for c in nb['cells'] if t in ''.join(c['source']))
def rep(c,a,b):
    t=''.join(c['source']); assert t.count(a)==1,a; c['source']=t.replace(a,b).splitlines(True)
c=by('differ, fields = Counter(), 0'); t=''.join(c['source']); i=t.index('differ, fields'); j=t.index('print("The 12 sequences')
c['source']=(t[:i]+'''compared = fn.compare_headers(fn.scalp_folders(z, "Experiment_2_Scalp-EEG"))
print("Values compared over the whole headers (name, all history settings, all events):", sum(n for n, _ in compared),
      "per condition; that differ between a participant's three conditions:", sum(len(d) for _, d in compared))
'''+t[j:]).splitlines(True)
c=by('PLACEHOLDER'); c['source']='''**The whole-scalp Z-scores against the printed levels.** Most are higher than the paper's printed levels imply. In Experiment 1 the fourth harmonic has
Z of 4.45 to 4.52 where the paper prints p < 0.05 (1.65 to 2.33 or so), and the first two pass 1.65 where the paper lists neither. The second harmonic over
all conditions of Experiment 2a is lower (1.93 and 1.74, printed p < 0.001). Adding the four EOG channels changes little. Z-scores taken per channel or per participant and then
averaged are lower. Taken per channel they leave no significant harmonic in Name Only and one, the fifth, in Face Only, closer to the paper's none and two, but in Experiment 1
harmonics 1 and 2 still pass 1.65, and over all conditions of Experiment 2a harmonic 2 falls to 1.55 and 1.43. No variant gives all the printed levels, so how the paper's whole-scalp spectrum was computed stays open.
These variants are not the criterion's and decide no outcome.
'''.splitlines(True)
c=by('**What was found about the dataset.**')
rep(c,"The paper's whole-scalp spectrum was probably computed in a way it does not describe.","The paper's whole-scalp spectrum may have been computed in a way it does not describe.")
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')

p='entries/volfart-2020/README.md'; s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
R("base rate (18) | Reproduced (5 rest on an assumption) |","base rate (17) | Reproduced (4 rest on an assumption) |\n| Experiment 2a, noise level of the left and right ROIs | Partially reproduced (rests on an assumption) |")
R("It takes under a minute.","It takes about a minute.")
R("duplicated recordings;","duplicated recordings; the headers of the three conditions against each other;")
open(p,'w').write(s)
E
python3 $TMPDIR/e2.py; grep -n "Experiment 1, scalp and ROI" entries/volfart-2020/README.md
time python tools/entry.py run entries/volfart-2020 2>&1 | tail -3; python3 $TMPDIR/dump.py > $TMPDIR/new2.txt; diff $TMPDIR/new.txt $TMPDIR/new2.txt
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
s=open('attempts/volfart-2020-01.yaml').read(); d=yaml.safe_load(s)
for w in (100,104,105,106,108,110):
    o=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w); print(w,o==s)
E
sed -n '/"verifications"/,/^    }/p' schemas/*attempt*.json | sed -n 60,140p; git show --stat HEAD | head -5; grep -A8 "^verifications" attempts/a*-01.yaml | grep -A3 "by:" | head
```

```
9:| Experiment 1, scalp and ROI responses, topography, noise, individual significance, base rate (9) | Reproduced (3 rest on an assumption) |
Installed kernelspec registry-volfart-2020 in executed/volfart-2020/.venv/share/jupyter/kernels/registry-volfart-2020
pass  reproduce_volfart_2020.ipynb  (52 s)

real	0m53.377s
user	2m36.634s
sys	0m4.148s
117c117
< Values compared over the whole headers (name, all history settings, all events): 761903 ; that differ between a participant's three conditions: {}
---
> Values compared over the whole headers (name, all history settings, all events): 761903 per condition; that differ between a participant's three conditions: 0
520c520,526
< **The whole-scalp Z-scores against the printed levels.** PLACEHOLDER
---
> **The whole-scalp Z-scores against the printed levels.** Most are higher than the paper's printed levels imply. In Experiment 1 the fourth harmonic has
> Z of 4.45 to 4.52 where the paper prints p < 0.05 (1.65 to 2.33 or so), and the first two pass 1.65 where the paper lists neither. The second harmonic over
> all conditions of Experiment 2a is lower (1.93 and 1.74, printed p < 0.001). Adding the four EOG channels changes little. Z-scores taken per channel or per participant and then
> averaged are lower. Taken per channel they leave no significant harmonic in Name Only and one, the fifth, in Face Only, closer to the paper's none and two, but in Experiment 1
> harmonics 1 and 2 still pass 1.65, and over all conditions of Experiment 2a harmonic 2 falls to 1.55 and 1.43. No variant gives all the printed levels, so how the paper's whole-scalp spectrum was computed stays open.
> These variants are not the criterion's and decide no outcome.
[... 5 more lines not kept]
```

```
100 True
104 False
105 False
106 False
108 False
110 False
              }
            }
          },
          "reviewed": {
            "description": "What was reviewed, e.g. a commit, when the attempt changed afterwards.",
            "type": "string"
          },
          "findings": {
            "description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).",
            "type": "array",
            "items": {
              "type": "object",
              "additionalProperties": false,
              "required": [
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,re
p='attempts/volfart-2020-01.yaml'; d=yaml.safe_load(open(p))
O={o['claim']:o for o in d['outcomes']}
def rep(o,k,a,b):
    assert o[k].count(a)==1,(a,o[k]); o[k]=o[k].replace(a,b)
var=(" Whole-scalp Z-scores with the four EOG channels added, or taken per channel or per participant and then averaged, do not give all the printed levels either")
O['exp1-scalp-harmonics']['notes']+=var+"."
O['exp2-harmonic-range']['notes']+=var+" (second harmonic 0.98 to 1.94)."
O['exp2-scalp-harmonics-by-condition']['notes']+=(" Z-scores taken per channel and then averaged, which the criterion does not ask for, leave one significant harmonic in Face Only (the fifth) and none in Name Only.")
n=O['exp2-roi-noise-equal']; n['outcome']='partially_reproduced'
n['notes']=("The readings disagree. Around 0.571 Hz alone, the reading adopted, all four versions find no difference in Face Name (p = 0.190 to 0.346) and a difference in Face Only (0.006 to 0.043) and Name Only (0.009 to 0.043). "
"The absence holds in one condition of three, which is recorded as partial although the criterion defines no partial outcome. In the chunk summed over six harmonics, three of four versions find no difference in any condition (smallest p = 0.063) and the fourth finds one in Name Only (0.046), so under that reading the claim would be reproduced in three versions. "
"Face Name shows no difference in all eight. None gives the printed range of 0.30 to 0.98. Question for the authors, was the noise taken on the summed harmonics or around 0.571 Hz, in the grand average or per participant, and with which test?")
n['deviations'][0]=("Assumption: the noise is the SD of the bins around 0.571 Hz alone. The paper defines it by \"the bins surrounding the identity-oddball frequency, i.e., 22 bins\" (Results, Experiment 1), and the S1 Fig legend says \"around the identity-oddball frequency\". In Experiment 1 this reading comes nearest to the printed F (0.912 against 0.935). "
"The summed chunk has support too, as the paper offers the noise check for the summed response. Both sets of bins and both orders of averaging were run and give the same outcome under the reading adopted.")
rep(O['exp2-task-equal'],'notes',"so accuracy and response time cannot be split by condition.","so accuracy and response time cannot be split by condition. The three headers are the same in every value, including the name field, all history settings and the events' epoch field (1 throughout).")
a=O['seeg-atl-responsive-contacts']
i=a['notes'].index("In the P6 files TM'2"); j=a['notes'].index("The paper reports no ATL response")
a['notes']=a['notes'][:i]+"In P6 the 14.9 s hold 8 whole identity cycles, so harmonics are 8 bins apart and the paper's 22 surrounding bins run into the neighbouring harmonics. "+a['notes'][j:]
O['seeg-ptl-responsive-contacts']['notes']+=" Read literally, the partial criterion would be met by this one contact."
F=d['findings']
def ff(t): return next(f for f in F if t in f['statement'])
f=ff('no mark of the condition of each. Behaviour'); rep(f,'statement',"Behaviour cannot be split by condition.","The three headers are the same in every value, so only the folder and file names give the condition. Behaviour cannot be split by condition.")
f=ff('list an ICA step'); f['statement']+=" The signals do not show it either, as none has fewer independent channels than the reference and the interpolated channels explain."
f=ff('Over which electrodes were the significant base'); f['statement']+=" Z-scores with the EOG channels added, or averaged after being taken per channel or per participant, do not give all the printed levels either."
# round 1
T=open('transcripts/volfart-2020/verifier-1-report.md').read()
rows=re.findall(r'^\| ([a-z0-9-]+) \| (reproduced|partially_reproduced|blocked)[^|]*\| (.*) \|$',T,re.M); assert len(rows)==39,len(rows)
scale="No change of outcome. The record marks the claim as resting on the doubled scale. The summary now says that all 12 printed means fit that scale."
zv="Added a cell with the Z-scores over all 132 channels, per channel and per participant, for both experiments, and a discussion of the difference from the printed levels. No variant gives all of them. "
resp={
'exp1-scalp-harmonics':zv+"Outcome unchanged.",
'exp1-roi-middle-lower':scale,'exp1-base-roi':scale,'exp2-scalp-face-name-larger':scale,'exp2-base-face-only-larger':scale,
'exp1-individual-significance':"No change. The readings differ, so the protocol asks for the best-supported one to be adopted as an assumption, and the record says so for bins 2 to 12.",
'exp2-harmonic-range':zv+"Outcome unchanged.",
'exp2-scalp-harmonics-by-condition':zv+"Outcome unchanged. It rests on bins 2 to 12, as the record says, and the notes give the outcome with bins 1 to 11.",
'exp2-roi-noise-equal':"Changed from reproduced to partially_reproduced. The first version rested on the summed chunk of the grand average with bins 2 to 12. The literal reading, bins around 0.571 Hz, has better support in the paper's wording and is now the assumption. It finds no difference in Face Name and a difference in Face Only and Name Only in all four versions. The baseline-corrected variant is still shown, and the text now says that it does not decide.",
'exp2-face-only-right-lateralized':"No change. The readings differ, and the uncorrected single pair is recorded as an assumption, with the outcome of the other reading in the notes.",
'exp2-base-harmonics':"No change. The 128 channels are recorded as an assumption, with the outcome of the ROI electrodes in the notes.",
'exp1-task-and-recognition':"No change.",
'exp2-task-equal':"The cell printed fixed text on the event fields. It now compares every value of the three headers of each participant, including the name field, all history settings and the events, and finds none that differ. It also prints the epoch values (1 throughout) and the order of the 12 sequences. Still blocked.",
'seeg-atl-responsive-contacts':"Still blocked. Removed the P6 table and the statement that TM'2 and TM'3 do not respond, as those Z-scores were at the wrong frequencies. Added P6 at 2,048 Hz over 8 whole cycles, with two substitute baselines, because the paper's 22 bins overlap the neighbouring harmonics there. No statement on the paper's result is drawn from them.",
'seeg-atl-condition-profiles':"No change. The P6 values at the wrong frequencies were removed from the notebook.",
'seeg-ptl-responsive-contacts':"No change of outcome. The notes now say that the partial criterion, read literally, would be met by this one contact.",
}
extra={
'exp1-scalp-harmonics':" (Problem 4) Most whole-scalp Z-scores are higher than the paper's p levels imply. The notebook does not discuss this.",
'exp2-harmonic-range':" (Problem 4) Experiment 2a harmonic 2 is lower than printed. The paper's whole-scalp spectrum was probably computed differently.",
'exp2-scalp-harmonics-by-condition':" (Problem 3) The outcome changes between Za (not reproduced) and Zb (partial).",
'exp2-roi-noise-equal':" (Problem 2) The literal reading, bins around 0.571 Hz, fails in all four versions. None of the eight readings gives the printed p range of 0.30 to 0.98. The baseline-corrected variant finds no difference, but it is the author's own and is labelled as outside the claims file. It should not decide the outcome.",
'exp2-task-equal':" (Problem 6) Cell 8 prints \"code, latency, epoch\" as fixed text, but read_header keeps only code and latency. The block is reasonable but not fully demonstrated.",
'seeg-atl-responsive-contacts':" (Problem 1) The P6 Z-scores in cell 40 are at the wrong frequencies. The code uses bin 34h, which assumes 512 Hz, but P6 was sampled at 2,048 Hz. The values quoted for TM'2 and TM'3 do not test the identity response and should be removed or recomputed.",
}
first={'exp2-roi-noise-equal':'reproduced'}
order=[]
for c,o,r in rows:
    before=first.get(c,O[c]['outcome'])
    order.append({'claim':c,'agrees':before==o,'outcome':o,'reason':r+extra.get(c,''),'response':resp.get(c,'No change.')})
assert [x['claim'] for x in order if not x['agrees']]==['exp2-roi-noise-equal'] and {x['claim'] for x in order}==set(O)
d['verifications']=[{'date':'2026-12-26','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
'reviewed':"Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module facename.py and the claims file, with the paper's full text. The verifier tested the helper functions on synthetic inputs and checked the Dryad file list. It did not download the data and had no attempt record, so \"agrees\" compares its outcome with the one recorded then. It reports that cells 0 and 42 of the copy it read still held some of the author's statements on the blocked claims. Cell numbers are those of that copy. Its report is transcripts/volfart-2020/verifier-1-report.md.",
'results':order}]
yaml.safe_dump(d,open(p,'w'),sort_keys=False,allow_unicode=True,width=100)
print({k:sum(o['outcome']==k for o in d['outcomes']) for k in ('reproduced','partially_reproduced','blocked')})
E
cp attempts/volfart-2020-01.yaml $TMPDIR/rec_bak.yaml; python3 $TMPDIR/rec.py && python tools/entry.py all entries/volfart-2020 2>&1 | tail -8
python tools/entry.py handover entries/volfart-2020 | tail -1
git diff attempts | grep '^[-+]' | head -120; git diff | grep '^+' | grep -n "—\|–\|\brather\b"; git status --short
```

```
{'reproduced': 26, 'partially_reproduced': 4, 'blocked': 9}
0 error(s)
pass  reproduce_volfart_2020.ipynb  (52 s, reused)
reused the executed copies of 2026-12-26 05:18 UTC: nothing the run reads has changed since (hash caf391b43b3d). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/volfart-2020/handover
--- a/attempts/volfart-2020-01.yaml
+++ b/attempts/volfart-2020-01.yaml
-    and 2.27). Harmonics 3 and 4 are above the printed levels of p < 0.01 and p < 0.05.
+    and 2.27). Harmonics 3 and 4 are above the printed levels of p < 0.01 and p < 0.05. Whole-scalp Z-scores
+    with the four EOG channels added, or taken per channel or per participant and then averaged, do not
+    give all the printed levels either.
-    oddball harmonic has Z = 1.93 (Za) and 1.74 (Zb), above 1.65 but not at p < 0.001.
+    oddball harmonic has Z = 1.93 (Za) and 1.74 (Zb), above 1.65 but not at p < 0.001. Whole-scalp Z-scores
+    with the four EOG channels added, or taken per channel or per participant and then averaged, do not
+    give all the printed levels either (second harmonic 0.98 to 1.94).
-    to the bin of interest? Over which channels was the average taken?
+    to the bin of interest? Over which channels was the average taken? Z-scores taken per channel and
+    then averaged, which the criterion does not ask for, leave one significant harmonic in Face Only (the
+    fifth) and none in Name Only.
-  outcome: reproduced
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la scripts | head -3; python3 $TMPDIR/dump.py > $TMPDIR/new3.txt; grep -n -A22 "partially reproduced, resting on how the noise" $TMPDIR/new3.txt; grep -n "1.19\|PLACEHOLDER\|28,677" $TMPDIR/new3.txt | head; ls questions/volfart-2020.yaml; date -u
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 26 04:51 scripts
683:**Result: partially reproduced, resting on how the noise is measured.** The readings disagree. Around 0.571 Hz alone all four readings
684-find no difference in Face Name (p = 0.19 to 0.35) and a difference in Face Only (p = 0.006 to 0.043) and Name Only (p = 0.009 to 0.043). In the
685-chunk summed over six harmonics three of four find no difference in any condition (smallest p = 0.063) and the fourth finds one in Name Only (p = 0.046).
686-So Face Name shows no difference in all eight readings, and the other two conditions in only some.
687-
688-The assumption is the noise around 0.571 Hz alone. The paper defines the noise by "the bins surrounding the identity-oddball frequency" (Results,
689-Experiment 1) and the S1 Fig legend says "around the identity-oddball frequency". It is also the reading that comes nearest to the F printed for Experiment 1 (0.912 against 0.935). It
690-gives the same outcome with both sets of bins and both orders of averaging. The other reading has support too, as the paper offers the noise check for the summed response, and under it the claim
691-would be reproduced in three of four versions. The criterion does not define a partial outcome; it is used here because the absence holds in one condition of three.
692-No reading gives the printed range (0.30 to 0.98). The baseline-corrected variant finds no difference, but it is not a reading of the claims file and does not decide.
693-
694-
695-### Face Name against the sum of the controls
696-
697-> **exp2-sum-not-lateralized.** The sum of the Face Only and Name Only responses does not differ between the left and right ROIs, although its map appears right lateralized.
698-
699-> **exp2-subtraction-left-lateralized.** The map of the Face Name response minus the sum of the control responses is left lateralized.
700-
701-> **exp2-face-name-exceeds-sum.** The identity-oddball response in the Face Name condition is larger than the sum of th
[... 16 more lines not kept]
```

**Agent**

The round-1 revision of `volfart-2020-01` is finished, and one outcome changed: `exp2-roi-noise-equal`. The entry passes its checks with 0 errors and runs in about 52 seconds. Nothing is committed or pushed.

## Outcomes
The record now has 26 reproduced, 4 partially reproduced and 9 blocked, the same outcomes the verifier gave.

- **`exp2-roi-noise-equal` changed from reproduced to partially reproduced.** I had measured the noise on the summed harmonics. The paper's wording better supports measuring it around 0.571 Hz alone, so that is now the stated assumption.
- **Result under that reading:** there is no left-right difference in Face Name, but there is one in Face Only and Name Only, in all four versions. The criterion defines no partial outcome, and the record says so.

## Corrected
- **Patient P6:** the Z-scores were at the wrong frequencies. I removed them, along with the statement that TM'2 and TM'3 do not respond. Values at the true sampling rate are shown, but the paper's measure cannot be applied to such a short recording.
- **`exp2-task-equal`:** a cell printed fixed text about the event fields. It now compares every value in the three condition headers of each participant and finds no differences, so the claim stays blocked.

## Added
- **Whole-scalp Z-scores:** I added versions with the EOG channels included, and with Z-scores averaged per channel or per participant. None gives all the printed significance levels, so that difference stays unexplained.
- **Comments on three data points:** the ICA step listed in every header, the swapped coordinates and the 30 Hz filter.
- **The verifier's round-1 results** for all 39 claims, with my responses.

## Not done
- **Averaging by identity (detail A, reading b):** the dataset holds only one average per participant and condition.
- **Matching sequences to conditions:** outside the notebook, I tried to do this from the colour-change responses in the EEG. The signal was too weak to rely on, so it is not used.
- **Questions for a reader:** there are none, because the verifier found no misreading that changes a test. No finding is rated critical.

## For you to decide
The file name stored in 63 of the 93 dataset headers has two letters after the participant code that look like initials. I kept this out of the entry and the record, but you may want to tell the data owners privately. One example was printed in this session's output, so check the transcript before it is archived.

## End of run

27 turns, 7 minutes, $2.51 at API prices, result: success.
