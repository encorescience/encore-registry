# paz-2026 · claims · run 51766374706

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt; head -c 3000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims tools; wc paper/*; head -c 2500 paper/*.txt; grep -n '^#' docs/protocol.md; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md | head -c 28000
```

```
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; head -c 2500 paper/*.txt; ls papers papers/datasets | grep -i -B1 -A1 paz; cat papers/datasets/paz-2026* 2>/dev/null; ls claims | grep paz
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json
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
[... 333 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2026.10.028.txt",
 "limit": 330,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2026.10.028.txt",
 "offset": 331,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -rniE 'supplement' docs/*.md .github/workflows/papers.yml tools/*.py | cut -c1-400 | head -60; echo ---; git ls-files | grep -iE 'paz-2026|neuron.2026.10.028'; echo ---; grep -rlE 'neuron\.2026\.10\.028|654598' --include=* . 2>/dev/null | head
```

```
docs/pilot-notes.md:262:author's reading, such as numbers that appear only in a supplementary
docs/pilot-notes.md:271:PDFs (the six abstract-only papers with their supplements where they have
docs/pilot-notes.md:295:the units the attempt used, as its supplement shows.
docs/pilot-notes.md:305:any supplement the results rest on. An author who cannot read it stops
docs/pilot-notes.md:314:Methods, legends, supplement or the paper's code, and the criterion says
docs/pilot-notes.md:346:with supplements where the results rest on them. Which papers it holds, and which are missing, is in
docs/pipeline.md:100:publication's text and supplement. An attempt whose claims were read from the
docs/pipeline.md:146:What a paper's attempt used that is not a dataset of the paper (code, supplementary files, another group's data,
docs/pipeline.md:155:  <doi as a file name>.txt      the full text: main text, Methods, supplement; cleaned
docs/pipeline.md:157:  <doi as a file name>.supp.pdf a supplement PDF, in Git LFS
docs/pipeline.md:169:missing (the paper, a supplement), without any of the text. The dashboard reads
docs/protocol.md:48:`paper/`: the main text, the Methods, and the supplement. Read the text; open
docs/protocol.md:50:not there, or lacks the Methods or a supplement the results rest on, stop:
docs/protocol.md:73:supplement), and describes the data the paper used: the subjects, sessions,
docs/protocol.md:123:     Methods, the figure legends, the supplement, or the code the paper
docs/protocol.md:321:   paper: the main text, the Methods, the legends, the supplement or the code
tools/build_figshare_targets.py:5:Figshare holds millions of items, most of them figures and journals' supplementary tables, so the list is chosen,
tools/build_figshare_targets.py:10:ids and MD5 digests. The papers are the DOI given, the item's related materials marked IsSupplementTo,
tools/build_figshare_targets.py:35:PAPER_RELATIONS = {"IsSupplementTo", "IsDocumentedBy", "IsDescribedBy", "IsReferencedBy"
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
grep -noE '(Figures? |& )S[0-9]+[A-Z]?( ?- ?[A-Z])?|Table S1' paper/*.txt | sort -t: -k2 -u | sort -n; grep -nE '^\(A\)|Figure S[0-9]+\.' paper/*.txt | cut -c1-120
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -B3 -A14 'neuron.2026.10.028' papers/manifest.yaml; cat papers/match/001180.yaml; sed -n 295,350p docs/pilot-notes.md; sed -n 95,110p docs/pipeline.md; sed -n 150,175p docs/pipeline.md; git status --short
```

```
2174-    pdf: false
2175-    supplements: 1
2176-  001180:
2177:  - doi: 10.1016/j.neuron.2026.10.028
2178-    status: stored
2179-    version: version of record
2180-    source: PubMed Central (NCBI E-utilities) JATS XML (PMC13864080)
2181-    pdf: false
2182-    supplements: 0
2183-  001182:
2184-  - doi: 10.1038/s41586-020-2728-4
2185-    status: stored
2186-    version: as served by europe_pmc
2187-    source: europe_pmc+crossref (paper-text-fetcher)
2188-    pdf: false
2189-    supplements: 1
2190-  001184:
2191-  - doi: 10.1038/s41467-025-58688-4
# Whether each paper DANDI:001180 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
[... 146 more lines not kept]
```

**Agent**

I stopped under Reader step 1 and wrote no claims: the supplement is missing, and several of the paper's results rest on it. `claims/paz-2026.yaml` does not exist, and I changed nothing in the repository.

**Text read**
- I read `paper/10.1016-j.neuron.2026.10.028.txt` in full. Its header says version of record (PubMed Central JATS XML, PMC13864080), though its closing note calls it an unedited accepted manuscript.
- It has the main text, the STAR Methods and the legends of Figures 1 to 7. There is no PDF.
- `papers/manifest.yaml` lists the paper as `stored` with `supplements: 0`, so it doesn't flag the gap.

**What is missing**
1. **Document S1 (Figures S1 to S11 and their legends).** The text cites these figures but includes none of their legends.
2. **Table S1 ("Experimental design and statistical analysis of all key experiments").** The Statistics section refers to it for the details of the tests.

**Findings that rest on the supplement**

These can be tested on single-unit recordings, which is what DANDI:001180 is described as holding:

| Figure | Finding |
|---|---|
| S5A-C | Putative D2-MSNs fire at lower absolute rates during LID onset after repeated treatment |
| S5D-E | D2-MSN firing normalized to baseline does not differ significantly over time |
| S5F-J | Among D2-MSNs, only LID-associated units change their firing |
| S4D-E | Relative D1/D2 firing correlates with dyskinesia severity |
| S6 | LID-associated D1- and D2-MSNs both correlate with AIMs at onset, but only D2-MSNs at offset |

For these, the text gives no p-values, post-hoc results, or unit and animal counts.

Other findings shown only in the supplement:
- **S1:** movement velocity
- **S2 and S3:** photometry baselines, offset phase and ΔF/F amplitudes
- **S4A-C:** activity by behavioral state
- **S7 and S8:** "ON"-state mEPSCs and excitability
- **S9:** membrane properties
- **S10:** reduced D2R sensitivity, which is one of the paper's main conclusions

The main text and legends do cover Figure 4 (putative D1-MSNs) and the other main figures. I did not write a partial file from them because the protocol says to stop.

**Counts:** 0 claims, 0 quotes, 0 statistics and 0 criteria. The quote checker was not run.

**Open method details:** I did not list any. Table S1 and the supplementary legends may settle them, and I did not read the linked code.

**To continue:** add Document S1 and Table S1 to the `encorescience/registry-papers` store. Table S1 is probably a separate file, so check that both are there, then rerun the `claims` role.

## End of run

12 turns, 1 minutes, $0.71 at API prices, result: success.
