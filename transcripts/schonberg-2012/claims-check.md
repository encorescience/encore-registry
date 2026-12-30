# schonberg-2012 · claims-check · run 52796589598

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper; wc paper/*.txt; for f in paper/*.txt; do python tools/claims_check.py claims/schonberg-2012.yaml $f; done; grep -n "Reader" docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/schonberg-2012.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Schonberg et al. (2012), Frontiers in Neuroscience,
2	# "Decreasing Ventromedial Prefrontal Cortex Activity During Sequential Risk-Taking: An fMRI
3	# Investigation of the Balloon Analog Risk Task", doi:10.3389/fnins.2012.00080, on OpenNeuro ds000001.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
5	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The version of record as served by PubMed Central (PMC3366349, JATS flattened to text),
8	# in full, with Tables 1 and 2 and the figure legends. The text cites no supplement. No PDF was
9	# supplied and no figure was seen, so no value or location below is read from a figure.
10	#
11	# Code read. None. The paper links no analysis code; its footnotes link Psychtoolbox, the OpenfMRI
12	# dataset page, FSL and NeuroSynth. The dataset, its page and its files were not opened.
13	#
14	# Data the paper used, as it reports them. 16 healthy right-handed volunteers (6 male, mean age 23.6,
15	# SD 2.9 years), all in every group analysis. Three functional runs each, of 10 min or until the
16	# balloons ran out (up to 300 EPI volumes per run, TR 2 s, TE 30 ms, 34 slices of 4 mm, 64 x 64, 3T
17	# Siemens Allegra), a T2-weighted matched-bandwidth structural scan and an MPRAGE. In each run,
18	# self-paced trials with red, green and blue reward balloons (maximum pumps drawn uniformly up to 8,
19	# 12 and 16) and a gray control balloon (up to 12 pumps, mean 6.4, no money, no explosion). Reward
20	# trials end in a cash-out or an explosion; the balloon starts at $0.25 and gains $0.25 per pump.
[... 671 more lines not kept]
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

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fnins.2012.00080.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -ln "^checks:" claims/*.yaml | head -3; f=$(grep -ln "^checks:" claims/*.yaml | head -1); [ -n "$f" ] && sed -n '/^checks:/,$p' $f | head -30; grep -n "checks" tools/claims_check.py | head; cat papers/datasets/schonberg-2012.yaml
```

```
claims/abadchi-2020.yaml
claims/abramson-2023.yaml
claims/adams-2017.yaml
checks:
- date: 2026-12-27
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text and the figure images on the publisher's site (version 3). The six
    p-values the checker does not find were in the file before and are in the text as powers of ten.
  - Opening comment, M8, the length of the peri-SWR trace and whether later ripples of a bundle count as
    events of their own are open in the Methods and were not named; added, with readings.
  - fig1c-voltage-tracks-lfp, Pearson at zero lag was not marked as a choice; the paper names no
    coefficient.
  - fig1s2-emg-pupil, the 50 ms limit on zero lag was the only reading and is not in the paper; the panel
    spans 100 s, so 1 s is added as a reading. The maximum must be positive, as drawn, in place of
    the largest absolute value.
  - fig2s5-unrestrained-lfp, the criterion put M2 in the somatomotor subnetwork, but Figure 2C i does not,
    and the legend counts four regions of the five plotted; both sets are now readings.
[... 23 more lines not kept]
```

**Agent**

The numbers, coordinates and tolerances all match the paper. Four criterion or method details need correcting.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/schonberg-2012.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("""#   Standard choices, not stated in the paper: FEAT""","""#   F7. The pumps behind the average RT that sets the fixed duration of pump events ("the average RT for
#       all pumps across all participants"). (a) reward and control pumps together, one duration for
#       both; (b) reward pumps for the reward regressors and control pumps for the control ones.
#   Standard choices, not stated in the paper: FEAT""")
r("""The test uses readings B1(a) and the participants printed in Table 1 (16 for
    all pumps, 14 for the other two).""","""The test uses reading B1(a) and the participants that the degrees of freedom
    and note of Table 1 imply (16 for all pumps, 14 for the other two).""")
r("""shows no effect but one of the other five
    does. Not reproduced otherwise.""","""shows no effect but one or more of the
    other five do. Not reproduced when the average number of pumps shows an effect.""")
r("""(1993 voxels) and the posterior cingulate the peak 0 -14 34 (1266), matched under C. Table 2 has
    no right""","""(1993 voxels), matched under C. The text says posterior cingulate, while Table 2 lists the peak 0
    -14 34 (1266) as cingulate gyrus only, so the posterior cingulate is read as (a) that peak, under
    C, or (b) the Cingulate Gyrus, posterior division, under R; either is enough. Table 2 has no right""")
r("""Reproduced when both cingulate peaks and the inferior frontal region under either reading are
    found;""","""Reproduced when the anterior cingulate peak, the posterior cingulate and the inferior frontal
    region, the last two under either reading, are found;""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-30
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text, with every value of Tables 1 and 2 compared by eye. No statement, quote,
    source, statistic, expected value or tolerance needed a change. The figures were not seen.
  - Opening comment, F7 added. The paper sets the fixed pump duration to the average RT of "all pumps"
    and does not say whether control pumps are in that average; both readings are now named.
  - rt-no-balloon-effect, the criterion said Table 1 prints the numbers of participants; it prints
    degrees of freedom and a note, from which 16 and 14 follow. Wording corrected.
  - no-run-effect, an effect of RUN in two or more of the other five variables fell under "not
    reproduced" by the letter of the criterion while one gave "partially reproduced"; the
    criterion now says one or more.
  - fig5a-explosion-parametric, the criterion took the peak 0 -14 34 as the posterior cingulate without
    saying that Table 2 labels it cingulate gyrus only; the mismatch with the text is now stated,
    and the atlas region is added as a second reading.
  - Not settled, the paper gives no rule for matching clusters or naming regions. The 10 mm distance,
    the Harvard-Oxford labels and the counts needed for a partial outcome are this file's choices.
  - Not settled, whether head-motion parameters were in the model (F2), how the exploding press was
    modelled (F1) and which trials the average win covers (table1-trial-win). The readings are named.
  - Not settled, neurosynth-vmpfc-terms, the paper gives no version or prior for the NeuroSynth database.
"""
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/schonberg-2012.yaml paper/10.3389-fnins.2012.00080.txt; git diff; git status --short; grep -nE "—|\brather\b" claims/schonberg-2012.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/schonberg-2012.yaml: 32 claims, 31 quotes, 28 statistical values, 0 problems` (before and after my edits).

I compared every claim with the full text, including all values in Tables 1 and 2. No statement, quote, source, statistic, expected value or tolerance needed correcting. Each main finding has a claim, and all claims come from this paper.

**Changes**
- **Opening comment, Method F (new item F7):** the paper sets the fixed pump duration to the average RT of "all pumps" but does not say whether control pumps are included. Both readings are now named; the main one pools reward and control pumps.
- **`rt-no-balloon-effect`:** the criterion said Table 1 prints the participant numbers. They follow from its degrees of freedom and note, so I corrected the wording.
- **`no-run-effect`:** taken literally, a RUN effect in one of the five secondary variables gave "partially reproduced", but in two or more gave "not reproduced". It now says "one or more".
- **`fig5a-explosion-parametric`:** the text says posterior cingulate, but Table 2 labels the peak at 0 -14 34 only "cingulate gyrus". The criterion now states this and accepts either that peak or the atlas posterior division.

I also added the `checks` entry. No claim id changed, and nothing was committed.

**Still open** (the paper does not settle these; all are named in the file)
- **Cluster and region matching:** the paper gives no rule. The 10 mm distance, the Harvard-Oxford labels and the thresholds for a partial outcome are the file's own choices.
- **Imaging model:** it is unclear whether motion parameters were included (F2) and how the press that explodes the balloon was modelled (F1).
- **`table1-trial-win`:** the paper does not say which trials the average win covers.
- **`neurosynth-vmpfc-terms`:** no database version or prior is given.
- **Figures:** only the text was supplied, so no claim was checked against a figure image.

**Ready:** yes, the file is fit for an attempt (`ready: true`).

## End of run

7 turns, 1 minutes, $0.79 at API prices, result: success.
