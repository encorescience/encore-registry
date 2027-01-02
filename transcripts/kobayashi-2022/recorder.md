# kobayashi-2022 · recorder · run 53219220991

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; python tools/readme_row.py kobayashi-2022; ls transcripts/kobayashi-2022 summaries | head -60; wc -c attempts/kobayashi-2022-01.yaml claims/kobayashi-2022.yaml transcripts/kobayashi-2022/*
```

```
<persisted-output>
Output too large (38KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bb63aebc-97a7-4553-9562-11a19da1e0c6/tool-results/bo8ez6mgc.txt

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
        if any(isinstance(v,str) and 'ds004128' in v for v in o.values()): print(json.dumps(o,indent=1)[:5000])
        for k,v in o.items():
            if 'ds004128' in k: print(k,json.dumps(v,indent=1)[:5000])
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

```
(Bash completed with no output)
```

**Agent calls Read**

```json
{
 "file_path": "claims/kobayashi-2022.yaml"
}
```

```
1	# Claims for Kobayashi, Kable, Hsu & Jenkins (2022), PNAS, "Neural representations of others'
2	# traits predict social decisions", on OpenNeuro ds004128.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record as served by PubMed Central (PMC9295729, JATS, flattened), main
7	# text with Materials and Methods, and the SI Appendix PDF (Figures S1 and S2, Table S1). The
8	# main figures were not supplied as images, so they were read from their legends only. The
9	# reference list is not in the text, so references 42 and 94, which the Methods cite for the
10	# distance formula and the covariance shrinkage, could not be identified from it.
11	#
12	# Code read: the "analysis code" folder of the OSF project the paper links (osf.io/qkrhm). It holds
13	# one file, choicecorr_permutation.m (version 1, 2022-05-25, sha256 367e8992...d067), which makes
14	# Figure 1C. There is no code for the fMRI analyses, for Figure S1, for the separate payoffs of
15	# Figure S2, or for the second RSA. The project's data folder was not opened.
16	#
17	# The data the paper used. 43 people were scanned; 1 was removed for image artifacts and 10 for
18	# motion (frame-wise or cumulative displacement above 2 mm or 2.5 degrees), leaving 32 (22 women, 10
19	# men, 18 to 64 years, mean 27.5). 3T Siemens Trio; T1-weighted MPRAGE, 1 mm; EPI, 3 mm voxels, 0.15
20	# mm gap, 32 oblique slices, TR 2 s, TE 30 ms; two runs of 80 trials. Each trial shows one of 20
[... 759 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/kobayashi-2022-01.yaml"
}
```

```
1	schema_version: 3
2	id: kobayashi-2022-01
3	datasets:
4	- archive: openneuro
5	  id: ds004128
6	  version: 1.0.0
7	  doi: 10.18112/openneuro.ds004128.v1.0.0
8	  relation: primary
9	paper: doi:10.1073/pnas.2116944119
10	date: 2027-01-01
11	entry: kobayashi-2022
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-21
20	  runner:
[... 941 more lines not kept]
```

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | xargs -I{} sh -c 'echo "=== {}"; wc -w {}'; git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 3 | xargs cat
```

```
=== docs/pilot-notes/abramson-2023-01.md
1312 docs/pilot-notes/abramson-2023-01.md
=== docs/pilot-notes/adams-2017-01.md
1134 docs/pilot-notes/adams-2017-01.md
=== docs/pilot-notes/aerts-2018-01.md
1423 docs/pilot-notes/aerts-2018-01.md
=== docs/pilot-notes/agarwal-2018-01.md
1227 docs/pilot-notes/agarwal-2018-01.md
=== docs/pilot-notes/aimon-2019-01.md
1230 docs/pilot-notes/aimon-2019-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
[... 294 more lines not kept]
```

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | sed -n 4,5p | xargs cat; echo =====ROW; python tools/readme_row.py kobayashi-2022; ls -la transcripts/kobayashi-2022; ls summaries | tail -5; f=$(ls -t summaries/* | head -2); cat $f; grep -n -i -B3 -A25 'ds004128' targets/*.json | head -80; python -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d),list(d)[:5] if isinstance(d,dict) else d[:2])" | cut -c1-1500
```

**Agent calls Bash**

```bash
cat transcripts/kobayashi-2022/author-report.md; wc -c transcripts/kobayashi-2022/*-report.md
```

```
# agarwal-2018, Agarwal et al. 2018

No claim reproduced on the dataset, none partially, none not reproduced and 23
blocked, 20 for missing data and three for insufficient metadata; the three
cAMP concentration claims, which also use constants from Agarwal et al. 2014
(`with_inputs`), are counted apart and are blocked for missing data as well.
The link claim `link-figs3-example-traces`, which the author added after a
first look at the match, is left out of these counts and reproduced. No
outcome rests on an assumption. Both verification rounds agreed with all 27
outcomes, and nothing was proposed after the second, so there was no third
round. It pins version 1, the only published version. The paper, Agarwal,
Gratwohl, Cozad, Yang, Clancy and Harvey, "Compartmentalized cAMP Signaling
Associated With Lipid Raft and Non-raft Membrane Domains in Adult Ventricular
Myocytes" (Frontiers in Pharmacology, doi:10.3389/fphar.2018.00332), expresses
three FRET biosensors in cultured rat ventricular myocytes, one in the cytosol
(Epac2-camps), one in non-raft membrane (Epac2-CAAX) and one in lipid rafts
(Epac2-MyrPalm), and reports that the responses to isoproterenol (Iso) are
similar at all three, that those to PGE1, to the adenylyl cyclase inhibitor
MDL12330A and to a low dose of forskolin are largest in non-raft membrane,
that basal cAMP is higher there, and that PDE2 and PDE4 inhibition act more
[... 237 more lines not kept]
```

```
The attempt on Kobayashi et al. (2022) is done: of 25 claims, 21 are reproduced, 4 are not, and none is blocked. Steps 1 to 6 are complete and `entry.py check` gives 0 errors. Nothing is committed or verified by me.

## 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| figs1-ratings-consistent | reproduced | r .945 and .978 |
| fig1c-adv-warmth | reproduced | r -.599, P .004 |
| fig1c-adv-no-competence | reproduced | r -.093, P .34 |
| fig1c-adv-warmth-stronger | reproduced | P .005 |
| fig1c-disadv-competence | reproduced | r -.428, P .040 |
| fig1c-disadv-no-warmth | reproduced | r -.108, P .31 |
| fig1c-disadv-competence-stronger | **not reproduced**, seed-sensitive | P .0508 (five seeds .0488 to .0513; paper .049) |
| figs2a (3 claims) | reproduced | all r within tolerance where given |
| figs2b (3 claims) | reproduced | same pattern of P values as the paper |
| figs2c (2 claims) and figs2d (2 claims) | reproduced | all r within tolerance where given |
| fig2b-ofc-trait | **not reproduced**, assumed | smallest P .22; authors' deposited maps .018 |
| fig2b-mentalizing-trait | reproduced, assumed | TPJ P .046, STS P .011 |
| fig2b-frontal-trait | reproduced, assumed, seed-sensitive | IFG .008, SFG .044, PMC .047 (PMC fails in two of five seeds) |
| tables1-peaks | **not reproduced**, assumed | 2 of 6 T values and 0 of 6 sizes within tolerance |
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/kobayashi-2022; cat claims-report.md claims-check-report.md author-revise-1-report.md author-revise-2-report.md verifier-1-report.md
```

```
I wrote `claims/kobayashi-2022.yaml` with 25 claims. The checker finds all quotes and statistical values and reports 0 problems. Nothing was committed.

**Text read**
- **Paper:** version of record from PubMed Central (PMC9295729), with Methods, and the SI Appendix (Figures S1 and S2, Table S1). The supplement came only as a PDF, so I extracted its text to a temporary file for the checker. To re-check the SI quotes, that text has to be extracted again.
- **Code:** the OSF project's code folder holds one script, `choicecorr_permutation.m`, which makes Figure 1C. There is no code for the fMRI analyses. I did not open the OSF data folder or the dataset.

**Counts**

| | Claims |
|---|---|
| Total | 25 |
| With a quote | 24 (Table S1's numbers are `inferred`) |
| With statistics | 21 |
| With a criterion | 25 |
| With expected values | 8 |

All 25 are `with_inputs`, because every analysis uses warmth and competence ratings from an earlier online sample.

**Details left open, with the readings named**
- **Rating consistency (S1):** raw averages, or ratings z-scored within each participant.
[... 214 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/kobayashi-2022/verifier-2-report.md; sed -n 1,200p tools/readme_row.py; grep -rl -F '(+' docs/pilot-notes | head -3; grep -l "no claim uses\|with_inputs" docs/pilot-notes/*.md | tail -8; cat questions/kobayashi-2022.yaml; sed -n 47740,47790p targets/openneuro.json; grep -c . targets/dandisets.json; grep -n "4128" targets/dandisets.json | head
```

```
cat: transcripts/kobayashi-2022/verifier-2-report.md: No such file or directory
sed: can't read tools/readme_row.py: No such file or directory
grep: docs/pilot-notes: No such file or directory
grep: docs/pilot-notes/*.md: No such file or directory
cat: questions/kobayashi-2022.yaml: No such file or directory
sed: can't read targets/openneuro.json: No such file or directory
grep: targets/dandisets.json: No such file or directory
grep: targets/dandisets.json: No such file or directory
```

**Agent calls Bash**

```bash
cd  && cat transcripts/kobayashi-2022/verifier-2-report.md; cat questions/kobayashi-2022.yaml; sed -n 47738,47775p targets/openneuro.json; grep -c "ds004128" targets/dandisets.json; cat tools/readme_row.py | head -60; for f in $(grep -l "with_inputs" docs/pilot-notes/*.md | tail -60); do sed -n 3,8p $f | grep -i -A3 -B2 "every claim\|all .* claims\|No claim" ; done | head -60; git status --short
```

```
# Verifier report, round 2: kobayashi-2022-01

**Counts, from the claims file and the attempt record.** There are 25 claims: 19 reproduced, 2 partially reproduced and 4 not reproduced. The claim ids match in both files. I ran no analysis. The checks below use the printed outputs, the code, the paper's text and the 34 stored images.

## 1. Outcomes

I agree with all 25 stated outcomes.

| Claims | Stated outcome | My view |
|---|---|---|
| 16 of the 17 behavioural claims | reproduced | Agree. The values and P match `behavior.ipynb` cells 11 to 59, and no outcome changes with the seed. |
| fig1c-disadv-competence-stronger | not reproduced | Agree. P is .0508, and .0511 with 400,000 permutations. The record correctly marks it seed-sensitive and calls it a missed threshold with a matching number. |
| fig2b-ofc-trait | not reproduced | Agree. P is .123 (adopted) and .443 (main), and it fails under all five seeds. |
| fig2b-mentalizing-trait | partially reproduced | Agree, but this rests on a choice. Reading (b) in the adopted maps would give "reproduced" under all five seeds. Reading (a) gives one of two regions, with the left STS at .0474 to .0552. |
| fig2b-frontal-trait | partially reproduced | Agree, with a caveat on the group mask (section 3, item 1). |
| tables1-peaks | not reproduced | Agree. |
| disc-no-mpfc-trait, disc-no-hippocampus-trait | reproduced | Agree. |
| fig3b-ofc-predicts-choice | not reproduced | Agree, as a weak test. |
| fig3b-other-regions-no-choice | reproduced | Agree, as weak support. |

[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/kobayashi-2022-01.md <<'E'
# kobayashi-2022, Kobayashi et al. 2022

No claim rests on the dataset alone: all 25 claims also use the warmth and
competence ratings of an independent online sample, taken from the authors' OSF
project (`with_inputs`), and are counted apart, with 19 reproduced, two
partially and four not reproduced; none is blocked. The eight imaging outcomes
rest on assumptions, and two outcomes are marked seed sensitive. The first
verification round agreed with 23 of the 25 outcomes and gave
`fig2b-mentalizing-trait` and `fig2b-frontal-trait` as partially reproduced
where the record had reproduced; the author took both. The second round agreed
with all 25, and nothing was proposed after it, so there was no third round. It
pins version 1.0.0. The paper, Kobayashi, Kable, Hsu and Jenkins, "Neural
representations of others' traits predict social decisions" (PNAS 2022,
doi:10.1073/pnas.2116944119), scans 32 people while they choose between equal
and unequal allocations of money for 20 recipients described by a social group,
and reports that a recipient's warmth goes with fewer unequal choices when the
inequity favours the participant and competence with fewer when it favours the
recipient, that response patterns in the left lateral orbitofrontal cortex
(OFC) and five other regions follow the recipients' traits, and that only those
in the OFC predict individual choices. The claims were written from the version
of record, the SI Appendix and the one posted script, without the figure images
and without opening the OSF data folder. Every claim could be tested, but the
imaging ones only with a substitute pipeline, as the T1 images cannot be read
and SPM12 and FSL could not be installed: gray matter and normalisation come
from the mean EPI registered to a template, and the models and the group test
were written in Python. Of the 17 behavioural claims 16 reproduce. Warmth gives
r = -0.599 in advantageous trials (P = 0.0040, against -0.60 and 0.004) and
competence r = -0.428 in disadvantageous ones (one-tailed P = 0.0395, against
-0.43 and 0.040; 0.059 in two tails). `fig1c-disadv-competence-stronger` is
missed at the threshold with a matching number, P = 0.0508 against 0.049, and
two of five seeds fall below 0.05. In the imaging analysis the reading adopted
for the trait claims of presence, gray matter above 0.1 with the covariance of
the training run, is the one whose maps agree best with the 32 first-level maps
the authors deposited (median r 0.773, against 0.693 in the claims file's main
reading), and the main reading is shown beside it. No cluster is found at the
OFC (smallest corrected P 0.123, and 0.443 in the main reading), while the
deposited maps give P 0.018 in the same group test, so the difference arises
before the group stage; the record calls this a failure of the substitute
pipeline and not evidence against the paper. The mentalizing claim is partial
because the printed peak of the right temporoparietal junction lies in a
significant cluster (P 0.043) and that of the left superior temporal sulcus does
not (P 0.055); both pass if a significant voxel within 10 mm is enough. The
frontal claim is partial because the right premotor cortex is missed (P 0.080),
though the main reading has all three regions within 10 mm. `tables1-peaks` is
not reproduced, with three of six clusters found, two T values within tolerance
and no cluster size. The absence of trait signal in the medial prefrontal cortex
and the hippocampus reproduces. The link of OFC patterns with choices is not
reproduced (corrected P 0.910 against 0.011, and 0.297 at the lowest over the
variants), in what the record calls a weak test: the masks come from the
deposited maps, as the raw data gave no OFC cluster, the region holds a median
of 12 native voxels, and the positive mean rests largely on one participant.
That no other region predicts choices reproduces with weak support, as the
pipeline finds no relation to choices anywhere. Round 1 found an unstated
signal mask that could remove OFC voxels, an adopted reading that was not the
claims file's main one and no list of clusters outside Table S1; in reply SPM12's
default mask was used and stated, the two gray matter and covariance choices
were combined, and timing, motion and cluster checks were added. Round 2 found
that the "weak tendency" stated for the OFC and choices was not supported and
that the frontal claim also depends on the group mask. In reply the author ran
the template's gray matter as the mask under five seeds, with which both
mentalizing regions pass under every seed, which would be a reproduction; the
outcome was kept as partial, and no verifier has reviewed that result. Two
questions went to a reader in `questions/kobayashi-2022.yaml`, on the code's
rule for repeated pairs and on the deposited maps as masks. The behavioural
notebook ran in 67 s and the imaging one in 54.7 min at first, and in 55 s and
56 min at the end, against a 60-minute limit. The registration first ignored its
seed, so development runs differed until this was fixed.

None of the 32 T1-weighted images that snapshot 1.0.0 lists can be read: each
address the archive gives answers 404 NoSuchVersion, and the same addresses
without a version id answer 404 NoSuchKey, while all 64 BOLD runs answer, so the
paper's segmentation and normalisation cannot be done from this snapshot
(major). In sub-BQEOSS, sub-CTOBJA, sub-INTQZE and sub-UYWGQY, 35 to 39 of the
160 recipient and payoff pairs were shown twice and as many never (149 of 5,120
over the dataset), where the Methods say each recipient is seen once with each
payoff (minor, lowered from major after round 2). Keeping one choice per pair,
as the paper's code does, matches the 22 printed correlations within 0.005;
counting every trial gives values up to 0.049 from them and would make
`figs2b-disadv-competence-by-payoff` partial. The Methods say the equal
allocation was always on the left, while `task-DG_events.json` and the authors'
own choice logs have it on the right in every trial; the error is likely in the
Methods. In the paper's code, `choicecorr_permutation.m` counts permuted
correlations at or above the observed one, which for the negative correlations
of Figure 1C gives about 1 minus the printed P. In the OSF deposit, the averages
called those of the scanned participants are over all 38 people rated, not the 32
analysed, which changes the correlations with the independent sample in the
third decimal only. The deposited first-level maps give the six regions of Table
S1 and five of six T values in the group test used here, but none of the cluster
sizes within 10% (right temporoparietal junction 100 voxels against 518, right
premotor cortex 138 against 36); FSL randomise itself was not run, so part of
the difference may come from the group mask or the cluster definition. The paper
excluded people who moved more than 2 mm or 2.5 degrees, and by the realignment
used here three of the 32 exceed 2 mm (2.73, 2.06 and 2.21), which may be a
difference of measure; without them the adopted reading finds the same regions.
No code for the imaging analyses is deposited. The questions put to the paper's
authors are how gray matter and the group mask were defined and whether voxels
with low signal were left out; what the target and weight of the covariance
shrinkage were, and whether the residuals came from the training run or both
runs; which strings were counted for the character control and with what
distance; how missing responses, and a participant with the same choices for
every recipient, were handled in the choice analysis; which T Table S1 gives and
why its sizes differ from those of the deposited maps; and which atlas bounds
the medial prefrontal cortex and the hippocampus.

The author's points on the protocol: it does not say whether to substitute or
block when a file the method needs cannot be read, and the mean EPI was
substituted with the deviation recorded; the task says to open each file at its
first address, which fails for the T1 images, and no other copies were looked
for; the criterion of `fig3b-ofc-predicts-choice` allows no mask without an OFC
cluster found here, though the authors' maps are public, and they were used as a
stated assumption; some claims define only "reproduced", which leaves no middle
outcome for a P value that straddles 0.05, and the claim's own seed was followed
and the outcome marked seed sensitive; the five-seed rule covers the test's own
random draws and not randomness in preprocessing, so the registration seed was
fixed and the variation described; the Figure 2B criteria list two readings of
location without saying which decides, and the 10 mm one was used at first;
`datasets` has no place for the authors' OSF project, which was listed under
`inputs`; `measured` needs a number even when a cluster is missing, and the
largest T within 10 mm and a size of 0 were given at first; and any edit to a
conclusion forces a full rerun, which did not fit in the time left.
E
cat > summaries/kobayashi-2022-01.md <<'E'
The paper's behavioural findings held up in this data, its brain findings only in part. People chose unequal splits in their own favour less often for warmer recipients (r = -0.60), and splits favouring the recipient less often for more competent ones (r = -0.43). Coding of these traits in response patterns was found in some of the reported temporoparietal, temporal and frontal regions, but not in the left lateral orbitofrontal cortex. The link between orbitofrontal patterns and individual choices did not reproduce either, in a weak test. The most likely reason for both is the substitute image processing used here, as the dataset's anatomical scans cannot be read; the authors' own deposited maps do show the orbitofrontal trait signal.
E
wc -w docs/pilot-notes/kobayashi-2022-01.md summaries/kobayashi-2022-01.md
grep -n -P '—|\brather\b|\*\*' docs/pilot-notes/kobayashi-2022-01.md summaries/kobayashi-2022-01.md
python -c "
import json;d=json.load(open('targets/openneuro.json'))
print([t.get('catalystneuro','absent') for t in d['targets'] if t['id']=='ds004128'])"
git status --short docs summaries
```

```
1516 docs/pilot-notes/kobayashi-2022-01.md
 120 summaries/kobayashi-2022-01.md
1636 total
[[]]
?? docs/pilot-notes/kobayashi-2022-01.md
?? summaries/kobayashi-2022-01.md
```

**Agent**

The notes and summary are both drafted but run long, so I'm trimming them: the summary must be under 120 words, and the notes should match the length of the recent ones.

**Agent calls Bash**

```bash
python - <<'E'
import re,textwrap
p='docs/pilot-notes/kobayashi-2022-01.md'
paras=open(p).read().strip().split('\n\n')
head,body=paras[0],[' '.join(x.split('\n')) for x in paras[1:]]
def sub(i,a,b):
    assert body[i].count(a)==1,(i,a); body[i]=body[i].replace(a,b)
sub(0," The absence of trait signal in the medial prefrontal cortex and the hippocampus reproduces."," The absence of trait signal in the medial prefrontal cortex and hippocampus reproduces.")
sub(0,", and the main reading is shown beside it. No cluster",". No cluster")
sub(0,"; in reply SPM12's default mask was used and stated, the two gray matter and covariance choices were combined, and timing, motion and cluster checks were added.","; in reply SPM12's default mask was used and stated, and timing, motion and cluster checks were added.")
sub(0," In reply the author ran the template's gray matter as the mask under five seeds, with which both mentalizing regions pass under every seed, which would be a reproduction; the outcome was kept as partial, and no verifier has reviewed that result."," In reply the author ran the template's gray matter as the mask, with which both mentalizing regions pass under all five seeds, which would be a reproduction; the outcome was kept as partial, and no verifier has reviewed that result.")
sub(1,": each address the archive gives answers 404 NoSuchVersion, and the same addresses without a version id answer 404 NoSuchKey, while all 64 BOLD runs answer, so",": each address answers 404, with or without its version id, while all 64 BOLD runs answer, so")
sub(1,"; FSL randomise itself was not run, so part of the difference may come from the group mask or the cluster definition","; part of the difference may come from the group mask or the cluster definition, as FSL randomise itself was not run")
open(p,'w').write(head+'\n\n'+'\n\n'.join(textwrap.fill(b,80,break_long_words=False,break_on_hyphens=False) for b in body)+'\n')
q='summaries/kobayashi-2022-01.md'
open(q,'w').write("The paper's behavioural findings held up in this data, its brain findings only in part. People chose unequal splits in their own favour less often for warmer recipients (r = -0.60), and splits favouring the recipient less often for more competent ones (r = -0.43). Response patterns followed these traits in some of the reported temporoparietal, temporal and frontal regions, but not in the left lateral orbitofrontal cortex. The link between orbitofrontal patterns and individual choices did not reproduce either, in a weak test. The likely reason for both is the substitute image processing used here, as the dataset's anatomical scans cannot be read; the authors' deposited maps do show the orbitofrontal trait signal.\n")
E
wc -w docs/pilot-notes/kobayashi-2022-01.md summaries/kobayashi-2022-01.md; grep -n -P '—|\brather\b|\*\*' docs/pilot-notes/kobayashi-2022-01.md summaries/kobayashi-2022-01.md; cat docs/pilot-notes/kobayashi-2022-01.md summaries/kobayashi-2022-01.md
```

```
1487 docs/pilot-notes/kobayashi-2022-01.md
 114 summaries/kobayashi-2022-01.md
1601 total
# kobayashi-2022, Kobayashi et al. 2022

No claim rests on the dataset alone: all 25 claims also use the warmth and
competence ratings of an independent online sample, taken from the authors' OSF
project (`with_inputs`), and are counted apart, with 19 reproduced, two
partially and four not reproduced; none is blocked. The eight imaging outcomes
rest on assumptions, and two outcomes are marked seed sensitive. The first
verification round agreed with 23 of the 25 outcomes and gave
`fig2b-mentalizing-trait` and `fig2b-frontal-trait` as partially reproduced
where the record had reproduced; the author took both. The second round agreed
with all 25, and nothing was proposed after it, so there was no third round. It
pins version 1.0.0. The paper, Kobayashi, Kable, Hsu and Jenkins, "Neural
representations of others' traits predict social decisions" (PNAS 2022,
doi:10.1073/pnas.2116944119), scans 32 people while they choose between equal
and unequal allocations of money for 20 recipients described by a social group,
and reports that a recipient's warmth goes with fewer unequal choices when the
inequity favours the participant and competence with fewer when it favours the
[... 102 more lines not kept]
```

**Agent**

# kobayashi-2022, Kobayashi et al. 2022

No claim rests on the dataset alone: all 25 claims also use the warmth and competence ratings of an independent online sample, taken from the authors' OSF project (`with_inputs`), and are counted apart, with 19 reproduced, two partially and four not reproduced; none is blocked. The eight imaging outcomes rest on assumptions, and two outcomes are marked seed sensitive. The first verification round agreed with 23 of the 25 outcomes and gave `fig2b-mentalizing-trait` and `fig2b-frontal-trait` as partially reproduced where the record had reproduced; the author took both. The second round agreed with all 25, and nothing was proposed after it, so there was no third round. It pins version 1.0.0. The paper, Kobayashi, Kable, Hsu and Jenkins, "Neural representations of others' traits predict social decisions" (PNAS 2022, doi:10.1073/pnas.2116944119), scans 32 people while they choose between equal and unequal allocations of money for 20 recipients described by a social group, and reports that a recipient's warmth goes with fewer unequal choices when the inequity favours the participant and competence with fewer when it favours the recipient, that response patterns in the left lateral orbitofrontal cortex (OFC) and five other regions follow the recipients' traits, and that only those in the OFC predict individual choices. The claims were written from the version of record, the SI Appendix and the one posted script, without the figure images and without opening the OSF data folder. Every claim could be tested, but the imaging ones only with a substitute pipeline, as the T1 images cannot be read and SPM12 and FSL could not be installed: gray matter and normalisation come from the mean EPI registered to a template, and the models and the group test were written in Python. Of the 17 behavioural claims 16 reproduce. Warmth gives r = -0.599 in advantageous trials (P = 0.0040, against -0.60 and 0.004) and competence r = -0.428 in disadvantageous ones (one-tailed P = 0.0395, against -0.43 and 0.040; 0.059 in two tails). `fig1c-disadv-competence-stronger` is missed at the threshold with a matching number, P = 0.0508 against 0.049, and two of five seeds fall below 0.05. In the imaging analysis the reading adopted for the trait claims of presence, gray matter above 0.1 with the covariance of the training run, is the one whose maps agree best with the 32 first-level maps the authors deposited (median r 0.773, against 0.693 in the claims file's main reading). No cluster is found at the OFC (smallest corrected P 0.123, and 0.443 in the main reading), while the deposited maps give P 0.018 in the same group test, so the difference arises before the group stage; the record calls this a failure of the substitute pipeline and not evidence against the paper. The mentalizing claim is partial because the printed peak of the right temporoparietal junction lies in a significant cluster (P 0.043) and that of the left superior temporal sulcus does not (P 0.055); both pass if a significant voxel within 10 mm is enough. The frontal claim is partial because the right premotor cortex is missed (P 0.080), though the main reading has all three regions within 10 mm. `tables1-peaks` is not reproduced, with three of six clusters found, two T values within tolerance and no cluster size. The absence of trait signal in the medial prefrontal cortex and hippocampus reproduces. The link of OFC patterns with choices is not reproduced (corrected P 0.910 against 0.011, and 0.297 at the lowest over the variants), in what the record calls a weak test: the masks come from the deposited maps, as the raw data gave no OFC cluster, the region holds a median of 12 native voxels, and the positive mean rests largely on one participant. That no other region predicts choices reproduces with weak support, as the pipeline finds no relation to choices anywhere. Round 1 found an unstated signal mask that could remove OFC voxels, an adopted reading that was not the claims file's main one and no list of clusters outside Table S1; in reply SPM12's default mask was used and stated, and timing, motion and cluster checks were added. Round 2 found that the "weak tendency" stated for the OFC and choices was not supported and that the frontal claim also depends on the group mask. In reply the author ran the template's gray matter as the mask, with which both mentalizing regions pass under all five seeds, which would be a reproduction; the outcome was kept as partial, and no verifier has reviewed that result. Two questions went to a reader in `questions/kobayashi-2022.yaml`, on the code's rule for repeated pairs and on the deposited maps as masks. The behavioural notebook ran in 67 s and the imaging one in 54.7 min at first, and in 55 s and 56 min at the end, against a 60-minute limit. The registration first ignored its seed, so development runs differed until this was fixed.

None of the 32 T1-weighted images that snapshot 1.0.0 lists can be read: each address answers 404, with or without its version id, while all 64 BOLD runs answer, so the paper's segmentation and normalisation cannot be done from this snapshot (major). In sub-BQEOSS, sub-CTOBJA, sub-INTQZE and sub-UYWGQY, 35 to 39 of the 160 recipient and payoff pairs were shown twice and as many never (149 of 5,120 over the dataset), where the Methods say each recipient is seen once with each payoff (minor, lowered from major after round 2). Keeping one choice per pair, as the paper's code does, matches the 22 printed correlations within 0.005; counting every trial gives values up to 0.049 from them and would make `figs2b-disadv-competence-by-payoff` partial. The Methods say the equal allocation was always on the left, while `task-DG_events.json` and the authors' own choice logs have it on the right in every trial; the error is likely in the Methods. In the paper's code, `choicecorr_permutation.m` counts permuted correlations at or above the observed one, which for the negative correlations of Figure 1C gives about 1 minus the printed P. In the OSF deposit, the averages called those of the scanned participants are over all 38 people rated, not the 32 analysed, which changes the correlations with the independent sample in the third decimal only. The deposited first-level maps give the six regions of Table S1 and five of six T values in the group test used here, but none of the cluster sizes within 10% (right temporoparietal junction 100 voxels against 518, right premotor cortex 138 against 36); part of the difference may come from the group mask or the cluster definition, as FSL randomise itself was not run. The paper excluded people who moved more than 2 mm or 2.5 degrees, and by the realignment used here three of the 32 exceed 2 mm (2.73, 2.06 and 2.21), which may be a difference of measure; without them the adopted reading finds the same regions. No code for the imaging analyses is deposited. The questions put to the paper's authors are how gray matter and the group mask were defined and whether voxels with low signal were left out; what the target and weight of the covariance shrinkage were, and whether the residuals came from the training run or both runs; which strings were counted for the character control and with what distance; how missing responses, and a participant with the same choices for every recipient, were handled in the choice analysis; which T Table S1 gives and why its sizes differ from those of the deposited maps; and which atlas bounds the medial prefrontal cortex and the hippocampus.

The author's points on the protocol: it does not say whether to substitute or block when a file the method needs cannot be read, and the mean EPI was substituted with the deviation recorded; the task says to open each file at its first address, which fails for the T1 images, and no other copies were looked for; the criterion of `fig3b-ofc-predicts-choice` allows no mask without an OFC cluster found here, though the authors' maps are public, and they were used as a stated assumption; some claims define only "reproduced", which leaves no middle outcome for a P value that straddles 0.05, and the claim's own seed was followed and the outcome marked seed sensitive; the five-seed rule covers the test's own random draws and not randomness in preprocessing, so the registration seed was fixed and the variation described; the Figure 2B criteria list two readings of location without saying which decides, and the 10 mm one was used at first; `datasets` has no place for the authors' OSF project, which was listed under `inputs`; `measured` needs a number even when a cluster is missing, and the largest T within 10 mm and a size of 0 were given at first; and any edit to a conclusion forces a full rerun, which did not fit in the time left.

---

The paper's behavioural findings held up in this data, its brain findings only in part. People chose unequal splits in their own favour less often for warmer recipients (r = -0.60), and splits favouring the recipient less often for more competent ones (r = -0.43). Response patterns followed these traits in some of the reported temporoparietal, temporal and frontal regions, but not in the left lateral orbitofrontal cortex. The link between orbitofrontal patterns and individual choices did not reproduce either, in a weak test. The likely reason for both is the substitute image processing used here, as the dataset's anatomical scans cannot be read; the authors' deposited maps do show the orbitofrontal trait signal.

## End of run

13 turns, 1 minutes, $1.09 at API prices, result: success.
