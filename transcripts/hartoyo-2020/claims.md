# hartoyo-2020 · claims · run 52148370462

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

```
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml
```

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
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
cat tools/claims_check.py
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

[... 93 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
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
 "file_path": "paper/10.1371-journal.pcbi.1007662.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; ls -la paper; grep -ln eegmmidb claims/*.yaml; grep -rl hartoyo --include=* . 2>/dev/null | grep -v '^./.git/' | head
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
[... 340 more lines not kept]
```

**Agent**

The main text and supplement are both here. Next I'll read the supplement and the linked code, code files only, since that repository also holds data.

**Agent calls Bash**

```bash
cd paper; for i in 1 2; do pdftotext -layout *s00$i.pdf - | head -150; pdfinfo *s00$i.pdf | grep Pages; echo =====; done; cd ..; grep -n -A6 -i hartoyo papers/keys.yaml; ls papers/datasets | grep -i hartoyo; echo $TMPDIR; curl -sS "https://api.github.com/repos/cds-swinburne/Hartoyo-et-al-2020-DATA-n-CODE/git/trees/HEAD?recursive=1" | python3 -c "import json,sys;d=json.load(sys.stdin);print(d.get('sha'),d.get('message'));[print(t['type'],t.get('size'),t['path']) for t in d.get('tree',[])[:150]]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sS "https://api.github.com/repos/cds-swinburne/Hartoyo-et-al-2020-DATA-n-CODE/commits?per_page=5" | python3 -c "import json,sys;[print(c['sha'],c['commit']['committer']['date'],c['commit']['message']) for c in json.load(sys.stdin)]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/hcode && cd $TMPDIR/hcode && B=https://raw.githubusercontent.com/cds-swinburne/Hartoyo-et-al-2020-DATA-n-CODE/49c4f5bdbeed7697ce507177e29ad7c86cba12a8
for f in README.md DataSetup.m ComputeSpectraJSDs.m KLDiv.m SortJSDs.m ComputeParameterResponses.m ComputeResponseStatistics.m ComputeGradient.m ComputeGradientStatistics.m ComputeEachParameterResponseGradientStatistics.m ComputeParameterManhattanDistancesStatistics.m ComputeRegularizedFittingErrors.m ComputeUnregularizedFittingErrors.m ComputeErrorStatistics.m NormalizeParamsets.m RunTwoStatePSOBasedSamplingFor82Subjects.m RunPSOJointFitting.m; do echo "=== $f"; curl -sSf $B/$f -o $f; cat $f; echo; done
```

```
<persisted-output>
Output too large (29.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/554207c7-2d03-40e0-934e-924a965fb497/tool-results/bbnrepvyh.txt

Preview (first 2KB):
=== README.md
# Implementation of methods employed and datasets used in Hartoyo et al. (2020)
Alpha blocking, a phenomenon where the alpha rhythm is attenuated by attention to a visual, auditory, tactile or cognitive stimulus, is one of the most prominent features of human electroencephalography (EEG) signals. Here we identify a simple physiological mechanism by which opening of the eyes causes attenuation of the alpha rhythm. We fit a neural population model to EEG spectra from 82 subjects, each showing different degrees of alpha blocking upon opening of their eyes.  Although it is notoriously difficult to obtain reliable parameter estimates from the fitting of such multi-parameter nonlinear models, we show that, by regularizing the inferred parameter differences between eyes-closed and eyes-open states, we can reduce the uncertainties in these differences without significantly compromising fit quality. From this emerges a parsimonious explanation for the spectral changes between states: Just a single parameter, <img src="http://latex.codecogs.com/gif.latex?$p_{ei}$" border="0" />, corresponding to the strength of a tonic, excitatory input to the inhibitory population, is sufficient to explain the reduction in alpha rhythm upon opening of the eyes. We show how the differential increase in <img src="http://latex.codecogs.com/gif.latex?$p_{ei}$" border="0" /> across different subjects increases with the degree of alpha blocking. In contrast, other parameters show weak differential changes that do not scale with alpha rhythm attenuation. Thus most of the variation in alpha blocking across subjects can be attributed to the strength of a tonic afferent signal to the inhibitory cortical population, without any need to invoke oscillatory thal
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/hcode2 && cd $TMPDIR/hcode2 && B=https://raw.githubusercontent.com/cds-swinburne/Hartoyo-et-al-2020-DATA-n-CODE/49c4f5bdbeed7697ce507177e29ad7c86cba12a8
for f in ForwardMap.m ShowAlphaRhythmSensitivityToParameters.m ShowDegreeOfAlphaBlockingAcross82Subjects.m ShowDifferentDegreeOfAlphaBlocking.m ShowParameterManhattanDistancesAcrossSubjects.m ShowParameterRegularizedResponses.m ShowParameterUnregularizedResponses.m ShowRegularizedFittingErrorCurve.m ShowReguralizedVSUnegularizedBestFits.m ScanNoiseDegree.m CheckSolution.m VerifySolution.m HowToShowFig3.m; do echo "=== $f"; curl -sSf $B/$f -o $f; cat $f; echo; done
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1007662.supp-pcbi.1007662.s001.pdf"
}
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1007662.supp-pcbi.1007662.s002.pdf"
}
```

```
<persisted-output>
Output too large (34.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/554207c7-2d03-40e0-934e-924a965fb497/tool-results/bncng4ko4.txt

Preview (first 2KB):
=== ForwardMap.m
function [spec_ec, spec_eo] = ForwardMap(params, target_spec_ec, target_spec_eo)
% function for computing cost given the parameter set params

params_ec = params(1:22);
params_eo = [params(24:29) params(7:10) params(30:31) params(13:22)];

eta_ec = params(23);
eta_eo = params(32);


%--- check the stability of the solution ---
[jac_ec, fix_point_params_ec] = VerifySolution(params_ec);

[jac_eo, fix_point_params_eo] = VerifySolution(params_eo);

[... 77 more lines not kept]
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/hartoyo-2020.yaml; python3 -c "import fitz" ; python3 -c "import pypdf"; which mutool pdftoppm gs
```

```
Exit code 1
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1371/journal.pcbi.1007662
title: Inferring a simple mechanism for alpha-blocking by fitting a neural population model to EEG spectra
datasets:
- archive: physionet
  id: eegmmidb
  relation: primary
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/554207c7-2d03-40e0-934e-924a965fb497/tool-results/bbnrepvyh.txt"
}
```

```
1	=== README.md
2	# Implementation of methods employed and datasets used in Hartoyo et al. (2020)
3	Alpha blocking, a phenomenon where the alpha rhythm is attenuated by attention to a visual, auditory, tactile or cognitive stimulus, is one of the most prominent features of human electroencephalography (EEG) signals. Here we identify a simple physiological mechanism by which opening of the eyes causes attenuation of the alpha rhythm. We fit a neural population model to EEG spectra from 82 subjects, each showing different degrees of alpha blocking upon opening of their eyes.  Although it is notoriously difficult to obtain reliable parameter estimates from the fitting of such multi-parameter nonlinear models, we show that, by regularizing the inferred parameter differences between eyes-closed and eyes-open states, we can reduce the uncertainties in these differences without significantly compromising fit quality. From this emerges a parsimonious explanation for the spectral changes between states: Just a single parameter, <img src="http://latex.codecogs.com/gif.latex?$p_{ei}$" border="0" />, corresponding to the strength of a tonic, excitatory input to the inhibitory population, is sufficient to explain the reduction in alpha rhythm upon opening of the eyes. We show how the differential increase in <img src="http://latex.codecogs.com/gif.latex?$p_{ei}$" border="0" /> across different subjects increases with the degree of alpha blocking. In contrast, other parameters show weak differential changes that do not scale with alpha rhythm attenuation. Thus most of the variation in alpha blocking across subjects can be attributed to the strength of a tonic afferent signal to the inhibitory cortical population, without any need to invoke oscillatory thalamic input or explicit thalamo-cortical feedback. 
4	
5	A full description of the techniques is described in the following manuscript:
6	
7	"<b>Inferring a simple mechanism for alpha-blocking by fitting a neural population model
[... 854 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/554207c7-2d03-40e0-934e-924a965fb497/tool-results/bncng4ko4.txt"
}
```

```
1	=== ForwardMap.m
2	function [spec_ec, spec_eo] = ForwardMap(params, target_spec_ec, target_spec_eo)
3	% function for computing cost given the parameter set params
4	
5	params_ec = params(1:22);
6	params_eo = [params(24:29) params(7:10) params(30:31) params(13:22)];
7	
8	eta_ec = params(23);
9	eta_eo = params(32);
10	
11	
12	%--- check the stability of the solution ---
13	[jac_ec, fix_point_params_ec] = VerifySolution(params_ec);
14	
15	[jac_eo, fix_point_params_eo] = VerifySolution(params_eo);
16	
17	
18	%--- compute the model spectrum
19	freq = (0:80)'/4;
20	
[... 1250 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives.md | grep -n -i -A12 physionet | head -60; ls .github/workflows; head -c 9000 claims/alvarez-estevez-2022.yaml
```

```
attempt.yml
check.yml
colab.yml
intake.yml
manifest.yml
notify.yml
papers.yml
preview.yml
run-requests.yml
site.yml
targets.yml
# Claims for Alvarez-Estevez and Rijsman (2022), PLOS ONE, doi:10.1371/journal.pone.0275530, on
# PhysioNet psg-ipa.
# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-03, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by Europe PMC (PMC9522290, JATS
# flattened to paper/10.1371-journal.pone.0275530.txt). Main text, Methods, Results, Tables 1 to
# 4, figure legends and Discussion. No PDF was supplied; Figures 1 and 2 are bar plots of the
# medians that Tables 2 and 3 print, so they were not needed. The reference list is not in the
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/fig && cd $TMPDIR/fig
for g in g001 g002 g003 g004 g005; do curl -sSL -o $g.png -w "$g %{http_code} %{content_type} %{size_download}\n" "https://journals.plos.org/ploscompbiol/article/figure/image?size=large&id=10.1371/journal.pcbi.1007662.$g"; done
curl -sSL -o ref33.xml -w "ref33 %{http_code} %{content_type} %{size_download}\n" "https://journals.plos.org/ploscompbiol/article/file?id=10.1371/journal.pcbi.1006694&type=manuscript"
file *; python3 - <<'E'
import re
t=open('ref33.xml',encoding='utf8',errors='replace').read()
print(re.search(r'<article-title>.*?</article-title>',t,re.S).group(0)[:300])
t=re.sub(r'<ref-list.*?</ref-list>','',t,flags=re.S)
for p in re.findall(r'<p\b.*?</p>',t,re.S):
    q=re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',p))
    if re.search(r'Welch|occipital|Oz|82 |window|overlap|109|gamma dist|Eq 12|particle swarm',q): print('-',q[:2500],'\n')
E
```

Result: the fetched text is not kept.

**Agent**

The figures came through, and ref 33 fixes the electrode and Welch settings. Now I'll read the figures.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; python3 -c "
from PIL import Image
for g in ['g001','g002','g003','g004','g005']:
    im=Image.open(g+'.png').convert('RGB'); im.thumbnail((1500,1750)); im.save(g+'s.png')" || which convert ffmpeg; ls -la
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from PIL import Image
ModuleNotFoundError: No module named 'PIL'
total 6220
drwxr-xr-x 2 runner runner    4096 Dec 27 18:11 .
drwx------ 9 runner runner    4096 Dec 27 18:11 ..
-rw-r--r-- 1 runner runner  421751 Dec 27 18:11 g001.png
-rw-r--r-- 1 runner runner 2185323 Dec 27 18:11 g002.png
-rw-r--r-- 1 runner runner  872159 Dec 27 18:11 g003.png
-rw-r--r-- 1 runner runner 1073258 Dec 27 18:11 g004.png
-rw-r--r-- 1 runner runner 1561402 Dec 27 18:11 g005.png
-rw-r--r-- 1 runner runner  235018 Dec 27 18:11 ref33.xml
Shell cwd was reset to
```

**Agent calls Bash**

```bash
curl -sS https://raw.githubusercontent.com/cds-swinburne/Hartoyo-et-al-2020-DATA-n-CODE/49c4f5bdbeed7697ce507177e29ad7c86cba12a8/Posterior%20distributions%20for%20each%20parameter.ipynb | python3 -c "
import json,sys
for c in json.load(sys.stdin)['cells']:
    if c['cell_type']=='code': print(''.join(c['source'])[:5000]); print('-----')"
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g001.png"
}
```

Result: no output.

## Prompt

[Image: original 3875x4200, displayed at 1845x2000. Multiply coordinates by 2.10 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g004.png"
}
```

Result: no output.

**Message**

[Image: original 3758x4600, displayed at 1634x2000. Multiply coordinates by 2.30 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g005.png"
}
```

Result: no output.

**Message**

[Image: original 4000x3886, displayed at 1960x1904. Multiply coordinates by 2.04 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g003.png"
}
```

Result: no output.

**Message**

[Image: original 1971x2300, displayed at 1714x2000. Multiply coordinates by 1.15 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g002.png"
}
```

Result: no output.

**Message**

[Image: original 3871x4600, displayed at 1683x2000. Multiply coordinates by 2.30 to map to original image.]

**Agent**

Everything the figures print is now readable. Three last checks: the square root in Eq 7, which the text garbles; ref 33's γi interval and best-fit details; and the archive's description page.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; curl -sSL -o main.xml "https://journals.plos.org/ploscompbiol/article/file?id=10.1371/journal.pcbi.1007662&type=manuscript"
python3 -I - <<'E'
import re
t=open('main.xml',encoding='utf8').read()
i=t.find('S</mml:mi><mml:mi>j'); 
for m in re.finditer(r'<disp-formula id="pcbi.1007662.e007">.*?</disp-formula>',t,re.S): print(re.sub(r'\s+',' ',m.group(0))[:1800])
print('msqrt count', t.count('msqrt'))
r=open('ref33.xml',encoding='utf8').read()
q=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',r))
for k in ['Inhibitory postsynaptic potential rate','Kullback-Leibler divergence','1000 ','10%','10 percent','normalised so','total power']:
    for m in list(re.finditer(k,q))[:4]: print('##',k,':',q[max(0,m.start()-250):m.end()+350],'\n')
E
curl -sSL https://physionet.org/content/eegmmidb/1.0.0/ | python3 -I -c "
import re,sys
q=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>','',sys.stdin.read(),flags=re.S)))
i=q.find('Abstract'); print(q[i:i+3200])"
curl -sS https://raw.githubusercontent.com/cds-swinburne/Hartoyo-et-al-2020-DATA-n-CODE/49c4f5bdbeed7697ce507177e29ad7c86cba12a8/FindSingularPoints.m | head -120
curl -sS https://raw.githubusercontent.com/cds-swinburne/Hartoyo-et-al-2020-DATA-n-CODE/49c4f5bdbeed7697ce507177e29ad7c86cba12a8/ForwardMapWithHighResolution.m
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > claims/hartoyo-2020.yaml <<'EOF'
# Claims for Hartoyo, Cadusch, Liley and Hicks (2020), PLOS Computational Biology,
# doi:10.1371/journal.pcbi.1007662, on PhysioNet eegmmidb.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by PubMed Central (PMC7217488, JATS
# flattened to paper/10.1371-journal.pcbi.1007662.txt), with S1 Appendix (Figs A to D) and the
# response to reviewers (S2). The article PDF was not supplied, and the text does not hold the
# numbers printed inside Figures 1 to 5, so those figures were read from the journal's own page
# (journals.plos.org, figure images g001 to g005). Eq 7 was checked in the journal's XML, because
# the flattened text drops the square root over the 2.
#
# Code read: github.com/cds-swinburne/Hartoyo-et-al-2020-DATA-n-CODE, commit
# 49c4f5bdbeed7697ce507177e29ad7c86cba12a8 (2020-01-21). It holds the Matlab code of the fits and
# of every figure, and the Fig 3 notebook. It does not hold the code that turns EEG into spectra.
# Its data files (the 82 pairs of spectra, the subject indices and the fitted parameter sets) were
# seen by name only and not opened.
#
# Cited methods read: ref 33 (Hartoyo et al. 2019, doi:10.1371/journal.pcbi.1006694), Methods, to
# which this paper defers for the data and the fitting scheme ("as in our previous study").
#
# Data the paper used: EEG of 82 of the 109 subjects of eegmmidb, one eyes-closed (EC) and one
# eyes-open (EO) recording each, one occipital electrode. The archive's description lists two
# one-minute baseline runs per subject, one with eyes open and one with eyes closed, 64 channels,
# 160 Hz. Ref 33 names the electrode (Oz) and the selection (a clear alpha peak in the eyes-closed
# task). The 82 subjects, from the panel labels of Fig A, are 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 14,
# 15, 16, 17, 18, 20, 21, 23, 24, 25, 26, 27, 28, 29, 30, 31, 34, 35, 38, 40, 41, 42, 43, 44, 47,
# 48, 50, 52, 54, 55, 56, 57, 59, 60, 61, 62, 64, 65, 66, 70, 71, 72, 74, 75, 76, 77, 78, 79, 80,
# 81, 82, 84, 85, 86, 87, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 100, 104, 105, 106, 107, 108,
# 109.
#
# Methods common to the claims (criteria refer to them by letter):
#   [S] Spectra. Oz, one minute at 160 Hz, Welch with a 4 s Hamming window and 50% overlap (ref 33,
#       Methods, Spectral analysis of EEG data), so 0.25 Hz bins. Bins from 2 to 20 Hz, 73 of them
#       (EEG data; ForwardMap.m). Each spectrum is normalized to a total of 1 (EEG data). The text
#       calls this an integral of 1; the code (ShowAlphaRhythmSensitivityToParameters.m) and the
#       PSD axis of Fig 5 show a sum over the 73 bins of 1. The sum is followed, as it sets the
#       scale of the squared error against lambda.
#   [J] D_JS. Eqs 10 and 11, natural logarithm, on the 73 bins, each spectrum scaled to sum 1
#       (ComputeSpectraJSDs.m, KLDiv.m).
#   [F] Fits. The model of Eqs 1 to 7 linearized about a stable fixed point, driven by noise with
#       spectrum 1/f^eta on the excitatory input; 23 parameters, 9 state-distinct and 14
#       state-common, so 32 fitted, uniform starts within the ranges of Table 1. Cost of Eq 12
#       with lambda = 0.1 (0 for the unregularized fits); the model spectrum is scaled to the data
#       by least squares. Particle swarm optimization with 1000 seeds per subject, the 100 with
#       the lowest cost kept (Model fitting strategy). Swarm of 111, inertia 1.2, individual and
#       social factors 2.8 and 1.3, step of velocity/1.3, stop after more than 100 iterations in
#       a row that improve the best cost by less than 1/500 of it (RunPSOJointFitting.m).
#   [R] Responses. EO minus EC of each state-distinct parameter in coordinates normalized to -1
#       to 1 over its Table 1 range (Fig 3 legend; NormalizeParamsets.m), per fit (Eq 8), and
#       averaged over a subject's 100 fits (Eq 9).
#   [G] Slope on D_JS. Straight line through the origin (Fig C legend; ComputeGradient.m). In
#       each of many draws, one value per subject is drawn from a normal distribution with the
#       mean and SD of that subject's 100 fits, and the slope fitted; the slope is the mean over
#       draws and its error their SD (ComputeGradientStatistics.m). The code uses 1000 draws, the
#       Fig C legend says 10^5; the legend is followed and the difference is only Monte Carlo
#       noise.
#
# Where the paper and its code disagree:
#   - Penalty. Eq 12 normalizes parameters to -1 to 1; the code divides each difference by the full
#     range, which makes its penalty half of Eq 12's at the same lambda. Eq 12 is the main result.
#     The code's penalty is run as a variant and named beside every regularized number, since the
#     printed figures come from that code.
#
# Details the paper leaves open, with the readings named here and in the criteria:
#   - Preprocessing before Welch (reference, filtering, artifact rejection). None is mentioned in
#     the paper or ref 33. Reading: none was done and the signal is used as recorded.
#   - Detrending of Welch segments. Not stated. Readings: (a) none, the default of Matlab, the
#     language of the code; (b) the mean of each segment removed. Bins start at 2 Hz, so little
#     change is expected.
#   - Length used if a run is longer than one minute. Readings: (a) the first 60 s; (b) the
#     whole run.
#   - Subject labels. Taken to be the dataset's subject numbers, which the paper implies but does
#     not say.
#   - Limits for words such as "essentially zero", "weak", "monotonic" and "generally". See the
#     criteria.
# No claim has a statistics entry: the paper reports no p-value or confidence interval, only slopes
# with an error, which are recorded under expected.
schema_version: 2
paper: doi:10.1371/journal.pcbi.1007662
claims:
- id: link-spectra
  kind: link
  statement: The eyes-closed and eyes-open spectra computed from the dataset for the 82 subjects of
    Fig A are the spectra the authors deposited with their code and fitted.
  source: EEG data, paragraph 1; code repository README (82x2x73_alpha_blocking_spectra.mat and
    82_subject_indices.mat); S1 Appendix, Fig A
  data: with_inputs
  criterion: A check added by the registry, not a finding. Spectra by [S], under each open reading of
    detrending and length, are matched to the deposited spectra by the deposited subject indices.
    D_JS by [J] is computed from both. The link holds when, under one reading, D_JS agrees within
    10% for at least 74 of the 82 subjects (90%, a limit set here). The reading that agrees best is
    reported.
- id: fig1-djs-values
  statement: The Jensen-Shannon divergence between the eyes-closed and eyes-open spectra is 0.0136,
    0.0432, 0.0813, 0.1914 and 0.2583 for subjects 34, 25, 66, 80 and 54, in order of increasing
    alpha blocking.
  source: Figure 1, panel titles (also Figure 3, row titles)
  inferred: The numbers are printed only in the titles of the figure panels; the text says that the
    panels are ordered by increasing D_JS.
  expected:
  - quantity: D_JS, subject 34
    value: 0.0136
    tolerance: 0.00136
  - quantity: D_JS, subject 25
    value: 0.0432
    tolerance: 0.00432
  - quantity: D_JS, subject 66
    value: 0.0813
    tolerance: 0.00813
  - quantity: D_JS, subject 80
    value: 0.1914
    tolerance: 0.01914
  - quantity: D_JS, subject 54
    value: 0.2583
    tolerance: 0.02583
  criterion: Spectra by [S] and D_JS by [J]. Reproduced when all five values are within tolerance under
    one of the open readings of detrending and length; partially reproduced when the order of the
    five subjects holds and at least three values are within tolerance.
- id: fig1-degrees-of-blocking
  statement: Alpha blocking ranges from none to total. Subject 34 shows no reduction in alpha power on
    opening the eyes, subject 25 a partial reduction with alpha still pronounced, and in subject 80
    the alpha activity disappears.
  source: Figure 1 and its legend
  quote: Some subjects do not show any reduction in alpha power between EC and EO states (e.g. Subject
    34); others exhibit partial blocking where the alpha activity in EO state is weaker than that of
    EC but is still pronounced (e.g. Subject 25); while some show total blocking where the alpha
    activity in the EO spectra completely disappears (e.g. Subject 80).
  criterion: Normalized spectra by [S]; alpha is 8 to 13 Hz (Introduction, paragraph 1). The paper
    judges this by eye and names no measure. Readings are the EO to EC ratio of (a) the power summed
    over 8 to 13 Hz and (b) the largest PSD in 8 to 13 Hz. Reproduced when, under one reading, the
    ratio is at least 0.9 for subject 34 (no reduction, with the 10% margin of the protocol), below
    0.9 for subject 25, and lower for subject 80 than for subject 25. The limits are not the
    paper's. The three pairs of spectra are plotted so that the EO alpha peak of subject 25 and its
    absence in subject 80 can be seen.
- id: figa-variability
  statement: The degree of alpha blocking varies substantially across the 82 subjects; D_JS runs from
    about 0.009 to about 0.31.
  source: Introduction, EEG data variability across individuals, paragraph 1; S1 Appendix, Fig A; range
    read from the horizontal axis of S1 Appendix, Fig C
  quote: Inspection of the spectra we use from the 82 subjects shows that there is substantial
    variability in the degree of alpha blocking across individuals used in this study
  expected:
  - quantity: smallest D_JS over the 82 subjects (read off the axis of Fig C)
    value: 0.009
    tolerance: 0.002
  - quantity: largest D_JS over the 82 subjects (read off the axis of Fig C)
    value: 0.312
    tolerance: 0.031
  criterion: Spectra by [S] and D_JS by [J] for the 82 subjects listed in the opening comment. Settled
    by the two expected values, under one of the open readings of detrending and length. The
    tolerance of the smallest value is the precision with which it can be read off the axis, which
    is coarser than 10%.
- id: djs-tracks-alpha-blocking
  statement: D_JS measures the degree of alpha blocking, being larger for subjects with a greater loss
    of alpha on opening the eyes.
  source: Methods, Jensen-Shannon divergence as a measure of the degree of alpha blocking, paragraph
    3; Figure 1; S1 Appendix, Fig A
  quote: We have chosen the Jensen-Shannon divergence based on the postulate that the greater the degree
    of alpha blocking, the larger the D JS . This is qualitatively confirmed by examination of the
    spectra from different subjects
  criterion: The paper confirms this by eye. The one other measure it mentions is the change in relative
    strength of the alpha band component (Introduction, EEG data variability across individuals,
    paragraph 2), used here. With [S] and [J], the measure is the share of 2 to 20 Hz power in 8 to
    13 Hz, EC minus EO. Reproduced when its Spearman correlation with D_JS over the 82 subjects is
    positive with p < 0.05. The test and its level are a standard choice made here, not the
    paper's.
- id: fig2-good-fits
  statement: The model fits both spectra of a subject well, and the regularized best fits deviate only
    slightly from the unregularized ones, staying in general within their 16% and 84% uncertainty
    quantiles.
  source: Results, paragraph 1; Figure 2 and its legend
  quote: Regularized best fits deviate only slightly from the unregularized ones and generally stay
    within these uncertainty quantiles.
  criterion: Fits by [F], lambda 0.1 and 0, the lowest-cost fit of each for subjects 34, 25, 66, 80
    and 54, EC and EO. The quantiles are the 16% and 84% points of a gamma distribution with shape
    28 and scale equal to the unregularized model spectrum over 28
    (ShowReguralizedVSUnegularizedBestFits.m). "Generally" has no stated limit; it is read as most.
    Reproduced when the regularized spectrum lies between the quantiles in more than half of the
    frequency bins, under both readings of the count, (a) pooled over the ten spectra and (b) in
    each of the ten spectra. If only (a) holds, the paper best supports (a), as the legend speaks of
    the fits as a group.
- id: fig3-pei-distributions
  statement: Among all parameters p_ei shows the most noticeable difference between its eyes-closed and
    eyes-open posterior distributions, with the eyes-open distribution moving further above the
    eyes-closed one as alpha blocking grows.
  source: Results, paragraph 2; Figure 3
  quote: p ei shows the most noticeable difference between its EC and EO distributions, with EO
    distributions drifting increasingly higher than their corresponding EC distributions as alpha
    blocking gets larger.
  criterion: Regularized fits by [F] for subjects 34, 25, 66, 80 and 54, in normalized coordinates
    [R], shown as Gaussian kernel densities with bandwidth 1.06 SD n^(-1/5) (Fig 3 notebook). The
    paper compares the distributions by eye; the shift is measured by the mean response of Eq 9.
    Reproduced when the p_ei response rises at each step in the order of D_JS over the five
    subjects, and its mean size over the five is the largest of the nine state-distinct parameters.
    Partially reproduced when only one of the two holds.
- id: fig3-other-distributions
  statement: Differences between the eyes-closed and eyes-open distributions are weakly visible for
    p_ee and mostly negligible for the other state-distinct parameters.
  source: Results, paragraph 2; Figure 3
  quote: Differences between distributions for EC and EO states are weakly visible for p ee and mostly
    negligible for other parameters.
  criterion: The same fits and measure as fig3-pei-distributions. The paper gives no limit for weak or
    negligible, so the claim is judged on order. Reproduced when the mean absolute response (Eq 9)
    over the five subjects is smaller for p_ee than for p_ei, and smaller than for p_ee in each of
    the other seven parameters. Partially reproduced when that holds for at least four of the seven
    ("mostly"). The sizes are reported.
- id: fig4-pei-slope
  statement: The change in p_ei on opening the eyes increases with the degree of alpha blocking, with a
    slope on D_JS of 0.58 +/- 0.077.
  source: Results, paragraph 5; Figure 4, p_ei panel
  quote: The major exception is Δ p ei which increases monotonically with increasing D JS .
  expected:
  - quantity: slope of the p_ei response on D_JS
    value: 0.58
    tolerance: 0.077
  criterion: Regularized fits of the 82 subjects by [F], responses by [R], slope by [G]; the tolerance
    is the error the paper prints. The paper shows the increase by the fitted line and names no test
    of monotonicity. Readings of "increases monotonically" are (a) a positive slope larger than its
    error, and (b) a positive Spearman correlation of the mean responses with D_JS. Reproduced when
    the slope is within tolerance and the increase holds under both readings; partially reproduced
    when the increase holds under both and the slope is outside tolerance.
- id: fig4-no-response
  statement: The parameters tau_e, tau_i, Gamma_e and eta show essentially no response to alpha
    blocking (slopes 0.00056 +/- 0.0008, -0.0015 +/- 0.0019, 0.0095 +/- 0.022 and 0.0015 +/-
    0.00087).
  source: Figure 4 legend; Figure 4, tau_e, tau_i, Gamma_e and eta panels
  quote: Several of the parameters ( τ e , τ i , Γ e , η ) show essentially zero response to alpha
    blocking.
  criterion: A claim of absence, judged on the paper's own measure, the slope and its error by [G] on
    the regularized fits by [F] and [R]. The paper gives no limit. Two errors is used, a standard
    choice, and the paper's numbers support it, since its eta slope is 1.7 errors from zero and is
    called zero. Reproduced when all four slopes are within two of their errors of zero, and not
    reproduced when any is not. The four slopes, and their size relative to the p_ei slope (at most
    2% in the paper), are given either way.
- id: fig4-pee-weak-trend
  statement: p_ee shows a non-zero response (slope -0.24 +/- 0.051), but its trend with D_JS is weaker
    than that of p_ei, is not monotonic, and is restricted to low values.
  source: Results, paragraph 5; Figure 4 legend; Figure 4, p_ee panel
  quote: p ee also shows a non-zero parameter response, although its trend with D JS is weak and
    restricted to low values.
  expected:
  - quantity: slope of the p_ee response on D_JS
    value: -0.24
    tolerance: 0.051
  criterion: Fits, responses and slope by [F], [R] and [G]; the tolerance is the error the paper prints.
    "Low values" has no stated limit and can mean (a) low values of D_JS or (b) small values of the
    response. For (a), the Spearman correlation of the mean response with D_JS is negative in the 41
    subjects with the lower D_JS and closer to zero in the 41 with the higher; the split at the
    median is a choice made here. For (b), the p_ee slope is smaller in size than the p_ei slope.
    Reproduced when the slope is within tolerance and (a) or (b) holds; partially reproduced when
    the slope is negative by more than its error and (a) or (b) holds. Both readings are shown.
- id: fig4-pei-dominant
  statement: Of the nine state-distinct parameters only p_ei shows a clear trend with alpha blocking, so
    that alpha blocking can largely be attributed to an increase in the tonic excitatory input to
    the inhibitory population; the slopes of gamma_e, gamma_i and Gamma_i are -0.063 +/- 0.037, 0.13
    +/- 0.046 and 0.065 +/- 0.031.
  source: Figure 4 and its legend; Results, paragraph 5; Discussion, paragraph 1
  quote: This result suggests that alpha blocking by visual stimulus can largely be attributed to an
    increase in a tonic afferent signal p ei to the inhibitory cortical population, with weak or
    negligible contributions from the other parameters.
  expected:
  - quantity: slope of the gamma_e response on D_JS
    value: -0.063
    tolerance: 0.037
  - quantity: slope of the gamma_i response on D_JS
    value: 0.13
    tolerance: 0.046
  - quantity: slope of the Gamma_i response on D_JS
    value: 0.065
    tolerance: 0.031
  criterion: Fits, responses and slopes by [F], [R] and [G]; the tolerances are the errors the paper
    prints. Dominance is judged on the paper's measure, the slope in normalized units. Reproduced
    when the p_ei slope is positive and larger in size than each of the other eight by more than the
    two errors added, and the three expected slopes are within tolerance. Partially reproduced when
    the dominance holds and one or more of the three slopes does not match. The margin is a choice
    made here; the paper's slopes pass it.
- id: figb-unregularized
  statement: Without regularization the parameter responses are much more uncertain and show little
    systematic scaling with the degree of alpha blocking, so that regularization is needed to see
    which parameters matter.
  source: Methods, Regularization of parameter differences, paragraph 1; S1 Appendix, Fig B
  quote: A straightforward least-squares fit of EC/EO pairs resulted in parameter differences between
    states that showed little systematic scaling with the degree of alpha blocking
  criterion: Fits by [F] with lambda 0 and 0.1, responses by [R], slopes by [G]. The uncertainty is the
    one the paper plots, the 25% to 75% interquartile range of a subject's 100 responses, and the
    slope error. Reproduced when, for all nine parameters, the median over subjects of the
    interquartile range and the slope error are both larger without regularization; partially
    reproduced when that holds for five to eight. "Little systematic scaling" has no stated limit
    and is not decisive, as the paper's own Fig B prints slopes several errors from zero for p_ei
    and eta; the Spearman correlation of each mean response with D_JS is reported for both cases.
- id: figb-slopes
  statement: In the unregularized fits the slopes of the responses on D_JS are -1.3 +/- 0.49 (tau_e),
    -0.57 +/- 0.51 (tau_i), 0.0038 +/- 0.48 (gamma_e), 0.47 +/- 0.5 (gamma_i), 0.88 +/- 0.5
    (Gamma_e), 0.49 +/- 0.4 (Gamma_i), -1 +/- 0.48 (p_ee), 1.8 +/- 0.43 (p_ei) and 2.5 +/- 0.29
    (eta).
  source: S1 Appendix, Fig B, slope printed in each panel
  inferred: The numbers are printed only inside the panels of Fig B; no sentence states them.
  expected:
  - quantity: unregularized slope, tau_e
    value: -1.3
    tolerance: 0.49
  - quantity: unregularized slope, tau_i
    value: -0.57
    tolerance: 0.51
  - quantity: unregularized slope, gamma_e
    value: 0.0038
    tolerance: 0.48
  - quantity: unregularized slope, gamma_i
    value: 0.47
    tolerance: 0.5
  - quantity: unregularized slope, Gamma_e
    value: 0.88
    tolerance: 0.5
  - quantity: unregularized slope, Gamma_i
    value: 0.49
    tolerance: 0.4
  - quantity: unregularized slope, p_ee
    value: -1.0
    tolerance: 0.48
  - quantity: unregularized slope, p_ei
    value: 1.8
    tolerance: 0.43
  - quantity: unregularized slope, eta
    value: 2.5
    tolerance: 0.29
  criterion: Fits by [F] with lambda 0, responses by [R], slopes by [G]; tolerances are the printed
    errors. Reproduced when all nine are within tolerance, partially reproduced when five to eight
    are. The penalty plays no part here, so the difference between Eq 12 and the code does not
    matter.
- id: figc-manhattan-distance
  statement: The total parameter response, the Manhattan distance between the eyes-closed and eyes-open
    parameter sets, increases with D_JS, with a slope of 1.2 +/- 0.04.
  source: Methods, Jensen-Shannon divergence as a measure of the degree of alpha blocking, paragraph
    3; S1 Appendix, Fig C
  quote: shows how the total parameter response (given by the Manhattan distance in parameter space, ∑ m
    |Δ θ m |, where m indexes state-distinct parameters) increases monotonically with D JS .
  expected:
  - quantity: slope of the summed absolute responses on D_JS
    value: 1.2
    tolerance: 0.09
  criterion: Regularized fits by [F]. Per fit, the sum over the nine state-distinct parameters of the
    absolute normalized responses [R]; per subject, mean and SD over the 100 fits; slope by [G]
    (Fig C legend; ComputeParameterManhattanDistancesStatistics.m). The tolerance is the printed
    error of 0.04 plus 0.05 for the rounding of 1.2 to two figures. "Monotonically" is read as in
    fig4-pei-slope, (a) a positive slope larger than its error and (b) a positive Spearman
    correlation. Reproduced when the slope is within tolerance and both hold; partially reproduced
    when both hold and the slope is outside tolerance.
- id: figd-optimal-lambda
  statement: The fitting error rises with the regularization parameter in an S shape, and the largest
    lambda whose median error does not exceed the 84% quantile of the unregularized errors is 0.1.
  source: Methods, Regularization of parameter differences, paragraph 5; S1 Appendix, Fig D
  quote: Our optimal regularization parameter is taken to be the largest value of λ where the median
    regularised fitting error does not exceed the 84% quantile of unregularized fitting errors. This
    corresponds to a value λ = 0.1.
  expected:
  - quantity: optimal lambda on the grid of 19 values
    value: 0.1
    tolerance: 0
  criterion: Fits by [F] at lambda 1e-5, 5e-5, 1e-4, 5e-4, 1e-3, 5e-3, 1e-2, 5e-2, 0.1, 0.5, 1, 5, 10,
    50, 100, 500, 1000, 5000 and 1e4 (README). The error is the first two terms of Eq 12. The
    regularized value at each lambda is the median over the 82 subjects of the error of the
    lowest-cost fit (ComputeRegularizedFittingErrors.m). The unregularized quantile is taken over
    all 82 x 100 kept fits (ComputeErrorStatistics.m); the Fig D legend can be read as the best fit
    per subject only, which is shown as a variant. The number of seeds per lambda is not stated; the
    deposited file keeps 10 sets per lambda, so the readings are (a) 100 seeds with the best 10%
    kept and (b) 1000 seeds as in the main fits. Reproduced when the rule gives 0.1 and the median
    error at the largest lambda exceeds that at the smallest; partially reproduced when the rule
    gives a neighbouring grid value (0.05 or 0.5). As the penalty of the code is half that of Eq
    12, the code's variant is shown for this claim as well.
- id: fig5-pei-most-sensitive
  statement: In forward calculations from the best fit of subject 25, the alpha rhythm is most sensitive
    to p_ei, and increasing p_ei gives less alpha-band power.
  source: Discussion, paragraph 2; Figure 5
  quote: Results show that the magnitude of the alpha rhythm is most sensitive to perturbations of p ei
    , with increasing p ei resulting in less alpha-band power.
  criterion: The lowest-cost regularized fit [F] of subject 25. Each EO state-distinct parameter in turn
    is moved by +3% and -3% of its Table 1 range, limited to the range, with the others held; the
    model spectrum is computed on a 0.025 Hz grid, and each perturbed spectrum is rescaled so that
    its values at the 73 data frequencies sum to 1 (ShowAlphaRhythmSensitivityToParameters.m). The
    paper judges the magnitude by eye. Readings are (a) the peak PSD in 8 to 13 Hz, the band the
    figure shows, and (b) the power summed over 8 to 13 Hz. Sensitivity is the difference in
    magnitude between the two perturbations. Reproduced when, under both readings, it is largest in
    size for p_ei and the +3% change lowers the magnitude; if they differ, (a) is the better
    supported, as the legend speaks of the amplitude. Because the best fit is one of many, the
    share of the 100 kept fits that give the same result is reported.
- id: fig5-pee-reversed
  statement: Perturbing p_ee has a similar type of effect on the alpha peak to perturbing p_ei, but
    reversed in sign and smaller.
  source: Figure 5 legend; Discussion, paragraph 2
  quote: The same perturbations applied to p ee had a similar type of effect, though reversed and to a
    smaller extent.
  criterion: The calculation and the two readings of fig5-pei-most-sensitive. Reproduced when raising
    p_ee raises the alpha magnitude and lowering it lowers the magnitude, and the difference between
    the two perturbations is smaller in size than for p_ei.
- id: fig5-gamma-frequency
  statement: The rate constants gamma_e and gamma_i control the frequency of the alpha rhythm but affect
    alpha-band power only weakly.
  source: Figure 5 legend
  quote: Alpha band power is only weakly affected by γ e or γ i though they both control the frequency.
  criterion: The calculation of fig5-pei-most-sensitive. Frequency is that of the largest PSD in 8 to 13
    Hz; power is summed over 8 to 13 Hz, as the sentence speaks of band power, and the peak PSD is
    shown as a variant. The paper gives no limits, so p_ei is the comparison, as it is the
    parameter the legend sets the others against and is said to have a comparatively small effect on
    the peak frequency. Reproduced when, for both gamma_e and gamma_i, the difference between the
    two perturbations is larger than that of p_ei in frequency and smaller in power. Partially
    reproduced when that holds for one of the two.
- id: gamma-i-identifiable-eyes-open
  statement: As in the eyes-closed data of the earlier study, the inhibitory rate constant gamma_i has a
    sharply peaked posterior in the eyes-open data when the EEG has a detectable alpha peak, and a
    posterior like the prior when it has none.
  source: Introduction, Neural population model, last paragraph (after Table 1)
  quote: This was reproduced here in the eyes-open data when the EEG had a detectable peak in the alpha
    band; if no peak was observed, the posterior distribution resembled the assumed prior
    distribution.
  criterion: No figure or number supports this sentence. The range of gamma_i in ref 33 is 0.01 to 0.5
    per ms (ref 33, Table 1), before the narrowing of Table 1 here, and the measure there is the
    Kullback-Leibler divergence of the posterior, a kernel density of the best 100 of 1000 fits,
    from the uniform prior. The fits are read as fits of each EO spectrum alone, as in ref 33. Open
    points are whether eta was fitted, with readings (a) no, the 22-parameter model of ref 33, and
    (b) yes, the 23-parameter model; and how a detectable peak was defined, which neither paper
    says, with subjects 25 (alpha still pronounced) and 80 (alpha absent), so described in the Fig 1
    legend, as the only cases the paper names. Reproduced when, under both (a) and (b), the
    divergence for gamma_i is larger in subject 25 than in subject 80, and in subject 25 is the
    largest of all the fitted parameters.
EOF
python tools/claims_check.py claims/hartoyo-2020.yaml paper/10.1371-journal.pcbi.1007662.txt
grep -n -i -e '—' -e '\brather\b' claims/hartoyo-2020.yaml; git status --short
python3 -c "
import yaml;c=yaml.safe_load(open('claims/hartoyo-2020.yaml'))['claims']
print(len(c),[sum(k in x for x in c) for k in('quote','inferred','statistics','criterion','expected')])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import re
t=open('claims/hartoyo-2020.yaml').read()
s=t[t.index('of Fig A, are')+13:t.index('# Methods common')]
n=[int(x) for x in re.findall(r'\d+',s)]
fig="6,34,96,48,100,82,86,76,15,31,75,14,56,7,97,59,25,64,52,41,16,94,84,26,93,95,28,24,57,107,71,9,72,66,98,35,92,106,89,8,70,105,23,18,40,79,74,10,17,77,20,30,62,65,61,38,109,2,43,47,50,21,80,90,42,11,104,27,108,78,87,3,44,1,85,54,60,81,4,55,29,91"
f=sorted(map(int,fig.split(',')))
print(len(n),len(set(f)),sorted(n)==f, set(n)^set(f))
E
```

```
82 82 True set()
```

**Agent**

I wrote `claims/hartoyo-2020.yaml`. It passes the schema and quote checker with 0 problems; nothing was committed.

**Text read**
- **Paper:** the version of record (PMC7217488), S1 Appendix (Figs A to D) and the reviewer response.
- **Figures:** the article PDF was not supplied, and the text lacks the numbers printed inside Figures 1 to 5. I read those figures on the journal's site.
- **Code:** the linked repository at commit `49c4f5b`, code files only. Its data files were not opened.
- **Cited methods:** ref 33 (Hartoyo 2019), which this paper defers to. It gives the Oz electrode, 4 s Hamming windows with 50% overlap, and selection by a clear alpha peak.

**Claims: 20** (19 findings and one registry link check)
- **Quotes:** 17 claims have one. Two are marked `inferred` because their numbers appear only in figure panels, and the link check has neither.
- **Statistics:** none. The paper reports no p-values or confidence intervals, only slopes with errors.
- **Criteria:** all 20 claims have one, and 8 also have expected values.

**Paper and code disagree**
- The code's regularization penalty is half that of Eq 12 at the same lambda. Eq 12 is the main result and the code's version is a variant. The paper's printed regularized numbers come from the code, so this could change outcomes.

**Left open, with the readings named**

| Detail | Readings or choice |
|---|---|
| Preprocessing | none mentioned, so none applied |
| Welch detrending | none, or segment mean removed |
| Run longer than 60 s | first 60 s, or whole run |
| Subject labels | taken as the dataset's subject numbers |
| Alpha magnitude (Figs 1 and 5) | band power, or peak PSD |
| "Generally" within the quantiles (Fig 2) | most bins pooled, or most bins in each spectrum |
| "Increases monotonically" | slope above its error, and positive rank correlation; both required |
| "Essentially zero" | slope within two errors of zero (my choice) |
| p_ee trend "restricted to low values" | low D_JS, or small response |
| Seeds per lambda (Fig D) | 100, or 1000 |
| Eyes-open gamma_i fit | with eta, or without |

Other limits the paper does not set are marked in the criteria as choices made here. Examples are the 0.9 alpha ratio, the p < 0.05 rank test and the dominance margin.

**Missing from the paper**
- The code that turns the EEG into spectra is not in the repository.
- The gamma_i eyes-open claim has no figure or number behind it, and "detectable peak" is undefined. Its criterion relies on subjects 25 and 80, the only suitable cases the paper describes.

**For the author:** the full fit is 82 subjects × 1000 swarm runs for each of two lambda values, plus the 19-value lambda scan. The authors used a supercomputer.

## End of run

35 turns, 3 minutes, $2.16 at API prices, result: success.
