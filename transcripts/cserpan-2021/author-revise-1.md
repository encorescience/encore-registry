# cserpan-2021 · author-revise-1 · run 52751418528

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/cserpan-2021/verifier-1-report.md; ls -la entries/cserpan-2021 transcripts/cserpan-2021 paper questions; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9ab30549-765d-4eb6-8f05-94f2680db36f/tool-results/btnpp0qqm.txt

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

```
<persisted-output>
Output too large (35.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9ab30549-765d-4eb6-8f05-94f2680db36f/tool-results/b691g7kvq.txt

Preview (first 2KB):
Wed Dec 30 12:46:48 UTC 2026
## A. Outcomes

The claims file has 21 claims. The notebook treats all 21 as tested and none as blocked. My outcomes are 20 reproduced and 1 not reproduced.

"T1" means the runs and channel of Table 1. "ALL" means every deposited run.

| Claim | My outcome | Reason |
|---|---|---|
| table1-patient-link | reproduced | Age and sex agree for 30/30. HFO counts agree for 29/30, and the criterion needs 27 (cell 14). Only sub-22 differs (21 against 13). |
| rate-median-all | reproduced | T1, busiest channel: median 0.775, iqr 2.580, both in tolerance (cell 16). With ALL the iqr is 2.268, out of tolerance, which would be partial. |
| fig1b-rate-younger-higher | reproduced | T1, reading a: P = 0.0222, medians 2.39 and 0.64, iqrs 3.79 and 0.53, all in tolerance (cell 18). ALL also passes. |
| rate-focal-generalized | reproduced | P = 0.526 with T1 reading a. No selection or rate reading is significant (cell 20). |
| rate-structural-genetic | reproduced | P = 0.227 with T1 reading a. No reading is significant (cell 22). |
| rate-csws-highest | reproduced | CSWS median 6.07, iqr 4.66, above every comparison group (cell 24). This holds for medians only: one patient without CSWS (6.85) exceeds three of the four CSWS patients. |
| rate-seizure-frequency | reproduced | All patients: P = 0.422. Subgroups: P = 0.554 (n = 11) and 0.871 (n = 16). No reading is significant (cell 26). |
[... 4 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/cserpan-2021/verifier-1-report.md"
}
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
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
[... 800 more lines not kept]
```

```
1	## A. Outcomes
2	
3	The claims file has 21 claims. The notebook treats all 21 as tested and none as blocked. My outcomes are 20 reproduced and 1 not reproduced.
4	
5	"T1" means the runs and channel of Table 1. "ALL" means every deposited run.
6	
7	| Claim | My outcome | Reason |
8	|---|---|---|
9	| table1-patient-link | reproduced | Age and sex agree for 30/30. HFO counts agree for 29/30, and the criterion needs 27 (cell 14). Only sub-22 differs (21 against 13). |
10	| rate-median-all | reproduced | T1, busiest channel: median 0.775, iqr 2.580, both in tolerance (cell 16). With ALL the iqr is 2.268, out of tolerance, which would be partial. |
11	| fig1b-rate-younger-higher | reproduced | T1, reading a: P = 0.0222, medians 2.39 and 0.64, iqrs 3.79 and 0.53, all in tolerance (cell 18). ALL also passes. |
12	| rate-focal-generalized | reproduced | P = 0.526 with T1 reading a. No selection or rate reading is significant (cell 20). |
13	| rate-structural-genetic | reproduced | P = 0.227 with T1 reading a. No reading is significant (cell 22). |
14	| rate-csws-highest | reproduced | CSWS median 6.07, iqr 4.66, above every comparison group (cell 24). This holds for medians only: one patient without CSWS (6.85) exceeds three of the four CSWS patients. |
15	| rate-seizure-frequency | reproduced | All patients: P = 0.422. Subgroups: P = 0.554 (n = 11) and 0.871 (n = 16). No reading is significant (cell 26). |
16	| table2-csws-age | reproduced, fragile | T1, reading a: CSWS 6.56 (P = 3e-6), older −1.44 (P = 0.045) (cell 28). With ALL, the older-group P is 0.0498 to 0.057, so three of four variants would be partial. |
17	| table2-seizure-frequency-rba | reproduced | Log seizures P = 0.112, RBA P = 0.844 (cell 30). Seizure frequency becomes significant only under rate reading b, which was not adopted. |
18	| fig2a-reliability-10min | reproduced | ALL, odd interval dropped, pooled, 26 patients: median 100, iqr 50, 15/26 (57.7%), the same for all five seeds (cell 32). Two T1 "odd
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la . entries/cserpan-2021 transcripts/cserpan-2021 paper questions tools; wc entries/cserpan-2021/*; git status --short | head
```

```
<persisted-output>
Output too large (33.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9ab30549-765d-4eb6-8f05-94f2680db36f/tool-results/b9k8blok3.txt

Preview (first 2KB):
.:
total 632
drwxr-xr-x  21 runner runner    4096 Dec 30 12:46 .
drwxr-xr-x   4 runner runner    4096 Dec 30 12:46 ..
crw-rw-rw-   1 nobody nogroup   1, 3 Dec 30 12:36 .bash_profile
crw-rw-rw-   1 nobody nogroup   1, 3 Dec 30 12:36 .bashrc
drwxr-xr-x   5 runner runner    4096 Dec 30 12:46 .claude
-rw-r--r--   1 runner runner       0 Dec 30 12:46 .env
-rw-r--r--   1 runner runner       0 Dec 30 12:46 .env.development
-rw-r--r--   1 runner runner       0 Dec 30 12:46 .env.development.local
-rw-r--r--   1 runner runner       0 Dec 30 12:46 .env.local
-rw-r--r--   1 runner runner       0 Dec 30 12:46 .env.production
-rw-r--r--   1 runner runner       0 Dec 30 12:46 .env.production.local
-rw-r--r--   1 runner runner       0 Dec 30 12:46 .env.test
-rw-r--r--   1 runner runner       0 Dec 30 12:46 .env.test.local
drwxr-xr-x  14 runner runner    4096 Dec 30 12:46 .git
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la entries/cserpan-2021 transcripts/cserpan-2021 paper executed executed/cserpan-2021 2>&1; ls questions claims| grep -i cserpan; ls attempts | grep -i cserpan; wc entries/cserpan-2021/* attempts/cserpan* claims/cserpan*; cat claims/cserpan-2021.yaml | head -c 24000
```

**Agent calls Bash**

```bash
cat attempts/cserpan-2021-01.yaml | head -c 29000
```

```
entries/cserpan-2021:
total 192
drwxr-xr-x   2 runner runner  4096 Dec 30 12:37 .
drwxr-xr-x 737 runner runner 24576 Dec 30 12:37 ..
-rw-r--r--   1 runner runner  3219 Dec 30 12:37 README.md
-rw-r--r--   1 runner runner   946 Dec 30 12:37 entry.yaml
-rw-r--r--   1 runner runner 17244 Dec 30 12:37 hfo.py
-rw-r--r--   1 runner runner 63528 Dec 30 12:37 reproduce_cserpan_2021.ipynb
-rw-r--r--   1 runner runner    39 Dec 30 12:37 requirements.in
-rw-r--r--   1 runner runner 68554 Dec 30 12:37 requirements.lock.txt

executed:
total 12
drwxr-xr-x  3 runner runner 4096 Dec 30 12:46 .
drwxr-xr-x 21 runner runner 4096 Dec 30 12:46 ..
drwxr-xr-x  3 runner runner 4096 Dec 30 12:18 cserpan-2021

executed/cserpan-2021:
total 284
drwxr-xr-x 3 runner runner   4096 Dec 30 12:18 .
[... 444 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
cat entries/cserpan-2021/*.py | head -c 29500
```

```
"""Loading and measures for OpenNeuro ds003555 (scalp EEG and HFO markings of 30 children).

Everything is read into memory from the pinned snapshot 1.0.1; nothing is written to disk.

Where the parameters come from
------------------------------
* HFOs: the accepted events (EvPassRejection = 1) of the deposited *_events.tsv files. The claims
  file says the deposited markings are the events to use.
* 80 to 250 Hz filter: the coefficients of the paper's detector (FILTER_URL, designed for 2000 Hz,
  the rate of the deposited bipolar runs), applied forwards and backwards as in +Core/FilterSignal.m.
* Channel with the highest rate: Methods, HFO characterization. Ties go to the first channel in the
  montage order, which is what MATLAB's max returns (a standard choice).
* Frequency: the mean of the stored crest frequency (fmax_FR) and trough frequency (Ftrough) of each
  event. The paper's words are "the frequency of the crest and trough waves of the HFO" (Methods, HFO
  characterization); the notebook shows that this gives Table 1's values. The two readings the claims
  file names, crest spacing and fmax_FR alone, are computed too.
* Duration: indDuration / 2000 Hz. Amplitude: Amplpp. The notebook shows both against Table 1.
* Reliability: +Reproducibility/getTestReTest.m of the detector, as the claims file describes it.
* An odd last 5-min interval is dropped when 10-min intervals are formed, the reading the claims file
  says the paper best supports: "10-min data intervals" (Results, Reliability of HFO detection,
[... 333 more lines not kept]
```

**Agent**

The second read hit a transient sandbox error (a missing git lock file), so I'm repeating it.

**Agent calls Bash**

```bash
head -c 18000 attempts/cserpan-2021-01.yaml
```

```
schema_version: 3
id: cserpan-2021-01
datasets:
- archive: openneuro
  id: ds003555
  version: 1.0.1
  doi: 10.18112/openneuro.ds003555.v1.0.1
  relation: primary
paper: doi:10.1093/braincomms/fcab052
date: 2026-12-30
entry: cserpan-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 264 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +18001 attempts/cserpan-2021-01.yaml
```

```
ive: true
  notes: All runs, percentile per pair, younger 90.0% (iqr 63.7), older 33.3% (iqr 46.7), P = 0.0451,
    all within tolerance. The outcome depends on the permutations. Under the seeds +1000 to +4000 the
    same reading gives P of 0.0802, 0.0508, 0.0891 and 0.0234, and younger medians of 89.9 to 99.7 (iqr
    53.8 to 70.1). The pooled reading gives P = 0.0800 under four seeds and 0.0234 under one, with 92.9
    (59.1) and 33.3 (46.7), the paper's numbers. With Table 1's intervals the older median is 50 to 55%
    and the claim would not be reproduced under this seed (P 0.0683 and 0.0999). The younger median is
    higher in every run. Questions for the paper's authors as in fig2a.
  deviations:
  - Assumption. The reliability uses all 227 deposited runs, not Table 1's 211 intervals. The paper has
    26 patients with enough data for 10-min intervals (Results, Reliability of HFO detection, paragraph
    2), which is true of the deposited runs (26 with 20 min or more, the same patients as have a value
    in Table 1) and not of Table 1's intervals (24).
  - Of the two poolings the criterion allows, the percentile per pair meets it under the claim's seed
    and the pooled one does not.
- claim: reliability-5min-worse-than-10min
  outcome: reproduced
  notebook: reproduce_cserpan_2021.ipynb
  output: claim:reliability-5min-worse-than-10min
  measured: 9
[... 243 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +23900 claims/cserpan-2021.yaml; cat questions/cserpan-2021.yaml; cat transcripts/cserpan-2021/author-answers-report.md
```

```
Reliability of HFO detection, paragraph 2
  quote: For younger children (<7 years) the median reliability also reached 100% (iqr 17%). For
    older children (>7 years), the median reliability was 80% (iqr 92) but this value was not
    significantly different from the younger children (Wilcoxon rank sum test, P = 0.208)
  statistics:
  - test: Wilcoxon rank sum test
    p: 0.208
    n: 14 younger and 12 older children (counts from the values in Table 1)
  depends_on:
  - table1-patient-link
  - fig2a-reliability-10min
  criterion: A claim of absence, judged on the paper's test, a Wilcoxon rank sum test of the
    10-min reliability between the age groups split at 7 years, at P < 0.05 (Methods,
    Statistics), with the reliability readings adopted in fig2a-reliability-10min. An odd last
    5-min interval is dropped, the reading the paper best supports (header); the test with it
    kept is shown, and if the two differ in outcome the result rests on that assumption.
    Reproduced when the test is not significant, not reproduced when it is. The group medians and
    interquartile ranges are reported beside the paper's; the values in Table 1 give the older
    children a median of 100%, not 80%.
- id: fig2c-reliability-rate
[... 375 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/cserpan-2021/README.md entries/cserpan-2021/entry.yaml; cat executed/cserpan-2021/*.json executed/cserpan-2021/.clean-run.json
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells']):
    if not a<=i<b: continue
    print(f"\n##### [{i}] {c['cell_type']} id={c.get('id')} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback','')
        print('--- out:\n'+''.join(t))
E
python3 $TMPDIR/dump.py executed/cserpan-2021/reproduce_cserpan_2021.ipynb 0 10
```

```
# Cserpan et al. (2021) from OpenNeuro ds003555

Tests the findings of [Cserpan et al. (2021)](https://doi.org/10.1093/braincomms/fcab052) on
[OpenNeuro ds003555](https://openneuro.org/datasets/ds003555/versions/1.0.1), snapshot 1.0.1: scalp EEG of
30 children with epilepsy, cut into 5-min intervals of N3 sleep, with the detected high-frequency
oscillations (HFOs).

| Claim | Outcome |
|---|---|
| The dataset's subjects are the patients of Table 1 | Reproduced |
| Median HFO rate 0.77 per min | Reproduced (assumption) |
| Rates are higher under 7 years | Reproduced |
| No difference between focal and generalized epilepsy | Reproduced |
| No difference between structural and genetic aetiology | Reproduced |
| Patients with CSWS have the highest rates | Reproduced |
| No correlation with seizure frequency | Reproduced |
| Linear model: CSWS and age | Reproduced (assumption) |
| Linear model: not seizure frequency or ripple band activity | Reproduced |
| 10-min reliability, median 100%, 15 of 26 patients at 100% | Reproduced (assumption) |
| 10-min reliability does not differ with age | Reproduced (assumption) |
[... 386 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/cserpan-2021/reproduce_cserpan_2021.ipynb 10 31
```

```
##### [10] code id=c010 ['finding-clinical-variables']
# Clinical variables the paper's analysis needs are not in participants.tsv
print("Columns:", participants.columns.tolist())
print("No column for seizures per month, focal or generalized epilepsy, CSWS or aetiology class.")
side = participants.set_index(t1.index)[["pathology"]].join(t1.aet)
print(side.loc[[10, 15, 28]].to_string())
--- out:
Columns: ['participant_id', 'age', 'sex', 'pathology', 'eeg_montage']
No column for seizures per month, focal or generalized epilepsy, CSWS or aetiology class.
                                         pathology                                aet
patient                                                                              
10                   (radiologic suspicion of) FCD                 Structural: FCD 2a
15               unknown etiology: genetic? DD FCD     Structural: Tuberous sclerosis
28       (radiologic suspicion of) low grade tumor  Structural: pilocytic astrocytoma


##### [11] code id=c011 ['finding-sampling-rate']
# Sampling rate of the raw recordings
import json
print("task-hfo_eeg.json SamplingFrequency:", json.loads(hfo.fetch(files.url["task-hfo_eeg.json"]))["SamplingFrequency"])
[... 268 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/cserpan-2021/reproduce_cserpan_2021.ipynb 31 44
```

```
##### [31] markdown id=c031 
## Rates and seizure frequency

> Scalp HFO rates do not correlate significantly with seizure frequency, in all patients or in patients with focal structural epilepsy after leaving out those with CSWS and those after hemispherotomy.

##### [32] code id=c032 ['claim:rate-seizure-frequency']
sub_b = t1.focal & (t1.aetiology == "structural") & ~t1.csws
sub_a = sub_b & ~t1.cls.str.contains("hemispheric")
for name, D in SETS.items():
    for r in ["rate_a", "rate_b"]:
        print(f"{name:3} {r}:", "; ".join("%s r = %.3f, P = %.3f, n = %d" % (k, *hfo.spearman(D[r][g], t1.seizures[g]))
              for k, g in [("all patients", t1.age > 0), ("subgroup (a)", sub_a), ("subgroup (b)", sub_b)]))
--- out:
T1  rate_a: all patients r = -0.152, P = 0.422, n = 30; subgroup (a) r = 0.201, P = 0.554, n = 11; subgroup (b) r = 0.044, P = 0.871, n = 16
T1  rate_b: all patients r = -0.070, P = 0.715, n = 30; subgroup (a) r = 0.329, P = 0.324, n = 11; subgroup (b) r = 0.273, P = 0.307, n = 16
ALL rate_a: all patients r = -0.186, P = 0.326, n = 30; subgroup (a) r = 0.105, P = 0.759, n = 11; subgroup (b) r = 0.010, P = 0.970, n = 16
ALL rate_b: all patients r = -0.065, P = 0.732, n = 30; subgroup (a) r = 0.337, P = 0.311, n = 11; subgroup (b) r = 0.278, P = 0.297, n = 16


##### [33] markdown id=c033 
[... 232 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/cserpan-2021/reproduce_cserpan_2021.ipynb 44 80
```

