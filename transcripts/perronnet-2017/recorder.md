# perronnet-2017 · recorder · run 53038592164

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; echo; python tools/readme_row.py perronnet-2017; ls transcripts/perronnet-2017 docs/pilot-notes summaries entries/perronnet-2017; wc -c transcripts/perronnet-2017/* attempts/perronnet-2017-01.yaml claims/perronnet-2017.yaml; head -5 docs/pilot-notes/knierim-2000-02.md
```

**Agent calls Bash**

```bash
cat attempts/perronnet-2017-01.yaml; grep -n -B3 -A40 ds002336 targets/dandisets.json | head -120
```

```
<persisted-output>
Output too large (68.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3f1b5e28-8652-40da-894d-9987d68e15fa/tool-results/bxlpdo16z.txt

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
<persisted-output>
Output too large (119KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3f1b5e28-8652-40da-894d-9987d68e15fa/tool-results/bce1c0sdy.txt

Preview (first 2KB):
schema_version: 3
id: perronnet-2017-01
datasets:
- archive: openneuro
  id: ds002336
  version: 2.0.2
  doi: 10.18112/openneuro.ds002336.v2.0.2
  relation: primary
paper: doi:10.3389/fnhum.2017.00193
date: 2026-12-31
entry: perronnet-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/perronnet-2017.yaml
```

```
<persisted-output>
Output too large (54.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3f1b5e28-8652-40da-894d-9987d68e15fa/tool-results/bsxpuaesp.txt

Preview (first 2KB):
# Claims for Perronnet, Lecuyer, Mano, Bannier, Lotte, Clerc & Barillot (2017), "Unimodal Versus
# Bimodal EEG-fMRI Neurofeedback of a Motor Imagery Task", Frontiers in Human Neuroscience 11:193.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, open access, from PubMed Central (PMC5397479), as the flattened
# text under paper/, in full. That text drops the four display equations of "Real-time data
# processing" and all figure content, so these were read from the publisher's own copies: the
# equations from the article's JATS XML at PubMed Central, and Figures 4 to 9 from the images on the
# journal's page. Figure 9 is a table of every t-test and is the only place some results are given.
# The eight p-values tools/claims_check.py does not find in the text (in the four claims whose ids start
# with "fig9") are printed
# there and were confirmed by reading it.
# The article's XML lists no supplementary material, and the paper links no code and no data
# deposit, so there was no code to read. The papers it cites for methods (Chiew et al. 2012, Neuper et al. 2006,
# Blankertz et al. 2008, Ramoser et al. 2000, Maumet 2013) were not read. The dataset's data and
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/perronnet-2017 && cat author-report.md; for f in $(ls *-report.md | grep -v author); do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3f1b5e28-8652-40da-894d-9987d68e15fa/tool-results/b53ggxy06.txt

Preview (first 2KB):
The attempt on perronnet-2017 is finished. Of 35 claims, 9 are reproduced, 3 partially reproduced, 19 not reproduced and 4 blocked. The entry passes its checks, and two clean runs of the final code gave identical numbers. The handover is built, and I have not committed or verified anything.

## 1. Outcomes

"A" marks an outcome resting on an assumption about a detail the paper leaves open. "S" marks one that changes with the seed of the image registration.

| Claim | Outcome | Main result |
|---|---|---|
| fig4-motor-execution | Not reproduced, A | No cluster survives voxel-level FWE |
| fig4-execution-imagery-similar | Not reproduced, A | Same |
| fig4-all-nf-premotor-sma | Not reproduced, A | Same |
| fig4-fmri-feedback-right-network | Not reproduced, A | Same |
| fig4-fmri-nf-insula-visual | Not reproduced, A | Same |
| fig4-bimodal-m1-mtg-ipl | Not reproduced, A | Same |
| fig4-bimodal-more-widespread | Not reproduced, A | 0 voxels in all three maps |
| fig5-fmri-laterality-nf1 | Reproduced | +0.314%, p = 0.006 |
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3f1b5e28-8652-40da-894d-9987d68e15fa/tool-results/bxlpdo16z.txt",
 "allow_large": true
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
[... 2210 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/perronnet-2017-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: perronnet-2017-01
3	datasets:
4	- archive: openneuro
5	  id: ds002336
6	  version: 2.0.2
7	  doi: 10.18112/openneuro.ds002336.v2.0.2
8	  relation: primary
9	paper: doi:10.3389/fnhum.2017.00193
10	date: 2026-12-31
11	entry: perronnet-2017
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1625 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/perronnet-2017.yaml",
 "allow_large": true
}
```

```
1	# Claims for Perronnet, Lecuyer, Mano, Bannier, Lotte, Clerc & Barillot (2017), "Unimodal Versus
2	# Bimodal EEG-fMRI Neurofeedback of a Motor Imagery Task", Frontiers in Human Neuroscience 11:193.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access, from PubMed Central (PMC5397479), as the flattened
7	# text under paper/, in full. That text drops the four display equations of "Real-time data
8	# processing" and all figure content, so these were read from the publisher's own copies: the
9	# equations from the article's JATS XML at PubMed Central, and Figures 4 to 9 from the images on the
10	# journal's page. Figure 9 is a table of every t-test and is the only place some results are given.
11	# The eight p-values tools/claims_check.py does not find in the text (in the four claims whose ids start
12	# with "fig9") are printed
13	# there and were confirmed by reading it.
14	# The article's XML lists no supplementary material, and the paper links no code and no data
15	# deposit, so there was no code to read. The papers it cites for methods (Chiew et al. 2012, Neuper et al. 2006,
16	# Blankertz et al. 2008, Ramoser et al. 2000, Maumet 2013) were not read. The dataset's data and
17	# files were not looked at.
18	#
19	# Data the paper used. Ten right-handed healthy volunteers new to neurofeedback (NF), mean age 28 (SD
20	# 5.7), two female. One session each of simultaneous 64-channel EEG (5 kHz, reference FCz, ground
[... 971 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3f1b5e28-8652-40da-894d-9987d68e15fa/tool-results/b53ggxy06.txt",
 "allow_large": true
}
```

```
1	The attempt on perronnet-2017 is finished. Of 35 claims, 9 are reproduced, 3 partially reproduced, 19 not reproduced and 4 blocked. The entry passes its checks, and two clean runs of the final code gave identical numbers. The handover is built, and I have not committed or verified anything.
2	
3	## 1. Outcomes
4	
5	"A" marks an outcome resting on an assumption about a detail the paper leaves open. "S" marks one that changes with the seed of the image registration.
6	
7	| Claim | Outcome | Main result |
8	|---|---|---|
9	| fig4-motor-execution | Not reproduced, A | No cluster survives voxel-level FWE |
10	| fig4-execution-imagery-similar | Not reproduced, A | Same |
11	| fig4-all-nf-premotor-sma | Not reproduced, A | Same |
12	| fig4-fmri-feedback-right-network | Not reproduced, A | Same |
13	| fig4-fmri-nf-insula-visual | Not reproduced, A | Same |
14	| fig4-bimodal-m1-mtg-ipl | Not reproduced, A | Same |
15	| fig4-bimodal-more-widespread | Not reproduced, A | 0 voxels in all three maps |
16	| fig5-fmri-laterality-nf1 | Reproduced | +0.314%, p = 0.006 |
17	| fig5-fmri-laterality-declines | Not reproduced | p = 0.42 |
18	| fig5-fmri-laterality-no-condition-difference | Reproduced | p at least 0.69 |
19	| fig5-eeg-nf-right-m1-negative | Partially reproduced, A | Right negative, left not near zero |
20	| fig9-fmri-laterality-nf1-above-mipre | Not reproduced, S | p = 0.14 (0.099 to 0.138 over seeds) |
[... 332 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if 'ds002336' in str({k:v for k,v in x.items() if not isinstance(v,(dict,list))}): print(json.dumps(x,indent=1)[:4000]); return
        for k,v in x.items():
            if 'ds002336' in k: print(k,json.dumps(v,indent=1)[:4000])
            else: w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
python tools/readme_row.py perronnet-2017; ls transcripts/perronnet-2017 summaries | head -60; git status --short
```

```
| [OPENNEURO:ds002336](https://openneuro.org/datasets/ds002336/versions/2.0.2) | [Perronnet et al. 2017](https://doi.org/10.3389/fnhum.2017.00193) | 9 | 3 | 19 | 4 | [`perronnet-2017`](entries/perronnet-2017) |
summaries:
README.md
abramson-2023-01.md
adams-2017-01.md
agarwal-2018-01.md
aimon-2019-01.md
aksenov-2026-01.md
alagapan-2016-01.md
alasfour-2024-01.md
alatorre-cruz-2022-01.md
ali-2023-01.md
allen-2026-01.md
alonso-2020-01.md
alvarez-estevez-2022-01.md
aminoff-2015-01.md
amjad-2025-01.md
amjad-2025-02.md
ammann-2025-01.md
anderson-2025-01.md
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/perronnet-2017/author-revise-1-report.md; echo; echo =====; cat transcripts/perronnet-2017/author-revise-2-report.md; echo; echo =====; cat summaries/README.md summaries/aksenov-2026-01.md summaries/adams-2017-01.md; echo =====; grep -rn -i -A25 'ds002336' targets/dandisets.json | cut -c1-600 | head -60; grep -rl ds002336 targets | head; python -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d),len(d));print(str(d)[:600])"
```

```
The round 1 revision of `perronnet-2017-01` is finished: no outcome changed, and the entry re-ran cleanly. `entry.py all` passed with 0 errors in 30 minutes. The new outputs match the ones the conclusions were written from.

**Outcomes**
- The verifier reached the same outcome as mine on all 35 claims: 9 reproduced, 3 partially reproduced, 19 not reproduced and 4 blocked.
- The round is recorded under `verifications` with the verifier's reasons and my replies.

**Corrected**
- **Cluster p-value (problem 7):** it now uses SPM's formula, which is slightly stricter. The voxel-level main results are unaffected. At cluster level some counts fall, for example the right cerebellum in the localizer from 589 to 467 voxels. Two of the fig4 claims also shift in how often the cluster-level reading holds across seeds.
- **Conclusions:**
  - The group map section and summary now say that all seven fig4 outcomes rest on reading the correction as voxel-level. At cluster level five would be reproduced and two partially.
  - The fig6 ANOVA and bimodal NF against MI_post are now called unstable or not clear failures. The conclusion for bimodal NF against EEG-NF says how it changes with the reading, and the summary groups it with the unstable ones.
  - The near misses name the missing xp102 image.

**Added**
- **Joint reading for fig6:** the wider motor area with 8 mm smoothing, under all five seeds. It reproduces bimodal NF against MI_post (p = 0.0046) but not the ANOVA (p = 0.14).
- **Circular selection (problem 6):** regions and EEG filters picked without the tested run, plus label shuffles for MI_pre and MI_post. All the "above zero" results hold.
- **EEG-NF right M1 claim (problem 5):** each reading is also shown with matched participants. Only the reading that excludes xp104 changes, to not reproduced.
- **Checks the verifier asked for:**
  - a table of every cluster with its size and p-value;
  - registration images with the regions drawn on them;
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/perronnet-2017-01.md <<'E'
# perronnet-2017, Perronnet et al. 2017

Nine claims reproduced on the dataset, three partially, 19 not reproduced and
four blocked for missing data. 19 outcomes rest on an assumption about a detail
the paper leaves open, and three are marked seed sensitive, as they change with
the seed of the image registration. Both verification rounds agreed with all 35
outcomes and nothing was proposed after the second, so there was no third
round. It pins version 2.0.2. The paper, Perronnet, Lecuyer, Mano, Bannier,
Lotte, Clerc and Barillot, "Unimodal Versus Bimodal EEG-fMRI Neurofeedback of a
Motor Imagery Task" (Frontiers in Human Neuroscience 11:193), records
simultaneous EEG and fMRI in ten volunteers who imagine moving the right hand
with EEG, fMRI or combined neurofeedback (NF), and reports that motor activity
is modulated in all three conditions, that motor fMRI activation is higher in
bimodal NF than in EEG-NF, and that activity is higher with NF than in imagery
without it. The claims were written from the version of record, with the
equations and Figures 4 to 9 read from the publisher's copies; the paper links
no code. The four questionnaire claims could not be tested, and the other 31
could, with the paper's proprietary SPM8 pipeline rewritten in Python and ANTs.
The seven group map claims of Figure 4 are not reproduced because no cluster
survives a voxel-level FWE correction in any map (t = 14.1 with nine
participants); at cluster level five would be reproduced and two partially, so
these outcomes say little about the paper's finding. fMRI and EEG activation
are above zero in all three NF conditions (p at most 0.0011 and 0.013), and
stay so with the region or filter picked on the other runs. fMRI laterality is
above zero in the first NF run (+0.314%, p = 0.0064) but its decline by the
third is not reproduced (p = 0.42), and neither laterality index differs
between conditions. EEG laterality in the second NF run gives p = 0.11 with FC1
- CP1 and FC2 - CP2, and would be reproduced with either of the two other
derivations. Bimodal NF is above EEG-NF with p = 0.089, partially reproduced,
and p = 0.032 in a wider motor area or 0.049 with smoothed images; the ANOVA
over conditions (p = 0.11) and bimodal NF against imagery after NF (p = 0.20)
also depend on these choices and are not clear failures. fMRI-NF and bimodal NF
are not above imagery before NF in fMRI (p = 0.52 and 0.27), which depends on
one participant: without xp102 the claim would be partially reproduced under
four seeds and reproduced under one. None of the five EEG claims that NF
exceeds imagery without it reproduces, and four of them would be partially
reproduced with the CSP filters computed on 8 to 30 Hz in place of 8 to 12 Hz.
Round 1 found that the conclusions had to state the FWE assumption, that the
Figure 6 results are unstable, that regions and filters were picked on the
tested data and that the cluster p-value was not SPM's; in reply the formula
was corrected and a joint reading of the wider area with smoothing, tests with
regions and filters from the other runs and more label shuffles were added.
Round 2 found the summary too strong on the missing added value of NF in fMRI,
which is now limited to the main analysis, and asked about the region of xp102,
picked without the missing run; the tests added in reply exposed the dependence
on this participant, which the verifier had not expected. The author asked a
reader no questions. The author's first two full runs gave different fMRI
numbers because ANTs silently ignored the seed it was passed; this was fixed,
and two clean runs of the final code gave identical numbers. The notebook took
28 minutes at first, and the final run of the entry 22 minutes.

The BOLD image of the EEG-NF run of sub-xp102 is absent from all six published
snapshots, though the run's EEG, motion parameters and NF scores are there, so
every fMRI comparison with EEG-NF or the first NF run loses a participant the
paper has, and near misses cannot be told apart from that loss (major). The
events tables give 2 s as the onset of the first rest block in every run, while
the scanner triggers and block markers in the raw EEG put it 0.04 to 0.9 s
after the first volume in the localizer and EEG-NF runs and 2.6 to 3.3 s after
it in the others; the markers were used (major). The README says to discard the
first two volumes, which are 4 s and not 2 s, while the stored BOLD scores fit
the images best from volume 0 in 23 of the 28 runs matched to their own image.
The questionnaire answers are not in the dataset, which blocks four claims
(major). The MI_post BOLD image of sub-xp106 has 55 volumes where the others
have 106, and its stored motion file has 106 rows and so belongs to another
image (major). The other findings on the data are minor. The motion file of the
MI_pre run of sub-xp101, who has no such run, is identical to that of the
localizer. The stored NF scores are not the indices the paper describes: the
BOLD scores use regions found separately in each run, whose left region moves
by more than 10 mm between runs in 6 of 10 participants, and the filter stored
with the EEG scores is a Laplacian around C3 in all 30 NF runs, where the
README gives C1 and the paper a bipolar derivation around C1. The dataset does
not say which participant was excluded for motion or in which order the NF runs
were made, though the order follows from the acquisition times, and no marker
flags the EEG segments removed for motion. In the paper, the fMRI laterality
test of the first NF run is t(8) = 4.4832, p = 0.0020 in the Results and t(8) =
4.1067, p = 0.0026 in the legend of Figure 5, the ANOVA is given as F(2, 8)
with a p-value that belongs to F(2, 16), the EEG laterality p = 0.0441 does not
fit its t, whose two-sided p is 0.048, the legend of Figure 4 prints p > 0.05
for the threshold, and the Discussion says that no change of the NF features
between runs was significant where the Results give p = 0.0103. The questions
put to the paper's authors are, for the group maps, the level of the FWE
correction, the group model and the atlas; for the fMRI measures, which
participant was excluded, the motor search area, the smoothing, how the region
was mirrored, the block onsets and the scope of the z-scores; and for the EEG
measures, the electrodes of the bipolar derivation, the rule for removing
segments and the band of the CSP filters.

The author's points on the protocol: it does not say how to seed a step shared
by many claims, and the registration was seeded from `fig4-motor-execution` and
repeated under the four extra seeds; a CRC32 seed can exceed the range the
author assumed ANTs accepts, so it was reduced to 31 bits; the "more
widespread" criterion does not cover three counts of zero, and was applied
literally as not reproduced; the claims file makes the first listed reading the
main one while the protocol asks for the best supported, and the first was
used; block onsets are a choice the criteria do not name, treated as an
assumption where it changes an outcome; outside data are limited to what the
claims file names, which names no atlas, so the atlases and template used were
listed under `inputs`, pinned by package version; and the data are read into
memory, but ANTs writes its own temporary files, so the helper deletes the
transform files after use.
E
cat > summaries/perronnet-2017-01.md <<'E'
The paper's main findings hold up only in part in this data. Motor imagery raised motor fMRI and EEG activity above zero under EEG, fMRI and bimodal neurofeedback, but the fMRI advantage of bimodal over EEG neurofeedback was only a tendency (p = 0.089), with one participant's scan missing from the dataset. Higher activity with neurofeedback than in imagery without it did not reproduce: the fMRI comparison with imagery beforehand hinges on one participant, and the paper does not state the band of its EEG filters. The group activation maps came out empty under voxel-level correction, a level the paper leaves unclear, while cluster-level correction recovers most of the named regions. Participants' questionnaire reports could not be tested, as the answers are not deposited.
E
wc -w summaries/perronnet-2017-01.md docs/pilot-notes/perronnet-2017-01.md; awk 'length>80' docs/pilot-notes/perronnet-2017-01.md; grep -n -i -E 'rather|—|\*\*' summaries/perronnet-2017-01.md docs/pilot-notes/perronnet-2017-01.md; git status --short docs summaries
```

```
124 summaries/perronnet-2017-01.md
1324 docs/pilot-notes/perronnet-2017-01.md
1448 total
?? docs/pilot-notes/perronnet-2017-01.md
?? summaries/perronnet-2017-01.md
```

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/perronnet-2017-01.md'; s=open(p).read()
for a,b in [("simultaneous EEG and fMRI in ten volunteers who imagine moving the right hand\nwith EEG, fMRI or combined neurofeedback (NF), and reports","simultaneous EEG and fMRI in ten volunteers during motor imagery with EEG, fMRI\nor combined neurofeedback (NF), and reports"),
("and so belongs to another\nimage (major)","and so does not belong to\nthis image (major)"),
("and asked about the region of xp102,\npicked","and pointed to the region of xp102,\npicked")]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
p='summaries/perronnet-2017-01.md'; s=open(p).read()
for a,b in [("came out empty under voxel-level correction, a level the paper leaves unclear, while cluster-level correction recovers most of the named regions","were empty under voxel-level correction, but the paper leaves the level unclear and cluster-level correction recovers most named regions"),
("Participants' questionnaire reports could not be tested, as the answers are not deposited","The questionnaire results could not be tested, as the answers are not deposited"),
("Higher activity with neurofeedback than in imagery without it did not reproduce","Higher activity than in imagery without feedback did not reproduce"),
("with one participant's scan missing from the dataset","with one participant's scan missing")]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
E
wc -w summaries/perronnet-2017-01.md; awk 'length>80' docs/pilot-notes/perronnet-2017-01.md; cat docs/pilot-notes/perronnet-2017-01.md summaries/perronnet-2017-01.md; git status --short docs summaries
```

```
117 summaries/perronnet-2017-01.md
this image (major). The other findings on the data are minor. The motion file of the
# perronnet-2017, Perronnet et al. 2017

Nine claims reproduced on the dataset, three partially, 19 not reproduced and
four blocked for missing data. 19 outcomes rest on an assumption about a detail
the paper leaves open, and three are marked seed sensitive, as they change with
the seed of the image registration. Both verification rounds agreed with all 35
outcomes and nothing was proposed after the second, so there was no third
round. It pins version 2.0.2. The paper, Perronnet, Lecuyer, Mano, Bannier,
Lotte, Clerc and Barillot, "Unimodal Versus Bimodal EEG-fMRI Neurofeedback of a
Motor Imagery Task" (Frontiers in Human Neuroscience 11:193), records
simultaneous EEG and fMRI in ten volunteers during motor imagery with EEG, fMRI
or combined neurofeedback (NF), and reports that motor activity
is modulated in all three conditions, that motor fMRI activation is higher in
bimodal NF than in EEG-NF, and that activity is higher with NF than in imagery
without it. The claims were written from the version of record, with the
equations and Figures 4 to 9 read from the publisher's copies; the paper links
no code. The four questionnaire claims could not be tested, and the other 31
could, with the paper's proprietary SPM8 pipeline rewritten in Python and ANTs.
[... 85 more lines not kept]
```

**Agent**

The content is settled; the last step is to re-wrap the lines my edits left uneven.

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/perronnet-2017-01.md'
ps=open(p).read().strip().split('\n\n')
out=[ps[0]]+[textwrap.fill(' '.join(x.split()),79,break_long_words=False,break_on_hyphens=False) for x in ps[1:]]
open(p,'w').write('\n\n'.join(out)+'\n')
E
awk 'length>80' docs/pilot-notes/perronnet-2017-01.md; grep -nE '^[-+#*] |^[0-9]+\. ' docs/pilot-notes/perronnet-2017-01.md; wc docs/pilot-notes/perronnet-2017-01.md; git status --short docs summaries attempts claims entries
```

```
1:# perronnet-2017, Perronnet et al. 2017
 100 1323 7340 docs/pilot-notes/perronnet-2017-01.md
?? docs/pilot-notes/perronnet-2017-01.md
?? summaries/perronnet-2017-01.md
```

**Agent**

I wrote both files, `docs/pilot-notes/perronnet-2017-01.md` and `summaries/perronnet-2017-01.md`, and changed nothing else. `targets/dandisets.json` has no entry for ds002336, so there was no `catalystneuro` value to read and the notes say nothing about a conversion.

# perronnet-2017, Perronnet et al. 2017

Nine claims reproduced on the dataset, three partially, 19 not reproduced and four blocked for missing data. 19 outcomes rest on an assumption about a detail the paper leaves open, and three are marked seed sensitive, as they change with the seed of the image registration. Both verification rounds agreed with all 35 outcomes and nothing was proposed after the second, so there was no third round. It pins version 2.0.2. The paper, Perronnet, Lecuyer, Mano, Bannier, Lotte, Clerc and Barillot, "Unimodal Versus Bimodal EEG-fMRI Neurofeedback of a Motor Imagery Task" (Frontiers in Human Neuroscience 11:193), records simultaneous EEG and fMRI in ten volunteers during motor imagery with EEG, fMRI or combined neurofeedback (NF), and reports that motor activity is modulated in all three conditions, that motor fMRI activation is higher in bimodal NF than in EEG-NF, and that activity is higher with NF than in imagery without it. The claims were written from the version of record, with the equations and Figures 4 to 9 read from the publisher's copies; the paper links no code. The four questionnaire claims could not be tested, and the other 31 could, with the paper's proprietary SPM8 pipeline rewritten in Python and ANTs. The seven group map claims of Figure 4 are not reproduced because no cluster survives a voxel-level FWE correction in any map (t = 14.1 with nine participants); at cluster level five would be reproduced and two partially, so these outcomes say little about the paper's finding. fMRI and EEG activation are above zero in all three NF conditions (p at most 0.0011 and 0.013), and stay so with the region or filter picked on the other runs. fMRI laterality is above zero in the first NF run (+0.314%, p = 0.0064) but its decline by the third is not reproduced (p = 0.42), and neither laterality index differs between conditions. EEG laterality in the second NF run gives p = 0.11 with FC1 - CP1 and FC2 - CP2, and would be reproduced with either of the two other derivations. Bimodal NF is above EEG-NF with p = 0.089, partially reproduced, and p = 0.032 in a wider motor area or 0.049 with smoothed images; the ANOVA over conditions (p = 0.11) and bimodal NF against imagery after NF (p = 0.20) also depend on these choices and are not clear failures. fMRI-NF and bimodal NF are not above imagery before NF in fMRI (p = 0.52 and 0.27), which depends on one participant: without xp102 the claim would be partially reproduced under four seeds and reproduced under one. None of the five EEG claims that NF exceeds imagery without it reproduces, and four of them would be partially reproduced with the CSP filters computed on 8 to 30 Hz in place of 8 to 12 Hz. Round 1 found that the conclusions had to state the FWE assumption, that the Figure 6 results are unstable, that regions and filters were picked on the tested data and that the cluster p-value was not SPM's; in reply the formula was corrected and a joint reading of the wider area with smoothing, tests with regions and filters from the other runs and more label shuffles were added. Round 2 found the summary too strong on the missing added value of NF in fMRI, which is now limited to the main analysis, and pointed to the region of xp102, picked without the missing run; the tests added in reply exposed the dependence on this participant, which the verifier had not expected. The author asked a reader no questions. The author's first two full runs gave different fMRI numbers because ANTs silently ignored the seed it was passed; this was fixed, and two clean runs of the final code gave identical numbers. The notebook took 28 minutes at first, and the final run of the entry 22 minutes.

The BOLD image of the EEG-NF run of sub-xp102 is absent from all six published snapshots, though the run's EEG, motion parameters and NF scores are there, so every fMRI comparison with EEG-NF or the first NF run loses a participant the paper has, and near misses cannot be told apart from that loss (major). The events tables give 2 s as the onset of the first rest block in every run, while the scanner triggers and block markers in the raw EEG put it 0.04 to 0.9 s after the first volume in the localizer and EEG-NF runs and 2.6 to 3.3 s after it in the others; the markers were used (major). The README says to discard the first two volumes, which are 4 s and not 2 s, while the stored BOLD scores fit the images best from volume 0 in 23 of the 28 runs matched to their own image. The questionnaire answers are not in the dataset, which blocks four claims (major). The MI_post BOLD image of sub-xp106 has 55 volumes where the others have 106, and its stored motion file has 106 rows and so does not belong to this image (major). The other findings on the data are minor. The motion file of the MI_pre run of sub-xp101, who has no such run, is identical to that of the localizer. The stored NF scores are not the indices the paper describes: the BOLD scores use regions found separately in each run, whose left region moves by more than 10 mm between runs in 6 of 10 participants, and the filter stored with the EEG scores is a Laplacian around C3 in all 30 NF runs, where the README gives C1 and the paper a bipolar derivation around C1. The dataset does not say which participant was excluded for motion or in which order the NF runs were made, though the order follows from the acquisition times, and no marker flags the EEG segments removed for motion. In the paper, the fMRI laterality test of the first NF run is t(8) = 4.4832, p = 0.0020 in the Results and t(8) = 4.1067, p = 0.0026 in the legend of Figure 5, the ANOVA is given as F(2, 8) with a p-value that belongs to F(2, 16), the EEG laterality p = 0.0441 does not fit its t, whose two-sided p is 0.048, the legend of Figure 4 prints p > 0.05 for the threshold, and the Discussion says that no change of the NF features between runs was significant where the Results give p = 0.0103. The questions put to the paper's authors are, for the group maps, the level of the FWE correction, the group model and the atlas; for the fMRI measures, which participant was excluded, the motor search area, the smoothing, how the region was mirrored, the block onsets and the scope of the z-scores; and for the EEG measures, the electrodes of the bipolar derivation, the rule for removing segments and the band of the CSP filters.

The author's points on the protocol: it does not say how to seed a step shared by many claims, and the registration was seeded from `fig4-motor-execution` and repeated under the four extra seeds; a CRC32 seed can exceed the range the author assumed ANTs accepts, so it was reduced to 31 bits; the "more widespread" criterion does not cover three counts of zero, and was applied literally as not reproduced; the claims file makes the first listed reading the main one while the protocol asks for the best supported, and the first was used; block onsets are a choice the criteria do not name, treated as an assumption where it changes an outcome; outside data are limited to what the claims file names, which names no atlas, so the atlases and template used were listed under `inputs`, pinned by package version; and the data are read into memory, but ANTs writes its own temporary files, so the helper deletes the transform files after use.

---

The paper's main findings hold up only in part in this data. Motor imagery raised motor fMRI and EEG activity above zero under EEG, fMRI and bimodal neurofeedback, but the fMRI advantage of bimodal over EEG neurofeedback was only a tendency (p = 0.089), with one participant's scan missing. Higher activity than in imagery without feedback did not reproduce: the fMRI comparison with imagery beforehand hinges on one participant, and the paper does not state the band of its EEG filters. The group activation maps were empty under voxel-level correction, but the paper leaves the level unclear and cluster-level correction recovers most named regions. The questionnaire results could not be tested, as the answers are not deposited.

## End of run

14 turns, 1 minutes, $1.56 at API prices, result: success.
