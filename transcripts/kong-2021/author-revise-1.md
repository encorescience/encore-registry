# kong-2021 · author-revise-1 · run 51854549444

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git status --short; git diff | head -80; ls -R entries/kong-2021 transcripts/kong-2021 questions paper | head -80; cat transcripts/kong-2021/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5bbac466-1b38-4730-87bc-604e67174d4b/tool-results/bf8wh4mlz.txt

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
Fri Dec 25 22:18:45 UTC 2026
 M tools/build_site.py
 M tools/site_assets/app.css
 M tools/site_assets/list.js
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
?? scripts
diff --git a/tools/build_site.py b/tools/build_site.py
index f0005672..19f971e8 100644
--- a/tools/build_site.py
+++ b/tools/build_site.py
@@ -18,8 +18,9 @@ entries/ and transcripts/, and writes:
[... 247 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 35,330p docs/protocol.md
```

```
transcript and final report are kept in
[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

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
[... 276 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,700p docs/protocol.md
```

```
- When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
[... 351 more lines not kept]
```

**Agent calls Bash**

```bash
wc entries/kong-2021/*; cat entries/kong-2021/kong.py; ls questions/kong* claims/kong*; ls data* 2>/dev/null; cat questions/kong-2021.yaml questions/README.md
```

```
Exit code 1
    73    811   4962 entries/kong-2021/README.md
    22    135    991 entries/kong-2021/entry.yaml
   402   2625  20707 entries/kong-2021/kong.py
  1954  11619  98606 entries/kong-2021/reproduce_kong_2021.ipynb
     6      6     51 entries/kong-2021/requirements.in
   842   1702  67379 entries/kong-2021/requirements.lock.txt
  3299  16898 192696 total
"""Loading and measures for the BA-dHPC recordings of Kong et al. (2021), Dryad 2z34tmpn0.

Kong, Kim, Park, Zweifel, Huh, Cho & Kim (2021), eLife, doi:10.7554/elife.72040.

The dataset holds processed Excel tables: one row per place cell, 500 ms rate histograms of the BA
cells, and cross-correlograms (CCs) exported from NeuroExplorer. It holds no spike times and no
tracking, so nothing upstream of these tables can be recomputed. Dryad gives files only to holders of
a token, so the registry places the pinned version in a directory of the runner (docs/archives/dryad.md,
"Staged, not streamed"), and the files are read there, in place, into memory.

Where the parameters come from (claims/kong-2021.yaml, header, unless another source is named):

[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 88,262p entries/kong-2021/kong.py
```

```
return float(x) if isinstance(x, (int, float)) and not isinstance(x, bool) else np.nan


def cell_id(name: str) -> str:
    """'RT_HAB1_071615_TT3_1_tt_4' -> 'HAB1_071615_TT3_1_tt_04'. '_AMG2' and '_ANG' are typing slips."""
    name = name.replace("_AMG2", "2_AMG").replace("_ANG", "_AMG")
    m = re.search(r"(HA[BL]\d+_\d+_TT\d+_\d+)_tt_(\d+)", name)
    return f"{m.group(1)}_tt_{int(m.group(2)):02d}" if m else name


def rat(cell: str) -> str:
    return re.match(r"[A-Za-z]+\d*", cell).group(0)


# --- place cells -----------------------------------------------------------------------------------

def cell_type(x) -> np.ndarray:
    return np.where(x <= NEST_MAX, "nest", np.where(x <= PROXIMAL_MAX, "proximal", "distal"))


[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/kong-2021-01.yaml | head -c 45000; wc attempts/kong-2021-01.yaml; ls executed /tmp/dryad/2z34tmpn0/142139; ls -la executed/kong-2021
```

```
<persisted-output>
Output too large (44.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5bbac466-1b38-4730-87bc-604e67174d4b/tool-results/bgqytn031.txt

Preview (first 2KB):
schema_version: 3
id: kong-2021-01
datasets:
- archive: dryad
  id: 2z34tmpn0
  version: '142139'
  doi: 10.5061/dryad.2z34tmpn0
  relation: primary
paper: doi:10.7554/elife.72040
date: 2026-12-25
entry: kong-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
wc claims/kong-2021.yaml; sed -n 1,420p claims/kong-2021.yaml
```

```
1237 11742 76624 claims/kong-2021.yaml
# Claims for Kong, Kim, Park, Zweifel, Huh, Cho & Kim (2021), eLife, doi:10.7554/elife.72040.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dataset's data or
# files. The dataset (Dryad 2z34tmpn0) was known only by the title the paper's reference gives it,
# "BA-dHPC simultaneous recording", which points to the recordings of Figures 1 and 2.
#
# Text read: the version of record, JATS XML from PubMed Central (PMC8500711) flattened to text, with
# the main text, the Methods, Appendix 1 and all figure, figure supplement and appendix legends. No
# PDF was supplied, so no figure was seen and values shown only in a plot are not recorded here.
# Supplementary file 1 (tables 1A to 1F) was NOT supplied; only its captions are in the text. The
# findings below are stated, with their p-values, in the main text and legends, so they do not need
# it. Table 1F names the test behind each p-value, so the test is open wherever a legend does not
# name it (T1 to T4 below). Tables 1B to 1D hold the place cells' firing properties, of which no
# claim is made, and 1E the coordinates.
#
# Code read, both linked by the paper. (1) KimLab-UW/Crosscorrelation, commit f016d43 (program.py,
# dialog.py, window.py): reads a NeuroExplorer export of cross-correlograms and selects pairs by
# firing rate, peak Z-score and peak position. Its built-in example uses Z > 3 and a peak position
# between -0.1 and 0.1 s, keeps pairs whose two cells each fire at 0.1 Hz or more in the session
[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,400p attempts/kong-2021-01.yaml
```

```
assumed: true
- claim: fig1e-presurge-synchrony
  outcome: reproduced
  notebook: reproduce_kong_2021.ipynb
  output: claim:fig1e-presurge-synchrony
  measured:
  - 75
  - 11.6
  notes: 75 of 644 eligible pairs (11.6%). Of these, 7 (9.3%, bound 9.6%) are also synchronous after the
    surge and 5 (6.7%, bound 40%) before the pellet. The deposit lists 80 pairs. The first bound is close,
    as 8 pairs in place of 7 would exceed it. With Z from all bins, 107 pairs (16.6%), outside tolerance.
    Part of the contrast follows from selecting the pairs on the pre-surge epoch.
  deviations:
  - Assumption. The Methods (Cross-correlation) say "Z-scores were calculated by the mean and standard
    deviation of the corrected CC" and not over which bins. The Peak Z-score exported by NeuroExplorer
    (from its Background Mean and Stdev) is taken, because the paper's program (KimLab-UW/Crosscorrelation,
    commit f016d43, program.py) selects pairs on that column. The mean and SD of all 100 bins is shown
    as the other reading.
  - Pairs with one of the eight BA interneurons are left out, from "only pyramidal neurons were included
    in the further analyses" (Methods, Classification of BA units). Counts with them are shown.
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 400,760p attempts/kong-2021-01.yaml; ls executed; ls -la executed/kong-2021 /tmp/dryad/2z34tmpn0/142139; cat entries/kong-2021/README.md entries/kong-2021/entry.yaml
```

```
<persisted-output>
Output too large (30.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5bbac466-1b38-4730-87bc-604e67174d4b/tool-results/b2lgzn5nw.txt

Preview (first 2KB):
    claim. No other selection finds a difference.
  deviations:
  - Assumption. The Methods (Cross-correlation) say "Z-scores were calculated by the mean and standard
    deviation of the corrected CC" and not over which bins. The Peak Z-score exported by NeuroExplorer
    (from its Background Mean and Stdev) is taken, because the paper's program (KimLab-UW/Crosscorrelation,
    commit f016d43, program.py) selects pairs on that column. The mean and SD of all 100 bins is shown
    as the other reading.
  - Assumption. Rate rule O4a is taken, as the Results ("the average firing rate during each epoch") and
    the paper's program have it. O4b and O4c are shown.
  - A place cell counts once per group over the epochs tested, from "the cell was counted only once" (Results,
    BA and dHPC cell heterogeneity), and in both groups when paired with both (O6a). The other readings
    are shown.
  - BA classes are the deposit's labels. Classes computed from the deposited rates by M4 are shown as
    a variant.
  - The place maps and tracking are not deposited, so Z' and the peak positions are the deposited values.
    The readings O1 to O3 of map making (pixel size, smoothing, bits per second or per spike, pixels left
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 262,300p entries/kong-2021/kong.py; mkdir -p $TMPDIR; cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"=== [{i}] {c['cell_type']} {c['metadata'].get('tags','')} {c.get('id')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback','')
        print('--- out'); print(''.join(t)[:int(sys.argv[2])])
E
python3 $TMPDIR/dump.py entries/kong-2021/reproduce_kong_2021.ipynb 0 > $TMPDIR/src.txt; wc $TMPDIR/src.txt; head -c 28000 $TMPDIR/src.txt
```

```
"""The synchronous pairs of an epoch (M5), or, with `lists`, those the deposit lists for it."""
    d = cc[epoch]
    if lists is not None:
        out = d.loc[list(dict.fromkeys(k for k in lists[epoch] if k in d.index))].copy()
    else:
        out = d[eligible(cc, rule, epoch) & ~d.ba.isin(exclude_ba) & (d[z] > Z_MIN)
                & (d.lag.abs() <= WINDOW_S)].copy()
    out["lead"] = np.where(out.lag < 0, "dHPC", "BA")
    out["epoch"] = epoch
    return out


def hpc_histograms() -> dict[str, np.ndarray]:
    """500 ms rates of the dHPC cells around the robot activation, from BA-dHPC_firing_rates.xlsx,
    first copy of each cell. The sheets label no bin; HPC_BINS is the alignment the CC rates confirm."""
    out = {}
    for name in ("Pre-surge_dHPC", "Post-surge_dHPC"):
        s = sheet("BA-dHPC_firing_rates", name)
        for i, r in enumerate(s):
            for j, x in enumerate(r):
[... 461 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
s=open(os.environ['TMPDIR']+'/src.txt').read()
i=s.index("=== [24]")
print(s[i:i+27000])
E
```

```
=== [24] code ['claim:figs1def-pellet-pairs', 'claim:fig1eg-directionality', 'claim:figs1i-direction-proportions'] c022
rows = []
for name, p in pairs.items():
    if name == "BA classes from rates":
        continue
    k = {e: set(p[e].index) for e in p}
    lead = {e: p[e].lead.value_counts() for e in SURGE}
    t = [[lead[e]["dHPC"], lead[e]["BA"]] for e in SURGE]
    surge, pellet = k["pre-surge"] | k["post-surge"], k["pre-pellet"] | k["post-pellet"]
    rows.append({"selection": name, "pre-pellet": len(k["pre-pellet"]), "post-pellet": len(k["post-pellet"]), "either pellet": len(pellet),
                 "pellet and surge": len(pellet & surge), "pre dHPC>BA": t[0][0], "pre BA>dHPC": t[0][1], "post dHPC>BA": t[1][0], "post BA>dHPC": t[1][1],
                 "% dHPC-led pre": 100 * t[0][0] / sum(t[0]), "% dHPC-led post": 100 * t[1][0] / sum(t[1]),
                 "chi2 p": stats.chi2_contingency(t, correction=False).pvalue, "p, Yates": stats.chi2_contingency(t).pvalue})
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("Paper: 99, 80, 175, 29; 40, 40, 59, 71; tolerances 9.9, 8, 17.5, 2.9; 4, 4, 5.9, 7.1.")
print("Main selection, direction by rat:")
s = pd.concat([main[e] for e in SURGE])
print(pd.crosstab([s.epoch, s.lead], s.hpc.map(kong.rat)).to_string())
=== [25] markdown  c0230
**Result: figs1def-pellet-pairs reproduced (rests on an assumption).** 98, 82, 176 and 31 pairs, all within
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
s=open(os.environ['TMPDIR']+'/src.txt').read()
i=s.index("=== [24]")
print(s[i+27000:])
E
```

```
rs-after-surge partially reproduced (rests on an assumption).** Both directions have more pairs
after the surge (37 to 58, p = 0.031, and 38 to 74, p = 0.001), and distal-led Robot pairs do not (5 to 6,
p = 0.76). Robot-led distal pairs go from 1 to 6, p = 0.059. Relative to the eligible pairs, whose number also
rises, none of the four increases is significant.
=== [61] markdown  c0472
**Result: figs2-4d-only-distal-reduced reproduced (rests on an assumption).** 0.221 for distal against 0.454 for nest and
proximal cells, p = 0.022, between the pre-robot and robot sessions. Between the pre- and post-robot sessions
p = 0.96. With rate rule O4b the first comparison gives p = 0.29.
=== [62] markdown  c048
## Firing rates and peak times (Figure 2I, 2J and Figure 2-figure supplement 4)

> BA and dHPC cells had no time-locked response to the robot activation, and their peak response latencies after
> the surge did not overlap, especially between Robot cells and distal cells.

> Among place cells synchronous with Robot cells, distal cells did not fire at different rates from nest and
> proximal cells, before or after the surge.

> Robot cells synchronous with distal cells and those synchronous with nest or proximal cells fired at similar
> rates.

[... 332 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 410,600p attempts/kong-2021-01.yaml
```

```
BA and dHPC cell heterogeneity), and in both groups when paired with both (O6a). The other readings
    are shown.
  - BA classes are the deposit's labels. Classes computed from the deposited rates by M4 are shown as
    a variant.
  - The place maps and tracking are not deposited, so Z' and the peak positions are the deposited values.
    The readings O1 to O3 of map making (pixel size, smoothing, bits per second or per spike, pixels left
    out) could not be run.
  assumed: true
- claim: figs2-3c-residual-remapping
  outcome: reproduced
  notebook: reproduce_kong_2021.ipynb
  output: claim:figs2-3c-residual-remapping
  notes: Question for the paper's authors, given in the findings. Pre- against post-robot Z', distal cells
    of post-surge pairs, 12 Robot-paired against 17, 0.509 against 0.844, t-test p = 0.0100 (Mann-Whitney
    0.0139, two-way ANOVA with Bonferroni 0.025). Pre-surge pairs, 0.589 against 0.731, p = 0.42. The
    deposited lists agree (p = 0.019 and 0.55). The post-surge effect is not significant with Z from all
    bins (p = 0.058), with rate rule O4b (0.072) or O4c (0.20), or with BA classes from the rates (0.93).
    The other reading of the legend, distal against nest + proximal cells, gives p = 0.55 and 0.79.
  deviations:
  - Assumption. The Methods (Cross-correlation) say "Z-scores were calculated by the mean and standard
[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 600,800p attempts/kong-2021-01.yaml; ls executed; ls -la executed/kong-2021 /tmp/dryad/2z34tmpn0/142139; cat entries/kong-2021/README.md entries/kong-2021/entry.yaml; cat /tmp/dryad/2z34tmpn0/142139/README*
```

```
- Assumption. The Methods (Cross-correlation) say "Z-scores were calculated by the mean and standard
    deviation of the corrected CC" and not over which bins. The Peak Z-score exported by NeuroExplorer
    (from its Background Mean and Stdev) is taken, because the paper's program (KimLab-UW/Crosscorrelation,
    commit f016d43, program.py) selects pairs on that column. The mean and SD of all 100 bins is shown
    as the other reading.
  - Assumption. Rate rule O4a (both cells above 0.1 Hz in the epoch tested) is the main reading. O4b and
    O4c are shown.
  - BA classes are the deposit's labels. Classes computed from the deposited rates by M4 are shown as
    a variant.
  - The pairs of the second comparison are those synchronous in the post-surge epoch, as the Results say.
  assumed: true
- claim: fig3b-photostimulation-responses
  outcome: blocked
  blocked_by: data_missing
  notes: The optrode recordings of Figure 3 are not in the deposit.
- claim: fig3j-ba-stimulation-delays-foraging
  outcome: blocked
  blocked_by: data_missing
  notes: The behaviour of the ChR2 and EYFP rats of Figure 3 is not in the deposit.
- claim: fig3j-no-difference-without-light
[... 442 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 800,1000p attempts/kong-2021-01.yaml
```

```
deviations:
  - The relative speeds are the deposit's. The speeds and tracking they come from are not deposited, so
    their formula was not checked.
  - The deposit's speed sheet has 317 of the 319 cells.
findings:
- kind: data_missing
  severity: major
  statement: The deposit holds processed tables of the simultaneous recording and the place cell tables
    of the stimulation experiment. It has no spike times, tracking, place maps, field potentials, trial
    events or behaviour, nothing of Figure 3, and of Appendix 1 only the relative speeds. Nineteen of
    the 55 claims cannot be tested, and no published step before the tables can be repeated.
  notebook: reproduce_kong_2021.ipynb
  output: finding-data-missing
- kind: metadata_insufficient
  severity: major
  statement: The five class sheets of BA_simultaneous_results.xlsx (Robot+pellet, Robot, Pellet, Nestin,
    No response) mix two scales with nothing marking which is which. Of 774 cell-sessions, 471 are Z-scores
    against the baseline, 287 are firing rates in Hz and 16 are neither. In 124 of the 287 the baseline
    varies, so a Z-score could have been given.
  notebook: reproduce_kong_2021.ipynb
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^- id:" claims/kong-2021.yaml | sed -n 11,60p; awk '/id: fig2d-place-cell-types/,/id: figs2-4eh/' claims/kong-2021.yaml | grep -v "^  - \|quote" | awk '/^- id|criterion:/{p=1} /^  depends_on|^  statement/{p=0} p' ; awk '/id: figs2-4eh/,/id: fig3b/' claims/kong-2021.yaml; awk '/id: fig4c-/,/id: fig4d-/' claims/kong-2021.yaml; tail -40 claims/kong-2021.yaml
```

```
380:- id: fig2b-ba-cell-types
412:- id: figs2-1c-robot-cells-sustained
425:- id: fig2d-place-cell-types
450:- id: fig2d-distal-correlation-lower
468:- id: fig2d-distal-peak-distance-higher
486:- id: fig2d-nest-proximal-similar
498:- id: fig2e-stability-falls-with-distance
528:- id: figs2-2b-robot-post-gradient
554:- id: figs2-2c-pre-post-gradient
581:- id: figs2-2d-theta-distal
592:- id: fig2f-gradient-only-with-robot-cells
624:- id: fig2gh-distal-robot-paired-remap
643:- id: fig2gh-nest-proximal-unaffected
660:- id: figs2-3c-residual-remapping
680:- id: figs2-3d-both-directions-remap
702:- id: figs2-3e-more-pairs-after-surge
736:- id: figs2-4ab-peak-times-differ
756:- id: fig2i-place-cell-rates-similar
770:- id: fig2j-robot-cell-rates-similar
782:- id: figs2-4c-robot-cells-fire-more
[... 201 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/kong-2021/reproduce_kong_2021.ipynb 100000 | awk '/^=== /{h=$0;p=0} /^--- out/{print h;p=1} p' > $TMPDIR/out.txt; wc $TMPDIR/out.txt; head -c 29000 $TMPDIR/out.txt
```

```
1076 11823 94324 /tmp/claude-1001/out.txt
=== [1] code  c002
--- out
loaded Dryad 2z34tmpn0, version 142139, in 25 s
                                 file    bytes                                                           sha256
            BA-dHPC_firing_rates.xlsx   152778 4f5dee6e285bff9fceaf27d54c6119e670456f7d0be45183388686368ae44568
         BA_simultaneous_results.xlsx   264809 b39bb79d5e83e6d9b2f963d673a04f5a02b81601e842040ec03233e346db7cc1
       Cross-correlation_BA-dHPC.xlsx  9052810 55abded154745900bf2692e95b39da2d1108189cd816a935abdb05fa10f9231f
Cross-correlation_BA-dHPC_pellet.xlsx 11212624 7f184489621075d1f36fb9467c66f0bfc5cae88840aea5745ff2884fc9a294ce
           OptoBA_dHPC_recording.xlsx   163688 f145b5b37442e3c83aa29e96746e33662342bd0c3db97c7984f97473c8089ede
         README_BA-dHPC-recording.txt     8048 28f2cb3970b2fafe5bd8b20bbed0efbc98b82707ecdd00ad0fc649d01134745b
       dHPC_simultaneous_results.xlsx   162976 d641de3ef1c06ba9728325c6b1928c5467e08fdbab940e7a3a471b73269c8a1b

=== [3] code ['sanity'] c004
--- out
Sheets of each workbook:
  BA-dHPC_firing_rates.xlsx ['Pre-surge_dHPC', 'Pre-surge_BA', 'Post-surge_dHPC', 'Post-surge_BA']
  BA_simultaneous_results.xlsx ['Three sessions-Firing rates', 'Cell classification', 'Robot+pellet', 'Robot', 'Pellet', 'Nestin', 'No response']
  Cross-correlation_BA-dHPC.xlsx ['Pre-surge_Robot+Pellet', 'Post-surge_Robot+Pellet', 'CC_PeakZ_pre-surge', 'CC_PeakZ_post-surge', 'Final CC list', 'Z-score', 'Pre-Surge_peak', 'Post-surge_peak']
  Cross-correlation_BA-dHPC_pellet.xlsx ['Pre-pellet_CC', 'Post-pellet_CC', 'Final CC list for pellet']
[... 387 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/out.txt | head -c 29000
```

```
19  0.2808 3.420000e-07 0.00 to 49.00  0.279, p 9.8e-06  0.214, p 0.13 0.674, p 0.0016
deposited distance      1_2 319  0.2594 2.660000e-06 0.00 to 49.37    0.264, p 3e-05  0.173, p 0.23  0.642, p 0.003

Sessions 2_3. Paper: r = -0.1755 (0.018) and 0.11 (0.011)
           measure sessions   n       r      p         range    HAB20 (n 244)    HAB1 (n 51)  HAB21 (n 19)
                Z'      2_3 319 -0.1771 0.0015  0.00 to 1.63 -0.202, p 0.0015 -0.247, p 0.08 0.037, p 0.88
  distance along x      2_3 319  0.1274 0.0229 0.00 to 50.00   0.142, p 0.026   0.075, p 0.6 0.261, p 0.28
deposited distance      2_3 319  0.1109 0.0477 0.00 to 50.49    0.132, p 0.04  0.040, p 0.78 0.244, p 0.31

Sessions 1_3. Paper: r = 0.05898, p = 0.2929, and 0.2239 (0.022)
           measure sessions   n      r            p         range    HAB20 (n 244)   HAB1 (n 51)   HAB21 (n 19)
                Z'      1_3 319 0.0582 3.000000e-01  0.00 to 1.68    0.027, p 0.68 0.136, p 0.34  0.195, p 0.42
  distance along x      1_3 319 0.2764 5.280000e-07 0.00 to 53.00 0.275, p 1.3e-05 0.170, p 0.23 0.487, p 0.034
deposited distance      1_3 319 0.2240 5.430000e-05 0.00 to 54.08 0.224, p 0.00042 0.102, p 0.48 0.473, p 0.041


=== [43] code  c036
--- out
Robot (Figure 2E), Z': x 1 to 55, y 0.00 to 2.00; all points are inside the axes
Robot (Figure 2E), distance along x: x 1 to 55, y 0.00 to 49.00; all points are inside the axes
[... 243 more lines not kept]
```

**Agent calls Bash**

```bash
ls entries attempts docs docs/agents transcripts/kong-2021; grep -rln "verifications:" attempts | head; grep -n "verifications" -A60 docs/*.json schema*/* tools/*.py 2>/dev/null | grep -i -n "agrees\|response\|round\|reviewed\|findings" | head -40
```

```
attempts:
adams-2017-01.yaml
aimon-2019-01.yaml
alasfour-2024-01.yaml
allen-2026-01.yaml
alonso-2020-01.yaml
alvarez-estevez-2022-01.yaml
amjad-2025-01.yaml
amjad-2025-02.yaml
andreassen-2022-01.yaml
andrews-2024-01.yaml
arbabi-2023-01.yaml
arbabi-2023-02.yaml
armstrong-2026-01.yaml
arsenault-2019-01.yaml
asari-2009-01.yaml
asari-2009-02.yaml
ashworth-2025-01.yaml
athalye-2023-01.yaml
azcorra-2023-01.yaml
[... 1245 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 385,500p schemas/attempt.schema.json; cat docs/agents/author-revise.md; f=attempts/wimmer-2023-01.yaml; grep -n "^verifications" -A45 $f; sed -n 370,440p tools/entry.py; python3 -c "
import yaml,glob
for f in sorted(glob.glob('attempts/*.yaml'))[:60]:
    d=yaml.safe_load(open(f))
    if d['provenance'].get('agent',{}).get('protocol')=='pilot-20' and d.get('verifications'): print(f, yaml.dump(d['verifications'],width=150)[:3500]); break
"
```

```
"properties": {
                "deviations": {
                  "minItems": 1
                },
                "outcome": {
                  "not": {
                    "const": "blocked"
                  }
                }
              }
            }
          }
        ]
      }
    },
    "verifications": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
[... 261 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57900 $TMPDIR/out.txt | head -c 29500
```

```
56 / 72     0.014  0.905
                 main   BA>dHPC          all   38    74    11.571  0.001           644 / 944     2.194  0.139
                 main   BA>dHPC Robot-distal    1     6     3.571  0.059             56 / 72     2.612  0.106
           Z all bins   dHPC>BA          all   55    67     1.180  0.277           644 / 944     1.124  0.289
           Z all bins   dHPC>BA Robot-distal    5     5     0.000  1.000             56 / 72     0.172  0.678
           Z all bins   BA>dHPC          all   52    78     5.200  0.023           644 / 944     0.018  0.893
           Z all bins   BA>dHPC Robot-distal    2     4     0.667  0.414             56 / 72     0.278  0.598
            rates O4b   dHPC>BA          all   34    36     0.057  0.811           494 / 494     0.062  0.804
            rates O4b   dHPC>BA Robot-distal    4     2     0.667  0.414             49 / 49     0.710  0.399
            rates O4b   BA>dHPC          all   33    39     0.500  0.480           494 / 494     0.539  0.463
            rates O4b   BA>dHPC Robot-distal    1     5     2.667  0.102             49 / 49     2.841  0.092
            rates O4c   dHPC>BA          all   17    18     0.029  0.866           250 / 250     0.031  0.861
            rates O4c   dHPC>BA Robot-distal    2     1     0.333  0.564             18 / 18     0.364  0.546
            rates O4c   BA>dHPC          all   13    19     1.125  0.289           250 / 250     1.202  0.273
            rates O4c   BA>dHPC Robot-distal    0     1     1.000  0.317             18 / 18     1.029  0.310
      deposited lists   dHPC>BA          all   40    58     3.306  0.069           644 / 944     0.003  0.956
      deposited lists   dHPC>BA Robot-distal    5     6     0.091  0.763             56 / 72     0.014  0.905
      deposited lists   BA>dHPC          all   40    72     9.143  0.002           644 / 944     1.171  0.279
      deposited lists   BA>dHPC Robot-distal    1     5     2.667  0.102             56 / 72     1.876  0
[... 297 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +87400 $TMPDIR/out.txt; grep -n -i "z-score\|z score\|normaliz\|once\|Kolmogorov\|2015" paper/*.txt | cut -c1-900
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i -o ".\{250\}\(Prism\|SPSS\|Kolmogorov\|GraphPad\|statistica\|corrected CC\|pixel\|unsupervised\).\{350\}" paper/*.txt; grep -n -i "Statistical analys" -A6 paper/*.txt | cut -c1-2500; grep -n -i -o ".\{400\}counted only once.\{300\}" paper/*.txt; grep -n -i "x-axis\|25 cm" paper/*.txt | cut -c1-1200
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -d executed/kong-2021/.venv/bin/python; cat > $TMPDIR/ex.py <<'E'
import sys; sys.path.insert(0,'entries/kong-2021')
import kong, numpy as np, pandas as pd, pickle, os
pd.set_option("display.width",220); pd.set_option("display.max_columns",40)
cc,bins={},{}
for e in kong.EPOCHS: cc[e],bins[e]=kong.correlograms(e)
pickle.dump((cc,bins),open(os.environ['TMPDIR']+'/cc.pkl','wb'))
for n in ['CC_PeakZ_pre-surge','CC_PeakZ_post-surge','Z-score','Pre-surge_Robot+Pellet']:
    s=kong.sheet('Cross-correlation_BA-dHPC',n)
    print('#####',n,len(s),max(len(r) for r in s))
    for r in s[:4]: print([str(x)[:45] for x in r[:8]])
    for i,r in enumerate(s):
        if isinstance(r[0],str): print(i,[str(x)[:40] for x in r[:5]])
E
executed/kong-2021/.venv/bin/python $TMPDIR/ex.py | cut -c1-260 | head -150; date -u
```

```
executed/kong-2021/.venv/bin/python
##### CC_PeakZ_pre-surge 401 81
['Pre-surge', 'None', 'None', 'None', 'None', 'None', 'None', 'None']
['Bin Left', 'HAB20_020818_TT5_1_tt_05 vs. PR_HAB20_020818_', 'HAB20_022218_TT1_1_tt_08 vs. RT_HAB20_022218_', 'D_HAB20_020118_TT4_1_tt_13 vs. NP_HAB20_02011', 'HAB20_020518_TT4_1_tt_18 vs. HAB20_020518_TT1', 'D_HAB21_020818_TT1_1_tt_04 vs. HAB21_020818_T', 'H
['-0.5', '-0.901961', '2.884615', '-0.20202', '0', '0', '0.739958', '-0.877883']
['-0.49', '-1.098039', '2.884615', '-0.40404', '0', '0', '-0.035236', '-0.117925']
0 ['Pre-surge', 'None', 'None', 'None', 'None']
1 ['Bin Left', 'HAB20_020818_TT5_1_tt_05 vs. PR_HAB20_02', 'HAB20_022218_TT1_1_tt_08 vs. RT_HAB20_02', 'D_HAB20_020118_TT4_1_tt_13 vs. NP_HAB20_', 'HAB20_020518_TT4_1_tt_18 vs. HAB20_02051']
103 ['NumRefEvents', '765', '26', '45', '15']
104 ['Mean Freq.(BA)>0.1', '30.6', '0.8666666666666667', '1.6363636363636365', '0.6666666666666666']
105 ['YMin', '-2.679739', '-1.923077', '-1.414141', '-2.962963']
106 ['YMax', '0.20915', '7.051282', '4.242424', '12.592593']
107 ['Spikes', '109', '12', '11', '18']
108 ['Filter Length', '25', '30', '27.5', '22.5']
109 ['Mean Freq.(HP)>0.1', '4.36', '0.4', '0.4', '0.8']
110 ['Mean Hist.', '-1.203529', '0.371795', '0.032323', '0.125926']
111 ['St. Dev. Hist.', '0.643721', '1.773001', '0.980368', '2.193492']
112 ['St. Err. Mean Hist.', '0.064372', '0.1773', '0.098037', '0.219349']
113 ['Conf. Low', '-2.14016', '-8.089061', '-4.566224', '-11.44813']
114 ['Conf. High', '2.14016', '8.089061', '4.566224', '11.44813']
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/z.py <<'E'
import sys; sys.path.insert(0,'entries/kong-2021')
import kong, numpy as np
f=lambda v:np.array([kong.number(x) for x in v],float)
for n in ['Pre-surge_Robot+Pellet','Post-surge_Robot+Pellet']:
    s=kong.sheet('Cross-correlation_BA-dHPC',n); W=max(len(r) for r in s)
    print('#####',n,len(s),W)
    for i in (0,1,2,134,135,136): print(i,[str(x)[:30] for x in s[i]])
    starts=[i for i,r in enumerate(s) if any(isinstance(x,str) and x=='Bin Left' for x in r)]
    print(starts)
    for st in starts:
        bl=[j for j,x in enumerate(s[st]) if x=='Bin Left']; print(st,bl)
        lab={s[i][0]:i for i in range(st+101,min(st+134,len(s))) if isinstance(s[i][0],str)}
        cols=[j for j,x in enumerate(s[st]) if isinstance(x,str) and ' vs' in x]
        half=len(cols)//2
        for a,b in list(zip(cols[:half],cols[half:])):
            x=f([s[i][a] for i in range(st+1,st+101)]); z=f([s[i][b] for i in range(st+1,st+101)])
            bm,bs=(kong.number(s[lab[k]][a]) for k in ('Background Mean','Background Stdev'))
            with np.errstate(all='ignore'):
                r=[np.nanmax(abs(z-(x-m)/sd)) for m,sd in ((bm,bs),(x.mean(),x.std(ddof=1)),(x.mean(),x.std()))]
                sl=np.polyfit(x,z,1) if np.isfinite(x+z).all() and x.std()>0 else None
            print(a,b,s[st][a]==s[st][b],'err bg/all1/all0',np.round(r,4),'implied mean,sd',None if sl is None or abs(sl[0])<1e-9 else np.round([-sl[1]/sl[0],1/sl[0]],4),'bg',bm,bs,'all',round(x.mean(),4),round(x.std(ddof=1),4))
s=kong.sheet('Cross-correlation_BA-dHPC','Z-score'); print('## Z-score',len(s))
for r in s[:12]: print([str(x)[:45] for x in r])
E
cat > $TMPDIR/ex2.py <<'E'
import sys; sys.path.insert(0,'entries/kong-2021')
import kong, numpy as np, pandas as pd, pickle, os
pd.set_option("display.width",230); pd.set_option("display.max_columns",40)
cc,bins=pickle.load(open(os.environ['TMPDIR']+'/cc.pkl','rb'))
ba,_=kong.ba_cells(); inter=set(ba.index[ba['class']=='interneuron'])
for e in cc:
    d=cc[e]; ok=d.peak_position.notna(); dif=(d.peak_position-d.lag).abs()>0.0051
    el=kong.eligible(cc,'a',e)&~d.ba.isin(inter)&(d.z_export>3)
    print(e,'pos given',ok.sum(),'given Z',d.z_export.notna().sum(),'differ',(dif&ok).sum(),'range',d.peak_position.min(),d.peak_position.max(),'selected by lag',(el&(d.lag.abs()<=.1)).sum(),'by pos',(el&(d.peak_position.abs()<=.1)).sum(), 'in/out changes',(el&((d.lag.abs()<=.1)!=(d.peak_position.abs()<=.1))).sum())
    print(d[el&dif][['lag','peak_position','z_export','z_all']].head(8))
    b=d[kong.eligible(cc,'a',e)&~d.ba.isin(inter)&(d.lag.abs()<=.1)]
    b=b.assign(blank=b.z_export.isna(),low=[x.min() for x in bins[e][d.index.get_indexer(b.index)]],nmax=[(x==x.max()).sum() for x in bins[e][d.index.get_indexer(b.index)]])
    b['trough_z']=(b.low-b.bg_mean)/b.bg_sd
    print(b.groupby('blank')[['n_ba','n_hpc','nmax','z_background','z_all','trough_z']].describe().T.unstack(0).loc[['min','50%','max']].to_string() if 0 else b.groupby('blank')[['n_ba','n_hpc','nmax','z_background','z_all']].agg(['min','median','max']).round(2).to_string())
E
cat > $TMPDIR/dup.py <<'E'
import sys; sys.path.insert(0,'entries/kong-2021')
import kong,re
for e,(book,name,label) in kong._BLOCKS.items():
    s=kong.sheet(book,name); st=next(i for i,r in enumerate(s) if r[0]=='Bin Left' and str(s[i-1][0]).lower()==label)
    c=[j for j,x in enumerate(s[st]) if isinstance(x,str) and ' vs' in x]
    k={}
    for j in c: k.setdefault('|'.join(kong.cell_id(x) for x in re.split(r'\s+vs\.?\s+',s[st][j],maxsplit=1)),[]).append(j)
    d={a:v for a,v in k.items() if len(v)>1}
    print(e,len(c),len(k),'dups',len(d),{a:[all(s[i][v[0]]==s[i][w] for i in range(st+1,min(st+134,len(s)))) for w in v[1:]] for a,v in list(d.items())[:6]},[[s[st][j] for j in v] for v in list(d.values())[:4]])
for w,n in (('dHPC_simultaneous_results','Results'),('dHPC_simultaneous_results','spatial correlation_speed'),('OptoBA_dHPC_recording','Behavior O'),('OptoBA_dHPC_recording','Behavior X')): print(w,n,[x for x in kong.sheet(w,n)[0] if x])
p=kong.place_cells(); import numpy as np
print(p[[c for c in p if 'Running' in c or 'PF' in c]].describe().to_string())
E
P=executed/kong-2021/.venv/bin/python
($P $TMPDIR/z.py > $TMPDIR/z.out 2>&1 & $P $TMPDIR/ex2.py > $TMPDIR/ex2.out 2>&1 & $P $TMPDIR/dup.py > $TMPDIR/dup.out 2>&1 & wait)
cut -c1-420 $TMPDIR/z.out; cat $TMPDIR/ex2.out $TMPDIR/dup.out
grep -n -i -o "Z-scores\? w.\{600\}" paper/*.txt | cut -c1-900 | head; grep -n -i -o ".\{500\}Kolmogorov.\{700\}" paper/*.txt | head -3; grep -n -i -o ".\{300\}only once.\{200\}" paper/*.txt|head -4; grep -n -o ".\{300\}along the x.\{200\}" paper/*.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import re,glob
t=open(glob.glob('paper/*.txt')[0]).read()
for k,n in (('Kolmogorov',900),('Prism',300),('GraphPad',300),('SPSS',300),('corrected CC',500),('x-axis',300),('counted only once',250),('nest \(',250),('29 cm',200),('cm length',200),('cm ×',200),('pixel',250),('Synchrony was|Spike synchrony was|minimum firing rate',350),('Seven|seven pairs',150)):
    seen=set()
    for m in re.finditer(k,t):
        s=t[max(0,m.start()-n):m.end()+n].replace('\n',' ')
        if s[n//2:n] in seen: continue
        seen.add(s[n//2:n]); print('##',k,':',s,'\n')
        if len(seen)>=3: break
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/a.py <<'E'
import sys; sys.path.insert(0,'entries/kong-2021')
import kong, numpy as np, pandas as pd, pickle, os, re
cc,bins=pickle.load(open(os.environ['TMPDIR']+'/cc.pkl','rb'))
f=lambda v:np.array([kong.number(x) for x in v],float)
# authors' z-scored CC
for n,off,k in (('Pre-surge_Robot+Pellet',11,9),('Post-surge_Robot+Pellet',15,13)):
    s=kong.sheet('Cross-correlation_BA-dHPC',n)
    for st in [i for i,r in enumerate(s) if r[0]=='Bin Left']:
        res=[]
        for a in range(1,k+1):
            for o in (0,-1):   # z block may start a row earlier
                x=f([s[i][a] for i in range(st+1,st+101)]); z=f([s[i][a+off] for i in range(st+1+o,st+101+o)])
                if o==0 and np.isfinite(z).sum()==100: break
            lab={s[i][0]:i for i in range(st+101,min(st+134,len(s))) if isinstance(s[i][0],str)}
            bm,bs=(kong.number(s[lab[q]][a]) for q in ('Background Mean','Background Stdev'))
            with np.errstate(all='ignore'):
                g=lambda m,sd: np.max(np.abs(z-(x-m)/sd))<1e-3
                res.append('all100' if g(x.mean(),x.std(ddof=1)) else 'bg' if g(bm,bs) else 'flat' if x.std()==0 else 'other')
        print(n,st,s[st-1][0],pd.Series(res).value_counts().to_dict())
# blanks vs ties, all pairs
for e in kong.EPOCHS:
    d=cc[e]; mx=bins[e].max(1,keepdims=True); tie=(np.isclose(bins[e],mx,atol=1e-6)).sum(1); flat=bins[e].std(1)==0
    print(e,pd.crosstab(np.where(flat,'flat',np.where(tie>1,'tied','unique')),np.where(d.z_export.isna(),'blank','given')).to_dict('index'))
    q=(tie>1)&~flat&d.z_export.notna().values
    for i in np.flatnonzero(q)[:6]:
        w=np.flatnonzero(np.isclose(bins[e][i],mx[i],atol=1e-6)); print('  tied given',w)
    w=(tie==1)&d.z_export.isna().values; print('  unique but blank: z_bg',d.z_background[w].describe()[['count','min','max']].tolist() if w.sum() else 0)
    print('  titles ShiftPred',d.title.str.contains('ShiftPred').sum(),len(d))
k='HAB20_021318_TT5_1_tt_14|HAB20_021318_TT9_1_tt_13'
d=cc['post-surge'];i=d.index.get_loc(k);print(d.iloc[i].to_string());x=bins['post-surge'][i];o=np.argsort(-x)[:6];print(np.c_[kong.LAGS[o],x[o]])
print('in lists',{e:k in v for e,v in kong.final_lists().items()})
# Z-score sheet equals exported?
s=kong.sheet('Cross-correlation_BA-dHPC','Z-score')
for col,e in ((0,'pre-surge'),(4,'post-surge')):
    r=[]
    for q in s:
        if isinstance(q[col],str) and ' vs' in q[col]:
            key='|'.join(kong.cell_id(y) for y in re.split(r'\s+vs\.?\s+',q[col],maxsplit=1))
            if key in cc[e].index: r.append((key,kong.number(q[col+1]),cc[e].z_export[key],cc[e].z_all[key]))
    r=pd.DataFrame(r,columns=['k','sheet','exp','all']); print(e,len(r),'equal export',(abs(r.sheet-r.exp)<1e-4).sum(),'equal all',(abs(r.sheet-r['all'])<1e-4).sum(),'min',r.sheet.min()); print(r[abs(r.sheet-r.exp)>=1e-4])
p=kong.place_cells(); o=kong.opto_cells(True); ox=kong.opto_cells(False)
for nm,D in (('sim',p),('o',o),('x',ox)):
    v=D[[c for c in D if c.startswith('PF Size')]].values; print(nm,'PF sizes mult of 9',np.all(v%9==0),'gcd',np.gcd.reduce(v.astype(int).ravel()))
for c in (18,19,20):
    ty=np.where(p['peak.base.x']<=10,'nest',np.where(p['peak.base.x']<=c,'proximal','distal'))
    for m,v in (("Z'",p.CC1_2),('dx',(p['peak.robot.x']-p['peak.base.x']).abs())):
        t=kong.three_types(v,pd.Series(ty,index=p.index)); print(c,pd.Series(ty).value_counts().to_dict(),m,t[['a','b','p_bonferroni','p_dunn']].round(4).values.tolist())
print(p['peak.base.x'].value_counts().sort_index().to_dict())
E
$P executed/kong-2021/.venv/bin/python -c 1 2>/dev/null; executed/kong-2021/.venv/bin/python $TMPDIR/a.py; date -u
```

```
Pre-surge_Robot+Pellet 2 Pre-surge {'all100': 9}
Pre-surge_Robot+Pellet 136 Post-surge {'other': 9}
Pre-surge_Robot+Pellet 270 Pre-pellet {'all100': 7, 'flat': 2}
Post-surge_Robot+Pellet 2 Robot_inbound {'all100': 13}
Post-surge_Robot+Pellet 136 Robot_outbound {'other': 11, 'flat': 2}
Post-surge_Robot+Pellet 271 Pellet_inbound {'other': 11, 'flat': 2}
pre-surge {'flat': {'blank': 991, 'given': 0}, 'tied': {'blank': 514, 'given': 9}, 'unique': {'blank': 0, 'given': 587}}
  tied given [1 2]
  tied given [3 5]
  tied given [12 57]
  tied given [36 37]
  tied given [36 37]
  tied given [17 19]
  unique but blank: z_bg 0
  titles ShiftPred 0 2101
post-surge {'flat': {'blank': 757, 'given': 0}, 'tied': {'blank': 504, 'given': 15}, 'unique': {'blank': 0, 'given': 825}}
  tied given [48 50]
  tied given [48 49]
  tied given [50 51]
  tied given [98 99]
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/b.py <<'E'
import sys; sys.path.insert(0,'entries/kong-2021')
import kong, numpy as np, pandas as pd, pickle, os, re
cc,bins=pickle.load(open(os.environ['TMPDIR']+'/cc.pkl','rb'))
place=kong.place_cells(); ba,_=kong.ba_cells()
for e in kong.EPOCHS:
    book,name,label=kong._BLOCKS[e]; s=kong.sheet(book,name)
    st=next(i for i,r in enumerate(s) if r[0]=='Bin Left' and str(s[i-1][0]).lower()==label)
    lab={}
    for i in range(st+101,min(st+134,len(s))):
        if isinstance(s[i][0],str): lab.setdefault(s[i][0],i)
    t={s[st][j]:j for j,x in enumerate(s[st]) if isinstance(x,str) and ' vs' in x}
    j=[t[x] for x in cc[e].title]; g=lambda k:np.array([kong.number(s[lab[k]][q]) for q in j])
    y,yn,m,sd=g('YMax'),g('YMin'),g('Mean Hist.'),g('St. Dev. Hist.'); b=bins[e]
    bad=(np.abs(b.max(1)-y)>1e-3)|(np.abs(b.min(1)-yn)>1e-3)|(np.abs(b.mean(1)-m)>1e-3)|(np.abs(b.std(1,ddof=1)-sd)>1e-3)
    print(e,'bins disagree with YMax/YMin/mean/SD in',bad.sum(),'nan',np.isnan(y).sum())
    for i in np.flatnonzero(bad)[:8]: print('  ',cc[e].index[i],'max',b[i].max(),y[i],'min',b[i].min(),yn[i],'mean',b[i].mean().round(4),m[i],'sd',b[i].std(ddof=1).round(4),sd[i],'nbins off?')
k='HAB20_021318_TT5_1_tt_14|HAB20_021318_TT9_1_tt_13'; h,b=k.split('|')
print(place.loc[h,['type','peak.base.x','CC1_2','CC1_3']].to_dict(),ba.loc[b].to_dict())
d=cc['pre-pellet']; q='HAB21_022018_TT1_1_tt_10|HAB21_022018_TT7_1_tt_12'; print(d.loc[q].to_string())
# z blocks 'other': match any raw to any z
f=lambda v:np.array([kong.number(x) for x in v],float)
for n,off,kk in (('Pre-surge_Robot+Pellet',11,9),('Post-surge_Robot+Pellet',15,13)):
    s=kong.sheet('Cross-correlation_BA-dHPC',n); S=[i for i,r in enumerate(s) if r[0]=='Bin Left']
    X={(st,a):f([s[i][a] for i in range(st+1,st+101)]) for st in S for a in range(1,kk+1)}
    for st in S[1:]:
        for a in range(1,kk+1):
            hit=[]
            for o in (-1,0,1):
                z=f([s[i][a+off] for i in range(st+1+o,st+101+o)])
                if np.isfinite(z).sum()<99 or np.nanstd(z)==0: continue
                for key,x in X.items():
                    ok=np.isfinite(z)
                    if x.std()>0 and np.corrcoef(x[ok],z[ok])[0,1]>0.999:
                        sl=np.polyfit(x[ok],z[ok],1); base=X[(S[0],a)]
                        hit.append((o,key,'mean,sd',(-sl[1]/sl[0]).round(3),(1/sl[0]).round(3),'own',x.mean().round(3),x.std(ddof=1).round(3),'sel epoch',base.mean().round(3),base.std(ddof=1).round(3)))
            print(n,st,a,hit[:1])
E
executed/kong-2021/.venv/bin/python $TMPDIR/b.py; for u in "https://www.graphpad.com/guides/prism/8/statistics/stat_choosing_a_normality_test.htm" "https://www.graphpad.com/guides/prism/latest/statistics/stat_choosing_a_normality_test.htm"; do curl -sL -m 15 "$u" | sed 's/<[^>]*>/ /g' | tr -s ' \n' ' ' | grep -o -i ".\{200\}Lillief.\{300\}" | head -3; done
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch"
}
```

```
pre-surge bins disagree with YMax/YMin/mean/SD in 0 nan 0
post-surge bins disagree with YMax/YMin/mean/SD in 1 nan 0
   HAB20_021318_TT5_1_tt_14|HAB20_021318_TT9_1_tt_13 max 2459.181818 32.727273 min -16.363636 -16.363636 mean 24.7191 0.109091 sd 246.1143 10.140741 nbins off?
pre-pellet bins disagree with YMax/YMin/mean/SD in 0 nan 0
post-pellet bins disagree with YMax/YMin/mean/SD in 0 nan 0
{'type': 'nest', 'peak.base.x': 7, 'CC1_2': 0.2392232, 'CC1_3': 0.9379635} {'code': 'NP', 'class': 'none', 'rat': 'HAB20'}
title            HAB21_022018_TT1_1_tt_10 vs. RT_HAB21_022018_T...
hpc                                       HAB21_022018_TT1_1_tt_10
ba                                        HAB21_022018_TT7_1_tt_12
n_ba                                                           5.0
n_hpc                                                          7.0
time_s                                                        25.0
rate_ba                                                        0.2
rate_hpc                                                      0.28
bg_mean                                                       0.54
bg_sd                                                     3.627671
peak_position                                                  NaN
z_export                                                       NaN
z_all                                                     4.813005
z_background                                              4.813005
[... 76 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
grep -n "def ks_normal" -A22 entries/kong-2021/kong.py; grep -n "def three_types" -A12 entries/kong-2021/kong.py; awk '/id: fig2d-place-cell-types/,/criterion/' claims/kong-2021.yaml; awk '/id: figs4-1d/,/id: figs4-1gh/' claims/kong-2021.yaml | grep -A8 criterion; python3 - <<'E'
import os
s=open('entries/kong-2021/kong.py').read()
i=s.index('def deposit_groups'); print(s[i:i+2200])
E
cat executed/kong-2021/.clean-run.json; python3 -c "import nbformat,yaml;print('ok')"; git status --short | head; sed -n 1,200p tools/entry.py | grep -n "def "
```

```
313:def ks_normal(x) -> float:
314-    """Kolmogorov-Smirnov test against a normal with the sample's mean and SD, uncorrected."""
315-    x = np.asarray(x, float)
316-    return float(stats.kstest(stats.zscore(x, ddof=1), "norm").pvalue) if len(x) >= 4 and np.ptp(x) > 0 else np.nan
317-
318-
319-def lilliefors_p(x) -> float:
320-    x = np.asarray(x, float)
321-    return lilliefors(x, pvalmethod="table")[1] if len(x) >= 4 and np.ptp(x) > 0 else np.nan
322-
323-
324-def three_types(values, types, order=TYPES) -> pd.DataFrame:
325-    """T2 for each pair of groups: Bonferroni after one-way ANOVA (pooled error) and Dunn after
326-    Kruskal-Wallis, each corrected for all pairs of groups. `attrs` holds the two overall p-values and
327-    the KS p-value of each group."""
328-    v, t = np.asarray(values, float), np.asarray(types)
329-    g = [v[t == k] for k in order]
330-    n, df = len(v), len(v) - len(order)
331-    mse = sum(((x - x.mean()) ** 2).sum() for x in g) / df
332-    ranks = stats.rankdata(v)
[... 135 more lines not kept]
```

**Agent**

Now the code changes: helper first, then the notebook's analysis cells. I'll rewrite the conclusions once I have the new numbers.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit1.py <<'E'
import json,re
p='entries/kong-2021/kong.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
i=s.index("- Main Z of a CC peak"); j=s.index("- Cell types: M2.")
s=s[:i]+'''- Main Z and position of a CC peak: the "Peak Z-score" and "Peak Position" that NeuroExplorer wrote into
  the export. The first equals (highest bin - Background Mean) / Background Stdev. The paper's own program
  (KimLab-UW/Crosscorrelation, commit f016d43, program.py) selects pairs on these columns and on both
  rates, and the deposit's own 'Z-score' sheet lists the exported values. The Methods say "Z-scores were
  calculated by the mean and standard deviation of the corrected CC", which can also be read as the mean
  and SD of all 100 bins; `z_all` is that reading. Both values are blank where no single bin is highest.
  `z_background` gives such a pair a Z-score from the export's Background Mean and Stdev.
- `lag`, used for Z-scores the export does not give, is the first of the highest bins.
'''+s[j:]
rep('''The file's position unit is a map pixel with no stated size. The cut-offs of 10 and 20
  are read off the authors' own fill colours (they are not in the paper); `place_cells` returns both.
''','''The file's position unit is a map pixel with no stated size. The cut-offs of 10 and 20
  are read off the authors' own fill colours (they are not in the paper), so the types are the deposit's.
  All field sizes are multiples of 9 cm^2, which suggests pixels of 3 cm. The paper's 25 cm would then
  end at pixel 18 (PROXIMAL_25CM), which the notebook shows as a variant.
''')
i=s.index("- Regression, group tests"); j=s.index("  Dunn's p-values are multiplied")
s=s[:i]+'''- Regression, group tests and their choice by a Kolmogorov-Smirnov test: T1 to T4. The Methods name a
  "Kolmogorov-Smirnov normality test" and "SPSS or Prism" (Prism version 8). Prism computes the p-value of
  that test with Lilliefors' method (GraphPad Prism 8 Statistics Guide, "Choosing a normality test"), so the
  corrected test is taken, an assumption. `ks_normal`, the test without the correction, is the other reading.
'''+s[j:]
rep('NEST_MAX, PROXIMAL_MAX = 10, 20                        # peak.base.x, from the authors\' fill colours\n',
 'NEST_MAX, PROXIMAL_MAX = 10, 20                        # peak.base.x, from the authors\' fill colours\nPROXIMAL_25CM = 18                                     # 10 + 25 cm / 3 cm, if a pixel is 3 cm\n')
rep('''    """Every pair of one epoch: rates,''','''    """`attrs["repeated"]` lists the titles of a pair already seen, which are dropped.
    Every pair of one epoch: rates,''')
rep('''    keep = ~df.index.duplicated()
    return df[keep], cc[keep]''','''    keep = ~df.index.duplicated()
    out = df[keep].copy()
    out.attrs["repeated"] = [{"dropped": df.title[i], "kept": out.title[df.index[i]],
                              "same bins": bool(np.array_equal(cc[i], cc[df.index.get_loc(df.index[i]).argmax()]))}
                             for i in np.flatnonzero(~keep)] if False else _repeated(df, cc, keep)
    return out, cc[keep]''')
# simplify: helper only
rep('''    out.attrs["repeated"] = [{"dropped": df.title[i], "kept": out.title[df.index[i]],
                              "same bins": bool(np.array_equal(cc[i], cc[df.index.get_loc(df.index[i]).argmax()]))}
                             for i in np.flatnonzero(~keep)] if False else _repeated(df, cc, keep)
''','''    first = {k: i for i, k in reversed(list(enumerate(df.index)))}
    out.attrs["repeated"] = [f"{df.title.iloc[i]} (same bins: {np.array_equal(cc[i], cc[first[df.index[i]]])})"
                             for i in np.flatnonzero(~keep)]
''')
rep('''    """`attrs["repeated"]` lists the titles of a pair already seen, which are dropped.
    Every pair of one epoch: rates, the exported peak statistics, and the shift-corrected CC
    (pairs x 100 bins of 10 ms). The BA cell is the reference, so a negative lag is dHPC first."""''','''    """Every pair of one epoch: rates, the exported peak statistics, and the shift-corrected CC
    (pairs x 100 bins of 10 ms). The BA cell is the reference, so a negative lag is dHPC first.
    `attrs["repeated"]` lists the columns of a pair already read, which are dropped."""''')
rep('rule="a", z="z_export", lists=None) -> pd.DataFrame:','rule="a", z="z_export", lists=None,\n                position=None) -> pd.DataFrame:')
rep('''    """The synchronous pairs of an epoch (M5), or, with `lists`, those the deposit lists for it."""
    d = cc[epoch]
''','''    """The synchronous pairs of an epoch (M5), or, with `lists`, those the deposit lists for it. The peak's
    position is the exported one with the exported Z, and the computed lag otherwise."""
    d = cc[epoch]
    position = position or ("peak_position" if z == "z_export" else "lag")
''')
rep('& (d.lag.abs() <= WINDOW_S)].copy()','& (d[position].abs() <= WINDOW_S)].copy()')
rep('out["lead"] = np.where(out.lag < 0, "dHPC", "BA")','out["lead"] = np.where(out[position] < 0, "dHPC", "BA")')
rep('''def lilliefors_p(x) -> float:
''','''def lilliefors_p(x) -> float:
    """The same test with Lilliefors' correction for the estimated mean and SD (table, 0.001 to 0.99)."""
''')
rep('''    ks = [ks_normal(a), ks_normal(b)]
    out["ks_a"], out["ks_b"] = ks
    out["picked"] = "MWU" if any(k < 0.05 for k in ks) else "t"
    out["picked_lilliefors"] = "MWU" if any(lilliefors_p(x) < 0.05 for x in (a, b)) else "t"
''','''    ks = [lilliefors_p(a), lilliefors_p(b)]
    out["ks_a"], out["ks_b"] = ks
    out["picked"] = "MWU" if any(k < 0.05 for k in ks) else "t"
    out["picked_uncorrected"] = "MWU" if any(ks_normal(x) < 0.05 for x in (a, b)) else "t"
''')
rep('and the one the KS test picks (the t-test when\n    neither group departs from normal at 0.05)','and the one the KS test with\n    Lilliefors\' correction picks (the t-test when neither group departs from normal at 0.05)')
open(p,'w').write(s)

p='entries/kong-2021/reproduce_kong_2021.ipynb'; nb=json.load(open(p)); C={c['id']:c for c in nb['cells']}
def ed(i,*prs):
    t=''.join(C[i]['source'])
    for a,b in prs:
        assert t.count(a)>=1,(i,a[:90]); t=t.replace(a,b)
    C[i]['source']=t.splitlines(True)
def new(after,cid,typ,src,tags=()):
    c={'cell_type':typ,'id':cid,'metadata':{'tags':list(tags)} if tags else {},'source':src.splitlines(True)}
    if typ=='code': c.update(execution_count=None,outputs=[])
    k=next(i for i,x in enumerate(nb['cells']) if x['id']==after); nb['cells'].insert(k+1,c); C[cid]=c
new('c005','c0055','code','''readme = (kong.STAGED / "README_BA-dHPC-recording.txt").read_text(encoding="utf-8-sig")
print("README from its data section on (the part before it holds names and addresses):\\n")
print(readme[readme.index("DATA-SPECIFIC INFORMATION"):].strip())
print("\\nAll columns of the place cell tables:")
for book, name in (("dHPC_simultaneous_results", "Results"), ("dHPC_simultaneous_results", "spatial correlation_speed"),
                   ("OptoBA_dHPC_recording", "Behavior O"), ("OptoBA_dHPC_recording", "Behavior X")):
    print(f"  {book}, {name}:", ", ".join(str(x) for x in kong.sheet(book, name)[0] if x))
print("\\nCorrelogram columns that repeat a pair, dropped:", {e: cc[e].attrs["repeated"] for e in cc})
print("Exported Peak Position against the lag of the highest bin, pairs with a position:")
for e in cc:
    d = cc[e][cc[e].peak_position.notna()]
    print(f"  {e}: {((d.peak_position - d.lag).abs() > 0.001).sum()} of {len(d)} differ; the pairs that pass the other rules "
          f"and change sides of the 100 ms limit: {((d.z_export > 3) & kong.eligible(cc, 'a', e).reindex(d.index) & ((d.lag.abs() <= 0.1) != (d.peak_position.abs() <= 0.1))).sum()}")
''',['sanity'])
ed('c009',('print("Smallest place field sizes','print("Smallest place field sizes'))
t=''.join(C['c009']['source']).rstrip()+'''
print("Largest number that divides every field size (cm^2):", {n: int(np.gcd.reduce(d[[c for c in d if c.startswith("PF Size")]].values.astype(int).ravel()))
      for n, d in (("simultaneous", place), ("stimulation", opto), ("no effect", opto_x))}, "; 9 cm^2 is one pixel of 3 x 3 cm")
'''; C['c009']['source']=t.splitlines(True)
ed('c011',('# "Peak Z-score" is blank for many pairs, with nothing said about why.','# "Peak Z-score" and "Peak Position" are blank for many pairs. The README does not say why.'))
C['c011']['source']=(''.join(C['c011']['source']).rstrip()+'''
print("\\nAll pairs, by whether one bin of the correlogram is the highest, several share the highest value, or all are equal:")
for e in kong.EPOCHS:
    top = np.isclose(bins[e], bins[e].max(1, keepdims=True), atol=1e-6).sum(1)
    kind_of = np.where(bins[e].std(1) == 0, "flat", np.where(top > 1, "tied", "one highest bin"))
    print(f"  {e}:", pd.crosstab(kind_of, np.where(cc[e].z_export.isna(), "blank", "given")).to_dict("index"))
''').splitlines(True)
ed('c012',('(d.lag.abs() <= 0.1)','(d.peak_position.abs() <= 0.1)'),('|lag| <= 0.1 s','|Peak Position| <= 0.1 s'),('"z_all", "lag"]]','"z_all", "peak_position", "lag"]]'))
new('c012','c0125','code','''# One bin of one correlogram does not fit the statistics exported beneath it (YMax, Mean Hist.).
for e in kong.EPOCHS:
    book, name, label = kong._BLOCKS[e]
    s = kong.sheet(book, name)
    start = next(i for i, r in enumerate(s) if r[0] == "Bin Left" and str(s[i - 1][0]).lower() == label)
    row = {}
    for i in range(start + 101, start + 125):
        row.setdefault(s[i][0], i)
    at = {x: j for j, x in enumerate(s[start]) if isinstance(x, str)}
    top, mean = (np.array([kong.number(s[row[k]][at[t]]) for t in cc[e].title]) for k in ("YMax", "Mean Hist."))
    odd = np.flatnonzero((np.abs(bins[e].max(1) - top) > 1e-3) | (np.abs(bins[e].mean(1) - mean) > 1e-3))
    print(f"{e}: {len(odd)} of {len(top)} correlograms disagree with their exported maximum or mean")
    for i in odd:
        d = cc[e].iloc[i]
        print(f"  {d.title}: highest bin {bins[e][i].max():.2f} at {d.lag:.3f} s, exported YMax {top[i]:.2f} and Peak Position "
              f"{d.peak_position:.3f} s; mean {bins[e][i].mean():.2f}, exported {mean[i]:.2f}; next highest bin {np.sort(bins[e][i])[-2]:.2f}")
''',['finding-corrupted-bin'])
C['c015']['source']='''## How pairs and cells are selected

Sources: claims file M1 to M5 and O1 to O7. The main selection of synchronous pairs is, in each epoch,
both cells above 0.1 Hz in that epoch (reading O4a), a BA cell that is not an interneuron, NeuroExplorer's
exported Peak Z-score above 3, and the exported Peak Position within 100 ms. The Methods say "Z-scores were
calculated by the mean and standard deviation of the corrected CC", which does not say over which bins. The
export's Peak Z-score uses its Background Mean and Stdev, and the paper's own program (`program.py`, commit
f016d43) selects on that column and on Peak Position, so they are the main reading. The next cell shows which
Z-scores the authors' own sheets hold. The variants are

- `Z all bins`: the mean and SD of all 100 bins of the corrected CC;
- `Z background`: the export's Background Mean and Stdev for every pair, also where Peak Z-score is blank
  because several bins share the highest value (the first of them gives the lag);
- `computed lag`: the lag of the highest bin in place of the exported Peak Position;
- `rates O4b` and `rates O4c`: both cells above 0.1 Hz in both surge epochs, or in all four epochs;
- `deposited lists`: the pairs the deposit itself lists as synchronous;
- the main pairs with other BA classes in place of the deposit's labels, by M4 from the rate histograms with
  pellet responses in either pellet session (`BA classes from rates`, O5b) or in the pre-robot session
  (`BA classes from rates, O5a`), and by M4 from the values of the deposit's class sheets
  (`BA classes from sheets, O5a` and `O5b`).

The pairs of each epoch are selected for a high peak in that epoch. This favours every result that finds the
same pairs more synchronous there than in another epoch (fig1e, fig1g, figs1gh and figs2-4eh).

Two-group and three-group tests are chosen by a Kolmogorov-Smirnov test with Lilliefors' correction, which is
how Prism, the software the Methods name, computes it. With groups as small as five cells it can hardly
detect a departure from normal, so both tests are always printed.
'''.splitlines(True)
new('c015','c0155','code','''# Which Z-scores do the authors' own sheets hold?
s = kong.sheet("Cross-correlation_BA-dHPC", "Z-score")
for c, e in ((0, "pre-surge"), (4, "post-surge")):
    v = [(cc[e].loc["|".join(kong.cell_id(x) for x in r[c].split(" vs. "))], kong.number(r[c + 1])) for r in s if isinstance(r[c], str) and " vs. " in r[c]]
    print(f"'Z-score' sheet, {e}: {len(v)} values, {min(x for _, x in v):.4f} or more; equal to the exported Peak Z-score in "
          f"{sum(abs(d.z_export - x) < 1e-4 for d, x in v)}, to the Z over all 100 bins in {sum(abs(d.z_all - x) < 1e-4 for d, x in v)}")
for name, n, shift in (("Pre-surge_Robot+Pellet", 9, 11), ("Post-surge_Robot+Pellet", 13, 15)):
    s, hit = kong.sheet("Cross-correlation_BA-dHPC", name), 0
    for j in range(1, n + 1):
        x, y = (np.array([kong.number(s[i][k]) for i in range(3, 103)]) for k in (j, j + shift))
        hit += np.allclose(y, (x - x.mean()) / x.std(ddof=1), atol=1e-3)
    print(f"'{name}', whole Z-scored correlograms of the selected epoch: mean and SD of all 100 bins in {hit} of {n}")
''')
C['c016']['source']='''SELECT = {"main": {}, "Z all bins": {"z": "z_all"}, "Z background": {"z": "z_background"}, "computed lag": {"position": "lag"},
          "rates O4b": {"rule": "b"}, "rates O4c": {"rule": "c"}, "deposited lists": {"lists": lists}}
LABELS = {f"BA classes from {what}": pd.Series(kong.classify_ba(np.nan_to_num(v), sessions), index=ba.index).where(ba["class"] != "interneuron", "interneuron")
          for what, v, sessions in (("rates", kong.ba_z(ba_rates), (0, 2)), ("rates, O5a", kong.ba_z(ba_rates), (0,)),
                                    ("sheets, O5a", norm, (0,)), ("sheets, O5b", norm, (0, 2)))}


def label_of(name):
    return LABELS.get(name, ba["class"])


def select(name):
    """Synchronous pairs per epoch, with the BA class, the place cell type and the pair's group."""
    out = {}
    for e in kong.EPOCHS:
        d = kong.synchronous(cc, e, inter, **SELECT.get(name, {}))
        d["class"] = d.ba.map(label_of(name))
        d["type"] = d.hpc.map(place.type)
        d["robot"] = np.where(d["class"] == "Robot", "Robot",
                              np.where(d["class"].isin(["Pellet", "none"]), "nonRobot", "left out"))
        out[e] = d
    return out


pairs = {name: select(name) for name in [*SELECT, *LABELS]}
main = pairs["main"]
SURGE = ["pre-surge", "post-surge"]
print("Synchronous pairs per epoch:")
print(pd.DataFrame({n: {e: len(pairs[n][e]) for e in kong.EPOCHS} for n in SELECT}).T.to_string())
print("\\nSurge-epoch pairs of the main selection by rat:")
print(pd.crosstab([d for e in SURGE for d in main[e].epoch], [kong.rat(h) for e in SURGE for h in main[e].hpc]).to_string())
s = pd.concat([main[e] for e in SURGE])
print("\\nBy BA group and place cell type (main; rows with no type are the cells absent from the place cell table):")
print(pd.crosstab([s.epoch, s.robot], s.type.fillna("not in table")).to_string())
'''.splitlines(True)
ed('c018',('("all BA cells, exported Z", set(), "z_export")]','("pyramidal, Z background", inter, "z_background"),\n        ("all BA cells, exported Z", set(), "z_export")]'),('(cc[e].lag.abs() <= 0.1)','(cc[e].peak_position.abs() <= 0.1)'),
 ('print("Bounds:','print("Of the main selection both ways of counting are close to a bound: one more shared pair before the surge would be "\n      f"{100 * 8 / 75:.1f}%.")\nprint("Bounds:') )
ed('c022',('if name == "BA classes from rates":','if name in LABELS:'),('for name, p in pairs.items():','everyone = {e: kong.synchronous(cc, e) for e in kong.EPOCHS}\nfor name, p in {**pairs, "all BA cells, exported Z": everyone}.items():'))
C['c032']['source']=''.join(C['c032']['source']).replace('print("\\nPre-robot against robot session.','''print("\\nIf a pixel is 3 cm, the proximal zone of 25 cm ends at pixel 18 (nest limit kept at 10):")
near25 = np.where(place["peak.base.x"] <= kong.NEST_MAX, "nest", np.where(place["peak.base.x"] <= kong.PROXIMAL_25CM, "proximal", "distal"))
print(" ", pd.Series(near25).value_counts()[kong.TYPES].to_dict(), "(tolerances 21, 2.5, 8.1)")
for name, v in (("Z'", place.CC1_2), ("distance along x", (place["peak.robot.x"] - place["peak.base.x"]).abs())):
    print(f"  {name}:", kong.three_types(v, near25)[["a", "b", "p_bonferroni", "p_dunn"]].round(4).values.tolist())
print("\\nPre-robot against robot session.''').splitlines(True)
ed('c031',('(("KS", "ks_p"), ("KS with Lilliefors\' correction", "lilliefors_p"))','(("KS with Lilliefors\' correction", "lilliefors_p"), ("KS uncorrected", "ks_p"))'))
ed('c040',('"Lilliefors picks": t["picked_lilliefors"]','"uncorrected picks": t["picked_uncorrected"]'),
 ('''    for e in SURGE:
        gd, gn = groups(main, [e], DISTAL), groups(main, [e], NEARER)
        z = place[f"CC{which}"]
        q = kong.two_way_simple([(z[gd["Robot"]], z[gd["nonRobot"]]), (z[gn["Robot"]], z[gn["nonRobot"]])])
        print(f"  T3 (c), main, {e}: two-way ANOVA with Bonferroni, distal p = {q[0]:.4f}, nest+proximal p = {q[1]:.4f}")
''','''    z, rows = place[f"CC{which}"], []
    for name, p in pairs.items():
        for both in ("a", "b"):
            row = {"selection": name, "O6": both}
            for e in SURGE:
                gd, gn = groups(p, [e], DISTAL, both=both), groups(p, [e], NEARER, both=both)
                sets = [(z[g["Robot"]], z[g["nonRobot"]]) for g in (gd, gn)]
                q = kong.two_way_simple(sets) if min(len(x) for s in sets for x in s) else (np.nan, np.nan)
                row |= {f"{e}, distal p": q[0], f"{e}, nest+proximal p": q[1]}
            rows.append(row)
    print("T3 (c), two-way ANOVA with Bonferroni:")
    print(pd.DataFrame(rows).round(4).to_string(index=False))
'''))
ed('c044',('print("T3 (c), main: two-way ANOVA with Bonferroni, distal leading and led:", np.round(kong.two_way_simple([(z[g[k]["Robot"]], z[g[k]["nonRobot"]]) for k in g]), 4))',
'''for name, p in pairs.items():
    for unit in ("cell", "epoch"):
        g = {lead: groups(p, SURGE, lambda d: (d.type == "distal") & (d.lead == lead), unit) for lead in ("dHPC", "BA")}
        print(f"T3 (c), {name}, once per {unit}: two-way ANOVA with Bonferroni, distal leading and led:", np.round(kong.two_way_simple([(z[g[k]["Robot"]], z[g[k]["nonRobot"]]) for k in g]), 4))'''),
 ('g = {lead: groups(main, SURGE, lambda d: (d.type == "distal") & (d.lead == lead)) for lead in ("dHPC", "BA")}\n',''))
ed('c045',('computed if name == "BA classes from rates" else ba["class"]','label_of(name)'),('SELECT[name].get("rule", "a")','SELECT.get(name, {}).get("rule", "a")'))
for i in ('c046','c050'): ed(i,('"Lilliefors picks": t["picked_lilliefors"]','"uncorrected picks": t["picked_uncorrected"]'))
new('c069','c0695','code','''# figs2-1c is blocked. The part the deposit covers, 0 to 6 s, as a description that decides nothing: Robot cells
# (deposited labels), Z against the baseline of each session, robot against each other session, Friedman with Dunn per bin.
z = kong.ba_z(ba_rates)
use = (ba["class"] == "Robot").values & ~np.isnan(z[:, 0]).any(0)
print(f"Robot cells with a baseline that varies in all three sessions: {use.sum()} of {(ba['class'] == 'Robot').sum()}")
rows = []
for k in np.flatnonzero(kong.BA_BINS >= 0):
    t = kong.repeated(z[[1, 0, 2], k][:, use].T)
    rows.append({"bin start (s)": kong.BA_BINS[k], "mean Z robot": t["means"][0], "pre": t["means"][1], "post": t["means"][2],
                 "Dunn p, robot-pre": t["p_dunn"][0], "robot-post": t["p_dunn"][1]})
print(pd.DataFrame(rows).round(4).to_string(index=False))
''')
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
python3 $TMPDIR/edit1.py && git diff --stat entries && date -u && time python tools/entry.py run entries/kong-2021 2>&1 | tail -30; date -u
```

```
entries/kong-2021/kong.py                   |  55 ++++---
 entries/kong-2021/reproduce_kong_2021.ipynb | 216 +++++++++++++++++++++++-----
 2 files changed, 212 insertions(+), 59 deletions(-)
Fri Dec 25 22:23:36 UTC 2026
Installed kernelspec registry-kong-2021 in executed/kong-2021/.venv/share/jupyter/kernels/registry-kong-2021
pass  reproduce_kong_2021.ipynb  (35 s)

real	0m41.973s
user	0m36.924s
sys	0m4.396s
Fri Dec 25 22:24:18 UTC 2026
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/kong-2021/reproduce_kong_2021.ipynb 100000 | awk '/^=== /{h=$0;p=0} /^--- out/{print h;p=1} p' | grep -v "^$" > $TMPDIR/out2.txt; python3 - <<'E'
import os,re
s=open(os.environ['TMPDIR']+'/out2.txt').read()
parts=re.split(r'(?m)^(?==== \[)',s); 
want=['c0055','c009 ','c009\n','c011','c012','c0125','c0155','c016','c018','c022','c032']
for p in parts:
    if any(w in p.split('\n')[0]+'\n' for w in want):
        if 'c0055' in p.split('\n')[0]: p=p[-3800:]
        print(re.sub(r'  +','  ',p))
E
```

```
2_Post-pellet_CC: Z-scored CCs of the significant pairs from the post-pellet epoch and their CCs during post-pellet, pre-pellet, and post-surge. 
Tap 3_Final CC list for pellet: The lists of significant pairs from the pre-pellet (column B), post-pellet (column E), pre-surge (column I), and post-surge (column K). 
DATA-SPECIFIC INFORMATION FOR: [BA-dHPC_firing rates]
Firing rates of BA and dHPC cells that showed significant synchrony during the robot encounters.
Tap 1_Pre-surge_dHPC: firing rates of dHPC cells that showed significant synchrony with the BA cells during the pre-surge epoch.
Tap 2_Pre-surge_BA: firing rates of BA cells that showed significant synchrony with the dHPC cells during the pre-surge epoch.
Tap 3_Post-surge_dHPC: firing rates of dHPC cells that showed significant  synchrony with the BA cells during the post-surge epoch.
Tap 4_Post-surge_BA: firing rates of BA cells that showed significant synchrony with the dHPC cells during the post-surge epoch.
All columns of the place cell tables:
  dHPC_simultaneous_results, Results: FileName, Cluster, Spikes.1, Spikes.2, Spikes.3, Avg FR.1, Avg FR.2, Avg FR.3, Coherence.1, Coherence.2, Coherence.3, Selectivity.1, Selectivity.2, Selectivity.3, Max FR.1, Max FR.2, Max FR.3, PF Size(cm^2).1, PF Size(cm^2).2, PF Size(cm^2).3, In PF Rate.1, In PF Rate.2, In PF Rate.3, Spatial Info.1, Spatial Info.2, Spatial Info.3, Out PF Rate.1, Out PF Rate.2, Out PF Rate.3, Running Speed(cm/sec).1, Running Speed(cm/sec).2, Running Speed(cm/sec).3, peakdistance1_2, peakdistance2_3, peakdistance1_3, peak.base.x, peak.robot.x, peak.post.x, CC1_2, CC2_3, CC1_3
  dHPC_simultaneous_results, spatial correlation_speed: FileName, Cluster, peak.base.x, CC1_2, Speed-pre, Speed-post
  OptoBA_dHPC_recording, Behavior O: FileName, Cluster, MinTime.1, MaxTime.1, MinTime.2, MaxTime.2, MinTime.3, MaxTime.3, Spikes.1, Spikes.2, Spikes.3, Avg FR.1, Avg FR.2, Avg FR.3, Coherence.1, Coherence.2, Coherence.3, Selectivity.1, Selectivity.2, Selectiv
[... 205 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os,re
s=open(os.environ['TMPDIR']+'/out2.txt').read()
parts=re.split(r'(?m)^(?==== \[)',s)
want=['c025','c039','c040']
for p in parts:
    if any(p.split('\n')[0].endswith(w) for w in want): print(re.sub(r'  +','  ',p).replace('BA classes from ','BAcl ').replace('nest+proximal','n+p'))
E
```

```
=== [32] code ['claim:figs1gh-synchrony-epoch-specific'] c025
--- out
  Z  pairs lead  value  n means (selected, other surge, pellet) RM ANOVA p  Bonferroni Friedman p  Dunn  flat CCs
background  pre-surge dHPC a peak 37  [7.27, 1.46, 1.41]  9.1e-07 [1.1e-05, 9.1e-06]  5.2e-11 [7.2e-08, 1.0e-09]  [0, 2, 9]
background  pre-surge dHPC b mean 37  [0.83, -0.07, 0.02]  6.3e-10 [5.4e-09, 8.7e-08]  2.7e-07 [9.4e-07, 5.1e-05]  [0, 2, 9]
background  pre-surge  BA a peak 38  [7.38, 1.53, 1.3]  4.3e-05 [3.4e-04, 1.9e-04]  2.4e-11 [2.1e-08, 1.2e-09]  [0, 2, 8]
background  pre-surge  BA b mean 38  [0.74, 0.06, 0.01]  1.3e-05 [1.6e-04, 5.3e-05]  9.1e-06 [3.7e-04, 3.0e-05]  [0, 2, 8]
background post-surge dHPC a peak 59  [6.68, 1.07, 0.85]  2.1e-13 [7.2e-11, 1.6e-11]  4.9e-17 [3.8e-13, 1.9e-13] [0, 11, 18]
background post-surge dHPC b mean 59  [0.8, -0.03, 0.01]  1.1e-13 [7.4e-12, 5.5e-11]  2.9e-15 [5.7e-12, 5.7e-12] [0, 11, 18]
background post-surge  BA a peak 74  [6.88, 0.89, 1.57]  5.2e-11 [6.3e-10, 3.4e-08]  4.3e-22 [4.6e-15, 4.3e-18] [0, 24, 27]
background post-surge  BA b mean 74  [0.77, 0.0, 0.03]  6.0e-14 [7.3e-12, 3.1e-11]  5.7e-19 [1.2e-13, 4.6e-15] [0, 24, 27]
  all bins  pre-surge dHPC a peak 37  [4.83, 1.29, 1.19]  1.1e-15 [2.8e-13, 1.0e-13]  6.0e-11 [3.7e-08, 2.2e-09]  [0, 2, 9]
  all bins  pre-surge dHPC b mean 37  [0.54, -0.08, -0.0]  1.1e-11 [7.7e-11, 6.5e-09]  2.7e-07 [9.4e-07, 5.1e-05]  [0, 2, 9]
  all bins  pre-surge  BA a peak 38  [4.57, 1.37, 1.17]  5.8e-17 [4.7e-14, 3.9e-15]  6.5e-12 [2.5e-09, 1.2e-09]  [0, 2, 6]
  all bins  pre-surge  BA b mean 38  [0.43, 0.03, -0.01]  1.8e-07 [6.7e-06, 1.1e-06]  2.5e-05 [5.8e-04, 8.5e-05]  [0, 2, 6]
  all bins post-surge dHPC a peak 59  [4.57, 0.98, 0.74]  5.1e-30 [9.3e-25, 8.9e-27]  8.8e-16 [2.1e-12, 2.1e-12]  [0, 9, 17]
  all bins post-surge dHPC b mean 59  [0.5, -0.02, 0.0]  1.1e-18 [4.4e-16, 2.3e-15]  1.3e-13 [6.4e-10, 1.5e-11]  [0, 9, 17]
  all bins post-surge  BA a peak 74  [4.66, 0.8, 0.88]  2.4e-35 [1.4e-30, 9.1e-3
[... 316 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os,re
s=open(os.environ['TMPDIR']+'/out2.txt').read()
parts=re.split(r'(?m)^(?==== \[)',s)
want=['c044','c045','c046','c049','c0695']
for p in parts:
    if any(p.split('\n')[0].endswith(w) for w in want): print(re.sub(r'  +','  ',p).replace('BA classes from ','BAcl ').replace('nest+proximal','n+p'))
E
```

```
=== [59] code ['claim:figs2-3d-both-directions-remap'] c044
--- out
  selection leading a cell counts O6  n  mean Z' Robot  mean Z' nonRobot  p t  p MWU  KS p picked  p uncorrected picks
  main  distal  cell  a 10 / 17  0.2189  0.3836 0.0663 0.0877 0.780 / 0.642  t 0.0663  t
  main  distal  cell  b  9 / 16  0.1917  0.3786 0.0503 0.0579 0.716 / 0.490  t 0.0503  t
  main  distal  epoch  a 10 / 17  0.2189  0.3836 0.0663 0.0877 0.780 / 0.642  t 0.0663  t
  main BA cell  cell  a  7 / 14  0.2237  0.4552 0.0532 0.1171 0.243 / 0.027  MWU 0.1171  t
  main BA cell  cell  b  6 / 13  0.2310  0.4764 0.0599 0.1518 0.150 / 0.045  MWU 0.1518  t
  main BA cell  epoch  a  7 / 15  0.2237  0.4865 0.0372 0.0840 0.243 / 0.029  MWU 0.0840  t
  Z all bins  distal  cell  a  9 / 20  0.2076  0.3419 0.1476 0.2292 0.496 / 0.636  t 0.1476  t
  Z all bins  distal  cell  b  7 / 18  0.1799  0.3461 0.1205 0.1775 0.436 / 0.503  t 0.1205  t
  Z all bins  distal  epoch  a  9 / 23  0.2076  0.3310 0.1561 0.2240 0.496 / 0.678  t 0.1561  t
  Z all bins BA cell  cell  a  6 / 15  0.1556  0.4446 0.0216 0.0175 0.785 / 0.095  t 0.0216  t
  Z all bins BA cell  cell  b  4 / 13  0.0945  0.4703 0.0190 0.0034 0.301 / 0.070  t 0.0190  t
  Z all bins BA cell  epoch  a  6 / 15  0.1556  0.4446 0.0216 0.0175 0.785 / 0.095  t 0.0216  t
  Z background  distal  cell  a 10 / 20  0.2189  0.3419 0.1623 0.2436 0.780 / 0.636  t 0.1623  t
  Z background  distal  cell  b  8 / 18  0.1975  0.3461 0.1383 0.1961 0.477 / 0.503  t 0.1383  t
  Z background  distal  epoch  a 10 / 23  0.2189  0.3310 0.1748 0.2476 0.780 / 0.678  t 0.1748  t
  Z background BA cell  cell  a  8 / 16  0.2140  0.4323 0.0423 0.0808 0.314 / 0.053  t 0.0423  t
  Z background BA cell  cell  b  6 / 14  0.1927  0.4543 0.0437 0.0507 0.679 / 0.030  MWU 0.0507  t
[... 209 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os,re
s=open(os.environ['TMPDIR']+'/out2.txt').read()
parts=re.split(r'(?m)^(?==== \[)',s)
want=['c050','c051','c054','c057']
for p in parts:
    if any(p.split('\n')[0].endswith(w) for w in want): print(re.sub(r'  +','  ',p).replace('BA classes from ','BAcl ').replace('nest+proximal','n+p'))
i=s.index("===== Sessions 2_3"); print(s[i:i+700])
for l in s.splitlines():
    if ' picks ' in l: print(l)
E
```

```
=== [67] code ['claim:fig2i-place-cell-rates-similar', 'claim:fig2j-robot-cell-rates-similar'] c050
--- out
  panel  selection  epoch n distal / other  Hz with distal  Hz with other  p t  p MWU picked  p uncorrected picks
  2I place cells  main post-surge  12 / 22  0.636  1.262 0.305  0.241  MWU 0.241  MWU
  2I place cells  Z all bins post-surge  9 / 21  0.656  0.844 0.526  0.572  MWU 0.572  t
  2I place cells  Z background post-surge  12 / 23  0.636  1.214 0.335  0.330  MWU 0.330  MWU
  2I place cells  computed lag post-surge  12 / 22  0.636  1.262 0.305  0.241  MWU 0.241  MWU
  2I place cells  rates O4b post-surge  7 / 13  0.790  1.552 0.448  0.751  MWU 0.751  t
  2I place cells  rates O4c post-surge  2 / 3  1.554  0.721 0.186  0.400  t 0.186  t
  2I place cells  deposited lists post-surge  11 / 21  0.658  1.298 0.326  0.267  MWU 0.267  MWU
  2I place cells  BAcl rates post-surge  13 / 24  1.214  1.220 0.992  0.525  MWU 0.525  MWU
  2I place cells  BAcl rates, O5a post-surge  15 / 33  1.102  1.241 0.796  1.000  MWU 1.000  MWU
  2I place cells BAcl sheets, O5a post-surge  14 / 34  0.738  1.192 0.365  0.454  MWU 0.454  MWU
  2I place cells BAcl sheets, O5b post-surge  13 / 26  0.763  1.158 0.478  0.789  MWU 0.789  MWU
  2I place cells  main  pre-surge  5 / 16  1.887  1.326 0.510  0.240  MWU 0.240  t
  2I place cells  Z all bins  pre-surge  6 / 21  1.673  1.206 0.506  0.210  MWU 0.210  MWU
  2I place cells  Z background  pre-surge  6 / 22  1.673  1.163 0.460  0.170  MWU 0.170  MWU
  2I place cells  computed lag  pre-surge  5 / 16  1.887  1.326 0.510  0.240  MWU 0.240  t
  2I place cells  rates O4b  pre-surge  4 / 15  1.795  1.398 0.683  0.469  MWU 0.469  t
  2I place cells  rates O4c  pre-surge  2 / 3  1.789  0.685 0.362  0.400  t 0.362  t
[... 234 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import json,re,yaml,os
R='attempts/kong-2021-01.yaml'; raw=open(R).read(); d=yaml.safe_load(raw)
old={o['claim']:o['outcome'] for o in d['outcomes']}
O={o['claim']:o for o in d['outcomes']}
def sub(c,*prs):
    n=O[c]['notes']
    for a,b in prs:
        assert a in n,(c,a,n); n=n.replace(a,b)
    O[c]['notes']=n
ZOLD=next(x for x in O['fig1-pair-counts']['deviations'] if x.startswith('Assumption. The Methods (Cross-corr'))
ZNEW=('Assumption. The Methods (Cross-correlation) say "Z-scores were calculated by the mean and standard deviation of the corrected CC" and not over which bins. '
 'The Peak Z-score and Peak Position exported by NeuroExplorer are taken, because the paper\'s program (KimLab-UW/Crosscorrelation, commit f016d43, program.py) selects pairs on those columns '
 'and the deposit\'s own Z-score sheet lists the exported values. The mean and SD of all 100 bins, and the export\'s Background Mean and Stdev applied to every pair, are shown as the other readings.')
ONCE='"the cell was counted only once" (Results, BA and dHPC cell heterogeneity)'
CLS="Classes computed from the deposited rates by M4 are shown as a variant."
KS=('Assumption. The Methods (Statistical analyses) name a "Kolmogorov-Smirnov normality test" and "SPSS or Prism". Prism computes that test\'s p-value with Lilliefors\' method '
    '(GraphPad Prism 8 Statistics Guide, "Choosing a normality test"), so the corrected test chooses between parametric and nonparametric tests. The uncorrected test is shown.')
for o in d['outcomes']:
    v=[]
    for x in o.get('deviations',[]):
        if x==ZOLD: x=ZNEW
        x=x.replace(ONCE,'"the cell was counted only once" (legend of Figure 2-figure supplement 3A)')
        x=x.replace(CLS,"Classes computed by M4 from the deposited rates and from the deposit's class sheets, with pellet responses by O5a and O5b, are shown as variants.")
        if 'Kolmogorov-Smirnov' in x: x=KS
        if x.startswith('Assumption. The unpaired t-test is taken'):
            x='Assumption. The Kolmogorov-Smirnov test with Lilliefors\' correction, as Prism computes it, chooses between the unpaired t-test, the only two-group test the Methods list, and the Mann-Whitney test. Two-way ANOVA with Bonferroni (T3c) is shown for every selection.'
        if x.startswith('The KS test, uncorrected, chooses'): x='The KS test with Lilliefors\' correction chooses between ANOVA and Kruskal-Wallis. Both are shown.'
        v.append(x)
    if 'deviations' in o: o['deviations']=v
for c in ('figs2-3d-both-directions-remap','figs2-4d-only-distal-reduced','figs2-4c-robot-cells-fire-more'): O[c]['deviations'].append(KS)
O['figs1gh-synchrony-epoch-specific']['deviations'][0]=("Z-scores use the export's Background Mean and Stdev. The mean and SD of all 100 bins, which the authors' own Z-scored correlograms use, is a variant with the same result.")
O['fig1-pair-counts']['measured'][2]=208
O['fig1-pair-counts']['notes']=('With pyramidal BA cells, 1987 pairs, 644 eligible in the pre-surge epoch, and 75 + 133 = 208 synchronous pairs (201 distinct). With interneurons, 2101 pairs, exactly 714 eligible in the pre-surge epoch, and 88 + 143 = 231. '
 'Both sets are within tolerance. In the post-surge epoch 944 pairs are eligible (1031 with interneurons), so the paper\'s 714 is the pre-surge count alone. The outcome depends on the Z-score. With Z from all 100 bins the sum is 252, and with the export\'s Background Mean and Stdev for every pair, '
 'also where several bins tie for the highest value and no Peak Z-score is given, it is 266 (111 + 155). Both are outside tolerance.')
sub('fig1e-presurge-synchrony',('With Z from all bins, 107 pairs (16.6%), outside tolerance.','With Z from all bins, 107 pairs (16.6%), and with the background Z for every pair, 111 (17.2%), both outside tolerance and above the first bound. With interneurons the first bound also fails (11.4%).'))
O['fig1g-postsurge-synchrony']['measured']=[133,14.1]
sub('fig1g-postsurge-synchrony',('132 pairs','133 pairs'),('14.0% of the 944','14.1% of the 944'),('With Z from all bins the count (145) and the pre-surge bound (11.0%) both fail.','They are 20.7% of the 644 pairs eligible before the surge. With Z from all bins (145 pairs) or the background Z for every pair (155) the count and the pre-surge bound (11.0% in both) fail.'))
sub('figs1c-few-pairs-in-both-epochs',('sum of 207','sum of 208'),('200 distinct','201 distinct'),('16 pairs (6.3%), which','16 pairs (6.3%), and with the background Z for every pair 17 (6.4%), which'))
sub('figs1def-pellet-pairs',('With Z from all bins, 127, 109, 229 and 40.','With Z from all bins, 127, 109, 229 and 40, and with the background Z for every pair, 132, 111, 236 and 44, all outside tolerance. With interneurons, 105, 93, 193 and 34, of which only the first is within it.'))
O['fig1eg-directionality']['measured']=[37,38,59,74]
sub('fig1eg-directionality',('58 and 74','59 and 74'),('and one more fall outside tolerance.','and one more fall outside tolerance. With the background Z for every pair, 57, 54, 70 and 85, all outside it. With interneurons, 41, 47, 63 and 80, where both BA-led counts are outside it.'))
sub('figs1gh-synchrony-epoch-specific',('6.74 to 7.38','6.68 to 7.38'),('0.82 to 1.57','0.85 to 1.57'))
sub('figs1i-direction-proportions',('43.9%','44.4%'),('0.454 (0.546','0.490 (0.585'),('p >= 0.41','p >= 0.31'))
sub('fig2b-ba-cell-types',('give 45, 39, 30 and 136, closer to the labels.','give 45, 39, 30 and 136 under O5b (213 of 250 as labelled) and 54, 31, 21 and 144 under O5a (222 of 250), closer to the labels.'))
sub('fig2d-place-cell-types',('exactly the paper\'s counts.','exactly the paper\'s counts. The cut-offs come from the authors\' own colours, so this confirms the deposit\'s labels and not the 25 cm rule.'),('218, 21, 80.','218, 21, 80. All field sizes are multiples of 9 cm2, which suggests pixels of 3 cm. The proximal zone of 25 cm would then end at pixel 18, which gives 213, 22 and 84, with the proximal count just outside 22.5 to 27.5. The comparisons of Figure 2D keep their outcomes with that cut-off.'))
O['fig2d-distal-correlation-lower']['notes']+=' With a proximal zone ending at pixel 18, p = 0.017 and 0.0025.'
O['fig2d-distal-peak-distance-higher']['notes']+=' With a proximal zone ending at pixel 18, p < 0.0001 and p = 0.049.'
O['fig2d-nest-proximal-similar']['notes']+=' With a proximal zone ending at pixel 18, p = 0.14 (Dunn).'
sub('fig2f-gradient-only-with-robot-cells',('85 nonRobot-paired cells, r = -0.057, p = 0.60','86 nonRobot-paired cells, r = -0.052, p = 0.63'),('(p = 0.25)','(p = 0.23)'),('which would be a partial reproduction.','which would be a partial reproduction. The other three ways of computing the classes give p = 0.052 to 0.11.'),('60 and 108','60 and 109'))
sub('fig2gh-distal-robot-paired-remap',('t-test p = 0.036 (Mann-Whitney 0.037)','p = 0.037 (Mann-Whitney, picked by the KS test; t-test 0.036)'),('p = 0.19 and 0.38, which would not reproduce the claim.','p = 0.19 and 0.38, which would not reproduce the claim, and no selection is significant in either epoch by that test. With the deposited lists (0.068 and 0.062) or any computed BA classes neither epoch is significant once per group.'),('one rat (HAB20).','one rat (HAB20), and with five cells the KS test has almost no power.'))
sub('fig2gh-nest-proximal-unaffected',('22 against 43, 0.402 and 0.499, p = 0.30','22 against 44, 0.402 and 0.493, p = 0.33'),('gives p = 0.011 (0.258','gives p = 0.011 (two-way ANOVA 0.012; 0.258'))
sub('figs2-3c-residual-remapping',('or with BA classes from the rates (0.93).','or with any computed BA classes (0.097 to 0.93). With the background Z for every pair it is 0.045.'))
O['figs2-3d-both-directions-remap']['notes']=('Question for the paper\'s authors, given in the findings. Robot-paired against nonRobot-paired distal cells, leading 0.219 against 0.384 (10 and 17 cells, t-test p = 0.066), led 0.224 against 0.455 (7 and 14 cells, Mann-Whitney p = 0.117, picked by the KS test; t-test 0.053). '
 'Both differences have the reported direction and neither reaches p < 0.05. Counting a cell once per epoch, the led group gives p = 0.084 (Mann-Whitney), so both readings give the same outcome. The t-test there gives 0.037 and two-way ANOVA with Bonferroni 0.037, each of which would be a partial reproduction. '
 'So would the led group with Z from all bins (p = 0.022), with the background Z for every pair (0.042) and with rate rule O4b (0.037). No reading makes both directions significant. The round 1 verifier would give partially reproduced, from the once per epoch t-test.')
sub('figs2-3e-more-pairs-after-surge',('37 to 58 (chi-square 4.64, p = 0.031)','37 to 59 (chi-square 5.042, p = 0.025, the printed values)'),('or with the deposited lists, the dHPC-led increase is not significant (p = 0.28 and 0.069)','the background Z for every pair, or the deposited lists, the dHPC-led increase is not significant (p = 0.28, 0.25 and 0.069)'))
sub('fig2i-place-cell-rates-similar',('p = 0.51.','p = 0.24.'))
sub('fig2j-robot-cell-rates-similar',('p = 0.58.','p = 1.00.'),('p = 0.91.','p = 0.93.'),('gives p = 0.97 post-surge','gives p = 0.68 post-surge'))
sub('figs2-4c-robot-cells-fire-more',('108 nonRobot','109 nonRobot'),('p = 0.00006','p = 0.00005'),('p = 0.0009','p = 0.0008'),('and reading (a) 0.026.','and reading (a) 0.026. With BA classes from the rates by O5a, reading (a) gives p = 0.059.'))
O['figs2-4d-only-distal-reduced']['notes']=("Question for the paper's authors, given in the findings. Pre-robot against robot, 17 distal cells 0.221 against 32 nest + proximal cells 0.454, Mann-Whitney p = 0.045, picked by the KS test (t-test 0.022). This is close to 0.05. Counting a cell once per epoch gives p = 0.085 (t-test 0.040). "
 "Pre- against post-robot, the legend's sessions, p = 0.96. With rate rule O4b p = 0.29 and with O4c 0.29, and with BA classes by O5a p = 0.15 (rates) and 0.094 (sheets), which would not reproduce the claim. The other selections give p = 0.019 to 0.045.")
sub('figs2-4eh-synchrony-without-rate-change',("which would not reproduce the claim.","which would not reproduce the claim. With BA classes from the class sheets by O5a (6 pre-surge pairs) the pre-surge fall holds only by the t-test (p = 0.029)."))
f=O['fig4c-stimulation-remaps-distal']; f['outcome']='partially_reproduced'
f['notes']=("Question for the paper's authors, given in the findings. Distance along x is larger in distal than in nest cells (medians 15 and 4 pixels, Dunn p < 0.0001, Bonferroni 0.0044). Z' is lower in distal cells (0.420 against 0.529), with Dunn p = 0.22 after Kruskal-Wallis, the comparison the KS test picks (p = 0.036 in nest cells with Lilliefors' correction). "
 "So one of the two parts holds. Bonferroni after ANOVA gives p = 0.0395, the paper's 0.039, which shows that the paper used the parametric test here. The uncorrected KS test picks it (smallest p = 0.30), and the claim would then be reproduced. The deposit's two-dimensional distance gives Dunn p = 0.0192, the paper's 0.019.")
sub('figs4-1d-stimulation-against-post',("(ANOVA p = 0.0325; nest against proximal 0.031)","(Kruskal-Wallis p = 0.048, nest against proximal 0.042 by Dunn; ANOVA p = 0.0325 and 0.031)"))
sub('figs2-1c-robot-cells-sustained',('there are no spike times to extend them.','there are no spike times to extend them. As a description, the Robot cells have a higher Z in the robot session than in either other session in every bin from 0 to 6 s (40 of 47 cells, Dunn p <= 0.0052).'))
F=d['findings']
F[2]['statement']=F[2]['statement'].replace('No pixel size is stated for these or the peak positions.','No pixel size is stated for these or the peak positions. All place field sizes are multiples of 9 cm2, which suggests pixels of 3 cm.')
F[3]['severity']='minor'
F[3]['statement']=("Peak Z-score and Peak Position are blank for many pairs, and the README does not say why. They are blank only where a correlogram is flat or several bins share the highest value, never where one bin is the highest. Among eligible pairs with a peak within 100 ms, 27 to 43 per epoch are blank, "
 "and 23 to 36 of these reach Z > 3 from the Background Mean and Stdev in the same column. None is on the final lists. Counting them gives 111 pre-surge pairs in place of 75 and 155 post-surge pairs in place of 133.")
F[6]['statement']=("Five pre-surge pairs on the deposit's final lists do not meet the paper's rules by the values in the same workbook. Four have Peak Z-scores of 2.48 to 2.98 and one has a BA rate of exactly 0.1 Hz.")
def q(i,a,b):
    assert a in F[i]['statement'],(i,a,F[i]['statement']); F[i]['statement']=F[i]['statement'].replace(a,b)
F[12]['statement']=("Question for the authors. Which mean and SD define the Z-score that had to exceed 3, and were pairs meant to be left out when several bins share the highest value? The Methods say \"the mean and standard deviation of the corrected CC\". The deposit's Z-scored correlograms use the mean and SD of all 100 bins, "
 "and its Z-score sheet lists NeuroExplorer's Peak Z-score, from another mean and SD, which is blank for ties. Assumed here, the exported Peak Z-score and Peak Position, as the paper's program uses. The counts of synchronous pairs and most results on Robot-paired cells depend on it.")
q(13,'60 and 108 here','60 and 109 here')
F[14]['statement']=("Question for the authors. Which test gave each p-value, and was the Kolmogorov-Smirnov test corrected for estimated parameters? Supplementary file 1F, which is said to list the tests, was not available to this attempt. Assumed here, the corrected test, as Prism computes it. Figure 4C depends on it for spatial correlation. The corrected test picks Dunn's comparison (p = 0.22) "
 "and the uncorrected one Bonferroni (p = 0.0395, as printed). Figures 2G and 2H depend on the choice between a two-group test and a two-way ANOVA.")
F+= [{'kind':'other','about':'data','severity':'minor','statement':"One bin of one correlogram in Post-surge_peak of Cross-correlation_BA-dHPC.xlsx is wrong. For HAB20_021318_TT5_1_tt_14 with HAB20_021318_TT9_1_tt_13 the bin at -165 ms holds 2459.18, where the YMax exported beneath it is 32.73 and the Peak Position -75 ms. The other 8402 correlograms agree with their exported maximum and mean.",'notebook':'reproduce_kong_2021.ipynb','output':'finding-corrupted-bin'},
 {'kind':'other','about':'data','severity':'minor','statement':"The pair HAB21_022018_TT1_1_tt_10 with HAB21_022018_TT7_1_tt_12 has two columns with different values in Pre-pellet_CC, one of them titled ShiftPred, so the sheet has 2101 columns for 2100 pairs. Nothing says what the second column is.",'notebook':'reproduce_kong_2021.ipynb','output':'sanity'}]
d['inputs'].append({'what':"The description of the Kolmogorov-Smirnov normality test in GraphPad Prism 8, read to settle how the test the Methods name computes its p-value. No data were taken from it.",'source':'https://www.graphpad.com/guides/prism/8/statistics/stat_choosing_a_normality_test.htm'})
# verification
rep=open('transcripts/kong-2021/verifier-1-report.md').read()
T={m[1]:(m[2],m[3]) for m in re.finditer(r'(?m)^\| ([\w-]+) \| (\w+) \| (.*) \|$',rep)}
B1='Report B1 and B2. The outcome stays on the exported Peak Z-score. The notebook now shows that the deposit\'s Z-score sheet lists the exported values (90 of 90 and 143 of 143), that a blank Peak Z-score always means a flat correlogram or a tied maximum, and the counts with the background Z for every pair. '
B8='Report B8. The main selection now takes the exported Peak Position, as the paper\'s program does, which adds one post-surge pair whose correlogram has a wrong bin. '
D2='Report B3. The outcome stays on the distance along x, as M3 and the Methods define it. The notes, the README and a finding say that the two-dimensional distance would reproduce the claim.'
SEL='Report B6. BA classes by O5a and from the deposit\'s class sheets, the background Z and the computed lag are now carried through as selections, and two-way ANOVA is run for every selection. '
resp={
'fig1-pair-counts':B1+B8+'The sum is now 208. The notes say that the outcome depends on the Z-score.',
'fig1e-presurge-synchrony':B1+'The counts with all BA cells, where the first bound fails, are in the notes (B7).',
'fig1g-postsurge-synchrony':B8+'The count is now 133 (14.1%, or 20.7% of the pre-surge eligible pairs).',
'figs1c-few-pairs-in-both-epochs':B1+'The share is unchanged.',
'figs1def-pellet-pairs':B1+'Report B7. The counts with all BA cells are added (105, 93, 193 and 34).',
'fig1eg-directionality':B8+'The post-surge counts are now 59 and 74. The counts with all BA cells are added (B7).',
'figs1gh-synchrony-epoch-specific':'Report B10. The notebook now says before the results that selection favours this claim. '+B8+'The post-surge dHPC-led group has 59 pairs.',
'figs1i-direction-proportions':B8+'p is now 0.490.',
'fig2b-ba-cell-types':'No change of outcome. The notes now give the counts from the class sheets under both readings.',
'fig2d-place-cell-types':'Report B4. The notes say that the counts confirm the labels and not the 25 cm rule. The notebook now shows that all field sizes are multiples of 9 cm2 and gives the types and the Figure 2D tests with a cut-off of 18 pixels (213, 22 and 84). The outcome stays, marked as assumed.',
'fig2d-distal-correlation-lower':'No change of outcome. The result with a cut-off of 18 pixels is added.',
'fig2d-distal-peak-distance-higher':'No change of outcome. The result with a cut-off of 18 pixels is added.',
'fig2d-nest-proximal-similar':'No change of outcome. The result with a cut-off of 18 pixels is added.',
'fig2f-gradient-only-with-robot-cells':SEL+'Only the classes from the rates by O5b give p < 0.05. The outcome is unchanged.',
'fig2gh-distal-robot-paired-remap':SEL+'By two-way ANOVA no selection is significant in either epoch. Report B11. The notes say that the pre-surge group is five cells of one rat. The outcome is unchanged.',
'fig2gh-nest-proximal-unaffected':SEL+'Only rate rule O4b finds a difference. The outcome is unchanged.',
'figs2-3c-residual-remapping':SEL+'The outcome is unchanged.',
'figs2-3d-both-directions-remap':'Outcome kept, disagreement recorded. A cell is counted once per group as in the other claims, from the legend of Figure 2-figure supplement 3A, and neither direction then reaches p < 0.05. After report B5 the KS test is corrected as Prism does it, and it picks the Mann-Whitney test for the led group. Once per epoch then gives p = 0.084, so both readings give not reproduced, as the report\'s B5 foresaw. The t-test once per epoch (0.037) is in the notes.',
'figs2-3e-more-pairs-after-surge':B8+'The dHPC-led counts are now 37 and 59, whose chi-square is the printed 5.042. The outcome is unchanged.',
'figs2-4d-only-distal-reduced':'Report B5. The corrected KS test picks the Mann-Whitney test, p = 0.045 in place of 0.022. The notes say that this is close to 0.05 and that counting once per epoch gives 0.085. The outcome is unchanged.',
'figs2-4eh-synchrony-without-rate-change':'Report B10. The notebook now says before the results that selection favours this claim. The outcome is unchanged.',
'fig2i-place-cell-rates-similar':'Report B5. The corrected KS test picks the Mann-Whitney test in both epochs (p = 0.24 and 0.24). The outcome is unchanged.',
'fig2j-robot-cell-rates-similar':'Report B5. The corrected KS test picks the Mann-Whitney test (p = 1.00 and 0.93). The outcome is unchanged.',
'fig4c-stimulation-remaps-distal':'Report B5. Outcome changed to partially reproduced. The uncorrected KS test rested in part on returning the printed p-values, which was choosing by outcome. The Methods name Prism, whose Kolmogorov-Smirnov normality test uses Lilliefors\' method, so the corrected test is now taken in every claim. It picks Dunn\'s comparison for Z\' (p = 0.22). The parametric result, which equals the printed p-value, is in the notes.',
'figs4-1d-stimulation-against-post':'Report B5. The corrected KS test picks Kruskal-Wallis for Z\' (p = 0.048), so that part still holds. '+D2,
'figs2-4c-robot-cells-fire-more':B8+'The outcome is unchanged.',
'figs2-1c-robot-cells-sustained':'The block stays. The comparison from 0 to 6 s was added to the notebook as a description that decides nothing.',
}
for c in ('figs2-2b-robot-post-gradient','figs2-2c-pre-post-gradient','fig4d-stimulation-gradient','figs4-1kl-no-effect-other-sessions'): resp[c]=D2
blk={}
for line in re.findall(r'(?m)^- \*\*(.*)$',rep[rep.index('**Blocked claims.**'):rep.index('## B.')]): blk[line.split(':**')[0]]=line.split(':** ')[1]
beh=['fig1b-success-rate','fig1b-foraging-latency','fig4a-stimulation-lowers-success','fig4f-no-effect-success-unchanged','app1e-residual-foraging-time']
th=['figs2-2d-theta-distal','fig4e-stimulation-theta-distal','fig4j-no-effect-theta-unchanged']
fi=['figs4-1gh-direct-modulation-not-the-cause','app1a-stationary-robot-no-remapping','app1bc-few-fast-responses','app1d-residual-remapping']
res=[]
for o in d['outcomes']:
    c=o['claim']
    if c in T: vo,why=T[c]
    else:
        assert old[c]=='blocked',c; vo='blocked'
        why=("Blocked, data_missing. No success rates or foraging times are listed." if c in beh else "Blocked, data_missing. Theta." if c in th else "Blocked, data_missing. Finer or other recordings." if c in fi
          else "The BA rates end at 6 s and the criterion needs 9 to 10 s. The session comparison from 0 to 6 s could have been run as a partial description. It would not decide the claim." if c.startswith('figs2-1c') else "Blocked, data_missing. Figure 3. No file covers these experiments.")
    r=resp.get(c,'No change.')
    if c in th or c.startswith('figs4-1gh'): r='No change. The notebook now lists every column of the place cell and stimulation tables. None holds theta power, stimulation rates or responsiveness.'
    res.append({'claim':c,'agrees':vo==old[c],'outcome':vo,'reason':why,'response':r})
d['verifications']=[{'date':'2026-12-25','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 'reviewed':("Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper's full text. Its report is transcripts/kong-2021/verifier-1-report.md. Points of the report not tied to one claim. "
 "B2 and B8, blank Peak Z-scores and Peak Position, are explained and shown in the data check. B5, the KS test is now corrected in every claim. B6, the open readings are carried through. B9, robot attempts within 10 s cannot be left out of averaged tables, no change. B11, the sizes and rats of the small groups are printed and named. "
 "Part C. The README's data section, all column headers, the repeated correlogram column, the comparison of Peak Position with the computed lag and the 18 pixel cut-off are now printed. The upstream steps cannot be checked from the deposit. The verifier found no misreading of the paper in the claims file that changes an outcome, so no question was added."),
 'results':res}]
assert sum(not r['agrees'] for r in res)==1, [r['claim'] for r in res if not r['agrees']]
from collections import Counter
cnt=Counter(o['outcome'] for o in d['outcomes']); ass=Counter(o['outcome'] for o in d['outcomes'] if o.get('assumed')); print(cnt,ass)
class D(yaml.SafeDumper): pass
open(R,'w').write(yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100,default_flow_style=False))
line=(f"Of 55 claims, {cnt['reproduced']} are reproduced, {cnt['partially_reproduced']} partially reproduced, {cnt['not_reproduced']} not reproduced and {cnt['blocked']} blocked.\n"
 f"{sum(ass.values())} outcomes rest on an assumption about a method the paper leaves open ({ass['reproduced']}, {ass['partially_reproduced']} and {ass['not_reproduced']} of the first three groups).")
# README + notebook text
OLDL="Of 55 claims, 24 are reproduced, 9 partially reproduced, 3 not reproduced and 19 blocked.\n16 outcomes rest on an assumption about a method the paper leaves open (11, 3 and 2 of the first three groups)."
p='entries/kong-2021/README.md'; s=open(p).read()
for a,b in ((OLDL,line),('| BA stimulation remaps distal cells | Reproduced (','| BA stimulation remaps distal cells | Partially reproduced ('),('Two choices matter most.','Three choices matter most.'),
 ("as the paper's program does, and several results on small groups of cells change with the selection. The\nnotebook shows each reading.","as the paper's program does, and several results on small groups of cells change with the selection. The\nKolmogorov-Smirnov test that chooses between parametric and nonparametric tests is corrected as Prism does it.\nWithout the correction the effect of BA stimulation on distal cells would be reproduced. The notebook shows\neach reading."),
 ('the alignment of the BA and dHPC histograms with the correlogram epochs.','the alignment of the BA and dHPC histograms with the correlogram epochs, repeated correlogram columns, and\nthe correlograms against their exported maximum, mean and peak position.')):
    assert a in s,a; s=s.replace(a,b)
open(p,'w').write(s)
p='entries/kong-2021/reproduce_kong_2021.ipynb'; nb=json.load(open(p)); C={c['id']:c for c in nb['cells']}
def ed(i,*prs):
    t=''.join(C[i]['source'])
    for a,b in prs:
        assert a in t,(i,a,t); t=t.replace(a,b)
    C[i]['source']=t.splitlines(True)
def res_(i,t): C[i]['source']=t.splitlines(True)
ed('c0060',('put the limits of the nest and of the proximal zone at 10 and 20.','put the limits of the nest and of the proximal zone at 10 and 20. All field sizes are multiples of 9 cm^2, which\n  suggests pixels of 3 cm (30 cm for each of the two zones, where the paper gives 25 cm for the proximal one).'),
 ('days, so the robot trials do not match.','days, so the robot trials do not match. Attempts within 10 s of the last cannot be found or left out.\n- One pair has two columns in the pre-pellet sheet, the second titled ShiftPred and with other values. The first is kept.\n- The tables have no column of theta power, of rates around the stimulation or of responsiveness.'))
ed('c0200',('207 synchronous pairs (75 and 132)','208 synchronous pairs (75 and 133)'),('With Z from all 100 bins the sum is 252,\noutside tolerance.','With Z from all 100 bins the sum is 252, and with\nthe background Z for every pair 266, both outside tolerance, so the outcome depends on the exported Z.'))
ed('c0201',('With Z from all\nbins the count is 107, outside tolerance.','With Z from all\nbins the count is 107 and with the background Z for every pair 111, both outside tolerance.'))
ed('c0202',('132 pairs','133 pairs'),('14.0%','14.1%'))
ed('c0203',('With Z from all bins it is 6.3%.','With Z from all bins it is 6.3%, and with\nthe background Z for every pair 6.4%.'))
ed('c0230',('all outside it.','and with the background Z for every\npair 132, 111, 236 and 44, all outside it.'))
ed('c0231',('58 and 74','59 and 74'),('outside it.','outside it, and with\nthe background Z for every pair all four.'))
ed('c0232',('43.9%','44.4%'),('p = 0.454. No selection gives p below 0.41.','p = 0.490. No selection gives p below 0.31.'))
ed('c0330',("the deposit's own. One pixel","the deposit's own, so this confirms its labels and not the 25 cm rule. With a proximal zone that ends at pixel 18\n(25 cm, if a pixel is 3 cm) the counts are 213, 22 and 84, the proximal one just outside tolerance. One pixel"))
ed('c0420',('r = -0.057, p = 0.60','r = -0.052, p = 0.63'),('(p = 0.25)','(p = 0.23)'),('computed from the rates (r','computed from the rates by O5b (r'))
ed('c0421',('p = 0.036 for pre-surge','p = 0.037 for pre-surge'),('5 against 12 cells','5 against 12 cells, the five all from one rat'),('By two-way ANOVA with Bonferroni neither is significant (0.19 and 0.38).','By two-way ANOVA with Bonferroni neither is significant (0.19 and 0.38),\nnor is either in any other selection.'))
ed('c0422',('p = 0.73 and 0.30.','p = 0.73 and 0.33.'))
ed('c0423',('or rate rule O4b (0.072).','rate rule O4b (0.072) or any computed\nBA classes (0.097 to 0.93).'))
res_('c0470','''**Result: figs2-3d-both-directions-remap not reproduced (rests on an assumption).** Robot-paired distal cells have the
lower Z' whether they lead (p = 0.066) or follow (p = 0.117), and neither reaches p < 0.05. Counting once per epoch, the
second gives p = 0.084, and 0.037 by the t-test that the KS test does not pick. It is 0.022 with Z from all bins. No reading
makes both significant.
''')
ed('c0471',('(37 to 58, p = 0.031','(37 to 59, p = 0.025, the printed values'))
res_('c0472','''**Result: figs2-4d-only-distal-reduced reproduced (rests on an assumption).** 0.221 for distal against 0.454 for nest and
proximal cells, p = 0.045 (Mann-Whitney), between the pre-robot and robot sessions. This is close to 0.05, and counting a
cell once per epoch gives p = 0.085. Between the pre- and post-robot sessions p = 0.96. With rate rule O4b the first
comparison gives p = 0.29.
''')
ed('c0521',('p = 0.51 before and 0.24','p = 0.24 before and 0.24'))
ed('c0522',('p = 0.58 before and 0.91','p = 1.00 before and 0.93'))
res_('c0580','''**Result: fig4c-stimulation-remaps-distal partially reproduced (rests on an assumption).** Distal cells have the larger
distance along x (medians 15 and 4 pixels, Dunn p < 0.0001). Their Z' is lower than that of nest cells (0.420 against 0.529),
but with p = 0.22 (Dunn, picked by the KS test with Lilliefors' correction). The parametric comparison gives p = 0.0395, the
paper's value. The uncorrected KS test picks that one, and the claim would then be reproduced.
''')
ed('c0640',('(ANOVA p = 0.0325)','(Kruskal-Wallis p = 0.048, ANOVA p = 0.0325)'))
ed('c0700',('there are no spike times to extend them.','there are no spike times to extend them. From 0 to 6 s the Robot cells are above both other sessions in every bin (Dunn p <= 0.0052).'))
ed('c0710',(OLDL,line),('| fig4c-stimulation-remaps-distal | reproduced, assumed |','| fig4c-stimulation-remaps-distal | partially reproduced, assumed |'),
 ('- The tests are chosen by an uncorrected Kolmogorov-Smirnov test.',"- The tests are chosen by a Kolmogorov-Smirnov test with Lilliefors' correction, as Prism computes it. Without the\n  correction fig4c would be reproduced."),
 ("- Peak Z-scores are blank for some pairs that would pass the threshold, without a reason given.","- Peak Z-scores are blank where several bins share the highest value, which the README does not say."),
 ('six listed pairs','five listed pairs'),("and trial counts that differ from the paper's.","trial counts that differ from the paper's, one wrong bin in a correlogram and one pair with two columns."))
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
cp attempts/kong-2021-01.yaml $TMPDIR/rec.bak; python3 $TMPDIR/edit2.py && (time python tools/entry.py all entries/kong-2021) 2>&1 | tail -20; git diff --stat; date -u
grep -n -i "rather\|—" entries/kong-2021/*.md entries/kong-2021/kong.py entries/kong-2021/*.ipynb attempts/kong-2021-01.yaml | cut -c1-200; grep -n "KS\b\|picks\|Lilliefors\|uncorrected" entries/kong-2021/*.ipynb | cut -c1-220; grep -n "5.0 *[0-9]* pairs\|58 \| 132\|0\.454\|p = 0.91" attempts/kong-2021-01.yaml | head -20
```

```
Counter({'reproduced': 23, 'blocked': 19, 'partially_reproduced': 10, 'not_reproduced': 3}) Counter({'reproduced': 10, 'partially_reproduced': 4, 'not_reproduced': 2})
Installed kernelspec registry-kong-2021 in executed/kong-2021/.venv/share/jupyter/kernels/registry-kong-2021
0 error(s)
pass  reproduce_kong_2021.ipynb  (35 s)

real	0m48.748s
user	0m43.803s
sys	0m3.504s
 attempts/kong-2021-01.yaml                  | 911 +++++++++++++++++++++-------
 entries/kong-2021/README.md                 |  15 +-
 entries/kong-2021/kong.py                   |  55 +-
 entries/kong-2021/reproduce_kong_2021.ipynb | 309 +++++++---
 tools/build_site.py                         | 595 +++++++++++++-----
 tools/site_assets/app.css                   |  18 +-
 tools/site_assets/list.js                   |  29 +-
 7 files changed, 1432 insertions(+), 500 deletions(-)
Fri Dec 25 22:27:07 UTC 2026
420:    "    book, name, label = kong._BLOCKS[e]\n",
510:    "Two-group and three-group tests are chosen by a Kolmogorov-Smirnov test with Lilliefors' correction, which is\n",
970:    "        for test, key in ((\"KS with Lilliefors' correction\", \"lilliefors_p\"), (\"KS uncorrected\", \"ks_p\")):\n",
[... 14 more lines not kept]
```

**Agent**

The entry passes its checks and re-ran cleanly in 35 s. As a last step, I'm checking the numbers I typed into the conclusions against the executed outputs.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,re,yaml
nb=json.load(open('executed/kong-2021/reproduce_kong_2021.ipynb'))
d=yaml.safe_load(open('attempts/kong-2021-01.yaml'))
out=''.join(''.join(o.get('text',[])) for c in nb['cells'] for o in c.get('outputs',[]))
nums=[float(x) for x in re.findall(r'-?\d+\.?\d*(?:e-?\d+)?',out)]
def ok(t):
    v=float(t); k=len(t.split('.')[1]) if '.' in t else 0
    return any(abs(round(abs(n),k)-abs(v))<1e-9 for n in nums)
for o in d['outcomes']:
    if o['outcome']=='blocked': continue
    m=[t for t in re.findall(r'(?<![\w.])\d+\.\d+',o['notes']) if not ok(t)]
    if m: print(o['claim'],'not printed:',m)
s=''.join(''.join(c['source']) for c in nb['cells'] if c['cell_type']=='markdown')
for o in d['outcomes']:
    w=o['outcome'].replace('_',' '); a=', assumed' if o.get('assumed') else ''
    if o['outcome']!='blocked':
        assert f"| {o['claim']} | {w}{a} |" in s,o['claim']; assert f"**Result: {o['claim']} {w}" in s,o['claim']
print('errors',sum(x.get('output_type')=='error' for c in nb['cells'] for x in c.get('outputs',[])))
v=d['verifications'][0]['results']; print(len(v),[(r['claim'],r['outcome']) for r in v if not r['agrees']])
E
git diff --stat -- claims questions; git status --short -- attempts entries claims questions transcripts; git diff entries/kong-2021/README.md | grep '^[+-]'
```

```
figs1def-pellet-pairs not printed: ['26.1', '31.9']
fig2d-place-cell-types not printed: ['27.5']
errors 0
55 [('figs2-3d-both-directions-remap', 'partially_reproduced')]
 M attempts/kong-2021-01.yaml
 M entries/kong-2021/README.md
 M entries/kong-2021/kong.py
 M entries/kong-2021/reproduce_kong_2021.ipynb
--- a/entries/kong-2021/README.md
+++ b/entries/kong-2021/README.md
-| BA stimulation remaps distal cells | Reproduced (rests on an assumption) |
+| BA stimulation remaps distal cells | Partially reproduced (rests on an assumption) |
-Of 55 claims, 24 are reproduced, 9 partially reproduced, 3 not reproduced and 19 blocked.
-16 outcomes rest on an assumption about a method the paper leaves open (11, 3 and 2 of the first three groups).
+Of 55 claims, 23 are reproduced, 10 partially reproduced, 3 not reproduced and 19 blocked.
+16 outcomes rest on an assumption about a method the paper leaves open (10, 4 and 2 of the first three groups).
-Two choices matter most. The peak distance is taken along the x-axis, as the paper's Methods define it,
+Three choices matter most. The peak distance is taken along the x-axis, as the paper's Methods define it,
-notebook shows each reading.
+Kolmogorov-Smirnov test that chooses between parametric and nonparametric tests is corrected as Prism does it.
[... 5 more lines not kept]
```

**Agent**

The round 1 revision of `kong-2021-01` is finished. The entry re-ran without errors and passes its checks. The totals are now 23 reproduced, 10 partially reproduced, 3 not reproduced and 19 blocked. Nothing is committed.

**Outcomes**
- **`fig4c-stimulation-remaps-distal`** changes from reproduced to partially reproduced.
  - The verifier noted that I had justified the uncorrected Kolmogorov-Smirnov (KS) test partly because it returned the printed p-values.
  - The Methods name Prism, whose documentation says it computes this test with Lilliefors' method, so every claim now uses the corrected test.
  - For spatial correlation that gives p = 0.22. The paper's 0.039 matches the parametric test, and the notes say so.
- **`figs2-3d-both-directions-remap`** stays not reproduced, where the verifier would give partially reproduced. With the corrected test, counting a cell once or once per epoch gives the same outcome. The disagreement is recorded.
- The other 53 outcomes are unchanged, and the verifier agreed with them.

**Corrected or added**
- **Pair selection:** it now uses the exported Peak Position, as the paper's program does. This adds one pair after the surge (133). The dHPC-led counts, 37 and 59, give the printed chi-square of 5.042.
- **Blank Peak Z-scores:** they occur only where a correlogram is flat or several bins tie for the highest value. I lowered that finding from major to minor.
- **Choice of Z-score:** the authors' own sheet lists the exported Peak Z-scores, which supports the main choice. Counting the blank pairs would put the Figure 1 counts outside tolerance, and the notes say this.
- **Readings:** more BA cell classifications and Z-score choices now run through the synchrony and pairing claims, and the two-way ANOVA covers every selection where it applies.
- **Other outputs requested:** I added counts with all BA cells, an 18-pixel cut-off for place cell types, the README's data section, all column headers and a 0 to 6 s description for `figs2-1c`.
- **New minor findings:** one correlogram bin is wrong (2459 where the exported maximum is 32.7), and one pair has two columns with different values.

**Not done**
- Outcomes based on peak distance still use the distance along the x-axis, as the Methods define it. The notes say where the two-dimensional distance would reproduce the claim.
- Robot attempts within 10 s of the previous one cannot be excluded, and the steps before the deposited tables cannot be checked from this dataset.
- I added no question for a reader, because the verifier found no misreading of the paper that changes an outcome.

## End of run

39 turns, 9 minutes, $4.16 at API prices, result: success.
