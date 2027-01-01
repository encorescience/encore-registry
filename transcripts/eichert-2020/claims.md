# eichert-2020 · claims · run 52909166802

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls; ls -la paper claims | head -60; cat docs/protocol.md; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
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
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls claims/eichert* ; grep -n '^#' docs/protocol.md; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md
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

**Agent calls Bash**

```bash
head -c 25000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +25001 paper/*.txt | head -c 26000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +51001 paper/*.txt | head -c 12000; ls papers/datasets | grep -i eich; cat papers/datasets/eichert* targets/*ds002634* 2>/dev/null; mkdir -p $TMPDIR/s; cd $TMPDIR/s; python3 -I - <<'E'
import zipfile,glob,re,html
z=zipfile.ZipFile(glob.glob('paper/*.docx')[0])
print([ (i.filename,i.file_size) for i in z.infolist() if 'media' in i.filename or 'document' in i.filename])
d=z.read('word/document.xml').decode()
d=re.sub(r'</w:p>','\n',d);d=re.sub(r'</w:tc>',' | ',d);d=html.unescape(re.sub(r'<[^>]+>','',d))
open('supp.txt','w').write(d);print(d)
for i in z.infolist():
  if 'media' in i.filename: open(i.filename.split('/')[-1],'wb').write(z.read(i))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
R=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/907eb9ba-a2f1-40ee-a1b3-3c6d8334305e/tool-results/bfzxieyt8.txt; head -c 24000 $R | tail -c +2000
```

```
und consistently. One likely explanation is that explicitly instructing subjects to exhale might engage laryngeal muscles in such a way that no difference to laryngeal activity during vocalization can be observed. In the present study, the breathing pattern and rate were matched for all task conditions. Inhalation and exhalation were instructed on a screen and monitored using a breath belt. Although slight deviations in the shape of the breathing trace can be observed, the overall breathing traces were comparable across subjects and conditions. The deviations in breathing patterns observed in the basic localizer task suggest that breathing is less well controlled for compared with breathing during the syllable production task, where subjects produced the same utterance in different conditions.

Our results suggest that controversial findings within the neuroimaging literature can largely be explained by differences in experimental design. Several studies focused on the dorsal region as location of the “laryngeal motor cortex” or “larynx phonation area” ( Sörös et al. 2006 ; Brown et al. 2008 ; Kleber et al. 2013 ; Belyk and Brown 2014 ; Belyk et al. 2018 ). Brown et al. (2008 ) suggested the presence of a “dorsolateral” larynx representation on the crown of the precentral gyrus ( x = 50, y = –2, z = 37) and a “ventromedial” larynx representation in the central sulcus ( x = 44, y = –8, z = 34). Our results suggest, however, that activity in the gyral portion of the dorsal region is a residual breathing related signal and not specific for laryngeal activity during vocalization. When contrasting the “breathing only” condition, during which breathing was explicitly instructed, to the resting baseline with normal breathing, we found activity in a dorsal gyral region ( x = 55, y = 0, z = 43), which is presumably related to voluntary control of the diaphragm during instructed inhalation and exhalation ( Supplementary Fig. S1B ) ( Ramsay et al. 1993 ; Olthoff et al. 2008 ).
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
R=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/907eb9ba-a2f1-40ee-a1b3-3c6d8334305e/tool-results/bfzxieyt8.txt; tail -c +24001 $R; ls -la $TMPDIR/s; ls | head -40; ls papers | head; ls papers/datasets | head -5; grep -rl 'ds002634\|eichert' papers targets queue entries 2>/dev/null | head
```

```
parse-names":false,"suffix":""},{"dropping-particle":"","family":"Balsters","given":"Joshua H.","non-dropping-particle":"","parse-names":false,"suffix":""},{"dropping-particle":"","family":"Flavell","given":"Jonathan","non-dropping-particle":"","parse-names":false,"suffix":""},{"dropping-particle":"","family":"Cussans","given":"Emma","non-dropping-particle":"","parse-names":false,"suffix":""},{"dropping-particle":"","family":"Ramnani","given":"Narender","non-dropping-particle":"","parse-names":false,"suffix":""}],"container-title":"NeuroImage","id":"ITEM-1","issue":"1","issued":{"date-parts":[["2009","5","15"]]},"page":"39-46","publisher":"Academic Press","title":"A probabilistic MR atlas of the human cerebellum","type":"article-journal","volume":"46"},"uris":["http://www.mendeley.com/documents/?uuid=82b3ff01-a4e4-3d64-8970-53fdbae45fe1"]}],"mendeley":{"formattedCitation":"(Diedrichsen et al. 2009)","plainTextFormattedCitation":"(Diedrichsen et al. 2009)","previouslyFormattedCitation":"(Diedrichsen et al. 2009)"},"properties":{"noteIndex":0},"schema":"https://github.com/citation-style-language/schema/raw/master/csl-citation.json"}(Diedrichsen et al. 2009), all the activations observed are located in the anterior cerebellar lobule VI. This finding is consistent with previous neuroimaging studies that found activation of the anterior-superior aspect of cerebellum during speech movements ADDIN CSL_CITATION {"citationItems":[{"id":"ITEM-1","itemData":{"DOI":"10.1016/S0074-7742(08)60354-2","ISSN":"00747742","author":[{"dropping-particle":"","family":"Fiez","given":"Julie A.","non-dropping-particle":"","parse-names":false,"suffix":""},{"dropping-particle":"","family":"Raichle","given":"Marcus E.","non-dropping-particle":"","parse-names":false,"suffix":""}],"container-title":"International Review of Neurobiology","id":"ITEM-1","issued":{"date-parts":[["1997"]]},"page":"233-254","title":"Linguistic Processing","type":"chapter","volume":"41"},"uris":["http://www.mendeley.com
[... 173 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import glob
t=open(glob.glob('paper/*.txt')[0]).read()
i=t.find('air-puff stimulation')
print(t[i:i+1000000][:28000])
E
grep -n -i -o '.\{80\}\(github\|git\.\|gitlab\|wellcomeopen\|openneuro\|code avail\|data avail\|zenodo\).\{120\}' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls claims | grep -E 'ds|openneuro' | head; grep -ln 'FSL\|FEAT' claims/*.yaml | head; grep -n -A12 'ds002634' targets/openneuro.json | cut -c1-600 | head -40
```

```
bardsley-2018.yaml
brands-2024.yaml
richardson-2018.yaml
claims/aerts-2018.yaml
claims/bierlich-2024.yaml
claims/dalley-2026.yaml
claims/duncan-2009.yaml
claims/heeringa-2024.yaml
claims/hubner-2017.yaml
claims/jacobsen-2022-mobile.yaml
claims/jahfari-2019.yaml
claims/mascalchi-2018.yaml
claims/schneider-2019.yaml
35125:   "id": "ds002634",
35126-   "name": "Project_larynx",
35127:   "url": "https://openneuro.org/datasets/ds002634/versions/3.0.0",
35128:   "doi": "10.18112/openneuro.ds002634.v3.0.0",
35129-   "published_version": "3.0.0",
35130-   "git_commit": "e040ef5a530a1e4af1efafb5fe74bdeb063271ed",
35131-   "versions": 6,
[... 9 more lines not kept]
```

**Agent**

I have read the full text and the supplement. Next is the paper's linked code, plus the supplementary figures and the brief dataset description.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p code && cd code && (timeout 120 git clone https://git.fmrib.ox.ac.uk/neichert/project_larynx.git 2>&1 | tail -5); ls -la; cd project_larynx 2>/dev/null && git log -3 --format='%H %ad %s' && git ls-files | head -200
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def f(o):
  if isinstance(o,dict):
    if o.get('id')=='ds002634': return o
    o=o.values()
  elif not isinstance(o,list): return
  for x in o:
    r=f(x)
    if r: return r
