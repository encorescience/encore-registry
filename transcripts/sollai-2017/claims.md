# sollai-2017 · claims · run 46494503578

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  grep -n "^#" docs/protocol.md | head -50; ls paper/ claims/ | head; wc -l paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 200
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 180 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-srep40353.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat papers/datasets/sollai-2017.yaml; grep -l "archive: physionet" claims/*.yaml | head -3; f=$(grep -l "archive: physionet" claims/*.yaml | head -1); sed -n 1,40p $f; ls paper/; grep -rn "kind:" claims/*.yaml | awk '{print $NF}' | sort | uniq -c
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -h -A2 "^dataset:" claims/*.yaml | grep -v dandi | sort | uniq -c | head; grep -n -i "physionet" docs/archives.md | head -20; ls tools/; grep -n "datasets\|dataset" tools/claims_check.py | head -30
```

```
32   archive: crcns
      3   archive: dryad
      1   archive: ebrains
      3   archive: figshare
      3   archive: openneuro
      1   archive: sparc
      1   id: "000003"
      1   id: "000004"
      1   id: "000006"
      1   id: "000009"
444:## PhysioNet
446:- **Datasets.** A published project on PhysioNet (`physionet.org`), the MIT
449:  `https://physionet.org/content/sleep-accel/1.0.0/` is
450:  `PHYSIONET:sleep-accel`, in folders `physionet-sleep-accel`. Most of it is
452:  from clinical studies. PhysioNet also holds software, challenges and
454:  registry's list, `targets/physionet.json`, is built from chosen slugs by
455:  `tools/build_physionet_targets.py`, which reads each project's metadata
456:  from PhysioNet's API (`https://physionet.org/api/v1/project/published/`)
460:  findings from the data, not PhysioNet's own citation (Goldberger et al.
477:  `https://physionet.org/content/<slug>/` and `/files/<slug>/` without a
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json;d=json.load(open('targets/physionet.json'))
items=d if isinstance(d,list) else d.get('targets',d)
for t in (items if isinstance(items,list) else items.values()):
    if 'unicaprop' in json.dumps(t): print(json.dumps(t,indent=1)[:3000])
E
grep -h -B1 -A3 "^dataset:" claims/*.yaml | grep -A3 "crcns" | head -5; sed -n 1,60p tools/claims_check.py
```

```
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
 ],
 "resource_type": "Database",
 "access_policy": "Open",
 "dua": null,
 "published": "2017-07-19",
 "license": "Open Data Commons Attribution License v1.0",
 "description": "The UniCA ElectroTastegram Database (PROP) contains 39 differential biopotential measurements recorded from the tongues of as many healthy voluntary human subjects (16 males, 23 females, equally divided into the three PROP taster status classes), during a stimulation with 30uL, 3.2 mmol/L solution of 6-n-propylthiouracil (PROP).",
 "asset_count": 79,
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:5000])"
```

```
{
 "$schema": "https://json-schema.org/draft/2020-12/schema",
 "title": "Claims proposed for one target (a dataset and one of its papers)",
 "description": "Draft. To be revised after the pilot.",
 "type": "object",
 "additionalProperties": false,
 "required": [
  "schema_version",
  "paper",
  "claims"
 ],
 "properties": {
  "schema_version": {
   "const": 2
  },
  "dataset": {
   "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
   "type": "object",
   "additionalProperties": false,
   "required": [
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[5000:])"
```

```
`: the archive and the pinned identifier of the data, e.g. 'PRIDE PXD012345' or 'Zenodo doi:10.5281/zenodo.123'.",
      "type": "string",
      "minLength": 1
     },
     "datasets": {
      "description": "Only when the paper is tested on more than one dataset: the folder names of those this claim rests on.",
      "type": "array",
      "items": {
       "type": "string"
      },
      "minItems": 1
     }
    },
    "allOf": [
     {
      "not": {
       "required": [
        "quote",
        "inferred"
       ]
[... 186 more lines not kept]
```

**Agent**

No code is linked from the paper (data "available on request"; analysis in Matlab, Clampfit and STATISTICA). Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/sollai-2017.yaml",
 "content": "# Claims for Sollai, Melis, Pani, Cosseddu, Usai, Crnjar, Bonfiglio & Tomassini Barbarossa\n# (2017), Sci. Rep. 7, 40353, doi:10.1038/srep40353, tested on PHYSIONET:unicaprop.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-11-30, protocol pilot-20 as stated in docs/protocol.md.\n#\n# Text read: the version of record as served by Europe PMC (PMC5225483, open access JATS),\n# main text, figure legends, Table 1 and Methods. The supplementary file is not in the text;\n# it holds Supplementary Fig. 1 (responses to other taste qualities, cited only in the\n# Discussion) and Supplemental Table 1 (the three-way ANOVA that documents the taster groups,\n# Methods, PROP Taster Status). No claim below rests on either. The paper links no code; the\n# analysis was done in Matlab, Clampfit 10.0 and STATISTICA 7, and the data are \"available\n# from the corresponding author upon request\".\n#\n# Data the paper used. 45 non-smoking Caucasian volunteers from Sardinia (17 males, 28\n# females, age 28.6 +/- 0.86 years); 2 were excluded for inconsistent taster classification,\n# leaving 43 (13 non-tasters, 15 medium tasters, 15 super-tasters; TAS2R38 genotypes 7\n# PAV/PAV, 25 PAV/AVI, 11 AVI/AVI). Two sessions on consecutive days. Session 1, PROP taster\n# status by the three-solution test (PROP 0.032, 0.32, 3.2 mM against NaCl, rated on the\n# Labeled Magnitude Scale) checked with the impregnated paper screening test, and saliva for\n# genotyping. Session 2, one ElectroTastegram (ETG) recording per subject, differential\n# between a silver ball electrode under the tongue and a silver film electrode on the dorsal\n# tongue tip with a 6 mm hole, ground on the left cheek, Porti7 AUX channel, sampled at 2048\n# Hz; 60 s per recording (15 s baseline, 15 s PROP stimulation with a 6 mm paper disk holding\n# 30 uL of 3.2 mM PROP, 30 s after); the subject's LMS rating of the bitterness of that\n# stimulation; and the density of fungiform papillae (per cm2) in the same 6 mm area. In 30\n# subjects the PROP stimulation followed two controls of 15 s each (dry disk, disk with 30 uL\n# spring water), at least 15 s apart. Measured variables per subject are the depolarization\n# amplitude (mV), the maximum absolute first derivative of a two-exponential fit (mV/s), the\n# amplitude and depolarization rate at 2.5, 5, 10 and 15 s, papilla density, bitterness\n# rating, taster group and genotype. The archive's description of PHYSIONET:unicaprop names\n# 39 recordings (16 males, 23 females, equally divided into the three taster classes) during\n# stimulation with 30 uL of 3.2 mM PROP; the paper reports 43. The expected values below are\n# the paper's, for its 43 subjects.\n#\n# Method details fixed by the paper and used in every criterion (Methods, Electrophysiological\n# recordings from the tongue, last paragraph, and Statistical analyses). Signal low-pass\n# filtered with an 86th-order linear-phase equiripple FIR filter, cut off at 6 Hz. A sum of\n# two exponentials, f(t) = a exp(bt) + c exp(dt), fitted from the beginning of depolarization\n# over the next 15 s; the maximum absolute value of its first derivative is the index of\n# depolarization rate (mV/s). The maximum amplitude, and the amplitude at 2.5, 5, 10 and 15 s\n# after PROP application, read from the waveform; the depolarization rate (mV/s) at those\n# times then calculated from them. Correlations are linear correlation (Pearson r). Group\n# comparisons are one-way ANOVA (taster status or genotype, 3 groups) with Newman-Keuls post\n# hoc tests, or Duncan's test where variances were not homogeneous; time courses are repeated\n# measures ANOVA (group by time, 4 times) with a Greenhouse-Geisser or Huynh-Feldt correction\n# where sphericity failed. P <= 0.05 is significant.\n#\n# Details the paper leaves open, named here once and used by the criteria below.\n# (O1) Filter design. The band edges and weights of the equiripple filter, and whether it is\n#   run forward only or forward and backward, are not given. A forward-only linear-phase\n#   filter of order 86 delays the signal by 43 samples (21 ms), so this cannot change the\n#   outcome; use a standard design (pass band to 6 Hz) and say so.\n# (O2) Time zero. The fit starts at \"the beginning of depolarization\", and the 2.5 to 15 s\n#   values are taken \"from the application of PROP stimulation\". Readings are (a) both from\n#   the stimulus application, 15 s into the 60 s recording; (b) both from the onset of the\n#   negative deflection after stimulus application, found in the filtered signal; (c) the fit\n#   from (b) and the time points from (a), as the text words them. No onset rule is given.\n# (O3) Amplitude baseline and window. Readings are (a) the most negative filtered value\n#   within the 15 s of stimulation, relative to the mean of the 15 s baseline; (b) the same\n#   relative to the value at time zero; (c) as (a) over the 45 s after stimulus application.\n#   Amplitude is reported as a positive number of mV for a negative-going potential.\n# (O4) Depolarization rate at 2.5, 5, 10 and 15 s. The Methods say only that it \"was then\n#   calculated\" from the values at those times. Readings are (a) the amplitude at t divided\n#   by t (mean rate from time zero); (b) the change in amplitude since the previous time point\n#   divided by the interval (0 to 2.5, 2.5 to 5, 5 to 10, 10 to 15 s); (c) the first\n#   derivative of the two-exponential fit at t.\n# (O5) Sphericity correction. The paper applied a Greenhouse-Geisser \"or\" Huynh-Feldt\n#   correction without saying which for which test; both are readings. The reported degrees\n#   of freedom (for example F 2.55,51.06) fit the group by time interaction of a 3 group by 4\n#   time design on 43 subjects (6 and 120 degrees of freedom times epsilon), so the reported F\n#   is read as that interaction.\n# (O6) Bitterness rating in Figure 1. Readings are (a) the rating given to the 3.2 mM paper\n#   disk during the ETG recording (Methods, PROP taste stimulations); (b) the rating of the\n#   3.2 mM solution in the three-solution test of session 1. For Figure 4, the Discussion\n#   (\"intensity of the perceived PROP bitterness during stimulation\") supports (a); (b) is\n#   a variant there.\n# (O7) Fisher's method in Genepop 4.0 for Table 1. Readings are (a) Genepop's exact test of\n#   genotypic or genic differentiation between groups (Markov chain, default settings); (b)\n#   Fisher's exact test on the group by genotype (or haplotype) contingency table.\nschema_version: 2\npaper: doi:10.1038/srep40353\nclaims:\n- id: subject-groups\n  statement: Of the 43 subjects analysed, 13 were PROP non-tasters, 15 medium tasters and 15\n    super-tasters; 2 of the 45 recruited were excluded because the two classification tests\n    disagreed.\n  source: Methods, PROP Taster Status, paragraphs 1 and 3\n  quote: Based on their taster group assignments, 13 of subjects were classified as non-taster\n    (30.23%), 15 were medium taster (34.88%) and 15 were super-taster (34.88%)\n  expected:\n  - quantity: non-tasters\n    value: 13\n    tolerance: 1.3\n  - quantity: medium tasters\n    value: 15\n    tolerance: 1.5\n  - quantity: super-tasters\n    value: 15\n    tolerance: 1.5\n- id: genotype-counts\n  statement: Genotyping at the three TAS2R38 SNPs found 7 PAV/PAV homozygotes, 25 heterozygotes\n    and 11 AVI/AVI homozygotes.\n  source: Results, PROP genotyping and phenotyping, paragraph 1\n  quote: Molecular analysis at the three single nucleotide polymorphisms (SNPs) of the TAS2R38\n    locus identified 7 subjects who were PAV homozygous, 25 were heterozygous, and 11 were AVI\n    homozygous\n  expected:\n  - quantity: PAV/PAV subjects\n    value: 7\n    tolerance: 0.7\n  - quantity: PAV/AVI subjects\n    value: 25\n    tolerance: 2.5\n  - quantity: AVI/AVI subjects\n    value: 11\n    tolerance: 1.1\n- id: fig1-bitterness-by-genotype\n  statement: PROP bitterness ratings (3.2 mM) differ with TAS2R38 genotype and are lower in\n    AVI/AVI subjects than in PAV/PAV or PAV/AVI subjects.\n  source: Results, PROP genotyping and phenotyping, paragraph 1; Figure 1\n  quote: PROP bitterness intensity ratings (3.2 mM) were strongly associated with TAS2R38\n    genotypes ( F 2,40 = 11.294; P = 0.00014) ( Fig. 1 ). PROP bitterness ratings were lower in\n    individuals with AVI/AVI genotype than in individuals with PAV/PAV or PAV/AVI genotype ( P <\n    0.0016; Newman-Keuls test)\n  statistics:\n  - about: effect of genotype on bitterness rating\n    test: one-way ANOVA\n    statistic: F(2, 40) = 11.294\n    p: 0.00014\n    n: 7 PAV/PAV, 25 PAV/AVI and 11 AVI/AVI subjects\n  - about: AVI/AVI against PAV/PAV and against PAV/AVI\n    test: Newman-Keuls post hoc test\n    p: 0.0016\n    p_relation: \"<\"\n  expected:\n  - quantity: one-way ANOVA F, bitterness rating by genotype\n    value: 11.294\n    tolerance: 1.129\n  criterion: One-way ANOVA of the bitterness rating on genotype (3 groups), then Newman-Keuls\n    post hoc tests (Methods, Statistical analyses). The rating is read as in (O6), readings (a)\n    and (b). Reproduced when, under one reading, the ANOVA has P <= 0.05 with F within\n    tolerance and AVI/AVI is lower than each of the other two groups at P <= 0.05.\n- id: fig1-pav-homo-het-no-difference\n  statement: Bitterness ratings do not differ between PAV/PAV and PAV/AVI subjects.\n  source: Results, PROP genotyping and phenotyping, paragraph 1; Figure 1\n  quote: No differences in bitterness intensity ratings between PAV/PAV and PAV/AVI subjects\n    were found ( P > 0.05)\n  statistics:\n  - test: Newman-Keuls post hoc test\n    p: 0.05\n    p_relation: \">\"\n  depends_on:\n  - fig1-bitterness-by-genotype\n  criterion: A claim of absence, judged on the paper's test, the Newman-Keuls comparison of\n    PAV/PAV against PAV/AVI after the one-way ANOVA of fig1-bitterness-by-genotype, at P <=\n    0.05. Reproduced when that comparison is not significant; not reproduced when it is. The\n    difference of group means is reported either way, for the rating of (O6a), with (O6b) as\n    a variant.\n- id: table1-genotype-by-taster\n  statement: Taster groups differ in TAS2R38 genotype distribution and haplotype frequency.\n  source: Results, PROP genotyping and phenotyping, paragraph 1; Table 1\n  quote: PROP taster groups differed statistically on the basis of their genotype distribution\n    and haplotype frequency ( χ 2 > 50.00; P < 1.00e-008; Fisher’s test) ( Table 1 )\n  statistics:\n  - test: Fisher's method (Genepop 4.0)\n    statistic: chi2 > 50.00\n    p: 1.0e-8\n    p_relation: \"<\"\n    n: 43 subjects\n  criterion: Fisher's method in Genepop 4.0 (Methods, Statistical analyses), read as in (O7),\n    on genotype distribution and on haplotype frequency across the three taster groups.\n    Reproduced when, under one reading, both tests give P <= 0.05.\n- id: table1-frequencies\n  statement: Super-tasters are 40% PAV/PAV and 60% PAV/AVI with 70% PAV haplotypes; medium\n    tasters are 93.33% PAV/AVI; non-tasters are 84.62% AVI/AVI with 92.31% AVI haplotypes.\n  source: Results, PROP genotyping and phenotyping, paragraph 1; Table 1\n  quote: PROP super-taster subjects had a high frequency of PAV/PAV and PAV/AVI diplotypes, (40%\n    and 60%, respectively), and PAV haplotype (70%), medium taster had a very high frequency of\n    PAV/AVI diplotype (93.33%), whereas non-tasters had a very high frequency of AVI/AVI\n    diplotype (84.62%) and AVI haplotype (92.31%)\n  expected:\n  - quantity: super-tasters with PAV/PAV\n    value: 40.0\n    tolerance: 4.0\n    unit: percent\n  - quantity: super-tasters with PAV/AVI\n    value: 60.0\n    tolerance: 6.0\n    unit: percent\n  - quantity: PAV haplotype frequency in super-tasters\n    value: 70.0\n    tolerance: 7.0\n    unit: percent\n  - quantity: medium tasters with PAV/AVI\n    value: 93.33\n    tolerance: 9.33\n    unit: percent\n  - quantity: non-tasters with AVI/AVI\n    value: 84.62\n    tolerance: 8.46\n    unit: percent\n  - quantity: AVI haplotype frequency in non-tasters\n    value: 92.31\n    tolerance: 9.23\n    unit: percent\n- id: table1-pairwise-only-nontasters\n  statement: In pairwise comparisons of genotype distribution and haplotype frequency, only\n    non-tasters differ from the other groups; super-tasters and medium tasters do not differ.\n  source: Results, PROP genotyping and phenotyping, paragraph 1; Table 1\n  quote: Pairwise comparisons discriminated only non-tasters from the other groups on the basis\n    of their genotype distribution and haplotype frequency (χ 2 > 15.804; P < 0.00037; Fisher’s\n    test)\n  statistics:\n  - about: non-tasters against super-tasters and against medium tasters\n    test: Fisher's method (Genepop 4.0)\n    statistic: chi2 > 15.804\n    p: 0.00037\n    p_relation: \"<\"\n  depends_on:\n  - table1-genotype-by-taster\n  criterion: Pairwise Fisher's method tests (O7) on genotype distribution and on haplotype\n    frequency. Reproduced when non-tasters differ from super-tasters and from medium tasters\n    at P <= 0.05 in both, and super-tasters against medium tasters is not significant at P <=\n    0.05 in either (a claim of absence for that pair, judged on the same test). The P values\n    of every pair are reported. Under reading (O7a) or (O7b) as the outcome matches.\n- id: fig2-papillae-by-taster\n  statement: Fungiform papilla density differs with taster status, super-tasters higher than\n    medium tasters, who are higher than non-tasters.\n  source: Results, PROP genotyping and phenotyping, paragraph 1; Figure 2\n  quote: Density of fungiform papillae varied with PROP taster status or TAS2R38 polymorphisms (\n    F 2,40 = 29.447; P < 0.00001 ... Super-tasters showed a higher density than medium taster,\n    who had higher values than non-tasters ( P < 0.0012; Newman-Keuls test)\n  statistics:\n  - about: effect of taster status on papilla density\n    test: one-way ANOVA\n    statistic: F(2, 40) = 29.447\n    p: 0.00001\n    p_relation: \"<\"\n    n: 15 super-tasters, 15 medium tasters, 13 non-tasters\n  - about: super-tasters against medium tasters, and medium tasters against non-tasters\n    test: Newman-Keuls post hoc test\n    p: 0.0012\n    p_relation: \"<\"\n  expected:\n  - quantity: one-way ANOVA F, papilla density by taster status\n    value: 29.447\n    tolerance: 2.945\n  criterion: One-way ANOVA of papilla density on taster status, then Newman-Keuls post hoc tests\n    (Methods, Statistical analyses). Reproduced when the ANOVA has P <= 0.05 with F within\n    tolerance and the post hoc tests give super-tasters > medium tasters > non-tasters, each\n    step at P <= 0.05.\n- id: fig2-papillae-by-genotype\n  statement: Fungiform papilla density differs with TAS2R38 genotype, PAV/PAV and PAV/AVI\n    subjects both higher than AVI/AVI subjects.\n  source: Results, PROP genotyping and phenotyping, paragraph 1; Figure 2\n  quote: or F 2,40 = 8.842; P = 0.0007) ( Fig. 2 ) ... No differences in density of fungiform\n    papillae were found between PAV/PAV or PAV/AVI subjects, and both showed values higher than\n    subjects with AVI/AVI genotype ( P < 0.004; Newman-Keuls test)\n  statistics:\n  - about: effect of genotype on papilla density\n    test: one-way ANOVA\n    statistic: F(2, 40) = 8.842\n    p: 0.0007\n    n: 7 PAV/PAV, 25 PAV/AVI and 11 AVI/AVI subjects\n  - about: PAV/PAV and PAV/AVI each against AVI/AVI\n    test: Newman-Keuls post hoc test\n    p: 0.004\n    p_relation: \"<\"\n  expected:\n  - quantity: one-way ANOVA F, papilla density by genotype\n    value: 8.842\n    tolerance: 0.884\n  criterion: One-way ANOVA of papilla density on genotype, then Newman-Keuls post hoc tests.\n    Reproduced when the ANOVA has P <= 0.05 with F within tolerance and both PAV/PAV and\n    PAV/AVI exceed AVI/AVI at P <= 0.05.\n- id: fig2-papillae-pav-no-difference\n  statement: Fungiform papilla density does not differ between PAV/PAV and PAV/AVI subjects.\n  source: Results, PROP genotyping and phenotyping, paragraph 1; Figure 2\n  quote: No differences in density of fungiform papillae were found between PAV/PAV or PAV/AVI\n    subjects\n  depends_on:\n  - fig2-papillae-by-genotype\n  criterion: A claim of absence, judged on the paper's test, the Newman-Keuls comparison of\n    PAV/PAV against PAV/AVI after the one-way ANOVA of fig2-papillae-by-genotype, at P <= 0.05.\n    Reproduced when not significant, not reproduced when significant; the difference of means\n    is reported either way.\n- id: fig3-negative-monophasic\n  statement: PROP stimulation evokes negative monophasic potentials, a fast initial\n    depolarization followed by a slow decline that continues for the whole 15 s of\n    stimulation, with amplitude and rate varying widely between subjects.\n  source: Results, Bioelectrical potentials and parameters defining PROP taste sensitivity,\n    paragraph 1; Figure 3a and 3b\n  quote: The waveform analysis of the recorded signals showed that PROP stimulation evoked\n    negative monophasic potentials, characterized by a fast initial depolarization followed by\n    a slow decline, which continued for the entire duration of the stimulation\n  criterion: The paper gives no test; the waveform analysis was \"performed for all participants\"\n    (Figure 3 legend). Signals filtered and amplitudes measured as in the opening comment,\n    with (O1) to (O3). Read \"slow decline\" as the potential continuing to fall more slowly, as\n    Figure 6 shows (amplitude growing to 10 or 15 s, rate falling). Reproduced when, under\n    one reading of (O2) and (O3), every recording has a negative deflection after PROP\n    application, and across subjects the mean amplitude at 15 s exceeds that at 2.5 s while\n    the mean depolarization rate (O4, any reading) at 2.5 s exceeds that at 15 s. The number\n    of recordings without a negative deflection is reported.\n- id: fig3-amplitude-range\n  statement: Depolarization amplitude ranges from 5.8 mV, in a non-taster, to 138.3 mV, in a\n    super-taster homozygous for PAV.\n  source: Results, Bioelectrical potentials and parameters defining PROP taste sensitivity,\n    paragraphs 1 and 2\n  quote: The amplitude values varied from 5.8 mV (measured in a non-taster subject) to 138.3 mV\n    (determined in a super-taster subject)\n  expected:\n  - quantity: smallest depolarization amplitude\n    value: 5.8\n    tolerance: 0.58\n    unit: mV\n  - quantity: largest depolarization amplitude\n    value: 138.3\n    tolerance: 13.83\n    unit: mV\n  criterion: Amplitude as in (O3), every reading. Reproduced when, under one reading, the\n    smallest and largest amplitudes over subjects are within tolerance, the smallest in a\n    non-taster and the largest in a super-taster (and PAV/PAV, where genotype is known).\n- id: fig3c-representative-derivatives\n  statement: In the representative super-taster, medium taster and non-taster of Figure 3, the\n    maximum of the first derivative of the fitted response is 130, 56 and 21 mV/s.\n  source: Results, Bioelectrical potentials and parameters defining PROP taste sensitivity,\n    paragraph 1; Figure 3c\n  quote: the maximum value of the first derivative (indicated by arrows in Fig. 3c ),\n    corresponding to 130, 56 and 21 mV/s in the super-taster, medium taster and non-taster\n    respectively\n  expected:\n  - quantity: maximum first derivative, representative super-taster\n    value: 130\n    tolerance: 13\n    unit: mV/s\n  - quantity: maximum first derivative, representative medium taster\n    value: 56\n    tolerance: 5.6\n    unit: mV/s\n  - quantity: maximum first derivative, representative non-taster\n    value: 21\n    tolerance: 2.1\n    unit: mV/s\n  criterion: Two-exponential fit over 15 s from time zero (O2) and maximum absolute first\n    derivative, as in the Methods. The paper does not identify the representative subjects.\n    Reproduced when, under one reading of (O2), each taster group has at least one subject\n    whose value is within tolerance of its group's reported value. The group ranges are\n    reported.\n- id: fig3e-controls\n  statement: The negative potential is not evoked by the two controls; a dry paper disk\n    produces no potential change and a disk with spring water a small positive change.\n  source: Results, Bioelectrical potentials and parameters defining PROP taste sensitivity,\n    paragraph 1; Figure 3e; Methods, PROP taste stimulations, paragraph 2\n  quote: The typical negative monophasic potential variation that we found in response to PROP\n    stimulation was not evoked by the two control stimulations ( Fig. 3e ). Control 1 (dry paper\n    disk) produced no potential changes, while Control 2 (paper disk impregnated with spring\n    water) evoked a small positive potential variation\n  criterion: The paper reports no test; the control sequence was run in 30 subjects. For each\n    stimulus of the sequence, the change of the filtered signal over its 15 s relative to the\n    mean of the preceding 15 s (window reading (O3a), with (O3b) as a variant). Reproduced\n    when, over the subjects with control recordings, the median change is negative for PROP,\n    not negative for either control, and positive for control 2, and no control evokes a\n    negative deflection as large as the PROP response of the same subject. Not testable\n    when the dataset holds no control recordings.\n- id: fig4a-amplitude-vs-papillae\n  statement: Depolarization amplitude is linearly correlated with fungiform papilla density (r\n    = 0.504).\n  source: Figure 4a; Results, Bioelectrical potentials and parameters defining PROP taste\n    sensitivity, paragraph 2\n  quote: The amplitude of signals was linearly correlated with density of fungiform papillae ( r\n    = 0.504; P = 0.00057) ( Fig. 4a )\n  statistics:\n  - test: linear correlation\n    statistic: r = 0.504\n    p: 0.00057\n    n: 43 participants\n  expected:\n  - quantity: Pearson r, amplitude against papilla density\n    value: 0.504\n    tolerance: 0.0504\n  criterion: Pearson correlation across subjects, amplitude as in (O3), every reading.\n    Reproduced when, under one reading, r is within tolerance and P <= 0.05.\n- id: fig4b-amplitude-vs-bitterness\n  statement: Depolarization amplitude is linearly correlated with the intensity of perceived\n    PROP bitterness (r = 0.741).\n  source: Figure 4b; Results, Bioelectrical potentials and parameters defining PROP taste\n    sensitivity, paragraph 2\n  quote: and with intensity of perceived bitterness ( r = 0.741; P < 0.00001) ( Fig. 4b )\n  statistics:\n  - test: linear correlation\n    statistic: r = 0.741\n    p: 0.00001\n    p_relation: \"<\"\n    n: 43 participants\n  expected:\n  - quantity: Pearson r, amplitude against bitterness rating\n    value: 0.741\n    tolerance: 0.0741\n  criterion: Pearson correlation across subjects, amplitude as in (O3) and the rating of\n    (O6a), with (O6b) as a variant. Reproduced when, under one reading of (O3), r is within\n    tolerance and P <= 0.05.\n- id: fig4c-derivative-vs-papillae\n  statement: The maximum of the first derivative is linearly correlated with fungiform papilla\n    density (r = 0.518).\n  source: Figure 4c; Results, Bioelectrical potentials and parameters defining PROP taste\n    sensitivity, paragraph 2\n  quote: maximum value of the first derivative vs. papilla density r = 0.518; P = 0.00037\n  statistics:\n  - test: linear correlation\n    statistic: r = 0.518\n    p: 0.00037\n    n: 43 participants\n  expected:\n  - quantity: Pearson r, maximum first derivative against papilla density\n    value: 0.518\n    tolerance: 0.0518\n  criterion: Pearson correlation across subjects, maximum absolute derivative of the\n    two-exponential fit with time zero as in (O2). Reproduced when, under one reading, r is\n    within tolerance and P <= 0.05.\n- id: fig4d-derivative-vs-bitterness\n  statement: The maximum of the first derivative is linearly correlated with the intensity of\n    perceived PROP bitterness (r = 0.511).\n  source: Figure 4d; Results, Bioelectrical potentials and parameters defining PROP taste\n    sensitivity, paragraph 2\n  quote: Relationship between the maximum value of the first derivative and intensity of\n    perceived PROP bitterness ( r = 0.511; P = 0.00053)\n  statistics:\n  - test: linear correlation\n    statistic: r = 0.511\n    p: 0.00053\n    n: 43 participants\n  expected:\n  - quantity: Pearson r, maximum first derivative against bitterness rating\n    value: 0.511\n    tolerance: 0.0511\n  criterion: Pearson correlation across subjects, maximum derivative as in fig4c with (O2),\n    and the rating of (O6a), with (O6b) as a variant. Reproduced when, under one reading of\n    (O2), r is within tolerance and P <= 0.05.\n- id: fig5a-amplitude-by-taster\n  statement: Depolarization amplitude differs with taster status, non-tasters lower than medium\n    tasters, who are lower than super-tasters.\n  source: Results, Bioelectrical potentials and parameters defining PROP taste sensitivity,\n    paragraph 3; Figure 5a\n  quote: Post-hoc comparisons showed that the values of signal amplitude determined in\n    non-tasters were lower than those of medium tasters ( P = 0.0072; Newman-Keuls test) who\n    gave in turn lower values than super-tasters ( P = 0.02776; Newman-Keuls test)\n  statistics:\n  - about: effect of taster status on amplitude\n    test: one-way ANOVA\n    statistic: F(2, 40) = 12.836\n    p: 0.00005\n    n: 15 super-tasters, 15 medium tasters, 13 non-tasters\n  - about: non-tasters against medium tasters\n    test: Newman-Keuls post hoc test\n    p: 0.0072\n  - about: medium tasters against super-tasters\n    test: Newman-Keuls post hoc test\n    p: 0.02776\n  expected:\n  - quantity: one-way ANOVA F, amplitude by taster status\n    value: 12.836\n    tolerance: 1.284\n  criterion: One-way ANOVA of amplitude (O3, every reading) on taster status, then\n    Newman-Keuls tests (Duncan's test if variances are not homogeneous, as the Methods say).\n    Reproduced when, under one reading, the ANOVA has P <= 0.05 with F within tolerance and\n    non-tasters < medium tasters < super-tasters, each step at P <= 0.05.\n- id: fig5a-amplitude-by-genotype\n  statement: Depolarization amplitude differs with TAS2R38 genotype, AVI/AVI subjects lower\n    than PAV/PAV or PAV/AVI subjects.\n  source: Results, Bioelectrical potentials and parameters defining PROP taste sensitivity,\n    paragraph 3; Figure 5a\n  quote: and the values of AVI/AVI subjects were lower than those of PAV/PAV or PAV/AVI subjects\n    ( P < 0.0128; Newman-Keuls test) ( Fig. 5a )\n  statistics:\n  - about: effect of genotype on amplitude\n    test: one-way ANOVA\n    statistic: F(2, 40) = 7.552\n    p: 0.00165\n    n: 7 PAV/PAV, 25 PAV/AVI and 11 AVI/AVI subjects\n  - about: AVI/AVI against PAV/PAV and against PAV/AVI\n    test: Newman-Keuls post hoc test\n    p: 0.0128\n    p_relation: \"<\"\n  expected:\n  - quantity: one-way ANOVA F, amplitude by genotype\n    value: 7.552\n    tolerance: 0.755\n  criterion: One-way ANOVA of amplitude (O3, every reading) on genotype, then Newman-Keuls\n    tests. Reproduced when, under one reading, the ANOVA has P <= 0.05 with F within tolerance\n    and AVI/AVI is lower than each other group at P <= 0.05.\n- id: fig5b-derivative-by-taster\n  statement: The maximum of the first derivative differs with taster status and is lower in\n    non-tasters than in super-tasters.\n  source: Results, Bioelectrical potentials and parameters defining PROP taste sensitivity,\n    paragraph 3; Figure 5b\n  quote: post-hoc comparisons showed that the maximum values of the derivative determined in\n    non-tasters or AVI/AVI subjects were lower than those of super-tasters ( P = 0.00049;\n    Duncan’s test)\n  statistics:\n  - about: effect of taster status on maximum derivative\n    test: one-way ANOVA\n    statistic: F(2, 40) = 7.6284\n    p: 0.00156\n    n: 15 super-tasters, 15 medium tasters, 13 non-tasters\n  - about: non-tasters against super-tasters\n    test: Duncan's test\n    p: 0.00049\n  expected:\n  - quantity: one-way ANOVA F, maximum derivative by taster status\n    value: 7.6284\n    tolerance: 0.763\n  criterion: One-way ANOVA of the maximum absolute derivative (O2, every reading) on taster\n    status, then Duncan's test, which the paper used here because variances were not\n    homogeneous (Figure 5 legend); Newman-Keuls is shown as a variant. Reproduced when, under\n    one reading, the ANOVA has P <= 0.05 with F within tolerance and non-tasters are lower\n    than super-tasters at P <= 0.05.\n- id: fig5b-derivative-by-genotype\n  statement: The maximum of the first derivative differs with TAS2R38 genotype and is lower in\n    AVI/AVI subjects than in subjects with at least one PAV variant.\n  source: Results, Bioelectrical potentials and parameters defining PROP taste sensitivity,\n    paragraph 3; Figure 5b\n  quote: or subjects with at least one taster variant in TAS2R38 (P ≤ 0.0317; Newman-Keuls test),\n    respectively ( Fig. 5b )\n  statistics:\n  - about: effect of genotype on maximum derivative\n    test: one-way ANOVA\n    statistic: F(2, 40) = 3.699\n    p: 0.0333\n    n: 7 PAV/PAV, 25 PAV/AVI and 11 AVI/AVI subjects\n  - about: AVI/AVI against PAV/PAV and against PAV/AVI\n    test: Newman-Keuls post hoc test\n    p: 0.0317\n    p_relation: \"<=\"\n  expected:\n  - quantity: one-way ANOVA F, maximum derivative by genotype\n    value: 3.699\n    tolerance: 0.370\n  criterion: One-way ANOVA of the maximum absolute derivative (O2, every reading) on genotype,\n    then Newman-Keuls tests. Reproduced when, under one reading, the ANOVA has P <= 0.05 with\n    F within tolerance and AVI/AVI is lower than each other group at P <= 0.05.\n- id: fig6a-amplitude-time-taster-parallel\n  statement: Over 2.5 to 15 s of stimulation, the amplitude time courses of the taster groups\n    run in parallel, shifted to larger values with taster status, with no significant group by\n    time interaction.\n  source: Results, Bioelectrical potentials and parameters defining PROP taste sensitivity,\n    paragraph 4; Figure 6a\n  quote: Repeated measures ANOVA revealed that the time course of the depolarization amplitude\n    showed a parallel shift toward proportionally increased values according to the taster\n    group of subjects ( F 2.5,50 = 1.8388; P = 0.161)\n  statistics:\n  - about: taster group by time interaction, amplitude\n    test: repeated measures ANOVA\n    statistic: F(2.5, 50) = 1.8388\n    p: 0.161\n    corrected: Greenhouse-Geisser or Huynh-Feldt (sphericity)\n  criterion: A claim of absence, judged on the paper's test, the repeated measures ANOVA of\n    amplitude at 2.5, 5, 10 and 15 s (O2, O3) with taster group between subjects, its group by\n    time interaction (O5) corrected for sphericity, at P <= 0.05. Reproduced when the\n    interaction is not significant, not reproduced when it is; under both corrections of (O5),\n    with the F, the group means at each time and the group main effect reported.\n- id: fig6a-amplitude-time-genotype\n  statement: The growth of amplitude over the stimulation depends on TAS2R38 genotype;\n    amplitude keeps increasing up to 15 s in PAV/PAV subjects but only up to 10 s in PAV/AVI\n    and AVI/AVI subjects.\n  source: Results, Bioelectrical potentials and parameters defining PROP taste sensitivity,\n    paragraph 4; Figure 6a\n  quote: the depolarization amplitude increased during the stimulation time as a function of\n    TAS2R38 genotype of subjects ( F 2.55,51.06 = 3.030; P = 0.045) ( Fig. 6a ). In fact, values\n    significantly increased up to 15 s in homozygous PAV/PAV subjects ( P ≤ 0.021; Newman-Keuls\n    test), while only up to 10 s in the heterozygous and AVI/AVI subjects ( P ≤ 0.0009;\n    Newman-Keuls test)\n  statistics:\n  - about: genotype by time interaction, amplitude\n    test: repeated measures ANOVA\n    statistic: F(2.55, 51.06) = 3.030\n    p: 0.045\n    corrected: Greenhouse-Geisser or Huynh-Feldt (sphericity)\n  - about: successive time points within PAV/PAV, up to 15 s\n    test: Newman-Keuls post hoc test\n    p: 0.021\n    p_relation: \"<=\"\n  - about: successive time points within PAV/AVI and AVI/AVI, up to 10 s\n    test: Newman-Keuls post hoc test\n    p: 0.0009\n    p_relation: \"<=\"\n  expected:\n  - quantity: genotype by time interaction F, amplitude\n    value: 3.030\n    tolerance: 0.303\n  criterion: Repeated measures ANOVA of amplitude at 2.5, 5, 10 and 15 s (O2, O3) with\n    genotype between subjects, interaction as in (O5), then Newman-Keuls tests of each time\n    point against the previous one within each group (Figure 6 legend). Reproduced when, under\n    one reading, the interaction has P <= 0.05 with F within tolerance, PAV/PAV increases\n    significantly at every step to 15 s, and PAV/AVI and AVI/AVI increase significantly to 10\n    s but not from 10 to 15 s. Partially reproduced when the interaction holds and the post\n    hoc pattern does not.\n- id: fig6b-rate-time-taster\n  statement: The time course of depolarization rate depends on taster status; the rate falls\n    up to 10 s in super-tasters and medium tasters but only up to 5 s in non-tasters, and at\n    2.5 s super-tasters have a higher rate than non-tasters (and, at the limit of\n    significance, than medium tasters).\n  source: Results, Bioelectrical potentials and parameters defining PROP taste sensitivity,\n    paragraph 4; Figure 6b\n  quote: the depolarization rate values rapidly decreased down to 10 s in super-tasters and\n    medium tasters ( P ≤ 0.00022; Newman-Keuls test) ... while only to 5 s in non-tasters ( P =\n    0.0045; Newman-Keuls test) ... In addition, the values determined in super-tasters at 2.5 s\n    were higher than those of non-tasters ( P = 0.0012; Newman-Keuls test) and of medium taster,\n    although at the limit of statistical significance ( P = 0.05; Newman-Keuls test)\n  statistics:\n  - about: taster group by time interaction, depolarization rate\n    test: repeated measures ANOVA\n    statistic: F(2.24, 44.79) = 7.4814\n    p: 0.0011\n    corrected: Greenhouse-Geisser or Huynh-Feldt (sphericity)\n  - about: successive time points within super-tasters and medium tasters, down to 10 s\n    test: Newman-Keuls post hoc test\n    p: 0.00022\n    p_relation: \"<=\"\n  - about: successive time points within non-tasters, down to 5 s\n    test: Newman-Keuls post hoc test\n    p: 0.0045\n  - about: super-tasters against non-tasters at 2.5 s\n    test: Newman-Keuls post hoc test\n    p: 0.0012\n  - about: super-tasters against medium tasters at 2.5 s\n    test: Newman-Keuls post hoc test\n    p: 0.05\n  expected:\n  - quantity: taster group by time interaction F, depolarization rate\n    value: 7.4814\n    tolerance: 0.748\n  criterion: Repeated measures ANOVA of depolarization rate at 2.5, 5, 10 and 15 s, rate as\n    in (O4), time zero as in (O2), with taster group between subjects, interaction as in\n    (O5), then Newman-Keuls tests. Reproduced when, under one reading, the interaction has P <=\n    0.05 with F within tolerance, super-tasters and medium tasters decrease significantly at\n    each step to 10 s, non-tasters decrease significantly from 2.5 to 5 s and not later, and\n    super-tasters exceed non-tasters at 2.5 s at P <= 0.05. Partially reproduced when the\n    interaction holds and the post hoc pattern does not. The super-taster against medium\n    taster P at 2.5 s is reported and does not decide the outcome, as the paper calls it the\n    limit of significance.\n- id: fig6b-rate-time-genotype\n  statement: The time course of depolarization rate depends on TAS2R38 genotype; the rate falls\n    up to 10 s in PAV/PAV and PAV/AVI subjects but only up to 5 s in AVI/AVI subjects, and at\n    2.5 s PAV/PAV subjects have a higher rate than AVI/AVI subjects at the limit of\n    significance.\n  source: Results, Bioelectrical potentials and parameters defining PROP taste sensitivity,\n    paragraph 4; Figure 6b\n  quote: or TAS2R38 dyplotypes ( F 2.22,44.37 = 3.6029; P = 0.031) ( Fig. 6b ) ... or PAV/PAV\n    and PAV/AVI subjects ( P ≤ 0.0015; Newman-Keuls test) ... or AVI/AVI subjects ( P = 0.021;\n    Newman-Keuls test) ... and those of PAV/PAV subjects were higher than those of AVI/AVI\n    subjects, also in this case at the limit of significance ( P = 0.05; Newman-Keuls test)\n  statistics:\n  - about: genotype by time interaction, depolarization rate\n    test: repeated measures ANOVA\n    statistic: F(2.22, 44.37) = 3.6029\n    p: 0.031\n    corrected: Greenhouse-Geisser or Huynh-Feldt (sphericity)\n  - about: successive time points within PAV/PAV and PAV/AVI, down to 10 s\n    test: Newman-Keuls post hoc test\n    p: 0.0015\n    p_relation: \"<=\"\n  - about: successive time points within AVI/AVI, down to 5 s\n    test: Newman-Keuls post hoc test\n    p: 0.021\n  - about: PAV/PAV against AVI/AVI at 2.5 s\n    test: Newman-Keuls post hoc test\n    p: 0.05\n  expected:\n  - quantity: genotype by time interaction F, depolarization rate\n    value: 3.6029\n    tolerance: 0.360\n  criterion: As fig6b-rate-time-taster, with genotype in place of taster group. Reproduced when,\n    under one reading of (O2), (O4) and (O5), the interaction has P <= 0.05 with F within\n    tolerance, PAV/PAV and PAV/AVI decrease significantly at each step to 10 s, and AVI/AVI\n    decreases significantly from 2.5 to 5 s and not later. Partially reproduced when the\n    interaction holds and the post hoc pattern does not. The PAV/PAV against AVI/AVI P at 2.5 s\n    is reported and does not decide the outcome.\n- id: rate-2p5s-twice\n  statement: At 2.5 s the depolarization rate of super-tasters, and of PAV/PAV subjects, is\n    about twice that of non-tasters, and of AVI/AVI subjects.\n  source: Discussion, paragraph 4\n  quote: We consistently found that values of depolarization rate measured at 2.5 s in\n    super-tasters or PAV/PAV subjects were about twice as high as those of non-tasters or\n    AVI/AVI subjects, respectively\n  expected:\n  - quantity: ratio of mean rate at 2.5 s, super-tasters to non-tasters\n    value: 2.0\n    tolerance: 0.2\n  - quantity: ratio of mean rate at 2.5 s, PAV/PAV to AVI/AVI\n    value: 2.0\n    tolerance: 0.2\n  depends_on:\n  - fig6b-rate-time-taster\n  - fig6b-rate-time-genotype\n  criterion: Ratios of group means (Figure 6 shows means +/- s.e.m.) of the rate at 2.5 s, rate\n    as in (O4) and time zero as in (O2). Reproduced when, under one reading, both ratios are\n    within tolerance.\n- id: no-two-pav-advantage-early\n  statement: Two PAV alleles give no advantage over one in the initial phase (2.5 s) of the\n    response.\n  source: Discussion, paragraph 3; Figure 6\n  quote: the analysis of the time course of the response showed that the presence of two PAV\n    alleles (as opposed to one) confers no additional advantage in the initial phase (2.5 s) of\n    the response\n  depends_on:\n  - fig6a-amplitude-time-genotype\n  - fig6b-rate-time-genotype\n  criterion: A claim of absence, judged on the paper's test, the Newman-Keuls comparison of\n    PAV/PAV against PAV/AVI at 2.5 s after the repeated measures ANOVAs of Figure 6, for\n    amplitude and for depolarization rate, at P <= 0.05 (Figure 6 legend, different letters\n    mark P <= 0.05). Reproduced when neither comparison is significant, not reproduced when\n    either is. The paper does not say which measure it means, so both are tested; the\n    differences of means are reported, under the readings of (O2) to (O4).\n"
}
```

```
File created successfully at: claims/sollai-2017.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  sed -i 's/p_relation: "<="/p_relation: "<"/' claims/sollai-2017.yaml; python tools/claims_check.py claims/sollai-2017.yaml paper/10.1038-srep40353.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python - <<'E'
p='claims/sollai-2017.yaml'; s=open(p).read()
s=s.replace("""  quote: maximum value of the first derivative vs. papilla density r = 0.518; P = 0.00037
""","""  quote: Relationship between the maximum value of the first derivative and density of fungiform
    papillae ( r = 0.518; P = 0.00037)
""")
s=s.replace("""  source: Figure 4c; Results, Bioelectrical""","""  source: Figure 4c legend; Results, Bioelectrical""")
for a in ["within PAV/PAV, up to 15 s","within PAV/AVI and AVI/AVI, up to 10 s","within super-tasters and medium tasters, down to 10 s","within PAV/PAV and PAV/AVI, down to 10 s","AVI/AVI against PAV/PAV and against PAV/AVI\n    test: Newman-Keuls post hoc test\n    p: 0.0317"]:
    assert a in s, a
s=s.replace("within PAV/PAV, up to 15 s","within PAV/PAV, up to 15 s (printed as P <= 0.021)")
s=s.replace("within PAV/AVI and AVI/AVI, up to 10 s","within PAV/AVI and AVI/AVI, up to 10 s (printed as P <= 0.0009)")
s=s.replace("within super-tasters and medium tasters, down to 10 s","within super-tasters and medium tasters, down to 10 s (printed as P <= 0.00022)")
s=s.replace("within PAV/PAV and PAV/AVI, down to 10 s","within PAV/PAV and PAV/AVI, down to 10 s (printed as P <= 0.0015)")
s=s.replace("AVI/AVI against PAV/PAV and against PAV/AVI\n    test: Newman-Keuls post hoc test\n    p: 0.0317","AVI/AVI against PAV/PAV and against PAV/AVI (printed as P <= 0.0317)\n    test: Newman-Keuls post hoc test\n    p: 0.0317")
open(p,'w').write(s)
E
python tools/claims_check.py claims/sollai-2017.yaml paper/10.1038-srep40353.txt; grep -n "—\|rather" claims/sollai-2017.yaml; python -c "import yaml;yaml.safe_load(open('claims/sollai-2017.yaml'))" && echo yaml-ok
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -c "^  criterion:" claims/sollai-2017.yaml; grep -c "^  statistics:" claims/sollai-2017.yaml; grep -c "^  expected:" claims/sollai-2017.yaml; git status --short
```

```
25
18
20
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
?? claims/sollai-2017.yaml
?? scripts
```

**Agent**

I wrote `claims/sollai-2017.yaml`. The quote checker finds all 28 quotes word for word. It still exits non-zero on one item: it cannot find the Table 1 value `1e-08`. The paper prints that value as "P < 1.00e-008" (Results, paragraph 1), and I confirmed it there by reading.

**Text read:** the version of record from Europe PMC (PMC5225483, open-access JATS): main text, figure legends, Table 1 and Methods. The supplementary file is not in the text. It holds Supplementary Fig. 1 (other taste qualities, cited only in the Discussion) and Supplemental Table 1 (an ANOVA showing the three taster groups exist). No claim rests on either, so I went ahead. The paper links no code; the analysis was done in Matlab, Clampfit and STATISTICA, and the data are "available on request".

**Counts:**
- 28 claims, all findings, all with quotes.
- 18 have statistics (35 values), 20 have expected values, 25 have criteria.
- They cover:
  - the group sizes and genotype counts;
  - bitterness rating by genotype (Fig. 1);
  - genotype and haplotype frequencies by taster group (Table 1, including the pairwise tests);
  - papilla density by taster group and genotype (Fig. 2);
  - waveform shape, amplitude range, example derivatives and the controls (Fig. 3);
  - the four correlations (Fig. 4a–d);
  - the four one-way ANOVAs (Fig. 5);
  - the time-course ANOVAs (Fig. 6);
  - two Discussion findings: the rate at 2.5 s is about twice as high, and two PAV alleles give no advantage early on.
- Six of the claims state an absence and are judged on the paper's own Newman-Keuls, repeated-measures ANOVA or Fisher's test.

**Details the paper leaves open (O1–O7 in the file's opening comment):**
- **O1, filter:** band edges, weights and whether it was run forward only are not given. This cannot change the outcome (the delay is 21 ms), so a standard design is used.
- **O2, time zero:** (a) the stimulus application at 15 s into the recording; (b) the detected start of the negative deflection; (c) the fit from (b) and the 2.5–15 s time points from (a). No onset rule is given.
- **O3, amplitude:** the peak within the 15 s of stimulation, measured against (a) the baseline mean or (b) the value at time zero; or (c) the peak over the 45 s after the stimulus.
- **O4, depolarization rate at 2.5, 5, 10 and 15 s:** (a) amplitude divided by time; (b) the change since the previous time point divided by the interval; (c) the derivative of the fit at that time.
- **O5, sphericity correction:** Greenhouse-Geisser or Huynh-Feldt, not said which. From the reported degrees of freedom I read the F values as the group-by-time interaction.
- **O6, bitterness rating:** (a) the rating given during the ETG recording; (b) the 3.2 mM rating from the session-1 test. For Fig. 4 the Discussion supports (a).
- **O7, "Fisher's method" in Genepop:** (a) Genepop's exact differentiation test; (b) Fisher's exact test on the contingency table.

**Gaps a claim needed:**
- The paper does not identify the representative subjects of Fig. 3c. That criterion therefore asks whether any subject in each taster group matches the reported value.
- The archive description lists 39 recordings; the paper analysed 43. The expected values are the paper's.
- The schema has no "≤" relation, so bounds printed as "P ≤ x" are recorded as "<" with the printed form noted in `about`.

Untracked dotfiles and a `scripts/` folder also show in `git status`. I did not create or touch them.

## End of run

14 turns, 4 minutes, $1.27 at API prices, result: success.
