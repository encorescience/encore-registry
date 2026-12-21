# blakey-2025 · claims · run 50707582897

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/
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
 "file_path": "paper/10.1111-cdev.70020.txt",
 "offset": 30
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1111-cdev.70020.txt",
 "offset": 30,
 "limit": 250
}
```

Result: not kept, because it reads the paper's text.

**Agent**

I've read the main text, Methods and Results. Next I'll check the rest of the text file and the supplement.

**Agent calls Bash**

```bash
sed -n 280,300p paper/10.1111-cdev.70020.txt | cut -c1-200; grep -n -i "github\|osf.io\|code\|supplement\|Table S\|Figure S" paper/10.1111-cdev.70020.txt | cut -c1-200 | head -30; cd paper && python -c "
import zipfile,re
z=zipfile.ZipFile('10.1111-cdev.70020.supp-CDEV-96-2047-s001.docx')
x=z.read('word/document.xml').decode()
x=re.sub(r'</w:p>','\n',x); x=re.sub(r'</w:tc>','\t',x); x=re.sub(r'<[^>]+>','',x)
open('$TMPDIR/supp.txt','w').write(x)
print(len(x.splitlines()))
"
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement is already in the text file. Reading it now.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1111-cdev.70020.txt",
 "offset": 286,
 "limit": 330
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 600,1793p 10.1111-cdev.70020.txt | awk 'length($0)>60{print "\n" $0; next}{printf "%s | ", $0}'
```

```
Demonstration Phase | Evidence Following | Table S3A | 
Results of the full GLMM investigating the probability to follow the evidence (estimates, together with standard errors, confidence limits, significance tests, as well as minimum and maximum of estimates obtained after dropping individuals one at a time).
 | Estimate | SE | lwr CI | upr CI | Chisq | Df | P | min | max | Full null model comparison |  | 59.717 | 11 | < 0.001 |  | (Intercept) | 2.432 | 0.216 | 2.037 | 2.889 | (1) | (1) | (1) | 2.224 | 2.588 | Informant Unreliable | -0.115 | 0.198 | -0.473 | 0.242 | (1) | (1) | (1) | -0.242 | -0.012 | Species Children | -1.332 | 0.261 | -1.834 | -0.878 | (1) | (1) | (1) | -1.565 | -1.127 | Species Pig | -2.003 | 0.231 | -2.478 | -1.560 |  | -2.238 | -1.814 | Action | -0.297 | 0.202 | -0.700 | 0.124 | (1) | (1) | (1) | -0.498 | -0.187 | Action Side Right | -0.227 | 0.262 | -0.738 | 0.300 | 0.752 | 1 | 0.386 | -0.539 | -0.111 | Informant Unreliable * Species Children | 0.434 | 0.258 | -0.045 | 0.909 | (1) | (1) | (1) | 0.279 | 0.578 | Informant Unreliable * Species Pig | 0.014 | 0.270 | -0.514 | 0.522 |  | -0.140 | 0.111 | Informant Unreliable * Action | 0.001 | 0.259 | -0.531 | 0.513 | (1) | (1) | (1) | -0.139 | 0.193 | Species Children * Action | -0.867 | 0.271 | -1.421 | -0.380 | (1) | (1) | (1) | -1.072 | -0.766 | Species Pig * Action | -0.118 | 0.286 | -0.677 | 0.448 |  | -0.275 | 0.196 | Informant Unreliable * Species Children * Action | -0.103 | 0.345 | -0.785 | 0.585 | 1.335 | 2 | 0.513 | -0.212 | 0.035 | Informant Unreliable * Species Pig * Action | 0.293 | 0.360 | -0.402 | 1.008 |  | -0.003 | 0.512 | (1) not shown due to very limited interpretability |  | Figure S2 | 
Predicted probability of each species to follow the evidence of the Reliable and Unreliable informants over the different actions.

Note. Confidence level used: 0.95. Results are averaged over levels of action side. The depicted three-way interaction is not significant.
 | Table S3B | 
Results
[... 34 more lines not kept]
```

**Agent**

Main text and supplement are both present. The paper links its code to the same OSF project, so I'll list that project's files and read only the code.

**Agent calls Bash**

```bash
curl -s "https://api.osf.io/v2/nodes/qr6ne/" | python -c "import json,sys;d=json.load(sys.stdin)['data']['attributes'];print(d['title']);print(d['description'])"; curl -s "https://api.osf.io/v2/nodes/qr6ne/files/osfstorage/?page[size]=100" | python -c "
import json,sys
for f in json.load(sys.stdin)['data']: a=f['attributes'];print(a['kind'],a['name'],a.get('size'),f['links'].get('download',''), f['relationships']['files']['links']['related']['href'] if a['kind']=='folder' else '')"; curl -s "https://api.osf.io/v2/nodes/qr6ne/children/" | python -c "import json,sys;[print(c['id'],c['attributes']['title']) for c in json.load(sys.stdin)['data']]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sS -o /dev/null -w "%{http_code}\n" "https://api.osf.io/v2/nodes/qr6ne/"; ls ..; grep -rl "qr6ne" ../papers ../targets* 2>/dev/null | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat ../papers/datasets/blakey-2025.yaml ../papers/match/osf-qr6ne.yaml; python -c "
import json;d=json.load(open('../targets/osf.json'))
L=d if isinstance(d,list) else d.get('targets',d)
for t in (L if isinstance(L,list) else L.values()):
  if 'qr6ne' in json.dumps(t): print(json.dumps(t,indent=1)[:2000])"
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1111/cdev.70020
title: Nonverbal Rationality? 2-Year-Old Children, Dogs, and Pigs Show Unselective Responses to Unreliability
  but to Different Degrees
datasets:
- archive: osf
  id: qr6ne
  relation: primary
# Whether each paper OSF:qr6ne names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: osf
  id: qr6ne
date: '2026-12-21'
papers:
- doi: 10.1111/cdev.70020
  relation: given
  checks:
    text: true
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;d=json.load(open('../targets/osf.json'))
L=d if isinstance(d,list) else d.get('targets',d)
for t in (L if isinstance(L,list) else L.values()):
  if t.get('id')=='qr6ne':
    for f in t['files']: print(f['path'],f['size'],f['modified'][:10],f['download'])"
