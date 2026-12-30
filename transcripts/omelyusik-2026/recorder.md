# omelyusik-2026 · recorder · run 52564060276

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py omelyusik-2026; ls -R transcripts/omelyusik-2026 summaries | head -60; wc -c attempts/omelyusik-2026-01.yaml claims/omelyusik-2026.yaml transcripts/omelyusik-2026/*.md; grep -n -B12 -A25 ds006136 targets/dandisets.json | cut -c1-1500
```

**Agent calls Read**

```json
{
 "file_path": "attempts/omelyusik-2026-01.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "claims/omelyusik-2026.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/omelyusik-2026/author-report.md"
}
```

```
<persisted-output>
Output too large (38.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dd238207-0c89-4085-ad3e-68e7d822f170/tool-results/bu2xlzgmy.txt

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
1	The attempt on omelyusik-2026 is complete: of 56 claims, 26 are reproduced, 15 partially reproduced, 11 not reproduced and 4 blocked. `entry.py all` reports 0 errors and the notebook ran in 195 s. The handover is in `executed/omelyusik-2026/handover/`. I committed and pushed nothing.
2	
3	## 1. Outcomes
4	
5	"A" means the outcome rests on an assumption. "S" means it changes with the random seed.
6	
7	| Outcome | Claims |
8	|---|---|
9	| Reproduced (26) | fig1b-performance, behaviour-no-learning, fig2b-single-trial-bursts, figs3-lmfg-delay-rate, figs3-rmtg-delay-rate, figs4c-rmfg-burst-rate, figs6a-lmtg-power, fig3d-rmtg-anticorrelation, figs6d-lmtg-anticorrelation, figs5-short-window-correlations, fig4b-rmtg-beta-period (A), figs16-scales-with-number-correct, figs8b-parallel-dynamics (A), fig5b-pbc-delay-raw, fig5c-pbc-top-down, fig5d-nonuniform-pairs, fig5d-preferred-phase, figs9-pbc-performance, figs10-pbc-other-rois (S), figs12-mutual-information (A), figs13-ppl-frontotemporal, figs13-plv-rmtg, figs14a-missouri-performance, figs14c-missouri-burst-rates, figs14c-rmtg-beta-rate-cohorts, figs14e-missouri-pbc |
10	| Partially reproduced (15) | fig2a-lmfg-power, fig2c-lmfg-burst-rate, figs4a-rmfg-power, fig3a-rmtg-power, fig3c-rmtg-beta-burst-rate (S), fig2d-lmfg-anticorrelation, figs4d-rmfg-anticorrelation, figs15c-missouri-mtg-anticorrelation, figs15c-missouri-rmfg-positive, figs7a-raw-rate-performance, figs7a-rmfg-lmtg-raw-rate (A), figs7bc-lmtg-gamma-incorrect (S), figs3-trial-by-trial-glme, figs18-pbc-by-patient, figs11-top-pbc-performance (A) |
11	| Not reproduced (11) | figs1-broadband-modulated, figs6c-lmtg-beta-late-delay, fig4a-lmfg-gamma-performance, fig4a-lmfg-beta-performance, fig4a-rmtg-beta-performance, fig4b-lmfg-period-averages, fig5a-dpli-correct (A), fig5a-dpli-incorrect (A), fig5c-pbc-bottom-up, figs9-pbc-bottom-up-performance (S), figs15c-missouri-lmfg-anticorrelation |
12	| Blocked, data missing (4) | behaviour-no-position-effect, figs17b-mu7-r
[... 53 more lines not kept]
```

```
1	# Claims for Omelyusik, Davis, Nair, Noudoost, Hackett, Smith, Rahimpour, Rolston & Kundu,
2	# "Frontotemporal bursting supports human working memory", NeuroImage 327 (2026), 121718, on
3	# OPENNEURO:ds006136.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-29, protocol as stated in docs/protocol.md (pilot-20).
6	#
7	# Text read: the full text as served by PubMed Central (PMC13143355, open access, JATS flattened
8	# to paper/10.1016-j.neuroimage.2026.121718.txt), with main text, Methods, Tables 1 and 2 and
9	# the legends of Figures 1 to 5; and the supplement (NIHMS2147048-supplement-1.docx, SI Methods
10	# and Results, Figures S1 to S18 with their images, Tables S1 and S2). No PDF was supplied, so
11	# the images of main Figures 1 to 5 were not seen. Quotes marked "supplement" in `source` are in
12	# the docx, not in the .txt; check them against text extracted from the docx.
13	#
14	# Code read: github.com/V-Marco/FT-bursting-WM, commit ba9ab099e8bd19a64af156172f8b90e64e312b1d
15	# (utils.py, figure_23.ipynb, figure_4.ipynb, figure_5.ipynb, matlab_scripts), and the package it
16	# requires, github.com/V-Marco/burst_toolbox, commit bc43e00dd1ff2d9b3929a2f345e4bbc93bd62054
17	# (dsp.py, bursts.py, stats.py, coupling.py). They cover Figures 2 to 5. They hold no code for
18	# the behaviour, the Spearman correlations, the trial-balanced PBC, the mutual information, or
19	# the choice of broadband-modulated channels. Listing the notebooks also showed the first rows
20	# of the printed LFP and power tables; no use was made of them. The stored figure outputs of the
[... 1181 more lines not kept]
```

```
1	schema_version: 3
2	id: omelyusik-2026-01
3	datasets:
4	- archive: openneuro
5	  id: ds006136
6	  version: 1.0.1
7	  doi: 10.18112/openneuro.ds006136.v1.0.1
8	  relation: primary
9	paper: doi:10.1016/j.neuroimage.2026.121718
10	date: 2026-12-29
11	entry: omelyusik-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1658 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/omelyusik-2026-01.yaml",
 "offset": 1679
}
```

```
1679	      (problem 12): the outcome is the same.'
1680	  - claim: figs13-plv-rmtg
1681	    agrees: true
1682	    outcome: reproduced
1683	    reason: Holds for 166 ordered and 83 distinct pairs.
1684	    response: 'Added the check without the RMTG channels whose coordinates are in the left hemisphere
1685	      (problem 12): the outcome is the same.'
1686	  - claim: figs14a-missouri-performance
1687	    agrees: true
1688	    outcome: reproduced
1689	    reason: 76.5, 20.1, 3.2 and 0.2%; chi-squared p = 8e-15.
1690	    response: The cell now has the criterion's partially reproduced branch and says that reading (a) cannot
1691	      be run (problem 13). The outcome is unchanged.
1692	  - claim: figs14c-missouri-burst-rates
1693	    agrees: true
1694	    outcome: reproduced
1695	    reason: No cluster under any variant.
1696	    response: 'Added the check without the RMTG channels whose coordinates are in the left hemisphere
1697	      (problem 12): the outcome is the same.'
1698	  - claim: figs14c-rmtg-beta-rate-cohorts
[... 456 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dd238207-0c89-4085-ad3e-68e7d822f170/tool-results/bu2xlzgmy.txt"
}
```

```
1	== docs/pilot-notes/abramson-2023-01.md
2	# abramson-2023, Abramson et al. 2023
3	
4	Ten claims reproduced on the dataset, three partially and three not
5	reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
6	keeping cells, which the paper leaves open: all 12 combinations of its readings
7	were run, and where they differ the one whose counts are closest to the paper's
8	444 and 235 cells (acb) decides, as the claims file directs. Both verification
9	rounds agreed with all 16 outcomes and nothing was proposed after the second,
10	so there was no third round. It pins version 288013. The paper, Abramson,
11	Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
12	distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
13	Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
14	fixed distance, and reports that distance cells are the majority in
15	fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
16	claims were written from the version of record and the authors' code, without
17	the figure images, so counts printed only in figures are not held to a value.
18	Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
19	BK49's own dependence on session type could not. Cell type depends on session
20	type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 573 more lines not kept]
```

**Agent calls Bash**

```bash
ls transcripts/omelyusik-2026; ls summaries | tail -5; for f in transcripts/omelyusik-2026/*-report.md; do case $f in *author-report.md) ;; *) echo "=== $f"; cat $f;; esac; done | head -c 28000
```

```
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
zhu-2022-01.md
zhu-2023-02.md
zhu-2026-01.md
zhuang-2025-01.md
zynudheen-2026-01.md
=== transcripts/omelyusik-2026/author-revise-1-report.md
[... 298 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c 9200 transcripts/omelyusik-2026/verifier-2-report.md; echo; cat summaries/README.md summaries/abramson-2023-01.md summaries/aksenov-2026-01.md; python -c "
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'ds006136' in v for v in o.values()): print(json.dumps(o,indent=1)[:3000])
        for k,v in o.items():
            if 'ds006136' in k: print(k,json.dumps(v,indent=1)[:3000])
            w(v)
    elif isinstance(o,list):
        for x in o: w(x)
w(d)"; grep -c 'assumed: true' attempts/omelyusik-2026-01.yaml; grep -c 'seed_sensitive: true' attempts/omelyusik-2026-01.yaml; ls docs/pilot-notes | grep omely; git status --short | head
```

```
| not reproduced | reproduced, fragile | Cell 171: the claim holds in 93 of 100 splits with the 400–600 ms baseline. Averaged over splits, with one value per pair, p = 0.011. It holds in only 27 of 100 with the other baseline. |

If the seed rule is as the record quotes it, both recorded outcomes follow it. Both are marked `seed_sensitive`, and the evidence against them is disclosed.

**Changed since round 1**
- **fig3c-rmtg-beta-burst-rate:** I now agree with partially reproduced. The encoding cluster has p = 0.0535 with 10,000 flips (cell 59).
- **fig4b-rmtg-beta-period:** the record now gives the outcome I gave.

**Assumptions (`assumed: true`, 6 claims).** All are stated, and I find all reasonable.

| Claim | Assumption | Comment |
|---|---|---|
| fig5a-dpli-correct, fig5a-dpli-incorrect | wrapped phase difference | It is the definition the paper cites. The record says the paper's code gives the opposite outcome. |
| figs7a-rmfg-lmtg-raw-rate | GLME coding | Six of seven codings give the outcome. |
| figs12-mutual-information | GLME coding and estimator | This is the weakest one. The outcome holds in 6 of 9 and 2 of 9 codings, and neither estimator is the paper's. The conclusion says so. |
| figs8b-parallel-dynamics | measure of likeness | Set by the claims file. |
| figs11-top-pbc-performance | ranking and baseline | All four combinations are shown. |

**Claims file.** I found no misreading of the paper that changes an outcome.

[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "ds006136" -r targets | cut -c1-600; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
s=json.dumps(d)
i=s.find('006136'); print(i, s[max(0,i-300):i+1500] if i>=0 else '')
E
ls targets; cat docs/agents/recorder.md | head -80
```

```
targets/openneuro.json:6229:   "id": "ds006136",
targets/openneuro.json:6231:   "url": "https://openneuro.org/datasets/ds006136/versions/1.0.1",
targets/openneuro.json:6232:   "doi": "10.18112/openneuro.ds006136.v1.0.1",
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
-1 
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 6222,6262p targets/openneuro.json
cat > docs/pilot-notes/omelyusik-2026-01.md <<'E'
# omelyusik-2026, Omelyusik et al. 2026

Twenty-five claims reproduced on the dataset, 16 partially and 11 not
reproduced, and four blocked for missing data. Six outcomes rest on an
assumption: the two on the phase lag index, that the phase difference is
wrapped as in the definition the paper cites; `figs7a-rmfg-lmtg-raw-rate` and
`figs12-mutual-information`, on the reference levels of the mixed models, the
second also on two estimators that stand in for the paper's undescribed one;
`figs8b-parallel-dynamics`, on the measure of likeness; and
`figs11-top-pbc-performance`, on the ranking and the baseline. Four are marked
seed sensitive. The first verification round agreed with 52 of the 56 outcomes;
the author changed `fig4b-rmtg-beta-period` from reproduced to partially
reproduced, as its criterion asks for the outcome both codings give, and kept
the other three. The second round agreed with 54 and would have rated
`figs9-pbc-bottom-up-performance` reproduced but fragile and
`figs10-pbc-other-rois` partially reproduced; the author kept both, as the
protocol takes the outcome under the claim's own seed, and recorded the
disagreement. Nothing was proposed after it, so there was no third round. It
pins version 1.0.1, where the paper cites 1.0.0. The paper, Omelyusik, Davis,
Nair, Noudoost, Hackett, Smith, Rahimpour, Rolston and Kundu, "Frontotemporal
bursting supports human working memory" (NeuroImage 327, 2026, 121718), records
intracranially from patients with epilepsy who hold three items in memory, and
reports that beta and high gamma bursts in left prefrontal (LMFG) and right
temporal (RMTG) cortex change with the task and with performance, that LMFG
leads RMTG in the delay, and that RMTG high gamma bursts couple to LMFG beta
phase (PBC). The claims were written from the full text, the supplement and the
authors' code, without the images of Figures 1 to 5. The three claims on patient
MU7 and the one on item position could not be tested, `figs18-pbc-by-patient`
only in part, and the performance percentages only on the trials kept after
artifact rejection. Behaviour and the delay burst rates reproduce (1.743 high
gamma and 0.038 beta bursts/s in LMFG against 1.7 and 0.04). In LMFG beta power
falls in encoding and in the delay and the beta burst rate falls in the delay,
but the high gamma increases are not significant (power p = 0.053 over all 4096
sign flips). The RMTG beta burst rate rises through the delay, while its rise in
encoding falls just short (summed |t| 17.1 against 17.4). None of the three
differences in burst rate between correct and incorrect trials in Figure 4a is
significant, and with the phase difference wrapped neither region leads. PBC of
LMFG phase and RMTG bursts rises from 0.0109 in fixation to 0.0235 in the delay
and is higher in correct trials, but it does so as much when phase and bursts
come from different trials, so neither result is evidence of coupling within
trials, and the rise comes from one of two patients, P6. The claim that PBC in
the opposite direction stays at baseline is not reproduced, as it falls over
4600 to 5400 ms. The rule for broadband-modulated channels gives 0.0 and 0.0% of
channels under two readings and 90.3 and 94.4% under the third, against 84 and
83%, so the deposited flags, which give 83.9 and 83.3%, were used for every
later claim. Round 1 found that outcomes hang on how bursts cut by the edge of a
trial are treated, that the paper's code reproduces both phase lag claims, that
PBC is confounded with the number of bursts, that the selection behind Figure
S11 is circular and that one seed decides borderline clusters; in reply the
mismatched-trial control was extended, and exact or finer permutation tests and
a split-half selection were added. Round 2 found that 13 records named a variant
that was not printed and that nine claims, not seven, depend on the null of the
paper's code; the variant was then run, with a control for leaving out channels,
and no outcome changed. The author asked a reader no questions. The author's run
took about 46 minutes, and the notebook ran in 195 s at first and about 8
minutes at the end. No notebook run failed.

Patient MU7, whom the paper analyses in Figures S17 and S18, is not in the
dataset, whose README speaks of 13 subjects where the paper has 14 (major).
Snapshot 1.0.0, the one the paper cites, has no trial numbers, and as each
channel keeps a different set of trials (152 to 229 in P1), trials cannot be
paired across channels, which the coupling analyses need; 1.0.1 adds the
trialids tables and leaves the EDF files unchanged (major). The electrode tables
do not agree with the channel labels (major): of 143 channels, 34 have no row in
electrodes.tsv, all 17 of MU2 among them, MU3 LMTG-124 has -999 for its
coordinates, and 7 of the other 108 have a coordinate in the hemisphere opposite
to their label, all 7 among the modulated channels the paper analyses. P3
LMTG-18 and LMFG-16 are given coordinates about 69 mm apart, yet their signals
correlate at r = -0.70 within trials. Without the 7 channels seven claims on
RMTG have another outcome and an eighth cannot be tested, but leaving out as
many other channels often changes the same outcomes, so this is no evidence that
the labels are wrong, and the files do not settle whether labels or coordinates
are. The other findings on the data are minor. The position, identity and
category of a trial's items are not given, only whether each of three was
reported correctly. Trials removed as artifacts are not listed, and the Utah
cohort has 1415 trials where the paper's degrees of freedom imply 1469. The
sidecar files give RecordingDuration as 6499 in all 14 recordings, while the
EDFs last 501 to 1547 s, type the intracranial channels as EEG and leave
SoftwareFilters as n/a, and in 1.0.1 the trialids tables of all seven Missouri
recordings list more channels than the EDF holds. In the paper's code, the
cluster test does not form the null of Maris and Oostenveld (2007) that the
Methods cite, and on data without an effect it finds a cluster in 52% (LMFG high
gamma) and 60% (RMTG beta) of tests, against 7% and 2% for the cited method;
nine claims that are not or only partly reproduced here are reproduced with it.
The code also takes the phase lag index from the raw difference of unwrapped
phases, whose sign agrees with that of the wrapped one in 58.5% of cells, and
with it both claims of Figure 5a would be reproduced. The toolbox does not test
the duration of bursts that touch the edge of a trial and filters with order 6
where the Methods give order 5, and nine outcomes depend on these two settings.
The Spearman tests of beta against high gamma burst rates treat samples 1 ms
apart as independent: with one rate shifted in time 73 to 84% of Utah channels
still have p < 0.05, and the average r exceeds that reference in RMTG only. The
13% of non-uniform pairs in Figure 5d is found with the code's correction for 66
times 4500 tests (12.9%) and not with 66 (40.2%). In the paper, the Missouri
RMTG correlation is given as -0.008 in the Results and -0.04 on Figure S15c, and
"not patient-specific" is printed with ps < 0.05, which would mean that patients
differ. The questions put to the paper's authors are which reference levels the
mixed models used, whether the raw phase difference was intended and Figure 5a
holds with the wrapped one, what the mutual information estimator is, what the
rule for modulated channels was, which ranking and baseline Figure S11 used,
which burst detection settings gave the published figures, and how the "~5
partitions" of correct trials were formed, where the dataset gives 2.36.

The author's points on the protocol: it says to pin the version the paper cites,
1.0.0, but the task named 1.0.1, which was used with the reason in the header;
the criteria do not say what to do when a permutation has no cluster, and it was
counted as 0; the claims file does not mention that the toolbox skips the
duration check for bursts at a trial's edge, and the Methods were followed with
the toolbox rule as a variant; one window past the border counts as in the
delay, which alone makes `figs4a-rmfg-power` and `fig3a-rmtg-power` partial;
nothing says whether the paper's printed values may be used to choose between
readings, and 16 printed F values were used, some of them of tested claims; the
criterion of `fig4b-rmtg-beta-period` wants the outcome both codings give, and
they differ, so the assumption rule was used at first; it does not say how to
combine seeds with several readings, and a claim was marked seed sensitive when
its outcome under the adopted or either listed reading changed; `measured` is
not defined when no reading matches, and the first reading listed was recorded;
and "add 1 to the seed" does not cover claims that need a separate generator for
each test, for which fixed offsets were used.
E
cat > summaries/omelyusik-2026-01.md <<'E'
The paper's main findings hold up only in part in this data. During the memory delay, beta bursting fell in left prefrontal cortex and rose in right temporal cortex as reported, but the prefrontal high gamma increase was not significant. Burst rates did not differ significantly between correct and incorrect trials, most likely because the paper's code runs a more permissive cluster test than the one its Methods cite. The prefrontal lead over temporal cortex appeared only with the code's raw phase differences, not with the index the paper cites. Coupling of temporal high gamma bursts to prefrontal beta phase rose as reported, but equally when phase and bursts came from different trials, so it does not show coupling within trials.
E
wc -w summaries/omelyusik-2026-01.md docs/pilot-notes/omelyusik-2026-01.md; grep -nE '—|rather|\*\*' docs/pilot-notes/omelyusik-2026-01.md summaries/omelyusik-2026-01.md; git status --short docs summaries
```

```
"pmid": "38443678",
     "pmcid": "PMC10914777"
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "ds006136",
   "name": "OWM-Dataset",
   "url": "https://openneuro.org/datasets/ds006136/versions/1.0.1",
   "doi": "10.18112/openneuro.ds006136.v1.0.1",
   "published_version": "1.0.1",
   "git_commit": "6d13888cd8faf4872578423d6d03e5724ea4cb79",
   "versions": 2,
   "latest": true,
   "published": "2026-01-29",
   "license": "CC0",
   "bids_version": "1.10.0",
   "modalities": [
    "ieeg"
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
def w(o):
    if isinstance(o,dict):
        if o.get('id')=='ds006136': print('catalystneuro:',o.get('catalystneuro','absent'))
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(json.load(open('targets/openneuro.json')))
p='docs/pilot-notes/omelyusik-2026-01.md'; s=open(p).read()
a="the labels are wrong, and the files do not settle whether labels or coordinates\nare. The other"
assert a in s
s=s.replace(a,"the labels are wrong, and the files do not settle which of the two is wrong. The\nother"); open(p,'w').write(s)
p='summaries/omelyusik-2026-01.md'; s=open(p).read()
for a,b in [("Burst rates did not differ significantly between correct and incorrect trials, most likely","The reported differences in burst rate over time between correct and incorrect trials were not significant, most likely"),
 ("The prefrontal lead over temporal cortex appeared only with the code's raw phase differences, not with the index the paper cites.","The prefrontal lead over temporal cortex appeared only with the code's version of the phase lag index, not the cited one."),
 ("rose as reported, but equally when phase and bursts came from different trials, so it does not show coupling within trials.","rose as reported, but equally with phase and bursts from different trials."),
 ("The paper's main findings hold up only in part in this data.","The main findings hold up only in part in this data.")]:
    assert a in s; s=s.replace(a,b)
open(p,'w').write(s); print(len(s.split()))
E
cat docs/pilot-notes/omelyusik-2026-01.md summaries/omelyusik-2026-01.md
```

```
catalystneuro: []
116
# omelyusik-2026, Omelyusik et al. 2026

Twenty-five claims reproduced on the dataset, 16 partially and 11 not
reproduced, and four blocked for missing data. Six outcomes rest on an
assumption: the two on the phase lag index, that the phase difference is
wrapped as in the definition the paper cites; `figs7a-rmfg-lmtg-raw-rate` and
`figs12-mutual-information`, on the reference levels of the mixed models, the
second also on two estimators that stand in for the paper's undescribed one;
`figs8b-parallel-dynamics`, on the measure of likeness; and
`figs11-top-pbc-performance`, on the ranking and the baseline. Four are marked
seed sensitive. The first verification round agreed with 52 of the 56 outcomes;
the author changed `fig4b-rmtg-beta-period` from reproduced to partially
reproduced, as its criterion asks for the outcome both codings give, and kept
the other three. The second round agreed with 54 and would have rated
`figs9-pbc-bottom-up-performance` reproduced but fragile and
`figs10-pbc-other-rois` partially reproduced; the author kept both, as the
protocol takes the outcome under the claim's own seed, and recorded the
disagreement. Nothing was proposed after it, so there was no third round. It
[... 102 more lines not kept]
```

**Agent**

`docs/pilot-notes/omelyusik-2026-01.md` and `summaries/omelyusik-2026-01.md` (116 words) are written; I changed no other file and committed nothing. This dataset has no entry in `targets/dandisets.json`. Its entry is in `targets/openneuro.json`, where the `catalystneuro` field is empty, so the notes have no conversion sentence.

# omelyusik-2026, Omelyusik et al. 2026

Twenty-five claims reproduced on the dataset, 16 partially and 11 not reproduced, and four blocked for missing data. Six outcomes rest on an assumption: the two on the phase lag index, that the phase difference is wrapped as in the definition the paper cites; `figs7a-rmfg-lmtg-raw-rate` and `figs12-mutual-information`, on the reference levels of the mixed models, the second also on two estimators that stand in for the paper's undescribed one; `figs8b-parallel-dynamics`, on the measure of likeness; and `figs11-top-pbc-performance`, on the ranking and the baseline. Four are marked seed sensitive. The first verification round agreed with 52 of the 56 outcomes; the author changed `fig4b-rmtg-beta-period` from reproduced to partially reproduced, as its criterion asks for the outcome both codings give, and kept the other three. The second round agreed with 54 and would have rated `figs9-pbc-bottom-up-performance` reproduced but fragile and `figs10-pbc-other-rois` partially reproduced; the author kept both, as the protocol takes the outcome under the claim's own seed, and recorded the disagreement. Nothing was proposed after it, so there was no third round. It pins version 1.0.1, where the paper cites 1.0.0. The paper, Omelyusik, Davis, Nair, Noudoost, Hackett, Smith, Rahimpour, Rolston and Kundu, "Frontotemporal bursting supports human working memory" (NeuroImage 327, 2026, 121718), records intracranially from patients with epilepsy who hold three items in memory, and reports that beta and high gamma bursts in left prefrontal (LMFG) and right temporal (RMTG) cortex change with the task and with performance, that LMFG leads RMTG in the delay, and that RMTG high gamma bursts couple to LMFG beta phase (PBC). The claims were written from the full text, the supplement and the authors' code, without the images of Figures 1 to 5. The three claims on patient MU7 and the one on item position could not be tested, `figs18-pbc-by-patient` only in part, and the performance percentages only on the trials kept after artifact rejection. Behaviour and the delay burst rates reproduce (1.743 high gamma and 0.038 beta bursts/s in LMFG against 1.7 and 0.04). In LMFG beta power falls in encoding and in the delay and the beta burst rate falls in the delay, but the high gamma increases are not significant (power p = 0.053 over all 4096 sign flips). The RMTG beta burst rate rises through the delay, while its rise in encoding falls just short (summed |t| 17.1 against 17.4). None of the three differences in burst rate between correct and incorrect trials in Figure 4a is significant, and with the phase difference wrapped neither region leads. PBC of LMFG phase and RMTG bursts rises from 0.0109 in fixation to 0.0235 in the delay and is higher in correct trials, but it does so as much when phase and bursts come from different trials, so neither result is evidence of coupling within trials, and the rise comes from one of two patients, P6. The claim that PBC in the opposite direction stays at baseline is not reproduced, as it falls over 4600 to 5400 ms. The rule for broadband-modulated channels gives 0.0 and 0.0% of channels under two readings and 90.3 and 94.4% under the third, against 84 and 83%, so the deposited flags, which give 83.9 and 83.3%, were used for every later claim. Round 1 found that outcomes hang on how bursts cut by the edge of a trial are treated, that the paper's code reproduces both phase lag claims, that PBC is confounded with the number of bursts, that the selection behind Figure S11 is circular and that one seed decides borderline clusters; in reply the mismatched-trial control was extended, and exact or finer permutation tests and a split-half selection were added. Round 2 found that 13 records named a variant that was not printed and that nine claims, not seven, depend on the null of the paper's code; the variant was then run, with a control for leaving out channels, and no outcome changed. The author asked a reader no questions. The author's run took about 46 minutes, and the notebook ran in 195 s at first and about 8 minutes at the end. No notebook run failed.

Patient MU7, whom the paper analyses in Figures S17 and S18, is not in the dataset, whose README speaks of 13 subjects where the paper has 14 (major). Snapshot 1.0.0, the one the paper cites, has no trial numbers, and as each channel keeps a different set of trials (152 to 229 in P1), trials cannot be paired across channels, which the coupling analyses need; 1.0.1 adds the trialids tables and leaves the EDF files unchanged (major). The electrode tables do not agree with the channel labels (major): of 143 channels, 34 have no row in electrodes.tsv, all 17 of MU2 among them, MU3 LMTG-124 has -999 for its coordinates, and 7 of the other 108 have a coordinate in the hemisphere opposite to their label, all 7 among the modulated channels the paper analyses. P3 LMTG-18 and LMFG-16 are given coordinates about 69 mm apart, yet their signals correlate at r = -0.70 within trials. Without the 7 channels seven claims on RMTG have another outcome and an eighth cannot be tested, but leaving out as many other channels often changes the same outcomes, so this is no evidence that the labels are wrong, and the files do not settle which of the two is wrong. The other findings on the data are minor. The position, identity and category of a trial's items are not given, only whether each of three was reported correctly. Trials removed as artifacts are not listed, and the Utah cohort has 1415 trials where the paper's degrees of freedom imply 1469. The sidecar files give RecordingDuration as 6499 in all 14 recordings, while the EDFs last 501 to 1547 s, type the intracranial channels as EEG and leave SoftwareFilters as n/a, and in 1.0.1 the trialids tables of all seven Missouri recordings list more channels than the EDF holds. In the paper's code, the cluster test does not form the null of Maris and Oostenveld (2007) that the Methods cite, and on data without an effect it finds a cluster in 52% (LMFG high gamma) and 60% (RMTG beta) of tests, against 7% and 2% for the cited method; nine claims that are not or only partly reproduced here are reproduced with it. The code also takes the phase lag index from the raw difference of unwrapped phases, whose sign agrees with that of the wrapped one in 58.5% of cells, and with it both claims of Figure 5a would be reproduced. The toolbox does not test the duration of bursts that touch the edge of a trial and filters with order 6 where the Methods give order 5, and nine outcomes depend on these two settings. The Spearman tests of beta against high gamma burst rates treat samples 1 ms apart as independent: with one rate shifted in time 73 to 84% of Utah channels still have p < 0.05, and the average r exceeds that reference in RMTG only. The 13% of non-uniform pairs in Figure 5d is found with the code's correction for 66 times 4500 tests (12.9%) and not with 66 (40.2%). In the paper, the Missouri RMTG correlation is given as -0.008 in the Results and -0.04 on Figure S15c, and "not patient-specific" is printed with ps < 0.05, which would mean that patients differ. The questions put to the paper's authors are which reference levels the mixed models used, whether the raw phase difference was intended and Figure 5a holds with the wrapped one, what the mutual information estimator is, what the rule for modulated channels was, which ranking and baseline Figure S11 used, which burst detection settings gave the published figures, and how the "~5 partitions" of correct trials were formed, where the dataset gives 2.36.

The author's points on the protocol: it says to pin the version the paper cites, 1.0.0, but the task named 1.0.1, which was used with the reason in the header; the criteria do not say what to do when a permutation has no cluster, and it was counted as 0; the claims file does not mention that the toolbox skips the duration check for bursts at a trial's edge, and the Methods were followed with the toolbox rule as a variant; one window past the border counts as in the delay, which alone makes `figs4a-rmfg-power` and `fig3a-rmtg-power` partial; nothing says whether the paper's printed values may be used to choose between readings, and 16 printed F values were used, some of them of tested claims; the criterion of `fig4b-rmtg-beta-period` wants the outcome both codings give, and they differ, so the assumption rule was used at first; it does not say how to combine seeds with several readings, and a claim was marked seed sensitive when its outcome under the adopted or either listed reading changed; `measured` is not defined when no reading matches, and the first reading listed was recorded; and "add 1 to the seed" does not cover claims that need a separate generator for each test, for which fixed offsets were used.

Summary:

The main findings hold up only in part in this data. During the memory delay, beta bursting fell in left prefrontal cortex and rose in right temporal cortex as reported, but the prefrontal high gamma increase was not significant. The reported differences in burst rate over time between correct and incorrect trials were not significant, most likely because the paper's code runs a more permissive cluster test than the one its Methods cite. The prefrontal lead over temporal cortex appeared only with the code's version of the phase lag index, not the cited one. Coupling of temporal high gamma bursts to prefrontal beta phase rose as reported, but equally with phase and bursts from different trials.

## End of run

12 turns, 1 minutes, $1.54 at API prices, result: success.
