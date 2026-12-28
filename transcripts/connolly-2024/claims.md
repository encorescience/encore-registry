# connolly-2024 · claims · run 52190576224

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^## /{p=0} /^## .*Reader/{p=1} p' docs/protocol.md; grep -n '^#' docs/protocol.md; ls -la paper claims | head -60; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; git log --stat -2 | head -40; git status --short
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "paper",
    "claims"
  ],
  "properties": {
    "schema_version": {
      "const": 2
    },
    "dataset": {
      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
      "type": "object",
      "additionalProperties": false,
      "required": [
[... 387 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.heliyon.2024.e34257.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls claims/connolly* papers/datasets/connolly* papers/connolly* scripts 2>&1; cat papers/datasets/connolly-2024.yaml; mkdir -p $TMPDIR/supp; cd $TMPDIR/supp; unzip -qo paper/*.docx; ls -la word word/media; python3 -I - <<'E'
import re
x=open('word/document.xml',encoding='utf8').read()
x=re.sub(r'</w:p>','\n',x); x=re.sub(r'</w:tc>',' | ',x)
import html
print(html.unescape(re.sub(r'<[^>]+>','',x)))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement is a large Word file, so I'll parse it into proper text with its tables and handle any tracked changes.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ex.py <<'E'
import sys,xml.etree.ElementTree as ET
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
r=ET.parse(sys.argv[1]).getroot()
from collections import Counter
print(Counter(e.tag.split('}')[1] for e in r.iter() if e.tag in(W+'ins',W+'del',W+'tbl',W+'drawing')),file=sys.stderr)
def t(p): return ''.join((e.text or '') if e.tag==W+'t' else '\t' if e.tag==W+'tab' else '[IMG]' if e.tag==W+'drawing' else '' for e in p.iter() )
def walk(n):
  for c in n:
    if c.tag==W+'p':
      s=t(c).strip()
      if s: print(s)
    elif c.tag==W+'tbl':
      print('<<TABLE')
      for row in c.iter(W+'tr'): print(' | '.join(' '.join(t(p) for p in tc.iter(W+'p')).strip() for tc in row.findall(W+'tc')))
      print('TABLE>>')
    else: walk(c)
walk(r)
E
python3 -I $TMPDIR/w/ex.py $TMPDIR/supp/word/document.xml > $TMPDIR/w/supp.txt; wc $TMPDIR/w/supp.txt; cut -c1-160 $TMPDIR/w/supp.txt | head -150; cat papers/datasets/connolly-2024-seizure.yaml
```

```
Counter({'ins': 471, 'del': 92, 'drawing': 7, 'tbl': 7})
  301  8588 54114 /tmp/claude-1001/w/supp.txt
Title: Effects of acute hippocampal stimulation in the nonhuman primate penicillin model of temporal lobe seizures
Authors: Mark J. Connolly a,b, Brigitte Piallat c,d, Mohammad Sendi b, Babak Mahmoudi b,e, Melinda K. Higgins f, Claire-Anne Gutekunst g, Annaelle Devergnas †,a
†Corresponding
Affiliations:
a Emory National Primate Research Center, Emory University, Atlanta, GA, United States
b Wallace H. Coulter Department of Biomedical Engineering, Emory University and Georgia Institute of Technology, Atlanta, GA, United States
c Inserm, U1216, Grenoble, F-38000, France
d Université Grenoble Alpes, Grenoble, F-38000, France
e Department of Biomedical Informatics, Emory University School of Medicine, Atlanta, GA, United States
f Nell Hodgson Woodruff School of Nursing, Emory University, Atlanta, GA, United States
g Department of Neurosurgery, Emory University School of Medicine, Atlanta, GA, United States
h Department of Neurology, Emory University School of Medicine, Atlanta, GA, United States
i Department of Neurosurgery, Rutgers Robert Wood Johnson Medical School, New Brunswick, New Jersey
j Department of Neurosurgery, Rutgers New Jersey Medical School, New Brunswick, New Jersey
† Corresponding:
Annaelle Devergnas, PhD
Emory National Primate Research Center
954 Gatewood Drive
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^Figure 3: S/,/^Table 1/p' $TMPDIR/w/supp.txt; grep -n -i 'suppl\|Table S\|Sup Fig\|Figure S' $TMPDIR/w/supp.txt | cut -c1-200; L=$(grep -n -i 'supplementary' $TMPDIR/w/supp.txt | tail -1 | cut -d: -f1); sed -n '185,301p' $TMPDIR/w/supp.txt
```

```
Figure 3: Seizure outcomes for the GIN cohort. (A) Timeline of a PCN injection experiment. (B) Recording of a single seizure visible between the intermittent 5-second blocks of stimulation. (C) Wet-mounted coronal section of GIN 1 showing the left and right electrode trajectories targeting the hippocampus. (D) Effect of stimulation on seizure metrics. Line represents the median and boxes span from the 25th to 75th percentile. Effect of stimulation on seizure metrics were tested with GEE model and pairwise Sidak error for posthoc analyses, * p<0.05 **<0.01.
Table 1: Changes in seizure metrics in pre, stim, and post period for each stimulation condition in the GIN cohort.
57:Stimulation experiments were initiated after subjects recovered from surgery and each animal received unilateral hippocampal stimulation. In the GIN cohort stimulation was applied using the RC+S. W
60:In the EPC cohort, we evaluated 7 Hz Full ADMES, 7Hz Ring ADMES, 31 Hz Wide Ring, and 31 Hz Dual (Figure 2). The stimulation waveforms were current controlled, symmetric, biphasic square waves with
64:The subject-specific amplitude threshold was evaluated for each type of stimulation. Stimulation was applied for 2 minutes in a 5 seconds-on/5 seconds-off pattern followed by 2 minutes of washout. 
77:Combining the data from all three hemispheres, we found no significant difference between pre and stim periods for any of the simulation patterns tested (Figure 3D). However, we found that the tota
78:We did not find any significant difference when comparing seizure metrics between stimulation settings. This analysis confirmed the absence of difference between the pre and post stimulation period
99:With the combined data, we found an increase in the seizure frequency in the 7 Hz Full ADMES stimulation period compared to the pre-stimulation period (number of seizures/min change from 0.17 ± 0.0
100:Overall, these findings suggest that 7 Hz Ring ADMES might induce a reduction in seizure frequency in the post-
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -o 'r:embed="[^"]*"' ../supp/word/document.xml; grep -o 'Id="[^"]*"[^>]*media[^"]*"' ../supp/word/_rels/document.xml.rels; sed -n '178,192p' supp.txt
python3 -I - <<'E'
import re,unicodedata,difflib,os
P='paper/10.1016-j.heliyon.2024.e34257.txt'
n=lambda s:re.sub(r'\[[^a-z]*\]','',unicodedata.normalize('NFKC',s))
a=re.findall(r"[\w.%]+",n(open(P).read().split('## Methods')[1].split('## Discussion')[0]))
b=re.findall(r"[\w.%]+",n(open('supp.txt').read().split('\n2. Methods')[1].split('\n4. Discussion')[0]))
for o in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
  if o[0]!='equal' and o[4]>o[3]: print(o[0],'ART:',' '.join(a[o[1]:o[2]])[:200],'|| SUP:',' '.join(b[o[3]:o[4]])[:300])
E
curl -s -m 40 https://api.dandiarchive.org/api/dandisets/001054/versions/0.240701.1903/ | python3 -I -c "
import json,sys;d=json.load(sys.stdin);print(d.get('name'));print(d.get('description'));print([ (r.get('relation'),r.get('url'),r.get('name')) for r in d.get('relatedResource') or []])"
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image5.jpeg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image4.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image6.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image3.jpeg"
}
```

Result: no output.

**Agent calls Bash**

```bash
grep -L '^dataset:' claims/*.yaml | wc -l; ls claims/*.yaml | wc -l; grep -l 'GEE\|estimating equation' claims/*.yaml; sed -n '1,45p' claims/baker-2024.yaml
```

```
301
529
claims/mansvelder-2026.yaml
claims/mills-2026.yaml
# Claims for Baker, Hansford, Segala, Morsi, Huxley, Martin, Rockman & Wade (2024), "Binocular
# integration of chromatic and luminance signals", Journal of Vision 24(12):7,
# doi:10.1167/jov.24.12.7, tested on OSF:3vdga.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record as served by Europe PMC (PMC11556357, open access JATS,
# flattened): main text, Materials and methods, Results, Discussion, Table 1, figure legends and
# the Appendix (Figures A1 to A3, legends only). The paper has no separate supplement. No PDF was
# supplied and none was opened. The text drops the square-root sign: "( 2 to 2)" in Results,
# Experiment 1, paragraph 1 and in Discussion, Summation at threshold, reads "sqrt(2) to 2" in the
# paper's source (manuscript.qmd, below). The nine threshold elevation factors of Figure 5g and the
# nine slopes of Figure 5h are printed only in the figure, so they are not expected values here.
#
# Code read. The GitHub repository linked from the OSF project (OSF GitHub add-on,
# bakerdh/colourdippers), commit ae68dfafb1731516c6ed313553322cd62c57178c (2025-01-03).
[... 29 more lines not kept]
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch,WebSearch"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image7.jpeg"
}
```

Result: no output.

**Agent calls WebSearch**

```json
{
 "query": "SPSS GENLIN command syntax REPEATED subcommand default CORRTYPE INDEPENDENT COVB ROBUST default DISTRIBUTION NORMAL LINK IDENTITY IBM documentation"
}
```

**Agent calls WebFetch**

```json
{
 "url": "https://www.ibm.com/docs/en/spss-statistics/27.0.0?topic=genlin-repeated-subcommand-command",
 "prompt": "Quote the defaults for CORRTYPE, COVB, and SUBJECT/WITHINSUBJECT."
}
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls WebFetch**

```json
{
 "url": "https://www.ibm.com/docs/en/spss-statistics/27.0.0?topic=genlin-model-subcommand-command",
 "prompt": "Quote the defaults for DISTRIBUTION and LINK."
}
```

**Agent calls WebFetch**

```json
{
 "url": "https://www.ibm.com/docs/en/spss-statistics/27.0.0?topic=genlin-emmeans-subcommand-command",
 "prompt": "Quote what is said about PADJUST, SEQSIDAK, SIDAK and COMPARE defaults."
}
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/gen.py <<'E'
import textwrap,sys
HEAD='''# Claims for Connolly, Piallat, Sendi, Mahmoudi, Higgins, Gutekunst, Devergnas & Gross (2024),
# "Effects of acute hippocampal stimulation in the nonhuman primate penicillin model of temporal
# lobe seizures", Heliyon, doi:10.1016/j.heliyon.2024.e34257, tested on DANDI:001054.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record as flattened from Europe PMC JATS (PMC11296028), in full, and
# the supplement mmc1.docx: Supplementary Figure 1 and Tables S1 to S5. The docx is the authors'
# manuscript with tracked changes; it was read with insertions kept and deletions left out, and its
# Methods and Results match the article. Figures 3 and 4 were read from the images in the docx.
# Each is there twice: the image under a tracked deletion has other significance marks and was
# not used. No PDF was supplied. Of the dataset, only the archive's title and description were read.
#
# Code. The paper links none. It says only that all analyses were run in SPSS v.27. Where the
# Methods name a procedure and no option, SPSS 27's documented default is the first reading
# (IBM, GENLIN, MODEL and REPEATED subcommands: normal distribution, identity link, independent
# working correlation, robust covariance). That the authors kept the defaults is not stated.
#
# Data the paper used. Four adult rhesus macaques.
#   GIN cohort: 2 males (GIN-1, GIN-2), 3 hemispheres (GIN1-R, GIN1-L, GIN2-R); two 4-contact ring
#   leads; Medtronic RC+S; LFP from a single contact at 500 Hz; 12 penicillin (PCN) sessions, 43
#   blocks. Settings 7 Hz Ring ADMES, 20 Hz Dual Ring (not in GIN1-R), 125 Hz Dual Ring. A block is
#   20 min pre, 20 min stim, 20 min post.
#   EPC cohort: 1 male and 1 female (EPC 1, EPC 2), right hippocampus; two 12-contact segmented
#   electrodes; Blackrock Cerebus; LFP from each contact at 2000 Hz; 16 PCN sessions, 48 blocks.
#   Settings 7 Hz Full ADMES, 7 Hz Ring ADMES, 31 Hz Wide Ring, 31 Hz Dual Ring. A block is 10 min
#   pre, 20 min stim, 10 min post.
#   Stimulation was on for 5 s and off for 5 s through the stim period. Amplitudes are in Table S1.
#
# SHARED METHOD, cited by the criteria below.
#   Seizures (Methods, Seizure metrics). Onsets and offsets marked by hand by a blinded
#   experimenter; one hidden by the stimulation artifact is set at the beginning of the
#   stimulation. The paper gives no detection rule, so a test needs the authors' marks. If only
#   the LFP is available, the paper does not define how to obtain the seizures.
#   Metrics (Methods, Seizure metrics). For each pre, stim and post period: seizures per min,
#   seconds in seizure per min, and mean seizure duration in s. The value of a cell in Tables 1 and
#   2 is mean and std; the paper does not say over what, and the readings are given in the table
#   claims.
#   Phase test (Methods, Statistics; Table S2). One GEE per cohort, setting and metric, with phase
#   (pre, stim, post) as the factor, then the three pairwise comparisons with Sidak adjustment,
#   significant at p < 0.05.
#   Setting test (Methods, Statistics; Table S4). One between-groups ANOVA per cohort, metric and
#   period, with stimulation setting as the factor and the block as the unit, p < 0.05.
#   Robustness (Methods, Statistics). Friedman's ANOVA for the phases and Kruskal-Wallis for the
#   settings, shown as variants. The paper prints no result of them.
#
# OPEN DETAILS, fixed by neither the paper nor code, with the readings to run.
#   O1 Cluster (subject) of the GEE. (a) the animal, the literal reading of "the non-independence
#      of the multiple trials within each animal"; (b) the implanted hemisphere, the unit of Table
#      S3 (GIN only; the same as (a) in EPC); (c) the block within the animal, whose three phases
#      are the "three repeated sequential measurements". With (a) the robust covariance rests on two
#      clusters, so the overall phase test on 2 degrees of freedom is singular; say so if met.
#   O2 Working correlation. (a) independent, the SPSS default; (b) exchangeable. Distribution,
#      link and covariance estimator are not stated either; the defaults are used, and a
#      model-based covariance is shown as a variant.
#   O3 Seizures that cross a period boundary. (a) counted in the period of their onset, with their
#      whole duration; (b) counted in the period of their onset, with time in seizure cut at the
#      boundary; (c) counted in every period they overlap, cut at its bounds.
#   O4 Mean duration in a period with no seizure. (a) zero, which the zero lower ends of the EPC
#      duration boxes in Figure 4D suggest; (b) missing.
#   When readings of O1 to O4 give different outcomes, the author follows docs/protocol.md
#   (Reader, step 3): the reading the paper best supports is adopted as an assumption.
#
# CONFLICTS inside the paper.
#   - The abstract says seizure frequency in 7 Hz Full ADMES rose against post-stimulation, and that
#     pre and stim did not differ. Results, Figure 4D and the Discussion report a rise from pre to
#     stim (p = 0.036). The Results are followed.
#   - Results say the comparison of settings confirmed no pre to post difference (citing Table S3),
#     while the paragraph before reports one for 7 Hz Ring ADMES (p = 0.005). The setting test is in
#     Table S4.
#   - Table S5: the blocks headed "Time spent in seizure" and "Mean seizure duration" are swapped,
#     judged by Table 2; and 2.20 for EPC 1, 7 Hz Full ADMES, post, does not fit the pooled 0.18.
#   - Table S3: the std of the mean durations repeat those of the time in seizure, and the three
#     hemispheres' stim durations for 7 Hz Ring ADMES (42.85, 40.38, 40.51) all exceed the pooled
#     33.96 of Table 1.
#   - Figure 4D: the stim boxes of time in seizure lie near 2 s/min, against means of 6.70 to 7.69
#     in Table 2. The table is followed.
#
# Tolerances. The std the paper prints are spreads over blocks, wider than the effects claimed, and
# would let any result pass; 10% of the reported mean is used in their place. Counts are exact.
'''
out=[HEAD+'schema_version: 2\npaper: doi:10.1016/j.heliyon.2024.e34257\nclaims:\n']
def wrap(k,v,ind=2):
    assert ': ' not in v and ' #' not in v and v[0] not in '"\'[{*&', (k,v)
    out.append(textwrap.fill(f'{k}: {v}',98,initial_indent=' '*ind,subsequent_indent=' '*(ind+2),break_long_words=False,break_on_hyphens=False)+'\n')
def claim(id,statement,source,quote=None,inferred=None,stats=(),exp=(),crit=None,dep=()):
    out.append(f'- id: {id}\n')
    wrap('statement',statement); wrap('source',source)
    if quote: wrap('quote',quote)
    if inferred: wrap('inferred',inferred)
    if stats:
        out.append('  statistics:\n')
        for about,test,p,rel,corr,n in stats:
            out.append(f'  - about: {about}\n    test: {test}\n    p: {p}\n')
            if rel: out.append(f'    p_relation: "{rel}"\n')
            if corr: out.append(f'    corrected: {corr}\n')
            if n: out.append(f'    n: {n}\n')
    if exp:
        out.append('  expected:\n')
        for q,v,t,u in exp:
            out.append(f'  - quantity: {q}\n    value: {v}\n    tolerance: {t}\n')
            if u: out.append(f'    unit: {u}\n')
    if crit: wrap('criterion',crit)
    if dep:
        out.append('  depends_on:\n'); out.extend(f'  - {d}\n' for d in dep)
t10=lambda v: round(v*.1,4)
PH=['pre','stim','post']
U={'seizure frequency':'seizures/min','time spent in seizure':'s/min','mean seizure duration':'s'}
PAIR='GEE, pairwise post hoc'; OMNI='GEE, overall effect of phase (Table S2)'
GEE=('Phase test of the opening comment (Methods, Statistics), with readings O1, O2 and O3. ')

claim('gin-sessions-blocks','The GIN cohort comprised 12 penicillin sessions across 3 hemispheres in 2 animals, for 43 blocks of pre, stim and post, with each setting evaluated at least 3 times in each hemisphere, except 20 Hz Dual Ring, which was evaluated in one hemisphere of each animal.',
 'Results, first section (GIN cohort), paragraph 1',
 'In the GIN cohort, we performed 12 PCN seizure induction sessions across 3 hemispheres in 2 NHPs for a total of 43 blocks of pre/stim/post. ... All three stimulation settings were evaluated at least 3 times in each hemisphere, except for the 20 Hz Dual Ring stimulation, which was only evaluated in one hemisphere of each subject.',
 exp=[('GIN penicillin sessions',12,0,None),('GIN hemispheres',3,0,None),('GIN animals',2,0,None),('GIN pre/stim/post blocks',43,0,None)],
 crit='Reproduced when the four counts match exactly and each setting has at least 3 blocks in each hemisphere it was used in (GIN1-R has no 20 Hz blocks, Table S1). Partially reproduced when animals and hemispheres match and sessions or blocks do not. The number of blocks per setting and hemisphere is reported, as the paper does not print it.')
claim('epc-sessions-blocks','The EPC cohort comprised 16 penicillin sessions in 2 animals, for 48 blocks of pre, stim and post, with each setting evaluated at least 3 times per animal.',
 'Results, second section (EPC cohort), paragraph 1',
 'In the EPC cohort, 16 PCN seizure induction sessions were performed in 2 NHPs, for a total of 48 blocks of pre/stim/post. Each stimulation setting was evaluated at least 3 times per subject.',
 exp=[('EPC penicillin sessions',16,0,None),('EPC animals',2,0,None),('EPC pre/stim/post blocks',48,0,None)],
 crit='Reproduced when the three counts match exactly and each of the four settings has at least 3 blocks in each animal. Partially reproduced when the animals match and sessions or blocks do not. The number of blocks per setting and animal is reported, as the paper does not print it.')
claim('pcn-volume','The mean penicillin volume per injection was 3.5 microlitres in the GIN cohort and 12.0 microlitres in the EPC cohort.',
 'Results, first section, paragraph 1 (GIN) and second section, paragraph 1 (EPC)',
 'The mean volume of PCN per injection was 3.5 μL. ... The mean volume of PCN per injection was 12.0 μL.',
 exp=[('GIN mean PCN volume per injection',3.5,.35,'microlitre'),('EPC mean PCN volume per injection',12.0,1.2,'microlitre')])
claim('seizure-behaviour','Seizures in the GIN cohort were all associated with rotation of the neck towards the ipsilateral shoulder, while those in the EPC cohort were electrographic, localized to the temporal lobe, with no overt behavioral effects.',
 'Results, first section, paragraph 1 (GIN) and second section, paragraph 1 (EPC)',
 'All seizures induced in the GIN cohort were associated with rotation of the neck towards the ipsilateral shoulder. ... Seizures were electrographic and localized to the temporal lobe with no overt behavioral effects, in contrast to the GIN subjects.',
 crit='Rests on observation of the animals during seizures. The paper gives no scoring method and no numbers. It can be judged only on behavioral notes or video of the seizures, reproduced when every GIN seizure has the neck rotation and no EPC seizure has an overt behavioral effect. The LFP alone does not test it.')
claim('fig3c-fig4c-electrode-placement','Histology confirmed that the electrodes were in the hippocampus in both cohorts; in the EPC animals the tracts ended between 14 and 8 mm rostral to the ear bar zone, with substantial mechanical damage to the tissue dorsal to the hippocampus.',
 'Results, first section, paragraph 1, and second section, paragraph 1; Figures 3C and 4C (the text cites the latter as Figure 4D)',
 'The histological analysis of the GIN cohort confirmed the placement of the electrode and injection cannula within the hippocampus area ... Histological analysis confirmed that for both EPC subjects, the electrodes tracts terminated in the hippocampus between 14 and 8 mm rostral to EBZ. However, in both subjects there was substantial mechanical damage to the column of tissue dorsal to the hippocampus',
 crit='Rests on photographs of wet-mounted coronal sections (Methods, Sacrifice and Postmortem examination). Judged by inspection of those sections, if available. Electrode coordinates or locations stored as metadata state the placement and do not test it.')
claim('suppfig1-ring-admes-artifact-fluctuation','The amplitude of the stimulation fluctuated slightly during 7 Hz Ring ADMES in the GIN cohort, and this was specific to that setting.',
 'Methods, Stimulation paradigms, paragraph 1; Supplementary Figure 1 and the note above it',
 'Minor fluctuation in the amplitude of the stimulation during the 7Hz Ring ADMES stimulation were noted',
 crit='Shown in Supplementary Figure 1 by the recorded stimulation artifact of one 7 Hz Ring ADMES period and one 125 Hz Dual Ring period in the GIN cohort. The envelope of the 5 s trains rises and falls slowly over the first and is nearly flat over the second. The paper gives no measure or test, and does not name the session. Open, with two readings of the amplitude of a train that the figure allows, (a) its positive peak and (b) its peak to peak range. For each GIN session with both settings, the variation of that amplitude across the trains of a stim period, relative to its mean, is compared between the settings. Reproduced when it is larger for 7 Hz Ring ADMES in most such sessions; that comparison stands in for the visual one and is recorded as a deviation.')

T1={'seizure frequency':{'7 Hz Ring ADMES':(.25,.22,.14),'20 Hz Dual Ring':(.19,.24,.25),'125 Hz Dual Ring':(.22,.22,.26)},
'time spent in seizure':{'7 Hz Ring ADMES':(8.08,8.06,6.65),'20 Hz Dual Ring':(7.59,8.22,8.77),'125 Hz Dual Ring':(9.08,8.54,9.08)},
'mean seizure duration':{'7 Hz Ring ADMES':(38.96,33.96,50.85),'20 Hz Dual Ring':(43.21,41.13,43.31),'125 Hz Dual Ring':(45.98,44.90,42.66)}}
T2={'seizure frequency':{'7 Hz Full ADMES':(.17,.20,.18),'7 Hz Ring ADMES':(.13,.17,.10),'31 Hz Wide Ring':(.16,.16,.15),'31 Hz Dual Ring':(.20,.19,.21)},
'time spent in seizure':{'7 Hz Full ADMES':(6.07,7.33,6.30),'7 Hz Ring ADMES':(6.33,6.70,5.52),'31 Hz Wide Ring':(6.89,7.69,8.74),'31 Hz Dual Ring':(8.17,7.07,11.54)},
'mean seizure duration':{'7 Hz Full ADMES':(36.86,36.06,28.58),'7 Hz Ring ADMES':(41.24,35.78,39.88),'31 Hz Wide Ring':(39.57,50.17,59.33),'31 Hz Dual Ring':(39.33,36.69,73.20)}}
def table(T): return [(f'{m}, {s}, {PH[i]}, mean',v,t10(v),U[m]) for m in T for s in T[m] for i,v in enumerate(T[m][s])]
def tcrit(unit,sup,n): return (f'Metrics as in the opening comment (Methods, Seizure metrics), with readings O3 and O4. The paper does not say what the mean and std are taken over. The readings are (a) all blocks of a setting pooled, as "combined data" and the per-{unit} std of {sup} suggest; (b) the {unit} means. Reproduced when, under one combination of readings, all {n} means are within tolerance. Partially reproduced when more than half are; not reproduced otherwise. That cut is a convention of this file, as the paper has none. The std and the values per {unit} are shown beside Table {"1" if sup=="Table S3" else "2"} and {sup}, and do not decide the outcome, given the errors in {sup} noted in the opening comment.').replace('"combined data"','the phrase combined data')
claim('table1-gin-seizure-metrics','In the GIN cohort, seizure frequency, time spent in seizure and mean seizure duration in the pre, stim and post periods take the mean values of Table 1 for the three settings.',
 'Table 1',inferred='The numbers are those of Table 1; no sentence states them together. Units are from Table S3 and Figure 3D.',exp=table(T1),crit=tcrit('hemisphere','Table S3',27))
claim('table2-epc-seizure-metrics','In the EPC cohort, seizure frequency, time spent in seizure and mean seizure duration in the pre, stim and post periods take the mean values of Table 2 for the four settings.',
 'Table 2',inferred='The numbers are those of Table 2; no sentence states them together. Units are from Table S5 and Figure 4D.',exp=table(T2),crit=tcrit('animal','Table S5',36))

G='GIN blocks of 7 Hz Ring ADMES, 3 hemispheres in 2 animals (number of blocks not printed)'
def exp2(m,s,T,a,b): return [(f'{m}, {s}, {PH[i]}, mean',T[m][s][i],t10(T[m][s][i]),U[m]) for i in (a,b)]
END=' Reproduced when the comparison has adjusted p < 0.05 in the stated direction and both means are within tolerance. Partially reproduced when the comparison holds and a mean is outside tolerance.'
claim('fig3d-gin-ring-time-stim-above-post','In the GIN cohort the time spent in seizure was higher during 7 Hz Ring ADMES than in the post-stimulation period (8.06 against 6.65 s/min).',
 'Results, first section, paragraph 2; Figure 3D; Tables 1 and S2',
 'we found that the total time spent in seizure per minute was significantly higher during 7 Hz Ring ADMES than during post-stimulation (mean ± std: stim 8.06 ± 5.03 vs. post 6.65 ± 4.55 s spent in seizure/min, p-value = 0.042',
 stats=[('stim against post',PAIR,.042,None,'Sidak',G),('overall phase effect',OMNI,.035,None,None,G)],exp=exp2('time spent in seizure','7 Hz Ring ADMES',T1,1,2),crit=GEE+'Time spent in seizure, stim against post, 7 Hz Ring ADMES, GIN.'+END)
claim('fig3d-gin-ring-frequency-stim-above-post','In the GIN cohort seizure frequency was higher during 7 Hz Ring ADMES than in the post-stimulation period (0.22 against 0.14 seizures/min).',
 'Results, first section, paragraph 2; Figure 3D; Tables 1 and S2',
 'the frequency of seizures was significantly higher during 7 Hz Ring ADMES compared to post stimulation (mean ± std: stim 0.22 ± 0.14 vs. post 0.14 ± 0.10 seizure/minute, p-value = 0.030',
 stats=[('stim against post',PAIR,.03,None,'Sidak',G),('overall phase effect',OMNI,.006,None,None,G)],exp=exp2('seizure frequency','7 Hz Ring ADMES',T1,1,2),crit=GEE+'Seizure frequency, stim against post, 7 Hz Ring ADMES, GIN.'+END)
claim('fig3d-gin-ring-frequency-post-below-pre','In the GIN cohort seizure frequency after 7 Hz Ring ADMES was also lower than before it (0.14 against 0.25 seizures/min).',
 'Results, first section, paragraph 2; Figure 3D; Table 1',
 'the seizure frequency during the post 7 Hz Ring ADMES period was also lower than the pre-stimulation period (p-values = 0.005)',
 stats=[('pre against post',PAIR,.005,None,'Sidak',G)],exp=exp2('seizure frequency','7 Hz Ring ADMES',T1,0,2),crit=GEE+'Seizure frequency, pre against post, 7 Hz Ring ADMES, GIN.'+END)
claim('fig3d-gin-no-pre-stim-difference','In the GIN cohort no seizure metric differed between the pre and stim periods for any of the three settings.',
 'Results, first section, paragraph 2; Figure 3D',
 'Combining the data from all three hemispheres, we found no significant difference between pre and stim periods for any of the simulation patterns tested',
 crit='A claim of absence, judged on the paper\'s test, the phase test of the opening comment (Methods, Statistics), pre against stim with Sidak adjustment at p < 0.05, for three metrics by three settings. Open details O1 to O4 are run in every reading; the outcome rests on the test as the paper words it, with the animal as cluster and the SPSS defaults, and the others are shown. Reproduced when none of the nine comparisons is significant; not reproduced when any is. The nine differences are reported with their size.')
S='GIN blocks of the setting'
claim('tables2-gin-other-phase-effects-absent','In the GIN cohort the overall effect of phase was not significant for any metric with 20 Hz or 125 Hz Dual Ring stimulation, nor for mean seizure duration with 7 Hz Ring ADMES.',
 'Table S2, GIN rows',inferred='Read from the p-values of Table S2; no sentence of the paper states these seven results.',
 stats=[(a,OMNI,p,None,None,None) for a,p in [('7 Hz Ring ADMES, mean duration',.101),('20 Hz Dual Ring, frequency',.088),('20 Hz Dual Ring, mean duration',.462),('20 Hz Dual Ring, time in seizure',.553),('125 Hz Dual Ring, frequency',.302),('125 Hz Dual Ring, mean duration',.701),('125 Hz Dual Ring, time in seizure',.652)]],
 crit='A claim of absence, judged on the overall phase effect of the GEE (Table S2) at p < 0.05, for the seven combinations. Open details O1 to O4 as for fig3d-gin-no-pre-stim-difference. Where the overall test is singular with the animal as cluster, the paper\'s test cannot be formed that way, and the block as cluster (O1c) is used and recorded as an assumption. Reproduced when none of the seven is significant; not reproduced when any is.')
def anova(c,rows,h):
    return [(f'{c}, {per}, {m}','between-groups ANOVA across settings',p,None,None,None) for per,ps in rows for m,p in zip(h,ps)]
H=['frequency','mean duration','time in seizure']
AC=lambda c,k,t:(f'A claim of absence, judged on the paper\'s test, the setting test of the opening comment (Methods, Statistics; Table S4), at p < 0.05, with {k} settings, for three metrics in each of the pre, stim and post periods. The Methods name the stim and post/sham periods and Table S4 also prints pre; all nine tests are used. The unit of the ANOVA is not stated; the block is used, as the settings are compared between groups, and an ANOVA on {t} means is shown as a variant. O3 and O4 are run in each reading. Reproduced when none of the nine is significant; not reproduced when any is. The setting means and Kruskal-Wallis results are reported beside it.')
claim('tables4-gin-settings-do-not-differ','In the GIN cohort no seizure metric differed between the three stimulation settings, in the pre, stim or post period.',
 'Results, first section, paragraph 3; Table S4, GIN rows (the text cites Table S3)','We did not find any significant difference when comparing seizure metrics between stimulation settings.',
 stats=anova('GIN',[('pre',(.65,.526,.712)),('stim',(.963,.787,.976)),('post',(.059,.512,.286))],H),crit=AC('GIN',3,'hemisphere'))

claim('fig4d-epc-full-frequency-stim-above-pre','In the EPC cohort seizure frequency was higher during 7 Hz Full ADMES than in the pre-stimulation period (0.20 against 0.17 seizures/min).',
 'Results, second section, paragraph 2; Figure 4D; Tables 2 and S2',
 'we found an increase in the seizure frequency in the 7 Hz Full ADMES stimulation period compared to the pre-stimulation period (number of seizures/min change from 0.17 ± 0.07 in the pre to 0.20 ± 0.06 in the stim, p-value = 0.036',
 stats=[('pre against stim',PAIR,.036,None,'Sidak','EPC blocks of 7 Hz Full ADMES, 2 animals (number of blocks not printed)'),('overall phase effect',OMNI,.042,None,None,None)],exp=exp2('seizure frequency','7 Hz Full ADMES',T2,0,1),
 crit=GEE+'Seizure frequency, pre against stim, 7 Hz Full ADMES, EPC.'+END+' The abstract names post-stimulation as the comparison for this setting; stim against post is shown as a variant and does not decide the outcome.')
claim('fig4d-epc-ring-frequency-stim-above-post','In the EPC cohort seizure frequency fell from 0.17 seizures/min during 7 Hz Ring ADMES to 0.10 in the post-stimulation period.',
 'Results, second section, paragraph 2; Figure 4D; Tables 2 and S2',
 'we found a decrease of the seizure frequency after the 7 Hz Ring ADMES (from 0.17 ± 0.11 seizure/min during stimulation to 0.10 ± 0.07 during post-stimulation periods, p = 0.049)',
 stats=[('stim against post',PAIR,.049,None,'Sidak','EPC blocks of 7 Hz Ring ADMES, 2 animals (number of blocks not printed)'),('overall phase effect',OMNI,.049,None,None,None)],exp=exp2('seizure frequency','7 Hz Ring ADMES',T2,1,2),
 crit=GEE+'Seizure frequency, stim against post, 7 Hz Ring ADMES, EPC.'+END+' The text and Table S2 print the same p (0.049) for the pairwise and the overall test; both are reported.')
claim('tables2-epc-other-phase-effects-absent','In the EPC cohort the overall effect of phase was not significant for time spent in seizure or mean seizure duration with any setting, nor for seizure frequency with 31 Hz Wide Ring or 31 Hz Dual Ring stimulation.',
 'Table S2, EPC rows',inferred='Read from the p-values of Table S2; no sentence of the paper states these ten results.',
 stats=[(a,OMNI,p,None,None,None) for a,p in [('7 Hz Full ADMES, mean duration',.197),('7 Hz Full ADMES, time in seizure',.279),('7 Hz Ring ADMES, mean duration',.647),('7 Hz Ring ADMES, time in seizure',.714),('31 Hz Wide Ring, frequency',.91),('31 Hz Wide Ring, mean duration',.173),('31 Hz Wide Ring, time in seizure',.403),('31 Hz Dual Ring, frequency',.303),('31 Hz Dual Ring, mean duration',.195),('31 Hz Dual Ring, time in seizure',.061)]],
 crit='As for tables2-gin-other-phase-effects-absent, for the ten combinations of the EPC cohort. Judged on the overall phase effect of the GEE (Table S2) at p < 0.05, with open details O1 to O4 and the same rule where the overall test is singular. Reproduced when none of the ten is significant; not reproduced when any is.')
claim('tables4-epc-settings-do-not-differ','In the EPC cohort no seizure metric differed between the four stimulation settings, in the pre, stim or post period.',
 'Results, second section, last paragraph; Table S4, EPC rows','Similarly to the GIN cohort, we did not find any significant difference when comparing seizure metrics between stimulation settings',
 stats=anova('EPC',[('pre',(.587,.99,.864)),('stim',(.487,.283,.963)),('post',(.133,.23,.18))],H),crit=AC('EPC',4,'animal'))
claim('post-stimulation-decrease-both-cohorts','Seizure frequency decreased in the post-stimulation period after 7 Hz Ring ADMES in both cohorts.',
 'Discussion, paragraph 1','a decrease of seizure frequency in the post-stimulation period after 7 Hz Ring stimulation in both cohorts',
 crit='Judged on the stim against post comparison of seizure frequency for 7 Hz Ring ADMES in each cohort, the one the Results report for both. Reproduced when it has Sidak-adjusted p < 0.05 with post lower in both cohorts; partially reproduced when that holds in one; not reproduced otherwise.',
 dep=['fig3d-gin-ring-frequency-stim-above-post','fig4d-epc-ring-frequency-stim-above-post'])
claim('no-therapeutic-effect','None of the hippocampal stimulation settings tested, in either cohort, had a therapeutic effect on the seizure metrics.',
 'Discussion, paragraph 1; also Results, first section, paragraph 3, and Conclusion','In this NHP PCN model, we did not observe a therapeutic effect on seizure metric with any of the stimulation tested.',
 crit='A claim of absence. The paper does not define therapeutic effect. Its use of the term, with the post-stimulation decrease reported apart from it, is read as a significant decrease of a seizure metric during stimulation compared with pre. Judged on the pre against stim comparison of the phase test of the opening comment (Methods, Statistics), Sidak-adjusted p < 0.05, for three metrics by the three GIN and four EPC settings, with open details handled as in fig3d-gin-no-pre-stim-difference. Reproduced when no comparison shows a significant decrease during stimulation; not reproduced when any does. A significant increase, as reported for 7 Hz Full ADMES, does not count against it.',
 dep=['fig3d-gin-no-pre-stim-difference','fig4d-epc-full-frequency-stim-above-pre'])
open(sys.argv[1],'w').write(''.join(out))
E
python3 $TMPDIR/w/gen.py claims/connolly-2024.yaml
P=paper/10.1016-j.heliyon.2024.e34257.txt
python tools/claims_check.py claims/connolly-2024.yaml $P
echo ==== with supplement; python tools/claims_check.py claims/connolly-2024.yaml $P $TMPDIR/w/supp.txt
grep -n '—\|rather' claims/connolly-2024.yaml; awk 'length>100' claims/connolly-2024.yaml; sed -n '95,330p' claims/connolly-2024.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/connolly-2024.yaml'))['claims']
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','inferred','statistics','criterion','expected')])
E
git status --short | grep -v '??'; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

The quotes contain "mean ± std: ", which a plain scalar can't hold. I'll cut it with "...".

**Agent calls Bash**

```bash
sed -i 's/(mean ± std: stim/... stim/' $TMPDIR/w/gen.py
python3 $TMPDIR/w/gen.py claims/connolly-2024.yaml
P=paper/10.1016-j.heliyon.2024.e34257.txt
python tools/claims_check.py claims/connolly-2024.yaml $P
echo ==== with supplement; python tools/claims_check.py claims/connolly-2024.yaml $P $TMPDIR/w/supp.txt
echo ==== style; grep -n -i '—\|rather\|–' claims/connolly-2024.yaml; awk 'length>101' claims/connolly-2024.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/connolly-2024.yaml'))['claims']
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','inferred','statistics','criterion','expected')])
for x in c: print(x['id'],'\n  Q',x.get('quote'),'\n  C',x.get('criterion'))
E
git status --short | grep -v '??'; git status --short claims; sed -n '95,175p' claims/connolly-2024.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/<<TABLE/[table]/; s/TABLE>>/[end table]/' $TMPDIR/w/supp.txt
python tools/claims_check.py claims/connolly-2024.yaml paper/10.1016-j.heliyon.2024.e34257.txt $TMPDIR/w/supp.txt; echo "exit $?"
python - <<'E'
# compare every recorded table value with its own table row
import yaml,re,os
s=open(os.environ['TMPDIR']+'/w/supp.txt').read()
c={x['id']:x for x in yaml.safe_load(open('claims/connolly-2024.yaml'))['claims']}
for id,cap in(('table1-gin-seizure-metrics','\nTable 1:'),('table2-epc-seizure-metrics','\nTable 2:')):
    t=s.split(cap)[1].split('[end table]')[0]
    v=[float(x) for x in re.findall(r'([\d.]+) ±',t)]
    print(id,len(v),v==[e['value'] for e in c[id]['expected']])
E
sed -n '1,25p' claims/connolly-2024.yaml; git status --short claims paper
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/connolly-2024.yaml` with 20 claims, and it is ready for the second reader.

**Text read**
- I read the version of record in full (Europe PMC, PMC11296028).
- I also read the supplement, `mmc1.docx` (Supplementary Figure 1, Tables S1 to S5). It is the authors' manuscript with tracked changes, so I kept insertions and ignored deletions, including two superseded versions of Figures 3 and 4.
- There was no PDF, and the paper links no code; it only names SPSS v.27.
- Of the dataset, I read only the archive title and description.

**Counts**

| Claims | Quotes | Inferred | With statistics | With expected values | With a criterion |
|---|---|---|---|---|---|
| 20 | 16 | 4 | 9 (44 p-values) | 10 | 19 |

- **Quotes:** all 16 are found word for word in the paper text.
- **Checker:** run on the paper text alone, it exits with 34 "VALUE NOT FOUND" lines. All are p-values printed only in Tables S2 and S4. With the supplement's extracted text added, it reports 0 problems.

**Details the paper leaves open, with the readings named**
- **What the GEE (the paper's repeated-measures model) clusters on:** animal, hemisphere (GIN only) or block. With only two animals, the overall phase test is singular when clustered by animal.
- **GEE working correlation:** independent (the SPSS 27 default) or exchangeable. The distribution, link and covariance are also unstated and take the SPSS defaults.
- **Seizures crossing a period boundary:** three ways of counting them.
- **Mean duration when a period has no seizures:** zero or missing.
- **What the table means are taken over:** pooled blocks, or animal/hemisphere means.
- **Artifact fluctuation (Supplementary Figure 1):** no measure is given, so two amplitude readings are named. The comparison itself is my stand-in and is marked as a deviation.
- **Other choices of mine:** the ANOVA unit is taken as the block. "Therapeutic effect" is read as a significant decrease during stimulation compared with before. "Partially reproduced" for Tables 1 and 2 means more than half of the means match.

**Missing from the paper**
- There is no seizure detection rule, only manual marking. Without the authors' marks, the seizure claims have no method defined by the paper.
- The number of blocks per setting is not printed.
- The behavior and histology claims need notes, video or sections; the recordings cannot test them.

**Conflicts inside the paper, recorded in the file**
- For 7 Hz Full ADMES, the abstract says seizure frequency rose compared with post-stimulation; the Results say compared with pre-stimulation (p = 0.036). I followed the Results.
- The text cites Table S3 for the comparison between settings, which is in Table S4.
- Table S5 appears to have two blocks swapped and a 2.20 that does not fit the pooled 0.18.
- Some Table S3 values cannot be squared with Table 1, and some Figure 4D boxes cannot be squared with Table 2.

## End of run

24 turns, 4 minutes, $1.70 at API prices, result: success.
