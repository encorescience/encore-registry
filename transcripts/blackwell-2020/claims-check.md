# blackwell-2020 · claims-check · run 51836408316

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims; wc paper/*.txt claims/blackwell-2020.yaml; python tools/claims_check.py claims/blackwell-2020.yaml paper/*.txt; grep -n -A120 "Reader" docs/protocol.md | head -220
```

**Agent calls Read**

```json
{
 "file_path": "claims/blackwell-2020.yaml",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Blackwell, Lesicko, Rao, De Biasi & Geffen (2020), eLife, "Auditory cortex shapes
2	# sound responses in the inferior colliculus", on Dryad doi:10.5061/dryad.1t61c80.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, from PubMed Central (PMC7062464, JATS XML flattened to text),
7	# with the Results, figure legends, Discussion, Methods and Table 1. The figure supplements (Figure
8	# 3, figure supplements 1 and 2; Figure 8, figure supplement 1) are in the text as legends; the
9	# text names no other supplement. No PDF was supplied, so no figure image was seen: anything drawn
10	# only in a figure (group sizes, non-significant p-values) is not recorded here. The sparseness
11	# equation is garbled in the text and is read as given under SPARSENESS below.
12	#
13	# Code: the Methods and Data availability say the spike data and code are both in the Dryad record.
14	# The paper links no other repository. Readers may not open the dataset's files, so the code was
15	# NOT read. Of the record, only the title, abstract, version number and date were seen. Where a
16	# detail below is called open, it is open in the paper's text; the deposited code may settle it. If
17	# it does, the author follows the code (docs/protocol.md, Reader, step 2) and shows the other
18	# readings as variants.
19	#
20	# Data the paper used. Extracellular spikes, single and multi-units pooled, on 32-channel silicon
[... 1520 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "" paper/*.txt | sed -n 1,175p | cut -c1-9000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 163,330p docs/protocol.md; grep -ln "^checks:" claims/*.yaml | head -5; f=$(grep -ln "^checks:" claims/*.yaml | head -1); grep -n -A30 "^checks:" $f
```

```
reused dataset can test are the ones the attempt is about.

### 4. Data from outside the paper's own recordings

Say, for each claim, what data the paper's test uses (`data`, above). When the
paper relies on outside data (a model, a reference dataset, measurements of
the same cells made by another method), or deposited part of its data in
another archive, name it and where it is, as the paper gives it. The author
pins it and decides whether it can be used (author, step 4).

### 5. Check

A second reader, in a separate run, checks the claims file against the paper:
that each statement says what the paper says, no more and no less; that each
quote is word for word (the quote checker, `tools/claims_check.py`, does this
mechanically); that each source points at the place; that the statistics are
the paper's and are results, not thresholds; that every part of every
criterion's method is taken from the paper or its code, as cited; and that the
paper's main findings each have a claim. The checker corrects what it can
show is wrong, and records each change, with its reason, under `checks` at
[... 171 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.51890.txt",
 "offset": 11,
 "limit": 150,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#\|Table" paper/*.txt | cut -c1-200
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '243,282p;455,552p' paper/*.txt; sed -n 283,454p paper/*.txt | grep -v '^$' | paste -sd'|'
```

Result: not kept, because it reads the paper's text.

**Agent**

The numbers, sources and paragraph references match the paper. I found a few gaps in the shared definitions and three criteria, which I'm fixing now.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/blackwell-2020.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""#   show which one the authors used.
""","""#   show which one the authors used. The selection applies to every claim on the tone recordings,
#   whether or not its criterion names UNITS, since the Methods exclude the other units "from the
#   analysis".
""")
r("""# ABSENCE. Judged on the paper's TEST alone, with reading (a), and (i), of every shared method:
""","""# ABSENCE. Judged on the paper's TEST alone, with reading (a), and (i), of every shared method,
#   except UNITS, where the reading that comes closer to the counts of Table 1 is used:
""")
r("""SPONT (20 ms window) and MAGNITUDE
    in the Cdh23-ArchT cohort (205 units, Table 1) at the three laser onsets, judged as ABSENCE. The
    Figure 3B""","""SPONT (20 ms window) at
    -100 and -20 ms and MAGNITUDE at the three laser onsets, in the Cdh23-ArchT cohort (205 units,
    Table 1), judged as ABSENCE. At +8 ms the laser starts after the SPONT window, so SPONT there is
    shown only, as in fig3a-chr2-spontaneous-increase. The Figure 3B""")
r("""rates averaged over all frequencies, before the tone and in the 75 ms after it, laser ON
    against OFF.""","""rates averaged over all frequencies, in the 20 ms before the tone and the 75 ms after it,
    laser ON against OFF. The legend names no windows; these are the Methods' windows for the feedback
    cohorts.""")
r("""compared as that reading assigns them. The outcome""","""compared as that reading assigns them. The paper prints nothing for -20 ms; it is shown only.
    The outcome""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-25
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, UNITS. Now says the selection applies to every claim on the tone recordings. The sparseness, linear fit and best frequency criteria did not name it, while Methods, Unit selection, exclude the other units from the analysis.
  - Header, ABSENCE. It fixed reading (a) of every shared method, while UNITS says the counts of Table 1 decide between its readings. UNITS is now excepted and follows Table 1.
  - fig3b-archt-tones-no-effect. SPONT was to be tested at all three onsets. At +8 ms the laser starts after the 20 ms window before the tone, so a test there cannot bear on the claim. It is now judged at -100 and -20 ms, the onsets the Methods name for that window, and +8 ms is shown only.
  - fig3s2-ac-example-units. The window before the tone was not given. It is now the Methods' 20 ms for the feedback cohorts, and the criterion says the legend names no windows.
  - fig6c-top7-tone-evoked-response. Now says that the paper prints nothing for -20 ms, which is shown only.
  - Open. The deposited code was not read, as readers may not open the dataset. It may settle the readings left open (the standard deviation in UNITS and SUBSETS, the ranking of TOP7, the rate and amplitudes in SPARSENESS, the laser-alone and click windows, the STRF settings).
  - Open. No PDF was available, so values drawn only in figures (group sizes, p-values that are not significant) could not be checked.
  - Open. The paper contradicts itself on the direction in Figure 6C, on the means of the matched-rate analysis (Results, paragraph 9, against Figure 5A), on the mean change in noise correlation for tones, and on the number of awake PV-ChR2 units in IC (57 or 85). The criteria name each and the text does not settle them.
  - Open. The bounds for "little" in fig2d-archt-laser-alone-little-change (0.7 Hz) and fig4b-archt-sparseness-little-effect (0.04 of the OFF value) are readings of the paper's own numbers, not criteria the paper states.
"""
open(p,'w').write(s)
E
python $TMPDIR/e.py; python tools/claims_check.py claims/blackwell-2020.yaml paper/*.txt; grep -n -i "rather\|—" claims/blackwell-2020.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/blackwell-2020.yaml'));print(d['checks'][0]['date'],all(isinstance(c,str) for c in d['checks'][0]['changes']))"; git status --short; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/blackwell-2020.yaml: 49 claims, 49 quotes, 60 statistical values, 0 problems`. I ran it before and after the edits.

I compared all 49 claims with the full text. The statements, sources, statistics, expected values and tolerances match the paper. Each main finding has a claim, and none comes from outside this paper. No expected value, statement, quote or claim id was changed.

**Changes**
- **Header, `UNITS`:** it now says the unit selection applies to every claim on the tone recordings. The sparseness, linear fit and best frequency criteria did not name it, but the Methods exclude the other units from the analysis.
- **Header, `ABSENCE`:** it fixed reading (a) of every shared method, while `UNITS` lets the Table 1 counts decide its reading. `UNITS` is now an exception and follows Table 1.
- **`fig3b-archt-tones-no-effect`:** spontaneous rate is now judged at -100 and -20 ms only. At +8 ms the laser starts after the spontaneous window, so that onset is shown only.
- **`fig3s2-ac-example-units`:** the window before the tone was missing. It is now the Methods' 20 ms, and the criterion notes that the legend names no windows.
- **`fig6c-top7-tone-evoked-response`:** it now notes that the paper prints nothing for -20 ms, which is shown only.

**Still open**
- **Code not read:** the paper's code is inside the Dryad record, which readers may not open. It may settle several open readings:
  - the standard deviation used in `UNITS` and `SUBSETS`
  - how the top 7 frequencies are ranked
  - the sparseness details
  - the laser-alone and click windows
  - the STRF (receptive field) settings
- **No PDF:** values drawn only in figures could not be checked.
- **Contradictions in the paper:** the criteria name each of these, but the text does not settle them:
  - the direction of the change in Figure 6C
  - the matched-rate means against Figure 5A
  - the mean change in noise correlation for tones
  - 57 or 85 awake PV-ChR2 units in IC
- **Bounds for "little":** the limits in `fig2d-archt-laser-alone-little-change` and `fig4b-archt-sparseness-little-effect` are inferred from the paper's numbers, not stated by it.

**Ready:** yes. The `checks` entry is recorded with `ready: true`, and nothing was committed or pushed.

## End of run

9 turns, 1 minutes, $1.10 at API prices, result: success.