```
<persisted-output>
Output too large (49.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9ab30549-765d-4eb6-8f05-94f2680db36f/tool-results/bxd8pjc7o.txt

Preview (first 2KB):
##### [44] code id=c044 ['claim:fig2b-reliability-10min-age']
c = "fig2b-reliability-10min-age"
print("Paper: younger 100 (17), older 80 (92), P = 0.208")
def by_age(x):
    y, o = x[young.reindex(x.index)], x[old.reindex(x.index)]
    return (*hfo.med_iqr(y), *hfo.med_iqr(o), hfo.ranksum(y, o))
for sel, odd, pool, (label, g) in itertools.product(RUNS, ODD, POOL, PATIENTS.items()):
    print(f"{sel:3} odd {odd:7} {pool:6} {label:24}: younger %.0f (%.0f), older %.0f (%.0f), P = %.3f" % by_age(r10(c, sel, odd=odd)[pool][g]))
print("Table 1's own values: younger %.0f (%.0f), older %.0f (%.0f), P = %.3f" % by_age(t1.rel10.dropna()))
g = PATIENTS["26 with a value"]
print("P under five seeds, 26 patients:")
for sel, odd, pool in itertools.product(RUNS, ODD, POOL):
    print(f"  {sel:3} odd {odd:7} {pool:6}", [round(by_age(r10(c, sel, o, odd)[pool][g])[-1], 3) for o in SEEDS])
--- out:
Paper: younger 100 (17), older 80 (92), P = 0.208

[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
grep -ln "verifications:" attempts/*.yaml | head -400 | tail -3; f=$(grep -ln "verifications:" attempts/*.yaml | tail -1); grep -n -A60 "^verifications:" $f; ls schema* 2>/dev/null; grep -rn -A60 '"verifications"' schemas/*attempt* | head -110
```

```
attempts/li-2021-01.yaml
attempts/li-2022-01.yaml
attempts/liao-2023-02.yaml
375:verifications:
376-- date: '2026-12-12'
377-  kind: agent
378-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
379-  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper
380-    module and the claims file, with the paper's full text. The verifier tested the Friedman, Tukey-Kramer
381-    on ranks, contrast, categorise and band_counts helpers on synthetic data and the kernel's actual
382-    standard deviation. It had no attempt record and took the claims from the claims file. Its report is
383-    transcripts/zynudheen-2026/verifier-1-report.md.
384-  results:
385-  - claim: methods-units-bees
386-    agrees: true
387-    outcome: reproduced
388-    reason: Cell 16 gives 140 units flagged included_in_analysis in the 43 Table S2 bees. Over all 45
389-      bees it is 146 units, also within 140 +- 14 and 43 +- 4.3.
390-    response: No change.
391-  - claim: supp-table-s2-depth
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 460,560p schemas/attempt.schema.json; python3 $TMPDIR/dump.py executed/cserpan-2021/reproduce_cserpan_2021.ipynb 44 54 | tail -c +2500 | head -c 26000
```

```
<persisted-output>
Output too large (29.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9ab30549-765d-4eb6-8f05-94f2680db36f/tool-results/b0154c902.txt

Preview (first 2KB):
            }
          },
          "reviewed": {
            "description": "What was reviewed, e.g. a commit, when the attempt changed afterwards.",
            "type": "string"
          },
          "findings": {
            "description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).",
            "type": "array",
            "items": {
              "type": "object",
              "additionalProperties": false,
              "required": [
                "finding",
                "agrees"
              ],
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/cserpan-2021/reproduce_cserpan_2021.ipynb 53 80
```

```
<persisted-output>
Output too large (32.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9ab30549-765d-4eb6-8f05-94f2680db36f/tool-results/bps2nbbhi.txt

Preview (first 2KB):
##### [53] code id=c053 ['claim:reliability-5min-worse-than-10min']
c = "reliability-5min-worse-than-10min"
g = PATIENTS["26 with a value"]
for sel, odd, o in itertools.product(RUNS, ODD, SEEDS):
    a, b = r5(c, sel, o), r10(c, sel, o, odd)
    for p5, p10 in [("pooled", "pooled"), ("each", "each"), ("each", "pooled")]:
        d = (a[p5] - b[p10])[g]
        n, p = hfo.signrank(d)
        print(f"{sel:3} odd {odd:7} 5 min {p5:6} 10 min {p10:6} seed +{o:<4}: lower in {(d < 0).sum()}, equal in {(d == 0).sum()}, higher in {(d > 0).sum()} of {d.notna().sum()}; n without zeros {n}, P = {p:.4f} (paper 0.004); at 100% with 5 min: {within((a[p5] >= 100).sum(), 10, 1)}")
--- out:
ALL odd dropped 5 min pooled 10 min pooled seed +0   : lower in 15, equal in 9, higher in 2 of 26; n without zeros 17, P = 0.0039 (paper 0.004); at 100% with 5 min: 9.000 (paper 10, tolerance 1: in)
ALL odd dropped 5 min each   10 min each   seed +0   : lower in 16, equal in 7, higher in 3 of 26; n without zeros 19, P = 0.0038 (paper 0.004); at 100% with 5 min: 8.000 (paper 10, tolerance 1: OUT)
ALL odd dropped 5 min each   10 min pooled seed +0   : lower in 16, equal in 7, higher in 3 of 26; n without zeros 19, P = 0.0062 (paper 0.004); at 100% with 5 min: 8.000 (paper 10, tolerance 1: OUT)

--- out:
ALL odd dropped 5 min pooled 10 min pooled seed +1000: lower in 15, equal in 9, higher in 2 of 26; n without zeros 17, P = 0.0039 (paper 0.004); at 100% with 5 min: 9.000 (paper 10, tolerance 1: in)
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | grep -n -i -E "interval|reliab|crest|excluded|artefact|artifact" | cut -c1-1500; cd $TMPDIR && curl -s -m 60 "https://raw.githubusercontent.com/ZurichNCH/Automatic-High-Frequency-Oscillation-Detector/4632ee5ac01b9ae9799659ee459a8c86230d6bd0/%2BReproducibility/getTestReTest.m"; nproc; free -g | head -2
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/cserpan-2021/reproduce_cserpan_2021.ipynb 45 53
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/cserpan-2021/reproduce_cserpan_2021.ipynb 54 66
```

```
##### [45] markdown id=c045 
**Result: reproduced, on an assumption.** With the odd interval dropped, all runs and pooled products, the
younger children have 100% (iqr 17) and the older 80% (iqr 92), and the difference is not significant, P =
0.208, the paper's values. P is 0.208 under all five seeds, 0.240 with the percentile per pair, and 0.590
with Table 1's intervals.

The outcome rests on dropping the odd interval. With it kept, all runs and pooled products give 67% in the
older children and P = 0.045 (0.039 to 0.058 over the seeds), which would be not reproduced, the outcome before
the claims file was amended.

##### [46] markdown id=c046 
## Reliability increases with the HFO rate

> The reliability of HFO detection increases with the HFO rate (r = 0.721).

##### [47] code id=c047 ['claim:fig2c-reliability-rate']
c = "fig2c-reliability-rate"
for sel, odd, pool, (label, g) in itertools.product(RUNS, ODD, POOL, PATIENTS.items()):
    x = r10(c, sel, odd=odd)[pool][g]
    print(f"{sel:3} odd {odd:7} {pool:6} {label:24} n = {x.notna().sum()}:", "; ".join(f"{r} r = {within(v[0], 0.721, 0.072)}, P = {v[1]:.1e}" for r, v in ((r, hfo.spearman(x, SETS[sel][r][g])) for r in ("rate_a", "rate_b"))))
[... 149 more lines not kept]
```

```
##### [54] markdown id=c054 
**Result: reproduced, on an assumption.** With all runs, the odd interval dropped and pooled products the 5-min
reliability is lower in 15 of 26 patients and higher in 2 (P = 0.0039), and 9 patients reach 100%, within one
of the paper's 10. This holds under all five seeds (9 or 10 patients), with the odd interval kept (P =
0.0036) and with Table 1's intervals (P = 0.0061, 10 patients). The assumption is the pooling. With the 5-min percentile
per pair the test holds and the count is 8 under the claim's seed, out of tolerance, and 9 under the four
others.

##### [55] markdown id=c055 
## Frequency, duration and amplitude

> Across patients the median HFO frequency is 112.6 Hz, the median duration 43.5 ms and the median amplitude 20.5 µV.

##### [56] code id=c056 ['claim:hfo-characteristics-medians']
M = {k: D[D.n_hfo > 3] for k, D in SETS.items()}
for name, D in M.items():
    print(f"{name}: {len(D)} patients with more than 3 HFOs; events per patient {D.n_hfo.min()} to {D.n_hfo.max()}")
    for col, label, e in [("freq", "frequency, crest and trough", (112.6, 11.26, 22.8, 2.28)), ("freq_spacing", "frequency (a), spacing", (112.6, 11.26, 22.8, 2.28)),
                          ("freq_fmax", "frequency (b), fmax_FR", (112.6, 11.26, 22.8, 2.28)), ("dur", "duration", (43.5, 4.35, 14.1, 1.41)),
                          ("amp", "amplitude, Amplpp", (20.5, 2.05, 11.3, 1.13)), ("amp_event", "amplitude, EventPeak2Peak", (20.5, 2.05, 11.3, 1.13))]:
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/cserpan-2021/reproduce_cserpan_2021.ipynb 66 90; ls executed/cserpan-2021/.venv; sed -n 1,60p tools/entry.py; ls tools
```

```
##### [66] markdown id=c066 
**Result: reproduced, on an assumption.** With Table 1's intervals and patients with more than 3 HFOs, the SNR
is 9.41 (iqr 5.52) and the RBA, averaged over intervals, 1.40 uV (iqr 0.44), all within tolerance. The RBA
is near both limits. With all deposited runs the RBA median is 1.54 uV and the SNR's iqr 6.6, both out of
tolerance.

##### [67] markdown id=c067 
## Figure 3D: the SNR improves with age

> The signal-to-noise ratio of scalp HFOs improves with age (r = 0.37).

##### [68] code id=c068 ['claim:fig3d-snr-age']
def corr(col1, col2, e, tol, cols):
    for (name, D), who in itertools.product(SETS.items(), ["more than 3 HFOs", "all 30"]):
        d = D[D.n_hfo > 3] if who != "all 30" else D
        for k in cols:
            x = d[k]
            y = age[d.index] if col2 == "age" else d[col2]
            r, p, n = hfo.spearman(x, y)
            print(f"{name:3} {who:16} {k:7} with {col2}: r = {within(r, e, tol)}, P = {p:.4f}, n = {n}")
[... 288 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; mkdir -p $TMPDIR/w; cat > $TMPDIR/w/load.py <<'E'
import sys,json,pickle,itertools
sys.path.insert(0,'entries/cserpan-2021')
if __name__=="__main__":
    nb=json.load(open('entries/cserpan-2021/reproduce_cserpan_2021.ipynb'))
    exec(''.join(nb['cells'][1]['source']))
    pickle.dump(dict(participants=participants,events=events,intervals=intervals,t1=t1,runs=runs,rms=rms,measures=measures,candidates=candidates,montage=montage,wanted=wanted),open(sys.argv[1],'wb'))
    print(len(montage), {k:len(v) for k,v in candidates.items() if len(v)>1})
E
time executed/cserpan-2021/.venv/bin/python $TMPDIR/w/load.py $TMPDIR/w/s.pkl 2>&1 | tail -5; sed -n 1,3p executed/cserpan-2021/.venv/pyvenv.cfg
```

```
Wed Dec 30 12:47:37 UTC 2026
derivatives/sub-13/ses-01/eeg/sub-13_ses-01_task-hfo_run-01_events.tsv               e259c03dba030198caa517b502cf9610364e3156
derivatives/sub-13/ses-01/eeg/sub-13_ses-01_task-hfo_run-02_channels.tsv             1e9900da350c75cc5f915ad62b465331cc3cfae6
derivatives/sub-13/ses-01/eeg/sub-13_ses-01_task-hfo_run-02_eeg.edf         MD5E-s62413568--354074fb7b645228610e18dd51cc3c...
derivatives/sub-13/ses-01/eeg/sub-13_ses-01_task-hfo_run-02_events.tsv               e4364248812930391c7f1accc09fa188bad3263a
52 {24: 8, 26: 2, 27: 2, 28: 3, 29: 4, 30: 3}

real	0m33.632s
user	0m33.862s
sys	0m28.973s
home = /opt/hostedtoolcache/Python/3.13.18/x64/bin
implementation = CPython
uv = 0.14.0
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/rel.py <<'E'
import os
os.environ["OMP_NUM_THREADS"]="1"
import sys,pickle,itertools,time,zlib
sys.path.insert(0,'entries/cserpan-2021')
import numpy as np,pandas as pd,hfo
from concurrent.futures import ProcessPoolExecutor
S=pickle.load(open(os.environ['TMPDIR']+'/w/s.pkl','rb')); ev=S['events']; acc=ev[ev.EvPassRejection==1]; t1=S['t1']; mont=S['montage']
nr=ev.groupby('sub').run.max(); ra={s:tuple(range(1,nr[s]+1)) for s in t1.index}; rt={s:v[0] for s,v in S['candidates'].items()}
young,old=t1.age<7,t1.age>=7
SEED=zlib.crc32(b"cserpan-2021/reliability-5min-age")
def bank(v,rng):
    n=np.linalg.norm(v,axis=1); act=[];rand=[]
    base=np.tile(np.arange(v.shape[1]),(7500,1))
    for i,j in itertools.combinations(range(len(v)),2):
        if n[i]==0 or n[j]==0: continue
        x,y=v[i]/n[i],v[j]/n[j]
        P=rng.permuted(base,axis=1); P=P[np.lexsort(P[:,4::-1].T)][:5000]
        act.append(x@y); rand.append((x[P[:2500]]*y[P[2500:]]).sum(1))
    if not act: return np.nan,np.nan,0
    act,rand=np.array(act),np.array(rand); t=1e-12
    return 100*(act>=np.percentile(rand,97.5,method='hazen')-t).mean(),100*(act>=np.percentile(rand,97.5,axis=1,method='hazen')-t).mean(),len(act)
def job(a):
    sel,kind,off=a; R={'ALL':ra,'T1':rt}[sel]; rng=np.random.default_rng(SEED+off); out={}; t=time.time()
    for s in R:
        v=hfo.rate_matrix(acc,s,R[s],mont).to_numpy(float)
        out[s]=bank(v,rng) if kind=='bank' else hfo.reliability(v,rng,n_products=kind)
    return a,pd.DataFrame(out,index=['pooled','each','pairs']).T,time.time()-t
def five(x):
    y,o=hfo.med_iqr(x[young]),hfo.med_iqr(x[old]); p=hfo.ranksum(x[young],x[old])
    ok=[abs(v-e)<=t for v,e,t in [(y[0],93,9.3),(y[1],59,5.9),(o[0],33,3.3),(o[1],47,4.7)]]
    return y+o+(p,),('rep' if p<.05 and all(ok) else 'part' if p<.05 else 'not')
if __name__=="__main__":
    jobs=eval(sys.argv[1])
    with ProcessPoolExecutor(4) as ex: res=list(ex.map(job,jobs))
    pickle.dump(res,open(sys.argv[2],'wb'))
    from collections import Counter
    C={}
    for a,d,t in res:
        for p in('pooled','each'):
            f,v=five(d[p]); C.setdefault((a[0],a[1],p),Counter())[v]+=1
            if len(jobs)<13: print(a,p,np.round(f,4),v,round(t))
    for k,v in C.items(): print(k,dict(v))
E
cd 
time executed/cserpan-2021/.venv/bin/python $TMPDIR/w/rel.py "[('ALL',20000,0),('T1',20000,0),('ALL','bank',0),('ALL',2500,0)]" $TMPDIR/w/r0.pkl
```

**Agent calls Bash**

```bash
sed -n 560,680p tools/entry.py; grep -n "seed_sens\|proposed\|assumed" tools/entry.py | head -40
```

```
('ALL', 20000, 0) pooled [9.28571e+01 5.90909e+01 3.33333e+01 4.66667e+01 2.34000e-02] rep 12
('ALL', 20000, 0) each [9.96732e+01 5.48701e+01 3.33333e+01 4.66667e+01 1.32000e-02] rep 12
('T1', 20000, 0) pooled [83.1349 69.0476 50.     46.6667  0.0999] not 11
('T1', 20000, 0) each [9.16667e+01 5.95238e+01 5.00000e+01 4.66667e+01 6.22000e-02] not 11
('ALL', 'bank', 0) pooled [8.31349e+01 7.17949e+01 3.33333e+01 4.66667e+01 8.00000e-02] not 6
('ALL', 'bank', 0) each [9.13399e+01 6.36905e+01 3.33333e+01 4.66667e+01 4.99000e-02] rep 6
('ALL', 2500, 0) pooled [8.31349e+01 7.17949e+01 3.33333e+01 4.66667e+01 8.00000e-02] not 2
('ALL', 2500, 0) each [8.99510e+01 6.36905e+01 3.33333e+01 4.66667e+01 4.51000e-02] rep 2
('ALL', 20000, 'pooled') {'rep': 1}
('ALL', 20000, 'each') {'rep': 1}
('T1', 20000, 'pooled') {'not': 1}
('T1', 20000, 'each') {'not': 1}
('ALL', 'bank', 'pooled') {'not': 1}
('ALL', 'bank', 'each') {'rep': 1}
('ALL', 2500, 'pooled') {'not': 1}
('ALL', 2500, 'each') {'rep': 1}

real	0m13.326s
user	0m31.743s
sys	0m0.674s
```

