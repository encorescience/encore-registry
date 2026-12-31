# bezmaternykh-2021 · author-revise-2 · run 53034765255

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/bezmaternykh-2021/verifier-2-report.md; ls -R entries/bezmaternykh-2021 transcripts/bezmaternykh-2021 questions paper | head -80
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aabdcd77-4a80-4b49-8d35-f87a7dd1ee24/tool-results/btfyydhdf.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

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

```
Thu Dec 31 20:58:17 UTC 2026
## 1. Outcomes and assumptions

**Outcomes.** I agree with all 47 stated outcomes: 5 reproduced, 5 partially reproduced, 37 not reproduced. The claims file, attempt record, README and Summary (cell 178) agree with one another. The two I disputed, `s2-nfb-baseline-correlations` and `s2-tr-baseline-correlations`, are now "not reproduced".

**Agreement with reservations**
- **`s1-components`** is reproduced under one of four readings (cell 28), which the criterion allows. The other three give "partially", and all pair claims use one of those three. By the README's definition of "on an assumption" and the claims file's rule, it should be `assumed: true`, or the definition should exempt it.
- **`s2-tr-ic1-ic3` and `s2-cbt-ic1-ic3`** rest on a weak IC3 (template r 0.28; 0.15 direct). In the cell 23 montage, its main slice is at z = -22, at the occipital-cerebellar edge. The first holds only with detrending. Both limits are disclosed.
- **`s2-dmn-ecn-unrelated-to-outcome` and `s2-cbt-no-change-correlations`** are literal results of the t approximation. With exact p they become reproduced on the main route (cells 161, 143). This is stated.
- **`no-result-survives-correction`** depends on the number of accepted pairs. This is stated in the notes.

**Assumptions.** 24 outcomes are marked `assumed: true`, and each lists its assumptions.

| Assumption | Judgement |
|---|---|
| Normalisation through the anatomical image (O2 a) | Reasonable, but the direct route has better templates for 5-13 |
| GIFT detrending | Reasonable: 84.0% of data units kept with it, 9.0% without (cell 25). Chosen after results were seen, which is disclosed |
| Time shift up to 3 s | Reasonable |
| Best match whatever its quality | Follows the claims file |
| Match of 0.1 or more needed for support | Reasonable. It departs from the criterion's wording and was added after results were seen; both are disclosed. Main-route matches are at 0.02 or less, or 0.20 or more, so the exac
[... 153 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 25000 docs/protocol.md | tail -c 22800
```

```
ore-registry/tree/main/transcripts). Records are filed under the paper's
key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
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
[... 346 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +25001 docs/protocol.md
```

```
nts.in`, one or more notebooks, and usually a helper
module.

- **Stream the data** from the archive, at a pinned version of the dataset
  ([archives.md](archives.md)). Do not download files to disk or read local
  paths.
- **Compute every result from the data.** No embedded numbers, arrays or
  images, and no figures read from files.
- **Take every random seed from the claim.** Do not choose one. The seed of a
  claim's generator is `zlib.crc32(b"<paper key>/<claim id>")`, for example
  `np.random.default_rng(zlib.crc32(b"sohn-2019/initial-speed-biased"))`. A
  second generator for the same claim adds 1 to the seed, a third adds 2. Two
  attempts on a claim then start from the same seed, and each claim's section
  has its own generator, so that adding a cell earlier does not change its
  numbers. Never make a generator without a seed.
- **Say how much the seed matters.** A result that depends on random draws (a
  shuffle or permutation test, a bootstrap, a random split, a random start)
  is computed under the claim's seed and under four more: the seed plus 1000,
  2000, 3000 and 4000. Give the range of the measured value over the five in
  the notes. The outcome is the one under the claim's own seed: the criterion
[... 399 more lines not kept]
```

**Agent calls Bash**

```bash
ls transcripts/bezmaternykh-2021 attempts* claims 2>/dev/null| grep -i -B1 -A8 bezma; git ls-files | grep -i bezma; cat entries/bezmaternykh-2021/README.md entries/bezmaternykh-2021/entry.yaml; cat questions/bezmaternykh-2021.yaml; ls data ~/ 2>/dev/null; nproc; free -g; df -h .
```

```
bezaire-2016-01.yaml
bezmaternykh-2021-01.yaml
bhogal-2017-01.yaml
bianchi-2022-01.yaml
bierlich-2024-01.yaml
bjerke-2021-01.yaml
blackwell-2020-01.yaml
blakey-2025-01.yaml
blasing-2022-01.yaml
bonnevie-2013-01.yaml
--
bezaire-2016.yaml
bezmaternykh-2021.yaml
bhogal-2017.yaml
bianchi-2022.yaml
bierlich-2024.yaml
bjerke-2021.yaml
blackwell-2020.yaml
blakey-2025.yaml
blasing-2022.yaml
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/bezmaternykh-2021-01.yaml; head -c 28000 attempts/bezmaternykh-2021-01.yaml; ls executed 2>/dev/null; ls executed/bezmaternykh-2021 2>/dev/null
```

```
2114  25232 154984 attempts/bezmaternykh-2021-01.yaml
schema_version: 3
id: bezmaternykh-2021-01
datasets:
- archive: openneuro
  id: ds002748
  version: 1.0.5
  doi: 10.18112/openneuro.ds002748.v1.0.5
  relation: primary
- archive: openneuro
  id: ds003007
  version: 1.0.1
  doi: 10.18112/openneuro.ds003007.v1.0.1
  relation: primary
paper: doi:10.1155/2021/8846097
date: 2026-12-31
entry: bezmaternykh-2021
provenance:
  kind: agent
  accountable:
