# racz-2025 · recorder · run 52227689377

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py racz-2025; ls -la transcripts/racz-2025 summaries | head -60; wc attempts/racz-2025-01.yaml claims/racz-2025.yaml; python -c "
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if any('14808296' in str(v) for v in x.values() if not isinstance(v,(dict,list))): print(json.dumps(x,indent=1))
        for k,v in x.items():
            if '14808296' in k: print(k,json.dumps(v,indent=1))
            w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)"
```

**Agent calls Bash**

```bash
cat claims/racz-2025.yaml
```

```
<persisted-output>
Output too large (40.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e6d120a5-fc98-4aaf-a794-e256a8b6f588/tool-results/bv6snwf11.txt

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

**Agent calls Bash**

```bash
cat attempts/racz-2025-01.yaml
```

**Agent calls Bash**

```bash
for f in transcripts/racz-2025/*-report.md; do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (30.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e6d120a5-fc98-4aaf-a794-e256a8b6f588/tool-results/bobxvgtmw.txt

Preview (first 2KB):
# Claims for Racz et al. (2025), "Reduced temporal variability of cortical excitation/inhibition ratio
# in schizophrenia", Schizophrenia 11, 20, doi:10.1038/s41537-025-00568-3, tested on Zenodo 14808296.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The published open access article as served by Europe PMC (PMC11836122, JATS XML
# flattened), with main text, Table 1, legends and Methods, and its supplement
# (41537_2025_568_MOESM1_ESM.docx, the IRASA theory and Figure S1). There is no PDF under paper/.
# Figures 1, 3, 4 and S1 were viewed as the image files of those figures in the paper's own code
# repository (figures/). A value or count read from an image is marked as such.
#
# Seen of the dataset: its title and its description on the archive. No file list, file or data.
#
# Dataset. The Data availability statement cites https://zenodo.org/records/14808296
# (10.5281/zenodo.14808295), raw EEG with demographic and clinical information.
#
[... 12 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

```
<persisted-output>
Output too large (41.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e6d120a5-fc98-4aaf-a794-e256a8b6f588/tool-results/b66a0fjbf.txt

Preview (first 2KB):
== transcripts/racz-2025/author-report.md
The Racz et al. 2025 reproduction attempt is finished: from the raw EEG, 6 of the 16 claims are reproduced, 6 partially and 4 not. The entry ran in a clean environment, `check` gives 0 errors, and the handover is written. Nothing is committed.

## 1. Outcomes

Measured values use filter reading (a), a 4th order Butterworth design run forward and backward. Reading (b) is a 2nd order design run the same way. HC are controls and SZ are patients.

| Claim | Outcome | Main evidence |
|---|---|---|
| `table1-groups-matched` | Reproduced | No group difference; education p = 0.264 (n = 29 patients) |
| `table1-clinical-characteristics` | Reproduced | All six means are within 10%; CPZ 410.5 against 394.16 |
| `methods-rejected-components` | Partially reproduced | No group difference, but 18.8 components removed against 26.55 |
| `fig1-representative-slopes` | Not reproduced (assumed) | The high range is steeper at F5 too |
| `fig3-bimodality-hc` | Partially reproduced | 55 channels against 36 |
| `fig3-bimodality-sz` | Partially reproduced | 55 channels against 35 |
| `fig3-bimodality-topography` | Not reproduced (assumed) | Every channel is significant, so no region stands out |
[... 9 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e6d120a5-fc98-4aaf-a794-e256a8b6f588/tool-results/bv6snwf11.txt"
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
[... 559 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e6d120a5-fc98-4aaf-a794-e256a8b6f588/tool-results/bobxvgtmw.txt"
}
```

```
1	# Claims for Racz et al. (2025), "Reduced temporal variability of cortical excitation/inhibition ratio
2	# in schizophrenia", Schizophrenia 11, 20, doi:10.1038/s41537-025-00568-3, tested on Zenodo 14808296.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
4	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
5	#
6	# Text read. The published open access article as served by Europe PMC (PMC11836122, JATS XML
7	# flattened), with main text, Table 1, legends and Methods, and its supplement
8	# (41537_2025_568_MOESM1_ESM.docx, the IRASA theory and Figure S1). There is no PDF under paper/.
9	# Figures 1, 3, 4 and S1 were viewed as the image files of those figures in the paper's own code
10	# repository (figures/). A value or count read from an image is marked as such.
11	#
12	# Seen of the dataset: its title and its description on the archive. No file list, file or data.
13	#
14	# Dataset. The Data availability statement cites https://zenodo.org/records/14808296
15	# (10.5281/zenodo.14808295), raw EEG with demographic and clinical information.
16	#
17	# Data the paper used. 38 patients with schizophrenia (SZ) and 39 healthy controls (HC) enrolled; 8 of
18	# each excluded for low data quality, leaving 30 SZ and 31 HC. One resting-state recording each, eyes
19	# closed, two minutes, 64-channel Neuroscan at 1000 Hz, 10-10 locations, linked mastoid reference.
20	# Also age, sex, years in education, and for SZ illness duration, chlorpromazine (CPZ) equivalent dose
[... 503 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e6d120a5-fc98-4aaf-a794-e256a8b6f588/tool-results/b66a0fjbf.txt"
}
```

```
1	== transcripts/racz-2025/author-report.md
2	The Racz et al. 2025 reproduction attempt is finished: from the raw EEG, 6 of the 16 claims are reproduced, 6 partially and 4 not. The entry ran in a clean environment, `check` gives 0 errors, and the handover is written. Nothing is committed.
3	
4	## 1. Outcomes
5	
6	Measured values use filter reading (a), a 4th order Butterworth design run forward and backward. Reading (b) is a 2nd order design run the same way. HC are controls and SZ are patients.
7	
8	| Claim | Outcome | Main evidence |
9	|---|---|---|
10	| `table1-groups-matched` | Reproduced | No group difference; education p = 0.264 (n = 29 patients) |
11	| `table1-clinical-characteristics` | Reproduced | All six means are within 10%; CPZ 410.5 against 394.16 |
12	| `methods-rejected-components` | Partially reproduced | No group difference, but 18.8 components removed against 26.55 |
13	| `fig1-representative-slopes` | Not reproduced (assumed) | The high range is steeper at F5 too |
14	| `fig3-bimodality-hc` | Partially reproduced | 55 channels against 36 |
15	| `fig3-bimodality-sz` | Partially reproduced | 55 channels against 35 |
16	| `fig3-bimodality-topography` | Not reproduced (assumed) | Every channel is significant, so no region stands out |
17	| `mean-slopes-no-group-difference` | Reproduced | Smallest adjusted p = 0.377 |
18	| `broadband-no-group-difference` | Reproduced | Smallest adjusted p = 0.925 |
19	| `fig4-da-variability-reduced` | Partially reproduced (seed sensitive) | 0.1300 against 0.1008; p = 0.026, adjusted 0.087 |
20	| `fig4-vn-tendency` | Reproduced (seed sensitive) | 0.1368 against 0.1074; p = 0.029 |
[... 452 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/racz-2025-01.yaml"
}
```

```
1	schema_version: 3
2	id: racz-2025-01
3	datasets:
4	- archive: zenodo
5	  id: '14808296'
6	  version: '14808296'
7	  doi: 10.5281/zenodo.14808296
8	  relation: primary
9	paper: doi:10.1038/s41537-025-00568-3
10	date: '2026-12-27'
11	entry: racz-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 917 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn -i -B3 -A25 "14808296\|racz" targets/dandisets.json | head -80; ls targets; grep -rln "14808296" targets; cat summaries/README.md summaries/aksenov-2026-01.md summaries/adams-2017-01.md summaries/bech-2026-01.md summaries/abramson-2023-01.md; python -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d),len(d));x=d if isinstance(d,list) else list(d.items());print(str(x[0])[:900])"; git status --short
```

```
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
targets/zenodo.json
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B12 -A25 "14808296" targets/zenodo.json; grep -c catalystneuro targets/zenodo.json; grep -n "dandisets.json\|catalystneuro\|zenodo.json" docs/agents/recorder.md; grep -n "runtime\|minutes" entries/racz-2025/README.md; ls docs/pilot-notes/racz* summaries/racz* 2>&1
```

```
Exit code 2
1805-   "papers": [
1806-    {
1807-     "doi": "10.1002/mds.30171",
1808-     "title": "Motor Cortex Disinhibition Correlates with Olfactory Dysfunction in Parkinson's Disease",
1809-     "relation": "isSupplementTo",
1810-     "resource_type": "JournalArticle",
1811-     "preprint": false
1812-    }
1813-   ],
1814-   "catalystneuro": []
1815-  },
1816-  {
1817:   "id": "14808296",
1818-   "name": "Resting-state EEG, clinical, and demographics data from schizophrenia patients and age-matched healthy controls",
1819:   "url": "https://zenodo.org/records/14808296",
1820:   "doi": "10.5281/zenodo.14808296",
1821:   "published_version": "14808296",
1822-   "concept_id": "14808295",
1823-   "concept_doi": "10.5281/zenodo.14808295",
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
def w(x):
    if isinstance(x,dict):
        if x.get('id')=='14808296': print(x.get('catalystneuro'),x.get('papers'))
        for v in x.values(): w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(json.load(open('targets/zenodo.json')))
E
cat > docs/pilot-notes/racz-2025-01.md <<'E'
# racz-2025, Racz et al. 2025

Five claims reproduced on the dataset, four partially and seven not
reproduced; none is blocked. Four outcomes rest on an assumption:
`fig1-representative-slopes`, that "roughly equal" slopes are those the test of
Figure 3 does not separate; `fig3-bimodality-topography` and `fig4-topography`,
that regions follow the electrode names; and `fig4-topography` and
`fig4-vn-tendency`, that the 4th order filter is a 4th order design run forward
and backward (reading a), where a 2nd order design run the same way (b) would
give reproduced. Three are marked seed sensitive. The first verification round
agreed with 14 of the 16 outcomes and gave the two Figure 3 channel counts as
not reproduced where the record had partially reproduced; the author took both.
The second round agreed with all 16. While answering it the author found that
its ICA started from a learning rate of 0.00016 where the authors' script
passes 0.001, repeated the 14 claims that depend on the ICA, and proposed
`fig4-da-variability-reduced` from partially to not reproduced and
`fig4-vn-tendency` from reproduced to partially; a third round reviewed those
two claims and agreed. It pins version 14808296. The paper, Racz et al.,
"Reduced temporal variability of cortical excitation/inhibition ratio in
schizophrenia" (Schizophrenia 11, 20), takes the spectral slope of 30 s of
eyes-closed resting EEG as an index of the excitation/inhibition ratio in 30
patients (SZ) and 31 controls (HC), and reports that the slope is steeper at 20
to 45 Hz than at 1 to 4 Hz over 36 (HC) and 35 (SZ) of 55 channels, that its
mean does not differ between groups, that its variability over time in the high
range is lower in SZ in the dorsal attention network (DA), and that this
variability is anticorrelated with positive PANSS scores. The claims were
written from the published article, its supplement and the authors' code
(commit c8acc84), with the figures viewed as images. Every claim could be
tested, with the participants and epochs taken from the code repository, as the
dataset does not give them. The group matching, the clinical means and the
three claims of no group difference (mean slopes, broadband slope, low-range
variability) reproduce. All 55 channels are bimodal in both groups, but on
noise with one slope the filter of the Methods alone makes the high range
steeper by 0.55 (a) or 0.73 (b), so the record calls the Figure 1 and 3
outcomes failures of the described preprocessing and not evidence against the
paper. In DA the means are within tolerance (0.1290 in HC against 0.1007 in SZ),
but p is 0.0821 (a) and 0.0541 (b) by the Mann-Whitney test that the claims
file's rule selects; the t-test the paper reports gives 0.0370 and 0.0226, which
would be partially reproduced, and no seed run survives adjustment. The visual
network is partial because the HC mean, 0.1436, is just above the limit of
0.1429, and over the five seeds not reproduced is the most common outcome. The
somatomotor tendency has p = 0.0957, and the PANSS correlation is -0.2445 (p =
0.1929) against -0.3989. The left frontal cluster of Figure 4 does not stand out
under (a), the default mode mean in SZ is out of tolerance, and MARA removes
18.8 components on average against 26.55. The authors' own preprocessed EEG, run
through the same slope and statistics code, gives the paper's results except the
number of removed components, so the differences lie in the preprocessing; with
the authors' filters and this attempt's own ICA no channel is bimodal, and the
Python ports of Infomax and MARA could not be compared with the MATLAB
originals. Round 1 found the filter's bias and the dependence on the ICA seed
and on the components removed; in reply a noise control and
`preprocessing_controls.ipynb` were added. Round 2 found that the port's
cleaning moves the data away from the authors' epochs (correlation 0.490,
against 0.822 with nothing removed), which led to the learning rate, and that
the fall of the SZ count without one copy of a shared recording had been
wrongly put down to the duplicate. Round 3 asked that the selected test and the
outcome under each seed be stated, which was done. The author asked a reader no
questions. The first full run was cut off at one hour because NumPy loaded
before the one-thread setting took effect, and the run after the fix took 42
minutes; in round 2 the full run of all notebooks was cut off at the two-hour
command limit and the third notebook was run separately, and in round 3 all
three passed in one run.

