# connolly-2024-seizure · recorder · run 52282839033

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | tee $TMPDIR/n; xargs tail -n +1 < $TMPDIR/n; python tools/readme_row.py connolly-2024-seizure; ls transcripts/connolly-2024-seizure summaries | head -40; wc attempts/connolly-2024-seizure-01.yaml claims/connolly-2024-seizure.yaml transcripts/connolly-2024-seizure/*.md
```

```
<persisted-output>
Output too large (38.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/19a2243a-7954-4290-862e-9607c526c3c5/tool-results/b14cs1guj.txt

Preview (first 2KB):
docs/pilot-notes/abramson-2023-01.md
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/agarwal-2018-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/aksenov-2026-01.md
==> docs/pilot-notes/abramson-2023-01.md <==
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json
d=json.load(open('targets/dandisets.json'))
def f(x):
    if isinstance(x,dict):
        if any('001069' in str(v) for v in x.values() if isinstance(v,(str,int))): print(json.dumps(x,indent=1)); return
        for k,v in x.items():
            if '001069' in k: print(k,json.dumps(v,indent=1))
            else: f(v)
    elif isinstance(x,list):
        for v in x: f(v)
f(d)"; cat claims/connolly-2024-seizure.yaml
```

```
<persisted-output>
Output too large (46.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/19a2243a-7954-4290-862e-9607c526c3c5/tool-results/bspnhkshf.txt

Preview (first 2KB):
{
 "dandiset": "001069",
 "name": "SN recording during Temporal lobe seizures",
 "published_version": "0.240621.2139",
 "asset_count": 10,
 "size_gb": 1.36,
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
[... 30 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/connolly-2024-seizure-01.yaml"
}
```

```
1	schema_version: 3
2	id: connolly-2024-seizure-01
3	datasets:
4	- archive: dandi
5	  id: 001069
6	  version: 0.240621.2139
7	  doi: 10.48324/dandi.001069/0.240621.2139
8	  relation: primary
9	paper: doi:10.1371/journal.pone.0307906
10	date: 2026-12-28
11	entry: connolly-2024-seizure
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 811 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/connolly-2024-seizure/author-report.md
```

```
The attempt on connolly-2024-seizure is finished: 5 of the 22 claims were tested and 17 are blocked. `entry.py all` gives 0 errors, and the handover for the verifier is built. I committed nothing.

## 1. Outcomes

All five tested outcomes rest on assumptions (`assumed: true`).

| Claim | Outcome |
|---|---|
| `fig2e-hpc-power-onset` | reproduced |
| `fig2e-hpc-power-offset` | partially reproduced: 1-7 Hz stays raised in NHP 2 |
| `fig2e-sn-power-onset` | partially reproduced: 1-7 Hz changes too |
| `fig2e-sn-power-offset` | reproduced, but fragile |
| `fig3b-hpc-sn-coherence-onset` | partially reproduced: significant in NHP 2 only, all four means within tolerance |
| `seizure-counts` | blocked, `metadata_insufficient` |
| `fig4c-onset-patterns`, `fig5d-offset-patterns` | blocked, `metadata_insufficient` |
| `fig4d` (1 claim), `fig4e` (2), `fig5e` (1), `fig5f` (3) | blocked, `metadata_insufficient` |
| `fig6b` (2), `fig6c` (1), `fig6d` (2), `fig6e` (2) | blocked, `metadata_insufficient` |

The two reproduced outcomes are the ones to check hardest:
- **SN power at offset:** it holds only with a whole-recording z-score and Dunnett's test on ranks. No reading with the other normalization, or with the test on values, reproduces it.
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1,170p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/19a2243a-7954-4290-862e-9607c526c3c5/tool-results/b14cs1guj.txt
```

```
docs/pilot-notes/abramson-2023-01.md
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/agarwal-2018-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/aksenov-2026-01.md
==> docs/pilot-notes/abramson-2023-01.md <==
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
[... 150 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '171,$p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/19a2243a-7954-4290-862e-9607c526c3c5/tool-results/b14cs1guj.txt; wc -w $(cat $TMPDIR/n); ls transcripts/connolly-2024-seizure; cat docs/pilot-notes/knierim-2000-02.md | head -5; for f in $(ls summaries | head -3); do cat summaries/$f; done
```

```
zeros, 6 negative values (5 near minus one day) and 643 values over 5 s;
which column is right could not be established. 1.9% of the keystroke rows
(178,486 of 9,316,024, in 93 users) repeat an earlier row of the same user in
every field, 80% of rows in user 0EA27ICBLF, and 32 of the 53 participants of
the analysis subset have repeats; the finding was rated major and lowered to
minor in round 2. 10 user files have no keystroke files and 49 users with
keystroke files (301,835 keystrokes) have no user file, so their disease
status is unknown. Four PD users have an empty Impact field, which Table 3's
68 Mild participants count as Mild without saying so, and UPDRS is "Don't
know" for 209 of the 217 users with keystrokes. The project page calls the
keystroke files comma separated where they are tab separated and omits Hand S
and Direction SS, and 834 of 9,316,858 lines do not parse. The keystroke dates
start on 7 June 2016, where the paper gives July 2016. The Group B dataset
holds no medication records, so the paper's levodopa filter cannot be formed,
and it gives 21 PD and 40 controls (14 PD in its de-novo set alone) against
the paper's 12 and 38. Four questions are put to the paper's author: how
Table 7 was evaluated, with the form of Eq 2 and the scikit-learn version,
whether the keystroke rows were cleaned, whether an empty Impact field
counted as Mild, and how levodopa status was known for Group B and which
subjects were kept.
[... 421 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1,200p' claims/connolly-2024-seizure.yaml
```

```
# Claims for Connolly et al. (2024), PLOS ONE, doi:10.1371/journal.pone.0307906.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record (PubMed Central PMC11356443, JATS XML flattened), full text with
# Methods, and the whole supplement (S1 File and S1 to S6 Tables, DOCX). Figures 1 to 6 were read as
# images from the PLOS ONE site, because the stored text has none and S6 Table prints no
# significance marks. The peer review published with the paper was also read; it adds no method.
# The paper links no analysis code, so no code was read. The dataset's title and description on
# the archive were read; its files and data were not.
#
# Data the paper used, as it reports them:
# - Two rhesus macaques, one male and one female, NHP 1 and NHP 2. Focal temporal lobe seizures were
#   induced by penicillin injected in the right hippocampus (HPC), 6,000 to 10,000 I.U. per session,
#   giving multiple seizures over 4 to 6 hours. Injections were at least 2 weeks apart. The number of
#   sessions is not given.
# - 73 seizures, 14 in NHP 1 and 59 in NHP 2, marked by hand in Spike 2.
# - Local field potential (LFP) from the HPC and the substantia nigra (SN) at the same time, each with
#   a 12-contact electrode (4 rings of 3 segments), sampled at 2 kHz with a Blackrock Cerebus. NHP 2
#   also had a chronic HPC lead (DIXI D08-15AM) and 2 ECoG electrodes over the ipsilateral
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '201,$p' claims/connolly-2024-seizure.yaml | cut -c1-600
```

```
<persisted-output>
Output too large (33.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/19a2243a-7954-4290-862e-9607c526c3c5/tool-results/bvtvxghck.txt

Preview (first 2KB):
    THIS CLAIM. Reproduced when, in both animals and all three bands, onset power is above pre-ictal
    power and the post hoc test gives p < 0.05. Partially reproduced when this holds for at least
    four of the six animal and band pairs, a cut set here and not by the paper. The S1 Table means
    are shown beside the results and are not decisive, because their arbitrary units depend on the
    normalization the paper does not state (NHP 1, 0.049 to 0.127, 0.010 to 0.060 and 0.003 to
    0.030; NHP 2, 0.082 to 0.116, 0.008 to 0.020 and 0.002 to 0.008)."
- id: fig2e-hpc-power-offset
  statement: In the offset period, hippocampal power is still above the pre-ictal level at 13-25 Hz in
    both animals and at 8-12 Hz in NHP 1, while 1-7 Hz power has returned to the pre-ictal level.
  source: Results, 3.1; Figure 2E; S1 Table
  quote: In the offset period, these oscillatory activities were still significantly higher in the
    13–25 Hz range for both animals and in the 8–12 Hz for NHP 1 ... while the power of the HPC in the
    low frequency band 1–7 Hz was increased at the beginning of the seizure, it returned to pre-ictal
    levels by the offset period
  statistics:
  - about: NHP 1, 13-25 Hz, offset against pre-ictal (S1 Table; Figure 2E marks p < 0.001)
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/connolly-2024-seizure; for f in $(ls *-report.md | grep -v '^author-report'); do echo "== $f"; wc -w $f; done; cat verifier-1-report.md | head -c 24000
```

```
== author-revise-1-report.md
476 author-revise-1-report.md
== author-revise-2-report.md
451 author-revise-2-report.md
== claims-check-report.md
366 claims-check-report.md
== claims-report.md
545 claims-report.md
== verifier-1-report.md
1775 verifier-1-report.md
== verifier-2-report.md
1408 verifier-2-report.md
**Scope.** I read the claims file, helper module, executed notebook with both figures, the paper and its supplement, and queried the DANDI API. I tested the helper functions on synthetic data. `docs/protocol.md` and the archive page under `docs/archives/` were not among my files. "64 readings" below means 16 settings × Dunnett on ranks or values × the ×1 or ×3 factor.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig2e-hpc-power-onset | reproduced (weak in one of six pairs) | Main reading, Dunnett on ranks: all six pairs rise, p ≤ 0.0061 (cell 22). 50 of 64 readings give reproduced and 14 partial. NHP 2 at 1-7 Hz rises in rank (29 of 39 seizures), but its mean falls from 0.0209 to 0.0189. |
| fig2e-hpc-power-offset | partially_reproduced | The three required increases hold (p = 0.015, 0.0018, 0.00074), but 1-7 Hz is still raised in NHP 2 (p = 0.0013) (cell 24). Of 64 readings, 48 are partial, 6 reproduced and 10 not reproduced. |
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/connolly-2024-seizure; for f in $(ls *-report.md | grep -v '^author-report' | grep -v verifier-1); do echo "== $f"; head -c 14000 $f; done
```

```
== author-revise-1-report.md
I've revised the entry in reply to the round-1 report. One outcome changed. The entry runs clean in about 2 minutes, its checks pass with 0 errors, and nothing is committed.

## Outcomes
- **`fig2e-sn-power-offset`: reproduced → partially reproduced.** I accept the verifier's objection.
  - **NHP 2:** the rise at offset holds in all 16 settings with the test on ranks.
  - **NHP 1:** "no longer significant" holds only if contacts are normalized over the whole recording (8 of 8 settings). It fails with normalization over each seizure's extract (0 of 8).
  - The paper does not say which normalization it used, and the levels in S1 Table do not settle it. The outcome keeps only the half that holds under both.
- **The other 21 outcomes are unchanged**, and the verifier agreed with all of them: 1 reproduced, 3 partially reproduced and 17 blocked.

## Added or corrected
- **Coherence (`fig3b`):** the result line now says the outcome becomes not reproduced if all contacts are kept. That variant is run over all 16 settings with full tables. A noise floor and a comparison with all of S2 Table are also added.
- **HPC power at onset:** the conclusion now says the 1-7 Hz result in NHP 2 is weak, because the mean falls while most seizures rise.
- **Seizure marks:** the notebook now has plots of all 53 used seizures, a lower marking threshold, and start marks moved 1 to 5 s earlier.
  - Starts in NHP 1 may be 1 to 2 s late in some seizures.
  - The outcomes at onset do not survive moving the starts 2 s earlier.
- **Other checks:**
  - Tukey's test is applied to every criterion.
  - There are no clipped samples in any analysed period.
  - The evidence on chan5 and the other outside contacts is shown. The wrong statement about marking on chan5 is corrected.
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && python -c "
import yaml
d=yaml.safe_load(open('claims/connolly-2024-seizure.yaml'))
for c in d['claims']: print(c['id'],'|',c['source'],'|',c['statement'],'\n')
c=[c for c in d['claims'] if c['id'].startswith('fig3b')][0]; print(yaml.dump(c,width=120)); print({k:v for k,v in d.items() if k!='claims'})"; git status --short
```

```
seizure-counts | Materials and methods, 2.5.1 Pre-processing | Penicillin injection in the hippocampus gave 14 recorded seizures in NHP 1 and 59 in NHP 2. 

fig4c-onset-patterns | Results, 3.3, paragraph 1; Figure 4C | Of the 73 seizures, 44 had a low amplitude fast (LAF) onset, 18 a high amplitude slow (HAS) onset and 11 neither, and the proportions of onset patterns did not differ between the two animals. 

fig5d-offset-patterns | Results, 3.4, paragraph 1; Figure 5D | Of the 73 seizures, 36 had an arrhythmic (ARR) offset, 21 a rhythmic (RHY) offset, 12 a burst suppression (BS) offset and 4 none of these, and the proportions differed between the two animals. 

fig2e-hpc-power-onset | Results, 3.1; Figure 2E; S1 Table | At seizure onset, hippocampal power rises above the pre-ictal level in the 1-7 Hz, 8-12 Hz and 13-25 Hz bands in both animals. 

fig2e-hpc-power-offset | Results, 3.1; Figure 2E; S1 Table | In the offset period, hippocampal power is still above the pre-ictal level at 13-25 Hz in both animals and at 8-12 Hz in NHP 1, while 1-7 Hz power has returned to the pre-ictal level. 

fig2e-sn-power-onset | Results, 3.1; Figure 2E; S1 Table | At seizure onset, power in the substantia nigra rises in the 8-12 Hz and 13-25 Hz bands in both animals, with no change at 1-7 Hz. 

fig2e-sn-power-offset | Results, 3.1; Figure 2E; S1 Table | The rise in SN power at 8-12 Hz and 13-25 Hz persists into the offset period in NHP 2 but is no longer significant in NHP 1. 

fig3b-hpc-sn-coherence-onset | Results, 3.2; Figure 3B; S2 Table | With all seizures combined, HPC/SN coherence rises at seizure onset only in the 13-25 Hz band, in both animals; in the other bands it falls or does not change. 

fig4d-sn-power-laf-has | Results, 3.3, paragraph 2; Figure 4D; S3 Table | SN power rises at seizure onset in the 8-12 Hz and 13-25 Hz bands for both LAF and HAS seizures. 

fig4e-coherence-laf-specific | Results, 3.3, paragraph 2; Figure 4E; S3 Table | The rise in HPC/SN coherence at 
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/connolly-2024-seizure-01.md <<'E'
# connolly-2024-seizure, Connolly et al. 2024

One claim reproduced on the dataset, four partially, none not reproduced and 17
blocked, all for insufficient metadata. All five tested outcomes rest on
assumptions: the seizures are marked again with a rule of the entry, the
electrodes are inferred from channel numbers and signal size, and the
normalization, tapers and form of Dunnett's test, which the paper leaves open,
are run under every reading the claims file names. The first verification round
agreed with 21 of the 22 outcomes and gave `fig2e-sn-power-offset` as partially
reproduced where the record had reproduced; the author took it. The second round
agreed with all 22, and nothing was proposed after it, so there was no third
round. It pins version 0.240621.2139, the only published one. The paper,
Connolly et al., "Seizure onset and offset pattern determine the entrainment of
the cortex and substantia nigra in the nonhuman primate model of focal temporal
lobe seizures" (PLOS ONE, doi:10.1371/journal.pone.0307906), records LFP in the
hippocampus (HPC) and substantia nigra (SN) of two rhesus macaques during 73
penicillin-induced seizures, and in NHP 2 also over the somatosensory cortex
(SI), and reports that power and HPC/SN coherence change at seizure onset and
offset in ways that depend on the onset pattern (LAF, HAS) and offset pattern
(ARR, RHY, BS). The claims were written from the version of record, its
supplement and the figures; the paper links no code. Only the five claims on all
seizures combined could be tested, on 14 seizures of NHP 1 and 39 of NHP 2.
Every claim on the patterns is blocked, as the labels were given by hand with no
numerical rule, and the seven on SI also lack the identity of the ECoG contacts;
`seizure-counts` rests on the authors' own marks. HPC power rises at onset in
all six animal and band pairs (p = 0.0061 or lower) and under all 32 readings on
ranks, but at 1-7 Hz in NHP 2 the mean falls (0.0209 to 0.0189) while 29 of 39
seizures rise, and starts 2 s earlier or more do not reproduce the claim. At
offset the three increases hold but 1-7 Hz is still raised in NHP 2 (p =
0.0013), and the rises in NHP 1 are partly built into the marks, which are made
on an HPC contact. SN power rises at onset at 8-12 and 13-25 Hz in both animals,
weakly in NHP 1 (p = 0.035 and 0.015), but 1-7 Hz changes too. At offset the SN
rise persists in NHP 2 only with the test on ranks, and that it is no longer
significant in NHP 1 holds with a z-score over the recording and fails with one
over each seizure's extract. HPC/SN coherence at 13-25 Hz rises at onset in NHP
2 (0.483 to 0.615, p = 1.7e-06) and not significantly in NHP 1 (0.516 to 0.572,
p = 0.51); all four means are within tolerance, which is weak evidence, as
independent noise gives 0.406 with the same tapers, and with every stored
contact kept and the 12-contact electrode in NHP 2 the claim is not reproduced.
Post-ictal HPC power in NHP 1 falls to 0.03 to 0.07 of the pre-ictal level,
where S1 Table has 0.86, 3.8 and 18, and this is not fully explained. Round 1
found that the choice of a main reading decided the SN offset claim, that
leaving out contacts reverses the coherence outcome, that the marks can come
late and that chan5, taken as the chronic lead, may be an ECoG contact; in reply
the variants were run over all 16 settings, shifted starts and a noise floor
were added, and the statement that the main reading was fixed before the tests
was removed, as no output can show it. Round 2 found sentences the outputs did
not support, among them that the marks are not late by whole seconds, and
omitted results, which were corrected. The author asked a reader no questions.
The author's work took about 25 minutes, and the notebook ran in about 1 minute
at first and 93 s at the end. An early exploratory script overwrote some of its
own results through a naming error and was run again, with no effect on the
entry; no entry run failed.

No file holds the seizure start and end times or the onset and offset pattern
labels on which the paper's analysis rests; each has one ElectricalSeries and no
intervals, events or processed data, and 17 of the 22 claims cannot be tested
for lack of them (major). The location of every electrode is "unknown", all
channels are in one electrode group and the channels are not described, so the
files do not say which are in the HPC, the SN or over the SI, which belong to
the chronic lead, or which ring and segment a contact is (major). The files of
sub-Dory, taken as NHP 2, cover one recording day, 2021-05-19, and a new count
finds 40 seizures (39 to 43 under other marking rules) where the paper reports
59, so about 19 seem not to be deposited; for sub-KP, taken as NHP 1, the same
rule finds the paper's 14 (major). The other findings on the data are minor. The
files of sub-KP hold 9 neural channels where the paper describes two 12-contact
electrodes, so the average over the three segments of a ring cannot be repeated.
Some channels do not record with the other contacts of their electrode and
nothing marks them as unusable: chan42 and chan52 in the 2019-07-22 files of
sub-KP, chan33 and chan51 in 2019-10-21-002 and chan51 in 2019-10-21-003, and 8
or 9 of the 24 channels from chan33 to chan56 in sub-Dory. The dandiset's
metadata does not name the paper, the session descriptions are empty, and
nothing says which subject is NHP 1 and which NHP 2. The paper does not say how
each contact was normalized, which tapers were used, whether Dunnett's test was
run on ranks or on values, how the start and end of a seizure were set, or
whether unusable contacts were left out, and it names Dunnett's test in the
Methods and the captions of S1 and S2 Tables but Tukey's in the legends of
Figures 2 and 3. The questions put to the paper's authors are whether contacts
were normalized over the whole recording or over each seizure, which
time-bandwidth product and number of tapers were used, how Dunnett's test was
applied after Friedman's, whether the seizure times, the pattern labels and the
channel map can be shared, and which contacts were used in each session.

The author's points on the protocol: step 1.6 covers missing method details but
not missing marks or channel labels, and both were rebuilt as assumptions for
the five claims on all seizures, while the claims on the authors' own labels
were blocked; only one of two blocking reasons can be recorded for
`seizure-counts`, which lacks both the marks and some recordings, so the other
went in the notes; it does not say how to choose a main reading when the open
details give 64 combinations, and one was chosen and the rest tallied; neither
it nor the criterion says whether "above" in a rank test means by mean or by
rank, and rank was used with the one case where they differ disclosed; for
claims of absence it says to use the paper's test alone, but that test is itself
open here, and the main reading was applied; and it gives no guidance on rating
a finding that rests on an inference, so the missing seizures were worded as
"seem not to be deposited" and rated major.
E
cat > summaries/connolly-2024-seizure-01.md <<'E'
The paper's central finding, that the pattern of seizure onset and offset determines how the substantia nigra and cortex are entrained, could not be tested, because the dataset holds no seizure times, pattern labels or electrode locations. With seizures marked again and electrodes inferred, the rise of hippocampal power at seizure onset held up in both animals. Nigral power also rose at onset in the two higher bands, but the lowest band changed too, where the paper reports no change. The onset rise in 13-25 Hz coherence between hippocampus and substantia nigra was significant in only one of the two animals, and it depends on which contacts are kept, which the paper does not describe. About 19 of the paper's 73 seizures seem to be missing from the dataset.
E
wc -w summaries/connolly-2024-seizure-01.md docs/pilot-notes/connolly-2024-seizure-01.md
grep -nE '—|–|\brather\b|\*\*' summaries/connolly-2024-seizure-01.md docs/pilot-notes/connolly-2024-seizure-01.md; git status --short docs summaries entries attempts claims
grep -n -iE 'noise|0\.406' attempts/connolly-2024-seizure-01.yaml | head; tail -5 summaries/connolly-2024-seizure-01.md
```

```
129 summaries/connolly-2024-seizure-01.md
1280 docs/pilot-notes/connolly-2024-seizure-01.md
1409 total
?? docs/pilot-notes/connolly-2024-seizure-01.md
?? summaries/connolly-2024-seizure-01.md
275:    noise gives 0.406 with 3/5 tapers and 0.533 with 2/3. Starts 2 s earlier or more give not reproduced.
566:      the noise floor (B7), a comparison with every value of S2 Table (B8) and results with starts 1 to
The paper's central finding, that the pattern of seizure onset and offset determines how the substantia nigra and cortex are entrained, could not be tested, because the dataset holds no seizure times, pattern labels or electrode locations. With seizures marked again and electrodes inferred, the rise of hippocampal power at seizure onset held up in both animals. Nigral power also rose at onset in the two higher bands, but the lowest band changed too, where the paper reports no change. The onset rise in 13-25 Hz coherence between hippocampus and substantia nigra was significant in only one of the two animals, and it depends on which contacts are kept, which the paper does not describe. About 19 of the paper's 73 seizures seem to be missing from the dataset.
```

**Agent calls Bash**

```bash
cat > summaries/connolly-2024-seizure-01.md <<'E'
The paper's central finding, that seizure onset and offset patterns determine how the substantia nigra and cortex are entrained, could not be tested, because the dataset holds no seizure times, pattern labels or electrode locations. With seizures marked again and electrodes inferred, the rise of hippocampal power at onset held up in both animals. Nigral power also rose at onset in the two higher bands, but the lowest band changed too, where the paper reports no change. The onset rise in 13-25 Hz coherence between hippocampus and substantia nigra was significant in only one animal, and depends on which contacts are kept, which the paper does not describe. About 19 of the paper's 73 seizures seem to be missing.
E
python - <<'E'
p='docs/pilot-notes/connolly-2024-seizure-01.md'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("""late and that chan5, taken as the chronic lead, may be an ECoG contact; in reply
the variants were run over all 16 settings, shifted starts and a noise floor
were added,""","""late and that chan5, taken as the chronic lead, may be an ECoG contact; in reply
the variant with all contacts was run over all 16 settings, shifted starts and a
noise floor were added,""")
r("""were blocked; only one of two blocking reasons can be recorded for
`seizure-counts`, which lacks both the marks and some recordings, so the other
went in the notes;""","""were blocked; `seizure-counts` has two reasons to block, as both the marks and
some recordings are missing, and `metadata_insufficient` was used with the other
in the notes;""")
open(p,'w').write(s)
E
wc -w summaries/connolly-2024-seizure-01.md; cat docs/pilot-notes/connolly-2024-seizure-01.md
```

```
119 summaries/connolly-2024-seizure-01.md
# connolly-2024-seizure, Connolly et al. 2024

One claim reproduced on the dataset, four partially, none not reproduced and 17
blocked, all for insufficient metadata. All five tested outcomes rest on
assumptions: the seizures are marked again with a rule of the entry, the
electrodes are inferred from channel numbers and signal size, and the
normalization, tapers and form of Dunnett's test, which the paper leaves open,
are run under every reading the claims file names. The first verification round
agreed with 21 of the 22 outcomes and gave `fig2e-sn-power-offset` as partially
reproduced where the record had reproduced; the author took it. The second round
agreed with all 22, and nothing was proposed after it, so there was no third
round. It pins version 0.240621.2139, the only published one. The paper,
Connolly et al., "Seizure onset and offset pattern determine the entrainment of
the cortex and substantia nigra in the nonhuman primate model of focal temporal
lobe seizures" (PLOS ONE, doi:10.1371/journal.pone.0307906), records LFP in the
hippocampus (HPC) and substantia nigra (SN) of two rhesus macaques during 73
penicillin-induced seizures, and in NHP 2 also over the somatosensory cortex
(SI), and reports that power and HPC/SN coherence change at seizure onset and
offset in ways that depend on the onset pattern (LAF, HAS) and offset pattern
[... 77 more lines not kept]
```

**Agent**

Both files are written. I'm fixing two loose phrases and one overlong line in the notes before finishing.

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/connolly-2024-seizure-01.md'
s=open(p).read()
a=s.index("where S1 Table has 0.86, 3.8 and 18, and this"); b=s.index("No file holds the seizure start")
s=s[:a]+"""where S1 Table has 0.86, 3.8 and 18, and this is not fully explained. Round 1
found that the choice of a main reading decided the SN offset claim, that the
coherence outcome reverses when all contacts are kept, that the marks can come
late and that chan5, taken as the chronic lead, may be an ECoG contact; in reply
the variant with all contacts was run over all 16 settings, shifted starts and a
noise floor were added, and the statement that the main reading was fixed before
the tests was removed, as no output can show it. Round 2 found sentences the
outputs did not support, among them that the marks are not late by whole
seconds, and omitted results, which were corrected. The author asked a reader no
questions. The author's work took about 25 minutes, and the notebook ran in
about 1 minute at first; the final run of the entry took 93 s. An early
exploratory script overwrote some of its own results through a naming error and
was run again, with no effect on the entry; no entry run failed.

"""+s[b:]
open(p,'w').write(s)
E
awk 'length>80' docs/pilot-notes/connolly-2024-seizure-01.md; grep -cE '—|\brather\b' docs/pilot-notes/connolly-2024-seizure-01.md summaries/connolly-2024-seizure-01.md; git status --short docs summaries entries attempts claims
```

```
docs/pilot-notes/connolly-2024-seizure-01.md:0
summaries/connolly-2024-seizure-01.md:0
?? docs/pilot-notes/connolly-2024-seizure-01.md
?? summaries/connolly-2024-seizure-01.md
```

**Agent**

# connolly-2024-seizure, Connolly et al. 2024

One claim reproduced on the dataset, four partially, none not reproduced and 17 blocked, all for insufficient metadata. All five tested outcomes rest on assumptions: the seizures are marked again with a rule of the entry, the electrodes are inferred from channel numbers and signal size, and the normalization, tapers and form of Dunnett's test, which the paper leaves open, are run under every reading the claims file names. The first verification round agreed with 21 of the 22 outcomes and gave `fig2e-sn-power-offset` as partially reproduced where the record had reproduced; the author took it. The second round agreed with all 22, and nothing was proposed after it, so there was no third round. It pins version 0.240621.2139, the only published one. The paper, Connolly et al., "Seizure onset and offset pattern determine the entrainment of the cortex and substantia nigra in the nonhuman primate model of focal temporal lobe seizures" (PLOS ONE, doi:10.1371/journal.pone.0307906), records LFP in the hippocampus (HPC) and substantia nigra (SN) of two rhesus macaques during 73 penicillin-induced seizures, and in NHP 2 also over the somatosensory cortex (SI), and reports that power and HPC/SN coherence change at seizure onset and offset in ways that depend on the onset pattern (LAF, HAS) and offset pattern (ARR, RHY, BS). The claims were written from the version of record, its supplement and the figures; the paper links no code. Only the five claims on all seizures combined could be tested, on 14 seizures of NHP 1 and 39 of NHP 2. Every claim on the patterns is blocked, as the labels were given by hand with no numerical rule, and the seven on SI also lack the identity of the ECoG contacts; `seizure-counts` rests on the authors' own marks. HPC power rises at onset in all six animal and band pairs (p = 0.0061 or lower) and under all 32 readings on ranks, but at 1-7 Hz in NHP 2 the mean falls (0.0209 to 0.0189) while 29 of 39 seizures rise, and starts 2 s earlier or more do not reproduce the claim. At offset the three increases hold but 1-7 Hz is still raised in NHP 2 (p = 0.0013), and the rises in NHP 1 are partly built into the marks, which are made on an HPC contact. SN power rises at onset at 8-12 and 13-25 Hz in both animals, weakly in NHP 1 (p = 0.035 and 0.015), but 1-7 Hz changes too. At offset the SN rise persists in NHP 2 only with the test on ranks, and that it is no longer significant in NHP 1 holds with a z-score over the recording and fails with one over each seizure's extract. HPC/SN coherence at 13-25 Hz rises at onset in NHP 2 (0.483 to 0.615, p = 1.7e-06) and not significantly in NHP 1 (0.516 to 0.572, p = 0.51); all four means are within tolerance, which is weak evidence, as independent noise gives 0.406 with the same tapers, and with every stored contact kept and the 12-contact electrode in NHP 2 the claim is not reproduced. Post-ictal HPC power in NHP 1 falls to 0.03 to 0.07 of the pre-ictal level, where S1 Table has 0.86, 3.8 and 18, and this is not fully explained. Round 1 found that the choice of a main reading decided the SN offset claim, that the coherence outcome reverses when all contacts are kept, that the marks can come late and that chan5, taken as the chronic lead, may be an ECoG contact; in reply the variant with all contacts was run over all 16 settings, shifted starts and a noise floor were added, and the statement that the main reading was fixed before the tests was removed, as no output can show it. Round 2 found sentences the outputs did not support, among them that the marks are not late by whole seconds, and omitted results, which were corrected. The author asked a reader no questions. The author's work took about 25 minutes, and the notebook ran in about 1 minute at first; the final run of the entry took 93 s. An early exploratory script overwrote some of its own results through a naming error and was run again, with no effect on the entry; no entry run failed.

No file holds the seizure start and end times or the onset and offset pattern labels on which the paper's analysis rests; each has one ElectricalSeries and no intervals, events or processed data, and 17 of the 22 claims cannot be tested for lack of them (major). The location of every electrode is "unknown", all channels are in one electrode group and the channels are not described, so the files do not say which are in the HPC, the SN or over the SI, which belong to the chronic lead, or which ring and segment a contact is (major). The files of sub-Dory, taken as NHP 2, cover one recording day, 2021-05-19, and a new count finds 40 seizures (39 to 43 under other marking rules) where the paper reports 59, so about 19 seem not to be deposited; for sub-KP, taken as NHP 1, the same rule finds the paper's 14 (major). The other findings on the data are minor. The files of sub-KP hold 9 neural channels where the paper describes two 12-contact electrodes, so the average over the three segments of a ring cannot be repeated. Some channels do not record with the other contacts of their electrode and nothing marks them as unusable: chan42 and chan52 in the 2019-07-22 files of sub-KP, chan33 and chan51 in 2019-10-21-002 and chan51 in 2019-10-21-003, and 8 or 9 of the 24 channels from chan33 to chan56 in sub-Dory. The dandiset's metadata does not name the paper, the session descriptions are empty, and nothing says which subject is NHP 1 and which NHP 2. The paper does not say how each contact was normalized, which tapers were used, whether Dunnett's test was run on ranks or on values, how the start and end of a seizure were set, or whether unusable contacts were left out, and it names Dunnett's test in the Methods and the captions of S1 and S2 Tables but Tukey's in the legends of Figures 2 and 3. The questions put to the paper's authors are whether contacts were normalized over the whole recording or over each seizure, which time-bandwidth product and number of tapers were used, how Dunnett's test was applied after Friedman's, whether the seizure times, the pattern labels and the channel map can be shared, and which contacts were used in each session.

The author's points on the protocol: step 1.6 covers missing method details but not missing marks or channel labels, and both were rebuilt as assumptions for the five claims on all seizures, while the claims on the authors' own labels were blocked; `seizure-counts` has two reasons to block, as both the marks and some recordings are missing, and `metadata_insufficient` was used with the other in the notes; it does not say how to choose a main reading when the open details give 64 combinations, and one was chosen and the rest tallied; neither it nor the criterion says whether "above" in a rank test means by mean or by rank, and rank was used with the one case where they differ disclosed; for claims of absence it says to use the paper's test alone, but that test is itself open here, and the main reading was applied; and it gives no guidance on rating a finding that rests on an inference, so the missing seizures were worded as "seem not to be deposited" and rated major.

---

The paper's central finding, that seizure onset and offset patterns determine how the substantia nigra and cortex are entrained, could not be tested, because the dataset holds no seizure times, pattern labels or electrode locations. With seizures marked again and electrodes inferred, the rise of hippocampal power at onset held up in both animals. Nigral power also rose at onset in the two higher bands, but the lowest band changed too, where the paper reports no change. The onset rise in 13-25 Hz coherence between hippocampus and substantia nigra was significant in only one animal, and depends on which contacts are kept, which the paper does not describe. About 19 of the paper's 73 seizures seem to be missing.

## End of run

15 turns, 1 minutes, $0.95 at API prices, result: success.
