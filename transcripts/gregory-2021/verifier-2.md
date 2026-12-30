# gregory-2021 · verifier-2 · run 52711223613

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -50 | xargs ls -la; cat round-1-report.md
```

```
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 08:23 ./.bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 08:23 ./.bashrc
-rw-r--r-- 1 runner runner        0 Dec 30 08:49 ./.env
-rw-r--r-- 1 runner runner        0 Dec 30 08:49 ./.env.development
-rw-r--r-- 1 runner runner        0 Dec 30 08:49 ./.env.development.local
-rw-r--r-- 1 runner runner        0 Dec 30 08:49 ./.env.local
-rw-r--r-- 1 runner runner        0 Dec 30 08:49 ./.env.production
-rw-r--r-- 1 runner runner        0 Dec 30 08:49 ./.env.production.local
-rw-r--r-- 1 runner runner        0 Dec 30 08:49 ./.env.test
-rw-r--r-- 1 runner runner        0 Dec 30 08:49 ./.env.test.local
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 08:23 ./.gitconfig
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 08:23 ./.github
-rw-r--r-- 1 runner runner        0 Dec 30 08:49 ./.gitmodules
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 08:23 ./.idea
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 08:23 ./.mcp.json
-rw-r--r-- 1 runner runner        0 Dec 30 08:49 ./.npmrc
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 08:23 ./.profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 08:23 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 08:23 ./.vscode
-rw-r--r-- 1 runner runner        0 Dec 30 08:49 ./.yarnrc
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md; cat gregory-2021-01.yaml
```

```
<persisted-output>
Output too large (52.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/f80a7f78-87b0-4a07-9256-7f819b142803/tool-results/bxrkbufz3.txt

Preview (first 2KB):
# Gregory, Wang & Kessler (2021) from OpenNeuro ds003702

Tests the findings of [Gregory et al. (2021)](https://doi.org/10.1093/scan/nsab123) on
[OPENNEURO:ds003702](https://openneuro.org/datasets/ds003702/versions/1.0.2), snapshot 1.0.2. Participants in
virtual reality remembered kitchen items cued by an avatar's gaze or by a moving stick. The dataset holds the EEG of
47 participants, raw and as the authors cleaned it, the behaviour of 49, and the authors' scripts.

| Claim | Outcome |
|---|---|
| Location accuracy: cue type, validity, interaction, each cue (five claims) | Reproduced |
| Status accuracy: cue type, validity, interaction (three claims) | Reproduced |
| Reaction times, location and status (two claims) | Partially reproduced |
| Experiment 2 (two claims) and avatar ratings, on the authors' OSF tables | Reproduced |
| Theta rises and alpha falls at encoding | Partially reproduced |
| Cue shift: lower theta for the social cue, no alpha difference; eye contact period (three claims) | Reproduced |
| Encoding theta: lower on valid trials with the social cue | Reproduced |
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cat gregory-2021.yaml
```

```
<persisted-output>
Output too large (51.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/f80a7f78-87b0-4a07-9256-7f819b142803/tool-results/bdqctfky2.txt

Preview (first 2KB):
# Claims for the paper by Gregory and colleagues (2021), "EEG alpha and theta signatures of socially and
# non-socially cued working memory in virtual reality", doi:10.1093/scan/nsab123.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# TEXT READ. The version of record as served by PubMed Central (PMC9164206, open access JATS,
# flattened to text), with Methods and figure legends, and the supplement
# (scan-21-182-File002.docx: text and its figures). The images of the main figures were not
# supplied, so Figures 2 to 4 were read from their legends. Quotes from the supplement were
# checked against text extracted from the docx; they are not in the main text file. The
# preregistration the paper links (https://osf.io/s4rm9) was read as well.
#
# CODE. The Methods say that "analysis scripts and data are available from OpenNeuro"
# (ds003702). Those scripts sit inside the dataset, which a reader may not open, so they were NOT
# read. Where a detail is called open below, it is open in the paper, supplement and
# preregistration. If the deposited scripts settle it, the author follows the scripts and cites
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I - <<'E' > $TMPDIR/nb.txt
import json
n=json.load(open('reproduce_gregory_2021.ipynb'))
for i,c in enumerate(n['cells']):
    print(f"\n##### CELL {i} {c['cell_type']} ec={c.get('execution_count')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback') or ''
        print('--- OUT', o['output_type']); print(''.join(t))
E
wc $TMPDIR/nb.txt; echo $TMPDIR; head -c 28000 $TMPDIR/nb.txt
```

```
1833  17272 124308 /tmp/claude-1001/nb.txt
/tmp/claude-1001

##### CELL 0 markdown ec=None
# Reproducing Gregory et al. (2021) from OpenNeuro ds003702

Paper: Gregory SEA, Wang H, Kessler K (2021). EEG alpha and theta signatures of socially and non-socially cued
working memory in virtual reality. *Social Cognitive and Affective Neuroscience*.
[doi:10.1093/scan/nsab123](https://doi.org/10.1093/scan/nsab123). The claims file was written from the version of record
in PubMed Central (PMC9164206) and its supplement.

Dataset: [OPENNEURO:ds003702](https://openneuro.org/datasets/ds003702/versions/1.0.2), snapshot 1.0.2
(doi:10.18112/openneuro.ds003702.v1.0.2). The paper names the dataset and no version. 1.0.2 is the newest snapshot. It
differs from 1.0.1 in `CHANGES`, `README`, `dataset_description.json` and two added files, `code/neighbours.mat` and
`code/layout_64WG.mat`; the first of these is needed for the cluster tests. No recording or behavioural file changed.

What it holds: raw EEG and the authors' own cleaned EEG epochs of 47 participants, the authors' MATLAB scripts, and the
behaviour of 49 participants. The scripts settle most of what the claims file lists as open, and are followed (protocol,
Reader, step 2): the authors' cleaned data are used (E1); CPz is not among their 61 channels; clusters need two neighbouring
channels, with the neighbours in `neighbours.mat` (E4); the cluster-forming threshold is "nonparametric_common"; all trials of
[... 347 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28000 $TMPDIR/nb.txt | head -c 29000
```

```
ty equals its Congruence in {valid}; "
      f"trials with another direction and the same condition code: {n - explained}")
--- OUT stream
EEG trials compared with the behaviour in recorded order: 10399 ; code and both answers agree in 10392
Median difference of location response time: 0.0016 s at most; trials more than 0.1 s apart: 8
Cue direction in the EEG (trialinfo column 7) equals the behaviour's Gaze in 10395 of 10399 trials; validity equals its Congruence in 10396; trials with another direction and the same condition code: 0


##### CELL 11 markdown ec=None
EEG and behaviour share one trial order and one clock. The few disagreements are the finding below. The cue
direction in the EEG is the behaviour table's cue side in all but four trials, all among those with a wrong condition code.

##### CELL 12 code ec=7
print("Trials whose condition code in the EEG (trialinfo column 3) differs from the behaviour table (ConditionNumber + 1):")
print(pd.DataFrame(wrong).to_string(index=False))
print("Codes 1 to 4 are valid, 5 to 8 invalid; validity is wrong in", sum(w["behaviour_code"] > 4 for w in wrong), "of", len(wrong))
--- OUT stream
Trials whose condition code in the EEG (trialinfo column 3) differs from the behaviour table (ConditionNumber + 1):
sub   cue  trial  behaviour_code  eeg_code
 11 stick      1               2         1
[... 430 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57000 $TMPDIR/nb.txt | head -c 29000
```

```
another file. The main results
follow the deposited file. A variant links each to the five channels around it in the 10-10 layout, a standard choice (PO5 to P5,
P3, PO7, PO3 and O1; PO6 to P6, P4, PO8, PO4 and O2).

##### CELL 40 code ec=20
def power(band, cue, validity, span, **k):
    return vrwm.band_power(people, band, cue, validity, **k)[:, :, vrwm.window(*span)]

SHIFT, EYE, ENCODE, PROBE = (2.5, 3.5), (1.5, 2.5), (3.5, 4.0), (5.0, 6.0)

def describe(result, a, b, span, names, top=2, channels=labels):
    times = vrwm.TOI[vrwm.window(*span)]
    if not result["clusters"]:
        print("     no cluster formed")
    for c in result["clusters"][:top]:
        when = times[c["mask"].any(0)]
        print(f"     {'+' if c['sign'] > 0 else '-'} P = {c['p']:.4f}, {c['mask'].any(1).sum()} electrodes, {when[0]:.2f} to {when[-1]:.2f} s ({c['mask'].any(0).sum()} times); "
              f"mean over the cluster {names[0]} {a.mean(0)[c['mask']].mean():+.2f} dB, {names[1]} {b.mean(0)[c['mask']].mean():+.2f} dB")

def test(claim, title, a, b, span, names, k=0, channels=None, variants=True):
[... 425 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +86000 $TMPDIR/nb.txt | head -c 29000
```

```
<Figure size 900x500 with 3 Axes>
--- OUT stream
range of t: -4.45 to 5.87 ; values beyond the colour scale: 2


##### CELL 62 markdown ec=None
**Result: reproduced, on the same assumption as the non-social cluster and as fragile as it.** The social cluster covers 8 time points and 40 electrodes,
frontal to occipital. The non-social one covers 3 time points and 8 electrodes, all in the posterior list.

##### CELL 63 markdown ec=None
### Does the theta effect differ between cues?

> `encoding-theta-interaction-all-electrodes`: Over all electrodes, the validity effect on theta power during encoding did not differ significantly between the two cue types.

> `encoding-theta-interaction-occipital`: Over the occipital electrodes of the significant clusters, the validity effect on theta power during encoding differed between the two cue types.

##### CELL 64 code ec=31
diff = {(b, c): power(b, c, "valid", ENCODE) - power(b, c, "invalid", ENCODE) for b in vrwm.BANDS for c in ("avatar", "stick")}
test("encoding-theta-interaction-all-electrodes", "theta, valid minus invalid", diff["theta", "avatar"], diff["theta", "stick"], ENCODE, ("social", "non-social"))
print("Printed: P > 0.10")
[... 423 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +115000 $TMPDIR/nb.txt; echo; echo =====README; cat README.md
```

```
ra -0.91, ipsi +1.37 uV; p cue type 0.00016, laterality 1.1e-10, interaction 0.57
without sub-02, 07 and 36            EDAN: stick -1.72, gaze +0.62, contra -0.51, ipsi -0.59 uV; p cue type 7.2e-10, laterality 0.37, interaction 0.12

--- OUT stream
without sub-02, 07 and 36            ADAN: stick -0.01, gaze +0.46, contra -0.92, ipsi +1.37 uV; p cue type 0.00026, laterality 4.7e-10, interaction 0.64

--- OUT stream
without trials over 100 uV s.d.      EDAN: stick -1.67, gaze +0.64, contra -0.49, ipsi -0.54 uV; p cue type 3e-10, laterality 0.58, interaction 0.15
without trials over 100 uV s.d.      ADAN: stick +0.00, gaze +0.45, contra -0.92, ipsi +1.37 uV; p cue type 0.0003, laterality 4.9e-11, interaction 0.48
without trials over 50 uV s.d.       EDAN: stick -1.66, gaze +0.67, contra -0.47, ipsi -0.52 uV; p cue type 6.7e-11, laterality 0.51, interaction 0.14

--- OUT stream
without trials over 50 uV s.d.       ADAN: stick +0.02, gaze +0.38, contra -0.90, ipsi +1.30 uV; p cue type 0.0025, laterality 1.5e-12, interaction 0.48

--- OUT stream
without trials over 30 uV s.d.       EDAN: stick -1.65, gaze +0.67, contra -0.46, ipsi -0.52 uV; p cue type 4.9e-11, laterality 0.5, interaction 0.11
without trials over 30 uV s.d.       ADAN: stick +0.04, gaze +0.42, contra -0.85, ipsi +1.31 uV; p cue type 0.0029, laterality 8.3e-13, interaction 0.54
without sub-20                       EDAN: stick -1.69, gaze +0.68, contra -0.48, ipsi -0.53 uV; p cue type 1.7e-10, laterality 0.6, interaction 0.099

--- OUT stream
[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 26000 gregory-2021-01.yaml
```

**Agent calls Bash**

```bash
tail -c +26001 gregory-2021-01.yaml
```

```
schema_version: 3
id: gregory-2021-01
datasets:
- archive: openneuro
  id: ds003702
  version: 1.0.2
  doi: 10.18112/openneuro.ds003702.v1.0.2
  relation: primary
paper: doi:10.1093/scan/nsab123
date: 2026-12-30
entry: gregory-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 413 more lines not kept]
```

```
cleaned epochs (data_ica.mat) are used, reading (a) of E1. All 47 participants with EEG
    enter, as in the deposited script.
  - Readings of P1 (correct trials; all clean trials) are both run and agree.
  - The ERP script is not deposited, so the supplement's text is followed (baseline 200 to 0 ms before
    the cue shift, shift at 3 s). None of the deposited files in code/ mentions an ERP step.
- claim: supp-adan-cue-type
  outcome: not_reproduced
  notebook: reproduce_gregory_2021.ipynb
  output: claim:supp-adan-cue-type
  measured:
  - -0.0241
  - 0.4478
  notes: The effect is significant in the opposite direction, gaze above stick (F(1,46) = 15.6, p = 0.0003
    with correct trials; 14.9, p = 0.0004 with all). Under the variant with time zero at 2.5 s, 500 ms
    before the cue shift, stick is above gaze, 0.504 against -0.036 uV (F = 9.9) and 0.443 against 0.007
    uV (F = 10.9; printed 10.8), and the posterior waveforms have their peak and trough where Supplementary
    Figure 5 has them. The supplement probably used such a time zero, so this is not evidence against
    the data. The variant was chosen after comparison with the paper, so it does not decide the outcome.
    No outcome changes when the seven miscoded trials are corrected or noisy trials or cut-off participants
    are left out. The window also holds eye position and signal the filter spreads back from after the
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 27000 gregory-2021.yaml
```

```
# Claims for the paper by Gregory and colleagues (2021), "EEG alpha and theta signatures of socially and
# non-socially cued working memory in virtual reality", doi:10.1093/scan/nsab123.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# TEXT READ. The version of record as served by PubMed Central (PMC9164206, open access JATS,
# flattened to text), with Methods and figure legends, and the supplement
# (scan-21-182-File002.docx: text and its figures). The images of the main figures were not
# supplied, so Figures 2 to 4 were read from their legends. Quotes from the supplement were
# checked against text extracted from the docx; they are not in the main text file. The
# preregistration the paper links (https://osf.io/s4rm9) was read as well.
#
# CODE. The Methods say that "analysis scripts and data are available from OpenNeuro"
# (ds003702). Those scripts sit inside the dataset, which a reader may not open, so they were NOT
# read. Where a detail is called open below, it is open in the paper, supplement and
# preregistration. If the deposited scripts settle it, the author follows the scripts and cites
# them (protocol, Reader, step 2). The OSF project https://osf.io/s9xmu holds the Unity and
# PsychoPy experiments, example stimuli, ERP data and the Experiment 2 data; its file list
# and read-me files were read, and it lists no EEG analysis script.
#
[... 436 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +27001 gregory-2021.yaml
```

```
s (Results, Encoding window). The sentence gives no time for the
    alpha decrease; the same window is used, as the Encoding window section calls the alpha change
    there a decrease. Open is which electrodes the sentence is about. Readings are (a) both sets,
    each on its own; (b) the anterior set for theta and the posterior set for alpha, where the
    Introduction places the two effects. Reproduced when, for both cue types and under one reading,
    mean theta is above 0 dB and mean alpha is below 0 dB; partially reproduced when this holds for
    one cue type or one band only.
- id: fig4a-cue-shift-theta-lower-social
  statement: During the cue shift (2.5 to 3.5 s) theta power decreased for both cues, and decreased more
    for the social than for the non-social cue.
  source: Results, Cue shift window, paragraph 2; Figure 4A; Supplementary Figure 2A
  quote: during the cue shift, there was an apparent decrease in theta power for both cues, with this
    being larger for the social than the non-social cue ( P = 0.023
  statistics:
  - about: theta power, social against non-social cue, 2.5 to 3.5 s
    test: cluster-based permutation test, two-tailed
    p: 0.023
    corrected: cluster-based, across time points and electrodes
    n: not stated for this test; 47 participants in the ERP tests on the same data
  criterion: Methods E1 to E4 and E6, theta, social against non-social cue, window 2.5 to 3.5 s, all
[... 367 more lines not kept]
```

**Agent calls Bash**

```bash
cat vrwm.py
```

```
"""Loading and measures for the virtual reality working memory EEG data of OpenNeuro ds003702.

Gregory, Wang & Kessler (2021), Social Cognitive and Affective Neuroscience, doi:10.1093/scan/nsab123.

The snapshot holds, for 47 participants, the authors' own cleaned EEG epochs
(derivatives/EEGPreprocessedDataTableStudy/sub-XX/ProcessedData/data_ica.mat, a FieldTrip structure),
their MATLAB scripts (code/), and, for 49 participants, one table of trials per cue type. Files are
read from the snapshot into memory; nothing is written to disk.

Where the parameters come from ("script" is code/Analysis_MatlabScript_Fieldtrip.txt in the snapshot,
the paper's own analysis code, which the Methods name):

- Cleaned data: the authors' data_ica.mat, reading (a) of E1 in the claims file.
- Wavelets: Morlet, three cycles, 1 Hz steps, 50 ms steps (Methods, Time-frequency analysis; script,
  cfg.width = 3, cfg.toi = -0.7:0.05:6.0). The kernel follows FieldTrip 20191028, the version the
  Methods name (specest/ft_specest_wavelet.m): Gaussian of s.d. 3 / (2 pi f) cut at 3 s.d., no value
  where the kernel passes the end of a trial, each trial's mean removed first (ft_freqanalysis
  default). A time point's average is over the trials that have a value there (ft_freqanalysis).
  Only 3 to 12 Hz are computed, the two bands the claims use.
- Baseline: decibel, -0.5 to -0.1 s, on the trial average (Methods; script). Theta 3 to 7 Hz and
[... 546 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import json,re,sys,base64,zipfile,collections,os
T=os.environ['TMPDIR']
n=json.load(open('reproduce_gregory_2021.ipynb'))
print([c.get('execution_count') for c in n['cells'] if c['cell_type']=='code'])
tot=0
for i,c in enumerate(n['cells']):
    print(i,c.get('id'),c['metadata'].get('tags'),{k:v for k,v in c['metadata'].items() if k!='tags'} or '')
    for o in c.get('outputs',[]):
        if o['output_type']=='error': print('ERROR')
        d=o.get('data',{})
        if 'image/png' in d: open(f'{T}/fig{i}.png','wb').write(base64.b64decode(''.join(d['image/png'])))
t=open(T+'/nb.txt').read()
print('GB',sum(map(int,re.findall(r'MD5E-s(\d+)--',t)))/1e9)
try:
    import yaml
    a=yaml.safe_load(open('gregory-2021-01.yaml'));cl=yaml.safe_load(open('gregory-2021.yaml'))
    print(len(cl['claims']),len(a['outcomes']),collections.Counter(o['outcome'] for o in a['outcomes']),[o['claim'] for o in a['outcomes'] if o.get('assumed')],set(c['id'] for c in cl['claims'])==set(o['claim'] for o in a['outcomes']))
    for k,f in enumerate(a['findings'],1): print(k,f['kind'],f.get('severity'),f.get('output'),f.get('versions'),f.get('fixed_in'))
    r=open('round-1-report.md').read(); norm=lambda s:re.sub(r'\s+',' ',s.replace('`',''))
    R=norm(r)
    for v in a['verifications'][0]['results']:
        for s in re.split(r'(?<=[.])\s+(?=[A-Z])|Problem \d: ',norm(v['reason'])):
            if s.strip() and s.strip() not in R: print('NOTVERBATIM',v['claim'],'|',s)
except ImportError: print('no yaml')
x=zipfile.ZipFile('paper/10.1093-scan-nsab123.supp-scan-21-182-File002.docx').read('word/document.xml').decode()
x=re.sub(r'<[^>]+>','',x.replace('</w:p>','\n'))
i=x.find('ERP analysis'); print(x[i-200:i+4500])
for f,s in(('supp',x),('paper',open('paper/10.1093-scan-nsab123.txt').read())):
    for m in re.finditer(r'osf\.io|OSF',s): print(f,'>>',s[max(0,m.start()-200):m.end()+100].replace('\n',' '))
E
python3 -I $TMPDIR/c.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import zipfile,re
x=zipfile.ZipFile('paper/10.1093-scan-nsab123.supp-scan-21-182-File002.docx').read('word/document.xml').decode()
x=re.sub(r'<w:instrText.*?</w:instrText>','',x,flags=re.S)
x=re.sub(r'<[^>]+>','',x.replace('</w:p>','\n'))
i=x.find('E1: programming');print(x[i:i+1500]);print('=====')
i=x.find('ERP analysis');print(x[i:i+7000]);print('=====')
for m in re.finditer('500 ?ms|timing',x):print(x[max(0,m.start()-300):m.end()+300].replace('\n',' '));print('--')
E
python3 -I $TMPDIR/d.py; grep -n -i -E "two-tailed|critical alpha|artefact|artifact|baseline|221" paper/*.txt | cut -c1-1500
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig84.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig61.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig45.png"
}
```

Result: no output.

**Agent**

# Verifier report, round 2: doi:10.1093/scan/nsab123, OPENNEURO:ds003702 v1.0.2

Cell numbers are the present notebook's, counted from 0. The claims file has 30 claims and the attempt record has 30 outcomes with matching ids: 24 reproduced, 4 partially reproduced, 2 not reproduced. All 43 code cells ran in order without error.

## 1. Outcomes and assumptions

**I agree with all 30 outcomes.**

| Claims | Outcome | Basis |
|---|---|---|
| Location accuracy (5) | reproduced | Cell 24 |
| Status accuracy (3) | reproduced | Cell 27 |
| `supp-location-rt-no-effects`, `supp-status-rt-no-effects` | partially reproduced | Cells 30 and 31: no effects, but the means are outside tolerance under reading (a), which decides |
| Experiment 2 (2) | reproduced | Cell 34 |
| `table1-avatars-humanlike` | reproduced | Cell 37 |
| `fig3-encoding-theta-up-alpha-down` | partially reproduced | Cell 45: anterior theta is -0.03 and -0.06 dB |
| `fig4a-cue-shift-theta-lower-social` | reproduced | Cell 48: P = .0206 and .0222 |
| `cue-shift-alpha-no-difference`, `eye-contact-no-difference` | reproduced | Cells 52 and 53: smallest P .068 and .078 |
| `fig4b-encoding-theta-social-lower-valid` | reproduced | Cell 56: P = .0122 |
| `fig4b-encoding-theta-nonsocial-higher-valid` | reproduced, assumed | Cell 57: P = .0432 |
| `encoding-theta-topography` | reproduced, assumed | Cell 61 |
| `encoding-theta-interaction-all-electrodes` | reproduced | Cell 64: P = .1186. The criterion is the paper's test on all 47 participants. |
| `encoding-theta-interaction-occipital` | reproduced | Cell 66: P = .030, .023 and .006 |
| Encoding alpha (3) | reproduced | Cells 69 to 71 |
| `probe-no-validity-effect` | reproduced | Cell 74: smallest P .114 |
| `supp-edan-absent` | partially reproduced | Cell 81: only cue type is significant |
| `supp-adan-cue-type`, `supp-adan-laterality-reversed` | not reproduced | Cell 82: both have the opposite sign |
| `supp-adan-no-interaction` | reproduced | Cell 82: p = .46 and .49 |

**Assumption (`assumed: true` on two claims).** The P of one tail is held against 0.05.
- It is stated in cells 0, 59, 62 and 86, the README, the helper module and both records.
- It is reasonable as the paper's reading, because the paper calls P = .044 significant.
- Its cost is now stated: about a 10% test (cell 58).
- No other outcome needs it. The occipital interaction passes .025 under readings (b) and (c).

**Claims file.** I found no misreading of the paper. One statement in its opening comment conflicts with the attempt record (section 3, point 1).

## 2. Sentences against the outputs

The numbers in the "Result" conclusions, the Summary, the README and the notes match the outputs, except for the following.

**Not supported, or overstated**
1. **Cell 85:** "In either case the lateral frontal signal in this window also holds eye position and the filter's leak of signal from after the items appear, shown in the data check".
   - Cell 18 shows the leak from about 3.1 s and tests it at 3.3 to 3.5 s. That covers the window for time zero at 3.0 s.
   - With time zero at 2.5 s the window is 2.8 to 3.0 s, which cell 18 uses as its baseline. Nothing is shown there, so "in either case" should go.
2. **Cell 86:** "It is complete enough to repeat nearly every test, with P values close to the printed ones."
   - This is not true of the ERP tests. For example, EDAN cue type has p = 4e-10 against the printed .162 (cell 81).
   - The alpha interaction is also only .141 to .199 against the printed P > .20 (cell 71).
3. **Finding 7:** "The files' processing history lists trials rejected by eye only for those three, 10 each for sub-02 and sub-07".
   - The number is right, but it reads as if main trials were removed.
   - Cell 13 shows 94 + 122 and 122 + 74 raw cue onsets, 10 practice trials included in each count. That leaves 196 and 176 main trials, and all of them are kept.
   - The 10 rejected trials are therefore not main trials. Only sub-36 lost main trials by eye.
4. **Cell 86:** "two because the recording stops early". Cell 13 shows only that the raw files hold no more trials of that block, which is how finding 3 puts it.

**Incomplete in a way that matters**

5. **`supp-edan-absent` note:** "Under the variant with time zero at 2.5 s ... the cue type effect shrinks to F = 6.2 and 3.6 (printed 2.0)."
   - It omits that the cue type by laterality interaction becomes significant there (F = 6.43, p = .015; F = 8.71, p = .005; cell 81).
   - Under the criterion that would be "not reproduced". The note gives only the part of the variant that moves toward the paper. Cell 85 omits it too.
6. **`fig4a-cue-shift-theta-lower-social` note:** "It passes both 0.05 and 0.025."
   - This is true of the main test only. P is .036 and .031 without trials over 100 and 50 uV, and .029 without sub-20 (cell 78). These are not in the note.
   - It is also .032 with no minimum of neighbours, which the note does give.

**Trivial**
- **Cell 67 and the interaction note:** "at 0.089 or more". The value is .0886 (cell 65).
- **Cell 8:** "0.05 appears only in the calls that plot clusters". This holds for `cfg.alpha`; `cfg.clusteralpha = 0.05` is in all 13 tests (cell 7).
- **"One cluster" in several notes:** this means one significant cluster. Cells 48, 56, 57, 69 and 70 print others.

**My round-1 reasons.**
- They are in my own words. Every table reason is verbatim, and the added "Problem" text is excerpted from my report.
- One excerpt lost its premise. For the non-social theta claim, "The deposited file is therefore probably not the one used" follows the P = .068 sentence. My reason was that `neighbours.mat` gives PO5 and PO6 no neighbours although the paper's cluster lists both. That sentence should be restored.
- The excerpt of problem 4 leaves out my main point, that the paper's ERP windows very probably fell 500 ms too early. It is attached to the cue type claim only.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Tail of the cluster P | Resolved. The script lines are printed (cell 7) and the null rates are 10.0% and 4.0% (cell 58). |
| 2. Neighbour settings | Resolved. The variant and the likely different file are stated (cells 57 and 59). |
| 3. Reaction-time summary | Resolved. Cell 32 and both notes say it. |
| 4. ERP time zero | Resolved as far as the dataset allows. No deposited script has ERP code (cell 7), and the variant decides nothing. See points 1 and 2 below. |
| 5. Filter leakage | Resolved for the 3.0 s window. The wording for 2.5 s is wrong (section 2, item 1). |
| 6. Wavelet smear | Resolved (cells 49 and 50). |
| 7. Wrong condition codes | Resolved. Recoding changes P by less than .01 (cell 78). |
| 8. Truncated blocks and noisy trials | Resolved. The reruns revealed the dependence on sub-02, which is reported prominently. |
| 9. Cue direction | Resolved. 10,395 of 10,399 trials agree, and the other four are among the miscoded ones (cell 10). |
| Unseen: script text, ratings read-me | Resolved (cells 7 and 37). |
| Unseen: agreement with FieldTrip | Partly resolved. MNE-Python agrees within .15 dB for one participant and finds the same clusters in four tests (cell 42). The common threshold and the minimum of neighbours remain unchecked, and this is stated. |

**What remains that bears on a conclusion**
1. **ERP data on OSF (EDAN and ADAN claims).**
   - Finding 8 says the ERP data "are not in its file list". The claims file's opening comment says the OSF project "holds ... ERP data" and that its file list was read. The supplement also says the data are there.
   - No notebook output settles this, and I did not check OSF. If the file exists, it could settle the time zero. The author should print the file list and correct whichever statement is wrong.
2. **The EDAN note** should give the significant interaction at 2.5 s (section 2, item 5).
3. **Other claims of absence.** One participant carried the absent theta interaction. The cue-shift alpha, eye contact, alpha interaction and probe tests were not rerun without sub-02 or the noisy trials. Their outcomes stand on the paper's test, but their robustness is unknown.

None of these changes an outcome on the present evidence.

## 4. Critical findings

**No finding is rated `critical`, and I would not raise any to it.** No finding gives `versions` or `fixed_in`.

The two that come closest are:
- **Finding 1, filter leak (`major`, output `finding-filter-leak`, cell 18).**
  - The cell shows what is stated: 0.23 against 4.19 uV, p = 7.3e-07. The raw signals are alike until 3.5 s, and the filter creates the difference in all eight participants.
  - `major` is right. It can change an analysis of the cue period, but it is a processing effect, the band-pass is documented in the deposited script (cell 7), and the raw recordings are available.
  - "Two-pass" is the FieldTrip default. The printed script lines do not state it.
- **Finding 2, first stick trial (`minor`, output `finding-first-stick-trial`, cell 12).**
  - The cell shows the seven trials and the three with wrong validity. The count of 10,392 of 10,399 is in cell 10.
  - These are wrong labels. However, they affect one trial in each of seven participants, the behaviour table exposes them, and they change no result (cell 78). `minor` is right.

## End of run

19 turns, 2 minutes, $1.66 at API prices, result: success.