```
def upgrade_python(entry_dir: Path, version: str, before: Path, output_dir: Path, timeout: int,
                   max_minutes: float) -> int:
    """Lock the entry for another Python version, run it, and compare what each claim's cells print with the run in
    `before` (its executed notebooks). The entry moves to the new version only when nothing differs; otherwise
    entry.yaml and the lock are put back and the differences are printed, for the attempt to record."""
    saved = {f: (entry_dir / f).read_text() for f in ("entry.yaml", "requirements.lock.txt")
             if (entry_dir / f).is_file()}
    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
        for f, text in saved.items():
            (entry_dir / f).write_text(text)
        print(f"error: Python {version} could not lock or run the entry; it stays on {python_of(entry_dir)}",
              file=sys.stderr)
        return 1
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
    differ = []
    for nb in entry["notebooks"]:
        old, new = before / nb["path"], output_dir / nb["path"]
        if not old.is_file():
            differ.append(f"{nb['path']}: no earlier executed copy in {before} to compare with")
            continue
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd  P=executed/cserpan-2021/.venv/bin/python
time $P $TMPDIR/w/rel.py "[('ALL',2500,10000+k) for k in range(60)]" $TMPDIR/w/r1.pkl
time $P $TMPDIR/w/rel.py "[('ALL','bank',10000+k) for k in range(24)]" $TMPDIR/w/r2.pkl
time $P $TMPDIR/w/rel.py "[('ALL',100000,k) for k in (0,1000,2000,3000,4000)]" $TMPDIR/w/r3.pkl
cat > $TMPDIR/w/flip.py <<'E'
import pickle,os,pandas as pd
T=os.environ['TMPDIR']+'/w/'
for f in ('r1','r2','r3'):
    r=pickle.load(open(T+f+'.pkl','rb'))
    for p in('pooled','each'):
        d=pd.concat([x[1][p] for x in r],axis=1)
        for s in d.index:
            c=d.loc[s].round(1).value_counts()
            if len(c)>1: print(f,p,s,int(r[0][1].pairs[s]),dict(c))
E
$P $TMPDIR/w/flip.py; date -u
```

```
('ALL', 2500, 'pooled') {'not': 27, 'rep': 33}
('ALL', 2500, 'each') {'rep': 19, 'part': 29, 'not': 12}

real	0m28.750s
user	1m48.746s
sys	0m1.424s
('ALL', 'bank', 'pooled') {'rep': 15, 'not': 9}
('ALL', 'bank', 'each') {'part': 5, 'rep': 13, 'not': 6}

real	0m49.083s
user	3m6.070s
sys	0m4.319s
('ALL', 100000, 0) pooled [8.31349e+01 7.17949e+01 3.33333e+01 4.66667e+01 8.00000e-02] not 78
('ALL', 100000, 0) each [9.13399e+01 6.36905e+01 3.33333e+01 4.66667e+01 4.51000e-02] rep 78
('ALL', 100000, 1000) pooled [8.31349e+01 7.17949e+01 3.33333e+01 4.66667e+01 8.00000e-02] not 79
('ALL', 100000, 1000) each [9.13399e+01 6.36905e+01 3.33333e+01 4.66667e+01 4.51000e-02] rep 79
('ALL', 100000, 2000) pooled [9.28571e+01 5.90909e+01 3.33333e+01 4.66667e+01 2.34000e-02] rep 78
('ALL', 100000, 2000) each [9.96732e+01 5.30844e+01 3.33333e+01 4.66667e+01 1.32000e-02] part 78
('ALL', 100000, 3000) pooled [9.28571e+01 5.90909e+01 3.33333e+01 4.66667e+01 2.34000e-02] rep 78
('ALL', 100000, 3000) each [9.96732e+01 5.30844e+01 3.33333e+01 4.66667e+01 1.32000e-02] part 78
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd  P=executed/cserpan-2021/.venv/bin/python
cat > $TMPDIR/w/exact.py <<'E'
import os,sys
sys.path.insert(0,os.environ['TMPDIR']+'/w'); sys.argv=['x','[]']
from rel import *
from collections import Counter
from math import comb
def exact_tail(x,y):
    """P(product > actual), P(product >= actual) over all permutations (integer counts)."""
    x,y=x.astype(int),y.astype(int); a=int(x@y); vals=sorted(set(y)); cnt=tuple(int((y==v).sum()) for v in vals)
    st={(cnt,0):1.0}
    left=len(y)
    for xi in sorted(x[x>0],reverse=True):
        new=Counter()
        for (c,s),p in st.items():
            for k,v in enumerate(vals):
                if c[k]: new[(c[:k]+(c[k]-1,)+c[k+1:],s+int(xi)*int(v))]+=p*c[k]/left
        st=new; left-=1
    return a,sum(p for (c,s),p in st.items() if s>a),sum(p for (c,s),p in st.items() if s>=a),len(st)
v=hfo.rate_matrix(acc,13,ra[13],mont).to_numpy(float)
print(Counter(v[0]),Counter(v[1])); print(exact_tail(v[0],v[1]), exact_tail(v[1],v[0]))
E
time $P $TMPDIR/w/exact.py
$P - <<'E'
import pickle,os
from collections import Counter
r=pickle.load(open(os.environ['TMPDIR']+'/w/r1.pkl','rb'))
import sys; sys.path.insert(0,os.environ['TMPDIR']+'/w'); sys.argv=['x']
import importlib; rel=importlib.import_module('rel')
print(Counter((rel.five(d.pooled)[1],rel.five(d['each'])[1], d.pooled[13]) for _,d,_ in r))
E
```

```
Counter({np.float64(0.0): 32, np.float64(1.0): 14, np.float64(2.0): 3, np.float64(3.0): 2, np.float64(4.0): 1}) Counter({np.float64(0.0): 28, np.float64(1.0): 14, np.float64(2.0): 7, np.float64(9.0): 1, np.float64(6.0): 1, np.float64(4.0): 1})
(52, 0.02522924650315283, 0.029257934069644782, 31682) (52, 0.02522924650315283, 0.029257934069644782, 17400)

real	0m2.294s
user	0m2.134s
sys	0m0.160s
Counter({('rep', 'part', np.float64(100.0)): 17, ('rep', 'rep', np.float64(100.0)): 16, ('not', 'part', np.float64(0.0)): 12, ('not', 'not', np.float64(0.0)): 12, ('not', 'rep', np.float64(0.0)): 3})
```

**Agent calls Bash**

```bash
cd  P=executed/cserpan-2021/.venv/bin/python
cat > $TMPDIR/w/sets.py <<'E'
import os,sys,itertools,time
sys.path.insert(0,os.environ['TMPDIR']+'/w'); sys.argv=['x']
from rel import *
from collections import Counter
cand,rms,meas=S['candidates'],S['rms'],S['measures']; age=t1.age; old=age>=7
t0=time.time()
def row(s,runs,ch=None): return hfo.patient_table(acc,rms,meas,{s:runs},mont,{s:ch or t1.channel[s]}).iloc[0]
base=hfo.patient_table(acc,rms,meas,rt,mont,t1.channel)
opts={s:[row(s,c) for c in v] for s,v in cand.items() if len(v)>1}
for s,o in opts.items(): print(s,[ (c,round(r.rba_a,3),round(r.rba_b,3),round(r.snr,2),round(r.freq,1),r.rate_b) for c,r in zip(cand[s],o)])
def stat(D):
    M=D[D.n_hfo>3]; o={}
    m=hfo.ols(D.rate_a,{'c':t1.csws.astype(float),'old':old.astype(float),'log':np.log10(t1.seizures),'rba':D.rba_a})
    o['csws'],o['csws_p'],o['old'],o['old_p'],o['log_p'],o['rba_p']=m.coef.c,m.p.c,m.coef.old,m.p.old,m.p.log,m.p.rba
    o['fig1_p']=hfo.ranksum(D.rate_a[young],D.rate_a[old])
    o['rate_med'],o['rate_iqr']=hfo.med_iqr(D.rate_a)
    for k in('freq','dur','amp','snr','rba_a'): o[k],o[k+'_iqr']=hfo.med_iqr(M[k])
    for k in('freq','dur','amp','snr','rba_a'): o['r_'+k],o['p_'+k]=hfo.spearman(M[k],age[M.index])[:2]
    o['r_f'],o['p_f']=hfo.spearman(M.rba_a,M.snr)[:2]
    return o
res=[]
for c in itertools.product(*opts.values()):
    D=base.copy()
    for r,s in zip(c,opts): D.loc[s]=r
    D=D.infer_objects(); D[D.columns.drop('channel')]=D[D.columns.drop('channel')].astype(float)
    res.append(stat(D))
R=pd.DataFrame(res); print(len(R),time.time()-t0)
print(pd.DataFrame({'first':R.iloc[0],'min':R.min(),'max':R.max()}).round(4).to_string())
D=base.copy()
for s in (14,25): print(s,base.loc[s,['channel','n_hfo','snr','rba_a','freq']].tolist(),row(s,rt[s],{14:'Fp1-F3',25:'F7-F3'}[s])[['channel','n_hfo','snr','rba_a','freq']].tolist()); D.loc[s]=row(s,rt[s],{14:'Fp1-F3',25:'F7-F3'}[s])
D=D.infer_objects(); D[D.columns.drop('channel')]=D[D.columns.drop('channel')].astype(float)
print(pd.DataFrame({'table1ch':R.iloc[0],'own':stat(D)}).round(4).T.to_string())
for s in rt:
    m=hfo.rate_matrix(acc,s,rt[s],mont).sum(); 
    if (m==m.max()).sum()>1: print('tie',s,m[m==m.max()].to_dict(),t1.channel[s])
E
time $P $TMPDIR/w/sets.py
```

```
24 [((1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14), np.float64(1.255), np.float64(1.257), np.float64(6.22), np.float64(136.8), np.float64(6.015384615384615)), ((1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14), np.float64(1.255), np.float64(1.257), np.float64(6.22), np.float64(136.8), np.float64(5.938461538461539)), ((1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14), np.float64(1.257), np.float64(1.259), np.float64(6.22), np.float64(136.8), np.float64(5.7846153846153845)), ((1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14), np.float64(1.258), np.float64(1.259), np.float64(6.22), np.float64(136.8), np.float64(5.923076923076923)), ((1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14), np.float64(1.258), np.float64(1.259), np.float64(6.22), np.float64(136.8), np.float64(5.969230769230769)), ((1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14), np.float64(1.259), np.float64(1.26), np.float64(6.22), np.float64(136.8), np.float64(5.938461538461539)), ((1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14), np.float64(1.258), np.float64(1.26), np.float64(6.22), np.float64(136.8), np.float64(6.015384615384615)), ((2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14), np.float64(1.259), np.float64(1.261), np.float64(6.22), np.float64(136.8), np.float64(6.061538461538461))]
26 [((1, 2, 3, 4, 6, 7, 8), np.float64(1.598), np.float64(1.598), np.float64(13.95), np.float64(116.0), np.float64(2.5428571428571427)), ((1, 2, 3, 5, 6, 7, 8), np.float64(1.594), np.float64(1.595), np.float64(13.95), np.float64(116.0), np.float64(2.5714285714285716))]
27 [((1, 2, 3), np.float64(1.148), np.float64(1.148), np.float64(12.09), np.float64(78.8), np.float64(2.933333333333333)), ((1, 2, 4), np.float64(1.148), np.float64(1.148), np.float64(12.09), np.float64(78.8), np.float64(3.3333333333333335))]
28 [((1, 2, 3, 4, 5, 6, 7), np.float64(1.895), np.float64(1.896), np.float64(8.24), np.float64(115.3), np.float64(3.7714285714285714)), ((1, 2, 3, 4, 5, 6, 8), np.float64(1.916), np.float64(1.918), np.float64(8.24), np.float64(115.3), np.float64(4.0571
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd  P=executed/cserpan-2021/.venv/bin/python
cat > $TMPDIR/w/four.py <<'E'
import os,sys
sys.path.insert(0,os.environ['TMPDIR']+'/w')
src=open(os.environ['TMPDIR']+'/w/sets.py').read().split("res=[]")[0]; exec(src)
own={s:t1.channel[s] for s in t1.index}; own.update({14:'Fp1-F3',25:'F7-F3'})
def fl(D):
    D=D.infer_objects(); D[D.columns.drop('channel')]=D[D.columns.drop('channel')].astype(float); return D
T=lambda R,ch: hfo.patient_table(acc,rms,meas,R,mont,ch)
allown=hfo.patient_table(acc,rms,meas,ra,mont)
o14=dict(t1.channel); o14[14]='Fp1-F3'; o25=dict(t1.channel); o25[25]='F7-F3'
ds={'T1':base,'T1own':T(rt,own),'T1_14':T(rt,o14),'T1_25':T(rt,o25),'ALL':allown,'ALLt1':T(ra,dict(t1.channel))}
print(pd.DataFrame({k:stat(fl(d)) for k,d in ds.items()}).round(4).to_string())
print('ALL channel differs from table:',[(s,allown.channel[s],t1.channel[s],allown.tied[s]) for s in t1.index if allown.channel[s]!=t1.channel[s]])
q=acc.assign(nt=acc.Ftrough.isna()); 
for s in t1.index:
    z=q[(q['sub']==s)&q.run.isin(rt[s])&(q.strChannelName==t1.channel[s])]
    print(s,len(z),int(z.nt.sum()),end='; ')
# homologous overlap removed
def mirror(n): return frozenset(e[:-1]+str(int(e[-1])+(1 if int(e[-1])%2 else -1)) if e[-1].isdigit() else e for e in n.split('-'))
by={frozenset(c.split('-')):c for c in mont}; twin={c:by.get(mirror(c)) for c in mont}
print()
for s,chs in {14:['Fp1-F3','F3-Cz'],25:['F7-F3','F3-C3']}.items():
    for c in chs:
        x=acc[(acc['sub']==s)&acc.run.isin(rt[s])&(acc.strChannelName==c)]; y=acc[(acc['sub']==s)&(acc.strChannelName==twin[c])]
        n=sum(((y.run==r)&(y.indStart<=b)&(y.indStop>=a)).any() for r,a,b in zip(x.run,x.indStart,x.indStop)); print(s,c,len(x),'overlap homologous',n)
E
cat > $TMPDIR/w/near.py <<'E'
import os,sys
sys.path.insert(0,os.environ['TMPDIR']+'/w'); src=open(os.environ['TMPDIR']+'/w/exact.py').read().split("v=hfo.rate")[0]; exec(src)
def job2(s):
    rng=np.random.default_rng(SEED+7); v=hfo.rate_matrix(acc,s,ra[s],mont).to_numpy(float); out=[]
    for i,j in itertools.combinations(range(len(v)),2):
        if not v[i].any() or not v[j].any(): continue
        a=v[i]@v[j]; r=np.concatenate([rng.permuted(np.tile(v[j],(50000,1)),axis=1)@v[i] for _ in range(2)])
        out.append((s,i+1,j+1,(r>a).mean(),(r>=a).mean()))
    return out
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: r=sum(ex.map(job2,sorted(t1.index,key=lambda s:-nr[s])),[])
    d=pd.DataFrame(r,columns=['sub','i','j','gt','ge']); d.to_pickle(os.environ['TMPDIR']+'/w/near.pkl')
    near=d[((d['gt']-.025).abs()<.0025)]; print(len(d),len(near)); print(near.to_string())
E
(time $P $TMPDIR/w/four.py) > $TMPDIR/w/four.out 2>&1 &
(time $P $TMPDIR/w/near.py) > $TMPDIR/w/near.out 2>&1 & wait; cat $TMPDIR/w/four.out $TMPDIR/w/near.out
```

