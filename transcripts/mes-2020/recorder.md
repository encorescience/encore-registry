# mes-2020 · recorder · run 51903790798

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; python tools/readme_row.py mes-2020; ls -la transcripts/mes-2020 summaries | head -40; wc attempts/mes-2020-01.yaml claims/mes-2020.yaml transcripts/mes-2020/*.md; git status --short
```

```
<persisted-output>
Output too large (39.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a7ac9cb5-9ca9-47a7-a563-d9ec88cd0d66/tool-results/bx3f5dcz4.txt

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
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if '11447811' in json.dumps({k:v for k,v in x.items() if not isinstance(v,(dict,list))}): print(json.dumps(x,indent=1)[:4000])
        for k,v in x.items():
            if '11447811' in k: print(k,json.dumps(v,indent=1)[:4000])
            w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
cat claims/mes-2020.yaml
```

**Agent calls Read**

```json
{
 "file_path": "attempts/mes-2020-01.yaml"
}
```

**Agent calls Bash**

```bash
cat transcripts/mes-2020/author-report.md
```

```
<persisted-output>
Output too large (91.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a7ac9cb5-9ca9-47a7-a563-d9ec88cd0d66/tool-results/bhg1zhdi0.txt

Preview (first 2KB):
# Claims for Mes, Palstra, Henkel, Mayer & Vindas (2020), "Swimming exercise enhances brain
# plasticity in fish", R. Soc. Open Sci., doi:10.1098/rsos.191640; data in FIGSHARE:11447811.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-26, protocol as stated in docs/protocol.md (pilot-20).
#
# Text read: the version of record as served by Europe PMC (PMC7029906, open access JATS,
# flattened), main text with Methods, and electronic supplement 1 (Tables S1 to S6). No PDF or
# figure image was available, so nothing here was read from a figure, only from legends.
# Supplement 2 ("Data file used for statistical analysis") is the dataset itself. The text file
# holds a dump of it after supplement 1; it was not read, and only its two sheet names
# ("Morphometric data", "Gene expression data") were seen, in a listing of headings.
# The paper links no analysis code.
#
# The data the paper used:
# - Juvenile Atlantic salmon, two 800 l tanks of 110 fish each, one per treatment (exercise in a
[... 13 more lines not kept]
```

```
1	schema_version: 3
2	id: mes-2020-01
3	datasets:
4	  - archive: figshare
5	    id: '11447811'
6	    version: '2'
7	    doi: 10.6084/m9.figshare.11447811.v2
8	    relation: primary
9	paper: doi:10.1098/rsos.191640
10	date: 2026-12-26
11	entry: mes-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1369 more lines not kept]
```

```
# Attempt mes-2020-01: report

All 27 claims the deposited workbook can test are reproduced. The other 9 are blocked because the RNA-seq data are not deposited. The entry, record and handover package are written, and `entry.py all` gives 0 errors. The work has not been verified, and nothing is committed.

## 1. Outcomes

† marks an outcome resting on an assumption (`assumed: true`).

| Claim | Outcome | Main result (paper's value) |
|---|---|---|
| initial-mass-no-difference † | reproduced | t(215) = 1.17, p = 0.24 (t(221) = 0.97, p = 0.33) |
| body-mass-time-effect | reproduced | F = 68.6 (68.6) |
| body-mass-no-treatment-main-effect † | reproduced | F = 2.54, p = 0.11 (same); type II gives p = 0.004 |
| body-mass-higher-eight-weeks | reproduced | interaction p = 0.031 (0.03), post hoc p = 0.0021 (0.002) |
| body-mass-no-difference-three-weeks | reproduced | p = 0.99 (0.99) |
| sgr-higher-with-exercise | reproduced, see section 2 | F = 8.16 (8.16), post hoc p = 0.0071 (0.007) |
| sgr-no-difference-three-weeks | reproduced, see section 2 | p = 0.53 (0.53) |
| sgr-time-effect | reproduced, see section 2 | F = 334 (334) |
| sgr-no-interaction | reproduced, see section 2 | p = 0.59 (0.59) |
| syt-dl-control-three-weeks-highest | reproduced | F = 7.70 and 7.81 (7.7, 7.81); post hoc p = 0.004 to 0.025 |
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a7ac9cb5-9ca9-47a7-a563-d9ec88cd0d66/tool-results/bx3f5dcz4.txt; head -c 26000 $F
```

```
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
detection of early Parkinson's Disease using multiple characteristics of
finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
time and latency features from keystrokes that 217 people with and without
PD logged at home with the Tappy app, passes them through LDA and an
[... 339 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a7ac9cb5-9ca9-47a7-a563-d9ec88cd0d66/tool-results/bx3f5dcz4.txt; tail -c +26001 $F
```

**Agent calls Bash**

```bash
head -c 28000 claims/mes-2020.yaml
```

```
ing.

`RSEM.isoform.counts.matrix` names 16 samples in its header but holds 15 values
per row: the gill sample and the first 14 optic lobe samples, with Re_8.1_OL-3
missing, and read as the authors' script reads it (read.csv with row.names = 1)
every sample name shifts by one, so the gill sample is labelled as a control
optic lobe and the filter gives 67,088 transcripts in place of the paper's
69,368. In the workspace's prey shrimp table, the only copy of the
Supplementary Figure 3 data, the CO2 10-20 min column is identical to the
control column (8 values; the legend gives 11 CO2 shrimp). `Squid_Prey_Capture.csv`
holds 11 chronic-OA squid where the paper has 22, and on it the pH effect of
Figure 2G is not significant. In `Carbonate_calibration.csv` the formula printed
beside each hemolymph PCO2 gives 10.0 times the value printed, and the formula's
value is the one consistent with the measured TCO2 and pH under the stated
alphaCO2; if the printed values are wrong, the deposited [HCO3-] is up to 1.08
mmol/l too high. The Data availability statement places the behavioural
tracking, ERG recordings and carbonate chemistry calculations in the deposit,
but there are no 3-D tracks, depth, ERG recordings, seawater chemistry, body
masses or mantle lengths. The zone file holds a ninth acute-OA squid whose
removal gives the paper's sums of squares for all three zones, with nothing
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B12 -A25 11447811 targets/dandisets.json | cut -c1-600; ls transcripts/mes-2020; head -c 2500 docs/pilot-notes/knierim-2000-02.md; for f in $(ls -t summaries/*.md | head -4); do echo "== $f"; cat $f; done
```

**Agent calls Bash**

```bash
cd transcripts/mes-2020; for f in *-report.md; do [ $f = author-report.md ] || { echo "=== $f"; cat $f; }; done | head -c 29000
```

```
# Claims for Mes, Palstra, Henkel, Mayer & Vindas (2020), "Swimming exercise enhances brain
# plasticity in fish", R. Soc. Open Sci., doi:10.1098/rsos.191640; data in FIGSHARE:11447811.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-26, protocol as stated in docs/protocol.md (pilot-20).
#
# Text read: the version of record as served by Europe PMC (PMC7029906, open access JATS,
# flattened), main text with Methods, and electronic supplement 1 (Tables S1 to S6). No PDF or
# figure image was available, so nothing here was read from a figure, only from legends.
# Supplement 2 ("Data file used for statistical analysis") is the dataset itself. The text file
# holds a dump of it after supplement 1; it was not read, and only its two sheet names
# ("Morphometric data", "Gene expression data") were seen, in a listing of headings.
# The paper links no analysis code.
#
# The data the paper used:
# - Juvenile Atlantic salmon, two 800 l tanks of 110 fish each, one per treatment (exercise in a
#   water flow, control below 5 cm/s), eight weeks. At the start 123 +/- 5 mm fork length and
#   20.8 +/- 3.6 g (mean +/- s.d.). One tank per treatment, so tank and treatment are confounded,
#   as the Discussion says.
# - Growth: body mass at the start (t(221), so 223 fish, though two tanks of 110 make 220), and
[... 350 more lines not kept]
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
# 001754 again, on the fixed draft (2026-10-15)

The first repeat attempt, under the rules added for it (docs/agents/author-again.md).
The conversion was redone (`mcnaughton2000-to-nwb` at commit `7346882`) and
the draft re-uploaded on 2026-10-14, and the attempt pins `draft`. Three
claims reproduced, one not reproduced and three blocked, against two, two
[... 41 more lines not kept]
```

```
=== author-revise-1-report.md
I've worked through every point in the round-1 report. No outcome changed: 27 claims are reproduced and 9 are blocked, as the verifier also found. The entry re-ran with 0 errors in about 40 seconds, and the conclusions match the new numbers.

**Corrected**
- **Growth rate (SGR) claims:** three conclusions now open by saying the deposited column is not the paper's SGR, and what the paper's own definition gives:
  - The eight-week difference would be only partially reproduced.
  - The three-week result would be the opposite.
  - There would be no time effect.

  The README carries the same warning above its table, and the paper's equation is now quoted from the published PDF.
- **Start-mass test:** leaving out one of the two duplicate control averages gives the paper's t(221) = 0.971, p = 0.333. The text now says the published test very probably counted summary rows as fish. The earlier suggestion that Welch's test was used is gone.
- **Fragile results:** the conclusions now give the exact p values under each outlier reading. They also say the Abstract's *pcna* wording is stronger than the data show, and that treatment is confounded with tank.
- **Blocked claims:** the notebook now has a section on the companion item, Tables S3 to S6 and the searches for raw reads.
- **Smaller points:** the workbook is checked against a fixed MD5, type II results are printed for the SGR variant, and the start-length spread is noted as differing from the paper's.

**Added**
- **Robustness table:** it shows every ANOVA claim under every reading.
- **Model choice:** AICc is compared with and without sex and the interaction.
- **Residual tests:** seven of the 14 measures depart from normality, although the paper says all data reached it. This is a new finding, added at the end of the list.
- **Figures 1 to 3:** I compared these with the published PDF. Figure 2f prints 30 residual df for *bdnf* in the Vv, so the 32 in the text is a misprint. The plots also kee
[... 289 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -rlE "11447811|mes-2020|rsos.191640" targets docs questions 2>/dev/null; ls targets; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
E
grep -n -i -A12 "statement:.*\|expected" claims/mes-2020.yaml | grep -A4 "statement:" | tail -130 | cut -c1-300; cat summaries/README.md; grep -niE "abstract" claims/mes-2020.yaml | cut -c1-200 | head -30
```

```
targets/figshare.json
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
zenodo.json
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
504-  source: Results, Brain-derived neurotrophic factor, paragraph 1; Figure 2d
505-  quote: There were no effects of time [ F (2,32) = 0.11, p = 0.74; F (2,32) = 1.76, p = 0.19] nor
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
for f in ['dandisets','figshare']:
    d=json.load(open(f'targets/{f}.json'))['targets']
    for x in (d if isinstance(d,list) else d.values()):
        if '11447811' in json.dumps(x): print(f,json.dumps(x,indent=1))
    print(f, sum('catalystneuro' in x for x in (d if isinstance(d,list) else d.values())), len(d))
E
grep -n -iE "peak memory|minutes|timed? out|min\b" transcripts/mes-2020/author-revise-*.md | cut -c1-200 | head -20; ls questions | grep mes; ls -la scripts
```

```
dandisets 425 425
figshare {
 "id": "11447811",
 "name": "Data file used for statistical analysis from Swimming exercise enhances brain plasticity in fish.",
 "url": "https://rs.figshare.com/articles/dataset/Data_file_used_for_statistical_analysis_from_Swimming_exercise_enhances_brain_plasticity_in_fish/11447811",
 "doi": "10.6084/m9.figshare.11447811.v2",
 "published_version": "2",
 "versions": 2,
 "item_type": "dataset",
 "published": "2020-01-07",
 "license": "https://creativecommons.org/licenses/by/4.0/",
 "asset_count": 1,
 "size_gb": 0.0,
 "data_standards": [
  "Excel"
 ],
 "files": [
  {
   "path": "rsos191640_si_002.xlsx",
   "size": 38178,
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/mes-2020-01.md <<'E'
# mes-2020, Mes et al. 2020

Twenty-seven claims reproduced on the dataset and nine blocked, all nine for
missing data; none is partially or not reproduced. Seven outcomes rest on an
assumption: `initial-mass-no-difference`, `bdnf-vv-higher-with-exercise` and
`bdnf-vv-no-time-effect`, that the values as deposited decide where no outlier
reading gives the paper's residual df; `body-mass-no-treatment-main-effect` and
`syt-dl-no-time-effect`, that type III sums of squares decide; and
`pcna-vv-no-effects` and `neurod-vv-no-effects`, on which of two printed
residual df is right. Both verification rounds agreed with all 36 outcomes, and
nothing was proposed after the second, so there was no third round. It pins
version 2, whose file is the same as version 1's. The paper, Mes, Palstra,
Henkel, Mayer and Vindas, "Swimming exercise enhances brain plasticity in fish"
(R. Soc. Open Sci., doi:10.1098/rsos.191640), keeps juvenile Atlantic salmon for
eight weeks in a water flow or in near-still water, one tank per treatment, and
reports faster growth, region-specific changes in the expression of syt, bdnf,
pcna and neurod in the telencephalon (Dl, Dm and Vv) by qPCR, and 1772
differentially expressed genes by RNA-seq. The claims were written from the
version of record and supplement 1, without figures; the paper links no code,
and the outlier statistic, the type of sums of squares and the exact sampling
days are left open. The growth and qPCR claims could be tested, and the RNA-seq,
GO and heat map claims could not. The deposited values return the paper's F
values closely, among them the body mass interaction (F = 4.71, p = 0.031), pcna
in the Dl (F = 5.15, p = 0.032) and syt in the Vv (F = 6.06, p = 0.020). Three
SGR claims reproduce only because the criterion takes SGR as deposited: by the
paper's own definition, with 21 and 56 days, `sgr-time-effect` and
`sgr-no-difference-three-weeks` would be not reproduced and
`sgr-higher-with-exercise` partially reproduced. The bdnf effect in the Vv is
marginal (p = 0.049, and 0.077 to 0.36 when outliers are removed), the neurod
decrease in the Dm and the syt results in the Dl and Vv also weaken under some
outlier readings, and pcna in the Dl is higher at both times only as an overall
effect, since neither time is significant alone (p = 0.171 and 0.626), so the
Abstract's wording is stronger than the data show. Treatment is confounded with
tank throughout. Round 1 found that the SGR conclusions had to say prominently
that the column is not the paper's SGR, and that leaving out one of two duplicate
control averages gives the paper's start-mass test; in reply the conclusions were
rewritten, and a robustness table, model comparisons, residual tests and a
comparison with the published figures were added. Round 2 found sentences that
were incomplete or loose, among them on the residual df and on how the SGR
column is scaled, which were corrected, and read from the PDF's vector graphics
that the 12 panels of Figures 2 and 3 plot exactly as many points as the sheet
has values, 390 in all. The notebook ran in 33 s at first and in about 40 s after
round 1. No entry run failed; one exploratory script crashed on a group left with
a single fish, and some NCBI searches hit a rate limit and were replaced by a
broader one.

The SGR column is not the specific growth rate the paper defines (major): every
row, the 151 eight-week fish included, divides the log mass gain by 100/21, so
the values are the log gain times 0.21 whatever the time elapsed, 0.0441 of the
defined rate for three-week fish and 0.1176 of it for eight-week fish. The time
effect is F = 334.4 as deposited and F = 0.16 by the definition with 21 and 56
days; only the column's formulas show the problem, and the rate can be recomputed
from the masses. The RNA-seq reads, gene counts and RPKM values are not
deposited, here or in any archive found, although the paper says all relevant
data are in the paper or its supplement, which blocks nine claims (major). The
twelve expression columns are named ∆Cp but hold expression relative to s20, so
that read literally every effect would be reversed (major). Seven summary rows
(means, standard deviations and standard errors) sit among the start masses,
labelled like fish; the finding was rated major and lowered to minor in round 2.
The two sheets share no fish identifier, and sample 24 matches no fish; ten of
the 217 start masses match no fish with an end measurement, and the sheet has 109
and 108 fish where the paper states 110 per tank (all minor). In the paper, the
start-mass test, t(221) = 0.97, very probably counts summary rows as fish, as the
217 fish give t(215) = 1.17, p = 0.244, with the same conclusion; the SGR
statistics come from the deposited column; the residual df printed for bdnf, pcna
and neurod in the Vv and two p values do not follow from the deposited values,
with no conclusion at 0.05 changed; and the residuals of seven of the 14 measures
depart from normality, though the Methods say all data reached it, and with log
values the bdnf effect in the Vv (p = 0.052) and the neurod decrease in the Dm
(p = 0.10) are not significant. The type of sums of squares, which the paper does
not state, decides whether exercise has a main effect on body mass (p = 0.113 by
type III, 0.0040 by type II). Five questions are put to the paper's authors:
whether the eight-week SGR was meant to use 56 days, with the exact sampling
days; whether the summary rows were part of the start-mass test; whether type III
was used; how the outlier test was applied and why each expression value is
missing; and how normality was tested and whether values were transformed. No
question went to a reader.

The author's points on the protocol: it does not cover a deposited column that
contradicts the paper's definition when the criterion says to use it as
deposited, and the criterion was kept with the corrected version shown beside it;
it is unclear whether to set `assumed` when every reading agrees, and it was set
wherever the criterion calls the deciding choice an assumption; the SGR error
fits both critical and major, and major was chosen because the formula is visible
in the cells; there is no finding kind for summary rows mixed into data, and
`other` was used; it does not say whether an author may fetch the paper elsewhere
when its text lacks an equation, and the published PDF was used and cited; it does
not say what to do with another deposit by the authors that holds only the
results under test, and figshare 11447808 was left out and reported; and the
example entry `fouke-2025` follows an older format without `severity`, `assumed`
and finding tags, so the schema was followed.
E
cat > summaries/mes-2020-01.md <<'E'
The growth and targeted gene expression findings held up in this data, but the RNA-seq findings could not be tested because no reads or counts are deposited. Exercised salmon were heavier at eight weeks and had higher pcna in the dorsolateral pallium and higher syt and bdnf in the ventral telencephalon, though the bdnf effect is marginal (p = 0.049). The pcna increase holds overall, not at three or eight weeks taken alone. The reported change in growth rate over time matches only the deposited column, which ignores elapsed time, and disappears under the paper's own definition. Each treatment was a single tank, so exercise and tank effects cannot be separated.
E
wc -w summaries/mes-2020-01.md; grep -nE "—|–|rather|\*\*" docs/pilot-notes/mes-2020-01.md summaries/mes-2020-01.md; awk 'length>82' docs/pilot-notes/mes-2020-01.md; git status --short docs summaries
```

```
111 summaries/mes-2020-01.md
?? docs/pilot-notes/mes-2020-01.md
?? summaries/mes-2020-01.md
```

**Agent**

# mes-2020, Mes et al. 2020

Twenty-seven claims reproduced on the dataset and nine blocked, all nine for missing data; none is partially or not reproduced. Seven outcomes rest on an assumption: `initial-mass-no-difference`, `bdnf-vv-higher-with-exercise` and `bdnf-vv-no-time-effect`, that the values as deposited decide where no outlier reading gives the paper's residual df; `body-mass-no-treatment-main-effect` and `syt-dl-no-time-effect`, that type III sums of squares decide; and `pcna-vv-no-effects` and `neurod-vv-no-effects`, on which of two printed residual df is right. Both verification rounds agreed with all 36 outcomes, and nothing was proposed after the second, so there was no third round. It pins version 2, whose file is the same as version 1's. The paper, Mes, Palstra, Henkel, Mayer and Vindas, "Swimming exercise enhances brain plasticity in fish" (R. Soc. Open Sci., doi:10.1098/rsos.191640), keeps juvenile Atlantic salmon for eight weeks in a water flow or in near-still water, one tank per treatment, and reports faster growth, region-specific changes in the expression of syt, bdnf, pcna and neurod in the telencephalon (Dl, Dm and Vv) by qPCR, and 1772 differentially expressed genes by RNA-seq. The claims were written from the version of record and supplement 1, without figures; the paper links no code, and the outlier statistic, the type of sums of squares and the exact sampling days are left open. The growth and qPCR claims could be tested, and the RNA-seq, GO and heat map claims could not. The deposited values return the paper's F values closely, among them the body mass interaction (F = 4.71, p = 0.031), pcna in the Dl (F = 5.15, p = 0.032) and syt in the Vv (F = 6.06, p = 0.020). Three SGR claims reproduce only because the criterion takes SGR as deposited: by the paper's own definition, with 21 and 56 days, `sgr-time-effect` and `sgr-no-difference-three-weeks` would be not reproduced and `sgr-higher-with-exercise` partially reproduced. The bdnf effect in the Vv is marginal (p = 0.049, and 0.077 to 0.36 when outliers are removed), the neurod decrease in the Dm and the syt results in the Dl and Vv also weaken under some outlier readings, and pcna in the Dl is higher at both times only as an overall effect, since neither time is significant alone (p = 0.171 and 0.626), so the Abstract's wording is stronger than the data show. Treatment is confounded with tank throughout. Round 1 found that the SGR conclusions had to say prominently that the column is not the paper's SGR, and that leaving out one of two duplicate control averages gives the paper's start-mass test; in reply the conclusions were rewritten, and a robustness table, model comparisons, residual tests and a comparison with the published figures were added. Round 2 found sentences that were incomplete or loose, among them on the residual df and on how the SGR column is scaled, which were corrected, and read from the PDF's vector graphics that the 12 panels of Figures 2 and 3 plot exactly as many points as the sheet has values, 390 in all. The notebook ran in 33 s at first and in about 40 s after round 1. No entry run failed; one exploratory script crashed on a group left with a single fish, and some NCBI searches hit a rate limit and were replaced by a broader one.

The SGR column is not the specific growth rate the paper defines (major): every row, the 151 eight-week fish included, divides the log mass gain by 100/21, so the values are the log gain times 0.21 whatever the time elapsed, 0.0441 of the defined rate for three-week fish and 0.1176 of it for eight-week fish. The time effect is F = 334.4 as deposited and F = 0.16 by the definition with 21 and 56 days; only the column's formulas show the problem, and the rate can be recomputed from the masses. The RNA-seq reads, gene counts and RPKM values are not deposited, here or in any archive found, although the paper says all relevant data are in the paper or its supplement, which blocks nine claims (major). The twelve expression columns are named ∆Cp but hold expression relative to s20, so that read literally every effect would be reversed (major). Seven summary rows (means, standard deviations and standard errors) sit among the start masses, labelled like fish; the finding was rated major and lowered to minor in round 2. The two sheets share no fish identifier, and sample 24 matches no fish; ten of the 217 start masses match no fish with an end measurement, and the sheet has 109 and 108 fish where the paper states 110 per tank (all minor). In the paper, the start-mass test, t(221) = 0.97, very probably counts summary rows as fish, as the 217 fish give t(215) = 1.17, p = 0.244, with the same conclusion; the SGR statistics come from the deposited column; the residual df printed for bdnf, pcna and neurod in the Vv and two p values do not follow from the deposited values, with no conclusion at 0.05 changed; and the residuals of seven of the 14 measures depart from normality, though the Methods say all data reached it, and with log values the bdnf effect in the Vv (p = 0.052) and the neurod decrease in the Dm (p = 0.10) are not significant. The type of sums of squares, which the paper does not state, decides whether exercise has a main effect on body mass (p = 0.113 by type III, 0.0040 by type II). Five questions are put to the paper's authors: whether the eight-week SGR was meant to use 56 days, with the exact sampling days; whether the summary rows were part of the start-mass test; whether type III was used; how the outlier test was applied and why each expression value is missing; and how normality was tested and whether values were transformed. No question went to a reader.

The author's points on the protocol: it does not cover a deposited column that contradicts the paper's definition when the criterion says to use it as deposited, and the criterion was kept with the corrected version shown beside it; it is unclear whether to set `assumed` when every reading agrees, and it was set wherever the criterion calls the deciding choice an assumption; the SGR error fits both critical and major, and major was chosen because the formula is visible in the cells; there is no finding kind for summary rows mixed into data, and `other` was used; it does not say whether an author may fetch the paper elsewhere when its text lacks an equation, and the published PDF was used and cited; it does not say what to do with another deposit by the authors that holds only the results under test, and figshare 11447808 was left out and reported; and the example entry `fouke-2025` follows an older format without `severity`, `assumed` and finding tags, so the schema was followed.

---

The growth and targeted gene expression findings held up in this data, but the RNA-seq findings could not be tested because no reads or counts are deposited. Exercised salmon were heavier at eight weeks and had higher pcna in the dorsolateral pallium and higher syt and bdnf in the ventral telencephalon, though the bdnf effect is marginal (p = 0.049). The pcna increase holds overall, not at three or eight weeks taken alone. The reported change in growth rate over time matches only the deposited column, which ignores elapsed time, and disappears under the paper's own definition. Each treatment was a single tank, so exercise and tank effects cannot be separated.

---

`targets/dandisets.json` has no entry for this dataset. I read its `catalystneuro` field from `targets/figshare.json`, where it is empty, so the notes have no conversion sentence.

## End of run

13 turns, 1 minutes, $1.06 at API prices, result: success.
