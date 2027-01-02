# aubonnet-2026 · recorder · run 53203500916

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "== $f"; cat "$f"; done; python tools/readme_row.py aubonnet-2026; ls -la transcripts/aubonnet-2026 summaries | head -60; cat attempts/aubonnet-2026-01.yaml
```

**Agent calls Bash**

```bash
cat claims/aubonnet-2026.yaml; grep -n -B15 -A25 'ds003947\|ds003944' targets/dandisets.json | head -150
```

```
<persisted-output>
Output too large (158.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d9cfe541-9427-4270-a574-481cacf12593/tool-results/b3jy8wm0e.txt

Preview (first 2KB):
== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
[... 14 more lines not kept]
```

```
<persisted-output>
Output too large (70.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d9cfe541-9427-4270-a574-481cacf12593/tool-results/b5i0ci4vx.txt

Preview (first 2KB):
# Claims for Aubonnet et al. (2026), "What Static Connectivity Misses: Dynamic Alpha-Band Brain
# Network States in First-Episode Psychosis", Brain Topography, doi:10.1007/s10548-026-01249-9,
# tested on OPENNEURO:ds003944 and OPENNEURO:ds003947.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md.
#
# Text read. The article as served by PubMed Central (PMC13569610, JATS flattened to text), with
# Methods, and its supplement (MOESM1, docx), with Figures S1 to S12, Tables S1 to S4 and
# Appendices 1 to 4. The r and p values printed inside Figures S3 to S10 were read from the images.
# No PDF and no image of main Figures 2 to 8 was supplied: the legends were read, but any p or r
# value printed inside those figures was not. Claims resting on them record the paper's stated
# threshold (alpha = 0.05) as a bound, and |r| > 0.5 as its reporting rule.
#
# Code. None is linked ("Analysis scripts are available from the corresponding author upon
# reasonable request"), so none was read. No data file of either dataset was looked at.
#
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/aubonnet-2026 && wc -c *-report.md && cat author-report.md
```

```
7043 author-report.md
 2853 author-revise-1-report.md
 2585 author-revise-2-report.md
 2686 claims-check-report.md
 3061 claims-report.md
13892 verifier-1-report.md
13293 verifier-2-report.md
45413 total
# Attempt on aubonnet-2026: final report

The attempt is finished: of 44 claims, 16 are reproduced, 2 partially reproduced, 11 not reproduced and 15 blocked. The final run passed from a clean environment with no cell errors, the entry check gives 0 errors, and the handover package is built. Nothing is committed.

## 1. Outcomes

An asterisk marks an outcome that rests on a stated assumption. No outcome changes between the five seeds.

| Claim | Outcome | Key result |
|---|---|---|
| `cohort` | Reproduced | 78 FEP, 60 CTR, 51 medicated, 27 unmedicated |
| `tables1-cognition-lower` | Reproduced | All four means match |
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do wc -w $f; cat $f; echo; done | cut -c1-400; python tools/readme_row.py aubonnet-2026
```

```
<persisted-output>
Output too large (36.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d9cfe541-9427-4270-a574-481cacf12593/tool-results/b3tq90faa.txt

Preview (first 2KB):
1312 docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat docs/pilot-notes/knierim-2000-02.md | head -5; ls summaries | tail -5; cat $(ls -t summaries/*.md | head -3); cd transcripts/aubonnet-2026; cat claims-report.md claims-check-report.md author-revise-*
```

```
<persisted-output>
Output too large (381.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d9cfe541-9427-4270-a574-481cacf12593/tool-results/bw9nq1v00.txt

Preview (first 2KB):
# 001754 again, on the fixed draft (2026-10-15)

The first repeat attempt, under the rules added for it (docs/agents/author-again.md).
The conversion was redone (`mcnaughton2000-to-nwb` at commit `7346882`) and
the draft re-uploaded on 2026-10-14, and the attempt pins `draft`. Three
zhu-2022-01.md
zhu-2023-02.md
zhu-2026-01.md
zhuang-2025-01.md
zynudheen-2026-01.md
Most of the paper's main findings held up in this data. On-state dSPNs were more excitable and on-state iSPNs less, at the soma and in dendrites, and the M1 receptor and CDGI excitability results held. Two dendritic drug results did not reproduce (SCH 23390 reversal in dSPNs, P = 0.066; no sulpiride effect in iSPNs). Each hinges on one cell whose dendritic sites are only partly in the dandiset. Spine density could not be tested because counting relies on manual steps the paper does not fully describe. The synaptic currents, most acetylcholine comparisons and the dyskinesia scores could not be tested, since the dandiset holds too few cells or mice.
Most of the paper's findings on how honeybee mushroom body output neurons combine light and odour hold up in this data, but the sizes of the response classes do not. The recordings give 31 bimodal neurons of 140 against the paper's 15 to 18, most likely because the paper gives neither its kernel width nor its exact response test. Enhancement and suppression of compound responses, up and down modulation of unimodal neurons, and faster light than odour responses held, though light setting the compound latency in bimodal neurons held under few readings. More tonic activity with odours was not seen. The circuit model, simulated from the printed equations, behaved as described.
...
</persisted-output>
```

**Agent calls Bash**

```bash
cd transcripts/aubonnet-2026; cat verifier-1-report.md
```

```
## A. Outcomes

The claims file has 44 claims. The notebook tests 29 and blocks 15. My outcomes are 16 reproduced, 2 partially reproduced, 11 not reproduced and 15 blocked.

| Claim | My outcome | Reason |
|---|---|---|
| `cohort` | reproduced | All six counts are exact (cell 18). I recomputed the ages from `participants.tsv`: 22.842 and 22.896, both within 0.1. Age p = 0.95. |
| `tables1-cognition-lower` | reproduced | Under Welch, all ten scores are lower (IQ p = 0.0449) and vocabulary has p = 0.84. The four means are within tolerance. The pooled reading fails on IQ (p = 0.056), but one reading is enough. |
| `tables2-symptoms-not-different` | reproduced | The smallest p is 0.055 when the two people without scales count as 0, which gives exactly the paper's presence/absence counts. Leaving them out gives hallucinations p = 0.040, so this rests on the missing-data rule. |
| `tables2-gas-higher-medicated` | reproduced | 51.1 against 43.5, t(72) = 2.48, p = 0.015. |
| `tables3-array-no-effect` | reproduced | Array p = 0.476; 0.40 to 0.86 in the other readings. |
| `tables3-alpha-power-group` | reproduced | Group F = 4.42, p = 0.037; p < 0.05 in every reading. FEP is lower. |
| `figs1-nbs-lower-connectivity` | partially_reproduced | There is a single network with p = 0.044, but it has 75 edges and 44 nodes against 1694 and 68. It is fragile: the plain-mean reading gives p = 0.052. |
| `fig2-static-strength-lower` | not_reproduced | The direction is right, but p = 0.087 (0.077 to 0.108 over readings). |
| `fig2-static-clustering-lower` | not_reproduced | p = 0.083 (0.076 to 0.106 over readings). |
| `fig2-static-edgeni-lower` | reproduced | p = 0.0015. The test is circular: 100% of the 92 shuffles that leave any edge are also significant (cell 38). This is not independent evidence. |
| `static-cpl-no-difference` | reproduced | p = 0.093. The effect (t = +1.65) is as large as for strength (t = −1.73), so this is weak evidence of absence. |
| `figs11-five-states` | repro
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/aubonnet-2026; cat verifier-2-report.md
```

```
# Round 2 verification report

**Main finding.** The conclusion text does not describe the run saved in the notebook. The printed outputs match my round-1 numbers (75 edges, p = 0.044; CV of GCP in state 3, p = 0.015). Most signal-level conclusions, the record's notes and some responses quote another run (92 edges, p = 0.038). All 44 outcome labels survive on the printed outputs. Several stated reasons, two `assumed` marks and one `seed_sensitive` mark do not.

## 1. Outcomes and assumptions

The claims file and the attempt record both have 44 claims, in the same order. The record gives 16 reproduced, 2 partially reproduced, 11 not reproduced and 15 blocked. **I agree with all 44 outcomes.** The README and Summary tables agree with the record in outcome and assumption mark.

**Claims file.** I found no misreading. Every quote in it is in the paper's text, and the main Figures 2 to 8 still cannot be checked.

**Outcomes marked `assumed: true`**

| Claim | Stated and reasonable? |
|---|---|
| `figs1-nbs-lower-connectivity`, `fig2-static-edgeni-lower` | Yes. The plain mean gives p = 0.052 (cell 41). |
| `figs11-five-states` | Reversal is reasonable, but the stated reason is wrong here. "Without the reversal the main reading gives k = 3" fails for 11 criteria as ranks, which gives k = 5 (cell 86). Five of eight combinations pick 5. |
| `dynamic-no-other-group-difference` | Yes, but the readings and metrics named are wrong (section 2). |
| `dynamic-no-other-correlation-whole-group` | **Not supported.** No reading or seed has a hit in cell 108. The mark needs the other run to be shown. |
| `fig6-medicated-total-ev-lower` | Yes. Pearson with flags and deletion gives p = 0.045 (cell 98). |
| `dynamic-medicated-unmedicated-no-difference` | The assumption is right. **`seed_sensitive: true` is not supported**: all five seeds give a difference (cell 95). |
[... 147 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json,yaml
d=json.load(open('targets/dandisets.json'))
def walk(x):
    if isinstance(x,dict):
        if any(s in json.dumps({k:v for k,v in x.items() if not isinstance(v,(dict,list))}) for s in('ds003947','ds003944')): print(json.dumps(x,indent=1)[:3000])
        else: [walk(v) for v in x.values()]
    elif isinstance(x,list): [walk(v) for v in x]
if isinstance(d,dict):
    for k,v in d.items():
        if 'ds00394' in k: print(k,json.dumps(v,indent=1)[:3000])
walk(d)
a=yaml.safe_load(open('attempts/aubonnet-2026-01.yaml'))
for k,v in a.items(): print(k,type(v).__name__,len(str(v)))
E
wc attempts/aubonnet-2026-01.yaml claims/aubonnet-2026.yaml
```

```
schema_version int 1
id str 16
datasets list 264
paper str 30
date date 10
entry str 13
provenance dict 274
inputs list 363
outcomes list 65494
findings list 6903
verifications list 45933
  1747  18931 121757 attempts/aubonnet-2026-01.yaml
  1418  10553  72481 claims/aubonnet-2026.yaml
  3165  29484 194238 total
```

**Agent calls Bash**

```bash
python tools/readme_row.py aubonnet-2026; grep -rl 'ds00394[47]' --include=*.json --include=*.md --include=*.yaml . | head -20; grep -c . targets/dandisets.json; grep -o '"ds0[0-9]*"\|OPENNEURO[^"]*' targets/dandisets.json | head -3; grep -li openneuro docs/pilot-notes/* | head; cat transcripts/aubonnet-2026/claims-report.md transcripts/aubonnet-2026/claims-check-report.md
```

**Agent calls Bash**

```bash
cat transcripts/aubonnet-2026/author-revise-*-report.md; for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | sed -n 2,3p); do echo "== $f"; cat $f; done
```

```
| [OPENNEURO:ds003944](https://openneuro.org/datasets/ds003944/versions/1.0.1), [OPENNEURO:ds003947](https://openneuro.org/datasets/ds003947/versions/1.0.1) | [Aubonnet et al. 2026](https://doi.org/10.1007/s10548-026-01249-9) | 16 | 2 | 11 | 15 | [`aubonnet-2026`](entries/aubonnet-2026) |
grep: ./.mcp.json: Permission denied
./papers/manifest.yaml
./papers/match/openneuro-ds003944.yaml
./papers/match/openneuro-ds003947.yaml
./papers/datasets/aubonnet-2026.yaml
./targets/openneuro.json
./entries/aubonnet-2026/README.md
./entries/aubonnet-2026/entry.yaml
./attempts/aubonnet-2026-01.yaml
./transcripts/aubonnet-2026/verifier-1.md
./transcripts/aubonnet-2026/claims-check.md
./transcripts/aubonnet-2026/claims.md
./transcripts/aubonnet-2026/author-report.md
./transcripts/aubonnet-2026/author.md
./transcripts/aubonnet-2026/verifier-2-report.md
./transcripts/aubonnet-2026/author-revise-2.md
./transcripts/aubonnet-2026/author-revise-1.md
./transcripts/aubonnet-2026/verifier-2.md
./transcripts/match/openneuro-ds003969/paper-match.md
[... 80 more lines not kept]
```

```
All 44 outcomes stay as they were after the round-1 revision, and the verifier agreed with every one: 16 reproduced, 2 partially reproduced, 11 not reproduced, 15 blocked. The full re-run passed in 55.6 minutes against the 60-minute limit, `entry.py check` gives 0 errors, and nothing is committed.

**What changed about the outcomes**
- **Blocked claims:** the 15 numbered-state claims now give `methods_underspecified` as the reason, as the verifier had it, instead of `other`.
- **Now marked as resting on an assumption:** `fig6-medicated-total-ev-lower` and `dynamic-no-other-correlation-whole-group`. Each changes under ICLabel's flags combined with window deletion; for the first, only with Pearson's correlation as well.
- **No longer marked that way:** `fig5b-total-ev-pftd`, because no reading now reaches p < 0.05.
- **Now marked seed-sensitive:** `dynamic-medicated-unmedicated-no-difference`, because one of the five seeds finds no difference.

**Added in reply to the verifier**
- **Explained variance:** every form the paper allows is tested, and the choice of the main form is stated as an assumption.
- **Readings:** open details are also changed in combination, and the choice of k is scanned in every reading.
- **Checks on the method:** ICA convergence, simulated sources, and a pure-noise reference. Single windows turn out to be close to noise.
- **Variants:** one leaves out the windows with zeros, and one leaves out the ten recordings with the ASR message.
- **Numbered states:** tests using the states nearest to the paper's BNS 2, 4 and 5.

**Corrected**
- Bad windows are now deleted before the ICA.
- The variant with centred windows is no longer used as evidence.
- The bizarre-behaviour (BIZB) result is described as a near miss.
- A new finding at the end of the list says the threshold in Figure S1B looks lower than the 2.5 stated.
[... 248 more lines not kept]
```

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | sed -n '1p;4,5p'); do echo "== $f"; cat $f; done
```

```
== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
the figure images, so counts printed only in figures are not held to a value.
Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
BK49's own dependence on session type could not. Cell type depends on session
type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/aubonnet-2026-01.yaml'))
for k in ('provenance','inputs','findings','datasets'): print(yaml.safe_dump(a[k],width=200,sort_keys=False))
for v in a['verifications']:
    print({k:(x if len(str(x))<600 else type(x).__name__) for k,x in v.items()})
E
```

```
kind: agent
accountable:
  name: CatalystNeuro
agent:
  harness: Claude Code
  model: claude-opus-5-6
  protocol: pilot-21
runner:
  platform: GitHub Actions
  url: https://github.com/encorescience/encore-registry/actions/runs/53117919024

- what: The fsaverage template anatomy (surfaces, source space and the Desikan-Killiany labels) as MNE-Python distributes it, for the head model. The paper used the software's standard template MRI.
  source: https://osf.io/3bxqt (version 2, md5 5133fe92b7b8f03ae19219d5f46e4177) and https://osf.io/7ve8g (version 4, md5 b31509cdcf7908af6a83dc5ee8f49fb1)

- kind: metadata_error
  statement: Five people appear twice, as sub-2174 and sub-2174A, sub-2176 and sub-2176A, sub-2177 and sub-2177A, sub-2193 and sub-2193A, sub-2221 and sub-2221A. Sex, race and all 67 clinical and cognitive
    scores compared are the same and the ages differ by 1 to 23 days, while the EEG recordings differ. participants.tsv lists them as separate participants and does not say that they are the same people,
    so a count of participants, or an analysis that takes them as independent, is wrong by five (82 and 61 recordings are 138 people).
  severity: major
  datasets:
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/aubonnet-2026-01.yaml'))
o=a['outcomes']
for x in o[:22]: print(yaml.safe_dump(x,width=250,sort_keys=False))
E
```

```
<persisted-output>
Output too large (33.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d9cfe541-9427-4270-a574-481cacf12593/tool-results/bxuobju9g.txt

Preview (first 2KB):
claim: cohort
outcome: reproduced
notebook: reproduce_aubonnet_2026.ipynb
output: claim:cohort
measured:
- 78
- 60
- 23
- 26
- 51
- 27
- 22.84
- 22.9
notes: All six counts match (78, 60, 23, 26, 51, 27), the mean ages are 22.84 (FEP) and 22.90 (CTR), and age does not differ (pooled p = 0.95). The counts hold once the second recording of five people is left out and two people without a recorded dose
  are counted as unmedicated.
deviations:
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/aubonnet-2026-01.yaml'))
o=a['outcomes']
for x in o[22:]: print(yaml.safe_dump(x,width=250,sort_keys=False))
E
```

```
claim: fig6-unmedicated-cpl-cv-bns1-lower
outcome: blocked
blocked_by: methods_underspecified
notebook: reproduce_aubonnet_2026.ipynb
output: numbered-states
notes: Blocked because the claim is on a numbered state, and the states found here cannot be matched to the paper's numbers. The paper describes its states in words and gives no centroids. Here no state is led by the default mode network, and the one visual
  state is not lateralised, so no assignment meets the matching rule of fig3-bns-topography, which says that such claims then cannot be judged. The CV of CPL leans higher, not lower, in unmedicated FEP than in CTR in all five states (smallest corrected
  p = 0.063), so no numbering would reproduce it. All five states are shown in the cell numbered-states.

claim: unmedicated-lacks-medicated-differences
outcome: blocked
blocked_by: methods_underspecified
notebook: reproduce_aubonnet_2026.ipynb
output: numbered-states
notes: 'Blocked because the claim is on a numbered state, and the states found here cannot be matched to the paper''s numbers. The paper describes its states in words and gives no centroids. Here no state is led by the default mode network, and the one
  visual state is not lateralised, so no assignment meets the matching rule of fig3-bns-topography, which says that such claims then cannot be judged. The half of the claim that needs no numbering holds: total explained variance does not differ between
  unmedicated FEP and CTR (t = -0.98, p = 0.33; 0.20 or more in every reading). The CV of CPL differs in no state (smallest corrected p = 0.067), so in the main reading the absence would hold under any numbering. All five states are shown in the cell numbered-states.'

claim: dynamic-medicated-unmedicated-no-difference
outcome: not_reproduced
[... 248 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/aubonnet-2026.yaml'))
for k,v in c.items():
    if k!='claims': print(k,str(v)[:1500])
for x in c['claims']: print(x.get('id'),'|',x.get('source',x.get('location')),'|',str(x.get('quote',x.get('statement')))[:400])
E
sed -n 1,110p claims/aubonnet-2026.yaml | cut -c1-300
```

```
schema_version 2
paper doi:10.1007/s10548-026-01249-9
checks [{'date': datetime.date(2027, 1, 1), 'kind': 'agent', 'model': 'claude-opus-5-6', 'ready': True, 'changes': ['Read against the full text and the supplement, with Figures S1 to S11 as images. The p-values the checker does not find in the main text were each confirmed in Tables S1 to S3 and Figures S3 to S10.', 'Header P6. Says that the Methods name SD and CV for graph metrics only, and that the CV of GCP comes from the Results and Figures S3 and S5.', 'Header, discrepancies. Added (7), the outlier notes that say "remained not significant" under figures with significant correlations, and (8), the legend of Figure S9 that names ANA where the axes say AVA.', 'dynamic-no-other-group-difference, statement and quote. The quote covered coverage only, so the Results sentence on the only significant difference was added; "alike" said more than an absence of significant differences, and "no other" did not say other than what.', 'figs11-five-states, criterion. Added the readings with 11 criteria (Table S4) and with the ten of the Figure S11A legend (no SV index), since the choice can move the maximum.', 'figs5-gcp-bizb-unmedicated, criterion. Added the outlier variant that the note under Figure S5 describes.', 'figs6-graph-bizb-unmedicated and figs10-graph-ava-unmedicated, criteria. The outlier variant now names the variable each note gives, BIZB for Figure S6 and the CPL of BNS 3 and 4 for Figure S10.', 'figs2-pca-dimensionality, criterion. It said the Methods name 16 metrics per state,
cohort | Methods, Participants, paragraphs 1 and 3; Tables S1 and S2 | The dataset comprised 78 individuals with FEP (23 female; mean age 22.9 ± 4.8 years) and 60 age-matched CTR (26 female; mean age 22.8 ± 4.9 years) ... The FEP group was further subdivided into medicated (n = 51) and unmedicated (n = 27) subgroups
tables1-cognition-lower | Supplement, Table S1, WASI and MCCB rows | FEP score lower than controls on every MCCB domain 
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/aubonnet-2026-01.yaml'))
for x in a['outcomes'][3:22]: print(x['claim'],x['outcome'],x.get('blocked_by'),x.get('assumed'),x.get('seed_sensitive'),x.get('measured'),'\n  ',x.get('notes'))
E
```

```
tables2-gas-higher-medicated reproduced None None None [51.1, 43.5] 
   GAS is 51.1 in medicated and 43.5 in unmedicated FEP, Welch t(72) = 2.48, p = 0.015, the paper's numbers.
tables3-array-no-effect reproduced None None None None 
   The array effect is not significant in any reading (main: F(1,134) = 0.47, p = 0.49; 0.41 to 0.89 in the others), nor is the interaction (p = 0.12 in the main reading). Assigning arrays by channel names or by dataset gives the same groups.
tables3-alpha-power-group reproduced None None None None 
   The group effect has p < 0.05 in every reading (main: F(1,134) = 4.36, p = 0.039; range of p 0.021 to 0.039). Mean alpha power in FEP is 0.64 of that in CTR.
figs1-nbs-lower-connectivity partially_reproduced None True None [92, 48] 
   One network is lower in FEP with p = 0.038 by extent and 0.041 by intensity (0.038 to 0.040 and 0.040 to 0.042 over five seeds), but it has 92 edges and 48 nodes against the paper's 1694 and 68. Almost all edges (97%) lean the same way. Edge-wise FDR finds none. With a plain mean over each region's sources the network just misses (p = 0.051 and 0.056), so the outcome rests on the main reading. The network is fragile. Without the ten people of `no_asr_message` it has 6 edges and p = 0.14, and leaving out any ten people leaves between 8 and 322 edges above the threshold (95% of 1000 draws, in the section on combined readings). A threshold of 1.5 in place of 2.5 gives 1054 edges over all 68 nodes. Question for the paper's authors: see the methods_unavailable findings.
fig2-static-strength-lower not_reproduced None None None None 
   The difference has the paper's direction (38.35 in FEP, 38.96 in CTR) but p = 0.084 in the main reading (0.080 to 0.084 over five seeds) and between 0.071 and 0.104 in the other readings. It comes from ds003944 alone (p = 0.029); in ds003947 there is none (p = 0.96). Without the windows that touch zeros p = 0.085, and without the ten people of `no_asr_message` p = 0.24.
fig2-static
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/aubonnet-2026-01.yaml'))
o={x['claim']:x for x in a['outcomes']}
print('assumed',[k for k,x in o.items() if x.get('assumed')]); print('seed',[k for k,x in o.items() if x.get('seed_sensitive')])
for v in a['verifications']:
    print('REVIEWED',v['reviewed'])
    print('DIFF',[(r['claim'],r.get('outcome')) for r in v['results'] if r.get('outcome')!=o[r['claim']]['outcome'] or r.get('agrees') is False])
    print(v['results'][0].keys())
v=a['verifications'][1]
for r in v['results'][6:30]: print(r['claim'],'->',str(r.get('response'))[:700])
import json
d=json.load(open('targets/openneuro.json'))
def walk(x):
    if isinstance(x,dict):
        if x.get('id') in('ds003944','ds003947') or x.get('identifier') in('ds003944','ds003947') : print(json.dumps(x)[:1500])
        for k,z in x.items():
            if k in('ds003944','ds003947'): print(k,json.dumps(z)[:1500])
            walk(z)
    elif isinstance(x,list): [walk(z) for z in x]
walk(d)
E
grep -c catalystneuro targets/dandisets.json targets/openneuro.json; cat entries/aubonnet-2026/entry.yaml | head -60; ls questions | grep aubonnet
```

```
assumed ['figs1-nbs-lower-connectivity', 'fig2-static-edgeni-lower', 'figs11-five-states', 'dynamic-no-other-group-difference', 'dynamic-no-other-correlation-whole-group', 'fig6-medicated-total-ev-lower', 'dynamic-medicated-unmedicated-no-difference', 'figs8-gcp-ana-unmedicated', 'figs9-gcp-ava-unmedicated', 'figs2-pca-dimensionality']
seed ['dynamic-medicated-unmedicated-no-difference']
REVIEWED Round 1. The verifier worked from the executed notebook with the conclusion cells and the summary removed, the helper modules, the claims file and the paper. It ran helper functions on synthetic input, recomputed the ages, and looked at the archive's file lists. It did not download the EEG or re-run the notebook, and the paper's main Figures 2 to 8 were not supplied to it. It agreed with every outcome it could compare (16 reproduced, 2 partially, 11 not, 15 blocked) and would give the 15 blocked claims the reason methods_underspecified. It reported no misreading in the claims file. Cell numbers and values in the reasons are those of the notebook it was given. Where a reason points to its list of problems (B) or of things it could not check (C), the point is added in brackets. Points not tied to one claim were answered as follows. The choice of the uncentred correlation in the explained variance is stated as an assumption in the notebook (B2). A noise reference is added (B7). Noise gives a single-window wPLI of 0.52 against 0.58 in the recordings, and an uncentred total explained variance of 0.755 against 0.782. The windows that touch zeros are left out in a variant (B8). asrpy's message is explained (it finds no bad window to remove), its ten recordings are named and left out in a variant, and the iterations and final gradient of every ICA are summarised, with the few runs above the tolerance named (B9). The restarts stay on every tenth window and are now also halved on the way, both stated as deviations, and the variation over seeds is given (B10). Bad windows are deleted 
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def walk(x):
    if isinstance(x,dict):
        if x.get('id') in('ds003944','ds003947'): print(x['id'],repr(x.get('catalystneuro')),x.get('title'))
        [walk(z) for z in x.values()]
    elif isinstance(x,list): [walk(z) for z in x]
walk(d)
E
grep -c 'ds00394' targets/dandisets.json
mkdir -p docs/pilot-notes summaries
cat > docs/pilot-notes/aubonnet-2026-01.md <<'E'
# aubonnet-2026, Aubonnet et al. 2026

Sixteen claims reproduced on the two datasets, two partially and 11 not
reproduced, and 15 blocked as `methods_underspecified`. Ten outcomes rest on an
assumption, mostly the reading adopted where the Methods leave a step open, and
one of them, `dynamic-medicated-unmedicated-no-difference`, is also marked seed
sensitive. Both verification rounds agreed with all 44 outcomes and nothing was
proposed after the second, so there was no third round; the first gave
`methods_underspecified` as the reason for the blocked claims where the record
had `other`, and the author took it. It pins version 1.0.1 of both datasets. The
paper, "What Static Connectivity Misses: Dynamic Alpha-Band Brain Network States
in First-Episode Psychosis" (Brain Topography, doi:10.1007/s10548-026-01249-9),
pools the resting EEG of 78 people with first-episode psychosis (FEP) and 60
controls, computes alpha-band connectivity (wPLI) between 68 cortical regions,
and reports lower static connectivity in FEP, five brain network states (BNS)
with group differences in some of them, and correlations with symptoms and
cognition, mostly in medicated or unmedicated FEP taken apart. The claims were
written from the full text and the supplement, without images of main Figures 2
to 8; the paper links no code. The cohort, the clinical tables, the static
measures and the claims that need no state number could be tested, but 15 claims
that depend on a numbered state could not, as no state found here fits the
paper's descriptions and the paper gives no centroids. The counts, cognitive
scores and symptom scores match the paper, and alpha power differs between the
groups (p = 0.039). Static strength and clustering lean lower in FEP without
reaching significance (p = 0.084 and 0.080, and above 0.05 in every reading).
The network test finds one network lower in FEP (p = 0.038), but with 92 edges
against the paper's 1694, and it is fragile: without ten people it has 6 edges
and p = 0.14. The edge-wise index built on that network reproduces (p = 0.0016),
but the test is circular and the record does not count it as independent
evidence. Five states are chosen, though other seeds often favour 3 or 4, and in
the main reading one state is led by visual, three by motor and one by auditory
nodes, where the paper has three visual and two default mode states. For several
blocked claims the tests in all five states settle the matter under any
numbering: the lower variation (CV) of path length in BNS 1 of FEP appears in no
state (smallest corrected p = 0.66), while the correlations of state strength
and clustering with avolition in unmedicated FEP hold in all five. The static
correlations with anhedonia and avolition in unmedicated FEP reproduce in every
reading (r = -0.656 and -0.696 for strength), the one with bizarre behaviour is
a near miss (r = -0.469 where the criterion asks for more than 0.5), and those
with positive formal thought disorder in medicated FEP are weaker and not
significant. Total explained variance is not significantly lower in medicated
FEP (p = 0.082), and its correlation with thought disorder is not significant in
FEP as a whole (r = -0.29, p = 0.070). The absence of differences between
medicated and unmedicated FEP is not reproduced, but rests on 3 of 76 values
with no correction across metrics, and one of five seeds finds none. Round 1
found that one form of explained variance was computed but never tested, that
the choice of the uncentred form was not stated as an assumption, and that
single windows are close to the noise level; in reply every form was tested, and
combined readings, a noise reference and simulated sources were added. Round 2
found that the text described another run than the one saved in the notebook (92
edges against 75, p = 0.038 against 0.044). The notebook had been executed again
after the text was written, most likely on a different kind of processor, and
the ICA amplifies differences in rounding; the processor instructions are now
fixed, the re-run gives the numbers in the text, and the summary sets both runs
side by side. The author asked a reader no questions. The notebook ran in 48
minutes at first and 56 at the end, against a limit of 60, so restarts were cut,
and the seeds repeat the clustering and permutations but not the preprocessing.

Five people in ds003944 appear under two ids, such as sub-2174 and sub-2174A,
with the same sex, race and 67 clinical and cognitive scores, ages 1 to 23 days
apart and different recordings, and `participants.tsv` does not say that they
are the same people (major); an analysis that takes the participants as
independent is wrong by five, and counting each person once turns the 143
recordings into the paper's 138 people. The other findings on the data are
minor. Three recordings of ds003944 hold a stretch in which all 60 EEG channels
are exactly zero, sub-2124 (21 s), sub-2135 (14 s) and sub-2176A (11 s). 55 of
the 143 recordings are sampled at 3000 Hz, where the paper states 1000 Hz for
all. `sans.json` puts SANS item 8 (inappropriate affect) under alogia, while
only the scale's own grouping with affective flattening gives the means of the
paper's Table S1. The sidecars name TP9 as the reference, but ds003944 stores an
ordinary signal under that channel and ds003947 has no such channel, and neither
dataset has electrode positions. Chlorpromazine doses are missing for sub-2000
and sub-2054, the SAPS, SANS and GAS scores for sub-2015 and sub-2178, and the
overall MCCB score for sub-2015 and sub-2125, without a note. In the paper, the
mean ages of the groups are swapped between the Methods and Table S1, and the
data agree with the table; Table S1 names Welch's t-test but prints the degrees
of freedom of the pooled test; the counts of Table S2 include the two people
without symptom scores as symptom-free, and without them one comparison the
paper calls not significant has p = 0.040; the correlations of BNS 5 with
attention are placed in unmedicated FEP by the Results and in medicated FEP by
the legend of Figure 8; and the network threshold of t = 2.5 looks nearer 2 in
Figure S1B, read by eye, where a threshold of 1.5 gives 1054 edges here. The
questions put to the paper's authors are which rules defined non-brain
components and bad windows, and which template, source orientation and averaging
were used; how the phase for the wPLI was taken; how the k-means input, the
explained variance and the choice of five states were defined, with the
centroids of the states; which 91 metrics entered the principal component
analysis and whether they were scaled; the tails and variances of the tests and
which variables were residualised; and which threshold the network test used.

The author's points on the protocol: no `blocked_by` value fits a claim that
cannot be judged because a parent claim was not reproduced; it does not say
whether a claim on a numbered state can be judged when every numbering gives the
same answer, and such claims were blocked with the results in the notes; step 3
says that several readings do not apply to claims of absence while step 1.6 asks
for every reading, and all were run, with the outcome judged on the main one;
repeating a 27-minute preprocessing under five seeds does not fit the time
limit, so only the clustering and permutations were repeated; seeds are defined
per claim and not for steps that many claims share, and that of
`fig2-static-strength-lower` was used; the severity table covers one recording
stored as two but not one person under two ids with different recordings, which
was rated major; and conclusions sit in the notebook, so correcting one number
cost another run of 48 minutes.
E
cat > summaries/aubonnet-2026-01.md <<'E'
The paper's main findings mostly did not hold up in this data or could not be tested. Static alpha-band connectivity leaned lower in first-episode psychosis, but strength and clustering missed significance (p = 0.084 and 0.080), in a pipeline rebuilt with several steps the paper does not specify. Five brain network states were found, but not the paper's visual and default mode states. Its findings on particular states, including less variable path length in psychosis, therefore could not be judged, as the paper gives no state maps to match. The links between weaker static connectivity and anhedonia and avolition in unmedicated patients did hold, as did the cohort and clinical comparisons.
E
wc -w summaries/aubonnet-2026-01.md docs/pilot-notes/aubonnet-2026-01.md; grep -nE '—|–|rather|\*\*' summaries/aubonnet-2026-01.md docs/pilot-notes/aubonnet-2026-01.md; git status --short
```

```
ds003944 [] None
ds003947 [] None
0
 111 summaries/aubonnet-2026-01.md
1306 docs/pilot-notes/aubonnet-2026-01.md
1417 total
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
?? docs/pilot-notes/aubonnet-2026-01.md
?? scripts
?? summaries/aubonnet-2026-01.md
```

**Agent**

The notes and the summary are written. I'm tightening two sentences so they match the record more closely.

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/aubonnet-2026-01.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("""For several
blocked claims the tests in all five states settle the matter under any
numbering: the lower variation (CV) of path length in BNS 1 of FEP appears in no
state (smallest corrected p = 0.66), while the correlations of state strength
and clustering with avolition in unmedicated FEP hold in all five.""",
"""The
blocked claims were also tested in all five states, and some would come out the
same under any numbering: the lower variation (CV) of path length in BNS 1 of
FEP appears in no state (smallest corrected p = 0.66), while the correlations of
state strength and clustering with avolition in unmedicated FEP hold in all five
in the main reading.""")
open(p,'w').write(s)
p='summaries/aubonnet-2026-01.md'; s=open(p).read()
r("but not the paper's visual and default mode states","but not the paper's pattern of visual and default mode states")
open(p,'w').write(s)
E
wc -w summaries/aubonnet-2026-01.md; ls -la scripts .idea | head; git status --short; cat docs/pilot-notes/aubonnet-2026-01.md summaries/aubonnet-2026-01.md
```

```
113 summaries/aubonnet-2026-01.md
crw-rw-rw- 1 nobody nogroup 1, 3 Jan  1 21:37 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Jan  1 21:37 scripts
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
?? docs/pilot-notes/aubonnet-2026-01.md
?? scripts
?? summaries/aubonnet-2026-01.md
# aubonnet-2026, Aubonnet et al. 2026

Sixteen claims reproduced on the two datasets, two partially and 11 not
reproduced, and 15 blocked as `methods_underspecified`. Ten outcomes rest on an
[... 101 more lines not kept]
```

**Agent**

# aubonnet-2026, Aubonnet et al. 2026

Sixteen claims reproduced on the two datasets, two partially and 11 not reproduced, and 15 blocked as `methods_underspecified`. Ten outcomes rest on an assumption, mostly the reading adopted where the Methods leave a step open, and one of them, `dynamic-medicated-unmedicated-no-difference`, is also marked seed sensitive. Both verification rounds agreed with all 44 outcomes and nothing was proposed after the second, so there was no third round; the first gave `methods_underspecified` as the reason for the blocked claims where the record had `other`, and the author took it. It pins version 1.0.1 of both datasets. The paper, "What Static Connectivity Misses: Dynamic Alpha-Band Brain Network States in First-Episode Psychosis" (Brain Topography, doi:10.1007/s10548-026-01249-9), pools the resting EEG of 78 people with first-episode psychosis (FEP) and 60 controls, computes alpha-band connectivity (wPLI) between 68 cortical regions, and reports lower static connectivity in FEP, five brain network states (BNS) with group differences in some of them, and correlations with symptoms and cognition, mostly in medicated or unmedicated FEP taken apart. The claims were written from the full text and the supplement, without images of main Figures 2 to 8; the paper links no code. The cohort, the clinical tables, the static measures and the claims that need no state number could be tested, but 15 claims that depend on a numbered state could not, as no state found here fits the paper's descriptions and the paper gives no centroids. The counts, cognitive scores and symptom scores match the paper, and alpha power differs between the groups (p = 0.039). Static strength and clustering lean lower in FEP without reaching significance (p = 0.084 and 0.080, and above 0.05 in every reading). The network test finds one network lower in FEP (p = 0.038), but with 92 edges against the paper's 1694, and it is fragile: without ten people it has 6 edges and p = 0.14. The edge-wise index built on that network reproduces (p = 0.0016), but the test is circular and the record does not count it as independent evidence. Five states are chosen, though other seeds often favour 3 or 4, and in the main reading one state is led by visual, three by motor and one by auditory nodes, where the paper has three visual and two default mode states. The blocked claims were also tested in all five states, and some would come out the same under any numbering: the lower variation (CV) of path length in BNS 1 of FEP appears in no state (smallest corrected p = 0.66), while the correlations of state strength and clustering with avolition in unmedicated FEP hold in all five in the main reading. The static correlations with anhedonia and avolition in unmedicated FEP reproduce in every reading (r = -0.656 and -0.696 for strength), the one with bizarre behaviour is a near miss (r = -0.469 where the criterion asks for more than 0.5), and those with positive formal thought disorder in medicated FEP are weaker and not significant. Total explained variance is not significantly lower in medicated FEP (p = 0.082), and its correlation with thought disorder is not significant in FEP as a whole (r = -0.29, p = 0.070). The absence of differences between medicated and unmedicated FEP is not reproduced, but rests on 3 of 76 values with no correction across metrics, and one of five seeds finds none. Round 1 found that one form of explained variance was computed but never tested, that the choice of the uncentred form was not stated as an assumption, and that single windows are close to the noise level; in reply every form was tested, and combined readings, a noise reference and simulated sources were added. Round 2 found that the text described another run than the one saved in the notebook (92 edges against 75, p = 0.038 against 0.044). The notebook had been executed again after the text was written, most likely on a different kind of processor, and the ICA amplifies differences in rounding; the processor instructions are now fixed, the re-run gives the numbers in the text, and the summary sets both runs side by side. The author asked a reader no questions. The notebook ran in 48 minutes at first and 56 at the end, against a limit of 60, so restarts were cut, and the seeds repeat the clustering and permutations but not the preprocessing.

Five people in ds003944 appear under two ids, such as sub-2174 and sub-2174A, with the same sex, race and 67 clinical and cognitive scores, ages 1 to 23 days apart and different recordings, and `participants.tsv` does not say that they are the same people (major); an analysis that takes the participants as independent is wrong by five, and counting each person once turns the 143 recordings into the paper's 138 people. The other findings on the data are minor. Three recordings of ds003944 hold a stretch in which all 60 EEG channels are exactly zero, sub-2124 (21 s), sub-2135 (14 s) and sub-2176A (11 s). 55 of the 143 recordings are sampled at 3000 Hz, where the paper states 1000 Hz for all. `sans.json` puts SANS item 8 (inappropriate affect) under alogia, while only the scale's own grouping with affective flattening gives the means of the paper's Table S1. The sidecars name TP9 as the reference, but ds003944 stores an ordinary signal under that channel and ds003947 has no such channel, and neither dataset has electrode positions. Chlorpromazine doses are missing for sub-2000 and sub-2054, the SAPS, SANS and GAS scores for sub-2015 and sub-2178, and the overall MCCB score for sub-2015 and sub-2125, without a note. In the paper, the mean ages of the groups are swapped between the Methods and Table S1, and the data agree with the table; Table S1 names Welch's t-test but prints the degrees of freedom of the pooled test; the counts of Table S2 include the two people without symptom scores as symptom-free, and without them one comparison the paper calls not significant has p = 0.040; the correlations of BNS 5 with attention are placed in unmedicated FEP by the Results and in medicated FEP by the legend of Figure 8; and the network threshold of t = 2.5 looks nearer 2 in Figure S1B, read by eye, where a threshold of 1.5 gives 1054 edges here. The questions put to the paper's authors are which rules defined non-brain components and bad windows, and which template, source orientation and averaging were used; how the phase for the wPLI was taken; how the k-means input, the explained variance and the choice of five states were defined, with the centroids of the states; which 91 metrics entered the principal component analysis and whether they were scaled; the tails and variances of the tests and which variables were residualised; and which threshold the network test used.

The author's points on the protocol: no `blocked_by` value fits a claim that cannot be judged because a parent claim was not reproduced; it does not say whether a claim on a numbered state can be judged when every numbering gives the same answer, and such claims were blocked with the results in the notes; step 3 says that several readings do not apply to claims of absence while step 1.6 asks for every reading, and all were run, with the outcome judged on the main one; repeating a 27-minute preprocessing under five seeds does not fit the time limit, so only the clustering and permutations were repeated; seeds are defined per claim and not for steps that many claims share, and that of `fig2-static-strength-lower` was used; the severity table covers one recording stored as two but not one person under two ids with different recordings, which was rated major; and conclusions sit in the notebook, so correcting one number cost another run of 48 minutes.

---

The paper's main findings mostly did not hold up in this data or could not be tested. Static alpha-band connectivity leaned lower in first-episode psychosis, but strength and clustering missed significance (p = 0.084 and 0.080), in a pipeline rebuilt with several steps the paper does not specify. Five brain network states were found, but not the paper's pattern of visual and default mode states. Its findings on particular states, including less variable path length in psychosis, therefore could not be judged, as the paper gives no state maps to match. The links between weaker static connectivity and anhedonia and avolition in unmedicated patients did hold, as did the cohort and clinical comparisons.

## End of run

20 turns, 2 minutes, $1.03 at API prices, result: success.
