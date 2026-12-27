# fischer-2020 · claims-check · run 51862806137

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -50; python tools/claims_check.py claims/fischer-2020.yaml paper/*.txt; wc paper/*.txt claims/fischer-2020.yaml
```

**Agent calls Read**

```json
{
 "file_path": "claims/fischer-2020.yaml"
}
```

**Agent calls Grep**

```json
{
 "pattern": "Reader|^#|step 5",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

Result: not kept, because it reads the paper's text.

```
1:# Protocol for an attempt
15:  it against the paper. Readers never see the dataset's data.
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
234:   version too, and record which versions have it (step 5, `findings`): a
374:### 2. Check the data against its description
398:### 3. Write the entry
422:  set `seed_sensitive: true` on the outcome (step 5).
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
[... 5 more lines not kept]
```

```
1	# Claims for Fischer, Mojica Soto-Albors, Buck & Harnett (2020), "Representation of visual
2	# landmarks in retrosplenial cortex", eLife 9:e51458, tested on DRYAD:8gtht76k8.
3	# Text read: the version of record (PubMed Central PMC7064342, JATS XML flattened, stored
4	# 2026-12-20), with Results, all figure legends, the figure supplements' legends, and Materials
5	# and methods. The figures were read at eLife (version 1, 2020-03-10) for axes, units and panel
6	# values the text does not give. The paper has no supplementary text or tables.
7	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
8	# 2026-12-25, protocol as stated in docs/protocol.md. The dataset's files were not looked at, only
9	# its title and description on Dryad.
10	#
11	# Code read: the paper's only code is eLife "Source code 1. Analysis code."
12	# (elife-51458-code1-v1.zip, sha256 658a447e4b55f0a158d9e432907de8bb390c103dcde44b36675ea6431157139f).
13	# There is no repository or commit. Despite its title it holds no analysis: MTH3.m and MTH3.mat are
14	# the ViRMEn program that ran the task. It fixes the track's geometry and the behaviour columns,
15	# and nothing about neurons, transients, alignment or statistics. The program is called "MTH3.m"
16	# in the criteria.
17	#
18	# Data the paper used
19	# - RSC imaging: GCaMP6f neurons in dysgranular RSC (A30) of expert mice, n = 7 mice, 966 neurons
20	#   with more than 0.5 transients/min, 491 task engaged; 15.5 or 31 Hz (one session of six planes
[... 1317 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 198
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
[... 178 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; ls -la; sed -n 1,110p *.txt | cut -c1-9000 | head -c 60000
```

```
<persisted-output>
Output too large (58.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/533b097f-c02a-46be-a15b-a39fbdd8c9d2/tool-results/b9s0re3k9.txt

Preview (first 2KB):
total 124
drwxr-xr-x  2 runner runner   4096 Dec 25 23:28 .
drwxr-xr-x 20 runner runner   4096 Dec 25 23:28 ..
-rw-r--r--  1 runner runner 115999 Dec 25 23:28 10.7554-elife.51458.txt
DOI: 10.7554/elife.51458
Version: version of record
Source: PubMed Central (NCBI E-utilities) JATS XML (PMC7064342)
Stored: 2026-12-20
Extracted: JATS XML flattened
------------------------------------------------------------------------
Representation of visual landmarks in retrosplenial cortex

The process by which visual information is incorporated into the brain’s spatial framework to represent landmarks is poorly understood. Studies in humans and rodents suggest that retrosplenial cortex (RSC) plays a key role in these computations. We developed an RSC-dependent behavioral task in which head-fixed mice learned the spatial relationship between visual landmark cues and hidden reward locations. Two-photon imaging revealed that these cues served as dominant reference points for most task-active neurons and anchored the spatial code in RSC. This encoding was more robust after task acquisition. Decoupling the virtual environment from mouse behavior degraded spatial representations and provided evidence that supralinear integration of visual and motor inputs contributes to landmark encoding. V1 axons recorded in RSC were less modulated by task engagement but showed surprisingly similar spatial tuning. Our data indicate that landmark representations in RSC are the result of local integration of visual, motor, and spatial information.

## Introduction

[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "kind: agent" claims/*.yaml | head -3; f=$(grep -l "^checks:" claims/*.yaml | head -1); sed -n '/^checks:/,$p' $f | head -40
```

```
grep: claims/*.yaml: No such file or directory
grep: claims/*.yaml: No such file or directory
```

**Agent calls Bash**

```bash
cd ..; grep -n '^#' paper/*.txt | cut -c1-150; f=$(grep -l "^checks:" claims/*.yaml | head -1); sed -n '/^checks:/,$p' $f | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.51458.txt",
 "limit": 75,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.51458.txt",
 "offset": 76,
 "limit": 100,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.51458.txt",
 "offset": 177,
 "limit": 115,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py | head -150; ls papers/datasets/fischer-2020.yaml && cat papers/datasets/fischer-2020.yaml; git status --short | head
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 112 more lines not kept]
```

**Agent**

The text is read in full. Many criteria cite values read from figure panels, so I'll try to see the published figures and the source code.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/fig $TMPDIR/code; cd $TMPDIR/fig; for u in "https://api.elifesciences.org/articles/51458" "https://cdn.elifesciences.org/articles/51458/elife-51458-code1-v1.zip" "https://iiif.elifesciences.org/lax/51458%2Felife-51458-fig1-v1.tif/full/1500,/0/default.jpg"; do curl -sL -m 60 -o "$(echo $u|md5sum|cut -c1-6)" -w "%{http_code} %{size_download} $u\n" "$u"; done; ls -la; cd - >/dev/null
```

```
200 214743 https://api.elifesciences.org/articles/51458
200 81808 https://cdn.elifesciences.org/articles/51458/elife-51458-code1-v1.zip
200 286473 https://iiif.elifesciences.org/lax/51458%2Felife-51458-fig1-v1.tif/full/1500,/0/default.jpg
total 580
drwxr-xr-x 2 runner runner   4096 Dec 25 23:30 .
drwx------ 8 runner runner   4096 Dec 25 23:30 ..
-rw-r--r-- 1 runner runner  81808 Dec 25 23:30 2e7904
-rw-r--r-- 1 runner runner 214743 Dec 25 23:30 76099c
-rw-r--r-- 1 runner runner 286473 Dec 25 23:30 af2cf5
```

**Agent**

Both are reachable.

**Agent calls Bash**

```bash
cd $TMPDIR; mv fig/2e7904 code/c.zip; cd code; sha256sum c.zip; python3 -I - <<'E'
import zipfile
z=zipfile.ZipFile('c.zip'); print(z.namelist()); z.extractall('x')
E
find x -name '*.m' -exec wc -l {} \; ; cd ../fig; python3 -I - <<'E'
import re
s=open('76099c').read()
print("\n".join(sorted(set(re.findall(r'https:[^"]*?51458[^"]*?\.tif',s.replace('\\/','/'))))))
E
for f in fig2 fig3 fig4 fig5 fig6 fig7 fig1-figsupp1 fig2-figsupp1 fig2-figsupp2 fig3-figsupp1 fig4-figsupp1 fig4-figsupp2; do curl -sL -m 60 -o $f.jpg -w "%{http_code} $f\n" "https://iiif.elifesciences.org/lax/51458%2Felife-51458-$f-v1.tif/full/1800,/0/default.jpg"; done; mv af2cf5 fig1.jpg; file *.jpg; pwd
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig1.jpg"
}
```

Result: no output.

## Prompt

[Image: original 1500x2014, displayed at 1490x2000. Multiply coordinates by 1.01 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig1-figsupp1.jpg"
}
```

Result: no output.

**Message**

[Image: original 1800x2416, displayed at 1490x2000. Multiply coordinates by 1.21 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig2.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig2-figsupp1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig2-figsupp2.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig3.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig3-figsupp1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig4.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig4-figsupp1.jpg"
}
```

Result: no output.

**Message**

[Image: original 1800x2105, displayed at 1710x2000. Multiply coordinates by 1.05 to map to original image.]

Result: no output.

**Message**

[Image: original 1800x2055, displayed at 1752x2000. Multiply coordinates by 1.03 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig4-figsupp2.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig5.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig6.jpg"
}
```

Result: no output.

Result: no output.

**Message**

[Image: original 1800x2118, displayed at 1700x2000. Multiply coordinates by 1.06 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig7.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat /tmp/claude-1001/code/x/MTH3.m | cut -c1-160
```

```
function code = MTH3
    % MTH3   Code for the ViRMEn experiment MTH3.
    %   code = MTH3   Returns handles to the functions that ViRMEn
    %   executes during engine initialization, runtime and termination.


    % Begin header code - DO NOT EDIT
    code.initialization = @initializationCodeFun;
    code.runtime = @runtimeCodeFun;
    code.termination = @terminationCodeFun;
    % End header code - DO NOT EDIT
end



% --- INITIALIZATION code: executes before the ViRMEn engine starts.
function vr = initializationCodeFun(vr)
   
    % init the serial connection to the microcontroller
    vr.mc = serial('COM3');
[... 476 more lines not kept]
```

**Agent**

The figures and the code match most of what the file reads from them. I'll now apply the corrections I can show.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
import re
P='claims/fischer-2020.yaml'
s=open(P).read()
def rep(cid,old,new):
    """Replace within one claim, matching any line wrapping."""
    global s
    a=s.index(f'- id: {cid}\n'); b=s.find('\n- id: ',a+5); b=len(s) if b<0 else b+1
    blk=s[a:b]
    pat=r'\s+'.join(re.escape(w) for w in old.split())
    assert len(re.findall(pat,blk))==1,(cid,old,len(re.findall(pat,blk)))
    s=s[:a]+re.sub(pat,lambda m:new,blk)+s[b:]

rep('licking-spatially-modulated',"Reproduced when every session''s score exceeds 3 and the mean is within tolerance;",
"Reproduced when the mean is within tolerance (the paper\n    reports the mean only; the number of sessions above 3 is reported);")
rep('inactivation-speed-licks-unchanged',"each with a Wilcoxon signed-rank test (panel G's test, which panel H's legend says it repeats; the legend names none for panel I, where the same test is used).",
"both marked n.s. The legend names no\n    test for either (it calls panel H the same analysis as panel D, which has no test), so panel G's\n    Wilcoxon signed-rank test, the one the legend names for mean speeds paired in this way, is used\n    as an assumption.")
rep('inactivation-label-shuffle',"then Tukey's test.","then Tukey's test. The legend\n    does not say which pairs differ; the direction, actual above shuffled in both conditions, is read\n    from the panel.")
rep('task-engaged-neurons',"on at least 25% of trials. (2)","on at least 25% of trials (the Results say transients on at least 25% of trials; the Methods''\n    definition is followed). (2)")
for c in ('trial-outcome-amplitude',):
    rep(c,"transients as in fig4j-jitter.","and\n    which of the paper's two definitions of a transient applies is open. Readings are (a) in 2 cm bins as in\n    fig4j-jitter; (b) in time, above six standard deviations for at least 500 ms (Methods, Image processing).")
rep('trial-outcome-robustness',"Neurons, sessions and trials as in trial-outcome-amplitude.","Neurons, sessions,\n    trials and the two readings of a transient as in trial-outcome-amplitude.")
rep('layers-synchronous-transients',"Three sessions from three mice with both layers imaged at once.","Three sessions from three mice with both layers imaged at once, all recorded neurons and not only\n    engaged ones (the legend says all). Transients are taken in time, above six standard deviations for at\n    least 500 ms (Methods, Image processing; the panel gives widths in seconds), with the baseline readings\n    of task-engaged-neurons.")
rep('layers-synchronous-transients',"with layer 2/3 higher;","with layer 2/3 higher (as the panel shows);")
rep('fig3h-landmark-lower-error',"All is repeated for 10 random splits and averaged per bin.","All is repeated for 10 random splits\n    and the errors averaged per bin (Methods); the error read from the mean of the 10 maps, which the\n    Results describe, is shown as a variant.")
rep('fig3g-code-sharpens-at-landmark',"diagonal is higher at the landmark than early, every bin from the landmark to the reward zone is above the early value, and the maximum lies within the landmark's extent (-20 to 20 cm); partially reproduced when the first two hold but the maximum is elsewhere.",
"diagonal is higher at the landmark than at both other places (sharpest at the landmark, which the\n    Results read from these slices) and every bin from the landmark to the reward zone is above the early\n    value; partially reproduced when the landmark exceeds only the early place. The location of the\n    maximum is reported; in Figure 3G it lies near -15 cm (short) and -20 cm (long).")
rep('fig4d-all-types-reduced',"- test: Kruskal-Wallis, Wilcoxon signed-rank pairwise comparison\n p: 0.0001 p_relation: < corrected: Bonferroni",
"- about: responses by condition\n    test: Kruskal-Wallis\n    p: 0.0001\n    p_relation: <\n  - about: VR against decoupled in each category, stars in Figure 4D\n    test: Wilcoxon signed-rank pairwise comparison\n    p: 0.001\n    p_relation: <\n    corrected: Bonferroni")
rep('fig4h-decoupled-higher-error',"- about: VR against decoupled, long trials test: Mann-Whitney U p: 0.001 p_relation: <",
"- about: VR against decoupled, long trials\n    test: Mann-Whitney U\n    p: 0.001\n    p_relation: <\n  - about: short trials and long trials, as the Figure 4H legend gives it\n    test: unpaired t-test\n    p: 0.0001\n    p_relation: <")
rep('fig5d-black-box-responses',"landmark neurons are slightly active when the animal runs (0.16 ± 0.03 ∆F/F) and silent when it rests (−0.04 ± 0.03).",
"the mean response of landmark neurons is 0.16\n    ± 0.03 ∆F/F when the animal runs and −0.04 ± 0.03 when it rests.")
rep('fig5d-black-box-responses',"with a movement window of 1 s either side (Methods, Motor vs. no motor analysis); a black box period is motor when mean speed in that window exceeds 3 cm/s, no input otherwise. The Results instead speak of a 1.5 s time window. Readings are (a) dF/F at 1.5 s, averaged over periods; (b) the mean dF/F over the first 1.5 s.",
"averaged over periods (Methods, Motor vs. no motor analysis). A black box period is motor when mean\n    speed in the movement window exceeds 3 cm/s, no input otherwise. That window is (a) 1 s either side\n    of the 1.5 s point (Methods); (b) 1.5 s long, as the Results say of locomotion, taken as the first\n    1.5 s of the black box.")
new='''- id: fig3g-decline-after-landmark
  statement: Past the landmark, the population correlation at the animal’s true location decreases slowly,
    with an uptick shortly before the reward zone.
  source: Discussion, paragraph 2; Figure 3G
  quote: In Figure 3G , we show that population vector cross correlation decreases slowly after the landmark
    with an uptick shortly before the animal gets to the reward zone
  criterion: The landmark-aligned diagonal of fig3g-code-sharpens-at-landmark, short and long trials.
    The paper names no measure or test, so the following is an assumption, with the 20 cm length of
    the reward zone as the stretch. The decrease is a negative slope of a linear regression of the diagonal
    on location from the landmark's centre (0) to 20 cm before the reward zone (80 or 140 cm). The uptick
    is a higher mean over the last 20 cm before the reward zone than over the 20 cm before those. Reproduced
    when both hold on both trial types; partially reproduced when both hold on one, or the decrease
    alone on both.
  depends_on:
  - fig3g-code-sharpens-at-landmark
'''
i=s.index('- id: fig3-tiling\n'); s=s[:i]+new+s[i:]
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-25
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Method of this check. The text was read in full; the main figures and the supplements to Figures 1 to 4 were viewed at eLife (version 1) and MTH3.m was read, to confirm what the file takes from them.
  - licking-spatially-modulated. The criterion required every session to exceed 3; the paper reports only the mean. The mean now decides and the number of sessions above 3 is reported.
  - inactivation-speed-licks-unchanged. The criterion said panel H's legend repeats panel G's test; the legend refers to panel D, which has no test. The Wilcoxon test for panels H and I is now stated as an assumption.
  - inactivation-label-shuffle. The legend does not say which pairs differ or in which direction; the criterion now says the direction is read from the panel.
  - task-engaged-neurons. Noted that the Results say transients on 25% of trials where the Methods say three standard deviations; the Methods are followed.
  - trial-outcome-amplitude, trial-outcome-robustness. The criterion fixed transients to the 2 cm bin definition, which the paper gives for the decoupled analysis; its other definition (500 ms, Image processing) is now a named reading.
  - layers-synchronous-transients (and layers-asynchronous-transients, which uses it). The criterion did not define a transient or say which neurons; now the definition in time, as widths are in seconds, and all recorded neurons, as the legend says.
  - fig3h-landmark-lower-error. The Results average the 10 correlation maps while the Methods average the errors; the Methods are followed and the other is named as a variant.
  - fig3g-code-sharpens-at-landmark. The criterion required the maximum within -20 to 20 cm, a limit the paper does not give and which Figure 3G's long trials sit on. The Results read sharpest from the three slices, so the landmark is now compared with both other places.
  - fig3g-decline-after-landmark. Added; the Discussion reports this finding from Figure 3G and no claim held it. Its measure is an assumption and says so.
  - fig4d-all-types-reduced. The Kruskal-Wallis p < 0.0001 was recorded as a Bonferroni-corrected pairwise value; split into that test and the pairwise tests (three stars, p < 0.001).
  - fig4h-decoupled-higher-error. Added the legend's unpaired t-test (p < 0.0001) to the statistics, as the criterion already cites it.
  - fig5d-black-box-responses. The statement called neurons slightly active and silent, words the paper does not use; it now gives the values. Reading (b) took the Results' 1.5 s window as a response window; the Results give it for locomotion, so it is now a reading of the movement window.
  - Open. The normalisation in Figures 4C, 4D and 7H is not stated anywhere; the slopes in fig7h-axons-steeper-slope may fail to match for that reason.
  - Open. Neuron counts disagree within the paper (491 engaged; 367 and 418; 309, 84 and 142; 736; 386 and 623 by layer against 966 active) and cannot be reconciled from the text.
  - Open. The 0.5% of speed-modulated neurons on short trials does not fit n = 29, and the significance level is not given.
  - Open. The bars of Figure 6F disagree with its legend for long trials (about 7.0 against 5.7 cm).
  - Open. Limits for findings the paper states without a measure (single peaks, even tiling, similar selectivity between layers, stable brightness) are the file's operational choices; each criterion says so.
'''
open(P,'w').write(s)
E
python3 $TMPDIR/ed.py && python tools/claims_check.py claims/fischer-2020.yaml paper/*.txt; git diff --stat; grep -nP '—|\brather\b' claims/fischer-2020.yaml; git diff claims | grep '^[-+]' | head -150
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/fischer-2020.yaml` is ready for an attempt, and I recorded `ready: true` in its `checks` entry. I read the paper's text in full. I also viewed the figures at eLife and read the `MTH3.m` source code, because many criteria use values taken from them. I did not look at the dataset's data.

**Checker result:** `claims/fischer-2020.yaml: 55 claims, 55 quotes, 39 statistical values, 0 problems` (before my edits: 54 claims, 54 quotes, 37 values, 0 problems).

**Changes by claim**
- **`licking-spatially-modulated`**: I dropped the demand that every session exceed 3, because the paper reports only the mean.
- **`inactivation-speed-licks-unchanged`**: the file misread panel H's legend, which refers to panel D, not G. The Wilcoxon test for speed and licks is now marked as an assumption.
- **`inactivation-label-shuffle`**: the criterion now says the direction comes from the panel, since the legend does not give it.
- **`task-engaged-neurons`**: I noted that the Results and Methods word the 25% rule differently. The Methods are followed.
- **`trial-outcome-amplitude`, `trial-outcome-robustness`**: the paper's second definition of a transient (at least 500 ms) is now a named reading.
- **`layers-synchronous-transients`** (and `layers-asynchronous-transients`, which uses it): I added the missing transient definition and stated that all recorded neurons are used.
- **`fig3h-landmark-lower-error`**: the error taken from the averaged correlation maps, as in the Results, is now a named variant.
- **`fig3g-code-sharpens-at-landmark`**: I replaced a limit on where the maximum must fall, which the paper does not give. The landmark is now compared with the early and reward slices, as the Results do.
- **`fig3g-decline-after-landmark`**: this is a new claim for a finding in the Discussion that had none. Its measure is an assumption and says so.
- **`fig4d-all-types-reduced`**: the overall Kruskal-Wallis test and the corrected pairwise tests are now separate entries.
- **`fig4h-decoupled-higher-error`**: I added the legend's t-test to the statistics.
- **`fig5d-black-box-responses`**: the statement now gives the values without "slightly active" and "silent". The 1.5 s window is now a reading of the movement window, not of the response.

**Still open (the paper does not settle these)**
- The normalisation in Figures 4C, 4D and 7H is not stated, so the slopes in `fig7h-axons-steeper-slope` may not match.
- The neuron counts disagree across the text, the panels and the layer split.
- The 0.5% of speed-modulated neurons on short trials does not fit n = 29, and no significance level is given.
- The Figure 6F bars disagree with the legend for long trials (about 7.0 against 5.7 cm).
- Some findings have no measure in the paper: single peaks, even tiling, layer similarity and stable brightness. Their limits are the file's own choices, and each criterion says so.

## End of run

34 turns, 4 minutes, $1.92 at API prices, result: success.