r=f(d)
print({k:(str(v)[:800]) for k,v in r.items() if k in('id','name','description','tasks','modalities','subjects','references','papers')})
E
```

**Agent calls Read**

```json
{
 "file_path": "claims/jahfari-2019.yaml",
 "limit": 90
}
```

```
Cloning into 'project_larynx'...
total 12
drwxr-xr-x 3 runner runner 4096 Dec 31 05:40 .
drwx------ 8 runner runner 4096 Dec 31 05:40 ..
drwxr-xr-x 3 runner runner 4096 Dec 31 05:40 project_larynx
844974f4a5f7409eac2d5b3d973896261df7c61c Tue Jul 7 10:22:30 2020 +0100 initial commit with scripts
LICENSE.md
MPM_process_maps.sh
README.md
beh_audio.py
beh_breathing.py
beh_motion.py
func_ROIs.sh
func_dist_reliability.py
func_plot_MPM_values.py
func_task_surf.sh
mpm_stats.r
timing_file_to_BIDS_events.py
Shell cwd was reset to
```

```
{'id': 'ds002634', 'name': 'Project_larynx', 'modalities': "['mri']", 'subjects': '20', 'tasks': "['ArtVoc', 'Factorial']", 'papers': "[{'doi': '10.1093/cercor/bhaa182', 'title': 'Mapping Human Laryngeal Motor Cortex during Vocalization', 'relation': 'metadata', 'resource_type': 'JournalArticle', 'preprint': False, 'pmid': '32728706', 'pmcid': 'PMC7610685'}]"}
```

```
1	# Claims for Jahfari, Theeuwes & Knapen (2019), "Learning in Visual Regions as Support for the Bias
2	# in Future Value-Driven Choice", Cerebral Cortex, doi:10.1093/cercor/bhz218, on OpenNeuro ds002543.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record as served by PubMed Central (PMC7175016, JATS flattened to text:
7	# main text, legends, Methods) and the supplement (PDF, Supplementary Figures 1 to 6). The images of
8	# the main figures were not supplied. They were read in the authors' revised manuscript, kept in their
9	# code repository (Pearl3T, RMD_Draft/CerCor/Jahfarieetal2019_CerebralCortex_R1.pdf). A value taken
10	# from that manuscript only is said to be so. The supplement is not in the text the quote checker
11	# reads, so findings stated only there carry an "inferred" note.
12	# Not available: Jahfari et al. (2018), doi:10.1093/cercor/bhy076, to which the paper refers for the
13	# single-trial BOLD estimates and the full model fit. It is not under paper/, is not open access, and
14	# its preprint (bioRxiv 199299) could not be fetched. What rests on it is open (O1, O2, O5).
15	#
16	# Code read, both repositories linked in Notes.
17	# - github.com/sarajahfari/Pearl3T at b9570f9: behavioural statistics, the call that fits the Stan
18	#   model, all Random Forest (RF) scripts but one, and processed data (behaviour, single-trial BOLD
19	#   per region, forest outputs), which were not opened. The Stan model, the raw behaviour and the
20	#   ROI templates are iCloud placeholders without content.
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/project_larynx && wc -l *; cat README.md func_ROIs.sh mpm_stats.r
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/project_larynx && cat func_plot_MPM_values.py
```

```
21 LICENSE.md
  157 MPM_process_maps.sh
    7 README.md
  132 beh_audio.py
  250 beh_breathing.py
   46 beh_motion.py
  192 func_ROIs.sh
   68 func_dist_reliability.py
  145 func_plot_MPM_values.py
  158 func_task_surf.sh
   41 mpm_stats.r
   87 timing_file_to_BIDS_events.py
 1304 total
This repository contains processing code for the following publication:

Eichert N, Papp D, Mars RB & Watkins KE (2020) Mapping human laryngeal motor cortex during vocalization. Cerebral Cortex (accepted). 

Processing code is stored in the subfolder /scripts. This folder also contains the file `code_instructions.md`, which contains information of how to run the code.

For further questions, please contact Nicole Eichert at [removed: an e-mail address].
[... 233 more lines not kept]
```

```
'''derive the plots for cortical microstructure (Figure 5)'''

import numpy as np
import os
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from scipy.spatial.distance import cityblock

# ----------
# overhead
# ----------
rootdir = '/myDir/project_larynx'