```

```
Materials/Video coding materials/Video_coding_definitions_children.docx 15689909 2023-10-26 https://osf.io/download/5t8fm/
Materials/Video coding materials/Video_coding_definitions_dogs+pigs.docx 70692343 2023-10-26 https://osf.io/download/qxfv5/
Materials/Task code/ARED_dogs+pigs_v7.4.py 219566 2023-10-26 https://osf.io/download/653a2e25164d321315a5da7e/
Materials/Task code/ARED_children_v6.py 193665 2023-10-26 https://osf.io/download/653a2e2513d27b135b94c77a/
Materials/Task code/Stim_images/box.png 5563 2023-10-26 https://osf.io/download/rsgh7/
Materials/Supplementary Information/accepted_Supplementary_Information.docx 854911 2025-08-01 https://osf.io/download/zpdxs/
Data/combined_kids_dogs_pigs_data.csv 4340443 2023-10-26 https://osf.io/download/3jfrb/
Data/ARED_kids+dogs+pigs_data_dictionary.csv 20335 2023-10-26 https://osf.io/download/qv5dn/
Analysis/ARED_analysis_kids_dogs_pigs_MODELS_OSF.R 112827 2025-03-05 https://osf.io/download/z9wth/
Analysis/ARED_analysis_kids_dogs_pigs_MODELS_OSF.RData 72280990 2023-12-20 https://osf.io/download/276w8/
```

**Agent**

The OSF archive holds an analysis script (`Analysis/ARED_analysis_kids_dogs_pigs_MODELS_OSF.R`). I'll download only that script. I won't open the CSV, the data dictionary or the RData.

**Agent calls Bash**

```bash
curl -sSL -o $TMPDIR/ared.R -w "%{http_code} %{size_download}\n" https://osf.io/download/z9wth/; head -c 300 $TMPDIR/ared.R; echo; wc -l $TMPDIR/ared.R
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sha256sum $TMPDIR/ared.R; grep -v "^\s*$" $TMPDIR/ared.R | sed -n 1,400p
```

```
9ddc9a76bb886987148dbb21eb7f0504351e0828e1dbb05634896ad832dc2e29  /tmp/claude-1001/ared.R
#### ARED Empirical Study 1 - Belief revision in kids, dogs & pigs ####
# script prepared by K Blakey & A Veit, with assistance from R Folkertsma
# Packages & Functions----
library(tidyverse)
library(lme4)
library(glmmTMB)
rm(list=ls())
#Set working directory to active file path
setwd(dirname(rstudioapi::getActiveDocumentContext()$path))
getwd()
# source("functions/drop1p.r")
# source("functions/axis_with_date.r")
# source("functions/boot_clmm.r")
# source("functions/boot_glmm.r")
# source("functions/boot_glmmTMB.r")
# source("functions/clmm_stab.r")
# source("functions/diagnostic_fcns.r")
# source("functions/draw.2.w.int.bw.1.cov.and.1.fac.r")
# source("functions/glmm_stability.r")
[... 381 more lines not kept]
```

**Agent**

The script answers several method questions. For example, the post hoc slopes and the 90.9%/57.6% values come from the full model, not the final one. Reading on.

**Agent calls Bash**

```bash
grep -v "^\s*$" $TMPDIR/ared.R | sed -n 400,900p
```

```
# human   0.483 0.0519 Inf     0.383     0.584
# pig     0.499 0.0542 Inf     0.394     0.604
# 
# Results are averaged over the levels of: informant_role, action.side 
# Confidence level used: 0.95 
# Intervals are back-transformed from the logit scale 
# 
# $contrasts
# action_num = -1:
#   contrast    odds.ratio    SE  df null z.ratio p.value
# dog / human      1.216 0.374 Inf    1   0.636  0.8002
# dog / pig        7.566 2.121 Inf    1   7.218  <.0001
# human / pig      6.221 1.989 Inf    1   5.716  <.0001
# 
# action_num = 0:
#   contrast    odds.ratio    SE  df null z.ratio p.value
# dog / human      3.048 0.736 Inf    1   4.613  <.0001
# dog / pig        7.357 1.533 Inf    1   9.577  <.0001
# human / pig      2.414 0.609 Inf    1   3.491  0.0014
# 
[... 481 more lines not kept]
```

**Agent calls Bash**

```bash
grep -v "^\s*$" $TMPDIR/ared.R | sed -n 900,1500p | grep -v "^#   \|^# [a-z.A-Z:_]* *-\?[0-9]" | head -400
```

```
data=hes.data, REML=F)
summary(full.hes2)$varcor
#Issues with extreme correlations?
full.hes2.wpc1 <- lme4::lmer(log_hes_len ~ 
                               informant_role * species * action_num + #test predictors
                               action.side + peeked + #control fixed effects
                               (1 + informant_role.Unreliable*(species.pig+species.human)*action_num + action.side.Right + peeked.peeking || colour.dyad) +
                               (1 + informant_role.Unreliable*action_num + action.side.Right | runID),
                             data=hes.data, REML=F)
summary(full.hes2.wpc1)$varcor
full.hes2.wpc2 <- lme4::lmer(log_hes_len ~ 
                               informant_role * species * action_num + #test predictors
                               action.side + peeked + #control fixed effects
                               (1 + informant_role.Unreliable*(species.pig+species.human)*action_num + action.side.Right + peeked.peeking | colour.dyad) +
                               (1 + informant_role.Unreliable*action_num + action.side.Right || runID),
                             data=hes.data, REML=F)
full.hes2.woc <- lme4::lmer(log_hes_len ~ 
                              informant_role * species * action_num + #test predictors
                              action.side + peeked + #control fixed effects
                              (1 + informant_role.Unreliable*(species.pig+species.human)*action_num + action.side.Right + peeked.peeking || colour.dyad) +
[... 338 more lines not kept]
```

**Agent calls Bash**

```bash
grep -v "^\s*$" $TMPDIR/ared.R | sed -n 1500,2100p | grep -v "^#   \|^# [a-z.A-Z:_]* *-\?[0-9]" | grep -v "theme\|scale_\|ggsave\|labs(\|geom_" | head -300; grep -n "ared.c1\|log_hes_len <-\|ared.c1 <-" $TMPDIR/ared.R | head
```

```
as.character(transfer$informant_chosen[transfer$transfer.task=="Pointing"])
# B - informant choice (kids) and 1st approach (dogs & pigs)
transfer$preferred_informant <- 
  ifelse((transfer$species=="human" & transfer$transfer.task=="Begging"),
         as.character(transfer$informant_chosen), 
         ifelse((transfer$species!="human" & transfer$transfer.task=="Begging"),
                as.character(transfer$approach.1.informant), transfer$preferred_informant))
# U - greater proximity or eye gaze (kids) and 1st contact (dogs & pigs)
transfer$preferred_informant <- 
  ifelse((transfer$species=="human" & transfer$transfer.task=="Unsolvable"),
         as.character(transfer$preferred_informant_KB), 
         ifelse((transfer$species!="human" & transfer$transfer.task=="Unsolvable"),
                as.character(transfer$contact.1.informant), transfer$preferred_informant))
transfer$preferred_informant <- as.factor(transfer$preferred_informant)
transfer$preferred_informant <- factor(transfer$preferred_informant, levels = c("Unreliable", "Reliable B"))
# check data
table(transfer$preferred_informant_KB)
# Unreliable Reliable B 
table(transfer$preferred_informant)
# Unreliable Reliable B 
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "summarySE\|0.4978\|49.78\|tres\[\|anova(null.hes\|anova(full.hes2.reml)\|anova(full.hes1.2.wpc1.reml)\|anova(red2.hes1\|anova(null.pi.rc\|peeked==\|table(.*peek\|ared.c1" $TMPDIR/ared.R
```

```
113:table(is.na(ared$peeked), ared$species) 
979:ared$peeked[ared$peeked==1] <- "peeking"
980:ared$peeked[ared$peeked==0] <- "no peeking"
982:table(is.na(ared$peeked))
1003:                   action.side + peeked", re="(1|runID)+(1|colour.dyad)", data=ared.c1)
1117:as.data.frame(anova(null.hes2, full.hes2, test="Chisq"))
1170:anova(full.hes2.reml)
1241:first_exposures$peeked[first_exposures$peeked==1] <- "peeking"
1242:first_exposures$peeked[first_exposures$peeked==0] <- "no peeking"
1348:as.data.frame(anova(null.hes1.2.wpc1, full.hes1.2.wpc1, test="Chisq"))
1400:anova(full.hes1.2.wpc1.reml)
1502:anova(red2.hes1.2.wpc1.reml)
1887:as.data.frame(anova(null.pi.rc, full.pi.rc, test="Chisq"))
1933:Rmisc::summarySE(tdata, measurevar = "preferred_informant_bin")
1934:Rmisc::summarySE(tdata, measurevar = "preferred_informant_bin", groupvars = c("species", "task_count"))
1935:tres <- Rmisc::summarySE(tdata, measurevar = "preferred_informant_bin", groupvars = c("runID"))
1936:mean(tres[,3]) # mean preference for RB, controlled for runID
1937:mean(tres[,4]) # sd for mean of pref for RB
1938:tres[tres$preferred_informant_bin>0.8,]
1939:tres[tres$preferred_informant_bin<0.2,]
```

**Agent calls Bash**

```bash
sed -n 1115,1125p $TMPDIR/ared.R; sed -n 1168,1195p $TMPDIR/ared.R; sed -n 1346,1352p $TMPDIR/ared.R; sed -n 1398,1420p $TMPDIR/ared.R; sed -n 1500,1515p $TMPDIR/ared.R; sed -n 1885,1905p $TMPDIR/ared.R; sed -n 1930,1975p $TMPDIR/ared.R
```

```
data=hes.data, REML=F)
#Full-null to test for effect of test predictors:
as.data.frame(anova(null.hes2, full.hes2, test="Chisq"))
#           npar      AIC      BIC    logLik deviance    Chisq Df Pr(>Chisq)
# null.hes2  124 5203.603 5947.729 -2477.801 4955.603       NA NA         NA
# full.hes2  135 5206.119 6016.257 -2468.060 4936.119 19.48377 11 0.05294344

