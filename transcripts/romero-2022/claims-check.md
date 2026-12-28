# romero-2022 · claims-check · run 52134976576

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper; wc paper/*.txt; python tools/claims_check.py claims/romero-2022.yaml paper/*.txt; grep -n -i -A60 "reader" docs/protocol.md | head -220
```

**Agent calls Read**

```json
{
 "file_path": "claims/romero-2022.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Romero, Merken, Janssen & Davare (2022), "Neural effects of continuous theta-burst
2	# stimulation in macaque parietal neurons", eLife, doi:10.7554/elife.65536.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-27, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, full text (PubMed Central JATS XML, PMC9470151, flattened),
7	# with the Results, Methods, Tables 1 and 2, all legends and the legend of Figure 4 - figure
8	# supplement 1. That figure supplement is the only supplement the text cites. No PDF was
9	# supplied, so no figure image was seen. Whatever only a figure shows (which epochs carry
10	# asterisks, axis ranges) is not used here and is said to be unseen where it matters.
11	# The dataset's title and description on Dryad were read, and none of its files. The
12	# description says the files used to build the final graphs are there, and that the filtered
13	# continuous raw signal is not, for its size, and can be shared on demand.
14	#
15	# Code: the paper links to no repository. The Methods say only "code availability: DRYAD
16	# database", so the code, if any, is among the files of the dataset, which a reader may not
17	# open. It was NOT read. Details called open below are open in the text. Where the deposited
18	# code settles one of them, the code is the paper's own and comes next after the Methods, so
19	# the author follows it and cites it.
20	#
[... 835 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.65536.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 145,186p docs/protocol.md; grep -rn -A14 "^checks:" claims/*.yaml | head -60; grep -n "checks\|changes\|ready" tools/*.py | head -30
```

```
the tie as the paper's methods or code imply, record it as a deviation,
     and show the other result.
   - `data`: what the paper's test of the finding uses, from the paper:
     `dataset` (the default: the data the paper describes recording),
     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
     4). Whether the dataset holds those data is the author's to find.
   - `depends_on`: the claims whose result this one uses, such as the cells
     another claim selects.
   - `datasets`: only when the paper is tested on more than one dataset (its
     `papers/datasets/<paper>.yaml` lists several): the folder names of the
     ones the claim rests on. With one dataset, leave it out; every claim
     rests on it. A claim on data in none of them is `data: elsewhere`, or
     rests on a dataset listed as not available.
   - A paper that reuses its datasets (`relation: reuses` in
     `papers/datasets/<paper>.yaml`) is read like any other: its claims are
     its own findings, from its analysis of those data. Its findings on
     recordings of its own, or on other data, are `data: elsewhere` when they
     are public and blocked as `data_missing` when not; the claims the
     reused dataset can test are the ones the attempt is about.

[... 113 more lines not kept]
```

**Agent**

The two "not found" p-values are only formatting: the paper prints them as "1.06 e−04" and "2.741e–04". Before editing, I'm checking the arithmetic behind the suspicious statistics.

**Agent calls Bash**

```bash
python3 - <<'E'
from math import *
p2=lambda z:erfc(abs(z)/sqrt(2))
for n,z,r,p in [(172,2.11,.16,.03),(172,1.42,.15,.04),(172,3.23,.25,.001),(102,2.66,.26,.01),(70,1.86,.22,.06),(68,1.99,.24,.02),(68,2.58,.32,.01)]:
  print(z,'p2 %.4f'%p2(z),'z/sqrtN %.3f'%(z/sqrt(n)),'printed',r,p,'z from r %.2f p %.3f'%(r*sqrt(n),p2(r*sqrt(n))))
rs={10:.66,20:.79,30:.80,40:.79,50:.77,60:.54}
for a in(10,60):
  for b in(20,30,40,50):
    z=(atanh(rs[b])-atanh(rs[a]))/sqrt(2/83);print(a,b,'z %.2f p %.3f'%(z,p2(z)))
print([ (n,a,b,c) for n in range(20,87) for a in range(n+1) for b in range(9) for c in [n-a-b] if c>=0 and round(100*a/n)==91 and round(100*b/n)==6 and round(100*c/n)==3])
print([k for k in range(87) if round(100*k/86)==47])
E
grep -n -i "rather\|—\|–" claims/romero-2022.yaml | head -20
grep -n "test\b\|'test'\|\"test\"" tools/claims_check.py | head; ls schema* 2>/dev/null; grep -rn "O7\|high-stim" claims/romero-2022.yaml
```

```
2.11 p2 0.0349 z/sqrtN 0.161 printed 0.16 0.03 z from r 2.10 p 0.036
1.42 p2 0.1556 z/sqrtN 0.108 printed 0.15 0.04 z from r 1.97 p 0.049
3.23 p2 0.0012 z/sqrtN 0.246 printed 0.25 0.001 z from r 3.28 p 0.001
2.66 p2 0.0078 z/sqrtN 0.263 printed 0.26 0.01 z from r 2.63 p 0.009
1.86 p2 0.0629 z/sqrtN 0.222 printed 0.22 0.06 z from r 1.84 p 0.066
1.99 p2 0.0466 z/sqrtN 0.241 printed 0.24 0.02 z from r 1.98 p 0.048
2.58 p2 0.0099 z/sqrtN 0.313 printed 0.32 0.01 z from r 2.64 p 0.008
10 20 z 1.79 p 0.073
10 30 z 1.97 p 0.049
10 40 z 1.79 p 0.073
10 50 z 1.47 p 0.143
60 20 z 3.01 p 0.003
60 30 z 3.19 p 0.001
60 40 z 3.01 p 0.003
60 50 z 2.68 p 0.007
[(32, 29, 2, 1), (33, 30, 2, 1), (34, 31, 2, 1), (35, 32, 2, 1), (64, 58, 4, 2), (65, 59, 4, 2), (66, 60, 4, 2), (67, 61, 4, 2), (68, 62, 4, 2), (69, 63, 4, 2), (70, 64, 4, 2), (77, 70, 5, 2), (78, 71, 5, 2), (79, 72, 5, 2), (86, 78, 5, 3)]
[40]
455:    followed by hypoexcitability after a variable time interval (10–40 min, 3%)
521:  quote: this reduction peaked and plateaued 30–50 min post-cTBS (32% reduction)
748:  quote: The later task-related activity (100–500 ms after light onset) differed significantly compared
[... 6 more lines not kept]
```

**Agent**

The arithmetic turned up several real problems, so I'm making the edits now.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
f='claims/romero-2022.yaml'; s=open(f).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""for the reported z values. The reported r equals z over the square root of twice the number
#    of neurons, which fits either.
""","""for the reported z values. The reported r equals z over the square root of twice the number
#    of neurons, which fits either. The baseline at 20 min is the exception (z = 1.42 gives
#    r = 0.11, printed 0.15).
""")
r("""#  For a reported number, a match under any reading""","""#  O7 Trial names. The Methods (Data analysis, paragraph 1) speak of "high- and low-stimulation
#    trials of experiment 1" and the Results of "high-stimulation trials" for Figure 2A, but the
#    paper describes one sTMS intensity only, 120% of resting motor threshold. The stimulation
#    trials are those at 120%, read as the "high" ones. If the dataset also holds low-stimulation
#    trials, they are left out, and the notes say so.
#  For a reported number, a match under any reading""")
r("""Reproduced when the four pooled percentages are within
    tolerance under one combination of readings O2 and O5 and rise from 10 to 60 min. Partially
    reproduced when they rise and at least two are within tolerance.""","""Reproduced when the four pooled percentages and the two
    per monkey at 10 min are within tolerance under one combination of readings O2 and O5 and the
    pooled ones rise from 10 to 60 min. Partially reproduced when the pooled ones rise and at least
    two of them are within tolerance.""")
r("The percentages per monkey are reported beside the counts of Table 1.","The percentages per monkey in the later epochs are\n    reported beside the counts of Table 1.")
r("""    reproduced when only the 91% is.
""","""    reproduced when only the 91% is. The three shares do not fit the 47% exactly. 47% of 86 is 40
    neurons, and no whole numbers adding to 40 round to 91, 6 and 3% (32 to 35 neurons would), so
    the number of neurons behind them is unclear and is reported.
""")
r("In 44% of the neurons baseline activity was increased in at least one epoch after cTBS.","In 44% of the neurons baseline activity was significantly increased in at least one epoch\n    after cTBS.")
r("""The z and p given at 20 min do not agree (z = 1.42 is
    a two-sided p of about 0.16), so significance""","""The z and p given at 20 min do not agree (z = 1.42 is
    a two-sided p of about 0.16, while the printed r = 0.15 for 86 neurons corresponds to z of about
    1.97 and p of about 0.05, which suggests that the z is the misprint), so significance""")
i=s.index("  criterion: The paper names no test for these comparisons"); j=s.index("- id: no-effect-on-spike-timing")
s=s[:i]+"""  criterion: The paper names no test for these comparisons and prints no p-value. They are judged by
    the 95% confidence intervals of Table 2, computed for the attempt's own coefficients, two
    coefficients differing when each lies outside the interval of the other. This is an assumption,
    supported by the printed values (0.66 is below the lower bounds at 20 to 50 min and those
    coefficients are above 0.76, its upper bound; 0.54 is below the same lower bounds and those
    coefficients are above 0.68). The 10 min coefficient is compared with those at 20, 30, 40 and 50
    min, and the 60 min coefficient with those at 20, 30, 40 and 50 min. Whether "the preceding
    intervals" include the first 10 min is open; that comparison is reported and not required.
    Reproduced when all eight comparisons go the stated way and differ by this rule. Partially
    reproduced when all go the stated way and some do not differ. A two-sided test of the difference
    of Fisher-transformed coefficients is a variant that does not decide. The paper does not name
    it, it treats the epochs as independent although the neurons are the same, and on the printed
    coefficients with 86 neurons it gives p of about 0.07, 0.05, 0.07 and 0.14 for 20 to 50 min
    against 10 min, so it does not account for the paper's statement.
"""+s[j:]
r("the two windows the Methods define; the\n","the windows the Methods give for the\n    baseline and the sTMS effect; the\n")
r("""  - test: Wilcoxon rank sum test
    statistic: z = 1.99""","""  - test: not named in the text; rank sum by the Figure 7B legend, whose conventions Figure 8 follows
    statistic: z = 1.99""")
r("""  - test: Wilcoxon rank sum test
    statistic: z = -2.58""","""  - test: not named in the text; rank sum by the Figure 7B legend, whose conventions Figure 8 follows
    statistic: z = -2.58""")
r("""The test is the rank sum test of the Figure 7 legend, whose conventions Figure 8 follows; the
    signed rank test is the other reading (O1).""","""The test is the rank sum test of the Figure 7B legend (sTMS trials), whose conventions Figure 8
    follows; the signed rank test is the other reading (O1). Readings O2 and O5 are run, as Figure
    8A plots normalized rates without subtraction.""")
r("""Reproduced when the count is within tolerance and the
    response is still reduced under the readings. Test readings O1, with O2.""","""Reproduced when the count is within tolerance and both
    (a) and (b) hold; when only one holds, (a) decides, as an assumption. Test readings O1, with
    O2.""")
s=s.rstrip("\n")+"""
checks:
- date: 2026-12-27
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header O1. It said the reported r always equals z over the square root of twice the number of neurons. The baseline at 20 min does not fit (z = 1.42 gives 0.11, printed 0.15), so the exception is named.
  - Header O7, added. The Methods and Results speak of high- and low-stimulation trials, although only one sTMS intensity is described. The file did not say which trials to use if the dataset has both.
  - table1-stms-effect-grows, criterion. The statement and expected values give 39% (monkey Y) and 49% (monkey A) at 10 min, but the criterion only reported them. They are now required.
  - hyperexcitability-follows-hypoexcitability, criterion. Added that 91, 6 and 3% cannot come from the 40 neurons that 47% of 86 makes. The readings and the rule are unchanged.
  - baseline-hyperexcitable-at-least-once, statement. Added "significantly", as the Results speak of significant increases.
  - fig4-baseline-reduction, criterion. Added that the printed r at 20 min agrees with the printed p and not with the z, which suggests the z is the misprint. The rule is unchanged.
  - fig5-correlation-rises-then-falls, criterion. The Fisher test was a reading on a par with the intervals, but the paper does not name it, it assumes independent samples, and the paper's own coefficients fail it (p of about 0.07, 0.07 and 0.14 at 20, 40 and 50 min against 10 min). It is now a variant. The interval rule decides, is marked as an assumption, and says which interval is used.
  - no-effect-on-spike-timing, criterion. It called two windows the ones the Methods define, but the Methods define others for task activity. Reworded.
  - fig8-average-response-reduced-at-90-min and fig8-late-activity-reduced-at-90-min, statistics. The text names no test for these values. The entry now says that rank sum is read from the Figure 7B legend.
  - fig8-average-response-reduced-at-90-min, criterion. Added readings O2 and O5, which affect a normalized response and were not mentioned.
  - no-recovery-at-2-hr, criterion. The rule asked for a reduced response under readings of which one tests something else (no rise since 60 min). It now says that both must hold and that (a) decides when they differ.
  - Checked, no change. The two p-values the checker does not find are in the text in another notation, "1.06 e−04" (fig2a-immediate-reduction-recovery) and "2.741e–04" (fig3a-growing-reduction-no-recovery).
  - Not settled, fig2b-delayed-reduction-hyperexcitability. The z and p at 60 min contradict each other, so the paper's own test may not support the return to the pre-cTBS level. The visual response is in the statement but is reported and not judged, as its window is not given.
  - Not settled, tests across neurons. The Methods name the signed rank test, the Results and the Figure 4 legend the rank sum test (O1).
  - Not settled, fig6-low-frequency-power-reduced and no-effect-on-spike-timing. The paper describes neither analysis. The outcomes rest on assumptions unless the deposited code, which was not read, holds them.
  - Not settled, recovery. The Discussion says activity recovered on average an hour after cTBS, while the Results give a baseline still 20% lower at 60 min and no recovery at 90 min or 2 hr. The claims follow the Results.
  - Not added. The Discussion says almost half of the neurons were unaffected in the first epoch and became less excitable later. The Results give no count for it, and the growth in Table 1 (table1-stms-effect-grows) is the nearest claim.
  - Not checked. No figure image was available, so nothing that only a figure shows was checked, nor was the header's account of the archive's description.
"""
open(f,'w').write(s)
E
python3 $TMPDIR/e.py && python tools/claims_check.py claims/romero-2022.yaml paper/*.txt; git diff --stat; git status --short; python3 -c "
import yaml;d=yaml.safe_load(open('claims/romero-2022.yaml'));c=d['checks'][0];print(all(isinstance(x,str) for x in c['changes']),len(c['changes']),repr(c['date']))"; grep -n -i "rather\|—" claims/romero-2022.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

**`claims/romero-2022.yaml` is ready for an attempt** (`ready: true`). The check entry is added, and no claim ids, expected values or tolerances changed.

**Checker:** `claims/romero-2022.yaml: 30 claims, 28 quotes, 35 statistical values, 2 problems`

The file validates and every quote matches. The two problems are p-values the checker cannot parse. I found both in the text, printed as "1.06 e−04" (`fig2a-immediate-reduction-recovery`) and "2.741e–04" (`fig3a-growing-reduction-no-recovery`).

**Changes by claim**
- **Header:**
  - O1 now names the one reported r that does not follow from its z (baseline at 20 min).
  - O7 is new. The paper mentions "high- and low-stimulation" trials but describes only one intensity, so the 120% trials are used.
- **`table1-stms-effect-grows`:** the 10 min percentages for each monkey were expected values but were not judged. They are now required.
- **`fig5-correlation-rises-then-falls`:** the Fisher test is now a variant that does not decide. The paper does not name it, and the paper's own coefficients mostly fail it. The Table 2 confidence intervals decide, marked as an assumption.
- **`no-recovery-at-2-hr`:** the reproduction rule did not fit one of its two readings. Both must now hold, and (a) decides if they differ.
- **`fig8-average-response-reduced-at-90-min`, `fig8-late-activity-reduced-at-90-min`:** the test is now recorded as read from the Figure 7B legend, since the text names none. The first also gains readings O2 and O5.
- **`baseline-hyperexcitable-at-least-once`:** "significantly" added to the statement.
- **`hyperexcitability-follows-hypoexcitability`, `fig4-baseline-reduction`:** inconsistencies in the paper's numbers are noted; the rules are unchanged.
- **`no-effect-on-spike-timing`:** wording about which windows the Methods define corrected.

**Still open**
- **`fig2b-delayed-reduction-hyperexcitability`:** the z and p at 60 min contradict each other. The visual response is reported but not judged, because its window is not given.
- **Tests across neurons:** the Methods say signed rank, while the Results and the Figure 4 legend say rank sum.
- **Spectrum, Fano factor and interspike intervals:** the paper does not describe these analyses. The outcomes rest on assumptions unless the deposited code settles them; I did not read it.
- **Recovery:** the Discussion says activity recovered on average after an hour, but the Results do not show this. The claims follow the Results.
- **Not added:** the Discussion says almost half the neurons were unaffected at first and became less excitable later. The Results give no count for this.
- **Not checked:** anything shown only in a figure, since no images were available, and the header's account of the archive description.

## End of run

7 turns, 2 minutes, $0.92 at API prices, result: success.
