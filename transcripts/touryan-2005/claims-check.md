# touryan-2005 · claims-check · run 50976140078

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims; wc paper/*.txt claims/touryan-2005.yaml; python tools/claims_check.py claims/touryan-2005.yaml paper/*.txt; grep -n -i -A60 "reader" docs/protocol.md | head -220
```

**Agent calls Read**

```json
{
 "file_path": "claims/touryan-2005.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Touryan, Felsen & Dan (2005), "Spatial Structure of Complex Cell Receptive Fields
2	# Measured with Natural Images", Neuron 45, 781-791, tested on CRCNS:pvc-2.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, main text and Experimental Procedures in full
7	# (paper/10.1016-j.neuron.2005.01.029.txt), with the PDF pages opened for Figures 2 to 8 and for the
8	# equations the text garbles. Supplement: two figures (S1 and S2, simulations of model cells) that are
9	# not under paper/ and were not read. No result on recorded cells rests on them. The two claims about
10	# them (figs1-, figs2-) are written from what the main text says and give no numbers.
11	# The paper links to no analysis code. pvc-2's documentation (its readme) was read as a description
12	# only; no data file was opened, and no claim comes from the readme.
13	#
14	# DATA THE PAPER USED
15	# Single units in area 17 (V1) of anesthetized adult cats (2 to 6.5 kg), tungsten electrodes, all
16	# layers. 25 complex cells form the main sample (Figures 2E and 4B), 14 of the complex cells were
17	# also tested with random stimuli (Figure 7). The number of cats is not given.
18	# Cell selection (Recording): excluded when the mean rate to natural images was below 1 spike/s or
19	# when responses were not significantly correlated between repeats of the same stimulus; simple cells
20	# (clear ON and OFF subregions and first harmonic to DC ratio above 1 for the best drifting grating)
[... 521 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 145,184p docs/protocol.md; sed -n 1,470p paper/10.1016-j.neuron.2005.01.029.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 471,922p paper/10.1016-j.neuron.2005.01.029.txt; cat paper/pvc-2.data-description.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2005.01.029.txt",
 "limit": 420
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2005.01.029.txt",
 "offset": 421,
 "limit": 400
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/pvc-2.data-description.txt; tail -40 claims/steinmetz-2019.yaml; grep -n "data: elsewhere" claims/*.yaml | head -5; which pdftoppm; python -c "import fitz"; cat papers/datasets/touryan-2005.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2005.01.029.txt",
 "offset": 805
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2005.01.029.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The PDF and text settle most points. Next I'll make the corrections the paper supports.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/touryan-2005.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""#     images; (b) contrast scaled so that the largest feature contrast equals the largest one measured.
""","""#     images; (b) contrast scaled so that the largest feature contrast equals the largest one measured.
#     The orientation of the gratings for the spatial frequency curve is not given; the reading is each
#     subunit's preferred orientation, by analogy with the optimal spatial frequency of M5.
""")
r("""  source: Results, paragraph 1 (before Subunits of Complex Cell RFs); Figure 2C
""","""  source: Results, paragraph 1 (before Subunits of Complex Cell RFs); Figure 2C; stated for the subunits in
    general in Discussion, paragraph 1
""")
r("""are well approximated by Gabor functions, with similar spatial frequencies for the two.
""","""are well approximated by Gabor functions, with similar spatial frequencies for the two in
    all cases.
""")
r("""    frequencies differ by less than 20% of their mean in most cells; both distributions are shown.
""","""    frequencies differ by less than 20% of their mean in every cell, as the paper says "in all cases";
    partially reproduced (this file's rule) when the frequencies meet this in most cells but not all.
    Both distributions are shown.
""")
r("""    The absolute phase difference is folded to 0 to 180 degrees, as the sign of an eigenvector is
    arbitrary. The paper""","""    The absolute phase difference is folded to 0 to 180 degrees. The sign of an eigenvector is
    arbitrary, and flipping one turns a difference d into 180 - d, which this folding does not remove;
    the paper gives no sign convention. Folding to 0 to 90 degrees is not a reading, as a mean of 89.5
    with an SD of 5.8 needs values above 90. The mean is taken with the signs as computed, and its
    range over all sign choices is shown; when only some choices fall within tolerance, the outcome
    rests on an assumption. The paper""")
r("""derived from the significant eigenvectors correlates with
    the measured one""","""derived from the significant eigenvectors closely matches
    the measured one""")
r("""does not say whether the Gaussian has an offset. Reproduced when both values are within tolerance.
""","""does not say whether the Gaussian has an offset. Reproduced when both values are within tolerance
    or the difference is smaller than 6.3 degrees with r within tolerance or higher.
""")
r("""  statement: Without normalizing the natural images by their power spectrum, the analysis does not identify the
    subunits of a simulated complex cell; with it, it does.
""","""  statement: Normalizing the natural images by their power spectrum is crucial for the analysis to identify the
    subunits of a simulated complex cell.
""")
r("""    M2. The reading for the model is""","""    M2. The cutoff is not given. Readings are (a) all eigenvectors normalized (100%), as the text cites Figure
    S1 before it introduces the cutoff; (b) the 35% cutoff (O1). The reading for the model is""")
r("""cell of figs1-normalization-needed is analysed at the 35% cutoff over repeated simulations. False
""","""cell of figs1-normalization-needed is analysed over repeated simulations. The cutoff and the number of
    simulations are not given; the reading for the cutoff is 35% (O1). False
""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-22
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Opening comment, O6. Named as open the grating orientation used for the derived spatial frequency curve, which the paper does not give and three claims use.
  - fig2c-oriented-on-off-subregions. Added Discussion, paragraph 1 to the source. The Results sentence is about one example cell; the Discussion says it of the subunits in general, as the statement does.
  - fig3a-gabor-profiles. The paper says the frequencies were similar "in all cases"; the statement left this out and the criterion asked only for most cells. Both now say all, with most cells as partial.
  - fig3a-quadrature-phase. The criterion said that folding to 0 to 180 degrees deals with the arbitrary sign of an eigenvector. It does not, as a flip turns d into 180 - d. Named the sign convention as open and said how it is handled.
  - fig4b-tuning-bandwidth. The statement said "correlates with"; the paper says the derived tuning "closely matched" the measured one in bandwidth too. The criterion failed a closer match than the paper's; it now accepts one, as fig4b-preferred-orientation does.
  - figs1-normalization-needed. The statement gave outcomes with and without normalization that the main text does not state; it now says "crucial", as the paper does. Named the cutoff as open, since the text cites Figure S1 before it introduces the cutoff.
  - figs2-second-criterion-reduces-false-positives. Said that the cutoff and number of simulations are not given and that 35% is a reading.
  - Open. Figures S1 and S2 are not under paper/, so the two claims on them cannot be checked against the figures and their models are this file's readings.
  - Open. The paper gives no measure or test for fig2c, fig2d, fig3a-gabor-profiles, fig5b, fig5c, fig5d, fig7-linear-rf-no-structure and methods-spatiotemporal-same-profile. The thresholds there are this file's own, marked as such in the file, and outcomes near them rest on an assumption.
  - Open. The test behind p > 0.50, p > 0.95 and p = 0.057 is not named in the paper (O10), so the choice of the Wilcoxon signed rank test for the two claims of absence is an assumption.
  - Open. No claim covers the remark that the additional eigenvectors of the 3 cells with more than two have more complex structure and are probably artifacts of higher-order correlations (Results, Subunits of Complex Cell RFs, paragraph 1). It is secondary, with no figure of recorded cells and no measure.
"""
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/touryan-2005.yaml paper/10.1016-j.neuron.2005.01.029.txt; grep -niE "rather|—" claims/touryan-2005.yaml; grep -n "this$\|file's" claims/touryan-2005.yaml | head -40; git status --short; python -c "
import yaml;d=yaml.safe_load(open('claims/touryan-2005.yaml'));print(all(isinstance(c,str) for c in d['checks'][0]['changes']),len(d['claims']))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/which the paper does not give and three claims use\./which the paper does not give (used in fig5d-spatial-frequency-bias and fig7c-spatial-frequency-depends-on-cutoff)./' claims/touryan-2005.yaml && python tools/claims_check.py claims/touryan-2005.yaml paper/10.1016-j.neuron.2005.01.029.txt; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/touryan-2005.yaml: 29 claims, 29 quotes, 4 statistical values, 0 problems` (rerun after my edits).

I checked every claim against the text and the PDF figures. The expected values, tolerances, p-values and upper-bound equation match the paper. No claim comes from any other source, and no claim id changed.

**Changes, by claim**
- **Opening comment, O6:** the paper does not give the grating orientation used for the derived spatial frequency curve. It is now listed as open, with a reading.
- **`fig2c-oriented-on-off-subregions`:** I added Discussion, paragraph 1 to the source. The Results sentence covers one example cell, and the Discussion makes the general statement.
- **`fig3a-gabor-profiles`:** the paper says "in all cases". The statement and criterion now say so, and "most cells" counts as partial.
- **`fig3a-quadrature-phase`:** the criterion wrongly said that folding to 0 to 180 degrees removes the arbitrary sign of an eigenvector. A sign flip still turns d into 180 - d. The sign convention is now named as open, with a rule for handling it.
- **`fig4b-tuning-bandwidth`:** "correlates with" is now "closely matches", as in the paper. The criterion no longer fails agreement better than the paper's.
- **`figs1-normalization-needed`:** the statement now says only that normalization is "crucial", as the main text does. The cutoff is named as open, with 100% and 35% as readings.
- **`figs2-second-criterion-reduces-false-positives`:** the cutoff and number of simulations are now marked as not given.

**What remains open** (recorded under `checks`)
- Figures S1 and S2 were not supplied, so the two claims on them rest on the main text and on assumed models.
- Eight claims have no measure or test in the paper. Their thresholds are the file's own and are marked as such.
- The paper does not name the test behind p > 0.50, p > 0.95 and p = 0.057. Using the Wilcoxon signed rank test for the two claims of no difference is an assumption.
- No claim covers the remark that the extra eigenvectors in 3 cells are complex and probably artifacts. It is secondary and has no measure.

**Ready:** yes, `ready: true`. Nothing was committed or pushed.

## End of run

12 turns, 2 minutes, $1.20 at API prices, result: success.