```
24 [((1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14), np.float64(1.255), np.float64(1.257), np.float64(6.22), np.float64(136.8), np.float64(6.015384615384615)), ((1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14), np.float64(1.255), np.float64(1.257), np.float64(6.22), np.float64(136.8), np.float64(5.938461538461539)), ((1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14), np.float64(1.257), np.float64(1.259), np.float64(6.22), np.float64(136.8), np.float64(5.7846153846153845)), ((1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14), np.float64(1.258), np.float64(1.259), np.float64(6.22), np.float64(136.8), np.float64(5.923076923076923)), ((1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14), np.float64(1.258), np.float64(1.259), np.float64(6.22), np.float64(136.8), np.float64(5.969230769230769)), ((1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14), np.float64(1.259), np.float64(1.26), np.float64(6.22), np.float64(136.8), np.float64(5.938461538461539)), ((1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14), np.float64(1.258), np.float64(1.26), np.float64(6.22), np.float64(136.8), np.float64(6.015384615384615)), ((2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14), np.float64(1.259), np.float64(1.261), np.float64(6.22), np.float64(136.8), np.float64(6.061538461538461))]
26 [((1, 2, 3, 4, 6, 7, 8), np.float64(1.598), np.float64(1.598), np.float64(13.95), np.float64(116.0), np.float64(2.5428571428571427)), ((1, 2, 3, 5, 6, 7, 8), np.float64(1.594), np.float64(1.595), np.float64(13.95), np.float64(116.0), np.float64(2.5714285714285716))]
27 [((1, 2, 3), np.float64(1.148), np.float64(1.148), np.float64(12.09), np.float64(78.8), np.float64(2.933333333333333)), ((1, 2, 4), np.float64(1.148), np.float64(1.148), np.float64(12.09), np.float64(78.8), np.float64(3.3333333333333335))]
28 [((1, 2, 3, 4, 5, 6, 7), np.float64(1.895), np.float64(1.896), np.float64(8.24), np.float64(115.3), np.float64(3.7714285714285714)), ((1, 2, 3, 4, 5, 6, 8), np.float64(1.916), np.float64(1.918), np.float64(8.24), np.float64(115.3), np.float64(4.0571
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cd  P=executed/cserpan-2021/.venv/bin/python
cat > $TMPDIR/w/ex2.py <<'E'
import os,sys,time
sys.path.insert(0,os.environ['TMPDIR']+'/w'); sys.argv=['x']
from rel import *
def exact(x,y):
    x,y=np.asarray(x,int),np.asarray(y,int)
    if (x>0).sum()>(y>0).sum(): x,y=y,x
    a=int(x@y); vals,cnt=np.unique(y[y>0],return_counts=True); vals=[int(v) for v in vals]
    left,zeros=len(y),int((y==0).sum())
    st={(tuple(int(c) for c in cnt),0):1.0}; big=0; hit=0.0
    for xi in sorted((int(v) for v in x[x>0]),reverse=True):
        new={}
        for (c,s),p in st.items():
            z=left-sum(c)
            if z: new[(c,s)]=new.get((c,s),0)+p*z/left
            for k,v in enumerate(vals):
                if c[k]:
                    t=s+xi*v; q=p*c[k]/left
                    if t>a: big+=q; continue
                    key=(c[:k]+(c[k]-1,)+c[k+1:],t); new[key]=new.get(key,0)+q
        st=new; left-=1
    return big, big+sum(p for (c,s),p in st.items() if s==a), len(st)
def j(a):
    s,i,k=a; v=hfo.rate_matrix(acc,s,ra[s],mont).to_numpy(int); t=time.time(); return a,exact(v[i-1],v[k-1]),time.time()-t
if __name__=="__main__":
    d=pd.read_pickle(os.environ['TMPDIR']+'/w/near.pkl'); n=d[(d['gt']-.025).abs()<.0025]
    with ProcessPoolExecutor(4) as ex:
        for (a,r,t),g in zip(ex.map(j,n[['sub','i','j']].itertuples(index=False,name=None)),n['gt']): print(a,'est',round(g,5),'exact > %.5f >= %.5f states %d'%r,'%.1fs'%t,'PASS' if r[0]<=.025 else 'fail',flush=True)
E
time timeout 300 $P $TMPDIR/w/ex2.py
```

```
(24, 2, 7) est 0.02357 exact > 0.02424 >= 0.03198 states 1103 0.0s PASS
(21, 1, 11) est 0.02581 exact > 0.02529 >= 0.03468 states 2507 0.0s fail
(21, 3, 12) est 0.02282 exact > 0.02261 >= 0.02561 states 612031 19.1s PASS
(21, 4, 5) est 0.02342 exact > 0.02413 >= 0.03248 states 40 0.0s PASS
(21, 4, 8) est 0.02289 exact > 0.02287 >= 0.03784 states 345 0.0s PASS
(21, 6, 8) est 0.02507 exact > 0.02462 >= 0.04146 states 475 0.0s PASS
(22, 2, 10) est 0.02521 exact > 0.02495 >= 0.04203 states 293 0.0s PASS
(22, 3, 4) est 0.02652 exact > 0.02568 >= 0.03526 states 1722 0.0s fail
(22, 3, 11) est 0.02496 exact > 0.02439 >= 0.03995 states 207 0.0s PASS
(18, 1, 8) est 0.02336 exact > 0.02420 >= 0.02831 states 120902 4.8s PASS
(18, 2, 7) est 0.02305 exact > 0.02323 >= 0.02847 states 34855 1.1s PASS
(18, 4, 6) est 0.02472 exact > 0.02517 >= 0.03221 states 9581 0.3s fail
(26, 1, 8) est 0.02361 exact > 0.02421 >= 0.03357 states 678 0.0s PASS
(28, 3, 5) est 0.02443 exact > 0.02496 >= 0.04111 states 159 0.0s PASS
(29, 3, 6) est 0.02652 exact > 0.02649 >= 0.10665 states 6 0.0s fail
(19, 3, 4) est 0.02269 exact > 0.02184 >= 0.02574 states 492398 26.2s PASS
(23, 1, 3) est 0.02417 exact > 0.02357 >= 0.03215 states 1830 0.0s PASS
(13, 1, 2) est 0.02559 exact > 0.02523 >= 0.02926 states 21284 0.7s fail

real	0m27.686s
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
cat > $TMPDIR/w/edit1.py <<'E'
import json
p='entries/cserpan-2021/hfo.py'; s=open(p).read()
s=s.replace('''* Quartiles: MATLAB's prctile''','''* The limit of the reliability for many permutations (settled_reliability) is this attempt's check of how
  much the 2500 products per pair matter; no outcome is taken from another number of products.
* Quartiles: MATLAB's prctile''')
s+='''

def tail_exact(x, y):
    """P(product > actual) over all orders of the channels, for two vectors of counts. No random draws.

    Goes through the channels with events in the sparser vector, keeping the probability of each state (counts
    of the other vector not yet used, sum so far)."""
    x, y = np.asarray(x).astype(int), np.asarray(y).astype(int)
    if (x > 0).sum() > (y > 0).sum():
        x, y = y, x
    actual, left = int(x @ y), len(y)
    values, counts = np.unique(y[y > 0], return_counts=True)
    states, above = {(tuple(counts.tolist()), 0): 1.0}, 0.0
    for xi in sorted(x[x > 0].tolist(), reverse=True):
        new = {}
        for (c, total), p in states.items():
            zeros = left - sum(c)
            if zeros:
                new[c, total] = new.get((c, total), 0) + p * zeros / left
            for k, v in enumerate(values.tolist()):
                if c[k]:
                    t, q = total + xi * v, p * c[k] / left
                    if t > actual:
                        above += q
                    else:
                        key = (c[:k] + (c[k] - 1,) + c[k + 1:], t)
                        new[key] = new.get(key, 0) + q
        states, left = new, left - 1
    return above


def settled_reliability(v, seed, n=50000, window=0.0025):
    """Reliability in the limit of many permutations, and the pairs that were close to the limit.

    A pair passes for itself when no more than 2.5% of the random products are above its own. The share is
    estimated from n products; where it is within `window` of 2.5% (3.6 standard errors) it is computed exactly.
    With one pair the pooled percentile is that of the pair; with more it is taken over the n products of each."""
    rng, close, passed, actual, rand = np.random.default_rng(seed), [], [], [], []
    norm = np.linalg.norm(v, axis=1)
    for i, j in itertools.combinations(range(len(v)), 2):
        if norm[i] == 0 or norm[j] == 0:
            continue
        r, a = rng.permuted(np.tile(v[j], (n, 1)), axis=1) @ v[i], v[i] @ v[j]
        above = float((r > a + 1e-9).mean())
        if abs(above - 0.025) < window:
            above = tail_exact(v[i], v[j])
            close.append((i + 1, j + 1, above))
        passed.append(above <= 0.025)
        actual.append(a / norm[i] / norm[j])
        rand.append((r / norm[i] / norm[j]).astype(np.float32))
    if not passed:
        return np.nan, np.nan, 0, close
    each = 100 * float(np.mean(passed))
    if len(passed) == 1:
        return each, each, 1, close
    limit = np.percentile(np.concatenate(rand), 97.5, method="hazen")
    return 100 * float((np.array(actual) >= limit - 1e-6).mean()), each, len(passed), close


def _settled(job):
    return settled_reliability(*job)


def settled_table(vectors, seed, workers=4):
    """settled_reliability for a dict of patients' vectors, each with the seed given."""
    with cf.ProcessPoolExecutor(workers) as ex:
        res = dict(zip(vectors, ex.map(_settled, [(v, seed) for v in vectors.values()])))
    return pd.DataFrame({s: r[:3] for s, r in res.items()}, index=["pooled", "each", "pairs"]).T, {s: r[3] for s, r in res.items()}


def _repeat(job):
    return reliability_table(*job)


def repeat_table(accepted, runs_of, montage, minutes, seeds, workers=4):
    """reliability_table under many seeds."""
    with cf.ProcessPoolExecutor(workers) as ex:
        return list(ex.map(_repeat, [(accepted, runs_of, montage, minutes, k) for k in seeds]))
'''
open(p,'w').write(s)

nbp='entries/cserpan-2021/reproduce_cserpan_2021.ipynb'; nb=json.load(open(nbp)); C={c['id']:c for c in nb['cells']}
def rep(i,a,b,n=1):
    t=''.join(C[i]['source']); assert t.count(a)==n,(i,a,t.count(a)); C[i]['source']=t.replace(a,b).splitlines(True)
def add(after,i,typ,src,tags=None):
    c={'cell_type':typ,'id':i,'metadata':({'tags':tags} if tags else {}),'source':src.strip('\n').splitlines(True)}
    if typ=='code': c.update(execution_count=None,outputs=[])
    k=[x['id'] for x in nb['cells']].index(after); nb['cells'].insert(k+1,c); C[i]=c
rep('c001','''ALL = hfo.patient_table(accepted, rms, measures, runs_all, montage)
''','''ALL = hfo.patient_table(accepted, rms, measures, runs_all, montage)
# The same runs with the other choice of channel: T1 with a busier channel where there is one, ALL with Table 1's
busiest = dict(t1.channel)
for s in t1.index:
    m = hfo.rate_matrix(accepted, s, runs_t1[s], montage).sum()
    if m.max() > m[t1.channel[s]]:
        busiest[s] = m.idxmax()
T1own = hfo.patient_table(accepted, rms, measures, runs_t1, montage, busiest)
ALLt1 = hfo.patient_table(accepted, rms, measures, runs_all, montage, t1.channel)
''')
rep('c003','''print("Events:", len(events)''','''print("Montage used for the reliability:", len(montage), "channels, all of them in the events files (paper: 52 bipolar channels)")
print("Events:", len(events)''')
rep('c005','''print("\\nPatients with 20 min''','''lack = pd.Series({s: int(accepted[(accepted["sub"] == s) & accepted.run.isin(runs_t1[s]) & (accepted.strChannelName == t1.channel[s])].Ftrough.isna().sum()) for s in t1.index})
print("\\nEvents without a trough, left out of the mean frequency: %d of %d, in %d patients; largest share %.0f%% (patient %d)" % (
    lack.sum(), T1.n_hfo.sum(), (lack > 0).sum(), 100 * (lack / T1.n_hfo).max(), (lack / T1.n_hfo).idxmax()))
print("Number per patient:", {s: f"{n}/{T1.n_hfo[s]}" for s, n in lack.items() if n})
print("\\nPatients with 20 min''')
rep('c017','SETS = {"T1": T1, "ALL": ALL}','''# T1 and ALL as in the header. T1own: Table 1's runs, but a busier channel for patients 14 and 25.
# ALLt1: all runs, but Table 1's channel for the patients whose busiest channel is another one.
SETS = {"T1": T1, "T1own": T1own, "ALL": ALL, "ALLt1": ALLt1}
print("Channel changed against T1 in T1own:", [s for s in t1.index if T1own.channel[s] != t1.channel[s]],
      "; in ALL:", [s for s in t1.index if ALL.channel[s] != t1.channel[s]], "\\n")''')
for c in C.values():
    if c['cell_type']=='code':
        t=''.join(c['source'])
        if c['id'] not in('c041','c044','c047','c053'): t=t.replace('{name:3}','{name:5}')
        c['source']=t.splitlines(True)
rep('c041','PATIENTS = {"26 with a value": t1.rel10.notna(), "24 with 20 min or more": t1.n_int >= 4, "19 with more than 20 min": t1.n_int > 4}',
'''# Minutes by Table 1's intervals, as in the claims file, and in the last group by the deposited runs.
# By the deposited runs "20 min or more" is the same 26 patients as the first group.
PATIENTS = {"26 with a value": t1.rel10.notna(), "24 with 20 min or more": t1.n_int >= 4, "19 with more than 20 min": t1.n_int > 4,
            f"{(n_runs > 4).sum()} over 20 min, all runs": n_runs > 4}''')
add('c050','c050a','code','''
# How much the random products matter: the same analysis (2500 products per pair) under 60 more seeds, and its limit
young13 = t1.index[young & (t1.n_int == 2)].tolist()
def verdict(x):
    a, b, p, ok = five(x)
    return "reproduced" if p < 0.05 and all(ok) else "partially" if p < 0.05 else "not"
many = hfo.repeat_table(accepted, runs_all, montage, 5, [seed(c) + k for k in range(1, 61)])
for pool in POOL:
    print(f"ALL {pool:6}, 60 seeds:", pd.Series([verdict(d[pool]) for d in many]).value_counts().to_dict(),
          "; P %.4f to %.4f" % (min(five(d[pool])[2] for d in many), max(five(d[pool])[2] for d in many)))
print("Seeds under which at least one pooling meets the criterion:", sum("reproduced" in (verdict(d.pooled), verdict(d["each"])) for d in many), "of 60")
flips = {s: pd.Series([d.pooled[s] for d in many]).round(1).value_counts().to_dict() for s in t1.index}
print("Pooled, patients whose value changes with the seed (value: seeds):", {s: v for s, v in flips.items() if len(v) > 1})
print("Pooled outcome by the value of patient 13:", pd.Series([(d.pooled[13], verdict(d.pooled)) for d in many]).value_counts().to_dict())

print("\\nThe limit of many permutations: 50000 products per pair, and the pairs near the 2.5% limit computed exactly")
order = sorted(t1.index, key=lambda s: s not in (19, 21, 3, 10))
vec5 = {s: hfo.rate_matrix(accepted, s, runs_all[s], montage).to_numpy(float) for s in order}
lim5, close = hfo.settled_table(vec5, seed(c) + 1)
short = [s for s in t1.index if runs_t1[s] != runs_all[s]]
lim5_t1 = lim5.copy()
lim5_t1.loc[short] = hfo.settled_table({s: hfo.rate_matrix(accepted, s, runs_t1[s], montage).to_numpy(float) for s in short}, seed(c) + 1)[0]
print("Share of all channel orders with a higher product than the actual one, pairs near the limit (0.025 or less passes):")
print("  " + "; ".join(f"sub-{s:02d} runs {i} and {j} {p:.5f}" for s in sorted(close) for i, j, p in close[s]))
for name, d in [("ALL", lim5), ("T1", lim5_t1)]:
    for pool in POOL:
        for who, x in [("all patients", d[pool]), ("without patient 13", d[pool].drop(13))]:
            y, o = x[young.reindex(x.index)], x[old.reindex(x.index)]
            p = hfo.ranksum(y, o)
            print(f"{name:3} {pool:6} {who:18}: younger %.1f (%.1f), older %.1f (%.1f), P = %.4f" % (*hfo.med_iqr(y), *hfo.med_iqr(o), p), f"; {verdict(d[pool])}" if len(x) == 30 else "")
flip = lim5.pooled.copy()
flip[13] = 100 - flip[13]
print("ALL pooled, if patient 13 had the other value (%.0f): younger %.1f (%.1f), older %.1f (%.1f), P = %.4f" % (flip[13], *five(flip)[0], *five(flip)[1], five(flip)[2]))
print("Patient 13: intervals", t1.n_int[13], "; pairs", int(lim5.pairs[13]), "; age", t1.age[13], "; events per run", vec5[13].sum(axis=1).astype(int).tolist())
''',['claim:reliability-5min-age'])
rep('c050a','young13 = t1.index[young & (t1.n_int == 2)].tolist()\n','')
add('c053','c053a','code','''
# The limit of many permutations for the 5-min reliability (from the claim before), against the 10-min reliability
for p5, p10 in [("pooled", "pooled"), ("each", "each"), ("each", "pooled")]:
    d = (lim5[p5] - r10(c, "ALL")[p10])[g]
    n, p = hfo.signrank(d)
    print(f"ALL odd dropped, 5 min {p5:6} in the limit, 10 min {p10:6}: lower in {(d < 0).sum()}, higher in {(d > 0).sum()} of {d.notna().sum()}; P = {p:.4f}; at 100% with 5 min: {within((lim5[p5] >= 100).sum(), 10, 1)}")
''',['claim:reliability-5min-worse-than-10min'])
add('c075','c075a','markdown','''
## How much the inferred runs matter

For six patients several sets of runs fit Table 1 equally well, and the first is used above. For patient 22 the
number of HFOs alone leaves 29 sets, and Table 1's duration, amplitude and SNR pick one, so its agreement with
the paper on those measures is built in. Both choices are varied here.
''')
add('c075a','c075b','code','''
def numeric(D):
    return D.assign(**{k: D[k].astype(float) for k in D.columns if k != "channel"})
def results(D):
    """The values that decide the claims on Table 1's intervals (rate a, RBA a), and which criteria they meet."""
    d, o, lin = D[D.n_hfo > 3], {}, model(D, "rate_a", "rba_a")
    o["rate median"], o["rate iqr"] = hfo.med_iqr(D.rate_a)
    o["rate by age P"] = hfo.ranksum(D.rate_a[young], D.rate_a[old])
    o["CSWS coefficient"], o["older coefficient"], o["older P"] = lin.coef["CSWS"], lin.coef["older"], lin.p["older"]
    o["log seizures P"], o["RBA P"] = lin.p["log seizures"], lin.p["RBA"]
    for k in ["freq", "dur", "amp", "snr", "rba_a"]:
        o[k + " median"], o[k + " iqr"] = hfo.med_iqr(d[k])
        o[k + " age r"], o[k + " age P"], _ = hfo.spearman(d[k], age[d.index])
    o["snr rba r"], o["snr rba P"], _ = hfo.spearman(d.snr, d.rba_a)
    near = lambda k, e, t: abs(o[k] - e) <= t
    o["rate-median-all"] = near("rate median", 0.77, 0.077) and near("rate iqr", 2.6, 0.26)
    o["table2-csws-age"] = near("CSWS coefficient", 6.5, 2.3) and lin.p["CSWS"] < 0.05 and near("older coefficient", -1.5, 1.4) and o["older P"] < 0.05
    o["table2-seizure-frequency-rba"] = min(o["log seizures P"], o["RBA P"]) >= 0.05
    o["hfo-characteristics-medians"] = all(near(*x) for x in [("freq median", 112.6, 11.26), ("freq iqr", 22.8, 2.28), ("dur median", 43.5, 4.35),
                                          ("dur iqr", 14.1, 1.41), ("amp median", 20.5, 2.05), ("amp iqr", 11.3, 1.13)])
    o["snr-rba-medians"] = all(near(*x) for x in [("snr median", 9.4, 0.94), ("snr iqr", 5.5, 0.55), ("rba_a median", 1.3, 0.13), ("rba_a iqr", 0.4, 0.04)])
    for name, k, e, t in [("fig3a-frequency-age", "freq age", -0.558, 0.056), ("fig3d-snr-age", "snr age", 0.37, 0.037),
                          ("fig3e-rba-age", "rba_a age", -0.463, 0.046), ("fig3f-snr-rba", "snr rba", -0.453, 0.045)]:
        o[name] = near(k + " r", e, t) and o[k + " P"] < 0.05
    return o
def with_sets(options):
    """`results` for every combination of the sets of runs in `options` (patient: list of sets), the others as in T1."""
    rows = {s: [numeric(hfo.patient_table(accepted, rms, measures, {s: r}, montage, {s: t1.channel[s]})) for r in v] for s, v in options.items()}
    rest = numeric(T1).drop(list(options))
    return pd.DataFrame([results(pd.concat([rest, *combo]).sort_index()) for combo in itertools.product(*rows.values())])
def show(R):
    crit = [k for k in R if R[k].dtype == bool]
    x = R.drop(columns=crit).astype(float)
    print(pd.DataFrame({"adopted": pd.Series(results(numeric(T1)))[x.columns].astype(float), "smallest": x.min(), "largest": x.max()}).round(4).to_string())
    print("Combinations that meet the criterion, of", len(R), ":", {k: int(R[k].sum()) for k in crit})
several = {s: v for s, v in candidates.items() if len(v) > 1}
print("Sets of runs per patient:", {s: len(v) for s, v in several.items()})
show(with_sets(several))
count22 = [r for r in itertools.combinations(runs_all[22], int(t1.n_int[22])) if q.reindex(r, fill_value=0).sum() == t1.n_hfo[22]]
print("\\nPatient 22, any set of five runs with its 13 HFOs:")
show(with_sets({22: count22}))

print("\\nThe choices of runs and channel (adopted: T1), criterion met:")
print(pd.DataFrame({k: {a: b for a, b in results(numeric(D)).items() if isinstance(b, (bool, np.bool_))} for k, D in SETS.items()}).to_string())
''',['sensitivity'])
add('c075b','c075c','code','''
# The reliability with Table 1's intervals (not the adopted runs) over the same sets: range over the combinations
c = "fig2a-reliability-10min"
alt = {s: [{**{("10", odd): hfo.reliability(hfo.join_intervals(v, flag), np.random.default_rng(seed(c) + 1)) for odd, flag in ODD.items()},
            ("5", ""): hfo.reliability(v, np.random.default_rng(seed(c) + 1))}
           for v in (hfo.rate_matrix(accepted, s, r, montage).to_numpy(float) for r in sets)] for s, sets in several.items()}
for key, base in [(("10", "dropped"), r10(c, "T1")), (("10", "kept"), r10(c, "T1", odd="kept")), (("5", ""), r5("reliability-5min-age", "T1"))]:
    for k, pool in enumerate(POOL):
        rows = []
        for combo in itertools.product(*(range(len(v)) for v in several.values())):
            x = base[pool].copy()
            for s, i in zip(several, combo):
                x[s] = alt[s][i][key][k]
            x = x[PATIENTS["26 with a value"]] if key[0] == "10" else x
            rows.append((*summary(x)[:3], *by_age(x)[2:], hfo.spearman(x, T1.rate_a[x.index])[0]))
        lo, hi = np.min(rows, axis=0), np.max(rows, axis=0)
        print(f"T1 {key[0]:>2} min {key[1]:7} {pool:6}: " + "; ".join(f"{n} {a:.3g} to {b:.3g}" for n, a, b in zip(
            ["median", "iqr", "at 100%", "older median", "older iqr", "P by age", "r with rate"], lo, hi)))
''',['sensitivity'])
json.dump(nb,open(nbp,'w'),indent=1,ensure_ascii=False); open(nbp,'a').write('\n')
E
git show HEAD:entries/cserpan-2021/reproduce_cserpan_2021.ipynb | tail -c 200 | od -c | tail -4
python3 $TMPDIR/w/edit1.py && git diff --stat && python3 - <<'E'
import json
nb=json.load(open('entries/cserpan-2021/reproduce_cserpan_2021.ipynb'))
print([k for c in nb['cells'] for k in [c['id']] if '"q"' in ''.join(c['source'])]); 
for c in nb['cells']:
    t=''.join(c['source'])
    import re
    if c['cell_type']=='code' and re.search(r'^\s*(q|.*, q) = |for .*\bq\b.* in',t,re.M): print(c['id'],re.findall(r'^.*\bq\b.*=.*$',t,re.M)[:3])
E
```

