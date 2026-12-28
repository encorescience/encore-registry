# connolly-2024-seizure · verifier-1 · run 52265334997

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./\.' | head -100; wc -c $(find . -name '*.y*ml' -o -name '*.py' -o -name '*.ipynb' -o -name '*.md' | grep -v '^./\.')
```

```
./reproduce_connolly_2024.ipynb
./paper/10.1371-journal.pone.0307906.supp-pone.0307906.s005.docx
./paper/10.1371-journal.pone.0307906.txt
./paper/10.1371-journal.pone.0307906.supp-pone.0307906.s003.docx
./paper/10.1371-journal.pone.0307906.supp-pone.0307906.s004.docx
./paper/10.1371-journal.pone.0307906.supp-pone.0307906.s007.docx
./paper/10.1371-journal.pone.0307906.supp-pone.0307906.s006.docx
./paper/10.1371-journal.pone.0307906.supp-pone.0307906.s002.docx
./paper/10.1371-journal.pone.0307906.supp-pone.0307906.s001.docx
./seizures.py
./connolly-2024-seizure.yaml
584948 ./reproduce_connolly_2024.ipynb
 15858 ./seizures.py
 46914 ./connolly-2024-seizure.yaml
     0 ./pnpm-lock.yaml
647720 total
```

**Agent calls Bash**

```bash
cat connolly-2024-seizure.yaml
```

```
<persisted-output>
Output too large (45.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/b0b9fac2-d022-4de2-b4b0-035e58aab64d/tool-results/byl75obry.txt

Preview (first 2KB):
# Claims for Connolly et al. (2024), PLOS ONE, doi:10.1371/journal.pone.0307906.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record (PubMed Central PMC11356443, JATS XML flattened), full text with
# Methods, and the whole supplement (S1 File and S1 to S6 Tables, DOCX). Figures 1 to 6 were read as
# images from the PLOS ONE site, because the stored text has none and S6 Table prints no
# significance marks. The peer review published with the paper was also read; it adds no method.
# The paper links no analysis code, so no code was read. The dataset's title and description on
# the archive were read; its files and data were not.
#
# Data the paper used, as it reports them:
# - Two rhesus macaques, one male and one female, NHP 1 and NHP 2. Focal temporal lobe seizures were
#   induced by penicillin injected in the right hippocampus (HPC), 6,000 to 10,000 I.U. per session,
#   giving multiple seizures over 4 to 6 hours. Injections were at least 2 weeks apart. The number of
#   sessions is not given.
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat seizures.py
```

```
"""Loading and measures for DANDI:001069 (Connolly et al. 2024, doi:10.1371/journal.pone.0307906).

The files hold raw traces only: no seizure times, no pattern labels, and every electrode location is
"unknown". What the paper's analysis needs beyond the traces is rebuilt here, and each rebuilt part is
an ASSUMPTION of this entry, marked as such below:

- marks: `mark` finds seizures with an explicit rule. The paper marked them by hand "based on
  electrophysiological signal" (Methods 2.5.1) and gives no rule.
- electrodes and rings: `layout` reads them from the channel numbers. The paper describes two electrodes
  of 12 contacts, 4 rings of 3 segments (Methods 2.4).
- which electrode is in the hippocampus (HPC) and which in the substantia nigra (SN): `HPC_PARITY`.

From the paper or the claims file (items M1 to M7 of the criterion of fig2e-hpc-power-onset): the
bipolar signal, the periods, the spectra, the bands and the tests. No random numbers are drawn.
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('reproduce_connolly_2024.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'=====[{i}] {c["cell_type"]}'); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--\n'+''.join(o['text']))
        elif 'data' in o:
            print('--OUT-- keys',list(o['data'])); 
            if 'text/plain' in o['data']: print(''.join(o['data']['text/plain'])[:6000])
        else: print(o)
E
```

```
<persisted-output>
Output too large (58.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/b0b9fac2-d022-4de2-b4b0-035e58aab64d/tool-results/bzo17wdvn.txt

Preview (first 2KB):
=====[0] markdown
# Reproducing Connolly et al. (2024) from dandiset 001069

**Paper.** Connolly et al. (2024). Seizure onset and offset pattern determine the entrainment of the cortex and substantia nigra in the nonhuman primate model of focal temporal lobe seizures. *PLOS ONE*. [doi:10.1371/journal.pone.0307906](https://doi.org/10.1371/journal.pone.0307906). The claims file was written from the version of record (PMC11356443) and its supplement. The paper links no analysis code.

**Dandiset.** [DANDI:001069](https://dandiarchive.org/dandiset/001069/0.240621.2139), version 0.240621.2139. The claims file gives no version cited by the paper. This is the only published version, so it is pinned.

**What the dandiset holds.** Ten files of raw voltage traces, four from a male (sub-KP) and six from a female (sub-Dory). There are no seizure times, no onset or offset pattern labels, and every electrode location is "unknown".

**What is rebuilt here, as assumptions.** Seizures are marked again with an explicit rule. The two 12-contact electrodes, their rings, and which one is in the hippocampus (HPC) and which in the substantia nigra (SN) are inferred from channel numbers and signals. This is enough to test the findings on all seizures combined. The pattern labels are the judgement of a trained experimenter with no numerical rule, so findings that need them are blocked.

No random numbers are drawn anywhere in this notebook.

| Claim | Status |
|---|---|
| fig2e-hpc-power-onset | tested |
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cp /home/runner/.claude/projects/-home-runner-work--temp-work/*/tool-results/*.txt $TMPDIR/ 2>/dev/null; head -c 29000 connolly-2024-seizure.yaml
```

```
# Claims for Connolly et al. (2024), PLOS ONE, doi:10.1371/journal.pone.0307906.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record (PubMed Central PMC11356443, JATS XML flattened), full text with
# Methods, and the whole supplement (S1 File and S1 to S6 Tables, DOCX). Figures 1 to 6 were read as
# images from the PLOS ONE site, because the stored text has none and S6 Table prints no
# significance marks. The peer review published with the paper was also read; it adds no method.
# The paper links no analysis code, so no code was read. The dataset's title and description on
# the archive were read; its files and data were not.
#
# Data the paper used, as it reports them:
# - Two rhesus macaques, one male and one female, NHP 1 and NHP 2. Focal temporal lobe seizures were
#   induced by penicillin injected in the right hippocampus (HPC), 6,000 to 10,000 I.U. per session,
#   giving multiple seizures over 4 to 6 hours. Injections were at least 2 weeks apart. The number of
#   sessions is not given.
# - 73 seizures, 14 in NHP 1 and 59 in NHP 2, marked by hand in Spike 2.
# - Local field potential (LFP) from the HPC and the substantia nigra (SN) at the same time, each with
#   a 12-contact electrode (4 rings of 3 segments), sampled at 2 kHz with a Blackrock Cerebus. NHP 2
#   also had a chronic HPC lead (DIXI D08-15AM) and 2 ECoG electrodes over the ipsilateral
[... 497 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 connolly-2024-seizure.yaml
```

```
fig5f-bs-lower-offset-coherence
  statement: During the offset period, HPC/SN coherence is lower in BS seizures than in ARR and RHY
    seizures (marked at 1-7 Hz and 13-25 Hz in the figure).
  source: Results, 3.4, paragraph 2; Figure 5F; S4 Table
  quote: during the offset periods the HPC/SN coherence in the BS seizure was lower compared to the ARR
    and RHY
  statistics:
  - about: offset coherence at 1-7 Hz and at 13-25 Hz, BS against ARR and BS against RHY
    test: ANOVA and Dunn's post hoc test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 36 ARR, 21 RHY and 12 BS seizures
  expected:
  - quantity: ARR offset HPC/SN coherence at 1-7 Hz
    value: 0.53
    tolerance: 0.053
  - quantity: RHY offset HPC/SN coherence at 1-7 Hz
    value: 0.53
    tolerance: 0.053
[... 305 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/bzo17wdvn.txt
```

```
=====[0] markdown
# Reproducing Connolly et al. (2024) from dandiset 001069

**Paper.** Connolly et al. (2024). Seizure onset and offset pattern determine the entrainment of the cortex and substantia nigra in the nonhuman primate model of focal temporal lobe seizures. *PLOS ONE*. [doi:10.1371/journal.pone.0307906](https://doi.org/10.1371/journal.pone.0307906). The claims file was written from the version of record (PMC11356443) and its supplement. The paper links no analysis code.

**Dandiset.** [DANDI:001069](https://dandiarchive.org/dandiset/001069/0.240621.2139), version 0.240621.2139. The claims file gives no version cited by the paper. This is the only published version, so it is pinned.

**What the dandiset holds.** Ten files of raw voltage traces, four from a male (sub-KP) and six from a female (sub-Dory). There are no seizure times, no onset or offset pattern labels, and every electrode location is "unknown".

**What is rebuilt here, as assumptions.** Seizures are marked again with an explicit rule. The two 12-contact electrodes, their rings, and which one is in the hippocampus (HPC) and which in the substantia nigra (SN) are inferred from channel numbers and signals. This is enough to test the findings on all seizures combined. The pattern labels are the judgement of a trained experimenter with no numerical rule, so findings that need them are blocked.

No random numbers are drawn anywhere in this notebook.

| Claim | Status |
|---|---|
| fig2e-hpc-power-onset | tested |
| fig2e-hpc-power-offset | tested |
| fig2e-sn-power-onset | tested |
| fig2e-sn-power-offset | tested |
| fig3b-hpc-sn-coherence-onset | tested |
[... 404 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/bzo17wdvn.txt
```

```
<persisted-output>
Output too large (30KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/b0b9fac2-d022-4de2-b4b0-035e58aab64d/tool-results/bb1jg2xk2.txt

Preview (first 2KB):
 paper has 59 (39 to 43 under the variants). With a shortest duration of 5 s NHP 1 has 15. NHP 2 has one recording day in the files. The start and end marks sit where the trace changes. This is a new count and not the authors' marks, so the claim `seizure-counts`, which its criterion rests on those marks, stays blocked.

Of the 40 in NHP 2, one runs from the first sample of its file and has no pre-ictal period, which leaves 39. In NHP 1 all 14 are used.

Marking uses the HPC contact in NHP 1, so a rise of HPC power at onset is partly built into the marks there. That is also true of marks made by eye. It does not apply to SN power or coherence in the same way, nor to NHP 2, whose marks come from a separate contact.
=====[18] markdown
## Measures and readings

The claims file leaves these open and names the readings, all of which are run: normalization (z-score over the recording, or over the seizure's extract), tapers (3 and 5, or 2 and 3), windows (nine inside the period, or centred in it), the HPC signal of NHP 2 (12-contact electrode or chronic lead), Dunnett's test on within-seizure ranks or on values, and a further factor of 3.

Where they disagree, the **main reading** decides, as an assumption. It was fixed before the tests were run: 
- z-score over the recording, because the Methods (2.5.1) normalize the signal of each contact as a first step, before any seizure is cut out;
- the Chronux defaults, because the Methods name Chronux and no other setting;
- nine windows, which match the nine columns per period of Figure 3A (claims file, M4);
- the 12-contact electrode, which was placed in both animals on each recording day (Methods 2.4);
- Dunnett's test on ranks, because it follows Friedman's rank test, with its own adjustment.
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 paper/*0307906.txt | tail -c +6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/bzo17wdvn.txt | head -c 28000
```

```
paper has 59 (39 to 43 under the variants). With a shortest duration of 5 s NHP 1 has 15. NHP 2 has one recording day in the files. The start and end marks sit where the trace changes. This is a new count and not the authors' marks, so the claim `seizure-counts`, which its criterion rests on those marks, stays blocked.

Of the 40 in NHP 2, one runs from the first sample of its file and has no pre-ictal period, which leaves 39. In NHP 1 all 14 are used.

Marking uses the HPC contact in NHP 1, so a rise of HPC power at onset is partly built into the marks there. That is also true of marks made by eye. It does not apply to SN power or coherence in the same way, nor to NHP 2, whose marks come from a separate contact.
=====[18] markdown
## Measures and readings

The claims file leaves these open and names the readings, all of which are run: normalization (z-score over the recording, or over the seizure's extract), tapers (3 and 5, or 2 and 3), windows (nine inside the period, or centred in it), the HPC signal of NHP 2 (12-contact electrode or chronic lead), Dunnett's test on within-seizure ranks or on values, and a further factor of 3.

Where they disagree, the **main reading** decides, as an assumption. It was fixed before the tests were run: 
- z-score over the recording, because the Methods (2.5.1) normalize the signal of each contact as a first step, before any seizure is cut out;
- the Chronux defaults, because the Methods name Chronux and no other setting;
- nine windows, which match the nine columns per period of Figure 3A (claims file, M4);
- the 12-contact electrode, which was placed in both animals on each recording day (Methods 2.4);
- Dunnett's test on ranks, because it follows Friedman's rank test, with its own adjustment.

The chronic lead cannot be made bipolar, since its contacts are not identified. chan5 alone stands for it. Dunnett p values come from numerical integration. In the tables, + and - give the direction of the change from pre-ictal, by mean r
[... 392 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57501 $TMPDIR/bzo17wdvn.txt; mkdir -p $TMPDIR/im; python3 - <<'E'
import json,base64,os
nb=json.load(open('reproduce_connolly_2024.ipynb'))
for i,c in enumerate(nb['cells']):
    for j,o in enumerate(c.get('outputs',[])):
        if 'image/png' in o.get('data',{}):
            p=f"{os.environ['TMPDIR']}/im/c{i}_{j}.png"; open(p,'wb').write(base64.b64decode(''.join(o['data']['image/png']))); print(p)
E
python3 -c "import scipy,h5py,remfile;print(scipy.__version__)"
```

```
Exit code 1
 hpc: {'electrode': {'partially reproduced': 16}, 'lead': {'partially reproduced': 16}}
variants of this entry's own choices (ranks x1):
  marks: threshold 3: partially reproduced
  marks: threshold 6: partially reproduced
  marks: shortest 5 s: partially reproduced
  electrodes exchanged in NHP 1: partially reproduced
  electrodes exchanged in NHP 2: partially reproduced
  outermost rings, all contacts: not reproduced
seizures with HPC/SN higher in onset than pre-ictal, per recording, bands ['1-7', '8-12', '13-25']:
   NHP 1 2019_07_22_005 ['6/9', '4/9', '7/9']
   NHP 1 2019_07_22_006 ['1/1', '0/1', '0/1']
   NHP 1 2019_10_21_003 ['3/4', '4/4', '3/4']
   NHP 2 2021_05_19_001 ['5/7', '6/7', '5/7']
   NHP 2 2021_05_19_002 ['5/9', '2/9', '9/9']
   NHP 2 2021_05_19_003 ['1/7', '3/7', '7/7']
   NHP 2 2021_05_19_004 ['6/9', '4/9', '8/9']
   NHP 2 2021_05_19_005 ['3/5', '3/5', '4/5']
   NHP 2 2021_05_19_006 ['1/2', '2/2', '2/2']

[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import zipfile,re,glob
for f in sorted(glob.glob('paper/*.docx')):
    x=zipfile.ZipFile(f).read('word/document.xml').decode()
    x=re.sub(r'</w:p>','\n',x);x=re.sub(r'</w:tc>',' | ',x);x=re.sub(r'<[^>]+>','',x)
    print('##',f[-12:]);print(re.sub(r'\n \| ',' | ',x)[:3500])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s "https://api.dandiarchive.org/api/dandisets/001069/versions/0.240621.2139/assets/?page_size=100" | python3 -c "
import json,sys
d=json.load(sys.stdin);print(d['count'])
for a in d['results']:print(a['path'],a['size'],a['asset_id'])"; curl -s "https://api.dandiarchive.org/api/dandisets/001069/versions/" ; curl -s "https://api.dandiarchive.org/api/dandisets/001069/versions/draft/" | head -c 3000
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c16_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c20_0.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -m venv v && v/bin/pip -q install scipy h5py remfile requests numpy pyyaml 2>&1 | tail -3
cp seizures.py . ; cat > t.py <<'E'
import numpy as np, seizures as sz, yaml, re
from scipy import stats
for q,m,df in [(2.349,3,np.inf),(2.57,3,16),(2.21,2,np.inf)]: print('dunnett',q,m,df,sz.dunnett_p(q,m,df))
rng=np.random.default_rng(0)
x=rng.normal(size=(14,4)); x[:,1]+=1.2
f=sz.friedman(x); print(f)
d=stats.dunnett(x[:,1],x[:,2],x[:,3],control=x[:,0]); print('scipy unpaired dunnett',d.pvalue)
# null false-positive rate
n=600; rk=np.array([sz.friedman(rng.normal(size=(14,4))) ['ranks'].min()<.05 for _ in range(n)]).mean(); print('FWER ranks',rk)
# spectra: sine 10Hz amplitude; independent-noise coherence floor
t=np.arange(8*2000)/2000
for tp in ('3/5','2/3'):
    a=[np.sin(2*np.pi*10*t)]*2; b=[np.sin(2*np.pi*10*t+1)]*2
    o=sz.spectra(a,b,tp,'inside'); print(tp,'sine pow',o[0,1],'coh',o[2,1])
    c=np.mean([sz.spectra(rng.normal(size=(2,16000)),rng.normal(size=(2,16000)),tp,'inside')[2] for _ in range(100)],0); print(' null coherence',c.mean(0))
# period placement: energy only in first 3s after mark
s=np.zeros(16000); s[4*2000:7*2000]=rng.normal(size=6000)
for w in('inside','centre'): print(w,sz.spectra([s,s*0],[s,s*0],'3/5',w)[0][:,2])
# marker: LAF-like onset (ramping beta) in noise
fs=100; y=rng.normal(size=60000); tt=np.arange(4000)/fs
amp=np.linspace(.5,20,4000); y[20000:24000]+=amp*np.sin(2*np.pi*18*tt)
print('ramp true 200-240 s, marked',sz.mark(y,fs,4,10)[0])
y=rng.normal(size=60000); y[20000:24000]+=20*np.sin(2*np.pi*18*tt); print('step', sz.mark(y,fs,4,10)[0])
print('fig4c',[stats.chi2_contingency(z,correction=False)[:2] for z in ([[8,3,3],[36,15,8]],[[8,3],[36,15]])])
p=re.sub(r'\s+',' ',open('paper/10.1371-journal.pone.0307906.txt').read())
C=yaml.safe_load(open('connolly-2024-seizure.yaml'))['claims']; print(len(C))
for c in C:
    for q in c['quote'].split(' ... '):
        if re.sub(r'\s+',' ',q).strip() not in p: print('NOQUOTE',c['id'],q)
E
v/bin/python t.py
curl -s https://api.dandiarchive.org/api/dandisets/001069/versions/0.240621.2139/assets/5cac846b-46fa-4d88-aacb-2a5e17ee210c/ | head -c 2500; echo; curl -s https://api.dandiarchive.org/api/dandisets/001069/versions/0.240621.2139/assets/89d653bf-bcfe-43e8-abd0-a804dd220578/ | head -c 2500
```

Result: the fetched text is not kept.

**Agent**

**Scope.** I read the claims file, helper module, executed notebook with both figures, the paper and its supplement, and queried the DANDI API. I tested the helper functions on synthetic data. `docs/protocol.md` and the archive page under `docs/archives/` were not among my files. "64 readings" below means 16 settings × Dunnett on ranks or values × the ×1 or ×3 factor.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig2e-hpc-power-onset | reproduced (weak in one of six pairs) | Main reading, Dunnett on ranks: all six pairs rise, p ≤ 0.0061 (cell 22). 50 of 64 readings give reproduced and 14 partial. NHP 2 at 1-7 Hz rises in rank (29 of 39 seizures), but its mean falls from 0.0209 to 0.0189. |
| fig2e-hpc-power-offset | partially_reproduced | The three required increases hold (p = 0.015, 0.0018, 0.00074), but 1-7 Hz is still raised in NHP 2 (p = 0.0013) (cell 24). Of 64 readings, 48 are partial, 6 reproduced and 10 not reproduced. |
| fig2e-sn-power-onset | partially_reproduced | 8-12 and 13-25 Hz rise in both animals (NHP 1 p = 0.035 and 0.015). 1-7 Hz also changes: up at onset in NHP 2 (p = 0.0034), down post-ictally in both (cell 26). All 64 readings are partial. |
| fig2e-sn-power-offset | partially_reproduced (reproduced under the main reading only) | Main reading: NHP 2 higher (p = 0.00094, 0.0018), NHP 1 not significant (p = 0.073, 0.33) (cell 28). Only 16 of 64 readings give reproduced, 24 are partial and 24 not reproduced. None is reproduced with extract normalization or with Dunnett on values. The criterion does not rank the readings, so I do not let the author's preferred one decide. |
| fig3b-hpc-sn-coherence-onset | partially_reproduced | 13-25 Hz rises in NHP 2 (0.483 to 0.615, p = 1.7e-06) but not in NHP 1 (0.516 to 0.572, p = 0.51). There is no increase in the lower bands, and all four means are within tolerance (cell 30). 60 of 64 readings are partial. With all ring contacts kept, the outcome is not reproduced (B1). |
| seizure-counts | blocked: metadata_insufficient | The criterion requires the authors' marks, and the files have none. The new count is 14 in NHP 1 and 40 in NHP 2, against 14 and 59 (cell 15). |
| fig4c-onset-patterns, fig5d-offset-patterns | blocked: metadata_insufficient | There are no pattern labels and the paper gives no numerical rule for them. |
| fig4d-sn-power-laf-has, fig4e-coherence-laf-specific, fig4e-preictal-coherence-has-higher | blocked: metadata_insufficient | These need the onset labels. |
| fig5e-sn-power-postictal, fig5f-coherence-postictal-increase, fig5f-bs-lower-offset-coherence, fig5f-postictal-coherence-no-difference | blocked: metadata_insufficient | These need the offset labels. |
| fig6b-si-power-laf-onset, fig6b-si-power-laf-above-has, fig6c-hpc-si-coherence-onset, fig6d-si-power-postictal, fig6d-si-power-arr-lower, fig6e-hpc-si-coherence-arr-postictal, fig6e-hpc-si-coherence-rhy-higher | blocked: metadata_insufficient | These need the labels and also the ECoG contacts, which no field identifies. |

That is 22 claims: 5 tested and 17 blocked.

**Archive check for the blocked claims.**
- The pinned version is the only published one. It has 10 NWB assets and no sidecar, annotation or video files.
- Session descriptions are empty in the two asset records I opened, and `relatedResource` is empty.
- Cells 5 and 6 show no intervals, no processing modules, and every location as "unknown".
- No blocked claim can be tested as its criterion is written. A label-free pooled test of SN power, post-ictal against offset, is possible and would bear on fig5e, but it would not test that claim.

## B. Problems

1. **[affects a conclusion]** `rings_used`, `live_contacts`, cells 9, 10, 19 and 30. The paper averages the three contacts of a level and mentions no contact exclusion.
   - The main analysis drops contacts by the author's own |r| ≥ 0.5 rule. This removes 8 or 9 of 24 contacts in NHP 2 and changes which rings are used between recordings: the odd pair is (39 41 43)−(51 53) in most files and (35)−(51 53) in 004 and 005.
   - The literal reading, "outermost rings, all contacts", turns fig3b into **not reproduced**. It is listed only as a variant, run at one setting, with no p values or means.
   - Excluding dead contacts is reasonable, but the reversal should be reported with the outcome.

2. **[affects a conclusion]** Cell 18, main reading. The claims file leaves the readings open without ranking them, so choosing one is the author's assumption, and it is stated as one. It decides fig2e-sn-power-offset. That the choice "was fixed before the tests were run" cannot be verified.

3. **[affects a conclusion]** `friedman`, `higher`, cell 22. Direction is taken from mean rank, while Figure 2E and S1 Table report means. For fig2e-hpc-power-onset, requiring the mean to rise too makes the main reading partially reproduced (28 of 32 rank readings stay reproduced). The notebook discloses this, and the outcome should carry the caveat.

4. **[affects a conclusion]** `measure(hpc="lead")`, cells 17 and 18. chan5 is treated as the chronic HPC lead, described as "the only lead contact that can be told from the signal".
   - Nothing in the files separates the lead from the two ECoG contacts, so chan5 could be an SI contact.
   - chan5 is also the NHP 2 marking contact. Under this reading the onset rise is partly built into the marks (higher in 38 of 39). Cell 17's statement that this does not apply to NHP 2 is wrong for the lead reading.
   - All 6 "reproduced" readings of fig2e-hpc-power-offset come from this reading, so they are weak evidence.

5. **[affects a conclusion]** `mark`, cells 14 to 16. Marks need the 5-45 Hz RMS to exceed 4 times the median, which can come late for low-amplitude fast onsets that grow gradually.
   - In my synthetic test, an 18 Hz ramp starting at 200 s was marked at 208.75 s. A step onset was marked correctly. The size of the delay depends on the ramp I chose.
   - Late marks would put early ictal activity in the pre-ictal period and shift the onset period. The paper calls most seizures LAF, so this could contribute to the NHP 1 coherence null.
   - Thresholds 3 and 6 leave the outcomes unchanged, which limits the concern. The notebook does not discuss the bias.

6. **[does not affect a conclusion]** `HPC_PARITY`, cells 12 and 13. The NHP 2 electrode assignment is weakly supported.
   - The even electrode has the larger bipolar signal in 25 of 39 seizures.
   - By the per-contact amplitude in the same table, the odd electrode is larger in 4 of 6 recordings (001, 004, 005, 006). The text does not mention this.
   - Exchanging the electrodes in NHP 2 leaves all five main outcomes unchanged. The NHP 1 assignment is well supported (14 of 14).

7. **[does not affect a conclusion]** Cell 30. The four coherence means being "within tolerance" is weak evidence. With independent noise, `spectra` gives a coherence of about 0.40 with 3/5 tapers and 0.53 with 2/3 tapers. The notebook reports no such floor. The paper's lowest values (0.41 to 0.44 for HPC/SI) lie below the 2/3 floor, which favours the 3/5 reading.

8. **[does not affect a conclusion]** Cell 30. S2 Table reports NHP 2 coherence at 1-7 Hz falling at onset (0.60 to 0.55, p < 0.05). The notebook finds no change (0.554 to 0.561, p = 1) and does not point out the difference. S2 Table also marks NHP 1 post-ictal coherence at 13-25 Hz as higher, while here it is lower (p = 0.051).

9. **[does not affect a conclusion]** Cell 19. Post-ictal HPC power in NHP 1 falls to 0.03-0.07 of pre-ictal, against 0.86, 3.8 and 18 in S1 Table. This large mismatch is printed without comment. It suggests the marks, normalization or contacts differ from the authors', and post-ictal ranks enter every Friedman test.

10. **[does not affect a conclusion]** Cells 15 and 17. NHP 2 has one recording day and 40 detected seizures against 59. The notebook does not say that the deposit may lack some of the NHP 2 seizures. The NHP 2 tests use 39 seizures, one day and one electrode placement.

11. **[does not affect a conclusion]** Cell 3. Samples at the ADC limit (1177 in session 001, 3859 in 006) are counted but not excluded from the whole-recording mean and SD. The notebook does not check whether any fall inside an analysed period.

12. **[does not affect a conclusion]** `by_reading`. Tukey's test appears in the tables but is never passed through the criteria. From the printed main-reading p values it changes no outcome. For fig2e-sn-power-onset, NHP 1 at 8-12 Hz becomes 0.062, which is still partial.

13. **[does not affect a conclusion]** NHP 1 stores one contact per ring, so the three-segment average cannot be made. In the July files the SN pair is (34)−(46), not the outermost rings. Both are stated.

**Claims file against the paper.** I found no misreading that changes a test. Every quote is in the paper's text, and the entries I compared with S1 to S6 Tables agree. The recomputed chi-square values for Figure 4C match (p = 0.75 and 0.89).

**Code checks that passed.**
- `dunnett_p` returns about 0.05 at standard critical values.
- The rank test's family-wise error on null data was 0.038 at n = 14.
- The period windows are placed correctly. The "centre" reading leaks slightly into the neighbouring period, as its definition implies.
- Reported numbers derive from the loaded data, and the S1 and S2 Table values are used only for comparison.

## C. What I could not check

- **Quality of the marks.** Cell 16 shows 6 of the 53 used seizures, on the marking contact only. Plots of all 53, with both bipolar signals and a spectrogram, would allow it, as would results with the start mark shifted 1 to 5 s earlier.
- **Why fig3b fails with all contacts.** This needs the full p value and mean tables for that variant, and the variant run over all 16 settings.
- **Which part of fig2e-sn-power-offset fails under extract normalization.** This needs the per-animal p values for each setting, not only outcome counts.
- **Identity of chan1, 3, 4, 5, 7 and 9.** A correlation matrix and example traces for these channels in NHP 2 would help. The notebook prints a matrix for one NHP 1 file only.
- **Clipping inside analysed periods.** This needs a count of ADC-limit samples per seizure and period.
- **Figure-based statements in the claims file.** These include the contact pair in Figure 1A, the nine columns in Figure 3A, and marks and pie charts. The figures are not under `paper/`.
- **When the main reading was fixed.** No output can show this; it would need a dated record.

## End of run

18 turns, 3 minutes, $1.12 at API prices, result: success.