Two recordings are each deposited under two participants (critical): `sch_002`
and `sch_021` are byte-identical, and so are `sch_108` and `sch_110`, while the
workbook describes four different people, so the record holds 75 distinct
recordings and not 77 and at least one participant of each pair has a recording
that is not theirs. The files do not show which. Both `sch_002` and `sch_021`
are in the paper's final sample, with epochs that overlap by 29 s, so its 30
patients have 29 distinct recordings. The medication doses of `sch_027` are
those of `sch_001` plus one (Risperidon 7 and 6, Xeplion 151 and 150, Valproate
901 and 900), the pattern of a spreadsheet cell dragged down, and its
chlorpromazine (CPZ) equivalent of 1606 follows from them; a fill error is
consistent with the data but not proven (major). The other findings on the data
are minor. Years in education are missing for `sch_046` and the CPZ dose for
`sch_050`, both in the final sample. Six entries of coffee and cigarette use are
calendar dates, apparently converted ranges. AF7, AF8 and AFz, which the Methods
name among the removed electrodes, are in no recording. There is no README or
data dictionary, nothing says which codes are patients, which 61 participants
were analysed or which 30 s were used, and five recordings last 227 to 304 s
where the Methods say two minutes. In the paper's code repository, the
preprocessed EEG did not go through the 0.5 to 100 Hz Butterworth filter of the
Methods: its gain is 0.95 at 0.2 Hz and stays near 1 to 99 Hz, as with the FIR
low-pass of the template script, and with the same component removal 55 channels
are bimodal in each group with the Butterworth filter against 34 and 31 with the
filters of the files. The CPZ doses in the table the code reads are shifted by
one row for `sch_026` to `sch_031`; with the dataset's doses the authors' EEG
gives a PANSS correlation of -0.4154, so the shift does not carry the finding.
The same table fills the two missing values, which the paper does not mention,
and the preprocessed epochs show 27.59 components removed on average where the
Methods give 26.55. The questions put to the paper's authors are which filters
produced the published results and whether a high-pass was applied, whether 4th
order means the design or both passes together, which ICA seed and learning rate
were used, which channels form each region and by what measure a difference is
most prominent, and when two slopes are roughly equal.