```
0000240   ,  \n       "   n   b   f   o   r   m   a   t   "   :       4
0000260   ,  \n       "   n   b   f   o   r   m   a   t   _   m   i   n
0000300   o   r   "   :       5  \n   }
0000310
 entries/cserpan-2021/hfo.py                       |  80 +++++++++
 entries/cserpan-2021/reproduce_cserpan_2021.ipynb | 209 ++++++++++++++++++++--
 2 files changed, 275 insertions(+), 14 deletions(-)
[]
c008 ['q = accepted[(accepted["sub"] == 22) & (accepted.strChannelName == "Fp1-F3")].groupby("run").size()', 'only_count = sum(q.reindex(c, fill_value=0).sum() == t1.n_hfo[22] for c in itertools.combinations(range(1, 12), 5))']
c017 ['        m, q = hfo.med_iqr(D[r])']
c029 ['        m, q = hfo.med_iqr(D[r][t1.csws])']
c056 ['        m, q = hfo.med_iqr(D[col])']
c065 ['    m, q = hfo.med_iqr(d.snr)', '        m, q = hfo.med_iqr(d[col])']
```

**Agent calls Bash**

```bash
cd  P=executed/cserpan-2021/.venv/bin/python
python3 - <<'E'
p='entries/cserpan-2021/reproduce_cserpan_2021.ipynb'; s=open(p).read()
a='if q.reindex(r, fill_value=0).sum() == t1.n_hfo[22]]'; assert s.count(a)==1
s=s.replace(a,'if by_run22.reindex(r, fill_value=0).sum() == t1.n_hfo[22]]')
a='''    "count22 = ['''; assert s.count(a)==1
s=s.replace(a,'''    "by_run22 = accepted[(accepted[\\"sub\\"] == 22) & (accepted.strChannelName == t1.channel[22])].groupby(\\"run\\").size()\\n",\n    "count22 = [''')
open(p,'w').write(s)
E
cat > $TMPDIR/w/dev.py <<'E'
import sys,json,pickle,os,time
sys.path.insert(0,'entries/cserpan-2021')
import matplotlib; matplotlib.use('Agg')
import hfo
if __name__=="__main__":
    S=pickle.load(open(os.environ['TMPDIR']+'/w/s.pkl','rb'))
    hfo.scan_runs=lambda *a,**k:(S['runs'],S['rms'],S['measures'])
    nb=json.load(open('entries/cserpan-2021/reproduce_cserpan_2021.ipynb')); g={'__name__':'nb','display':print}
    for c in nb['cells']:
        if c['cell_type']!='code' or c['id'] in ('c003','c011','c012','c077','c010','c009','c014'): continue
        t=time.time(); print('\n#####',c['id'],flush=True); exec(compile(''.join(c['source']),c['id'],'exec'),g); print('## took %.1f'%(time.time()-t),flush=True)
E
date -u; time timeout 900 $P $TMPDIR/w/dev.py > $TMPDIR/w/dev.out 2>&1; tail -5 $TMPDIR/w/dev.out; grep -E "^#####|^## took" $TMPDIR/w/dev.out | paste - - | sort -t' ' -k4 -n | tail -60
```

```
Wed Dec 30 12:56:25 UTC 2026

real	2m35.835s
user	5m57.461s
sys	0m5.579s
T1 10 min kept    pooled: median 100 to 100; iqr 50 to 50; at 100% 14 to 14; older median 73.3 to 73.3; older iqr 83.3 to 91.7; P by age 0.123 to 0.153; r with rate 0.711 to 0.718
T1 10 min kept    each  : median 100 to 100; iqr 33.3 to 50; at 100% 16 to 17; older median 100 to 100; older iqr 83.3 to 91.7; P by age 0.262 to 0.428; r with rate 0.612 to 0.689
T1  5 min         pooled: median 58.3 to 58.3; iqr 71.4 to 76.2; at 100% 9 to 9; older median 50 to 50; older iqr 46.7 to 46.7; P by age 0.0999 to 0.123; r with rate 0.861 to 0.869
T1  5 min         each  : median 65.3 to 65.3; iqr 66.7 to 71.4; at 100% 10 to 10; older median 50 to 50; older iqr 42.9 to 42.9; P by age 0.075 to 0.09; r with rate 0.826 to 0.839
## took 15.2
##### c005	## took 0.0
##### c017	## took 0.0
##### c020	## took 0.0
##### c023	## took 0.0
##### c026	## took 0.0
##### c029	## took 0.0
##### c032	## took 0.0
##### c035	## took 0.0
##### c038	## took 0.0
##### c056	## took 0.0
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^##### c005/{p=1} /^##### c041/{p=0} p' $TMPDIR/w/dev.out | grep -v "rate_b" | cut -c1-420
```

```
##### c005
                                          median difference  smallest  largest  largest absolute difference  patients
frequency, mean of fmax_FR and Ftrough                0.000    -0.500    0.417                        0.500      30.0
frequency, fmax_FR                                   16.792    -0.083   74.432                       74.432      30.0
frequency, Ftrough                                   -2.341   -11.200    0.032                       11.200      30.0
frequency, spacing of crests and troughs              2.194   -17.761   51.291                       51.291      30.0
duration                                             -0.100    -0.500    0.494                        0.500      30.0
Amplpp / 2, without patient 30                        0.009    -0.048    0.045                        0.048      29.0
EventPeak2Peak / 2, without patient 30               -0.508    -4.076    0.036                        4.076      29.0
SNR                                                  -0.005    -0.050    0.038                        0.050      30.0
RBA (a), mean over intervals                          0.090     0.021    0.220                        0.220      30.0
RBA (b), whole data                                   0.095     0.027    0.765                        0.765      30.0

Patient 30: Amplpp 21.0 uV, Table 1 prints 21.0; patient 29: Amplpp 27.7, Table 1 prints 13.8
Patient 10 (one run with a large artefact): RBA (a) 1.54, (b) 2.26, Table 1 1.5

Events without a trough, left out of the mean frequency: 210 of 2367, in 22 patients; largest share 37% (patient 10)
Number per patient: {1: '3/397', 2: '12/137', 4: '19/86', 6: '13/104', 7: '22/153', 8: '23/77', 9: '7/122', 10: '79/213', 11: '7/114', 12: '2/58', 14: '2/15', 16: '2/15', 17: '4/32', 19: '1/13', 20: '1/15', 21: '1/32', 22: '1/13', 23: '1/10', 25: '7/24', 26: '1/12', 27: '1/4', 29: '1/9'}

Patients with 20 min or more: deposited runs 26 ; Table 1 24 ; paper's N for 10-min intervals: 26
[... 188 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^##### c050a/{p=1} /^##### c053$/{p=0} /^##### c053a/{p=1} p' $TMPDIR/w/dev.out | cut -c1-2500; grep -E "over 20 min" $TMPDIR/w/dev.out
```

```
##### c050a
ALL pooled, 60 seeds: {'not': 30, 'reproduced': 30} ; P 0.0221 to 0.0800
ALL each  , 60 seeds: {'reproduced': 26, 'partially': 23, 'not': 11} ; P 0.0103 to 0.0802
Seeds under which at least one pooling meets the criterion: 39 of 60
Pooled, patients whose value changes with the seed (value: seeds): {13: {0.0: 30, 100.0: 30}, 21: {48.5: 39, 47.0: 21}, 25: {18.2: 59, 16.7: 1}, 26: {21.4: 53, 25.0: 7}}
Pooled outcome by the value of patient 13: {(0.0, 'not'): 30, (100.0, 'reproduced'): 30}

The limit of many permutations: 50000 products per pair, and the pairs near the 2.5% limit computed exactly
Share of all channel orders with a higher product than the actual one, pairs near the limit (0.025 or less passes):
  sub-13 runs 1 and 2 0.02523; sub-18 runs 1 and 8 0.02420; sub-18 runs 2 and 7 0.02323; sub-18 runs 4 and 6 0.02517; sub-21 runs 1 and 11 0.02529; sub-21 runs 4 and 5 0.02413; sub-21 runs 6 and 8 0.02462; sub-22 runs 2 and 10 0.02495; sub-22 runs 3 and 4 0.02568; sub-22 runs 3 and 11 0.02439; sub-23 runs 1 and 3 0.02357; sub-24 runs 2 and 7 0.02424; sub-25 runs 2 and 12 0.02762; sub-26 runs 1 and 8 0.02421; sub-28 runs 3 and 5 0.02496; sub-29 runs 3 and 6 0.02649; sub-30 runs 4 and 5 0.02789
ALL pooled all patients      : younger 83.1 (71.8), older 33.3 (46.7), P = 0.0800 ; not
ALL pooled without patient 13: younger 85.7 (62.9), older 33.3 (46.7), P = 0.0352 
ALL each   all patients      : younger 91.3 (63.7), older 33.3 (46.7), P = 0.0499 ; reproduced
ALL each   without patient 13: younger 99.3 (56.9), older 33.3 (46.7), P = 0.0199 
T1  pooled all patients      : younger 83.1 (69.0), older 50.0 (46.7), P = 0.0999 ; not
T1  pooled without patient 13: younger 85.7 (62.9), older 50.0 (46.7), P = 0.0460 
T1  each   all patients      : younger 91.7 (59.5), older 50.0 (46.7), P = 0.0683 ; not
T1  each   without patient 13: younger 100.0 (50.6), older 50.0 (46.7), P = 0.0289 
ALL pooled, if patient 13 had the other value (100): younger 92.9 (59.1), older 33
[... 289 more lines not kept]
```

**Agent calls Bash**

