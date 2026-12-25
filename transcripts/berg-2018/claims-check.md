# berg-2018 · claims-check · run 51810359276

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims docs tools; wc paper/*; cat claims/berg-2018.yaml; for t in paper/*.txt; do python tools/claims_check.py claims/berg-2018.yaml $t; done
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6c87b1bb-1282-427f-aec4-38a5ca63b346/tool-results/bc9225hl5.txt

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
ls -la paper; wc paper/*.txt; grep -n '^#' docs/protocol.md; for t in paper/*.txt; do python tools/claims_check.py claims/berg-2018.yaml $t; done; wc claims/berg-2018.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/berg-2018.yaml"
}
```

```
1	# Claims for van den Berg & Ma (2018), "A resource-rational theory of set size effects in human
2	# visual working memory", eLife 7:e34963, doi:10.7554/eLife.34963, on DRYAD:nf5dr6c.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the full text as served by Europe PMC (PMC6110611, open access JATS flattened to text,
7	# paper/10.7554-elife.34963.txt), with main text, figure legends, Tables 1 to 4, Materials and
8	# methods, Appendix 1 and the legend of Figure 2-figure supplement 1. No PDF was supplied, so the
9	# figures themselves were not seen, and any number printed only inside a figure is not used.
10	#
11	# Code: NOT read. The paper links one source, "Matlab code for model fitting and simulations", in
12	# the same Dryad deposit as the data (one zip file). Opening it would have shown the reader the
13	# dataset's files, so it was left closed. The details marked OPEN below are open in the text; where
14	# the deposited code settles one, the author follows the code and cites it (protocol, Reader, step 2).
15	#
16	# The data the paper used (Table 1). Nine published delayed-estimation experiments. A subject sees
17	# N items, and after a delay reports the feature of one probed item; the measured variable is the
18	# estimation error on each trial, with the set size N and the probing probability p_i of the probed
19	# item.
20	#   E1 Wilken & Ma 2004, color, N 1, 2, 4, 8, equal probing, 15 subjects
[... 623 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^## Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md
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

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.34963.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/berg-2018.yaml 2>/dev/null; grep -l "^checks:" claims/*.yaml | head -4; f=$(grep -l "^checks:" claims/*.yaml | head -1); sed -n '/^checks:/,$p' $f; grep -n "checks" tools/claims_check.py schema* -r | head -20
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.7554/elife.34963
title: A resource-rational theory of set size effects in human visual working memory
datasets:
- archive: dryad
  id: nf5dr6c
  relation: primary
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/aksenov-2026.yaml
claims/alasfour-2024.yaml
checks:
- date: 2026-12-03
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "with_inputs\|elsewhere\|with_labels" docs/protocol.md schemas/claims.schema.json | cut -c1-600; sed -n 195,250p schemas/claims.schema.json; grep -n "simulation\|theor" docs/protocol.md | head -20; grep -n "— \|–\|rather" claims/berg-2018.yaml | head; git status --short
```

```
docs/protocol.md:149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
docs/protocol.md:156:     rests on it. A claim on data in none of them is `data: elsewhere`, or
docs/protocol.md:161:     recordings of its own, or on other data, are `data: elsewhere` when they
docs/protocol.md:237:4. Decide what comes from outside the dataset. Data from elsewhere may be
docs/protocol.md:246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
docs/protocol.md:247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
docs/protocol.md:249:   - `with_labels` is for outside sources that only name or map codes the
docs/protocol.md:279:   - `elsewhere` is for a claim whose data the dataset does not hold at
docs/protocol.md:288:   - The notes of a `with_inputs` claim say which side a difference comes
docs/protocol.md:299:     `data: elsewhere` instead (step 4).
schemas/claims.schema.json:139:            "description": "What the claim's test uses: the dataset alone (`dataset`, the default); the dataset with names for its own codes taken from elsewhere (`with_labels`), which counts as the dataset; the dataset with other data from elsewhere (`with_inputs`), which is counted apart; or data the paper deposited in another public archive, which the dataset does not hold (`elsewhere`), counted apart from both. Outside sources that a test uses are listed under `inputs` in the attempt.",
schemas/claims.schema.json:142:              "with_labels",
schemas/claims.schema.json:143:              "with_inputs",
schemas/claims.schema.json:144:              "elsewhere"
schemas/claims.schema.json:148:            "description": "For a claim with data `elsewhere`: the archive and the pinned identifier of the data, e.g. 'PRIDE PXD012345' or 'Zenodo doi:10.5281/zenodo.123'.",
schemas/claims.schema.json:193:                  "const": "elsewhere"
              },
              "required": [
                "data"
              ]
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 237,302p docs/protocol.md; sed -n 120,160p tools/claims_check.py
```

```
4. Decide what comes from outside the dataset. Data from elsewhere may be
   used only when the claims file says the paper relies on it, it is public,
   and it is pinned: a DOI, or a repository at a commit. Record each under
   `inputs` in the attempt. A claim whose outside input is not public is
   blocked with `data_missing`, and its notes say where you looked.

   The registry judges the dataset, so claims that use outside data are
   kept apart:
   - Each claim says what its test uses: `data: dataset` (the default),
     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
     `with_inputs` and `elsewhere` claims are counted apart, each group on
     its own; the others count towards what is said about the dataset.
   - `with_labels` is for outside sources that only name or map codes the
     dataset already holds, such as stimulus names for its stimulus codes.
     They bring in no measurements. A link claim must confirm the names, and
     the missing names are recorded as a finding (`metadata_insufficient`).
   - When outside data has to be matched to the dataset's cells, sessions
     or subjects, a claim of its own (`kind: link`) tests the link. Link
     claims are the registry's checks, not findings of the paper, so the
     author adds them to the claims file; they are the only claims the
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/berg-2018.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)
r("""#   over several starts is kept.
""","""#   over several starts is kept.
#   OPEN: how the expected behavioral cost in Equation 11 (the integral of Equation 12 over J and the
#   error) is computed while Jbar_optimal is searched. The Methods describe the 50 bins only for the
#   step after it ("Thereafter"). The readings are (a) the integral evaluated finely and (b) the same
#   50 bins. It can matter near Jbar = 0, and so for p0, since the central values of 50 bins all go to
#   0 much faster than the mean there. Derivatives at 0 are taken with (a), the cost as defined.
""")
r("""subjects" (Results, equal probing probabilities, paragraph 2). Below, a positive difference
#   favors the main resource-rational model (Table 3 prints the opposite sign). The section reports
""","""subjects" (Results, equal probing probabilities, paragraph 2). Below, each difference is signed
#   as its `quantity` says, so that the printed value is positive. It favors the main model except
#   in aic-nonparametric and the power-law comparison of aic-equal-precision-variants. Table 3 prints
#   main model minus alternative. The section reports
""")
r("""    test, so the direction alone is judged. Reproduced when circular variance is higher and resource
    lower at set size 8 than at 1 and both have a Spearman correlation with set size of the stated
    sign over the eight means; whether every single step has that sign is reported. The rank
    correlation is a summary of direction that the paper does not name.
""","""    test, so the direction alone is judged. Reproduced when circular variance is higher and resource
    lower at set size 8 than at 1; whether every single step has that sign is reported, as the legend
    says "typically widens" and does not claim it of each step.
""")
r("""    follow the data's trend, with a positive correlation across set sizes within each experiment that
    has them. OPEN, the formula""","""    follow the data's trend, with a positive correlation between fitted and observed means across the
    set sizes of each experiment. OPEN, the formula""")
r("""those of
    Table 2, and differ widely between experiments.
""","""those of
    Table 2.
""")
r("""subjects of E7, with the same readings of "well". Reproduced when circular variance and
    kurtosis both meet a reading, partially reproduced when one does.
""","""subjects of E7, with the same readings of "well". OPEN, the statistic, as neither the text nor the
    Figure 4 legend names what Figure 4A draws. The readings are (a) circular variance alone, as the
    text speaks of how precise the responses are, and (b) circular variance and kurtosis, as in Figure
    3B. Reproduced when the fit meets a reading of "well" under (a) or (b); both are shown.
""")
r("""    is read as multiplying the error probability ("units per correct trial"). OPEN, the distribution""","""    is read as multiplying the error probability ("units per correct trial"). OPEN, the concentration
    in the second display, which Appendix 1 writes as its own symbol without a value; it is read as
    equal to that of the same item in the first display, since both displays are called noisy and an
    item has one amount of resource. OPEN, the distribution""")
r("""- id: n-peak
""","""- id: fig3d-model-total-resource-non-monotonic
  statement: In the fits of the resource-rational model to several of the experiments E1-E6, total
    resource varies non-monotonically with set size, and the non-parametric estimates show similar
    non-monotonic relations in some of the experiments.
  source: Results, Non-monotonic relation between total resource and set size; Figure 3D (gray curves
    and black circles)
  quote: we find that in the fits to several of the experiments, J ¯ total varies non-monotonically with
    set size
  criterion: For each of E1-E6, the subject-averaged total resource per set size, as N * Jbar_optimal of
    the rational fit and as Jtotal of [N] from the non-parametric fit ([F], [A]). The paper gives no
    test per experiment and does not name the experiments, so the shape of the means is judged. A curve
    is non-monotonic when it both rises and falls over the tested set sizes. "Several" and "some" are
    read as at least two. Reproduced when at least two experiments are non-monotonic in the rational fit
    and at least two in the non-parametric fit, partially reproduced when only one of the two holds.
- id: n-peak
""")
r("""- id: p0-zero-for-fixed-precision
""","""- id: fig4b-total-resource-non-monotonic
  statement: In E7-E9 the non-parametric estimates of total resource show signs of a non-monotonic
    dependence on probing probability, which the resource-rational model captures reasonably well.
  source: Results, Model fits to data from delayed-estimation experiments with unequal probing
    probabilities, paragraph 5; Figure 4B (black points and curves)
  quote: We find that these estimates show signs of a non-monotonicity as a function of p i ( Figure 4B ,
    black points), which are captured reasonably well by the resource-rational model
  data: with_inputs
  criterion: For each of E7-E9, the subject-averaged Jtotal(p) of [N] and Jbar_optimal(p)/p of the
    rational fit [F], at the nonzero probing probabilities. The paper gives no test, so the shape of the
    means is judged; a curve is non-monotonic when it both rises and falls. OPEN, in how many
    experiments the signs are seen, and the measure of "reasonably well". The readings of the latter are
    those of "well" in fig3b-model-accounts-for-set-size, applied to total resource over probability.
    Reproduced when the estimates are non-monotonic in at least one experiment and the model meets a
    reading in all three, partially reproduced when only one of the two holds. The test needs E8 and E9
    (Emrich et al. 2017); the result for E7 alone is reported.
- id: p0-zero-for-fixed-precision
""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-25
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header [F]. Added as OPEN how the expected cost of Equation 11 is integrated; Methods, Model fitting, gives the 50 bins only for the later step that predicts the error distribution, and the choice can change p0.
  - Header [A]. It said a positive difference always favors the main model, which is false for aic-nonparametric and for the power-law part of aic-equal-precision-variants; the sign now follows each quantity.
  - fig2bc-e5-errors-widen. Removed the Spearman correlation from the criterion; the paper names no such statistic. The comparison of set sizes 8 and 1 stays, and single steps are reported.
  - fig3b-model-accounts-for-set-size. Reading (b) did not say what is correlated; it now says fitted against observed means across set sizes.
  - table2-parameters-e1-e7. Removed "and differ widely between experiments" from the statement; the paper does not say it of these estimates and the criterion did not test it.
  - fig4a-e7-model-fit (and fig4a-e8-e9-precision-and-fit, which refers to it). The criterion required circular kurtosis, but the text and the Figure 4 legend do not name the statistic drawn; it is now OPEN, with circular variance alone or with kurtosis as readings.
  - fig5b-change-detection-regimes (and fig5d-change-detection-set-size, which refers to it). Added as OPEN the concentration in the second display, which Appendix 1 leaves without a value, with the reading taken.
  - fig3d-model-total-resource-non-monotonic. Added; the non-monotonic total resource in the model fits (Results, Non-monotonic relation) is a main finding and had no claim.
  - fig4b-total-resource-non-monotonic. Added; the non-monotonic total resource over probing probability in E7-E9 and its capture by the model (Results, unequal probing probabilities, paragraph 5) had no claim.
  - Open. The deposited Matlab code was not read by either reader, because it shares the deposit with the data; it may settle details marked OPEN.
  - Open. No PDF was supplied, so what is drawn in Figures 2 to 6 was not checked, including which statistic Figure 4A shows and which experiments are non-monotonic in Figure 3D.
  - Open. The paper gives no thresholds for "accounts well", "closely match", "several" or "very similar"; the bounds in those criteria, and most rules for partial reproduction, are operational choices of this file.
  - Open. E8 and E9 are marked elsewhere or with_inputs although the paper names no archive for them; whether they are public is for the author to find, and if they are not the claims are blocked as data_missing.
  - Open. The cost function of Sims (2015), Equation 5, is cited and not printed, so aic-sims-cost needs that paper or the deposited code.
"""
open(p,'w').write(s)
E
python3 $TMPDIR/e.py && python tools/claims_check.py claims/berg-2018.yaml paper/10.7554-elife.34963.txt; git diff --stat; grep -n "—\|–\|\brather\b" claims/berg-2018.yaml; python3 -c "
import yaml;d=yaml.safe_load(open('claims/berg-2018.yaml'));print(len(d['claims']),len(d['checks'][0]['changes']),all(isinstance(x,str) for x in d['checks'][0]['changes']))"; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

**The claims file is ready for an attempt.** I corrected `claims/berg-2018.yaml` and added a `checks` entry with `ready: true`.

Checker result: `claims/berg-2018.yaml: 37 claims, 35 quotes, 2 statistical values, 0 problems`

All expected values and tolerances match the paper, including Tables 2 and 3. No claim id was changed, and every claim comes from this paper.

**Changes**
- **Header [F] (fitting):** how the expected cost in Equation 11 is integrated is now marked OPEN. The Methods give the 50 bins only for a later step, and the choice can change p0.
- **Header [A] (model comparison):** the sign rule was wrong for two comparisons that favor the other model. The sign now follows each quantity.
- **`fig2bc-e5-errors-widen`:** I removed a Spearman correlation that the paper does not name. The claim is now judged on set size 8 against 1.
- **`fig3b-model-accounts-for-set-size`:** reading (b) now says what is correlated, fitted against observed means.
- **`table2-parameters-e1-e7`:** I removed "differ widely between experiments", which the paper does not say of these estimates.
- **`fig4a-e7-model-fit`** (also affects `fig4a-e8-e9-precision-and-fit`): the criterion required kurtosis, but the paper does not name the statistic in Figure 4A. It is now OPEN, with two readings.
- **`fig5b-change-detection-regimes`** (also affects `fig5d-change-detection-set-size`): the concentration in the second display is now OPEN, with the reading taken.
- **Two claims added for findings that had none:**
  - `fig3d-model-total-resource-non-monotonic`
  - `fig4b-total-resource-non-monotonic`

**Still open**
- **Code:** the deposited Matlab code is unread, because it shares the deposit with the data. It may settle details marked OPEN.
- **Figures:** no PDF was supplied, so I could not check what the figures draw.
- **Thresholds:** the paper gives none for "accounts well", "closely match", "several" or "very similar". Those bounds, and most rules for partial reproduction, are the file's own choices.
- **E8 and E9 data:** the paper names no archive for them. If they are not public, the claims that need them would be blocked as `data_missing`.
- **Sims (2015) cost function:** it is cited but not printed, so `aic-sims-cost` needs that paper or the code.

## End of run

11 turns, 2 minutes, $1.04 at API prices, result: success.
