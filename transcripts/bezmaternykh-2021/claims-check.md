# bezmaternykh-2021 · claims-check · run 52944850924

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper; wc paper/*.txt; for f in paper/*.txt; do python tools/claims_check.py claims/bezmaternykh-2021.yaml $f; done; cat docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/bezmaternykh-2021.yaml"
}
```

**Agent calls Bash**

```bash
cat paper/*.txt
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for the paper doi:10.1155/2021/8846097, "Brain Networks Connectivity in Mild to Moderate
2	# Depression: Resting State fMRI Study with Implications to Nonpharmacological Treatment", on
3	# OpenNeuro ds002748 (study 1) and ds003007 (study 2).
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-31, protocol as stated in docs/protocol.md.
6	#
7	# Text read. The full text as served by PubMed Central (PMC7822653, open access JATS), in
8	# paper/10.1155-2021-8846097.txt, with the Methods, the legends of Figures 1 to 4 and Tables 1 to
9	# 11. The text mentions no supplement. No PDF was supplied and the figures were not seen; every
10	# number used here is printed in the text or a table. Table numbers below follow the order of the
11	# tables in the text file, which agrees with the citations in the Results.
12	#
13	# Code read. None. The paper links no analysis code. It names SPM12, GIFT 3.0a, the FNC toolbox
14	# (mialab.mrn.org/software/fnc) and SPSS 21. The FNC address now leads to a page at
15	# trendscenter.org that describes the toolbox in two sentences, with no code, manual or
16	# default values (visited 2026-12-31).
17	#
18	# Seen of the datasets. The title and readme of each on OpenNeuro, nothing else. ds002748
19	# (snapshot 1.0.5) is described as 51 subjects with mild depression and 21 healthy controls;
20	# ds003007 (snapshot 1.0.1) as two sessions in three groups (no treatment, CBT, NFB). Both say 100
[... 1549 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1155-2021-8846097.txt",
 "limit": 760
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1155-2021-8846097.txt",
 "offset": 761
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Grep**

```json
{
 "pattern": "Reader|claims file|tolerance|^#|checks",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

```
1:# Protocol for an attempt
13:- The **reader** reads the paper and writes the claims file: every finding,
14:  and how each is to be tested, taken from the paper. A second reader checks
15:  it against the paper. Readers never see the dataset's data.
17:  understand the claims, but the claims file binds it: it cannot change a
21:- The **verifier** checks the author's work and must not be the author.
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
30:write the claims file. The other runs are made with the
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
100:     numbers the attempt must match, with tolerances, stay in `expected`.
106:   - `expected`: each reported number the claim rests on, with a tolerance.
110:     widened by 10% of each bound. Give the reason for any other tolerance.
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
175:A second reader, in a separate run, checks the claims file against the paper:
182:show is wrong, and records each change, with its reason, under `checks` at
183:the end of the file. A claims file is ready for an attempt when its last check
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
grep -ln '^checks:' claims/*.yaml | head -3; grep -n checks -A25 tools/claims_check.py | head -80; git status --short
```

```
claims/abadchi-2020.yaml
claims/abramson-2023.yaml
claims/adams-2017.yaml
5:Validates the file against schemas/claims.schema.json, checks every quote word for word
6-(fragments split on "...", found in order) and looks for every recorded p-value and
7-confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
8-files (a paper and its supplement) are searched together. A value printed in a form the
9-checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
10-confirmed by reading. Exits non-zero on any problem.
11-"""
12-
13-from __future__ import annotations
14-
15-import html
16-import re
17-import sys
18-import unicodedata
19-from pathlib import Path
20-
21-import yaml
[... 20 more lines not kept]
```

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

**Agent calls Bash**

```bash
grep -n '^checks:' -A25 claims/abadchi-2020.yaml; grep -n '"checks"' -A45 schemas/claims.schema.json; grep -n 'p_relation\|"inferred"\|"n":' -A8 schemas/claims.schema.json
python3 - <<'E'
from math import sqrt
from scipy.stats import t
import yaml
def h(s,n):return round(t.ppf(.975,n-1)*s/sqrt(n),3)
rows={'1-9':(.27,.32),'1-16':(.19,.38),'2-20':(.32,.30),'5-8':(.36,.38),'5-17':(.29,.35),'9-16':(.21,.29),'11-13':(.37,.30),'11-17':(.30,.34)}
for k,(a,b) in rows.items(): print(k,h(a,21),h(b,51))
m={'1-9':(-.09,.14),'1-16':(.52,.35),'2-20':(.04,.21),'5-8':(.15,.37),'5-17':(.13,-.02),'9-16':(-.12,.07),'11-13':(.03,.23),'11-17':(.04,.18)}
for k in m:
  a,b=rows[k];d=m[k][0]-m[k][1];sp=sqrt((20*a*a+50*b*b)/70);print(k,'t',d/sp/sqrt(1/21+1/51),'w',d/sqrt(a*a/21+b*b/51))
for n,l in [(15,[(.3,.36),(.12,.33),(.16,.26),(.15,.18),(.17,.22)]),(14,[(.4,.22),(.33,.27),(.36,.22),(.34,.25),(.3,.35)]),(8,[(.38,.28),(.32,.24),(.3,.15),(.39,.26),(.35,.38)]),(6,[(.39,.14),(.17,.26),(.26,.42)])]:
  for a,b in l: print(n,a,b,h(a,n),h(b,n))
for r,p in((.273,.026),(.296,.016)):
  for n in range(60,73):
    x=r*sqrt((n-2)/(1-r*r));print(r,n,round(2*t.sf(x,n-2),4))
for r,n in ((-.949,5),(-.158,5),(.9,5),(.8,4),(-.627,10),(-.627,11),(.615,11),(.615,10),(.646,10),(.64,10),(.64,11),(-.672,10),(.774,11),(.774,10),(.716,10),(-.734,10),(.701,14),(-.677,14),(-.674,14),(-.637,14)):
  print(r,n,round(2*t.sf(abs(r)*sqrt((n-2)/(1-r*r)),n-2),4))
for t_,df in((-2.93,70),(2.59,70),(2.59,66),(-2.97,70),(1.89,70),(-2.13,70)):print(t_,df,2*t.sf(abs(t_),df))
E
```

```
Exit code 1
909:checks:
910-- date: 2026-12-27
911-  kind: agent
912-  model: "claude-opus-5-6"
913-  ready: true
914-  changes:
915-  - Read against the full text and the figure images on the publisher's site (version 3). The six
916-    p-values the checker does not find were in the file before and are in the text as powers of ten.
917-  - Opening comment, M8, the length of the peri-SWR trace and whether later ripples of a bundle count as
918-    events of their own are open in the Methods and were not named; added, with readings.
919-  - fig1c-voltage-tracks-lfp, Pearson at zero lag was not marked as a choice; the paper names no
920-    coefficient.
921-  - fig1s2-emg-pupil, the 50 ms limit on zero lag was the only reading and is not in the paper; the panel
922-    spans 100 s, so 1 s is added as a reading. The maximum must be positive, as drawn, in place of
923-    the largest absolute value.
924-  - fig2s5-unrestrained-lfp, the criterion put M2 in the somatomotor subnetwork, but Figure 2C i does not,
925-    and the legend counts four regions of the five plotted; both sets are now readings.
926-  - fig2s2e-intervals-not-poisson, the detection joins SWRs under 50 ms apart, so the first bin is empty by
927-    construction; residuals are now taken from 50 to 250 ms.
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
from math import *
import yaml,re
def cdf2(t,df):
    # two-tailed p by Simpson over theta
    a=atan(abs(t)/sqrt(df));n=2000;h=a/n
    f=lambda x:cos(x)**(df-1)
    s=f(0)+f(a)+sum((4 if i%2 else 2)*f(i*h) for i in range(1,n))
    c=exp(lgamma((df+1)/2)-lgamma(df/2))/sqrt(pi)
    return 1-2*c*s*h/3
def q(df):
    lo,hi=0,20
    for _ in range(60):
        m=(lo+hi)/2
        if cdf2(m,df)>.05: lo=m
        else: hi=m
    return lo
txt=[l.strip() for l in open('paper/10.1155-2021-8846097.txt')]
txt=[l.replace('–','-') for l in txt if l]
d=yaml.safe_load(open('claims/bezmaternykh-2021.yaml'))
ns={'nt':15,'tr':14,'cbt':8,'nfb':6}
start={'nt':'No treatment group','tr':'Combined treatment group','cbt':'Cognitive behavioral therapy group','nfb':'fMRI neurofeedback group'}
def ms(x): return [float(v) for v in x.split(' ± ')]
for c in d['claims']:
    m=re.match(r'(s1|s2-(nt|tr|cbt|nfb))-.*?ic(\d+)-ic(\d+)$',c['id'])
    if not m: continue
    pair=f'{m[3]}-{m[4]} '
    i0=txt.index('All cases') if m[1]=='s1' else txt.index(start[m[2]])
    i=next(j for j in range(i0,len(txt)) if txt[j].startswith(pair))
    r=txt[i+1:i+(9 if m[1]=='s1' else 5)]
    (a,sa),(b,sb)=ms(r[0]),ms(r[1])
    n1,n2=(21,51) if m[1]=='s1' else (ns[m[2]],)*2
    e=c['expected']
    print(c['id'],r,[(x['value'],x['tolerance']) for x in e],'calc',round(q(n1-1)*sa/sqrt(n1),3),round(q(n2-1)*sb/sqrt(n2),3),[(s['statistic'],s['p']) for s in c['statistics']], 'OK' if (e[0]['value'],e[1]['value'])==(a,b) else 'BAD')
    if m[1]=='s1':
        sp=sqrt((20*sa*sa+50*sb*sb)/70);print('   student',round((a-b)/sp/sqrt(1/21+1/51),2),'welch',round((a-b)/sqrt(sa**2/21+sb**2/51),2))
def pr(r,n): return round(cdf2(r*sqrt((n-2)/(1-r*r)),n-2),4)
print([(n,pr(.273,n),pr(.296,n)) for n in range(62,73)])
for r,n in ((-.949,5),(.9,5),(.8,4),(-.627,10),(-.627,11),(.615,10),(.615,11),(.64,10),(.646,10),(-.672,10),(-.672,11),(.774,10),(.716,10),(-.734,10),(-.734,11),(.701,14),(.63,14),(-.598,14),(-.637,14),(-.677,14),(-.674,14),(.625,14)): print(r,n,pr(r,n))
E
python3 $TMPDIR/c.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/bezmaternykh-2021.yaml'
s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a)
    s=s.replace(a,b)
def inclaim(cid,a,b):
    global s
    i=s.index(f'- id: {cid}\n'); j=s.find('\n- id: ',i+5); j=len(s) if j<0 else j
    blk=s[i:j]; assert blk.count(a)==1,(cid,blk.count(a),a)
    s=s[:i]+blk.replace(a,b)+s[j:]
r("""#    IC6, IC12 and IC19 were rejected although their signed grey matter value is the largest, and
#    IC17 was accepted although its absolute white matter value (0.19) exceeds its grey matter
#    value (0.15). The components of M6 are used for the pair claims whatever this rule gives.
""","""#    IC6, IC12 and IC19 were rejected although their signed grey matter value is the largest.
#    IC17 was accepted although its absolute white matter value (0.19) exceeds its grey matter
#    value (0.15), and IC13 although its absolute CSF value (0.02) exceeds its grey matter value
#    (0.01). In Table 5, where all values are positive and the readings agree, IC6 was rejected
#    although its grey matter value (0.24) is the largest. By the printed values the rule accepts
#    14 components in study 1 under (a), IC14 aside, and 14 in study 2, not 11 and 13. The
#    components of M6 are used for the pair claims whatever this rule gives.
""")
r("""#   score; Table 4 has two such pairs, 1-9 and 9-16, both of that kind.
""" if "#   score; Table 4 has two such pairs, 1-9 and 9-16, both of that kind.\n" in s else """#   depression score; Table 4 has two such pairs, 1-9 and 9-16, both of that kind.
""","""#   depression score; Table 4 has two such pairs, 1-9 and 9-16, both of that kind.
# - The abstract says weak baseline FC of the within-DMN pair (10-12) predicted improvement on MADRS
#   in the no treatment group too; that group had no MADRS (Methods 2.4), and Table 7 shows the
#   relation for ZSRDS.
# - Discussion 4.3, paragraph 2 ends by saying that patients who keep the within-DMN connection
#   relatively strong benefit more; the same paragraph and Tables 7, 9 and 10 relate a strong
#   baseline to less improvement, and only the change in FC (Table 10) to more.
""")
inclaim('s1-seven-pairs-five-after-motion',"within tolerance under one reading of O4 and O6 to O9;","within tolerance under one reading of O1 to O4 and O6 to O9;")
inclaim('s1-rfr-cerebellum-ic2-ic20',"source: Table 3, row 2-20","source: Table 3, row 2-20; Methods 2.3, paragraph 5 (the rule for motion-related results)")
inclaim('s1-dmn-language-ic11-ic17',"source: Table 3, row 11-17","source: Table 3, row 11-17; Methods 2.3, paragraph 5 (the rule for motion-related results)")
for c in ('s1-rfr-cerebellum-ic2-ic20','s1-dmn-language-ic11-ic17'):
    inclaim(c,"inferred: Table 3 only; no sentence of the paper states this pair's result.","inferred: Read from Table 3 and the rule in Methods 2.3; no sentence of the paper states this\n    pair's result.")
inclaim('s1-no-correlation-within-groups',"MADRS were also tried is not said, as Table 4 shows ZSRDS only; they are shown as variants.",
"MADRS were also tried is not said, as Table 4 shows ZSRDS only; they are shown as variants.\n    Whether motion-correlated data were left out is not said either; (a) all cases, (b) after M9.\n    Open details O1 to O3, O5 to O7 and O10.")
inclaim('s2-decrease-untreated-increase-treated',"in both sets. Partially reproduced when one of the first two holds. In","in both sets. Partially reproduced when at least one of the first two holds but another part\n    fails. In")
inclaim('s2-cbt-no-change-correlations',"statement: In the CBT group, no change in FC is correlated with the change in depression scores.",
"statement: In the CBT group, the changes in FC of the pairs found in the dynamic comparisons are\n    not significantly correlated with the changes in depression scores.")
inclaim('s2-cbt-no-change-correlations',"prints one row only, so which scales were tried is not shown.","prints one row only (3-17 with ZSRDS, change r = -0.158, not significant), so which scales\n    were tried is not shown. Open details O2, O3, O5 to O7 and O10.")
inclaim('s2-dmn-ecn-unrelated-to-outcome',"The other two groups are shown as variants.","The other two groups are shown as variants.\n    Open details O2, O3, O5 to O7 and O10.")
inclaim('s2-dmn-ecn-unrelated-to-outcome',"Tables 9 and 10, which list no 11-16 row","Tables 7 to 10, which list no 11-16 row")
inclaim('s2-untreated-mostly-improve',"""Readings are (a) more than half improve on BDI and more than half on ZSRDS;
    (b) more than half improve on both scales; (c) more than half improve on at least one.
    Reproduced when (a) or (b) holds; partially reproduced when only (c) does. No imaging is used.""",
""""Depression estimates" is plural, so both scales count. Readings are
    (a) more than half improve on BDI and more than half on ZSRDS; (b) more than half improve on
    both scales at once. Reproduced when (a) or (b) holds. Partially reproduced when neither holds
    but more than half improve on at least one scale. Not reproduced otherwise. No imaging is
    used.""")
inclaim('two-pairs-shared-between-studies',"the paper takes IC12, and the other is shown as a\n    variant.","the paper takes IC12, and the other is shown as a\n    variant. IC11 of study 1 matches IC17 (r = 0.56) almost as well as IC16 (r = 0.57); the paper\n    takes IC16, and IC17 is shown as a variant.")
inclaim('no-result-survives-correction',"number of accepted pairs the bound is 0.05 over that number.","number of accepted pairs the bound is 0.05 over that number. Open details O1 to O8 and O10.")
r("- id: s2-tr-change-correlations\n","""- id: s2-nfb-smn-unrelated-to-outcome
  statement: In the neurofeedback group, FC within the sensorimotor system (pair 13-14, paracentral
    lobule and supplementary motor), which falls after the course, is not correlated with clinical
    estimates.
  source: Discussion 4.2, paragraph 5; Table 9, which lists no 13-14 row
  quote: a decrease of FC within sensorimotor system is detected after neurofeedback course ... and
    not correlated with clinical estimates
  criterion: A claim of absence, judged on the paper's test. M1 to M8 on study 2, neurofeedback
    patients with the scores needed; Spearman correlations of baseline FC and of the change in FC
    of pair 13-14 with the changes in MADRS, BDI and ZSRDS, p < 0.05 uncorrected (Results,
    paragraphs 4 and 5). Reproduced when none is significant, not reproduced when any is; every
    coefficient is given, with its N. The sentence does not say whether baseline FC, its change or
    both are meant, nor which scales; both and all three are tested, as the Results do for the
    other pairs, and Table 9 prints MADRS and ZSRDS only. Open details O2, O3, O5 to O7 and O10.
  data: with_inputs
  depends_on:
  - s2-components
  datasets:
  - openneuro-ds003007
- id: s2-tr-change-correlations
""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-31
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text. Every mean, SD, t, p, r and N was compared with Tables 1 to 11, and the
    tolerances of the means were recomputed from the printed SDs. No recorded value was changed.
  - Opening comment, O4, IC13 of study 1 is an exception to the absolute reading and IC6 of study 2 to
    both (Tables 2 and 5), which the file did not say. Added, with the counts the printed values give.
  - Opening comment, two more places where the paper disagrees with itself are listed, the MADRS of the
    no treatment group in the abstract and the last sentence of Discussion 4.3, paragraph 2.
  - s1-seven-pairs-five-after-motion, the readings left out O1 to O3, which the other study 1 claims
    name and which can change the counts. Added.
  - s1-rfr-cerebellum-ic2-ic20 and s1-dmn-language-ic11-ic17, "related to motion" comes from the rule in
    Methods 2.3, paragraph 5, not from Table 3. Source and inferred note now say so.
  - s1-no-correlation-within-groups, whether motion-correlated data were left out is open, as for the
    combined group, and was not named. Added, with the open details.
  - s2-decrease-untreated-increase-treated, the outcome was undefined when both directions hold but a
    pair is in both sets. Now partially reproduced.
  - s2-cbt-no-change-correlations, the statement covered every change in FC; the paper speaks of the pairs
    in the dynamic comparisons (Results, paragraph 4). Narrowed, the printed value of 3-17 and the open
    details added.
  - s2-nfb-smn-unrelated-to-outcome, new claim. Discussion 4.2, paragraph 5 states this absence and no
    claim covered it.
  - s2-dmn-ecn-unrelated-to-outcome, Tables 7 and 8 also list no 11-16 row. Source corrected and the open
    details named.
  - s2-untreated-mostly-improve, improvement on at least one scale was listed as a reading but gave only
    a partial outcome, against the protocol's rule for readings. It is now only the partial outcome,
    since the paper says "estimates".
  - two-pairs-shared-between-studies, the near tie of study 1 IC11 between IC16 and IC17 (Table 11) was
    not named. Added as a variant.
  - no-result-survives-correction, the open details were not named. Added.
  - Not settled, the figures were not seen, so what Figures 1 to 4 show rests on their legends.
  - Not settled, the paper gives no bound for the lag. The limits of 1 and 2 TR in O6 are the first
    reader's, marked there as not the paper's, and pair claims may rest on that assumption.
  - Not settled, the paper gives no corrected bound for study 2 or for the correlations. The one in
    no-result-survives-correction extends the study 1 rule, as the criterion says.
  - Not settled, the paper says 6 minutes of rest, while 100 scans at 2.5 s, as the opening comment quotes
    the dataset readmes, is about 4 minutes. The paper does not give the number of volumes.
  - Not settled, with 4 patients the exact permutation p of a rank correlation of 1 is 0.083, so the
    MADRS results of Table 9 can be significant only by the t approximation (O10, reading a).
"""
open(p,'w').write(s)
E
python3 $TMPDIR/e.py && python tools/claims_check.py claims/bezmaternykh-2021.yaml paper/*.txt; git diff --stat; grep -nw rather claims/bezmaternykh-2021.yaml; grep -n '—' claims/bezmaternykh-2021.yaml; python3 -c "
import yaml;d=yaml.safe_load(open('claims/bezmaternykh-2021.yaml'));print(len(d['claims']),[type(c) for c in d['checks'][0]['changes'] if not isinstance(c,str)],d['checks'][0]['date'])"
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/bezmaternykh-2021.yaml: 47 claims, 42 quotes, 58 statistical values, 0 problems`

**Ready:** yes (`ready: true`). I compared all recorded values with Tables 1 to 11 and recomputed the tolerances of the mean FC values from the printed SDs. No recorded value needed changing.

**Changes to the opening comment**
- **O4 (tissue rule):** I added two exceptions it missed, study 1 IC13 and study 2 IC6. By the printed values the rule accepts 14 components in each study under the signed reading, not the paper's 11 and 13. That count leaves out IC14 of study 1.
- **Contradictions in the paper:** I added two. The abstract cites MADRS for the no treatment group, which had none. The last sentence of Discussion 4.3, paragraph 2 contradicts the 10-12 results.

**Changes by claim**
- **`s1-seven-pairs-five-after-motion`**: added the missing readings O1 to O3.
- **`s1-rfr-cerebellum-ic2-ic20`, `s1-dmn-language-ic11-ic17`**: the source now cites the motion rule in Methods 2.3, paragraph 5.
- **`s1-no-correlation-within-groups`**: whether motion-correlated data were left out is now named as open.
- **`s2-decrease-untreated-increase-treated`**: defined the outcome when both directions hold but a pair is in both sets.
- **`s2-cbt-no-change-correlations`**: narrowed the statement to the pairs the paper tested.
- **`s2-nfb-smn-unrelated-to-outcome`**: new claim, for an absence stated in Discussion 4.2, paragraph 5 that no claim covered.
- **`s2-dmn-ecn-unrelated-to-outcome`**: corrected the source to Tables 7 to 10 and named the open details.
- **`s2-untreated-mostly-improve`**: improvement on at least one scale now gives only a partial outcome and is no longer listed as a reading.
- **`two-pairs-shared-between-studies`**: added the near tie of study 1 IC11 between IC16 (0.57) and IC17 (0.56) as a variant.
- **`no-result-survives-correction`**: named the open details.

**Still open (recorded under `checks`)**
- The figures were not supplied, so what they show rests on their legends.
- The paper gives no limit for the lag. The 1 and 2 TR limits are the first reader's assumption and are marked as such.
- The paper gives no corrected threshold for study 2 or for the correlations. The criterion extends the study 1 rule to them.
- The paper says 6 minutes of rest, but 100 scans at 2.5 s, as the file quotes from the dataset readmes, is about 4 minutes.
- With 4 patients, the neurofeedback MADRS correlations can be significant only by the t approximation; the smallest exact p is 0.083.

Nothing was committed or pushed.

## End of run

12 turns, 2 minutes, $1.19 at API prices, result: success.
