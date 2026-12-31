# aminoff-2015 · recorder · run 52874975868

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py aminoff-2015; ls transcripts/aminoff-2015 summaries | head -60; grep -n -B3 -A25 'ds000149' targets/dandisets.json | head -80
```

**Agent calls Bash**

```bash
cat attempts/aminoff-2015-01.yaml
```

**Agent calls Bash**

```bash
cat claims/aminoff-2015.yaml
```

```
<persisted-output>
Output too large (37.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e11da7f7-075f-4313-bfeb-0578841be5c1/tool-results/bhi3qc2sc.txt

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
Output too large (51.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e11da7f7-075f-4313-bfeb-0578841be5c1/tool-results/bb7aj3p90.txt

Preview (first 2KB):
# Claims for Aminoff & Tarr (2015), "Associative Processing Is Inherent in Scene Perception",
# PLOS ONE, doi:10.1371/journal.pone.0128840, on OpenNeuro dataset ds000149.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC4467091, JATS XML flattened to
# text), with the main text, figure legends and Methods, and S1 Supporting Methods (PDF: excluded
# participants, data selection, Tables S2 and S3, Figure S2). Not supplied: the images of Figures 1
# to 3, S1 Fig (right hemisphere gradient, JPG), S1 Table (list of overlapping clusters, JPG) and the
# reference list. The findings they show are stated in the Results, from which the claims are
# written; no value was read from those figures.
# Code: the paper links no analysis code. It names SPM8, MarsBaR, CARET, a robust weighted least
# squares (rWLS) method and Psychophysics Toolbox, which are general tools. So no open detail is
# settled by code.
# Seen of the dataset: no data and no listing of its files. The registry's record of the match
# between paper and dataset (papers/match/openneuro-ds000149.yaml) was read. It says that the file
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (79.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e11da7f7-075f-4313-bfeb-0578841be5c1/tool-results/b9ab1r9c2.txt

Preview (first 2KB):
schema_version: 3
id: aminoff-2015-01
datasets:
- archive: openneuro
  id: ds000149
  version: 1.0.0
  doi: 10.18112/openneuro.ds000149.v1.0.0
  relation: primary
paper: doi:10.1371/journal.pone.0128840
date: '2026-12-30'
entry: aminoff-2015
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/aminoff-2015/*report.md
```

```
<persisted-output>
Output too large (37.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e11da7f7-075f-4313-bfeb-0578841be5c1/tool-results/buuevlji6.txt

Preview (first 2KB):
The aminoff-2015 attempt is finished and handed over, with nothing committed or pushed. Of the 30 claims, 10 are reproduced, 6 partially reproduced, 6 not reproduced and 8 blocked. The final clean run passed with 0 check errors, and I did not verify my own work.

The main result holds: learned associations raise activity in the scene regions, and their patterns resemble those of scenes. Three things don't hold:
- Identity associations (ID) also raise activity, which the paper says they don't.
- The corrected whole-brain map of SPID (spatial plus identity) against NA (no association) is empty.
- Average activity in left PPA shows no gradient.

## 1. Outcomes

"Assumed" means the outcome rests on a rule the paper leaves open.

| Claim | Outcome | Key numbers |
|---|---|---|
| `fig2b-association-main-effect` | reproduced, assumed | p = .030 or lower in all six regions |
| `fig2b-sp-above-na` | partially, assumed | 5 of 6 regions; left PPA p = .080 |
| `fig2b-spid-above-na` | reproduced, assumed | left RSC not significant, as in the paper |
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e11da7f7-075f-4313-bfeb-0578841be5c1/tool-results/bhi3qc2sc.txt",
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
[... 556 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e11da7f7-075f-4313-bfeb-0578841be5c1/tool-results/b9ab1r9c2.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: aminoff-2015-01
3	datasets:
4	- archive: openneuro
5	  id: ds000149
6	  version: 1.0.0
7	  doi: 10.18112/openneuro.ds000149.v1.0.0
8	  relation: primary
9	paper: doi:10.1371/journal.pone.0128840
10	date: '2026-12-30'
11	entry: aminoff-2015
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1174 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e11da7f7-075f-4313-bfeb-0578841be5c1/tool-results/bb7aj3p90.txt",
 "allow_large": true
}
```

```
1	# Claims for Aminoff & Tarr (2015), "Associative Processing Is Inherent in Scene Perception",
2	# PLOS ONE, doi:10.1371/journal.pone.0128840, on OpenNeuro dataset ds000149.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record as served by PubMed Central (PMC4467091, JATS XML flattened to
7	# text), with the main text, figure legends and Methods, and S1 Supporting Methods (PDF: excluded
8	# participants, data selection, Tables S2 and S3, Figure S2). Not supplied: the images of Figures 1
9	# to 3, S1 Fig (right hemisphere gradient, JPG), S1 Table (list of overlapping clusters, JPG) and the
10	# reference list. The findings they show are stated in the Results, from which the claims are
11	# written; no value was read from those figures.
12	# Code: the paper links no analysis code. It names SPM8, MarsBaR, CARET, a robust weighted least
13	# squares (rWLS) method and Psychophysics Toolbox, which are general tools. So no open detail is
14	# settled by code.
15	# Seen of the dataset: no data and no listing of its files. The registry's record of the match
16	# between paper and dataset (papers/match/openneuro-ds000149.yaml) was read. It says that the file
17	# list shows fifteen subjects with two experimental runs and one localizer run each, and that runs 3
18	# to 6 and the learning tests are not evident. No criterion was changed for that.
19	#
20	# Data the paper used (Methods; S1 Supporting Methods).
[... 848 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e11da7f7-075f-4313-bfeb-0578841be5c1/tool-results/buuevlji6.txt",
 "allow_large": true
}
```

```
1	The aminoff-2015 attempt is finished and handed over, with nothing committed or pushed. Of the 30 claims, 10 are reproduced, 6 partially reproduced, 6 not reproduced and 8 blocked. The final clean run passed with 0 check errors, and I did not verify my own work.
2	
3	The main result holds: learned associations raise activity in the scene regions, and their patterns resemble those of scenes. Three things don't hold:
4	- Identity associations (ID) also raise activity, which the paper says they don't.
5	- The corrected whole-brain map of SPID (spatial plus identity) against NA (no association) is empty.
6	- Average activity in left PPA shows no gradient.
7	
8	## 1. Outcomes
9	
10	"Assumed" means the outcome rests on a rule the paper leaves open.
11	
12	| Claim | Outcome | Key numbers |
13	|---|---|---|
14	| `fig2b-association-main-effect` | reproduced, assumed | p = .030 or lower in all six regions |
15	| `fig2b-sp-above-na` | partially, assumed | 5 of 6 regions; left PPA p = .080 |
16	| `fig2b-spid-above-na` | reproduced, assumed | left RSC not significant, as in the paper |
17	| `fig2b-id-not-above-na` | **not reproduced** | right PPA p = .007, right OPA p = .021 |
18	| `fig2b-no-roi-prefers-na` | reproduced | 0 of 18 differences negative |
19	| `pattern-association-scene-correlation` | reproduced, assumed | all six means within tolerance; right PPA weak (p = .043) |
20	| `pattern-scenes-over-objects` | partially | right PPA fails (p = .39) |
[... 348 more lines not kept]
```

**Agent calls Bash**

```bash
ls transcripts/aminoff-2015; grep -n -i -B12 -A12 '000149' targets/dandisets.json | head -80; ls targets; grep -rl ds000149 targets; cat summaries/README.md summaries/aksenov-2026-01.md summaries/adams-2017-01.md; grep -rl -i 'openneuro' docs/pilot-notes | head -5; python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), str(d)[:600])
E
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
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/aminoff-2015-01.md <<'E'
# aminoff-2015, Aminoff et al. 2015

Nine claims reproduced on the dataset, five partially and eight not
reproduced, and eight blocked for missing data. Sixteen outcomes rest on an
assumption, mostly the rules for drawing the scene-selective regions and the
sections of the parahippocampal place area (PPA), which the paper leaves open,
and four are marked seed sensitive, as they change with the registration seed.
The first verification round agreed with 29 of the 30 outcomes and gave
`fig3a-gradient-within-halves` as partially reproduced where the record had
reproduced; the author kept it, as the protocol takes the claim's own seed. In
reply to the same round the author replaced the rule for the PPA sections,
which changed `fig3a-lh-pattern-gradient` from partially reproduced and
`gradient-individual-participants` from reproduced, both to not reproduced. The
second round agreed with all 30, that one on the condition that the protocol
does take the claim's own seed and flags disagreement, which it does, and
nothing was proposed after it, so there was no third round. It pins version
1.0.0. The paper, Aminoff and Tarr, "Associative Processing Is Inherent in
Scene Perception" (PLOS ONE, doi:10.1371/journal.pone.0128840), trains 15
participants on triples of shapes with repeated positions (SP), identities
(ID), both (SPID) or neither (NA), scans them with fMRI, and reports that the
associations activate the PPA, the retrosplenial complex (RSC) and the
occipital place area (OPA), that their patterns resemble those of scenes, and
that the left PPA runs from identity associations in front to spatial ones at
the back. The claims were written from the version of record and the supporting
methods, without the figure images; the paper links no analysis code. The 22
claims on activity, patterns, missed trials and movement in runs 1 and 2 could
be tested, two of them only in part; the six that need the learning scores and
the two on adaptation over runs 3 to 6 could not. Activity differs across the
four conditions in all six regions, though in left PPA (p = .030) this leans on
sub-01 (p = .086 without this participant). SPID is above NA in every region
but left RSC, as in the paper, and SP in five of six, with left PPA at p =
.080. ID is also above NA, in right PPA (p = .007) and right OPA (p = .021),
where the paper finds no significant difference. The association patterns
correlate with the scene patterns with all six means within tolerance, right
PPA being the weak point (p = .043), and resemble scenes more than objects in
three of the four regions required. The whole-brain map of SPID against NA is
empty at 4 mm smoothing, FDR q < .05 and clusters of 10 voxels, so the three
claims on its regions fail and `scenes-more-extensive` (7747 voxels against 0)
is met only because of that; with 6 mm smoothing 1252 voxels pass and all five
scene regions overlap. In left PPA average activity shows no gradient
(interaction p = .58, linear p = .13), and in the patterns SP minus ID rises
from -0.13 in front to +0.13 at the back without either test being significant
(both p = .24). By itself the ID pattern resembles scenes least in front, the
opposite of the claim. The two absences in right PPA reproduce but say little,
as the same tests find nothing on the left. Round 1 found that the first rule
for the sections used the whole anatomical label where no localizer voxels were
found, in 9 of the 15 most anterior sections on the left; a section now needs
10 voxels at p < .05 or is left out, a rule fixed after the results of the
earlier one were known. Round 2 found that the text did not say that the ID
pattern runs against the claim, and that a variant without voxels near the
occipital pole had been reported only where it helps; both were corrected. The
author asked a reader no questions. The notebook took about 13 minutes at
first, 16 after round 1 and 21 after round 2. The first clean run did not match
the draft, because `antspyx` silently ignored the seed argument; this was fixed
and everything recomputed.

The dataset holds runs 1 and 2 of the six experimental runs and no result of
the tests of learning, so eight of the 30 claims cannot be tested and two only
in part (major). The image file of sub-01's experimental run 1 is cut off, with
132 of the 224 volumes its header states, and its size and MD5 match the
archive's own, so it was deposited that way (major). The other findings on the
data are minor. The localizer events of sub-06 are out of order in time and
their durations were computed from the wrong order, four of them negative, one
-259 s; the onsets are intact and sorting by them restores the 12 blocks. This
was rated major and lowered to minor in round 2. The events columns are not
described, with no events.json and no README, the condition codes are not
explained, and the green fixation cross marks the change to detect
(participants answered in 1057 of 1080 cases) where the paper says the cross
turned from green to red. The two experimental runs of sub-01 have 36 slices, 5
of them empty, where the other runs checked have the 31 the paper states. In
the paper, the Methods give 10 s of fixation between blocks where the events
have 8 s, the only value that fits 18 blocks of 16 s in 224 volumes, and the
Results call the localizer contrast scenes versus objects/scrambled, though the
localizer had no scrambled images. The questions put to the paper's authors are
which threshold was used for a participant without a region at FWE p < .01, how
the regions were bordered and whether lingual voxels near the occipital pole
counted in the PPA; how the PPA sections were thresholded and labelled, how far
the lingual one reached and in which voxel size they were counted, as here they
hold 26.8 and 30.5 voxels on average against 127 and 141; whether the FDR was
voxel-wise or topological and over which search volume; and by what measure the
gradient was highly reliable in individual participants.

The author's points on the protocol: seeds are set per claim, but one
registration serves every claim, so one seed was made from the paper key and
"preprocessing"; the outcome follows the claim's own seed even when others
disagree, which was followed with `seed_sensitive` set; nothing asks for proof
that a seed takes effect, and requiring two runs to match is suggested; no rule
covers a criterion's threshold that leaves no participants, and a looser one
was used and marked as assumed; partial or blocked is unclear when only some
runs exist, and the criteria, which allow partial, were followed; `measured`
has no form for missing expected values, so it was left out for
`tables3-movement-runs`; `measured` takes the first matching reading listed,
though for `tables2-missed-trials-runs-1-2` the second is closer to the paper;
an atlas is outside input but the claims file names none, and it was recorded
under `inputs`; there is no clear severity for a colour code opposite to the
paper's, and minor was chosen; and the advice to stream large files does not
fit gzipped images, which were read whole into memory.
E
cat > summaries/aminoff-2015-01.md <<'E'
The paper's central finding largely holds up in this data: learned associations between shapes raise activity in scene-selective brain regions, and their activity patterns resemble those for scenes. Identity associations also raised activity in some regions, where the paper found no significant effect, but this depends on region borders the paper does not specify. The whole-brain overlap between associations and scenes did not reproduce, as the association map was empty at the paper's smoothing and threshold. The gradient in the left parahippocampal place area, from identity associations in front to spatial ones behind, was not significant; the paper does not say how it thresholded the sections. Links between learning and brain activity could not be tested, because the dataset has no learning scores.
E
wc -w summaries/aminoff-2015-01.md; grep -nE '—|rather|\*\*' docs/pilot-notes/aminoff-2015-01.md summaries/aminoff-2015-01.md; grep -c 'assumed: true' attempts/aminoff-2015-01.yaml; grep -c 'seed_sensitive: true' attempts/aminoff-2015-01.yaml; git status --short
```

```
123 summaries/aminoff-2015-01.md
16
4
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
?? docs/pilot-notes/aminoff-2015-01.md
?? scripts
?? summaries/aminoff-2015-01.md
```

**Agent calls Bash**

```bash
cat > summaries/aminoff-2015-01.md <<'E'
The paper's central finding largely holds up in this data: learned associations between shapes raise activity in scene-selective brain regions, and their activity patterns resemble those for scenes. Identity associations also raised activity in some regions, where the paper found no significant effect, but this depends on region borders the paper does not specify. The whole-brain overlap with scenes did not reproduce, as the association map was empty at the paper's smoothing and threshold. The left parahippocampal place area showed no significant gradient from identity to spatial associations; the paper does not say how it thresholded the sections. Links between learning and brain activity could not be tested, because the dataset has no learning scores.
E
python3 - <<'E'
p='docs/pilot-notes/aminoff-2015-01.md'
s=open(p).read()
for a,b in [("the retrosplenial complex (RSC)","the retrosplenial cortex (RSC)"),
("Scene Perception\" (PLOS ONE, doi:10.1371/journal.pone.0128840), trains 15\nparticipants on triples","Scene Perception\" (PLOS ONE, doi:10.1371/journal.pone.0128840), trains\nparticipants (15 analysed) on triples")]:
    assert a in s; s=s.replace(a,b)
open(p,'w').write(s)
E
wc -w summaries/aminoff-2015-01.md; awk 'length>80' docs/pilot-notes/aminoff-2015-01.md; cat docs/pilot-notes/aminoff-2015-01.md; git status --short docs summaries attempts entries claims
```

```
115 summaries/aminoff-2015-01.md
participants (15 analysed) on triples of shapes with repeated positions (SP), identities
# aminoff-2015, Aminoff et al. 2015

Nine claims reproduced on the dataset, five partially and eight not
reproduced, and eight blocked for missing data. Sixteen outcomes rest on an
assumption, mostly the rules for drawing the scene-selective regions and the
sections of the parahippocampal place area (PPA), which the paper leaves open,
and four are marked seed sensitive, as they change with the registration seed.
The first verification round agreed with 29 of the 30 outcomes and gave
`fig3a-gradient-within-halves` as partially reproduced where the record had
reproduced; the author kept it, as the protocol takes the claim's own seed. In
reply to the same round the author replaced the rule for the PPA sections,
which changed `fig3a-lh-pattern-gradient` from partially reproduced and
`gradient-individual-participants` from reproduced, both to not reproduced. The
second round agreed with all 30, that one on the condition that the protocol
does take the claim's own seed and flags disagreement, which it does, and
nothing was proposed after it, so there was no third round. It pins version
1.0.0. The paper, Aminoff and Tarr, "Associative Processing Is Inherent in
Scene Perception" (PLOS ONE, doi:10.1371/journal.pone.0128840), trains
[... 81 more lines not kept]
```

**Agent**

The notes and the summary are written. One line in the notes is too long, so I'm rewrapping that paragraph before I finish.

**Agent calls Bash**

```bash
python3 - <<'E'
import textwrap
p='docs/pilot-notes/aminoff-2015-01.md'
b=open(p).read().strip().split('\n\n')
o=[b[0]]+[textwrap.fill(' '.join(x.split()),79,break_long_words=False,break_on_hyphens=False) for x in b[1:]]
open(p,'w').write('\n\n'.join(o)+'\n')
E
awk 'length>79' docs/pilot-notes/aminoff-2015-01.md; head -30 docs/pilot-notes/aminoff-2015-01.md; git status --short docs summaries attempts entries claims
```

```
# aminoff-2015, Aminoff et al. 2015

Nine claims reproduced on the dataset, five partially and eight not reproduced,
and eight blocked for missing data. Sixteen outcomes rest on an assumption,
mostly the rules for drawing the scene-selective regions and the sections of
the parahippocampal place area (PPA), which the paper leaves open, and four are
marked seed sensitive, as they change with the registration seed. The first
verification round agreed with 29 of the 30 outcomes and gave
`fig3a-gradient-within-halves` as partially reproduced where the record had
reproduced; the author kept it, as the protocol takes the claim's own seed. In
reply to the same round the author replaced the rule for the PPA sections,
which changed `fig3a-lh-pattern-gradient` from partially reproduced and
`gradient-individual-participants` from reproduced, both to not reproduced. The
second round agreed with all 30, that one on the condition that the protocol
does take the claim's own seed and flags disagreement, which it does, and
nothing was proposed after it, so there was no third round. It pins version
1.0.0. The paper, Aminoff and Tarr, "Associative Processing Is Inherent in
Scene Perception" (PLOS ONE, doi:10.1371/journal.pone.0128840), trains
participants (15 analysed) on triples of shapes with repeated positions (SP),
identities (ID), both (SPID) or neither (NA), scans them with fMRI, and reports
[... 12 more lines not kept]
```

**Agent**

# aminoff-2015, Aminoff et al. 2015

Nine claims reproduced on the dataset, five partially and eight not reproduced, and eight blocked for missing data. Sixteen outcomes rest on an assumption, mostly the rules for drawing the scene-selective regions and the sections of the parahippocampal place area (PPA), which the paper leaves open, and four are marked seed sensitive, as they change with the registration seed. The first verification round agreed with 29 of the 30 outcomes and gave `fig3a-gradient-within-halves` as partially reproduced where the record had reproduced; the author kept it, as the protocol takes the claim's own seed. In reply to the same round the author replaced the rule for the PPA sections, which changed `fig3a-lh-pattern-gradient` from partially reproduced and `gradient-individual-participants` from reproduced, both to not reproduced. The second round agreed with all 30, that one on the condition that the protocol does take the claim's own seed and flags disagreement, which it does, and nothing was proposed after it, so there was no third round. It pins version 1.0.0. The paper, Aminoff and Tarr, "Associative Processing Is Inherent in Scene Perception" (PLOS ONE, doi:10.1371/journal.pone.0128840), trains participants (15 analysed) on triples of shapes with repeated positions (SP), identities (ID), both (SPID) or neither (NA), scans them with fMRI, and reports that the associations activate the PPA, the retrosplenial cortex (RSC) and the occipital place area (OPA), that their patterns resemble those of scenes, and that the left PPA runs from identity associations in front to spatial ones at the back. The claims were written from the version of record and the supporting methods, without the figure images; the paper links no analysis code. The 22 claims on activity, patterns, missed trials and movement in runs 1 and 2 could be tested, two of them only in part; the six that need the learning scores and the two on adaptation over runs 3 to 6 could not. Activity differs across the four conditions in all six regions, though in left PPA (p = .030) this leans on sub-01 (p = .086 without this participant). SPID is above NA in every region but left RSC, as in the paper, and SP in five of six, with left PPA at p = .080. ID is also above NA, in right PPA (p = .007) and right OPA (p = .021), where the paper finds no significant difference. The association patterns correlate with the scene patterns with all six means within tolerance, right PPA being the weak point (p = .043), and resemble scenes more than objects in three of the four regions required. The whole-brain map of SPID against NA is empty at 4 mm smoothing, FDR q < .05 and clusters of 10 voxels, so the three claims on its regions fail and `scenes-more-extensive` (7747 voxels against 0) is met only because of that; with 6 mm smoothing 1252 voxels pass and all five scene regions overlap. In left PPA average activity shows no gradient (interaction p = .58, linear p = .13), and in the patterns SP minus ID rises from -0.13 in front to +0.13 at the back without either test being significant (both p = .24). By itself the ID pattern resembles scenes least in front, the opposite of the claim. The two absences in right PPA reproduce but say little, as the same tests find nothing on the left. Round 1 found that the first rule for the sections used the whole anatomical label where no localizer voxels were found, in 9 of the 15 most anterior sections on the left; a section now needs 10 voxels at p < .05 or is left out, a rule fixed after the results of the earlier one were known. Round 2 found that the text did not say that the ID pattern runs against the claim, and that a variant without voxels near the occipital pole had been reported only where it helps; both were corrected. The author asked a reader no questions. The notebook took about 13 minutes at first, 16 after round 1 and 21 after round 2. The first clean run did not match the draft, because `antspyx` silently ignored the seed argument; this was fixed and everything recomputed.

The dataset holds runs 1 and 2 of the six experimental runs and no result of the tests of learning, so eight of the 30 claims cannot be tested and two only in part (major). The image file of sub-01's experimental run 1 is cut off, with 132 of the 224 volumes its header states, and its size and MD5 match the archive's own, so it was deposited that way (major). The other findings on the data are minor. The localizer events of sub-06 are out of order in time and their durations were computed from the wrong order, four of them negative, one -259 s; the onsets are intact and sorting by them restores the 12 blocks. This was rated major and lowered to minor in round 2. The events columns are not described, with no events.json and no README, the condition codes are not explained, and the green fixation cross marks the change to detect (participants answered in 1057 of 1080 cases) where the paper says the cross turned from green to red. The two experimental runs of sub-01 have 36 slices, 5 of them empty, where the other runs checked have the 31 the paper states. In the paper, the Methods give 10 s of fixation between blocks where the events have 8 s, the only value that fits 18 blocks of 16 s in 224 volumes, and the Results call the localizer contrast scenes versus objects/scrambled, though the localizer had no scrambled images. The questions put to the paper's authors are which threshold was used for a participant without a region at FWE p < .01, how the regions were bordered and whether lingual voxels near the occipital pole counted in the PPA; how the PPA sections were thresholded and labelled, how far the lingual one reached and in which voxel size they were counted, as here they hold 26.8 and 30.5 voxels on average against 127 and 141; whether the FDR was voxel-wise or topological and over which search volume; and by what measure the gradient was highly reliable in individual participants.

The author's points on the protocol: seeds are set per claim, but one registration serves every claim, so one seed was made from the paper key and "preprocessing"; the outcome follows the claim's own seed even when others disagree, which was followed with `seed_sensitive` set; nothing asks for proof that a seed takes effect, and requiring two runs to match is suggested; no rule covers a criterion's threshold that leaves no participants, and a looser one was used and marked as assumed; partial or blocked is unclear when only some runs exist, and the criteria, which allow partial, were followed; `measured` has no form for missing expected values, so it was left out for `tables3-movement-runs`; `measured` takes the first matching reading listed, though for `tables2-missed-trials-runs-1-2` the second is closer to the paper; an atlas is outside input but the claims file names none, and it was recorded under `inputs`; there is no clear severity for a colour code opposite to the paper's, and minor was chosen; and the advice to stream large files does not fit gzipped images, which were read whole into memory.

The paper's central finding largely holds up in this data: learned associations between shapes raise activity in scene-selective brain regions, and their activity patterns resemble those for scenes. Identity associations also raised activity in some regions, where the paper found no significant effect, but this depends on region borders the paper does not specify. The whole-brain overlap with scenes did not reproduce, as the association map was empty at the paper's smoothing and threshold. The left parahippocampal place area showed no significant gradient from identity to spatial associations; the paper does not say how it thresholded the sections. Links between learning and brain activity could not be tested, because the dataset has no learning scores.

## End of run

13 turns, 1 minutes, $1.15 at API prices, result: success.