The author's points on the protocol: the rule is one seed per claim, but one ICA
serves most claims, so one seed was used for all, with four more; the suggested
1 MB blocks triggered Zenodo's rate limit (error 429), and one ranged request
per recording was used; a zip that is only partly read cannot be checked against
its MD5; it has no rule for a count out of tolerance when the effect holds; it
does not say how to weigh an exact match from the authors' preprocessed files
against a failure from the raw data, and the raw result was recorded with theirs
beside it; counting each recording once conflicts with a criterion fixed at 30
patients, and the 30 were kept with the result without either duplicate shown;
no severity is defined for a likely but unproven data error, and major was used;
it has no rule for two readings that give different outcomes when neither is
clearly better supported, and (a) was adopted as a stated assumption; and "under
ten minutes" is not compatible with five ICA seeds and two filter readings on 61
recordings.
E
cat > summaries/racz-2025-01.md <<'E'
The paper's main finding, that the high-frequency EEG spectral slope varies less over time in schizophrenia, held up only in direction in this data: in the dorsal attention network the group means matched, but the difference was not significant (p = 0.08). Its correlation with positive symptoms did not reproduce either. Slopes were steeper at high than at low frequencies at all 55 channels, not about 36, because the filter the paper describes itself steepens the high range. The authors' own preprocessed EEG does give the paper's results, so the gaps most likely come from filtering and artifact removal, including this attempt's own version of it. The absence of group differences in average slopes held up.
E
wc -w summaries/racz-2025-01.md; grep -nP "—|\brather\b|\*\*" docs/pilot-notes/racz-2025-01.md summaries/racz-2025-01.md; awk 'length>81' docs/pilot-notes/racz-2025-01.md; git status --short docs summaries
```

```
[] [{'doi': '10.1038/s41537-025-00568-3', 'title': 'Reduced temporal variability of cortical excitation/inhibition ratio in schizophrenia', 'relation': 'isSupplementTo', 'resource_type': 'JournalArticle', 'preprint': False}]
116 summaries/racz-2025-01.md
?? docs/pilot-notes/racz-2025-01.md
?? summaries/racz-2025-01.md
```

**Agent**

The draft is written; I'm fixing two details: the summary has three numbers where two are allowed, and one phrase in the notes should follow the record's wording more closely.

**Agent calls Bash**

```bash
sed -i 's/ but the difference was not significant (p = 0.08)\./ but the difference was not significant./' summaries/racz-2025-01.md
python - <<'E'
p='docs/pilot-notes/racz-2025-01.md'
s=open(p).read()
a="""outcomes failures of the described preprocessing and not evidence against the
paper."""
assert a in s
s=s.replace(a,"""outcomes failures of the described preprocessing that do not contradict the
paper.""")
open(p,'w').write(s)
E
cat docs/pilot-notes/racz-2025-01.md summaries/racz-2025-01.md; wc -w summaries/racz-2025-01.md; git status --short docs summaries attempts claims entries
```

```
# racz-2025, Racz et al. 2025

