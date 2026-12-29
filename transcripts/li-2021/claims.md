# li-2021 · claims · run 50703291519

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/;
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 200
}
```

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
[... 180 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l paper/*.txt; head -30 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.67638.txt",
 "offset": 30,
 "limit": 200
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/li-2021.yaml; grep -rl "8931zcrq7" --include=*.yaml --include=*.json . 2>/dev/null | grep -v "^./claims" | head
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.7554/elife.67638
title: Dorsal raphe nucleus to anterior cingulate cortex 5-HTergic neural circuit modulates consolation
  and sociability
datasets:
- archive: dryad
  id: 8931zcrq7
  relation: primary
./targets/dryad.json
./papers/manifest.yaml
./papers/match/dryad-8931zcrq7.yaml
./papers/datasets/li-2021.yaml
./papers/triage.yaml
```

**Agent calls Bash**

```bash
cat papers/match/dryad-8931zcrq7.yaml; python -c "
import json;d=json.load(open('targets/dryad.json'))
items=d if isinstance(d,list) else d.get('targets',d)
for t in (items if isinstance(items,list) else items.values()):
  if '8931zcrq7' in json.dumps(t): print(json.dumps(t,indent=1)[:3000])"
```

```
# Whether each paper Dryad:8931zcrq7 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dryad
  id: 8931zcrq7
date: '2026-12-20'
papers:
- doi: 10.7554/elife.67638
  relation: primary_article
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names Dryad:8931zcrq7 and no other dataset.
{
 "id": "8931zcrq7",
 "name": "Dorsal raphe nucleus to anterior cingulate cortex 5-HTergic neural circuit modulates consolation and sociability",
[... 96 more lines not kept]
```

**Agent**

The paper text is present (Europe PMC JATS, version of record), and the dataset is the per-figure source-data spreadsheets. Reading the full text now.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.67638.txt",
 "offset": 30,
 "limit": 40
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The text repeats each legend three times; I'll print unique paragraphs only.

**Agent calls Bash**

```bash
cd paper && python - <<'E'
seen=set()
for i,l in enumerate(open('10.7554-elife.67638.txt'),1):
    s=l.strip()
    if not s: continue
    key=s.lstrip('# ')
    if any(key in x for x in seen): continue
    seen.add(key)
    if 70<=i<=330: print(i, s)
E
```

```
<persisted-output>
Output too large (59.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8814c37-423b-407c-85be-fb6a25e000ec/tool-results/boci6gy39.txt

Preview (first 2KB):
77 Figure 1—figure supplement 5. Effect of optogenetic inhibition of DR 5-HT neurons in the DR-ACC neural circuit does not elicit long-lasting effects (< 24 hr) on allogrooming and chasing behavior in the consolation test. ( A ) Time spent in allogrooming (male: t (7) = −11.707, p < 0.001, BF +0 = 142.924; female: t (7) = −7.427, p < 0.001, BF +0 = 400.207). ( B ) Allogrooming frequency (male: t (7) = −8.104, p < 0.001, BF +0 = 634.047; female: t (7) = −9.501, p < 0.001, BF +0 = 318.031). ( C ) Time spent in chasing (male: t (7) = −6.063, p < 0.001, BF +0 = 435.381; female: t (14) = −7.548, p < 0.001, BF +0 = 4796.167). ( D ) Chasing frequency (male: t (7) = −7.105, p < 0.001, BF +0 = 4796.167; female: t (14) = −8.072, p < 0.001, BF +0 = 620.600). The data for ‘light on’ are derived from ‘ Figure 1H’ . N = 8 in each group. Paired sample t -test and Bayesian paired samples t -test, one-tailed. Data are presented as mean ± SE, **p < 0.01. For raw data, please refer to Figure 1—figure supplement 5—source data 1 . ACC: anterior cingulate cortex; DR: dorsal raphe nucleus; CTR: control; 5-HT: serotonin. Figure 1—figure supplement 5—source data 1. Source data indicating the optogenetic inhibition of DR 5-HT neurons in the DR-ACC neural circuit does not elicit long-lasting effects.
...
</persisted-output>
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8814c37-423b-407c-85be-fb6a25e000ec/tool-results/boci6gy39.txt"
}
```

```
1	77 Figure 1—figure supplement 5. Effect of optogenetic inhibition of DR 5-HT neurons in the DR-ACC neural circuit does not elicit long-lasting effects (< 24 hr) on allogrooming and chasing behavior in the consolation test. ( A ) Time spent in allogrooming (male: t (7) = −11.707, p < 0.001, BF +0 = 142.924; female: t (7) = −7.427, p < 0.001, BF +0 = 400.207). ( B ) Allogrooming frequency (male: t (7) = −8.104, p < 0.001, BF +0 = 634.047; female: t (7) = −9.501, p < 0.001, BF +0 = 318.031). ( C ) Time spent in chasing (male: t (7) = −6.063, p < 0.001, BF +0 = 435.381; female: t (14) = −7.548, p < 0.001, BF +0 = 4796.167). ( D ) Chasing frequency (male: t (7) = −7.105, p < 0.001, BF +0 = 4796.167; female: t (14) = −8.072, p < 0.001, BF +0 = 620.600). The data for ‘light on’ are derived from ‘ Figure 1H’ . N = 8 in each group. Paired sample t -test and Bayesian paired samples t -test, one-tailed. Data are presented as mean ± SE, **p < 0.01. For raw data, please refer to Figure 1—figure supplement 5—source data 1 . ACC: anterior cingulate cortex; DR: dorsal raphe nucleus; CTR: control; 5-HT: serotonin. Figure 1—figure supplement 5—source data 1. Source data indicating the optogenetic inhibition of DR 5-HT neurons in the DR-ACC neural circuit does not elicit long-lasting effects.
2	91 To test whether modulation of DR 5-HT neuron activity alters consolation and sociability, 5 weeks after the virus injection, optic fibers were implanted above the DR ( Figure 1A–B ). The virus expression sites and the optic fiber placement schematics are shown in Figure 1—figure supplement 3A . According to Burkett’s and our previous results ( Burkett et al., 2016 ; Li et al., 2019 ), the time spent grooming their stressed partners (allogrooming) is an important indicator of consolation-like behaviors. We then exposed the subjects to their electric-shocked partners and recorded the time spent allogrooming, chasing (closely following), and selfgrooming (consolation test; for details, please
[... 29 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8814c37-423b-407c-85be-fb6a25e000ec/tool-results/boci6gy39.txt",
 "offset": 32
}
```

```
32	275 The above results provide further evidence that 5-HT released within the ACC may play an important role in consolation-like behaviors and sociability in mandarin voles.
33	277 ## 5-HT1A receptors are involved in the reduced consolation and sociability induced by chemogenetic inhibition of DR 5-HT neurons
34	279 The most abundant 5-HT receptors expressed in the medial prefrontal cortex (mPFC) are 5-HT1AR and 5-HT2AR ( Carhart-Harris and Nutt, 2017 ). In our previous study, we indicated that ACC administration of a 5HT1AR agonist (8-OH-DPAT) rescued the impaired consolation and sociability induced by chronic social defeat ( Li et al., 2020 ). In the same vein, we used this drug to investigate whether it could relieve the impaired consolation and sociability induced by the inhibition of DR-ACC 5-HTergic circuit, which aimed to clarify the involvement of 5-HT1AR during this process. Considering 5-HT1AR and 5-HT2AR usually exert opposite effects within the mPFC ( Celada et al., 2013 ; Puig and Gulledge, 2011 ), and 5-HT2A antagonists had been reported to exert anxiolytic effects in preclinical studies ( Carson and Kitagawa, 2004 ), we used MDL 100907 (a 5-HT2A antagonist) here to investigate the possible involvement of 5-HT2AR during this process. To do this, 8-OH-DPAT (200 nl/side; 1.5 mg/ml) or MDL 100907 (200 nl/side; 1 mg/ml) was directly infused into the ACC along with chemogenetic inhibition of DR 5-HT neurons before conducting behavioral assays ( Figure 6A and B ). Not surprisingly, CNO elicited deficits in allogrooming and sociability ( Figure 6C,D,F,G , left two bars). Pretreatment with 8-OH-DPAT significantly reduced the impact of CNO ( Figure 6C,D , right two bars; see also the comparison results of ‘Vehicle + Saline - Vehicle + CNO’ vs ‘8-OH-DPAT + Saline - 8-OH-DPAT + CNO’; Figure 6—figure supplement 1A,B ), whereas MDL 100907 had no such effect ( Figure 6F Figure 6G ; right two bars; Figure 6—figure supplement 1C,D ). Neither the drugs nor viruses ha
[... 9 more lines not kept]
```

**Agent**

Now the Methods.

**Agent calls Bash**

```bash
python - <<'E'
seen=set()
for i,l in enumerate(open('10.7554-elife.67638.txt'),1):
    s=l.strip()
    if not s: continue
    key=s.lstrip('# ')
    if any(key in x for x in seen): continue
    seen.add(key)
    if i>330: print(i, s[:3000])
E
```

```
331 Our results show that neither activation nor inhibition of the DR-ACC 5-HTergic neural circuit exerts any significant effect on some control behaviors ( Figure 1—figure supplement 4 ; Figure 2—figure supplement 1 ; Figure 3—figure supplement 2 ), that is, selfgrooming in the consolation test or behavioral performance in the open-field test, which is consistent with previous results (for selfgrooming, please refer to Correia et al., 2017 ; for the open-field test, please refer to Walsh et al., 2018 ). However, inconsistent results have also been reported. For example, Ohmura et al., 2014 found that optogenetic activation of 5-HT neurons in the median raphe nucleus enhanced anxiety-like behaviors in mice. In the study by Correia et al., 2017 , activation of 5-HTergic neurons in the DR affected behavior in the open-field test, but not anxiety. Different stimulation protocols or manipulations of different groups of 5-HT neurons may account for these discrepancies.
333 Our results obtained using in vivo fiber photometry indicated an increase in DR 5-HT neuron activity during allogrooming, sniffing, and social approaching ( Figure 4 ). This result is consistent with previous studies showing increases in the activity of 5-HTergic neurons in the DR during nonaggressive social interactions ( Li et al., 2016 ; Walsh et al., 2018 ). Furthermore, using the highly sensitive 5-HT fluorescent sensors developed by Wan et al., 2021 , we provided the first evidence that allogrooming, sniffing, and social approaching elicit robust 5-HT release in the ACC ( Figure 5 ). Selfgrooming and running did not induce robust 5-HT release within the ACC, which may indicate the behavioral relevance of the 5-HT sensors. We also found that the fluorescence changes in GCamP6 and 5-HT sensors usually dropped before the end of these social behaviors ( Figure 4—figure supplement 2 , Figure 5—figure supplement 1 ). These results indicate that 5-HT may be involved in some motivational aspects of these
[... 132 more lines not kept]
```

**Agent**

Full text with Methods and all figure supplement legends is present. Next, the linked photometry code.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/ganenlife1980/MultiFiberPhotometry__MetLab mfp 2>&1 | tail -3; cd mfp && git log -1 --format='%H %cd' && find . -type f -not -path './.git/*' | head -50
```

```
e89f3a67bb9d40d5e82017f895b2bed74f17a42c Fri May 21 13:56:45 2021 +0800
./README.md
./MultiFiberPhotometry.zip
./LICENSE
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/mfp && cat README.md && unzip -l MultiFiberPhotometry.zip | head -40
```

```
# MultiFiberPhotometry__MetLab. This is a custom-written MATLAB software (2017b) package developed by ThinkerTech® (Nanjing, China) used for analyzing Multi_Fiber_Photometry data.
Archive:  MultiFiberPhotometry.zip
  Length      Date    Time    Name
