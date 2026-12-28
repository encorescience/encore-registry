# taswell-2018 · claims-check · run 51696088414

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat claims/taswell-2018.yaml; ls -la paper claims | head -50; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/protocol.md; for f in paper/*.txt; do python tools/claims_check.py claims/taswell-2018.yaml $f; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper claims | head -40; wc paper/*.txt claims/taswell-2018.yaml; for f in paper/*.txt; do echo == $f; python tools/claims_check.py claims/taswell-2018.yaml $f | cut -c1-600| tail -40; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Grep**

```json
{
 "pattern": "^#+ ",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 1 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/taswell-2018.yaml",
 "limit": 420
}
```

```
1	# Claims for Taswell, Costa, Murray & Averbeck (2018), PNAS 115(52):E12398-E12406, on DANDI:002098.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
3	# protocol as stated in docs/protocol.md (pilot-20). The writer did not look at the dandiset's data
4	# or files; only its title and description on the archive were read.
5	#
6	# Text read: the version of record, full text with Methods, and its one supplement (SI Appendix,
7	# Figures S1 to S6; the results for the familiar blocks are printed under Figures S1 to S4). The
8	# figures were seen in the PDFs. The paper links no code and names no data deposit, so every method
9	# below comes from the Methods, Results, legends or supplement.
10	#
11	# Data the paper used. Seven rhesus macaques (six male, one female): three males with bilateral
12	# excitotoxic (quinolinic acid) lesions of the ventral striatum (VS group), four unoperated
13	# controls (three male, one female). One male control did not complete task 4, which has three
14	# controls. Two-armed bandit with tokens: fixation 500 ms, two images left and right, choice by
15	# saccade and 500 ms hold, tokens added or removed (never below zero), cash-out for juice every
16	# four to seven trials. Four tasks in a fixed order:
17	#   Task 1 (TkD) cues +2, +1, -1, -2, deterministic; 6 conditions (cue pairs); novel blocks of 108
18	#     trials (18 per condition), familiar blocks of 36 (6 per condition).
19	#   Task 2 (TkN in Methods, NtK in Fig. 1) cues +2, +1, 0, -1, -2, deterministic; 10 conditions;
20	#     novel and familiar blocks of 120 trials (12 per condition).
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.1809833115.txt",
 "limit": 560
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 43,
 "limit": 156
}
```

```
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
[... 136 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.1809833115.txt",
 "offset": 560
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/taswell-2018.yaml",
 "offset": 420,
 "limit": 580
}
```

```
420	  criterion: Novel blocks, -1 vs. -2 condition. Learning is a positive correlation between choice
421	    accuracy and trial (Results, Deterministic RL of Stimulus-Outcome Associations, paragraph 3),
422	    taken here as one coefficient per animal over trial positions 1 to 18, tested against zero with
423	    a t test over animals, as the degrees of freedom (animals minus 1) imply. The level of the correlation
424	    is open. The readings are (a) the correlation of each animal's accuracy averaged over sessions
425	    with trial, and (b) the correlation per session, averaged within animal. The paper does not name
426	    the coefficient; Pearson is used as the standard choice. A further reading, (c), is each animal's
427	    mean fraction correct tested against 0.5, because the paper here does not repeat that the test
428	    is on the correlation and elsewhere (Fig. S1 text) tests accuracy against chance. Reading (a)
429	    or (b) is best supported, by the parallel with task 1. Reproduced when the effect is positive
430	    with p < 0.05 for all animals and for controls and p >= 0.05 for VS; partially reproduced when
431	    it holds for all animals but the groups do not divide this way.
432	- id: fig5-condition-effect
433	  statement: In the novel blocks of task 4 (large loss), choice accuracy differs across conditions
434	    (cue pairs), and its course over trials differs across conditions.
435	  source: Results, Deterministic RL with a Large Loss, paragraph 2; Figure 5
436	  quote: Performance in novel blocks again showed a difference in performance across conditions [Fig.
437	    5; Condition; F(5,43) = 231.0, P < 0.001] and a difference in performance across trials in different
438	    conditions [Condition × Trial; F(85,313) = 4.6, P < 0.001]
439	  statistics:
[... 560 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/taswell-2018.yaml",
 "offset": 1000
}
```

```
1000	  source: Results, RL Models, paragraph 3
1001	  quote: We also examined the inverse temperatures from the model fits. These differed by experiment
1002	    [F(3,14) = 4.4, P = 0.021]. However, there were no differences across groups [F(1,5) = 0.0, P
1003	    = 0.887] or by group across experiments [F(3,14) = 1.5, P = 0.267]
1004	  statistics:
1005	  - about: Experiment
1006	    test: mixed-effects N-way ANOVA
1007	    statistic: F(3,14) = 4.4
1008	    p: 0.021
1009	    n: 4 control and 3 VS monkeys
1010	  - about: Group
1011	    test: mixed-effects N-way ANOVA
1012	    statistic: F(1,5) = 0.0
1013	    p: 0.887
1014	    n: 4 control and 3 VS monkeys
1015	  - about: Group by Experiment
1016	    test: mixed-effects N-way ANOVA
1017	    statistic: F(3,14) = 1.5
1018	    p: 0.267
1019	    n: 4 control and 3 VS monkeys
[... 571 more lines not kept]
```

**Agent calls Bash**

```bash
ls -R paper; git status --short; grep -l "^checks:" claims/*.yaml | head -3; f=$(grep -l "^checks:" claims/*.yaml | head -1); grep -n -A14 "^checks:" $f
```

```
paper:
10.1073-pnas.1809833115.pdf
10.1073-pnas.1809833115.supp.pdf
10.1073-pnas.1809833115.txt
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
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/aksenov-2026.yaml
423:checks:
424-- date: 2026-12-03
[... 13 more lines not kept]
```

**Agent**

The text side is mostly consistent. Next I check the claims that rest on figures.

**Agent calls Bash**

```bash
cd $TMPDIR && P=paper; python -I - <<E
import fitz
for f,ps in (("10.1073-pnas.1809833115.pdf",(1,2,3,4)),("10.1073-pnas.1809833115.supp.pdf",(0,1,2,3))):
    d=fitz.open("$P/"+f)
    for p in ps: d[p].get_pixmap(dpi=170).save(f"{'s' if 'supp' in f else 'm'}{p+1}.png")
E
pwd; ls
```

```
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'fitz'
/tmp/claude-1001
-home-runner-work--temp
-home-runner-work-encore-registry-encore-registry
bash-edit-diff
plugin-tool-staging
Shell cwd was reset to
```

**Agent calls Bash**

```bash
which pdftoppm mutool gs convert; python -c "import pypdfium2" ; python -c "import pypdf"; python -c "import matplotlib, PIL"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdfium2
ModuleNotFoundError: No module named 'pypdfium2'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import matplotlib, PIL
ModuleNotFoundError: No module named 'matplotlib'
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.1809833115.pdf",
 "pages": "2-5"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.1809833115.supp.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.1809833115.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cp claims/taswell-2018.yaml $TMPDIR/orig.yaml
cat > $TMPDIR/fix.py <<'E'
import re,textwrap,yaml
P='claims/taswell-2018.yaml'
s=open(P,encoding='utf-8').read()
head,body=s.split('\nclaims:\n',1)
blocks=re.split(r'(?m)^(?=- id: )',body); blocks=[b for b in blocks if b]
def field(b,key,fn):
    m=re.search(r'(?m)^  '+key+r': .*\n(?:    .*\n)*',b)
    old=' '.join(l.strip() for l in m.group(0).splitlines())[len(key)+2:]
    new=fn(old); assert ': ' not in new or key!='criterion',new
    if new==old: return b
    return b[:m.start()]+textwrap.fill(f'  {key}: '+new,100,subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)+'\n'+b[m.end():]
def rep(a,c):
    def f(t):
        assert t.count(a)==1,(a,t); return t.replace(a,c)
    return f
touched={}
def edit(i,a,c,key='criterion'):
    for n,b in enumerate(blocks):
        if b.startswith(f'- id: {i}\n'):
            blocks[n]=field(b,key,rep(a,c)); touched.setdefault(i,0); touched[i]+=1; return
    raise KeyError(i)
ids=[re.match(r'- id: (\S+)',b).group(1) for b in blocks]
crit={c['id']:c.get('criterion','') for c in yaml.safe_load(s)['claims']}
A="(a) random interactions of Monkey with Condition and with Trial are included, with the synthesized denominators of MATLAB's anovan, which the printed degrees of freedom support,"
A2="(a) random interactions of Monkey with Condition, with Trial and with Condition by Trial are included, with the synthesized denominators of MATLAB's anovan, which the printed degrees of freedom support,"
g1=[i for i in ids if A in crit[i]]
for i in g1: edit(i,A,A2)
AB=" The absence is judged on reading (a), the one the printed degrees of freedom support; (b) is shown as a variant."
for i in ('fig2-no-group-difference','fig3-no-group-difference','fig6c-no-group-interactions','fig7ab-aborts-no-group-effect','fig7cd-rt-no-group-effect'):
    edit(i,"A claim of absence"+(", judged on the Group effect, for which the paper prints its values." if 'aborts' in i else "."),"A claim of absence."+AB)
for i in ('figs2-familiar-effects','figs3-familiar-effects','figs4-familiar-effects'):
    edit(i,"Reproduced when Condition and Group","The absence of a Group by Condition effect is judged on reading (a); (b) is shown as a variant. Reproduced when Condition and Group")
edit('inverse-temperature-by-task-not-group',"supports (a).","supports (a). The two absences are judged on (a); (b) is shown as a variant.")
edit('autocorrelation-no-group-difference',"A claim of absence.","A claim of absence, judged with Monkey by task random, reading (a) of the inverse temperature claim.")
edit('fig7ab-aborts-no-group-effect',"Reproduced when Group has p >= 0.05 in both block types; partially reproduced in one; not reproduced in neither. The Group by Task interaction, the only one of task the nested design allows between fixed factors, is reported.",
 "The only interaction of task the nested design allows between fixed factors is Group by Task; the paper prints no values for it. Reproduced when Group and Group by Task have p >= 0.05 in both block types; partially reproduced when Group does in both but the interaction does not, or Group does in one block type only; not reproduced when Group has p < 0.05 in both.")
F="in an ANOVA with Model vs. Behavior and Group fixed and Monkey random, which gives the printed F(1,5)."
F2="in an ANOVA with Model vs. Behavior and Group fixed, and Monkey and its interaction with Model vs. Behavior random, so that the error term has the printed 5 degrees of freedom. Task 2 has 12 trials per condition and the others 18, and the paper does not say how they are averaged; each trial position is averaged over the tasks that have it, as the axis to trial 18 in Fig. 6A and 6B implies, and as a variant only positions 1 to 12 are used. The control without task 4 is averaged over three tasks."
g2=[i for i in ids if F in crit[i]]
for i in g2: edit(i,F,F2)
edit('figs5-other-fits-unbiased',"with Group fixed and Monkey random (Results, RL Models, paragraph 2)","with Group fixed, and Monkey and its interaction with Model vs. Behavior random, as the printed F(1,5) implies (Results, RL Models, paragraph 2)")
D="so that Group is tested against Monkey, as the printed F(1,5) shows."
edit('fig5-no-single-condition-group-effect',D,"so that Group is tested against Monkey, as the F(1,5) printed for task 3 shows (with the six animals of task 4, 4 denominator degrees of freedom).")
edit('deficit-specific-to-gain-pairs',D,"so that Group is tested against Monkey, as the F(1,5) printed for task 3 shows (with the six animals of task 4, 4 denominator degrees of freedom).")
B='bic-prefers-cue-model'
edit(B,"By the Bayesian information criterion the CUE model is the best model more often than the VALENCE model (57% of sessions) across groups, a preference not significant in either group alone.",
 "By the Bayesian information criterion the CUE model is the best model more often than the VALENCE model in every animal, averaged across tasks. The preference is significant across groups (57% of sessions) but not in the controls (57%) or the VS group (57%) alone.",'statement')
edit(B,"Across groups, there was","In all animals in both groups, averaged across tasks, the CUE model was more frequently the best model than the VALENCE model. Across groups, there was",'quote')
edit(B,"and the percentage is within tolerance under one reading;","every animal's task-averaged fraction is above 0.5, and the three percentages are within tolerance under one reading;")
n=ids.index(B); old="""    value: 57
    tolerance: 5.7
    unit: '%'
"""
assert blocks[n].count(old)==1
blocks[n]=blocks[n].replace(old,old+"  - quantity: sessions best fit by the CUE model, controls\n"+old+"  - quantity: sessions best fit by the CUE model, VS\n"+old)
h1="""#   the interactions. Every reading is (a) or (b) of the criteria. The printed denominator degrees
#   of freedom are small and vary from test to test, which fits (a).
"""
assert h1 in head
head=head.replace(h1,"""#   the interactions. Every reading is (a) or (b) of the criteria. The printed denominator degrees
#   of freedom are small and vary from test to test, which fits (a). Condition by Trial is printed
#   with 38 to 398, below the 425 or 495 of a Monkey by Condition by Trial term with seven animals,
#   so (a) holds that term too; without it the effect would be tested against the residual. Claims
#   of absence are judged on (a) alone (docs/protocol.md, Reader, step 3).
""")
h2="""# exist; the Discussion says the CUE model best fit all tasks, while the Results give 57% of
# sessions.
"""
assert h2 in head+'\n'
head=(head+'\n').replace(h2,h2[:-1]+""" The Discussion (RL Model, paragraph 2) says both groups showed significant learning in
# -1 vs. -2 in all tasks, while the Results find neither group significant alone in task 2 and the
# VS group not significant in task 3. The claims follow the Results.
""").rstrip('\n')
ch=[
"Header and the "+str(len(g1))+" accuracy ANOVA claims (fig2 to fig5 condition, group and no-group claims; figs1 to figs4 familiar effects). Reading (a) had only Monkey by Condition and Monkey by Trial random and said the printed degrees of freedom support it. They do not for Condition by Trial, printed with 38, 398, 135 and 313 denominator degrees of freedom, which needs a random Monkey by Condition by Trial term. Added to (a).",
"fig2-no-group-difference, fig3-no-group-difference, fig6c-no-group-interactions, inverse-temperature-by-task-not-group, autocorrelation-no-group-difference, fig7ab-aborts-no-group-effect, fig7cd-rt-no-group-effect, figs2 to figs4 familiar effects. Two ANOVA readings were left standing for a claim of absence, which the protocol judges on the paper's test alone. Now judged on (a), which the printed denominators support (14 is Monkey by Task and 15 Monkey by Cue with one animal lacking task 4), with (b) as a variant.",
"fig7ab-aborts-no-group-effect. The statement says task does not interact with other variables, but the outcome ignored it. Group by Task now counts toward the outcome (Results, Aborted Trials and Reaction Times, paragraph 1).",
"fig6ab-valence-overpredicts, fig6ab-valence-overpredicts-vs-more, fig6ab-cue-matches-behavior, fig6ab-cue-fit-by-group, figs5-other-fits-unbiased. The ANOVA named only Monkey as random and said this gives F(1,5); the 5 degrees of freedom need Monkey by Model vs. Behavior as the error term. Added.",
"The four fig6ab claims. Averaging over tasks with 12 and 18 trials per condition was not named as open. Now named, with the reading the axis of Fig. 6A and 6B implies and a variant.",
"fig5-no-single-condition-group-effect, deficit-specific-to-gain-pairs. The printed F(1,5) was cited for task 4, which prints no such test and has six animals. Now cited as task 3's, with 4 denominator degrees of freedom for task 4.",
"bic-prefers-cue-model. The paper also says CUE was more often best in all animals and prints 57% for each group (Results, RL Models, paragraph 2). Statement, quote, expected values and criterion now include both.",
"Header. Added the conflict between the Discussion (significant learning in -1 vs. -2 in all tasks, both groups) and the Results of tasks 2 and 3.",
"Not settled. How model performance was computed (fitted probabilities or simulated choices) is not stated; both readings stay in the fig6ab and figs5 claims.",
"Not settled. The level of the learning correlation (animal means or sessions), its coefficient, and whether the later loss-loss tests are on the correlation or on accuracy against chance are not stated; the readings stay.",
"Not settled. What the zero-token percentages are a percentage of, and how reaction time is defined, are not stated; the readings stay.",
"Not settled. The Methods say none of the additional models i to iii predicted behavior well, with no results or measure; other-models-no-better covers only the separate inverse temperature for losses, which the Discussion states.",
]
out="checks:\n- date: 2026-12-25\n  kind: agent\n  model: claude-opus-5-6\n  ready: true\n  changes:\n"
for c in ch:
    assert ': ' not in c and ' #' not in c
    out+='  - '+c+'\n'
open(P,'w',encoding='utf-8').write(head+'\nclaims:\n'+''.join(blocks).rstrip('\n')+'\n'+out)
print(len(g1),g1,len(g2),g2)
E
python $TMPDIR/fix.py && python tools/claims_check.py claims/taswell-2018.yaml paper/*.txt; git diff --stat -- claims; git diff -U0 -- claims | grep '^+' | head -330; grep -nic 'rather\|—' claims/taswell-2018.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<E
import yaml,os
a=yaml.safe_load(open(os.environ['TMPDIR']+'/orig.yaml'));b=yaml.safe_load(open('claims/taswell-2018.yaml'))
for x,y in zip(a['claims'],b['claims']):
    assert x['id']==y['id']
    d=[k for k in y if x.get(k)!=y[k]]
    if d: print(x['id'],d)
print(y['id'], b['checks'][0]['ready'], len(b['checks'][0]['changes']))
print(b['claims'][[c['id'] for c in b['claims']].index('bic-prefers-cue-model')])
E
sed -n 28,64p claims/taswell-2018.yaml; git status --short | grep -v '^??'
```

```
fig2-condition-effect ['criterion']
fig2-no-group-difference ['criterion']
fig3-condition-effect ['criterion']
fig3-no-group-difference ['criterion']
fig4-condition-effect ['criterion']
fig4-group-effect ['criterion']
fig5-condition-effect ['criterion']
fig5-group-effect ['criterion']
fig5-no-single-condition-group-effect ['criterion']
deficit-specific-to-gain-pairs ['criterion']
figs5-other-fits-unbiased ['criterion']
fig6ab-valence-overpredicts ['criterion']
fig6ab-valence-overpredicts-vs-more ['criterion']
fig6ab-cue-matches-behavior ['criterion']
fig6ab-cue-fit-by-group ['criterion']
bic-prefers-cue-model ['statement', 'quote', 'expected', 'criterion']
fig6c-no-group-interactions ['criterion']
inverse-temperature-by-task-not-group ['criterion']
autocorrelation-no-group-difference ['criterion']
fig7ab-aborts-no-group-effect ['criterion']
[... 45 more lines not kept]
```

**Agent**

The claims file for `taswell-2018` is fit for an attempt. I corrected several criteria and one incomplete claim, and marked it `ready: true`.

**Checker:** `claims/taswell-2018.yaml: 53 claims, 53 quotes, 104 statistical values, 0 problems`

I read the paper's text, all its figures and the supplement. Every recorded statistic matches the paper and is a result, not a threshold. Every main finding has a claim, and none comes from outside the paper. I changed no ids or recorded statistics.

**Changes, by claim**
- **Accuracy ANOVAs (8 claims on fig2 to fig5, 4 on figs1 to figs4):** Reading (a) left out the random Monkey by Condition by Trial term. The printed Condition by Trial denominators (38, 398, 135, 313) need that term, so I added it.
- **Claims of absence:** This covers fig2, fig3, fig6c, inverse temperature, autocorrelation, fig7ab, fig7cd, and the Group by Condition part of figs2 to figs4. They left two ANOVA readings standing, but the protocol judges absence on the paper's own test. They are now judged on (a), with (b) as a variant.
- **`fig7ab-aborts-no-group-effect`:** The outcome ignored the "no task interactions" half of the statement. Group by Task now counts.
- **Four fig6ab claims and `figs5-other-fits-unbiased`:** I added the Monkey by Model vs. Behavior error term that the printed F(1,5) requires.
- **Four fig6ab claims:** Averaging tasks of 12 and 18 trials per condition is now named as open.
- **`fig5-no-single-condition-group-effect`, `deficit-specific-to-gain-pairs`:** The F(1,5) was cited as if printed for task 4. It is now cited as task 3's, with 4 denominator degrees of freedom for task 4's six animals.
- **`bic-prefers-cue-model`:** I added that the CUE model was more often best in every animal, and the 57% printed for each group.
- **Header:** I noted that the Discussion and Results conflict on loss-loss learning in tasks 2 and 3.

**Still open (the paper does not say)**
- Whether model performance means fitted probabilities or simulated choices.
- The level and coefficient of the learning correlation, and whether the loss-loss tests in tasks 3 and 4 use the correlation or accuracy against chance.
- What the zero-token percentages are a percentage of.
- How reaction time is defined.
- Results for the additional models i to iii. `other-models-no-better` covers only the separate inverse temperature for losses.

The criteria name the allowed readings for the first four. All five are recorded under `checks`. Nothing was committed or pushed.

## End of run

19 turns, 2 minutes, $1.64 at API prices, result: success.
