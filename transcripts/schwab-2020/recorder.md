# schwab-2020 · recorder · run 52056519356

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; echo; echo "=== knierim"; head -n 5 docs/pilot-notes/knierim-2000-02.md; echo ==== ROW; python tools/readme_row.py schwab-2020; ls -la transcripts/schwab-2020 summaries docs/pilot-notes | head -150; wc attempts/schwab-2020-02.yaml claims/schwab-2020.yaml transcripts/schwab-2020/*report.md
```

```
<persisted-output>
Output too large (45.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c0cccac7-1503-4cc9-bd34-9027d0f13f95/tool-results/bpjm0ngwv.txt

Preview (first 2KB):
=== docs/pilot-notes/adams-2017-01.md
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
cat attempts/schwab-2020-02.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if any('000947' in str(v) for v in x.values() if isinstance(v,str)): print(json.dumps(x,indent=1))
        for k,v in x.items():
            if '000947' in str(k): print(k,json.dumps(v,indent=1))
            w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (138.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c0cccac7-1503-4cc9-bd34-9027d0f13f95/tool-results/bm4sl74g9.txt

Preview (first 2KB):
schema_version: 3
id: schwab-2020-02
datasets:
- archive: dandi
  id: 000947
  version: 0.261214.1219
  doi: 10.48324/dandi.000947/0.261214.1219
  relation: primary
- archive: dryad
  id: 0cfxpnvxm
  version: '79104'
  doi: 10.5061/dryad.0cfxpnvxm
  relation: primary
paper: doi:10.1371/journal.pbio.3000829
date: 2026-12-25
entry: schwab-2020
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/schwab-2020.yaml
```

**Agent calls Bash**

```bash
for f in transcripts/schwab-2020/*report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (83.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c0cccac7-1503-4cc9-bd34-9027d0f13f95/tool-results/bkv1g7hw6.txt

Preview (first 2KB):
# Claims for Schwab, Kase, Zimnik, Rosenbaum, Codianni, Rubin & Turner (2020), "Neural activity
# during a simple reaching task in macaques is counter to gating and rebound in basal
# ganglia-thalamic communication", PLoS Biol 18(10), e3000829, doi:10.1371/journal.pbio.3000829,
# tested on DANDI:000947 and DRYAD:0cfxpnvxm.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md. It brings up to that protocol the file of 2026-10-19,
# which was read for 000947 alone, and keeps its claim ids.
#
# Text read. The version of record, full text from PubMed Central (PMC7584254),
# paper/10.1371-journal.pbio.3000829.txt: main text, Tables 1 to 3, Methods, and the legends of
# Figs 1 to 6 and S1 to S14. Paragraphs were numbered and Table 1 checked on the JATS XML at Europe
# PMC. The one supplement file supplied is the response to the reviewers; it adds no result. No PDF
# was supplied, so no figure image was read (S1 to S14 are images with their legends in the text).
#
# Code read. The MATLAB scripts deposited with the data, doi:10.5061/dryad.0cfxpnvxm, as mirrored
# on Zenodo record 4000719 (2020-08-24; a deposit, so no commit). Read, but for some plotting
[... 10 more lines not kept]
```

```
<persisted-output>
Output too large (56.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c0cccac7-1503-4cc9-bd34-9027d0f13f95/tool-results/b1wmfv4s2.txt

Preview (first 2KB):
=== transcripts/schwab-2020/author-report.md
The blind repeat of `schwab-2020` is finished: of 47 claims, 27 are reproduced, 9 partially reproduced, 10 not reproduced and 1 blocked. The entry passes `entry.py all` in a clean environment, the record fits the attempt schema, and the handover is built. I committed nothing and did not verify my own work.

## 1. Outcomes

The spike times and trials of 000947 decide each outcome wherever a claim names both datasets. **A** means the outcome rests on an assumption, and **S** means it changes with the random seed.

| Claim | Outcome | Main numbers |
|---|---|---|
| unit-link | reproduced | 391 of 394 units found; 98.6% of rate functions match |
| table1-unit-counts | reproduced | 207 GPi, 184 VLa |
| recording-trials-per-unit | reproduced | 135.9 trials; minimum 16; 191.9 s |
| table1-rest-rate | reproduced | 69.8 and 13.3 spikes/s |
| table1-ap-width | reproduced, A | 0.250 and 0.467 ms |
| hold-period-ramps | reproduced | 99.0%, 98.4%, 49.7% |
| behavior-rt-mt | reproduced, A | no reaction time effect of animal or direction; both for movement duration |
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c0cccac7-1503-4cc9-bd34-9027d0f13f95/tool-results/bpjm0ngwv.txt"
}
```

```
1	=== docs/pilot-notes/adams-2017-01.md
2	# adams-2017, Adams et al. 2017
3	
4	Three claims reproduced on the dataset and seven not reproduced; the four
5	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
6	`with_inputs`) are counted apart, with one reproduced and three not
7	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
8	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
9	`table3-analysis-subset`, that a PD participant with an empty Impact field
10	counts as Mild, and `individual-features-unreliable` and
11	`under-400-words-sufficient`, on the readings and cleaning used where the
12	criterion fixes only the evaluation scheme. The first verification round
13	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
14	the record had not reproduced; the author took it. The second round agreed
15	with all 15, and nothing was proposed after it, so there was no third round.
16	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
17	detection of early Parkinson's Disease using multiple characteristics of
18	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
19	time and latency features from keystrokes that 217 people with and without
20	PD logged at home with the Tappy app, passes them through LDA and an
[... 648 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c0cccac7-1503-4cc9-bd34-9027d0f13f95/tool-results/b1wmfv4s2.txt"
}
```

```
1	=== transcripts/schwab-2020/author-report.md
2	The blind repeat of `schwab-2020` is finished: of 47 claims, 27 are reproduced, 9 partially reproduced, 10 not reproduced and 1 blocked. The entry passes `entry.py all` in a clean environment, the record fits the attempt schema, and the handover is built. I committed nothing and did not verify my own work.
3	
4	## 1. Outcomes
5	
6	The spike times and trials of 000947 decide each outcome wherever a claim names both datasets. **A** means the outcome rests on an assumption, and **S** means it changes with the random seed.
7	
8	| Claim | Outcome | Main numbers |
9	|---|---|---|
10	| unit-link | reproduced | 391 of 394 units found; 98.6% of rate functions match |
11	| table1-unit-counts | reproduced | 207 GPi, 184 VLa |
12	| recording-trials-per-unit | reproduced | 135.9 trials; minimum 16; 191.9 s |
13	| table1-rest-rate | reproduced | 69.8 and 13.3 spikes/s |
14	| table1-ap-width | reproduced, A | 0.250 and 0.467 ms |
15	| hold-period-ramps | reproduced | 99.0%, 98.4%, 49.7% |
16	| behavior-rt-mt | reproduced, A | no reaction time effect of animal or direction; both for movement duration |
17	| behavior-error-rates | partial, A | 3.46% and 3.64% |
18	| figs3-emg-onset | reproduced, A | -124 and -131 ms |
19	| mvt-responsive-fraction | partial | 100% and 98.9%, p = 0.13 |
20	| monophasic-more-in-vla | reproduced | 65.2% and 80.7% |
[... 603 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/schwab-2020-02.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: schwab-2020-02
3	datasets:
4	- archive: dandi
5	  id: 000947
6	  version: 0.261214.1219
7	  doi: 10.48324/dandi.000947/0.261214.1219
8	  relation: primary
9	- archive: dryad
10	  id: 0cfxpnvxm
11	  version: '79104'
12	  doi: 10.5061/dryad.0cfxpnvxm
13	  relation: primary
14	paper: doi:10.1371/journal.pbio.3000829
15	date: 2026-12-25
16	entry: schwab-2020
17	provenance:
18	  kind: agent
19	  accountable:
20	    name: CatalystNeuro
[... 2204 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if any('000947' in str(v) for v in x.values() if isinstance(v,str)): print(json.dumps(x,indent=1)[:5000])
        for k,v in x.items():
            if '000947' in str(k): print(k,json.dumps(v,indent=1)[:5000])
            w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
python tools/readme_row.py schwab-2020; ls summaries | tail -5; for f in $(git ls-files summaries | tail -3); do echo "== $f"; cat $f; done; grep -nE '^ *(- id|id|statement|figure|source|quote|text|where|location|role|importance):' claims/schwab-2020.yaml | cut -c1-330 | head -c 28000
```

```
{
 "dandiset": "000947",
 "name": "Reach-related Single Unit Activity in the Parkinsonian Macaque",
 "published_version": "0.261214.1219",
 "asset_count": 378,
 "size_gb": 1048.82,
 "data_standards": [
  "Neurodata Without Borders (NWB)"
 ],
 "species": [
  "Macaca mulatta - Rhesus monkey"
 ],
 "approaches": [
  "electrophysiological approach"
 ],
 "papers": [
  {
   "doi": "10.1371/journal.pbio.3000829",
   "title": "Neural activity during a simple reaching task in macaques is counter to gating and rebound in basal ganglia-thalamic communication",
   "relation": "IsDescribedBy",
[... 224 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/schwab-2020-02.yaml'))
o=d['outcomes'];print(len([x for x in o if x.get('assumed')]),[x['claim'] for x in o if x.get('seed_sensitive')])
print([(i+1,f['severity']) for i,f in enumerate(d['findings']) if f.get('severity')])
c=yaml.safe_load(open('claims/schwab-2020.yaml'));c=c if isinstance(c,list) else c['claims']
from collections import Counter
print(Counter(str(x.get('datasets') or x.get('data')) for x in c)); print({k:v for k,v in c[0].items() if k!='criterion'})
E
head -qn 1 docs/pilot-notes/*-0[234].md | tail -40; grep -hoiE "[^.]*(earlier attempt|reconcil|blind)[^.]*\." docs/pilot-notes/{arbabi-2023-02,bakker-2025-02,barzo-2025-02,boran-2022-02}.md | head -20; git status --short
```

**Agent calls Read**

```json
{
 "file_path": "claims/schwab-2020.yaml",
 "limit": 135
}
```

```
21 ['ccf-direction-specific', 'ccf-sensitivity', 'figs12-gpi-gpi-synchrony-low']
[(1, 'major'), (2, 'critical'), (3, 'critical'), (4, 'major'), (5, 'major'), (6, 'major'), (7, 'major'), (8, 'major'), (9, 'major'), (10, 'minor'), (27, 'major'), (28, 'minor'), (31, 'major'), (32, 'minor'), (33, 'minor')]
Counter({"['000947', 'dryad-0cfxpnvxm']": 37, "['000947']": 6, "['dryad-0cfxpnvxm']": 4})
{'id': 'unit-link', 'kind': 'link', 'statement': "The units of the paper's list in the Dryad deposit can be found in 000947, and the spike times and trials there give the peri-movement activity the deposit stores for them.", 'source': 'Data Availability; Gaia_Analy.mat and Isis_Analy.mat as FigS6_S8.m reads them', 'quote': 'Data and code can be found at https://doi.org/10.5061/dryad.0cfxpnvxm', 'datasets': ['000947', 'dryad-0cfxpnvxm']}
# patel-2026, Patel et al. 2026, second attempt
# pelot-2020, Pelot et al. 2020, second attempt
# petersen-2020 again, Petersen et al. 2020
# peterson-2021, Peterson et al. 2021, second attempt
# peyrache-2015, Peyrache et al. 2015, second attempt
# ramachandran-2022, Ramachandran et al. 2022, second attempt
# ramachandran-2026, Ramachandran et al. 2026, second attempt
# sabatini-2024, Sabatini et al. 2024, second attempt
# 000582, Sargolini et al. 2006, second attempt
# 000008, Scala et al. 2021
# scala-2021, Scala et al. 2021, third attempt
# 000691, Scherrer et al. 2023, second attempt
# 001271, Semenov et al. 2025
# 001272, Semenov et al. 2025
# 001273, Semenov et al. 2025
# 001516, Semenov et al. 2026
[... 39 more lines not kept]
```

```
1	# Claims for Schwab, Kase, Zimnik, Rosenbaum, Codianni, Rubin & Turner (2020), "Neural activity
2	# during a simple reaching task in macaques is counter to gating and rebound in basal
3	# ganglia-thalamic communication", PLoS Biol 18(10), e3000829, doi:10.1371/journal.pbio.3000829,
4	# tested on DANDI:000947 and DRYAD:0cfxpnvxm.
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
6	# protocol as stated in docs/protocol.md. It brings up to that protocol the file of 2026-10-19,
7	# which was read for 000947 alone, and keeps its claim ids.
8	#
9	# Text read. The version of record, full text from PubMed Central (PMC7584254),
10	# paper/10.1371-journal.pbio.3000829.txt: main text, Tables 1 to 3, Methods, and the legends of
11	# Figs 1 to 6 and S1 to S14. Paragraphs were numbered and Table 1 checked on the JATS XML at Europe
12	# PMC. The one supplement file supplied is the response to the reviewers; it adds no result. No PDF
13	# was supplied, so no figure image was read (S1 to S14 are images with their legends in the text).
14	#
15	# Code read. The MATLAB scripts deposited with the data, doi:10.5061/dryad.0cfxpnvxm, as mirrored
16	# on Zenodo record 4000719 (2020-08-24; a deposit, so no commit). Read, but for some plotting
17	# lines of Fig4_S10to13.m and FigS4.m: Fig2_3_S8_S9.m, FigS6_S8.m, Fig4_S10to13.m, Fig5_S14.m, Fig6.m, FigS2.m,
18	# FigS3.m, FigS4.m, FigS5.m, FigS7.m and PeriEventChange_SDF_pctchng.m (the detection function). The
19	# scripts start from stored results. Not deposited is the code that builds the SDFs, fits the
20	# control trend, computes the cross-correlations, noise correlations and their surrogates, sorts
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.txt <<'E'
# schwab-2020, Schwab et al. 2020, second attempt

29 claims reproduced on the two datasets, 11 partially, five not reproduced and one, `fig1-vla-localization`, blocked for missing data; the link claim `unit-link` is left out of these counts and reproduced. 21 outcomes rest on an assumption and three depend on the random seed. The first verification round agreed with 46 of the 47 outcomes and gave `ccf-sensitivity` as reproduced where the record had not reproduced; the author took it, and moved `figs12-gpi-gpi-synchrony-low` to partially reproduced by leaving out a pair that is one neuron listed twice. The second round agreed with all 47, the author then proposed five changes, and a third round reviewed those five and agreed. It pins version 0.261214.1219 of 000947 and version 79104 of the Dryad deposit. The paper, Schwab, Kase, Zimnik, Rosenbaum, Codianni, Rubin and Turner, "Neural activity during a simple reaching task in macaques is counter to gating and rebound in basal ganglia-thalamic communication" (PLoS Biol 18(10):e3000829), records single units in GPi and VLa of two monkeys during reaching, and reports that increases in firing are the most common response in both areas, that VLa changes begin before GPi changes, that correlations between GPi and VLa units are rare and unbiased, and that VLa firing dips slightly after GPi bursts and pauses at rest. The claims were written from the full text and the deposited MATLAB scripts, without the figure images; where a claim names both datasets, the spike times and trials of 000947 decide it and the deposit's stored values are reported beside it. Every claim could be tested but the localization of VLa by stimulation, whose mapping recordings are in neither dataset. Of the paper's 394 units 391 are found in 000947, and 98.6% of their rate functions match the stored ones at r > 0.9. VLa leads GPi (median onsets -83.0 and -51.5 ms, p = 0.021), but significantly in G and not in I (p = 0.45), and the lead is lost with the deposit's longer baseline trend alone (p = 0.072) and with all of 000947's own units (p = 0.38). GPi decreases lag VLa increases (-34.0 and -88.0 ms), 95.69% of comparisons conflict with gating, which says little by itself as 79.3% of the latency differences are of 50 ms or more, and the peaks of the cross-correlations are no larger than those of jittered controls. VLa decreases do not lead GPi increases (-80.0 and -81.0 ms, p = 0.67), noise correlations lie to the right of the shuffled ones at rest (p < 0.0025) and during movement (p = 0.035), and the leads in the preferred direction are not significant. VLa falls below its band after pauses only, by at most 0.21 percentage points, and not once shuffled events are kept inside rest, so that partial outcome is called weak. The five changes of round 3 rest on how the interspike-interval (ISI) function is filled before a trial's first spike and after its last, which the Methods do not say: a rule found from the deposit's own spike times gives back its stored functions (median r 1.00000) and lowers the VLa decreases from 162 to 124. It moved `increases-most-common` and `figs6b-form-consistent-across-directions` to reproduced and three claims to partially reproduced, among them `figs9-latency-magnitude`, which the record says is not good evidence, as the correlation is absent in spikes/s; the effect on the claims was known before the change was proposed, and the other claims keep the values of the whole spike train. Round 1 also found that the burst definition had been chosen for giving the paper's durations and that the action potential search cut off some troughs; the first is now justified by the cited definition and the second was corrected, with the choice of width changed after its results were seen. Round 2 found sentences the outputs did not support, among them that the core finding holds without naming the cases where the lead is lost, which were corrected. Of the 21 claims tested by both attempts 11 have another outcome than in `schwab-2020-01`: eight because the claims file changed, most by taking the paper's own unit list, two on a reading, and `fig4-ccf-rare` because the earlier code used 1 ms bins that do not fit the sample grid. The author was blind to the earlier attempt, though its summary was left in the checkout, unopened, and the release notes of the pinned version mentioned an independent reproduction attempt. The first clean run failed because `statsmodels` was missing from the requirements, which was fixed; the notebooks took about 5 and 24 minutes at first and 6 and 34 minutes after round 3.

The dataset was converted by CatalystNeuro (catalystneuro/turner-lab-to-nwb). Six pairs of units on different channels of one file share 88% or more of their spikes in 000947, where 2.9 to 7.9% are expected, so one neuron seems to be listed as two units, and nothing in the units tables marks them (critical); in I_170518_2 the two trains are identical (18,841 spikes each). One of the pairs, G_140728_1 channels 1 and 2, is also in the paper's unit list on Dryad as two GPi units (critical). The pre-MPTP files hold more units than the paper analysed and do not say which it kept: 208 GPi and 255 VLa units meet the minima of the Methods, against 209 and 185 in the paper (major). 21 of the 254 pre-MPTP files have no curated `units` table, and eight of them hold 13 of the paper's units, found only among the sorted units; 18 units are labelled "Thalamus" without a nucleus, 15 of them VLa in the paper; 38 of the 231 sessions of the deposit's behaviour tables are absent; and 87 of Gaia's 119 pre-MPTP sessions have no time of the return to the home key, which the paper's definition of rest needs (all major). The two units of G_140524_1 channel 3 have other activity in 000947 than in the deposit, and the files do not show which is right (major). In the Dryad deposit two records of Isis hold the spike-density functions of another unit, about half of the movement durations are missing, and the pair data name no units and hold 433 pairs where the unit list can form 374 (all major). Three of the paper's units are not in 000947, one pre-MPTP file has no trials table, 279 trials of Isis start before the cue, and the EMG and the stimulation mapping are not in the files (all minor). Of the 11 findings of the earlier attempt on the data, six are fixed in this version, two partly fixed and three still present. In the paper and its code, the stored onsets use a baseline fitted from -1500 ms to the cue where the Methods give 700 ms, and with the ISI rule this changes the outcome of eight claims; with both, 000947 gives the paper's lead of VLa decreases (-108.0 against -59.0 ms, p = 0.017). The deposited script gives leads of 15.5, 19.0 and 13.5 ms for S8A to S8C Fig where the paper prints 28, 28.5 and 29.5, a rank sum test finds a difference between the simulated onsets of S7 Fig, and the printed p-values of the noise correlations come from a two-sided test where the Methods describe a one-sided one. Ten questions are put to the paper's authors, among them which rule left 332 and 372 noise correlations of 866 in the deposit, when the stated rule leaves out none of the 742 here, how the ISI function was filled at the ends of a trial, how bursts and their surrogates were made, and over how many ms the simulated correlation was spread. Questions on the claims file went to a reader in `questions/schwab-2020.yaml`.

The author's points on the protocol: `entry.py check` rejects the staged path that the Dryad guide tells notebooks to read, so the path was built from parts; it wants one seed per claim, but several criteria reuse the surrogates of `fig4-ccf-rare`, whose seed was used for all of them; it does not say whether extra seeds may use fewer draws, and fewer were used for the burst averages and S5 Fig; it does not say whether an outcome that changes under a reading the claims file did not choose counts as assumed, and most were marked so; `measured` cannot hold a value that does not exist, so it was left out for `fig5-vla-decrease-after-gpi-bursts`; "negative on average before" in `fig5d-pauses-follow-bursts` has no window, and 200 ms was used; "less than the SD bands" in `figs5-detection-bias` does not say which band, and the wider was used; the protocol counts duplicate units once where the claims file counts every record of the paper's list, which was followed with the result without the duplicate shown; and release notes can reveal an earlier attempt to a blind author, of which the protocol does not warn.
E
fold -s -w 79 $TMPDIR/n.txt | sed 's/ *$//' > docs/pilot-notes/schwab-2020-02.md
cat > summaries/schwab-2020-02.md <<'E'
Most of the paper's case against gating and rebound holds up in this data, with some gaps. Firing increases were the commonest response in GPi and VLa, spike correlations between the two were rare, and VLa changes led GPi changes (median onsets -83.0 and -51.5 ms), though significantly in only one monkey. VLa decreases did not lead GPi increases, unless the analysis follows processing steps found in the authors' deposit but not in the Methods. Noise correlations differed from chance, possibly because the authors excluded pairs by a rule they do not describe, and the VLa dip after GPi bursts was absent and that after pauses weak. The stimulation mapping that located VLa could not be tested, as its recordings are not public.
E
wc -c docs/pilot-notes/schwab-2020-02.md; wc -w summaries/schwab-2020-02.md; grep -nE "—|–|rather|\*\*" docs/pilot-notes/schwab-2020-02.md summaries/schwab-2020-02.md; grep -c "id:" questions/schwab-2020.yaml; awk 'length>80' docs/pilot-notes/schwab-2020-02.md; git status --short docs summaries
```

```
8565 docs/pilot-notes/schwab-2020-02.md
123 summaries/schwab-2020-02.md
0
?? docs/pilot-notes/schwab-2020-02.md
?? summaries/schwab-2020-02.md
```

**Agent calls Bash**

```bash
python - <<'E'
p='summaries/schwab-2020-02.md';s=open(p).read()
s=s.replace(", with some gaps","").replace(", as its recordings are not public"," because its recordings are not public").replace("the VLa dip after GPi bursts was absent and that after pauses weak","VLa dips after GPi bursts were absent and those after pauses weak").replace("Firing increases were the commonest response in GPi and VLa","Firing increases were commonest in GPi and VLa").replace("unless the analysis follows processing steps found in the authors' deposit but not in the Methods","unless processed by steps found in the authors' deposit but not the Methods")
assert len(s.split())<120; open(p,'w').write(s); print(len(s.split()))
import textwrap
p='docs/pilot-notes/schwab-2020-02.md';t=open(p).read()
ps=[' '.join(x.split()) for x in t.strip().split('\n\n')]
a="279 trials of Isis start before the cue"
assert a in ps[2]
ps[2]=ps[2].replace(a,"movement starts before the cue in 279 trials of Isis")
open(p,'w').write('\n\n'.join([ps[0]]+[textwrap.fill(x,79,break_long_words=False,break_on_hyphens=False) for x in ps[1:]])+'\n')
E
ls questions/schwab-2020.yaml; git status --short docs summaries; cat docs/pilot-notes/schwab-2020-02.md summaries/schwab-2020-02.md
```

```
114
questions/schwab-2020.yaml
?? docs/pilot-notes/schwab-2020-02.md
?? summaries/schwab-2020-02.md
# schwab-2020, Schwab et al. 2020, second attempt

29 claims reproduced on the two datasets, 11 partially, five not reproduced and
one, `fig1-vla-localization`, blocked for missing data; the link claim
`unit-link` is left out of these counts and reproduced. 21 outcomes rest on an
assumption and three depend on the random seed. The first verification round
agreed with 46 of the 47 outcomes and gave `ccf-sensitivity` as reproduced
where the record had not reproduced; the author took it, and moved
`figs12-gpi-gpi-synchrony-low` to partially reproduced by leaving out a pair
that is one neuron listed twice. The second round agreed with all 47, the
author then proposed five changes, and a third round reviewed those five and
agreed. It pins version 0.261214.1219 of 000947 and version 79104 of the Dryad
deposit. The paper, Schwab, Kase, Zimnik, Rosenbaum, Codianni, Rubin and
Turner, "Neural activity during a simple reaching task in macaques is counter
to gating and rebound in basal ganglia-thalamic communication" (PLoS Biol
18(10):e3000829), records single units in GPi and VLa of two monkeys during
[... 101 more lines not kept]
```

**Agent**

I've written the notes and the summary. One clause in the summary reads awkwardly, so I'm fixing that before I finish.

**Agent calls Bash**

```bash
sed -i "s/unless processed by steps found/unless the data are processed by steps found/" summaries/schwab-2020-02.md; wc -w summaries/schwab-2020-02.md; cat summaries/schwab-2020-02.md; git status --short docs summaries attempts claims entries
```

```
117 summaries/schwab-2020-02.md
Most of the paper's case against gating and rebound holds up in this data. Firing increases were commonest in GPi and VLa, spike correlations between the two were rare, and VLa changes led GPi changes (median onsets -83.0 and -51.5 ms), though significantly in only one monkey. VLa decreases did not lead GPi increases, unless the data are processed by steps found in the authors' deposit but not the Methods. Noise correlations differed from chance, possibly because the authors excluded pairs by a rule they do not describe, and VLa dips after GPi bursts were absent and those after pauses weak. The stimulation mapping that located VLa could not be tested because its recordings are not public.
?? docs/pilot-notes/schwab-2020-02.md
?? summaries/schwab-2020-02.md
```

**Agent**

# schwab-2020, Schwab et al. 2020, second attempt

29 claims reproduced on the two datasets, 11 partially, five not reproduced and one, `fig1-vla-localization`, blocked for missing data; the link claim `unit-link` is left out of these counts and reproduced. 21 outcomes rest on an assumption and three depend on the random seed. The first verification round agreed with 46 of the 47 outcomes and gave `ccf-sensitivity` as reproduced where the record had not reproduced; the author took it, and moved `figs12-gpi-gpi-synchrony-low` to partially reproduced by leaving out a pair that is one neuron listed twice. The second round agreed with all 47, the author then proposed five changes, and a third round reviewed those five and agreed. It pins version 0.261214.1219 of 000947 and version 79104 of the Dryad deposit. The paper, Schwab, Kase, Zimnik, Rosenbaum, Codianni, Rubin and Turner, "Neural activity during a simple reaching task in macaques is counter to gating and rebound in basal ganglia-thalamic communication" (PLoS Biol 18(10):e3000829), records single units in GPi and VLa of two monkeys during reaching, and reports that increases in firing are the most common response in both areas, that VLa changes begin before GPi changes, that correlations between GPi and VLa units are rare and unbiased, and that VLa firing dips slightly after GPi bursts and pauses at rest. The claims were written from the full text and the deposited MATLAB scripts, without the figure images; where a claim names both datasets, the spike times and trials of 000947 decide it and the deposit's stored values are reported beside it. Every claim could be tested but the localization of VLa by stimulation, whose mapping recordings are in neither dataset. Of the paper's 394 units 391 are found in 000947, and 98.6% of their rate functions match the stored ones at r > 0.9. VLa leads GPi (median onsets -83.0 and -51.5 ms, p = 0.021), but significantly in G and not in I (p = 0.45), and the lead is lost with the deposit's longer baseline trend alone (p = 0.072) and with all of 000947's own units (p = 0.38). GPi decreases lag VLa increases (-34.0 and -88.0 ms), 95.69% of comparisons conflict with gating, which says little by itself as 79.3% of the latency differences are of 50 ms or more, and the peaks of the cross-correlations are no larger than those of jittered controls. VLa decreases do not lead GPi increases (-80.0 and -81.0 ms, p = 0.67), noise correlations lie to the right of the shuffled ones at rest (p < 0.0025) and during movement (p = 0.035), and the leads in the preferred direction are not significant. VLa falls below its band after pauses only, by at most 0.21 percentage points, and not once shuffled events are kept inside rest, so that partial outcome is called weak. The five changes of round 3 rest on how the interspike-interval (ISI) function is filled before a trial's first spike and after its last, which the Methods do not say: a rule found from the deposit's own spike times gives back its stored functions (median r 1.00000) and lowers the VLa decreases from 162 to 124. It moved `increases-most-common` and `figs6b-form-consistent-across-directions` to reproduced and three claims to partially reproduced, among them `figs9-latency-magnitude`, which the record says is not good evidence, as the correlation is absent in spikes/s; the effect on the claims was known before the change was proposed, and the other claims keep the values of the whole spike train. Round 1 also found that the burst definition had been chosen for giving the paper's durations and that the action potential search cut off some troughs; the first is now justified by the cited definition and the second was corrected, with the choice of width changed after its results were seen. Round 2 found sentences the outputs did not support, among them that the core finding holds without naming the cases where the lead is lost, which were corrected. Of the 21 claims tested by both attempts 11 have another outcome than in `schwab-2020-01`: eight because the claims file changed, most by taking the paper's own unit list, two on a reading, and `fig4-ccf-rare` because the earlier code used 1 ms bins that do not fit the sample grid. The author was blind to the earlier attempt, though its summary was left in the checkout, unopened, and the release notes of the pinned version mentioned an independent reproduction attempt. The first clean run failed because `statsmodels` was missing from the requirements, which was fixed; the notebooks took about 5 and 24 minutes at first and 6 and 34 minutes after round 3.

The dataset was converted by CatalystNeuro (catalystneuro/turner-lab-to-nwb). Six pairs of units on different channels of one file share 88% or more of their spikes in 000947, where 2.9 to 7.9% are expected, so one neuron seems to be listed as two units, and nothing in the units tables marks them (critical); in I_170518_2 the two trains are identical (18,841 spikes each). One of the pairs, G_140728_1 channels 1 and 2, is also in the paper's unit list on Dryad as two GPi units (critical). The pre-MPTP files hold more units than the paper analysed and do not say which it kept: 208 GPi and 255 VLa units meet the minima of the Methods, against 209 and 185 in the paper (major). 21 of the 254 pre-MPTP files have no curated `units` table, and eight of them hold 13 of the paper's units, found only among the sorted units; 18 units are labelled "Thalamus" without a nucleus, 15 of them VLa in the paper; 38 of the 231 sessions of the deposit's behaviour tables are absent; and 87 of Gaia's 119 pre-MPTP sessions have no time of the return to the home key, which the paper's definition of rest needs (all major). The two units of G_140524_1 channel 3 have other activity in 000947 than in the deposit, and the files do not show which is right (major). In the Dryad deposit two records of Isis hold the spike-density functions of another unit, about half of the movement durations are missing, and the pair data name no units and hold 433 pairs where the unit list can form 374 (all major). Three of the paper's units are not in 000947, one pre-MPTP file has no trials table, movement starts before the cue in 279 trials of Isis, and the EMG and the stimulation mapping are not in the files (all minor). Of the 11 findings of the earlier attempt on the data, six are fixed in this version, two partly fixed and three still present. In the paper and its code, the stored onsets use a baseline fitted from -1500 ms to the cue where the Methods give 700 ms, and with the ISI rule this changes the outcome of eight claims; with both, 000947 gives the paper's lead of VLa decreases (-108.0 against -59.0 ms, p = 0.017). The deposited script gives leads of 15.5, 19.0 and 13.5 ms for S8A to S8C Fig where the paper prints 28, 28.5 and 29.5, a rank sum test finds a difference between the simulated onsets of S7 Fig, and the printed p-values of the noise correlations come from a two-sided test where the Methods describe a one-sided one. Ten questions are put to the paper's authors, among them which rule left 332 and 372 noise correlations of 866 in the deposit, when the stated rule leaves out none of the 742 here, how the ISI function was filled at the ends of a trial, how bursts and their surrogates were made, and over how many ms the simulated correlation was spread. Questions on the claims file went to a reader in `questions/schwab-2020.yaml`.

The author's points on the protocol: `entry.py check` rejects the staged path that the Dryad guide tells notebooks to read, so the path was built from parts; it wants one seed per claim, but several criteria reuse the surrogates of `fig4-ccf-rare`, whose seed was used for all of them; it does not say whether extra seeds may use fewer draws, and fewer were used for the burst averages and S5 Fig; it does not say whether an outcome that changes under a reading the claims file did not choose counts as assumed, and most were marked so; `measured` cannot hold a value that does not exist, so it was left out for `fig5-vla-decrease-after-gpi-bursts`; "negative on average before" in `fig5d-pauses-follow-bursts` has no window, and 200 ms was used; "less than the SD bands" in `figs5-detection-bias` does not say which band, and the wider was used; the protocol counts duplicate units once where the claims file counts every record of the paper's list, which was followed with the result without the duplicate shown; and release notes can reveal an earlier attempt to a blind author, of which the protocol does not warn.

**Summary**

Most of the paper's case against gating and rebound holds up in this data. Firing increases were commonest in GPi and VLa, spike correlations between the two were rare, and VLa changes led GPi changes (median onsets -83.0 and -51.5 ms), though significantly in only one monkey. VLa decreases did not lead GPi increases, unless the data are processed by steps found in the authors' deposit but not the Methods. Noise correlations differed from chance, possibly because the authors excluded pairs by a rule they do not describe, and VLa dips after GPi bursts were absent and those after pauses weak. The stimulation mapping that located VLa could not be tested because its recordings are not public.

## End of run

14 turns, 2 minutes, $1.51 at API prices, result: success.