---------  ---------- -----   ----
        0  2021-05-21 09:41   Libraries/
      266  2021-05-21 09:38   Libraries/drawErrorLine.p
       96  2021-05-21 09:38   Libraries/example.p
      408  2021-05-21 09:38   Libraries/heatmapPlot.p
      204  2021-05-21 09:38   Libraries/linearSmooth1.p
      500  2021-05-21 09:38   Libraries/psth_wave2.p
      469  2021-05-21 09:38   Libraries/psth_wave2_multi.p
      455  2021-05-21 09:39   Libraries/TDMS_genvarname2.p
      377  2021-05-21 09:39   Libraries/TDMS_getDataSize.p
      377  2021-05-21 09:39   Libraries/TDMS_getDataTypeName.p
      329  2021-05-21 09:39   Libraries/TDMS_getGroupChanNames.p
      579  2021-05-21 09:39   Libraries/TDMS_getPropValue.p
      339  2021-05-21 09:39   Libraries/TDMS_getTypeSeekSizes.p
     2521  2021-05-21 09:40   Libraries/TDMS_handleGetDataOption.p
      345  2021-05-21 09:40   Libraries/TDMS_initData.p
     3344  2021-05-21 09:40   Libraries/TDMS_preprocessFile.p
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "archive: dryad" claims/*.yaml | head; grep -l "quantity: t statistic\|quantity: .*F statistic\|quantity: t(" claims/*.yaml | head
```

```
claims/dias-2025.yaml
claims/didion-gency-2024.yaml
claims/wang-2024.yaml
claims/boran-2022.yaml
claims/ibl-2025.yaml
claims/johnson-2019.yaml
claims/kyzar-2024.yaml
```

**Agent calls Bash**

```bash
head -60 claims/didion-gency-2024.yaml; grep -n -B3 -A6 "quantity: t" claims/kyzar-2024.yaml | head -40
```

```
# Claims for Didion-Gency, Vitasse, Buchmann, Gessler, Gisler, Schaub & Grossiord (2024), Plant
# Physiology 194, doi:10.1093/plphys/kiad565, on Dryad dataset 4j0zpc8hz (doi:10.5061/dryad.4j0zpc8hz).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-10-27,
# protocol pilot-10 as stated in docs/protocol.md (Reader).
#
# Text read: the version of record from Europe PMC (PMC10828195, full-text XML) as supplied under
# paper/, with Results, Discussion, Materials and methods, the legends of Figures 1 to 7, and the
# supplement (kiad565_supplementary_data.pdf as extracted text) with the legends of Supplemental
# Figures S1 to S7, Supplemental Tables S1 to S6 and Supplemental Methods S1 to S4. No PDF was
# supplied, so the figures were not seen. The R2 and P values printed inside Figures 1, 2 and S1
# are therefore not recorded. Equations 3 and 4 of Supplemental Methods S4 (complementarity and
# selection effects) are garbled in the extracted text (an averaging bar is lost). The paper links
# no analysis code (analyses in R 4.2.0, nlme lme and multcomp), so none was read.
#
# Data the paper used. Open-top chambers (OTCs) at WSL Birmensdorf, 16 chambers, each with eight
# soil compartments. Seedlings of European beech (Fagus sylvatica) and downy oak (Quercus
# pubescens), 3 yr old, planted October 2018 as single trees, monocultures (four trees of one
# species) and mixtures (two of each); only monocultures and mixtures are analysed, one tree per
# species measured per compartment. Four climatic treatments from June 2019, each in four
# chambers, control (C), warming of about +5 C (W), soil moisture reduction of about 50% (MR) and
[... 40 more lines not kept]
```

**Agent**

The linked code is compiled MATLAB, so it settles nothing. Before writing, I'll check the schema the checker enforces.

**Agent calls Bash**

```bash
sed -n 1,400p tools/claims_check.py | grep -n "def \|KEYS\|keys\|fields\|allowed\|kind\|'data'\|choices\|in (" | head -60
```

```
34:def norm(s: str) -> str:
41:def flattenings(raw: str) -> list[str]:
48:def quote_found(quote: str, texts: list[str]) -> bool:
49:    fragments = [f for f in (norm(x).strip(" .,;") for x in quote.split("...")) if f]
63:def printed_forms(v: float) -> set[str]:
78:def check(claims_path: Path, paper_paths: list[Path]) -> int:
105:def main() -> int:
```

**Agent calls Bash**

```bash
sed -n 1,130p tools/claims_check.py; ls tools/api_schemas | head; grep -rln "claims" tools/api_schemas | head
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d,indent=1)[:6000])"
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
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d['\$defs'],indent=1)); print([k for k in d['properties']])"
```

```
{
 "expected": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "quantity",
   "value"
  ],
  "properties": {
   "quantity": {
    "type": "string"
   },
   "value": {
    "type": "number"
   },
   "tolerance": {
    "type": "number",
    "minimum": 0
   },
   "unit": {
[... 83 more lines not kept]
```

**Agent**

Schema understood. A quick check of which tails the reported t and p pairs imply, since several legends don't say:

**Agent calls Bash**

```bash
python -c "
from scipy import stats
for t,df,p in [(0.340,14,0.739),(-0.279,14,0.785),(-2.458,14,0.028),(1.542,14,0.145),(-3.689,5,0.011),(-3.689,5,0.014),(-5.967,5,0.002),(3.170,5,0.012),(1.611,5,0.084),(1.724,5,0.073),(2.151,5,0.042),(-3.030,5,0.029),(2.375,8,0.045),(1.935,10,0.082),(4.491,4,0.0109),(-1.092,14,0.293),(-0.630,14,0.539),(-1.813,4,0.144),(5.984,5,0.001),(3.558,5,0.008),(4.489,5,0.003)]:
  print(t,df,p,'two',round(2*stats.t.sf(abs(t),df),4),'one',round(stats.t.sf(abs(t),df),4))
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from scipy import stats
ModuleNotFoundError: No module named 'scipy'
```

**Agent calls Bash**

```bash
python - <<'E'
import math
def betainc(a,b,x):
    # numeric integration of regularized incomplete beta via simple series (Lentz)
    import math
    def cf(a,b,x):
        MAXIT=500;EPS=1e-14;FPMIN=1e-300
        qab=a+b;qap=a+1;qam=a-1;c=1;d=1-qab*x/qap
        d=1/(d if abs(d)>FPMIN else FPMIN);h=d
        for m in range(1,MAXIT):
            m2=2*m;aa=m*(b-m)*x/((qam+m2)*(a+m2))
            d=1+aa*d;d=1/(d if abs(d)>FPMIN else FPMIN);c=1+aa/c;c=c if abs(c)>FPMIN else FPMIN;h*=d*c
            aa=-(a+m)*(qab+m)*x/((a+m2)*(qap+m2))
            d=1+aa*d;d=1/(d if abs(d)>FPMIN else FPMIN);c=1+aa/c;c=c if abs(c)>FPMIN else FPMIN;de=d*c;h*=de
            if abs(de-1)<EPS:break
        return h
    bt=math.exp(math.lgamma(a+b)-math.lgamma(a)-math.lgamma(b)+a*math.log(x)+b*math.log(1-x))
    return bt*cf(a,b,x)/a if x<(a+1)/(a+b+2) else 1-bt*cf(b,a,1-x)/b
def p2(t,df): return betainc(df/2,0.5,df/(df+t*t))
for t,df,p in [(0.340,14,0.739),(-0.279,14,0.785),(-2.458,14,0.028),(1.542,14,0.145),(-3.689,5,0.011),(-3.689,5,0.014),(-5.967,5,0.002),(3.170,5,0.012),(1.611,5,0.084),(1.724,5,0.073),(2.151,5,0.042),(-3.030,5,0.029),(2.375,8,0.045),(1.935,10,0.082),(4.491,4,0.0109),(-1.092,14,0.293),(-1.813,4,0.144),(5.984,5,0.001),(3.558,5,0.008),(4.489,5,0.003),(-1.118,14,0.282),(0.470,14,0.645),(-1.032,5,0.350)]:
  q=p2(t,df);print(t,df,'reported',p,'two',round(q,4),'one',round(q/2,4))
E
```

```
0.34 14 reported 0.739 two 0.7389 one 0.3695
-0.279 14 reported 0.785 two 0.7843 one 0.3922
-2.458 14 reported 0.028 two 0.0276 one 0.0138
1.542 14 reported 0.145 two 0.1454 one 0.0727
-3.689 5 reported 0.011 two 0.0142 one 0.0071
-3.689 5 reported 0.014 two 0.0142 one 0.0071
-5.967 5 reported 0.002 two 0.0019 one 0.0009
3.17 5 reported 0.012 two 0.0248 one 0.0124
1.611 5 reported 0.084 two 0.1681 one 0.084
1.724 5 reported 0.073 two 0.1453 one 0.0727
2.151 5 reported 0.042 two 0.0841 one 0.0421
-3.03 5 reported 0.029 two 0.0291 one 0.0145
2.375 8 reported 0.045 two 0.0449 one 0.0224
1.935 10 reported 0.082 two 0.0818 one 0.0409
4.491 4 reported 0.0109 two 0.0109 one 0.0054
-1.092 14 reported 0.293 two 0.2933 one 0.1466
-1.813 4 reported 0.144 two 0.144 one 0.072
5.984 5 reported 0.001 two 0.0019 one 0.0009
3.558 5 reported 0.008 two 0.0162 one 0.0081
4.489 5 reported 0.003 two 0.0065 one 0.0032
[... 3 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/li-2021.yaml",
 "content": "# Claims for Li, Zhang, He, Ma, Zhang, Xun, Yuan, Hou, Li, Lv, Jia, Tai (2021), eLife 10:e67638,\n# doi:10.7554/elife.67638, \"Dorsal raphe nucleus to anterior cingulate cortex 5-HTergic neural\n# circuit modulates consolation and sociability\", on Dryad dataset 8931zcrq7\n# (doi:10.5061/dryad.8931zcrq7).\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-21,\n# protocol pilot-20 as stated in docs/protocol.md (Reader).\n#\n# Text read. The version of record from Europe PMC (PMC8213405, open access JATS, flattened to\n# text) as supplied under paper/: Introduction, Results, Discussion, Materials and methods, Key\n# Resources Table, and the legends of Figures 1 to 6 and of every figure supplement (Figure 1\n# supplements 1 to 5, Figure 2 supplements 1 and 2, Figure 3 supplements 1 and 2, Figure 4\n# supplements 1 and 2, Figure 5 supplements 1 and 2, Figure 6 supplements 1 and 2). eLife has no\n# separate supplementary text; the figure supplements are the supplement. No PDF was supplied, so\n# the figures were not seen; the panels' means are not printed in the text, and every claim rests\n# on the test statistics in the legends. The statistics come from JASP 14.0 (Methods, Data\n# analysis).\n#\n# Code read. The paper links one repository, the photometry software\n# https://github.com/ganenlife1980/MultiFiberPhotometry__MetLab at commit\n# e89f3a67bb9d40d5e82017f895b2bed74f17a42c (the commit the paper archives). It holds a README and\n# MultiFiberPhotometry.zip, a ThinkerTech MATLAB GUI distributed as encrypted .p files and a .fig\n# file. Its source cannot be read, so it settles no method detail. No other code is linked.\n#\n# Data the paper used. Adult mandarin voles (Microtus mandarinus), males and females, 70 to 90 days\n# old, analysed separately by sex. Each subject was pair-housed with an opposite-sex partner for\n# 5 days before the consolation test. Experiments and groups, per sex:\n#  - Figure 1 and its supplements 4 and 5. DIO-ChR2, DIO-eNpHR3.0 or DIO-mCherry in the DR with\n#    retro TPH2-Cre in the ACC, fibre over the DR; 473 nm activation or 593 nm inhibition. n = 8\n#    per group (exclusions for immobility as the legends give).\n#  - Figure 2 and its supplements 1 and 2. The same viruses with the fibre over the ACC (5-HT\n#    terminals). n = 8 per group.\n#  - Figure 3 and its supplement 2. DIO-hM3Dq (Gq), DIO-hM4Di (Gi) or DIO-mCherry in the DR with\n#    retro TPH2-Cre in the ACC; saline or CNO 1 mg/kg i.p. Male Dio 8, Gq 7, Gi 7; female Dio 7,\n#    Gq 8, Gi 8. Figure 3F, slice recordings of 5 Gi neurons, rheobase and spike counts over\n#    current steps of 25 pA from 0 to 250 pA, before and after 10 uM CNO.\n#  - Figure 4 and its supplement 2. DIO-GCaMP6 (n = 6 per sex) or DIO-EGFP (n = 5 per sex) in DR\n#    5-HT neurons projecting to the ACC; fibre photometry during the consolation test.\n#  - Figure 5 and its supplements 1 and 2. 5-HT sensor GRAB 5HT2.1 (n = 6 per sex) or EGFP\n#    (n = 5 per sex) in the ACC; photometry during the consolation test; supplement 2, metergoline\n#    4 mg/kg i.p. or vehicle before recording (N = 6 per group as printed).\n#  - Figure 6 and its supplements. Gi DREADD in DR 5-HT neurons with intra-ACC 8-OH-DPAT (n = 5\n#    per group male, 6 female) or MDL 100907 (n = 6 per group), with saline or CNO.\n#  - Histology. Colocalisation of mCherry, GCaMP6 or GFP with TPH2 in the DR, n = 3 per sex\n#    (Figure 1 supplement 2, Figure 3 supplement 1, Figure 4 supplement 1); CTB from the ACC.\n# Measures. Consolation test, 10 min after reunion with a partner given 10 foot shocks: time\n# allogrooming, chasing and selfgrooming (scored in JWatcher), and for the 24 h tests also their\n# frequency. Three-chamber test: social preference ratio = (time on stimulus side - time on\n# empty side) / (sum of the two); optogenetic sessions are 20 min of OFF-ON-OFF-ON 5 min epochs.\n# Open field, 5 min: time in the central four of 16 squares and total distance; optogenetic\n# animals tested twice, light off and light on. Photometry: dF/F = (F - F0)/F0 with F0 the mean\n# of a 10 s baseline window, mean dF/F before and after onset (or end) of allogrooming,\n# approaching, sniffing, selfgrooming and running, 4 to 6 bouts per animal.\n# The dataset's archive title is the paper's title; the deposit is described as the paper's\n# source data, one spreadsheet per figure and figure supplement. All claims are data: dataset.\n#\n# Procedures the criteria use, each from the paper as cited. Details it leaves open are named,\n# with the readings it allows.\n#\n# IT, opsin against control (Methods, Data analysis; legends of Figures 1G, 1H, 2C, 2D and the\n# consolation panels of Figure 1 supplement 4 and Figure 2 supplement 1). Per sex, independent\n# samples t-test of the opsin group against the mCherry control group, significance p < 0.05.\n# Tails. The legends of Figures 1G, 1H, 2C and 2D do not state them; the printed t and p pairs of\n# 1G, 2C and the control panels match two-tailed p (for example t(14) = 0.340, p = 0.739), so\n# two-tailed is used. Figure 1 supplement 4B says one-tailed; both are reported there. The\n# comparison group. The Figure 1H legend says \"CHR2 vs eNPHR3.0\" and the Figure 2D legend \"CHR2\n# vs CTR\", though both panels are titled \"eNPHR3.0 and control animals\" and the Methods\n# (Consolation test, paragraph 2) say the optogenetic test compares mCherry and opsin groups.\n# Readings: (G1) eNpHR3.0 against mCherry control, which the panel titles and Methods support;\n# (G2) eNpHR3.0 against ChR2, as the Figure 1H legend states.\n#\n# RM, light off and on (Methods, Data analysis and Behavioral assays; legends of Figures 1I to\n# 1L, 2E to 2H). Per sex, two-way repeated measures ANOVA, group (opsin, mCherry; between) by\n# light (off, on; within), Tukey post hoc tests of off against on within each group. Three-chamber\n# values. The session is OFF-ON-OFF-ON, 5 min each (Methods, Three-chamber test, paragraph 2); the\n# paper does not say how one off and one on value are formed. Readings: (E1) times summed over\n# both epochs of a condition, then the ratio; (E2) the mean of the two epochs' ratios; (E3) the\n# first OFF and first ON epochs only. If the dataset holds one off and one on value per animal,\n# those are used and the readings do not arise. Open field off and on are separate sessions\n# (Methods, Open-field test, paragraph 2).\n#\n# CG, chemogenetics (Figure 3 legend; Methods, Data analysis). Per sex, two-way repeated measures\n# ANOVA, treatment (saline, CNO; within) by group (Dio, Gq, Gi; between), Tukey post hoc tests of\n# saline against CNO within each group. The legend prints the interaction as F(1, 19) and\n# F(1, 20); with three groups its numerator df is 2, so the printed df is taken as a typographical\n# error and the interaction is computed with 2 numerator df.\n#\n# PH, receptor pharmacology (Figure 6 legend; Figure 6 supplement 2 legend; Methods, Data\n# analysis). Per sex and drug, two-way ANOVA of treatment 1 by treatment 2 (CNO or saline, and\n# drug or vehicle; the legend does not say which is which, which does not change the interaction),\n# Tukey post hoc tests, chiefly Veh + Saline against Veh + CNO and against drug + CNO. Design.\n# The printed df (1, 16) for 5 males per group and (1, 20) for 6 per group fit four independent\n# groups, but Figure 6 supplement 1 tests per-animal differences (Saline - CNO) between drug\n# groups with t(8) for N = 5 per group, which needs each animal tested with both saline and CNO.\n# Readings: (A1) a between-subjects two-way ANOVA, as the df state; (A2) a mixed ANOVA with\n# saline and CNO within animals, as supplement 1 implies. The outcome is judged under both.\n#\n# FP, photometry (Methods, Fiber photometry, paragraph 3; legends of Figures 4 and 5 and their\n# supplements). Per animal, the mean dF/F in the pre phase and in the post phase, averaged over\n# all 4 to 6 bouts of a behaviour; per sex, paired t-test of pre against post. Windows. The\n# Methods give \"pre- and post-phases (2/8 s)\" and say the window \"was determined according to the\n# duration of a behavior bout\". Readings: (W1) 2 s before and 8 s after the event; (W2) 2 s\n# before and 2 s after for short bouts, 8 s for long ones; (W3) the per-animal pre and post\n# values the dataset holds, if it holds them, which make W1 and W2 moot. The linked code is\n# encrypted and does not settle it. Tails. The onset tests (Figures 4 and 5, E2 to I4) print t\n# and p pairs that match two-tailed p, so two-tailed is used. The end-of-bout tests (Figure 4\n# supplement 2, Figure 5 supplement 1) say two-tailed but their t and p pairs match one-tailed p\n# (t(5) = 1.611, p = 0.084); readings (T1) one-tailed, which the numbers support, and (T2)\n# two-tailed, which the legends state.\n#\n# Expected values. The paper prints no group means in its text, so the expected values are the\n# reported test statistics, with 10% of the printed magnitude as tolerance (protocol default).\n# The sign of a t value depends on the order of subtraction and is judged as direction, given in\n# each statement. A claim's significance is judged at p < 0.05 (Methods). Bayes factors are\n# recorded in the statistic strings and are not criteria.\nschema_version: 2\npaper: doi:10.7554/elife.67638\nclaims:\n- id: figs1-1-ctb-dr-acc-projection\n  statement: After CTB injection into the ACC, a substantial number of TPH2-positive DR neurons\n    are CTB-labelled, showing a 5-HTergic projection from the DR to the ACC.\n  source: Results, Optogenetic inhibition of DR 5-HT neurons, paragraph 1; Figure 1 figure supplement\n    1\n  quote: A substantial number of TPH2+ neurons colocalized with CTB, indicating the presence of\n    DR-ACC 5-HTergic projections\n  criterion: Shown by representative images only; the paper reports no count or test. Reproduced\n    when images or counts in the dataset show TPH2-positive DR neurons that are CTB-labelled in\n    both sexes. With no such data in the dataset it cannot be tested.\n- id: figs1-2-opsin-expression-specificity\n  statement: In both sexes more than 75% of mCherry-labelled DR neurons express TPH2, and more than\n    80% of TPH2-positive cells coexpress mCherry (n = 3 per sex).\n  source: Results, Optogenetic inhibition of DR 5-HT neurons, paragraph 1; Figure 1 figure supplement\n    2 (a5, b5)\n  quote: more than 75% of mCherry-labeled neurons expressed TPH2 in both male and female voles, and\n    more than 80% of TPH2+ cells coexpressed mCherry\n  expected:\n  - quantity: fraction of mCherry neurons that are TPH2-positive, each sex, lower bound\n    value: 75\n    tolerance: 0\n    unit: percent\n  - quantity: fraction of TPH2-positive neurons that express mCherry, each sex, lower bound\n    value: 80\n    tolerance: 0\n    unit: percent\n  criterion: The values are bounds, so they are judged as bounds. Per sex, the colocalisation rate\n    as the pies of Figure 1 figure supplement 2 show it, over the 3 animals. Open whether the rate\n    pools cells across animals (C1) or averages per-animal rates (C2); both are computed.\n    Reproduced when, under one reading, both rates exceed their bounds in both sexes; partially\n    when they do in one sex or for one rate.\n- id: fig1ef-light-responses\n  statement: In slices, DR 5-HT neurons expressing ChR2 fire to 473 nm light pulses and those\n    expressing eNpHR3.0 are inhibited by 593 nm light.\n  source: Results, Optogenetic inhibition of DR 5-HT neurons, paragraph 1; Figure 1E and 1F\n  quote: we found that the DR neurons reliably responded to pulses of 473 (activation)/593\n    (inhibition) nm light stimuli\n  criterion: Shown by representative traces only, with no count or test. Reproduced when the\n    recordings in the dataset show spikes time-locked to the 473 nm pulses in ChR2 cells and a lower\n    firing rate during 593 nm light than before it in eNpHR3.0 cells, using the behavioural light\n    protocols (Methods, In vitro electrophysiological recordings, paragraph 2). Not testable without\n    those recordings.\n- id: fig1g-chr2-dr-no-allogrooming-change\n  statement: Optogenetic activation of DR 5-HT neurons (ChR2) does not change allogrooming time in\n    the consolation test in either sex.\n  source: Results, Optogenetic inhibition of DR 5-HT neurons, paragraph 2; Figure 1G\n  quote: there was no conclusive evidence that optogenetic activation of 5-HTergic neurons affected\n    their time spent in allogrooming\n  statistics:\n  - about: males, ChR2 against control\n    test: independent samples t-test and Bayesian independent samples t-test\n    statistic: t(14) = 0.340; BF+0 = 0.445\n    p: 0.739\n    n: 8 per group\n  - about: females, ChR2 against control\n    test: independent samples t-test and Bayesian independent samples t-test\n    statistic: t(14) = -0.279; BF+0 = 0.439\n    p: 0.785\n    n: 8 per group\n  criterion: A claim of absence, judged on the paper's test, procedure IT (two-tailed) per sex.\n    Reproduced when neither sex shows p < 0.05; not reproduced when either does. The t values and\n    the group means are reported either way.\n- id: fig1h-enphr-dr-allogrooming-reduced\n  statement: Optogenetic inhibition of DR 5-HT neurons (eNpHR3.0) reduces allogrooming time in the\n    consolation test in both sexes.\n  source: Results, Optogenetic inhibition of DR 5-HT neurons, paragraph 3; Figure 1H\n  quote: in the eNPHR3.0-expressing animals, there was extremely strong evidence that optogenetic\n    inhibition of 5-HT neurons in the DR reduced the time spent allogrooming\n  statistics:\n  - about: males\n    test: independent samples t-test and Bayesian independent samples t-test\n    statistic: t(14) = 7.293; BF+0 = 6000.583\n    p: 0.001\n    p_relation: \"<\"\n    n: 8 per group\n  - about: females\n    test: independent samples t-test and Bayesian independent samples t-test\n    statistic: t(14) = 6.327; BF+0 = 1562.921\n    p: 0.001\n    p_relation: \"<\"\n    n: 8 per group\n  expected:\n  - quantity: t, males, control minus eNpHR3.0\n    value: 7.293\n    tolerance: 0.729\n  - quantity: t, females, control minus eNpHR3.0\n    value: 6.327\n    tolerance: 0.633\n  criterion: Procedure IT per sex under readings G1 (against mCherry) and G2 (against ChR2).\n    Reproduced when, under one reading, eNpHR3.0 animals allogroom less with p < 0.05 in both sexes\n    and both t values are within tolerance; partially reproduced when the effect is significant in\n    both sexes but a t value falls outside tolerance, or significant in one sex only.\n- id: fig1i-chr2-dr-no-sociability-change\n  statement: Optogenetic activation of DR 5-HT neurons does not change the social preference ratio\n    in the three-chamber test in either sex.\n  source: Results, Optogenetic inhibition of DR 5-HT neurons, paragraph 2; Figure 1I\n  quote: the social interaction ratio in the three-chamber test ( Figure 1I )\n  statistics:\n  - about: males, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 13) = 0.246; BF(incl) = 0.479\n    p: 0.628\n    n: 7 ChR2 and 8 control\n  - about: females, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 13) = 0.233; BF(incl) = 0.358\n    p: 0.638\n    n: 7 ChR2 and 8 control\n  criterion: A claim of absence, judged on the paper's test, procedure RM per sex under the epoch\n    readings. Reproduced when neither the light effect nor the group by light interaction reaches\n    p < 0.05 in either sex; not reproduced when one does. The ChR2 off and on means are reported.\n- id: fig1j-enphr-dr-sociability-reduced\n  statement: Optogenetic inhibition of DR 5-HT neurons reduces the social preference ratio in the\n    three-chamber test in both sexes, with no change in mCherry controls.\n  source: Results, Optogenetic inhibition of DR 5-HT neurons, paragraph 3; Figure 1J\n  quote: In the three-chamber test, light inhibition also significantly reduced the social\n    preference ratio\n  statistics:\n  - about: males, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 14) = 22.959; BF(incl) = 87.850\n    p: 0.001\n    p_relation: \"<\"\n    n: 8 per group\n  - about: males, eNpHR off against on\n    test: Tukey post hoc\n    p: 0.001\n    p_relation: \"<\"\n  - about: males, mCherry off against on\n    test: Tukey post hoc\n    p: 0.981\n  - about: females, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 14) = 33.771; BF(incl) = 623.339\n    p: 0.001\n    p_relation: \"<\"\n    n: 8 per group\n  - about: females, eNpHR off against on\n    test: Tukey post hoc\n    p: 0.001\n    p_relation: \"<\"\n  - about: females, mCherry off against on\n    test: Tukey post hoc\n    p: 0.879\n  expected:\n  - quantity: interaction F, males\n    value: 22.959\n    tolerance: 2.296\n  - quantity: interaction F, females\n    value: 33.771\n    tolerance: 3.377\n  criterion: Procedure RM per sex under readings E1 to E3. Reproduced when, under one reading, in\n    both sexes the interaction has p < 0.05, the eNpHR on ratio is below off by Tukey p < 0.05, the\n    mCherry off and on do not differ, and both F values are within tolerance. Partially reproduced\n    when the direction and significance hold but an F is outside tolerance, or when it holds in one\n    sex only.\n- id: fig1k-chr2-dr-no-open-field-change\n  statement: Optogenetic activation of DR 5-HT neurons does not change time in the centre of the\n    open field in either sex.\n  source: Results, Optogenetic inhibition of DR 5-HT neurons, paragraph 2; Figure 1K\n  quote: and behavioral performance in the open-field test ( Figure 1K\n  statistics:\n  - about: males, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 14) = 2.266; BF(incl) = 0.964\n    p: 0.155\n    n: 8 per group\n  - about: females, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 14) = 2.192; BF(incl) = 0.910\n    p: 0.161\n    n: 8 per group\n  criterion: A claim of absence, judged on procedure RM per sex. Reproduced when neither the light\n    effect nor the interaction has p < 0.05 in either sex; not reproduced otherwise.\n- id: fig1l-enphr-dr-open-field-inconclusive\n  statement: Optogenetic inhibition of DR 5-HT neurons has no detectable effect on time in the\n    centre of the open field (the paper calls the result inconclusive).\n  source: Results, Optogenetic inhibition of DR 5-HT neurons, paragraph 3; Figure 1L\n  quote: In the open-field test, the results were inconclusive\n  statistics:\n  - about: males, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 13) = 0.039; BF(incl) = 0.578\n    p: 0.846\n    n: 7 mCherry and 8 eNpHR3.0\n  - about: males, eNpHR off against on\n    test: Tukey post hoc\n    p: 0.785\n  - about: females, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 14) = 3.390; BF(incl) = 1.352\n    p: 0.087\n    n: 8 per group\n  criterion: A claim of absence, judged on procedure RM per sex. Reproduced when the light effect,\n    the interaction and the Tukey eNpHR off against on test all have p >= 0.05 in both sexes; not\n    reproduced when any has p < 0.05. The male group main effect (printed p = 0.026) is a\n    difference between groups regardless of light and is reported, not judged. The female Tukey\n    values in the legend repeat the male ones and are not used.\n- id: figs1-4-chr2-dr-control-behaviours\n  statement: Optogenetic activation of DR 5-HT neurons does not change chasing or selfgrooming time\n    in the consolation test, or distance travelled in the open field, in either sex.\n  source: Results, Optogenetic inhibition of DR 5-HT neurons, paragraph 2; Figure 1 figure supplement\n    4A, 4C and 4E\n  quote: optogenetic activation of 5-HTergic neurons affected their time spent in allogrooming,\n    chasing, and selfgrooming in the 10-min consolation test\n  statistics:\n  - about: chasing, males\n    test: independent samples t-test, two tailed\n    statistic: t(14) = 0.224\n    p: 0.826\n  - about: chasing, females\n    test: independent samples t-test, two tailed\n    statistic: t(14) = 0.277\n    p: 0.786\n  - about: selfgrooming, males\n    test: independent samples t-test, two-tailed\n    statistic: t(14) = -0.114\n    p: 0.911\n  - about: selfgrooming, females\n    test: independent samples t-test, two-tailed\n    statistic: t(14) = -1.092\n    p: 0.293\n  - about: distance, males, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 14) = 2.266\n    p: 0.154\n  - about: distance, females, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 14) = 1.769e-4\n    p: 0.990\n  criterion: A claim of absence, judged on the paper's tests, procedure IT (two-tailed) for chasing\n    and selfgrooming and procedure RM for distance, per sex. Reproduced when none of the six tests\n    (and neither RM light effect) has p < 0.05; not reproduced when any does, naming which.\n- id: figs1-4b-enphr-dr-chasing-reduced\n  statement: Optogenetic inhibition of DR 5-HT neurons reduces chasing time in the consolation test.\n  source: Results, Optogenetic inhibition of DR 5-HT neurons, paragraph 3; Figure 1 figure supplement\n    4B\n  quote: reduced the time spent allogrooming ( Figure 1H ) and chasing ( Figure 1—figure supplement\n    4B )\n  statistics:\n  - about: males\n    test: independent samples t-test and Bayesian independent samples t-test, one tailed\n    statistic: t(14) = 8.086; BF+0 = 16993.904\n    p: 0.001\n    p_relation: \"<\"\n    n: 8 per group\n  - about: females, as printed\n    test: independent samples t-test and Bayesian independent samples t-test, one tailed\n    statistic: t(14) = -1.092; BF+0 = 53961.336\n    p: 0.293\n    n: 8 per group\n  expected:\n  - quantity: t, males, control minus eNpHR3.0\n    value: 8.086\n    tolerance: 0.809\n  criterion: Procedure IT per sex, against mCherry control (reading G1) and against ChR2 (G2),\n    one-tailed as the legend states and two-tailed. The printed female t and p are those of the\n    female selfgrooming panel (Figure 1 figure supplement 4C) and disagree with the printed female\n    Bayes factor of 53961, so they are taken as a copy error and not used as expected values.\n    Reproduced when males show less chasing with p < 0.05 and t within tolerance, and females show\n    less chasing with p < 0.05; partially reproduced when this holds in males only. The female\n    result is reported against both the printed values.\n- id: figs1-4d-enphr-dr-selfgrooming-unchanged\n  statement: Optogenetic inhibition of DR 5-HT neurons has little effect on selfgrooming in the\n    consolation test, and no detectable effect on distance travelled in the open field.\n  source: Results, Optogenetic inhibition of DR 5-HT neurons, paragraph 3; Figure 1 figure supplement\n    4D and 4F\n  quote: but had little effect on the control behavior of selfgrooming\n  statistics:\n  - about: selfgrooming, males\n    test: independent samples t-test, two-tailed\n    statistic: t(14) = 0.470\n    p: 0.645\n  - about: selfgrooming, females\n    test: independent samples t-test, two-tailed\n    statistic: t(14) = -1.118\n    p: 0.282\n  - about: distance, males, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 13) = 3.518\n    p: 0.083\n  - about: distance, females, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 14) = 0.339\n    p: 0.569\n  criterion: A claim of absence, judged on procedure IT (two-tailed, against mCherry) for\n    selfgrooming and procedure RM for distance, per sex. Reproduced when none of these tests (and\n    neither RM light effect) has p < 0.05; not reproduced when any does.\n- id: figs1-5-dr-inhibition-not-lasting\n  statement: The effect of optogenetic inhibition of DR 5-HT neurons does not last 24 h; a day\n    later, without light, eNpHR3.0 animals allogroom and chase more, in time and in frequency, than\n    on the light-on day.\n  source: Results, Optogenetic inhibition of DR 5-HT neurons, paragraph 3; Figure 1 figure supplement\n    5\n  quote: Following experiments indicated that the light-inhibition effects significantly reduced\n    within 24 hr\n  statistics:\n  - about: allogrooming time, males\n    test: paired samples t-test, one-tailed\n    statistic: t(7) = -11.707\n    p: 0.001\n    p_relation: \"<\"\n  - about: allogrooming time, females\n    test: paired samples t-test, one-tailed\n    statistic: t(7) = -7.427\n    p: 0.001\n    p_relation: \"<\"\n  - about: allogrooming frequency, males\n    test: paired samples t-test, one-tailed\n    statistic: t(7) = -8.104\n    p: 0.001\n    p_relation: \"<\"\n  - about: allogrooming frequency, females\n    test: paired samples t-test, one-tailed\n    statistic: t(7) = -9.501\n    p: 0.001\n    p_relation: \"<\"\n  - about: chasing time, males\n    test: paired samples t-test, one-tailed\n    statistic: t(7) = -6.063\n    p: 0.001\n    p_relation: \"<\"\n  - about: chasing time, females\n    test: paired samples t-test, one-tailed\n    statistic: t(14) = -7.548\n    p: 0.001\n    p_relation: \"<\"\n  - about: chasing frequency, males\n    test: paired samples t-test, one-tailed\n    statistic: t(7) = -7.105\n    p: 0.001\n    p_relation: \"<\"\n  - about: chasing frequency, females\n    test: paired samples t-test, one-tailed\n    statistic: t(14) = -8.072\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: t, allogrooming time, males\n    value: -11.707\n    tolerance: 1.171\n  - quantity: t, allogrooming time, females\n    value: -7.427\n    tolerance: 0.743\n  - quantity: t, allogrooming frequency, males\n    value: -8.104\n    tolerance: 0.810\n  - quantity: t, allogrooming frequency, females\n    value: -9.501\n    tolerance: 0.950\n  - quantity: t, chasing time, males\n    value: -6.063\n    tolerance: 0.606\n  - quantity: t, chasing frequency, males\n    value: -7.105\n    tolerance: 0.711\n  criterion: Per sex, eNpHR3.0 animals (n = 8), the light-on values of Figure 1H against the values\n    24 h later without light, paired t-test, one-tailed as the legend states. Reproduced when all\n    eight tests show higher values 24 h later with p < 0.05 and the six expected t values are within\n    tolerance; partially reproduced when all eight are significant in that direction but some t is\n    outside tolerance. The female chasing tests print t(14), which a paired test of 8 animals cannot\n    give, so their t values are not expected values.\n- id: fig2c-chr2-acc-terminals-no-allogrooming-change\n  statement: Optogenetic activation of DR 5-HT terminals in the ACC does not change allogrooming\n    time in either sex.\n  source: Results, Optogenetic inhibition of ACC 5-HT terminals, paragraph 1; Figure 2C\n  quote: optogenetic activation of DR-ACC 5-HT terminals did not significantly alter behavioral\n    performance in the consolation test\n  statistics:\n  - about: males\n    test: independent samples t-test\n    statistic: t(14) = 0.011; BF+0 = 0.428\n    p: 0.992\n    n: 8 per group\n  - about: females\n    test: independent samples t-test\n    statistic: t(14) = -0.630; BF+0 = 0.489\n    p: 0.539\n    n: 8 per group\n  criterion: A claim of absence, judged on procedure IT (two-tailed) per sex. Reproduced when\n    neither sex shows p < 0.05; not reproduced otherwise.\n- id: figs2-1a-chr2-acc-terminals-chasing-selfgrooming\n  statement: Optogenetic activation of ACC 5-HT terminals does not significantly change chasing or\n    selfgrooming time in the consolation test, or distance in the open field.\n  source: Results, Optogenetic inhibition of ACC 5-HT terminals, paragraph 1; Figure 2 figure\n    supplement 1A, 1C and 1E\n  quote: did not significantly alter behavioral performance in the consolation test ( Figure 2C ,\n    Figure 2—figure supplement 1A and C ) and open-field test ( Figure 2G , Figure 2—figure\n    supplement 1E )\n  statistics:\n  - about: chasing, males\n    test: independent samples t-test, two-tailed\n    statistic: t(14) = 1.542\n    p: 0.145\n  - about: chasing, females\n    test: independent samples t-test, two-tailed\n    statistic: t(14) = -2.458; BF+0 = 2.585\n    p: 0.028\n  - about: selfgrooming, males\n    test: independent samples t-test, two-tailed\n    statistic: t(14) = 8.651e-4\n    p: 0.999\n  - about: selfgrooming, females\n    test: independent samples t-test, two-tailed\n    statistic: t(14) = 1.145\n    p: 0.271\n  - about: distance, males, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 14) = 0.581\n    p: 0.458\n  - about: distance, females, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 14) = 0.006\n    p: 0.939\n  criterion: A claim of absence, judged on the paper's tests, procedure IT (two-tailed) and RM per\n    sex. The paper's own female chasing test prints p = 0.028, so by its test the paper's result\n    already contains a difference there. Reproduced when no test has p < 0.05; not reproduced when\n    any does. The result is reported per test, so that a significant female chasing difference\n    (as the paper printed) is shown as such.\n- id: fig2d-enphr-acc-terminals-allogrooming-reduced\n  statement: Optogenetic inhibition of DR 5-HT terminals in the ACC reduces allogrooming time in\n    both sexes.\n  source: Results, Optogenetic inhibition of ACC 5-HT terminals, paragraph 2; Figure 2D\n  quote: Optogenetic inhibition of DR-ACC 5-HT terminals significantly reduced the time spent\n    allogrooming and chasing in the consolation test\n  statistics:\n  - about: males\n    test: independent samples t-test\n    statistic: t(14) = 8.44; BF+0 = 26556.455\n    p: 0.001\n    p_relation: \"<\"\n    n: 8 per group\n  - about: females\n    test: independent samples t-test\n    statistic: t(14) = 12.174; BF+0 = 1.577e+6\n    p: 0.001\n    p_relation: \"<\"\n    n: 8 per group\n  expected:\n  - quantity: t, males\n    value: 8.44\n    tolerance: 0.844\n  - quantity: t, females\n    value: 12.174\n    tolerance: 1.217\n  criterion: Procedure IT per sex, eNpHR3.0 against mCherry control (reading G1; the legend's\n    \"CHR2 vs CTR\" is read as G2 against ChR2 as a variant). Reproduced when, under one reading,\n    eNpHR3.0 animals allogroom less with p < 0.05 in both sexes and both t values are within\n    tolerance; partially reproduced when significant in both sexes with a t outside tolerance, or\n    in one sex only.\n- id: figs2-1b-enphr-acc-terminals-chasing-reduced\n  statement: Optogenetic inhibition of ACC 5-HT terminals reduces chasing time in both sexes.\n  source: Results, Optogenetic inhibition of ACC 5-HT terminals, paragraph 2; Figure 2 figure\n    supplement 1B\n  quote: Optogenetic inhibition of DR-ACC 5-HT terminals significantly reduced the time spent\n    allogrooming and chasing in the consolation test\n  statistics:\n  - about: males\n    test: independent samples t-test, two-tailed\n    statistic: t(14) = 14.635; BF+0 = 1.407e+7\n    p: 0.001\n    p_relation: \"<\"\n  - about: females\n    test: independent samples t-test, two-tailed\n    statistic: t(14) = 9.384; BF+0 = 82683.230\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: t, males\n    value: 14.635\n    tolerance: 1.464\n  - quantity: t, females\n    value: 9.384\n    tolerance: 0.938\n  criterion: Procedure IT (two-tailed) per sex, eNpHR3.0 against mCherry. Reproduced when both\n    sexes chase less with p < 0.05 and both t values are within tolerance; partially reproduced when\n    significant in both with a t outside tolerance, or in one sex only.\n- id: figs2-1d-enphr-acc-terminals-control-behaviours\n  statement: Optogenetic inhibition of ACC 5-HT terminals has little effect on selfgrooming in the\n    consolation test, time in the centre or distance in the open field.\n  source: Results, Optogenetic inhibition of ACC 5-HT terminals, paragraph 2; Figure 2H and Figure 2\n    figure supplement 1D and 1F\n  quote: the inhibition had little effect on the control behavior of selfgrooming ( Figure 2—figure\n    supplement 1D ) and behavioral performance in the open-field test\n  statistics:\n  - about: selfgrooming, males\n    test: independent samples t-test, two-tailed\n    statistic: t(14) = -0.438\n    p: 0.668\n  - about: selfgrooming, females\n    test: independent samples t-test, two-tailed\n    statistic: t(14) = 0.654\n    p: 0.524\n  - about: centre time, males, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 12) = 0.802\n    p: 0.388\n  - about: centre time, males, eNpHR off against on\n    test: Tukey post hoc\n    p: 0.086\n  - about: centre time, females, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 14) = 2.234\n    p: 0.157\n  - about: distance, males, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 12) = 0.483\n    p: 0.5\n  - about: distance, females, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 14) = 0.067\n    p: 0.799\n  criterion: A claim of absence, judged on the paper's tests, procedure IT (two-tailed) for\n    selfgrooming and procedure RM (interaction and Tukey eNpHR off against on) for the open field,\n    per sex. Reproduced when none of these has p < 0.05; not reproduced when any does. The male\n    centre-time light main effect (printed p = 0.015) and the male distance group effect (printed\n    p = 0.033) are reported and not judged, as the paper's claim is about the inhibition effect.\n- id: fig2e-chr2-acc-terminals-female-sociability\n  statement: Optogenetic activation of ACC 5-HT terminals slightly increases the social preference\n    ratio in ChR2 females but not in mCherry females; in males the group by light interaction is not\n    significant.\n  source: Results, Optogenetic inhibition of ACC 5-HT terminals, paragraph 1; Figure 2E\n  quote: light stimulation slightly increased the social preference ratio in CHR2-expressing females\n    but not in mCherry-expressing females\n  statistics:\n  - about: females, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 14) = 6.297; BF(incl) = 4.186\n    p: 0.025\n    n: 8 per group\n  - about: females, ChR2 off against on\n    test: Tukey post hoc\n    p: 0.033\n  - about: females, mCherry off against on\n    test: Tukey post hoc\n    p: 0.975\n  - about: males, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 14) = 3.556; BF(incl) = 1.239\n    p: 0.08\n    n: 8 per group\n  expected:\n  - quantity: interaction F, females\n    value: 6.297\n    tolerance: 0.630\n  - quantity: interaction F, males\n    value: 3.556\n    tolerance: 0.356\n  criterion: Procedure RM per sex under readings E1 to E3. Reproduced when, under one reading, the\n    female interaction has p < 0.05 with the ChR2 on ratio above off (Tukey p < 0.05) and no mCherry\n    difference, the male interaction has p >= 0.05, and both F values are within tolerance.\n    Partially reproduced when the female pattern holds but an F is outside tolerance.\n- id: fig2f-enphr-acc-terminals-sociability-reduced\n  statement: Optogenetic inhibition of ACC 5-HT terminals reduces the social preference ratio in\n    both sexes, with no change in mCherry controls.\n  source: Results, Optogenetic inhibition of ACC 5-HT terminals, paragraph 2; Figure 2F\n  quote: and the social preference ratio in the three-chamber test ( Figure 2F )\n  statistics:\n  - about: males, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 14) = 10.843; BF(incl) = 13.892\n    p: 0.005\n    n: 8 per group\n  - about: males, eNpHR off against on\n    test: Tukey post hoc\n    p: 0.001\n  - about: females, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 14) = 65.062; BF(incl) = 20440.982\n    p: 0.001\n    p_relation: \"<\"\n    n: 8 per group\n  - about: females, eNpHR off against on\n    test: Tukey post hoc\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: interaction F, males\n    value: 10.843\n    tolerance: 1.084\n  - quantity: interaction F, females\n    value: 65.062\n    tolerance: 6.506\n  criterion: Procedure RM per sex under readings E1 to E3. Reproduced when, under one reading, in\n    both sexes the interaction has p < 0.05, eNpHR on is below off by Tukey p < 0.05, mCherry off\n    and on do not differ, and both F values are within tolerance; partially reproduced when\n    direction and significance hold with an F outside tolerance, or in one sex only.\n- id: fig2g-chr2-acc-terminals-no-open-field-change\n  statement: Optogenetic activation of ACC 5-HT terminals does not change time in the centre of the\n    open field.\n  source: Results, Optogenetic inhibition of ACC 5-HT terminals, paragraph 1; Figure 2G\n  quote: and open-field test ( Figure 2G\n  statistics:\n  - about: males, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 14) = 0.501\n    p: 0.491\n  - about: females, group by light interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 14) = 0.177\n    p: 0.681\n  criterion: A claim of absence, judged on procedure RM per sex. Reproduced when neither the light\n    effect nor the interaction has p < 0.05 in either sex; not reproduced otherwise.\n- id: figs2-2-acc-inhibition-not-lasting\n  statement: The effect of optogenetic inhibition of ACC 5-HT terminals lasts no more than 24 h; a\n    day later, without light, allogrooming and chasing time and frequency are higher than on the\n    light-on day in both sexes.\n  source: Results, Optogenetic inhibition of ACC 5-HT terminals, paragraph 2; Figure 2 figure\n    supplement 2\n  quote: and the inhibitory effect lasted no more than 24 hr\n  statistics:\n  - about: allogrooming time, males\n    test: paired samples t-test, one-tailed\n    statistic: t(6) = -19.792\n    p: 0.001\n    p_relation: \"<\"\n  - about: allogrooming time, females\n    test: paired samples t-test, one-tailed\n    statistic: t(7) = -10.404\n    p: 0.001\n    p_relation: \"<\"\n  - about: allogrooming frequency, males\n    test: paired samples t-test, one-tailed\n    statistic: t(6) = -11.210\n    p: 0.001\n    p_relation: \"<\"\n  - about: allogrooming frequency, females\n    test: paired samples t-test, one-tailed\n    statistic: t(7) = -7.333\n    p: 0.001\n    p_relation: \"<\"\n  - about: chasing time, males\n    test: paired samples t-test, one-tailed\n    statistic: t(6) = -12.448\n    p: 0.001\n    p_relation: \"<\"\n  - about: chasing time, females\n    test: paired samples t-test, one-tailed\n    statistic: t(7) = -9.858\n    p: 0.001\n    p_relation: \"<\"\n  - about: chasing frequency, males\n    test: paired samples t-test, one-tailed\n    statistic: t(7) = -9.750\n    p: 0.001\n    p_relation: \"<\"\n  - about: chasing frequency, females\n    test: paired samples t-test, one-tailed\n    statistic: t(7) = -7.344\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: t, allogrooming time, females\n    value: -10.404\n    tolerance: 1.040\n  - quantity: t, allogrooming frequency, females\n    value: -7.333\n    tolerance: 0.733\n  - quantity: t, chasing time, females\n    value: -9.858\n    tolerance: 0.986\n  - quantity: t, chasing frequency, females\n    value: -7.344\n    tolerance: 0.734\n  - quantity: t, chasing frequency, males\n    value: -9.750\n    tolerance: 0.975\n  criterion: Per sex, eNpHR3.0 animals, the light-on values of Figure 2D against the values 24 h\n    later, paired t-test, one-tailed as the legend states. The legend gives N = 8 per group but the\n    male tests of panels A to C print t(6), which fits 7 animals; open whether one male lacks a\n    24 h value (N1) or the df are misprinted (N2). The male t values of panels A to C are therefore\n    not expected values. Reproduced when all eight tests show higher values 24 h later with p < 0.05\n    and the five expected t values are within tolerance; partially reproduced when all eight are\n    significant in that direction with some t outside tolerance.\n- id: figs3-1-dreadd-expression-specificity\n  statement: More than 65% of TPH2-labelled DR neurons express the DREADD (mCherry), and more than\n    60% of mCherry cells coexpress TPH2 (n = 3 per sex).\n  source: Results, Chemogenetic inhibition of DR 5-HT neurons, paragraph 1; Figure 3 figure supplement\n    1 (a5, b5)\n  quote: more than 65% of TPH2-labeled neurons were infected by mCherry virus and more than 60% of\n    mCherry cells coexpressed TPH2\n  expected:\n  - quantity: fraction of TPH2-positive neurons expressing mCherry, lower bound\n    value: 65\n    tolerance: 0\n    unit: percent\n  - quantity: fraction of mCherry neurons that are TPH2-positive, lower bound\n    value: 60\n    tolerance: 0\n    unit: percent\n  criterion: Bounds, judged as bounds, per sex, under readings C1 (cells pooled across the 3\n    animals) and C2 (mean of per-animal rates). Reproduced when, under one reading, both rates exceed\n    their bounds in both sexes; partially when in one sex or for one rate.\n- id: fig3d-gq-cno-increases-firing\n  statement: Bath CNO (10 uM) increases action potential firing in Gq-DREADD-expressing DR neurons.\n  source: Results, Chemogenetic inhibition of DR 5-HT neurons, paragraph 1; Figure 3D\n  quote: the addition of 10 μM CNO remarkably increased the number of action potentials in the\n    Gq-DREADD-transfected neurons\n  criterion: Shown by a representative trace only, with no count or test. From the Methods (In vitro\n    electrophysiological recordings, paragraph 2), spontaneous firing at -60 mV for 5 min before and\n    after CNO perfusion. Reproduced when the recorded neurons in the dataset fire more spikes in the\n    5 min after CNO than in the 5 min before; not testable without those recordings.\n- id: fig3f-gi-cno-reduces-excitability\n  statement: In Gi-DREADD-expressing DR neurons, CNO raises the spike rheobase and reduces the number\n    of spikes evoked by current steps.\n  source: Results, Chemogenetic inhibition of DR 5-HT neurons, paragraph 1; Figure 3E and 3F\n  quote: CNO caused a significant decrease in the number of spikes ( Figure 3E ) and increased the\n    spike rheobase during current step injections in Gi-DREADD-transfected neurons\n  statistics:\n  - about: rheobase, before against after CNO\n    test: paired t-test\n    statistic: t(4) = 4.491\n    p: 0.0109\n    n: 5 neurons\n  - about: spike numbers, treatment effect\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 4) = 8.734\n    p: 0.0417\n    n: 5 neurons\n  - about: spike numbers, treatment by current interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(10, 40) = 4.013\n    p: 0.0008\n    n: 5 neurons\n  expected:\n  - quantity: t, rheobase\n    value: 4.491\n    tolerance: 0.449\n  - quantity: F, spike numbers, treatment\n    value: 8.734\n    tolerance: 0.873\n  - quantity: F, spike numbers, treatment by current\n    value: 4.013\n    tolerance: 0.401\n  criterion: Five neurons, steps of 25 pA from 0 to 250 pA (11 levels), before and after CNO\n    (Methods, In vitro electrophysiological recordings, paragraph 2); rheobase by paired t-test\n    (two-tailed, as the printed pair t(4) = 4.491, p = 0.0109 matches); spike counts by two-way\n    repeated measures ANOVA of treatment by current. Reproduced when the rheobase is higher after\n    CNO with p < 0.05, spike numbers are lower after CNO with a treatment effect at p < 0.05, and\n    the three statistics are within tolerance; partially reproduced when the directions and\n    significance hold with a statistic outside tolerance.\n- id: fig3g-gi-cno-allogrooming-reduced\n  statement: Chemogenetic inhibition of DR 5-HT neurons (Gi DREADD with CNO) reduces allogrooming\n    in the consolation test in both sexes, while CNO has no effect in Gq and control animals.\n  source: Results, Chemogenetic inhibition of DR 5-HT neurons, paragraph 2; Figure 3G\n  quote: CNO (1 mg/kg, intraperitoneally (i.p.))-treated Gi-DREADD-expressing voles showed reduced\n    grooming toward their shocked partners in the consolation test\n  statistics:\n  - about: males, treatment by group interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 19) = 8.433 as printed; BF(incl) = 215.751\n    p: 0.002\n  - about: males, Gi saline against CNO\n    test: Tukey post hoc\n    p: 0.002\n  - about: males, Gq saline against CNO\n    test: Tukey post hoc\n    p: 1\n  - about: males, Dio saline against CNO\n    test: Tukey post hoc\n    p: 0.991\n  - about: females, treatment by group interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 20) = 10.778 as printed; BF(incl) = 154.421\n    p: 0.001\n    p_relation: \"<\"\n  - about: females, Gi saline against CNO\n    test: Tukey post hoc\n    p: 0.001\n    p_relation: \"<\"\n  - about: females, Gq saline against CNO\n    test: Tukey post hoc\n    p: 0.996\n  - about: females, Dio saline against CNO\n    test: Tukey post hoc\n    p: 0.977\n  expected:\n  - quantity: interaction F, males\n    value: 8.433\n    tolerance: 0.843\n  - quantity: interaction F, females\n    value: 10.778\n    tolerance: 1.078\n  criterion: Procedure CG per sex. Reproduced when in both sexes the interaction has p < 0.05, the\n    Gi CNO value is below the Gi saline value by Tukey p < 0.05, Gq and Dio saline and CNO do not\n    differ, and both F values are within tolerance; partially reproduced when the pattern holds with\n    an F outside tolerance, or in one sex only.\n- id: fig3h-gi-cno-sociability-reduced\n  statement: Chemogenetic inhibition of DR 5-HT neurons reduces the social preference ratio in both\n    sexes, with no CNO effect in Gq and control animals.\n  source: Results, Chemogenetic inhibition of DR 5-HT neurons, paragraph 2; Figure 3H\n  quote: and decreased sociability in the three-chamber test ( Figure 3H )\n  statistics:\n  - about: males, treatment by group interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 19) = 2.990 as printed; BF(incl) = 2.562\n    p: 0.074\n  - about: males, Gi saline against CNO\n    test: Tukey post hoc\n    p: 0.046\n  - about: females, treatment by group interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 20) = 8.923 as printed; BF(incl) = 42.856\n    p: 0.002\n  - about: females, Gi saline against CNO\n    test: Tukey post hoc\n    p: 0.001\n    p_relation: \"<\"\n  - about: females, Gq saline against CNO\n    test: Tukey post hoc\n    p: 0.307\n  expected:\n  - quantity: interaction F, males\n    value: 2.990\n    tolerance: 0.299\n  - quantity: interaction F, females\n    value: 8.923\n    tolerance: 0.892\n  criterion: Procedure CG per sex. The paper's claim rests on the Tukey Gi saline against CNO test\n    (in males the interaction itself has p = 0.074). Reproduced when in both sexes the Gi CNO ratio\n    is below saline by Tukey p < 0.05, Gq and Dio show no CNO difference, and both F values are\n    within tolerance; partially reproduced when that pattern holds with an F outside tolerance, or\n    in one sex only.\n- id: fig3i-dreadd-open-field-inconclusive\n  statement: Chemogenetic modulation has no significant effect on time in the centre of the open\n    field; CNO-treated males show only a trend to less time there.\n  source: Results, Chemogenetic inhibition of DR 5-HT neurons, paragraph 2; Figure 3I\n  quote: The CNO-treated males also showed a trend of spending less time in the open-field test, but\n    the statistics were inconclusive\n  statistics:\n  - about: males, treatment\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 19) = 4.305; BF(incl) = 4.438\n    p: 0.052\n  - about: males, treatment by group\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 19) = 0.164 as printed\n    p: 0.85\n  - about: females, treatment by group\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 20) = 2.242 as printed\n    p: 0.132\n  criterion: A claim of absence, judged on procedure CG per sex. Reproduced when the treatment\n    effect, the interaction and the Tukey saline against CNO tests in each group all have\n    p >= 0.05 in both sexes; not reproduced when any has p < 0.05. The male treatment p is reported.\n    The female group main effect (printed p = 0.026) is a difference between virus groups and is\n    reported, not judged.\n- id: figs3-2-dreadd-control-behaviours\n  statement: Chemogenetic modulation has no detectable effect on chasing or selfgrooming in the\n    consolation test, or on distance in the open field.\n  source: Results, Chemogenetic inhibition of DR 5-HT neurons, paragraph 2; Figure 3 figure supplement\n    2\n  quote: The treatment had no detectable effects on the total distance traveled in the open-field\n    test ( Figure 3—figure supplement 2C ) and some control behaviors in the consolation test\n  statistics:\n  - about: chasing, males, Gi saline against CNO\n    test: Tukey post hoc\n    p: 0.122\n  - about: chasing, females, Gi saline against CNO\n    test: Tukey post hoc\n    p: 0.3\n  - about: selfgrooming, males, treatment by group\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 19) = 0.980 as printed\n    p: 0.393\n  - about: selfgrooming, females, treatment by group\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 20) = 0.229 as printed\n    p: 0.797\n  - about: distance, males, treatment by group\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 19) = 0.979 as printed\n    p: 0.394\n  - about: distance, females, treatment by group\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 20) = 1.926 as printed\n    p: 0.172\n  criterion: A claim of absence, judged on procedure CG per sex for chasing, selfgrooming and\n    distance. Reproduced when no treatment effect, no interaction and no within-group Tukey saline\n    against CNO test has p < 0.05; not reproduced when any does. The chasing group main effects\n    (printed p < 0.001 and p = 0.001) are differences between virus groups and are reported, not\n    judged.\n- id: figs4-1-gcamp-specificity\n  statement: More than 80% of GCaMP6-positive DR cells overlap with TPH2-positive cells.\n  source: Results, DR 5-HT neuron activity increased, paragraph 1; Figure 4 figure supplement 1 (a5)\n  quote: more than 80% GCaMp6 + cells overlapped with TPH2 + -expressing cells\n  expected:\n    quantity: fraction of GCaMP6 cells that are TPH2-positive, lower bound\n    value: 80\n    tolerance: 0\n    unit: percent\n  criterion: A bound, judged as a bound, over the N = 3 animals, under readings C1 (cells pooled)\n    and C2 (mean of per-animal rates). Reproduced when the rate exceeds 80% under one reading.\n- id: fig4e-dr-activity-allogrooming\n  statement: DR 5-HT neuron calcium activity (GCaMP6) increases at the onset of allogrooming in both\n    sexes.\n  source: Results, DR 5-HT neuron activity increased, paragraph 2; Figure 4E1 and 4E2\n  quote: the activity of DR 5-HT neurons was reliably increased during allogrooming, social\n    approaching, and sniffing in both sexes\n  statistics:\n  - about: males, before against after onset\n    test: paired samples t-test\n    statistic: t(5) = -5.967; BF+0 = 24.488\n    p: 0.002\n    n: 6 voles\n  - about: females, before against after onset\n    test: paired samples t-test\n    statistic: t(5) = -7.420; BF+0 = 52.689\n    p: 0.01\n    p_relation: \"<\"\n    n: 6 voles\n  expected:\n  - quantity: t, males, pre minus post\n    value: -5.967\n    tolerance: 0.597\n  - quantity: t, females, pre minus post\n    value: -7.420\n    tolerance: 0.742\n  criterion: Procedure FP, onset of allogrooming, paired two-tailed t-test per sex, under window\n    readings W1 to W3. Reproduced when, under one reading, dF/F after onset exceeds before with\n    p < 0.05 in both sexes and both t values are within tolerance; partially reproduced when\n    significant in both with a t outside tolerance, or in one sex only.\n- id: fig4f-dr-activity-approaching\n  statement: DR 5-HT neuron activity increases at the onset of social approaching in both sexes.\n  source: Results, DR 5-HT neuron activity increased, paragraph 2; Figure 4F1 and 4F2\n  quote: the activity of DR 5-HT neurons was reliably increased during allogrooming, social\n    approaching, and sniffing in both sexes\n  statistics:\n  - about: males\n    test: paired samples t-test\n    statistic: t(5) = -19.871; BF+0 = 2233.691\n    p: 0.001\n    p_relation: \"<\"\n    n: 6 voles\n  - about: females\n    test: paired samples t-test\n    statistic: t(5) = -8.448; BF+0 = 84.470\n    p: 0.001\n    p_relation: \"<\"\n    n: 6 voles\n  expected:\n  - quantity: t, males, pre minus post\n    value: -19.871\n    tolerance: 1.987\n  - quantity: t, females, pre minus post\n    value: -8.448\n    tolerance: 0.845\n  criterion: As fig4e-dr-activity-allogrooming, for the onset of approaching.\n- id: fig4g-dr-activity-sniffing\n  statement: DR 5-HT neuron activity increases at the onset of sniffing in both sexes.\n  source: Results, DR 5-HT neuron activity increased, paragraph 2; Figure 4G1 and 4G2\n  quote: the activity of DR 5-HT neurons was reliably increased during allogrooming, social\n    approaching, and sniffing in both sexes\n  statistics:\n  - about: males\n    test: paired samples t-test\n    statistic: t(5) = -3.689 as printed; BF+0 = 6.449\n    p: 0.011\n    n: 6 voles\n  - about: females\n    test: paired samples t-test\n    statistic: t(5) = -3.689; BF+0 = 5.312\n    p: 0.014\n    n: 6 voles\n  expected:\n  - quantity: t, females, pre minus post\n    value: -3.689\n    tolerance: 0.369\n  criterion: As fig4e-dr-activity-allogrooming, for the onset of sniffing. The male t printed equals\n    the female t, though its p (0.011) and Bayes factor differ; t(5) = -3.689 gives two-tailed\n    p = 0.014, so the male t is taken as a copy error and only the male p is used. Reproduced\n    when both sexes show an increase with p < 0.05 and the female t is within tolerance.\n- id: fig4hi-dr-activity-not-selfgrooming-running\n  statement: DR 5-HT neuron activity does not change at the onset of selfgrooming or running, so the\n    increase does not reflect movement initiation.\n  source: Results, DR 5-HT neuron activity increased, paragraph 2; Figure 4H1 to 4I2\n  quote: The increased activity of DR 5-HT neurons did not simply reflect movement initiation as no\n    fluorescence changes were observed when aligning to running and selfgrooming\n  statistics:\n  - about: selfgrooming, males\n    test: paired samples t-test\n    statistic: t(5) = -1.032\n    p: 0.35\n  - about: selfgrooming, females\n    test: paired samples t-test\n    statistic: t(5) = -0.707\n    p: 0.511\n  - about: running, as printed (identical to selfgrooming)\n    test: paired samples t-test\n    statistic: t(5) = -1.032 (males), -0.707 (females)\n    p: 0.35\n  criterion: A claim of absence, judged on procedure FP (paired two-tailed t-test) per sex for\n    selfgrooming and running, under readings W1 to W3. Reproduced when none of the four tests has\n    p < 0.05; not reproduced when any does. The running statistics in the legend repeat the\n    selfgrooming ones and are not taken as the running result.\n- id: fig4-gfp-controls-no-change\n  statement: In GFP-expressing control voles, DR fluorescence does not change at the onset of any of\n    the five behaviours.\n  source: Results, DR 5-HT neuron activity increased, paragraph 2; Figure 4E3 to 4I4\n  quote: no significant changes in fluorescence signals were detected in DR 5-HT neurons of green\n    fluorescent protein (GFP)-expressing control voles during all the behaviors\n  statistics:\n  - about: allogrooming, males\n    test: paired samples t-test\n    statistic: t(4) = -0.145\n    p: 0.885\n  - about: allogrooming, females\n    test: paired samples t-test\n    statistic: t(4) = -1.085\n    p: 0.339\n  - about: running, females\n    test: paired t-test, two-tailed\n    statistic: t(4) = -1.813\n    p: 0.144\n  criterion: A claim of absence, judged on procedure FP (paired two-tailed t-test) per sex and\n    behaviour, n = 5 per sex. Reproduced when none of the ten tests has p < 0.05; not reproduced\n    when any does, naming it.\n- id: figs4-2-dr-activity-falls-before-end\n  statement: DR 5-HT neuron activity decreases before the end of allogrooming and approaching bouts;\n    before the end of sniffing it shows a similar but non-significant trend.\n  source: Results, DR 5-HT neuron activity increased, paragraph 2; Figure 4 figure supplement 2\n  quote: the activity of 5-HT neurons decreased accordingly before withdrawal from allogrooming and\n    approaching ... Withdrawing from sniffing also showed a similar trend but was not statistically\n    significant\n  statistics:\n  - about: allogrooming, males\n    test: paired t-test\n    statistic: t(5) = 5.984\n    p: 0.001\n    p_relation: \"<\"\n  - about: allogrooming, females\n    test: paired t-test\n    statistic: t(5) = 7.105\n    p: 0.001\n    p_relation: \"<\"\n  - about: approaching, males\n    test: paired t-test\n    statistic: t(5) = 3.170\n    p: 0.012\n  - about: approaching, females\n    test: paired t-test\n    statistic: t(5) = 6.459\n    p: 0.001\n    p_relation: \"<\"\n  - about: sniffing, males\n    test: paired t-test\n    statistic: t(5) = 1.611\n    p: 0.084\n  - about: sniffing, females\n    test: paired t-test\n    statistic: t(5) = 1.724\n    p: 0.073\n  expected:\n  - quantity: t, allogrooming, males\n    value: 5.984\n    tolerance: 0.598\n  - quantity: t, allogrooming, females\n    value: 7.105\n    tolerance: 0.711\n  - quantity: t, approaching, males\n    value: 3.170\n    tolerance: 0.317\n  - quantity: t, approaching, females\n    value: 6.459\n    tolerance: 0.646\n  criterion: Procedure FP aligned to the end of each bout, paired t-test per sex, under window\n    readings W1 to W3 and tail readings T1 (one-tailed, which the printed numbers fit) and T2\n    (two-tailed, which the legend states). Reproduced when, under one reading, dF/F falls before\n    the end of allogrooming and approaching with p < 0.05 in both sexes, the four t values are\n    within tolerance, and sniffing does not reach p < 0.05 in either sex; partially reproduced when\n    the allogrooming and approaching falls are significant with a t outside tolerance.\n- id: fig5e-acc-5ht-release-allogrooming\n  statement: 5-HT release in the ACC, measured with a 5-HT sensor, increases at the onset of\n    allogrooming in both sexes.\n  source: Results, ACC 5-HT release increased, paragraph 2; Figure 5E1 and 5E2\n  quote: we found reliably increased fluctuations in fluorescence within the ACC in conjunction with\n    allogrooming, social approaching, and sniffing, but not with selfgrooming and running\n  statistics:\n  - about: males\n    test: paired samples t-test\n    statistic: t(5) = -6.687; BF+0 = 36.393\n    p: 0.001\n    n: 6 voles\n  - about: females\n    test: paired samples t-test\n    statistic: t(5) = -6.038; BF+0 = 25.495\n    p: 0.002\n    n: 6 voles\n  expected:\n  - quantity: t, males, pre minus post\n    value: -6.687\n    tolerance: 0.669\n  - quantity: t, females, pre minus post\n    value: -6.038\n    tolerance: 0.604\n  criterion: As fig4e-dr-activity-allogrooming, on the ACC 5-HT sensor signal at the onset of\n    allogrooming.\n- id: fig5f-acc-5ht-release-approaching\n  statement: ACC 5-HT release increases at the onset of social approaching in both sexes.\n  source: Results, ACC 5-HT release increased, paragraph 2; Figure 5F1 and 5F2\n  quote: we found reliably increased fluctuations in fluorescence within the ACC in conjunction with\n    allogrooming, social approaching, and sniffing\n  statistics:\n  - about: males\n    test: paired samples t-test\n    statistic: t(5) = -10.551; BF+0 = 193.396\n    p: 0.001\n    p_relation: \"<\"\n    n: 6 voles\n  - about: females\n    test: paired samples t-test\n    statistic: t(5) = -6.496; BF+0 = 32.865\n    p: 0.001\n    n: 6 voles\n  expected:\n  - quantity: t, males, pre minus post\n    value: -10.551\n    tolerance: 1.055\n  - quantity: t, females, pre minus post\n    value: -6.496\n    tolerance: 0.650\n  criterion: As fig4e-dr-activity-allogrooming, on the ACC 5-HT sensor signal at the onset of\n    approaching.\n- id: fig5g-acc-5ht-release-sniffing\n  statement: ACC 5-HT release increases at the onset of sniffing in both sexes.\n  source: Results, ACC 5-HT release increased, paragraph 2; Figure 5G1 and 5G2\n  quote: we found reliably increased fluctuations in fluorescence within the ACC in conjunction with\n    allogrooming, social approaching, and sniffing\n  statistics:\n  - about: males\n    test: paired samples t-test\n    statistic: t(5) = -5.863; BF+0 = 23.053\n    p: 0.002\n    n: 6 voles\n  - about: females\n    test: paired samples t-test\n    statistic: t(5) = -3.030; BF+0 = 3.108\n    p: 0.029\n    n: 6 voles\n  expected:\n  - quantity: t, males, pre minus post\n    value: -5.863\n    tolerance: 0.586\n  - quantity: t, females, pre minus post\n    value: -3.030\n    tolerance: 0.303\n  criterion: As fig4e-dr-activity-allogrooming, on the ACC 5-HT sensor signal at the onset of\n    sniffing.\n- id: fig5hi-acc-5ht-not-selfgrooming-running\n  statement: ACC 5-HT release does not change at the onset of selfgrooming or running.\n  source: Results, ACC 5-HT release increased, paragraph 2; Figure 5H1 to 5I2\n  quote: but not with selfgrooming and running\n  statistics:\n  - about: selfgrooming, males\n    test: paired samples t-test\n    statistic: t(5) = -0.215\n    p: 0.838\n  - about: selfgrooming, females\n    test: paired samples t-test\n    statistic: t(5) = -0.738\n    p: 0.494\n  - about: running, males\n    test: paired samples t-test\n    statistic: t(5) = -0.627\n    p: 0.558\n  - about: running, females\n    test: paired samples t-test\n    statistic: t(5) = 0.129\n    p: 0.903\n  criterion: A claim of absence, judged on procedure FP (paired two-tailed t-test) per sex for\n    selfgrooming and running, under readings W1 to W3. Reproduced when none of the four tests has\n    p < 0.05; not reproduced when any does.\n- id: fig5-gfp-controls-no-change\n  statement: In ACC GFP-expressing control voles there is little fluorescence change at the onset of\n    any of the five behaviours.\n  source: Results, ACC 5-HT release increased, paragraph 2; Figure 5E3 to 5I4\n  quote: In control animals that expressed GFP in the ACC, we observed little fluorescence change\n    during any of these behaviors\n  statistics:\n  - about: sniffing, males (the smallest p)\n    test: paired samples t-test\n    statistic: t(4) = 2.686; BF+0 = 2.077\n    p: 0.055\n  - about: allogrooming, males\n    test: paired samples t-test\n    statistic: t(4) = 0.082\n    p: 0.939\n  criterion: A claim of absence, judged on procedure FP (paired two-tailed t-test) per sex and\n    behaviour, n = 5 per sex. Reproduced when none of the ten tests has p < 0.05; not reproduced\n    when any does, naming it.\n- id: figs5-1-acc-5ht-falls-before-end\n  statement: ACC 5-HT release drops before the end of allogrooming, approaching and sniffing bouts in\n    both sexes.\n  source: Results, ACC 5-HT release increased, paragraph 2; Figure 5 figure supplement 1\n  quote: the release of 5-HT significantly dropped before the end of allogrooming, approaching, and\n    sniffing\n  statistics:\n  - about: allogrooming, males\n    test: paired t-test\n    statistic: t(5) = 7.479\n    p: 0.001\n    p_relation: \"<\"\n  - about: allogrooming, females\n    test: paired t-test\n    statistic: t(5) = 6.994\n    p: 0.001\n    p_relation: \"<\"\n  - about: approaching, males\n    test: paired t-test\n    statistic: t(5) = 4.489\n    p: 0.003\n  - about: approaching, females\n    test: paired t-test\n    statistic: t(5) = 3.558\n    p: 0.008\n  - about: sniffing, males\n    test: paired t-test\n    statistic: t(5) = 4.912\n    p: 0.002\n  - about: sniffing, females\n    test: paired t-test\n    statistic: t(5) = 2.151\n    p: 0.042\n  expected:\n  - quantity: t, allogrooming, males\n    value: 7.479\n    tolerance: 0.748\n  - quantity: t, allogrooming, females\n    value: 6.994\n    tolerance: 0.699\n  - quantity: t, approaching, males\n    value: 4.489\n    tolerance: 0.449\n  - quantity: t, approaching, females\n    value: 3.558\n    tolerance: 0.356\n  - quantity: t, sniffing, males\n    value: 4.912\n    tolerance: 0.491\n  - quantity: t, sniffing, females\n    value: 2.151\n    tolerance: 0.215\n  criterion: Procedure FP aligned to the end of each bout, paired t-test per sex, under window\n    readings W1 to W3 and tail readings T1 (one-tailed, which the printed numbers fit) and T2\n    (two-tailed, as the legend states; under T2 the printed female sniffing value would be\n    p = 0.084). Reproduced when, under one reading, all six tests show a fall with p < 0.05 and the\n    t values are within tolerance; partially reproduced when the falls are significant for\n    allogrooming and approaching but not for sniffing in one sex, or a t is outside tolerance.\n- id: figs5-2-metergoline-blocks-sensor\n  statement: Metergoline, a 5-HT receptor antagonist, abolishes the 5-HT sensor increase during\n    allogrooming in both sexes; vehicle-treated voles show the increase.\n  source: Results, ACC 5-HT release increased, paragraph 3; Figure 5 figure supplement 2\n  quote: We found that treating voles with Met completely blocked the fluorescence changes of the\n    5-HT sensor during allogrooming\n  statistics:\n  - about: males, time by group interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 8) = 40.427; BF(incl) = 1289.130\n    p: 0.001\n    p_relation: \"<\"\n  - about: males, Veh-after against every other cell\n    test: post hoc comparisons\n    p: 0.001\n    p_relation: \"<\"\n  - about: females, time by group interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 8) = 31.760; BF(incl) = 477.495\n  - about: females, Veh-after against every other cell\n    test: Tukey post hoc\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: interaction F, males\n    value: 40.427\n    tolerance: 4.043\n  - quantity: interaction F, females\n    value: 31.760\n    tolerance: 3.176\n  criterion: Per sex, two-way repeated measures ANOVA of time (before, after allogrooming onset;\n    within) by group (Met, Veh; between), Tukey post hoc tests (legend; Methods, Data analysis),\n    with dF/F as procedure FP. The legend gives N = 6 per group but prints F(1, 8), which fits 10\n    animals; open whether (N1) 5 per group were analysed or (N2) the df are misprinted; the\n    analysis uses the animals the dataset holds and reports the df. Reproduced when in both sexes\n    the interaction has p < 0.05, Veh-after exceeds the other three cells by Tukey p < 0.05, the\n    other three do not differ, and both F values are within tolerance; partially reproduced when\n    the pattern holds with an F outside tolerance.\n- id: fig6cd-dpat-rescues-consolation-sociability\n  statement: Intra-ACC 8-OH-DPAT (5-HT1A agonist) prevents the reduction of allogrooming and of the\n    social preference ratio caused by chemogenetic inhibition of DR 5-HT neurons; Veh + CNO differs\n    from Veh + Saline, while 8-OH-DPAT + CNO does not.\n  source: Results, 5-HT1A receptors are involved, paragraph 1; Figure 6C and 6D\n  quote: Pretreatment with 8-OH-DPAT significantly reduced the impact of CNO\n  statistics:\n  - about: allogrooming, males, interaction\n    test: two-way ANOVA\n    statistic: F(1, 16) = 4.680; BF(incl) = 1.737\n    p: 0.046\n    n: 5 per group\n  - about: allogrooming, males, Veh + Saline against Veh + CNO\n    test: post hoc comparison\n    p: 0.013\n  - about: allogrooming, males, Veh + Saline against 8-OH-DPAT + CNO\n    test: post hoc comparison\n    p: 0.967\n  - about: allogrooming, females, interaction\n    test: two-way ANOVA\n    statistic: F(1, 20) = 4.320; BF(incl) = 1.714\n    p: 0.051\n    n: 6 per group\n  - about: allogrooming, females, Veh + Saline against Veh + CNO\n    test: post hoc comparison\n    p: 0.024\n  - about: allogrooming, females, Veh + Saline against 8-OH-DPAT + CNO\n    test: post hoc comparison\n    p: 0.957\n  - about: sociability, males, interaction\n    test: two-way ANOVA\n    statistic: F(1, 16) = 12.622; BF(incl) = 10.906\n    p: 0.003\n    n: 5 per group\n  - about: sociability, males, Veh + Saline against Veh + CNO\n    test: post hoc comparison\n    p: 0.001\n    p_relation: \"<\"\n  - about: sociability, males, Veh + Saline against 8-OH-DPAT + CNO\n    test: post hoc comparison\n    p: 0.788\n  - about: sociability, females, interaction\n    test: two-way ANOVA\n    statistic: F(1, 20) = 5.437; BF(incl) = 2.347\n    p: 0.03\n    n: 6 per group\n  - about: sociability, females, Veh + Saline against Veh + CNO\n    test: post hoc comparison\n    p: 0.004\n  - about: sociability, females, Veh + Saline against 8-OH-DPAT + CNO\n    test: post hoc comparison\n    p: 0.702\n  expected:\n  - quantity: interaction F, allogrooming, males\n    value: 4.680\n    tolerance: 0.468\n  - quantity: interaction F, allogrooming, females\n    value: 4.320\n    tolerance: 0.432\n  - quantity: interaction F, sociability, males\n    value: 12.622\n    tolerance: 1.262\n  - quantity: interaction F, sociability, females\n    value: 5.437\n    tolerance: 0.544\n  criterion: Procedure PH per sex, under design readings A1 and A2. Reproduced when, under one\n    reading, for allogrooming and sociability in both sexes Veh + CNO is below Veh + Saline by Tukey\n    p < 0.05, 8-OH-DPAT + CNO does not differ from Veh + Saline, and the four F values are within\n    tolerance. The female allogrooming interaction was printed at p = 0.051, so the interaction is\n    not required to reach p < 0.05 there. Partially reproduced when the post hoc pattern holds for\n    one measure or one sex only, or an F is outside tolerance.\n- id: figs6-1ab-dpat-reduces-cno-impact\n  statement: The CNO-induced drop (Saline minus CNO) in allogrooming and in social preference ratio\n    is smaller with 8-OH-DPAT than with vehicle, in both sexes.\n  source: Results, 5-HT1A receptors are involved, paragraph 1; Figure 6 figure supplement 1A and 1B\n  quote: see also the comparison results of ‘Vehicle + Saline - Vehicle + CNO’ vs ‘8-OH-DPAT +\n    Saline - 8-OH-DPAT + CNO’\n  statistics:\n  - about: allogrooming, males\n    test: independent samples t-test\n    statistic: t(8) = 2.375; BF+0 = 3.750\n    p: 0.045\n    n: 5 per group\n  - about: allogrooming, females\n    test: independent samples t-test\n    statistic: t(10) = 2.639; BF+0 = 5.482\n    p: 0.025\n    n: 6 per group\n  - about: sociability, males\n    test: independent samples t-test\n    statistic: t(8) = 2.727; BF+0 = 5.368\n    p: 0.026\n    n: 5 per group\n  - about: sociability, females\n    test: independent samples t-test\n    statistic: t(10) = 2.273; BF+0 = 3.609\n    p: 0.046\n    n: 6 per group\n  expected:\n  - quantity: t, allogrooming, males\n    value: 2.375\n    tolerance: 0.238\n  - quantity: t, allogrooming, females\n    value: 2.639\n    tolerance: 0.264\n  - quantity: t, sociability, males\n    value: 2.727\n    tolerance: 0.273\n  - quantity: t, sociability, females\n    value: 2.273\n    tolerance: 0.227\n  criterion: Per sex and measure, an independent samples t-test (two-tailed, as the printed pairs\n    match) of the Saline minus CNO differences in the vehicle group against those in the 8-OH-DPAT\n    group (legend). How a difference is formed is open, following the design readings of procedure\n    PH; (D1) per animal, Saline value minus CNO value of the same animal (A2); (D2) if the dataset\n    gives only separate groups, row by row in the order the dataset lists them, which the paper does\n    not state and which is reported as an assumption. Reproduced when, under one reading, all four\n    tests have p < 0.05 with a smaller drop under 8-OH-DPAT and the t values are within tolerance;\n    partially reproduced when two or three are significant.\n- id: fig6fg-mdl-no-rescue\n  statement: Intra-ACC MDL 100907 (5-HT2A antagonist) does not prevent the reduction of allogrooming\n    or of the social preference ratio caused by chemogenetic inhibition of DR 5-HT neurons.\n  source: Results, 5-HT1A receptors are involved, paragraph 1; Figure 6F and 6G; Figure 6 figure\n    supplement 1C and 1D\n  quote: whereas MDL 100907 had no such effect\n  statistics:\n  - about: allogrooming, males, interaction\n    test: two-way ANOVA\n    statistic: F(1, 20) = 2.697\n    p: 0.116\n  - about: allogrooming, males, Veh + Saline against MDL 100907 + CNO\n    test: post hoc comparison\n    p: 0.001\n    p_relation: \"<\"\n  - about: allogrooming, females, interaction\n    test: two-way ANOVA\n    statistic: F(1, 20) = 1.554\n    p: 0.227\n  - about: sociability, males, interaction\n    test: two-way ANOVA\n    statistic: F(1, 20) = 0.316\n    p: 0.58\n  - about: sociability, males, Veh + Saline against MDL 100907 + CNO\n    test: post hoc comparison\n    p: 0.004\n  - about: sociability, females, interaction\n    test: two-way ANOVA\n    statistic: F(1, 20) = 0.071\n    p: 0.793\n  - about: sociability, females, Veh + Saline against MDL 100907 + CNO\n    test: post hoc comparison\n    p: 0.191\n  - about: difference test, allogrooming, males\n    test: independent samples t-test\n    statistic: t(10) = 1.935\n    p: 0.082\n  - about: difference test, allogrooming, females\n    test: independent samples t-test\n    statistic: t(10) = 1.092\n    p: 0.3\n  - about: difference test, sociability, males\n    test: independent samples t-test\n    statistic: t(10) = 0.481\n    p: 0.641\n  - about: difference test, sociability, females\n    test: independent samples t-test\n    statistic: t(10) = 0.295\n    p: 0.774\n  criterion: A claim of absence of a rescue, judged on the paper's tests, procedure PH (interaction)\n    and the Figure 6 figure supplement 1C and 1D difference t-tests, per sex and measure, under the\n    readings of fig6cd and figs6-1ab. Reproduced when neither the interaction nor the difference\n    test reaches p < 0.05 for either measure in either sex; not reproduced when any does. The CNO\n    effect itself (Veh + Saline against Veh + CNO) and the Veh + Saline against MDL 100907 + CNO\n    post hoc tests are reported; the female sociability post hoc against MDL 100907 + CNO was\n    printed at p = 0.191, which the paper does not discuss.\n- id: fig6eh-pharmacology-control-behaviours\n  statement: Neither the drugs nor the viruses have a detectable effect on time in the centre of the\n    open field, distance travelled, or selfgrooming in the 8-OH-DPAT and MDL 100907 experiments.\n  source: Results, 5-HT1A receptors are involved, paragraph 1; Figure 6E and 6H; Figure 6 figure\n    supplement 2\n  quote: Neither the drugs nor viruses had any detectable effect on the control behavior of\n    selfgrooming or behavioral performance in the open-field test\n  statistics:\n  - about: centre time, 8-OH-DPAT, males, interaction\n    test: two-way ANOVA\n    statistic: F(1, 16) = 0.003\n    p: 0.96\n  - about: centre time, MDL 100907, males, treatment 1\n    test: two-way ANOVA\n    statistic: F(1, 20) = 3.702\n    p: 0.069\n  - about: distance, MDL 100907, males, treatment 2\n    test: two-way ANOVA\n    statistic: F(1,20) = 3.562\n    p: 0.074\n  criterion: A claim of absence, judged on procedure PH (both main effects and the interaction) per\n    sex, drug and measure (centre time, Figure 6E and 6H; selfgrooming and distance, Figure 6 figure\n    supplement 2A to 2D), under readings A1 and A2. Reproduced when none of the 48 effects has\n    p < 0.05; not reproduced when any does, naming it.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/li-2021.yaml",
 "old_string": "  - about: females, time by group interaction\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 8) = 31.760; BF(incl) = 477.495\n  - about: females, Veh-after",
 "new_string": "  - about: females, time by group interaction (no p printed for the interaction; group effect shown)\n    test: two-way repeated measures ANOVA\n    statistic: interaction F(1, 8) = 31.760, BF(incl) = 477.495; group F(1, 8) = 32.819\n    p: 0.001\n    p_relation: \"<\"\n  - about: females, Veh-after"
}
```

```
The file claims/li-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/li-2021.yaml paper/10.7554-elife.67638.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Checker passes. One cleanup: the metergoline female entry should be labelled as the group effect, since the interaction's p isn't printed.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/li-2021.yaml",
 "old_string": "  - about: females, time by group interaction (no p printed for the interaction; group effect shown)\n    test: two-way repeated measures ANOVA\n    statistic: interaction F(1, 8) = 31.760, BF(incl) = 477.495; group F(1, 8) = 32.819",
 "new_string": "  - about: females, group main effect (the interaction, F(1, 8) = 31.760 with BF(incl) = 477.495,\n      is printed without a p)\n    test: two-way repeated measures ANOVA\n    statistic: F(1, 8) = 32.819; BF(incl) = 2.818"
}
```

```
The file claims/li-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/li-2021.yaml paper/10.7554-elife.67638.txt && python -c "
import yaml;d=yaml.safe_load(open('claims/li-2021.yaml'))['claims']
print('stats',sum(1 for c in d if c.get('statistics')),'crit',sum(1 for c in d if c.get('criterion')),'exp',sum(1 for c in d if c.get('expected')))" && git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/li-2021.yaml`. The checker reports 47 claims, 47 quotes, 169 statistical values and 0 problems. Nothing is committed.

**Text read.** The version of record from Europe PMC (PMC8213405, open-access JATS): Results, Discussion, Methods, the Key Resources Table, and the legends of Figures 1 to 6 and all 14 figure supplements. eLife has no separate supplementary text, so nothing the results rest on is missing. No PDF was supplied, so I did not see the figures.

**Code.** The only linked repository is the photometry software (ganenlife1980/MultiFiberPhotometry__MetLab, commit e89f3a6). It is a MATLAB program shipped as encrypted `.p` files, so its source can't be read and it settles no method detail.

**Claims.**
- **Count:** 47 claims, all with quotes. 41 have statistics, 47 have criteria and 26 have expected values.
- **Coverage:** the optogenetic, chemogenetic, photometry, metergoline, 8-OH-DPAT and MDL 100907 experiments, plus the histology and slice-recording checks. Every claim is `data: dataset`; the Dryad deposit is the per-figure source data.
- **Expected values:** the text prints no group means, so the expected values are the reported t and F statistics, with a tolerance of 10% of the printed value. Three histology claims use the paper's percentage lower bounds instead.

**Details the paper leaves open, with the readings named:**
- **Comparison group (Fig 1H, 2D):** the legends say "CHR2 vs eNPHR3.0" and "CHR2 vs CTR", but the panel titles say eNpHR3.0 and control. Readings: G1, eNpHR against mCherry control, which the panel titles and Methods support; G2, eNpHR against ChR2, as the Fig 1H legend says.
- **Three-chamber light off and on values:** the session runs OFF-ON-OFF-ON, and the paper doesn't say how one off and one on value are formed. Readings: E1, times summed over both epochs before the ratio; E2, the mean of the two epochs' ratios; E3, the first pair of epochs only.
- **Fig 6 design:** the ANOVA degrees of freedom fit four independent groups, but the supplement 1 difference t-tests need each animal tested with both saline and CNO. Readings: A1, between-subjects; A2, saline and CNO within animals. How the differences are formed follows: D1, per animal; D2, by row order, recorded as an assumption.
- **Photometry windows ("2/8 s"):** W1, 2 s before and 8 s after; W2, a window set by bout length; W3, the per-animal values the dataset holds, if any.
- **Tails of the end-of-bout photometry tests (Fig 4—S2, Fig 5—S1):** the legends say two-tailed, but the printed t and p pairs match one-tailed p. Both readings are named. The onset tests and the opto t-tests match two-tailed p, so I fixed those from the paper's own numbers.
- **Colocalisation rates:** C1, cells pooled across animals; C2, the mean of per-animal rates.
- **Sample-size mismatches:** Fig 2—S2 prints male df that fit n = 7, and Fig 5—S2 prints F(1, 8) though the legend says N = 6 per group. Readings: N1, fewer animals were analysed; N2, the df are misprinted.

**Apparent errors in the paper, recorded and kept out of the expected values:**
- Fig 1—S4B: the female t and p are copied from panel C and conflict with its Bayes factor.
- Fig 4G2: the male t equals the female t, but the p differs.
- Fig 4I2: the running statistics repeat the selfgrooming ones.
- Fig 1L: the female post hoc values repeat the male ones.
- Fig 1—S5: the female chasing tests print t(14) for a paired test of 8 animals.
- Fig 3: the interaction degrees of freedom are printed as (1, df) though three groups give 2.
- Fig 2—S1A: the female chasing test is significant (p = 0.028) although the text calls the activation result null. The claim records this as printed.

**Missing for some claims.** Four claims rest only on representative images or traces with no count or test: CTB labelling, the light responses in Fig 1E–F, the Gq/CNO trace in Fig 3D, and the bound-only histology rates. Their criteria say they can't be tested unless the dataset holds those recordings or counts.

## End of run

29 turns, 6 minutes, $2.45 at API prices, result: success.