colour_list = np.array([[0.,   0.6,  1.  ],
                         [0.,   0.7,  0.  ],
                         [0.,   0.63, 0.68],
                         [0.,   0.67, 0.34],
                         [0.68, 0.4,  1.  ],
                         [0.68, 0.5,  0.  ],
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/project_larynx && cat func_dist_reliability.py func_task_surf.sh
```

```
'''quantify reliability of peaks between tasks in individuals'''

import numpy as np
import os
import sys
import pdb
import subprocess
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import nibabel as nib

rootdir = '/myDir/project_larynx'

GD = os.path.join(rootdir, 'derivatives', 'group')
distances_fname = os.path.join(GD, 'func', 'reliability.pkl')
tmpfilename = os.path.join(GD, 'func', 'reliability.func.gii')

colour_list = np.array([[0.,   0.6,  1.  ],
                         [0.,   0.7,  0.  ],
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/project_larynx && cat MPM_process_maps.sh timing_file_to_BIDS_events.py beh_motion.py; head -60 beh_breathing.py
```

```
'''Process MPM maps that had been derived from the hMRI toolbox.
run first for all subjects:   fsl_sub bash MPM_process_maps.sh $subj --pre
Then check registration quality.
Then run:   fsl_sub bash MPM_process_maps.sh $subj $map $hemi --surf
To create average map:
bash process_MPM.sh --group $map $hemi'''

# parse option
getoption() {
  sopt="--$1"
  shift 1
  for fn in $@ ; do
  	if [[ -n $(echo $fn | grep -- "^${sopt}=") ]] ; then
      echo $fn | sed "s/^${sopt}=//"
      return 0
    elif [[ -n $(echo $fn | grep -- "^${sopt}$") ]] ; then
      echo "TRUE" # if not string is given, set it the value of the option to TRUE
      return 0
  	fi
  done
[... 331 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/jahfari-2019.yaml",
 "offset": 90,
 "limit": 110
}
```

```
90	# Details the paper and its code leave open, with the readings its text allows. Each reading is run.
91	# O1 Starting Q. Readings: (a) 0.5 for all faces; (b) 0. If the dataset's event files carry the
92	#    paper's own trial values (roi.py reads columns Q_chosen, Q_notchosen and RPE from them), (c)
93	#    those values. Between (a) and (b) the paper best supports (a): in the example of Figure 1c (image
94	#    read in the manuscript) the first trial has negative feedback and an RPE of about -0.5, where a
95	#    start at 0 would give 0.
96	# O2 Single-trial BOLD ("averaged normalized beta estimate across voxels in each ROI"; the
97	#    preprocessing is in Jahfari et al. 2018). Readings: (a) one GLM with a regressor per trial; (b)
98	#    one GLM per trial, with that trial against all others. "Normalized" can be (a) percent signal
99	#    change (Figure 2 legend) or (b) a z or t value per voxel.
100	# O3 Voxel weights in M3. The text says both "binary masks" and "weighting voxels according to ROI
101	#    probability masks". Readings for the striatal and cortical templates: (a) unweighted mean, as
102	#    in the code (signal selection "hard"); (b) weighted by atlas probability. For OC and FFA: (a)
103	#    weights are the positive localizer values above 2.0 (code); (b) all localizer t-values.
104	# O4 Design of the group GLM in M5. Readings: (a) intercept only, a one-sample test; (b) intercept
105	#    with z-scored beta, alpha_gain and alpha_loss as covariates (pearl/rl/plot.py), testing the
106	#    intercept.
107	# O5 Optimal choice in transfer. "Higher value" can be (a) by the feedback scheme, A > C > E > F > D
108	#    > B; (b) by each participant's own end-of-learning Q.
109	# O6 Forest for the rankings and for Figure 6c. Readings: (a) one forest (the code uses seed 891 for
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/project_larynx && sed -n 60,250p beh_breathing.py; head -40 beh_audio.py; bash -n func_ROIs.sh; cd ../../s; python3 -c "
from PIL import Image
import glob
for f in sorted(glob.glob('*.png')):
  i=Image.open(f);print(f,i.size)"
```

```
Exit code 1
        for con in set(task_segments.condition):
            plt.subplot(2, 2, con)
            plt.title(lables[con - 1], fontsize=20)
            # x-tick spacing 5 s
            plt.xticks(np.linspace(0, samples_condition, 7, dtype=int), (np.linspace(0, samples_condition, 7) / fs).astype(int), fontsize=20)
            plt.yticks([])
            # vetrical line after 22 s
            plt.axvline(x=22 * fs, color='black', linestyle='--')

            # loop over subjects
            for sub, sub_row in subs.iterrows():
                # derive numerical values of segment
                a = task_segments['seg'].loc[(task_segments['condition'] == con) & (task_segments['id'] == sub_row.id)].values
                my_matrix_sub = np.array(a[0])
                # loop over repetitions for condition and add to matrix
                for i in range(1, a.shape[0]):
                    new_row = np.append(np.array(a[i]), np.empty((1, samples_condition - len(np.array(a[i])))) * np.nan)
                    new_row = new_row / max(new_row)
                    my_matrix_sub = np.vstack([my_matrix_sub, new_row])
[... 217 more lines not kept]
```

**Agent calls Bash**

```bash
echo $TMPDIR; cd $TMPDIR/s; timeout 60 curl -sIL "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7610685/supplementaryFiles" | head -5; timeout 60 curl -sL -o pre.json "https://api.biorxiv.org/pubs/biorxiv/10.1093/cercor/bhaa182"; head -c 600 pre.json
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/image1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/image2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/image4.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
grep -n -i 'not supplied\|supplement' claims/*.yaml | grep -i 'checker\|docx' | head -5; grep -n 'supp' tools/claims_check.py .github/workflows/*.yml | head
```

```
claims/allen-2026.yaml:1001:  - Checker. The one VALUE NOT FOUND (fig1e-blood-pco2, -1655.776) is printed so in Supplementary Table 2; the checker formats it as -1655.78. Unchanged.
claims/aminoff-2015.yaml:863:  - No change to the four supplement quotes (tables2-, tables3- and the two figs2-). The checker does not find them in the main text. They were read in the S1 Supporting Methods PDF, and the checker finds them in a transcription of those passages made by hand for this check, as no PDF text extractor was available.
claims/bakalar-2023.yaml:8:# supplement file, the Supplemental Methods (NIHMS1900413-supplement-SUPP_METHODS.docx), which
claims/behar-2018.yaml:7:# flattened to paper/10.3389-fphys.2018.01001.txt), with its supplement (Table_1.docx, the
claims/blakey-2025.yaml:7:# Supporting Information (Data S1, cdev70020-sup-0001-supinfo.docx: supplementary methods, Tables
tools/claims_check.py:8:files (a paper and its supplement) are searched together. A value printed in a form the
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/image3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > claims/eichert-2020.yaml <<'E'
# Claims for Eichert, Papp, Mars & Watkins (2020), "Mapping Human Laryngeal Motor Cortex during
# Vocalization", Cerebral Cortex, doi:10.1093/cercor/bhaa182, on OpenNeuro ds002634.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC7610685, JATS flattened to text: main text,
# Methods, legends) and the supplement (EMS122731-supplement-Supplementary_Data.docx: Figures S1 to
# S3, Table S1, ROI definitions). The images of main Figures 1 to 5 were not supplied; what is said of
# them comes from the text and legends. The supplement is not in the text the quote checker reads, so
# findings stated only there carry an "inferred" note.
#
# Code read: git.fmrib.ox.ac.uk/neichert/project_larynx at 844974f (single commit, 2020-07-07):
# breathing traces, audio scoring, count maps (func_task_surf.sh), individual peaks (func_ROIs.sh),
# reliability, MPM surface mapping, Figure 5 values (func_plot_MPM_values.py), statistics
# (mpm_stats.r). It holds no FEAT design files, no ROI masks, no script that reads values out at the
# peaks, and no discriminant analysis. func_ROIs.sh as published lacks a closing "fi" and does not run.
# Seen of the dataset: its title and the registry's archive record, which names two tasks (ArtVoc and
# Factorial). No data and no file list. The hand localizer (Judgement in the code) is not named there;
# whether its data are held is for the author to find.
#
# Data the paper used (Methods).
# - 20 adults (12 female, 18 to 40 years, 5 left-handed). MPM data of one subject were excluded for
#   motion (the code drops subject 19 from all Figure 5 analyses), so n = 19 in Figure 5.
# - Task 1, syllable production (Factorial): 750 volumes, 10 min. Overt speech, silent mouthing, vowel
#   production, covert speech; 22 s blocks (four cycles of 1.5 s inhale and 4 s exhale), each followed
#   by 8 s rest with normal breathing; five blocks per condition.
# - Task 2, basic localizer (ArtVoc): 600 volumes, 8 min. Tongue retraction, lip protrusion, vowel /i/,
#   breathing only; same timing; four blocks per condition.
# - Hand localizer: a phonological and semantic judgement task of 9 min with right-hand button presses.
# - fMRI: 3 T, TR 0.8 s, multiband 6, 2.4 mm, with fieldmap. Structural: T1w and T2w at 1 mm; MPM
#   (PDw, MTw, T1w multi-echo, with B1 and B0 maps) at 1 mm.
# - Respiratory belt and pulse (500 Hz); audio recordings in both vocal tasks (22050 Hz).
#
# Shared methods, cited in the criteria by letter.
# M1 First level (Methods, fMRI Data Analysis): FSL FEAT; MCFLIRT, BET, 5 mm FWHM smoothing, grand-mean
#    scaling, 90 s high-pass, fieldmap unwarping; FILM GLM with motion parameters and one regressor per
#    outlier volume from fsl_motion_outliers. Rest is the unmodelled baseline.
# M2 Contrasts (same section). Articulation = (overt - vowel) + (mouthing - covert). Vocalization =
#    (overt - mouthing) + (vowel - covert). Task 2: tongue, lip and vowel, each minus breathing only.
#    Hand: all button-press conditions against rest. Figure S1 also has each condition against rest.
# M3 Group maps (Methods, Volumetric Group Average Activation Maps): FLIRT and FNIRT to MNI152 2 mm,
#    FLAME stage 1 mixed effects, voxelwise z > 3.5 uncorrected. "Separate" means that the two peaks
#    are in different suprathreshold clusters (26-neighbour connectivity, the FSL cluster default, a
#    standard choice).
# M4 Count maps (Methods, Surface Group Count Maps): each subject's z map thresholded voxelwise at P <
#    0.05 corrected (ptoz with the resel count in func_task_surf.sh), projected to the native
#    midthickness surface, resampled to 32k fs_LR, binarized, summed, shown at n > 4 subjects. The code
#    projects and resamples the z map first and thresholds afterwards; that order is a variant.
# M5 Individual maxima (Methods, Individual Surface Activation Maxima; supplement, Regions-of-interest):
#    voxel of highest uncorrected z in an ROI in functional space. Hand, lip, tongue: FreeSurfer
#    Destrieux central sulcus. Dorsal larynx: that ROI between MNI z = 30 and 50. Ventral larynx: a
#    hand-drawn ROI (O4). Larynx maxima come from the vocalization contrast, with a sphere around the
#    subject's tongue maximum masked out (O5). The maximum is mapped to the native surface, smoothed at
#    1 mm and binarized to a small patch.
# M6 Surface maps (Methods, Structural MRI Analysis; MPM_process_maps.sh): HCP pipeline; T1w/T2w, MPM MT,
#    R1 and R2* (hMRI toolbox; R2s_OLS in the code) mapped with the myelin-style option, and cortical
#    thickness; all smoothed at 4 mm FWHM on the surface.
# M7 Values at maxima (Methods, Cortical Surface Features): mean of each native map within the patch, per
#    subject, hemisphere and ROI. z-scores: the text says "in each map and each ROI", which would set
#    every ROI mean to zero and leave no ROI effect to test. The code z-scores within each map over all
#    subjects, hemispheres and ROIs, the hand included, and that is followed.
# M8 Mixed model (Methods; mpm_stats.r): lmerTest, value ~ ROI * hemi * map + (1|subj), ROI = dorsal
#    larynx, lip, tongue, ventral larynx (no hand); anova() with its defaults; emmeans pairs with Tukey
#    adjustment. For thickness, value ~ ROI * hemi + (1|subj).
# M9 Sensory exclusion (Methods; func_plot_MPM_values.py): maxima with thickness below 2 mm are removed
#    from all maps, and z-scores are computed again on what is left.
#
# Details the paper and its code leave open, with the readings its text allows. Each reading is run.
# O1 First-level model: the haemodynamic response function and temporal derivatives are not named.
#    Readings: (a) FEAT's default gamma function with temporal derivative; (b) double-gamma, without
#    derivative. The metric of fsl_motion_outliers is not named either; its default (refrms) is a
#    standard choice. The code writes breathing regressors to file, but the Methods do not list them in
#    the GLM, so none are used.
# O2 The "somatomotor strip" searched for group maxima is not defined. Readings: (a) the highest voxel in
#    the Destrieux precentral and postcentral gyri, central sulcus and subcentral gyrus in MNI space; (b)
#    the local maximum nearest the printed coordinate. Where a dorsal and a ventral peak are reported,
#    dorsal is z 30 to 50 (the supplement's dorsal ROI) and ventral is below z = 30.
# O3 Tolerance on coordinates: 10% is meaningless near zero, so 5 mm per axis is used, the smoothing
#    kernel of M1. "Near" is a distance below 10 mm, the distance the paper calls high reliability.
# O4 The hand-drawn ventral ROI is not in the code. Its rules (supplement): ventral central sulcus and
#    adjacent gyri, from the inferior precentral sulcus to the postcentral gyrus, below a horizontal plane
#    at the usual level of the posterior ramus of the inferior precentral sulcus, clear of auditory and
#    inferior frontal cortex. Readings: (a) the authors' own masks or peaks, if the dataset holds them;
#    (b) an ROI built from these rules with Destrieux labels, its dorsal plane at z = 30, the lower
#    limit of the dorsal ROI.
# O5 Tongue sphere: "7 voxels diameter" in the supplement (16.8 mm at 2.4 mm voxels); the code passes 7 to
#    fslmaths -kernel sphere, a radius of 7 mm. The supplement is the main result, the code a variant.
# O6 Value at a maximum: the Methods take the mean in the patch; the code reads files named "_max_s.txt",
#    whose making is not in the repository. The value at the peak vertex is shown as a variant.
# O7 Rows in the mixed models: 19 subjects, 4 ROIs, 2 hemispheres and 4 maps give 608 rows, and the paper's
#    denominator df of 600 is not explained. The attempt reports its own rows and df.
# Not made into claims: the absent effect of map in M8 (F < 1), which z-scoring within each map brings
# about by itself; the spurious white-matter activity; and the assignment of the ventral larynx to
# premotor cortex (BA 6), which the paper gives as speculation.
schema_version: 2
paper: doi:10.1093/cercor/bhaa182
claims:
- id: audio-compliance
  statement: All subjects vocalized in the conditions that called for it and were silent in the others,
    in both vocal tasks.
  source: Results, Auditory Recordings
  quote: All subjects vocalized as instructed during the conditions that involved vocalizations in both
    tasks. In all other conditions, subjects remained silent, as instructed.
  criterion: The audio of each task block is scored by listening (Methods, Behavioral Data Analysis;
    beh_audio.py). Reproduced when every subject with a recording vocalizes in the overt speech and
    vowel blocks and is silent in the mouthing, covert speech, tongue, lip and breathing blocks. The
    paper gives no rule for single lapses, so the readings are (a) no block departs and (b) no
    condition of any subject departs in most of its blocks.
- id: fig1c-four-breathing-cycles
  statement: In every condition of both tasks, four breathing cycles are visible in the 22 s of
    instructed breathing.
  source: Figure 1C; Results, Breathing during Vocalization Tasks
  quote: As expected for all conditions in both tasks, four breathing cycles were visible in the first 22
    s, during which breathing was instructed.
  criterion: Belt traces cut into 30 s segments from block onset, demeaned, each divided by its maximum,
    averaged per subject and condition, then over subjects (Figure 1C legend; beh_breathing.py, which
    also low-pass filters at 50 Hz). Reproduced when the group mean of each of the eight conditions has
    four peaks in the first 22 s. The paper judged this by eye; the traces are shown.
- id: fig1c-breathing-shape
  statement: Breathing traces were similar in shape and variability across conditions, with some
    differences. Exhalation was more gradual in vowel production than in the other conditions of the
    basic localizer, and more gradual in the syllable task than in the basic localizer.
  source: Figure 1C; Results, Breathing during Vocalization Tasks
  quote: shape of the trace and variability were similar across all conditions, but some differences were
    observed. For example, in the vowel production condition of the basic localizer task, exhalation was
    more gradual and less rapid than in the other four conditions. All four conditions in the syllable
    production task showed a more gradual exhalation pattern than in the basic localizer task.
  criterion: Traces as in fig1c-four-breathing-cycles. The paper judged them by eye and gives no measure.
    For gradual exhalation the readings are (a) the steepest fall of the group mean trace within the
    exhalations and (b) the time it takes to fall from peak to trough. Reproduced when, under both,
    vowel production is the most gradual condition of the basic localizer and each syllable condition
    is more gradual than each of the other basic localizer conditions; partially reproduced when one of
    the two differences holds. Similarity is shown and not scored, as the paper sets no limit for it.
    "The other four conditions" is a slip in the paper, as that task has three others.
- id: fig2a-vocalization-two-regions
  statement: Vocalization, with breathing and articulation controlled, activates two separate regions
    of the somatomotor strip in both hemispheres, one dorsal in the central sulcus and one more
    anterior and ventral.
  source: Figure 2A; Results, Syllable Production Task, Volumetric Results, paragraph 2
  quote: The main contrast for vocalization showed activity in two somatomotor regions in both
    hemispheres ... one located within a dorsal region of central sulcus and a second located in a more
    anterior-ventral region. ... The dorsal and ventral activations were separate and did not appear to
    be connected.
  criterion: Vocalization contrast (M1, M2, O1), group map at z > 3.5 (M3). Reproduced when each
    hemisphere has a suprathreshold dorsal and a suprathreshold ventral peak (O2), the ventral one more
    anterior, in different clusters. Partially reproduced when both peaks are present in both
    hemispheres but connected in one or both, or when they are present and separate in one only.
- id: tables1-vocalization-peaks
  statement: The group maxima for vocalization are at MNI (-40, -16, 36) and (43, -13, 38) dorsally and
    at (-58, -2, 18) and (60, -2, 16) ventrally.
  source: Supplementary Table S1, rows vocalization (dorsal) and vocalization (ventral)
  inferred: Coordinates from Supplementary Table S1; no sentence of the main text states them, except the
    right dorsal one in the Discussion.
  depends_on:
  - fig2a-vocalization-two-regions
  expected:
  - {quantity: left dorsal x, value: -40, tolerance: 5, unit: mm}
  - {quantity: left dorsal y, value: -16, tolerance: 5, unit: mm}
  - {quantity: left dorsal z, value: 36, tolerance: 5, unit: mm}
  - {quantity: right dorsal x, value: 43, tolerance: 5, unit: mm}
  - {quantity: right dorsal y, value: -13, tolerance: 5, unit: mm}
  - {quantity: right dorsal z, value: 38, tolerance: 5, unit: mm}
  - {quantity: left ventral x, value: -58, tolerance: 5, unit: mm}
  - {quantity: left ventral y, value: -2, tolerance: 5, unit: mm}
  - {quantity: left ventral z, value: 18, tolerance: 5, unit: mm}
  - {quantity: right ventral x, value: 60, tolerance: 5, unit: mm}
  - {quantity: right ventral y, value: -2, tolerance: 5, unit: mm}
  - {quantity: right ventral z, value: 16, tolerance: 5, unit: mm}
  criterion: Maxima of the group map (M3) found as in O2, tolerance as in O3. Reproduced when all four
    peaks are within tolerance on every axis; partially reproduced when at least two are, or when all
    four are near (below 10 mm).
- id: fig2a-vocalization-auditory
  statement: Vocalization also activates parts of the superior temporal gyrus, presumed to reflect
    hearing one's own voice.
  source: Figure 2A and legend; Results, Syllable Production Task, Volumetric Results, paragraph 2
  quote: Portions of the superior temporal gyrus were also activated during vocalization.
  criterion: Vocalization contrast, group map at z > 3.5 (M1 to M3). Reproduced when suprathreshold
    voxels lie in the superior temporal gyrus of both hemispheres (Destrieux labels, the atlas the
    paper uses); partially reproduced when in one only. The text does not name the side.
- id: fig2a-articulation-midportion
  statement: Supralaryngeal articulation activates the midportion of the central gyrus, with maxima at
    MNI (-50, -12, 32) and (54, -2, 32).
  source: Figure 2A; Results, Syllable Production Task, Volumetric Results, paragraph 1; Supplementary
    Table S1, row articulation
  quote: The main contrast for articulation showed activity in the midportion of the central gyrus.
  expected:
  - {quantity: left x, value: -50, tolerance: 5, unit: mm}
  - {quantity: left y, value: -12, tolerance: 5, unit: mm}
  - {quantity: left z, value: 32, tolerance: 5, unit: mm}
  - {quantity: right x, value: 54, tolerance: 5, unit: mm}
  - {quantity: right y, value: -2, tolerance: 5, unit: mm}
  - {quantity: right z, value: 32, tolerance: 5, unit: mm}
  criterion: Articulation contrast, group map at z > 3.5 (M1 to M3, O1), maxima as in O2, tolerance as
    in O3. Reproduced when both maxima are suprathreshold and within tolerance on every axis; partially
    reproduced when both are suprathreshold and near (below 10 mm), or one is within tolerance.
- id: fig2b-articulation-overlap
  statement: Vertices in the midportion of the central sulcus are activated during articulation in 19 of
    20 subjects.
  source: Figure 2B; Results, Syllable Production Task, Surface Results
  quote: several vertices in the midportion of the central sulcus were commonly activated during
    articulation in 19 of 20 subjects
  expected:
  - quantity: maximum of the articulation count map in the central sulcus
    value: 19
    tolerance: 2
    unit: subjects
  criterion: Count map of the articulation contrast (M4), maximum over the central sulcus of both
    hemispheres. The tolerance is 10% of the 20 subjects counted.
- id: fig2b-vocalization-count-map
  statement: The vocalization count map has separate dorsal and ventral regions, with less overlap
    between subjects and smaller individual areas than articulation.
  source: Figure 2B; Results, Syllable Production Task, Surface Results
  quote: The group count map for vocalization showed separate dorsal and ventral regions robustly
    activated across the group. In the main contrast for vocalization, there was greater variability in
    the exact location of activity above threshold, and the areas activated in individuals were smaller
    than for the main contrast for articulation. This resulted in less overlap of activated vertices for
    the vocalization group maps.
  criterion: Count maps (M4) at n > 4. Reproduced when, in both hemispheres, a dorsal and a ventral
    cluster of the vocalization map are present in the somatomotor strip and share no vertices or
    edges, the maximum count in the strip is lower than for articulation, and the median over subjects
    of the suprathreshold area in the strip is smaller than for articulation. Partially reproduced when
    the overlap and area differences hold but the clusters are not separate or not both present. The
    strip is that of O2 (a).
- id: fig3a-lip-tongue-somatotopy
  statement: Lip and tongue movements activate distinct peaks in the midportion of the central sulcus,
    the tongue more ventral than the lips in both hemispheres.
  source: Figure 3A; Results, Basic Localizer Task, Volumetric fMRI Results, paragraph 1
  quote: We found distinct activation peaks that followed the predicted somatotopic organization in the
    midportion of the central sulcus with the tongue representation more ventral than the lip
    representation in both hemispheres
  criterion: Tongue and lip against breathing only, group maps at z > 3.5 (M1 to M3, O1), maxima as in O2.
    Reproduced when both maxima are suprathreshold and the tongue has the lower z coordinate in both
    hemispheres; partially reproduced when that holds in one.
- id: tables1-lip-tongue-peaks
  statement: The group maxima are at MNI (-48, -10, 40) and (50, -8, 36) for the lips and at (-52, -11,
    28) and (56, -4, 30) for the tongue.
  source: Supplementary Table S1, rows lip and tongue
  inferred: Coordinates from Supplementary Table S1; no sentence states them.
  depends_on:
  - fig3a-lip-tongue-somatotopy
  expected:
  - {quantity: lip left x, value: -48, tolerance: 5, unit: mm}
  - {quantity: lip left y, value: -10, tolerance: 5, unit: mm}
  - {quantity: lip left z, value: 40, tolerance: 5, unit: mm}
  - {quantity: lip right x, value: 50, tolerance: 5, unit: mm}
  - {quantity: lip right y, value: -8, tolerance: 5, unit: mm}
  - {quantity: lip right z, value: 36, tolerance: 5, unit: mm}
  - {quantity: tongue left x, value: -52, tolerance: 5, unit: mm}
  - {quantity: tongue left y, value: -11, tolerance: 5, unit: mm}
  - {quantity: tongue left z, value: 28, tolerance: 5, unit: mm}
  - {quantity: tongue right x, value: 56, tolerance: 5, unit: mm}
  - {quantity: tongue right y, value: -4, tolerance: 5, unit: mm}
  - {quantity: tongue right z, value: 30, tolerance: 5, unit: mm}
  criterion: Maxima as in O2, tolerance as in O3. Reproduced when all four peaks are within tolerance on
    every axis; partially reproduced when at least two are, or when all four are near (below 10 mm).
- id: tables1-hand-peak
  statement: Button presses with the right hand have their left-hemisphere maximum at MNI (-38, -21, 57).
  source: Supplementary Table S1, row hand
  inferred: Coordinates from Supplementary Table S1; no sentence states them.
  expected:
  - {quantity: hand left x, value: -38, tolerance: 5, unit: mm}
  - {quantity: hand left y, value: -21, tolerance: 5, unit: mm}
  - {quantity: hand left z, value: 57, tolerance: 5, unit: mm}
  criterion: All button-press conditions against rest (M1 to M3), maximum as in O2, tolerance as in O3.
    Reproduced when it is within tolerance on every axis; partially reproduced when it is near (below
    10 mm).
- id: fig3a-tongue-overlaps-articulation
  statement: Activity during tongue movement in the basic localizer overlaps with the articulation
    contrast of the syllable task.
  source: Figure 3A; Results, Basic Localizer Task, Volumetric fMRI Results, paragraph 1
  quote: The location of the activity during tongue movement overlapped with the result of the main
    contrast for articulation in the syllable production task
  criterion: Group maps of both contrasts at z > 3.5 (M1 to M3). The paper gives no measure of overlap.
    Readings are (a) the suprathreshold regions share voxels in the somatomotor strip and (b) the group
    maximum of each lies inside the suprathreshold region of the other. Reproduced when both hold in
    both hemispheres; the Dice coefficient is reported.
- id: fig3a-vowel-regions
  statement: Vowel production, against breathing only, activates a central dorsal region, a ventral region
    anterior to the central sulcus and superior temporal cortex in both hemispheres; the dorsal
    activity is found in the sulcus and on the precentral gyrus.
  source: Figure 3A; Results, Basic Localizer Task, Volumetric fMRI Results, paragraph 2
  quote: Vowel production induced activity bilaterally in a central dorsal region, a ventral region
    anterior to the central sulcus, and in superior temporal cortex. Within the dorsal region, activation
    is found both in the central sulcus and on the precentral gyrus.
  criterion: Vowel against breathing only, group map at z > 3.5 (M1 to M3, O1). Reproduced when both
    hemispheres have suprathreshold voxels in the dorsal strip (z 30 to 50, in both the Destrieux
    central sulcus and precentral gyrus), in the ventral strip (below z = 30) and in superior temporal
    cortex. Partially reproduced when the dorsal and ventral regions are present in both hemispheres
    but another part fails.
- id: fig3a-vowel-connected
  statement: In the group average map for vowel production the dorsal and ventral larynx regions appear
    connected, with residual activity along the ventral central sulcus.
  source: Results, Basic Localizer Task, Volumetric fMRI Results, paragraph 2
  quote: In the group average map, and at the statistical threshold used, the dorsal and ventral larynx
    representations appeared to be connected, with residual activity along the ventral central sulcus.
  depends_on:
  - fig3a-vowel-regions
  criterion: Same map. Connected means that the dorsal and ventral peaks are in one cluster at z > 3.5
    (M3). The text does not say in which hemisphere. Readings are (a) in both and (b) in at least one.
- id: tables1-vowel-peaks
  statement: The group maxima for vowel production are at MNI (-42, -16, 40) and (50, -6, 40) dorsally and
    at (-58, -2, 20) and (58, -4, 18) ventrally.
  source: Supplementary Table S1, rows vowel (dorsal) and vowel (ventral)
  inferred: Coordinates from Supplementary Table S1; no sentence states them.
  depends_on:
  - fig3a-vowel-regions
  expected:
  - {quantity: left dorsal x, value: -42, tolerance: 5, unit: mm}
  - {quantity: left dorsal y, value: -16, tolerance: 5, unit: mm}
  - {quantity: left dorsal z, value: 40, tolerance: 5, unit: mm}
  - {quantity: right dorsal x, value: 50, tolerance: 5, unit: mm}
  - {quantity: right dorsal y, value: -6, tolerance: 5, unit: mm}
  - {quantity: right dorsal z, value: 40, tolerance: 5, unit: mm}
  - {quantity: left ventral x, value: -58, tolerance: 5, unit: mm}
  - {quantity: left ventral y, value: -2, tolerance: 5, unit: mm}
  - {quantity: left ventral z, value: 20, tolerance: 5, unit: mm}
  - {quantity: right ventral x, value: 58, tolerance: 5, unit: mm}
  - {quantity: right ventral y, value: -4, tolerance: 5, unit: mm}
  - {quantity: right ventral z, value: 18, tolerance: 5, unit: mm}
  criterion: Maxima as in O2, tolerance as in O3. Reproduced when all four peaks are within tolerance on
    every axis; partially reproduced when at least two are, or when all four are near (below 10 mm).
    For the right dorsal peak the paper gives two places, (50, -6, 40) in Table S1 and the sulcal (43,
    -13, 38) in the Discussion; a match to either counts, and which one is stated.
- id: fig3b-tongue-lip-overlap
  statement: The count maps reach all 20 subjects for tongue movement and 15 for lip movement in the
    midportion of the central sulcus.
  source: Figure 3B; Results, Basic Localizer Task, Surface Results, paragraph 1
  quote: The tongue condition showed highly consistent activation in the midportion of the central sulcus
    during articulation (maximum overlap was achieved for all 20 subjects). ... Complete overlap of
    activated vertices was not achieved for the lip condition, but the activated region was still highly
    consistent across subjects (maximum ... 15 subjects)
  expected:
  - {quantity: maximum of the tongue count map, value: 20, tolerance: 2, unit: subjects}
  - {quantity: maximum of the lip count map, value: 15, tolerance: 2, unit: subjects}
  criterion: Count maps of tongue and lip against breathing only (M4), maximum over the central sulcus of
    both hemispheres. The tolerance is 10% of the 20 subjects counted. Reproduced when both are within
    tolerance and the tongue maximum is the higher; partially reproduced when one is within tolerance.
- id: fig3b-vowel-count-map
  statement: In the vowel production count map the dorsal and ventral clusters are clearly separate, and
    the highest overlap is 11 subjects, in the right dorsal larynx representation.
  source: Figure 3B; Results, Basic Localizer Task, Surface Results, paragraphs 2 and 3
  quote: the count maps based on individually thresholded activation maps show the dorsal and ventral
    representations activated by vowel production to be clearly separate. ... The highest overlap was
    achieved in the right dorsal larynx representation in 11 subjects.
  expected:
  - {quantity: maximum of the vowel count map in the right dorsal region, value: 11, tolerance: 2, unit: subjects}
  criterion: Count map of vowel against breathing only (M4) at n > 4. Reproduced when the dorsal and ventral
    clusters are both present and unconnected in both hemispheres, the maximum over the somatomotor strip
    is in the right dorsal region, and it is within tolerance (10% of the 20 subjects). Partially
    reproduced when the clusters are separate but the maximum is elsewhere or outside tolerance.
- id: figs1-breathing-dorsal-gyral
  statement: Instructed breathing against rest with normal breathing activates a dorsal gyral region at MNI
    (55, 0, 43), and covert speech with instructed breathing does so too.
  source: Discussion, paragraph on Brown et al. (2008); Supplementary Figure S1A and S1B
  quote: we found activity in a dorsal gyral region ( x = 55, y = 0, z = 43) ... Similarly, we found the
    dorsal gyral activation when contrasting the "covert speech" condition, which involved instructed
    breathing, but with no overt movement, to the resting baseline with normal breathing
  expected:
  - {quantity: breathing only against rest x, value: 55, tolerance: 5, unit: mm}
  - {quantity: breathing only against rest y, value: 0, tolerance: 5, unit: mm}
  - {quantity: breathing only against rest z, value: 43, tolerance: 5, unit: mm}
  criterion: Breathing only against rest (task 2) and covert speech against rest (task 1), M1 and M2. The
    paper does not say which group map gave the coordinate, or at what threshold. Readings are (a) the
    volumetric group map of M3 at z > 3.5 and (b) the count maps of M4 at n > 4, with individual maps cut
    at z = 1.96 for breathing only (Figure S1 legend; func_task_surf.sh). Reproduced when, under one
    reading, both contrasts activate the right dorsal precentral gyrus and the breathing maximum there is
    within tolerance (O3); partially reproduced when both activate it but the maximum is not.
- id: figs1-vowel-gyral-is-breathing
  statement: Vowel production shows the dorsal gyral activity only against rest. Against breathing only,
    just the sulcal part of the dorsal activity remains, at MNI (43, -13, 38), which suggests that the
    gyral part is related to breathing and not specific to the larynx.
  source: Discussion, paragraph on Brown et al. (2008); Supplementary Figure S1B
  quote: We also find this dorsal gyral activity during vowel production, but only when we assess it
    relative to the resting baseline with normal breathing ... When we assess vowel production relative to
    the "breathing only" activity, only the sulcal portion of the dorsal activity, which we also found in
    the main contrast for vocalization, remains ( x = 43, y = –13, z = 38).
  depends_on:
  - figs1-breathing-dorsal-gyral
  expected:
  - {quantity: right dorsal sulcal peak x, value: 43, tolerance: 5, unit: mm}
  - {quantity: right dorsal sulcal peak y, value: -13, tolerance: 5, unit: mm}
  - {quantity: right dorsal sulcal peak z, value: 38, tolerance: 5, unit: mm}
  criterion: Vowel against rest and vowel against breathing only (task 2), judged in the right dorsal region
    under the two readings of figs1-breathing-dorsal-gyral. Reproduced when, under one of them, the
    precentral gyrus near (55, 0, 43) is active against rest and not against breathing only, and a sulcal
    peak within tolerance (O3) is active against breathing only. Partially reproduced when the gyral
    activity is weaker against breathing only but still above threshold. The paper contradicts itself
    here. The Results report gyral activity for this contrast in both the group map and the count map, and
    Table S1 puts its right dorsal maximum at (50, -6, 40).
- id: figs2-sma-larynx
  statement: The supplementary motor area has a single larynx representation, seen for vocalization and for
    vowel production, more anterior and dorsal than those of the lips and tongue.
  source: Results, Syllable Production Task, Volumetric Results, paragraph 3; supplement, Task activations in
    supplementary motor area; Supplementary Figure S2A
  quote: In SMA, one single representation for laryngeal activity during vocalization was observed, while in
    cerebellum, two distinct representations were found.
  expected:
  - {quantity: vocalization SMA y, value: 6, tolerance: 5, unit: mm}
  - {quantity: vocalization SMA z, value: 64, tolerance: 5, unit: mm}
  - {quantity: vowel SMA y, value: 4, tolerance: 5, unit: mm}
  - {quantity: vowel SMA z, value: 64, tolerance: 5, unit: mm}
  criterion: Group maps (M1 to M3) at z > 3.5, and at z > 2 for the vocalization contrast (Figure S2
    legend). The bounds of the SMA are not given; the Harvard-Oxford supplementary motor cortex label is a
    standard choice. Reproduced when vocalization and vowel production each have one cluster in it, with
    maxima within tolerance (O3) and higher in y and z than those of lip (-4, -1, 53) and tongue (-5, -1,
    53). Partially reproduced when the order holds but a maximum is outside tolerance or there is more
    than one cluster. The text also puts the lips dorsal to the tongue, but the figure prints the same z for
    both, so that order is reported and not scored.
- id: figs2-cerebellum-larynx
  statement: The cerebellum has two larynx representations, one ventral and one dorsal to those of the lips
    and tongue, in anterior lobule VI.
  source: Results, Syllable Production Task, Volumetric Results, paragraph 3; supplement, Task activations in
    cerebellum; Supplementary Figure S2B
  quote: in cerebellum, two distinct representations were found
  expected:
  - {quantity: vocalization dorsal z, value: -16, tolerance: 5, unit: mm}
  - {quantity: vocalization ventral z, value: -24, tolerance: 5, unit: mm}
  - {quantity: vowel dorsal z, value: -16, tolerance: 5, unit: mm}
  - {quantity: vowel ventral z, value: -24, tolerance: 5, unit: mm}
  criterion: Group maps (M1 to M3) at z > 3.5, left cerebellum. Reproduced when vocalization and vowel
    production each have two local maxima, near (-10, -64, -16) and (-22, -60, -24) for vocalization and
    (-10, -66, -16) and (-24, -62, -24) for the vowel (Figure S2B; near as in O3), with z within tolerance,
    and the lip and tongue maxima (z = -20 in the figure) lie between them in z. Partially reproduced when
    two maxima are found for both contrasts but the order fails. The paper does not say how it told two
    maxima from one. Readings are (a) separate clusters and (b) separate local maxima in one cluster. The
    lobule is checked against the Diedrichsen atlas, which the supplement cites.
- id: fig4a-ventral-larynx-variable
  statement: Individual activation maxima are about equally variable in location across movement types,
    except for the ventral larynx, whose maxima are more variable, particularly in the left hemisphere.
  source: Figure 4A; Results, Individual Surface Activation Maxima, paragraph 1
  quote: Overall, the location of the peaks for the different movement types is highly consistent with
    similar inter-individual variability. For the ventral larynx representation, particularly in the left
    hemisphere, however, the location of the maxima appears to be more variable.
  criterion: Maxima as in M5 (O4, O5), on the 32k fs_LR surface. The paper judged the spread by eye. Readings
    of spread are (a) the mean geodesic distance of the maxima to their central vertex on an average
    midthickness surface and (b) the mean distance to their centroid in MNI space. Reproduced when, under
    both, the left ventral larynx has the largest spread of all ROIs and hemispheres; partially
    reproduced when the ventral larynx has the largest spread in one hemisphere only or under one
    reading. The ventral ROI is wider than the dorsal one, which can itself widen the spread.
- id: maxima-below-threshold
  statement: In some subjects the local maximum did not reach the corrected threshold (left hemisphere,
    hand 3, dorsal larynx 6, ventral larynx 5; right hemisphere, dorsal larynx 5, ventral larynx 4).
  source: Methods, Individual Surface Activation Maxima, paragraph 3; Discussion, paragraph on individual
    differences
  quote: for some subjects this local maximum did not achieve the corrected voxel-wise significance
    threshold, which was used to create the surface count maps
  expected:
  - {quantity: left hand, value: 3, tolerance: 2, unit: subjects}
  - {quantity: left dorsal larynx, value: 6, tolerance: 2, unit: subjects}
  - {quantity: left ventral larynx, value: 5, tolerance: 2, unit: subjects}
  - {quantity: right dorsal larynx, value: 5, tolerance: 2, unit: subjects}
  - {quantity: right ventral larynx, value: 4, tolerance: 2, unit: subjects}
  criterion: Maxima as in M5 (O4, O5), each compared with the subject's corrected threshold (M4). The
    tolerance is 10% of the 20 subjects counted. Reproduced when all counts are within tolerance;
    partially reproduced when at least three are. If the hand task is not in the dataset, the four larynx
    counts are judged and the hand is reported as not tested. No lip or tongue maximum is listed as below
    threshold, which is checked and reported.
- id: reliability-across-tasks
  statement: Activation maxima agree between the two tasks within subjects, with a median distance below 10
    mm for dorsal larynx, ventral larynx and tongue in both hemispheres.
  source: Results, Individual Surface Activation Maxima, paragraph 2
  quote: Reliability was high with a median distance across subjects of < 10 mm for the three ROIs in both
    hemispheres.
  criterion: Geodesic distance on the native midthickness surface between the maxima of vocalization and
    vowel production (dorsal and ventral ROI) and of articulation and tongue movement (central sulcus ROI),
    maxima as in M5 (O4, O5). As in func_dist_reliability.py, it runs from the vertex of the task 1 maximum
    and is averaged over the patch of the task 2 maximum; the tongue sphere is masked out for the
    vocalization contrast only (func_ROIs.sh). Reproduced when all six medians are below 10 mm; partially
    reproduced when three to five are.
- id: fig4c-myelin-maps
  statement: The T1w/T2w map and the three MPM maps share a pattern in which the central sulcus and the
    precentral and postcentral gyri are high in myelin.
  source: Figure 4C; Results, Cortical Surface Maps of Microstructural Features, paragraph 1
  quote: show a similar pattern of myelin content across the cortex ... In all four maps, the central sulcus
    as well as precentral and postcentral gyrus is characteristically high in myelin
  criterion: Group average of each map on the fs_LR surface (M6; 20 subjects for T1w/T2w, 19 for the MPM
    maps). The paper judged this by eye. Readings of "high" are (a) the mean over the three regions
    (Destrieux labels) exceeds the mean of the rest of cortex and (b) each region's mean does. Reproduced
    when it holds in all four maps and both hemispheres under both readings; partially reproduced when
    under (a) only. Spatial correlations between the maps are reported.
- id: fig4c-boundary-more-ventral-right
  statement: The ventral boundary of somatomotor cortex, seen as a steep gradient in the myelin maps and in
    cortical thickness, lies more ventrally in the right hemisphere than in the left.
  source: Figure 4B and 4C; Results, Cortical Surface Maps of Microstructural Features, paragraphs 1 and 3
  quote: slightly varies across the four maps, but this boundary is consistently more ventrally located in
    the right compared with the left hemisphere. ... The same hemispheric difference can be observed with
    the somatomotor boundary being located further ventrally in the right hemisphere.
  criterion: Group average maps as in fig4c-myelin-maps, and average thickness. The paper gives no rule for
    placing the boundary. Readings are (a) the place of the steepest gradient along the dorsal to ventral
    axis of the subcentral region and (b) the lowest point of the strip above the value halfway between its
    interior and the cortex below it. Position is the MNI z coordinate on the average midthickness surface.
    Reproduced when the right boundary is lower than the left in all five maps under both readings;
    partially reproduced when in at least three under one.
- id: fig4b-thickness-pattern
  statement: Cortex is thin on the posterior bank of the central sulcus and thick on its anterior bank and
    in the precentral gyrus.
  source: Figure 4B; Results, Cortical Surface Maps of Microstructural Features, paragraph 3
  quote: a prominent strip of low values (i.e., thinner cortex) can be observed at the posterior bank of the
    central sulcus ... Cortical thickness values are high (i.e., thicker cortex) in the anterior bank of the
    central sulcus and in the precentral gyrus
  criterion: Group average thickness map (M6, n = 20). The paper does not name labels for the banks. A
    standard choice is FreeSurfer's areas 3a and 3b for the posterior bank, and 4a and 4p for the anterior
    bank. Reproduced when mean thickness of the posterior bank is below that of the anterior bank and of the
    precentral gyrus in both hemispheres; partially reproduced when in one.
- id: fig5a-ventral-larynx-lower-myelin
  statement: Myelin-related values differ between ROIs because they are lower at the ventral larynx maxima
    than at the dorsal larynx, lip and tongue maxima.
  source: Figure 5A; Results, Microstructural Properties at Activation Maxima, paragraph 1
  quote: The significant effect of ROI reflects that values for the ventral larynx are lower than in the other
    ROIs (post hoc pair-wise t -tests with Tukey adjustment, P < 0.001)
  statistics:
  - about: main effect of ROI
    test: linear mixed effects model
    statistic: F(3, 600) = 60.69
    p: 0.001
    p_relation: "<"
    n: 19 subjects, 4 ROIs, 2 hemispheres, 4 maps
  - about: ventral larynx against each other ROI
    test: post hoc pair-wise t-tests
    p: 0.001
    p_relation: "<"
    corrected: Tukey
  criterion: Values at maxima (M5 to M7, O4 to O6), model of M8. Reproduced when the ROI effect has p < 0.001
    and the ventral larynx is lower than each of the other three with Tukey-adjusted p < 0.001; partially
    reproduced when these hold at p < 0.05, or for two of the three. F is reported beside the paper's.
- id: fig5a-dorsal-larynx-like-articulators
  statement: Myelin-related values at the dorsal larynx maxima do not differ from those at the lip and tongue
    maxima.
  source: Figure 5A; Results, Microstructural Properties at Activation Maxima, paragraph 1
  quote: the values for dorsal larynx representation, lip, and tongue were not significantly different
  depends_on:
  - fig5a-ventral-larynx-lower-myelin
  criterion: A claim of absence, judged on the paper's test, the Tukey-adjusted pairs of the model in
    fig5a-ventral-larynx-lower-myelin (M8). The threshold is not printed; 0.05 is used, as the paper calls P =
    0.08 not significant and P = 0.009 significant. Reproduced when none of the three pairs among dorsal
    larynx, lip and tongue has adjusted p < 0.05; not reproduced when any does. Estimated differences are
    given either way.
- id: fig5a-right-hemisphere-higher
  statement: Myelin-related values at the maxima are higher in the right hemisphere than in the left.
  source: Figure 5A; Results, Microstructural Properties at Activation Maxima, paragraph 1
  quote: The main effect of hemisphere reflects higher values in the right hemisphere ( P < 0.001).
  statistics:
  - about: main effect of hemisphere
    test: linear mixed effects model
    statistic: F(1, 600) = 43.54
    p: 0.001
    p_relation: "<"
    n: 19 subjects, 4 ROIs, 2 hemispheres, 4 maps
  depends_on:
  - fig5a-ventral-larynx-lower-myelin
  criterion: Same model (M8). Reproduced when the hemisphere effect has p < 0.001 with the right higher;
    partially reproduced when p < 0.05 with the right higher.
- id: fig5a-roi-hemisphere-interaction
  statement: The difference between the ventral larynx and the other representations is greater in the right
    hemisphere than in the left.
  source: Figure 5A; Results, Microstructural Properties at Activation Maxima, paragraph 1
  quote: The interaction between ROI and hemisphere was significant ( F (3, 600) = 3.93, P = 0.009),
    indicating that the difference between the ventral larynx representation and the other motor
    representations was greater on the right hemisphere than on the left.
  statistics:
  - about: interaction of ROI and hemisphere
    test: linear mixed effects model
    statistic: F(3, 600) = 3.93
    p: 0.009
    n: 19 subjects, 4 ROIs, 2 hemispheres, 4 maps
  depends_on:
  - fig5a-ventral-larynx-lower-myelin
  criterion: Same model (M8). Reproduced when the interaction has p < 0.05 (threshold as in
    fig5a-dorsal-larynx-like-articulators) and the ventral larynx's estimated mean falls further below the
    mean of the other three ROIs in the right hemisphere than in the left.
- id: fig5b-thickness-variability
  statement: Cortical thickness at the hand, dorsal larynx, lip and tongue maxima varies widely between
    subjects, and less so in the right hemisphere.
  source: Figure 5B; Results, Microstructural Properties at Activation Maxima, paragraph 2
  quote: Cortical thickness values show a high inter-individual variability for hand, dorsal larynx, tongue,
    and lip ROIs ... Variability in the right hemisphere is lower, which is consistent with the location of
    the maxima predominantly on the anterior bank
  criterion: Thickness at the maxima (M5 to M7), before exclusion, 19 subjects. The paper gives no measure of
    variability; the standard deviation over subjects is a standard choice. "High" has no stated
    reference and is shown, not scored. For lower variability on the right, the readings are (a) for each of
    dorsal larynx, lip and tongue and (b) for the three taken together. The hand was mapped on the left
    only. Reproduced when the right standard deviation is lower under both; partially reproduced when
    under (b) only.
- id: fig5b-ventral-larynx-thinner
  statement: After sensory maxima are excluded, cortical thickness shows a marginal, not significant effect of
    ROI, driven by thinner cortex at the ventral larynx maxima.
  source: Figure 5B; Results, Microstructural Properties at Activation Maxima, paragraph 2
  quote: the comparison of cortical thickness values shows a marginally nonsignificant effect of ROI ( F
    (3,120) = 2.53, P < 0.061), but not of hemisphere ( F (1, 120) < 1). The marginal effect of ROI is driven
    by the ventral larynx representation having lower cortical thickness values compared to the other ROIs
    ( P < 0.068)
  statistics:
  - about: main effect of ROI
    test: linear mixed effects model
    statistic: F(3, 120) = 2.53
    p: 0.061
    p_relation: "<"
    n: maxima with thickness above 2 mm, 19 subjects
  - about: ventral larynx against the other ROIs
    test: post hoc comparisons
    p: 0.068
    p_relation: "<"
    corrected: Tukey (mpm_stats.r)
  criterion: Thickness above 2 mm (M9), thickness model of M8. The paper leaves "marginal" undefined, and later
    treats the difference as a finding ("lower cortical thickness"). Reproduced when the ventral larynx has the
    lowest estimated mean and the ROI effect has p < 0.1, the usual sense of marginal and a standard choice;
    partially reproduced when it has the lowest mean but p is 0.1 or more. If p < 0.05 the effect is stronger
    than reported, which is said.
- id: fig5b-thickness-no-hemisphere-effect
  statement: After sensory maxima are excluded, cortical thickness at the maxima does not differ between
    hemispheres.
  source: Results, Microstructural Properties at Activation Maxima, paragraph 2
  quote: but not of hemisphere ( F (1, 120) < 1)
  depends_on:
  - fig5b-ventral-larynx-thinner
  criterion: A claim of absence, judged on the hemisphere effect of the model in fig5b-ventral-larynx-thinner.
    Reproduced when p is 0.05 or more; not reproduced when below. The estimated difference is given either way.
- id: clean-ventral-larynx-lower-myelin
  statement: With sensory maxima excluded, the ROI effect on myelin-related values is stronger, and still due
    to lower values at the ventral larynx.
  source: Results, Microstructural Properties at Activation Maxima, paragraph 3
  quote: The significant main effects of ROI ( F (3,480) = 73.62, P < 0.001) and hemisphere ( F (1,480) =
    20.81, P < 0.001) were stronger than reported above. As reported above, the main effect of ROI is due to
    decreased values in the ventral larynx representation
  statistics:
  - about: main effect of ROI
    test: linear mixed effects model
    statistic: F(3, 480) = 73.62
    p: 0.001
    p_relation: "<"
    n: maxima with thickness of 2 mm or more, 19 subjects, 4 maps
  depends_on:
  - fig5a-ventral-larynx-lower-myelin
  criterion: Model of M8 on the values left after M9. Reproduced when the ROI effect has p < 0.001, its F
    exceeds that of fig5a-ventral-larynx-lower-myelin, and the ventral larynx is lower than each other ROI
    (Tukey-adjusted p < 0.05); partially reproduced when all but the rise in F hold.
- id: clean-right-hemisphere-higher
  statement: With sensory maxima excluded, myelin-related values are still higher in the right hemisphere.
  source: Results, Microstructural Properties at Activation Maxima, paragraph 3
  quote: the hemispheric effect due to increased values in the right hemisphere
  statistics:
  - about: main effect of hemisphere
    test: linear mixed effects model
    statistic: F(1, 480) = 20.81
    p: 0.001
    p_relation: "<"
    n: maxima with thickness of 2 mm or more, 19 subjects, 4 maps
  depends_on:
  - clean-ventral-larynx-lower-myelin
  criterion: Same model as clean-ventral-larynx-lower-myelin. Reproduced when the hemisphere effect has p <
    0.001 with the right higher; partially reproduced when p < 0.05 with the right higher. The paper calls this
    effect stronger than before exclusion, but its own F falls from 43.54 to 20.81, so a rise is not required.
- id: clean-no-interaction
  statement: With sensory maxima excluded, the interaction of ROI and hemisphere is no longer significant.
  source: Results, Microstructural Properties at Activation Maxima, paragraph 3
  quote: The interaction effect of ROI and hemisphere ( F (3, 480) = 2.26, P = 0.08) was no longer significant
  statistics:
  - about: interaction of ROI and hemisphere
    test: linear mixed effects model
    statistic: F(3, 480) = 2.26
    p: 0.08
    n: maxima with thickness of 2 mm or more, 19 subjects, 4 maps
  depends_on:
  - clean-ventral-larynx-lower-myelin
  criterion: A claim of absence, judged on the interaction in the same model. Reproduced when p is 0.05 or more;
    not reproduced when below. "No longer" also needs fig5a-roi-hemisphere-interaction, whose outcome is
    reported beside it.
- id: fig5c-ventral-larynx-most-dissimilar
  statement: In raw myelin-related values, the ventral larynx is the representation most dissimilar from the
    other motor representations.
  source: Figure 5C; Results, Microstructural Properties at Activation Maxima, paragraph 4
  quote: The dissimilarity matrix reflects the effect of the ventral larynx representation being most
    dissimilar from the other motor representations based on these quantitative measures of cortical myelin.
  criterion: Manhattan distance between ROIs on the vector of the four raw values, per subject and hemisphere,
    after exclusion of sensory maxima (M9), averaged over subjects and then over hemispheres (Methods;
    func_plot_MPM_values.py, which includes the hand). Maps stay in the units the hMRI toolbox writes, as raw
    distances depend on them. "Most dissimilar" can be read as (a) the ventral larynx has the highest mean
    distance to the other ROIs or (b) for every other ROI, the ventral larynx is the most distant one.
    Reproduced when one of the readings holds. The matrix is shown with and without the hand.
- id: lda-larynx-accuracy
  statement: A linear discriminant on the four myelin-related values tells the ventral from the dorsal larynx
    representation with a mean accuracy of 0.94, against a chance level of 0.5.
  source: Results, Microstructural Properties at Activation Maxima, paragraph 6
  quote: The mean performance accuracy of the classifier is 0.94 (while 0.5 indicates chance level
    performance).
  depends_on:
  - clean-ventral-larynx-lower-myelin
  expected:
  - quantity: accuracy, ventral against dorsal larynx
    value: 0.94
    tolerance: 0.094
  criterion: Linear discriminant analysis by singular value decomposition without shrinkage on the z-scored
    T1w/T2w, MT, R1 and R2* values of the dorsal and ventral larynx maxima of both hemispheres, after
    exclusion of sensory maxima (Methods, last paragraph; M9). The analysis is not in the code, and the paper
    does not say on which data accuracy was measured. Readings are (a) the data the model was fitted on; (b)
    cross-validation leaving one subject out; (c) stratified 5-fold cross-validation, averaged over folds.
    Reproduced when accuracy is within tolerance under one of them.
- id: lda-larynx-weights
  statement: MPM MT and MPM R1 are the most informative measures for telling the two larynx representations
    apart, with weights of -2.82 and -3.03 against -0.28 for T1w/T2w and -0.47 for R2*.
  source: Results, Microstructural Properties at Activation Maxima, paragraphs 5 and 6
  quote: The formula indicates that MPMMT and MPMR1 are the most informative measures to discriminate the two
    larynx representations (largest weighting).
  depends_on:
  - lda-larynx-accuracy
  criterion: Weights of the discriminant in lda-larynx-accuracy, fitted on all its data, with the ventral larynx
    as the positive class (y > 0). Reproduced when the weights of MT and R1 are both negative and both larger
    in size than those of T1w/T2w and R2*; partially reproduced when one of them is the largest and the other
    is not second. The claim rests on the order, so the printed weights carry no tolerance; they are
    reported beside the attempt's.
E
python tools/claims_check.py claims/eichert-2020.yaml paper/10.1093-cercor-bhaa182.txt
grep -n -i 'rather\|—\|–' claims/eichert-2020.yaml
python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/eichert-2020.yaml'))['claims']
ids=[c['id'] for c in d]
print(len(d),sum('quote' in c for c in d),sum('inferred' in c for c in d),sum('statistics' in c for c in d),sum(len(c.get('statistics',[])) for c in d),sum('criterion' in c for c in d),sum('expected' in c for c in d),len(ids)==len(set(ids)),[x for c in d for x in c.get('depends_on',[]) if x not in ids])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/eichert-2020.yaml` with 41 claims. The quote checker finds no problems, and nothing is committed.

**Text read**
- **Paper:** the full text as served by PubMed Central (PMC7610685), including the Methods and legends.
- **Supplement:** the docx, with Figures S1 to S3, Table S1 and the ROI definitions.
- **Code:** the paper's GitLab repository (`neichert/project_larynx` at `844974f`).
- **Dataset:** only its title and archive record; no data and no file list.

**Counts**

| Item | Claims |
|---|---|
| With a quote | 37 |
| With an `inferred` note (coordinates only in Table S1) | 4 |
| With statistics (9 entries) | 7 |
| With expected values | 14 |
| With a criterion | 41 |

**Details the paper leaves open, with the readings named**
- **First-level model:** the haemodynamic response is either FEAT's default gamma with derivative, or double-gamma without.
- **Group maxima:** the search region is either the Destrieux somatomotor labels, or the local maximum nearest the printed coordinate.
- **Ventral larynx ROI (hand-drawn):** either the authors' masks, if the dataset holds them, or one built from the supplement's rules.
- **Discriminant accuracy (0.94):** training data, leave-one-subject-out, or 5-fold.
- **Judged by eye in the paper:** breathing shape, spread of maxima, map patterns, the somatomotor boundary, map overlap and thickness variability. Readings or a standard choice are named in each claim.
- **Smaller points:** the threshold for the breathing maps, the hemisphere where the vowel regions connect, how two cerebellar maxima are told apart, and what "most dissimilar" means.

**Conflicts, noted in the file**
- **z-scoring:** the Methods' wording (within each ROI) would remove the ROI effect being tested, so I followed the code, which scores within each map.
- **Tongue mask:** the supplement's size is the main result and the code's is a variant.
- **Right dorsal vowel peak:** Table S1 and the Discussion give different coordinates; either counts.
- **Hemisphere effect:** the paper calls it stronger after exclusion, but its F falls from 43.54 to 20.81.
- **Degrees of freedom:** the reported 600 is not explained by 19 complete subjects.

**Missing**
- The images of main Figures 1 to 5 were not supplied; the text and legends covered what the claims needed.
- The code has no FEAT designs, ROI masks, script for reading values at the maxima, or discriminant analysis.
- The archive record names only the two vocal tasks. Two claims use the hand localizer directly, and the hand values also enter the z-scores, so the author should check whether those data are held.

**My choices:** coordinates have a tolerance of 5 mm per axis (the smoothing kernel), and subject counts have 2 of 20. The file gives the reasons.

## End of run

28 turns, 5 minutes, $1.98 at API prices, result: success.
