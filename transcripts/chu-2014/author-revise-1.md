# chu-2014 · author-revise-1 · run 50993557924

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls . entries/chu-2014 paper questions transcripts/chu-2014; wc docs/protocol.md entries/chu-2014/* paper/*; cat transcripts/chu-2014/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9a837f69-1fd6-4ca9-99c6-2dd805ddbe0f/tool-results/b1d5sl83u.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 430
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
[... 410 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 470
}
```

````
470	     with it. Give every number its null or reference where the conclusion
471	     compares it with chance.
472	   - Report how much was dropped: units, trials, features, and fits that
473	     failed, did not converge or had nothing to fit.
474	   - Quote a bound or an effect size for every variant you show, not only the
475	     main one.
476	   - End with a short conclusion beginning "**Result: ...**". Every sentence
477	     in it must be backed by a number printed above it. Analyses run outside
478	     the notebook, while preparing, may be mentioned as not run here, but
479	     never decide an outcome or supply a number in the record.
480	4. **Summary.** A table of all claims and outcomes, how the analysis differs
481	   from the paper's, and what was found about the dataset.
482	
483	### 4. Lock, check and run
484	
485	```bash
486	python tools/entry.py lock entries/<name>
487	python tools/entry.py all  entries/<name>    # check, then run from a clean environment
488	```
489	
[... 331 more lines not kept]
````

**Agent calls Bash**

```bash
ls attempts | grep chu; ls attempts/chu* claims/*chu* targets/*chu* executed/*chu* questions/README.md summaries/*chu*; cat entries/chu-2014/{README.md,entry.yaml,pvc5.py}
```

```
chu-2014-01.yaml
churchland-2010-01.yaml
churchland-2010-02.yaml
churchland-2010-03.yaml
churchland-2010-04.yaml
churchland-2012-01.yaml
churchland-2012-02.yaml
schuck-2016-01.yaml
ls: cannot access 'targets/*chu*': No such file or directory
attempts/chu-2014-01.yaml
attempts/churchland-2010-01.yaml
attempts/churchland-2010-02.yaml
attempts/churchland-2010-03.yaml
attempts/churchland-2010-04.yaml
attempts/churchland-2012-01.yaml
attempts/churchland-2012-02.yaml
claims/chu-2014.yaml
claims/churchland-2012.yaml
claims/schuck-2016.yaml
questions/README.md
[... 454 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/chu-2014-01.yaml claims/chu-2014.yaml; python3 - <<'E'
import json
nb=json.load(open('executed/chu-2014/reproduce_chu_2014.ipynb'))
out=open('/tmp/claude/nb.txt','w') if __import__('os').path.isdir('/tmp/claude') else open(__import__('os').environ['TMPDIR']+'/nb.txt','w')
for i,c in enumerate(nb['cells']):
    out.write(f"\n=== [{i}] {c['cell_type']} tags={c['metadata'].get('tags')}\n"+''.join(c['source'])+'\n')
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        out.write('--- out\n'+t+'\n')
print(out.name,out.tell())
E
cat executed/chu-2014/result.json | head -c 1500
```

```
968   9936  60709 attempts/chu-2014-01.yaml
  1384  11775  75506 claims/chu-2014.yaml
  2352  21711 136215 total
/tmp/claude-1001/nb.txt 154513
{
 "entry": "chu-2014",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_chu_2014.ipynb",
   "ok": true,
   "seconds": 942,
   "error": null
  }
 ]
}
```

**Agent calls Bash**

```bash
cat attempts/chu-2014-01.yaml
```

```
<persisted-output>
Output too large (59.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9a837f69-1fd6-4ca9-99c6-2dd805ddbe0f/tool-results/b3zfvp0e9.txt

Preview (first 2KB):
schema_version: 3
id: chu-2014-01
datasets:
- archive: crcns
  id: pvc-5
  version: unversioned
  doi: 10.6080/K0J1012K
  relation: primary
paper: doi:10.1016/j.visres.2014.01.008
date: 2026-12-22
entry: chu-2014
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 35 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/chu-2014-01.yaml",
 "offset": 50,
 "limit": 470
}
```

```
50	  blocked_by: data_missing
51	  notes: The recordings with gratings at five temporal frequencies are not deposited. The paper names
52	    no other deposit than crcns.org.
53	- claim: fig1de-od-depth
54	  outcome: reproduced
55	  notebook: reproduce_chu_2014.ipynb
56	  output: claim:fig1de-od-depth
57	  assumed: true
58	  notes: 'With contralateral as the side of the majority, the median OD index over all units is -0.18
59	    (-0.29 to -0.07 over the possible offsets), and the depth with the lowest median is 1.2 mm at every
60	    offset. The sign of the overall median follows from the assumed sign and is not an independent test;
61	    the depth is. With the opposite sign the overall median is +0.18 and the lowest median is at 0.6 mm.
62	    The depth rests on 8 units: in bootstraps over units 1.2 mm has the lowest median in 63% and 1.6 mm
63	    in 24%. The index spans 0.95 to 1.73 at each depth.'
64	  deviations:
65	  - Tested on M1 only. M2 is not in the data set, and the M1 part of the criterion decides.
66	  - The OD index of each unit is recovered from the pairwise OD similarities, which are 1 - |a - b| (2.4.4).
67	    The recovery fits all 2278 pairs exactly and leaves the sign and an offset open.
68	  - 'Assumed: the sign of the OD index, which the files do not give, is the one that makes most units
69	    contralateral (Results 3.4, "the higher number of contralateral OD cells sampled"; 3.1.1). The offset
[... 450 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/chu-2014-01.yaml",
 "offset": 520
}
```

```
520	    on the 2196 the file keeps with Tag = 1. That Tag stands for the paper's exclusions is an assumption,
521	    as it is not documented.
522	  - The four significant pairs with a deposited strength of 0 are left out of the strength models, as
523	    their log does not exist.
524	- claim: strf-sta-beats-energy
525	  outcome: blocked
526	  blocked_by: data_missing
527	  notes: Receptive field energy needs the STAs and STCs. The spikes of the checkerboard block are not
528	    deposited, and the files hold only the STA similarity. The paper names no other deposit than crcns.org.
529	- claim: orientation-sf-alone
530	  outcome: blocked
531	  blocked_by: data_missing
532	  notes: The files hold one similarity over spatial frequency, phase and orientation together. The responses
533	    that would give each alone, or the spikes of that block, are not deposited. The paper names no other
534	    deposit than crcns.org.
535	- claim: table1-single-factor-betas
536	  outcome: not_reproduced
537	  notebook: reproduce_chu_2014.ipynb
538	  output: claim:table1-single-factor-betas
539	  measured:
[... 430 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/chu-2014.yaml",
 "limit": 480
}
```

```
1	# Claims for Chu, Chien & Hung (2014), "Tuning dissimilarity explains short distance decline of
2	# spontaneous spike correlation in macaque V1", Vision Research 96, 113-132,
3	# doi:10.1016/j.visres.2014.01.008, on CRCNS data set pvc-5.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: paper/10.1016-j.visres.2014.01.008.txt, main text, Methods, tables and legends. Its
8	# header calls it the version of record; its pages are the publisher's "article in press" proof
9	# (4 February 2014, 20 pages). The proof's line numbers fall inside the sentences and words broken
10	# at a line end have lost their hyphen, so quotes are cut with "..." at line ends.
11	# Not read: the supplementary material (Figs S1 to S3), which is cited but not supplied. The main
12	# text carries every number used here and the whole Methods; only figs1-temporal-cutoff,
13	# figs2-evoked-vs-spontaneous, od-third-monkey and part of fig8-layer4-od lean on it, and each says
14	# so. The first reader could not render the PDF and saw no figure. The check of 2026-12-22 rendered it
15	# (PyMuPDF) and read Figures 1 to 11; values read off a figure are approximate and are said to be so.
16	# The data description (paper/pvc-5.data-description.txt) was read only to know what the data set
17	# is meant to hold; no claim or criterion comes from it.
18	# Code: the paper links none. It names only the deposit at http://crcns.org/.
19	# p-values printed as powers of ten (10^-5, 10^-10, 10^-18, 10^-30, and 1.4*e-07 in Figure 6I) have
20	# a garbled or unusual form in the text, so the checker reports them; they were confirmed by reading.
[... 460 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/chu-2014.yaml",
 "offset": 480,
 "limit": 480
}
```

```
480	  criterion: The standard method with all five factors (K = 5, Figure 9 legend), cell cross-validation,
481	    one model per monkey, under the readings of O1.
482	- id: cp-goodness-of-fit
483	  statement: The logistic model fits correlation probability about equally well in the two monkeys,
484	    with a non-significant Hosmer-Lemeshow test in each.
485	  source: Results 3.5.1, Correlation probability, paragraph 1
486	  quote: the goodness of fit (GOF) was similar across the two monkeys ... 11.38, p = 0.18 for M1
487	    ... 13.34, p = 0.10 for M2
488	  statistics:
489	  - about: M1
490	    test: Hosmer-Lemeshow test
491	    statistic: chi2 = 11.38
492	    p: 0.18
493	  - about: M2
494	    test: Hosmer-Lemeshow test
495	    statistic: chi2 = 13.34
496	    p: 0.1
497	  criterion: A claim of absence, judged on the Hosmer-Lemeshow test of the five-factor logistic model
498	    per monkey. The number of groups is not stated; the printed chi2 and p agree with 8 degrees of
499	    freedom, that is ten groups. The Figure 9 legend says that goodness of fit was computed "by cross-validating
[... 460 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/chu-2014.yaml",
 "offset": 960
}
```

```
960	    tolerance: 0.05
961	  - quantity: CS M1 b5 (horizontal distance)
962	    value: 0.0
963	    tolerance: 0.005
964	  - quantity: CS M2 b5 (horizontal distance)
965	    value: -0.01
966	    tolerance: 0.005
967	  criterion: The five-factor GLM per monkey, under the readings of O1 and O3. Reproduced when all
968	    values are within tolerance under one reading; partially reproduced when b1 to b4 are positive,
969	    b5 is closer to 0 than in the single-factor model for both measures in both monkeys, and at least
970	    half of the values are within tolerance.
971	- id: cv-distance-single-factor
972	  statement: As a single factor with cross-validation, horizontal distance weakly but significantly
973	    predicts correlation probability (p = 0.02 in M1, 0.04 in M2) and does not predict correlation
974	    strength (p = 0.07 and 0.21).
975	  source: Results 3.5.3, Beta coefficients, paragraph 3; Table 1
976	  quote: With cross-validation, this relationship was weakly ... (p = 0.02 and 0.04 for M1 and M2)
977	    for correlation probability ... but was non-significant for correlation strength (p = 0.07 and
978	    0.21 ... for M1 and M2, single-factor GLM, Table 1)
979	  statistics:
[... 406 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 900,
 "allow_large": true
}
```

```
1	
2	=== [0] markdown tags=None
3	# Tuning similarity, distance and spontaneous spike correlation in macaque V1 (Chu et al. 2014)
4	
5	Paper. Chu, Chien and Hung (2014), "Tuning dissimilarity explains short distance decline of spontaneous spike correlation in macaque V1", Vision Research 96, 113-132, [doi:10.1016/j.visres.2014.01.008](https://doi.org/10.1016/j.visres.2014.01.008).
6	
7	Data set. [CRCNS pvc-5](https://crcns.org/data-sets/vc/pvc-5), doi:10.6080/K0J1012K, version `unversioned`. CRCNS does not version its data sets, so there is one published version to choose. The MD5 sum of the file read is that of `crcns-pvc5.zip` in the data set's `checksums.md5`, printed below. The zip is opened in place over range requests.
8	
9	Claims. `claims/chu-2014.yaml`, written from the publisher's article in press proof (4 February 2014) of the paper. The supplement (Figures S1 to S3) was not available.
10	
11	What can be tested. The paper has two monkeys, M1 and M2, and a third for one control. The data set holds M1 only: pairwise tuning similarities, distances and correlogram measures of 2278 pairs, and the spikes of the spontaneous block. 40 claims are tested in M1 and 14 are blocked.
12	
13	| Claim | Tested |
14	|---|---|
15	| `sample-units-pairs` | yes, in M1 |
16	| `double-detections` | blocked, data missing |
17	| `figs1-temporal-cutoff` | blocked, data missing |
18	| `fig1de-od-depth` | yes, in M1 |
19	| `fig1f-od-similarity-skew` | yes, in M1 |
20	| `fig2g-3g-4h-unimodal-similarities` | yes, in M1 |
[... 880 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 901,
 "limit": 900,
 "allow_large": true
}
```

```
901	    print(f"   at 1.0 and 1.2 mm: number {n[four]} against a mean of {n[~four].mean():.1f} at the other depths; log CS {cs[four]} against {cs[~four].mean():.2f}")
902	--- out
903	set (a) (a) same depth    similar: CP 0.365, log CS -2.717, 16.9 significant pairs per depth bin; others: CP 0.165, log CS -2.775, 15.4
904	set (a) (b) up to 0.2 mm  similar: CP 0.251, log CS -2.736, 18.1 significant pairs per depth bin; others: CP 0.153, log CS -2.786, 13.7
905	   same depth, 0.4 to 1.6 mm: significant [25 18 26 11 13 23  2], CP [0.455 0.4   0.333 0.167 0.464 0.511 0.333], log CS [-2.591 -2.688 -2.698 -2.804 -2.592 -2.858 -3.615]
906	   at 1.0 and 1.2 mm: number [11 13] against a mean of 18.8 at the other depths; log CS [-2.804 -2.592] against -2.89
907	set (b) (a) same depth    similar: CP 0.348, log CS -2.728, 15.0 significant pairs per depth bin; others: CP 0.165, log CS -2.775, 15.4
908	set (b) (b) up to 0.2 mm  similar: CP 0.243, log CS -2.742, 17.1 significant pairs per depth bin; others: CP 0.153, log CS -2.786, 13.7
909	   same depth, 0.4 to 1.6 mm: significant [22 16 25  7 12 21  2], CP [0.431 0.381 0.342 0.113 0.444 0.512 0.333], log CS [-2.618 -2.715 -2.704 -2.839 -2.567 -2.867 -3.615]
910	   at 1.0 and 1.2 mm: number [ 7 12] against a mean of 17.2 at the other depths; log CS [-2.839 -2.567] against -2.90
911	set (c) (a) same depth    similar: CP 0.349, log CS -2.728, 15.0 significant pairs per depth bin; others: CP 0.169, log CS -2.770, 15.2
912	set (c) (b) up to 0.2 mm  similar: CP 0.247, log CS -2.742, 17.1 significant pairs per depth bin; others: CP 0.157, log CS -2.779, 13.5
913	   same depth, 0.4 to 1.6 mm: significant [22 16 25  7 12 21  2], CP [0.431 0.381 0.342 0.115 0.444 0.512 0.333], log CS [-2.618 -2.715 -2.704 -2.839 -2.567 -2.867 -3.615]
914	   at 1.0 and 1.2 mm: number [ 7 12] against a mean of 17.2 at the other depths; log CS [-2.839 -2.567] against -2.90
915	
916	
917	=== [65] markdown tags=None
918	**Result: partially reproduced in M1, res
[... 882 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1801,
 "allow_large": true
}
```

```
1801	set (a) seed +4000 one factor   coefficient, p readings a/b/c: OD CP +0.23 p 0.42/0.74/0.43; OD CS -0.06 p 0.45/0.92/0.42; distance CP -0.90 p 0.12/0.13/0.66; distance CS -0.30 p 0.33/0.36/0.54
1802	set (a) seed +4000 five factors coefficient, p readings a/b: OD CP +0.11 p 0.44/0.85; OD CS -0.16 p 0.47/0.73; distance CP -0.20 p 0.46/0.88; distance CS -0.04 p 0.45/0.94
1803	
1804	--- out
1805	set (b) seed +0 one factor   coefficient, p readings a/b/c: OD CP +0.15 p 0.47/0.78/0.55; OD CS -0.11 p 0.43/0.81/0.75; distance CP -0.96 p 0.091/0.074/0.71; distance CS -0.18 p 0.47/0.59/0.59
1806	set (b) seed +0 five factors coefficient, p readings a/b: OD CP +0.09 p 0.5/0.86; OD CS -0.12 p 0.4/0.81; distance CP -0.26 p 0.43/0.7; distance CS +0.01 p 0.48/0.88
1807	
1808	--- out
1809	set (c) seed +0 one factor   coefficient, p readings a/b/c: OD CP +0.19 p 0.41/0.78/0.42; OD CS -0.08 p 0.5/0.97/0.45; distance CP -0.92 p 0.092/0.1/0.62; distance CS -0.18 p 0.44/0.55/0.55
1810	set (c) seed +0 five factors coefficient, p readings a/b: OD CP +0.07 p 0.5/0.91; OD CS -0.10 p 0.44/0.86; distance CP -0.17 p 0.47/0.9; distance CS +0.03 p 0.47/0.86
1811	without cross-validation, distance, median p over 200 subsamples: CP alone, CP of five, CS alone, CS of five: [0.   0.39 0.15 0.47]
1812	
1813	
1814	=== [133] markdown tags=None
1815	**Result: reproduced in M1.** With 64 pairs per distance, OD and distance are not significant in the cross-validated fits for either measure, alone or in the five-factor model. The smallest p is 0.058, for distance alone and CP.
1816	
1817	=== [134] markdown tags=None
1818	## Vertical and diagonal distance
1819	
1820	Claim `vertical-diagonal-distance`. Vertical distance and diagonal (contact-to-contact) distance are also non-significant factors in both monkeys.
[... 384 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; T=10.1016-j.visres.2014.01.008.txt; grep -n -i "jitter\|log-\|logarithm\|normally dist\|peak height\|Smith\b.*Kohn" $T | head -80; echo ----; grep -n "non-sig\|p > 0.2\|contra.contra\|many significant\|Table 1" $T
```

```
293:can be found at up to 4–7 mm (Engel et al., 1990; Smith & Kohn,
923:50 ms by using the jitter method (Smith & Kohn, 2008). This jitter
939:times via the jitter method and defined the significance threshold
941:(‘95%ile jitter predictor’) as the maximum (per bin) of the 2020
961:relation strength’ as the height of the jitter-corrected correlogram
963:(i.e. CCH minus the 50%ile of the jitter predictor), also in the
1337:For correlation strength (the jitter-subtracted correlogram peak
1339:height of significantly correlated pairs), we used a logarithmic
1341:regression form of the GLM because the peak height distribution
1343:was normally distributed after logarithmic transformation (as ver
1436:The likelihood (L) for logarithmic regression is as follows:
1891:Frazor, & Carandini, 2007; Kenet et al., 2003; Smith & Kohn,
1899:rons, we used jitter analysis to estimate and remove correlations
1901:slower than 50 ms (Smith & Kohn, 2008). We report these jitter
1913:50%ile of the jitter predictor (see Section 2). Correlations slower
1936:correlogram peak heights are also more likely to be non-signifi
1944:Consistent with previously reports, raw CCH peak height declined
1956:Kenet et al., 2003; Smith & Kohn, 2008; Xu et al., 2007).
1986:of M1 produces higher jitter predictors, which elevates the signif
2065:rithmic model for peak height (Y) (see Section 2). In both cases, we
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cat questions/README.md | head -60; cat questions/tingley-2019.yaml | head -40; ls schemas; grep -n "verifications" -A25 attempts/schuck-2016-01.yaml | head -90; grep -n "tag\|verif\|seed_sens\|assumed" tools/entry.py | head -80; date -u; nproc
```

```
cat: questions/README.md: No such file or directory
cat: questions/tingley-2019.yaml: No such file or directory
ls: cannot access 'schemas': No such file or directory
grep: attempts/schuck-2016-01.yaml: No such file or directory
grep: tools/entry.py: No such file or directory
Tue Dec 22 07:01:41 UTC 2026
4
```

**Agent calls Bash**

```bash
ls schemas; python3 - <<'E'
import json,glob
for f in glob.glob('schemas/*'):
    if 'attempt' in f or 'question' in f:
        s=json.load(open(f)) if f.endswith('json') else None
        if s:
            def find(o,p=''):
                if isinstance(o,dict):
                    for k,v in o.items():
                        if k in('verifications','verification','questions'): print(f,p,k,json.dumps(v,indent=1)[:5000])
                        find(v,p+'/'+k)
            find(s)
E
```

```
ls: cannot access 'schemas': No such file or directory
```

**Agent calls Bash**

```bash
cd  T=paper/10.1016-j.visres.2014.01.008.txt; for r in 905,1010 1330,1350 1885,2060 2200,2235 2393,2412 2780,2845 2925,2960 2552,2560 2705,2715 ; do echo "== $r"; sed -n "${r}p" $T | grep -v '^$'; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat questions/README.md | head -60; cat questions/tingley-2019.yaml | head -40; ls schemas; grep -rl "verifications:" attempts | head -5; grep -n "tag\|verif\|seed_sens\|assumed\|def " tools/entry.py | head -120; python3 - <<'E'
import json,glob,re
for f in glob.glob('schemas/*'):
    t=open(f).read()
    i=t.find('"verifications"')
    print(f,len(t),i)
    if i>0: print(t[i:i+5000])
E
```

```
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
settle is a question for the paper's authors, recorded in the claim's notes and as a
`methods_unavailable` finding in the attempt. Files from before protocol `pilot-11` also hold
questions about method details, asked under the earlier rule.
dandiset: "000218"
paper: doi:10.1016/j.neuron.2019.10.012
questions:
- claim: fig7e-ca1-spikes
  asked: 2026-11-18
  question: The criterion counts a neuron when a two-sided t-test of the shuffled MSEs against the
    actual MSE gives p < 0.05, which uses the standard error of the mean of the 100 shuffles. The
    Figure 7E axis gives the actual MSE in standard deviations of the shuffled distribution. Should
    the neuron count when the actual MSE lies more than 1.96 SD of the shuffled MSEs below their mean
[... 254 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 630,735p tools/entry.py; python3 -c "import numpy,scipy,numba,fsspec,sys;print(sys.version)"; which uv; echo $TMPDIR; grep -n "verifications" -A40 attempts/li-2022-01.yaml | head -80; tail -5 executed/README* .gitignore 2>/dev/null; cat transcripts/chu-2014/author-report.md
```

```
return None


def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
    if stamp:
        when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(stamp["finished"]))
        for r in stamp["results"]:
            print(f"pass  {r['notebook']}  ({r['seconds']} s, reused)")
        print(f"reused the executed copies of {when}: nothing the run reads has changed since (hash "
              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
        return 0
    (output_dir / STAMP).unlink(missing_ok=True)   # whatever is there is no longer what a run left
    output_dir.mkdir(parents=True, exist_ok=True)
    venv = (output_dir / ".venv").resolve()
    python = venv / "bin" / "python"
    # A kernel of the entry's own environment, under a name no other kernel on the machine has, so
    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
    kernel = f"registry-{entry_dir.name}"
[... 201 more lines not kept]
```

**Agent calls Bash**

```bash
cd  export UV_CACHE_DIR=$TMPDIR/uvc; mkdir -p $TMPDIR/w; uv venv -q --python 3.13 $TMPDIR/v && uv pip install -q --python $TMPDIR/v/bin/python -r entries/chu-2014/requirements.lock.txt pymupdf 2>&1 | tail -3
# base script from notebook cells
python3 - <<'E'
import json,os
nb=json.load(open('entries/chu-2014/reproduce_chu_2014.ipynb'))
C=[''.join(c['source']) for c in nb['cells']]
def find(s): return next(i for i,c in enumerate(C) if s in c and nb['cells'][i]['cell_type']=='code')
want=['import itertools','i, j = np.triu_indices(68','trains = [spikes','ALL = [0, 1','def shuffled_runs','def singles','def drop_test','def select(']
src=["import sys,time;sys.path.insert(0,'entries/chu-2014');import matplotlib;matplotlib.use('Agg');T0=time.time()"]
for w in want:
    i=find(w); s=C[i]
    if w=='def select(': s=s.split('for s in SETS')[0]
    src.append(s)
open(os.environ['TMPDIR']+'/w/base.py','w').write('\n'.join(src)+"\nprint('base',time.time()-T0)\n")
E
time $TMPDIR/v/bin/python -c "
import os,pickle;exec(open(os.environ['TMPDIR']+'/w/base.py').read())
pickle.dump(JITTER,open(os.environ['TMPDIR']+'/w/jit.pkl','wb'))" 2>&1 | tail -15
$TMPDIR/v/bin/python - <<'E'
import fitz,os
d=fitz.open('paper/10.1016-j.visres.2014.01.008.pdf')
for n,p in enumerate(d):
    t=p.get_text()
    if 'Fig. 1.' in t or 'Fig. 6.' in t or 'Fig. 8.' in t: print(n); p.get_pixmap(dpi=130).save(os.environ['TMPDIR']+f'/w/p{n}.png')
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; python3 - <<'E'
import os,re
W=os.environ['TMPDIR']+'/w/'
s=open(W+'base.py').read()
a=s.index('seed0 = int(rng_for("fig7'); b=s.index('ALL = [0, 1')
s=s[:a]+"import pickle,os\nJITTER=pickle.load(open(os.environ['TMPDIR']+'/w/jit.pkl','rb'))\n"+s[b:]
open(W+'fast.py','w').write(s)
E
cat > $W/a.py <<'E'
import os;exec(open(os.environ['TMPDIR']+'/w/fast.py').read())
print("=====")
# geometry alternatives
h,v=np.rint(pvc5.square(d["H_distance"])/.2).astype(int)[0],np.rint(pvc5.square(d["V_distance"])/.2).astype(int)[0]
for sf in (0,1):
  for rf in (0,1):
    for r0 in (0,1):
      sh=7-h if sf else h; ro=(6-v if rf else v)+r0
      ch=65+8*sh+ro
      print(sf,rf,r0,"no file:",sorted(set(ch.tolist())-set(spikes)),"files w/o unit:",sorted(set(spikes)-set(ch.tolist())), "2-unit channels lacking 2 clusters", sum((ch==c).sum()>sum(k>0 for k in spikes.get(c,{})) for c in set(ch.tolist()) if c in spikes))
# raw recomputed with deposited flags
def corr(a,b): r,p=stats.pearsonr(a,b); return f"r {r:+.3f} p {p:.3g}"
r=JITTER["window, one train"][1]; f=Z[at]
print("deposited flags, recomputed raw:",corr(r[f],H[at][f]),f.sum(),"; diff ch",corr(r[f&diff],H[at][f&diff]),"; tag",corr(r[f&MASK['c'][at]],H[at][f&MASK['c'][at]]))
print("deposited flags & raw same 67 units",corr(raw[at][f],H[at][f]))
for n,(g,r_,c) in JITTER.items(): print(n,"recomputed flags, deposited raw",corr(raw[at][g],H[at][g]))
print("all pairs recomputed raw",corr(r,H[at]))
# tail
q=SETS['a'].s; y=Y[q]
print("hist log10 CS",np.histogram(np.log10(y),np.arange(-6,-1.9,.25)))
print("sorted low",np.sort(y)[:40]*1e3)
for t in (0,1e-4,2e-4,3e-4,5e-4,1e-3):
    k=Z&(Y>t); lx=np.log(Y[k]); print(t,k.sum(),"skew",round(stats.skew(lx),2),"KS normal p",round(stats.kstest((lx-lx.mean())/lx.std(),'norm')[1],4),"log",corr(lx,H[k]),"raw",corr(Y[k],H[k]))
E
$TMPDIR/v/bin/python $W/a.py | sed -n '/=====/,$p'; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/p2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/p11.png"
}
```

```
=====
0 0 0 no file: [65, 71, 75, 81, 89, 97, 105, 113, 121] files w/o unit: [70, 72, 80, 88, 95, 103, 112, 117] 2-unit channels lacking 2 clusters 4
0 0 1 no file: [127] files w/o unit: [] 2-unit channels lacking 2 clusters 0
0 1 0 no file: [65, 71, 73, 74, 75, 81, 105, 118, 119, 127] files w/o unit: [66, 72, 78, 79, 80, 88, 112, 114, 115] 2-unit channels lacking 2 clusters 5
0 1 1 no file: [71, 74, 75, 96, 104, 118, 119, 120, 127, 128] files w/o unit: [67, 79, 80, 90, 98, 114, 115, 116, 122] 2-unit channels lacking 2 clusters 4
1 0 0 no file: [65, 73, 74, 75, 81, 89, 97, 105, 118, 119, 121, 127] files w/o unit: [72, 77, 78, 79, 80, 88, 95, 103, 112, 114, 126] 2-unit channels lacking 2 clusters 3
1 0 1 no file: [71, 74, 75, 118, 119, 120, 128] files w/o unit: [72, 78, 79, 80, 114, 115] 2-unit channels lacking 2 clusters 3
1 1 0 no file: [71, 81, 105, 113, 121, 127] files w/o unit: [72, 80, 88, 112, 122] 2-unit channels lacking 2 clusters 4
1 1 1 no file: [71, 96, 104, 118, 127, 128] files w/o unit: [66, 76, 90, 98, 123] 2-unit channels lacking 2 clusters 8
deposited flags, recomputed raw: r -0.112 p 0.0208 428 ; diff ch r -0.071 p 0.148 ; tag r -0.070 p 0.157
deposited flags & raw same 67 units r -0.039 p 0.421
window, one train recomputed flags, deposited raw r -0.035 p 0.428
window, both recomputed flags, deposited raw r -0.025 p 0.585
+-25 ms, one train recomputed flags, deposited raw r -0.059 p 0.203
+-25 ms, both recomputed flags, deposited raw r -0.073 p 0.107
all pairs recomputed raw r -0.098 p 3.62e-06
hist log10 CS (array([  0,   0,   0,   0,   0,   0,   0,   1,   7,  11,  11,  16, 143, 192,  53,   3]), array([-6.  , -5.75, -5.5 , -5.25, -5.  , -4.75, -4.5 , -4.25, -4.  , -3.75, -3.5 , -3.25, -3.  , -2.75, -2.5 , -2.25, -2.  ]))
sorted low [0.085 0.113 0.118 0.124 0.141 0.147 0.16  0.167 0.181 0.184 0.204 0.224 0.232 0.233 0.235 0.236 0.251 0.264 0.314 0.317 0.317 0.374 0.38  0.401
 0.412 0.436 0.447 0.516 0.549 0.554 0.651 0.734 0.742 0.765 0.796 0.796 0.
[... 7 more lines not kept]
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; cat > $W/b.py <<'E'
import os,sys;os.environ['OMP_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1'
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.environ['TMPDIR']+'/w/fast.py').read())
for t in (2e-4,5e-4): SETS[f">{t:g}"]=Pairs(X,Z,np.where(Y>t,Y,0),i,j)
for n,(g,r_,c) in JITTER.items(): SETS[n]=Pairs(X[at],g,c,ii,jj,67)
order=lambda v:" > ".join(FACTORS[k] for k in np.argsort(v)[::-1])
s=list(SETS)[int(sys.argv[1])]; D=SETS[s]; T=time.time()
print("=====",s,len(D.Z),D.Z.sum(),D.s.sum())
r=cv("fig9ac-cp-explained-variance",s); print("EV CP",ms(r['cp']))
r=cv("cs-explained-variance",s); print("EV CS",ms(r['cs']),"| pair",round(cv("cs-explained-variance",s,kind='pair')['cs'].mean(),2),"in sample",in_sample(s))
r=cv("cp-goodness-of-fit",s); b,_,_=logit(D.X,D.Z); print("HL median p",np.median(r['hl_p']),"full",hosmer_lemeshow(D.Z,1/(1+np.exp(-(b[0]+D.X@b[1:])))))
for o in SEEDS:
    q,_,D_=shuffled_runs("cs-shuffled-near-chance",s,shank,o); a=cv("cs-shuffled-near-chance",data=D_,offset=o,n=20)['cs']
    print("shuf",o,round(a.mean(),2),round(q['cs'].mean(),2),"p",stats.ttest_ind(a,q['cs'])[1])
for o in SEEDS:
    t={k:drop_test("fig11ef-tunings-add",s,k,o) for k in (1,2,3)}
    print("tun",o,sum(v[0]>0 and v[1]<.05 for x in t.values() for v in x.values()),"shared",sum(v[2]>0 and v[3]<.05 for x in t.values() for v in x.values()))
for o in SEEDS: print("dist",o,dt(drop_test("fig11ef-distance-adds-nothing",s,4,o)))
for o in SEEDS:
    r,c=singles("fig10cd-reduced-additivity",s,o,20),cv("fig10cd-reduced-additivity",s,offset=o+1,n=20)
    print("add",o,[(m,round(sum(x[m] for x in r).mean(),1),round(c[m].mean(),1),stats.ttest_ind(sum(x[m] for x in r),c[m])[1]) for m in ("cp","cs")])
for m,X_,y,f in (("CP",D.X,D.Z,loglik_cp),("CS",D.X[D.s],np.log(D.Y[D.s]),loglik_cs)):
    five,three=f(X_,y),f(X_[:,1:4],y); print("LR",m,2*(five-three),stats.chi2.sf(2*(five-three),2),"OD",stats.chi2.sf(2*(five-f(X_[:,1:],y)),1),"dist",stats.chi2.sf(2*(five-f(X_[:,:4],y)),1))
r=singles("table1-cs-single-factor-variance",s)
for m in ("cp","cs"): print("single",m,[(FACTORS[k],round(r[k][m].mean(),2),pr(r[k],m)) for k in range(5)],order([x[m].mean() for x in r]))
r=singles("table1-od-non-significant",s,n=200); print("OD full p",full_p(s,[0],'cp'),full_p(s,[0],'cs'))
r=cv("table3-reduced-model-variance",s,[1,2,3]); print("reduced",r['cp'].mean(),r['cs'].mean())
print("betas5 cs",linear(D.X[D.s],np.log(D.Y[D.s]))[0][1:],"cp",b[1:]); print("betas1 cs",[round(linear(D.X[D.s][:,[k]],np.log(D.Y[D.s]))[0][1],3) for k in range(5)],"cp",[round(logit(D.X[:,[k]],D.Z)[0][1],3) for k in range(5)])
for m in ("cp","cs"): print("sel",m,select(s,m,full_p))
for lab,v in (("V",d["V_distance"]),):
    q=v if len(D.Z)==2278 else v[at]; P=Pairs(np.c_[D.X[:,:4],q],D.Z,D.Y,D.i,D.j,D.n); r=cross_validate(P,[4],rng_for("vertical-diagonal-distance")); print("vertical",pr(r,'cp'),pr(r,'cs'))
print("time",time.time()-T)
E
for k in 0 3 4 5 6 7 8; do echo $k; done | xargs -P4 -I{} sh -c "$TMPDIR/v/bin/python $W/b.py {} > $W/b{}.txt 2>&1"; for k in 0 3 4 5 6 7 8; do cat $W/b$k.txt; done; date -u
```

```
===== a 2278 441.0 437
EV CP   6.20 +- 0.43 (median 7.31, SD 6.1)
EV CS  -6.71 +- 2.36 (median 2.82, SD 33.4) | pair 15.72 in sample (np.float64(12.772404047111085), np.float64(18.63679495064624))
HL median p 0.00011302359923716116 full (np.float64(31.196562120806774), np.float64(0.00012962301065160884))
shuf 0 -21.1 -12.18 p 0.4755781496208406
shuf 1000 -15.45 -21.93 p 0.40845633951611016
shuf 2000 -11.29 -17.97 p 0.3766506587674349
shuf 3000 -4.12 -15.97 p 0.13558130229326917
shuf 4000 -9.87 -22.63 p 0.1153398325543029
tun 0 1 shared 3
tun 1000 0 shared 3
tun 2000 5 shared 3
tun 3000 2 shared 3
tun 4000 1 shared 2
dist 0 CP change -0.22 p 0.91 (shared splits -0.82 p 0.00098); CS change -18.23 p 0.078 (shared splits -5.52 p 0.062)
dist 1000 CP change -2.69 p 0.17 (shared splits -0.37 p 0.0089); CS change +9.02 p 0.42 (shared splits -1.25 p 0.13)
dist 2000 CP change -5.86 p 0.0017 (shared splits -0.42 p 0.063); CS change +8.97 p 0.28 (shared splits -1.93 p 0.062)
dist 3000 CP change -5.05 p 0.031 (shared splits -0.12 p 0.12); CS change -10.32 p 0.13 (shared splits -3.14 p 0.019)
dist 4000 CP change -0.33 p 0.85 (shared splits -0.52 p 0.035); CS change -6.63 p 0.34 (shared splits -1.34 p 0.087)
add 0 [('cp', np.float64(-6.9), np.float64(9.2), np.float64(0.06554002467506187)), ('cs', np.float64(-119.8), np.float64(-9.1), np.float64(0.025032897664354205))]
[... 233 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; cat > $W/c.py <<'E'
import os,sys;os.environ['OMP_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1'
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.environ['TMPDIR']+'/w/fast.py').read())
for n,(g,r_,c) in JITTER.items(): SETS[n]=Pairs(X[at],g,c,ii,jj,67)
if sys.argv[1]=='tail':
    y=Y[at]; f=Z[at]
    for lab,k in (("sig, <0.0002",f&(y<2e-4)),("sig .0002-.0005",f&(y>=2e-4)&(y<5e-4)),("sig >=.0005",f&(y>=5e-4)),("not sig",~f)):
        print(lab,k.sum(),"recomputed sig %",[round(100*g[k].mean()) for g,_,_ in JITTER.values()],"median recomputed strength e-3",[round(1e3*np.median(c[k]),2) for _,_,c in JITTER.values()],"raw",round(np.median(raw[at][k]),4),"tag0",int((d['Tag'][at][k]==0).sum()))
    print("all pairs file: <.0002",(Z&(Y<2e-4)).sum(),"<.0005",(Z&(Y<5e-4)).sum(),"of sig; nonsig median",np.median(Y[~Z]))
    lo=Z&(Y<5e-4); u=np.bincount(np.r_[i[lo],j[lo]],minlength=68); print("units in small pairs",{int(k):int(u[k]) for k in np.argsort(u)[::-1][:8]}, "their spikes",n_spikes[np.argsort(u)[::-1][:8]])
    fig=np.array([0,-.03,-.42,-.2,-.43,-.18,-.28])
    D=1-pvc5.square(d["OD_simi2"]);np.fill_diagonal(D,0);pos=D[np.unravel_index(D.argmax(),D.shape)[0]]
    if np.median(pos)<D.max()/2: pos=D.max()-pos
    m=np.array([np.median((D.max()/2-pos)[depth==q]) for q in np.unique(depth)]);print(m,np.corrcoef(m,fig)[0,1],stats.spearmanr(m,fig))
else:
    s=sys.argv[2]; t0=time.time()
    rng=rng_for("fig11ef-tunings-add",1); R=[]
    for _ in range(100):
        row_=[]
        for k in (1,2,3,4):
            rest=[c for c in ALL if c!=k]; a=cross_validate(SETS[s],ALL,rng,20); b=cross_validate(SETS[s],rest,rng,20)
            row_.append([(a[m].mean()-b[m].mean(),stats.ttest_ind(a[m],b[m])[1]) for m in ("cp","cs")])
        R.append(row_)
    R=np.array(R); up=(R[...,0]>0)&(R[...,1]<.05); dn=(R[...,0]<0)&(R[...,1]<.05)
    print(s,"count of 6:",np.bincount(up[:,:3].sum((1,2)),minlength=7),"by factor cp/cs",up.mean(0).round(2).tolist(),"distance down",dn[:,3].mean(0),"mean change",R[...,0].mean(0).round(2).tolist(),time.time()-t0)
E
P=$TMPDIR/v/bin/python; $P $W/c.py tail & $P $W/c.py r a & $P $W/c.py r "window, one train" & $P $W/c.py r "+-25 ms, both" & wait
```

```
sig, <0.0002 14 recomputed sig % [14, 7, 14, 14] median recomputed strength e-3 [np.float64(3.53), np.float64(3.46), np.float64(3.37), np.float64(3.37)] raw 0.0026 tag0 2
sig .0002-.0005 17 recomputed sig % [0, 0, 0, 0] median recomputed strength e-3 [np.float64(3.03), np.float64(3.03), np.float64(3.14), np.float64(3.2)] raw 0.0039 tag0 0
sig >=.0005 397 recomputed sig % [68, 68, 62, 66] median recomputed strength e-3 [np.float64(4.95), np.float64(5.06), np.float64(4.74), np.float64(4.96)] raw 0.0214 tag0 14
not sig 1783 recomputed sig % [13, 12, 12, 13] median recomputed strength e-3 [np.float64(3.05), np.float64(3.1), np.float64(3.01), np.float64(3.04)] raw 0.0117 tag0 64
all pairs file: <.0002 14 <.0005 31 of sig; nonsig median 0.0007625796503042508
units in small pairs {60: 16, 5: 5, 51: 4, 17: 4, 36: 3, 16: 2, 22: 2, 53: 2} their spikes [  516.   340.  1485.  1103.  1551. 40703.  1685.  1819.]
[-0.073  0.005 -0.277 -0.111 -0.554 -0.156 -0.379] 0.8569467341070803 SignificanceResult(statistic=np.float64(0.8928571428571429), pvalue=np.float64(0.006807187408935393))
window, one train count of 6: [ 5 28 40 22  5  0  0] by factor cp/cs [[0.2, 0.02], [0.46, 0.18], [0.7, 0.38], [0.05, 0.15]] distance down [0.01 0.  ] mean change [[1.74, -0.29], [3.64, 2.13], [4.78, 3.37], [-0.2, 2.25]] 16.111409425735474
+-25 ms, both count of 6: [ 5 35 36 20  3  1  0] by factor cp/cs [[0.15, 0.0], [0.74, 0.08], [0.48, 0.39], [0.01, 0.35]] distance down [0.02 0.  ] mean change [[1.81, -0.53], [5.67, 0.72], [4.24, 3.61], [-0.62, 3.28]] 22.490168809890747
a count of 6: [ 8 44 36 11  1  0  0] by factor cp/cs [[0.0, 0.09], [0.79, 0.03], [0.46, 0.16], [0.02, 0.02]] distance down [0.02 0.04] mean change [[-0.12, 4.39], [5.18, -2.64], [3.74, 9.23], [-0.32, -2.41]] 22.70877957344055
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; cp entries/chu-2014/reproduce_chu_2014.ipynb $W/orig.ipynb; mkdir -p $W/cells; cd $W/cells
cat > probe.py <<'E'
# Eight placements fit the distances: either order of the shanks, either order of the rows, first unit on row 0 or 1.
h0, v0 = np.rint(pvc5.square(H)[0] / .2).astype(int), np.rint(pvc5.square(d["V_distance"])[0] / .2).astype(int)
for flip_s, flip_r, first_row in itertools.product((0, 1), (0, 1), (1, 0)):
    ch = 65 + 8 * (7 - h0 if flip_s else h0) + (v0.max() - v0 if flip_r else v0) + first_row
    print(f"shanks {'reversed' if flip_s else 'as used '}, rows {'reversed' if flip_r else 'as used '}, top unit on row {first_row}: channels with units but no spike file {len(set(ch) - set(spikes)):2d}, spike files without a unit {len(set(spikes) - set(ch)):2d}, channels with two units but one cluster {sum((ch == c).sum() > sum(k > 0 for k in spikes[c]) for c in set(ch) & set(spikes))}")
print("used here: first line; its one channel without a file is", [int(c) for c in set(channel) - set(spikes)])
E
cat > small.py <<'E'
y_, sig_ = Y[at], Z[at]
print("pairs marked significant:", int(Z.sum()), "; corrected height 0:", int((Z & (Y == 0)).sum()), ", under 0.0002:", int((Z & (Y < 2e-4)).sum()), ", under 0.0005:", int((Z & (Y < 5e-4)).sum()), "; median height of the pairs marked not significant:", round(float(np.median(Y[~Z])), 5))
for name, k in (("significant, under 0.0002", sig_ & (y_ < 2e-4)), ("significant, 0.0002 to 0.0005", sig_ & (y_ >= 2e-4) & (y_ < 5e-4)), ("significant, 0.0005 and over", sig_ & (y_ >= 5e-4)), ("not significant", ~sig_)):
    print(f"  {name:30s} {k.sum():4d} pairs with spikes; significant when recomputed, four jitter readings: {[int(g[k].sum()) for g, _, _ in JITTER.values()]}; median raw height in the file {np.median(raw[at][k]):.4f}")
s_ = Z & (Y > 0)
print("log10 strength of the significant pairs, bins of 0.25 from -4.25 to -2:", np.histogram(np.log10(Y[s_]), np.arange(-4.25, -1.9, .25))[0])
for t in (0, 1e-4, 2e-4, 5e-4):
    v = np.log(Y[Z & (Y > t)]); print(f"  strengths over {t:g}: {len(v)} pairs, skewness of the log {stats.skew(v):+.2f}, Kolmogorov-Smirnov test of a normal log p {stats.kstest((v - v.mean()) / v.std(), 'norm')[1]:.2g}")
E
cat > hi_add.py <<'E'
r1 = JITTER["window, one train"][1]; f1 = Z[at]                    # the raw peak needs no jitter, so it is the same under all readings of O6
print("file's significant pairs, raw peak recomputed from the spikes with 1 ms bins:", corr(r1[f1], H[at][f1]), f", n {f1.sum()}; different channels", corr(r1[f1 & diff], H[at][f1 & diff]), "; Tag = 1", corr(r1[f1 & MASK["c"][at]], H[at][f1 & MASK["c"][at]]))
print("the same pairs with the file's raw peak:", corr(raw[at][f1], H[at][f1]))
E
cat > lm_add.py <<'E'
for t in (0, 1e-4, 2e-4, 5e-4):
    q = Z & (Y > t); print(f"strengths over {t:g}, n {q.sum()}: log CS {corr(np.log(Y[q]), H[q])}; CS {corr(Y[q], H[q])}")
E
cat > sens1.py <<'E'
OTHER = {}
for t in (2e-4, 5e-4): OTHER[f"file, CS over {t:g}"] = Pairs(X, Z, np.where(Y > t, Y, 0), i, j)       # smaller strengths leave the CS model
for name, (g, r_, c) in JITTER.items(): OTHER["recomputed, " + name] = Pairs(X[at], g, c, ii, jj, 67)
SETS.update(OTHER)
T1 = np.array([.2, 1.4, 3.3, 3.7, -.7, .09, .52, .45, .84, -.16]), np.array([.05, .14, .33, .37, .07, .009, .052, .045, .084, .016])
T1c = np.array([.3, .7, 2.7, 3.0, -.3, .11, .47, .28, .73, 0]), np.array([.05, .07, .27, .3, .05, .011, .047, .028, .073, .005])
for s in ["a"] + list(OTHER):
    D_ = SETS[s]; xs, ys = D_.X[D_.s], np.log(D_.Y[D_.s]); b, _, _ = logit(D_.X, D_.Z); c, _ = linear(xs, ys)
    print(f"== {s}: {len(D_.Z)} pairs, {int(D_.Z.sum())} significant, {int(D_.s.sum())} in the CS model")
    print("  five factors: EV of CP", ms(cv("fig9ac-cp-explained-variance", s)["cp"]), "; of CS", ms(cv("cs-explained-variance", s)["cs"]), "; AUC", round(cv("fig9bd-auc-above-chance", s, n=20)["auc"].mean(), 3))
    r = cv("table3-reduced-model-variance", s, [1, 2, 3]); print(f"  three factors: EV of CP {r['cp'].mean():.1f}, of CS {r['cs'].mean():.1f}")
    print(f"  Hosmer-Lemeshow: median p {np.median(cv('cp-goodness-of-fit', s)['hl_p']):.2g} on held-out pairs, {hosmer_lemeshow(D_.Z, 1 / (1 + np.exp(-(b[0] + D_.X @ b[1:]))))[1]:.2g} for the fit to all")
    line = []
    for m, X_, y, f in (("CP", D_.X, D_.Z, loglik_cp), ("CS", xs, ys, loglik_cs)):
        five = f(X_, y); line.append(f"{m} p {stats.chi2.sf(2 * (five - f(X_[:, 1:4], y)), 2):.2g} (distance alone {stats.chi2.sf(2 * (five - f(X_[:, :4], y)), 1):.2g}, OD alone {stats.chi2.sf(2 * (five - f(X_[:, 1:], y)), 1):.2g})")
    print("  likelihood ratio, five against three factors:", "; ".join(line))
    print("  model selection, fit to all pairs, left:", {m.upper(): select(s, m, full_p)[2] for m in ("cp", "cs")})
    r = singles("table1-best-predictors", s); print("  single factors, order of EV: CP", order([x["cp"].mean() for x in r]), "; CS", order([x["cs"].mean() for x in r]), "; mean of both", order([x["cp"].mean() + x["cs"].mean() for x in r]))
    print("      p reading a: CP", [float(f"{p_readings(x, 'cp')['a']:.2g}") for x in r], "CS", [float(f"{p_readings(x, 'cs')['a']:.2g}") for x in r], "; b: CS", [float(f"{p_readings(x, 'cs')['b']:.2g}") for x in r])
    one = np.array([logit(D_.X[:, [k]], D_.Z)[0][1] for k in range(5)] + [linear(xs[:, [k]], ys)[0][1] for k in range(5)]); all5 = np.r_[b[1:], c[1:]]
    print("  coefficients, fit to all pairs, alone", one, "within tolerance", int((abs(one - T1[0]) <= T1[1]).sum()), "of 10; combined", all5, int((abs(all5 - T1c[0]) <= T1c[1]).sum()), "of 10")
E
cat > sens2.py <<'E'
for s in OTHER:
    print("==", s)
    for o in SEEDS:
        q, _, D_ = shuffled_runs("cs-shuffled-near-chance", s, shank, o); a = cv("cs-shuffled-near-chance", data=D_, offset=o, n=20)["cs"]
        tun = [drop_test("fig11ef-tunings-add", s, k, o) for k in (1, 2, 3)]; v = drop_test("fig11ef-distance-adds-nothing", s, 4, o)
        r, c = singles("fig10cd-reduced-additivity", s, o, 20), cv("fig10cd-reduced-additivity", s, offset=o + 1, n=20)
        add = "; ".join(f"{m.upper()} {sum(x[m] for x in r).mean():.1f} and {c[m].mean():.1f} (p {stats.ttest_ind(sum(x[m] for x in r), c[m])[1]:.2g})" for m in ("cp", "cs"))
        print(f" seed +{o}: CS model {a.mean():.1f}, shuffled {q['cs'].mean():.1f}, p {stats.ttest_ind(a, q['cs'])[1]:.2g} | tunings add in {sum(w[0] > 0 and w[1] < .05 for x in tun for w in x.values())} of 6, shared splits {sum(w[2] > 0 and w[3] < .05 for x in tun for w in x.values())}\n"
              f"      distance adds: {dt(v)}\n      sum of singles and combined: {add}")
E
cat > sens3.py <<'E'
def redraw(s, repeats=100, n=20):
    """The paper's test (20 splits against 20 others) redrawn: change in EV and p for each factor left out, CP and CS."""
    rng, out = rng_for("fig11ef-tunings-add", 1), []
    for _ in range(repeats):
        sp = [[SETS[s].split(rng) for _ in range(n)] for _ in range(2)]; five = cross_validate(SETS[s], ALL, None, n, splits=sp[0])
        four = [cross_validate(SETS[s], [c for c in ALL if c != k], None, n, splits=sp[1]) for k in ALL]
        out.append([[(five[m].mean() - f[m].mean(), stats.ttest_ind(five[m], f[m])[1]) for m in ("cp", "cs")] for f in four])
    return np.array(out)
for s in ["a"] + list(OTHER):
    q = redraw(s); up = (q[..., 0] > 0) & (q[..., 1] < .05); down = (q[..., 0] < 0) & (q[..., 1] < .05)
    print(f"{s:32s} draws of 100 by number of the 6 tuning comparisons that are significant (0 to 6): {np.bincount(up[:, 1:4].sum((1, 2)), minlength=7)}; distance adds significantly for CP in {up[:, 4, 0].sum()}, CS in {up[:, 4, 1].sum()}, lowers EV in {down[:, 4, 0].sum()} and {down[:, 4, 1].sum()}; mean change by distance {q[:, 4, 0, 0].mean():+.2f} and {q[:, 4, 1, 0].mean():+.2f} points")
E
cat > t.py <<'E'
import os,sys;os.environ['OMP_NUM_THREADS']='1'
import io,contextlib
W=os.environ['TMPDIR']+'/w/'
with contextlib.redirect_stdout(io.StringIO()): exec(open(W+'fast.py').read())
def corr(a, b): r, p = stats.pearsonr(a, b); return f"r {r:+.3f} p {p:.3g}"
def order(v): return " > ".join(FACTORS[k] for k in np.argsort(v)[::-1])
for f in sys.argv[1].split(','):
    t=time.time(); src=open(W+'cells/'+f+'.py').read()
    if f=='sens1only': continue
    exec(src); print('##',f,time.time()-t)
E
sed '/^T1 = /,$d' sens1.py > other.py
cd ../../; cd 
P="$TMPDIR/v/bin/python $W/cells/t.py"; ($P probe,small,hi_add,lm_add > $W/o1 2>&1 & $P sens1 > $W/o2 2>&1 & $P other,sens2 > $W/o3 2>&1 & $P other,sens3 > $W/o4 2>&1 & wait); cat $W/o1 $W/o2 $W/o3 $W/o4; date -u
```

```
shanks as used , rows as used , top unit on row 1: channels with units but no spike file  1, spike files without a unit  0, channels with two units but one cluster 0
shanks as used , rows as used , top unit on row 0: channels with units but no spike file  9, spike files without a unit  8, channels with two units but one cluster 4
shanks as used , rows reversed, top unit on row 1: channels with units but no spike file 10, spike files without a unit  9, channels with two units but one cluster 4
shanks as used , rows reversed, top unit on row 0: channels with units but no spike file 10, spike files without a unit  9, channels with two units but one cluster 5
shanks reversed, rows as used , top unit on row 1: channels with units but no spike file  7, spike files without a unit  6, channels with two units but one cluster 3
shanks reversed, rows as used , top unit on row 0: channels with units but no spike file 12, spike files without a unit 11, channels with two units but one cluster 3
shanks reversed, rows reversed, top unit on row 1: channels with units but no spike file  6, spike files without a unit  5, channels with two units but one cluster 8
shanks reversed, rows reversed, top unit on row 0: channels with units but no spike file  6, spike files without a unit  5, channels with two units but one cluster 4
used here: first line; its one channel without a file is [127]
## probe 0.0030410289764404297
pairs marked significant: 441 ; corrected height 0: 4 , under 0.0002: 14 , under 0.0005: 31 ; median height of the pairs marked not significant: 0.00076
  significant, under 0.0002        14 pairs with spikes; significant when recomputed, four jitter readings: [2, 1, 2, 2]; median raw height in the file 0.0026
  significant, 0.0002 to 0.0005    17 pairs with spikes; significant when recomputed, four jitter readings: [0, 0, 0, 0]; median raw height in the file 0.0039
  significant, 0.0005 and over    397 pairs with spikes; significant when recomputed, four jitter readings:
[... 187 more lines not kept]
```

**Agent**

All the prototype cells run. Before the full run I'm applying the edits to the notebook, helper, record, README and questions file.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml,os
s=open('attempts/chu-2014-01.yaml').read(); d=yaml.safe_load(s)
for w in range(95,112):
    if yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)==s: print('roundtrip',w)
E
python3 -c "import nbformat;print(nbformat.__version__)"; head -c 600 entries/chu-2014/reproduce_chu_2014.ipynb; tail -c 400 entries/chu-2014/reproduce_chu_2014.ipynb; git status --short | head; git diff --stat
```

```
roundtrip 100
5.11.1
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "c000",
   "metadata": {},
   "source": [
    "# Tuning similarity, distance and spontaneous spike correlation in macaque V1 (Chu et al. 2014)\n",
    "\n",
    "Paper. Chu, Chien and Hung (2014), \"Tuning dissimilarity explains short distance decline of spontaneous spike correlation in macaque V1\", Vision Research 96, 113-132, [doi:10.1016/j.visres.2014.01.008](https://doi.org/10.1016/j.visres.2014.01.008).\n",
    "\n",
    "Data set. [CRCNS pvc-5](https://crcns.org/data-sets/vc/pvc-5), doi:10.6080/K0J1012K, version `unversioned`. CRCNSre than 5% of interspike intervals under 2.5 ms (up to 12.9%), and 9 of them are among the analysed units. The paper says such clusters were rejected and sorted again until under 5%."
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/edit.py <<'E'
import json,os,shutil
W=os.environ['TMPDIR']+'/w/'; P='entries/chu-2014/reproduce_chu_2014.ipynb'
nb=json.load(open(W+'orig.ipynb')); C=nb['cells']
src=lambda c:''.join(c['source'])
def setsrc(c,t): c['source']=t.splitlines(True)
def rd(n): return open(W+'cells/'+n+'.py').read().rstrip('\n')
def idx(s,kind=None):
    m=[k for k,c in enumerate(C) if s in src(c) and (kind is None or c['cell_type']==kind)]
    assert len(m)==1,(s,m); return m[0]
def tag(t):
    m=[k for k,c in enumerate(C) if t in c['metadata'].get('tags',[])]; assert len(m)==1,t; return m[0]
def rep(k,a,b):
    t=src(C[k]); assert t.count(a)==1,(a,t.count(a)); setsrc(C[k],t.replace(a,b))
n=[0]
def cell(kind,text,tags=None):
    n[0]+=1; c={'cell_type':kind,'id':f'rev1-{n[0]:02d}','metadata':{'tags':tags} if tags else {},'source':text.splitlines(True)}
    if kind=='code': c['execution_count']=None; c['outputs']=[]
    return c
def after(k,*cs): C[k+1:k+1]=list(cs)
# 1 probe
after(tag('sanity'),cell('markdown',"The distances leave open the order of the shanks, the order of the rows and the row of the top unit. The next cell tries all eight placements against the channels that have spike files."),cell('code',rd('probe'),['check-unit-positions']))
# 2 small strengths
after(tag('finding-heights'),cell('code',rd('small'),['finding-small-strengths']))
k=idx('The next cell runs the paper\'s jitter test','markdown'); setsrc(C[k],src(C[k])+" With one train, the train with fewer spikes is the one that is jittered. The paper does not say which it was, so this is a choice of this notebook.")
# fig1f
k=idx('**Result: reproduced in M1.** OD similarity has skewness'); setsrc(C[k],src(C[k])+" With bins of 0.1 the mode is the last bin but one (289 pairs against 278).")
# fig1de
k=idx('The sign (which end is the contralateral eye)','markdown'); setsrc(C[k],src(C[k])+"\n\nThe sign has support that does not come from the majority: the medians by depth that Figure 1D draws for M1. The cell of `fig1de-od-depth` compares them with the recovered ones under both signs. The figure's values are read by eye from the plot and are approximate.")
k=tag('claim:fig1de-od-depth'); setsrc(C[k],src(C[k])+"\n"+'''figure = np.array([0, -.03, -.42, -.20, -.43, -.18, -.28])          # Figure 1D, M1, medians at 0.4 to 1.6 mm, read by eye
med = np.array([np.median(OD["middle"][depth == v]) for v in q])
print(f"medians by depth against those of Figure 1D (approximate): r {np.corrcoef(med, figure)[0, 1]:+.2f} with the assumed sign, {np.corrcoef(-med, figure)[0, 1]:+.2f} with the opposite one; mean difference {np.mean(abs(med - figure)):.2f} and {np.mean(abs(-med - figure)):.2f}")''')
k=idx('**Result: reproduced in M1, rests on an assumption.** With contralateral'); setsrc(C[k],src(C[k])+" The overall bias follows from the assumed sign. The depth does not, and the medians that Figure 1D draws for M1 agree with the assumed sign (r = +0.86) and not with the opposite one.")
# fig6hi
k=tag('claim:fig6hi-raw-peak-declines'); setsrc(C[k],src(C[k])+"\n"+rd('hi_add'))
k=idx('**Result: not reproduced in M1.** The correlation of the deposited raw peak'); setsrc(C[k],"**Result: partially reproduced in M1, rests on an assumption.** The correlation of the raw peak height with distance over significant pairs is negative in every variant, and mostly too weak to be significant. With the deposited heights r = -0.058 (p = 0.22, n = 441), within the tolerance of the paper's -0.1 (0.05) and not significant in any pair set (p 0.22 to 0.31). With the raw peak recomputed as the paper defines it, over the same flagged pairs, r = -0.112 (p = 0.021), but r = -0.071 (p = 0.15) without same-channel pairs. With significance recomputed as well, it is significant for shifts of up to 25 ms (p = 0.014 and 0.007) and not for fixed windows (p = 0.069 and 0.079). The criterion has no rule for variants that disagree. Counting an effect of the right sign and size that is significant in some of them as partial is an assumption.")
# fig6lm
k=idx('Whether strength is log-transformed is open and decides the outcome','markdown'); t=src(C[k]); a=t.index('Whether strength is log'); setsrc(C[k],t[:a]+"Whether strength is log-transformed is open, and with the deposited strengths it decides whether the decline is significant. The paper supports both. For the log: it correlates strengths on the log elsewhere (\"Pearson correlation of log spike correlation strengths\", Results, paragraph 1), says strength is normally distributed after the log (2.4.8), and draws Figure 6L on a log axis. Against it: 2.4.3 defines strength as the height itself, and the legend calls the measure \"correlogram peak height\" and mentions no log. Neither is adopted alone, and both are judged.\n\nThe axis of Figure 6L ends at about 0.0002 and its lowest points lie just above that. The file has 14 significant pairs below it, so the last lines repeat the test without the smallest strengths.")
k=tag('claim:fig6lm-cs-weak-decline'); setsrc(C[k],src(C[k])+"\n"+rd('lm_add'))
k=idx('**Result: not reproduced in M1, rests on an assumption.** Log strength'); setsrc(C[k],"**Result: partially reproduced in M1, rests on an assumption.** Strength falls with distance in M1 when it is not transformed (r = -0.147, p = 0.002; subsamples of 64 pairs per distance, median p = 0.019, where the paper has 0.02) and by rank (p = 0.013). On the log it does not significantly (r = -0.066, p = 0.17, n = 437; subsamples, median p = 0.19). The log result hangs on the smallest strengths: without those under 0.0002, r = -0.103 and p = 0.034. Strengths recomputed from the spikes decline either way. The outcome is partial because the decline holds under one of the two readings of the criterion, and treating them as equally supported is an assumption.")
# OD singles
k=idx('Claim `table1-od-non-significant`','markdown'); setsrc(C[k],src(C[k])+"\n\nThe paper's test. 3.5.4 says that OD \"was already non-significant as a single factor upon cross-validation\", so the p-values with cross-validation (O4) are judged. Its other statement, p > 0.2 at the screening of the single-factor models, does not mention cross-validation, and the fit to all pairs is shown beside.")
k=idx('**Result: partially reproduced in M1.** OD alone'); setsrc(C[k],"**Result: reproduced in M1, rests on an assumption.** With cross-validation, OD alone has p above 0.2 for CP and CS under every reading of O4 and in every pair set (smallest 0.30 at the claim's seed, 0.23 over the other seeds), and it has the lowest explained variance of the five factors for both. The fit to all pairs, which has about four times as many pairs as a training set, is less clear: p = 0.18 for CP and 0.12 for CS, not significant at 0.05 but below the paper's 0.2. Judged on that fit the outcome would be partial.")
# cs results
k=idx('**Result: not reproduced in M1.** Across cells the model predicts strength worse'); setsrc(C[k],src(C[k])+" The mean over splits is pulled down by the smallest strengths (median split 2.8%). Without those under 0.0005 it is 5.3%, and with strengths recomputed from the spikes 6.7 to 7.8% (\"Other strengths and significance\", below). No variant reaches the paper's value.")
k=idx('**Result: not reproduced in M1.** Explained variance of strength is negative'); setsrc(C[k],src(C[k])+" The model has nothing for the shuffle to remove here. This depends on the deposited strengths: with strengths recomputed from the spikes, or without those under 0.0005, the model explains more than the shuffled one at every seed (p below 0.005), which the criterion would count as partial.")
# main claim
k=idx('**Result: reproduced in M1, changes with the seed.** Adding distance'); setsrc(C[k],src(C[k])+" For CP the fit to all pairs agrees (p = 0.21 for the distance coefficient). For CS the test says little: explained variance is negative with and without distance, and only a change of 26.6 points would be found with 80% power.\n\nThis holds for the deposited correlations only. With significance and strength recomputed from the deposited spikes, the paper's test finds no contribution of distance at the claim's seed (p 0.18 to 0.57 for CS), but it finds one for CS at one to three of the other four seeds, the tests on shared splits find one for CS every time, and the likelihood ratio test finds one for both measures (\"Other strengths and significance\", below).")
k=idx('**Result: not reproduced in M1, changes with the seed.** Leaving out a tuning'); setsrc(C[k],src(C[k])+" Over the five seeds the count is 1, 0, 5, 2 and 1 of 6. When the test is redrawn 100 times it is 5 or more in none, and 2 most often, so the seed with 5 is an exception.")
k=idx('**Result: partially reproduced in M1.** For CP the five-factor model is not'); setsrc(C[k],src(C[k])+" The criterion has no rule for a partial result. The outcome is partial because the claim holds for one of the two measures.")
# table3 order
k=idx('## What M1 shows of two blocked claims'); setsrc(C[k],"## What M1 shows of three blocked claims\n\n`double-detections` counts pairs over both monkeys, and `fig7-height-vs-significance` and `table3-consistent-across-monkeys` compare the monkeys, so none can be decided on M1. The M1 side is shown here.")
k=idx('narrow, full_rule = [], []','code'); setsrc(C[k],src(C[k])+'''
for s in MASK:
    r = cv("table3-consistent-across-monkeys", s, [1, 2, 3])
    print(f"three-factor model, set ({s}), order of the coefficients: " + "; ".join(f"{m.upper()} {' > '.join(FACTORS[1 + k] for k in np.argsort(r['b_' + m].mean(0))[::-1])} {r['b_' + m].mean(0)}" for m in ("cp", "cs")))
print("Table 3: CP STRF, color, SF/phase/orientation; CS color, SF/phase/orientation, STRF")''')
# sensitivity
k=idx('## What M1 shows of three blocked claims')
sens=[cell('markdown',"# Other strengths and significance\n\nThe models above use the deposited `SigPairs` and `CCG_peakH`, the authors' own values. Two things could make them misleading: they differ from what the paper's definition gives on the deposited spikes, and some pairs marked significant have strengths near 0. This section repeats the model claims with (1) strengths under 0.0002, where the axis of Figure 6L ends, or under 0.0005 left out of the strength model, and (2) significance and strength recomputed from the spikes under the four readings of O6. It decides no outcome. The cut-offs are not the paper's."),
 cell('code',rd('sens1'),['check-other-strengths']),cell('code',rd('sens2'),['check-other-strengths-seeds']),
 cell('markdown',"How often the paper's test of 20 splits against 20 others comes out significant when it is redrawn. As in the claims' own cells, one draw uses the same splits for all factors."),
 cell('code',rd('sens3'),['check-redraws']),
 cell('markdown',"""What the variants say. "Deposited" is the outcome recorded; the others are what the criterion would give at the claim's seed.

| Claim | Deposited | Without strengths under 0.0005 | Recomputed, four readings |
|---|---|---|---|
| `fig9ac-cp-explained-variance` | not reproduced | the same data | not reproduced (9.4 to 11.5%) |
| `cs-explained-variance` | not reproduced | not reproduced (5.3%) | not reproduced (6.7 to 7.8%) |
| `cp-goodness-of-fit` | not reproduced | the same data | not reproduced |
| `cs-shuffled-near-chance` | not reproduced | partial, the test holds | partial, the test holds |
| `table1-cs-single-factor-variance` | partial | partial | not reproduced, SF/phase/orientation p 0.063 to 0.071 |
| `table1-best-predictors` | partial | reproduced | not reproduced, STRF first for CS |
| `cv-distance-single-factor` | reproduced | reproduced, CS p = 0.057 | partial, distance predicts CS |
| `fig11ef-distance-adds-nothing` | reproduced | reproduced | reproduced at the claim's seed, fails for CS at 1 to 3 of 4 other seeds |
| `fig11ef-tunings-add` | not reproduced | not reproduced | not reproduced (0 to 2 of 6) |
| `fig10cd-reduced-additivity` | not reproduced | not reproduced | not reproduced |
| `model-selection-three-factors` | partial | not reproduced, distance stays for CS | not reproduced, distance stays for both |
| `table2-likelihood-ratio` | partial | partial | not reproduced, distance adds for both |
| `table3-reduced-model-variance` | not reproduced | not reproduced | not reproduced |

Two results matter most. The low explained variance across cells is not caused by the deposited values alone, since no variant reaches the paper's. And the paper's main claim is less secure than the deposited values suggest: with correlations recomputed from the same spikes, distance keeps a small contribution to strength that the tunings do not account for (about 2 to 3 points of explained variance), which the paper's test finds in 15 to 30 of 100 redraws, against 1 of 100 with the deposited values. Not repeated here: `fig9bd-auc-above-shuffled`, `pair-cv-slightly-better`, `fig11ad-order-of-factors`, `distance-equal-sampling`, `vertical-diagonal-distance` and `table3-reduced-betas`.""")]
C[k:k]=sens
# summary
k=idx('## Summary'); 
for a,b in (("| `fig6hi-raw-peak-declines` | Not reproduced |","| `fig6hi-raw-peak-declines` | Partially reproduced, rests on an assumption |"),
 ("| `fig6lm-cs-weak-decline` | Not reproduced, rests on an assumption |","| `fig6lm-cs-weak-decline` | Partially reproduced, rests on an assumption |"),
 ("| `table1-od-non-significant` | Partially reproduced |","| `table1-od-non-significant` | Reproduced, rests on an assumption |"),
 ("14 are reproduced, 12 partially reproduced and 14 not reproduced","15 are reproduced, 13 partially reproduced and 12 not reproduced"),
 ("What holds: in M1 the paper's main claim holds. Distance adds nothing to the model once the tunings are in it, by the paper's test, which has little power here, and by the fit to all pairs.","What holds: with the deposited correlations, the paper's main claim holds in M1. Distance adds nothing to the model once the tunings are in it, by the paper's test, which has little power here and says almost nothing for strength, and by the fit to all pairs. With correlations recomputed from the deposited spikes it is less secure: distance then adds to both models by the likelihood ratio test, and to strength by the paper's test in some draws."),
 ("explained variance across cells is far below the paper's, and negative for correlation strength.","explained variance across cells is far below the paper's, and negative for correlation strength. It stays below the paper's with recomputed correlations and without the smallest strengths, though it is then positive for strength.")):
    rep(k,a,b)
SMALL=open(W+'finding.txt').read().strip()
t=src(C[k]).rstrip('\n'); setsrc(C[k],t+"\n- "+SMALL)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
for f,a,b in (('entries/chu-2014/pvc5.py','''row 1, the only row that keeps every channel on the probe and matches the channels with spike files."""''','''row 1 and shank 0, with rows increasing: of the eight placements the distances allow, the only one that matches the
    channels with spike files (the notebook, cell `check-unit-positions`)."""'''),
 ('entries/chu-2014/pvc5.py','''median), both over sqrt(N1 N2). `both` jitters the two trains, otherwise only the one with fewer spikes."""''','''median), both over sqrt(N1 N2). `both` jitters the two trains, otherwise only the one with fewer spikes: which train
    the paper jittered is not stated, and this is a choice made here."""''')):
    s=open(f).read()
    if b not in s: assert s.count(a)==1,a; open(f,'w').write(s.replace(a,b))
E
cat > $TMPDIR/w/finding.txt <<'E'
SigPairs marks 31 pairs as significant whose corrected height is under 0.0005, less than the median of the pairs marked not significant (0.00076). Four of them have a height of exactly 0, and 14 lie under 0.0002, where the axis of the paper's Figure 6L ends. The paper's test needs a peak above all 2020 jitters, and at most 2 of the 31 are significant when it is run on the deposited spikes. These pairs join units with low raw heights. Without them 410 significant pairs remain, near the paper's 404, and log strength is normally distributed as the paper says. With them the explained variance of strength across cells is negative. Nothing in the files explains them.
E
python3 $TMPDIR/w/edit.py && python3 - <<'E'
import json,ast
nb=json.load(open('entries/chu-2014/reproduce_chu_2014.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code': ast.parse(''.join(c['source']))
t=''.join(''.join(c['source']) for c in nb['cells']); print(len(nb['cells']),'—' in t,' rather' in t)
E
git diff --stat; python tools/entry.py check entries/chu-2014 | tail
```

```
161 False False
 entries/chu-2014/pvc5.py                  |   6 +-
 entries/chu-2014/reproduce_chu_2014.ipynb | 247 ++++++++++++++++++++++++++----
 2 files changed, 224 insertions(+), 29 deletions(-)
0 error(s)
```

**Agent**

The check passes. I'll finish the files that feed the entry's hash (README, entry.yaml, the finding text) first. Then the full run and the record edits can go in parallel.

**Agent calls Bash**

```bash
cd  sed -i 's/These pairs join units with low raw heights\./Their raw heights are low too (median 0.0026 under 0.0002 and 0.0039 above it, against 0.021 for the other significant pairs)./' $TMPDIR/w/finding.txt; python3 $TMPDIR/w/edit.py
python3 - <<'E'
p='entries/chu-2014/README.md'; s=open(p).read()
for a,b in (("| `fig6hi-raw-peak-declines` | Not reproduced |","| `fig6hi-raw-peak-declines` | Partially reproduced, rests on an assumption |"),
 ("| `fig6lm-cs-weak-decline` | Not reproduced, rests on an assumption |","| `fig6lm-cs-weak-decline` | Partially reproduced, rests on an assumption |"),
 ("| `table1-od-non-significant` | Partially reproduced |","| `table1-od-non-significant` | Reproduced, rests on an assumption |"),
 ("Checks made on the data: the pair files fit one position on the probe for each of 68 units;","The outcomes use the significance and strength the authors deposited. The notebook repeats most of the model claims with both\nrecomputed from the deposited spikes, and without the smallest strengths. Some outcomes would then differ. In particular,\nwith recomputed correlations horizontal distance keeps a small contribution to correlation strength beyond the tunings, so\nthe paper's main claim (`fig11ef-distance-adds-nothing`) is less secure than its outcome alone suggests.\n\nChecks made on the data: of the eight placements of the 68 units on the probe that the distances allow, one matches the\nchannels with spike files;"),
 ("It takes about ten minutes, most of it the jitter test.","It takes about 20 minutes, most of it the jitter test.")):
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
p='entries/chu-2014/entry.yaml'; s=open(p).read(); assert 'runtime_minutes: 10' in s; open(p,'w').write(s.replace('runtime_minutes: 10','runtime_minutes: 20'))
E
sed -n 596,632p tools/entry.py; date -u
```

```
def file_hash(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(entry_dir)
        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
            continue
        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
    return h.hexdigest()


def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > questions/chu-2014.yaml.tmp <<'E'
paper: doi:10.1016/j.visres.2014.01.008
E
rm questions/chu-2014.yaml.tmp; head -4 questions/schuck-2016.yaml questions/fritsche-2022.yaml questions/asari-2009.yaml questions/moaddab-2021.yaml; grep -n "questions" tools/*.py | head; grep -n "transcripts/.*verifier-1" attempts/*.yaml | tail -4; grep -n "by:.*[Ii]ndependent" attempts/*.yaml | sort | uniq -c | tail -3; grep -h -A4 "^verifications" attempts/{senzai,li,yuan}*.yaml | head -20
```

```
==> questions/schuck-2016.yaml <==
# Questions from attempt schuck-2016-01 (author revision after verification round 1,
# 2026-11-04) about the claims file claims/crcns-ofc-4/10.1016-j.neuron.2016.08.019.yaml, asked under
# docs/protocol.md, "Hand over for verification".
questions:

==> questions/fritsche-2022.yaml <==
questions:
- claim: fig8-no-spurious-long-term
  question: The criterion reads "no spurious adaptation effects" as every n-back ratio over 2 to
    10 (or 2 to 50) having a 95% interval that contains 1, for both stimulus sets, with a partial

==> questions/asari-2009.yaml <==
questions:
- claim: fig2-example-long-context
  question: The criterion says the example cell and probe are not identified and accepts any
    current-clamp cell with seven natural sound fragments and a probe tested after silence and

==> questions/moaddab-2021.yaml <==
# Questions from attempt moaddab-2021-01 (author revision after verifier round 1,
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; (time python tools/entry.py all entries/chu-2014) 2>&1 | tail -30; date -u
```

**Agent calls Bash**

```bash
cd  cp -n attempts/chu-2014-01.yaml $TMPDIR/w/rec0.yaml
cat > questions/chu-2014.yaml <<'E'
# Questions from attempt chu-2014-01 (author revision after verification round 1, 2026-12-22) about
# claims/chu-2014.yaml, asked under docs/protocol.md, "Hand over for verification". The verifier reported
# this as a place where the claims file misreads the paper. The claim was tested as the file has it.
questions:
- claim: fig8-od-pair-types
  asked: 2026-12-22
  question: The paper says that many significant pairs are contra-contra. The criterion asks that contra-contra
    have the most significant pairs of all pairings. Should the first part of the criterion ask for less than
    the most, for example that contra-contra pairs are a large share of the significant pairs, or is only the
    second part (slightly more contra-binocular than binocular-binocular pairs) a comparison the paper makes?
  passage: As expected from the higher number of contralateral OD cells sampled, many significant pairs are
    contra-contra, with slightly more contra-binoc pairs than binoc-binoc pairs (Fig. 8A). CP corrects for this
    sampling bias by normalizing for the number of pairs tested for each type of interaction. (Results 3.4)
  why: In M1 contra-contra pairs never have the most significant pairs, under any offset of the OD index, class
    limits or pair set (64 of 441 at the middle offset with thirds, 33 to 117 over the variants with all pairs),
    while contra-binocular pairs exceed binocular-binocular ones in every variant (151 and 114). As written, the
    criterion holds in one of its two parts, and the claim is recorded as partially reproduced (the verifier
    would say not reproduced). Under the paper's literal wording M1 would support the claim.
E
cat > $TMPDIR/w/rec.py <<'E'
import yaml,re,os
W=os.environ['TMPDIR']+'/w/'
d=yaml.safe_load(open(W+'rec0.yaml')); O={o['claim']:o for o in d['outcomes']}; old={k:o['outcome'] for k,o in O.items()}
def add(c,t): O[c]['notes']=O[c]['notes'].rstrip()+' '+t
def dev(c,t): O[c].setdefault('deviations',[]).append(t)
# outcomes changed
o=O['fig6hi-raw-peak-declines']; o['outcome']='partially_reproduced'; o['assumed']=True
o['notes']=("The correlation of the deposited raw peak height with distance over significant pairs is r = -0.058 (p = 0.22, n = 441). The sign and the size fit the paper's -0.1 (tolerance 0.05), but it is not significant in any pair set (p 0.22 to 0.31). With the raw peak recomputed from the spikes as the paper defines it, over the pairs the file marks significant, r is -0.112 (p = 0.021, n = 428), and -0.071 (p = 0.15) without same-channel pairs. With significance recomputed as well, r is -0.081 and -0.079 (p = 0.069 and 0.079) with fixed 50 ms windows, and -0.115 and -0.123 (p = 0.014 and 0.007) with shifts of up to 25 ms. Over all 2278 pairs, r is -0.076 (p = 0.0003). The effect has the paper's sign and size throughout and is significant in some variants only. Changed from not reproduced after round 1.")
o['deviations']=[x for x in o['deviations'] if not x.startswith('The deposited raw heights decide')]
dev('fig6hi-raw-peak-declines',"The deposited raw heights differ from the peak of the 1 ms correlogram of the deposited spikes, the paper's definition, so both are tested.")
dev('fig6hi-raw-peak-declines',"Assumed: an effect of the right sign and size that is significant in some variants and not in others is partial. The criterion has no rule for variants that disagree. By the deposited heights alone it would be not reproduced.")
o=O['fig6lm-cs-weak-decline']; o['outcome']='partially_reproduced'
o['notes']=("Untransformed strength falls with distance in M1 (r = -0.147, p = 0.002, n = 437), and in subsamples of 64 pairs per distance the median p is 0.019, close to the paper's 0.02. So does its rank (Spearman p = 0.013). Log strength does not significantly (r = -0.066, p = 0.17; subsamples, median p = 0.19). Over five seeds the median p in the subsamples is 0.16 to 0.19 on the log and 0.016 to 0.019 without it. The log result hangs on a tail of near-zero strengths (skewness -1.77, against 0.99 untransformed). Without those under 0.0002, where the axis of Figure 6L ends, log strength gives r = -0.103, p = 0.034, and without those under 0.0005 r = -0.193, p = 8e-05. Strengths recomputed from the spikes decline with distance either way (r = -0.22 to -0.30, p below 1e-6). Changed from not reproduced after round 1. Question for the authors: were strengths log-transformed for the p-values of Figure 6L and 6M, and were the pairs subsampled?")
o['deviations']=[x if not x.startswith('Assumed: strength is log') else "Assumed: the log and the untransformed strength are equally supported by the paper, so a decline under one of the two is partial. For the log, the paper correlates strengths on the log elsewhere (\"Pearson correlation of log spike correlation strengths\", Results, paragraph 1), calls them normal after the log (2.4.8), and draws Figure 6L on a log axis. Against it, 2.4.3 defines strength as the height itself, and the legend calls it \"correlogram peak height\" and mentions no log. The untransformed reading alone would give reproduced, the log alone not reproduced." for x in o['deviations']]
o=O['table1-od-non-significant']; o['outcome']='reproduced'; o['assumed']=True
o['notes']=("With cross-validation, OD alone has p above 0.2 for both measures under every reading of O4. The median p of the training fits is 0.35 for CP and 0.31 for CS (0.32 to 0.35 and 0.23 to 0.36 over four other seeds), the z-test of the coefficient gives 0.59 and 0.58, and that of the explained variance 0.45 and 0.37. The other pair sets agree. OD has the lowest explained variance of the five factors for both. The fit to all pairs, with about four times as many pairs as a training set, is less clear: p = 0.176 for CP and 0.120 for CS, not significant at 0.05 but below 0.2 (0.250 and 0.133 without same-channel pairs, 0.267 and 0.150 with Tag = 1). The coefficient for CS is negative (-0.14). Changed from partially reproduced after round 1, on the passage of 3.5.4 below.")
o['deviations']=[x if not x.startswith('The p-value is that of the single-factor fit') else "Assumed: the test is the one with cross-validation. 3.5.4 says that OD \"was already non-significant as a single factor upon cross-validation\". Its statement of p > 0.2 at the screening does not mention cross-validation. By the fit to all pairs the outcome would be partially reproduced." for x in o['deviations']]
# notes
add('fig1de-od-depth',"The medians by depth that Figure 1D draws for M1, read by eye, agree with the assumed sign (r = +0.86 over the seven depths) and not with the opposite one.")
add('fig1f-od-similarity-skew',"With bins of 0.1 the mode is the last bin but one (289 pairs against 278).")
add('fig9ac-cp-explained-variance',"Recomputed under the four readings of O6 it is 9.4 to 11.5%, still outside the tolerance.")
add('cs-explained-variance',"The mean is pulled down by the smallest strengths. Without those under 0.0002 it is -1.4% and without those under 0.0005 it is 5.3%. Recomputed under the four readings of O6 it is 6.7 to 7.8%. None is within the tolerance.")
add('cp-goodness-of-fit',"With significance recomputed under the four readings of O6 the fit is rejected as well (median p at most 1e-4).")
add('cs-shuffled-near-chance',"This depends on the deposited strengths. With strengths recomputed under any of the four readings of O6 (model 6.1 to 7.5%, shuffled -1.8 to -0.6% at the claim's seed, p below 0.001), or without strengths under 0.0005 (4.6 against -8.4%, p = 0.003), the model is better than the shuffled one at every seed, which the criterion would count as partially reproduced.")
add('table1-cs-single-factor-variance',"With recomputed strengths SF/phase/orientation misses 0.05 (p 0.063 to 0.071), so the outcome would be not reproduced.")
add('table1-best-predictors',"With recomputed strengths STRF ranks first for CS, and the outcome would be not reproduced. Without strengths under 0.0005 the paper's whole order holds.")
add('color-strongest-predictor',"With recomputed strengths STRF ranks first by explained variance, while the coefficients of the five-factor fit put color first and STRF second for both measures in three of the four readings of O6.")
add('cv-distance-single-factor',"With recomputed strengths distance also predicts strength (p 0.0008 to 0.005), and the outcome would be partially reproduced.")
add('fig11ef-distance-adds-nothing',"For CS the test is close to uninformative, as explained variance is negative with and without distance. The result holds for the deposited correlations. With significance and strength recomputed from the deposited spikes, the paper's test finds nothing at the claim's seed (p 0.18 to 0.57 for CS, 0.54 to 0.88 for CP), but it finds a contribution of distance to CS at one to three of the four other seeds, and in 15 to 30 of 100 redraws, against 1 of 100 with the deposited values. On shared splits distance adds 1.6 to 3.8 points to CS at every seed (p below 1e-4), and the likelihood ratio test finds it for both measures (p 0.01 or lower).")
dev('fig11ef-distance-adds-nothing',"The deposited significance and strength decide, as the authors' own values. The recomputed ones are shown because they bear on the claim.")
add('fig11ef-tunings-add',"Redrawn 100 times, the test finds 2 of 6 most often and 5 or more never, so the seed with 5 is an exception. With recomputed correlations the count is 0 to 2 at the claim's seed.")
add('fig10cd-reduced-additivity',"With recomputed correlations the combined model is not significantly lower either, at any seed.")
add('model-selection-three-factors',"With recomputed correlations distance stays in both models, and without strengths under 0.0005 it stays in that of CS. The outcome would then be not reproduced.")
add('table2-likelihood-ratio',"With recomputed correlations the five-factor model is more likely for both measures (CP p at most 0.021, CS at most 0.0003), because of distance, and the outcome would be not reproduced.")
add('table3-reduced-model-variance',"Recomputed under the four readings of O6 the three-factor model explains 9.9 to 12.3% of CP and 4.8 to 5.8% of CS.")
O['fig8-od-pair-types']['notes']=O['fig8-od-pair-types']['notes'].rstrip()+" The paper says that many significant pairs are contra-contra, not that they are the most. This is asked of a reader in questions/chu-2014.yaml."
dev('fig7-significant-fraction',"With one train jittered, the train with fewer spikes is the one jittered. The paper does not say which.")
dev('firing-rates',"The averaging is open and the readings differ. The number matches under reading (b), and a reported number that can be read in more than one way counts as reproduced when one reading matches (docs/protocol.md, Reader, step 3).")
# findings
SMALL=open(W+'finding.txt').read().strip()
F=d['findings']; f=next(x for x in F if 'log-transformed before' in x['statement']); f['statement']=f['statement'].replace("In M1 the log gives p = 0.17 and the untransformed strength p = 0.002.","In M1 the log gives p = 0.17 and the untransformed strength p = 0.002, and the log gives p = 0.03 without the strengths under 0.0002.")
F.append(dict(kind='other',about='data',severity='major',notebook='reproduce_chu_2014.ipynb',output='finding-small-strengths',statement=SMALL+" Question for the authors: were these pairs among the 404?"))
# verification
rep=open('transcripts/chu-2014/verifier-1-report.md').read(); V={}
for m in re.finditer(r'^\| ([a-z0-9-]+) \| ([^|]+) \| (.+) \|$',rep,re.M): V[m[1]]=(m[2].split(' ')[0],m[3])
assert set(V)==set(O),(set(O)^set(V))
B={int(m[1]):re.sub(r'\s+',' ',m[2].replace('**','').replace('   - ',' ')).strip() for m in re.finditer(r'^(\d+)\. (.*?)(?=^\d+\. |^\*\*Helper)',rep,re.M|re.S)}
extra={'fig6lm-cs-weak-decline':[1],'fig9ac-cp-explained-variance':[2],'cs-explained-variance':[3],'fig1de-od-depth':[4],'fig8-od-pair-types':[5],'fig11ef-distance-adds-nothing':[6],'fig11ef-tunings-add':[7],'table1-cs-single-factor-variance':[8],'double-detections':[9],'firing-rates':[10],'fig7-significant-fraction':[11]}
SENS='The notebook now repeats this on the recomputed correlations under all four readings of O6, and without strengths under 0.0002 and 0.0005 ("Other strengths and significance"). '
R={
'firing-rates':"Kept as reproduced, and the disagreement stands. The criterion lists three readings of the average, and under the protocol a reported number that can be read in more than one way is reproduced when one reading matches. That the unit set of reading (b) is incomplete is a deviation in the record. The unit with 340 spikes enters readings (a) and (c) and not (b).",
'fig6hi-raw-peak-declines':"Changed to partially reproduced. Added the raw peak recomputed by the paper's definition over the file's significant pairs, which needs no jitter. It gives r = -0.112, p = 0.021, and p = 0.15 without same-channel pairs. That a mixed result counts as partial is marked as an assumption.",
'fig6lm-cs-weak-decline':"Changed to partially reproduced. The log is no longer adopted alone, both transforms are judged, and the test is repeated without the smallest strengths. On the log it is significant once those under 0.0002 are left out.",
'fig8-od-pair-types':"Kept as partially reproduced, and the disagreement stands. The criterion joins two parts and has no rule for one of them holding. One holds in every variant, as in table2-likelihood-ratio. The wording of the criterion is asked of a reader in questions/chu-2014.yaml.",
'table1-od-non-significant':"Changed to reproduced. The paper says that OD \"was already non-significant as a single factor upon cross-validation\" (3.5.4), so the cross-validated p-values are its test. The choice is marked as an assumption, since the fit to all pairs would give partially reproduced.",
'fig1de-od-depth':"No change of outcome. The medians by depth are now compared with those of Figure 1D under both signs, and the conclusion says that the overall bias follows from the assumed sign. All eight placements of the units on the probe are now printed, and only the one used matches the channels with spike files. That no unit lies at 0.2 mm was already a deviation.",
'fig1f-od-similarity-skew':"No change of outcome. The conclusion and the notes now give the result with bins of 0.1.",
'fig2g-3g-4h-unimodal-similarities':"No change. The stray pair is in the notes.",
'fig5-similarity-declines-with-distance':"No change. The notes already say that the color slope is close to that of OD.",
'fig7-significant-fraction':"No change of outcome. That the train with fewer spikes is jittered is now stated in the notebook and as a deviation.",
'fig9ac-cp-explained-variance':"No change of outcome. "+SENS+"It is 9.4 to 11.5% with recomputed significance. The deposited values stay primary.",
'cs-explained-variance':"No change of outcome. Added the distribution of log strength, a test of its normality, the model without the smallest strengths (-1.4 and 5.3%) and the four recomputed readings (6.7 to 7.8%). The small strengths do drive the negative values. They are now a finding about the data.",
'cp-goodness-of-fit':"No change of outcome. "+SENS+"The fit is rejected in each.",
'cs-shuffled-near-chance':"No change of outcome on the deposited values. "+SENS+"It would be partially reproduced with recomputed strengths or without those under 0.0005, and the conclusion says so.",
'table1-cs-single-factor-variance':"No change of outcome. "+SENS+"It would be not reproduced with recomputed strengths.",
'table1-best-predictors':"No change of outcome. "+SENS+"The order for CS depends on the strengths used, as the notes say.",
'color-strongest-predictor':"No change of outcome. "+SENS+"By explained variance STRF ranks first with recomputed strengths, as the notes say.",
'cv-distance-single-factor':"No change of outcome. "+SENS+"With recomputed strengths distance predicts strength too, as the notes say.",
'fig11ef-distance-adds-nothing':"No change of outcome on the deposited values. The conclusion now says that the test is close to uninformative for CS. "+SENS+"With recomputed correlations distance does add to strength in some seeds and by the more sensitive tests, which the conclusion, the summary and the README now say.",
'fig11ef-tunings-add':"No change of outcome. The test is now also redrawn 100 times, and 5 or more of 6 never occurs. "+SENS+"No variant reaches 5 of 6.",
'fig10cd-reduced-additivity':"No change of outcome. "+SENS+"The combined model is not significantly lower in any variant.",
'table2-likelihood-ratio':"No change of outcome. The conclusion now says that the criterion has no rule for a partial result. "+SENS+"With recomputed correlations the test finds distance for both measures, as the notes say.",
'table3-reduced-model-variance':"No change of outcome. "+SENS,
'table3-reduced-betas':"No change. The dependence on the seed is marked (seed_sensitive) and given in the notes.",
'fig11ad-order-of-factors':"No change. The dependence on the seed is marked (seed_sensitive) and given in the notes.",
'model-selection-three-factors':"No change of outcome. "+SENS+"With recomputed correlations distance stays in the model, as the notes say.",
'table3-consistent-across-monkeys':"The M1 side is now printed and labelled with those of the two other blocked claims that have one.",
}
res=[]
for o in d['outcomes']:
    c=o['claim']; v,reason=V[c]; r={'claim':c,'agrees':v==old[c],'outcome':v}
    for b in extra.get(c,[]): reason+=f" Problem B{b}: "+re.sub(r'^\[([^\]]+)\] ',r'(\1) ',B[b])
    r['reason']=reason; r['response']=R.get(c,'No change.').strip(); res.append(r)
d['verifications']=[dict(date='2026-12-22',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed="Round 1. The executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper. The verifier read the archive's file listing and tested the helper functions on synthetic data, where it found no code errors. It did not download the data or re-run the notebook. Numbers in square brackets in its reasons are cells of that notebook. The report is transcripts/chu-2014/verifier-1-report.md.",results=res)]
# key order: verifications before findings as schema-agnostic
F=d.pop('findings'); ver=d.pop('verifications'); d['verifications']=ver; d['findings']=F
order=['claim','outcome','blocked_by','notebook','output','assumed','seed_sensitive','measured','notes','deviations']
d['outcomes']=[{k:o[k] for k in order if k in o}|{k:v for k,v in o.items() if k not in order} for o in d['outcomes']]
open('attempts/chu-2014-01.yaml','w').write(yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True))
from collections import Counter
print(Counter(o['outcome'] for o in d['outcomes']),[r['claim'] for r in res if not r['agrees']],len(F)); print({k:v[:90] for k,v in B.items()})
E
python3 $TMPDIR/w/rec.py; grep -n '—\| rather' attempts/chu-2014-01.yaml questions/chu-2014.yaml entries/chu-2014/README.md | head; git diff --stat
```

```
Tue Dec 22 07:20:59 UTC 2026
Installed kernelspec registry-chu-2014 in executed/chu-2014/.venv/share/jupyter/kernels/registry-chu-2014
0 error(s)
pass  reproduce_chu_2014.ipynb  (1115 s)

real	18m50.830s
user	29m19.135s
sys	0m5.291s
Tue Dec 22 07:39:50 UTC 2026
```

```
cp: warning: behavior of -n is non-portable and may change in future; use --update=none instead
Counter({'reproduced': 15, 'blocked': 14, 'partially_reproduced': 13, 'not_reproduced': 12}) ['firing-rates', 'fig6hi-raw-peak-declines', 'fig6lm-cs-weak-decline', 'fig8-od-pair-types', 'table1-od-non-significant'] 16
{1: '[affects a conclusion] *Log strength, [48].* The author adopts log CS for `fig6lm` and say', 2: "[affects a conclusion] *Deposited flags and strengths differ from the paper's stated metho", 3: '[affects a conclusion] *Very small strengths in the log model, `Pairs.s`, [52].* Four sign', 4: '[does not affect a conclusion] *OD sign, [29–32].* The sign is chosen so that most units a', 5: '[affects a conclusion] *Claims file, `fig8-od-pair-types`.* The paper says "many significa', 6: '[does not affect a conclusion] *Power of the main claim, [90].* The unpaired test detects ', 7: '[affects a conclusion] *Seed dependence with n = 20, [92, 94, 108].* `fig11ef-tunings-add`', 8: '[does not affect a conclusion] *O4a adopted, [4].* This is reasonable and stated. The argu', 9: '[does not affect a conclusion] *Set (c), [4, 9].* `Tag = 0` as the double-detection list i', 10: '[does not affect a conclusion] *Unit-to-cluster match, `match_units`.* The match is inferr', 11: '[does not affect a conclusion] *One-train jitter, `jitter_test`.* It always jitters the tr'}
 attempts/chu-2014-01.yaml                 | 555 +++++++++++++++++++++++++++---
 entries/chu-2014/README.md                |  16 +-
 entries/chu-2014/entry.yaml               |   2 +-
 entries/chu-2014/pvc5.py                  |   6 +-
 entries/chu-2014/reproduce_chu_2014.ipynb | 247 +++++++++++--
 5 files changed, 745 insertions(+), 81 deletions(-)
```

**Agent**

The full run passed in 18.6 minutes. Next I'm checking that the unchanged cells reproduced exactly, and that the new text matches the executed numbers.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,re
nb=json.load(open('executed/chu-2014/reproduce_chu_2014.ipynb'))
old=open('/tmp/claude-1001/nb.txt').read()
def out(c): return ''.join(''.join(o.get('text',[])) for o in c.get('outputs',[]) if o.get('output_type')=='stream')
oldlines=set(l.strip() for l in old.splitlines())
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    new=[l for l in out(c).splitlines() if l.strip() and l.strip() not in oldlines]
    if new: print(f"[{i}] {c['metadata'].get('tags')}"); print('\n'.join(x[:420] for x in new))
E
```

```
[5] ['check-unit-positions']
shanks as used , rows as used , top unit on row 1: channels with units but no spike file  1, spike files without a unit  0, channels with two units but one cluster 0
shanks as used , rows as used , top unit on row 0: channels with units but no spike file  9, spike files without a unit  8, channels with two units but one cluster 4
shanks as used , rows reversed, top unit on row 1: channels with units but no spike file 10, spike files without a unit  9, channels with two units but one cluster 4
shanks as used , rows reversed, top unit on row 0: channels with units but no spike file 10, spike files without a unit  9, channels with two units but one cluster 5
shanks reversed, rows as used , top unit on row 1: channels with units but no spike file  7, spike files without a unit  6, channels with two units but one cluster 3
shanks reversed, rows as used , top unit on row 0: channels with units but no spike file 12, spike files without a unit 11, channels with two units but one cluster 3
shanks reversed, rows reversed, top unit on row 1: channels with units but no spike file  6, spike files without a unit  5, channels with two units but one cluster 8
shanks reversed, rows reversed, top unit on row 0: channels with units but no spike file  6, spike files without a unit  5, channels with two units but one cluster 4
used here: first line; its one channel without a file is [127]
[18] ['finding-small-strengths']
pairs marked significant: 441 ; corrected height 0: 4 , under 0.0002: 14 , under 0.0005: 31 ; median height of the pairs marked not significant: 0.00076
  significant, under 0.0002        14 pairs with spikes; significant when recomputed, four jitter readings: [2, 1, 2, 2]; median raw height in the file 0.0026
  significant, 0.0002 to 0.0005    17 pairs with spikes; significant when recomputed, four jitter readings: [0, 0, 0, 0]; median raw height in the file 0.0039
  significant, 0.0005 and over    397 pairs with spikes; significant when re
[... 190 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/entry.py check entries/chu-2014; python tools/claims_check.py claims/chu-2014.yaml 2>&1 | tail -3; git status --short claims; python3 -c "
import yaml;print(yaml.safe_load(open('questions/chu-2014.yaml')))
d=yaml.safe_load(open('attempts/chu-2014-01.yaml'))
for r in d['verifications'][0]['results']:
  if r['claim'] in('firing-rates','fig6lm-cs-weak-decline','fig11ef-distance-adds-nothing','double-detections'):print(r)"; ls tests | head -30
```

```
0 error(s)
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.

{'questions': [{'claim': 'fig8-od-pair-types', 'asked': datetime.date(2026, 12, 22), 'question': 'The paper says that many significant pairs are contra-contra. The criterion asks that contra-contra have the most significant pairs of all pairings. Should the first part of the criterion ask for less than the most, for example that contra-contra pairs are a large share of the significant pairs, or is only the second part (slightly more contra-binocular than binocular-binocular pairs) a comparison the paper makes?', 'passage': 'As expected from the higher number of contralateral OD cells sampled, many significant pairs are contra-contra, with slightly more contra-binoc pairs than binoc-binoc pairs (Fig. 8A). CP corrects for this sampling bias by normalizing for the number of pairs tested for each type of interaction. (Results 3.4)', 'why': "In M1 contra-contra pairs never have the most significant pairs, under any offset of the OD index, class limits or pair set (64 of 441 at the middle offset with thirds, 33 to 117 over the variants with all pairs), while contra-binocular pairs exceed binocular-binocular ones in every variant (151 and 114). As written, the criterion holds in one of its two parts, and the claim is recorded as partially reproduced (the verifier would say not reproduced). Under the paper's literal wording M1 would support the claim."}]}
{'claim': 'double-detections', 'agrees': True, 'outcome': 'blocked', 'reason': "The paper gives only a two-monkey total. Problem B9: (does not affect a conclusion) *Set (c), [4, 9].* `Tag = 0` as the double-detection list is an assumption. The paper's rule flags none of the 59 such pairs with spikes [110]. Results barely differ from set (b).", 'response': 'No change.'}
{'claim': 'firing-rates', 'agrees': False, 'outcome': 'partially_reproduced', 'reason': "Reading (b) gi
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
W=os.environ['TMPDIR']+'/w/'
def sub(f,ps):
    s=open(f).read()
    for a,b in ps: assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
    open(f,'w').write(s)
sub(W+'finding.txt',[("and log strength is normally distributed as the paper says.","and log strength no longer differs from a normal distribution (Kolmogorov-Smirnov test, p = 0.52), as the paper says.")])
sub(W+'edit.py',[("| `cv-distance-single-factor` | reproduced | reproduced, CS p = 0.057 | partial, distance predicts CS |","| `color-strongest-predictor` | reproduced, by explained variance | reproduced, by explained variance | reproduced by the coefficients in three readings, not in the fourth; by explained variance STRF ranks first |\n| `cv-distance-single-factor` | reproduced | reproduced, CS p = 0.057 (0.024 by the z-test) | partial, distance predicts CS |"),
 ("Not repeated here:","The results of `table1-od-non-significant`, `table1-cp-single-factor-variance` and the coefficients of Table 1 do not change their outcome. Not repeated here:")])
sub(W+'rec.py',[("(median p at most 1e-4)","(median p at most 1.3e-4)"),('+"No variant reaches 5 of 6."','+"No variant reaches 5 of 6 at any of the five seeds."'),
 ("'fig1f-od-similarity-skew':\"No change of outcome.","'double-detections':\"No change. That Tag = 0 stands for the double detections was already stated as an assumption, and set (c) is one of three sets shown.\",\n'fig1f-od-similarity-skew':\"No change of outcome.")])
E
python3 $TMPDIR/w/edit.py && python3 $TMPDIR/w/rec.py && python tools/entry.py check entries/chu-2014; date -u
```

```
Counter({'reproduced': 15, 'blocked': 14, 'partially_reproduced': 13, 'not_reproduced': 12}) ['firing-rates', 'fig6hi-raw-peak-declines', 'fig6lm-cs-weak-decline', 'fig8-od-pair-types', 'table1-od-non-significant'] 16
{1: '[affects a conclusion] *Log strength, [48].* The author adopts log CS for `fig6lm` and say', 2: "[affects a conclusion] *Deposited flags and strengths differ from the paper's stated metho", 3: '[affects a conclusion] *Very small strengths in the log model, `Pairs.s`, [52].* Four sign', 4: '[does not affect a conclusion] *OD sign, [29–32].* The sign is chosen so that most units a', 5: '[affects a conclusion] *Claims file, `fig8-od-pair-types`.* The paper says "many significa', 6: '[does not affect a conclusion] *Power of the main claim, [90].* The unpaired test detects ', 7: '[affects a conclusion] *Seed dependence with n = 20, [92, 94, 108].* `fig11ef-tunings-add`', 8: '[does not affect a conclusion] *O4a adopted, [4].* This is reasonable and stated. The argu', 9: '[does not affect a conclusion] *Set (c), [4, 9].* `Tag = 0` as the double-detection list i', 10: '[does not affect a conclusion] *Unit-to-cluster match, `match_units`.* The match is inferr', 11: '[does not affect a conclusion] *One-train jitter, `jitter_test`.* It always jitters the tr'}
0 error(s)
Tue Dec 22 07:40:38 UTC 2026
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; cat > $W/e.py <<'E'
import os,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.environ['TMPDIR']+'/w/fast.py').read())
for n,(g,r_,c) in JITTER.items():
    SETS[n]=Pairs(X[at],g,c,ii,jj,67)
    print(n,[[round(float(r[k]['cp'].mean()),2) for k in (1,4)] for r in (singles("table1-cp-single-factor-variance",n,o) for o in SEEDS)], [round(float(x['cp'].mean()),2) for x in singles("table1-cp-single-factor-variance",n)])
E
$TMPDIR/v/bin/python $W/e.py
```

```
window, one train [[-1.07, -0.29], [-1.52, -0.88], [-1.35, -0.25], [-1.65, -1.11], [-2.31, -1.56]] [-4.35, -1.07, 5.55, 2.5, -0.29]
window, both [[-1.09, -0.38], [-1.39, -0.83], [-1.32, -0.36], [-1.46, -0.98], [-2.25, -1.61]] [-4.3, -1.09, 6.49, 2.25, -0.38]
+-25 ms, one train [[-0.95, -0.35], [-1.29, -0.89], [-0.99, -0.26], [-1.36, -1.08], [-1.66, -1.07]] [-3.78, -0.95, 5.66, 1.09, -0.35]
+-25 ms, both [[-1.25, -1.57], [-1.7, -2.03], [-1.51, -1.66], [-1.45, -2.15], [-2.52, -2.72]] [-4.34, -1.25, 6.25, 1.14, -1.57]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
W=os.environ['TMPDIR']+'/w/'
def sub(f,ps):
    s=open(f).read()
    for a,b in ps: assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
    open(f,'w').write(s)
sub(W+'cells/sens1.py',[('    one = np.array([logit(','    print("      EV of CP by one factor, at the seed of table1-cp-single-factor-variance:", {FACTORS[k]: round(float(x["cp"].mean()), 2) for k, x in enumerate(singles("table1-cp-single-factor-variance", s))})\n    one = np.array([logit(')])
sub(W+'edit.py',[("The results of `table1-od-non-significant`, `table1-cp-single-factor-variance` and the coefficients","The results of `table1-od-non-significant` and the coefficients"),
 ("| `table1-cs-single-factor-variance` | partial | partial |","| `table1-cp-single-factor-variance` | not reproduced | the same data | not reproduced in three readings, partial with shifts of up to 25 ms in both trains |\n| `table1-cs-single-factor-variance` | partial | partial |")])
sub(W+'rec.py',[("add('table1-cs-single-factor-variance',","add('table1-cp-single-factor-variance',\"With significance recomputed, SF/phase/orientation explains more than distance under one of the four readings of O6 (-1.25 against -1.57%, shifts of up to 25 ms in both trains), which would be partially reproduced.\")\nadd('table1-cs-single-factor-variance',"),
 ("'table1-cs-single-factor-variance':\"No change of","'table1-cp-single-factor-variance':\"No change of outcome. \"+SENS+\"One of the four readings would give partially reproduced, as the notes say.\",\n'table1-cs-single-factor-variance':\"No change of")])
E
python3 $TMPDIR/w/edit.py && python3 $TMPDIR/w/rec.py | head -1 && $TMPDIR/v/bin/python $TMPDIR/w/cells/t.py sens1 | grep "one factor"
```

```
Counter({'reproduced': 15, 'blocked': 14, 'partially_reproduced': 13, 'not_reproduced': 12}) ['firing-rates', 'fig6hi-raw-peak-declines', 'fig6lm-cs-weak-decline', 'fig8-od-pair-types', 'table1-od-non-significant'] 16
      EV of CP by one factor, at the seed of table1-cp-single-factor-variance: {'OD': -4.0, 'SF/phase/ori': -2.41, 'STRF': 4.22, 'color': 0.42, 'H distance': -2.08}
      EV of CP by one factor, at the seed of table1-cp-single-factor-variance: {'OD': -4.0, 'SF/phase/ori': -2.41, 'STRF': 4.22, 'color': 0.42, 'H distance': -2.08}
      EV of CP by one factor, at the seed of table1-cp-single-factor-variance: {'OD': -4.0, 'SF/phase/ori': -2.41, 'STRF': 4.22, 'color': 0.42, 'H distance': -2.08}
      EV of CP by one factor, at the seed of table1-cp-single-factor-variance: {'OD': -4.35, 'SF/phase/ori': -1.07, 'STRF': 5.55, 'color': 2.5, 'H distance': -0.29}
      EV of CP by one factor, at the seed of table1-cp-single-factor-variance: {'OD': -4.3, 'SF/phase/ori': -1.09, 'STRF': 6.49, 'color': 2.25, 'H distance': -0.38}
      EV of CP by one factor, at the seed of table1-cp-single-factor-variance: {'OD': -3.78, 'SF/phase/ori': -0.95, 'STRF': 5.66, 'color': 1.09, 'H distance': -0.35}
      EV of CP by one factor, at the seed of table1-cp-single-factor-variance: {'OD': -4.34, 'SF/phase/ori': -1.25, 'STRF': 6.25, 'color': 1.14, 'H distance': -1.57}
```

**Agent calls Bash**

```bash
cd  python tools/entry.py all entries/chu-2014 2>&1 | tail -8; date -u
```

**Agent calls Bash**

```bash
cd  grep -rn "chu-2014\|attempts/\*\|ATTEMPTS" tests/*.py | head -5; timeout 600 python -m pytest -q tests/test_reuse_targets.py tests/test_readme_row.py tests/test_runner.py tests/test_protocol_pin.py 2>&1 | tail -6
```

```
Installed kernelspec registry-chu-2014 in executed/chu-2014/.venv/share/jupyter/kernels/registry-chu-2014
0 error(s)
pass  reproduce_chu_2014.ipynb  (1113 s)
Tue Dec 22 08:00:38 UTC 2026
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python: No module named pytest
```

**Agent**

Final consistency pass: the outcome tables against the record, executed outputs, leftover dashes, and which files changed. The repository's tests go in parallel, in the scratch environment.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,yaml,re
d=yaml.safe_load(open('attempts/chu-2014-01.yaml')); O={o['claim']:o for o in d['outcomes']}
nb=json.load(open('executed/chu-2014/reproduce_chu_2014.ipynb')); src=[''.join(c['source']) for c in nb['cells']]
summ=next(s for s in src if s.startswith('## Summary')); readme=open('entries/chu-2014/README.md').read()
def lab(o):
    t={'reproduced':'Reproduced','partially_reproduced':'Partially reproduced','not_reproduced':'Not reproduced','blocked':'Blocked: data missing'}[o['outcome']]
    return t+(', rests on an assumption' if o.get('assumed') else '')+(', changes with the seed' if o.get('seed_sensitive') else '')
bad=[(c,n) for c,o in O.items() for n,t in (('nb',summ),('readme',readme)) if f'| `{c}` | {lab(o)} |' not in t]
print('table mismatches',bad)
res=[s for s in src if s.startswith('**Result')]; heads=[re.search(r'Result: (.*?) in M1',s)[1] for s in res]
from collections import Counter; print(Counter(heads),Counter(o['outcome'] for o in O.values()))
print('findings in summary', [f['statement'].split(' Question for')[0][:50] in summ for f in d['findings'] if f.get('about')=='data' or 'severity' in f])
err=[i for i,c in enumerate(nb['cells']) for o in c.get('outputs',[]) if o.get('output_type')=='error' or o.get('name')=='stderr']; print('errors/stderr',err)
E
git diff --no-index --stat /dev/null questions/chu-2014.yaml; git diff | grep '^+' | grep -n '—\|\brather\b'; python tools/entry.py check entries/chu-2014; git status --short | grep -v '^?? \.' ; git check-ignore executed; date -u
```

**Agent calls Bash**

```bash
cd  UV_CACHE_DIR=$TMPDIR/uvc uv venv -q $TMPDIR/tv && UV_CACHE_DIR=$TMPDIR/uvc uv pip install -q --python $TMPDIR/tv/bin/python pytest pyyaml jsonschema nbformat markdown requests; timeout 300 $TMPDIR/tv/bin/python -m pytest -q -p no:cacheprovider tests 2>&1 | tail -12; git status --short | grep -v '^?? \.'
```

```
table mismatches []
Counter({'reproduced': 15, 'partially reproduced': 13, 'not reproduced': 12}) Counter({'reproduced': 15, 'blocked': 14, 'partially_reproduced': 13, 'not_reproduced': 12})
findings in summary [True, True, True, True, True, True, True, True, True, True]
errors/stderr []
 /dev/null => questions/chu-2014.yaml | 18 ++++++++++++++++++
 1 file changed, 18 insertions(+)
0 error(s)
 M attempts/chu-2014-01.yaml
 M entries/chu-2014/README.md
 M entries/chu-2014/entry.yaml
 M entries/chu-2014/pvc5.py
 M entries/chu-2014/reproduce_chu_2014.ipynb
?? questions/chu-2014.yaml
?? scripts
executed
Tue Dec 22 08:00:54 UTC 2026
```

```
Terminated                 timeout 300 $TMPDIR/tv/bin/python -m pytest -q -p no:cacheprovider tests 2>&1 | tail -12
 M attempts/chu-2014-01.yaml
 M entries/chu-2014/README.md
 M entries/chu-2014/entry.yaml
 M entries/chu-2014/pvc5.py
 M entries/chu-2014/reproduce_chu_2014.ipynb
?? questions/chu-2014.yaml
?? scripts
```

**Agent**

The test suite hit my 5-minute limit. I'm retrying it file by file, in parallel, to get actual results.

**Agent calls Bash**

```bash
cd  ls tests/test_*.py | xargs -P4 -I{} sh -c 'timeout 100 $TMPDIR/tv/bin/python -m pytest -q -x -p no:cacheprovider {} > $TMPDIR/w/$(basename {}).log 2>&1; echo "{} exit $? $(tail -1 $TMPDIR/w/$(basename {}).log | cut -c1-150)"'; git status --short | grep -v '^?? \.'; date -u
```

```
tests/test_build_targets.py exit 0 2 passed in 0.12s
tests/test_protocol_pin.py exit 0 3 passed, 1 skipped in 0.09s
tests/test_notify.py exit 0 9 passed in 0.70s
tests/test_publish_site.py exit 0 3 passed in 0.02s
tests/test_replicates.py exit 0 5 passed in 0.03s
tests/test_readme_row.py exit 0 2 passed in 0.63s
tests/test_reuse_targets.py exit 0 1 passed in 0.05s
tests/test_run_requests.py exit 0 12 passed in 0.36s
tests/test_runner.py exit 0 27 passed in 3.11s
tests/test_intake.py exit 0 73 passed in 6.58s
tests/test_build_site.py exit 124 ................
 M attempts/chu-2014-01.yaml
 M entries/chu-2014/README.md
 M entries/chu-2014/entry.yaml
 M entries/chu-2014/pvc5.py
 M entries/chu-2014/reproduce_chu_2014.ipynb
?? questions/chu-2014.yaml
?? scripts
Tue Dec 22 08:07:40 UTC 2026
```

**Agent**

The round-1 revision is done and recorded. Three outcomes changed, and the re-run of the entry passed with 0 errors in 18.6 minutes. Of 54 claims, 15 are now reproduced, 13 partially reproduced, 12 not reproduced and 14 blocked. All results are for monkey M1 only.

## Outcomes
The verifier disagreed on five claims.

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig6hi-raw-peak-declines` | not reproduced | partial | The sign and size match. It is significant with the raw peak recomputed as the paper defines it (p = 0.021), but not with the deposited heights (p = 0.22). |
| `fig6lm-cs-weak-decline` | not reproduced | partial | The paper supports both log and untransformed strength. Only the untransformed one declines significantly. |
| `table1-od-non-significant` | partial | reproduced | Section 3.5.4 says ocular dominance was non-significant "upon cross-validation", so that is the test now judged. |
| `firing-rates` | reproduced | kept | One of the criterion's three readings matches, which the protocol counts as reproduced. |
| `fig8-od-pair-types` | partial | kept | One of the criterion's two parts holds. |

The three changed outcomes are marked as resting on an assumption. The two I kept have the disagreement recorded.

## What the added checks show
- **The paper's main claim is less secure than its outcome suggests.** With the deposited correlations, distance adds nothing beyond the tunings. With correlations recomputed from the deposited spikes, distance adds about 2 to 3 points of explained variance for correlation strength. The paper's own test detects this in 15 to 30 of 100 redraws, against 1 of 100 with the deposited values. The outcome stays reproduced on the deposited values, and the conclusion, summary and README all say this.
- **New data finding (major):** 31 pairs are marked significant although their strengths are below that of a typical non-significant pair. At most 2 of them are significant when recomputed. They cause the negative explained variance for strength.
- **Other outcomes that depend on the deposited values:** several more would change with recomputed correlations. The notebook has a table of them.
- **Low explained variance stands:** no variant reaches the paper's values for the five-factor model.

## Also added
- A check of all eight possible unit placements on the probe; only the one used matches the spike files.
- A comparison with Figure 1D that supports the assumed ocular dominance sign. I read the figure's values by eye.
- The M1 side of `table3-consistent-across-monkeys`.
- A reader question on the wording of `fig8-od-pair-types`, in `questions/chu-2014.yaml`.

## Not done
- **Six model claims not repeated on recomputed correlations:** they are listed in the notebook. The verifier had not asked for them.
- **Site-build tests unfinished:** `tests/test_build_site.py` hit my time limit with no failure shown up to then. The other ten test files passed.
- **Nothing committed:** `git status` also lists `scripts` and some dotfiles, such as `.bashrc`. I did not create them; they look like sandbox placeholders and should not be committed.

## End of run

45 turns, 67 minutes, $4.64 at API prices, result: success.