## coefficients
round(summary(full.hes2)$coefficients,4)
#                                                  Estimate Std. Error t value
# (Intercept)                                        1.2378     0.0851 14.5437
                                 data=hes.data, REML=T, control=contr.l)
# boundary (singular) fit: see help('isSingular')
anova(full.hes2.reml)
# Type III Analysis of Variance Table with Satterthwaite's method
#                                    Sum Sq Mean Sq NumDF  DenDF F value   Pr(>F)   
# informant_role                     0.1175  0.1175     1 6.0381  0.4470 0.528490   
# species                            8.7132  4.3566     2 5.7532 16.5741 0.004095 **
# action_num                         1.2333  1.2333     1 5.9958  4.6919 0.073490 . 
# action.side                        0.0018  0.0018     1 5.1932  0.0068 0.937173   
[... 132 more lines not kept]
```

**Agent**

I have what I need from the paper, the supplement and the script. Before writing, I'll check the schema and the checker's expectations.

**Agent calls Bash**

```bash
cd ..; ls schemas; sed -n 1,60p tools/claims_check.py; python - <<'E'
a=[7.5,8.9,6.7,6.7,7.5,6.7,6.7,7.6,6.7,7.7,7.6,6.9,7.7,6.9,7.7,6.9,7.7,6.9,7.7,7.8,7.7]
import statistics as s;print(len(a),round(s.mean(a),2),round(s.stdev(a),2))
print(343/689, 162+91+90, 326+179+184)
E
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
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
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"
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
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1)[:5000]); print([k for k in s['properties']])"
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

Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/blakey-2025.yaml",
 "content": "# Claims for Blakey, Rafetseder, Melis, Veit & Viranyi (2025), Child Development,\n# doi:10.1111/cdev.70020, tested on OSF:qr6ne.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-21,\n# protocol pilot-20 as stated in docs/protocol.md.\n#\n# Text read: the version of record, open access, from Europe PMC (PMC12598444, JATS), with its\n# Supporting Information (Data S1, cdev70020-sup-0001-supinfo.docx: supplementary methods, Tables\n# S1 to S7, legends of Figures S1 to S6), both in paper/10.1111-cdev.70020.txt. Figures 1 and 2\n# are drawings of the setup; Figures 3 and 4 and S2 to S6 are model predictions whose values are\n# printed only in the code.\n#\n# Code read: the paper's analysis script on OSF:qr6ne, Analysis/ARED_analysis_kids_dogs_pigs_MODELS_OSF.R\n# (OSF file z9wth, modified 2025-03-05, sha256 9ddc9a76bb886987148dbb21eb7f0504351e0828e1dbb05634896ad832dc2e29).\n# OSF has no commits; the file is pinned by its hash. It fits every model of the paper (lme4 glmer\n# and lmerTest lmer, bobyqa, 2e5 evaluations), prints their outputs as comments, and draws the\n# figures. It starts from the deposited workspace ARED_analysis_kids_dogs_pigs_MODELS_OSF.RData:\n# the data objects ared (included subjects, Demonstration trials with the Reliable and Unreliable\n# informants), first_exposures (first trial with each informant in each action), ared.c1 (the\n# latency data) and aredt (Transfer trials) are built before the script and are not made in it.\n# It calls helper functions of R. Mundry (fe.re.tab, drop1p, glmm.model.stab, boot.glmm.pred) that\n# are not in the deposit. The task code (PsychoPy, Materials/Task code) was not needed.\n# The dataset was not opened. Its title is \"Assessing reflective belief revision in children,\n# dogs and pigs\"; its file list names one combined trial table for the three species, a data\n# dictionary, the R script and workspace, the task code, and the video coding definitions.\n#\n# Data the paper used. Subjects who met the inclusion criterion (followed the Demonstrator in at\n# least three of the first four crouching trials): 36 children aged 25 to 36 months (Scotland,\n# 2022 to 2023), 39 companion dogs (Vienna, 2022) and 21 Kune Kune pigs (Haidlhof, 2022); the\n# code's descriptives list 43 children, 54 dogs and 35 pigs in the data before that criterion.\n# One session per subject. Demonstration phase, 44 trials in fixed order (Table 1): crouching,\n# lifting and sound actions, each opened by the Demonstrator (not analysed), then 6 Reliable and\n# 6 Unreliable trials for crouching and lifting (Reliable 4, Unreliable 6, Reliable 2) and 4 and 4\n# for sound (Unreliable first). The Reliable informant's action always indicated the reward; the\n# Unreliable informant's did so in 50% of trials, and its first trial in each action misled.\n# Variables per trial, as the paper and code name them: subject (runID), species, informant role,\n# action (coded -1 crouching, 0 lifting, 1 sound), action side, choice (left, right, none),\n# evidence following (follow_cue), choice latency (log, log_hes_len), peeking, colour dyad of the\n# informants (6 levels). Transfer phase: Screen Choice (4 trials, 2 for children), Pointing (2),\n# Begging (2), Unsolvable (1, after 3 solvable), with the preferred informant per trial.\n#\n# Method fixed here from the paper and its code, for all model claims: the random effects are\n# those of the code, a random intercept and slopes for subject and for colour dyad, with the\n# correlations removed where the code removes them (evidence following, all trials: removed for\n# colour dyad only; first trials: removed for both; latency, all trials: all correlations kept;\n# latency, first trials: removed for colour dyad only; Transfer: removed for colour dyad only).\n# Dummy variables in the random slopes are centred; action enters as a number -1, 0, 1. Effects in\n# GLMMs are tested by likelihood ratio tests of nested models; in LMMs by F tests with the\n# Satterthwaite approximation on a REML fit, while the full against null comparison of LMMs uses\n# ML fits (REML=F in the code). Where these structures fail to converge on refitting, the author\n# reduces them as the Methods say (removing correlations estimated near one) and records it.\nschema_version: 2\npaper: doi:10.1111/cdev.70020\nclaims:\n- id: sample-inclusion\n  statement: After exclusions the analysed samples were 36 children, 39 dogs and 21 pigs; 7\n    children, 15 dogs and 14 pigs were excluded for not reaching the evidence following\n    criterion.\n  source: Method, Subjects, paragraphs 1 and 2; Method, Procedure, paragraph 1\n  quote: The final child sample included 36 children aged 25 to 36 months ... not reaching the\n    criterion of evidence following (children n = 7, dogs n = 15, pigs n = 14, see Procedure)\n  expected:\n  - quantity: children included\n    value: 36\n    tolerance: 0\n  - quantity: dogs included\n    value: 39\n    tolerance: 0\n  - quantity: pigs included\n    value: 21\n    tolerance: 0\n  - quantity: children failing the evidence following criterion\n    value: 7\n    tolerance: 0\n  - quantity: dogs failing the evidence following criterion\n    value: 15\n    tolerance: 0\n  - quantity: pigs failing the evidence following criterion\n    value: 14\n    tolerance: 0\n  criterion: Counts of subjects are exact, so the tolerance is zero. The criterion is the one the\n    Procedure states, following the evidence in at least three of the first four crouching\n    trials with the Demonstrator (the code reads it from a per-subject flag, c4follow, and its\n    descriptives show 43 children, 54 dogs and 35 pigs before it). Reproduced when the counts\n    of subjects meeting and failing it match for all three species, computed from the trials\n    where the flag is not usable. The children excluded for other reasons (losing interest,\n    errors, task interference) are not expected in the data; their absence is not a failure.\n- id: sample-demographics\n  statement: Included children were 13 girls with mean age 30.4 months (SD 3.6); dogs were 18\n    females with mean age 6.2 years (SD 3, range 1.2 to 12.1); pigs were 9 females with mean\n    age 7.3 years (SD 0.6, range 6.7 to 8.9).\n  source: Method, Subjects, paragraph 1; Supporting Information, Tables S1 and S2\n  quote: The final child sample included 36 children aged 25 to 36 months (13 females; M age =\n    30.4 months, SD = 3.6 months)\n  expected:\n  - quantity: female children\n    value: 13\n    tolerance: 0\n  - quantity: children mean age\n    value: 30.4\n    tolerance: 3.04\n    unit: months\n  - quantity: female dogs\n    value: 18\n    tolerance: 0\n  - quantity: dogs mean age\n    value: 6.2\n    tolerance: 0.62\n    unit: years\n  - quantity: female pigs\n    value: 9\n    tolerance: 0\n  - quantity: pigs mean age\n    value: 7.3\n    tolerance: 0.73\n    unit: years\n  criterion: Counts are exact; ages use the default 10%. Ages of dogs and pigs are listed per\n    subject in Tables S1 and S2, so they can be checked against the dataset's subject records\n    where it holds them. Reproduced when every value present in the dataset matches; claims on\n    values the dataset does not hold are reported as not testable.\n- id: follow-full-null\n  statement: In the Demonstration phase, the GLMM of evidence following with informant, species,\n    action and their interactions fits significantly better than the null model without them.\n  source: Results, Demonstration Phase, Evidence Following, paragraph 1; Table S3A\n  quote: The full model was significantly better than the null equivalent that removed only the\n    variables of interest and had the same random effect structure ( χ 2 (11) = 59.72, p < 0.001)\n  statistics:\n  - test: likelihood ratio test, full against null GLMM\n    statistic: χ2(11) = 59.72\n    p: 0.001\n    p_relation: \"<\"\n    n: 36 children, 39 dogs, 21 pigs\n  expected:\n  - quantity: likelihood ratio chi-square, full against null\n    value: 59.72\n    tolerance: 5.97\n  criterion: Binomial GLMM (logit) of follow_cue on informant x species x action (numeric -1, 0,\n    1) plus action side, over all Reliable and Unreliable Demonstration trials of included\n    subjects, trials without a choice set to missing (code); random effects as in the opening\n    comment (code, full.cue2.wpc); null model keeps action side and the same random effects.\n    Reproduced when the chi-square on 11 df is within tolerance and p < 0.001.\n- id: follow-no-informant-effect\n  statement: Evidence following did not differ between the Reliable and Unreliable informants;\n    there was no three-way interaction of informant, action and species, no two-way interaction\n    involving informant, and no main effect of informant.\n  source: Results, Demonstration Phase, Evidence Following, paragraph 1; Tables S3A, S3B, S3C\n  quote: There was no evidence of a three‐way interaction between informant, action, and species,\n    and comparison with a reduced model without the interaction showed no significant difference\n    ( χ 2 (2) = 1.33, p = 0.513). Examination of all two‐way interactions revealed a significant\n    interaction between species and action ( χ 2 (2) = 14.77, p = 0.001), but none involving the\n    informant ( p ≥ 0.121)\n  statistics:\n  - about: informant x species x action\n    test: likelihood ratio test\n    statistic: χ2(2) = 1.33\n    p: 0.513\n  - about: informant x species, in the model without the three-way interaction\n    test: likelihood ratio test\n    statistic: χ2(2) = 4.218\n    p: 0.121\n  - about: informant x action, in the model without the three-way interaction\n    test: likelihood ratio test\n    statistic: χ2(1) = 0.142\n    p: 0.706\n  - about: informant main effect, final model\n    test: likelihood ratio test\n    statistic: χ2(1) = 0.177\n    p: 0.674\n  criterion: A claim of absence, judged on the paper's tests. Each term is tested by dropping it\n    from the model and a likelihood ratio test (Methods; code drop1p), in the sequence of Tables\n    S3A to S3C, the full model, then the model without the three-way term, then the model with\n    informant as a main effect only plus species x action. Reproduced when none of these four\n    tests has p < 0.05; not reproduced when any does. The estimates of the informant terms and\n    their bootstrap intervals are reported either way.\n  depends_on:\n  - follow-full-null\n- id: follow-species-action-interaction\n  statement: The decline of evidence following across actions differed between species (species\n    x action interaction).\n  source: Results, Demonstration Phase, Evidence Following, paragraph 1; Tables S3B and S3C\n  quote: The final model showed a significant interaction between species and action ( χ 2 (2) =\n    14.64, p = 0.001)\n  statistics:\n  - about: model without the three-way interaction\n    test: likelihood ratio test\n    statistic: χ2(2) = 14.77\n    p: 0.001\n  - about: final model\n    test: likelihood ratio test\n    statistic: χ2(2) = 14.64\n    p: 0.001\n  expected:\n  - quantity: chi-square, species x action, model without three-way term\n    value: 14.77\n    tolerance: 1.48\n  - quantity: chi-square, species x action, final model\n    value: 14.64\n    tolerance: 1.46\n  criterion: Tests by dropping the term, as in follow-no-informant-effect. Reproduced when both\n    chi-squares are within tolerance and p < 0.01.\n  depends_on:\n  - follow-full-null\n- id: follow-decline-per-species\n  statement: Evidence following declined across actions in children (b = -1.22) and dogs (b =\n    -0.30), significantly, and in pigs (b = -0.27) marginally (p = 0.053).\n  source: Results, Demonstration Phase, Evidence Following, paragraph 1; Figure 3\n  quote: Post hoc analyses showed a reduction in evidence following across actions that was\n    significant in children ( b = −1.22, SE = 0.14, z = −8.74, p < 0.001) and dogs ( b = −0.30,\n    SE = 0.14, z = −2.13, p = 0.033), and marginally significant in pigs ( b = −0.27, SE = 0.14,\n    z = −1.93, p = 0.053)\n  statistics:\n  - about: children slope\n    test: post hoc trend (emtrends)\n    statistic: z = -8.74\n    p: 0.001\n    p_relation: \"<\"\n  - about: dogs slope\n    test: post hoc trend (emtrends)\n    statistic: z = -2.13\n    p: 0.033\n  - about: pigs slope\n    test: post hoc trend (emtrends)\n    statistic: z = -1.93\n    p: 0.053\n  expected:\n  - quantity: children slope over action (logit)\n    value: -1.22\n    tolerance: 0.14\n  - quantity: dogs slope over action (logit)\n    value: -0.30\n    tolerance: 0.14\n  - quantity: pigs slope over action (logit)\n    value: -0.27\n    tolerance: 0.14\n  criterion: Tolerance is the paper's stated SE of each slope. The slopes are emtrends of action\n    per species, averaged over informant and action side. The Methods name emtrends but not the\n    model it is applied to; the Results text places it after the final model, while the code\n    applies it to the full model with the three-way interaction (full.cue2.wpc), and its printed\n    output (-1.215, -0.297, -0.269) is the reported one. Main reading, the full model (code);\n    variant, the final reduced model (Table S3C). Reproduced when, under the main reading, the\n    three slopes are within tolerance, children and dogs have p < 0.05 and pigs have a negative\n    slope with 0.05 <= p < 0.10 or p < 0.05; the variant is reported.\n  depends_on:\n  - follow-species-action-interaction\n- id: follow-decline-species-contrasts\n  statement: Children's decline in evidence following was stronger than that of dogs and of\n    pigs; dogs and pigs did not differ in their decline.\n  source: Results, Demonstration Phase, Evidence Following, paragraph 1; Figure 3\n  quote: The post hoc species comparisons with regard to their change of evidence following over\n    the course of the three actions revealed significant differences between children and dogs\n    ( b = 0.92, SE = 0.19, z = 4.90, p < 0.001), and children and pigs ( b = −0.95, SE = 0.19, z\n    = −4.94, p < 0.001), with a stronger decrease in evidence following in children compared to\n    both dogs and pigs ... We found no significant difference between dogs and pigs in their\n    change of evidence following across actions ( b = −0.03, SE = 0.19, z = −0.15, p = 0.988)\n  statistics:\n  - about: dogs minus children slope\n    test: post hoc pairwise comparison of trends, Tukey adjusted\n    statistic: z = 4.90\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Tukey\n  - about: children minus pigs slope\n    test: post hoc pairwise comparison of trends, Tukey adjusted\n    statistic: z = -4.94\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Tukey\n  - about: dogs minus pigs slope\n    test: post hoc pairwise comparison of trends, Tukey adjusted\n    statistic: z = -0.15\n    p: 0.988\n    corrected: Tukey\n  expected:\n  - quantity: dogs minus children slope difference\n    value: 0.92\n    tolerance: 0.19\n  - quantity: children minus pigs slope difference\n    value: -0.95\n    tolerance: 0.19\n  - quantity: dogs minus pigs slope difference\n    value: -0.03\n    tolerance: 0.19\n  criterion: Tolerance is the paper's stated SE. Pairwise contrasts of the emtrends slopes with\n    Tukey adjustment for three comparisons (code, full.cue2.wpc; the Methods name emtrends but\n    not the adjustment). Signs follow the code's contrasts (dog - human, human - pig, dog - pig).\n    Reproduced when the three differences are within tolerance, the two children contrasts have\n    p < 0.05 and the dogs and pigs contrast does not. The same readings of the model as in\n    follow-decline-per-species apply; the final-model variant is reported.\n  depends_on:\n  - follow-decline-per-species\n- id: follow-dogs-pigs-level\n  statement: Dogs and pigs differed in their average estimated probability to follow the\n    evidence, 90.9% in dogs and 57.6% in pigs.\n  source: Results, Demonstration Phase, Evidence Following, paragraph 1\n  quote: However, dogs and pigs differed considerably in their average estimated probability to\n    follow the evidence, 90.9% ± 1.3% in dogs and 57.6% ± 4.0% in pigs (mean ± SE)\n  expected:\n  - quantity: dogs estimated probability to follow the evidence\n    value: 0.909\n    tolerance: 0.013\n  - quantity: pigs estimated probability to follow the evidence\n    value: 0.576\n    tolerance: 0.040\n  criterion: Tolerance is the paper's stated SE. Estimated marginal means on the response scale\n    per species, averaged over informant and action side, at the mean of action, from the full\n    model (code, emmeans(full.cue2.wpc, ~ species, type = \"response\"), printed 0.909 and 0.576).\n    The paper reports no test of this difference; the code's Tukey contrast is shown. Reproduced\n    when both values are within tolerance. The final model's values are a variant.\n  depends_on:\n  - follow-full-null\n- id: follow-sound-chance\n  statement: By the sound action children and pigs no longer followed the evidence above\n    chance, while dogs still followed it in over 75% of sound trials.\n  source: Discussion, paragraphs 3 and 4; Figure 3\n  quote: If subjects had generalized to such an undermining defeater, we would expect them to stop\n    relying on the informants' indications, meaning that following the evidence would no longer\n    be different from chance. Indeed, this is what we found in both children and pigs ... they\n    still followed the evidence in over 75% of sound trials\n  criterion: The paper reads this from Figure 3, the full model's predicted probabilities per\n    species and action with 95% confidence intervals, averaged over informant and action side\n    (code, emmeans(full.cue2.wpc, ~ species | action_num) at action 1). \"No longer different\n    from chance\" is read as the 95% interval at sound containing 0.5. \"Over 75% of sound trials\"\n    for dogs can be read as (a) the model's predicted probability at sound, or (b) the raw\n    proportion of dogs' Reliable and Unreliable sound trials with a choice in which they\n    followed. Reproduced when the children's and pigs' intervals at sound contain 0.5, the dogs'\n    does not, and the dogs' value exceeds 0.75 under one reading; both readings are shown.\n  depends_on:\n  - follow-full-null\n- id: first-follow-full-null\n  statement: For the first trial with each informant in each action, the GLMM of evidence\n    following with informant, species and action fits significantly better than its null.\n  source: Results, Demonstration Phase, Evidence Following, First Trials, paragraph 1; Table S4A\n  quote: When the full model was compared to the null equivalent model, we found a significant\n    difference ( χ 2 (11) = 33.45, p < 0.001)\n  statistics:\n  - test: likelihood ratio test, full against null GLMM\n    statistic: χ2(11) = 33.45\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: likelihood ratio chi-square, full against null, first trials\n    value: 33.45\n    tolerance: 3.35\n  criterion: As in follow-full-null, on the first trial with each informant in each action (six\n    trials per subject; the code's model data have 548 rows), with all correlations among random\n    effects removed (code, full.cue1.2.woc). Which trial is first is not built in the code (the\n    object first_exposures comes from the workspace); the reading is the first Reliable and the\n    first Unreliable trial of crouching, lifting and sound in the fixed order of Table 1, and the\n    workspace object, if the dataset holds it, is used to check it. Reproduced when the\n    chi-square is within tolerance and p < 0.001.\n- id: first-follow-no-informant-effect\n  statement: In the first trials there were no significant interactions and no main effect of\n    informant on evidence following.\n  source: Results, Demonstration Phase, Evidence Following, First Trials, paragraph 1; Tables S4A,\n    S4B, S4C\n  quote: The model results showed no significant effects for any of the possible interactions ...\n    There were again no significant interactions or main effects involving informant\n  statistics:\n  - about: informant x species x action\n    test: likelihood ratio test\n    statistic: χ2(2) = 1.558\n    p: 0.459\n  - about: informant x species\n    test: likelihood ratio test\n    statistic: χ2(2) = 0.297\n    p: 0.862\n  - about: informant x action\n    test: likelihood ratio test\n    statistic: χ2(1) = 0.029\n    p: 0.864\n  - about: species x action\n    test: likelihood ratio test\n    statistic: χ2(2) = 5.401\n    p: 0.067\n  - about: informant main effect, final model\n    test: likelihood ratio test\n    statistic: χ2(1) = 1.738\n    p: 0.187\n  criterion: A claim of absence, judged on the paper's tests, the drop-one likelihood ratio tests\n    of Tables S4A to S4C in that sequence (full model; without the three-way term; main effects\n    only, model red3 in the code). Reproduced when none of the five tests has p < 0.05; not\n    reproduced when any does. Effect sizes are reported either way.\n  depends_on:\n  - first-follow-full-null\n- id: first-follow-action-decline\n  statement: In the first trials evidence following decreased significantly over actions.\n  source: Results, Demonstration Phase, Evidence Following, First Trials, paragraph 1; Figure 4A;\n    Table S4C\n  quote: there was a significant decrease of evidence following over actions ( b = −0.44, SE =\n    0.14, χ 2 (1) = 7.85, p = 0.005; Figure 4A )\n  statistics:\n  - test: likelihood ratio test\n    statistic: χ2(1) = 7.85\n    p: 0.005\n  expected:\n  - quantity: action estimate, first trials (logit)\n    value: -0.44\n    tolerance: 0.14\n  - quantity: chi-square for action\n    value: 7.85\n    tolerance: 0.79\n  criterion: Tolerance of the estimate is its stated SE. From the main-effects model (Table S4C;\n    code red3.cue1.2.woc, informant + species + action + action side), tested by dropping action.\n    Reproduced when both values are within tolerance and p < 0.05.\n  depends_on:\n  - first-follow-full-null\n- id: first-follow-species\n  statement: In the first trials evidence following differed between species; dogs followed\n    more than children, and both more than pigs.\n  source: Results, Demonstration Phase, Evidence Following, First Trials, paragraph 1; Figure 4B\n  quote: a significant main effect of species ( χ 2 (2) = 16.67, p < 0.001; Figure 4B ). Post hoc\n    pairwise comparisons revealed a significant difference in evidence following between children\n    and pigs ( b = 1.04, SE = 0.40, z = 2.62, p = 0.024), dogs and pigs ( b = 1.83, SE = 0.41, z =\n    4.48, p < 0.001), and children and dogs ( b = 0.79, SE = 0.29, z = 2.70, p = 0.019)\n  statistics:\n  - about: species main effect\n    test: likelihood ratio test\n    statistic: χ2(2) = 16.67\n    p: 0.001\n    p_relation: \"<\"\n  - about: children against pigs\n    test: post hoc pairwise comparison, Tukey adjusted\n    statistic: z = 2.62\n    p: 0.024\n    corrected: Tukey\n  - about: dogs against pigs\n    test: post hoc pairwise comparison, Tukey adjusted\n    statistic: z = 4.48\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Tukey\n  - about: children against dogs\n    test: post hoc pairwise comparison, Tukey adjusted\n    statistic: z = 2.70\n    p: 0.019\n    corrected: Tukey\n  expected:\n  - quantity: chi-square for species\n    value: 16.67\n    tolerance: 1.67\n  - quantity: children minus pigs (logit)\n    value: 1.04\n    tolerance: 0.40\n  - quantity: dogs minus pigs (logit)\n    value: 1.83\n    tolerance: 0.41\n  - quantity: dogs minus children (logit)\n    value: 0.79\n    tolerance: 0.29\n  criterion: Tolerance of each contrast is its stated SE. The chi-square is from dropping\n    species from the main-effects model (Table S4C). The pairwise contrasts are emmeans on the\n    logit scale with Tukey adjustment from the full first-trial model (code,\n    emmeans(full.cue1.2.woc, pairwise ~ species); printed 0.794, 1.834, 1.039); the paper does\n    not say which model, and the main-effects model is a variant. Reproduced when all values are\n    within tolerance, each with p < 0.05, in the order dogs > children > pigs.\n  depends_on:\n  - first-follow-full-null\n- id: latency-full-null\n  statement: Informant, action and species did not significantly affect choice latency over all\n    Demonstration trials; the LMM did not differ from its null.\n  source: Results, Demonstration Phase, Choice Latencies, paragraph 1; Table S5\n  quote: There was no significant difference between the full model and its null equivalent ( χ 2\n    (11) = 19.48, p = 0.053), indicating that the predictor variables (informant, action and\n    species) did not have a significant effect on the latency to make a choice\n  statistics:\n  - test: likelihood ratio test, full against null LMM\n    statistic: χ2(11) = 19.48\n    p: 0.053\n  expected:\n  - quantity: likelihood ratio chi-square, latency full against null\n    value: 19.48\n    tolerance: 1.95\n  criterion: A claim of absence, judged on the paper's test. LMM (ML fit, code REML=F) of log\n    choice latency on informant x species x action plus action side and peeking, random effects\n    with all correlations kept (code, full.hes2), against the null with action side and peeking\n    only, likelihood ratio test at 0.05. The trials are those of the code's object ared.c1, which\n    the script does not build. Readings - (a) Reliable and Unreliable Demonstration trials with a\n    choice, no-choice trials excluded, as the code does explicitly for the first-trial latencies;\n    (b) all those trials. The workspace object, if held by the dataset, decides. Reproduced when p\n    >= 0.05 under the reading used; the chi-square and the species and species x action F tests\n    the code prints are reported.\n- id: latency-peeking\n  statement: Peeking lengthened choice latencies.\n  source: Results, Demonstration Phase, Choice Latencies, paragraph 2; Table S5\n  quote: As expected, the control predictor peeking had a significant effect ( b = 0.80, SE = 0.10,\n    F (1,4.09) = 50.88, p = 0.002) reflecting that it took longer to make a choice when subjects\n    peeked\n  statistics:\n  - test: F test with Satterthwaite approximation (lmerTest, REML)\n    statistic: F(1, 4.09) = 50.88\n    p: 0.002\n  expected:\n  - quantity: peeking estimate (log latency)\n    value: 0.80\n    tolerance: 0.10\n  criterion: Tolerance is the stated SE. From the full latency LMM of latency-full-null, the\n    estimate from the ML fit (Table S5) and the F test from the REML fit (code, anova of\n    full.hes2.reml). Reproduced when the estimate is within tolerance and p < 0.05.\n  depends_on:\n  - latency-full-null\n- id: peeking-counts\n  statement: Peeking was rare, recorded in 111 trials of 27 of 39 dogs, 25 trials of 13 of 21\n    pigs and one trial of a child; 44% of these trials were with the Unreliable informant.\n  source: Results, Demonstration Phase, Choice Latencies, paragraph 2\n  quote: Peeking was rare and was only recorded in 111 trials with dogs (27/39), 25 trials with pigs\n    (13/21), and one trial with children; of these, 44% were with the Unreliable informant\n  expected:\n  - quantity: dog trials with peeking\n    value: 111\n    tolerance: 11.1\n  - quantity: dogs that peeked\n    value: 27\n    tolerance: 2.7\n  - quantity: pig trials with peeking\n    value: 25\n    tolerance: 2.5\n  - quantity: pigs that peeked\n    value: 13\n    tolerance: 1.3\n  - quantity: child trials with peeking\n    value: 1\n    tolerance: 0\n  - quantity: proportion of peeking trials with the Unreliable informant\n    value: 0.44\n    tolerance: 0.044\n  criterion: The paper does not say which trials were counted. Readings - (a) the Reliable and\n    Unreliable Demonstration trials of included subjects (the latency model's data); (b) the\n    same with the Demonstrator's trials added, in which case the 44% has all peeking trials as\n    denominator. The child count is exact (one trial). Reproduced when all values are within\n    tolerance under one reading; both are shown.\n- id: first-latency-full-null\n  statement: For the first trials, the LMM of choice latency with informant, action and species\n    fits significantly better than its null.\n  source: Results, Demonstration Phase, Choice Latencies, First Trials, paragraph 1; Table S6A\n  quote: Here, we found a significant difference between the model and its null equivalent ( χ 2\n    (11) = 36.90, p < 0.001)\n  statistics:\n  - test: likelihood ratio test, full against null LMM\n    statistic: χ2(11) = 36.90\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: likelihood ratio chi-square, first-trial latency\n    value: 36.90\n    tolerance: 3.69\n  criterion: LMM (ML fit) of log choice latency on informant x species x action plus action side\n    and peeking, first trials with a choice (no-choice trials excluded, code\n    first_exposures.c1, 549 rows), correlations removed for colour dyad only (code\n    full.hes1.2.wpc1), against its null. Reproduced when the chi-square is within tolerance and\n    p < 0.001.\n- id: first-latency-no-informant-effect\n  statement: In the first trials, choice latency showed no three-way or two-way interactions of\n    informant, action and species, and no effect of informant.\n  source: Results, Demonstration Phase, Choice Latencies, First Trials, paragraph 1; Tables S6A,\n    S6B, S6C\n  quote: The three‐way interaction between informant, action, and species was again not\n    significant F (2,185.45) = 1.47, p = 0.232. Neither were any of the two‐way interactions\n    between these predictors\n  statistics:\n  - about: informant x species x action\n    test: F test with Satterthwaite approximation\n    statistic: F(2, 185.45) = 1.47\n    p: 0.232\n  - about: informant x species\n    test: F test with Satterthwaite approximation\n    statistic: F = 2.032, df 2\n    p: 0.133\n  - about: informant x action\n    test: F test with Satterthwaite approximation\n    statistic: F = 1.482, df 1\n    p: 0.227\n  - about: species x action\n    test: F test with Satterthwaite approximation\n    statistic: F = 1.909, df 2\n    p: 0.153\n  - about: informant main effect\n    test: F test with Satterthwaite approximation\n    statistic: F = 0.077, df 1\n    p: 0.79\n  criterion: A claim of absence, judged on the paper's tests, the Satterthwaite F tests on REML\n    fits of the full, two-way and main-effects models of Tables S6A to S6C (code\n    full.hes1.2.wpc1.reml, red1, red2). Reproduced when none has p < 0.05; not reproduced when any\n    does. Effect sizes are reported.\n  depends_on:\n  - first-latency-full-null\n- id: first-latency-species\n  statement: In the first trials dogs chose faster than children and pigs; children and pigs\n    differed only as a trend.\n  source: Results, Demonstration Phase, Choice Latencies, First Trials, paragraph 1; Figure S5;\n    Table S6C\n  quote: We did, however, find a significant effect of species ( χ 2 (2) = 35.90, p < 0.001). Post\n    hoc pairwise comparisons revealed significant differences between dogs and children ( b =\n    −0.47, SE = 0.10, t (6.56) = −4.50, p = 0.008), and dogs and pigs ( b = −0.87, SE = 0.12, t\n    (5.90) = −7.20, p = 0.001), but only a trend for children and pigs ( b = −0.41, SE = 0.13, t\n    (5.07) = −3.21, p = 0.052)\n  statistics:\n  - about: species main effect\n    test: F test with Satterthwaite approximation, printed in the text as chi-square\n    statistic: F = 35.90, df 2 (Table S6C)\n    p: 0.001\n    p_relation: \"<\"\n  - about: dogs against children\n    test: post hoc pairwise comparison, Tukey adjusted\n    statistic: t(6.56) = -4.50\n    p: 0.008\n    corrected: Tukey\n  - about: dogs against pigs\n    test: post hoc pairwise comparison, Tukey adjusted\n    statistic: t(5.90) = -7.20\n    p: 0.001\n    corrected: Tukey\n  - about: children against pigs\n    test: post hoc pairwise comparison, Tukey adjusted\n    statistic: t(5.07) = -3.21\n    p: 0.052\n    corrected: Tukey\n  expected:\n  - quantity: species F, main-effects model\n    value: 35.90\n    tolerance: 3.59\n  - quantity: dogs minus children (log latency)\n    value: -0.47\n    tolerance: 0.10\n  - quantity: dogs minus pigs (log latency)\n    value: -0.87\n    tolerance: 0.12\n  - quantity: children minus pigs (log latency)\n    value: -0.41\n    tolerance: 0.13\n  criterion: The text prints the species test as chi-square(2) = 35.90, but Table S6C and the\n    code give it as the Satterthwaite F of the main-effects REML model (code red2.hes1.2.wpc1.reml,\n    F = 35.8978, denominator df 24.24); that F is the value checked. Contrasts are emmeans of the\n    full first-trial model (ML fit, code full.hes1.2.wpc1), Kenward-Roger df, Tukey adjusted,\n    averaged over informant, action side and peeking. Tolerance of contrasts is the stated SE.\n    Reproduced when all values are within tolerance, dogs against children and pigs have p <\n    0.05, and children against pigs has p >= 0.05.\n  depends_on:\n  - first-latency-full-null\n- id: transfer-no-preference\n  statement: In the Transfer tasks the species did not differ in preference for the Reliable\n    informant and the preference did not change over tasks; the full GLMM did not differ from its\n    null.\n  source: Results, Transfer Phase, paragraph 1; Table S7; Figure S6\n  quote: The full model was not significantly different from the null model ( χ 2 (5) = 0.78, p =\n    0.978), indicating that the species did not differ in their preference for the Reliable\n    informant, and that there was no overall change in choosing one or the other informant over\n    the different Transfer tasks\n  statistics:\n  - test: likelihood ratio test, full against null GLMM\n    statistic: χ2(5) = 0.78\n    p: 0.978\n  expected:\n  - quantity: likelihood ratio chi-square, Transfer full against null\n    value: 0.78\n    tolerance: 0.078\n  criterion: A claim of absence, judged on the paper's test. Binomial GLMM of preferred informant\n    (Unreliable 0, Reliable 1) on species x task (0 to 3) plus trial within task and Reliable\n    side, random effects with correlations removed for colour dyad (code full.pi.rc), against the\n    null with the two controls; likelihood ratio test at 0.05. Preferred informant per trial as\n    the code builds it - Screen Choice and Pointing, the informant chosen; Begging, the informant\n    chosen (children) or first approached (dogs, pigs); Unsolvable, the informant with greater\n    proximity or gaze (children, the data's own coded variable) or first touched (dogs, pigs);\n    trials without a preferred informant dropped. Reproduced when p >= 0.05; the chi-square and\n    the intercept are reported.\n- id: transfer-reliable-rate\n  statement: Across all subjects and Transfer tasks the Reliable informant was chosen in 49.78% of\n    trials; of 88 subjects, four chose the Reliable and four the Unreliable informant in more\n    than 80% of trials.\n  source: Results, Transfer Phase, paragraph 2\n  quote: Across all subjects and tasks, the Reliable informant was chosen in 49.78% of trials. Of\n    the 88 subjects that completed the Transfer tasks, only four subjects (1 dog, 1 pig, and 2\n    children) chose the Reliable informant in more than 80% of trials. Conversely, four subjects\n    (1 dog and 3 children) chose the Unreliable informant in more than 80% of trials\n  expected:\n  - quantity: proportion of Transfer trials with the Reliable informant preferred\n    value: 0.4978\n    tolerance: 0.0498\n  - quantity: subjects completing the Transfer tasks\n    value: 88\n    tolerance: 0\n  - quantity: subjects choosing Reliable in more than 80% of trials\n    value: 4\n    tolerance: 0\n  - quantity: subjects choosing Unreliable in more than 80% of trials\n    value: 4\n    tolerance: 0\n  criterion: Preferred informant as in transfer-no-preference. The 49.78% can be read as (a) the\n    pooled proportion of trials (the code's per-species binomial tests, 162/326 dogs, 91/179\n    children, 90/184 pigs, sum to 343/689 = 49.78%) or (b) the mean of per-subject proportions\n    (code, mean of summarySE by runID). Counts of subjects are exact, with the species split as\n    quoted; \"more than 80%\" is a per-subject proportion above 0.8 (code, tres > 0.8 and < 0.2).\n    Reproduced when the proportion is within tolerance under one reading and the counts match.\n  depends_on:\n  - transfer-no-preference\n- id: coding-reliability\n  statement: Inter-rater agreement was excellent for choice latencies (ICC 0.983 children, 0.997\n    dogs, 0.999 pigs) and very good for choice (kappa 1, 0.983, 0.989), peeking (0.902 dogs,\n    0.866 pigs) and the transfer measures.\n  source: Supporting Information, Video Coding; Method, Video Coding, paragraph 2\n  quote: Intra-class correlation coefficients (Koo & Li, 2016) were used to assess rater agreement\n    for choice latencies indicating excellent agreement (ICC children = .983, dogs = .997, pigs =\n    .999). Ratings of choice – assessed using Fleiss kappa (Koo & Li, 2016; McHugh, 2012) –\n    demonstrated very good agreement (kappa children = 1, dogs = .983, pigs = .989)\n  expected:\n  - quantity: ICC choice latency, children\n    value: 0.983\n    tolerance: 0.017\n  - quantity: ICC choice latency, dogs\n    value: 0.997\n    tolerance: 0.003\n  - quantity: ICC choice latency, pigs\n    value: 0.999\n    tolerance: 0.001\n  - quantity: Fleiss kappa choice, dogs\n    value: 0.983\n    tolerance: 0.017\n  - quantity: Fleiss kappa choice, pigs\n    value: 0.989\n    tolerance: 0.011\n  - quantity: Fleiss kappa peeking, dogs\n    value: 0.902\n    tolerance: 0.090\n  - quantity: Fleiss kappa peeking, pigs\n    value: 0.866\n    tolerance: 0.087\n  criterion: Tolerance is 10% capped at the distance to 1, as these indices cannot exceed 1. The\n    irr package is named (Methods) but not the ICC form; readings are ICC two-way agreement and\n    two-way consistency, single rater. Raters - three for every child session, two for 12 dogs\n    and 10 pigs. Testable only if the dataset holds the second raters' codings; whether it does\n    is the author's to find.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Two quotes dropped a colon to stay valid YAML, so they won't match the text. The checker will flag them, and I'll fix them by cutting the quotes.