```bash
grep "rate_b" $TMPDIR/w/dev.out | grep -E "T1own|ALLt1" | cut -c1-230
cd 
cat > $TMPDIR/w/edit2.py <<'E'
import json
nbp='entries/cserpan-2021/reproduce_cserpan_2021.ipynb'; nb=json.load(open(nbp)); C={c['id']:c for c in nb['cells']}
def rep(i,a,b):
    t=''.join(C[i]['source']); assert t.count(a)==1,(i,a,t.count(a)); C[i]['source']=t.replace(a,b).splitlines(True)
def put(i,t): C[i]['source']=t.strip('\n').splitlines(True)
def add(after,i,t):
    c={'cell_type':'markdown','id':i,'metadata':{},'source':t.strip('\n').splitlines(True)}
    nb['cells'].insert([x['id'] for x in nb['cells']].index(after)+1,c); C[i]=c
rep('c000','''below). Both are assumptions, and an outcome that depends on them is marked so.
''','''below). Both are assumptions, and an outcome that depends on them is marked so. The paper never says that it used
two selections; that is inferred here from its counts, after seeing the data.

The two differ in the channel as well as in the runs, so two more rows separate them. **T1own** has Table 1's
runs, with the busiest channel for patients 14 and 25, where Table 1 names a channel with one HFO less.
**ALLt1** has all runs, with Table 1's channel. How much the inferred runs matter is tested near the end.
''')
rep('c004','''the runs are what the README says. No run is a copy of another.''','''the runs are what the README says. No run is a copy of another. The reliability uses all 52 bipolar channels.''')
rep('c006','''The number of patients with 20 min''','''Of the 2367 events used, 210 have no trough and are left out of the mean frequency, 79 of them in patient 10
(37% of its events). Agreement with Table 1 on the number of HFOs, duration, amplitude and SNR is partly built
in, because the runs were matched on them; the frequency and the RBA were not used in the matching.

The number of patients with 20 min''')
put('c018','''
**Result: reproduced, on an assumption.** With Table 1's intervals and reading (a) the median is 0.775 and
the iqr 2.58 HFO/min, whichever channel patients 14 and 25 have. With all deposited runs the median holds
(0.75 to 0.78) and the iqr is 2.27, out of tolerance. Reading (b) gives a median above 9 HFO/min and is not
the paper's rate.
''')
rep('c021','all four values are within tolerance with either selection (P = 0.017 with all runs)','all four values are within tolerance with every choice of runs and channel (P = 0.017 with all runs)')
rep('c024','The test is not significant for the other selection and rate reading either (P 0.556 to 0.892).','The test is not significant in any other row either (P 0.526 to 0.892).')
rep('c027','other three rows','other rows')
rep('c030','values are within tolerance with either selection.','values are within tolerance with every choice of runs and channel.')
rep('c030','genetic one 5.73 HFO/min. One','genetic one 5.73 HFO/min. This holds for medians. One')
rep('c033','The other selection and rate reading agree','The other rows agree')
rep('c036','threshold (P 0.0498 to 0.057), so its significance depends on the intervals used.','threshold (P 0.0498 to 0.058 over the RBA windows, trimming and choice of channel, below 0.05 in one row of\neight), so its significance depends on the intervals used. Trimming changes nothing with Table 1\'s intervals.')
rep('c039','with either selection, RBA window and data preparation','with any choice of runs, channel, RBA window and data preparation')
rep('c042','combination has all three values within tolerance (pooled, 93.3%, 50 and 13 of 26), which would be\npartially reproduced. With Table 1\'s intervals it is the other way round, all three hold only when the odd\ninterval is kept.','combination has all three values within tolerance (pooled, 93.3%, 50 and 13 of 26), which would be\npartially reproduced. It also rests on using all runs. With Table 1\'s intervals it is the other way round,\nall three hold only when the odd interval is kept, and with it dropped the iqr is 36.7, which would be\npartially reproduced.')
rep('c045','The outcome rests on dropping the odd interval.','The outcome rests on dropping the odd interval, a reading that entered the claims file after this attempt asked\nabout it with results on the data in hand.')
rep('c047','print("r under five seeds','print("ALL, odd dropped, pooled, with the rate of Table 1\'s channel (ALLt1): r = %.3f, P = %.1e, n = %d" % hfo.spearman(r10(c, "ALL").pooled[g], ALLt1.rate_a[g]))\nprint("r under five seeds')
put('c051','''
**Result: reproduced, on an assumption, at the threshold, and dependent on the random permutations.** With all
deposited runs and the percentile per pair, all four values are within tolerance and P = 0.045 under the
claim's seed, which meets the criterion. The other four seeds give P 0.080, 0.051, 0.089 and 0.023. The
pooled reading does not meet it under the claim's seed (P = 0.080). The outcome is that of the claim's seed, as the
protocol asks, and it is not a stable one.
''')
add('c050a','c050b','''
**How far the permutations decide it.** Over 60 more seeds the pooled reading meets the criterion in 30 and is not
significant in 30, and the reading per pair meets it in 26. In the pooled reading one patient decides.
Patient 13 (0.7 years) has two intervals and so one pair, and 2.523% of all channel orders give a higher product than
the actual one, where 2.5% is the limit. Its reliability is 100% or 0% by chance. Whenever it is 100% the
values are the paper's (92.9 (59.1), 33.3 (46.7), P = 0.0234), and whenever it is 0% they are not significant.

With the permutations taken to their limit patient 13 fails. The pooled reading then gives 83.1 (71.8) against 33.3
(46.7), P = 0.080, not reproduced. The reading per pair gives 91.3 (63.7) against 33.3 (46.7), P = 0.0499, and
meets the criterion by the smallest margin. The Methods ask for more than two 5-min intervals, which patient 13
does not have; without it P is 0.035 (pooled) and 0.020 (per pair).

With Table 1's intervals the older group's median is 50%, out of tolerance, and neither reading is significant in
the limit. The younger children have the higher median in every row.
''')
# the Result cell closes the section
k=[c['id'] for c in nb['cells']]; r=nb['cells'].pop(k.index('c051')); nb['cells'].insert([c['id'] for c in nb['cells']].index('c050b')+1,r)
put('c054','''
**Result: reproduced, on an assumption.** With all runs, the odd interval dropped and pooled products the 5-min
reliability is lower in 15 of 26 patients and higher in 2 (P = 0.0039), and 9 patients reach 100%, within one
of the paper's 10. This holds under all five seeds (9 or 10 patients), with the odd interval kept (P =
0.0036) and with Table 1's intervals (P = 0.0061, 10 patients). The assumption is the pooling. With the 5-min percentile
per pair the test holds and the count is 8 under the claim's seed, out of tolerance, and 9 under the four
others. In the limit of many permutations it is 9 under both readings.
''')
k=[c['id'] for c in nb['cells']]; r=nb['cells'].pop(k.index('c053a')); nb['cells'].insert([c['id'] for c in nb['cells']].index('c053')+1,r)
put('c057','''
**Result: reproduced, on an assumption.** With Table 1's intervals and channel all six values agree closely
(112.6 Hz, iqr 22.8; 43.5 ms, 14.1; 20.5 uV, 11.3). The outcome rests on the channel, not on the runs. With all
runs and Table 1's channel all six are within tolerance too (frequency iqr 23.3 Hz). With the busiest channel for
patient 25 the iqr of the frequency is 16.9 Hz with Table 1's runs and 17.8 Hz with all runs, out of tolerance, which
would be partially reproduced. The frequency is the mean of the stored crest and trough
frequencies. The spacing of crests and troughs also meets the tolerances (117.4 Hz, iqr 25.1), and
`fmax_FR` alone does not (128.6 Hz).
''')
put('c060','''
**Result: reproduced, on an assumption.** The frequency falls with age, r = -0.562 (P = 0.0015), with Table 1's
intervals and channel, and r is within tolerance with its runs and the busiest channel (-0.536) and with all runs
and its channel (-0.520). With all runs and the busiest channel r = -0.493 (P = 0.0065), significant but
just out of tolerance. The result rests on the frequency measure, the mean of the stored crest and trough
frequencies. The two readings the criterion names fail, the spacing of crests and troughs in the filtered
signal (r = 0.039) and `fmax_FR` alone (r = -0.260, P = 0.174).
''')
put('c066','''
**Result: reproduced, on an assumption.** With Table 1's intervals and patients with more than 3 HFOs, the SNR
is 9.41 (iqr 5.52) and the RBA, averaged over intervals, 1.40 uV (iqr 0.44), all within tolerance. The iqr of
the RBA is 0.437 where the limit is 0.44. With all deposited runs the RBA median is 1.54 uV, out of
tolerance, with either choice of channel. The RBA lies above Table 1's in every patient, so the paper's formula
is not recovered.
''')
put('c069','''
**Result: reproduced, on an assumption.** The SNR rises with age, r = 0.376 (P = 0.044, n = 29), with Table 1's
intervals, and the values are the same with all runs and Table 1's channel. With all runs and the busiest
channel r = 0.367 and P is 0.0503. With patient 30 (2 HFOs) included the correlation is not significant (r =
0.267, P = 0.154).
''')
put('c072','''
**Result: reproduced, on an assumption.** The RBA falls with age, r = -0.448 (P = 0.015, n = 29) with Table 1's
intervals, for reading (a) of the RBA. With all runs r = -0.424 (P = 0.022) on the busiest channel, within
tolerance, and -0.394 (P = 0.035) on Table 1's, out of it, which would be partially reproduced. Reading (b) with Table
1's intervals is significant and out of tolerance. With all 30 patients P is above 0.05 for both readings.
''')
put('c075','''
**Result: reproduced, on an assumption.** The SNR falls with the RBA, r = -0.442 (P = 0.016, n = 29), with Table
1's intervals and channel and RBA reading (a). It rests on both. For the same patients and reading, Table 1's
intervals with the busiest channel for patients 14 and 25 give r = -0.364 (P = 0.053), all runs with the busiest
channel -0.334 (P = 0.077), and all runs with Table 1's channel -0.385 (P = 0.039), which is significant and out of
tolerance. Reading (b) of the RBA is not significant for these patients in any row.
''')
add('c075c','c075d','''
**What this shows.** Which of the equally good sets is used for the six patients makes no difference. Over all 1152
combinations every criterion is met, the P value of the older group stays between 0.0449 and 0.0451, and the iqr of
the RBA between 0.434 and 0.437. The reliability with Table 1's intervals does move (with the odd interval
dropped and pooled products, the iqr is 33.3 to 36.7%), and it is not the adopted one.

The set chosen for patient 22 matters more. Of the 29 sets with its 13 HFOs, 11 keep the RBA and SNR medians
within tolerance, 26 keep the SNR's relation to age, 21 the RBA's relation to age and 23 the relation
between the two. The other sets include one or both of the runs with large artefacts, or have other events. The five
other outcomes in the table do not depend on it.

Of the nine outcomes in the last table, five change when all runs are used with Table 1's channel, and two when Table
1's runs are used with the busiest channel. Only the absence of a relation with seizure frequency and RBA (Table 2)
holds in every column.
''')
t=''.join(C['c078']['source'])
def r(a,b):
    global t; assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
r('| fig3e-rba-age | reproduced | |','| fig3e-rba-age | reproduced | yes |')
r('| yes, and depends on the seed |','| yes, at the threshold, and depends on the seed |')
r('''  than one set of runs fits, and the first is used. For patient 22 the counts fit 29 sets, and the event
  duration, amplitude and SNR of Table 1 pick one. Table 1's channel is used, which for patients 14 and
  25 has one HFO less than another channel. The agreement of the medians with the paper is therefore in
  part built in for patient 22.
''','''  than one set of runs fits, and the first is used; the others change no outcome. For patient 22 the counts
  fit 29 sets, and the event duration, amplitude and SNR of Table 1 pick one. The agreement with the paper on
  those measures is therefore in part built in for patient 22, and four outcomes (the RBA and SNR medians and
  Figure 3D, 3E and 3F) would not hold with every one of the 29 sets.
* Table 1's channel is used, which for patients 14 and 25 has one HFO less than another channel. With the
  busiest one, the median HFO measures would be partially reproduced and Figure 3F not reproduced.
* The frequency is the mean of the stored crest and trough frequencies, chosen because it fits the words of the
  Methods and gives Table 1's values. Figure 3A rests on it.
''')
r('''interval dropped, and the percentile pooled over a patient's pairs (per pair for the 5-min claim on age).''','''interval dropped, and the percentile pooled over a patient's pairs (per pair for the 5-min claim on age). The
  rates and HFO measures use Table 1's runs and the reliability all of them, which the paper does not say.
* The 5-min difference between the age groups is at the threshold. The permutations decide it, through one pair of
  intervals of patient 13 in the pooled reading; in their limit P is 0.080 (pooled) and 0.0499 (per pair).''')
r('''runs of patient 22 hold large artefacts. Of the twelve outcomes marked as resting on an assumption,
  nine change with the runs used. The other three rest on how an odd interval is treated (Figure 2A and 2B)
  and on the pooling (5-min against 10-min).''','''runs of patient 22 hold large artefacts. Of the thirteen outcomes marked as resting on an assumption,
  seven change with the runs used when the channel stays Table 1's, and three more (the median HFO measures,
  Figure 3A and 3D) when the busiest channel of all runs goes with them. The other three rest on how an odd
  interval is treated (Figure 2A and 2B) and on the pooling (5-min against 10-min).''')
t=t.replace('and four outcomes (the RBA and SNR medians and\n  Figure 3D, 3E and 3F)','and four outcomes (the SNR and RBA medians and\n  Figure 3D, 3E and 3F)')
C['c078']['source']=t.splitlines(True)
json.dump(nb,open(nbp,'w'),indent=1,ensure_ascii=False); open(nbp,'a').write('\n')
y='entries/cserpan-2021/entry.yaml'; s=open(y).read(); open(y,'w').write(s.replace('runtime_minutes: 4','runtime_minutes: 5'))
E
python3 $TMPDIR/w/edit2.py; python3 -c "
import json;print([c['id'] for c in json.load(open('entries/cserpan-2021/reproduce_cserpan_2021.ipynb'))['cells']][48:85])"; date -u
(time python3 tools/entry.py all entries/cserpan-2021) 2>&1 | tail -15; date -u
```

```
T1own rate_b: P = 0.0248 (paper 0.021); n = 16, 14
ALLt1 rate_b: P = 0.0235 (paper 0.021); n = 16, 14
T1own rate_b: focal 10.18 (iqr 17.45, n 21), generalized 9.20 (iqr 18.25, n 9), P = 0.892
ALLt1 rate_b: focal 10.18 (iqr 17.36, n 21), generalized 8.65 (iqr 16.20, n 9), P = 0.892
T1own rate_b: structural 12.15 (iqr 19.24, n 19), genetic 25.40 (iqr 25.15, n 5), P = 0.477
ALLt1 rate_b: structural 12.15 (iqr 18.90, n 19), genetic 22.67 (iqr 25.75, n 5), P = 0.477
T1own rate_b: CSWS median 60.033 (paper 6.1, tolerance 0.61: OUT); iqr 43.744 (paper 4.7, tolerance 0.47: OUT); others {'focal': 10.18, 'generalized': 9.2, 'structural': 12.15, 'genetic': 25.4, 'no CSWS': 8.43}
ALLt1 rate_b: CSWS median 60.033 (paper 6.1, tolerance 0.61: OUT); iqr 44.056 (paper 4.7, tolerance 0.47: OUT); others {'focal': 10.18, 'generalized': 8.65, 'structural': 12.15, 'genetic': 22.67, 'no CSWS': 8.3}
T1own rate_b: all patients r = -0.070, P = 0.715, n = 30; subgroup (a) r = 0.329, P = 0.324, n = 11; subgroup (b) r = 0.273, P = 0.307, n = 16
ALLt1 rate_b: all patients r = -0.065, P = 0.732, n = 30; subgroup (a) r = 0.337, P = 0.311, n = 11; subgroup (b) r = 0.278, P = 0.297, n = 16
T1own rate_b rba_a as is  : CSWS  58.12 P 2.0e-07; older -11.67 (-22.29 to -1.05) P 0.0326; holds: [False, False]
T1own rate_b rba_a trimmed: CSWS  58.12 P 2.0e-07; older -11.67 (-22.29 to -1.05) P 0.0326; holds: [False, False]
T1own rate_b rba_b as is  : CSWS  57.48 P 2.9e-07; older -10.90 (-21.54 to -0.26) P 0.0450; holds: [False, False]
T1own rate_b rba_b trimmed: CSWS  57.48 P 2.9e-07; older -10.90 (-21.54 to -0.26) P 0.0450; holds: [False, False]
ALLt1 rate_b rba_a as is  : CSWS  58.03 P 2.2e-07; older  -9.63 (-20.03 to 0.77) P 0.0680; holds: [False, False]
ALLt1 rate_b rba_a trimmed: CSWS  58.05 P 2.1e-07; older  -9.70 (-20.09 to 0.69) P 0.0660; holds: [False, False]
ALLt1 rate_b rba_b as is  : CSWS  57.53 P 3.2e-07; older  -9.01 (-19.68 to 1.66) P 0.0943; holds: [False, False]
ALLt1 rate_b rba_b trimmed: CS
[... 18 more lines not kept]
```

**Agent**

Clean run passes in 179 s. Checking my text against the executed numbers turned up three small wording fixes. I'll make those with the README update, then write the record.

**Agent calls Bash**

