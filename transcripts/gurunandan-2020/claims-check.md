# gurunandan-2020 · claims-check · run 52963006320

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims docs; wc paper/*.txt; python tools/claims_check.py claims/gurunandan-2020.yaml paper/*.txt; cat claims/gurunandan-2020.yaml
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3a8fc3d0-a26b-435d-8d39-3eba6d53478e/tool-results/b5vhqtznm.txt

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

**Agent calls Bash**

```bash
ls -la paper docs; wc paper/*.txt; python tools/claims_check.py claims/gurunandan-2020.yaml paper/*.txt; grep -n "Reader\|^#" docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/gurunandan-2020.yaml"
}
```

```
1	# Claims for Gurunandan, Arnaez-Telleria, Carreiras & Paz-Alonso (2020), "Converging Evidence for
2	# Differential Specialization and Plasticity of Language Systems", Journal of Neuroscience,
3	# doi:10.1523/jneurosci.0851-20.2020, tested on OPENNEURO:ds003542 (Experiment I) and
4	# OPENNEURO:ds003545 (Experiment II).
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
6	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
7	#
8	# Text read. The article as served by PubMed Central (PMC7726546, JATS), in
9	# paper/10.1523-jneurosci.0851-20.2020.txt, with Introduction, Methods, Table 1, Results, Discussion and
10	# legends of Figures 1 to 5. The text cites no supplement or extended data. No PDF and no figure images
11	# were supplied. Values shown only in the figures were therefore NOT READ. They are the Pearson r and
12	# Cohen's q of Figure 3, the Cohen's d of Figure 4, the joint distribution difference values of Figure 5,
13	# and the means and SDs of Figures 1, 2 and 4. The claims on them rest on what the text says.
14	#
15	# Code. The text links no analysis code, so every method below is from the Methods, Results or legends.
16	#
17	# Datasets. The titles and archive descriptions only were read. ds003542 "Adult language learners" (34
18	# learners, "intermediate or advanced") is Experiment I, and ds003545 "Adolescent language learners" (24
19	# learners, two time points 3 months apart) is Experiment II. Each description says that its derivatives
20	# folder contains the laterality index data for that experiment's results. The paper gives no version of
[... 783 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,110p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 110,214p paper/*.txt | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 43,198p docs/protocol.md; grep -l "^checks:" claims/*.yaml | tail -3; f=$(grep -l "^checks:" claims/*.yaml | tail -1); grep -n -A25 "^checks:" $f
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
[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 119,152p paper/*.txt
```

**Agent calls Bash**

```bash
sed -n 153,172p paper/*.txt
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 173,214p paper/*.txt | cut -c1-5000; cat papers/datasets/gurunandan-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
from math import sqrt,erfc
def rs(W,a,b):
    z=(W-a*b/2)/sqrt(a*b*(a+b+1)/12); print('ranksum',W,a,b,round(z,2),erfc(abs(z)/sqrt(2)))
def sr(V,n):
    z=(V-n*(n+1)/4)/sqrt(n*(n+1)*(2*n+1)/24); print('signed',V,n,n*(n+1)//2,round(z,2),erfc(abs(z)/sqrt(2)))
for W in(421,824,1998.5): rs(W,58,58)
for W in(1099,729.5,3840): rs(W,76,76)
rs(67398,392,450);rs(67398,364,420);rs(18073,196,225);rs(18073,182,210)
sr(101769,722);sr(101769,684);sr(39306,361);sr(39306,342)
rs(584.5,42,45);sr(374.5,57)
for W in(41,88,53.5): rs(W,14,15)
for V in(15,53,78): sr(V,19)
E
grep -nE "—|\brather\b" claims/gurunandan-2020.yaml; grep -rn "ds00354[25]" --include=* -l . 2>/dev/null | grep -v "^./.git/" | head
```

```
ranksum 421 58 58 -6.96 3.3354240685862845e-12
ranksum 824 58 58 -4.74 2.1628048273827315e-06
ranksum 1998.5 58 58 1.75 0.08053235526927467
ranksum 1099 76 76 -6.59 4.328565592221425e-11
ranksum 729.5 76 76 -7.95 1.8064338802371246e-15
ranksum 3840 76 76 3.51 0.0004513700876292633
ranksum 67398 392 450 -5.91 3.436610430731929e-09
ranksum 67398 364 420 -2.86 0.004247071755226699
ranksum 18073 196 225 -3.19 0.0014054583046531172
ranksum 18073 182 210 -0.93 0.35398413054625544
signed 101769 722 261003 -5.13 2.97286348903791e-07
signed 101769 684 234270 -2.97 0.0029558596687382036
signed 39306 361 65341 3.34 0.0008249732841293718
signed 39306 342 58653 5.45 4.9270535290200746e-08
ranksum 584.5 42 45 -3.06 0.0021976783136719597
signed 374.5 57 1653 -3.59 0.0003291159010679139
ranksum 41 14 15 -2.79 0.0052191188917958785
ranksum 88 14 15 -0.74 0.45812318823541526
ranksum 53.5 14 15 -2.25 0.024598882319336095
signed 15 19 190 -3.22 0.0012847056132918784
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/gurunandan-2020.yaml'
s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a)
    s=s.replace(a,b)
# LI
r("""#   Methods, Preprocessing and Subject-level analyses, and two details are open. (1) The contrast of the
#   t-maps. The readings are""","""#   Methods, Preprocessing and Subject-level analyses, and two details are open. (1) The contrast of the
#   t-maps. The Methods say only that the estimates per condition "were used in pairwise contrasts"
#   (Subject-level analyses). The readings are""")
# MODTEST
r("""#   rank-sum test on the same values, which can give the printed W.
""","""#   rank-sum test on the same values, whose range (up to 3364 and 5776) holds the printed W. The printed p
#   of reading against speech follows from neither. With 58 values per modality a rank-sum W of 1998.5 has
#   p of about 0.08, not 0.021, and with 76 a W of 3840 has p of about 0.0005, not 0.012 (normal
#   approximation). So an exact match of W in I would not be significant under (b); report W beside p.
""")
# SEPARATION
r("""subjects). They fit the distances in the L1-Ln plane between every point of one modality and every point
#   of the other. That gives up to 392 and 450 distances per group for comprehension against production and
#   196 and 225 for reading against speech in I, and 722 and 361 pairs matched before and after in II. This
#   is the reading to run. One distance per subject between that subject's own points is a variant.
""","""subjects). Their size calls for distances in the L1-Ln plane between the points of one modality and
#   the points of the other, across subjects. The readings are (a) every point of one with every point of
#   the other, which gives 392 (basic) and 450 (advanced) distances for comprehension against production
#   and 196 and 225 for reading against speech in I, and 722 and 361 pairs matched before and after in II,
#   (b) the same without the pairs in which both points are of one subject (364 and 420, 182 and 210, 684
#   and 342). One distance per subject between that subject's own points is a variant. No reading gives all
#   the printed p-values from the printed statistics. Under (a), W = 18073 has p of about 0.001, not the
#   printed 0.177, and under (b) about 0.35 two-sided or 0.18 one-sided; V = 39306 has p of about 0.0008
#   under (a), near the printed 0.0005, and far less under (b) (normal approximation). The paper does not
#   say whether these tests are one-sided.
""")
# MANOVA
r("""#   modality, treated as independent (Results, last paragraph). The variant""","""#   modality (Results, last paragraph). Points are treated as independent, which a one-way test implies and
#   the paper does not discuss. The variant""")
# BEHAVIOR
r("""#   Both are the readings.
#
# Tests are at p < 0.05 (Figure 1 legend) and two-sided unless the paper says one-sided. No correction for
# multiple comparisons is mentioned.
""","""#   Both are the readings. (4) The post hoc t tests on comprehension measures are taken on values averaged
#   over reading and speech. The paper does not say so, but the printed degrees of freedom (at most 26 in
#   I, 17 in II) allow only one value per subject.
#
# Tests are at p < 0.05 (Figure 1 legend). The paper gives the sidedness of the behavioral post hoc tests
# only; the others are taken as two-sided, the standard choice. No correction for multiple comparisons is
# mentioned.
""")
r("""#   final sample is 19.
""","""#   final sample is 19. For L1 proficiency the printed t(23) = 0.90 and p = 0.56 do not agree (that t gives
#   p of about 0.38); neither is significant.
""")
r("""# Preprocessing), a quality check.
""","""# Preprocessing), a quality check. Remarks of the Discussion given without a measure or test, that task
# performance was more uniform than lateralization (paragraph 6) and that adolescents changed as much in 3
# months as adults over a larger proficiency difference (paragraph 5).
""")
# claims
r("""do not differ in age, gender or Spanish (L1)
    proficiency.""","""are matched on age, gender, IQ and Spanish (L1)
    proficiency.""")
r("""Table 1 gives no numbers for IQ, which is tested the same way if it is available.""","""The paper gives no numbers or test for IQ. If it is
    available it is tested by a Welch t test, as age is; if not, the outcome says that IQ was not tested.""")
r("""for Ln (advanced higher) and two-sided for L1 (Results, same paragraph; the fractional degrees of
    freedom are Welch's). Open details as in block BEHAVIOR, points 1 and 3.""","""for Ln (advanced higher) and two-sided for L1 (Results, same paragraph; the fractional degrees of
    freedom are Welch's). Open details as in block BEHAVIOR, points 1, 3 and 4 (the averaging).""")
r("""Open
    details as in block BEHAVIOR, points 1 and 2. Reproduced when the interaction and the Ln decrease""","""Open
    details as in block BEHAVIOR, points 1, 2 and 4 (the averaging). Reproduced when the interaction and the
    Ln decrease""")
r("(b) rank-sum, which the printed W requires.","(b) rank-sum, in whose range the printed W lies.")
r("""    Reproduced when r is above 0 in the basic group and below 0 in the advanced group for both reading and
    speech, and r for production does not change from positive to negative. Partially reproduced when the
    reversal holds for one of reading and speech and not for production.""","""    Reproduced when r is above 0 in the basic group for all three modalities, and in the advanced group below
    0 for both reading and speech and not below 0 for production. Partially reproduced when r goes from
    above 0 to below 0 for at least one of reading and speech and not for production, but the rest fails.""")
r("""modalities pooled for the test across them (the pooling is not described; averaging within subject is a
    variant).""","""modalities pooled for the test across them (the pooling is not described, but one value per subject could
    give a W of at most 210, below the printed 584.5; averaging within subject is a variant).""")
r("""readings (a) and (b) and the same pooling of modalities as fig4a-ldi-increase.""","""readings (a) and (b) and the same pooling of modalities as fig4a-ldi-increase (one value per subject
    could give a V of at most 190, below the printed 374.5).""")
r("""  depends_on:
  - fig4b-ldi-increase
""","")
i="Reproduced when,\n    under one ellipse reading, the change"
r(i,"Reproduced when,\n    under one combination of ellipse and distance readings, the change")
r("Reproduced when, under\n    one ellipse reading, the change","Reproduced when, under\n    one combination of ellipse and distance readings, the change")
r("under one combination of overlap and ellipse readings, the percentage","under one combination of overlap, ellipse and distance readings, the\n    percentage")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-31
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - exp1-groups-matched. The statement left out IQ, which the quoted sentence names; added, with the test to use if IQ is available and a note that the paper prints none.
  - exp1-accuracy-interaction, exp2-rt-training. Averaging over modalities before the post hoc t tests was cited to the Results, which do not state it. It is now an open detail (block BEHAVIOR, point 4) inferred from the degrees of freedom.
  - Blocks MODTEST and fig2a-modality-differences. "The printed W requires" the rank-sum test said too much. The W lies in its range, but the printed p of reading against speech does not follow from it (W = 1998.5 gives about 0.08, not 0.021); now stated.
  - fig3a-l1-ln-correlation-reverses (and fig3b, which follows it). The statement has a positive association at low proficiency in every modality, but the criterion passed with a negative r for production in both groups. It now needs r above 0 for all three modalities at low proficiency and not below 0 for production at high proficiency.
  - fig4a-ldi-increase, fig4b-ldi-increase. Added why modalities are pooled and not averaged, since the printed W = 584.5 and V = 374.5 exceed the maximum for one value per subject (210 and 190).
  - Block SEPARATION and the four fig5 claims that use it. One unit of distance was given as fitting the printed statistics. All cross-subject pairs give p of about 0.001 for W = 18073 where the paper prints 0.177, so a second reading without same-subject pairs is added, and the criteria accept either.
  - exp2-dissociation-maintained. Removed depends_on fig4b-ldi-increase; the criterion uses the index of block LDI, not that claim's result.
  - Header. Blocks LI and MANOVA now say what the paper leaves unsaid (the contrasts, independence of points); two-sided tests are marked as a choice where the paper is silent; the disagreement of t and p for L1 proficiency in Table 1 and two untested Discussion remarks are noted.
  - Open. The printed W, V and p-values of the laterality tests do not all agree under any reading tried, so the exact tests and units (fig2, fig4 across modalities, fig5) cannot be settled from the paper.
  - Open. If groups are entered in the same order, W = 67398 and W = 18073 (fig5ia and fig5iia) both lie below the middle of their range, which would mean larger reading-speech distances in the advanced group, against the convergence the text reports. The order is not given.
  - Open. The r, q, d and joint distribution difference values are printed only in Figures 3 to 5, which were not supplied, so the size claims rest on the words large, medium and small and on Cohen's benchmarks, which the paper does not cite.
  - Open. The t-map contrast, the toolbox mean, the MANOVA variant, the ellipse estimator, the divisor of d and the subjects missing from the behavioral tests are not fixed by the paper; the blocks name readings.
  - Open. The bounds for full range and bilateral (fig2a and fig2b variability claims) and the rules for the Discussion claims without a test are this file's choices, each said so in its criterion.
  - Checker. The two values not found are p-values misprinted in the paper with a comma ("0.00,001" and "0.00,004"), confirmed by reading.
"""
open(p,'w').write(s)
E
python3 $TMPDIR/e.py && python tools/claims_check.py claims/gurunandan-2020.yaml paper/*.txt; git diff --stat; git status --short; grep -nE "—|\brather\b" claims/gurunandan-2020.yaml; grep -nE "task performance|same criterion|Discussion, paragraph" claims/gurunandan-2020.yaml; awk '/^## Discussion/{f=1;next} f&&NF{print ++n, substr($0,1,60)}' paper/*.txt; sed -n '/id: fig5ia-comprehension-production-dissociate/,/id: fig5iia-reading-speech-same/p' claims/gurunandan-2020.yaml | awk 'length>115'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
p='claims/gurunandan-2020.yaml'
s=open(p).read(); b=yaml.safe_load(s)
for a,c in [("the change is within tolerance and the test has p < 0.05 with larger distances\n    in","the change is within tolerance and\n    the test has p < 0.05 with larger distances in"),
("the change is within tolerance and the test has p < 0.05 with larger distances after\n    training.","the change is within tolerance and\n    the test has p < 0.05 with larger distances after training.")]:
    assert s.count(a)==1; s=s.replace(a,c)
assert yaml.safe_load(s)==b
open(p,'w').write(s)
E
python tools/claims_check.py claims/gurunandan-2020.yaml paper/*.txt; git diff | grep '^[-+]' | sed -n 1,140p
```

Result: not kept, because it reads the paper's text.

**Agent**

I checked `claims/gurunandan-2020.yaml` against the paper and corrected it. **It is ready for an attempt** (`ready: true`).

**Checker result:** `32 claims, 32 quotes, 45 statistical values, 2 problems`. All quotes match. The two problems are p-values the paper misprints with a comma ("0.00,001" and "0.00,004"). I confirmed both by reading.

**Changes, by claim**
- **`exp1-groups-matched`**: added IQ, which the quoted sentence names. The paper prints no numbers or test for it, and the criterion now says so.
- **`exp1-accuracy-interaction`, `exp2-rt-training`**: averaging over modalities was cited to the Results, which do not state it. It is now an open detail inferred from the degrees of freedom.
- **`fig2a-modality-differences` and the shared modality-test block**: removed the claim that the printed W "requires" a rank-sum test. In Experiment I, W = 1998.5 would give p of about 0.08 under that test, not the printed 0.021.
- **`fig3a-l1-ln-correlation-reverses`, `fig3b-l1-ln-correlation-reverses`**: the criterion could pass with a negative production correlation at low proficiency, against the statement. It is now stricter.
- **`fig4a-ldi-increase`, `fig4b-ldi-increase`**: added the reason for pooling modalities. The printed W and V are too large for one value per subject.
- **Four Figure 5 dissociation and convergence claims**: the file overstated how well one unit of distance fits the printed statistics. I added a second reading that leaves out same-subject pairs.
- **`exp2-dissociation-maintained`**: removed a dependency on `fig4b-ldi-increase` that its criterion does not use.
- **Header**: now says where the paper is silent on contrasts, independence of points and sidedness. It also notes a t and p mismatch in Table 1 and two untested Discussion remarks left out of the claims.

Every main finding has a claim, and none comes from outside this paper.

**Still open**
- **Laterality statistics:** the printed W, V and p-values do not all agree under any reading I tried, so the exact tests and units cannot be settled from the paper.
- **Reading and speech convergence, Experiment I:** if groups were entered in the same order in both tests, W = 18073 points against the convergence the text reports. The paper does not give the order.
- **Figure-only values:** r, q, d and the joint distribution difference values were not supplied. The size claims rest on the paper's words and on Cohen's benchmarks, which it does not cite.
- **Unspecified methods:** the paper does not fix the t-map contrast, toolbox mean, MANOVA variant, ellipse estimator, divisor of d or the subjects missing from the behavioral tests. The file names readings for these.
- **Bounds chosen by the file:** "full range", "bilateral" and the untested Discussion claims are judged by the file's own rules.

## End of run

14 turns, 2 minutes, $0.93 at API prices, result: success.