[... 369 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 attempts/bezmaternykh-2021-01.yaml | head -c 29000
```

**Agent calls Bash**

```bash
tail -c +57001 attempts/bezmaternykh-2021-01.yaml | head -c 29500
```

```
pynb
  output: claim:s1-dmn-lfr-most-discriminating
  notes: In the main reading pairs 1-9 and 9-16 rank 13 and 16 of 45 by p-value; the smallest belongs to IC5-IC20
    (t = 3.42, p = 0.001). By the direct route they rank 14 and 27 of 55. In none of 168 readings does either
    pair come first with FC higher in DEP; the best rank is 2. The outcome is the same under the five ICA seeds.
  deviations:
  - Pairs 1-9 and 9-16 are ranked even where the tissue rule would drop one of their components.
  - SPM12, GIFT 3.0a and the FNC toolbox need MATLAB. Their steps are re-implemented in Python from the source
    of SPM12 and GIFT, and ANTs does the normalisation in place of SPM12.
  - Assumed, normalisation through the anatomical image (O2 a), which the paper calls "the reference anatomical
    image" (Methods 2.3, paragraph 1). The direct route from the functional image is the other reading.
  - Assumed, time courses detrended as GIFT does by default (DETRENDNUMBER 3). The paper does not mention it.
    With it the motion rule keeps 84.0% of data units and without it 9.0%, where the paper kept 85.8% (Methods
    2.3, paragraph 5). This was settled after results without detrending had been seen; they stay among the
    readings.
  - Assumed, a time shift of up to 3 s (O6 a), the value GIFT's defaults file gives as the same as in the FNC
    toolbox. The paper gives no bound (Methods 2.3, paragraph 4), and the toolbox is no longer served.
  - Each of the paper's components is given its best match whatever its quality (O5), since the paper gives
    no lower bound. A lower bound that would have blocked claims was tried while preparing and dropped after
    connectivity had been seen.
[... 357 more lines not kept]
```

```
CA seeds, and the measured values agree to within 0.01.
  deviations:
  - SPM12, GIFT 3.0a and the FNC toolbox need MATLAB. Their steps are re-implemented in Python from the source
    of SPM12 and GIFT, and ANTs does the normalisation in place of SPM12.
  - Assumed, normalisation through the anatomical image (O2 a), which the paper calls "the reference anatomical
    image" (Methods 2.3, paragraph 1). The direct route from the functional image is the other reading.
  - Assumed, time courses detrended as GIFT does by default (DETRENDNUMBER 3). The paper does not mention it.
    With it the motion rule keeps 84.0% of data units and without it 9.0%, where the paper kept 85.8% (Methods
    2.3, paragraph 5). This was settled after results without detrending had been seen; they stay among the
    readings.
  - Assumed, a time shift of up to 3 s (O6 a), the value GIFT's defaults file gives as the same as in the FNC
    toolbox. The paper gives no bound (Methods 2.3, paragraph 4), and the toolbox is no longer served.
  - Each of the paper's components is given its best match whatever its quality (O5), since the paper gives
    no lower bound. A lower bound that would have blocked claims was tried while preparing and dropped after
    connectivity had been seen.
  - Assumed, a significant result is counted as support only where both best matches correlate at 0.1 or more
    with the paper's template, or with the region it describes where it has none. This was added in reply to
    the first verification round, after the results had been seen. The notebook prints the outcome without
    it and with a stricter bound.
  - The ICA is shared by all claims of a study, so its seeds are those of the study's component claim and not
[... 362 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +86501 attempts/bezmaternykh-2021-01.yaml | head -c 29500
```

```
in the FNC
    toolbox. The paper gives no bound (Methods 2.3, paragraph 4), and the toolbox is no longer served.
  - Each of the paper's components is given its best match whatever its quality (O5), since the paper gives
    no lower bound. A lower bound that would have blocked claims was tried while preparing and dropped after
    connectivity had been seen.
  - The ICA is shared by all claims of a study, so its seeds are those of the study's component claim and not
    of this one. The registrations use the fixed seed 1.
  - The untreated patients have no anatomical image of the second session, so that of the first is used.
- claim: s2-nt-change-correlations
  outcome: not_reproduced
  notebook: reproduce_bezmaternykh_2021.ipynb
  output: claim:s2-nt-change-correlations
  measured:
  - 0.305
  - 0.252
  assumed: true
  notes: Spearman coefficients in the main reading are 1-3 with ZSRDS 0.30 (paper 0.625), p = 0.289, N = 14;
    5-11 with ZSRDS 0.25 (paper -0.674), p = 0.385, N = 14. Directly from the functional image they are 0.43
    (p = 0.126), 0.04 (p = 0.904). Over the 56 readings the anatomical route gives 28 not reproduced, and the
    direct route 20 not reproduced, 8 partially reproduced. The outcome is the same under the five ICA seeds,
[... 352 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +116001 attempts/bezmaternykh-2021-01.yaml | grep -n "^findings\|^verifications\|^- claim\|^  - claim" | head -80; tail -c +116001 attempts/bezmaternykh-2021-01.yaml | head -c 22000 | grep -v "^  - Assumed"
```

```
8:- claim: s2-dmn-ecn-unrelated-to-outcome
50:- claim: s2-untreated-mostly-improve
56:- claim: s2-symptoms-improve-both-conditions
66:- claim: two-pairs-shared-between-studies
98:- claim: no-result-survives-correction
129:findings:
275:verifications:
293:  - claim: s1-components
299:  - claim: s1-seven-pairs-five-after-motion
307:  - claim: s1-dmn-lfr-ic1-ic9
313:  - claim: s1-within-dmn-ic1-ic16
319:  - claim: s1-dmn-lfr-ic9-ic16
325:  - claim: s1-dmn-ecn-ic11-ic13
333:  - claim: s1-visual-audial-ic5-ic8
338:  - claim: s1-rfr-cerebellum-ic2-ic20
343:  - claim: s1-dmn-language-ic11-ic17
349:  - claim: s1-visual-language-ic5-ic17
357:  - claim: s1-dmn-lfr-most-discriminating
362:  - claim: s1-zsrds-dmn-lfr-combined
369:  - claim: s1-no-correlation-within-groups
[... 339 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c 19000 attempts/bezmaternykh-2021-01.yaml; cat executed/bezmaternykh-2021/result.json | head -40; git status --short | head
```

```
osed; the 1 and 2 TR shifts without detrending (problem 8) were added to every claim; the matching
    by region where the Stanford maps are unavailable (problem 10) and the re-implementation (problem 11) stay
    as declared; "same MD5" (problem 12) stands, since the file id OpenNeuro gives is a key that holds the
    file''s size and MD5, and one is now printed. Of the outputs it asked for, the notebook now shows the template
    correlation of every run before and after registration with images of the weakest fits, all components
    on both routes with the full table against the templates, and outcome counts by shift, detrending and matching
    rule. A side-by-side run with GIFT and the FNC toolbox was not made, because both need MATLAB and the FNC
    toolbox is no longer served.'
  results:
  - claim: s1-components
    agrees: true
    outcome: reproduced
    reason: 'Direct route, signed rule: MDL estimate 18.31 and 10 accepted, both in tolerance (cell 24). Main
      meets only the estimate (19.01; 9 accepted).'
    response: No change.
  - claim: s1-seven-pairs-five-after-motion
    agrees: true
    outcome: not_reproduced
    reason: Main has 4 significant pairs, 3 after M9, with 1.8 expected by chance. None of 160 readings meets
      either count (cell 26). Kept share is 84.0% (paper 85.8%).
[... 320 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')} id={c.get('id')}")
    print(''.join(c['source']))
    if c['cell_type']=='code' and len(sys.argv)<3:
        for o in c['outputs']:
            t=o.get('text') or o.get('data',{}).get('text/plain','')
            print('  >>> '+''.join(t)[:6000])
E
python3 $TMPDIR/dump.py executed/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb > $TMPDIR/ex.txt; wc $TMPDIR/ex.txt; awk '/^##### 34 /{exit}1' $TMPDIR/ex.txt | head -c 29000
```

```
3061  36251 258197 /tmp/claude-1001/ex.txt

##### 0 markdown  id=c000
# Reproducing Bezmaternykh et al. (2021) from OpenNeuro ds002748 and ds003007

**Paper.** Bezmaternykh DD, Melnikov ME, Savelov AA, et al. Brain Networks Connectivity in Mild to Moderate Depression:
Resting State fMRI Study with Implications to Nonpharmacological Treatment. Neural Plasticity 2021, 8846097,
[doi:10.1155/2021/8846097](https://doi.org/10.1155/2021/8846097).

**Data.** Study 1 is OpenNeuro ds002748, snapshot 1.0.5 (doi:10.18112/openneuro.ds002748.v1.0.5), with 51 patients and 21
healthy controls scanned once. Study 2 is OpenNeuro ds003007, snapshot 1.0.1 (doi:10.18112/openneuro.ds003007.v1.0.1), with 29
patients scanned twice. The paper cites no version of either. These are the most recent published snapshots, which is
what the protocol asks for in that case, and their counts match the paper's. Files are listed and read
through the addresses each snapshot gives, without an account, and nothing is stored.

**Claims.** From `claims/bezmaternykh-2021.yaml`, written from the full text on PubMed Central (PMC7822653). "M" and "O" numbers
below are the methods and open details listed in its opening comment.

**How it is done.** The paper used SPM12, GIFT 3.0a and the FNC toolbox, which need MATLAB. Their steps are
re-implemented in `rsn.py`, from the source of SPM12 and GIFT where they can be read. Where the paper leaves a
[... 395 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
t=open(os.environ['TMPDIR']+'/ex.txt').read()
a=t.index('##### 17 '); b=t.index('##### 60 ')
s=t[a:b]; print(len(s)); print(s[:29000])
E
```

```
70917
##### 17 markdown  id=c015
## Group ICA and the paper's components

One ICA per study and per normalisation route (O2), repeated under five seeds. All claims of a study rest on these
decompositions, so their seed is that of the study's component claim, and those of the claims that use them are not used.

##### 18 code  id=c016
ica = {}
for study, claim, n in ((1, "s1-components", 20), (2, "s2-components", 17)):
    seed = zlib.crc32(f"bezmaternykh-2021/{claim}".encode())
    for route in rsn.NORMS:
        ica[study, route] = rsn.group_ica(every[study], route, n, [seed + k for k in (0, 1000, 2000, 3000, 4000)])
people = {1: people1, 2: people2}
S = {}
for study in (1, 2):
    t = pd.DataFrame(runs[study], columns=["participant_id", "session", "path"]).merge(people[study], on="participant_id", validate="m:1")
    S[study] = rsn.Study(study, {r: ica[study, r] for r in rsn.NORMS}, every[study], t, template)
s1, s2 = S[1], S[2]
for study in (1, 2):
[... 254 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
t=open(os.environ['TMPDIR']+'/ex.txt').read()
a=t.index('##### 17 '); b=t.index('##### 60 ')
s=t[a:b]; print(s[29000:58500])
E
```

```
colour runs from 1 to 5, values above 5 share the last colour

  >>> <Figure size 1500x480 with 20 Axes>

##### 24 markdown  id=c020
Detrending. The paper states what its motion rule kept, 85.8% of data units (Methods 2.3, paragraph 5). That number
shows how its time courses were treated.

##### 25 code  id=c021
rows = []
for route in rsn.NORMS:
    tc = ica[1, route][0][s1.seeds[0]]["tc"]
    c = rsn.comps(s1, route, "signed")
    i, j = np.triu_indices(len(c), 1)
    for drift in (True, False):
        for name, motion in (("own motion", s1.motion), ("another person's motion", np.roll(s1.motion, 7, axis=0))):
            for sign in ("absolute", "signed"):
                f = rsn.motion_flags(tc, motion, sign, drift)[:, c]
                rows.append((route, "GIFT default" if drift else "none", name, sign, 100 * (~(f[:, i] | f[:, j])).mean()))
print("Per cent of data units (participant and pair) kept by the motion rule; the paper kept 85.8")
[... 333 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
t=open(os.environ['TMPDIR']+'/ex.txt').read()
a=t.index('##### 17 '); b=t.index('##### 60 ')
s=t[a:b]; print(s[58500:88000])
E
```

```
14        40
 epi 0.0164 0.0869 -1.1748 0.2441  -1.2570   0.2133       17        49
Variant without a shift, anatomical route: {'HC': 0.184, 'DEP': 0.21, 't': -0.611, 'p': 0.543, 'p_clean': 0.365}
Range over five seeds: HC 0.1978 to 0.1979, DEP 0.2258 to 0.2259, p 0.6394 to 0.6401
Range over readings: t -1.21 to 0.95, p 0.2321 to 0.9365
Both means within tolerance, main readings: {'t1': False, 'epi': False}
Outcome under the main reading (anatomical route): not reproduced
Outcome with the direct functional route, all else equal: not reproduced
Outcomes over the 224 readings: {'not reproduced': 224}
  anatomical route: {'not reproduced': 112} ; direct route: {'not reproduced': 112}
Main reading under the five seeds: ['not reproduced', 'not reproduced', 'not reproduced', 'not reproduced', 'not reproduced']
Counting every match, whatever its quality: anatomical route not reproduced; direct route not reproduced; over the readings {'not reproduced': 224}
Counting only matches of fair quality: anatomical route not reproduced; direct route not reproduced; over the readings {'not reproduced': 224}


##### 51 markdown  id=c047
**Result: not reproduced.** Through the anatomical image (main reading) mean FC is 0.20 in HC and 0.23 in DEP (paper 0.04 and 0.21; not both within tolerance), t = -0.47, p = 0.640 with all cases and p = 0.342 after the motion rule. Directly from the functional image it is 0.02 and 0.09, p = 0.244 and 0.213. All 224 readings give this outcome.

##### 52 markdown  id=c048
### s1-dmn-language-ic11-ic17
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/bezmaternykh-2021/rsn.py | head -c 29500
```

```
"""Loading, preprocessing, group ICA and connectivity for Bezmaternykh et al. 2021.

Data. OpenNeuro ds002748 snapshot 1.0.5 (study 1) and ds003007 snapshot 1.0.1 (study 2), read as
streams from the addresses pinned to each snapshot. Nothing is written to disk by this module; the
registration library (ANTs) passes its small transform files through its own temporary folder.

Where each parameter comes from. "M" and "O" numbers are those of claims/bezmaternykh-2021.yaml.
- First 5 volumes dropped, order of steps, 2 mm grid, 8 mm smoothing. Methods 2.3 (M2).
- SPM12 needs MATLAB, so its steps are re-implemented (deviation). Realignment follows the defaults of
  spm_realign (first image, then mean; 5 mm smoothing, 4 mm sampling). Slice timing uses
  the dataset's SliceTiming (O2 a) and a Fourier shift as spm_slice_timing does. The reference slice,
  the middle one, is a standard choice; it shifts every component alike.
- Normalisation (O2). "t1", the mean functional image to the anatomical one (rigid), and that to the MNI
  template (affine and SyN); "epi", the mean functional image to SPM12's EPI template directly.
- ICA (O3). GIFT is read, not run. Source of its defaults, trendscenter/gift at commit aee3027:
  default mask (voxels at or above the image mean in the first image of every session), two reduction
  steps with round(1.5 x components) first, GICA back-reconstruction, ICASSO with 5 RandInit runs, Infomax
  constants of icatb_runica, intensity normalization as in icatb_preproc_data, minimal description length as in
  icatb_estimate_dimension.
- Detrending. GIFT detrends fMRI time courses when it reads them (DETRENDNUMBER 3). The paper does not say, but
[... 603 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 entries/bezmaternykh-2021/rsn.py | head -c 29500
```

```
esults had been seen. A best match that correlates
# below this with the paper's template (or, without a template, with the described region) is not the paper's component,
# and a significant result on it is not counted as support. The matches of the main reading fall at 0.02 or less, or at 0.20
# or more, so any bound between those gives the same outcomes there.
RECOVERED = 0.1


def _corr(a, b):
    a = a - a.mean(1, keepdims=True)
    b = b - b.mean(1, keepdims=True)
    return (a @ b.T) / np.sqrt((a ** 2).sum(1)[:, None] * (b ** 2).sum(1)[None])


def _regions(regions, mask, tpl):
    """The described regions as a map over the mask, and their label numbers."""
    b = tpl["brain"]
    lab = tpl["labels"][b][mask]
    z = (tpl["affine"][2, :3] @ np.indices(tpl["shape"])[:, b][:, mask] + tpl["affine"][2, 3])
    names = [r for r in regions if r != "sup"]
    want = [i for n, i in tpl["label_names"].items() if any(n.startswith(r + " ") for r in names)]
[... 526 more lines not kept]
```

**Agent**

I've read the report, the protocol, the record and the first part of the notebook. Next I'm reading the cells the verifier names in study 2 and the summary.

**Agent calls Bash**

```bash
cat > $TMPDIR/cells.py <<'E'
import os,sys,re
t=open(os.environ['TMPDIR']+'/ex.txt').read()
parts=re.split(r'(?m)^(?=##### \d+ )',t)[1:]
want=[int(x) for a in sys.argv[1:] for x in (range(int(a.split('-')[0]),int(a.split('-')[-1])+1))]
for i in want: print(parts[i])
E
python3 $TMPDIR/cells.py 60 82-84 92-93 110-111 | head -c 29500
```

```
##### 60 markdown  id=c056
### s1-dmn-lfr-most-discriminating

The pairs of DMN with the left frontoparietal network separate depressed from healthy participants more strongly than any other pair.

> Note that DMN–left frontoparietal network is the pair discriminating between healthy and depressed people to the highest degree

(Discussion 4.1, paragraph 4; Table 3, rows 1-9 and 9-16; Conclusions)


##### 82 markdown  id=c078
### s2-nt-ic10-ic12

In the no treatment group, FC between the DMN component of posterior cingulate and precuneus (IC10) and the mixed DMN and left frontoparietal component (IC12) falls from the first to the second scan (mean 0.45 to 0.31).

> connectivity in the 10-12 pair even more decreases in no treatment condition

(Discussion 4.3, paragraph 2; Table 6, no treatment group, row 10-12; Figure 2)


[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/cells.py 124-134 142-144 161-162 | head -c 29500
```

```
##### 124 markdown  id=c120
### s2-nfb-ic13-ic14

In the neurofeedback group, FC between the sensorimotor (IC13, paracentral lobule) and supplementary motor (IC14) components falls from before to after treatment (mean 0.3 to -0.04).

> a decrease of FC within sensorimotor system is detected after neurofeedback course, namely, between components representing paracentral lobule and supplementary motor cortex

(Discussion 4.2, paragraph 5; Table 6, neurofeedback group, row 13-14; Figure 3)


##### 125 code ['claim:s2-nfb-ic13-ic14'] id=c121
_ = rsn.show_change(s2, 13, 14, ["depr_nfb"], (0.3, 0.27, -0.04, 0.44), rsn.change_rule(-1), "NFB")
  >>> Matches of IC13 and IC14: anatomical route component 1 (template r 0.32, paper 0.66, region r 0.13), component 5 (template r nan, paper nan, region r 0.02, not recovered) ; direct route component 12 (template r 0.52, paper 0.66, region r 0.11), component 7 (template r nan, paper nan, region r 0.21)

  >>> Paper: first 0.3 +/- 0.27, second -0.04 +/- 0.44 (tolerances)
norm  n     pre   post       t      p
  t1  6  0.3447 0.0257  1.5679 0.1777
 epi  6 -0.2112 0.1347 -2.4313 0.0593
Patients whose FC rises: 3 of 6; median change -0.270
Variant without a shift, anatomical route: {'pre': 0.321, 'post': 0.227, 't': 0.751, 'p': 0.487}
[... 309 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/cells.py 164-179 2>/dev/null | head -c 29500; tail -5 $TMPDIR/ex.txt | cut -c1-300
```

```
<persisted-output>
Output too large (29.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aabdcd77-4a80-4b49-8d35-f87a7dd1ee24/tool-results/bq7tj72c6.txt

Preview (first 2KB):
##### 164 code ['claim:s2-untreated-mostly-improve'] id=c160
nt = people2[people2.group == "depr_no_treatment"].set_index("participant_id")
d = pd.DataFrame({k: nt[v + "_ses-post"] - nt[v + "_ses-pre"] for k, v in (("BDI", "BDI"), ("ZSRDS", "Zung_SDS"))}).dropna()
print(d.T.to_string())
n = len(d)
b, z, two = int((d.BDI < 0).sum()), int((d.ZSRDS < 0).sum()), int(((d.BDI < 0) & (d.ZSRDS < 0)).sum())
print(f"Improved on BDI {b} of {n}, on ZSRDS {z} of {n}, on both {two} of {n}, on at least one {int(((d.BDI < 0) | (d.ZSRDS < 0)).sum())} of {n}; unchanged on BDI {int((d.BDI == 0).sum())}, on ZSRDS {int((d.ZSRDS == 0).sum())}")
print("(a)", b > n / 2 and z > n / 2, "(b)", two > n / 2)
print("Outcome:", R if (b > n / 2 and z > n / 2) or two > n / 2 else P if max(b, z) > n / 2 else N)
  >>> participant_id  sub-01  sub-03  sub-04  sub-05  sub-06  sub-07  sub-08  sub-09  sub-10  sub-11  sub-12  sub-13  sub-14  sub-15
BDI               -4.0    -5.0    -9.0     2.0    -6.0    -6.0    -1.0    -3.0   -30.0     3.0     5.0     3.0    -2.0    -5.0
ZSRDS              7.0    -3.0    -7.0     2.0    -2.0    -1.0    -5.0     0.0   -29.0    -1.0    -3.0     3.0    -1.0    -6.0
Improved on BDI 10 of 14, on ZSRDS 10 of 14, on both 8 of 14, on at least one 12 of 14; unchanged on BDI 0, on ZSRDS 1
(a) True (b) True
Outcome: reproduced

[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os,re
t=open(os.environ['TMPDIR']+'/ex.txt').read()
for p in re.split(r'(?m)^(?=##### \d+ )',t)[1:]:
    h=p.split('\n')[0]
    for l in p.split('\n'):
        if 'Variant without a shift' in l: print(h[:60], l[:230])
        if 'Outcome under the main' in l: print('     ',l)
E
grep -n -i "O4\|O6\|tissue\|zero shift\|no shift" claims/bezmaternykh-2021.yaml | head -60; grep -n -A45 "id: s1-components\|id: s2-decrease-untreated\|id: no-result-survives" claims/bezmaternykh-2021.yaml | head -170; grep -n "schema\|agrees\|findings" docs/agents/author-revise*.md | head; ls docs/agents; ls questions | wc -l
```

```
##### 35 code ['claim:s1-dmn-lfr-ic1-ic9'] id=c031 Variant without a shift, anatomical route: {'HC': 0.019, 'DEP': 0.047, 't': -0.42, 'p': 0.676, 'p_clean': 0.736}
      Outcome under the main reading (anatomical route): not reproduced
##### 38 code ['claim:s1-within-dmn-ic1-ic16'] id=c034 Variant without a shift, anatomical route: {'HC': 0.386, 'DEP': 0.359, 't': 0.518, 'p': 0.606, 'p_clean': 0.383}
      Outcome under the main reading (anatomical route): not reproduced
##### 41 code ['claim:s1-dmn-lfr-ic9-ic16'] id=c037 Variant without a shift, anatomical route: {'HC': 0.036, 'DEP': 0.094, 't': -0.827, 'p': 0.411, 'p_clean': 0.421}
      Outcome under the main reading (anatomical route): not reproduced
##### 44 code ['claim:s1-dmn-ecn-ic11-ic13'] id=c040 Variant without a shift, anatomical route: {'HC': -0.073, 'DEP': 0.08, 't': -2.122, 'p': 0.037, 'p_clean': 0.024}
      Outcome under the main reading (anatomical route): not reproduced
##### 47 code ['claim:s1-visual-audial-ic5-ic8'] id=c043 Variant without a shift, anatomical route: {'HC': 0.245, 'DEP': 0.322, 't': -1.145, 'p': 0.256, 'p_clean': 0.834}
      Outcome under the main reading (anatomical route): not reproduced
##### 50 code ['claim:s1-rfr-cerebellum-ic2-ic20'] id=c046 Variant without a shift, anatomical route: {'HC': 0.184, 'DEP': 0.21, 't': -0.611, 'p': 0.543, 'p_clean': 0.365}
      Outcome under the main reading (anatomical route): not reproduced
##### 53 code ['claim:s1-dmn-language-ic11-ic17'] id=c049 Variant without a shift, anatomical route: {'HC': -0.05, 'DEP': 0.098, 't': -2.582, 'p': 0.012, 'p_clean': 0.029}
      Outcome under the main reading (anatomical route): not reproduced
##### 56 code ['claim:s1-visual-language-ic5-ic17'] id=c052 Variant without a shift, anatomical route: {'HC': 0.158, 'DEP': -0.04, 't': 2.545, 'p': 0.013, 'p_clean': 0.016}
      Outcome under the main reading (anatomical route): partially reproduced
      print("Outcome under the main reading:", rank.outcome[0])
 
[... 221 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/cells.py 167-175 | head -c 28000
```

```
##### 167 code ['claim:s2-symptoms-improve-both-conditions'] id=c163
from scipy import stats
rows = []
for g, scales in (("NT", ("BDI", "ZSRDS")), ("TR", ("BDI", "ZSRDS", "MADRS")), ("CBT", ("BDI", "ZSRDS", "MADRS")), ("NFB", ("BDI", "ZSRDS", "MADRS"))):
    t = people2[people2.group.isin(GROUPS[g])]
    for s in scales:
        x = t[[rsn.SCORE[s] + "_ses-pre", rsn.SCORE[s] + "_ses-post"]].dropna().values
        d = x[:, 1] - x[:, 0]
        h = stats.t.ppf(0.975, len(d) - 1) * d.std(ddof=1) / np.sqrt(len(d))
        rows.append((g, s, len(d), x[:, 0].mean(), x[:, 1].mean(), d.mean(), d.mean() - h, d.mean() + h, int((d < 0).sum())))
d = pd.DataFrame(rows, columns=["group", "scale", "n", "first", "second", "change", "low95", "high95", "improved"])
print(d.round(2).to_string(index=False))
nt, tr = d[d.group == "NT"].change < 0, d[d.group == "TR"].change < 0
print("Outcome:", R if nt.all() and tr.all() else P if (nt.any() and tr.any()) or nt.all() or tr.all() else N)
  >>> group scale  n  first  second  change  low95  high95  improved
   NT   BDI 14  18.36   14.21   -4.14  -9.05    0.77        10
   NT ZSRDS 14  44.57   41.29   -3.29  -8.05    1.48        10
   TR   BDI 11  25.91   15.82  -10.09 -18.28   -1.90         9
   TR ZSRDS 10  51.50   47.20   -4.30  -9.54    0.94         8
   TR MADRS  9  28.67   15.67  -13.00 -17.30   -8.70         9
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/cells.py 176-178; date -u; grep -n "severity\|findings\|assumed" schemas/*.json 2>/dev/null | head -30; ls tools; grep -ln "Round 2" attempts/*.yaml | head -3; cat .github/workflows/*.yml | grep -n "seed-outputs\|executed/" | head
```

```
##### 176 markdown  id=098c1a7f
## What the outcomes rest on


##### 177 code  id=5270b9a6
log = pd.DataFrame(rsn.LOG).fillna("")
short = {R: "yes", P: "partly", N: "no"}
print("Outcome of each pair and correlation claim (yes reproduced, partly partially, no not reproduced). 'main' is the outcome given; the others change one choice.")
print(log.replace(short).to_string(index=False))
for col, base in (("direct", "main"), ("any match", "main"), ("fair only", "main"), ("exact p", "main"), ("any match, direct", "direct"), ("exact p, direct", "direct")):
    x = log[(log[col] != "") & (log[col] != log[base])]
    print(f"{col} differs from {base}:", {a: f"{short[b]} to {short[c]}" for a, b, c in zip(x.claim, x[base], x[col])})
  >>> Outcome of each pair and correlation claim (yes reproduced, partly partially, no not reproduced). 'main' is the outcome given; the others change one choice.
                      claim   main direct any match any match, direct fair only fair only, direct exact p exact p, direct
               study 1, 1-9     no     no        no                no        no                no                        
              study 1, 1-16     no     no        no                no        no                no                        
              study 1, 9-16     no     no        no                no        no                no                        
             study 1, 11-13     no    yes        no               yes        no                no                        
               study 1, 5-8     no     no        no                no        no                no                        
              study 1, 2-20     no     no        no                no        no                no                        
[... 222 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 90,130p claims/bezmaternykh-2021.yaml; f=$(grep -ln "Round 2\|^  findings:" attempts/*.yaml | head -1); echo $f; grep -n -B3 -A25 "^  findings:" $f | head -60
```

```
#    (b) of the functional images directly.
# O3 ICA settings. ICASSO's number of runs, the data reduction steps, the version of
#    back-reconstruction and the form of intensity normalization are not given. (a) GIFT 3.0a
#    defaults; no other value has support in the text. Study 2 has one set of 17 components, so
#    both sessions of all 29 patients enter one ICA. The random start is a standard choice, but
#    the result can depend on it, so it is run under the protocol's seeds.
# O4 Tissue rule. Neither the masks nor the treatment of sign is given. (a) Signed correlations,
#    as the words "more than" read; (b) absolute correlations. Neither reproduces Table 2 fully.
#    IC6, IC12 and IC19 were rejected although their signed grey matter value is the largest.
#    IC17 was accepted although its absolute white matter value (0.19) exceeds its grey matter
#    value (0.15), and IC13 although its absolute CSF value (0.02) exceeds its grey matter value
#    (0.01). In Table 5, where all values are positive and the readings agree, IC6 was rejected
#    although its grey matter value (0.24) is the largest. By the printed values the rule accepts
#    14 components in study 1 under (a), IC14 aside, and 14 in study 2, not 11 and 13. The
#    components of M6 are used for the pair claims whatever this rule gives.
# O5 Matching. The paper gives no rule for two components that match one description, or one that
#    matches none. (a) The best template correlation, with the anatomy of M6 deciding between
#    candidates; (b) template correlation alone. IC14 and IC17 of study 2 have no template, so
#    only the anatomy can find them.
# O6 Lag and filter. The largest time shift, the step (whole TRs or finer) and any temporal filter
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "sha\|hash\|stamp\|fresh\|markdown" tools/entry.py | head -40; python3 -c "import yaml,ruamel.yaml" ; ls ~/.cache 2>/dev/null; ls executed/bezmaternykh-2021 -la; git log --stat -1 | tail -15
```

```
25:`run` builds a fresh virtual environment from the lock file and executes each
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
31:a hash of everything the run read (`hash` prints it) and of each executed
33:so, without executing anything; --fresh executes all the same.
37:markdown cell that begins "**Result:" and everything from the "## Summary"
68:STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
432:            # claims file is shared, and an earlier attempt may predate the claim's `elsewhere`.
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
611:        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat transcripts/bezmaternykh-2021/verifier-1-report.md; sed -n 415,508p schemas/attempt.schema.json; grep -n "11-17\|11–17" -A12 paper/*.txt | head -60; sed -n 633,692p tools/entry.py; grep -n "def cmd_check\|round\|verifications\|assumed" tools/entry.py | head -40
python3 - <<'E'
import yaml
s=open('attempts/bezmaternykh-2021-01.yaml').read(); d=yaml.safe_load(s)
for w in (105,108,110,112,115):
    print(w, yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)==s)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit1.py <<'E'
import json
P='entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb'
raw=open(P).read(); nb=json.loads(raw)
fmt=[(i,a,t) for i in (1,2) for a in (True,False) for t in ('','\n') if json.dumps(nb,indent=i,ensure_ascii=a)+t==raw]
print(fmt); assert fmt
by={c['id']:c for c in nb['cells']}
def rep(cid,a,b):
    s=''.join(by[cid]['source']); assert s.count(a)==1,(cid,s.count(a),a[:50]); by[cid]['source']=s.replace(a,b).splitlines(True)
rep('c011','same_voxels = bool((np.asarray(x.dataobj[..., ::20]) == np.asarray(y.dataobj[..., ::20])).all())','a, b = np.asarray(x.dataobj), np.asarray(y.dataobj)\n    same_voxels = a.shape == b.shape and bool((a == b).all())')
rep('c011','voxels equal {same_voxels};','all voxels of all {a.shape[3]} volumes equal {same_voxels};')
rep('c019','    shown = []\n','    shown, heights = [], {}\n')
rep('c019','        ax.imshow(template["t1"][:, :, k].T, cmap="gray", origin="lower")\n        ax.imshow(np.ma.masked_less(vol[:, :, k].T, 1)','        heights[f"IC{ic}"] = z\n        ax.imshow(template["t1"][:, :, k].T, cmap="gray", origin="lower")\n        ax.imshow(np.ma.masked_less(vol[:, :, k].T, 1)')
rep('c019','values above 5 share the last colour")\ndef every_map','values above 5 share the last colour")\n    print("   slice shown, z in mm:", heights)\ndef every_map')
s=''.join(by['c049']['source'])
by['c049']['source']=(s+'''
# Table 3 prints 0.04 +/- 0.30 for the 21 HC, 0.18 +/- 0.34 for the 51 DEP, and t = -2.13
from scipy.stats import ttest_ind_from_stats
print("t from the paper's printed means and SDs of this pair:", {n: round(float(ttest_ind_from_stats(0.04, 0.30, 21, 0.18, 0.34, 51, equal_var=e).statistic), 2)
      for n, e in (("Student", True), ("Welch", False))}, "; printed t -2.13")''').splitlines(True)
s=''.join(by['c125']['source'])
by['c125']['source']=(s+'''
print("By tissue rule (O4), first with all other choices as in the main reading, then over the readings, (a):")
for h in ("signed", "absolute"):
    for r, name in (("t1", "anatomical route"), ("epi", "direct route")):
        q = c[(c.components == h) & (c.route == r)]
        print(f"  {h}, {name}: {q[(q.lag == rsn.MAIN_LAG) & (q.scale == 'r')].outcome_a.item()};", q.outcome_a.value_counts().to_dict())''').splitlines(True)
rep('c170','''for route in rsn.NORMS:
    corrected(route, "signed", rsn.MAIN_LAG, "r", show=True)''','''for how in ("signed", "absolute"):
    for route in rsn.NORMS:
        corrected(route, how, rsn.MAIN_LAG, "r", show=True)''')
rep('c170','print("Main reading under five seeds:"','''print("By tissue rule (O4), first with all other choices as in the main reading, then over the readings:")
for h in ("signed", "absolute"):
    for r, name in (("t1", "anatomical route"), ("epi", "direct route")):
        print(f"  {h}, {name}: {grid[r, h, rsn.MAIN_LAG, 'r', 'Student', 'anatomy']};", grid[r, h].value_counts().to_dict())
print("Main reading under five seeds:"''')
rep('5270b9a6','("exact p", "main"), ','("exact p", "main"), ("no shift", "main"), ')
rep('5270b9a6','("exact p, direct", "direct"))','("exact p, direct", "direct"), ("no shift, direct", "direct"))')
i,a,t=fmt[0]
open(P,'w').write(json.dumps(nb,indent=i,ensure_ascii=a)+t)

p='entries/bezmaternykh-2021/rsn.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r('''    """The outcome of `rule` in the main reading of each normalisation, and its counts over the readings."""''','''    """The outcome of `rule` in the main reading of each normalisation, its counts over the readings, and those by route."""''')
r('''    core = lab[(lab.seed == 0) & (lab.lag != "no shift")]
    return dict(zip(q.norm, q.outcome)), core.outcome.value_counts().to_dict()''','''    core = lab[(lab.seed == 0) & (lab.lag != "no shift")]
    return dict(zip(q.norm, q.outcome)), core.outcome.value_counts().to_dict(), {n: core[core.norm == n].outcome.value_counts().to_dict() for n in NORMS}


def _unshifted(lab):
    """The outcome of each normalisation without a time shift, all else as in the main reading. A variant (O6), not a reading."""
    q = main(lab[lab.lag == "no shift"].assign(lag=MAIN_LAG))
    if "clean" in q:
        q = q[~q.clean]
    return dict(zip(q.norm, q.outcome))''')
r('''            o, c = _routes(*(lambda a, b: (a, by, b))(*judged(d, use)))
            print(f"{words}: anatomical route {o['t1']}; direct route {o['epi']}; over the readings {c}")''','''            o, c, w = _routes(*(lambda a, b: (a, by, b))(*judged(d, use)))
            print(f"{words}: anatomical route {o['t1']}; direct route {o['epi']}; over the readings {c}; anatomical {w['t1']}, direct {w['epi']}")''')
r('''        o, c = _routes(*(lambda a, b: (a, by, b))(*judged(e, ok)))''','''        o, c, _ = _routes(*(lambda a, b: (a, by, b))(*judged(e, ok)))''')
r('''    LOG.append(row)
    return lab''','''    o = _unshifted(lab)
    print(f"Without a time shift (a variant, not among the readings): anatomical route {o['t1']}; direct route {o['epi']}")
    row["no shift"], row["no shift, direct"] = o["t1"], o["epi"]
    LOG.append(row)
    return lab''')
open(p,'w').write(s)
E
python3 $TMPDIR/edit1.py && git diff --stat && ls -la executed/bezmaternykh-2021/.venv/bin/python && executed/bezmaternykh-2021/.venv/bin/python -c "import ants" ; cat .gitignore | head -20
```

```
[(1, False, '\n')]
 .../reproduce_bezmaternykh_2021.ipynb              | 33 ++++++++++++++++------
 entries/bezmaternykh-2021/rsn.py                   | 21 ++++++++++----
 2 files changed, 41 insertions(+), 13 deletions(-)
lrwxrwxrwx 1 runner runner 54 Dec 31 19:21 executed/bezmaternykh-2021/.venv/bin/python -> /opt/hostedtoolcache/Python/3.13.18/x64/bin/python3.13
__pycache__/
*.pyc
.ipynb_checkpoints/
.venv/
.DS_Store
executed/
site/
paper/
targets/local.json

# The protocol, laid over the checkout from encore-protocol at the version protocol.lock names
# (tools/protocol.sh). A file the protocol adds needs a line here; CI checks that laying it leaves the checkout clean.
/.protocol/
/docs/agents/
/docs/archives.md
[... 5 more lines not kept]
```

**Agent**

Code edits are in. A run takes about 56 minutes, so I'll do one cached development run first to get the new numbers. Then I'll write the text and do the final clean run.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev.py <<'E'
import json,os,sys,pickle,io,contextlib,time,traceback
if __name__=='__main__':
    R0=os.getcwd(); T=os.environ['TMPDIR']
    sys.path.insert(0,R0+'/entries/bezmaternykh-2021')
    import matplotlib; matplotlib.use('Agg')
    nb=json.load(open('entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb'))
    g={'__name__':'nb'}; pk=T+'/ica.pkl'; have=os.path.exists(pk)
    log=open(T+'/dev.txt','w')
    for n,c in enumerate(nb['cells']):
        if c['cell_type']!='code': continue
        src=''.join(c['source']); cid=c['id']
        b=io.StringIO(); t=time.time()
        try:
            with contextlib.redirect_stdout(b):
                if have and cid=='c003':
                    g['done'],g['_ica']=pickle.load(open(pk,'rb'))
                elif have and cid=='c016':
                    i=src.index('people = {1'); j='import zlib\n'
                    g['ica']=g['_ica']; exec(src[i:],g)
                elif have and cid in('1df80f63','c010'): pass
                else: exec(src,g)
        except Exception: b.write(traceback.format_exc())
        log.write(f'##### {n} {cid} ({time.time()-t:.0f}s)\n{b.getvalue()}\n'); log.flush()
        if cid=='c016' and not have:
            for x in g['done'].values():
                for v in x['data'].values():
                    v.pop('U',None); v['mask']=None
            pickle.dump((g['done'],g['ica']),open(pk,'wb'))
            print('cached',time.time()-t)
E
date -u; executed/bezmaternykh-2021/.venv/bin/python $TMPDIR/dev.py 2>&1 | tail -20; date -u; grep -n Traceback -A15 $TMPDIR/dev.txt | head -40; ls -la $TMPDIR
```

```
<persisted-output>
Output too large (60.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aabdcd77-4a80-4b49-8d35-f87a7dd1ee24/tool-results/bfmgsylt8.txt

Preview (first 2KB):
Thu Dec 31 21:00:14 UTC 2026
cached 322.99476146698
Thu Dec 31 21:56:40 UTC 2026
total 4294032
drwx------  3 runner runner       4096 Dec 31 20:58 -home-runner-work--temp
drwx------  3 runner runner       4096 Dec 31 20:58 -home-runner-work-encore-registry-encore-registry
drwx------  6 runner runner      40960 Dec 31 21:53 .
drwxrwxrwt 17 nobody nogroup      4096 Dec 31 21:39 ..
drwxr-xr-x  2 runner runner         40 Dec 31 21:00 bash-edit-diff
-rw-r--r--  1 runner runner        238 Dec 31 20:58 cells.py
-rw-r--r--  1 runner runner       1431 Dec 31 21:00 dev.py
-rw-r--r--  1 runner runner     157599 Dec 31 21:56 dev.txt
-rw-r--r--  1 runner runner        403 Dec 31 20:58 dump.py
-rw-r--r--  1 runner runner       5146 Dec 31 21:00 edit1.py
-rw-r--r--  1 runner runner     258197 Dec 31 20:58 ex.txt
-rw-r--r--  1 runner runner  680283827 Dec 31 21:53 ica.pkl
[... 16 more lines not kept]
```

**Agent**

The development run finished with no errors and its decompositions are cached, so later checks take seconds. Here are the new outputs.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "Without a time shift\|slice shown\|voxels of all\|t from the paper\|By tissue\|^  signed\|^  absolute\|differs from\|min since\|Traceback\|^#####" dev.txt | cut -c1-330; grep -n "signed$\|absolute$" -A13 dev.txt | tail -62; grep -n "Counting every match" dev.txt | grep partially
cd - >/dev/null
# compare old numbers with new
python3 - <<'E'
import os,re
T=os.environ['TMPDIR']
old=set(l.replace('  >>> ','').strip() for l in open(T+'/ex.txt')); 
for l in open(T+'/dev.txt'):
    s=l.strip()
    if s and s not in old and not s.startswith(('#####','Without a time','Counting')): print('NEW',s[:200])
E
```

```
<persisted-output>
Output too large (44.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aabdcd77-4a80-4b49-8d35-f87a7dd1ee24/tool-results/bbm9nqbug.txt

Preview (first 2KB):
1:##### 1 c001 (8s)
4:##### 3 c003 (2803s)
10:104 runs preprocessed, 46.8 min since the start
12:##### 5 c005 (0s)
37:##### 6 c006 (0s)
46:##### 9 1df80f63 (0s)
66:##### 11 c009 (0s)
73:##### 12 c010 (79s)
83:##### 13 c011 (6s)
84:ds002748 sub-41 and ds003007 sub-24 first session: all voxels of all 100 volumes equal True; image centre moved by [-0.1  0.4 -0.2] mm; rotated by 0.3 degrees
85:ds002748 sub-40 and ds003007 sub-25 first session: all voxels of all 100 volumes equal True; image centre moved by [ 0.   0.1 -0.2] mm; rotated by 0.0 degrees
87:##### 14 c012 (0s)
90:##### 15 c013 (0s)
112:##### 16 c014 (1s)
117:##### 18 c016 (322s)
126:53.7 min since the start
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; awk '/^#####/{h=$0} /Without a time shift/{l=$0; sub(/.*readings\): /,"",l); print h" | "l}' dev.txt
grep -n "t from the paper\|differs from\|min since\|Traceback" dev.txt
```

```
##### 35 c031 (1s) | anatomical route not reproduced; direct route not reproduced
##### 38 c034 (1s) | anatomical route not reproduced; direct route not reproduced
##### 41 c037 (1s) | anatomical route not reproduced; direct route not reproduced
##### 44 c040 (1s) | anatomical route partially reproduced; direct route reproduced
##### 47 c043 (1s) | anatomical route not reproduced; direct route partially reproduced
##### 50 c046 (1s) | anatomical route not reproduced; direct route not reproduced
##### 53 c049 (1s) | anatomical route partially reproduced; direct route not reproduced
##### 56 c052 (1s) | anatomical route partially reproduced; direct route not reproduced
##### 64 c060 (1s) | anatomical route partially reproduced; direct route not reproduced
##### 74 c070 (0s) | anatomical route not reproduced; direct route not reproduced
##### 77 c073 (0s) | anatomical route not reproduced; direct route not reproduced
##### 80 c076 (0s) | anatomical route not reproduced; direct route not reproduced
##### 83 c079 (0s) | anatomical route not reproduced; direct route not reproduced
##### 86 c082 (0s) | anatomical route not reproduced; direct route not reproduced
##### 89 c085 (0s) | anatomical route not reproduced; direct route reproduced
##### 92 c088 (0s) | anatomical route partially reproduced; direct route not reproduced
##### 95 c091 (0s) | anatomical route not reproduced; direct route not reproduced
##### 98 c094 (0s) | anatomical route not reproduced; direct route not reproduced
##### 101 c097 (0s) | anatomical route not reproduced; direct route not reproduced
##### 104 c100 (0s) | anatomical route partially reproduced; direct route reproduced
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; awk '/^#####.*c125/{p=1} /^#####.*c128/{p=0} p' dev.txt; awk '/^#####.*c170/{p=1} /^#####.*5270/{p=0} p' dev.txt; awk '/^#####.*c079 /{p=1} /^#####.*c082/{p=0} p' dev.txt | tail -8; grep "Counting every match.*partially" dev.txt
```

```
##### 129 c125 (2s)
route components lag scale  pairs  NT_significant  NT_rise  TR_significant  TR_rise  in_both            outcome_a            outcome_b
   t1     signed 3 s     r     28               3        1               1        0        0 partially reproduced partially reproduced
   t1   absolute 3 s     r     28               1        1               1        0        0       not reproduced       not reproduced
   t1    matched 3 s     r     78               6        2               4        2        0 partially reproduced partially reproduced
  epi     signed 3 s     r     21               0        0               3        3        0 partially reproduced partially reproduced
  epi   absolute 3 s     r     10               0        0               1        1        0 partially reproduced partially reproduced
  epi    matched 3 s     r     78               1        0               6        4        0           reproduced partially reproduced
Over 56 readings, (a): {'partially reproduced': 33, 'not reproduced': 14, 'reproduced': 9} (b): {'partially reproduced': 32, 'reproduced': 12, 'not reproduced': 12}
Main reading under five seeds: ['partially reproduced', 'partially reproduced', 'partially reproduced', 'partially reproduced', 'partially reproduced']
Pairs expected by chance at p < 0.05: 1.4
Outcome under the main reading: partially reproduced
By tissue rule (O4), first with all other choices as in the main reading, then over the readings, (a):
  signed, anatomical route: partially reproduced; {'partially reproduced': 9, 'reproduced': 4, 'not reproduced': 1}
  signed, direct route: partially reproduced; {'partially reproduced': 12, 'reproduced': 2}
  absolute, anatomical route: not reproduced; {'not reproduced': 8, 'partially reproduced': 5, 'reproduced': 1}
  absolute, direct route: partially reproduced; {'partially reproduced': 7, 'not reproduced': 5, 'reproduced': 2}

##### 174 c170 (32s)
t1 signed
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
T=os.environ['TMPDIR']
old=set(l.replace('  >>> ','').rstrip().strip() for l in open(T+'/ex.txt'))
for l in open(T+'/dev.txt'):
    s=l.strip()
    if s and s not in old and not s.startswith(('#####','Without a time','Counting')): print('NEW',s[:170])
E
```

```
NEW 20 of 104 runs, 9.0 min
NEW 40 of 104 runs, 18.4 min
NEW 60 of 104 runs, 27.7 min
NEW 80 of 104 runs, 36.1 min
NEW 100 of 104 runs, 45.1 min
NEW 104 runs preprocessed, 46.8 min since the start
NEW ds002748 sub-41 and ds003007 sub-24 first session: all voxels of all 100 volumes equal True; image centre moved by [-0.1  0.4 -0.2] mm; rotated by 0.3 degrees
NEW ds002748 sub-40 and ds003007 sub-25 first session: all voxels of all 100 volumes equal True; image centre moved by [ 0.   0.1 -0.2] mm; rotated by 0.0 degrees
NEW t1, 72 sessions, 20 components, 198971 voxels in the mask, 1.1 min
NEW epi, 72 sessions, 20 components, 221477 voxels in the mask, 1.2 min
NEW epi, 58 sessions, 17 components, 220999 voxels in the mask, 1.0 min
NEW study 2, epi: weakest match of a component's map between the claim's seed and each seed [1. 1. 1. 1. 1.] | lowest stability index [0.85, 0.96, 0.96, 0.8, 0.85]
NEW 53.7 min since the start
NEW 9          16     0.56       True              left frontoparietal        0.56       0.76       NaN   True                 16
NEW 16         15     0.13       True                              DMN        0.13       0.57      0.05  False                 14
NEW 13          2     0.32       True               sensorimotor        0.32       0.66      0.13   True                  2
NEW 5           5     0.55       True                     audial        0.55       0.69       NaN   True                  5
NEW 7           6     0.53       True       right frontoparietal        0.53       0.71       NaN   True                  6
NEW 9           8     0.10       True             lateral visual        0.10       0.59       NaN  False                  8
NEW 10         11     0.53       True                        DMN        0.53       0.75      0.46   True                 11
[... 223 more lines not kept]
```

**Agent**

The numbers match the previous run except for last-digit jitter in a few p-values. Before editing the text I'll check two paper passages and find every quoted number that jitter could break.

**Agent calls Bash**

```bash
grep -n -i "grey matter\|gray matter" paper/*.txt | cut -c1-500 | head; grep -n "Table 5" -A75 paper/*.txt | grep -n -i "14\|17\|none\|–$\|caption" | head -20
python3 - <<'E'
import json,re,os
T=os.environ['TMPDIR']
def nums(t): return [m for m in re.findall(r'(?<![\w.])-?\d+\.\d+(?:e-?\d+)?',t)]
nb=json.load(open('entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb'))['cells']
new=re.split(r'(?m)^(?=##### \d+ )',open(T+'/dev.txt').read())[1:]
new={int(p.split()[1]):p for p in new}
old={}
for i,c in enumerate(json.load(open('executed/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb'))['cells']):
    if c['cell_type']=='code': old[i]=''.join(''.join(o.get('text') or o.get('data',{}).get('text/plain','')) for o in c['outputs'])
last=None
for i,c in enumerate(nb):
    s=''.join(c['source'])
    if c['cell_type']=='code': last=i
    elif s.startswith('**Result'):
        for lab,out in (('old',old[last]),('new',new[last]+(new.get(last-3,'') if 0 else ''))):
            have=[float(x) for x in nums(out)]
            bad=[]
            for x in nums(s):
                d=len(x.split('.')[1]); v=float(x)
                if not any(abs(abs(h)-abs(v))<=0.5*10**-d+1e-9 for h in have): bad.append(x)
            if bad: print(i,lab,bad)
E
grep -n "result is the same" entries/bezmaternykh-2021/*.ipynb | cut -c1-60 | head -20; grep -c "result is the same" attempts/bezmaternykh-2021-01.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; for c in c060 c064 c133 c136 c148 c151 c145; do awk -v c=$c '/^#####/{p=($3==c)} p' dev.txt | grep -v "Range of r over" | cut -c1-240 | head -24; done
python3 cells.py 62 65 68 69 135 138 141 147 150 153 156 159 | cut -c1-2600
```

```
##### 64 c060 (1s)
norm  clean  pair score kind  n  paper       r      p  recovered   raw   hit  close
  t1  False   1-9 ZSRDS None 64  0.273  0.1233 0.3318       True False False  False
  t1  False  9-16 ZSRDS None 64  0.296  0.3105 0.0125       True  True  True   True
  t1  False  1-16 ZSRDS None 64 -0.129 -0.0607 0.6338       True False False   True
  t1  False   5-8 ZSRDS None 64  0.116  0.0273 0.8307       True False False   True
  t1  False 11-13 ZSRDS None 64  0.196  0.0787 0.5365       True False False   True
  t1   True   1-9 ZSRDS None 59  0.273  0.0964 0.4678       True False False  False
  t1   True  9-16 ZSRDS None 57  0.296  0.3122 0.0180       True  True  True   True
  t1   True  1-16 ZSRDS None 60 -0.129 -0.0522 0.6922       True False False   True
  t1   True   5-8 ZSRDS None 56  0.116 -0.0288 0.8329       True False False   True
  t1   True 11-13 ZSRDS None 57  0.196  0.0585 0.6658       True False False   True
 epi  False   1-9 ZSRDS None 64  0.273  0.1260 0.3212       True False False  False
 epi  False  9-16 ZSRDS None 64  0.296  0.3151 0.0112       True  True  True   True
 epi  False  1-16 ZSRDS None 64 -0.129 -0.0489 0.7010       True False False   True
 epi  False   5-8 ZSRDS None 64  0.116  0.1237 0.3302       True False False   True
 epi  False 11-13 ZSRDS None 64  0.196  0.2457 0.0503       True False False   True
 epi   True   1-9 ZSRDS None 59  0.273  0.1111 0.4021       True False False  False
 epi   True  9-16 ZSRDS None 55  0.296  0.2844 0.0353       True  True  True   True
 epi   True  1-16 ZSRDS None 57 -0.129 -0.0300 0.8245       True False False   True
[... 160 more lines not kept]
```

**Agent**

Now the text edits, applied to the notebook conclusions and the record's notes together so they stay in step.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import json,yaml,textwrap
P='entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb'; A='attempts/bezmaternykh-2021-01.yaml'; RM='entries/bezmaternykh-2021/README.md'
nb=json.load(open(P)); rec=yaml.safe_load(open(A)); cells=nb['cells']
out={o['claim']:o for o in rec['outcomes']}
concl={}
for i,c in enumerate(cells):
    for t in c['metadata'].get('tags',[]):
        if t.startswith('claim:'): concl[t[6:]]=next(x for x in cells[i+1:] if ''.join(x['source']).startswith('**Result'))
def sub(s,a,b,w): assert s.count(a)==1,(w,s.count(a),a); return s.replace(a,b)
def both(cl,a,b):
    c=concl[cl]; c['source']=sub(''.join(c['source']),a,b,cl+' nb').splitlines(True)
    out[cl]['notes']=sub(out[cl]['notes'],a,b,cl+' rec')
def after(cl,last,extra): both(cl,last,last+' '+extra)
NS='Without a time shift, which the claims file keeps as a variant and not a reading, '

after('s1-components','among them the anatomical route that the pair claims use.','They would give partially reproduced, so this outcome rests on the direct route and the signed rule.')
after('s1-dmn-ecn-ic11-ic13','(no template; region r 0.23; by the direct route 0.32).',NS+'the anatomical route finds the difference too (p = 0.037, and 0.024 after the motion rule), with the DEP mean outside its tolerance, which would be partially reproduced.')
both('s1-dmn-language-ic11-ic17','On the printed means and SDs giving t near -1.7 where the paper prints -2.13, our t is nearer to the first.',
 'The means and SDs that the paper prints for this pair give t = -1.64 (Student) or -1.73 (Welch), not the -2.13 it prints, and our t is close to those two. '+NS+'the anatomical route gives p = 0.012, and 0.029 after the motion rule, which would be partially reproduced.')
both('s1-zsrds-dmn-lfr-combined','p = 0.630, N = 64','p = 0.63, N = 64'); both('s1-zsrds-dmn-lfr-combined','p = 0.537, N = 64','p = 0.54, N = 64')
both('s1-zsrds-dmn-lfr-combined','0.31 (p = 0.012), -0.05 (p = 0.701)','0.3 (p = 0.01), -0.05 (p = 0.70)')
both('no-result-survives-correction','0.1098 neurofeedback','0.11 neurofeedback')
both('no-result-survives-correction','which sets the bound as the criterion says.','which sets the bound as the criterion says, and so on the signed tissue rule (O4 a), which sets that number. With absolute correlations (O4 b) the anatomical route gives the same outcome (bound 0.05/21 in study 1) and the direct route gives reproduced (6 pairs in study 1 and 10 in study 2).')
same='and the result is the same.'
for cl,opp in (('s2-nt-ic3-ic17',0),('s2-nt-ic7-ic17',1),('s2-nt-ic10-ic14',1),('s2-tr-ic14-ic16',0),('s2-tr-ic15-ic17',1),('s2-cbt-ic14-ic16',0),('s2-cbt-ic15-ic17',0),('s2-nfb-ic13-ic14',1)):
    both(cl,same,'and the outcome is the same, though the change there has the opposite sign.' if opp else 'and the outcome is the same.')
IC3='(template r 0.28, paper 0.36; by the direct route 0.15).'
loc='Its slice with the most voxels is at z = -22 mm, at the edge of the occipital lobe and the cerebellum.'
after('s2-tr-ic1-ic3',IC3,loc+' '+NS+'the anatomical route gives p = 0.065, which would be not reproduced, and the direct route still gives reproduced.')
after('s2-cbt-ic1-ic3',IC3,loc)
for cl,a,b,p,d in (('s2-tr-ic5-ic13','-0.12','0.04','0.015','gives not reproduced'),('s2-cbt-ic5-ic13','-0.13','0.04','0.016','gives reproduced')):
    both(cl,'in every reading with detrending, and its matches','in every reading with detrending and in none without it, and its matches')
    both(cl,'The anatomical route does not find it in any.','The anatomical route does not find it in any of its readings. '+NS+f'it does find a rise ({a} to {b}, p = {p}), with means outside tolerance, which would be partially reproduced, and the direct route {d}.')
after('s2-nt-baseline-correlations','are not tests of the paper\'s pairs.',NS+'the main reading would give partially reproduced.')
after('s2-tr-change-correlations','so 10-12 with MADRS is not a test of the paper\'s pair.',NS+'the main reading would give partially reproduced.')
after('s2-decrease-untreated-increase-treated','so they say little about direction.','The outcome depends on the tissue rule. With absolute correlations (O4 b), all else as in the main reading, one pair changes in each group, rising in the untreated and falling in the treated one, which gives not reproduced. By the direct route both rules give partially reproduced.')

# ---- notebook text
by={c['id']:c for c in cells}
def md(cid,a,b): by[cid]['source']=sub(''.join(by[cid]['source']),a,b,cid).splitlines(True)
md('c000','signed tissue correlations (O4 a), and the best\n   match by template and anatomy (O5 a), the first-listed readings.','signed tissue correlations (O4 a), and the best\n   match by template and anatomy (O5 a), the first-listed readings. The signed tissue rule decides which components are accepted, and so how many pairs are\n   tested. Three outcomes rest on it, `s1-components`, `s2-decrease-untreated-increase-treated` and `no-result-survives-correction`. The first is judged, as its\n   criterion says, on whether any one reading matches, and the one that does uses the direct normalisation, not that of point 1.')
md('c007','leaving it out changes no significance in study 1 (shown after the pair claims)','leaving it out changes the significance of none of the eight pairs of Table 3 (shown after the pair claims)')
S='c172'
md(S,'marks an outcome that differs between readings of a detail the paper leaves open.','marks an outcome that differs between readings of a detail the paper leaves open, or that would without the rule on recovered components.')
md(S,'| `s1-components` | reproduced |','| `s1-components` | reproduced (assumption) |')
md(S,'components after treatment is found by both routes, though our occipital pole component is a weak match.','components after treatment is found by both routes, though our occipital pole component is a weak match, and it needs detrending.')
md(S,'The number of significant pairs is at or little above what chance gives.','The number of significant pairs is small. In study 1 it is 4 in the main reading, where chance gives 1.8, and at most 8, for the matched components by the direct\nroute, where chance gives 2.8. In study 2 it is 3 in the untreated and 1 in the treated group, where chance gives 1.4 in each.')
md(S,'- The Stanford maps are not served any more, so IC11 and IC17 of study 1, and IC14 and IC17 of study 2, are matched by region alone.','- IC11 and IC17 of study 1 are matched by region alone, because the Stanford maps the paper names them by are not served any more. So are IC14 and IC17 of study 2,\n  because the paper\'s Table 5 gives no match for them.')
md(S,'''The normalisation route alone decides three claims, `s1-dmn-ecn-ic11-ic13`,
  `s2-tr-ic5-ic13` and `s2-cbt-ic5-ic13`, which the direct route reproduces. By that route `s1-visual-language-ic5-ic17` would be not reproduced.''','''With the other choices of the main reading kept, the normalisation route changes
  five outcomes. The direct route reproduces `s1-dmn-ecn-ic11-ic13`, `s2-tr-ic5-ic13` and `s2-cbt-ic5-ic13`, all three only with detrending and the first only when anatomy is used
  in the matching. It takes `s1-visual-language-ic5-ic17` from partially to not reproduced, and `s2-nfb-baseline-correlations` from not to partially reproduced.
- The tissue rule compares signed correlations, which is assumed too. With absolute ones `s2-decrease-untreated-increase-treated` would be not reproduced in the main reading, and
  `s1-components` would be partially reproduced.
- The claims file keeps the correlation without a time shift as a variant, since the paper used a shift. It would change seven outcomes of the main reading. `s2-tr-ic1-ic3` would be
  not reproduced, and `s1-dmn-ecn-ic11-ic13`, `s1-dmn-language-ic11-ic17`, `s2-tr-ic5-ic13`, `s2-cbt-ic5-ic13`, `s2-nt-baseline-correlations` and `s2-tr-change-correlations` would be
  partially reproduced.''')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')

# ---- record: assumptions and findings
c=out['s1-components']; c2={}
for k,v in c.items():
    if k=='notes': c2['assumed']=True
    c2[k]=v
c.clear(); c.update(c2)
c['notes']+=' The readings of the open details differ, so the outcome rests on the assumptions below, and the authors are asked about them in the findings.'
c['deviations'].insert(1,'Assumed, for this claim, normalisation of the functional images directly (O2 b) and tissue correlations compared with their sign (O4 a). The criterion asks that one reading match, and this is the one of four that does. The other three give partially reproduced. The pair claims use the anatomical route.')
base='Assumed, tissue correlations compared with their sign (O4 a), as the words "more than" read in "Components correlating with mask of either white matter or cerebrospinal fluid more than with one of grey matter were considered as artifacts" (Methods 2.3). The paper does not say how sign was treated. '
def addafter(cl,txt):
    d=out[cl]['deviations']; i=max(k for k,x in enumerate(d) if x.startswith('Assumed,')); d.insert(i+1,txt)
addafter('s2-decrease-untreated-increase-treated',base+'The rule sets which pairs are tested. With absolute correlations (O4 b) the main reading gives not reproduced.')
addafter('no-result-survives-correction',base+'The rule sets the number of pairs, and so the bound. With absolute correlations (O4 b) the main reading keeps the outcome and the direct route gives reproduced.')
F=rec['findings']
def f(n,a,b): F[n-1]['statement']=sub(F[n-1]['statement'],a,b,n)
f(2,'Someone who pools the two counts these people twice.','Someone who pools the two counts these people twice. The rating is major and not critical because each dataset is correct when used alone.')
f(3,'have the same voxels but different position headers','have the same values in every voxel of every volume but different position headers')
n=next(i for i,x in enumerate(F,1) if 'Which tissue masks were used' in x['statement'])
f(n,'where the paper has 11 and 13.','where the paper has 11 and 13. Signed correlations were assumed. With absolute ones the claim that changes are mostly falls without treatment and mostly rises with it would be not reproduced in the main reading.')
n=next(i for i,x in enumerate(F,1) if 'Can the group maps' in x['statement'])
f(n,'were not recovered here (best matches correlate at 0.02 or less with the template or the described region).','were not recovered through the anatomical image, the route of the main reading (best matches correlate at 0.02 or less with the template or the described region). By the direct route IC12 was not recovered either, and IC14 and IC17 have only weak counterparts (0.21 and 0.15 with the described region).')
yaml.safe_dump(rec,open(A,'w'),sort_keys=False,width=105,allow_unicode=True)

# ---- README, entry.yaml
s=open(RM).read()
s=sub(s,'''"On an assumption" marks
an outcome that differs between readings of a detail the paper leaves open.''','''"On an assumption" marks
an outcome that differs between readings of a detail the paper leaves open, or that would without the rule
on recovered components given below.''','rm')
s=sub(s,'| `s1-components` | Reproduced |','| `s1-components` | Reproduced, on an assumption |','rm')
s=sub(s,'''Three of the paper's 13 components of
study 2 (IC12, IC14, IC17) were not recovered, and one more of study 2 (IC3) and two of the 11 of study 1
(IC11, IC16) have only poor counterparts.''','''Through the anatomical
image, the route of the main reading, three of the paper's 13 components of study 2 (IC12, IC14, IC17) were
not recovered, and one more of study 2 (IC3) and two of the 11 of study 1 (IC11, IC16) have only poor
counterparts. By the direct route IC12 was not recovered either, and IC14 and IC17 have weak counterparts.''','rm')
s=sub(s,'''Three outcomes (`s1-dmn-ecn-ic11-ic13`, `s2-tr-ic5-ic13`, `s2-cbt-ic5-ic13`) turn on whether images are
normalised through the anatomical image, as assumed, or directly, which reproduces them.''','''Three outcomes (`s1-dmn-ecn-ic11-ic13`, `s2-tr-ic5-ic13`, `s2-cbt-ic5-ic13`) are not reproduced when images
are normalised through the anatomical image, as assumed, and are reproduced when they are normalised
directly, provided the time courses are detrended and, for the first, anatomy is used in the matching.
`s1-visual-language-ic5-ic17` and `s2-nfb-baseline-correlations` change with the route too.''','rm')
s=sub(s,'It takes about 50 minutes with four processes, most','It takes about an hour with four processes, most','rm')
open(RM,'w').write(s)
e='entries/bezmaternykh-2021/entry.yaml'; s=open(e).read(); open(e,'w').write(sub(s,'runtime_minutes: 50','runtime_minutes: 57','e'))
E
cp attempts/bezmaternykh-2021-01.yaml $TMPDIR/rec0.yaml; cp entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb $TMPDIR/nb1.ipynb
python3 $TMPDIR/edit2.py && git diff --stat -- entries attempts && python3 tools/entry.py check entries/bezmaternykh-2021; date -u
```

```
attempts/bezmaternykh-2021-01.yaml                 | 173 +++++++++++++--------
 entries/bezmaternykh-2021/README.md                |  20 ++-
 entries/bezmaternykh-2021/entry.yaml               |   2 +-
 .../reproduce_bezmaternykh_2021.ipynb              | 101 +++++++-----
 entries/bezmaternykh-2021/rsn.py                   |  21 ++-
 5 files changed, 199 insertions(+), 118 deletions(-)
0 error(s)
Thu Dec 31 21:58:34 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit3.py <<'E'
import json
P='entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb'; nb=json.load(open(P))
c=next(c for c in nb['cells'] if c['id']=='c172'); s=''.join(c['source'])
for a,b in ((', where chance gives 1.8, and at most 8, for the matched components by the direct\nroute, where chance gives 2.8. In study 2 it is 3 in the untreated and 1 in the treated group, where chance gives 1.4 in each.',
  ', where chance gives 1.8, and 8 for the matched components by the direct\nroute, where chance gives 2.8. In study 2 the main reading has 3 in the untreated and 1 in the treated group, where chance gives 1.4 in each.'),
 ('though our occipital pole component is a weak match, and it needs detrending.','though our occipital pole component is a weak match and, in the combined treatment group, the claim is reproduced only with detrending.'),
 ('the normalisation route changes\n  five outcomes.','the normalisation route changes\n  the outcomes of five pair and correlation claims.'),
 ('It would change seven outcomes of the main reading.','It would change the main reading\'s outcome of seven pair and correlation claims.')):
    assert s.count(a)==1,a; s=s.replace(a,b)
c['source']=s.splitlines(True); json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
python3 $TMPDIR/edit3.py
git diff -U0 -- entries/bezmaternykh-2021/*.ipynb entries/bezmaternykh-2021/README.md | grep '^+' | grep -n "—\|rather" ; rm -f $TMPDIR/tmp*.mat $TMPDIR/tmp*Warp.nii.gz
date -u; python3 tools/entry.py all entries/bezmaternykh-2021; date -u
```

```
Thu Dec 31 21:58:47 UTC 2026
Installed kernelspec registry-bezmaternykh-2021 in executed/bezmaternykh-2021/.venv/share/jupyter/kernels/registry-bezmaternykh-2021
0 error(s)
pass  reproduce_bezmaternykh_2021.ipynb  (3440 s)
Thu Dec 31 22:56:28 UTC 2026
```

**Agent**

The final run passed in 57 min. Now I'll check every conclusion's numbers and outcomes against the new outputs, and check the notes against the notebook.

**Agent calls Bash**

```bash
cat > $TMPDIR/verify.py <<'E'
import json,re,yaml
nb=json.load(open('executed/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb'))['cells']
rec=yaml.safe_load(open('attempts/bezmaternykh-2021-01.yaml')); O={o['claim']:o for o in rec['outcomes']}
txt=lambda c:''.join(''.join(o.get('text') or o.get('data',{}).get('text/plain','')) for o in c['outputs'])
nums=lambda t: re.findall(r'(?<![\w.])-?\d+\.\d+',t)
print('errors',[i for i,c in enumerate(nb) if c['cell_type']=='code' and any(o['output_type']=='error' for o in c['outputs'])])
for i,c in enumerate(nb):
    for t in c['metadata'].get('tags',[]):
        if not t.startswith('claim:'): continue
        cl=t[6:]; out=txt(c); s=''.join(next(x for x in nb[i+1:] if ''.join(x['source']).startswith('**Result'))['source'])
        head=re.match(r'\*\*Result: ([a-z ]+)\.\*\*',s).group(1).replace(' ','_')
        m=re.findall(r'Outcome(?: under the main reading(?: \(anatomical route\))?)?:\s*([a-z ]+)',out)
        ok=head==O[cl]['outcome'] and (not m or m[0].strip().replace(' ','_')==head)
        have=[abs(float(x)) for x in nums(out)]
        bad=[x for x in nums(s) if not any(abs(h-abs(float(x)))<=0.5*10**-len(x.split('.')[1])+1e-9 for h in have)]
        meas=[x for x in O[cl].get('measured',[]) if not any(abs(h-abs(x))<=0.006 for h in have) and x!=int(x)]
        body=s.split('** ',1)[1].strip(); note=O[cl]['notes']
        extra=[b for b in re.split(r'(?<=\.) (?=[A-Z])',body) if b not in note]
        if not ok or bad or meas or extra: print(cl,ok,head,m[:1],'nums',bad,'meas',meas,'notinnote',extra)
for i in (177,): print(txt(nb[i])[-1900:])
print([l for c in nb if c['cell_type']=='code' for l in txt(c).split('\n') if 'min since' in l or 'voxels of all' in l or 't from the paper' in l or 'slice shown' in l])
def sec(k): return next(txt(c) for c in nb if 'claim:'+k in c['metadata'].get('tags',[]))
for k in ('s2-decrease-untreated-increase-treated','no-result-survives-correction'): print(sec(k)[sec(k).index('By tissue'):][:620])
E
python3 $TMPDIR/verify.py; python3 tools/entry.py check entries/bezmaternykh-2021
```

```
errors []
s1-components True reproduced ['reproduced'] nums ['1.1', '0.53', '0.62'] meas [] notinnote []
s1-seven-pairs-five-after-motion True not_reproduced ['not reproduced'] nums ['0.05', '85.8', '6.3', '7.7', '4.5', '5.5'] meas [] notinnote []
s1-zsrds-dmn-lfr-combined True partially_reproduced ['partially reproduced'] nums ['0.57'] meas [] notinnote []
s2-components True partially_reproduced ['partially reproduced'] nums ['1.7', '1.3', '0.60'] meas [] notinnote []
s2-cbt-ic1-ic3 True partially_reproduced ['partially reproduced'] nums ['0.051'] meas [] notinnote []
s2-cbt-baseline-correlation True not_reproduced ['not reproduced'] nums ['0.00', '0.15'] meas [] notinnote []
s2-nfb-change-correlations True not_reproduced ['not reproduced'] nums ['0.0001'] meas [] notinnote []
s2-nfb-baseline-correlations True not_reproduced ['not reproduced'] nums ['0.0001', '0.0001', '0.01'] meas [] notinnote []
s2-nfb-smn-unrelated-to-outcome True not_reproduced ['not reproduced'] nums ['0.0001', '-0.87', '0.054'] meas [] notinnote []
s2-tr-baseline-correlations True not_reproduced ['not reproduced'] nums ['0.01', '0.55', '0.128'] meas [] notinnote []
s2-dmn-ecn-unrelated-to-outcome True not_reproduced ['not reproduced'] nums ['0.0001'] meas [] notinnote []
     no            partly       no           partly      no              no
       NFB, 13-14 unrelated     no     no                                                               no               no      no             yes
    TR, change correlations     no     no        no                no        no                no   partly           partly                        
  TR, baseline correlations     no     no    partly                no        no                no       no               no                        
TR and NFB, 11-16 unrelated     no     no                                                               no               no     yes              no
direct differs from main: {'study 1, 11-13': 'no to yes', 'study 1,
[... 24 more lines not kept]
```

**Agent**

Everything matches. The remaining flagged numbers are paper values, tolerances, or values printed in another cell. Now recording round 2.

**Agent calls Bash**

```bash
cat > $TMPDIR/round2.py <<'E'
import yaml
A='attempts/bezmaternykh-2021-01.yaml'; rec=yaml.safe_load(open(A))
assert len(rec['verifications'])==1
v1=rec['verifications'][0]
v1['reviewed']+=' In the reasons, B1 to B6 are problems 1 to 6 of that report. B1 is that several matched components are not the paper\'s, B2 that the normalisation reading decides three claims, B3 the Spearman tests with n = 3, B4 that exact p-values were not carried into outcomes, B5 the duplicate score rows, and B6 that the correction bound depends on the accepted count.'
ALL='I agree with all 47 stated outcomes.'
NOC='No change of outcome.'
dis='The two I disputed, `s2-nfb-baseline-correlations` and `s2-tr-baseline-correlations`, are now "not reproduced".'
omit='Omitted: with no time shift, the anatomical route gives '
nochange='The claims file makes zero shift a variant only, so no outcome changes.'
same=NOC+' The conclusion now says that the outcome, not the result, is the same by the direct route'
op=', and that the change there has the opposite sign.'
nos=' The outcome without a time shift is now printed for both routes, and the conclusion and notes give it.'
R={
's1-components':('Reproduced under one of four readings (cell 28), which the criterion allows. The other three give "partially", and all pair claims use one of those three. By the README\'s definition of "on an assumption" and the claims file\'s rule, it should be `assumed: true`, or the definition should exempt it.',
  NOC+' Marked `assumed: true`, with the direct normalisation and the signed tissue rule listed as its assumptions. The conclusion, README and Summary say so.'),
's2-tr-ic1-ic3':('Agreement with reservations. It rests on a weak IC3 (template r 0.28; 0.15 direct). In the cell 23 montage, its main slice is at z = -22, at the occipital-cerebellar edge. It holds only with detrending. Both limits are disclosed.',
  NOC+' The position of the slice is now printed and stated in the conclusion and notes. A new output shows that without a time shift the anatomical route would give not reproduced (p = 0.065) and the direct route reproduced, and this is stated too.'),
's2-cbt-ic1-ic3':('Agreement with reservations. It rests on a weak IC3 (template r 0.28; 0.15 direct). In the cell 23 montage, its main slice is at z = -22, at the occipital-cerebellar edge. The limit is disclosed.',
  NOC+' The position of the slice is now printed and stated in the conclusion and notes.'),
's2-dmn-ecn-unrelated-to-outcome':('Agreement with reservations. A literal result of the t approximation. With exact p it becomes reproduced on the main route (cell 161). This is stated.',NOC),
's2-cbt-no-change-correlations':('Agreement with reservations. A literal result of the t approximation. With exact p it becomes reproduced on the main route (cell 143). This is stated.',NOC),
'no-result-survives-correction':('Agreement with reservations. It depends on the number of accepted pairs. This is stated in the notes. The signed tissue rule (O4 a) should also be listed as an assumption, because it sets the pair count.',
  NOC+' The signed tissue rule is listed as an assumption. The notebook now prints the outcome by tissue rule, and the conclusion and notes give it (with absolute correlations the anatomical route keeps the outcome and the direct route gives reproduced).'),
's2-decrease-untreated-increase-treated':('One assumption is missing. The signed tissue rule (O4 a) decides the result. The absolute rule gives "not reproduced" on the anatomical route (cell 129), and neither the conclusion nor the notes say so.',
  NOC+' The signed tissue rule is listed as an assumption, the notebook prints the outcome by tissue rule, and the conclusion, notes and Summary say that the absolute rule gives not reproduced in the main reading.'),
's1-seven-pairs-five-after-motion':(ALL+' "The number of significant pairs is at or little above what chance gives" (Summary) is too strong. The main reading has 4 against 1.8. The direct matched set has 8 against 2.8 (cell 31).',
  NOC+' The Summary now gives these counts beside those expected by chance in place of that sentence.'),
's1-dmn-ecn-ic11-ic13':(ALL+' "The normalisation route alone decides three claims" (Summary) is too strong. Within the direct route, 11-13 also needs detrending and anatomical matching (cell 44). '+omit+'significant differences for 11-13 (p = 0.037, 0.024 after M9, cell 44). '+nochange,
  NOC+' The Summary and README now name those conditions.'+nos),
's2-tr-ic5-ic13':(ALL+' The direct route has better templates for 5-13. Both 5-13 claims also need detrending (cells 92, 110). '+omit+'a significant rise for TR 5-13 (p = 0.015, cell 92). '+nochange+' However, "The anatomical route does not find it in any" should mention it.',
  NOC+' The Summary and README now say that detrending is needed. The sentence now speaks of the readings and is followed by the result without a time shift, for both routes.'),
's2-cbt-ic5-ic13':(ALL+' The direct route has better templates for 5-13. Both 5-13 claims also need detrending (cells 92, 110). '+omit+'a significant rise for CBT 5-13 (p = 0.016, cell 110). '+nochange+' However, "The anatomical route does not find it in any" should mention it.',
  NOC+' The Summary and README now say that detrending is needed. The sentence now speaks of the readings and is followed by the result without a time shift, for both routes.'),
's1-dmn-language-ic11-ic17':(ALL+' '+omit+'a significant difference for 11-17 (p = 0.012, cell 53). '+nochange+' "On the printed means and SDs giving t near -1.7 ..." is hard to follow.',
  NOC+' The t of the printed means and SDs is now computed in the notebook and the sentence is rewritten.'+nos),
's1-visual-language-ic5-ic17':(ALL+' The Summary gives it as the other claim that changes by route. It omits `s2-nfb-baseline-correlations`.',NOC+' The Summary and README now name both.'),
's2-nfb-baseline-correlations':(dis+' The Summary omits that it goes from "no to partly" by the direct route (cell 177).',NOC+' The Summary and README now say so.'),
's2-tr-baseline-correlations':(dis,NOC),
's2-nt-ic10-ic12':(ALL+' "Six readings of the direct route" is not visible in the outputs. Cell 83 prints six readings without giving the route.',NOC+' The notebook now prints these counts by route. All six are of the direct route.'),
's2-nfb-ic13-ic14':(ALL+' For NFB 13-14, "the result is the same" by the direct route holds for the outcome only. The change there has the opposite sign (-0.21 to 0.13, cell 125).',same+op),
}
for c in ('s2-nt-ic7-ic17','s2-nt-ic10-ic14','s2-tr-ic15-ic17'): R[c]=(ALL,same+op)
for c in ('s2-nt-ic3-ic17','s2-tr-ic14-ic16','s2-cbt-ic14-ic16','s2-cbt-ic15-ic17'): R[c]=(ALL,same+'.')
for c in ('s2-nt-baseline-correlations','s2-tr-change-correlations'): R[c]=(ALL,NOC+' A new output shows that without a time shift, a variant, the main reading would give partially reproduced. The conclusion and notes say so.')
R['s1-zsrds-dmn-lfr-combined']=(ALL,NOC+' A few coefficients and p-values are given with fewer decimals, because the last one changes between runs.')
res=[]
for o in rec['outcomes']:
    a,b=R.pop(o['claim'],(ALL,'No change.'))
    res.append(dict(claim=o['claim'],agrees=True,outcome=o['outcome'],reason=a,response=b))
assert not R,R
rec['verifications'].append(dict(date='2026-12-31',kind='agent',by=v1['by'],
 reviewed='Round 2. The full executed notebook with its conclusions and summary, the helper module, the claims file, the README and the attempt record. Its report is transcripts/bezmaternykh-2021/verifier-2-report.md. It agreed with all 47 outcomes and found no misreading of the paper in the claims file that changes an outcome. Points answered here and not under a claim: the question on group maps and the README now say by which route components were not recovered; the Summary gives the right reason for matching IC14 and IC17 of study 2 by region (Table 5 gives no match for them); the running time in the README is corrected; leaving out sub-45 is said to change none of the eight pairs of Table 3; finding 3 now rests on a comparison of every voxel of every volume; the labels B1 to B6 of round 1 are explained in that round. The verifier would keep finding 2 as major, "because each dataset is correct when used alone, but the record should give that reason", and the finding now does. A side-by-side run with GIFT or the FNC toolbox was not made, because both need MATLAB and the FNC toolbox is no longer served, so it stays a declared limit that missing components may come from this pipeline. No outcome was changed and none is proposed for change.',
 results=res,
 findings=[dict(finding=1,agrees=True,
  reason='The named cell, `finding-sub51-sub28` (cell 12), shows what it states. `critical` is the right rating. Either a row of scores or a set of images is filed under the wrong person, and neither dataset shows it alone. Only comparing the two reveals it. The paper says the study 2 patients were drawn from the 51, which makes the missing match more telling. It also affects results: without these scores, TR 10-12 with ZSRDS goes from p = 0.034 to 0.128, and NFB 13-14 with BDI from 0.008 to 0.054 (cell 132). Which record is wrong is unknown, and the finding says so.',
  response='No change.')]))
yaml.safe_dump(rec,open(A,'w'),sort_keys=False,width=105,allow_unicode=True)
E
cp attempts/bezmaternykh-2021-01.yaml $TMPDIR/rec1.yaml; python3 $TMPDIR/round2.py && python3 tools/entry.py check entries/bezmaternykh-2021; python3 tools/entry.py run entries/bezmaternykh-2021 | head -3
grep -n "—\| rather" attempts/bezmaternykh-2021-01.yaml entries/bezmaternykh-2021/{README.md,rsn.py,reproduce_bezmaternykh_2021.ipynb} | head
python3 - <<'E'
import yaml,re,subprocess,collections
a=yaml.safe_load(open('attempts/bezmaternykh-2021-01.yaml')); b=yaml.safe_load(subprocess.check_output(['git','show','HEAD:attempts/bezmaternykh-2021-01.yaml']))
print([o['claim'] for o,p in zip(a['outcomes'],b['outcomes']) if o['outcome']!=p['outcome']], collections.Counter(o['outcome'] for o in a['outcomes']), sum(bool(o.get('assumed')) for o in a['outcomes']))
print([x['kind'] for x in a['findings']]==[x['kind'] for x in b['findings']])
s=open('entries/bezmaternykh-2021/README.md').read()
for o in a['outcomes']:
    want=o['outcome'].replace('_',' ').capitalize()+(', on an assumption' if o.get('assumed') else '')
    assert f"| `{o['claim']}` | {want} |" in s,o['claim']
E
git status --short | grep -v '^??'; git diff -- entries/bezmaternykh-2021/README.md; date -u
```

```
0 error(s)
pass  reproduce_bezmaternykh_2021.ipynb  (3440 s, reused)
reused the executed copies of 2026-12-31 22:56 UTC: nothing the run reads has changed since (hash 71aa48780cf9). Nothing was executed and no environment was built; --fresh runs it again.
[] Counter({'not_reproduced': 37, 'reproduced': 5, 'partially_reproduced': 5}) 25
True
 M attempts/bezmaternykh-2021-01.yaml
 M entries/bezmaternykh-2021/README.md
 M entries/bezmaternykh-2021/entry.yaml
 M entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb
 M entries/bezmaternykh-2021/rsn.py
diff --git a/entries/bezmaternykh-2021/README.md b/entries/bezmaternykh-2021/README.md
index e6822e72..969c2b2e 100644
--- a/entries/bezmaternykh-2021/README.md
+++ b/entries/bezmaternykh-2021/README.md
@@ -9,11 +9,12 @@ untreated or before and after psychotherapy or neurofeedback). The images are pr
 their time courses are compared between groups and sessions and with depression scores.
 
 Of 47 claims, 5 are reproduced, 5 partially reproduced and 37 not reproduced. "On an assumption" marks
-an outcome that differs between readings of a detail the paper leaves open.
+an outcome that differs between readings of a detail the paper leaves open, or that would without the rule
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
rm -f $TMPDIR/ica.pkl $TMPDIR/tmp*.mat $TMPDIR/tmp*Warp.nii.gz; git diff --stat; date -u
```

```
attempts/bezmaternykh-2021-01.yaml                 | 494 ++++++++++++++++++---
 entries/bezmaternykh-2021/README.md                |  20 +-
 entries/bezmaternykh-2021/entry.yaml               |   2 +-
 .../reproduce_bezmaternykh_2021.ipynb              | 101 +++--
 entries/bezmaternykh-2021/rsn.py                   |  21 +-
 5 files changed, 519 insertions(+), 119 deletions(-)
Thu Dec 31 22:57:40 UTC 2026
```

**Agent**

The round 2 revision is finished. The re-run passed in 57 minutes and `tools/entry.py check` reports 0 errors. I checked every conclusion and note against the new outputs. Nothing is committed.

## Outcomes
No outcome changed, and none is proposed for change: 5 reproduced, 5 partially reproduced and 37 not reproduced. The verifier agreed with all 47.

`s1-components` is now marked as resting on an assumption, because only one of its four readings gives "reproduced". That makes 25 assumed outcomes.

## Added
- **Tissue rule:** the signed rule is now listed as an assumption for `s1-components`, `s2-decrease-untreated-increase-treated` and `no-result-survives-correction`. The outcome under each rule is printed for the last two; it was already shown for `s1-components`. With absolute correlations, `s2-decrease-untreated-increase-treated` would be not reproduced in the main reading.
- **No time shift:** every pair and correlation claim now prints its outcome without a shift. This variant would change seven main-reading outcomes. One of them, `s2-tr-ic1-ic3`, would go from reproduced to not reproduced (p = 0.065), which the verifier had not listed.
- **Smaller outputs:**
  - reading counts by route
  - the brain slice shown for each component
  - a comparison of every voxel of the two recordings in finding 3
  - the t computed from the paper's printed values for pair 11-17

## Corrected
- **Verifier's text points:** all are fixed. They covered which route missed IC12, IC14 and IC17, what the normalisation route decides, the chance comparison, why two study 2 components are matched by region, the running time, sub-45 and the unclear sentences.
- **Same outcome, opposite change:** four conclusions now say that the change by the direct route has the opposite sign.
- **Round 1 labels:** B1 to B6 are now explained in the record.

## Findings
The verifier agreed that finding 1 is `critical`, and this is recorded. Finding 2 stays `major`, and its statement now gives the reason.

## Not done
- **GIFT or FNC toolbox comparison:** both need MATLAB, and the FNC toolbox is no longer available. It stays a declared limit that the missing components may come from this pipeline.
- **Reader question:** none was added, since the verifier found no misreading that changes an outcome.

The last digit of a few p-values changes between runs, so I quote those I found with fewer decimals.

## End of run

40 turns, 120 minutes, $3.64 at API prices, result: success.
