# zhang-2022 · recorder · run 51920346478

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; echo; done; python tools/readme_row.py zhang-2022; ls -la transcripts/zhang-2022 summaries | head -40; wc attempts/zhang-2022-01.yaml claims/zhang-2022.yaml transcripts/zhang-2022/*.md; head -12 docs/pilot-notes/knierim-2000-02.md | cut -c1-500
```

```
<persisted-output>
Output too large (40.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ea28331-b06b-46b3-9b0a-8155df650333/tool-results/bquqvnz79.txt

Preview (first 2KB):
== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/zhang-2022.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any('21647423' in str(v) for v in o.values() if not isinstance(v,(dict,list))): print(json.dumps(o,indent=1)); return
        for k,v in o.items():
            if '21647423' in k: print(k,json.dumps(v,indent=1))
            else: w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (73.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ea28331-b06b-46b3-9b0a-8155df650333/tool-results/bgd36hayp.txt

Preview (first 2KB):
# Claims for Zhang et al. (2022), J. Neurosci., "Environment Symmetry Drives a
# Multidirectional Code in Rat Retrosplenial Cortex", on Figshare item 21647423.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the version of record from PubMed Central (PMC9761682, JATS XML flattened), in
# paper/10.1523-jneurosci.0619-22.2022.txt, with Methods, Results, Tables 1 to 3, the legends of
# Figures 1 to 10 and the Discussion. The text cites no supplement. No PDF was supplied, so the
# figures were not seen and every claim rests on the text, the tables and the legends.
#
# Code read: none. The paper links no code repository. The Figshare item is titled "Data + code for
# Zhang et al J Neurosci 2022", so analysis code is probably inside its one zip file, which the
# reader does not open. The author should read it first. It may settle the details named as open.
#
# Data the paper used.
# - 18 adult male Lister hooded rats with tetrodes in left or right retrosplenial cortex (RSC), Axona
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/zhang-2022-01.yaml
```

```
<persisted-output>
Output too large (116.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ea28331-b06b-46b3-9b0a-8155df650333/tool-results/bv7f76iyu.txt

Preview (first 2KB):
schema_version: 3
id: zhang-2022-01
datasets:
  - archive: figshare
    id: '21647423'
    version: '1'
    doi: 10.6084/m9.figshare.21647423.v1
    relation: primary
paper: doi:10.1523/jneurosci.0619-22.2022
date: 2026-12-26
entry: zhang-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/zhang-2022/*report*.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (49KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ea28331-b06b-46b3-9b0a-8155df650333/tool-results/bl9u4ld12.txt

Preview (first 2KB):
=== transcripts/zhang-2022/author-report.md
The Zhang et al. 2022 attempt is finished and handed over for verification: 24 claims reproduced, 9 partially reproduced, 0 not reproduced and 8 blocked. `entry.py check` gives 0 errors, and the clean-environment run passes. I haven't verified my own work, and nothing is committed.

## 1. Outcomes

\* means the outcome rests on a stated assumption (26 of the 33 tested claims).

| Claim | Outcome | Main result |
|---|---|---|
| fig1-td-cells-4box, fig1-hd-cells-4box | Blocked, data missing | Only selected cells are deposited |
| fig4-bd-cells-2box, fig4-hd-cells-2box | Blocked, data missing | Same reason |
| table2-td-after-2box-experience | Blocked, data missing | The 15 TD cells are there; the absence of BD cells can't be tested |
| fig2c-fourfold-in-all-cells | Blocked, data missing | Needs all recorded cells |
| fig8b-md-in-dysgranular | Blocked, data missing | No subregion or depth per cell |
| cluster-quality-no-difference | Blocked, data missing | Needs all recorded cells |
| fig2a-bc-td-share | Reproduced* | 9/67 |
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ea28331-b06b-46b3-9b0a-8155df650333/tool-results/; head -c 29000 bquqvnz79.txt
```

```
== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
detection of early Parkinson's Disease using multiple characteristics of
finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
time and latency features from keystrokes that 217 people with and without
PD logged at home with the Tappy app, passes them through LDA and an
[... 388 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ea28331-b06b-46b3-9b0a-8155df650333/tool-results/; tail -c +29000 bquqvnz79.txt
```

```
that the deposit holds the paper's
models under the names the Methods give and that they give the control rhythm
they were fitted to, is counted apart and was not reproduced (3 of 38 models
within tolerance at 10 °C, against the criterion's 18). Eight outcomes rest on
an assumption, most on the -20 mV spike threshold and the test of firing order,
which the paper does not give, and `fig2-lp-spike-amplitude-threshold` on a rule
for where the spike region of the voltage distribution begins. The first
verification round agreed with 22 of the 23 outcomes and gave
`fig8-up-down-ramps` as not reproduced (provisional) where the record had
blocked; the author kept blocked, and the second round withdrew the objection on
the printed time estimate. The second round agreed with 21 outcomes and held
that `fig6s1-crash-mechanisms` should be blocked for missing data where the
record had not reproduced; the author proposed that change, and a third round
reviewed that one claim and agreed. It pins version 94811, the only published
version. The paper, Alonso and Marder, "Temperature compensation in a small
rhythmic circuit" (eLife 9:e55470), simulates a three-cell model of the
crustacean pyloric network (PD, LP and PY, each with eight currents and
temperature sensitivities set by Q10 values) and reports that 36 models keep a
triphasic rhythm from 10 to 25 °C, with burst frequency rising at a Q10 near 2
while duty cycles and phases stay approximately constant, that the currents
[... 163 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ea28331-b06b-46b3-9b0a-8155df650333/tool-results/; head -c 29000 bl9u4ld12.txt
```

```
=== transcripts/zhang-2022/author-report.md
The Zhang et al. 2022 attempt is finished and handed over for verification: 24 claims reproduced, 9 partially reproduced, 0 not reproduced and 8 blocked. `entry.py check` gives 0 errors, and the clean-environment run passes. I haven't verified my own work, and nothing is committed.

## 1. Outcomes

\* means the outcome rests on a stated assumption (26 of the 33 tested claims).

| Claim | Outcome | Main result |
|---|---|---|
| fig1-td-cells-4box, fig1-hd-cells-4box | Blocked, data missing | Only selected cells are deposited |
| fig4-bd-cells-2box, fig4-hd-cells-2box | Blocked, data missing | Same reason |
| table2-td-after-2box-experience | Blocked, data missing | The 15 TD cells are there; the absence of BD cells can't be tested |
| fig2c-fourfold-in-all-cells | Blocked, data missing | Needs all recorded cells |
| fig8b-md-in-dysgranular | Blocked, data missing | No subregion or depth per cell |
| cluster-quality-no-difference | Blocked, data missing | Needs all recorded cells |
| fig2a-bc-td-share | Reproduced* | 9/67 |
| fig2a-bc-td-single-compartments | Partially* | 3 of 4 median vector lengths too high |
| fig2a-bc-td-rotates-90 | Reproduced* | V = 8.98 |
| bc-td-not-bidirectional | Reproduced* | p ≥ 0.79 |
| fig2b-wc-td-share | Reproduced* | 28/67 (paper 29) |
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ea28331-b06b-46b3-9b0a-8155df650333/tool-results/; tail -c +29000 bl9u4ld12.txt
```

```
d here. The mean deposited BD threshold over the WC-BD cells is 0.251, close to 0.26 (cell 47).

## B. Problems

1. **[affects a conclusion]** Cell 31, door-closed reading of no-hierarchy.
   - Every lemon-to-vanilla comparison set crosses trials d and e, and the headings are not corrected for the box's rotation between them. Cell 94 shows one cell with rotations of 270° and 0° in those trials.
   - The result is not credible: 37 or 38 of 71 HD cells appear hierarchical, against 0 of 75 in the baseline. The 3 TD cells found this way are equally uninterpretable.
   - The reading should be rerun relative to the box, as cell 37 does for the dark trials.

2. **[affects a conclusion]** Cell 13, `subgroups`, BC-TD (b).
   - The claims file asks for TD scores within the shuffle in "the three or more compartments that pass the Rayleigh criterion".
   - The code accepts any three compartments that pass both tests. A cell with four passing compartments and one high TD score is therefore admitted.
   - The strict count lies between 6 and 9 and is not shown. The share stays within tolerance only at 8 or 9.

3. **[affects a conclusion]** Cells 8 and 13, choice of measures.
   - The claims file specifies a boxcar (M1) and the vector length of spike headings (M3). The notebook uses the code's Gaussian and dwell-corrected length as its main set.
   - This is stated and well supported: all 217 cells pass selection with the deposited measures, against 34/67, 28/48 and 88/102 with the Methods wording (cell 7).
   - No single measure set puts both the WC-TD and WC-BD shares in tolerance. Deposited measures pass the first only, and boxcar scores with the code's length pass the second only.

4. **[affects a conclusion]** Cells 17, 54 and 56, medians.
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ea28331-b06b-46b3-9b0a-8155df650333/tool-results/; head -c 29000 bv7f76iyu.txt
```

```
schema_version: 3
id: zhang-2022-01
datasets:
  - archive: figshare
    id: '21647423'
    version: '1'
    doi: 10.6084/m9.figshare.21647423.v1
    relation: primary
paper: doi:10.1523/jneurosci.0619-22.2022
date: 2026-12-26
entry: zhang-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 379 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ea28331-b06b-46b3-9b0a-8155df650333/tool-results/; tail -c +29000 bv7f76iyu.txt | head -c 29000
```

```
s, and (b)
        gives the opposite result.
      - The frame of head direction is not stated; both are run and agree.
  - claim: fig4-bd-cells-2box
    outcome: blocked
    blocked_by: data_missing
    notebook: reproduce_zhang_2022.ipynb
    output: finding-unselected-cells
    notes: Only 75 of the 575 cells of the 2-box experiment are deposited, all selected as BD or HD, so
      the share cannot be tested. The 48 BD cells are present with the paper's count per rat, all meet
      the BD criteria in both box baselines, and their mean firing rate is 5.37 Hz (paper 5.4).
  - claim: fig4-hd-cells-2box
    outcome: blocked
    blocked_by: data_missing
    notebook: reproduce_zhang_2022.ipynb
    output: finding-unselected-cells
    notes: Only 75 of the 575 cells of the 2-box experiment are deposited, all selected, so the share
      cannot be tested. The 27 HD cells are present with the paper's count per rat and all meet the HD
      criteria in both box baselines.
  - claim: fig4b-bc-bd-share
[... 372 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ea28331-b06b-46b3-9b0a-8155df650333/tool-results/; tail -c +58000 bv7f76iyu.txt | head -c 29000
```

```
to the mean of the halves, the count under (c) is three or
      four. Open for the paper''s authors: which trials are combined, and what is the 50% relative to?
      fig1-td-cells-4box and fig1-hd-cells-4box and fig4-bd-cells-2box and fig4-hd-cells-2box are blocked
      for want of the unselected cells. The cells they select are deposited, so this claim is tested on
      them.'
    deviations:
      - The deposited results of the authors' egocentric code (mean resultant length, 99th percentile
        of the shuffle, preferred angle and distance per half) are used; the deposit has no positions,
        so they cannot be recomputed.
      - The distance shift of less than 50% is taken relative to the first half of the trial. Assumed
        from the wording 'in the first half versus second half of a trial' (Methods, Egocentric spatial
        tuning analyses); two other rules are shown.
      - Trials without egocentric results (14 cells in the first 1-box baseline, 6 in the final one, none
        in the box) count as not passing. The count under (c), which decides, has none.
  - claim: fig7-single-trial-eb-md-over-hd
    outcome: reproduced
    assumed: true
    notebook: reproduce_zhang_2022.ipynb
    output: claim:fig7-single-trial-eb-md-over-hd
    notes: In any one baseline (a), 17 of 67 TD, 13 of 48 BD and 7 of 102 HD cells pass; TD and BD each
[... 416 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ea28331-b06b-46b3-9b0a-8155df650333/tool-results/; tail -c +87000 bv7f76iyu.txt
```

```
<persisted-output>
Output too large (31.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ea28331-b06b-46b3-9b0a-8155df650333/tool-results/b3hgsx1mk.txt

Preview (first 2KB):
    response: The notebook and the notes now say that no set of measures puts both shares within tolerance,
          and that the choice rests on the selection of the 217 cells. Outcome unchanged.
      - claim: fig2b-wc-td-single-compartments
        agrees: true
        outcome: reproduced
        reason: All four means are within 10%, and all t-tests and KS tests pass (cell 25). (Problem 9)
          The BD and TD thresholds of the substitute come out about twice the deposited ones. The KS results
          pass with both substitutes by wide margins. They are weak evidence, because a nearly flat mean
          null differs from almost any tuned curve.
        response: No change. The summary says that the substitute's TD and BD thresholds are about twice
          the deposited ones.
      - claim: fig2b-wc-td-rotates-90
        agrees: true
        outcome: reproduced
        reason: V = 16.16, p = 7.8e-6, KS passes, and the largest of four mean peaks is at 90° (cell 27).
        response: No change.
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ea28331-b06b-46b3-9b0a-8155df650333/tool-results/; head -c 29500 bgd36hayp.txt
```

```
# Claims for Zhang et al. (2022), J. Neurosci., "Environment Symmetry Drives a
# Multidirectional Code in Rat Retrosplenial Cortex", on Figshare item 21647423.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the version of record from PubMed Central (PMC9761682, JATS XML flattened), in
# paper/10.1523-jneurosci.0619-22.2022.txt, with Methods, Results, Tables 1 to 3, the legends of
# Figures 1 to 10 and the Discussion. The text cites no supplement. No PDF was supplied, so the
# figures were not seen and every claim rests on the text, the tables and the legends.
#
# Code read: none. The paper links no code repository. The Figshare item is titled "Data + code for
# Zhang et al J Neurosci 2022", so analysis code is probably inside its one zip file, which the
# reader does not open. The author should read it first. It may settle the details named as open.
#
# Data the paper used.
# - 18 adult male Lister hooded rats with tetrodes in left or right retrosplenial cortex (RSC), Axona
#   system. 14 rats in the 2-box (575 cells), 8 in the 4-box (743 cells), 4 of them in both (973, 974,
#   975 and 976 in Table 2). Table 2 gives, per rat, all cells, HD cells, MD cells and recording site.
#   4-box rats 973, 974, 975, 976, 978, 006, 015, 027. 2-box rats 863, 872, 887, 889, 890, 891, 892,
#   910, 911, 912, 973, 974, 975, 976.
[... 488 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ea28331-b06b-46b3-9b0a-8155df650333/tool-results/; tail -c 5000 bgd36hayp.txt; cd - >/dev/null; ls -t summaries | head -3; for f in $(git log --diff-filter=A --name-only --format= -- summaries | head -n 3); do echo "== $f"; cat $f; done
```

```
door-closed trials, and how a cell's compartments combine, for which the mean is taken as an
    assumption. Tolerances are the paper's standard errors. Reproduced when, under one reading, the ANOVA
    and both tests against HD have p < 0.05 with HD narrowest and the means are within tolerance;
    partially reproduced when the tests hold but a mean does not match; not reproduced otherwise.
- id: cluster-quality-no-difference
  statement: Isolation distance, L ratio and refractory period contamination do not differ between the
    directional cells and the recorded population as a whole, so cluster quality does not explain the
    findings.
  source: Materials and Methods, Electrophysiological data analyses, Cell identification
  quote: None of these measures differed between directional cells and the recording population as a whole.
  depends_on:
  - fig1-td-cells-4box
  - fig1-hd-cells-4box
  - fig4-bd-cells-2box
  - fig4-hd-cells-2box
  criterion: A claim of absence for which the paper names the three measures but no test and no values.
    Isolation distance and L ratio use the Mahalanobis distance (Schmitzer-Torbert et al., 2005), and
    contamination is the share of a trial's spikes inside the 2 ms refractory period. The spike features
    behind the Mahalanobis distance are not named. The test is open. The Statistical analysis section
    allows (a) a parametric test (t-test or ANOVA) and (b) a nonparametric one, two-tailed at 0.05. The
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
def w(o):
    if isinstance(o,dict):
        for k,v in o.items():
            if '21647423' in str(k): print(k,json.dumps(v,indent=1)[:4000])
        if any('21647423' in str(v) for v in o.values() if not isinstance(v,(dict,list))): print(json.dumps(o,indent=1)[:4000]); return
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(json.load(open('targets/dandisets.json')))
import yaml
a=yaml.safe_load(open('attempts/zhang-2022-01.yaml'))
print([k for k in a])
print(sum(1 for o in a['outcomes'] if o.get('assumed')),"assumed")
for v in a['verifications']:
    print('##',v['reviewed'])
    print(len(v['results']),[ (r['claim'],r['outcome']) for r in v['results'] if not r['agrees']])
for k in a:
    if k not in('outcomes','findings','verifications'): print(k,a[k])
E
ls questions | grep zhang
grep -n -A14 -E "^- id: (fig4|fig5|fig6|fig7|fig8|fig9|fig10)" claims/zhang-2022.yaml | grep -A3 "statement:" | cut -c1-200
```

```
['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'outcomes', 'findings', 'verifications']
26 assumed
## Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module rsc.py and the claims file, with the paper's full text. The verifier tested helper functions on synthetic inputs and checked the Figshare file list. It gave its own outcomes without seeing the author's, and agrees says whether they matched. Four outcomes were changed afterwards because of its problem 2. Its other points led to a corrected vector length helper (problem 10, a difference between recomputed and stored lengths; the author traced it to a heading bin that wrapped to the wrong end, used only in variants), the printed lines of the deposited code (problem 15) and the full list of columns and README. Its report is transcripts/zhang-2022/verifier-1-report.md.
41 []
## Round 2. The full executed notebook with its conclusions, the attempt record, the README and the claims file, without a re-run. The verifier agreed with 40 of the 41 outcomes and gave single reasons only where it had a point; for the others the reason quotes its overall statement. No finding was rated critical and it would raise none, so there is no review of a finding to record. It agreed with the four major and three minor ratings and asked for the isi_fwhmx finding to be reworded, which was done, along with the cells named by three findings and the sentence on the cylinder outline. It noted that the doubled and quadrupled vector lengths still differed from the stored ones, unexplained. The deposited code doubles each heading before binning, and headings drawn inside their bins account for 18 of the 20 largest differences of each. It found no misreading of the paper in the claims file, so no question was put to a reader. Its report is transcripts/zhang-2022/verifier-2-report.md.
41 [('fig4c-wc-bd-rotates-180', 'not_reproduced')]
## Round 3. Only the proposed cha
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rln "21647423" targets docs | head; grep -n -i "zhang-2022\|21647423\|jneurosci.0619" -r targets | cut -c1-600 | head; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'));print(type(d),len(d)); 
x=list(d.items())[:3] if isinstance(d,dict) else d[:2]
print(str(x)[:1200])
E
git log --oneline | head -5; ls docs/pilot-notes | grep -i zh; for f in docs/pilot-notes/zhong-2026-01.md docs/pilot-notes/zhu-2023-02.md; do sed -n 1,12p $f; done; grep -h -i -m1 "converted by CatalystNeuro\|not converted\|targets" docs/pilot-notes/*.md | sort | uniq -c | sort -rn | head -8
```

```
targets/figshare.json
targets/figshare.json:781:   "id": "21647423",
targets/figshare.json:783:   "url": "https://figshare.com/articles/dataset/Data_code_for_Zhang_et_al_J_Neurosci_2022/21647423",
targets/figshare.json:784:   "doi": "10.6084/m9.figshare.21647423.v1",
targets/figshare.json:819:     "doi": "10.1523/jneurosci.0619-22.2022",
<class 'dict'> 5
[('schema_version', 1), ('generated', '2026-12-21T00:16:19+00:00'), ('source', 'https://api.dandiarchive.org/api')]
6985a45e Merge main into attempt/zhang-2022
zhai-2025-01.md
zhai-2025-02.md
zhai-2025-03.md
zhang-2021-01.md
zhao-2024-01.md
zheng-2022-01.md
zheng-2024-01.md
zhong-2026-01.md
zhu-2022-01.md
zhu-2023-02.md
zhuang-2025-01.md
# zhong-2026, Zhong et al. 2026
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,45p entries/zhang-2022/README.md; grep -n "timed\|minutes\|06:\|UTC" transcripts/zhang-2022/author-revise-*-report.md | head; tail -c 1500 summaries/alasfour-2024-01.md; echo; cat summaries/alonso-2020-01.md summaries/allen-2026-01.md
```

```
# Zhang et al. (2022) from Figshare 21647423

Tests the findings of [Zhang et al. (2022)](https://doi.org/10.1523/jneurosci.0619-22.2022) on
[Figshare 21647423](https://doi.org/10.6084/m9.figshare.21647423.v1), version 1, which holds spike
times, directional tuning curves and derived measures of the 217 retrosplenial cells the paper
classes as tetradirectional (TD), bidirectional (BD) or head direction (HD) cells.

| Claim | Outcome |
|---|---|
| In the fourfold-symmetric 4-box, 67 of 743 retrosplenial cells (9%) are tetradirectional, with four tuning peaks 90 degrees apart (mean firing rate 5.0 Hz). | Blocked, data missing |
| In the 4-box, 75 of 743 cells (10.1%) are classic unidirectional head direction cells. | Blocked, data missing |
| The fourfold pattern also occurs in rats with earlier 2-box experience (15 cells, in three of the four such rats), while the twofold pattern does not carry over to the 4-box, where one cell from one of these rats was bidirectional in both baselines. | Blocked, data missing |
| Nine of the 67 TD cells (13%) are between-compartment tetradirectional (BC-TD), being unidirectional in single compartments and fourfold only across compartments. | Partially reproduced, assumed |
| Within single compartments BC-TD cells have TD scores near zero, Rayleigh vector lengths of 0.22 to 0.32, and single-peaked autocorrelograms that differ from shuffle in every compartment. | Not reproduced, assumed |
| The preferred direction of BC-TD cells rotates by about 90 degrees between adjacent compartments, following the compartment layout. | Reproduced, assumed |
| BC-TD cells show no bidirectional pattern in single compartments, with BD scores not different from zero. | Reproduced, assumed |
| Twenty-nine of the 67 TD cells (43%) are within-compartment tetradirectional (WC-TD), multidirectional even in single compartments. | Reproduced, assumed |
| Within single compartments WC-TD cells have TD scores above the shuffle control (means 0.41, 0.36, 0.35 an
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 775,850p targets/figshare.json; grep -n catalystneuro targets/figshare.json | sort | uniq -c | head -5
```

```
"preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "21647423",
   "name": "Data + code for Zhang et al J Neurosci 2022",
   "url": "https://figshare.com/articles/dataset/Data_code_for_Zhang_et_al_J_Neurosci_2022/21647423",
   "doi": "10.6084/m9.figshare.21647423.v1",
   "published_version": "1",
   "versions": 1,
   "item_type": "dataset",
   "published": "2022-11-30",
   "license": null,
   "asset_count": 1,
   "size_gb": 0.1973,
   "data_standards": [
    "zip"
   ],
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/zhang-2022-01.md <<'E'
# zhang-2022, Zhang et al. 2022

Twenty-one claims reproduced on the dataset, nine partially, three not
reproduced and eight blocked, all eight for missing data. Twenty-six outcomes
rest on an assumption, most on taking the tuning measures of the deposited code
where the Methods describe others, because all 217 cells pass their selection
only with the code's. The first verification round agreed with all 41 outcomes
but found that the notebook's rule for between-compartment tetradirectional
(BC-TD) cells was looser than the criterion; applied as written it gives six
cells and not the paper's nine, and four outcomes changed. The second round
agreed with 40 and gave `fig4c-wc-bd-rotates-180` as not reproduced where the
record had reproduced; the author proposed that change, and a third round
reviewed that one claim and agreed, narrowly. It pins version 1, the only
version. The paper, "Environment Symmetry Drives a Multidirectional Code in Rat
Retrosplenial Cortex" (J. Neurosci.), records retrosplenial cells of 18 rats in
boxes of two or four connected compartments and reports cells with two
(bidirectional, BD) or four (tetradirectional, TD) tuning peaks that match the
symmetry of the box, some only across compartments (BC) and some within single
ones (WC), that lose the pattern in a single arena, are not explained by
egocentric boundary tuning and differ from head direction (HD) cells in
waveform, firing and location. The claims were written from the version of
record without its figures; the paper links no code, but the deposit holds some,
which the author read. The shares of TD, BD and HD cells among all recorded
cells, the fourfold pattern over all cells, the absence of the twofold pattern
in the 4-box, the dysgranular location of the multidirectional (MD) cells and
the cluster quality comparison are blocked. The other claims were tested on the
deposited selected cells, though many depend on a blocked claim. The WC-TD cells
(28 of 67) with their fourfold tuning in single compartments, the rotation by 90
degrees of BC-TD and WC-TD cells, the BC-BD cells (9 of 48) with their rotation
of 174.0 degrees, the pattern kept in the dark, its near absence in the
1-boxes (3, 1 and 3 cells), the four egocentric cells, the waveforms and their
two clusters reproduce, the last two with the paper's numbers.
`fig2a-bc-td-single-compartments` fails because the TD scores of the six BC-TD
cells are below zero in two compartments (p = 0.007 and 0.039) and three of four
median vector lengths are too high, and `fig10c-tuning-width` because BC-TD
cells do not differ from HD cells (p = 0.21); with the nine cells of the looser
rule both would be partial. `fig4c-wc-bd-rotates-180` gives a mean change of
168.6 degrees against an accepted 169.2 to 206.8, and 191.4, inside the range,
if the difference is taken the other way, which the paper does not settle; its
V-test supports a rotation of about 180 degrees. Among the partial claims, HD
cells have the shortest interspike intervals and the highest burst index, but
the values miss with the Methods' windows, the WC-BD share is 39.6% against an
accepted 41.4 to 50.6%, and 41.9% of former MD cells are unidirectional in the
cylinder against a limit of 41.8%. `no-hierarchy-of-compartments` reproduces in
the first box baseline, while the door-closed trials give the opposite result.
Shuffle controls could not be rebuilt, and a substitute made from spike times
and dwell times was used. Round 1 also led to a corrected bug in the vector
length helper, used only in variants, and round 2 found five sentences the
outputs did not support, which were corrected. The author's work ran from 05:32
to about 06:15 UTC, and the notebook took 93 s; two early scripts crashed and
were fixed, and a first draft run had three HD cells in the dark-trial claims,
which was fixed before any conclusion was written.

Only the 217 cells already classed as TD, BD or HD are deposited, 142 of the 743
recorded in the 4-box and 75 of the 575 in the 2-box, so neither the shares nor
the selection can be checked (major). There are no position or head direction
samples, LFP, shuffled correlograms, tetrode depth, histology or subregion per
cell, so shuffles, egocentric maps and theta phases cannot be recomputed
(major). `burst_index` counts intervals of at most 12 ms where the Methods give
6 ms; recomputed with 12 ms it matches in every cell, and with 6 ms the mean is
0.053 where the column has 0.160 (major). `isi_fwhmx` does not say which
interval density it was taken from: the stored densities come in two unlabelled
settings, 50 ms for 106 cells and 500 ms for 111, spread unevenly over the cell
groups, and for 114 cells the width is longer than the Methods' 50 ms window; how
the column was made is not resolved (major). The open-arena outline covers a
median of 82% of the trial, `isod` and `lratio` hold -1 for 22 cells with no
note that it means missing, and trial types, compartment order and the sense of
head direction are not documented (all minor). In the paper, the code and the
Methods define the tuning measures differently, and with the Methods' wording 34
of 67 TD, 28 of 48 BD and 88 of 102 HD cells pass selection; Table 3's burst
index and interval widths do not follow the Methods; the Figure 3B test of the
TD score between the dark trials is printed as t(24) = -0.36, p = 0.725, where
the data give t(24) = 2.54, p = 0.018, though the panel's other five statistics
match; and two F values in Table 3 differ from what the data give. Seven
questions are put to the paper's authors: how compartments are counted for the
subgroups and which shuffle was used, which samples the KS tests compare, how
trials combine for the egocentric criterion and what the 50% distance shift is
relative to, how tuning width is defined, how dwell times enter the Rayleigh
test and in which frame, how the absence of a hierarchy was judged, and from
which curve and in which direction the change of the WC-BD cells is taken. No
question went to a reader.

The author's points on the protocol: it says a claim that depends on a blocked
claim is blocked too, which would block most of this paper, and those claims
were tested on the deposited cells, a departure the author asks to have
confirmed; it does not say which wins when the Methods and the deposited code
disagree; it does not cover readings written before the code was seen, and the
code's definition of tuning width was let decide; it has no rule for a shuffle
that cannot be rebuilt, and a substitute was used as an assumption; it does not
say whether a share just outside tolerance is partial or not reproduced; the
`assumed` flag is defined for methods the paper leaves open, and it was also set
where the Methods are explicit but the data fit only the code; and it is unclear
whether a printed statistic that the data contradict is a finding about the
paper or the data.
E
cat > summaries/zhang-2022-01.md <<'E'
Most of the paper's findings on how multidirectional cells in rat retrosplenial cortex behave held up in this data, but how common these cells are could not be tested, as only cells already selected are deposited. Fourfold tuning within single compartments, its rotation by 90 degrees between them, its persistence in darkness and its near absence in a single arena reproduced. So did the scarcity of egocentric boundary cells and the broader waveforms than head direction cells. The twofold cells held up in part: those bidirectional within a compartment missed the reported rotation narrowly, and the paper does not say in which direction it is counted. Their concentration in dysgranular cortex could not be tested, because no subregion is given per cell.
E
wc -w summaries/zhang-2022-01.md; grep -nE "—|–|\brather\b|\*\*" docs/pilot-notes/zhang-2022-01.md summaries/zhang-2022-01.md; git status --short
```

```
122 summaries/zhang-2022-01.md
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? docs/pilot-notes/zhang-2022-01.md
?? scripts
?? summaries/zhang-2022-01.md
```

**Agent calls Bash**

```bash
cat > summaries/zhang-2022-01.md <<'E'
Most of the paper's findings on multidirectional cells in rat retrosplenial cortex held up in this data, but how common the cells are and their concentration in dysgranular cortex could not be tested, as unselected cells and subregions are not deposited. Fourfold tuning within single compartments, its 90 degree rotation between them, its persistence in darkness and its near absence in a single arena reproduced. So did the scarcity of egocentric boundary cells and the broader waveforms than head direction cells. Cells fourfold only across compartments were fewer and did not match the reported single-compartment tuning, as the paper leaves their selection rule open. The rotation of cells bidirectional within a compartment narrowly missed the reported angle, whose direction of measurement is not given.
E
python - <<'E'
p='docs/pilot-notes/zhang-2022-01.md'
s=open(p).read()
for a,b in [("so neither the shares nor\nthe selection can be checked (major).","so the shares\ncannot be tested, nor the selection on cells that failed it (major)."),
("`burst_index` counts intervals of at most 12 ms where the Methods give\n6 ms;","`burst_index` counts spikes with a neighbouring interval of at most\n12 ms where the Methods give 6 ms;")]:
    assert s.count(a)==1; s=s.replace(a,b)
import textwrap
h,*ps=s.strip().split('\n\n')
s='\n\n'.join([h]+[textwrap.fill(' '.join(x.split()),80,break_long_words=False,break_on_hyphens=False) for x in ps])+'\n'
open(p,'w').write(s)
E
wc -w summaries/zhang-2022-01.md; grep -nE "—|–|\brather\b|\*\*" docs/pilot-notes/zhang-2022-01.md summaries/zhang-2022-01.md; cat docs/pilot-notes/zhang-2022-01.md; git diff --stat
```

```
124 summaries/zhang-2022-01.md
# zhang-2022, Zhang et al. 2022

Twenty-one claims reproduced on the dataset, nine partially, three not
reproduced and eight blocked, all eight for missing data. Twenty-six outcomes
rest on an assumption, most on taking the tuning measures of the deposited code
where the Methods describe others, because all 217 cells pass their selection
only with the code's. The first verification round agreed with all 41 outcomes
but found that the notebook's rule for between-compartment tetradirectional
(BC-TD) cells was looser than the criterion; applied as written it gives six
cells and not the paper's nine, and four outcomes changed. The second round
agreed with 40 and gave `fig4c-wc-bd-rotates-180` as not reproduced where the
record had reproduced; the author proposed that change, and a third round
reviewed that one claim and agreed, narrowly. It pins version 1, the only
version. The paper, "Environment Symmetry Drives a Multidirectional Code in Rat
Retrosplenial Cortex" (J. Neurosci.), records retrosplenial cells of 18 rats in
boxes of two or four connected compartments and reports cells with two
(bidirectional, BD) or four (tetradirectional, TD) tuning peaks that match the
symmetry of the box, some only across compartments (BC) and some within single
ones (WC), that lose the pattern in a single arena, are not explained by
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cat > summaries/zhang-2022-01.md <<'E'
Most of the paper's findings on multidirectional cells in rat retrosplenial cortex held up in this data, but how common the cells are and their concentration in dysgranular cortex could not be tested, as unselected cells and subregions are not deposited. Fourfold tuning within single compartments, its 90 degree rotation between them, its persistence in darkness and its near absence in a single arena reproduced. So did the scarcity of egocentric boundary cells and the broader waveforms than head direction cells. Cells fourfold only across compartments did not match the reported single-compartment tuning, as the paper leaves their selection rule open. The rotation of cells bidirectional within a compartment narrowly missed the reported angle, whose direction is not given.
E
wc -w summaries/zhang-2022-01.md; git status --short docs summaries entries attempts claims targets
```

```
119 summaries/zhang-2022-01.md
?? docs/pilot-notes/zhang-2022-01.md
?? summaries/zhang-2022-01.md
```

**Agent**

# zhang-2022, Zhang et al. 2022

Twenty-one claims reproduced on the dataset, nine partially, three not reproduced and eight blocked, all eight for missing data. Twenty-six outcomes rest on an assumption, most on taking the tuning measures of the deposited code where the Methods describe others, because all 217 cells pass their selection only with the code's. The first verification round agreed with all 41 outcomes but found that the notebook's rule for between-compartment tetradirectional (BC-TD) cells was looser than the criterion; applied as written it gives six cells and not the paper's nine, and four outcomes changed. The second round agreed with 40 and gave `fig4c-wc-bd-rotates-180` as not reproduced where the record had reproduced; the author proposed that change, and a third round reviewed that one claim and agreed, narrowly. It pins version 1, the only version. The paper, "Environment Symmetry Drives a Multidirectional Code in Rat Retrosplenial Cortex" (J. Neurosci.), records retrosplenial cells of 18 rats in boxes of two or four connected compartments and reports cells with two (bidirectional, BD) or four (tetradirectional, TD) tuning peaks that match the symmetry of the box, some only across compartments (BC) and some within single ones (WC), that lose the pattern in a single arena, are not explained by egocentric boundary tuning and differ from head direction (HD) cells in waveform, firing and location. The claims were written from the version of record without its figures; the paper links no code, but the deposit holds some, which the author read. The shares of TD, BD and HD cells among all recorded cells, the fourfold pattern over all cells, the absence of the twofold pattern in the 4-box, the dysgranular location of the multidirectional (MD) cells and the cluster quality comparison are blocked. The other claims were tested on the deposited selected cells, though many depend on a blocked claim. The WC-TD cells (28 of 67) with their fourfold tuning in single compartments, the rotation by 90 degrees of BC-TD and WC-TD cells, the BC-BD cells (9 of 48) with their rotation of 174.0 degrees, the pattern kept in the dark, its near absence in the 1-boxes (3, 1 and 3 cells), the four egocentric cells, the waveforms and their two clusters reproduce, the last two with the paper's numbers. `fig2a-bc-td-single-compartments` fails because the TD scores of the six BC-TD cells are below zero in two compartments (p = 0.007 and 0.039) and three of four median vector lengths are too high, and `fig10c-tuning-width` because BC-TD cells do not differ from HD cells (p = 0.21); with the nine cells of the looser rule both would be partial. `fig4c-wc-bd-rotates-180` gives a mean change of 168.6 degrees against an accepted 169.2 to 206.8, and 191.4, inside the range, if the difference is taken the other way, which the paper does not settle; its V-test supports a rotation of about 180 degrees. Among the partial claims, HD cells have the shortest interspike intervals and the highest burst index, but the values miss with the Methods' windows, the WC-BD share is 39.6% against an accepted 41.4 to 50.6%, and 41.9% of former MD cells are unidirectional in the cylinder against a limit of 41.8%. `no-hierarchy-of-compartments` reproduces in the first box baseline, while the door-closed trials give the opposite result. Shuffle controls could not be rebuilt, and a substitute made from spike times and dwell times was used. Round 1 also led to a corrected bug in the vector length helper, used only in variants, and round 2 found five sentences the outputs did not support, which were corrected. The author's work ran from 05:32 to about 06:15 UTC, and the notebook took 93 s; two early scripts crashed and were fixed, and a first draft run had three HD cells in the dark-trial claims, which was fixed before any conclusion was written.

Only the 217 cells already classed as TD, BD or HD are deposited, 142 of the 743 recorded in the 4-box and 75 of the 575 in the 2-box, so the shares cannot be tested, nor the selection on cells that failed it (major). There are no position or head direction samples, LFP, shuffled correlograms, tetrode depth, histology or subregion per cell, so shuffles, egocentric maps and theta phases cannot be recomputed (major). `burst_index` counts spikes with a neighbouring interval of at most 12 ms where the Methods give 6 ms; recomputed with 12 ms it matches in every cell, and with 6 ms the mean is 0.053 where the column has 0.160 (major). `isi_fwhmx` does not say which interval density it was taken from: the stored densities come in two unlabelled settings, 50 ms for 106 cells and 500 ms for 111, spread unevenly over the cell groups, and for 114 cells the width is longer than the Methods' 50 ms window; how the column was made is not resolved (major). The open-arena outline covers a median of 82% of the trial, `isod` and `lratio` hold -1 for 22 cells with no note that it means missing, and trial types, compartment order and the sense of head direction are not documented (all minor). In the paper, the code and the Methods define the tuning measures differently, and with the Methods' wording 34 of 67 TD, 28 of 48 BD and 88 of 102 HD cells pass selection; Table 3's burst index and interval widths do not follow the Methods; the Figure 3B test of the TD score between the dark trials is printed as t(24) = -0.36, p = 0.725, where the data give t(24) = 2.54, p = 0.018, though the panel's other five statistics match; and two F values in Table 3 differ from what the data give. Seven questions are put to the paper's authors: how compartments are counted for the subgroups and which shuffle was used, which samples the KS tests compare, how trials combine for the egocentric criterion and what the 50% distance shift is relative to, how tuning width is defined, how dwell times enter the Rayleigh test and in which frame, how the absence of a hierarchy was judged, and from which curve and in which direction the change of the WC-BD cells is taken. No question went to a reader.

The author's points on the protocol: it says a claim that depends on a blocked claim is blocked too, which would block most of this paper, and those claims were tested on the deposited cells, a departure the author asks to have confirmed; it does not say which wins when the Methods and the deposited code disagree; it does not cover readings written before the code was seen, and the code's definition of tuning width was let decide; it has no rule for a shuffle that cannot be rebuilt, and a substitute was used as an assumption; it does not say whether a share just outside tolerance is partial or not reproduced; the `assumed` flag is defined for methods the paper leaves open, and it was also set where the Methods are explicit but the data fit only the code; and it is unclear whether a printed statistic that the data contradict is a finding about the paper or the data.

---

Most of the paper's findings on multidirectional cells in rat retrosplenial cortex held up in this data, but how common the cells are and their concentration in dysgranular cortex could not be tested, as unselected cells and subregions are not deposited. Fourfold tuning within single compartments, its 90 degree rotation between them, its persistence in darkness and its near absence in a single arena reproduced. So did the scarcity of egocentric boundary cells and the broader waveforms than head direction cells. Cells fourfold only across compartments did not match the reported single-compartment tuning, as the paper leaves their selection rule open. The rotation of cells bidirectional within a compartment narrowly missed the reported angle, whose direction is not given.

## End of run

22 turns, 1 minutes, $1.32 at API prices, result: success.
