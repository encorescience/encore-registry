# locatelli-2021 · claims-check · run 50779644996

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/; cat claims/locatelli-2021.yaml; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/locatelli-2021.yaml"
}
```

```
1	# Claims for Locatelli, Soda, Montagna, Tritto, Botta, Prestori & D'Angelo (2021), J Neurosci
2	# 41(15):3307-3319, doi:10.1523/jneurosci.3013-19.2020, tested on EBRAINS JNFA-HDP.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
4	# protocol as stated in docs/protocol.md (version pilot-20).
5	#
6	# Text read. The version of record (PDF supplied by a person, text extracted with PyMuPDF), main
7	# text, Materials and Methods, figure legends and Table 1. The paper cites no supplement or
8	# extended data, and links no analysis code; analyses were done in pClamp10, MiniAnalysis,
9	# OriginPro 8 and AIW-5.2 (Materials and Methods). The PDF could not be rendered here, so no
10	# figure was read beyond its legend.
11	#
12	# Glyphs in the extracted text. A plus-minus sign prints as "6" and a minus sign as an unreadable
13	# glyph; the micro sign is lost, so micrometres, micromolar and microseconds print as "mm", "mM"
14	# and "ms" (for example "220mm-thick" slices, "10 mM" gabazine, "200-ms" stimulus pulses). Values
15	# below are read accordingly; where the unit stays in doubt the criterion says so.
16	#
17	# Data the paper used. Whole-cell patch-clamp recordings from the soma of Golgi cells in acute
18	# parasagittal cerebellar vermis slices (220 um) of GlyT2-GFP mice, P16 to P21, either sex, at
19	# 32 C, with gabazine (10 uM) and strychnine (1 uM) in the bath. 119 cells in all (passive
20	# properties, resting potential, sEPSC frequency and Rs are given for n = 119). Recordings at
[... 934 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "Reader" docs/protocol.md | head; python tools/claims_check.py claims/locatelli-2021.yaml paper/10.1523-jneurosci.3013-19.2020.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 43,140p docs/protocol.md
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
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 140,200p docs/protocol.md; wc -l paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.3013-19.2020.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.3013-19.2020.txt",
 "offset": 671,
 "limit": 90
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Checker reports one problem: the Fig. 5A p-value of 3.7e-6, which the text prints with an unreadable minus glyph. I've read the paper and am now making corrections.

**Agent calls Bash**

```bash
cd  python - <<'E'
import re
s=open('claims/locatelli-2021.yaml').read()
def rep(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
rep("""# 0.002 in the legend.
""","""# 0.002 in the legend. D-APV LTP Vhold is n = 6 in the Results and n = 5 in Table 1; the Table 1
# footnote's F(7, 37) fits n = 6.
""")
rep("""  criterion: From the IV (voltage-step) recordings in voltage clamp at a holding potential of -70
    mV (Materials and Methods, Electrophysiological recordings), excluding cells whose basal
    current at -70 mV is more negative than -150 pA. The paper says only""","""  criterion: From voltage-clamp responses to voltage steps (Results, paragraph 1), excluding cells
    whose basal current at -70 mV is more negative than -150 pA (Materials and Methods,
    Electrophysiological recordings). The holding potential for the steps is not given; the
    reading is -70 mV, the holding used for EPSCs. The paper says only""")
rep("""  quote: typical single-spike rhythmic firing (1–10 Hz; Fig. 1B; Forti et al., 2006; Cesana et al.,
    2013) from an average membrane potential
""","""  quote: typical single-spike rhythmic firing (1–10 Hz; Fig. 1B; Forti et al., 2006; Cesana et al.,
    2013) from an average membrane potential Vm = �50.0 6 0.6 mV (n = 119)
""")
rep("""    interspike trough or the potential between spikes. Reproduced""","""    interspike trough or the potential between spikes. The 1 to 10 Hz range is given, with
    citations, among the features by which Golgi cells were identified, so it is also a selection
    rule; the per-cell rates are reported against it. Reproduced""")
rep("""    baseline noise SD and 0.2 ms bins, with 5 times SD as a variant); the latency is to (a) the
    event onset, or (b) the event peak. The paper used single stimuli at 0.1 Hz; with a 50 Hz
    train the readings are (c) the first pulse of each train only, or (d) every pulse. The""","""    baseline noise SD and 0.2 ms bins, with 5 times SD as a variant); the latency is to (a) the
    event onset, or (b) the event peak. The paper used single stimuli at 0.1 Hz; if only
    trains are available, the first pulse of each train is the nearest to the paper, and later
    pulses are shown as a variant that does not count toward reproduction. The""")
rep("""  criterion: Same detection, histogram and fitting method and the same open readings as
    fig1c-isolated-mepsc-latency. Peaks are assigned to the first, second, third or fourth
    position in order of latency within each cell, and the mean over cells having that peak is
    compared.""","""  criterion: Same detection, histogram and fitting method and the same open readings as
    fig1c-isolated-mepsc-latency. The cells are the 85 of the 93 multi-EPSC cells that have a
    first narrow peak (the other 8 had isolated d-EPSCs). The paper does not say how later peaks
    are grouped across cells. Open, with readings. (a) peaks are assigned to the second, third or
    fourth position in order of latency within each cell; (b) each peak is assigned to the
    nearest of the reported group latencies (4.3, 6.7, 10.4 ms). The mean over cells having that
    peak is compared.""")
# new claim after multimodal
rep("""- id: fig2ab-ltd-tbsdep
""","""- id: fig1c-isolated-depsc-latency
  statement: In 8 cells d-EPSCs were isolated, with no monosynaptic peak, and their latency
    histograms peaked at 4.3 +- 0.4 ms (n = 6), 6.5 +- 0.4 ms (n = 6) and 10.3 +- 0.2 ms (n = 2).
  source: Results, EPSCs evoked in Golgi cells by mossy fiber stimulation, paragraph 1; Figure 1C
  quote: In some cells (n = 8) d-EPSCs were isolated [peaking at 4.3 6 0.4 ms (n = 6), 6.56 0.4 ms
    (n = 6), 10.3 6 0.2 (n = 2), respectively].
  depends_on:
  - fig1c-isolated-mepsc-latency
  expected:
  - quantity: fraction of cells with isolated d-EPSCs
    value: 0.067
    tolerance: 0.007
  - quantity: first d-EPSC peak latency
    value: 4.3
    tolerance: 0.4
    unit: ms
  - quantity: second d-EPSC peak latency
    value: 6.5
    tolerance: 0.4
    unit: ms
  - quantity: third d-EPSC peak latency
    value: 10.3
    tolerance: 0.2
    unit: ms
  criterion: Same detection, histogram and fitting method and the same open readings as
    fig1c-isolated-mepsc-latency and fig1c-multimodal-latency (8 of 119 cells; "6.56 0.4" read
    as 6.5 +- 0.4 by the plus-minus glyph). A cell has isolated d-EPSCs when its histogram has
    later peaks and no narrow peak near 2 ms. Reproduced when under one reading the first two
    peak means are within tolerance; the fraction is reported, and it is tested only if the
    cells are a comparable sample.
- id: fig2ab-ltd-tbsdep
""")
rep("""    printed suggests an adjusted R2, which is reported alongside. Reproduced""","""    printed suggests an adjusted R2, which is reported alongside. The cells are not identified:
    n = 8 (LTP) and n = 12 (LTD) match none of the groups of Table 1 (control 6 and 7), and
    cells with isolated inputs have no ratio. The reading is every cell with both m-EPSC and
    d-EPSC that showed LTP or LTD after TBS, the count is reported against 8 and 12, and the
    control cells alone are a variant. Reproduced""")
rep("""    reproduced when two or three do.
  depends_on:
  - fig1c-isolated-mepsc-latency
""","""    reproduced when two or three do.
  depends_on:
  - fig1c-isolated-mepsc-latency
  - fig1c-isolated-depsc-latency
""")
rep("""    counts it. Reproduced when under one reading both reductions are within tolerance, the
    m-EPSC paired test gives p < 0.05, and the unpaired tests against control (LTD magnitude,
    Vjump, fTBS) give p >= 0.05.""","""    counts it, at p <= 0.05. The paper does not say whether the LTD magnitude compared with
    control is the m-EPSC or the d-EPSC change; the Figure 6C legend makes the statement on the
    m-EPSC time course, so the m-EPSC is the reading and the d-EPSC a variant. Excitation is
    Vjump. Reproduced when under one reading both reductions are within tolerance, the m-EPSC
    paired test gives p < 0.05, the d-EPSC paired test gives p <= 0.05, and the unpaired tests
    against control (LTD magnitude, Vjump, fTBS) give p >= 0.05; partially reproduced when all
    hold but the d-EPSC paired test.""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-21
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - golgi-passive-properties, criterion. Removed the "IV" protocol and the -70 mV step holding as if from the Methods; they come from the dataset description, and the paper says only "responses to voltage steps". The holding is now an open detail with -70 mV as the reading.
  - golgi-resting-potential-firing, quote extended to the Vm value it rests on; criterion notes that the 1 to 10 Hz range is one of the paper's identification features (with citations), so it is also a selection rule.
  - fig1c-isolated-mepsc-latency, criterion. The "every pulse of a 50 Hz train" reading came from the dataset description, not the paper, which used single stimuli at 0.1 Hz; it is now a variant that does not count toward reproduction.
  - fig1c-multimodal-latency, criterion. Assigning later peaks by order within each cell was a method the paper does not give; it is now open with two readings (order within cell, nearest reported group latency). Named the 85 cells (85 + 8 isolated d-EPSC cells = 93).
  - fig1c-isolated-depsc-latency, new claim. The 8 cells with isolated d-EPSCs and their peak latencies (Results, paragraph on EPSCs evoked by mossy fiber stimulation) had no claim, and Figure 3 uses isolated d-EPSC cells.
  - fig3ab-isolated-inputs, depends_on. Added fig1c-isolated-depsc-latency, which classifies the isolated d-EPSC cells.
  - fig2d-ratio-no-correlation, criterion. The n = 8 and n = 12 cells match no group in Table 1 and the paper does not identify them; this is now named as open, with a reading and a variant.
  - fig6cd-apv-ltd-intact, criterion. The d-EPSC LTD (p = 0.05, counted as significant) was stated but not required; it is now required at p <= 0.05, as for the nifedipine Vjump, with a partial outcome without it. Named the LTD magnitude compared with control as open (m-EPSC reading, from the Figure 6C legend; d-EPSC variant).
  - Opening comment. Added the D-APV LTP n mismatch (6 in the Results, 5 in Table 1; the ANOVA df fit 6).
  - Open. fig5a-calcium-hyp-greater p = 3.7e-6 is printed with an unreadable minus glyph ("3.7e�6"), so the checker cannot find it; read by hand as 3.7e-6, correct.
  - Open. fig7ab-blockers-basal, the printed mibefradil m-EPSC (-6.5 +- 1.5%, n = 6, p = 0.16) and nifedipine d-EPSC (-16.8 +- 1.36%, n = 5, p = 0.7) do not agree with paired t tests; the claim is judged on the tests alone, so the outcome does not rest on them.
  - Open. Table 1 labels the -58.2 mV LTP group nifedipine and the -43.5 mV LTD group mibefradil in the extracted text, against the Results; the PDF was not rendered to see whether this is a column-extraction artifact.
"""
open('claims/locatelli-2021.yaml','w').write(s)
E
python tools/claims_check.py claims/locatelli-2021.yaml paper/10.1523-jneurosci.3013-19.2020.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -i 's/The cells are not identified:$/The cells are not identified;/' claims/locatelli-2021.yaml; grep -n ': [^ ]' claims/locatelli-2021.yaml | grep -vE '^\s*[0-9]+:\s*(- )?[a-z_]+: ' | head; python tools/claims_check.py claims/locatelli-2021.yaml paper/10.1523-jneurosci.3013-19.2020.txt; grep -n "—\|rather" claims/locatelli-2021.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I checked `claims/locatelli-2021.yaml` against the paper and the file is ready for an attempt. The only problem the checker reports is one p-value it can't match because of a garbled glyph; I confirmed it by reading.

**Checker result:** `claims/locatelli-2021.yaml: 30 claims, 30 quotes, 62 statistical values, 1 problems`. The problem is `fig5a-calcium-hyp-greater` p = 3.7e-6: the text prints it as "3.7e�6", with the minus sign lost. Read by hand, the value is right.

**Changes, by claim:**
- **golgi-passive-properties:** the criterion described an "IV" protocol and a -70 mV holding for the voltage steps as if from the Methods. Both came from the dataset description; the paper only says "responses to voltage steps". The holding potential is now marked open, with -70 mV as the reading.
- **golgi-resting-potential-firing:** the quote now runs on to the Vm value (-50.0 mV) the claim rests on. The criterion now says the 1 to 10 Hz firing range is one of the features the paper used to identify Golgi cells, so it is also a selection rule.
- **fig1c-isolated-mepsc-latency:** the "every pulse of a 50 Hz train" reading came from the dataset description, not the paper, which used single stimuli at 0.1 Hz. It is now a variant that does not count toward reproduction.
- **fig1c-multimodal-latency:** assigning later peaks by their order within each cell was not the paper's method. How peaks are grouped across cells is now open, with two readings: order within the cell, or the nearest reported group latency. The criterion now names the 85 cells (85 plus 8 with isolated d-EPSCs makes the 93).
- **fig1c-isolated-depsc-latency (new claim):** the 8 cells with isolated d-EPSCs and their peak latencies had no claim, although Figure 3 uses such cells.
- **fig3ab-isolated-inputs:** now depends on the new claim.
- **fig2d-ratio-no-correlation:** the paper does not say which cells make up n = 8 (LTP) and n = 12 (LTD), and those counts match no group in Table 1. This is now marked open, with a reading and a variant.
- **fig6cd-apv-ltd-intact:** the d-EPSC LTD (printed p = 0.05) was in the statement but not required. It is now required at p <= 0.05, with a partial outcome if it fails. Whether "LTD magnitude against control" means the m-EPSC or the d-EPSC is now open: m-EPSC is the reading, following the Figure 6C legend, and d-EPSC a variant.
- **Opening comment:** added that the D-APV LTP group has n = 6 in the Results and n = 5 in Table 1. The Table 1 ANOVA degrees of freedom fit n = 6.

All changes and open items are recorded under `checks` with `ready: true`. Nothing is committed.

**Still open:**
- The Fig. 5A p-value above, which the checker cannot match.
- **fig7ab-blockers-basal:** two printed results don't fit their paired t tests (mibefradil m-EPSC -6.5 ± 1.5%, p = 0.16; nifedipine d-EPSC -16.8 ± 1.36%, p = 0.7). The claim is judged on the tests alone, so its outcome does not depend on these numbers.
- **Table 1:** the drug labels appear swapped against the Results, with nifedipine at -58.2 mV and mibefradil at -43.5 mV. I could not render the PDF to tell whether this is just how the table's columns were extracted.

## End of run

10 turns, 2 minutes, $0.97 at API prices, result: success.
