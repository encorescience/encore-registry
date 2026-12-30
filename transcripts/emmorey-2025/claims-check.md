# emmorey-2025 · claims-check · run 52530587026

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper; wc paper/*.txt; cat claims/emmorey-2025.yaml; for t in paper/*.txt; do python tools/claims_check.py claims/emmorey-2025.yaml "$t"; done
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

Result: not kept, because it reads the paper's text.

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
 "file_path": "claims/emmorey-2025.yaml"
}
```

```
1	# Claims for Emmorey, Akers, Martinez, Midgley & Holcomb (2025), Neuropsychologia,
2	# doi:10.1016/j.neuropsychologia.2025.109171, on OpenNeuro ds005296.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-29, protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the full text in PubMed Central (PMC12302020, the NIH author manuscript
7	# NIHMS2096386): main text, Methods, figure legends and Tables 1 to 7. The text cites no
8	# supplement. No PDF and no figure image was available, so nothing below is read from a plot.
9	# Figure 2, which marks the 15 analysed sites, could not be seen (see "Sites").
10	#
11	# Code: the paper links none. Its data statement names only the stimuli and raw EEG on
12	# OpenNeuro (ds005296, v1.0.0).
13	#
14	# Data the paper used: 66 participants recorded, 62 analysed: 31 deaf ASL signers (mean age
15	# 33.1 years) and 31 hearing monolingual English speakers (mean age 32.0 years). Two hearing
16	# and two deaf participants were excluded (artifact rates in three, one deaf participant
17	# misunderstood the task); the paper does not identify them. Each participant has scores on
18	# the PPVT, Woodcock-Johnson IV (WJ) Passage Comprehension and Reading Fluency, years of
19	# education, and, if deaf, the ASL-SRT. Task: 180 sentences shown word by word (600 ms word,
20	# 200 ms blank), each followed by an acceptability judgment. Six sentence types: 1 control for
[... 1012 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuropsychologia.2025.109171.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/emmorey-2025.yaml paper/*.txt | tail -40; grep -ln "^checks:" claims/*.yaml | head -3
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes with 0 problems. I'll look at how other files write `checks`, then make the edits.

**Agent calls Bash**

```bash
grep -h -A14 "^checks:" claims/abadchi-2020.yaml claims/abramson-2023.yaml; grep -nE "—|\brather\b" claims/emmorey-2025.yaml
cat > $TMPDIR/e.py <<'E'
p='claims/emmorey-2025.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""# education, and, if deaf, the ASL-SRT. Task:""","""# education, and, if deaf, the ASL-SRT (one deaf participant did not take it). Task:""")
r("""#   the verb in types 5 and 6) or to the sentence-final word, with a 100 ms pre-stimulus
#   baseline.""","""#   the verb in types 5 and 6; see "Critical word" below) or to the sentence-final word, with a
#   100 ms pre-stimulus baseline.""")
r("(the matrix verb in types 1 to 4, the word after\n","(the matrix verb in types 1 to 4, a word after\n")
r("""# - Reference: the left mastoid was""","""# - Critical word of types 5 and 6: the paper says it "occurred after the verb", where the order
#   of the words following the verb was reversed, and the Discussion (paragraph 9) calls it an
#   unexpected function word (him, the, of, a, our). It need not be the word right after the verb:
#   in the example of Table 2, "I poured some coffee him for this morning", the first misplaced
#   word is "him". The italics that mark it in Table 2 are lost in the text read. It is read as the
#   first word of the reversed pair, and in type 6 the word at the same position. The dataset's
#   own marking of the critical word, where it has one, is followed.
# - Reference: the left mastoid was""")
r("""# Inconsistencies in the paper that bear on the claims:
""","""# Inconsistencies in the paper that bear on the claims:
# - Sentence types 5 and 6: the Methods (Sentence stimuli) number the word order violation 5 and
#   its control 6; Table 2 numbers the control 5 and the violation 6. This file uses the numbers of
#   the Methods. Codes in the dataset are to be matched by the sentences, not by these numbers.
# - The legends of Figures 4 to 7 describe the voltage maps as violation subtracted from control;
#   the Methods define the effect as violation minus control, which is used here.
""")
r("""so that is used, and the
    two-tailed p is shown.""","""so that is used, in the
    direction of the observed difference (Table 1 has the deaf group higher on Reading Fluency,
    still with p = .083), and the two-tailed p is shown.""")
r("""Verb agreement violations had no effect in the N400 window at the critical word in
    either group.""","""Verb agreement violations had no effect in the N400 window at the critical word, and
    no interaction with group or scalp site.""")
r("""deaf readers showed no positivity to double violations but a
    stronger negativity towards the right side of the head.
  source: Results, Double violations, P600 epoch, critical word; Figure 6A""","""deaf readers showed no P600 to double violations but a stronger
    negativity towards the right side of the head.
  source: Results, Double violations, P600 epoch, critical word; Discussion, paragraph 5; Figure 6A""")
r("""Reproduced when the main effect of Violation
    has p < 0.05 and violation minus control is positive. The within-group ANOVA over the 15 sites
    is run and reported beside it (paper, all p > .12); a significant effect there does not
    count against the claim if it is a positivity.""","""The within-group ANOVA of the
    opening comment over the 15 sites is run too (paper, all p > .12). Reproduced when the main
    effect of Violation over the nine sites has p < 0.05 with a positive difference and no effect
    that involves Violation over the 15 sites has p < 0.05; partially reproduced when the
    nine-site part holds and an effect over the 15 sites is significant. The interactions of
    Violation with scalp site over the nine sites (paper, p > .08) are reported.""")
r("""The group ANOVA's effects are reported.""","""The group ANOVA's effects are reported (paper, no
    significant effect, p > .186, and the marginal Group x Violation x Anteriority, p = .066).""")
r("""Hearing readers showed no such effect of word order violations in the N400 window.""","""In hearing readers the effect of word order violations in the N400 window did not
    interact with scalp site, so the right-lateralized negativity of the deaf readers was absent.""")
r("  source: Results, Word order violations, N400 epoch, critical word; Figure 7B","  source: Results, Word order violations, N400 epoch, critical word; Discussion, paragraph 9;\n    Figure 7B")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-29
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Opening comment, critical word of types 5 and 6. It said "the word after the verb"; the paper
    says only that it occurred after the verb, and the example of Table 2 has two words between.
    Corrected, with the reading used named.
  - Opening comment, inconsistencies. Added that Table 2 numbers the word order control 5 and the
    violation 6, the reverse of the Methods, because a wrong match would flip the effect.
  - Opening comment, inconsistencies. Added that the figure legends describe the voltage maps as
    control minus violation, the opposite sign to the Methods.
  - Opening comment, data. Added that one deaf participant did not take the ASL-SRT (note to Table
    1).
  - table1-groups-reading-matched. The criterion used one-tailed tests without a direction; it now
    says the direction of the observed difference, the only one that fits p = .083 for Reading
    Fluency, where the deaf mean is higher.
  - fig5-agreement-n400-none. The statement said "in either group", but the paper reports only the
    group ANOVA for this window; it now says no effect and no interaction with group or scalp
    site.
  - fig6a-double-p600-deaf-right-negativity. "No positivity" changed to "no P600", the paper's
    wording, and the Discussion paragraph that says so added to the source.
  - fig6b-double-p600-hearing-posterior. The criterion ignored a significant positivity over the 15
    sites, though the statement and the paper say there was no significant effect there; such a
    result now gives partially reproduced. The nine-site interactions (p > .08) are to be reported.
  - fig7a-word-order-n400-deaf-right. Added the paper's group ANOVA result (p > .186) to the
    criterion for comparison.
  - fig7b-word-order-n400-hearing-none. The statement said "no such effect", which cannot be read
    alone and is wider than the paper, which reports only the interactions; restated, and the
    Discussion paragraph added to the source.
  - Not settled. The six prefrontal and frontal sites are only in Figure 2, which was not available;
    the names given are a reading.
  - Not settled. The artifact method and threshold, any re-referencing, the final-word window (350
    to 550 or 350 to 500 ms), the d' formula and its correction, and the ANOVA behind the Tukey
    tests are not stated in the paper; the opening comment and the criteria name readings. Choosing
    the artifact threshold by the reported rejection rates is this file's proposal, not the paper's
    method.
  - Not settled. The printed t(60) = -1.57 does not agree with p < .002, and the paper does not say
    which d' comparison it belongs to.
  - Not settled. The cut-offs for partially reproduced (such as seven of ten means) are this file's
    own; the paper gives no basis for them.
"""
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/emmorey-2025.yaml paper/*.txt; python -c "
import yaml;d=yaml.safe_load(open('claims/emmorey-2025.yaml'));print(len(d['claims']));[print(type(c).__name__,c[:60]) for c in d['checks'][0]['changes']]"; grep -nE "—|\brather\b" claims/emmorey-2025.yaml; git status --short; git diff | head -70; grep -n "" paper/*.txt | sed -n '141,161p' | cut -c1-110
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/emmorey-2025.yaml: 43 claims, 42 quotes, 73 statistical values, 0 problems`. The result was the same before and after my edits.

**The file is ready for an attempt** (`ready: true` in the new `checks` entry). I checked each claim against the text. No expected value, tolerance, quote or recorded statistic needed changing. Every main finding has a claim, and none comes from outside the paper.

## Changes

**Opening comment**
- **Critical word, types 5 and 6:** the file said "the word after the verb", but the paper says only that it came after the verb. In the Table 2 example two words come between ("poured some coffee him for"). This is corrected, and the reading used is named.
- **Sentence type numbers:** Table 2 numbers the word order control 5 and the violation 6, the reverse of the Methods. This is now noted, because a wrong match would flip the effect.
- **Voltage maps:** the figure legends describe control minus violation, the opposite sign to the Methods. This is now noted.
- **ASL-SRT:** one deaf participant did not take it.

**Claims**
- `table1-groups-reading-matched`: the one-tailed tests had no stated direction. They now follow the observed difference.
- `fig5-agreement-n400-none`: "in either group" went beyond the paper, which reports only the group ANOVA here. The statement is reworded.
- `fig6a-double-p600-deaf-right-negativity`: "no positivity" is now "no P600", with the Discussion passage added to the source.
- `fig6b-double-p600-hearing-posterior`: the criterion let a significant positivity over all 15 sites pass, against the claim's own statement. That result now gives partially reproduced.
- `fig7a-word-order-n400-deaf-right`: the paper's group ANOVA result (p > .186) is added for comparison.
- `fig7b-word-order-n400-hearing-none`: the vague "no such effect" is restated as what the paper reports, no interaction with scalp site.

## What remains open
- **Frontal and prefrontal sites:** the six names appear only in Figure 2, which was not available. The names in the file are a reading.
- **Methods the paper does not state:**
  - the artifact method and threshold; matching the threshold to the reported rejection rates is the file's own proposal
  - any re-referencing
  - the d' formula and its correction for rates of 0 or 1
  - the ANOVA behind the Tukey tests
- **Final-word window:** the paper gives both 350 to 550 ms and 350 to 500 ms.
- **Group d' tests:** the printed t(60) = -1.57 does not fit p < .002, and the paper does not say which comparison it belongs to.
- **Partial reproduction cut-offs:** thresholds such as seven of ten means are the file's own, with no basis in the paper.

## End of run

7 turns, 2 minutes, $0.94 at API prices, result: success.
