# sollai-2017 · recorder · run 46514449231

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py sollai-2017; ls transcripts/sollai-2017/; cat attempts/sollai-2017-01.yaml claims/sollai-2017.yaml
```

```
<persisted-output>
Output too large (81.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ee2272ab-ef06-428d-a541-3b9a73cbffc0/tool-results/bo9bwvobi.txt

Preview (first 2KB):
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/amjad-2025-01.md
docs/pilot-notes/amjad-2025-02.md
docs/pilot-notes/andreassen-2022-01.md
| [PHYSIONET:unicaprop](https://physionet.org/content/unicaprop/1.0.0/) | [Sollai et al. 2017](https://doi.org/10.1038/srep40353) | 2 | 2 | 4 | 20 | [`sollai-2017`](entries/sollai-2017) |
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
[... 42 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ee2272ab-ef06-428d-a541-3b9a73cbffc0/tool-results/bo9bwvobi.txt"
}
```

```
1	docs/pilot-notes/allen-2026-01.md
2	docs/pilot-notes/alonso-2020-01.md
3	docs/pilot-notes/amjad-2025-01.md
4	docs/pilot-notes/amjad-2025-02.md
5	docs/pilot-notes/andreassen-2022-01.md
6	| [PHYSIONET:unicaprop](https://physionet.org/content/unicaprop/1.0.0/) | [Sollai et al. 2017](https://doi.org/10.1038/srep40353) | 2 | 2 | 4 | 20 | [`sollai-2017`](entries/sollai-2017) |
7	author-report.md
8	author-revise-1-report.md
9	author-revise-1.md
10	author-revise-2-report.md
11	author-revise-2.md
12	author.md
13	claims-check-report.md
14	claims-check.md
15	claims-report.md
16	claims.md
17	verifier-1-report.md
18	verifier-1.md
19	verifier-2-report.md
20	verifier-2.md
[... 918 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ee2272ab-ef06-428d-a541-3b9a73cbffc0/tool-results/bo9bwvobi.txt",
 "offset": 939,
 "limit": 580
}
```

```
939	    difference of group means is reported either way, for the rating of (O6a), with (O6b) as
940	    a variant.
941	- id: table1-genotype-by-taster
942	  statement: Taster groups differ in TAS2R38 genotype distribution and haplotype frequency.
943	  source: Results, PROP genotyping and phenotyping, paragraph 1; Table 1
944	  quote: PROP taster groups differed statistically on the basis of their genotype distribution
945	    and haplotype frequency ( χ 2 > 50.00; P < 1.00e-008; Fisher’s test) ( Table 1 )
946	  statistics:
947	  - test: Fisher's method (Genepop 4.0)
948	    statistic: chi2 > 50.00
949	    p: 1.0e-8
950	    p_relation: "<"
951	    n: 43 subjects
952	  criterion: Fisher's method in Genepop 4.0 (Methods, Statistical analyses), read as in (O7),
953	    on genotype distribution and on haplotype frequency across the three taster groups.
954	    Reproduced when, under one reading, both tests give P <= 0.05.
955	- id: table1-frequencies
956	  statement: Super-tasters are 40% PAV/PAV and 60% PAV/AVI with 70% PAV haplotypes; medium
957	    tasters are 93.33% PAV/AVI; non-tasters are 84.62% AVI/AVI with 92.31% AVI haplotypes.
958	  source: Results, PROP genotyping and phenotyping, paragraph 1; Table 1
[... 554 more lines not kept]
```

**Agent**

Now the example notes, the reports and the dandisets entry.

**Agent calls Bash**

```bash
cd  for f in allen-2026-01 alonso-2020-01 amjad-2025-01 amjad-2025-02 andreassen-2022-01 knierim-2000-02; do echo "=== $f"; cat docs/pilot-notes/$f.md; done; python -c "
import json;d=json.load(open('targets/dandisets.json'))
items=d if isinstance(d,list) else d.get('dandisets',d)
for x in (items if isinstance(items,list) else items.values()):
  s=json.dumps(x)
  if 'unicaprop' in s: print(s)
"; ls summaries | head; cat summaries/$(ls summaries | head -1)
```

```
<persisted-output>
Output too large (31.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ee2272ab-ef06-428d-a541-3b9a73cbffc0/tool-results/bvnv38ns0.txt

Preview (first 2KB):
=== allen-2026-01
# allen-2026, Allen et al. 2026

Fifteen claims reproduced on the dataset, one partially, one not reproduced
and four blocked, all four for missing data; the ten transcriptomic claims,
whose reads and assembly are in NCBI SRA and TSA (`data: elsewhere`), are
counted apart, with seven reproduced, two partially and one not reproduced.
One outcome, `fig4a-pca`, rests on an assumption. The first verification round
agreed with 28 of the 31 outcomes and gave `fig2g-attack-willingness` as
reproduced where the record had not reproduced, and
`sfig3-prey-velocity-unchanged` and `rnaseq-assembly` as partially reproduced
where it had reproduced; the author took all three. The second round agreed
with all 31, and nothing was proposed after it, so there was no third round. It
pins version 439366, the only public version. The paper, Allen, Yan, Kuan et
al., "Neurometabolic rewiring in squid (Sepioteuthis lessoniana) optic lobes
drives behavioral plasticity and visual integration under environmental
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ee2272ab-ef06-428d-a541-3b9a73cbffc0/tool-results/bvnv38ns0.txt"
}
```

```
1	=== allen-2026-01
2	# allen-2026, Allen et al. 2026
3	
4	Fifteen claims reproduced on the dataset, one partially, one not reproduced
5	and four blocked, all four for missing data; the ten transcriptomic claims,
6	whose reads and assembly are in NCBI SRA and TSA (`data: elsewhere`), are
7	counted apart, with seven reproduced, two partially and one not reproduced.
8	One outcome, `fig4a-pca`, rests on an assumption. The first verification round
9	agreed with 28 of the 31 outcomes and gave `fig2g-attack-willingness` as
10	reproduced where the record had not reproduced, and
11	`sfig3-prey-velocity-unchanged` and `rnaseq-assembly` as partially reproduced
12	where it had reproduced; the author took all three. The second round agreed
13	with all 31, and nothing was proposed after it, so there was no third round. It
14	pins version 439366, the only public version. The paper, Allen, Yan, Kuan et
15	al., "Neurometabolic rewiring in squid (Sepioteuthis lessoniana) optic lobes
16	drives behavioral plasticity and visual integration under environmental
17	acidification" (Communications Biology 9:229), rears bigfin reef squid at pH
18	8.2, with 7 days at pH 7.8 after 90 days (acute-OA) or at pH 7.8 from hatching
19	(chronic-OA), and reports a higher metabolic rate, lower ammonia excretion and
20	higher blood pH, PCO2 and [HCO3-] under chronic-OA, more time in the upper half
[... 443 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -B3 -A12 unicaprop targets/dandisets.json | head -40; cat summaries/allen-2026-01.md summaries/andreassen-2022-01.md; wc -w transcripts/sollai-2017/*-report.md
```

```
The paper's main physiological and behavioural findings on squid reared under ocean acidification hold up in this data: chronic exposure raises metabolic rate and blood PCO2 and bicarbonate and lowers ammonia excretion, acutely exposed squid stay high in the arena and hunt longer, exposed squid attack prey less, and flicker fusion frequency is unchanged. The decline of the ERG response at high flicker frequencies did not reproduce on the deposited group means, partly because they are rounded to FFT bins. The optic lobe gene set results match the authors' saved analysis, which could not be rerun here; chronic samples separate on the second principal component only under one reading. Tracks, ERG recordings and seawater chemistry are not deposited.
Most of the paper's main findings hold up in the per-fish tables: larvae and adults reach a similar thermal limit (CTmax), the brain-wide depolarization follows CTmax, medulla activity rises with warming then falls before it, heart rate falls late in warming, and hypoxia lowers and hyperoxia raises both CTmax and the depolarization temperature. The age comparison and the oxygen effect on CTmax need the paper's outlier removal. Two oxygen results hold in part: hypoxic medulla activity declines more slowly early on than reported, and hyperoxia keeps light responsiveness to 29 °C, not 36 °C. The depolarization's onset, spread and recovery in the first imaging experiment and light response amplitudes could not be tested, as those data are not deposited.
  751 transcripts/sollai-2017/author-report.md
  628 transcripts/sollai-2017/author-revise-1-report.md
  404 transcripts/sollai-2017/author-revise-2-report.md
  356 transcripts/sollai-2017/claims-check-report.md
  586 transcripts/sollai-2017/claims-report.md
 1491 transcripts/sollai-2017/verifier-1-report.md
 1193 transcripts/sollai-2017/verifier-2-report.md
 5409 total
```

**Agent calls Bash**

```bash
cd  grep -n -i -c physionet targets/dandisets.json; grep -n -i "sollai\|unicap" targets/*.json | head; head -c 600 targets/dandisets.json
```

```
0
targets/physionet.json:1504:   "id": "unicaprop",
targets/physionet.json:1506:   "url": "https://physionet.org/content/unicaprop/1.0.0/",
targets/physionet.json:1529:    "url": "https://physionet.org/files/unicaprop/1.0.0/SHA256SUMS.txt",
{
 "schema_version": 1,
 "generated": "2026-11-28T15:31:53+00:00",
 "source": "https://api.dandiarchive.org/api",
 "counts": {
  "public_dandisets": 685,
  "with_a_paper": 304,
  "with_a_published_version": 264,
  "papers": 320,
  "converted_by_catalystneuro": 51
 },
 "targets": [
  {
   "dandiset": "000003",
   "name": "Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells",
   "published_version": "0.261122.2143",
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1495,1545p targets/physionet.json; cat transcripts/sollai-2017/author-report.md
```

```
"title": "Pattern Analysis of Oxygen Saturation Variability in Healthy Individuals: Entropy of Pulse Oximetry Signals Carries Information about Mean Oxygen Saturation",
     "relation": "given",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "unicaprop",
   "name": "UniCA ElectroTastegram Database (PROP)",
   "url": "https://physionet.org/content/unicaprop/1.0.0/",
   "doi": "10.13026/c2bh3h",
   "published_version": "1.0.0",
   "core_doi": "",
   "versions": [
    "1.0.0"
   ],
   "version_dois": [
    "10.13026/c2bh3h"
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat transcripts/sollai-2017/author-revise-1-report.md transcripts/sollai-2017/author-revise-2-report.md; tail -n 30 transcripts/sollai-2017/verifier-2-report.md
```

```
I've worked through the round 1 report. The entry re-runs cleanly with `python tools/entry.py all entries/sollai-2017`: 0 errors, about 2 minutes. Nothing is committed.

**Outcome changes** (both are points where the verifier disagreed, and I agreed with it):
- **subject-groups**: changed from partially reproduced to blocked (data missing). The project page says the 39 subjects are an evenly split subset, so the header counts can't test the paper's 13/15/15.
- **rate-2p5s-twice**: changed from blocked to partially reproduced. A new notebook section computes the super-taster to non-taster rate ratio at 2.5 s under all 15 readings. It is 1.98 to 2.09 every time, inside 2.0 ± 0.2. When the two records labelled `T` (d8, d9) are assigned to groups, 41 of 45 rows are inside. The genotype half can't be tested because the dataset has no genotypes.

The other 26 outcomes are unchanged, and the verifier agreed with all of them. The numbers now give 8 claims tested and 20 blocked.

**Corrections, and the outputs the verifier asked for:**
- **Onset timing (point 3):** the text now says the deflection starts before 6 s in 38 of 39 records, so the fixed 6 s reading (O2a) starts after the fall has begun and is the biased one. The notebook prints the count, and the record's finding 2 says it.
- **Rate bug (point 4):** the "change since the previous time point" rate at 2.5 s now starts from the amplitude at time zero instead of from zero. For one reading this drops the fig6b F from 6.15 to 3.97. The overall F range stays 3.93 to 6.22, still below the paper's 7.48.
- **Newman-Keuls step-down rule (point 5):** now applied in the one-way post hoc tests, which changes no fig5a result. In the time-course tests it is applied when one group's or one time's means are ranked. It can't be applied when all 12 cells are ranked together, and the notes say why. The fig6b post hoc pattern now holds in 18 of 30 rows, up from 16.
- **Levene docstring (point 6):** corrected to mean-centred.
- **The t
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > summaries/sollai-2017-01.md <<'EOF'
Of the paper's ElectroTastegram findings by PROP taster status, some hold up in these 39 recordings and some do not, and its genetic findings could not be tested. PROP evoked a negative potential in every subject, and its amplitude rose from non-tasters to medium tasters to super-tasters when time zero is set at the response onset, which the files do not mark. The maximum depolarization rate did not differ significantly between taster groups (F = 2.21 against 7.63), with or without the paper's curve fit. The groups' amplitude time courses were not parallel, and the rate time course depended on taster status with a weaker effect. The links to TAS2R38 genotype, papilla density and bitterness ratings are untested, as the dataset holds none of these.
EOF
wc -w summaries/sollai-2017-01.md
```

```
125 summaries/sollai-2017-01.md
```

**Agent calls Bash**

```bash
cd  cat > summaries/sollai-2017-01.md <<'EOF'
The paper's ElectroTastegram findings by PROP taster status hold up in part in these 39 recordings, and its genetic findings could not be tested. PROP evoked a negative potential in every subject, and its amplitude rose from non-tasters to medium tasters to super-tasters when time zero is set at the response onset, which the files do not mark. The maximum depolarization rate did not differ significantly between taster groups (F = 2.21 against 7.63), with or without the paper's curve fit. The groups' amplitude time courses were not parallel, and the rate time course depended on taster status more weakly than reported. Genotype, papilla density and bitterness ratings are not in the dataset.
EOF
wc -w summaries/sollai-2017-01.md
```

```
113 summaries/sollai-2017-01.md
```

**Agent calls Bash**

```bash
cd  cat > summaries/sollai-2017-01.md <<'EOF'
The paper's ElectroTastegram findings by PROP taster status hold up in part in these 39 recordings, and its links to TAS2R38 genotype, papilla density and bitterness could not be tested. PROP evoked a negative potential in every subject, and its amplitude rose from non-tasters to medium tasters to super-tasters when time zero is set at the response onset, which the files do not mark. The maximum depolarization rate did not differ significantly between taster groups (F = 2.21 against 7.63), with or without the paper's curve fit. The groups' amplitude time courses were not parallel, and the rate time course depended on taster status more weakly than reported. Genotypes, papilla densities and bitterness ratings are not in the dataset.
EOF
wc -w summaries/sollai-2017-01.md
```

```
119 summaries/sollai-2017-01.md
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/sollai-2017-01.md",
 "content": "# sollai-2017, Sollai et al. 2017\n\nTwo claims reproduced, two partially, four not reproduced and twenty blocked,\nall twenty for missing data. One outcome, `fig5a-amplitude-by-taster`, rests on\nan assumption: time zero at the detected onset of the deflection, as the time of\nPROP application is not marked in the files. The first verification round\nagreed with 26 of the 28 outcomes and gave `subject-groups` as blocked where the\nrecord had partially reproduced, since the 39 subjects are a subset chosen to\nbalance the classes, and `rate-2p5s-twice` as partially reproduced where the\nrecord had blocked, since the super-taster to non-taster half can be tested; the\nauthor took both. The second round agreed with all 28, and nothing was proposed\nafter it, so there was no third round. It pins version 1.0.0, the only version.\nThe paper, Sollai, Melis, Pani, Cosseddu, Usai, Crnjar, Bonfiglio and Tomassini\nBarbarossa (Sci. Rep. 7, 40353), records ElectroTastegrams (ETG) from the tongue\nof 43 subjects during PROP stimulation and reports that PROP evokes negative\nmonophasic potentials whose amplitude and maximum depolarization rate rise with\ntaster status and TAS2R38 genotype and correlate with fungiform papilla density\nand perceived bitterness. The claims were written from the version of record\nwithout its supplement; the paper links no code and its data are available from\nthe corresponding author on request. The negative monophasic response\nreproduces under every reading, and the amplitude by taster status gives F =\n11.61 against 12.836 +/- 1.284 with non-tasters < medium tasters < super-tasters,\nbut only under reading (O2b) with (O3a) or (O3b); from the nominal 6 s, F is\n11.29. The maximum derivative by taster status is not significant (F = 2.21, P =\n0.13, against 7.63), also with a measure that uses no fit; the amplitude time\ncourses are not parallel, the group by time interaction being significant\n(Greenhouse-Geisser P = 0.008 to 0.011) where the paper reports P = 0.161; and\nthe smallest amplitude is 17.6 mV in a medium taster, against 5.8 mV in a\nnon-taster. No super-taster reaches the 130 mV/s of Figure 3c (largest 107.5),\nalthough super-taster d33 has a peak descent rate of 136.4 mV/s without the fit.\nThe rate time course interaction is significant under all 30 readings, but F is\n3.93 to 6.22 against 7.4814 +/- 0.748, and the super-taster to non-taster rate\nratio at 2.5 s is 1.98 to 2.09 against 2.0. Every genotype, papilla, bitterness\nand control claim is blocked. Round 1 found that the O4b rate at 2.5 s started\nfrom zero, that the Newman-Keuls tests lacked the step-down rule and that the\nfits and the two records labelled T had not been checked; in reply the rate was\nfixed, the step-down rule applied where it can be, per-subject fit parameters\nand a fit-free peak descent rate added, and the T records assigned to groups in\nvariants, none of which changed an outcome. Round 2 found sentences to correct,\non which readings the fig5a outcome rests and on the weak support from the\nfit-free measure. The author asked a reader no questions. The author's run took\nabout 27 minutes (19:45 to 20:12 UTC), and the notebook ran in 123 s at first\nand 150 s at the end; nothing failed.\n\nThe dataset holds one ETG recording and the taster category of 39 subjects, and\nnone of the TAS2R38 genotypes, fungiform papilla densities, bitterness ratings or\ncontrol recordings the paper analysed for its 43 subjects, so 19 of the 28\nclaims, and the genotype half of another, cannot be tested (major); the project\npage describes it as the recordings of a later classifier study. The time of\nPROP application is not marked in the files (major): the project page gives it\nas about 6 s into each record, but the deflection starts between 3.5 and 6.2 s\n(median 5.4 s), before 6 s in 38 of 39 records and more than 1 s before it in 5\n(d34 at 3.5 s), so measures taken at fixed times from application depend on how\ntime zero is set. Records d8 and d9 have the taster category T, which the\nproject page does not define, and the headers give 12 NT, 13 MT and 12 ST where\nthe page says the subjects are equally divided. The headers give 24 females and\n15 males where the page says 23 and 16, the page names a file info.txt that the\nversion does not hold, and records d12 and d23 begin with a ramp of about 34 mV,\na start-up transient of the filter. No record is a copy of another, and all 79\nfiles match their published checksums. Three questions are put to the paper's\nauthors: how time zero and the beginning of depolarization were set, how the\ndepolarization rate at 2.5, 5, 10 and 15 s was calculated, and how the\nNewman-Keuls tests on the group by time cells were set in STATISTICA.\n\nThe author's points on the protocol: some readings in the claims file assume the\npaper's 60 s recording with application at 15 s where the records are 26 s with\nno marker; it does not say how to treat a claim that is half testable but\ndepends on a blocked claim; the fig6b criterion does not cover a significant\ninteraction with F outside tolerance and the post hoc pattern holding; there is\nno rule for count claims when the dataset is a declared subset of the paper's\nsubjects; `measured` has no rule for when no reading matches; the clock check\ncannot be done with one signal and no annotations; and it does not say whether\na cell may carry two `claim:` tags.\n"
}
```

```
File created successfully at: docs/pilot-notes/sollai-2017-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  git status --short; grep -n -i "rather\|—" docs/pilot-notes/sollai-2017-01.md summaries/sollai-2017-01.md
```

```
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
?? docs/pilot-notes/sollai-2017-01.md
?? scripts
?? summaries/sollai-2017-01.md
```

**Agent**

I wrote the two files below and changed nothing else. The `catalystneuro` field for unicaprop is empty, so the dataset paragraph does not open with the CatalystNeuro sentence. This dataset's entry is in `targets/physionet.json`, not `targets/dandisets.json`. The other untracked files at the repo root (`.bashrc`, `scripts` and others) were there before this run, and I left them alone.

`docs/pilot-notes/sollai-2017-01.md`:

# sollai-2017, Sollai et al. 2017

Two claims reproduced, two partially, four not reproduced and twenty blocked, all twenty for missing data. One outcome, `fig5a-amplitude-by-taster`, rests on an assumption: time zero at the detected onset of the deflection, as the time of PROP application is not marked in the files. The first verification round agreed with 26 of the 28 outcomes and gave `subject-groups` as blocked where the record had partially reproduced, since the 39 subjects are a subset chosen to balance the classes, and `rate-2p5s-twice` as partially reproduced where the record had blocked, since the super-taster to non-taster half can be tested; the author took both. The second round agreed with all 28, and nothing was proposed after it, so there was no third round. It pins version 1.0.0, the only version. The paper, Sollai, Melis, Pani, Cosseddu, Usai, Crnjar, Bonfiglio and Tomassini Barbarossa (Sci. Rep. 7, 40353), records ElectroTastegrams (ETG) from the tongue of 43 subjects during PROP stimulation and reports that PROP evokes negative monophasic potentials whose amplitude and maximum depolarization rate rise with taster status and TAS2R38 genotype and correlate with fungiform papilla density and perceived bitterness. The claims were written from the version of record without its supplement; the paper links no code and its data are available from the corresponding author on request. The negative monophasic response reproduces under every reading, and the amplitude by taster status gives F = 11.61 against 12.836 +/- 1.284 with non-tasters < medium tasters < super-tasters, but only under reading (O2b) with (O3a) or (O3b); from the nominal 6 s, F is 11.29. The maximum derivative by taster status is not significant (F = 2.21, P = 0.13, against 7.63), also with a measure that uses no fit; the amplitude time courses are not parallel, the group by time interaction being significant (Greenhouse-Geisser P = 0.008 to 0.011) where the paper reports P = 0.161; and the smallest amplitude is 17.6 mV in a medium taster, against 5.8 mV in a non-taster. No super-taster reaches the 130 mV/s of Figure 3c (largest 107.5), although super-taster d33 has a peak descent rate of 136.4 mV/s without the fit. The rate time course interaction is significant under all 30 readings, but F is 3.93 to 6.22 against 7.4814 +/- 0.748, and the super-taster to non-taster rate ratio at 2.5 s is 1.98 to 2.09 against 2.0. Every genotype, papilla, bitterness and control claim is blocked. Round 1 found that the O4b rate at 2.5 s started from zero, that the Newman-Keuls tests lacked the step-down rule and that the fits and the two records labelled T had not been checked; in reply the rate was fixed, the step-down rule applied where it can be, per-subject fit parameters and a fit-free peak descent rate added, and the T records assigned to groups in variants, none of which changed an outcome. Round 2 found sentences to correct, on which readings the fig5a outcome rests and on the weak support from the fit-free measure. The author asked a reader no questions. The author's run took about 27 minutes (19:45 to 20:12 UTC), and the notebook ran in 123 s at first and 150 s at the end; nothing failed.

The dataset holds one ETG recording and the taster category of 39 subjects, and none of the TAS2R38 genotypes, fungiform papilla densities, bitterness ratings or control recordings the paper analysed for its 43 subjects, so 19 of the 28 claims, and the genotype half of another, cannot be tested (major); the project page describes it as the recordings of a later classifier study. The time of PROP application is not marked in the files (major): the project page gives it as about 6 s into each record, but the deflection starts between 3.5 and 6.2 s (median 5.4 s), before 6 s in 38 of 39 records and more than 1 s before it in 5 (d34 at 3.5 s), so measures taken at fixed times from application depend on how time zero is set. Records d8 and d9 have the taster category T, which the project page does not define, and the headers give 12 NT, 13 MT and 12 ST where the page says the subjects are equally divided. The headers give 24 females and 15 males where the page says 23 and 16, the page names a file info.txt that the version does not hold, and records d12 and d23 begin with a ramp of about 34 mV, a start-up transient of the filter. No record is a copy of another, and all 79 files match their published checksums. Three questions are put to the paper's authors: how time zero and the beginning of depolarization were set, how the depolarization rate at 2.5, 5, 10 and 15 s was calculated, and how the Newman-Keuls tests on the group by time cells were set in STATISTICA.

The author's points on the protocol: some readings in the claims file assume the paper's 60 s recording with application at 15 s where the records are 26 s with no marker; it does not say how to treat a claim that is half testable but depends on a blocked claim; the fig6b criterion does not cover a significant interaction with F outside tolerance and the post hoc pattern holding; there is no rule for count claims when the dataset is a declared subset of the paper's subjects; `measured` has no rule for when no reading matches; the clock check cannot be done with one signal and no annotations; and it does not say whether a cell may carry two `claim:` tags.

`summaries/sollai-2017-01.md`:

The paper's ElectroTastegram findings by PROP taster status hold up in part in these 39 recordings, and its links to TAS2R38 genotype, papilla density and bitterness could not be tested. PROP evoked a negative potential in every subject, and its amplitude rose from non-tasters to medium tasters to super-tasters when time zero is set at the response onset, which the files do not mark. The maximum depolarization rate did not differ significantly between taster groups (F = 2.21 against 7.63), with or without the paper's curve fit. The groups' amplitude time courses were not parallel, and the rate time course depended on taster status more weakly than reported. Genotypes, papilla densities and bitterness ratings are not in the dataset.

## End of run

15 turns, 1 minutes, $0.95 at API prices, result: success.
