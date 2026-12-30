# nurminen-2026 · recorder · run 52100280115

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | tee $TMPDIR/l; for f in $(cat $TMPDIR/l); do echo "== $f"; cat $f; done; python tools/readme_row.py nurminen-2026; ls -la transcripts/nurminen-2026 summaries | head -40; wc attempts/nurminen-2026-01.yaml claims/nurminen-2026.yaml transcripts/nurminen-2026/*.md
```

**Agent calls Bash**

```bash
cat claims/nurminen-2026.yaml; grep -n -i -B12 -A25 'hqbzkh1x4' targets/dandisets.json
```

```
<persisted-output>
Output too large (38.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6e69610e-e09e-4ff1-b5e3-7ede71b0d415/tool-results/bz571xvq9.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/agarwal-2018-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/ali-2023-01.md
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
[... 17 more lines not kept]
```

```
<persisted-output>
Output too large (102.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6e69610e-e09e-4ff1-b5e3-7ede71b0d415/tool-results/bu9mhpdcg.txt

Preview (first 2KB):
# Claims for Nurminen, Bijanzadeh & Angelucci (2026), "Size tuning of neural response variability in
# laminar circuits of macaque primary visual cortex", eLife, doi:10.7554/elife.86334.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read: the version of record (PMC12931924, JATS XML flattened, paper/10.7554-elife.86334.txt),
# with Materials and methods, all figure and figure-supplement legends, and Appendix 1
# (Supplementary methods and Supplementary results). No PDF was supplied, so no figure was looked
# at. Only the title and description of the Dryad dataset were read.
#
# Code read: https://github.com/nurminenlab/variability-sizetuning-analysis at commit
# 056d7f846c09ed83bdd0173a294c8205aa68ef72 (2026-02-20). MU-analysis and SU-analysis each hold
# figure scripts (1-PaperFigures) and preprocessing (3-Preprocessing). Script names below are from
# MU-analysis unless SU is written. Its README sends the reader to
# https://github.com/nurminenlab/Preprocessing (read at commit
# c9f57d9fbecdcda7135a6e6c322081d50ad7294b) for the trial rasters. The scripts call a helper library,
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/nurminen-2026-01.yaml"
}
```

```
1	schema_version: 3
2	id: nurminen-2026-01
3	datasets:
4	- archive: dryad
5	  id: hqbzkh1x4
6	  version: '427265'
7	  doi: 10.5061/dryad.hqbzkh1x4
8	  relation: primary
9	paper: doi:10.7554/elife.86334
10	date: 2026-12-27
11	entry: nurminen-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1625 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/nurminen-2026/author-report.md"
}
```

```
1	The attempt on `nurminen-2026` is complete through the handover: 53 claims tested, 23 reproduced, 23 partially reproduced, 7 not reproduced, none blocked. The final clean run passed, `check` gives 0 errors, and nothing was committed.
2	
3	## 1. Outcomes
4	
5	Marks: a = rests on a stated assumption, s = the outcome changes with the random seed.
6	
7	| Reproduced (23) | Partially reproduced (23) | Not reproduced (7) |
8	|---|---|---|
9	| fig1-example-units | fig2a-fano-falls-to-rf | fig2d-near-surround-lowers-ig (s) |
10	| fig2a-surround-suppression | fig2b-sg-fano-rises-beyond-rf | fig2j-per-neuron-surround-correlation |
11	| fig2b-ig-minimum-at-2rf (a, s) | fig2e-per-neuron-surround (a) | fig3-proportion-of-amplifiers |
12	| fig2b-g-no-surround-effect (a) | fig2f-far-surround-g-ig-unchanged | figs3-1-not-eye-movements |
13	| fig2c-rf-stimulus-quenches (a) | fig2k-far-surround-correlation | fig5e-per-neuron-surround-no-effect (a, s) |
14	| fig2c-sg-quenched-more-than-ig (a) | suppression-stronger-in-facilitated-units | fig5f-far-surround-lowers-ig-shared-variance (a) |
15	| fig2f-far-surround-raises-sg (a, s) | fano-increases-larger-than-decreases | figs5-1-mean-matched-far-surround-raises-sg-g (a) |
16	| fig2def-units-vary-in-every-layer | figs2-2-mean-matched-small-against-rf | |
17	| fig2g-size-at-lowest-fano | figs2-2-mean-matched-sg-increase | |
18	| fig2h-size-at-highest-fano | figs2-2-mean-matched-g-ig-decrease | |
19	| figs2-1-increase-in-all-penetrations | su-fano-falls-to-rf-in-most-units (s) | |
20	| fig2i-near-surround-no-correlation | su-near-surround-lowers-fano | |
[... 73 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/nurminen-2026-01.yaml",
 "offset": 1646
}
```

```
1646	  - claim: su-near-surround-lowers-fano
1647	    agrees: true
1648	    outcome: partially_reproduced
1649	    reason: IG holds (p ≤ 0.002). SG has one-sided p = 0.089 and 0.116.
1650	    response: No change of outcome. It is now marked as seed sensitive, since one seed reproduces the
1651	      claim with all tuned units. The 3-spike sample is added (B10) and is partial.
1652	  - claim: su-far-surround
1653	    agrees: true
1654	    outcome: reproduced
1655	    reason: '(assumption: the 28 and 17 units). On the paper''s stated sample both parts hold. With all
1656	      tuned units, IG keeps falling and the outcome is partial.'
1657	    response: No change of outcome. The 3-spike sample is added (B10). It needs no removal by eye and
1658	      also reproduces the claim. The Result text says that all tuned units and the code's windows give
1659	      partial (B6).
1660	  - claim: su-size-at-lowest-fano
1661	    agrees: true
1662	    outcome: reproduced
1663	    reason: 2.03 and 2.80 (sample b), 2.85 and 2.83 (sample a), all within tolerance.
1664	    response: No change of outcome. The 3-spike sample is added (B10) and agrees.
1665	  - claim: su-size-at-highest-fano
[... 503 more lines not kept]
```

**Agent calls Bash**

```bash
for f in $(cat $TMPDIR/l | sed -n 1,2p); do echo "== $f"; cat $f; done | head -c 28000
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
[... 174 more lines not kept]
```

**Agent calls Bash**

```bash
for f in $(cat $TMPDIR/l | sed -n 3,5p); do echo "== $f"; cat $f; done | head -c 29000; wc -w $(cat $TMPDIR/l)
```

```
== docs/pilot-notes/aimon-2019-01.md
# aimon-2019, Aimon et al. 2019

Four claims reproduced on the dataset and 21 blocked, 14 for insufficient
metadata and seven for missing data; the two claims on data elsewhere are
counted apart, with `s2-psf-resolution`, tested on the paper's own bead widths
in S1 Data, reproduced and `s27-two-photon-comparison` blocked, as the
two-photon data of Mann and colleagues cannot be identified. Two outcomes rest
on an assumption: `fig5-turning-components-r` and `fig5-v-precedes-lag` take
the inverted V and claw-like shapes from the colours the paper's code gives the
components, as the shapes could not be judged from the maps. The first
verification round agreed with 25 of the 27 outcomes and gave
`fig5-turning-components-r` as partially reproduced and `fig5-v-precedes-lag`
as blocked where the record had reproduced and not reproduced; the author kept
the first, and with saved checkpoint copies of the turning notebooks that
colour three more flies changed the second to reproduced (assumed). The second
round agreed with 25 outcomes, would have rated `fig5-v-precedes-lag`
partially reproduced, which the author kept as reproduced with the
disagreement recorded, and held that `methods-photobleaching` had not been
shown too large; the author proposed reproduced, and a third round reviewed
[... 287 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/readme_row.py nurminen-2026; ls -la transcripts/nurminen-2026; ls summaries | head -5; ls summaries | wc -l; wc transcripts/nurminen-2026/*.md; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'hqbzkh1x4' in v for v in o.values()): print(json.dumps(o)[:3000])
        for k,v in o.items():
            if 'hqbzkh1x4' in str(k): print(k,json.dumps(v)[:3000])
            w(v)
    elif isinstance(o,list): [w(x) for x in o]
w(d)
E
for f in $(ls -t summaries/*.md | head -3); do cat $f; done
```

**Agent calls Bash**

```bash
head -c 29000 claims/nurminen-2026.yaml
```

```
| [DRYAD:hqbzkh1x4](https://datadryad.org/dataset/doi:10.5061/dryad.hqbzkh1x4) | [Nurminen et al. 2026](https://doi.org/10.7554/elife.86334) | 22 | 24 | 7 | 0 | [`nurminen-2026`](entries/nurminen-2026) |
total 1152
drwxr-xr-x   2 runner runner   4096 Dec 27 11:16 .
drwxr-xr-x 599 runner runner  20480 Dec 27 11:16 ..
-rw-r--r--   1 runner runner   6724 Dec 27 11:16 author-report.md
-rw-r--r--   1 runner runner   2961 Dec 27 11:16 author-revise-1-report.md
-rw-r--r--   1 runner runner 243979 Dec 27 11:16 author-revise-1.md
-rw-r--r--   1 runner runner   2508 Dec 27 11:16 author-revise-2-report.md
-rw-r--r--   1 runner runner 123945 Dec 27 11:16 author-revise-2.md
-rw-r--r--   1 runner runner 431988 Dec 27 11:16 author.md
-rw-r--r--   1 runner runner   2821 Dec 27 11:16 claims-check-report.md
-rw-r--r--   1 runner runner  40144 Dec 27 11:16 claims-check.md
-rw-r--r--   1 runner runner   3072 Dec 27 11:16 claims-report.md
-rw-r--r--   1 runner runner 138050 Dec 27 11:16 claims.md
-rw-r--r--   1 runner runner  15995 Dec 27 11:16 verifier-1-report.md
-rw-r--r--   1 runner runner  47535 Dec 27 11:16 verifier-1.md
-rw-r--r--   1 runner runner  10219 Dec 27 11:16 verifier-2-report.md
-rw-r--r--   1 runner runner  63656 Dec 27 11:16 verifier-2.md
README.md
adams-2017-01.md
[... 22 more lines not kept]
```

```
# Claims for Nurminen, Bijanzadeh & Angelucci (2026), "Size tuning of neural response variability in
# laminar circuits of macaque primary visual cortex", eLife, doi:10.7554/elife.86334.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read: the version of record (PMC12931924, JATS XML flattened, paper/10.7554-elife.86334.txt),
# with Materials and methods, all figure and figure-supplement legends, and Appendix 1
# (Supplementary methods and Supplementary results). No PDF was supplied, so no figure was looked
# at. Only the title and description of the Dryad dataset were read.
#
# Code read: https://github.com/nurminenlab/variability-sizetuning-analysis at commit
# 056d7f846c09ed83bdd0173a294c8205aa68ef72 (2026-02-20). MU-analysis and SU-analysis each hold
# figure scripts (1-PaperFigures) and preprocessing (3-Preprocessing). Script names below are from
# MU-analysis unless SU is written. Its README sends the reader to
# https://github.com/nurminenlab/Preprocessing (read at commit
# c9f57d9fbecdcda7135a6e6c322081d50ad7294b) for the trial rasters. The scripts call a helper library,
# data_analysislib (github.com/nurminenlab/Analysis), which could not be reached: it is not among the
# lab's public repositories. It holds the ratio-of-Gaussians functions, the sliding-window
# variance, the mean matching and the outlier rule, so those are known only from the paper's words
# and from how they are called. The repository also holds precomputed results (2-PrecomputedAnalysis);
[... 410 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/nurminen-2026; cat claims-report.md claims-check-report.md author-revise-1-report.md author-revise-2-report.md verifier-1-report.md
```

```
I wrote `claims/nurminen-2026.yaml` with 52 claims. The checker reports 0 problems, with every quote and statistical value found in the text. Nothing is committed.

**Text read:** the eLife version of record (PMC12931924), with Methods, all legends, and Appendix 1 (supplementary methods and results). No PDF was supplied, so I looked at no figures. On Dryad I read only the title and description.

**Code read:** `nurminenlab/variability-sizetuning-analysis` at `056d7f8` and `nurminenlab/Preprocessing` at `c9f57d9`. I did not open the precomputed results in the first repository. One script has a pasted single-unit test output in a comment, which I saw; the file discloses it at the claim it affects.

**Counts**

| | Claims |
|---|---|
| Total | 52 |
| With a quote | 52 |
| With statistics | 36 |
| With expected values | 34 |
| With a criterion | 52 |

**Details left open, with the readings named**
- **Rate and Fano-factor fits:** the code fits five parameters per ratio-of-Gaussians function. They are read with or without an additive offset.
- **Per-neuron surround:** the slope has risen by 10% of its minimum, or has recovered to 0.1 times the minimum (the code's version).
- **Factor Analysis counts:** one 300 ms count per trial, or 80 ms bins over 400 ms (from the code). Each is run with and without a square root.
[... 247 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/nurminen-2026/verifier-2-report.md | cut -c1-1500; grep -n -i 'hqbzkh1x4\|nurminen' targets/dandisets.json | cut -c1-600; ls targets; grep -rl hqbzkh1x4 targets; python - <<'E'
import yaml,collections
d=yaml.safe_load(open('attempts/nurminen-2026-01.yaml'))
print(collections.Counter(o['outcome'] for o in d['outcomes']), sum(o.get('assumed',False) for o in d['outcomes']), [o['claim'] for o in d['outcomes'] if o.get('seed_sensitive')],len([o for o in d['outcomes'] if o.get('seed_sensitive')]))
for v in d['verifications']: print([r['claim'] for r in v['results'] if not r['agrees']])
for f in d['findings']: print(f['kind'],f.get('severity'))
print({k:d[k] for k in d if k not in('outcomes','findings','verifications')})
E
ls questions | grep nurm
```

```
cat: transcripts/nurminen-2026/verifier-2-report.md: No such file or directory
grep: targets/dandisets.json: No such file or directory
ls: cannot access 'targets': No such file or directory
grep: targets: No such file or directory
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'attempts/nurminen-2026-01.yaml'
ls: cannot access 'questions': No such file or directory
```

**Agent calls Bash**

```bash
grep -n -A12 'id: fig5\|id: fig4\|id: fig3-prop\|id: fig3b\|id: figs3' claims/nurminen-2026.yaml | cut -c1-200; tail -30 claims/nurminen-2026.yaml
```

```
Exit code 1
grep: claims/nurminen-2026.yaml: No such file or directory
tail: cannot open 'claims/nurminen-2026.yaml' for reading: No such file or directory
```

**Agent calls Bash**

```bash
cd  cat transcripts/nurminen-2026/verifier-2-report.md | cut -c1-900; grep -n -i 'hqbzkh1x4\|nurminen' targets/dandisets.json | cut -c1-600; ls targets; grep -rl hqbzkh1x4 targets; python - <<'E'
import yaml,collections
d=yaml.safe_load(open('attempts/nurminen-2026-01.yaml'))
print(collections.Counter(o['outcome'] for o in d['outcomes']), sum(o.get('assumed',False) for o in d['outcomes']), [o['claim'] for o in d['outcomes'] if o.get('seed_sensitive')],len([o for o in d['outcomes'] if o.get('seed_sensitive')]))
for v in d['verifications']: print([r['claim'] for r in v['results'] if not r['agrees']])
for f in d['findings']: print(f['kind'],f.get('severity'))
print({k:d[k] for k in d if k not in('outcomes','findings','verifications')})
E
ls questions | grep nurm
```

```
# Verifier report, round 2: Nurminen et al. 2026 (doi:10.7554/elife.86334)

**Basis.**
- The claims file and the attempt record each hold 53 claims. The record has 22 reproduced, 24 partially reproduced and 7 not reproduced, none blocked, with 19 marked assumed and 11 seed sensitive.
- A script confirmed that outcomes and flags match between the record, the README table and both Summary tables.
- Cell numbers count from 0 and include markdown cells. "F" is `fano_factor.ipynb` and "S" is `shared_variance.ipynb`.
- I did not re-run the notebooks. `docs/protocol.md` was again not among my materials, so I could not check the seed rule against it.

## 1. Outcomes and assumptions

**I agree with all 53 stated outcomes**, taking the claim's own seed (`main`). That includes the four recorded as disagreements with round 1:

| Claim | Now | Why I agree |
|---|---|---|
| fig2d-near-surround-lowers-ig | not reproduced | IG -4.8%, p = 0.18 (F32) |
| su-fano-falls-to-rf-in-most-units | partially reproduced | 71.4 and 70.6% (F69) |
| fig5ab-shared-variance-falls-to-rf | partially reproduced | SG rises from 0.38 to 0.44 under the legend's reading (S11) |
| fig5g-size-at-lowest-shared-variance | partially reproduced | G 1.34, below 1.40 (S24) |

**Reservations**
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import yaml
for c in yaml.safe_load(open('claims/nurminen-2026.yaml'))['claims']: print(c['id'],'|',c['statement'],'|',c['source'][-60:],'|',c.get('data'))
E
tail -25 claims/nurminen-2026.yaml; for t in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | sort -u | shuf -n 400 --random-source=/dev/zero); do grep -l 'DRYAD\|Dryad' $t; done | head; git status --short
```

```
fig1-example-units | In three example MUs Fano-factor falls as the grating grows to fill the RF. Beyond the RF it rises in the SG unit, stays the same in the G unit, and in the IG unit falls further at about twice the RF and returns to about its RF value for larger gratings. | e variability by stimulus size, paragraph 1; Figure 1A to 1C | None
fig2a-fano-falls-to-rf | In SG, G and IG layers, enlarging the grating up to the RF diameter progressively decreases the population's normalized Fano-factor and increases its firing rate. | esponse variability by stimulus size, paragraph 2; Figure 2A | None
fig2a-surround-suppression | Firing rate decreases in all layers as the grating grows beyond the RF, and this surround suppression is strongest in SG layers. | esponse variability by stimulus size, paragraph 3; Figure 2A | None
fig2b-sg-fano-rises-beyond-rf | In SG layers Fano-factor is lowest for a grating matched to the RF and is significantly higher at 2, 4 and 8 times the RF diameter and at 26 degrees, where it is highest. | esponse variability by stimulus size, paragraph 5; Figure 2B | None
fig2b-ig-minimum-at-2rf | In IG layers Fano-factor is lowest at twice the RF diameter, where it is significantly below its value at the RF, and at 4 and 8 times the RF and at 26 degrees it does not differ from the RF value. | esponse variability by stimulus size, paragraph 6; Figure 2B | None
fig2b-g-no-surround-effect | In G layers Fano-factor falls as a small grating grows to the RF size and does not change significantly for larger gratings. | esponse variability by stimulus size, paragraph 7; Figure 2B | None
fig2c-rf-stimulus-quenches | A grating matched to the RF reduces Fano-factor below the pre-stimulus baseline in all layers (median change SG -34.4%, G -24.3%, IG -13.7%). | esponse variability by stimulus size, paragraph 8; Figure 2C | None
fig2c-sg-quenched-more-than-ig | The reduction of Fano-factor by an RF-sized grating is significantly larger in SG than in IG layers, an
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dryad.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'hqbzkh1x4' in v for v in o.values()): print(json.dumps(o)[:3000]); return
        for k,v in o.items():
            if 'hqbzkh1x4' in str(k): print(k,json.dumps(v)[:3000])
            w(v)
    elif isinstance(o,list): [w(x) for x in o]
w(d)
E
grep -c catalystneuro targets/dryad.json; ls docs/pilot-notes/nurminen* summaries/nurminen* 2>&1
grep -n -i 'abstract' claims/nurminen-2026.yaml | head
```

```
{"id": "hqbzkh1x4", "name": "Size tuning of neural response variability in laminar circuits of macaque primary visual cortex", "url": "https://datadryad.org/dataset/doi:10.5061/dryad.hqbzkh1x4", "doi": "10.5061/dryad.hqbzkh1x4", "published_version": "427265", "version_number": 8, "published": "2026-02-24", "license": "https://spdx.org/licenses/CC0-1.0.html", "asset_count": 35, "size_gb": 1.3884, "data_standards": ["CSV", "npy", "pkl", "zip"], "files": [{"path": "amplification_DF_division.csv", "size": 14260, "file_id": 4620790, "sha256": "5ddecb3d66b9f3dc872d0e55fb139fa34f2e797723375e7c9fbfa86dbc2febc3"}, {"path": "extracted_params-nearsurrounds-Jul2023.csv", "size": 43071, "file_id": 4620788, "sha256": "863b70737e1eeec2621278e854e3ea7f3e8ee9fc5f33e299d766153f909dab23"}, {"path": "FA_covariances_G.npy", "size": 1448, "file_id": 4620797, "sha256": "b9ffb475b451a5f3411742bc5f8a2ab459c48270cd81ea053c7b4ce0e63f71a9"}, {"path": "FA_covariances_IG.npy", "size": 7528, "file_id": 4620798, "sha256": "f2cf8138f40ec88b9c23585ce490af7810031e78ee33bff7a07bdbbf1abf00e9"}, {"path": "FA_covariances_SG.npy", "size": 2512, "file_id": 4620799, "sha256": "d1c4db24cd4199f04337916c636f40d0b78c93c44d811c629b5a901e55f87f53"}, {"path": "GPFA-long-rasters.zip", "size": 3408835, "file_id": 4620796, "sha256": "ab56ac551075403a851e095bb413d482f60e024a68bba0bdb93cc24fd246ae87"}, {"path": "layers_MK366P1.npy", "size": 264, "file_id": 4620792, "sha256": "9a5164c3602127d3ffb7fb9cb47182c190e36bf4f4ff66d999ef147e5c38871c"}, {"path": "layers_MK366P3.npy", "size": 264, "file_id": 4620791, "sha256": "9a5164c3602127d3ffb7fb9cb47182c190e36bf4f4ff66d999ef147e5c38871c"}, {"path": "layers_MK366P8.npy", "size": 256, "file_id": 4620795, "sha256": "4de49c5aa14e54c92104093265ddbc36076d278388cc48a80ba03a0a5b20ac1f"}, {"path": "layers_MK374P1.npy", "size": 240, "file_id": 4620793, "sha256": "43b1bdd77a948b7bc95eacd869e4270ec47c3628d417d65bab537f6ca13c6a51"}, {"path": "layers_MK374P2.npy", "size": 272, "file_id": 4
[... 4 more lines not kept]
```

**Agent**

The dataset isn't in `targets/dandisets.json`, because it is a Dryad deposit. Its entry is in `targets/dryad.json`, so I'm checking the `catalystneuro` field there before writing.

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dryad.json'))
def w(o):
    if isinstance(o,dict):
        if o.get('id')=='hqbzkh1x4': print({k:v for k,v in o.items() if k!='files'})
        else: [w(v) for v in o.values()]
    elif isinstance(o,list): [w(x) for x in o]
w(d)
E
grep -n -o '"catalystneuro": .\{0,80\}' targets/dryad.json | sort -k2 | uniq -c | head -5
sed -n 1520,1545p claims/nurminen-2026.yaml
```

```
{'id': 'hqbzkh1x4', 'name': 'Size tuning of neural response variability in laminar circuits of macaque primary visual cortex', 'url': 'https://datadryad.org/dataset/doi:10.5061/dryad.hqbzkh1x4', 'doi': '10.5061/dryad.hqbzkh1x4', 'published_version': '427265', 'version_number': 8, 'published': '2026-02-24', 'license': 'https://spdx.org/licenses/CC0-1.0.html', 'asset_count': 35, 'size_gb': 1.3884, 'data_standards': ['CSV', 'npy', 'pkl', 'zip'], 'readme': True, 'code': [], 'species': [], 'approaches': [], 'keywords': ['Neuroscience', 'Primates', 'Visual cortex', 'neural response variability', 'cortical layers'], 'papers': [{'doi': '10.7554/elife.86334', 'title': 'Size tuning of neural response variability in laminar circuits of macaque primary visual cortex', 'relation': 'primary_article', 'resource_type': 'JournalArticle', 'preprint': False}], 'catalystneuro': []}
      1 1007:"catalystneuro": []
      1 117:"catalystneuro": []
      1 1327:"catalystneuro": []
      1 1383:"catalystneuro": []
      1 1741:"catalystneuro": []
  - about: SG and G, 26 degrees against RF
    test: one-tailed bootstrap test
    p: 0.18
    p_relation: ">"
  expected:
  - quantity: SG median change in shared variance, 26 degrees against RF
    value: 6.35
    tolerance: 16.97
    unit: "%"
  - quantity: G median change in shared variance, 26 degrees against RF
    value: 7.62
    tolerance: 36.43
    unit: "%"
  criterion: >-
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p.txt <<'E'
Twenty-two claims reproduced on the dataset, 24 partially and seven not reproduced; none is blocked. Twenty outcomes rest on an assumption, most on an additive offset in the fitted size-tuning functions or on Factor Analysis taking one square-rooted count per trial of 300 ms, and 11 are marked as sensitive to the seed. The first verification round agreed with 49 of the 53 outcomes; of the other four the author changed `fig5ab-shared-variance-falls-to-rf` to partially reproduced and kept `fig2d-near-surround-lowers-ig`, `su-fano-falls-to-rf-in-most-units` and `fig5g-size-at-lowest-shared-variance`, which the verifier gave as reproduced. The second round agreed with all 53, and nothing was proposed after it, so there was no third round. It pins version 427265, the only one Dryad lists. The paper, Nurminen, Bijanzadeh and Angelucci, "Size tuning of neural response variability in laminar circuits of macaque primary visual cortex" (eLife, doi:10.7554/elife.86334), records multi-units (MUs) and single units with laminar probes in V1 of two anesthetized macaques, shows gratings of 0.1 to 26 degrees, and reports how the Fano-factor and the shared variance of Factor Analysis change with grating size in supragranular (SG), granular (G) and infragranular (IG) layers. The claims were written from the version of record and the authors' code, without the figures, and a check of the claims file added one claim to the first 52. Every claim could be tested, on the 82 MUs of the paper (31 SG, 15 G and 36 IG) and its 60 single units. The code's helper library is not public, so the fit functions and the mean matching were written from the text and the calls. An RF-sized grating lowers Fano-factor below baseline by a median of 39.2% (SG), 30.8% (G) and 15.9% (IG), all within tolerance. A 26 degree grating raises it in SG layers by 20.4% (p = 0.044), and the IG geometric mean is lowest at twice the RF (p = 0.040), though the IG median change there is -4.8% (p = 0.18), not reproduced. The shared variances of the example penetration return within 0.01 at 0.1 and 0.5 degrees, and a grating of twice the RF lowers IG shared variance by a median of 24.0% (p = 0.001). The IG fall of shared variance at 26 degrees is not reproduced (-14.9%, p = 0.13, against -33.7%), nor are the rate-matched increases in SG and G layers, which rest on 7 and 3 MUs per size, the lack of change at the per-neuron surround, the SG correlation with surround suppression there (r = 0.31, p = 0.095), the 67% of MUs that both amplify and quench (51% here) and the check against eye movements, where one trial decides between not and partially reproduced. The deposited code analyses 0 to 400 ms after stimulus onset where the Methods give 50 to 450 ms; the Methods were followed, and many printed values return only with the code's window. Round 1 found that the test of the mean-matched claims almost always gives significance, that the amplification test has a high false-positive rate, that the cross-validation folds differed between numbers of dimensions, that Figure 5A has two readings and that many outcomes hang on the start of the fits. In reply units were resampled and matched again, the control for amplification was matched to the test, the folds were shared, and the linear-algebra kernel was fixed, as the same seed had ended in different fits on different processors. Four outcomes would change if the lowest-error fit of five starts were taken; the claim's own seed was kept, as the protocol asks. Round 2 found sentences the outputs did not support, among them the account of the fits that do not converge and the baseline window of the shared-variance notebook, which were corrected, and no outcome changed. The author asked a reader no questions. The first full run hit a one-hour limit because of the number of linear-algebra threads; the author's final run took 24.5 minutes, and the two notebooks took 16 and 12 minutes after the first revision.

In the multi-unit file 28 of the 116 units, in five groups of one penetration each, are nearly the same spike train (critical): each shares 80 to 98% of its spikes, to the millisecond, with another unit of its group, where 16 to 29% would be expected by chance, and the README does not say that units repeat, so an analysis of all units, such as one of correlations between them, would come out wrong. None of the 28 is among the 82 units the paper analyses, but three analysed SG units have 82 to 87% of their spikes in the same millisecond as one of unit 18, an IG unit. The finding was rated minor, on ten units, and raised to critical in round 2. selectedData_macaque_Jun2023.pkl is described as the multi-unit data of all recorded units and holds the 87 sorted single units (major). The other findings on the data are minor. 71 of the 87 single units have two or more spikes in one millisecond, up to 6, and counting at most one changes `su-far-surround` to partially reproduced. The field `baseline`, which the selection of units uses, has no description and matches no 400 ms window of the rasters, and `bsl_FR` is in spikes per 100 ms, which is not stated. The baseline files for Factor Analysis run to 50 ms after stimulus onset, the covariance files hold one penetration each, `FF_sup_magn` is blank for 15 of the 32 units with a significant change at 26 degrees, the pooled PSTH file holds only the 26 degree row of each unit, and `fit_RFmaxResponse` is empty. In the paper, the amplification test is made at 18 or 19 diameters per MU without a correction, and with baseline counts in place of the stimulus it finds an increase in 90% of MUs (80 to 90% over five seeds), against 57% with the stimulus. The p-values of the mean-matched Fano-factor comparisons reflect the noise of the matching: with the conditions swapped in a random half of the MUs the test still gives p < 0.05 in 96 to 100% of comparisons. The one-sided bootstrap of the median rejects too often, and one start of the fit does not reach the least-squares fit in every unit. The printed baseline rates of 4.1 and 6.0 Hz are 15.7 and 25.0 Hz in the authors' stored values, no MU has the 564% change the Results leave out, and the code leaves out a trial with the comment "eye movement etc" that the paper does not mention. The questions put to the paper's authors include which analysis window was intended, whether the fitted functions have an additive offset, which slope defines the per-neuron surround, whether Factor Analysis took one square-rooted count per trial, by what rule single units were removed by eye, whether Figure 5A divides by the value at the RF, and how the baseline rates, the 564% change and the mean decrease of 1.85 in SG layers arose.

The author's points on the protocol: `check` rejects a literal `/tmp/...` path where `docs/archives/dryad.md` tells notebooks to read there, and the path was built from parts; the claims file fixes a fit seed (1234) while the protocol derives seeds from the claim, and both were varied together; there is no rule for seeds when claims share a computation, and one claim's seed was used; the claims header gives the code's windows as 50 to 450 ms where they hold 0 to 400 ms, which was recorded without a reader question; there is no rule for combining several open readings with seeds, and one best-supported reading was adopted, with a claim marked as assumed where another reading changes its outcome; some single-unit criteria do not say which sample applies, and the code's was adopted; it does not say whether deposited derived tables may be used, and they served only to check the fits and readings; outcomes with p-values near 0.05 can turn on the optimizer's local minima, which only `seed_sensitive` can mark; and the advice to limit linear-algebra threads does not warn that environment variables have no effect once numpy is loaded, so `threadpoolctl` was used.
E
cat > summaries/nurminen-2026-01.md <<'E'
The main findings on response variability (Fano-factor) in V1 largely hold up in this data, but those on variability shared between neurons hold only in part. Fano-factor fell as gratings grew to fill the receptive field, with one exception in infragranular layers, and the largest grating raised it in supragranular layers. Gratings reaching the near surround lowered shared variance in infragranular layers, but the matching drop in median Fano-factor did not reproduce and depends on the random start of the curve fits. The far-surround changes in shared variance were not significant, with few units left after rate matching and results that vary with the fit. Small gratings amplified variability in 51% of multi-units against 67%, most likely because the paper's code and Methods describe different tests.
E
python - <<'E'
import textwrap,os
t=open(os.environ['TMPDIR']+'/p.txt').read().strip().split('\n\n')
open('docs/pilot-notes/nurminen-2026-01.md','w').write('# nurminen-2026, Nurminen et al. 2026\n\n'+'\n\n'.join(textwrap.fill(p,80,break_long_words=False,break_on_hyphens=False) for p in t)+'\n')
E
wc -w docs/pilot-notes/nurminen-2026-01.md summaries/nurminen-2026-01.md; grep -n -i 'rather\|—\|\*\*' docs/pilot-notes/nurminen-2026-01.md summaries/nurminen-2026-01.md; git status --short docs summaries; git diff --stat
```

```
1357 docs/pilot-notes/nurminen-2026-01.md
 126 summaries/nurminen-2026-01.md
1483 total
?? docs/pilot-notes/nurminen-2026-01.md
?? summaries/nurminen-2026-01.md
```

**Agent**

The summary is over its word limit, and its far-surround sentence is too broad: the rise in granular layers was significant. I'm fixing both and trimming the notes to the length of the recent ones.

**Agent calls Bash**

```bash
cat > summaries/nurminen-2026-01.md <<'E'
The main findings on response variability (Fano-factor) in V1 largely hold up in this data, but those on variability shared between neurons hold only in part. Fano-factor fell as gratings grew to fill the receptive field, with one exception in infragranular layers, and the largest grating raised it in supragranular layers. Near-surround gratings lowered infragranular shared variance, but the drop in median Fano-factor did not reproduce and depends on the random start of the curve fits. The far-surround fall in infragranular shared variance also varies with the fit and was not significant. Small gratings amplified variability in 51% of multi-units against 67%, most likely because the paper's code and Methods describe different tests.
E
python - <<'E'
import textwrap,os
t=open(os.environ['TMPDIR']+'/p.txt').read().strip()
def r(a,b):
    global t
    assert t.count(a)==1,a
    t=t.replace(a,b)
r(' The code\'s helper library is not public, so the fit functions and the mean matching were written from the text and the calls.','')
r(', and a check of the claims file added one claim to the first 52','')
r(' In reply units were resampled',' In reply, units were resampled')
r(', among them the account of the fits that do not converge and the baseline window of the shared-variance notebook, which were corrected, and no outcome changed',', which were corrected, and no outcome changed')
r(', and one start of the fit does not reach the least-squares fit in every unit','')
r(', the pooled PSTH file holds only the 26 degree row of each unit, and',', and')
open('docs/pilot-notes/nurminen-2026-01.md','w').write('# nurminen-2026, Nurminen et al. 2026\n\n'+'\n\n'.join(textwrap.fill(p,80,break_long_words=False,break_on_hyphens=False) for p in t.split('\n\n'))+'\n')
E
wc -w docs/pilot-notes/nurminen-2026-01.md summaries/nurminen-2026-01.md; git status --short docs summaries; git diff --stat; cat docs/pilot-notes/nurminen-2026-01.md
```

```
1273 docs/pilot-notes/nurminen-2026-01.md
 113 summaries/nurminen-2026-01.md
1386 total
?? docs/pilot-notes/nurminen-2026-01.md
?? summaries/nurminen-2026-01.md
# nurminen-2026, Nurminen et al. 2026

Twenty-two claims reproduced on the dataset, 24 partially and seven not
reproduced; none is blocked. Twenty outcomes rest on an assumption, most on an
additive offset in the fitted size-tuning functions or on Factor Analysis taking
one square-rooted count per trial of 300 ms, and 11 are marked as sensitive to
the seed. The first verification round agreed with 49 of the 53 outcomes; of the
other four the author changed `fig5ab-shared-variance-falls-to-rf` to partially
reproduced and kept `fig2d-near-surround-lowers-ig`,
`su-fano-falls-to-rf-in-most-units` and `fig5g-size-at-lowest-shared-variance`,
which the verifier gave as reproduced. The second round agreed with all 53, and
nothing was proposed after it, so there was no third round. It pins version
427265, the only one Dryad lists. The paper, Nurminen, Bijanzadeh and Angelucci,
"Size tuning of neural response variability in laminar circuits of macaque
primary visual cortex" (eLife, doi:10.7554/elife.86334), records multi-units
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/nurminen-2026-01.md'
h,*ps=open(p).read().strip().split('\n\n')
ps=[' '.join(x.split('\n')) for x in ps]
for i,a,b in [(0,'An RF-sized grating lowers','A grating the size of the receptive field (RF) lowers'),(1,'the covariance files hold one penetration each','the three covariance files hold a single penetration')]:
    assert ps[i].count(a)==1; ps[i]=ps[i].replace(a,b)
open(p,'w').write(h+'\n\n'+'\n\n'.join(textwrap.fill(x,80,break_long_words=False,break_on_hyphens=False) for x in ps)+'\n')
E
sed -n 24,30p docs/pilot-notes/nurminen-2026-01.md; grep -n -A1 'covariance' docs/pilot-notes/nurminen-2026-01.md; wc -w summaries/nurminen-2026-01.md; git status --short docs summaries
```

```
tolerance. A 26 degree grating raises it in SG layers by 20.4% (p = 0.044), and
the IG geometric mean is lowest at twice the RF (p = 0.040), though the IG
median change there is -4.8% (p = 0.18), not reproduced. The shared variances of
the example penetration return within 0.01 at 0.1 and 0.5 degrees, and a grating
of twice the RF lowers IG shared variance by a median of 24.0% (p = 0.001). The
IG fall of shared variance at 26 degrees is not reproduced (-14.9%, p = 0.13,
against -33.7%), nor are the rate-matched increases in SG and G layers, which
68:covariance files hold a single penetration, `FF_sup_magn` is blank for 15 of the
69-32 units with a significant change at 26 degrees, and `fit_RFmaxResponse` is
113 summaries/nurminen-2026-01.md
?? docs/pilot-notes/nurminen-2026-01.md
?? summaries/nurminen-2026-01.md
```

**Agent**

I wrote both files, `docs/pilot-notes/nurminen-2026-01.md` and `summaries/nurminen-2026-01.md`, and changed and committed nothing else. This dataset has no entry in `targets/dandisets.json`. I used its entry in `targets/dryad.json`, where `catalystneuro` is empty, so the notes do not have the conversion sentence.

# nurminen-2026, Nurminen et al. 2026

Twenty-two claims reproduced on the dataset, 24 partially and seven not reproduced; none is blocked. Twenty outcomes rest on an assumption, most on an additive offset in the fitted size-tuning functions or on Factor Analysis taking one square-rooted count per trial of 300 ms, and 11 are marked as sensitive to the seed. The first verification round agreed with 49 of the 53 outcomes; of the other four the author changed `fig5ab-shared-variance-falls-to-rf` to partially reproduced and kept `fig2d-near-surround-lowers-ig`, `su-fano-falls-to-rf-in-most-units` and `fig5g-size-at-lowest-shared-variance`, which the verifier gave as reproduced. The second round agreed with all 53, and nothing was proposed after it, so there was no third round. It pins version 427265, the only one Dryad lists. The paper, Nurminen, Bijanzadeh and Angelucci, "Size tuning of neural response variability in laminar circuits of macaque primary visual cortex" (eLife, doi:10.7554/elife.86334), records multi-units (MUs) and single units with laminar probes in V1 of two anesthetized macaques, shows gratings of 0.1 to 26 degrees, and reports how the Fano-factor and the shared variance of Factor Analysis change with grating size in supragranular (SG), granular (G) and infragranular (IG) layers. The claims were written from the version of record and the authors' code, without the figures. Every claim could be tested, on the 82 MUs of the paper (31 SG, 15 G and 36 IG) and its 60 single units. A grating the size of the receptive field (RF) lowers Fano-factor below baseline by a median of 39.2% (SG), 30.8% (G) and 15.9% (IG), all within tolerance. A 26 degree grating raises it in SG layers by 20.4% (p = 0.044), and the IG geometric mean is lowest at twice the RF (p = 0.040), though the IG median change there is -4.8% (p = 0.18), not reproduced. The shared variances of the example penetration return within 0.01 at 0.1 and 0.5 degrees, and a grating of twice the RF lowers IG shared variance by a median of 24.0% (p = 0.001). The IG fall of shared variance at 26 degrees is not reproduced (-14.9%, p = 0.13, against -33.7%), nor are the rate-matched increases in SG and G layers, which rest on 7 and 3 MUs per size, the lack of change at the per-neuron surround, the SG correlation with surround suppression there (r = 0.31, p = 0.095), the 67% of MUs that both amplify and quench (51% here) and the check against eye movements, where one trial decides between not and partially reproduced. The deposited code analyses 0 to 400 ms after stimulus onset where the Methods give 50 to 450 ms; the Methods were followed, and many printed values return only with the code's window. Round 1 found that the test of the mean-matched claims almost always gives significance, that the amplification test has a high false-positive rate, that the cross-validation folds differed between numbers of dimensions, that Figure 5A has two readings and that many outcomes hang on the start of the fits. In reply, units were resampled and matched again, the control for amplification was matched to the test, the folds were shared, and the linear-algebra kernel was fixed, as the same seed had ended in different fits on different processors. Four outcomes would change if the lowest-error fit of five starts were taken; the claim's own seed was kept, as the protocol asks. Round 2 found sentences the outputs did not support, which were corrected, and no outcome changed. The author asked a reader no questions. The first full run hit a one-hour limit because of the number of linear-algebra threads; the author's final run took 24.5 minutes, and the two notebooks took 16 and 12 minutes after the first revision.

In the multi-unit file 28 of the 116 units, in five groups of one penetration each, are nearly the same spike train (critical): each shares 80 to 98% of its spikes, to the millisecond, with another unit of its group, where 16 to 29% would be expected by chance, and the README does not say that units repeat, so an analysis of all units, such as one of correlations between them, would come out wrong. None of the 28 is among the 82 units the paper analyses, but three analysed SG units have 82 to 87% of their spikes in the same millisecond as one of unit 18, an IG unit. The finding was rated minor, on ten units, and raised to critical in round 2. selectedData_macaque_Jun2023.pkl is described as the multi-unit data of all recorded units and holds the 87 sorted single units (major). The other findings on the data are minor. 71 of the 87 single units have two or more spikes in one millisecond, up to 6, and counting at most one changes `su-far-surround` to partially reproduced. The field `baseline`, which the selection of units uses, has no description and matches no 400 ms window of the rasters, and `bsl_FR` is in spikes per 100 ms, which is not stated. The baseline files for Factor Analysis run to 50 ms after stimulus onset, the three covariance files hold a single penetration, `FF_sup_magn` is blank for 15 of the 32 units with a significant change at 26 degrees, and `fit_RFmaxResponse` is empty. In the paper, the amplification test is made at 18 or 19 diameters per MU without a correction, and with baseline counts in place of the stimulus it finds an increase in 90% of MUs (80 to 90% over five seeds), against 57% with the stimulus. The p-values of the mean-matched Fano-factor comparisons reflect the noise of the matching: with the conditions swapped in a random half of the MUs the test still gives p < 0.05 in 96 to 100% of comparisons. The one-sided bootstrap of the median rejects too often. The printed baseline rates of 4.1 and 6.0 Hz are 15.7 and 25.0 Hz in the authors' stored values, no MU has the 564% change the Results leave out, and the code leaves out a trial with the comment "eye movement etc" that the paper does not mention. The questions put to the paper's authors include which analysis window was intended, whether the fitted functions have an additive offset, which slope defines the per-neuron surround, whether Factor Analysis took one square-rooted count per trial, by what rule single units were removed by eye, whether Figure 5A divides by the value at the RF, and how the baseline rates, the 564% change and the mean decrease of 1.85 in SG layers arose.

The author's points on the protocol: `check` rejects a literal `/tmp/...` path where `docs/archives/dryad.md` tells notebooks to read there, and the path was built from parts; the claims file fixes a fit seed (1234) while the protocol derives seeds from the claim, and both were varied together; there is no rule for seeds when claims share a computation, and one claim's seed was used; the claims header gives the code's windows as 50 to 450 ms where they hold 0 to 400 ms, which was recorded without a reader question; there is no rule for combining several open readings with seeds, and one best-supported reading was adopted, with a claim marked as assumed where another reading changes its outcome; some single-unit criteria do not say which sample applies, and the code's was adopted; it does not say whether deposited derived tables may be used, and they served only to check the fits and readings; outcomes with p-values near 0.05 can turn on the optimizer's local minima, which only `seed_sensitive` can mark; and the advice to limit linear-algebra threads does not warn that environment variables have no effect once numpy is loaded, so `threadpoolctl` was used.

**Summary**

The main findings on response variability (Fano-factor) in V1 largely hold up in this data, but those on variability shared between neurons hold only in part. Fano-factor fell as gratings grew to fill the receptive field, with one exception in infragranular layers, and the largest grating raised it in supragranular layers. Near-surround gratings lowered infragranular shared variance, but the drop in median Fano-factor did not reproduce and depends on the random start of the curve fits. The far-surround fall in infragranular shared variance also varies with the fit and was not significant. Small gratings amplified variability in 51% of multi-units against 67%, most likely because the paper's code and Methods describe different tests.

## End of run

20 turns, 2 minutes, $1.58 at API prices, result: success.
