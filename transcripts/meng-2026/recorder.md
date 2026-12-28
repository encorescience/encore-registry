# meng-2026 · recorder · run 52208096706

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; python tools/readme_row.py meng-2026; ls transcripts/meng-2026 summaries | tail -n 40; wc attempts/meng-2026-01.yaml claims/meng-2026.yaml transcripts/meng-2026/*report.md
```

```
<persisted-output>
Output too large (37.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d320d15c-6bf3-43e9-84a6-ed0dd6c39848/tool-results/b2atak79c.txt

Preview (first 2KB):
=== docs/pilot-notes/abramson-2023-01.md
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

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and ('000020' in v or '000008' in v or 'meng-2026' in v) for v in o.values()): print(json.dumps(o,indent=1)[:3000])
        for k,v in o.items():
            if '000020' in k or '000008' in k: print(k,json.dumps(v,indent=1)[:3000])
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
for f in $(ls -t summaries/*.md | head -n 3); do echo "== $f"; cat $f; done
```

```
{
 "dandiset": "000008",
 "name": "Phenotypic variation within and across transcriptomic cell types in mouse motor cortex",
 "published_version": "0.211014.0809",
 "asset_count": 1328,
 "size_gb": 11.92,
 "data_standards": [
  "Neurodata Without Borders (NWB)"
 ],
 "species": [
  "Mus musculus - House mouse"
 ],
 "approaches": [
  "electrophysiological approach"
 ],
 "papers": [
  {
   "doi": "10.1038/s41586-020-2907-3",
   "title": "Phenotypic variation of transcriptomic cell types in mouse motor cortex",
   "relation": "IsDescribedBy",
[... 37 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/meng-2026-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: meng-2026-01
3	datasets:
4	- archive: dandi
5	  id: '000020'
6	  version: 0.210913.1639
7	  doi: 10.48324/dandi.000020/0.210913.1639
8	  relation: reuses
9	- archive: dandi
10	  id: 000008
11	  version: 0.211014.0809
12	  doi: 10.48324/dandi.000008/0.211014.0809
13	  relation: reuses
14	paper: doi:10.1016/j.isci.2026.117712
15	date: '2026-12-27'
16	entry: meng-2026
17	provenance:
18	  kind: agent
19	  accountable:
20	    name: CatalystNeuro
[... 2536 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/meng-2026.yaml",
 "allow_large": true
}
```

```
1	# Claims for Meng, Kang, Lai, Feyerabend, Inoue, Martinez-Trujillo, Rudy & Wang (2026), "Patch-seq
2	# analysis reveals transcriptomic correlates of neuronal firing rate adaptation across subtypes and
3	# species", iScience 29, doi:10.1016/j.isci.2026.117712, tested on DANDI:000020 (mouse visual cortex
4	# Patch-seq) and DANDI:000008 (mouse motor cortex Patch-seq).
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
6	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
7	#
8	# Text read. The version of record, open access JATS from Europe PMC (PMC13676982), with STAR Methods,
9	# and the supplement, Document S1 (Figures S1 to S12) and Tables S1 to S7. Pages of Figures S4, S6,
10	# S7, S9 and S10 were also read as images (S1 by the checking reader). The main figures were not
11	# available as images, so numbers printed only on them are taken from Tables S1 to S7 or from the
12	# annotations in the figure scripts, and each claim says which. The display equations are missing from
13	# the text file (contamination score, regression models, SK term, partial R2, the model's current
14	# balance). The checking reader read them in the JATS XML of the same version (Europe PMC,
15	# PMC13676982), and the criteria follow them.
16	#
17	# Code read. github.com/johnhongyumeng/Patchseq at commit ca91850 (2026-04-08). It holds the Python
18	# scripts for half-width (EphysCode/Allen_V1_general_nowaring.py) and for rheobase, dAdap and onset
19	# bursting (EphysCode/Allen_V1_getrheo_09262025.py, Allen_M1_getrheo_no1stAP_06062025.py), the pie
20	# chart script (PieChartforAbundancy.py), R for quality control, contamination, T-type averages,
[... 2029 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/meng-2026/*report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (41.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d320d15c-6bf3-43e9-84a6-ed0dd6c39848/tool-results/btqi31kxd.txt

Preview (first 2KB):
=== transcripts/meng-2026/author-report.md
The attempt on Meng et al. (2026) is finished through step 6. The clean run of all three notebooks passed, `check` reports 0 errors, and the handover package is in `executed/meng-2026/handover/`. Nothing is committed.

## 1. Outcomes

There are 78 claims: the 76 in the file plus two link claims I added. An asterisk marks an outcome that rests on a stated assumption (17).

| Outcome | Claims |
|---|---|
| Reproduced (52) | **Links:** v1-nemo-link, m1-mini-atlas-link<br>**Figures 1 and S1, Discussion:** fig1a-sst-adapt-more-than-pv, fig1a-sst-wider-spikes-than-pv, fig1a-dadap-stable-above-1p5-rheobase\*, discussion-pv-higher-rheobase, fig1b-hw-dadap-classifier, fig1b-classifier-better-than-markers<br>**Figures 2 and S2 to S4:** fig2c, fig2d, figs2e, fig2e, fig2i-kcnc1\*, fig2i-cacna1b, figs3e, fig2m, figs4c, figs4i, figs4g<br>**Figures 3 and S5 to S7:** fig3a, fig3b-dadap-genes, fig3-hva, fig3b-no-sk, fig3b-cacna1a, figs5b, figs6\*, fig3c, figs7a\*, tables2<br>**Figures 4 and S8, Results:** fig4b, fig4c\*, figs8a, figs8de\*, results-hcn1, results-sk-accessory, fig4e<br>**Motor cortex:** fig5a\*, fig5c, fig5d\*, fig5g\*, fig5f, results-m1-higher-currents, fig5-m1-chandelier, figs9e, figs9f, figs9gh\*, figs10bc<br>**Model:** fig7bcf, fig7d, fig7g, fig7h, figs12 |
| Partially reproduced (10) | figs1a-marker-gene-agreement, figs1b-no-laminar-difference\*, fig2h\*, fig2l, fig2-chandelier-v1\*, figs4-lamp5, fig4a, fig4d\*, figs9b\*, fig5e |
| Not reproduced (7) | fig2ab, fig2b, figs4a-f\*, fig3d, figs7-cacna1h, figs7-sk, figs10a\* |
| Blocked, `data_missing` (6) | figs1c, fig6a, fig6b (two), figs11c, fig6cd |
| Blocked, `other` (2) | fig6e (two) |
| Blocked, `methods_underspecified` (1) | fig2g |

[... 6 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d320d15c-6bf3-43e9-84a6-ed0dd6c39848/tool-results/btqi31kxd.txt"
}
```

```
1	=== transcripts/meng-2026/author-report.md
2	The attempt on Meng et al. (2026) is finished through step 6. The clean run of all three notebooks passed, `check` reports 0 errors, and the handover package is in `executed/meng-2026/handover/`. Nothing is committed.
3	
4	## 1. Outcomes
5	
6	There are 78 claims: the 76 in the file plus two link claims I added. An asterisk marks an outcome that rests on a stated assumption (17).
7	
8	| Outcome | Claims |
9	|---|---|
10	| Reproduced (52) | **Links:** v1-nemo-link, m1-mini-atlas-link<br>**Figures 1 and S1, Discussion:** fig1a-sst-adapt-more-than-pv, fig1a-sst-wider-spikes-than-pv, fig1a-dadap-stable-above-1p5-rheobase\*, discussion-pv-higher-rheobase, fig1b-hw-dadap-classifier, fig1b-classifier-better-than-markers<br>**Figures 2 and S2 to S4:** fig2c, fig2d, figs2e, fig2e, fig2i-kcnc1\*, fig2i-cacna1b, figs3e, fig2m, figs4c, figs4i, figs4g<br>**Figures 3 and S5 to S7:** fig3a, fig3b-dadap-genes, fig3-hva, fig3b-no-sk, fig3b-cacna1a, figs5b, figs6\*, fig3c, figs7a\*, tables2<br>**Figures 4 and S8, Results:** fig4b, fig4c\*, figs8a, figs8de\*, results-hcn1, results-sk-accessory, fig4e<br>**Motor cortex:** fig5a\*, fig5c, fig5d\*, fig5g\*, fig5f, results-m1-higher-currents, fig5-m1-chandelier, figs9e, figs9f, figs9gh\*, figs10bc<br>**Model:** fig7bcf, fig7d, fig7g, fig7h, figs12 |
11	| Partially reproduced (10) | figs1a-marker-gene-agreement, figs1b-no-laminar-difference\*, fig2h\*, fig2l, fig2-chandelier-v1\*, figs4-lamp5, fig4a, fig4d\*, figs9b\*, fig5e |
12	| Not reproduced (7) | fig2ab, fig2b, figs4a-f\*, fig3d, figs7-cacna1h, figs7-sk, figs10a\* |
13	| Blocked, `data_missing` (6) | figs1c, fig6a, fig6b (two), figs11c, fig6cd |
14	| Blocked, `other` (2) | fig6e (two) |
15	| Blocked, `methods_underspecified` (1) | fig2g |
16	
17	The seven that were not reproduced:
18	- **fig2ab:** 28.7% of cells pass quality control, against 35% in the text. The paper's own Table S1 also gives 28%.
19	- **fig2b:** 14 of 3,369 dissociated 
[... 418 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d320d15c-6bf3-43e9-84a6-ed0dd6c39848/tool-results/b2atak79c.txt"
}
```

```
1	=== docs/pilot-notes/abramson-2023-01.md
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
[... 546 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.py <<'E'
import textwrap
P=["""Nine claims reproduced on the datasets, three partially and none not reproduced, and six are blocked for missing data; the claims that also use the transcriptomes of the same cells from NeMO or mini-atlas (`with_inputs`) are counted apart, with 32 reproduced, five partially and seven not reproduced. Of the claims on data elsewhere, nine reproduced, `figs1a-marker-gene-agreement` partially, `fig2b-dissociated-cells-uncontaminated` not, and three are blocked: `fig2g-kv3-manipulation` as `methods_underspecified` and the two on the macaque transcriptome as `other`. The two link claims, which the author added to match the recordings with their transcriptomes, are left out of these counts and reproduced. Nineteen outcomes rest on an assumption, mostly that noisy or drifting sweeps are kept or that motor cortex cells are measured by the paper's script. The first verification round agreed with 76 of the 78 outcomes. It gave `v1-nemo-link` as partially reproduced, which the author kept as reproduced after listing all 13 T-types, and `fig4a-gene-counts` as not reproduced where the record had partially, which the author took. The second round agreed with all 78 and nothing was proposed after it, so there was no third round. It pins versions 0.210913.1639 of 000020 and 0.211014.0809 of 000008. The paper, Meng, Kang, Lai, Feyerabend, Inoue, Martinez-Trujillo, Rudy and Wang, "Patch-seq analysis reveals transcriptomic correlates of neuronal firing rate adaptation across subtypes and species" (iScience 29, doi:10.1016/j.isci.2026.117712), re-analyses Patch-seq cells of mouse visual (V1) and motor cortex (M1) with its own mouse somatosensory and macaque recordings and a Hodgkin-Huxley model, and reports that spike rate adaptation (dAdap) follows spike half-width and the genes of Nav, Kv3 and calcium channels, and not those of SK channels. The mouse V1 and M1 claims and the model could be tested; the mouse S1 and macaque claims could not, as those recordings have no public address and the macaque transcriptome (CNGB CNP0002035) could not be read without credentials. The claims were written from the version of record, its supplement and the paper's code, without images of the main figures. Half-width and dAdap separate PV from SST cells with 96.10% accuracy (paper 95.3%). All 12 genes the paper lists correlate with dAdap across V1 T-types with the same sign, no SK gene does, and Cacna1g gives R2 0.520 against 0.53. In M1 half-width and dAdap correlate with R2 0.366 against 0.38, and there too no SK gene does at the paper's level of 0.01. All five model claims reproduce. `fig2h-hw-dadap-ttype` is partial because R2 is 0.279 where the lower limit is 0.288. SST cells burst at onset more often than PV cells in V1, but in 16.3% of cells against about 10%, and M1 PV cells in 51.4% against 18.7%. `fig4a-gene-counts` gives 274, 217 and 57 genes against 322, 269 and 53, and comes within tolerance with the T-type values and cell numbers of Table S1. `fig2ab-quality-control-yield` gives 28.7% of cells against 35%, where the paper's own Table S1 gives 28%. The model selection drops the SK term, so `fig3d-all-families-contribute` and `figs7-sk-coefficient-negative` fail; the scripts' rules keep it. With VIP and SNCG cells added, dAdap does not correlate with Cacna1c (p = 0.085), and it does with the paper's cell numbers. `figs10a-kv3-not-within-pyramidal` fails on small positive slopes, which do not contradict the paper's point. The over 90% of variance explained reproduces, but for dAdap it is weak evidence, as shuffled expression reaches a median R2 of 0.78. Round 1 found that the VIP and SNCG cells are not the paper's, that the port of the M1 script lacked its limit of 4 times rheobase and that the gene filter of the Methods had not been run, all of which were corrected or stated. Its numbers also differed slightly from the record's, which exposed a sort that left sweeps of equal current in no fixed order; the first recorded is now taken and every V1 number was regenerated. Round 2 found sentences without an output behind them and a LAMP5 gene test that had not been run on the paper's cell numbers; it was run, and `figs4-lamp5-exception` is now marked as resting on an assumption. In the last run one SST cell fewer was called bursting, which changed the genes the four-subtype model keeps but no outcome. The author asked no questions at first, and questions on the claims file were put in `questions/meng-2026.yaml` in both revisions. The first M1 pass in development took 25 minutes and failed on 97 cells without an RNA type, which was fixed. The notebooks ran in 18.7, 17.4 and 0.7 minutes at first, with about 134 GB streamed for V1, and the first two in 52 and 33 minutes at the end.""",
"""One recording of 000020 is deposited as two cells of two mice (critical): sessions 680563483 and 680897463 hold the same 24 sweeps, sample by sample, and NeMO gives the two cells different T-types (Vip Lmo1 Myl1 and Lamp5 Lsp1) and layers. In 000008 three recordings are each deposited as two cells of one mouse, with all 80 sweeps identical (critical): 20190829_sample_2 and 20190829_sample_6, 20181116_sample_2 and 20181116_sample_4, which have two RNA types, and 20190731_sample_5 and 20190731_sample_8. The other fields of the files do not show which cell was recorded, and a search of both dandisets found no other pair. The files of 000020 hold no transcriptomic type and no reference to the cell's transcriptome, and their session_description is the text PLACEHOLDER, so types and counts have to be fetched from NeMO and matched by the session number in the file name (major). The other findings on the data are minor and concern 000008: traces in millivolts and picoamperes are declared as volts and amperes, starting_time is NaN and stimulus_description is NA, and the file of cell 20190211_sample_10 is missing, which leaves 1,328 of the study's 1,329 cells. The paper states 4,284 V1 cells where 000020 has 4,435 files. When the sweeps that ipfx marks as noisy or drifting are dropped, 187 PV and 604 SST cells meet the criteria, against 277 and 1145 in Table S1, and when they are kept 242 and 1193 do. The criteria leave 177 VIP and 56 SNCG cells at the end, against the paper's 38 and 11, and the paper does not say how its cells were chosen. The V1 script departs from the Methods in the first spike of the fit, the upper limit of 4 times rheobase, the sweeps used for half-width, the onset-bursting rate and its correction, and the gene filter. It also leaves sweeps of equal current in no fixed order, which concerns 2285 of 4220 cells (54%). The Methods' rule of a last spike after 0.8 s cannot be met by the 0.6 s step of M1, the repository has no half-width script for M1, and half-widths measured by the Methods agree with Table S5 for 8 of 19 RNA types, against all 19 when only sweeps up to the one with the most spikes are used. The onset-bursting fractions depend on choices the paper leaves open: V1 SST cells give 16.3% by the Methods and 29.8% by the published script, and M1 PV cells fall from 51.4% to 22.9% when sweeps are limited to between 1.5 and 4 times rheobase, as in the M1 script. In the paper, the formula for the adjusted partial R2 is the inverse of the usual adjustment, Hcn1 is said to have a fold change close to one where its log2 fold change is -1.18, and several printed values disagree with each other, among them the genes named in the text and legend of Figure 2I and the onset-bursting counts of Pvalb Vipr2 in two sheets of Table S1. The questions put to the paper's authors are whether the noisy sweeps were kept, which of several sweeps of equal current was used, how M1 cells were measured and from which sweeps their half-widths come, which sweeps and fits gave the onset-bursting fractions, how the VIP and SNCG cells were chosen, how the classifier, the layer comparison and the marker agreement were set up, how the stability of dAdap was judged, whether `class_markers.csv` is the file in AllenInstitute/patchseqtools, and which values and calculation lie behind Figure 2G.""",
"""The author's points on the protocol: the claims file had no link claims, so two were added with criteria written after the matches were seen to work; it does not cover a method detail in the claims file that disagrees with a published table, here the dropping of failed sweeps, which was treated as open and run both ways; some criteria have no rule for a partial outcome, and the general definition was used; no `blocked_by` reason fits public data that cannot be read, and `other` was used for the macaque transcriptome; it gives no value for a term that model selection drops, and 0 was recorded for SK; a short cell can show a duplicate pair but not the search of the whole dataset that found it; it does not say where the summary goes when an entry has several notebooks, and the full table was put in the first; any change of text forces a full rerun, as the hash covers the notebook text; and `lock` needs `entry.yaml` to exist, which the protocol does not say."""]
f=lambda p:textwrap.fill(p,78,break_long_words=False,break_on_hyphens=False)
open('docs/pilot-notes/meng-2026-01.md','w').write('# meng-2026, Meng et al. 2026\n\n'+'\n\n'.join(map(f,P))+'\n')
S="""The paper's main findings on spike rate adaptation hold up in the mouse data, and those in macaques could not be tested. Spike width and adaptation separate PV from SST cells, and adaptation follows sodium, Kv3 and calcium channel genes but not SK channel genes, in visual and motor cortex. That every gene family contributes did not reproduce, as an unstable model selection dropped the SK term, and fewer genes tracked adaptation than reported (274 against 322), because cell-type averages and cell numbers differ from the paper's. Onset bursting was more common than reported, as its fraction depends on choices the paper leaves open. The macaque recordings have no public address, and the macaque transcriptome could not be read."""
open('summaries/meng-2026-01.md','w').write(S+'\n')
print(len(S.split()))
E
python $TMPDIR/n.py; grep -nE '—|\brather\b|\*\*' docs/pilot-notes/meng-2026-01.md summaries/meng-2026-01.md; tail -c 60 summaries/zhu-2023-02.md | xxd | tail -n1; wc docs/pilot-notes/meng-2026-01.md docs/pilot-notes/{abramson-2023,adams-2017,agarwal-2018,aimon-2019,aksenov-2026}-01.md; git status --short; cat docs/pilot-notes/meng-2026-01.md
```

```
119
00000030: 6865 2064 6174 6173 6574 2e0a            he dataset..
  124  1533  9077 docs/pilot-notes/meng-2026-01.md
  101  1312  7429 docs/pilot-notes/abramson-2023-01.md
   93  1134  6600 docs/pilot-notes/adams-2017-01.md
   99  1227  7179 docs/pilot-notes/agarwal-2018-01.md
   99  1230  7293 docs/pilot-notes/aimon-2019-01.md
  117  1422  8284 docs/pilot-notes/aksenov-2026-01.md
  633  7858 45862 total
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
?? docs/pilot-notes/meng-2026-01.md
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
s=open('PLACE'.replace('PLACE','summaries/meng-2026-01.md')).read()
def r(s,a,b):
    assert s.count(a)==1,a
    return s.replace(a,b)
s=r(s,"The paper's main findings on spike rate adaptation hold up in the mouse data, and those in macaques could not be tested.","Most of the paper's main findings on spike rate adaptation hold up in the mouse data; those in macaques could not be tested.")
s=r(s,"separate PV from SST cells, and adaptation follows sodium, Kv3 and calcium channel genes but not SK channel genes, in visual and motor cortex.","separate PV from SST cells in visual cortex, and there and in motor cortex adaptation follows sodium, Kv3 and calcium channel genes but not SK channel genes.")
s=r(s,"Onset bursting was more common than reported, as its fraction depends on choices the paper leaves open.","Onset bursting was more common than reported, likely through choices the paper leaves open.")
s=r(s,"because cell-type averages","as cell-type averages")
s=r(s,"The macaque recordings have no public address, and the macaque transcriptome could not be read.","The macaque recordings are not public and the macaque transcriptome could not be read.")
open('summaries/meng-2026-01.md','w').write(s);print(len(s.split()),s)
import textwrap
p='docs/pilot-notes/meng-2026-01.md'
h,*P=open(p).read().strip().split('\n\n')
P=[' '.join(x.split('\n')) for x in P]
P[0]=r(P[0],"With VIP and SNCG cells added, dAdap does not correlate with Cacna1c (p = 0.085), and it does with the paper's cell numbers.","`figs7-cacna1h-only-lva-gene` fails because the four-subtype model keeps Cacna1g and Cacna1i as well, and `figs4a-f-four-subtypes` because dAdap does not correlate with Cacna1c (p = 0.085) once VIP and SNCG cells are added, which it does with the paper's cell numbers.")
open(p,'w').write(h+'\n\n'+'\n\n'.join(textwrap.fill(x,78,break_long_words=False,break_on_hyphens=False) for x in P)+'\n')
E
cat docs/pilot-notes/meng-2026-01.md | sed -n '50,66p'; git status --short docs summaries; git diff --stat
```

```
119 Most of the paper's main findings on spike rate adaptation hold up in the mouse data; those in macaques could not be tested. Spike width and adaptation separate PV from SST cells in visual cortex, and there and in motor cortex adaptation follows sodium, Kv3 and calcium channel genes but not SK channel genes. That every gene family contributes did not reproduce, as an unstable model selection dropped the SK term, and fewer genes tracked adaptation than reported (274 against 322), as cell-type averages and cell numbers differ from the paper's. Onset bursting was more common than reported, likely through choices the paper leaves open. The macaque recordings are not public and the macaque transcriptome could not be read.

`figs10a-kv3-not-within-pyramidal` fails on small positive slopes, which do
not contradict the paper's point. The over 90% of variance explained
reproduces, but for dAdap it is weak evidence, as shuffled expression reaches
a median R2 of 0.78. Round 1 found that the VIP and SNCG cells are not the
paper's, that the port of the M1 script lacked its limit of 4 times rheobase
and that the gene filter of the Methods had not been run, all of which were
corrected or stated. Its numbers also differed slightly from the record's,
which exposed a sort that left sweeps of equal current in no fixed order; the
first recorded is now taken and every V1 number was regenerated. Round 2 found
sentences without an output behind them and a LAMP5 gene test that had not
been run on the paper's cell numbers; it was run, and `figs4-lamp5-exception`
is now marked as resting on an assumption. In the last run one SST cell fewer
was called bursting, which changed the genes the four-subtype model keeps but
no outcome. The author asked no questions at first, and questions on the
claims file were put in `questions/meng-2026.yaml` in both revisions. The
first M1 pass in development took 25 minutes and failed on 97 cells without an
RNA type, which was fixed. The notebooks ran in 18
[... 2 more lines not kept]
```

**Agent**

# meng-2026, Meng et al. 2026

Nine claims reproduced on the datasets, three partially and none not reproduced, and six are blocked for missing data; the claims that also use the transcriptomes of the same cells from NeMO or mini-atlas (`with_inputs`) are counted apart, with 32 reproduced, five partially and seven not reproduced. Of the claims on data elsewhere, nine reproduced, `figs1a-marker-gene-agreement` partially, `fig2b-dissociated-cells-uncontaminated` not, and three are blocked: `fig2g-kv3-manipulation` as `methods_underspecified` and the two on the macaque transcriptome as `other`. The two link claims, which the author added to match the recordings with their transcriptomes, are left out of these counts and reproduced. Nineteen outcomes rest on an assumption, mostly that noisy or drifting sweeps are kept or that motor cortex cells are measured by the paper's script. The first verification round agreed with 76 of the 78 outcomes. It gave `v1-nemo-link` as partially reproduced, which the author kept as reproduced after listing all 13 T-types, and `fig4a-gene-counts` as not reproduced where the record had partially, which the author took. The second round agreed with all 78 and nothing was proposed after it, so there was no third round. It pins versions 0.210913.1639 of 000020 and 0.211014.0809 of 000008. The paper, Meng, Kang, Lai, Feyerabend, Inoue, Martinez-Trujillo, Rudy and Wang, "Patch-seq analysis reveals transcriptomic correlates of neuronal firing rate adaptation across subtypes and species" (iScience 29, doi:10.1016/j.isci.2026.117712), re-analyses Patch-seq cells of mouse visual (V1) and motor cortex (M1) with its own mouse somatosensory and macaque recordings and a Hodgkin-Huxley model, and reports that spike rate adaptation (dAdap) follows spike half-width and the genes of Nav, Kv3 and calcium channels, and not those of SK channels. The mouse V1 and M1 claims and the model could be tested; the mouse S1 and macaque claims could not, as those recordings have no public address and the macaque transcriptome (CNGB CNP0002035) could not be read without credentials. The claims were written from the version of record, its supplement and the paper's code, without images of the main figures. Half-width and dAdap separate PV from SST cells with 96.10% accuracy (paper 95.3%). All 12 genes the paper lists correlate with dAdap across V1 T-types with the same sign, no SK gene does, and Cacna1g gives R2 0.520 against 0.53. In M1 half-width and dAdap correlate with R2 0.366 against 0.38, and there too no SK gene does at the paper's level of 0.01. All five model claims reproduce. `fig2h-hw-dadap-ttype` is partial because R2 is 0.279 where the lower limit is 0.288. SST cells burst at onset more often than PV cells in V1, but in 16.3% of cells against about 10%, and M1 PV cells in 51.4% against 18.7%. `fig4a-gene-counts` gives 274, 217 and 57 genes against 322, 269 and 53, and comes within tolerance with the T-type values and cell numbers of Table S1. `fig2ab-quality-control-yield` gives 28.7% of cells against 35%, where the paper's own Table S1 gives 28%. The model selection drops the SK term, so `fig3d-all-families-contribute` and `figs7-sk-coefficient-negative` fail; the scripts' rules keep it. `figs7-cacna1h-only-lva-gene` fails because the four-subtype model keeps Cacna1g and Cacna1i as well, and `figs4a-f-four-subtypes` because dAdap does not correlate with Cacna1c (p = 0.085) once VIP and SNCG cells are added, which it does with the paper's cell numbers. `figs10a-kv3-not-within-pyramidal` fails on small positive slopes, which do not contradict the paper's point. The over 90% of variance explained reproduces, but for dAdap it is weak evidence, as shuffled expression reaches a median R2 of 0.78. Round 1 found that the VIP and SNCG cells are not the paper's, that the port of the M1 script lacked its limit of 4 times rheobase and that the gene filter of the Methods had not been run, all of which were corrected or stated. Its numbers also differed slightly from the record's, which exposed a sort that left sweeps of equal current in no fixed order; the first recorded is now taken and every V1 number was regenerated. Round 2 found sentences without an output behind them and a LAMP5 gene test that had not been run on the paper's cell numbers; it was run, and `figs4-lamp5-exception` is now marked as resting on an assumption. In the last run one SST cell fewer was called bursting, which changed the genes the four-subtype model keeps but no outcome. The author asked no questions at first, and questions on the claims file were put in `questions/meng-2026.yaml` in both revisions. The first M1 pass in development took 25 minutes and failed on 97 cells without an RNA type, which was fixed. The notebooks ran in 18.7, 17.4 and 0.7 minutes at first, with about 134 GB streamed for V1, and the first two in 52 and 33 minutes at the end.

One recording of 000020 is deposited as two cells of two mice (critical): sessions 680563483 and 680897463 hold the same 24 sweeps, sample by sample, and NeMO gives the two cells different T-types (Vip Lmo1 Myl1 and Lamp5 Lsp1) and layers. In 000008 three recordings are each deposited as two cells of one mouse, with all 80 sweeps identical (critical): 20190829_sample_2 and 20190829_sample_6, 20181116_sample_2 and 20181116_sample_4, which have two RNA types, and 20190731_sample_5 and 20190731_sample_8. The other fields of the files do not show which cell was recorded, and a search of both dandisets found no other pair. The files of 000020 hold no transcriptomic type and no reference to the cell's transcriptome, and their session_description is the text PLACEHOLDER, so types and counts have to be fetched from NeMO and matched by the session number in the file name (major). The other findings on the data are minor and concern 000008: traces in millivolts and picoamperes are declared as volts and amperes, starting_time is NaN and stimulus_description is NA, and the file of cell 20190211_sample_10 is missing, which leaves 1,328 of the study's 1,329 cells. The paper states 4,284 V1 cells where 000020 has 4,435 files. When the sweeps that ipfx marks as noisy or drifting are dropped, 187 PV and 604 SST cells meet the criteria, against 277 and 1145 in Table S1, and when they are kept 242 and 1193 do. The criteria leave 177 VIP and 56 SNCG cells at the end, against the paper's 38 and 11, and the paper does not say how its cells were chosen. The V1 script departs from the Methods in the first spike of the fit, the upper limit of 4 times rheobase, the sweeps used for half-width, the onset-bursting rate and its correction, and the gene filter. It also leaves sweeps of equal current in no fixed order, which concerns 2285 of 4220 cells (54%). The Methods' rule of a last spike after 0.8 s cannot be met by the 0.6 s step of M1, the repository has no half-width script for M1, and half-widths measured by the Methods agree with Table S5 for 8 of 19 RNA types, against all 19 when only sweeps up to the one with the most spikes are used. The onset-bursting fractions depend on choices the paper leaves open: V1 SST cells give 16.3% by the Methods and 29.8% by the published script, and M1 PV cells fall from 51.4% to 22.9% when sweeps are limited to between 1.5 and 4 times rheobase, as in the M1 script. In the paper, the formula for the adjusted partial R2 is the inverse of the usual adjustment, Hcn1 is said to have a fold change close to one where its log2 fold change is -1.18, and several printed values disagree with each other, among them the genes named in the text and legend of Figure 2I and the onset-bursting counts of Pvalb Vipr2 in two sheets of Table S1. The questions put to the paper's authors are whether the noisy sweeps were kept, which of several sweeps of equal current was used, how M1 cells were measured and from which sweeps their half-widths come, which sweeps and fits gave the onset-bursting fractions, how the VIP and SNCG cells were chosen, how the classifier, the layer comparison and the marker agreement were set up, how the stability of dAdap was judged, whether `class_markers.csv` is the file in AllenInstitute/patchseqtools, and which values and calculation lie behind Figure 2G.

The author's points on the protocol: the claims file had no link claims, so two were added with criteria written after the matches were seen to work; it does not cover a method detail in the claims file that disagrees with a published table, here the dropping of failed sweeps, which was treated as open and run both ways; some criteria have no rule for a partial outcome, and the general definition was used; no `blocked_by` reason fits public data that cannot be read, and `other` was used for the macaque transcriptome; it gives no value for a term that model selection drops, and 0 was recorded for SK; a short cell can show a duplicate pair but not the search of the whole dataset that found it; it does not say where the summary goes when an entry has several notebooks, and the full table was put in the first; any change of text forces a full rerun, as the hash covers the notebook text; and `lock` needs `entry.yaml` to exist, which the protocol does not say.

---

Most of the paper's main findings on spike rate adaptation hold up in the mouse data; those in macaques could not be tested. Spike width and adaptation separate PV from SST cells in visual cortex, and there and in motor cortex adaptation follows sodium, Kv3 and calcium channel genes but not SK channel genes. That every gene family contributes did not reproduce, as an unstable model selection dropped the SK term, and fewer genes tracked adaptation than reported (274 against 322), as cell-type averages and cell numbers differ from the paper's. Onset bursting was more common than reported, likely through choices the paper leaves open. The macaque recordings are not public and the macaque transcriptome could not be read.

## End of run

10 turns, 2 minutes, $1.78 at API prices, result: success.