```bash
cd 
cat > $TMPDIR/w/edit3.py <<'E'
import json
nbp='entries/cserpan-2021/reproduce_cserpan_2021.ipynb'; nb=json.load(open(nbp)); C={c['id']:c for c in nb['cells']}
def rep(i,a,b):
    t=''.join(C[i]['source']); assert t.count(a)==1,(i,a,t.count(a)); C[i]['source']=t.replace(a,b).splitlines(True)
rep('c039','0.024 to 0.037','0.024 to 0.039')
rep('c057','for\npatient 25 the iqr','for\npatients 14 and 25 the iqr')
rep('c057','17.8 Hz with all runs, out','17.8 Hz with all runs (where three more patients change channel), out')
rep('c075d','11 keep the RBA and SNR medians\nwithin tolerance, 26 keep','11 meet the criterion on the SNR\nand RBA medians, 26 keep')
rep('c075d',' The other sets include one or both of the runs with large artefacts, or have other events. The five\nother',' The five\nother')
json.dump(nb,open(nbp,'w'),indent=1,ensure_ascii=False); open(nbp,'a').write('\n')
p='entries/cserpan-2021/README.md'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r('| Ripple band activity decreases with age | Reproduced |','| Ripple band activity decreases with age | Reproduced (assumption) |')
r('Reproduced (assumption, depends on the seed)','Reproduced (assumption, at the threshold, depends on the seed)')
r('''them. The notebook shows both everywhere.
''','''them. The notebook shows both everywhere, with the busiest channel and with the one Table 1 names. Which of
the sets of runs that fit Table 1 equally well is used changes no outcome.

The 5-min age difference lies at the threshold (P = 0.045 under the claim's seed). One pair of intervals of one
patient decides the pooled reading, and in the limit of many permutations P is 0.080 pooled and 0.0499 per pair.
The first verifier would call it not reproduced; the attempt record gives both views.
''')
r('It takes about three minutes','It takes about four minutes')
open(p,'w').write(s)
E
python3 $TMPDIR/w/edit3.py
grep -nE "—|\brather\b" entries/cserpan-2021/{README.md,hfo.py,reproduce_cserpan_2021.ipynb} | cut -c1-200
python3 $TMPDIR/dump.py executed/cserpan-2021/reproduce_cserpan_2021.ipynb 0 60 | grep -E "Montage used|ALLt1\): r =|^ALL (pooled|each)|60 seeds"
(time python3 tools/entry.py all entries/cserpan-2021) 2>&1 | tail -6; date -u
```

```
print("Montage used for the reliability:", len(montage), "channels, all of them in the events files (paper: 52 bipolar channels)")
Montage used for the reliability: 52 channels, all of them in the events files (paper: 52 bipolar channels)
print("ALL, odd dropped, pooled, with the rate of Table 1's channel (ALLt1): r = %.3f, P = %.1e, n = %d" % hfo.spearman(r10(c, "ALL").pooled[g], ALLt1.rate_a[g]))
ALL, odd dropped, pooled, with the rate of Table 1's channel (ALLt1): r = 0.718, P = 3.7e-05, n = 26
ALL pooled seed +0   : younger 83.1 (71.8), older 33.3 (46.7), P = 0.0800, [False, False, True, True], not
ALL each   seed +0   : younger 90.0 (63.7), older 33.3 (46.7), P = 0.0451, [True, True, True, True], reproduced
ALL pooled seed +1000: younger 83.1 (71.8), older 33.3 (46.7), P = 0.0800, [False, False, True, True], not
ALL each   seed +1000: younger 91.3 (69.5), older 33.3 (46.7), P = 0.0802, [True, False, True, True], not
ALL pooled seed +2000: younger 83.1 (71.8), older 33.3 (46.7), P = 0.0800, [False, False, True, True], not
ALL each   seed +2000: younger 89.9 (65.5), older 33.3 (41.1), P = 0.0508, [True, False, True, False], not
ALL pooled seed +3000: younger 83.1 (71.8), older 33.3 (46.7), P = 0.0800, [False, False, True, True], not
ALL each   seed +3000: younger 89.9 (70.1), older 33.3 (46.7), P = 0.0891, [True, False, True, True], not
ALL pooled seed +4000: younger 92.9 (59.1), older 33.3 (46.7), P = 0.0234, [True, True, True, True], reproduced
ALL each   seed +4000: younger 99.7 (53.8), older 33.3 (46.7), P = 0.0234, [True, True, True, True], reproduced
    print(f"ALL {pool:6}, 60 seeds:", pd.Series([verdict(d[pool]) for d in many]).value_counts().to_dict(),
ALL pooled, 60 seeds: {'not': 30, 'reproduced': 30} ; P 0.0221 to 0.0800
ALL each  , 60 seeds: {'reproduced': 26, 'partially': 23, 'not': 11} ; P 0.0103 to 0.0802
ALL pooled all patients      : younger 83.1 (71.8), older 33.3 (46.7), P = 0.0800 ; not
ALL pooled without patient 13: younger 85.7 (62.9), old
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
cat > $TMPDIR/w/rec.py <<'E'
import yaml
p='attempts/cserpan-2021-01.yaml'; src=open(p).read(); d=yaml.safe_load(src)
W=next((w for w in range(90,125) if yaml.dump(d,sort_keys=False,allow_unicode=True,width=w)==src),None); print('roundtrip width',W)
O={o['claim']:o for o in d['outcomes']}
old='where several sets fit (patients 24 and 26 to 30) the first is used.'
for o in O.values():
    for i,x in enumerate(o.get('deviations',[])):
        o['deviations'][i]=x.replace(old,old+' The other sets change no outcome.').replace('With all deposited runs the outcome would differ (see the notes).','Which outcome other runs or channels would give is in the notes.')
def dev(c,a,b):
    k=[i for i,x in enumerate(O[c]['deviations']) if a in x]; assert len(k)==1,(c,a,k); O[c]['deviations'][k[0]]=O[c]['deviations'][k[0]].replace(a,b)
def note(c,a,b):
    n=O[c]['notes']; assert n.count(a)==1,(c,a,n.count(a)); O[c]['notes']=n.replace(a,b)
Q="Question for the paper's authors"
CH="Assumption. The channel is the one Table 1 names. For patients 14 and 25 another channel has one HFO more (16 against 15 and 25 against 24), so it is not strictly the channel with the highest rate. It is adopted because Table 1 gives it as the paper's channel."
note('rate-median-all','With all deposited runs the median is 0.775 and the iqr 2.268, out of tolerance','The same with the busiest channel for patients 14 and 25. With all deposited runs the median is 0.775 (0.750 on Table 1\'s channel) and the iqr 2.268, out of tolerance')
note('rate-csws-highest','One patient without CSWS','The claim holds for medians only. One patient without CSWS')
note('table2-csws-age','(0.0498 trimmed; RBA (b) 0.0570 and 0.0547), so','(0.0498 trimmed; RBA (b) 0.0570 and 0.0547; 0.0525 to 0.0583 on Table 1\'s channel), so')
note('table2-csws-age','changes nothing here.','changes nothing here. With the busiest channel for patients 14 and 25 P is 0.0431. Over the 1152 combinations of equally good sets of runs P is 0.0449 to 0.0451, and over the 29 sets that fit patient 22\'s HFO count 0.0436 to 0.0479.')
note('table2-seizure-frequency-rba','(P 0.024 to 0.037)','(P 0.024 to 0.039)')
note('fig2a-reliability-10min','dropped, the iqr is 36.7 or less.','dropped, the iqr is 36.7 or less, which would be partially reproduced.')
note('fig2a-reliability-10min','The percentile per pair gives','Of the 20 patients with more than 20 min by the deposited runs, 11 are at 100% (iqr 45), also within tolerance. The percentile per pair gives')
A='The paper has 26 patients with enough data'
for c in ['fig2a-reliability-10min','fig2b-reliability-10min-age','fig2c-reliability-rate','reliability-5min-age']:
    dev(c,A,'The paper does not say that it used two selections; this is inferred from its counts, after seeing the data. '+A)
for c in ['fig2a-reliability-10min','fig2b-reliability-10min-age']:
    dev(c,'The paper does not state it. With it kept','The paper does not state it, and the claims file took it up after this attempt asked about it with results on the data in hand. With it kept')
note('fig2c-reliability-rate','Per pair 0.712;','With the rate of Table 1\'s channel r = 0.718. Per pair 0.712;')
O['reliability-5min-age']['notes']=("All runs, percentile per pair, younger 90.0% (iqr 63.7), older 33.3% (iqr 46.7), P = 0.0451, all within tolerance, which meets the criterion under the claim's seed. The pooled reading does not (83.1 (71.8), 33.3 (46.7), P = 0.0800). The result is at the threshold and depends on the permutations. "
"Under the seeds +1000 to +4000 the reading per pair gives P of 0.0802, 0.0508, 0.0891 and 0.0234, with younger medians of 89.9 to 99.7 (iqr 53.8 to 70.1) and older ones of 33.3 (iqr 41.1 to 46.7); the pooled reading gives 0.0800 under three of them and 0.0234 under the last. Over 60 more seeds the pooled reading meets the criterion in 30 and the reading per pair in 26, and at least one of them in 39. "
"In the pooled reading patient 13 decides. It has one pair of intervals, and 2.523% of all channel orders give a higher product than the actual one, where 2.5% is the limit (computed exactly). When it passes, the values are the paper's (92.9 (59.1), 33.3 (46.7), P = 0.0234). In the limit of many permutations it fails. The pooled reading then gives P = 0.0800, not reproduced, and the reading per pair 91.3 (63.7), 33.3 (46.7), P = 0.0499, which still meets the criterion. "
"Without patient 13, which has two intervals where the Methods ask for more than two, P is 0.0352 and 0.0199. With Table 1's intervals the older median is 50 to 55% and the claim would not be reproduced under this seed (P 0.0683 and 0.0999), nor in the limit. The younger median is higher in every run. The verifier of round 1 would give not reproduced (see verifications). Questions for the paper's authors as in fig2a, and whether patient 13 was at 100%.")
dev('reliability-5min-age','Of the two poolings the criterion allows,','Assumption. Of the two poolings the criterion allows,')
dev('reliability-5min-age','and the pooled one does not.','and the pooled one does not. The other reliability claims use the pooled one.')
note('reliability-5min-worse-than-10min','it is 9 under the four other seeds.','it is 9 under the four other seeds, and 9 under both poolings in the limit of many permutations.')
note('hfo-characteristics-medians',"With all deposited runs the medians are 116.00, 43.45 and 20.52, and the iqr of the frequency is 17.81, out of tolerance, which would be partially reproduced.","The outcome rests on the channel, not on the runs. With all deposited runs and Table 1's channel all six are within tolerance too (frequency 114.19, iqr 23.30). With the busiest channel the iqr of the frequency is 16.93 with Table 1's runs and 17.81 with all runs, out of tolerance, which would be partially reproduced.")
note('hfo-characteristics-medians',"which intervals were used.","which intervals and which channel were used for patients 14 and 25.")
note('fig3a-frequency-age',"With all deposited runs r = -0.493, P = 0.0065, just out of tolerance, which would be partially reproduced.","Also within tolerance with Table 1's runs and the busiest channel (-0.536) and with all runs and Table 1's channel (-0.520). With all runs and the busiest channel r = -0.493, P = 0.0065, just out of tolerance, which would be partially reproduced.")
note('fig3a-frequency-age',"gives r = 0.039 and fmax_FR alone r = -0.260 (P = 0.174), so","gives r = 0.039 and fmax_FR alone r = -0.260 (P = 0.174), the two readings the criterion names, and both would be not reproduced, so")
for c in ['hfo-characteristics-medians','fig3a-frequency-age']:
    dev(c,'Frequency is the mean of the stored','Assumption. Frequency is the mean of the stored')
    dev(c,'are shown beside it.','are shown beside it. The choice was made after seeing that it matches Table 1. Of the 2367 events used, 210 have no trough and are left out of the mean (79 of 213 in patient 10).')
P22=lambda n:f" Of the 29 sets of runs that fit patient 22's HFO count, {n} meet the criterion; the one used also fits Table 1's duration, amplitude and SNR."
note('snr-rba-medians','which would be not reproduced.',"which would be not reproduced; on Table 1's channel the RBA is still 1.536."+P22(11))
note('fig3d-snr-age','so the coefficient holds and the test does not.',"so the coefficient holds and the test does not; with all runs and Table 1's channel both hold (P = 0.0443), so this rests on the channel that goes with the runs."+P22(26))
o=O['fig3e-rba-age']; o['notes']=("RBA (a), r = -0.448, P = 0.0148, n = 29. With all deposited runs r = -0.424, P = 0.0218 on the busiest channel, also within tolerance, and -0.394, P = 0.0346 on Table 1's, out of tolerance, which would be partially reproduced."+P22(21)+" RBA (b) gives r = -0.405 (P = 0.029), out. With all 30 patients r = -0.344 (P = 0.063). Question for the paper's authors: which intervals were used.").replace("authors: which","authors, which intervals were used").replace("used intervals were used","used")
k=list(o); new={}
for a in k:
    if a=='notes': new['assumed']=True
    new[a]=o[a]
d['outcomes'][[x['claim'] for x in d['outcomes']].index('fig3e-rba-age')]=O['fig3e-rba-age']=new
new['deviations'][0]=O['fig3d-snr-age']['deviations'][0]
note('fig3f-snr-rba','which would be not reproduced.',"which would be not reproduced; on Table 1's channel -0.385, P = 0.0393, partially reproduced. With Table 1's runs and the busiest channel for patients 14 and 25 r = -0.364, P = 0.0526, not reproduced, so it rests on the channel too."+P22(23))
for c in ['hfo-characteristics-medians','fig3f-snr-rba','fig3a-frequency-age','fig3d-snr-age','snr-rba-medians','fig3e-rba-age']:
    O[c]['deviations'].insert(1,CH)
F=d['findings']; s=F[0]['statement']; a="Nine of the paper's findings change outcome with the runs used."; assert a in s
F[0]['statement']=s.replace(a,"Seven of the paper's findings change outcome with the runs used when the channel stays that of Table 1, and three more when the busiest channel of all runs goes with them.")
F.append({'kind':'paper_inconsistency','about':'paper','statement':"Table 1 names as the channel with the highest rate one that has one HFO less than another in the deposited events, for patient 14 (F3-Cz with 15, Fp1-F3 with 16) and patient 25 (F3-C3 with 24, F7-F3 with 25). With the busier channels the iqr of the frequency is 16.9 Hz against the paper's 22.8, and the correlation of SNR and RBA is -0.364 (P = 0.053) against -0.453. Question for the authors, how was the channel chosen?"})
F.append({'kind':'other','about':'paper','statement':"The printed difference in 5-min reliability between the age groups (93%, 33%, P = 0.023) depends on the random permutations of one patient. Patient 13 has two 5-min intervals, where the Methods ask for more than two, and so one pair. Exactly 2.523% of channel orders give a higher product than the actual one, against a limit of 2.5%, so with 5000 permutations its reliability comes out as 0% or 100% about equally often. With 100% the pooled reading gives the printed values, and with 0% it gives P = 0.080. Question for the authors, was it at 100%, and does the result hold with more permutations?"})
# ---- verification round 1
RUNS2="The other choice of channel is now run with both choices of runs (rows T1own and ALLt1), and the choice of runs is varied over all 1152 combinations of the equally good sets and over the 29 sets that fit patient 22's HFO count."
R=[]
def v(c,reason,resp,agrees=True,outcome='reproduced'): R.append(dict(claim=c,agrees=agrees,outcome=outcome,reason=reason,response=resp))
v('table1-patient-link',"Age and sex agree for 30/30. HFO counts agree for 29/30, and the criterion needs 27 (cell 14). Only sub-22 differs (21 against 13).","No change.")
v('rate-median-all',"T1, busiest channel: median 0.775, iqr 2.580, both in tolerance (cell 16). With ALL the iqr is 2.268, out of tolerance, which would be partial. (Problem 2) Each outcome that would change under ALL must be marked as resting on T1.","It was marked as resting on that assumption and stays so. "+RUNS2+" Neither the channel nor the set used changes the outcome.")
v('fig1b-rate-younger-higher',"T1, reading a: P = 0.0222, medians 2.39 and 0.64, iqrs 3.79 and 0.53, all in tolerance (cell 18). ALL also passes. (Problem 12, not affecting a conclusion) The age split at 7 years is exploratory, as the paper says; the effect is significant at 6 and 7 years but not at 4, 5, 8, 9 or 12, and the correlation of rate with age has P = 0.086.","No change of outcome. The conclusion and the notes already gave the other splits and the correlation. The two added rows (T1own, ALLt1) pass too.")
v('rate-focal-generalized',"P = 0.526 with T1 reading a. No selection or rate reading is significant (cell 20).","No change of outcome. The two added rows agree.")
v('rate-structural-genetic',"P = 0.227 with T1 reading a. No reading is significant (cell 22).","No change of outcome. The two added rows agree.")
v('rate-csws-highest',"CSWS median 6.07, iqr 4.66, above every comparison group (cell 24). This holds for medians only: one patient without CSWS (6.85) exceeds three of the four CSWS patients.","The conclusion and the notes now say that it holds for medians only.")
v('rate-seizure-frequency',"All patients: P = 0.422. Subgroups: P = 0.554 (n = 11) and 0.871 (n = 16). No reading is significant (cell 26).","No change of outcome. The two added rows agree.")
v('table2-csws-age',"Reproduced, fragile. T1, reading a: CSWS 6.56 (P = 3e-6), older -1.44 (P = 0.045) (cell 28). With ALL, the older-group P is 0.0498 to 0.057, so three of four variants would be partial. (Problem 4) The first matching set of runs is used without a sensitivity check, and the older-group P is near the limit. It did not check the SPSS manual; the trimmed and untrimmed results are identical for T1, so the adopted outcome does not depend on it.","The outcome stays marked as an assumption. Over the 1152 combinations of equally good sets P is 0.0449 to 0.0451, over the 29 sets for patient 22 0.0436 to 0.0479, and with the busiest channel 0.0431. The conclusion says that seven of the eight variants with all runs are above 0.05, and that trimming changes nothing with Table 1's intervals.")
v('table2-seizure-frequency-rba',"Log seizures P = 0.112, RBA P = 0.844 (cell 30). Seizure frequency becomes significant only under rate reading b, which was not adopted.","No change of outcome. It is the one outcome that holds in every choice of runs and channel of the new table.")
v('fig2a-reliability-10min',"ALL, odd interval dropped, pooled, 26 patients: median 100, iqr 50, 15/26 (57.7%), the same for all five seeds (cell 32). Two T1 \"odd kept\" combinations also meet all three values. (Problem 3) Rates and HFO measures use T1, while reliability uses ALL. The support is real, but it is still an inference made after seeing the data, and the paper never says it used two selections. Under T1 with the adopted \"odd dropped\" reading, fig2a would be only partial (iqr 36.7). (Problem 10, not affecting a conclusion) Patient groups for ALL are taken from Table 1's interval counts. By deposited runs, \"20 min or more\" is 26 patients, not 24, and \"more than 20 min\" would include sub-30. It asked for the montage length used for reliability.","The header, the summary and the deviations now say that the use of two selections is inferred after seeing the data and is not stated by the paper, and the conclusion says that T1 with the odd interval dropped would be partially reproduced. The group with more than 20 min by the deposited runs (20 patients) is added and meets all three values too. The montage length is printed, 52.")
v('fig2b-reliability-10min-age',"Reproduced, rests on an assumption. Odd interval dropped: 100 (17) against 80 (92), P = 0.208, and no dropped variant is significant (cell 34). With it kept (ALL, pooled), P = 0.039 to 0.058, below 0.05 in four of five seeds. (Problem 6) The reading was adopted after an amendment prompted by results on the data. It finds the reading reasonable, having read getTestReTest.m, but the dependence must be stated. The claims file's checks entry still says Table 1 rules this reading out, which contradicts the header, and no later check of the amendment is recorded.","The dependence was stated, and the conclusion and the deviation now also say that the reading entered the claims file after a question that gave results on the data. The checks entry is a dated record of the claims file, which the author may not edit, and is not a misreading of the paper, so no question was added. It is left for a reader to bring in line with the amendment.")
v('fig2c-reliability-rate',"r = 0.725, P = 2.8e-5, stable over seeds (cell 36).","No change of outcome. The correlation with the rate of Table 1's channel is added (r = 0.718).")
v('reliability-5min-age',"Not reproduced, fragile. With ALL, P < 0.05 in only 1 of 5 seeds pooled and 2 of 5 per pair (cell 38). The usual pooled result is 83 (72) against 33 (47), P = 0.080. The direction matches the paper. The runs that pass depend on the seed, so I do not accept one as the result. (Problem 1) 2500 products per pair do not fix the outcome. Any reported outcome must say this, and must not rest on seed +0 per pair (P = 0.0451). It asked for cell 38 rerun with far more products per pair (for example 100,000), and the patients whose value flips between seeds.",
"Kept as reproduced, with the disagreement recorded. The protocol takes the outcome under the claim's own seed and marks it seed sensitive, and the criterion is met when one of the two poolings meets it, as the reading per pair does. The settled result was added. In place of a rerun with 100,000 products, which still leaves close pairs to chance, each pair is estimated from 50,000 products and those near the limit are computed exactly. The verifier's pooled result is confirmed (P = 0.080). The reading per pair still meets the criterion in the limit, by the smallest margin (P = 0.0499), so the outcome does not rest on the claim's seed alone. The patients whose value flips are listed for the pooled reading, and patient 13 decides it, through a single pair at 2.523% against a limit of 2.5%. When it passes, in 30 of 60 more seeds, the pooled reading gives the paper's own values. The conclusion, the README and the notes say that the result is at the threshold and unstable, and a finding asks the paper's authors about it.",False,'not_reproduced')
v('reliability-5min-worse-than-10min',"ALL, dropped, pooled: P = 0.0039, 9 to 10 patients at 100% in every seed (cell 40). Per pair, one seed gives 8 patients, which would be partial.","No change of outcome. In the limit of many permutations the count is 9 under both poolings, and P is 0.0039 to 0.0056.")
v('hfo-characteristics-medians',"T1: all six values are in tolerance (112.6/22.8, 43.5/14.1, 20.5/11.3) (cell 42). They are also in under frequency reading (a). (Problem 7) T1 uses Table 1's channel where it is not the busiest, for sub-14 (15 against 16 HFOs) and sub-25 (24 against 25). The criteria say \"channel with the highest rate\", and T1 runs with their own busiest channel were not run. (Problem 5) Events with no trough are silently left out of the mean.","T1 with the busiest channel is now run. The iqr of the frequency is then 16.9 Hz, out of tolerance, which would be partially reproduced, and with all runs and Table 1's channel all six values hold. The outcome therefore rests on the channel, where the record had said the runs, and this is corrected. Table 1's channel is kept, as an assumption, because the paper gives it as the channel used. The events without a trough are counted per patient (210 of 2367).")
v('fig3a-frequency-age',"Reproduced, depends on the measure. T1, mean of stored crest and trough frequency: r = -0.562, P = 0.0015 (cell 44). The two readings named in the criterion fail (r = 0.039 and -0.260). With ALL it is partial (r = -0.493). (Problem 5) The frequency measure was chosen because it matches Table 1. It is defensible: it fits the wording \"crest and trough waves\", it is within rounding for all 30 patients, and the header gives stored values priority. Fig3a rests on it entirely.","The measure is now recorded as an assumption of its own, which says that it was chosen after seeing that it matches Table 1, and the conclusion says that the two readings the criterion names fail. With the busiest channel r = -0.536 and with all runs and Table 1's channel -0.520, both within tolerance.")
v('fig3bc-duration-amplitude-age',"P = 0.647 and 0.443. ALL agrees (cell 46).","No change of outcome. The two added rows agree.")
v('snr-rba-medians',"Reproduced, marginal. T1, more than 3 HFOs, RBA (a): SNR 9.41/5.52, RBA 1.404/0.437 (cell 48). The RBA iqr is 0.037 off, with a tolerance of 0.04. Under ALL the RBA median is out. (Problem 2) T1 is built by matching Table 1's SNR among others, so agreement of T1 with the paper on those measures is partly circular; the circularity is limited, because 29/30 HFO counts match without any selection of runs. (Problem 8, not affecting a conclusion) RBA is above Table 1 in all 30 patients, and the paper's exact formula was not recovered.","The conclusion gives the margin. The iqr of the RBA is 0.434 to 0.437 over all combinations of equally good sets. The circularity is now stated and measured. Of the 29 sets that fit patient 22's HFO count alone, 11 meet the criterion. The outcome stays marked as an assumption.")
v('fig3d-snr-age',"Reproduced, fragile. T1, n = 29: r = 0.376, P = 0.044 (cell 50). ALL gives r = 0.367, P = 0.0503. With all 30 patients it is not significant. (Problem 7) The channel choice for sub-14 and sub-25 could change SNR, and fig3d is at P = 0.044.","With the busiest channel r = 0.385, P = 0.039, and with all runs and Table 1's channel P = 0.044, so the outcome holds in three of the four choices. The equally good sets change nothing, and 26 of the 29 sets for patient 22 meet the criterion. It stays marked as an assumption.")
v('fig3e-rba-age',"T1, RBA (a), n = 29: r = -0.448, P = 0.015. ALL also passes (-0.424) (cell 52).","The outcome is now marked as an assumption. The added row with all runs and Table 1's channel gives r = -0.394, out of tolerance, and 21 of the 29 sets for patient 22 meet the criterion.")
v('fig3f-snr-rba',"T1, RBA (a): r = -0.442 (n = 29) and -0.495 (n = 30), both in tolerance with P < 0.05 (cell 54). With ALL, n = 29, it is not significant (P = 0.077). (Problem 4) It is one of the results near a limit that the choice among matching sets could change.","The equally good sets change nothing. The channel does. With the busiest channel for patients 14 and 25 r = -0.364, P = 0.053 (n = 29), which would be not reproduced. The conclusion, the notes and a new assumption on the channel say so. Of the 29 sets for patient 22, 23 meet the criterion.")
assert [x['claim'] for x in R]==[o['claim'] for o in d['outcomes']]
ver=[dict(date='2026-12-30',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed="The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper's full text. The verifier read getTestReTest.m at the pinned commit, tested helper functions on synthetic data and checked the archive's file list. It did not download the event tables. Two of its points bear on no single claim and changed nothing, the 534 accepted events that overlap a homologous event (problem 9, already a finding) and the helper's permutations, which differ from the linked code's by no more than the seeds do (problem 11). Its report is transcripts/cserpan-2021/verifier-1-report.md.",results=R)]
out={}
for k,x in d.items():
    if k=='findings': out['verifications']=ver
    out[k]=x
open(p,'w').write(yaml.dump(out,sort_keys=False,allow_unicode=True,width=W or 105))
E
python3 $TMPDIR/w/rec.py; grep -nE "—|\brather\b" attempts/cserpan-2021-01.yaml; grep -n -A3 "which intervals were used" attempts/cserpan-2021-01.yaml | grep -A3 fig3e; python3 -c "
import yaml;d=yaml.safe_load(open('attempts/cserpan-2021-01.yaml'));o=[x for x in d['outcomes'] if x['claim']=='fig3e-rba-age'][0];print(o);print(sum(bool(x.get('assumed')) for x in d['outcomes']))"
python3 tools/entry.py all entries/cserpan-2021 2>&1 | tail -4; git status --short; git diff --stat
```