**Agent calls Bash**

```bash
python - <<'E'
import re
p='claims/blakey-2025.yaml'
s=open(p).read()
s=s.replace("""  quote: The final child sample included 36 children aged 25 to 36 months ... not reaching the
    criterion of evidence following (children n = 7, dogs n = 15, pigs n = 14, see Procedure)""",
"""  quote: 'The final child sample included 36 children aged 25 to 36 months ... not reaching the
    criterion of evidence following (children: n = 7, dogs: n = 15, pigs: n = 14, see Procedure)'""")
s=s.replace("""  quote: Intra-class correlation coefficients (Koo & Li, 2016) were used to assess rater agreement
    for choice latencies indicating excellent agreement (ICC children = .983, dogs = .997, pigs =
    .999). Ratings of choice – assessed using Fleiss kappa (Koo & Li, 2016; McHugh, 2012) –
    demonstrated very good agreement (kappa children = 1, dogs = .983, pigs = .989)""",
"""  quote: 'Intra-class correlation coefficients (Koo & Li, 2016) were used to assess rater agreement
    for choice latencies indicating excellent agreement (ICC: children = .983, dogs = .997, pigs =
    .999). Ratings of choice – assessed using Fleiss kappa (Koo & Li, 2016; McHugh, 2012) –
    demonstrated very good agreement (kappa: children = 1, dogs = .983, pigs = .989) ... rater
    agreement was excellent in dogs (kappa = .902) and very good in pigs (kappa = .866)'""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/blakey-2025.yaml paper/10.1111-cdev.70020.txt; grep -n "rather\|—" claims/blakey-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes: 22 claims, 22 quotes, 0 problems. One last scan for a colon-space inside a plain scalar.

**Agent calls Bash**

```bash
grep -nE "^\s{4,}[^ #].*: " claims/blakey-2025.yaml | grep -vE "^\S+:\s+(- )?[a-z_]+: " | head; grep -nE "^\s*(- )?[a-z_]+: [^'\"].*: " claims/blakey-2025.yaml | head; grep -c "criterion:" claims/blakey-2025.yaml; grep -c "statistics:" claims/blakey-2025.yaml; grep -c "expected:" claims/blakey-2025.yaml
```

```
60:    criterion of evidence following (children: n = 7, dogs: n = 15, pigs: n = 14, see Procedure)'
700:    for choice latencies indicating excellent agreement (ICC: children = .983, dogs = .997, pigs =
702:    demonstrated very good agreement (kappa: children = 1, dogs = .983, pigs = .989) ... rater
22
15
18
```

**Agent**

I've written `claims/blakey-2025.yaml` with 22 claims, and the quote checker passes it (`claims/blakey-2025.yaml: 22 claims, 22 quotes, 37 statistical values, 0 problems`). Nothing is committed.

**What I read**
- **Paper:** the version of record (open access, Europe PMC PMC12598444) and its supplement, Data S1 (supplementary methods, Tables S1 to S7, legends of Figures S1 to S6). Both are complete in `paper/10.1111-cdev.70020.txt`. I didn't need the PDF.
- **Code:** the paper links one analysis script, `Analysis/ARED_analysis_kids_dogs_pigs_MODELS_OSF.R` on OSF:qr6ne. OSF has no commits, so I recorded its sha256 (9ddc9a76…) in the opening comment. I didn't open the data CSV, the data dictionary or the RData workspace. I used the archive's title and file list only.

**Counts**
- All 22 claims have quotes, none are inferred.
- 15 claims have statistics (37 values), 18 have expected values, and all 22 have a criterion.
- **Coverage:**
  - sample size and demographics
  - evidence following over all trials: full against null, no informant effect, species × action, per-species slopes and contrasts, the dog and pig levels, chance level at sound
  - evidence following in first trials: full against null, no informant effect, decline over actions, species
  - choice latency: full against null, peeking
  - peeking counts
  - first-trial latency: full against null, no informant effect, species
  - Transfer phase: no preference, the 49.78% rate
  - inter-rater agreement
- **Claims of absence**, judged on the paper's own tests: no informant effect (all trials, first trials and first-trial latency), latency full against null, and no Transfer preference.

**Details the paper leaves open, and the readings named**
- **Which model the post hoc tests use.** The Results text places them after the final model. The code runs them on the full model, and its printed output matches the paper. The full model is the main reading and the final model a variant. This affects the slopes, the slope contrasts, the 90.9%/57.6% values and the first-trial species contrasts.
- **Trials in the all-trial latency model.** The code uses an object, `ared.c1`, that the script never builds. Readings: (a) no-choice trials excluded, as the code does for first trials; (b) all trials.
- **Which "first trial" counts.** The object `first_exposures` is also not built in the script. The reading is the first Reliable and first Unreliable trial of each action, in the order of Table 1.
- **Peeking counts.** Readings: (a) Reliable and Unreliable trials only; (b) Demonstrator trials added, which also changes the denominator of the 44%.
- **The 49.78%.** Readings: (a) pooled trials, where the code's per-species counts sum to 343/689 = 49.78%; (b) the mean of per-subject proportions.
- **Dogs "over 75% of sound trials".** Readings: (a) the model's prediction; (b) the raw proportion. "Chance" is read as the 95% interval containing 0.5.
- **ICC form.** Readings: two-way agreement or two-way consistency, single rater.
- **Model terms the code settles.** The random-effects structure, ML against REML fits, Kenward-Roger degrees of freedom and Tukey adjustment all come from the code, and the criteria cite it for each.

**Inconsistency and gaps**
- The text prints the first-trial latency species test as "χ2(2) = 35.90". Table S6C and the code show it is a Satterthwaite F test, so the claim checks the F.
- Table S3C in the supplement text has shifted columns. The values I needed came from the main text and the code.
- The script calls helper functions by R. Mundry (`fe.re.tab`, `drop1p`, model stability and bootstrap functions) that are not in the deposit.
- Second-rater codings for the agreement claim may not be in the dataset. I left that for the author to establish.
- Nothing missing from the paper blocked a claim.

## End of run

28 turns, 5 minutes, $2.10 at API prices, result: success.
