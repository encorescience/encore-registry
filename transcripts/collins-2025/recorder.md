# collins-2025 · recorder · run 52134590980

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py collins-2025; ls transcripts/collins-2025 summaries | head -80; wc attempts/collins-2025-01.yaml claims/collins-2025.yaml transcripts/collins-2025/*report.md
```

```
<persisted-output>
Output too large (37.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dcf2b494-ac14-4fc4-8448-552e1844fa97/tool-results/b6vzio69s.txt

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
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any('15583892' in str(v) for v in o.values() if not isinstance(v,(dict,list))): print(json.dumps(o,indent=1)); return
        for k,v in o.items():
            if '15583892' in k: print(k,json.dumps(v,indent=1))
            else: w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
cat transcripts/collins-2025/author-report.md
```

```
The attempt on collins-2025 is finished: of 34 claims, 26 are reproduced, 3 partially reproduced, 2 not reproduced and 3 blocked. The entry passes its checks, runs from a clean environment, and the handover package is built. I did not verify my own work, and nothing is committed.

Written files:
- `entries/collins-2025/`
- `attempts/collins-2025-01.yaml`

## 1. Outcomes

| Claim | Outcome |
|---|---|
| fig1c-cfos-in-tph2-and-non-tph2-neurons | reproduced |
| table1-ddrn-cfos-increase | reproduced |
| fig1d-ddrn-cfos-tph2-increase | reproduced |
| table1-vdrn-cfos-increase | partially reproduced: discontinuation (DIS) against saline (SAL) has p = 0.204 |
| fig1e-vdrn-cfos-tph2-increase | reproduced |
| fig1f-mrn-no-increase-over-saline | reproduced |
| fig1f-mrn-dis-above-con | reproduced |
| table1-mrn-cfos-reduced-by-continued-paroxetine | reproduced |
| table1-tph2-number-unchanged | reproduced |
| supptable3-ddrn-non-tph2-cfos | reproduced, on an assumption |
[... 63 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/collins-2025.yaml"
}
```

```
1	# Claims for Collins et al., "Increased c-Fos immunoreactivity in
2	# anxiety-related brain regions following paroxetine discontinuation" (Neuropharmacology 2025,
3	# doi:10.1016/j.neuropharm.2025.110541), on Zenodo record 15583892.
4	#
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
6	# protocol as stated in docs/protocol.md (version pilot-20).
7	#
8	# Text read: the full text in Europe PMC (PMC7618679, open access JATS, flattened), with main text,
9	# Methods, figure legends and Tables 1 and 2, and its supplement
10	# (EMS212194-supplement-Supplementary.docx: Supplementary Tables 1 to 3, Supplementary Figures 1
11	# and 2). Supplementary Figure 2 was looked at as an image. No PDF and no image of the main figures
12	# was supplied, so Figures 1 to 4 are known from their legends and the Results only, and their
13	# significance marks were not seen. Of the dataset, only the archive's title and description were read.
14	#
15	# Code: the paper links none. It names GraphPad Prism v9 (statistics) and the ImageJ Cell Counter
16	# plugin (manual counts).
17	#
18	# Data the paper describes. Male C57BL/6J mice, 7 weeks old on arrival, given paroxetine 10 mg/kg
19	# s.c. or saline once daily for 12 days, then 2 or 5 more days of saline (SAL), continued paroxetine
20	# (CON) or saline in place of paroxetine (discontinuation, DIS). 12 mice per group were tested on the
[... 1148 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/collins-2025-01.yaml"
}
```

```
1	schema_version: 3
2	id: collins-2025-01
3	datasets:
4	- archive: zenodo
5	  id: '15583892'
6	  version: '15583892'
7	  doi: 10.5281/zenodo.15583892
8	  relation: primary
9	paper: doi:10.1016/j.neuropharm.2025.110541
10	date: '2026-12-27'
11	entry: collins-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 955 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dcf2b494-ac14-4fc4-8448-552e1844fa97/tool-results/b6vzio69s.txt"
}
```

```
1	== docs/pilot-notes/adams-2017-01.md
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
[... 567 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B8 -A25 '15583892' targets/dandisets.json | head -80; grep -ln 15583892 targets/*; ls -la transcripts/collins-2025; for f in $(git log --diff-filter=A --name-only --format= -- summaries | head -n 4); do echo "== $f"; cat $f; done; git status --short
```

```
targets/zenodo.json
total 508
drwxr-xr-x   2 runner runner   4096 Dec 27 16:11 .
drwxr-xr-x 612 runner runner  20480 Dec 27 16:11 ..
-rw-r--r--   1 runner runner   5549 Dec 27 16:11 author-report.md
-rw-r--r--   1 runner runner   2610 Dec 27 16:11 author-revise-1-report.md
-rw-r--r--   1 runner runner 102578 Dec 27 16:11 author-revise-1.md
-rw-r--r--   1 runner runner   2265 Dec 27 16:11 author-revise-2-report.md
-rw-r--r--   1 runner runner  42481 Dec 27 16:11 author-revise-2.md
-rw-r--r--   1 runner runner 152223 Dec 27 16:11 author.md
-rw-r--r--   1 runner runner   2403 Dec 27 16:11 claims-check-report.md
-rw-r--r--   1 runner runner  18957 Dec 27 16:11 claims-check.md
-rw-r--r--   1 runner runner   3257 Dec 27 16:11 claims-report.md
-rw-r--r--   1 runner runner  51507 Dec 27 16:11 claims.md
-rw-r--r--   1 runner runner  10236 Dec 27 16:11 verifier-1-report.md
-rw-r--r--   1 runner runner  33395 Dec 27 16:11 verifier-1.md
-rw-r--r--   1 runner runner   7851 Dec 27 16:11 verifier-2-report.md
-rw-r--r--   1 runner runner  31566 Dec 27 16:11 verifier-2.md
== summaries/README.md
# Attempt summaries
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/collins-2025; for f in *-report.md; do [ $f = author-report.md ] || { echo "== $f"; cat $f; }; done
```

```
== author-revise-1-report.md
No outcomes changed in round 1. The verifier agreed with all 34: 26 reproduced, 3 partially reproduced, 2 not reproduced and 3 blocked. Its opening line counts 25 and 4, but its own table gives 26 and 3; I recorded the table and noted the miscount. The entry re-ran from a clean environment with 0 errors, and nothing is committed.

## Corrected
- **`fig2c-vglut3-tph2-decrease`:** the write-up now says the claim is not reproduced under both outlier readings set in advance. It also says that leaving out mouse `d2_3` partly relies on the paper's own printed result. The outcome and its assumption stand, as the verifier found the assumption reasonable.
- **`suppfig2e-epm-increases-vdg`:** I read the figure's dots again, and 13 of 14 mice agree with the record. `Suppl_9` is 91.3 in the record and about 104 in the figure, which would give p = 0.041. The outcome stays not reproduced, because the test uses the deposited values.
- **ROUT (the paper's outlier test):** I checked the code against the original article.
  - The article rules out the percentile rules behind the lowest and highest p-values the verifier quoted for `d2_3`.
  - My code tested one rank too few. I fixed that, and no flag changed.
- **`supptable3-ddrn-non-tph2-cfos`:** the text now says that leaving out both mice is a third reading, not in the claims file, and gives the evidence against it. The outcome is unchanged.
- **ACC column order finding:** I lowered it from critical to major, because the record cannot settle which order is right.

## Added
- **Outputs the verifier asked for:**
  - the workbook's own text
  - the ROUT group values with thresholds
  - the standard error comparison for the PVN and ventrolateral PAG
  - the EPM ventral dentate gyrus values beside the figure's
- **Tukey check:** a table sets all 15 printed Tukey p-values against each way of forming the comparisons. Four match none of them.
- **New minor finding (number 15):** the day 5 sheet's normalised blo
[... 262 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
grep -n -A25 '15583892' targets/zenodo.json | head -40; grep -c 15583892 targets/dandisets.json
cat > docs/pilot-notes/collins-2025-01.md <<'E'
# collins-2025, Collins et al. 2025

Twenty-six claims reproduced on the dataset, three partially, two not
reproduced and three blocked for missing data. Two outcomes rest on an
assumption about which mice the paper left out: `fig2c-vglut3-tph2-decrease`,
that it was SAL mouse d2_3, and `supptable3-ddrn-non-tph2-cfos`, that both the
marked mouse d5_10 and d2_5 were. Both verification rounds agreed with all 34
outcomes (the opening line of the first report miscounted its own table), and
nothing was proposed after the second, so there was no third round. It pins
record 15583892, the only version. The paper, Collins et al., "Increased c-Fos
immunoreactivity in anxiety-related brain regions following paroxetine
discontinuation" (Neuropharmacology 2025, doi:10.1016/j.neuropharm.2025.110541),
counts c-Fos in the raphe nuclei and other anxiety-related regions of 37 male
mice two or five days after 12 days of paroxetine, comparing discontinuation
(DIS) with saline (SAL) and continued paroxetine (CON), and in a separate
drug-naive cohort put on the elevated plus maze (EPM). It reports more c-Fos in
5-HT neurons of the dorsal and ventral DRN, in ventral DRN neurons with both
TPH2 and VGLUT3 on day 2, and in the ventral dentate gyrus on day 2, with no
increase in most other regions. The claims were written from the full text and
the supplement; the paper links no code, and the main figures were not
supplied, so their significance marks remain unchecked. The c-Fos claims could
be tested on the per-mouse values; the two claims on EPM behaviour and the one
that most VGLUT3/TPH2 neurons lie in the ventral DRN could not. The dorsal DRN
increase in c-Fos/TPH2 neurons reproduces with the printed F(2,30) = 23.55 and
is present on day 5 (p = 0.0008 against SAL), and the day 2 increases in the
triple-labelled neurons and in the ventral dentate gyrus reproduce too, the
first under Tukey's test within the day and not over all six cells. In the
ventral DRN the c-Fos count has the printed main effect and means, but DIS is
not significantly above SAL (p = 0.204, printed 0.0382), so that claim is
partial. In the prelimbic cortex CON against DIS is the significant pair
(p = 0.039) and SAL against CON is not (p = 0.153), which makes one claim
partial and one not reproduced. The ventrolateral PAG claim is partial on
CON against DIS at p = 0.0465, and the EPM increase in the ventral dentate
gyrus is not reproduced at p = 0.058 (printed 0.0405); each rests on one cell
of the workbook. The VGLUT3/TPH2 decrease depends wholly on leaving out d2_3:
with all 37 mice p = 0.59, and both outlier readings set before the analysis
give not reproduced. Round 1 asked that this be said, and found that one mouse,
Suppl_9, explains the EPM difference; in reply the author also corrected the
ROUT code to test one more rank, which changed no flag, and put two questions
to a reader in `questions/collins-2025.yaml`. Round 2 found sentences that went
further than the outputs, which were corrected, and in reply each of the 37
mice was left out in turn: without any mouse other than d2_3, F is at most
0.81, against the printed 4.509. The author's session took about 12 minutes and
the notebook ran in 13 seconds. No analysis failed.

In the day 5 sheet the ventral DRN column of c-Fos in VGLUT3-negative TPH2
neurons is sorted by treatment while the animals are not, so 16 of 18 values
stand beside the wrong mouse, 12 of them beside a mouse of another treatment
(critical). Sorted back, all 18 agree with the mouse's other three columns and
the ANOVA gives the paper's F values; DIS against SAL has p = 0.0047 restored
and 0.147 as deposited, and `fig2b-vglut3-negative-increase` was judged on the
restored column. In the day 2 sheet the dorsal DRN c-Fos values appear to be
shuffled between mice within treatments: they are off by more than 30% from the
region's other columns in 10 of 19 mice and by up to 10-fold, which leaves group
means unaffected but not comparisons mouse by mouse (critical). The day 2 ACC
column appears to be sorted by treatment too, as it gives Table 2 only when read
in that order, but nothing else in the record can confirm it, and the claim
reproduces either way (major). The record marks one excluded outlier, DD2_10 of
day 5, while the paper's F values need DD2_5, DD2_3 and DD2_1 of day 2 left out
of some analyses as well (major). Three values are not those behind the printed
statistics (major): Suppl_9 has 91.3 in the ventral dentate gyrus and about 104
in Supplementary Fig. 2e, and changing one PVN cell (44.61 to 21.93) or one
ventrolateral PAG cell (4.94 to 12.65) gives the printed F values; the record
cannot say which version is right. The hippocampal values are described as
c-Fos neurons per mm2 but appear to be mean counts per section, and day 5 vCA3
is on another scale (major). There are no cell counts or values per section, no
VGLUT3 data outside the ventral DRN and no EPM behaviour, which blocks three
claims (major). Two columns in every raphe block carry the same label, the two
day sheets use the same animal names for different mice, and the normalised
block of day 5 leaves the marked outlier out of the dorsal DRN SAL mean for
c-Fos only (all minor). In the paper, the ROUT settings and the way the Tukey
comparisons were formed are not stated, two dorsal DRN rows print 30 residual
degrees of freedom where the F values need 29, the Results describe the
prelimbic cortex differently from the p-value they print, and the EPM test of
the dorsal dentate gyrus prints t(12) = 2.448 where the data and the printed
p = 0.0148 give 2.844. The questions put to the paper's authors are which mice
were left out of each analysis and at what Q, and which comparisons give the
printed Tukey p-values, above all 0.0382 and 0.0017 for ventral DRN c-Fos.

The author's points on the protocol: it does not say whether to test a misfiled
column as deposited or repaired, and the repaired one was used where other
columns prove the order and the deposited one for ACC, with both shown; it does
not say which reading wins when the exclusion the dataset marks and ROUT
disagree on a claim that is not one of absence, and the authors' own mark
decided; for `fig2c-vglut3-tph2-decrease` neither outlier reading in the claims
file gives the printed degrees of freedom, so step 1.6 was used with the Fig. 2
legend and an assumption recorded; the severity table does not cover data under
the wrong subject when group results are unchanged, which was rated critical;
it does not say whether matching the printed statistics may guide a choice of
exclusions, which was done and stated; and it does not name the target list
`targets/zenodo.json`, which the archive notes do.
E
cat > summaries/collins-2025-01.md <<'E'
The paper's main finding, that stopping paroxetine raises c-Fos in serotonin neurons of the dorsal raphe, held up in this data, and in its dorsal part the increase was still present on day five. The day-two increases in serotonin-glutamate neurons and in the ventral dentate gyrus also held up. In the ventral raphe the overall c-Fos count rose against continued paroxetine but not significantly against saline, and no way of forming the comparisons gave the paper's p-values. The reported loss of VGLUT3 from serotonin neurons appears only when one unmarked mouse is left out. Most other regions showed no effect, as reported, but the anxiety-like behaviour could not be tested because the maze data are not deposited.
E
wc -w summaries/collins-2025-01.md; grep -nE '—|rather|\*\*' docs/pilot-notes/collins-2025-01.md summaries/collins-2025-01.md; awk 'length>80' docs/pilot-notes/collins-2025-01.md; git status --short docs summaries
```

```
2364:   "id": "15583892",
2365-   "name": "C-Fos immunoreactivity in anxiety-related brain regions following paroxetine discontinuation",
2366:   "url": "https://zenodo.org/records/15583892",
2367:   "doi": "10.5281/zenodo.15583892",
2368:   "published_version": "15583892",
2369-   "concept_id": "15583891",
2370-   "concept_doi": "10.5281/zenodo.15583891",
2371-   "version_ids": [
2372:    "15583892"
2373-   ],
2374-   "version": null,
2375-   "resource_type": "dataset",
2376-   "access_right": "open",
2377-   "published": "2025-06-03",
2378-   "license": "cc-by-4.0",
2379-   "description": "Data set of c-Fos expression in various brain regions following paroxetine discontinuation and EPM exposure in mice, associated with Collins, Helen M., et al. \"Increased c-Fos immunoreactivity in anxiety-related brain regions following paroxetine discontinuation.\"&nbsp;Neuropharmacology (2025): 110541. Methods are presented in detail here.",
2380-   "asset_count": 1,
2381-   "size_gb": 0.0001,
2382-   "data_standards": [
2383-    "Excel"
[... 18 more lines not kept]
```

**Agent**

I wrote both files and changed nothing else; nothing is committed. The dataset has no entry in `targets/dandisets.json` (it is listed only in `targets/zenodo.json`), so the notes carry no CatalystNeuro conversion sentence.

**`docs/pilot-notes/collins-2025-01.md`**

# collins-2025, Collins et al. 2025

Twenty-six claims reproduced on the dataset, three partially, two not
reproduced and three blocked for missing data. Two outcomes rest on an
assumption about which mice the paper left out: `fig2c-vglut3-tph2-decrease`,
that it was SAL mouse d2_3, and `supptable3-ddrn-non-tph2-cfos`, that both the
marked mouse d5_10 and d2_5 were. Both verification rounds agreed with all 34
outcomes (the opening line of the first report miscounted its own table), and
nothing was proposed after the second, so there was no third round. It pins
record 15583892, the only version. The paper, Collins et al., "Increased c-Fos
immunoreactivity in anxiety-related brain regions following paroxetine
discontinuation" (Neuropharmacology 2025, doi:10.1016/j.neuropharm.2025.110541),
counts c-Fos in the raphe nuclei and other anxiety-related regions of 37 male
mice two or five days after 12 days of paroxetine, comparing discontinuation
(DIS) with saline (SAL) and continued paroxetine (CON), and in a separate
drug-naive cohort put on the elevated plus maze (EPM). It reports more c-Fos in
5-HT neurons of the dorsal and ventral DRN, in ventral DRN neurons with both
TPH2 and VGLUT3 on day 2, and in the ventral dentate gyrus on day 2, with no
increase in most other regions. The claims were written from the full text and
the supplement; the paper links no code, and the main figures were not
supplied, so their significance marks remain unchecked. The c-Fos claims could
be tested on the per-mouse values; the two claims on EPM behaviour and the one
that most VGLUT3/TPH2 neurons lie in the ventral DRN could not. The dorsal DRN
increase in c-Fos/TPH2 neurons reproduces with the printed F(2,30) = 23.55 and
is present on day 5 (p = 0.0008 against SAL), and the day 2 increases in the
triple-labelled neurons and in the ventral dentate gyrus reproduce too, the
first under Tukey's test within the day and not over all six cells. In the
ventral DRN the c-Fos count has the printed main effect and means, but DIS is
not significantly above SAL (p = 0.204, printed 0.0382), so that claim is
partial. In the prelimbic cortex CON against DIS is the significant pair
(p = 0.039) and SAL against CON is not (p = 0.153), which makes one claim
partial and one not reproduced. The ventrolateral PAG claim is partial on
CON against DIS at p = 0.0465, and the EPM increase in the ventral dentate
gyrus is not reproduced at p = 0.058 (printed 0.0405); each rests on one cell
of the workbook. The VGLUT3/TPH2 decrease depends wholly on leaving out d2_3:
with all 37 mice p = 0.59, and both outlier readings set before the analysis
give not reproduced. Round 1 asked that this be said, and found that one mouse,
Suppl_9, explains the EPM difference; in reply the author also corrected the
ROUT code to test one more rank, which changed no flag, and put two questions
to a reader in `questions/collins-2025.yaml`. Round 2 found sentences that went
further than the outputs, which were corrected, and in reply each of the 37
mice was left out in turn: without any mouse other than d2_3, F is at most
0.81, against the printed 4.509. The author's session took about 12 minutes and
the notebook ran in 13 seconds. No analysis failed.

In the day 5 sheet the ventral DRN column of c-Fos in VGLUT3-negative TPH2
neurons is sorted by treatment while the animals are not, so 16 of 18 values
stand beside the wrong mouse, 12 of them beside a mouse of another treatment
(critical). Sorted back, all 18 agree with the mouse's other three columns and
the ANOVA gives the paper's F values; DIS against SAL has p = 0.0047 restored
and 0.147 as deposited, and `fig2b-vglut3-negative-increase` was judged on the
restored column. In the day 2 sheet the dorsal DRN c-Fos values appear to be
shuffled between mice within treatments: they are off by more than 30% from the
region's other columns in 10 of 19 mice and by up to 10-fold, which leaves group
means unaffected but not comparisons mouse by mouse (critical). The day 2 ACC
column appears to be sorted by treatment too, as it gives Table 2 only when read
in that order, but nothing else in the record can confirm it, and the claim
reproduces either way (major). The record marks one excluded outlier, DD2_10 of
day 5, while the paper's F values need DD2_5, DD2_3 and DD2_1 of day 2 left out
of some analyses as well (major). Three values are not those behind the printed
statistics (major): Suppl_9 has 91.3 in the ventral dentate gyrus and about 104
in Supplementary Fig. 2e, and changing one PVN cell (44.61 to 21.93) or one
ventrolateral PAG cell (4.94 to 12.65) gives the printed F values; the record
cannot say which version is right. The hippocampal values are described as
c-Fos neurons per mm2 but appear to be mean counts per section, and day 5 vCA3
is on another scale (major). There are no cell counts or values per section, no
VGLUT3 data outside the ventral DRN and no EPM behaviour, which blocks three
claims (major). Two columns in every raphe block carry the same label, the two
day sheets use the same animal names for different mice, and the normalised
block of day 5 leaves the marked outlier out of the dorsal DRN SAL mean for
c-Fos only (all minor). In the paper, the ROUT settings and the way the Tukey
comparisons were formed are not stated, two dorsal DRN rows print 30 residual
degrees of freedom where the F values need 29, the Results describe the
prelimbic cortex differently from the p-value they print, and the EPM test of
the dorsal dentate gyrus prints t(12) = 2.448 where the data and the printed
p = 0.0148 give 2.844. The questions put to the paper's authors are which mice
were left out of each analysis and at what Q, and which comparisons give the
printed Tukey p-values, above all 0.0382 and 0.0017 for ventral DRN c-Fos.

The author's points on the protocol: it does not say whether to test a misfiled
column as deposited or repaired, and the repaired one was used where other
columns prove the order and the deposited one for ACC, with both shown; it does
not say which reading wins when the exclusion the dataset marks and ROUT
disagree on a claim that is not one of absence, and the authors' own mark
decided; for `fig2c-vglut3-tph2-decrease` neither outlier reading in the claims
file gives the printed degrees of freedom, so step 1.6 was used with the Fig. 2
legend and an assumption recorded; the severity table does not cover data under
the wrong subject when group results are unchanged, which was rated critical;
it does not say whether matching the printed statistics may guide a choice of
exclusions, which was done and stated; and it does not name the target list
`targets/zenodo.json`, which the archive notes do.

**`summaries/collins-2025-01.md`**

The paper's main finding, that stopping paroxetine raises c-Fos in serotonin neurons of the dorsal raphe, held up in this data, and in its dorsal part the increase was still present on day five. The day-two increases in serotonin-glutamate neurons and in the ventral dentate gyrus also held up. In the ventral raphe the overall c-Fos count rose against continued paroxetine but not significantly against saline, and no way of forming the comparisons gave the paper's p-values. The reported loss of VGLUT3 from serotonin neurons appears only when one unmarked mouse is left out. Most other regions showed no effect, as reported, but the anxiety-like behaviour could not be tested because the maze data are not deposited.

## End of run

9 turns, 1 minutes, $0.99 at API prices, result: success.