```
roundtrip width 100
{'claim': 'fig3e-rba-age', 'outcome': 'reproduced', 'notebook': 'reproduce_cserpan_2021.ipynb', 'output': 'claim:fig3e-rba-age', 'measured': -0.448, 'assumed': True, 'notes': "RBA (a), r = -0.448, P = 0.0148, n = 29. With all deposited runs r = -0.424, P = 0.0218 on the busiest channel, also within tolerance, and -0.394, P = 0.0346 on Table 1's, out of tolerance, which would be partially reproduced. Of the 29 sets of runs that fit patient 22's HFO count, 21 meet the criterion; the one used also fits Table 1's duration, amplitude and SNR. RBA (b) gives r = -0.405 (P = 0.029), out. With all 30 patients r = -0.344 (P = 0.063). Question for the paper's authors, which intervals were used.", 'deviations': ["Assumption. Uses the intervals and channel of Table 1. The dataset has 227 intervals and the paper 211 (Results, Patients' characteristics, 1055 min), with nothing marking the 16 the paper left out. The runs are inferred by matching each patient's number of intervals and HFO events in Table 1, and for patient 22 also the mean duration, amplitude and SNR; where several sets fit (patients 24 and 26 to 30) the first is used. The other sets change no outcome. It is adopted because the paper describes its data by these intervals. Which outcome other runs or channels would give is in the notes.", "Assumption. The channel is the one Table 1 names. For patients 14 and 25 another channel has one HFO more (16 against 15 and 25 against 24), so it is not strictly the channel with the highest rate. It is adopted because Table 1 gives it as the paper's channel."]}
13
0 error(s)
pass  reproduce_cserpan_2021.ipynb  (178 s, reused)
reused the executed copies of 2026-12-30 13:06 UTC: nothing the run reads has changed since (hash e6fcb8e92eb7). Nothing was executed and no environment was built; --fresh runs it again.
 M attempts/cserpan-2021-01.yaml
 M entries/cserpan-2021/README.md
 M entries/cserpan-2021/entry.yaml
 M entries/cserpan-2021/hfo.py
 M entries/cserpan-2
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -la scripts | head; python3 $TMPDIR/dump.py executed/cserpan-2021/reproduce_cserpan_2021.ipynb 76 90 | grep -E "Combinations|^(rate|table2|hfo|snr-rba|fig3)|older P|rba_a iqr|dropped pooled"; python3 $TMPDIR/dump.py executed/cserpan-2021/reproduce_cserpan_2021.ipynb 0 90 | grep -ciE "Traceback|Warning"; date -u
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 30 12:36 scripts
    o["CSWS coefficient"], o["older coefficient"], o["older P"] = lin.coef["CSWS"], lin.coef["older"], lin.p["older"]
    o["table2-csws-age"] = near("CSWS coefficient", 6.5, 2.3) and lin.p["CSWS"] < 0.05 and near("older coefficient", -1.5, 1.4) and o["older P"] < 0.05
    o["snr-rba-medians"] = all(near(*x) for x in [("snr median", 9.4, 0.94), ("snr iqr", 5.5, 0.55), ("rba_a median", 1.3, 0.13), ("rba_a iqr", 0.4, 0.04)])
    print("Combinations that meet the criterion, of", len(R), ":", {k: int(R[k].sum()) for k in crit})
rate median          0.7750    0.7750    0.7750
rate iqr             2.5800    2.5800    2.5800
rate by age P        0.0222    0.0222    0.0222
older P              0.0450    0.0449    0.0451
rba_a iqr            0.4372    0.4338    0.4372
Combinations that meet the criterion, of 1152 : {'rate-median-all': 1152, 'table2-csws-age': 1152, 'table2-seizure-frequency-rba': 1152, 'hfo-characteristics-medians': 1152, 'snr-rba-medians': 1152, 'fig3a-frequency-age': 1152, 'fig3d-snr-age': 1152, 'fig3e-rba-age': 1152, 'fig3f-snr-rba': 1152}
rate median          0.7750    0.7750    0.7750
rate iqr             2.5800    2.5800    2.5800
rate by age P        0.0222    0.0222    0.0222
older P              0.0450    0.0436    0.0479
rba_a iqr            0.4372    0.4372    0.5147
Combinations that meet the criterion, of 29 : {'rate-median-all': 29, 'table2-csws-age': 29, 'table2-seizure-frequency-rba': 29, 'hfo-characteristics-medians': 29, 'snr-rba-medians': 11, 'fig3a-frequency-age': 29, 'fig3d-snr-age': 26, 'fig3e-rba-age': 21, 'fig3f-snr-rba': 23}
rate-median-all               True   True  False  False
table2-csws-age               True   True  False  False
table2-seizure-frequency-rba  True   True   True   True
[... 9 more lines not kept]
```

**Agent**

No outcome changed in this revision: all 21 claims stay `reproduced`. The verifier agreed with 20 and would call `reliability-5min-age` not reproduced; I kept that outcome and recorded the disagreement. The entry passes its check with 0 errors and ran clean in 178 s. Round 1 is recorded under `verifications`, and nothing is committed.

## The disagreement: `reliability-5min-age`
- **Why I kept it:** the protocol takes the outcome under the claim's own seed, and the per-pair reading meets the criterion there (P = 0.045). It stays marked as an assumption and seed sensitive, and is now also described as at the threshold.
- **What decides it:** the pooled reading turns on one pair of intervals from patient 13. Exactly 2.523% of channel orders beat that pair's product, against a limit of 2.5%, so it passes or fails by chance.
- **Over 60 more seeds:** the pair passes in 30, and the pooled reading then meets the criterion with the paper's own values. In the other 30 it is not significant.
- **With unlimited permutations:** the pooled reading gives P = 0.080, as the verifier found. The per-pair reading gives P = 0.0499, which only just meets the criterion.

## Added or corrected
- **Matching sets of runs:** across all 1,152 combinations of equally good sets, no outcome changes. For patient 22, 29 sets fit the HFO count alone, and four claims would fail with some of them (`snr-rba-medians` and Figures 3D, 3E and 3F).
- **Channel for patients 14 and 25:** this matters. With their busiest channel, `hfo-characteristics-medians` would be partially reproduced and `fig3f-snr-rba` not reproduced. I kept Table 1's channel as a stated assumption.
- **Wrong cause corrected:** the record blamed the choice of runs for three results that depend on the channel used with them (the HFO medians, Figures 3A and 3D).
- **`fig3e-rba-age`:** now marked as resting on an assumption, which makes 13 such outcomes.
- **Now stated openly:** the frequency measure was chosen after seeing that it matches Table 1, and using two selections of runs is my inference, not the paper's.
- **Other output the verifier asked for or raised:** the montage length (52), events without a trough (210 of 2,367) and a patient group based on the deposited runs.
- **Findings:** two new ones about the paper, on the channel choice and on patient 13. The finding on the extra runs has corrected counts.

## Not done
- **100,000-product rerun:** I used 50,000 products per pair and computed the pairs near the limit exactly, which settles them better than more random draws.
- **Contradiction in the claims file:** its `checks` entry still says Table 1 rules out dropping the odd interval. I can't edit that file, and this isn't a misreading of the paper, so I added no question. A reader should correct it.
- **SPSS manual quotation:** not rechecked. Trimming makes no difference to the adopted result.

## End of run

39 turns, 22 minutes, $3.51 at API prices, result: success.