Five claims reproduced on the dataset, four partially and seven not
reproduced; none is blocked. Four outcomes rest on an assumption:
`fig1-representative-slopes`, that "roughly equal" slopes are those the test of
Figure 3 does not separate; `fig3-bimodality-topography` and `fig4-topography`,
that regions follow the electrode names; and `fig4-topography` and
`fig4-vn-tendency`, that the 4th order filter is a 4th order design run forward
and backward (reading a), where a 2nd order design run the same way (b) would
give reproduced. Three are marked seed sensitive. The first verification round
agreed with 14 of the 16 outcomes and gave the two Figure 3 channel counts as
not reproduced where the record had partially reproduced; the author took both.
The second round agreed with all 16. While answering it the author found that
its ICA started from a learning rate of 0.00016 where the authors' script
passes 0.001, repeated the 14 claims that depend on the ICA, and proposed
`fig4-da-variability-reduced` from partially to not reproduced and
`fig4-vn-tendency` from reproduced to partially; a third round reviewed those
two claims and agreed. It pins version 14808296. The paper, Racz et al.,
"Reduced temporal variability of cortical excitation/inhibition ratio in
schizophrenia" (Schizophrenia 11, 20), takes the spectral slope of 30 s of
[... 94 more lines not kept]
```

**Agent**

# racz-2025, Racz et al. 2025

Five claims reproduced on the dataset, four partially and seven not reproduced; none is blocked. Four outcomes rest on an assumption: `fig1-representative-slopes`, that "roughly equal" slopes are those the test of Figure 3 does not separate; `fig3-bimodality-topography` and `fig4-topography`, that regions follow the electrode names; and `fig4-topography` and `fig4-vn-tendency`, that the 4th order filter is a 4th order design run forward and backward (reading a), where a 2nd order design run the same way (b) would give reproduced. Three are marked seed sensitive. The first verification round agreed with 14 of the 16 outcomes and gave the two Figure 3 channel counts as not reproduced where the record had partially reproduced; the author took both. The second round agreed with all 16. While answering it the author found that its ICA started from a learning rate of 0.00016 where the authors' script passes 0.001, repeated the 14 claims that depend on the ICA, and proposed `fig4-da-variability-reduced` from partially to not reproduced and `fig4-vn-tendency` from reproduced to partially; a third round reviewed those two claims and agreed. It pins version 14808296. The paper, Racz et al., "Reduced temporal variability of cortical excitation/inhibition ratio in schizophrenia" (Schizophrenia 11, 20), takes the spectral slope of 30 s of eyes-closed resting EEG as an index of the excitation/inhibition ratio in 30 patients (SZ) and 31 controls (HC), and reports that the slope is steeper at 20 to 45 Hz than at 1 to 4 Hz over 36 (HC) and 35 (SZ) of 55 channels, that its mean does not differ between groups, that its variability over time in the high range is lower in SZ in the dorsal attention network (DA), and that this variability is anticorrelated with positive PANSS scores. The claims were written from the published article, its supplement and the authors' code (commit c8acc84), with the figures viewed as images. Every claim could be tested, with the participants and epochs taken from the code repository, as the dataset does not give them. The group matching, the clinical means and the three claims of no group difference (mean slopes, broadband slope, low-range variability) reproduce. All 55 channels are bimodal in both groups, but on noise with one slope the filter of the Methods alone makes the high range steeper by 0.55 (a) or 0.73 (b), so the record calls the Figure 1 and 3 outcomes failures of the described preprocessing that do not contradict the paper. In DA the means are within tolerance (0.1290 in HC against 0.1007 in SZ), but p is 0.0821 (a) and 0.0541 (b) by the Mann-Whitney test that the claims file's rule selects; the t-test the paper reports gives 0.0370 and 0.0226, which would be partially reproduced, and no seed run survives adjustment. The visual network is partial because the HC mean, 0.1436, is just above the limit of 0.1429, and over the five seeds not reproduced is the most common outcome. The somatomotor tendency has p = 0.0957, and the PANSS correlation is -0.2445 (p = 0.1929) against -0.3989. The left frontal cluster of Figure 4 does not stand out under (a), the default mode mean in SZ is out of tolerance, and MARA removes 18.8 components on average against 26.55. The authors' own preprocessed EEG, run through the same slope and statistics code, gives the paper's results except the number of removed components, so the differences lie in the preprocessing; with the authors' filters and this attempt's own ICA no channel is bimodal, and the Python ports of Infomax and MARA could not be compared with the MATLAB originals. Round 1 found the filter's bias and the dependence on the ICA seed and on the components removed; in reply a noise control and `preprocessing_controls.ipynb` were added. Round 2 found that the port's cleaning moves the data away from the authors' epochs (correlation 0.490, against 0.822 with nothing removed), which led to the learning rate, and that the fall of the SZ count without one copy of a shared recording had been wrongly put down to the duplicate. Round 3 asked that the selected test and the outcome under each seed be stated, which was done. The author asked a reader no questions. The first full run was cut off at one hour because NumPy loaded before the one-thread setting took effect, and the run after the fix took 42 minutes; in round 2 the full run of all notebooks was cut off at the two-hour command limit and the third notebook was run separately, and in round 3 all three passed in one run.

Two recordings are each deposited under two participants (critical): `sch_002` and `sch_021` are byte-identical, and so are `sch_108` and `sch_110`, while the workbook describes four different people, so the record holds 75 distinct recordings and not 77 and at least one participant of each pair has a recording that is not theirs. The files do not show which. Both `sch_002` and `sch_021` are in the paper's final sample, with epochs that overlap by 29 s, so its 30 patients have 29 distinct recordings. The medication doses of `sch_027` are those of `sch_001` plus one (Risperidon 7 and 6, Xeplion 151 and 150, Valproate 901 and 900), the pattern of a spreadsheet cell dragged down, and its chlorpromazine (CPZ) equivalent of 1606 follows from them; a fill error is consistent with the data but not proven (major). The other findings on the data are minor. Years in education are missing for `sch_046` and the CPZ dose for `sch_050`, both in the final sample. Six entries of coffee and cigarette use are calendar dates, apparently converted ranges. AF7, AF8 and AFz, which the Methods name among the removed electrodes, are in no recording. There is no README or data dictionary, nothing says which codes are patients, which 61 participants were analysed or which 30 s were used, and five recordings last 227 to 304 s where the Methods say two minutes. In the paper's code repository, the preprocessed EEG did not go through the 0.5 to 100 Hz Butterworth filter of the Methods: its gain is 0.95 at 0.2 Hz and stays near 1 to 99 Hz, as with the FIR low-pass of the template script, and with the same component removal 55 channels are bimodal in each group with the Butterworth filter against 34 and 31 with the filters of the files. The CPZ doses in the table the code reads are shifted by one row for `sch_026` to `sch_031`; with the dataset's doses the authors' EEG gives a PANSS correlation of -0.4154, so the shift does not carry the finding. The same table fills the two missing values, which the paper does not mention, and the preprocessed epochs show 27.59 components removed on average where the Methods give 26.55. The questions put to the paper's authors are which filters produced the published results and whether a high-pass was applied, whether 4th order means the design or both passes together, which ICA seed and learning rate were used, which channels form each region and by what measure a difference is most prominent, and when two slopes are roughly equal.

The author's points on the protocol: the rule is one seed per claim, but one ICA serves most claims, so one seed was used for all, with four more; the suggested 1 MB blocks triggered Zenodo's rate limit (error 429), and one ranged request per recording was used; a zip that is only partly read cannot be checked against its MD5; it has no rule for a count out of tolerance when the effect holds; it does not say how to weigh an exact match from the authors' preprocessed files against a failure from the raw data, and the raw result was recorded with theirs beside it; counting each recording once conflicts with a criterion fixed at 30 patients, and the 30 were kept with the result without either duplicate shown; no severity is defined for a likely but unproven data error, and major was used; it has no rule for two readings that give different outcomes when neither is clearly better supported, and (a) was adopted as a stated assumption; and "under ten minutes" is not compatible with five ICA seeds and two filter readings on 61 recordings.

---

The paper's main finding, that the high-frequency EEG spectral slope varies less over time in schizophrenia, held up only in direction in this data: in the dorsal attention network the group means matched, but the difference was not significant. Its correlation with positive symptoms did not reproduce either. Slopes were steeper at high than at low frequencies at all 55 channels, not about 36, because the filter the paper describes itself steepens the high range. The authors' own preprocessed EEG does give the paper's results, so the gaps most likely come from filtering and artifact removal, including this attempt's own version of it. The absence of group differences in average slopes held up.

---

`targets/dandisets.json` has no entry for this dataset. Its entry is in `targets/zenodo.json`, where `catalystneuro` is empty, so the notes do not open with the conversion sentence.

## End of run

13 turns, 1 minutes, $1.09 at API prices, result: success.
