# vazquez-millan-2026 · claims · run 51964153948

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt; ls tools
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py | head -150; grep -rl "6gnr5" --include=* . 2>/dev/null | grep -v '^./.git/' | head
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper; ls claims | head -40; wc paper/*.txt; ls tools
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

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{p=1;print;next} /^#+ .*(Author|Verifier)/{p=0} p' docs/protocol.md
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

**Agent calls Grep**

```json
{
 "pattern": "6gnr5"
}
```

```
Found 6 files
transcripts/match/osf-6gnr5/paper-match.md
transcripts/match/osf-6gnr5/paper-match-report.md
targets/osf.json
papers/match/osf-6gnr5.yaml
papers/manifest.yaml
papers/datasets/vazquez-millan-2026.yaml
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3758-s13428-026-03099-6.txt",
 "limit": 700,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/vazquez-millan-2026.yaml papers/match/osf-6gnr5.yaml; grep -n -B2 -A12 vazquez papers/manifest.yaml; cat tools/claims_check.py | head -120; which pdftotext; pdftotext -layout paper/*.pdf - | wc
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '700,2083p' paper/*.txt | grep -v '^\s*$' | paste -sd'~' | sed 's/ *~ */ | /g; s/| === page/\n=== page/g' | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s -m 30 -A "generic-client" "https://api.osf.io/v2/nodes/tfhea/" | head -c 3000; echo; curl -s -m 30 -A "generic-client" "https://api.osf.io/v2/nodes/tfhea/children/" | python3 -c "
import sys,json
for d in json.load(sys.stdin)['data']: print(d['id'],d['attributes']['title'],'|',d['attributes']['description'])"
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json
```

Result: the fetched text is not kept.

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
[... 333 more lines not kept]
```

**Agent**

OSF returned 403. I'll check how the repo's own tools read OSF, and whether GitHub is reachable.

**Agent calls Bash**

```bash
grep -n -i "user-agent\|api.osf\|files.osf" -r tools/*.py tools/archives docs/archives.md .github/workflows/papers.yml | head -30; grep -n -i -A25 "osf" docs/archives.md | head -90
```

```
grep: tools/archives/__pycache__/osf.cpython-313.pyc: binary file matches
tools/authors.py:45:                                 headers={"User-Agent": "encore-registry (https://encorescience.org)"})
tools/build_ebrains_targets.py:68:    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "build_ebrains_targets"})
tools/build_osf_targets.py:40:API = "https://api.osf.io/v2"
tools/build_osf_targets.py:49:    osf = urllib.parse.urlsplit(url).hostname == "api.osf.io"
tools/build_physionet_targets.py:55:    req = urllib.request.Request(url, method=method, headers={"User-Agent": "build_physionet_targets"})
tools/build_site.py:6639:        return "User-agent: *\nDisallow: /\n"
tools/build_site.py:6640:    return f"User-agent: *\nDisallow: /pr-preview/\n\nSitemap: {SITE_URL}sitemap.xml\n"
tools/contributors.py:41:UA = {"User-Agent": "encore-registry (https://encorescience.org)"}
tools/institutions.py:82:    req = urllib.request.Request(url, headers={"User-Agent": CLIENT})
tools/journals.py:41:                                 headers={"User-Agent": "encore-registry (https://encorescience.org)"})
tools/paper_keys.py:62:                                 headers={"User-Agent": "encore-paper-keys/1 (https://encorescience.org)"})
tools/paper_keys.py:77:                                 headers={"User-Agent": "encore-paper-keys/1 (https://encorescience.org)"})
tools/archives/osf.py:10:A download address on osf.io redirects to WaterButler (files.osf.io, or a regional host such as files.de-1.osf.io),
tools/archives/osf.py:32:            "https://api.osf.io/v2/{api_type}/{id}/files/, one storage provider at a time, following each folder's "
tools/archives/osf.py:35:            "the project's wiki (https://api.osf.io/v2/{api_type}/{id}/wikis/), and the description in the "
tools/archives/osf.py:39:    hosts=("api.osf.io", "osf.io", "files.osf.io", "*.osf.io", "*.oraclecloud.com"),
```

**Agent calls Bash**

```bash
curl -s -m 30 -o /dev/null -w "%{http_code}\n" "https://api.osf.io/v2/nodes/tfhea/"; curl -s -m 30 -i "https://api.osf.io/v2/nodes/tfhea/" | head -20; curl -s -m 30 -o /dev/null -w "gh %{http_code}\n" https://github.com/evapool/MULTILAB_HABIT; curl -s -m 30 -L -o /dev/null -w "osf.io %{http_code}\n" https://osf.io/tfhea/
```

**Agent calls Bash**

```bash
cat transcripts/match/osf-6gnr5/paper-match-report.md; grep -n -A25 '6gnr5' targets/osf.json | head -60; grep -n -i "code\|osf" transcripts/match/osf-6gnr5/paper-match.md | cut -c1-300 | head -60
```

Result: the fetched text is not kept.

```
**doi:10.3758/s13428-026-03099-6: `partial`**

- **Deciding evidence:** the paper says "All raw data by participant and the preprocessed databases are available in the public open-access online repository: https://osf.io/tfhea/". OSF:6gnr5 ("Database") is the data component of that project, whose title is the paper's own.
- **Subjects match:** the paper reports 123 participants in minimal-training and overtraining groups. The dataset's file names show 123 distinct subjects, in 1-day and 3-day training groups.
- **Why not `primary`:** one of the abstract's findings comes from reanalysing data from Pool et al. (2022) and Gera et al. (2023). The paper took those from two GitHub repositories, `evapool/MULTILAB_HABIT` and `ranigera/MultiModalMRI_Habits`, and this component's file list shows neither. Both are in `data_in`.
- **What can be tested here:** findings from the paper's own experiment, which is its main study. Claims about the Pool and Gera reanalyses cannot be tested on this dataset.

The match file passes validation. I read only metadata and file names, and opened no data files.
33723:   "id": "6gnr5",
33724-   "name": "Database",
33725:   "url": "https://osf.io/6gnr5/",
33726-   "doi": null,
33727-   "api_type": "nodes",
33728-   "kind": "component",
33729-   "category": "data",
33730-   "published_version": "2025-07-23T09:27:25.108776",
33731-   "published": "2025-07-22",
33732-   "withdrawn": false,
33733-   "license": {
33734-    "name": "CC-By Attribution 4.0 International",
[... 38 more lines not kept]
```

**Agent**

OSF only refused the custom client name; plain curl works. I'll list the code component and leave the data component alone.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/s; cat > $TMPDIR/s/ls.py <<'E'
import json,urllib.request,subprocess
def g(u): return json.loads(subprocess.run(["curl","-s","-m","60",u],capture_output=True,text=True).stdout)
def files(u,ind):
    while u:
        d=g(u)
        for f in d.get('data',[]):
            a=f['attributes']; print(' '*ind,a['kind'],a['materialized_path'],a.get('size'),f['links'].get('download'),a.get('date_modified'),(a.get('extra')or{}).get('hashes',{}).get('md5'))
            if a['kind']=='folder': files(f['relationships']['files']['links']['related']['href'],ind+1)
        u=d.get('links',{}).get('next')
def node(i,ind=0):
    for d in g(f"https://api.osf.io/v2/nodes/{i}/children/")['data']:
        print(' '*ind,'NODE',d['id'],d['attributes']['title'],'|',d['attributes']['description'])
        if d['id']=='6gnr5': continue
        files(f"https://api.osf.io/v2/nodes/{d['id']}/files/osfstorage/",ind+1); node(d['id'],ind+1)
files("https://api.osf.io/v2/nodes/tfhea/files/osfstorage/",0); node('tfhea')
E
python3 -I $TMPDIR/s/ls.py
```

```
<persisted-output>
Output too large (63.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/94805c77-fd41-4283-8bfe-69d5fc7374eb/tool-results/behjomoin.txt

Preview (first 2KB):
 file /Preregistration_HabitsNeedTime.pdf 111539 https://osf.io/download/9ucz6/ 2024-03-21T16:56:14.129301 efd8cf7ff547fc9d174c4477b58a928a
 file /The_Evaluation_Of_Devaluation_Manuscript.pdf 1422259 https://osf.io/download/dy8hg/ 2026-02-03T15:01:05.614736 66b91d4b3e6dd780ad1f0f15b014f1bb
 file /The_Evaluation_Of_Devaluation_SupplementalMaterial.pdf 529266 https://osf.io/download/e7cp8/ 2026-02-03T15:01:05.700684 b7274626a714c253fe172c55449da0c8
 NODE q6ywk Free-Operant Task Code | Adapted code for the computerized free-operant task using MATLAB Language
  folder /PTB MATLAB TASK SPANISH/ None None None None
   file /PTB MATLAB TASK SPANISH/runTask.m 20365 https://osf.io/download/x7w8m/ 2025-07-16T10:06:34.069507 dbc0665246b43b0bb5705a1722f32f17
   file /PTB MATLAB TASK SPANISH/README.txt 901 https://osf.io/download/ah7r4/ 2025-07-16T10:06:34.097818 57b3be526751d29f68d2dce668400792
   file /PTB MATLAB TASK SPANISH/Track_changes_HNT.txt 1425 https://osf.io/download/45wsy/ 2025-07-16T10:06:36.449948 9780650ad481b2354de64b8fc78fdfae
   folder /PTB MATLAB TASK SPANISH/IMAGES/ None None None None
    file /PTB MATLAB TASK SPANISH/IMAGES/diamond.png 305145 https://osf.io/download/s63r7/ 2025-07-16T10:03:08.461833 9ca1a8c09905ac5ca69a5cb8c87719ba
    file /PTB MATLAB TASK SPANISH/IMAGES/fractal1.jpg 171571 https://osf.io/download/phyaj/ 2025-07-16T10:03:10.782851 5b4a351acbde1fad2cd1a74948930df5
    file /PTB MATLAB TASK SPANISH/IMAGES/fractal2.jpg 255977 https://osf.io/download/2sbgd/ 2025-07-16T10:03:12.173362 4354c6661bd2134dab27cef790db9220
    file /PTB MATLAB TASK SPANISH/IMAGES/gold.png 951658 https://osf.io/download/9dnz7/ 2025-07-16T10:03:14.668429 7ab0aca46977faeb0db574e555bcf253
    file /PTB MATLAB TASK SPANISH/IMAGES/fractal3.jpg
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
F=$(ls -t /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results/behjomoin.txt); grep NODE $F; grep -v -i "\.png\|\.jpg\|\.mat " $F | grep -i "\.R \|\.Rmd\|\.m \|\.txt\|\.py\|\.md\|\.html\|\.pdf\|folder\|\.zip" | awk '{print substr($0,1,190)}' | head -150
```

```
NODE q6ywk Free-Operant Task Code | Adapted code for the computerized free-operant task using MATLAB Language
 NODE 6gnr5 Database | Raw behavioral data from the free-operant task and data from questionnaires
 NODE qcvzf Data Analyses | Data analyses of the original database and re-analysis of previous research datasets
  NODE 4qb9k Original Study | We submit the R scripts we used to depurate the database and conduct the pre-registered and exploratory analyses 
  NODE ezbrh Re-Analysis of Previous Research | We submit the R scripts we used to extract, depurate and analyse the databases from previous studies using the original version of the free-operant task.
 file /Preregistration_HabitsNeedTime.pdf 111539 https://osf.io/download/9ucz6/ 2024-03-21T16:56:14.129301 efd8cf7ff547fc9d174c4477b58a928a
 file /The_Evaluation_Of_Devaluation_Manuscript.pdf 1422259 https://osf.io/download/dy8hg/ 2026-02-03T15:01:05.614736 66b91d4b3e6dd780ad1f0f15b014f1bb
 file /The_Evaluation_Of_Devaluation_SupplementalMaterial.pdf 529266 https://osf.io/download/e7cp8/ 2026-02-03T15:01:05.700684 b7274626a714c253fe172c55449da0c8
  folder /PTB MATLAB TASK SPANISH/ None None None None
   file /PTB MATLAB TASK SPANISH/runTask.m 20365 https://osf.io/download/x7w8m/ 2025-07-16T10:06:34.069507 dbc0665246b43b0bb5705a1722f32f17
   file /PTB MATLAB TASK SPANISH/README.txt 901 https://osf.io/download/ah7r4/ 2025-07-16T10:06:34.097818 57b3be526751d29f68d2dce668400792
   file /PTB MATLAB TASK SPANISH/Track_changes_HNT.txt 1425 https://osf.io/download/45wsy/ 2025-07-16T10:06:36.449948 9780650ad481b2354de64b8fc78fdfae
   folder /PTB MATLAB TASK SPANISH/IMAGES/ None None None None
   folder /PTB MATLAB TASK SPANISH/MATLAB FUNCTIONS/ None None None None
    file /PTB MATLAB TASK SPANISH/MATLAB FUNCTIONS/activeInstruction.m 27673 https://osf.io/download/uaf2q/ 2025-07-16T10:00:46.284577 865b94032ef398e5d903b4e56fd250be
    file /PTB MATLAB TASK SPANISH/MATLAB FUNCTIONS/counterbalance.m 34068 https://osf.io/dow
[... 81 more lines not kept]
```

**Agent**

The scripts are separate from the data files. I'll fetch only those, in parallel, and not open the databases.

**Agent calls Bash**

```bash
D=$TMPDIR/code; mkdir -p $D; cd $D
while read n u; do curl -sL -m 50 -o $n https://osf.io/download/$u/ & done <<E
prereg.R 42tmy
explor.R psugf
preproc.R fg453
changeIndex.R sf8x4
classicIndex.R 9vnd2
countTrial.R 6zwf7
normQ.R nfxkq
normB.R 94utw
reanalysis.R yt8sr
reanalysis_pre.R j2q6t
runTask.m x7w8m
track.txt 45wsy
README.txt ah7r4
preregistration.pdf 9ucz6
E
wait; wc *; md5sum *.R; cat preproc.R changeIndex.R classicIndex.R countTrial.R normQ.R normB.R track.txt README.txt
```

**Agent calls Bash**

```bash
cat $TMPDIR/code/prereg.R | head -c 28000
```

**Agent calls Bash**

```bash
cat $TMPDIR/code/explor.R
```

Result: the fetched text is not kept.

```
################################################################################
#                                                                              #                    
#                                                                              #                                        
#         INVESTIGATING BEHAVIORAL EXPRESSION OF HABITUAL CONTROL              #
#               WHEN IT IMPLIES LOSING MONEY                                   #
#                                                                              #                    
#                                                                              #                    
#                       PRE-REGISTERED ANALYSES                                #                    
#                                                                              #                    
#                                                                              #                    
# Adapted from Pool et al. (2022)                                              #                    
# Created by A.V., P.M. & D.L. (SEPTEMBER 2024)                                #                    
################################################################################
if (!require("pacman")) install.packages("pacman")
pacman::p_load(car, afex, doBy, lme4, lmerTest, ggplot2, ggExtra, BayesFactor, sjstats, jtools,
               plyr, dplyr, patchwork, tidyr, pwr, metafor, rmcorr, flexmix, ggh4x, psych, scales, emmeans, devtools, effectsize, GPArotation)
install.packages("readxl")
library(readxl)
library(car)
library(afex)
[... 610 more lines not kept]
```

```
################################################################################
#                                                                              #                    
#                                                                              #                                        
#         INVESTIGATING BEHAVIORAL EXPRESSION OF HABITUAL CONTROL              #
#               WHEN IT IMPLIES LOSING MONEY                                   #
#                                                                              #                    
#                                                                              #                    
#                       PRE-REGISTERED ANALYSES                                #                    
#                                                                              #                    
#                                                                              #                    
# Created by A.V., P.M. & D.L. (SEPTEMBER 2024)                                #                    
################################################################################
if (!require("pacman")) install.packages("pacman")
pacman::p_load(car, afex, doBy, lme4, lmerTest, ggplot2, ggExtra, BayesFactor, sjstats, jtools,
               plyr, dplyr, tidyr, pwr, metafor, rmcorr, patchwork, flexmix, ggh4x, psych, scales, emmeans, devtools, effectsize, GPArotation)
install.packages("readxl")
library(readxl)
library(car)
library(afex)
library(doBy)
[... 442 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; tail -c +27800 prereg.R; grep -v '^\s*$' runTask.m | tail -c 15500 | head -c 13000; cd - >/dev/null
```

```
width = 16, height = 10, res = 100)

print(cor.plot(Q_EFA.means, numbers=TRUE, 
               main = "Correlation matrix between original subscales", 
               stars = TRUE, xlas = 2))

#dev.off()



# normalize questionnaire scores (as almost all dimensions show a normal distribution, the factorial solution is the same as using the raw score) 
Individual_measures <- c('BIS_attentional', 'BIS_motor', 'BIS_nonplanning', 'TICS_SOOV', 'TICS_PREPE', 'TICS_WODI', 'TICS_EXWO', 'TICS_LACK', 'TICS_SOTE', 'TICS_SOIS', 'TICS_WORY', 'TICS_WOOV', 'STAIT_total')
for (z in Individual_measures) {
  Q_EFA.means[[z]] <- scale(Q_EFA.means[[z]])
}

# determine the optimal number of factors
nFactor  <- fa.parallel(Q_EFA.means, fm = "ml")

# EFA with oblimin rotation method
[... 343 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n '45,$p' reanalysis.R | grep -v '^\s*$' | grep -v 'theme\|element_\|scale_\|geom_\|labs(' | head -c 28000; cd - >/dev/null
```

```
#---------------------------------------------------------------------------
#                    PRELIMINARY STUFF 
#---------------------------------------------------------------------------
# Set path
full_path       <- dirname(rstudioapi::getActiveDocumentContext()$path)
home_path       <- file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/TRICOMONEY OSF/RE-ANALYSES PREVIOUS RESEARCH')
figures_path    <- file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/TRICOMONEY OSF/RE-ANALYSES PREVIOUS RESEARCH/Plots RA')
utilities_path  <- file.path(home_path,'ANALYSIS','R')
# source my utilites
source (file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/Experimento Tricomoney/R Functions/getChangeIndex.R'))
source (file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/Experimento Tricomoney/R Functions/getClassicIndex.R'))
source (file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/Experimento Tricomoney/R Functions/makeIndividualDiffPlot.R'))
source (file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/Experimento Tricomoney/R Functions/makeSplitGroupPlot.R'))
source (file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/Experimento Tricomoney/R Functions/countTrialxCondition.R'))
source (file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/Experimento Tricomoney/R Functions/makeSplitGroupPlot.R'))
source (file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/Experimento Tricomoney/R Functions/makeSplitGroupPlotCovariate.R'))
source (file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/Experimento Tricomoney/R Functions/normalizeVariablesBehavior.R'))
source (file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/Experimento Tricomoney/R Functions/normalizeVariablesQuestionnaires.R'))
source (file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/E
[... 425 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n '45,$p' reanalysis_pre.R | grep -v '^\s*$' ; python3 -c "import fitz" 2>&1; python3 -c "import pypdf" 2>&1; python3 -c "
from scipy.stats import chi2_contingency as c
import numpy as n
t=n.array([[31,24],[40,12]]);print(c(t),c(t,correction=False))"; cd - >/dev/null
```

```
#---------------------------------------------------------------------------
#                    PRELIMINARY STUFF 
#---------------------------------------------------------------------------
# Set path
full_path       <- dirname(rstudioapi::getActiveDocumentContext()$path)
home_path       <- file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/TRICOMONEY OSF/RE-ANALYSES PREVIOUS RESEARCH')
figures_path    <- file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/TRICOMONEY OSF/RE-ANALYSES PREVIOUS RESEARCH/Plots RA')
utilities_path  <- file.path(home_path,'ANALYSIS','R')
# source my utilites
source (file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/Experimento Tricomoney/R Functions/getChangeIndex.R'))
source (file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/Experimento Tricomoney/R Functions/getClassicIndex.R'))
source (file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/Experimento Tricomoney/R Functions/makeIndividualDiffPlot.R'))
source (file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/Experimento Tricomoney/R Functions/makeSplitGroupPlot.R'))
source (file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/Experimento Tricomoney/R Functions/countTrialxCondition.R'))
source (file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/Experimento Tricomoney/R Functions/makeSplitGroupPlot.R'))
source (file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/Experimento Tricomoney/R Functions/makeSplitGroupPlotCovariate.R'))
source (file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/Experimento Tricomoney/R Functions/normalizeVariablesBehavior.R'))
source (file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/Experimento Tricomoney/R Functions/normalizeVariablesQuestionnaires.R'))
source (file.path('C:[removed: a home directory path]/OneDrive - Universidad de Málaga/Escritorio/E
[... 222 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; curl -sL -m 50 -o ms.pdf https://osf.io/download/dy8hg/; ls -la ms.pdf; which pdftoppm mutool gs qpdf; echo $TMPDIR; python3 -I - <<'E'
import re,zlib,sys
for fn in ("preregistration.pdf","ms.pdf"):
    b=open(fn,'rb').read(); print(fn,b[:8],len(re.findall(rb'/Type\s*/Page\b',b)),b.count(b'/Subtype/Image')+b.count(b'/Subtype /Image'))
E
cd - >/dev/null; grep -n "itemxcond\|varimax" $TMPDIR/code/prereg.R | head
```

**Agent calls Bash**

```bash
pip list 2>/dev/null | grep -i "pdf\|pillow\|fitz\|mupdf\|plumb"; cat claims/bech-2026.yaml | head -40; grep -ln "github.com" claims/*.yaml | head -3; grep -h -m3 "where:" claims/*.yaml | head -5
```

Result: the fetched text is not kept.

```
# Claims for Bech, Dard, Lebert, Smith, Bisi, Renard, Crochet & Petersen, "Retrosplenial cortex
# enables context-dependent goal-directed sensorimotor transformation", eLife reviewed preprint
# doi:10.7554/eLife.109717, on dandiset 001847.
#
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-21, under
# docs/protocol.md version pilot-10 (Reader, steps 1 to 4). Nobody had analysed the dataset's data
# when these criteria were written; the reader saw only the dandiset's title and description.
#
# Text read: the eLife Reviewed Preprint, version 1 (30 December 2025, "Not revised"), full text as
# served by the publisher's HTML (paper/10.7554-elife.109717.txt): Results, figure legends,
# Discussion, Methods, "Quantification and data analysis" with its figure-specific methods, and the
# legends of the four figure supplements (Figure 1 to 4, figure supplement 1), which the text gives
# under "Supplemental information". No PDF was supplied. The figures themselves were not seen, so
# claims shown only in grid maps are tested on the sentences of the Results that describe them.
#
# Code read. The paper names a "behavior GUI repo", an "NWB converter repo" and an "NWB analysis
# repo" without addresses; the dandiset's description names the two analysis repositories, which
# name the paper and this dandiset (version 0.260610.1400) in their READMEs:
#   github.com/LSENS-BMI-EPFL/Bech_Dard_process_NWB at 212a63103528cdeafb6ebcf90a50235cd2290082
#     (2026-06-30), scripts main_analysis/figure1_analysis.py to figure4_analysis.py,
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/s/pdf.py <<'E'
import re,zlib,struct,sys,os
d=sys.argv[1]
def objs(fn):
    b=open(fn,'rb').read(); o={}
    for m in re.finditer(rb'(?<!\d)(\d+) 0 obj(.*?)endobj',b,re.S): o[int(m[1])]=m[2]
    for k,v in list(o.items()):
        if b'/ObjStm' in v[:400]:
            s=stream(v); n=int(re.search(rb'/N (\d+)',v)[1]); f=int(re.search(rb'/First (\d+)',v)[1])
            h=list(map(int,s[:f].split()))
            for i in range(n):
                e=h[2*i+3] if i+1<n else len(s)-f
                o[h[2*i]]=s[f+h[2*i+1]:f+e]
    return o
def stream(v):
    m=re.search(rb'stream\r?\n(.*?)\r?\n?endstream',v,re.S); s=m[1]
    return zlib.decompressobj().decompress(s) if b'FlateDecode' in v[:m.start()] else s
o=objs(d+'/ms.pdf')
for k,v in o.items():
    h=v.split(b'stream')[0]
    if b'/Image' in h and b'/Width' in h:
        w=int(re.search(rb'/Width (\d+)',h)[1]);ht=int(re.search(rb'/Height (\d+)',h)[1])
        print(k,w,ht,h[:260])
        if b'DCTDecode' in h:
            open(f'{d}/img{k}.jpg','wb').write(stream(v)); continue
        s=stream(v); c=len(s)//(w*ht)
        if c in(1,3) and b'/Predictor' not in h:
            raw=b''.join(b'\0'+s[i*w*c:(i+1)*w*c] for i in range(ht))
            ch=lambda t,x: struct.pack('>I',len(x))+t+x+struct.pack('>I',zlib.crc32(t+x))
            open(f'{d}/img{k}.png','wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w,ht,8,2 if c==3 else 0,0,0,0))+ch(b'IDAT',zlib.compress(raw))+ch(b'IEND',b''))
# prereg text
o=objs(d+'/preregistration.pdf')
def cmap(s):
    m={}
    for blk in re.findall(rb'beginbfchar(.*?)endbfchar',s,re.S):
        for a,b in re.findall(rb'<(\w+)>\s*<(\w+)>',blk): m[int(a,16)]=bytes.fromhex(b.decode()).decode('utf-16-be','replace')
    for blk in re.findall(rb'beginbfrange(.*?)endbfrange',s,re.S):
        for a,b,c in re.findall(rb'<(\w+)>\s*<(\w+)>\s*<(\w+)>',blk):
            for i in range(int(a,16),int(b,16)+1): m[i]=chr(int(c,16)+i-int(a,16))
        for a,b,c in re.findall(rb'<(\w+)>\s*<(\w+)>\s*\[(.*?)\]',blk,re.S):
            for i,x in enumerate(re.findall(rb'<(\w+)>',c)): m[int(a,16)+i]=chr(int(x,16))
    return m
out=[]
for k in sorted(o):
    v=o[k]
    if re.search(rb'/Type\s*/Page\b',v):
        fr=re.search(rb'/Font\s*<<(.*?)>>',v,re.S)
        if not fr:
            r=re.search(rb'/Resources (\d+) 0',v); fr=re.search(rb'/Font\s*<<(.*?)>>',o[int(r[1])],re.S)
        fonts={}
        for n,i in re.findall(rb'/(\S+) (\d+) 0 R',fr[1]):
            t=re.search(rb'/ToUnicode (\d+) 0',o[int(i)]); fonts[n]=(cmap(stream(o[int(t[1])])) if t else None)
        c=re.search(rb'/Contents\s*\[?\s*((?:\d+ 0 R\s*)+)',v)
        s=b'\n'.join(stream(o[int(i)]) for i in re.findall(rb'(\d+) 0 R',c[1]))
        cur=None;ly=None
        for m in re.finditer(rb'/(\S+) [\d.]+ Tf|([-\d.]+) ([-\d.]+) (?:Td|TD|Tm)|\[((?:\((?:\\.|[^\\)])*\)|[^\]])*)\]\s*TJ|(\((?:\\.|[^\\)])*\)|<\w+>)\s*Tj',s,re.S):
            if m[1]: cur=fonts.get(m[1])
            elif m[2]:
                if m[3]!=ly: out.append('\n'); ly=m[3]
            else:
                for h,l in re.findall(rb'<(\w+)>|\(((?:\\.|[^\\)])*)\)',m[4] or m[5],re.S):
                    if h: out.append(''.join((cur or {}).get(int(h[i:i+4],16),'') for i in range(0,len(h),4)))
                    else: out.append(re.sub(rb'\\(.)',rb'\1',l).decode('cp1252','replace'))
t=''.join(out); open(d+'/prereg.txt','w').write(re.sub(r'\n\s*\n+','\n',t))
E
python3 -I $TMPDIR/s/pdf.py $TMPDIR/code; wc $TMPDIR/code/prereg.txt; ls $TMPDIR/code/img*; head -c 20000 $TMPDIR/code/prereg.txt
```

```
28 16 16 b'\r\n<</Type/XObject/Subtype/Image/Width 16/Height 16/ColorSpace/DeviceRGB/BitsPerComponent 8/Interpolate false/Filter/FlateDecode/Length 156>>\r\n'
95 560 517 b'\r\n<</Type/XObject/Subtype/Image/Width 560/Height 517/ColorSpace/DeviceRGB/BitsPerComponent 8/Filter/DCTDecode/Interpolate true/Length 37120>>\r\n'
126 913 498 b'\r\n<</Type/XObject/Subtype/Image/Width 913/Height 498/ColorSpace/DeviceRGB/BitsPerComponent 8/Interpolate false/Filter/FlateDecode/Length 21963>>\r\n'
131 815 738 b'\r\n<</Type/XObject/Subtype/Image/Width 815/Height 738/ColorSpace/DeviceRGB/BitsPerComponent 8/Interpolate false/Filter/FlateDecode/Length 50733>>\r\n'
136 1000 1153 b'\r\n<</Type/XObject/Subtype/Image/Width 1000/Height 1153/ColorSpace/DeviceRGB/BitsPerComponent 8/Interpolate false/Filter/FlateDecode/Length 45475>>\r\n'
139 508 470 b'\r\n<</Type/XObject/Subtype/Image/Width 508/Height 470/ColorSpace[/Indexed/DeviceRGB 69 140 0 R] /BitsPerComponent 8/Interpolate false/Filter/FlateDecode/Length 9810>>\r\n'
147 1314 615 b'\r\n<</Type/XObject/Subtype/Image/Width 1314/Height 615/ColorSpace/DeviceRGB/BitsPerComponent 8/Interpolate false/Filter/FlateDecode/Length 79668>>\r\n'
154 1321 605 b'\r\n<</Type/XObject/Subtype/Image/Width 1321/Height 605/ColorSpace/DeviceRGB/BitsPerComponent 8/Interpolate false/Filter/FlateDecode/Length 122069>>\r\n'
157 1387 1500 b'\r\n<</Type/XObject/Subtype/Image/Width 1387/Height 1500/ColorSpace/DeviceRGB/BitsPerComponent 8/Interpolate false/Filter/FlateDecode/Length 303041>>\r\n'
160 1385 793 b'\r\n<</Type/XObject/Subtype/Image/Width 1385/Height 793/ColorSpace/DeviceRGB/BitsPerComponent 8/Filter/DCTDecode/Interpolate true/Length 101009>>\r\n'
  190  2179 13816 /tmp/claude-1001/code/prereg.txt
/tmp/claude-1001/code/img126.png
/tmp/claude-1001/code/img131.png
/tmp/claude-1001/code/img136.png
/tmp/claude-1001/code/img139.png
/tmp/claude-1001/code/img147.png
/tmp/claude-1001/code/img154.png
/tmp/claude-1001/code/img157.png
/tmp/claude-1001/code/img160.jpg
/
[... 191 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/img131.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/img136.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/img139.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/img147.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > claims/vazquez-millan-2026.yaml <<'E'
# Claims for Vázquez-Millán, Martínez-López, Rueda, León & Luque (2026), "The evaluation of
# devaluation: Deficient outcome devaluation leads to wrongly considering goal-directed actions as
# habits", Behavior Research Methods, doi:10.3758/s13428-026-03099-6, on OSF:6gnr5.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4). No data file was opened. The reader
# saw the dataset's title and description and, on OSF, the file lists of the project's other
# components.
#
# Text read: the version of record as served by Europe PMC (PMC13342024, open access JATS), main
# text with Methods, and Supplemental Material 1 (MOESM1, 30 pages, sections A to C), both in
# paper/10.3758-s13428-026-03099-6.txt. The supplement's own table numbers restart at places, so
# its tables are cited by section (B2, C1 and so on). Numbers printed only inside Figures 3 and 4
# were read from the authors' manuscript PDF in the same OSF project (osf.io/dy8hg, 2026-02-03).
#
# Code read, from the repository the paper links (https://osf.io/tfhea/), by OSF file and md5:
#   component 4qb9k "Original Study": RCode_Trico_Preprocessing_Data_Analysis.R (fg453, e6f2d890),
#     RCode_Trico_Prereg_Analysis.R (42tmy, 7802d459), RCode_Trico_Exploratory_Analysis.R (psugf,
#     46fad8fa), and the helpers getChangeIndex.R, countTrialxCondition.R and
#     normalizeVariables*.R. Called "preprocessing", "prereg" and "exploratory" code below.
#   component ezbrh "Re-Analysis of Previous Research": RCode_HNT_Preprocessing_Reanalysis.R
#     (j2q6t, cb881a16) and RCode_HNT_Reanalysis.R (yt8sr, b75980e6), "reanalysis code" below.
#   component q6ywk "Free-Operant Task Code": runTask.m (x7w8m), the MATLAB task.
#   The preregistration (osf.io/9ucz6, 2024-03-21) was read too.
# The scripts hold no printed output. The same components hold processed tables, not opened.
#
# The data the paper used. 123 undergraduates in a free-operant task, in two groups, minimal
# training (1 day, 2 blocks) and overtraining (3 days, 4 blocks a day); 107 kept (55 and 52), 105
# of them with questionnaires (54 and 51). A training block (a "run" in the code) has 12 active
# trials of 20 or 40 s, 6 per outcome (gold, diamond), and 8 rest trials of 20 s. After the
# instruction that one outcome now loses money, an extinction test of 6 active trials (3 per
# outcome) and 3 rest trials follows. Variables: correct presses per second per trial (runTask.m,
# pressFreq = pressed_correct/duration), the cue's value (valued, devalued), a contingency rating
# per fractal (11 points, recoded so that positive is correct), liking of each outcome and each
# fractal after devaluation (-5 to 5), and scores of TICS (9 subscales), BIS-11 (3), STAI-Trait,
# OCI-R and BDI-II. Liking was not rated before devaluation.
#
# Shared method, called "the shared selection" in the criteria.
#   Sample: keep participants whose contingency ratings for the gold and the diamond fractal are
#     both above 0 (Methods, Participants; preregistration, "at least 1 point in the correct
#     direction ... for each fractal"; preprocessing code).
#   Trials: active trials only. Pre is the last training block (block 2 of the 1-day group, block 4
#     of day 3 of the 3-day group), 6 trials per cue; post is the extinction test, 3 per cue
#     (Methods, Outcome devaluation changes; preprocessing code). That is 18 trials a participant.
#   Normalised response rate: pressFreq z-scored over all selected trials of the kept sample
#     together (preprocessing code).
#   Change score: post minus pre of the mean raw response rate, per participant and cue
#     (getChangeIndex.R). The Methods word it as a subtraction of post from pre; this flips signs
#     only and changes no F, p or Bayes factor.
#   BAI (behavioral adaptation index): (valued post - valued pre) - (devalued post - devalued pre)
#     (Methods, Cluster analyses), on normalised response rates (preprocessing code).
#   Trial order: the count of a cue's trials within a phase (1 to 6 pre, 1 to 3 post), entered as a
#     number in prereg and exploratory LMMs (the supplement's tables give it one coefficient).
#   LMMs: lme4, maximum likelihood, bobyqa, one row per trial, factors coded +0.5 and -0.5 with
#     levels in alphabetical order (1-day, devalued, post and outcome-insensitive are +0.5), p-values
#     from lmerTest, Wald intervals (code). The sign of a coefficient follows from this coding.
#   Significance is p < 0.05 (Methods, Statistical analyses).
#
# Where the paper and its code differ, or leave something open, the claim says so. In short:
# the DEI of the exploratory code; the direction of the Bayes factors for liking; the measure behind
# r2 = 0.61 and the validity coefficients; what "comparable" means for cluster means; the correction
# of the reanalysis correlations (Tukey in the text, Holm in the code).
#
# The reanalyses use data of Pool et al. (2022) and Gera et al. (2023), not part of OSF:6gnr5.
schema_version: 2
paper: doi:10.3758/s13428-026-03099-6
claims:
- id: sample-link
  kind: link
  statement: >-
    The dataset holds the paper's sample. Of 123 participants, 16 fail the contingency test and 107
    remain, 55 with minimal training and 52 with overtraining.
  source: Methods, Participants, paragraphs 1 to 3; Table 1
  quote: >-
    A total of 123 undergraduate students from the University of Málaga completed the experiment.
    Sixteen participants were excluded because they failed the stimulus–outcome contingency test
  expected:
  - {quantity: participants who completed the experiment, value: 123, tolerance: 0}
  - {quantity: participants excluded by the contingency test, value: 16, tolerance: 0}
  - {quantity: participants kept with minimal training, value: 55, tolerance: 0}
  - {quantity: participants kept with overtraining, value: 52, tolerance: 0}
  criterion: >-
    Counts of participants before and after the exclusion of the shared selection. Tolerance 0
    because these are counts under a fixed rule. The link holds when all four agree. The task code
    runs the contingency test on session 1 only, while the Methods place it after the training was
    complete; one rating per fractal and participant is used either way.
- id: table1-groups-matched
  statement: >-
    The two training groups do not differ in gender distribution or mean age.
  source: Methods, Participants, paragraph 3; Table 1
  quote: >-
    There were no significant differences between groups in gender distribution [ χ 2 (1) = 0.474, p
    = 0.491] or mean age [ t (72.83) = − 0.933, p = 0.354]
  statistics:
  - {about: gender distribution, test: chi-squared, statistic: χ2(1) = 0.474, p: 0.491}
  - {about: mean age, test: t-test, statistic: t(72.83) = -0.933, p: 0.354}
  criterion: >-
    A claim of absence. In the kept sample, a chi-squared test with Yates's correction of gender by
    group without the one nonbinary participant, and a Welch t-test of age by group (preprocessing
    code; the fractional df also shows Welch). Reproduced when neither has p < 0.05. The code takes
    age and gender of two participants without questionnaires from their consent forms (IDs 62 and
    93, aged 20 and 18, both coded as male).
- id: supp-a-questionnaires-matched
  statement: >-
    The two training groups do not differ in any questionnaire score.
  source: >-
    Methods, Participants, paragraph 3; Supplemental Material, section A, Table 1 (between-group
    comparisons)
  quote: >-
    We also found no between-group differences in any questionnaire scores
  statistics:
  - {about: 'work discontent, the smallest p of the table', test: Welch two sample t-test, statistic: t(102.9) = 1.534, p: 0.128, ci: {level: 0.95, low: -0.408, high: 3.19}, n: 54 minimal training and 51 overtraining}
  - {about: STAI-Trait, test: Welch two sample t-test, statistic: t(101.06) = 0.161, p: 0.873, n: 54 minimal training and 51 overtraining}
  - {about: OCI-R, test: Welch two sample t-test, statistic: t(99.69) = 0.847, p: 0.399, n: 54 minimal training and 51 overtraining}
  - {about: BDI-II, test: Welch two sample t-test, statistic: t(102.98) = 0.273, p: 0.785, n: 54 minimal training and 51 overtraining}
  criterion: >-
    A claim of absence. A Welch t-test by group, uncorrected, of each of the 15 scores in the
    supplement's table (9 TICS subscales, 3 BIS-11 subscales, STAI-Trait, OCI-R, BDI-II), in the
    kept participants with questionnaires (supplement, section A; preprocessing code). Reproduced
    when none has p < 0.05.
- id: fig2-outcome-devalued-less-liked
  statement: >-
    After devaluation the devalued outcome is rated as less pleasant than the valued outcome, in
    both training groups.
  source: Results, Manipulation check, paragraph 1; Figure 2
  quote: >-
    a significant main effect of cue value for both outcome [ F (1, 105) = 631.45, p < .001, η 2 =
    .86] ... pleasantness ratings were significantly lower for the devalued outcome compared to the
    valued one in both the minimal training condition [ t (1,105) = −19.46, SE = 0.48, p <.001, d =
    3.80] and overtraining condition [ t (1,105) = −16.13, SE = 0.49, p < .001, d = 3.15]
  statistics:
  - {about: main effect of cue, test: 2 x 2 repeated-measures ANOVA, statistic: 'F(1, 105) = 631.45', p: 0.001, p_relation: "<", n: 107 participants}
  - {about: 'devalued against valued, minimal training', test: post hoc comparison, statistic: 't(1,105) = -19.46', p: 0.001, p_relation: "<", corrected: Tukey, n: 55 participants}
  - {about: 'devalued against valued, overtraining', test: post hoc comparison, statistic: 't(1,105) = -16.13', p: 0.001, p_relation: "<", corrected: Tukey, n: 52 participants}
  expected:
  - {quantity: F of the main effect of cue on outcome liking, value: 631.45, tolerance: 63.1}
  - {quantity: absolute t of devalued against valued with minimal training, value: 19.46, tolerance: 1.95}
  - {quantity: absolute t of devalued against valued with overtraining, value: 16.13, tolerance: 1.61}
  criterion: >-
    Shared selection of participants. One outcome liking rating per participant and cue, in an ANOVA
    of cue (within) by training (between) (Methods, Manipulation check), type III as afex's aov_car
    computes it, then Tukey-adjusted contrasts of the estimated marginal means (prereg code).
    Reproduced when the effect and both contrasts have p < 0.05 with lower ratings for the devalued
    outcome and the values are within tolerance; partially reproduced when only the tests hold.
- id: fig2-fractal-devalued-less-liked
  statement: >-
    The fractal associated with the devalued outcome is rated as less pleasant than the one
    associated with the valued outcome, in both training groups.
  source: Results, Manipulation check, paragraph 1; Figure 2
  quote: >-
    and fractal [ F (1, 105) = 378.52, p < .001, η 2 = .78] ... Similar patterns emerged when
    evaluating fractal preferences (minimal training: t (1,105) = −15.15, SE = 0.58, p < .001, d =
    2.96; overtraining: t (1,105) = −12.41, SE = 0.59, p < .001, d = 2.42)
  statistics:
  - {about: main effect of cue, test: 2 x 2 repeated-measures ANOVA, statistic: 'F(1, 105) = 378.52', p: 0.001, p_relation: "<", n: 107 participants}
  - {about: 'devalued against valued, minimal training', test: post hoc comparison, statistic: 't(1,105) = -15.15', p: 0.001, p_relation: "<", corrected: Tukey, n: 55 participants}
  - {about: 'devalued against valued, overtraining', test: post hoc comparison, statistic: 't(1,105) = -12.41', p: 0.001, p_relation: "<", corrected: Tukey, n: 52 participants}
  expected:
  - {quantity: F of the main effect of cue on fractal liking, value: 378.52, tolerance: 37.9}
  - {quantity: absolute t of devalued against valued with minimal training, value: 15.15, tolerance: 1.52}
  - {quantity: absolute t of devalued against valued with overtraining, value: 12.41, tolerance: 1.24}
  criterion: >-
    As fig2-outcome-devalued-less-liked, on the liking ratings of the two outcome fractals (Methods,
    Manipulation check; prereg code), and judged in the same way.
- id: fig2-liking-no-training-effect
  statement: >-
    Training has no main effect on the liking of outcomes or fractals after devaluation.
  source: Results, Manipulation check, paragraph 2
  quote: >-
    There was no main effect of training condition for either outcome [ F (1, 105) = 1.80, p = .182,
    η 2 = .02] or fractal [ F (1, 105) = 0.03, p = .869, η 2 = .00]
  statistics:
  - {about: outcome liking, test: '2 x 2 repeated-measures ANOVA, main effect of training', statistic: 'F(1, 105) = 1.80', p: 0.182, n: 107 participants}
  - {about: fractal liking, test: '2 x 2 repeated-measures ANOVA, main effect of training', statistic: 'F(1, 105) = 0.03', p: 0.869, n: 107 participants}
  criterion: >-
    A claim of absence, judged on the main effect of training in the two ANOVAs of
    fig2-outcome-devalued-less-liked and fig2-fractal-devalued-less-liked (Methods, Manipulation
    check). Reproduced when neither has p < 0.05.
- id: fig2-outcome-liking-interaction
  statement: >-
    Cue and training interact marginally in outcome liking, with a larger difference between valued
    and devalued outcomes after minimal training, but no post hoc comparison between the training
    groups is significant.
  source: Results, Manipulation check, paragraph 3
  quote: >-
    a marginally significant interaction effect emerged between the training group and outcome [ F
    (1, 105) = 3.99, p = .048, η 2 = .04], likely due to a greater difference in pleasantness scores
    between the valued and devalued cues in the minimally trained participants. However, post hoc
    comparisons did not reveal any significant differences between the training groups
  statistics:
  - {test: '2 x 2 repeated-measures ANOVA, cue by training interaction', statistic: 'F(1, 105) = 3.99', p: 0.048, n: 107 participants}
  expected:
  - {quantity: F of the cue by training interaction on outcome liking, value: 3.99, tolerance: 0.4}
  criterion: >-
    The interaction of the ANOVA in fig2-outcome-devalued-less-liked, and its Tukey-adjusted
    contrasts between groups within each cue (prereg code). Reproduced when the interaction has
    p < 0.05 and F within tolerance, the valued minus devalued difference is larger with minimal
    training, and neither contrast between groups has p < 0.05. Partially reproduced when all holds
    but the value of F.
- id: fig2-liking-bayes
  statement: >-
    Bayesian ANOVAs give no evidence for a group by cue interaction in liking over a model with the
    main effects only, and favour the model with cue alone over the one that adds group.
  source: Results, Manipulation check, paragraph 4
  quote: >-
    Bayesian analyses provided no evidence supporting an interaction effect between group and cue
    factors compared to a model including only the fixed effects ( BF 10 outcome = 0.36 ± 1.85%; BF
    10 fractal = 0.77 ± 1.31%). In fact, the model that included only the cue factor obtained more
    support than an alternative model that also included the group factor ( BF 10 outcome = 4.02 ±
    0.75%; BF 10 fractal = 6.17 ± 0.79%)
  expected:
  - {quantity: 'outcome liking, Bayes factor of the interaction model over the main effects model', value: 0.36, tolerance: 0.036}
  - {quantity: 'fractal liking, Bayes factor of the interaction model over the main effects model', value: 0.77, tolerance: 0.077}
  - {quantity: 'outcome liking, Bayes factor of cue only over cue and group', value: 4.02, tolerance: 0.4}
  - {quantity: 'fractal liking, Bayes factor of cue only over cue and group', value: 6.17, tolerance: 0.62}
  criterion: >-
    BayesFactor's anovaBF with group, cue and participant as a random effect, 50000 iterations and
    the package's default priors (Methods, Outcome devaluation changes; prereg code). Judged as the
    text words it, the interaction model over the main effects model. Reproduced when both
    interaction factors are below 1, both cue-only factors are above 1 and all four are within
    tolerance; partially reproduced when only the directions hold. The prereg code divides the third
    model by the fourth, which in anovaBF's order is the main effects model over the interaction
    model, the inverse of the text's wording. That direction is shown as a variant, and if the
    printed numbers match it the notes say so. The random seed is not given and only moves the
    result by the stated error.
- id: fig3-no-cue-by-training-interaction
  statement: >-
    The change in response rate after devaluation shows no cue by training interaction. The amount
    of training does not change sensitivity to outcome value (Hypothesis 1).
  source: Results, Outcome devaluation changes, paragraph 1; Figure 3
  quote: >-
    The interaction of cue × group was not significant [ F (1, 105) = 1.94, p = .166, η 2 = .02],
    indicating that the two training groups did not show differential reductions in responses to
    devalued trials compared to valued ones
  statistics:
  - {test: '2 x 2 repeated-measures ANOVA, cue by training interaction', statistic: 'F(1, 105) = 1.94', p: 0.166, n: 107 participants}
  criterion: >-
    A claim of absence. Shared selection; the change score per participant and cue in an ANOVA of
    cue (within) by training (between) (Methods, Outcome devaluation changes; type III, prereg code).
    Reproduced when the interaction has p >= 0.05. F and partial eta squared are reported.
- id: fig3-cue-effect
  statement: >-
    After devaluation participants respond more for the valued than for the devalued outcome,
    relative to baseline, in both training groups.
  source: Results, Outcome devaluation changes, paragraph 2; Figure 3
  quote: >-
    We observed a significant main effect of cue [ F (1, 105) = 261.33, p < .001, η 2 = .71]
    reflecting higher response rates for valued trials compared to devalued trials ... in both the
    minimal training condition ( t (1,105) = −10.60, SE = 0.30, p <. 001, d = 2.07) and the
    overtraining condition ( t (1,105) = −12.25, SE = 0.31, p <. 001, d = 2.39)
  statistics:
  - {about: main effect of cue, test: 2 x 2 repeated-measures ANOVA, statistic: 'F(1, 105) = 261.33', p: 0.001, p_relation: "<", n: 107 participants}
  - {about: 'devalued against valued, minimal training', test: post hoc comparison, statistic: 't(1,105) = -10.60', p: 0.001, p_relation: "<", corrected: Tukey, n: 55 participants}
  - {about: 'devalued against valued, overtraining', test: post hoc comparison, statistic: 't(1,105) = -12.25', p: 0.001, p_relation: "<", corrected: Tukey, n: 52 participants}
  expected:
  - {quantity: F of the main effect of cue on the change score, value: 261.33, tolerance: 26.1}
  - {quantity: absolute t of devalued against valued with minimal training, value: 10.6, tolerance: 1.06}
  - {quantity: absolute t of devalued against valued with overtraining, value: 12.25, tolerance: 1.23}
  criterion: >-
    The main effect of cue in the ANOVA of fig3-no-cue-by-training-interaction and its
    Tukey-adjusted contrasts within each group (prereg code). Reproduced when all three have
    p < 0.05 with a higher change score for the valued cue and the values are within tolerance;
    partially reproduced when only the tests hold.
- id: fig3-training-effect
  statement: >-
    Training has a main effect in the same analysis, which the paper reads as more frequent
    responding overall in the overtraining group, but the groups do not differ in post hoc
    comparisons for either cue.
  source: Results, Outcome devaluation changes, paragraph 3
  quote: >-
    There was also a significant main effect of training condition [ F (1, 105) = 6.97, p = .010, η 2
    = .06], indicating that the overtraining group responded more frequently overall than the minimal
    training group. However, post hoc paired comparisons did not reveal significant differences
    between training conditions for either the devalued cue ( t (1,105) = −2.10, SE = 0.39, p = .161,
    d = 0.41) or the valued cue ( t (1,105) = 1.46, SE = 0.14, p = .466, d = 0.28)
  statistics:
  - {about: main effect of training, test: 2 x 2 repeated-measures ANOVA, statistic: 'F(1, 105) = 6.97', p: 0.01, n: 107 participants}
  - {about: 'training groups, devalued cue', test: post hoc comparison, statistic: 't(1,105) = -2.10', p: 0.161, corrected: Tukey, n: 107 participants}
  - {about: 'training groups, valued cue', test: post hoc comparison, statistic: 't(1,105) = 1.46', p: 0.466, corrected: Tukey, n: 107 participants}
  expected:
  - {quantity: F of the main effect of training on the change score, value: 6.97, tolerance: 0.7}
  criterion: >-
    The main effect of training in the ANOVA of fig3-no-cue-by-training-interaction and its
    Tukey-adjusted contrasts between groups within each cue (prereg code). Reproduced when the main
    effect has p < 0.05 and F within tolerance, neither contrast has p < 0.05, and the mean raw
    response rate over the four cue and phase cells of Figure 3 is higher in the overtraining group.
    Partially reproduced when the main effect is significant but another part fails. The dependent
    variable is a change score, so its main effect of training is a difference in change and not in
    overall rate; the direction in the change score is reported beside the raw rates.
- id: fig3-bayes-no-interaction
  statement: >-
    A Bayesian ANOVA of the change in response rate favours the model with the main effects of group
    and cue over the one that adds their interaction.
  source: Results, Outcome devaluation changes, paragraph 4
  quote: >-
    the model including only the main effects of group and cue showed stronger evidence than the
    alternative model that included the interaction effect ( BF 10 = 1.62 ± 3.70%)
  expected:
  - {quantity: Bayes factor of the main effects model over the interaction model, value: 1.62, tolerance: 0.16}
  criterion: >-
    anovaBF of the change score on group, cue and participant as a random effect, 50000 iterations,
    default priors, third model over fourth (Methods, Outcome devaluation changes; prereg code).
    Reproduced when the factor is within tolerance; partially reproduced when it is above 1 only.
    The seed is not given.
- id: fig3-response-pattern
  statement: >-
    Response rates for the two cues are equivalent before devaluation in both groups; afterwards
    they fall for the devalued outcome and stay high for the valued one. The overtraining group
    responds at higher rates in every condition except for the devalued outcome after devaluation.
  source: Figure 3 and its note
  quote: >-
    equivalent response rates for both valued and devalued outcomes prior to devaluation, followed by
    a reduction in responses to the devalued outcome post-devaluation, while responses to the valued
    outcome remained high. Notably, the overtraining group exhibited higher overall response
    frequencies across all conditions—except for the devalued outcome after devaluation—compared to
    the minimal training group
  expected:
  - {quantity: 'minimal training, valued, pre', value: 3.86, tolerance: 0.39, unit: responses/s}
  - {quantity: 'minimal training, devalued, pre', value: 3.94, tolerance: 0.39, unit: responses/s}
  - {quantity: 'minimal training, valued, post', value: 4.43, tolerance: 0.44, unit: responses/s}
  - {quantity: 'minimal training, devalued, post', value: 1.3, tolerance: 0.13, unit: responses/s}
  - {quantity: 'overtraining, valued, pre', value: 4.45, tolerance: 0.45, unit: responses/s}
  - {quantity: 'overtraining, devalued, pre', value: 4.45, tolerance: 0.45, unit: responses/s}
  - {quantity: 'overtraining, valued, post', value: 4.81, tolerance: 0.48, unit: responses/s}
  - {quantity: 'overtraining, devalued, post', value: 1.0, tolerance: 0.1, unit: responses/s}
  criterion: >-
    Shared selection; the mean over participants of each participant's mean raw response rate per cue
    and phase (Figure 3; prereg code). The expected means are the labels inside Figure 3. Reproduced
    when all eight are within tolerance and the overtraining mean is higher in the three cells named
    and not in the fourth. The paper runs no test of the equivalence before devaluation, so it is
    judged on the means alone.
- id: table2-two-clusters
  statement: >-
    A mixture model with two latent clusters best fits the distribution of the behavioral
    adaptation index by the BIC.
  source: Results, Cluster analyses, paragraph 1; Table 2
  quote: >-
    Based on the BIC index, the best-fitting solution identified two latent clusters
  expected:
  - {quantity: BIC with 1 cluster, value: 339.07, tolerance: 3}
  - {quantity: BIC with 2 clusters, value: 311.02, tolerance: 3}
  - {quantity: BIC with 3 clusters, value: 317.67, tolerance: 3}
  - {quantity: BIC with 4 clusters, value: 329.64, tolerance: 3}
  - {quantity: BIC with 5 clusters, value: 341.46, tolerance: 3}
  criterion: >-
    One BAI per kept participant. Models of 1 to 5 clusters with FlexMix, 500 repetitions each,
    compared by BIC (Methods, Cluster analyses). The code fits stepFlexmix(BAI ~ group), so each
    cluster has its own intercept, group slope and variance, with at most 500 iterations and seed
    110. The Methods do not mention group, but Table 2 confirms it, since its log likelihoods and
    AICs imply 3 parameters for one cluster and 7 for two. Reproduced when two clusters have the
    lowest BIC and the BICs are within tolerance; partially reproduced when only the first holds.
    The tolerance is 3 because 10% would exceed the 6.65 that separate the best two models. A mixture
    without group is a variant. By the AIC of Table 2 three clusters fit best (288.27 against
    292.31); the AIC, which the preregistration also names, is reported.
- id: fig4a-most-outcome-sensitive
  statement: >-
    Most participants (71 of 107, 66.36%) fall in the outcome-sensitive cluster, which has the
    higher behavioral adaptation index, and 36 in the outcome-insensitive cluster.
  source: Results, Cluster analyses, paragraphs 1 and 2; Figure 4A; Discussion, paragraph 3
  quote: >-
    the outcome-sensitive cluster comprised the majority of the sample, nearly double the number of
    participants compared to the outcome-insensitive cluster
  depends_on: [table2-two-clusters]
  expected:
  - {quantity: participants in the outcome-sensitive cluster, value: 71, tolerance: 7.1}
  - {quantity: participants in the outcome-insensitive cluster, value: 36, tolerance: 3.6}
  - {quantity: share of participants in the outcome-sensitive cluster, value: 66.36, tolerance: 6.6, unit: '%'}
  criterion: >-
    Participants are assigned to the cluster of highest posterior probability in the two-cluster
    model of table2-two-clusters (FlexMix's clusters(), prereg code). The cluster with the higher
    mean BAI is outcome-sensitive (Results, Cluster analyses). The code refits with one run at seed
    110; where another start gives another solution, the one of highest likelihood is used, as the
    Methods' 500 repetitions intend. Reproduced when the counts are within tolerance.
- id: fig4b-clusters-by-training
  statement: >-
    The share of outcome-sensitive participants is higher after overtraining (40 of 52) than after
    minimal training (31 of 55), and they are the majority in both groups.
  source: Results, Cluster analyses, paragraph 3; Figure 4B
  quote: >-
    The chi-squared test revealed a significant difference in cluster distribution between the two
    groups [ χ 2 (1) = 4.18; p = 0.041]. Specifically, the proportion of outcome-sensitive
    participants was higher in the overtraining group compared with the minimal training group.
    Nonetheless, even in the minimal training condition, the outcome-insensitive cluster represented
    only a minority of participants
  statistics:
  - {test: chi-squared, statistic: χ2(1) = 4.18, p: 0.041, n: 107 participants}
  depends_on: [fig4a-most-outcome-sensitive]
  expected:
  - {quantity: outcome-sensitive participants with minimal training, value: 31, tolerance: 3.1}
  - {quantity: outcome-sensitive participants with overtraining, value: 40, tolerance: 4}
  criterion: >-
    R's prop.test of cluster by group with its default continuity correction (prereg code; the
    printed counts give 4.18 only with the correction). Reproduced when p < 0.05, the
    outcome-sensitive share is higher with overtraining and above half in both groups, and the counts
    are within tolerance. Partially reproduced when the shares are ordered so but the test or a count
    fails. The uncorrected test is a variant.
- id: fig4a-insensitive-cluster-above-zero
  statement: >-
    The outcome-insensitive cluster is not fully insensitive. Its BAI values lie mostly above zero,
    and one third of its members have a BAI above 0.5.
  source: >-
    Results, Cluster analyses, paragraph 2; Figure 4A; Discussion, paragraph beginning "Taken
    together, this evidence raises questions"
  quote: >-
    participants in this first cluster were not completely outcome-insensitive, as their BAI values
    were mostly distributed above zero ... these participants still showed a measurable degree of
    response adaptation (with one third scoring BAI > 0.5)
  depends_on: [fig4a-most-outcome-sensitive]
  expected:
  - {quantity: share of the outcome-insensitive cluster with BAI above 0.5, value: 0.333, tolerance: 0.033}
  criterion: >-
    BAI of the members of the outcome-insensitive cluster. "Mostly" is read as more than half above
    zero. The paper gives no test. Reproduced when that holds and the share above 0.5 is within
    tolerance; partially reproduced when only one holds.
- id: disc-insensitive-comparable-to-prior-sensitive
  statement: >-
    The mean BAI of the outcome-insensitive cluster is comparable to that of the outcome-sensitive
    clusters in the data of Pool et al. (2022) and Gera et al. (2023).
  source: Discussion, paragraph beginning "Taken together, this evidence raises questions"
  quote: >-
    the mean BAI score of our so-called outcome-insensitive cluster was comparable to the
    outcome-sensitive group in prior replications
  data: with_inputs
  depends_on: [fig4a-most-outcome-sensitive]
  criterion: >-
    BAI and clusters of each reanalysed dataset as in the reanalysis code (see
    reanalysis-pci-interaction for the data and fig4a-most-outcome-sensitive for the model; response
    rates normalised within each site for Pool and over the sample for Gera). The paper gives no
    means, test or margin, and its code has none, so "comparable" is open. The readings are (a) the
    mean of this study's outcome-insensitive cluster is closer to the earlier dataset's
    outcome-sensitive mean than to its outcome-insensitive mean; (b) it lies within one standard
    deviation of the earlier outcome-sensitive mean. Both are run, for each earlier dataset, and the
    outcome rests on an assumption where they differ. The three means are reported.
- id: disc-misclassified-low-baseline
  statement: >-
    Some participants who never pressed for the devalued outcome in the test are still classed as
    outcome-insensitive, because their baseline response rates to both cues were very low.
  source: Discussion, paragraph beginning "In this context, we identify a key methodological issue"
  quote: >-
    we found paradoxical cases where participants who never pressed to obtain the devalued outcome
    during the test phase were still classified as outcome-insensitive. This misclassification
    primarily stemmed from the very low baseline response rates to both cues
  depends_on: [fig4a-most-outcome-sensitive]
  criterion: >-
    Members of the outcome-insensitive cluster with a response rate of 0 in all three devalued test
    trials. The paper gives no count and no threshold for "very low". Reproduced when at least two
    such participants exist ("cases") and their mean baseline rates, for the valued and for the
    devalued cue, are both below the sample's means; partially reproduced when they exist but their
    baseline is not lower. Their number and baseline rates are reported.
- id: fig5-three-factors
  statement: >-
    The questionnaire subscales reduce to three factors, impulsivity (the three BIS-11 subscales),
    socio-occupational stress (seven TICS subscales), and affective stress (STAI-Trait with the TICS
    subscales chronic worrying and excessive demands at work).
  source: >-
    Results, Analysis of the moderating effects of individual differences, paragraph 1; Figure 5;
    Supplemental Material, section B1
  quote: >-
    The EFA supported a three-factor model ... The first factor, which we labeled impulsivity , was
    composed solely of the dimensions from the Barratt Impulsiveness Scale. The second factor,
    socio-occupational stress , included several subscales from the Trier Inventory for Chronic Stress
    (TICS). The third factor, labeled affective stress , was primarily correlated with the STAI-Trait
    score and also included two TICS dimensions: chronic worrying (TICS_WORY) and excessive demands
    at work (TICS_EXWO). The validity coefficients were R 2 ₍ Imp ₎ = 0.82, R 2 ₍ Socio-occup ₎ =
    0.95, and R 2 ₍ AffectStress ₎ = 0.96
  expected:
  - {quantity: validity coefficient of impulsivity, value: 0.82, tolerance: 0.082}
  - {quantity: validity coefficient of socio-occupational stress, value: 0.95, tolerance: 0.095}
  - {quantity: validity coefficient of affective stress, value: 0.96, tolerance: 0.096}
  - {quantity: loading of STAI-Trait on affective stress, value: 0.961, tolerance: 0.096}
  - {quantity: loading of chronic worrying on affective stress, value: 0.68, tolerance: 0.068}
  - {quantity: loading of lack of social recognition on socio-occupational stress, value: 0.794, tolerance: 0.079}
  - {quantity: loading of motor impulsiveness on impulsivity, value: 0.559, tolerance: 0.056}
  criterion: >-
    psych's fa, maximum likelihood, oblimin rotation (Methods, Moderating effects of individual
    differences), three factors, on the 13 z-scored subscales (9 TICS, 3 BIS-11, STAI-Trait) of the
    105 kept participants with questionnaires (prereg code). Factors are identified by their
    loadings, up to sign. The code looks at a parallel analysis (fa.parallel, ml) for the number of
    factors but then sets three; what the parallel analysis suggests is reported. Reproduced when
    each subscale has its largest loading on the factor named and the numbers are within tolerance;
    partially reproduced when only the assignment holds, or fails for excessive demands at work
    alone, whose two loadings are close (0.342 and 0.369). "Validity coefficient" is not defined.
    The readings are (a) the multiple R square of the scores with the factors and (b) the correlation
    of the regression scores with the factors, both printed by fa.
- id: stress-factors-correlated
  statement: >-
    Affective stress and socio-occupational stress are moderately correlated (0.61).
  source: >-
    Results, Analysis of the moderating effects of individual differences, paragraph 2; Figure 5
  quote: >-
    We also found that affective stress and socio-occupational stress shared a moderate degree of
    common variance, as reflected by their significant correlation ( r 2 = 0.61, p < .001)
  statistics:
  - {test: correlation, statistic: r2 = 0.61, p: 0.001, p_relation: "<"}
  depends_on: [fig5-three-factors]
  expected:
  - {quantity: correlation of affective and socio-occupational stress, value: 0.61, tolerance: 0.061}
  criterion: >-
    From the oblimin solution of fig5-three-factors. The paper prints r2 and does not say what is
    correlated; the code computes no separate correlation. The readings are (a) the factor
    correlation of the oblique solution, which Figure 5 shows as 0.61; (b) Pearson's r of the two
    regression factor scores; (c) the square of (b). Reproduced when one is within tolerance and the
    correlation of the scores is positive with p < 0.05.
- id: individual-differences-no-moderation
  statement: >-
    None of the three factors modulates how the response rate changes with devaluation across cues
    and training groups.
  source: >-
    Results, Analysis of the moderating effects of individual differences, paragraph 3;
    Supplemental Material, section B2
  quote: >-
    None of the factors showed significant interaction effects, indicating that they did not modulate
    the response changes before and after devaluation across training groups (socio-occupational
    stress: β = 0.18, SE = 0.22, 95% CI [−0.25, 0.61], p = .41; affective stress: β = 0.18, SE =
    0.22, 95% CI [−0.24, 0.60], p = .40; impulsivity: β = 0.16, SE = 0.22, 95% CI [−0.28, 0.59], p =
    .48)
  statistics:
  - {about: 'group x cue x phase x socio-occupational stress', test: linear mixed model, statistic: β = 0.18, p: 0.41, ci: {level: 0.95, low: -0.25, high: 0.61}, n: 105 participants}
  - {about: 'group x cue x phase x affective stress', test: linear mixed model, statistic: β = 0.18, p: 0.4, ci: {level: 0.95, low: -0.24, high: 0.6}, n: 105 participants}
  - {about: 'group x cue x phase x impulsivity', test: linear mixed model, statistic: β = 0.16, p: 0.48, ci: {level: 0.95, low: -0.28, high: 0.59}, n: 105 participants}
  depends_on: [fig5-three-factors]
  criterion: >-
    A claim of absence. One LMM per factor (Methods, Moderating effects of individual differences),
    normalised response rate on group x cue x phase x factor score plus trial order, with random
    intercepts and cue x phase slopes by participant (prereg code, (1 + cue*prepost | ID)). Factor
    scores by psych's factor.scores, regression method. Judged on the four-way interaction, the one
    the paper reports. Reproduced when none of the three has p < 0.05.
- id: varimax-no-moderation
  statement: >-
    With varimax rotation, excessive demands at work moves from affective to socio-occupational
    stress, and again no factor modulates the change in response rate.
  source: >-
    Results, Analysis of the moderating effects of individual differences, paragraph 4
  quote: >-
    This yielded a slightly different solution, with the TICS_EXWO subscale (previously part of the
    affective stress factor) now loading onto socio-occupational stress . ... However, once again, we
    found no significant interaction effects (socio-occupational stress: β = 0.13, SE = 0.22, 95% CI
    [−0.30, 0.56], p = .56; affective stress: β = 0.13, SE = 0.22, 95% CI [−0.29, 0.55], p = .54;
    impulsivity : β = 0.15, SE = 0.22, 95% CI [−0.28, 0.58], p = .50)
  statistics:
  - {about: 'group x cue x phase x socio-occupational stress', test: linear mixed model, statistic: β = 0.13, p: 0.56, ci: {level: 0.95, low: -0.3, high: 0.56}, n: 105 participants}
  - {about: 'group x cue x phase x affective stress', test: linear mixed model, statistic: β = 0.13, p: 0.54, ci: {level: 0.95, low: -0.29, high: 0.55}, n: 105 participants}
  - {about: 'group x cue x phase x impulsivity', test: linear mixed model, statistic: β = 0.15, p: 0.5, ci: {level: 0.95, low: -0.28, high: 0.58}, n: 105 participants}
  criterion: >-
    As fig5-three-factors with varimax in place of oblimin (Methods, Moderating effects of
    individual differences; a comment in the prereg code), then the LMMs of
    individual-differences-no-moderation on the new scores. Reproduced when excessive demands at work
    has its largest loading on socio-occupational stress and no four-way interaction has p < 0.05;
    partially reproduced when only the second holds.
- id: supp-b3-ocir-bdi-no-moderation
  statement: >-
    Adding the OCI-R and BDI-II scores gives the same three factors, with both scores in affective
    stress, and still no factor modulates the change in response rate.
  source: Supplemental Material, section B3
  quote: >-
    The two new measures of depression (BDI) and obsessive-compulsive symptoms (OCI-R) were
    assimilated into this last dimension of affective stress. ... We performed a linear mixed model
    for each factor and found no significant interaction effects
  statistics:
  - {about: 'group x cue x phase x socio-occupational stress', test: linear mixed model, statistic: β = 0.18, p: 0.41, ci: {level: 0.95, low: -0.25, high: 0.61}, n: 105 participants}
  - {about: 'group x cue x phase x affective stress', test: linear mixed model, statistic: β = 0.18, p: 0.39, ci: {level: 0.95, low: -0.24, high: 0.61}, n: 105 participants}
  - {about: 'group x cue x phase x impulsivity', test: linear mixed model, statistic: β = 0.17, p: 0.44, ci: {level: 0.95, low: -0.26, high: 0.6}, n: 105 participants}
  criterion: >-
    As fig5-three-factors and individual-differences-no-moderation, with the OCI-R and BDI-II total
    scores added to the 13 subscales, oblimin rotation (supplement, B3; exploratory code, which
    enters trial order as a factor here). Reproduced when both scores have their largest loading on
    the factor led by STAI-Trait and no four-way interaction has p < 0.05; partially reproduced when
    only the second holds.
- id: liking-modulates-response-change
  statement: >-
    The change in response rate for each cue after devaluation depends on how much its outcome is
    liked, shown by a cue by phase by outcome liking interaction.
  source: >-
    Results, Relationship between devaluation efficacy and changes in response rate following
    devaluation, paragraph 1; Supplemental Material, section B4, Table 7
  quote: >-
    Our LMM revealed a significant interaction between cue, phase, and outcome liking ( β = 0.53, SE
    = 0.18, 95% CI [0.18, 0.88], p = .003), indicating that pre–post devaluation changes in press
    frequency for each cue were influenced by pleasantness ratings
  statistics:
  - {about: cue x phase x outcome liking, test: linear mixed model, statistic: β = 0.53, p: 0.003, ci: {level: 0.95, low: 0.18, high: 0.88}, n: 107 participants}
  expected:
  - {quantity: coefficient of cue x phase x outcome liking, value: 0.53, tolerance: 0.35}
  criterion: >-
    Normalised response rate on cue x phase x outcome liking plus trial order, random intercepts and
    slopes for cue x phase and trial order by participant (Methods, Relationship between devaluation
    efficacy, paragraph 2; exploratory code, (1 + cue*prepost + itemxcondition | ID)). Outcome liking
    is the participant's rating of the outcome of the trial's cue, given once after devaluation,
    z-scored over all trial rows (exploratory code). The tolerance is the half width of the paper's
    interval. Reproduced when the interaction is positive with p < 0.05 and within tolerance. If the
    model does not converge or is singular, that is reported and the fit is kept, as in the code.
- id: fig6b-liking-by-cluster
  statement: >-
    The difference in liking between valued and devalued outcomes depends on the cluster. Both
    clusters like the valued outcome more, but the outcome-insensitive cluster likes the devalued
    outcome more than the outcome-sensitive cluster does.
  source: >-
    Results, Relationship between devaluation efficacy and changes in response rate following
    devaluation, paragraphs 2 and 3; Figure 6B; Supplemental Material, section B4, Table 8
  quote: >-
    we found a significant interaction between cue and cluster ( β = 0.44, SE = 0.04, 95% CI [0.37,
    0.51], p < .001) ... although both clusters rated the valued outcome as more pleasant than the
    devalued outcome (outcome-insensitive: t (1,1821) = −52.04, SE = 0.03, p < .001, d = 2.44;
    outcome-sensitive: t (1,1821) = −94.48, SE = 0.02, p < .001, d = 4.43), participants in the
    outcome-insensitive cluster rated the devalued outcome as significantly more pleasant compared to
    those in the outcome-sensitive cluster ( t (1, 141) = 7.58, SE = 0.05, p < .001, d = 1.28)
  statistics:
  - {about: cue x cluster, test: linear mixed model, statistic: β = 0.44, p: 0.001, p_relation: "<", ci: {level: 0.95, low: 0.37, high: 0.51}, n: 107 participants}
  - {about: 'devalued against valued, outcome-insensitive', test: post hoc comparison, statistic: 't(1,1821) = -52.04', p: 0.001, p_relation: "<"}
  - {about: 'devalued against valued, outcome-sensitive', test: post hoc comparison, statistic: 't(1,1821) = -94.48', p: 0.001, p_relation: "<"}
  - {about: 'outcome-insensitive against outcome-sensitive, devalued outcome', test: post hoc comparison, statistic: 't(1, 141) = 7.58', p: 0.001, p_relation: "<"}
  depends_on: [fig4a-most-outcome-sensitive]
  expected:
  - {quantity: coefficient of cue x cluster, value: 0.44, tolerance: 0.07}
  criterion: >-
    Outcome liking (z-scored) on cue x cluster with a random intercept by participant (Methods,
    Relationship between devaluation efficacy, paragraph 3), on the trial rows, then contrasts of the
    estimated marginal means without and with Tukey's correction (exploratory code). The tolerance is
    the half width of the paper's interval. Reproduced when the interaction is within tolerance and
    it and the three contrasts have p < 0.05, corrected, in the stated directions; partially
    reproduced when the tests hold but not the value. The rows repeat each rating once per trial, 18
    rows for 2 ratings, which the printed df of 1821 show the paper did too; the same model on one
    rating per participant and cue is a variant and does not decide the outcome.
- id: fig6b-valued-liking-same
  statement: >-
    The two clusters do not differ in their liking of the valued outcome.
  source: >-
    Results, Relationship between devaluation efficacy and changes in response rate following
    devaluation, paragraph 3; Figure 6B
  quote: >-
    No significant difference was found between clusters in liking scores for the valued outcome ( t
    (1, 141) = −1.00, SE = 0.05, p = .320, d = 0.17)
  statistics:
  - {about: 'outcome-insensitive against outcome-sensitive, valued outcome', test: post hoc comparison, statistic: 't(1, 141) = -1.00', p: 0.32}
  depends_on: [fig4a-most-outcome-sensitive]
  criterion: >-
    A claim of absence, judged on the contrast between clusters for the valued outcome in the model
    of fig6b-liking-by-cluster, uncorrected as printed (exploratory code). Reproduced when p >= 0.05.
- id: fig6a-bai-dei-correlation
  statement: >-
    The behavioral adaptation index correlates positively with the devaluation efficacy index
    (Spearman's ρ = 0.32). The more effective the devaluation, the larger the change in responding.
  source: >-
    Results, Relationship between devaluation efficacy and changes in response rate following
    devaluation, last paragraph; Figure 6A
  quote: >-
    we found a positive and significant correlation between the behavioral adaptation index (BAI) and
    the pre-calculated devaluation efficacy index (DEI) (ρ = 0.32, p < .001)
  statistics:
  - {test: Spearman's rank correlation, statistic: ρ = 0.32, p: 0.001, p_relation: "<", n: 107 participants}
  expected:
  - {quantity: Spearman's ρ of BAI and DEI, value: 0.32, tolerance: 0.032}
  criterion: >-
    One BAI and one DEI per kept participant, DEI = liking of the valued outcome minus liking of the
    devalued outcome (Methods, Exploratory analyses, paragraph 4), Spearman's correlation, two-sided.
    Reproduced when ρ is within tolerance with p < 0.05; partially reproduced when it is positive with
    p < 0.05 only. The exploratory code differs from the Methods. It z-scores the valued rating but
    not the devalued one before subtracting, and the axis of Figure 6A (about 5.3 down to -12) shows
    that the plotted index was made so. That index is run as a named variant, and the notes say which
    of the two gives the printed ρ.
- id: reanalysis-hci-no-interaction
  statement: >-
    In the data of Pool et al. and of Gera et al., the change in hunger does not modulate the change
    in response rate for each cue after devaluation.
  source: >-
    Results, Reanalyses of data from Pool et al. and Gera et al., paragraph 1; Supplemental
    Material, section C1, Tables 9 and 10
  quote: >-
    The LMM analyses did not reveal a significant interaction between cue, phase, and the hunger
    change index (HCI) on press frequency, in either the Pool dataset ( β = 0.01, SE = 0.04, 95% CI
    [−0.06, 0.08], p = .746) or the Gera dataset ( β = 0.04, SE = 0.06, 95% CI [−0.08, 0.16], p =
    .501)
  statistics:
  - {about: 'cue x phase x HCI, Pool', test: linear mixed model, statistic: β = 0.01, p: 0.746, ci: {level: 0.95, low: -0.06, high: 0.08}}
  - {about: 'cue x phase x HCI, Gera', test: linear mixed model, statistic: β = 0.04, p: 0.501, ci: {level: 0.95, low: -0.08, high: 0.16}}
  data: elsewhere
  where: &prior >-
    GitHub evapool/MULTILAB_HABIT (Pool et al. 2022) and ranigera/MultiModalMRI_Habits (Gera et al.
    2023), as the paper names them, without a commit; the tables the authors extracted from them are
    in OSF component ezbrh (FULL_DATABASE_POOL.txt, FULL_DATABASE_GERA.txt)
  criterion: >-
    A claim of absence, judged on the cue x phase x HCI term of the models of
    reanalysis-pci-interaction. Reproduced when it has p >= 0.05 in both datasets.
- id: reanalysis-pci-interaction
  statement: >-
    In both earlier datasets the change in pleasantness modulates the change in response rate for
    each cue after devaluation.
  source: >-
    Results, Reanalyses of data from Pool et al. and Gera et al., paragraph 2; Supplemental
    Material, section C1, Tables 9 and 10
  quote: >-
    the pleasantness change index (PCI) showed a significant interaction with cue and phase factors
    on both the Pool ( β = −0.06, SE = 0.03, 95% CI [−0.12, −0.001], p = .045) and Gera datasets ( β =
    −0.33, SE = 0.05, 95% CI [−0.43, −0.23], p < .001)
  statistics:
  - {about: 'cue x phase x PCI, Pool', test: linear mixed model, statistic: β = -0.06, p: 0.045, ci: {level: 0.95, low: -0.12, high: -0.001}}
  - {about: 'cue x phase x PCI, Gera', test: linear mixed model, statistic: β = -0.33, p: 0.001, p_relation: "<", ci: {level: 0.95, low: -0.43, high: -0.23}}
  data: elsewhere
  where: *prior
  expected:
  - {quantity: 'coefficient of cue x phase x PCI, Pool', value: -0.06, tolerance: 0.06}
  - {quantity: 'coefficient of cue x phase x PCI, Gera', value: -0.33, tolerance: 0.1}
  criterion: >-
    Per dataset, normalised response rate on cue x phase x PCI x HCI plus trial order (a number), with
    random intercepts and slopes for cue and for phase by participant (Methods, Reanalyses, paragraph
    4; reanalysis code). PCI and HCI are defined in Methods, Reanalyses, paragraph 2. The code takes
    the same last training block and extinction test as in the main study, z-scores response rate,
    liking and hunger over the trial rows (within each of the five sites for Pool, over the sample for
    Gera), and drops the hunger rating of Pool participant 115, recorded on a wrong scale. The paper
    does not state how many participants each reanalysis holds. Tolerances are the half widths of the
    paper's intervals. Reproduced when the term is negative with p < 0.05 and within tolerance in both
    datasets; partially reproduced when that holds in one.
- id: fig7-hunger-by-cluster
  statement: >-
    In both earlier datasets hunger falls after devaluation in both clusters, and phase interacts with
    cluster, with a smaller fall in the outcome-insensitive cluster of Pool et al. and the opposite
    in Gera et al.
  source: >-
    Results, Reanalyses of data from Pool et al. and Gera et al., paragraphs 3 and 4; Figure 7;
    Supplemental Material, section C1, Tables 11 and 12
  quote: >-
    For hunger levels, we found a significant phase × cluster interaction in both the Pool dataset (
    β = 0.16 ... and the Gera dataset ( β = 0.26, SE = 0.04, 95% CI [0.18, 0.34], p < .001) ... The
    decrease in hunger levels following devaluation was significant in both datasets, even after
    applying Tukey’s HSD correction, and was observed in both the outcome-insensitive cluster ... and
    the outcome-sensitive cluster ... the phase × cluster interaction appeared to be driven by a
    smaller decrease in hunger levels within the outcome-insensitive cluster compared with the
    outcome-sensitive cluster (Fig. 7 A). In contrast, the Gera et al. ( 2023 ) dataset showed the
    opposite pattern
  statistics:
  - {about: 'phase x cluster, Pool, as in the supplement', test: linear mixed model, statistic: β = -0.164, p: 0.001, p_relation: "<", ci: {level: 0.95, low: -0.217, high: -0.11}}
  - {about: 'phase x cluster, Gera', test: linear mixed model, statistic: β = 0.26, p: 0.001, p_relation: "<", ci: {level: 0.95, low: 0.18, high: 0.34}}
  - {about: 'pre against post, outcome-insensitive, Pool', test: post hoc comparison, statistic: 't(1, 4953) = -100.85', p: 0.001, p_relation: "<", corrected: Tukey}
  - {about: 'pre against post, outcome-sensitive, Pool', test: post hoc comparison, statistic: 't(1, 4953) = -73.18', p: 0.001, p_relation: "<", corrected: Tukey}
  - {about: 'pre against post, outcome-insensitive, Gera', test: post hoc comparison, statistic: 't(1, 2093) = 49.67', p: 0.001, p_relation: "<", corrected: Tukey}
  - {about: 'pre against post, outcome-sensitive, Gera', test: post hoc comparison, statistic: 't(1, 2093) = 32.80', p: 0.001, p_relation: "<", corrected: Tukey}
  data: elsewhere
  where: *prior
  expected:
  - {quantity: 'coefficient of phase x cluster, Pool, with pre and outcome-insensitive as +0.5', value: -0.164, tolerance: 0.054}
  - {quantity: 'coefficient of phase x cluster, Gera, with pre and outcome-insensitive as +0.5', value: 0.264, tolerance: 0.081}
  criterion: >-
    Per dataset, clusters of the BAI from a two-cluster FlexMix model with group, as in
    fig4a-most-outcome-sensitive; z-scored hunger on phase x cluster with a random intercept by
    participant, on the trial rows (Methods, Reanalyses, paragraph 5; reanalysis code, which codes pre
    as +0.5 here). The text prints the Pool coefficient as 0.16 with the interval [0.11, -0.22] and
    the supplement as -0.164 [-0.217, -0.110]; the supplement's sign is used, as it matches the
    direction the text describes. Tolerances are the half widths of the intervals. Reproduced when, in
    both datasets, the interaction has p < 0.05, the stated direction and a value within tolerance,
    and hunger falls in both clusters with Tukey-adjusted p < 0.05; partially reproduced when that
    holds in one dataset.
- id: fig7-hunger-clusters-same
  statement: >-
    In neither earlier dataset does hunger differ between the clusters, before or after devaluation.
  source: >-
    Results, Reanalyses of data from Pool et al. and Gera et al., paragraph 3; Figure 7
  quote: >-
    post hoc comparisons between clusters did not reach significance, either before devaluation (Pool
    dataset: t (1, 320) = −0.73, SE = 0.07, p = .467, d = 0.08; Gera dataset: t (1, 128) = 0.32, SE =
    0.13, p = .747, d = 0.06) or after devaluation (Pool dataset: t (1, 352) = 1.64, SE = 0.07, p =
    .101, d = 0.18; Gera dataset: t (1, 137) = −1.68, SE = 0.13, p = .095, d = 0.29)
  statistics:
  - {about: 'clusters before devaluation, Pool', test: post hoc comparison, statistic: 't(1, 320) = -0.73', p: 0.467}
  - {about: 'clusters before devaluation, Gera', test: post hoc comparison, statistic: 't(1, 128) = 0.32', p: 0.747}
  - {about: 'clusters after devaluation, Pool', test: post hoc comparison, statistic: 't(1, 352) = 1.64', p: 0.101}
  - {about: 'clusters after devaluation, Gera', test: post hoc comparison, statistic: 't(1, 137) = -1.68', p: 0.095}
  data: elsewhere
  where: *prior
  criterion: >-
    A claim of absence, judged on the contrasts between clusters within each phase in the models of
    fig7-hunger-by-cluster, uncorrected as printed (reanalysis code). Reproduced when all four have
    p >= 0.05.
- id: fig8a-pool-liking-by-cluster
  statement: >-
    In the data of Pool et al., phase, cue and cluster interact in outcome liking. After devaluation
    the outcome-insensitive cluster likes the valued outcome less than the outcome-sensitive cluster,
    a difference that does not survive Tukey's correction.
  source: >-
    Results, Reanalyses of data from Pool et al. and Gera et al., paragraph 5; Figure 8A;
    Supplemental Material, sections C1 (Table 13) and C2
  quote: >-
    In the Pool dataset, this triple interaction effect ( β = 0.59, SE = 0.04, 95% CI [0.51, 0.67], p
    < .001) was likely due to a larger decrease in pleasantness ratings for the valued cue from pre-
    to post-devaluation among outcome-insensitive participants ... the outcome-insensitive cluster
    showed significantly lower liking ratings for the valued cue compared to the outcome-sensitive
    cluster ( t (1, 320) = −2.63, SE = 0.10, p = .009, d = 0.29). However, this difference did not
    remain significant after applying Tukey’s HSD correction
  statistics:
  - {about: phase x cue x cluster, test: linear mixed model, statistic: β = 0.59, p: 0.001, p_relation: "<", ci: {level: 0.95, low: 0.51, high: 0.67}}
  - {about: 'clusters, valued cue after devaluation', test: post hoc comparison, statistic: 't(1, 320) = -2.63', p: 0.009}
  - {about: 'clusters, valued cue after devaluation, corrected', test: post hoc comparison, p: 0.149, corrected: Tukey}
  data: elsewhere
  where: *prior
  expected:
  - {quantity: 'coefficient of phase x cue x cluster, with pre, valued and outcome-insensitive as +0.5', value: 0.59, tolerance: 0.08}
  criterion: >-
    Clusters as in fig7-hunger-by-cluster. Z-scored outcome liking on phase x cue x cluster with random
    intercepts and slopes for phase and for cue by participant, on the trial rows, then contrasts of
    the estimated marginal means (Methods, Reanalyses, paragraph 5; reanalysis code, which codes pre
    and valued as +0.5 here). The tolerance is the half width of the interval. Reproduced when the
    interaction has p < 0.05 within tolerance and the contrast has p < 0.05 uncorrected and p >= 0.05
    corrected, with lower liking in the outcome-insensitive cluster; partially reproduced when only
    the interaction holds.
- id: fig8b-gera-liking-by-cluster
  statement: >-
    In the data of Gera et al., phase, cue and cluster interact in outcome liking, as the
    outcome-insensitive cluster likes the devalued outcome more than the outcome-sensitive cluster
    after devaluation, also after Tukey's correction.
  source: >-
    Results, Reanalyses of data from Pool et al. and Gera et al., paragraph 6; Figure 8B;
    Supplemental Material, sections C1 (Table 14) and C2
  quote: >-
    the phase × cue × cluster interaction ( β = 0.69, SE = 0.05, 95% CI [0.58, 0.79], p < .001) was
    driven by the outcome-insensitive group rating the devalued cue as significantly more pleasant
    than the outcome-sensitive group after devaluation ( t (1, 128) = 3.77, SE = 0.16, p < .001, d =
    0.67) (Fig. 8 B). This difference remained significant even after applying Tukey’s HSD correction
  statistics:
  - {about: phase x cue x cluster, test: linear mixed model, statistic: β = 0.69, p: 0.001, p_relation: "<", ci: {level: 0.95, low: 0.58, high: 0.79}}
  - {about: 'clusters, devalued cue after devaluation', test: post hoc comparison, statistic: 't(1, 128) = 3.77', p: 0.001, p_relation: "<"}
  - {about: 'clusters, devalued cue after devaluation, corrected', test: post hoc comparison, p: 0.006, corrected: Tukey}
  data: elsewhere
  where: *prior
  expected:
  - {quantity: 'coefficient of phase x cue x cluster, with pre, valued and outcome-insensitive as +0.5', value: 0.69, tolerance: 0.105}
  criterion: >-
    The model and contrasts of fig8a-pool-liking-by-cluster on the Gera data (Methods, Reanalyses,
    paragraph 5; reanalysis code). The tolerance is the half width of the interval. Reproduced when the
    interaction has p < 0.05 within tolerance and the contrast has Tukey-adjusted p < 0.05 with higher
    liking in the outcome-insensitive cluster; partially reproduced when only the interaction holds.
- id: supp-c2-satiation-not-specific
  statement: >-
    In both earlier datasets and both clusters, liking falls after devaluation for the valued as well
    as the devalued outcome, which suggests a nonspecific satiation effect.
  source: >-
    Discussion, paragraph beginning "Examining the data from Pool et al."; Supplemental Material,
    section C2, table of pre against post changes
  quote: >-
    liking scores for both still-valued and devalued rewards dropped significantly after devaluation
    (see Supplemental Material C2), suggesting a nonspecific satiation effect
  statistics:
  - {about: 'valued, pre against post, outcome-sensitive, Pool', test: post hoc comparison, statistic: t = 4.089, p: 0.001, corrected: Tukey}
  - {about: 'valued, pre against post, outcome-insensitive, Pool', test: post hoc comparison, statistic: t = 13.042, p: 0.001, p_relation: "<", corrected: Tukey}
  - {about: 'valued, pre against post, outcome-sensitive, Gera', test: post hoc comparison, statistic: t = 3.608, p: 0.01, corrected: Tukey}
  - {about: 'valued, pre against post, outcome-insensitive, Gera', test: post hoc comparison, statistic: t = 5.142, p: 0.001, p_relation: "<", corrected: Tukey}
  - {about: 'devalued, pre against post, all four, the smallest t', test: post hoc comparison, statistic: t = 16.643, p: 0.001, p_relation: "<", corrected: Tukey}
  data: elsewhere
  where: *prior
  criterion: >-
    The contrasts of post against pre within each cue and cluster in the models of
    fig8a-pool-liking-by-cluster and fig8b-gera-liking-by-cluster (supplement, C2). Reproduced when
    all eight show lower liking after devaluation with Tukey-adjusted p < 0.05; partially reproduced
    when all four of one dataset do.
- id: supp-c2-no-baseline-cluster-difference
  statement: >-
    Before devaluation the clusters of the two earlier datasets do not differ in their liking of
    either outcome.
  source: Supplemental Material, section C2, table of cluster differences
  quote: >-
    Before the devaluation occurred, there were no between-cluster differences in pleasantness ratings
    for valued and devalued outcomes in none of the cases
  statistics:
  - {about: 'valued, Pool', test: post hoc comparison, statistic: t = 1.632, p: 0.104}
  - {about: 'devalued, Pool', test: post hoc comparison, statistic: t = -0.710, p: 0.478}
  - {about: 'valued, Gera', test: post hoc comparison, statistic: t = -0.811, p: 0.419}
  - {about: 'devalued, Gera', test: post hoc comparison, statistic: t = -0.006, p: 0.996}
  data: elsewhere
  where: *prior
  criterion: >-
    A claim of absence, judged on the contrasts between clusters before devaluation in the models of
    fig8a-pool-liking-by-cluster and fig8b-gera-liking-by-cluster, uncorrected (supplement, C2).
    Reproduced when all four have p >= 0.05.
- id: fig9a-bai-pci-correlation
  statement: >-
    The behavioral adaptation index correlates positively with the pleasantness change index in the
    data of Pool et al. (ρ = 0.201) and of Gera et al. (ρ = 0.275).
  source: >-
    Results, Reanalyses of data from Pool et al. and Gera et al., last paragraph; Figure 9A
  quote: >-
    a significant positive correlation between the behavioral adaptation index (BAI) and the
    corresponding pleasantness change ... (PCI) in both the Pool dataset (ρ = 0.201, p < .001) and
    the Gera dataset (ρ = 0.275, p = .006)
  statistics:
  - {about: Pool, test: Spearman's rank correlation, statistic: ρ = 0.201, p: 0.001, p_relation: "<"}
  - {about: Gera, test: Spearman's rank correlation, statistic: ρ = 0.275, p: 0.006}
  data: elsewhere
  where: *prior
  expected:
  - {quantity: 'Spearman''s ρ of BAI and PCI, Pool', value: 0.201, tolerance: 0.02}
  - {quantity: 'Spearman''s ρ of BAI and PCI, Gera', value: 0.275, tolerance: 0.028}
  criterion: >-
    One BAI and one PCI per participant (Methods, Reanalyses, paragraphs 2 and 6), on the normalised
    measures of reanalysis-pci-interaction, Spearman's correlation. The text says the p-values carry
    Tukey's correction, which does not apply to correlations; the reanalysis code uses Holm's over the
    three pairs of BAI, PCI and HCI, and Holm's is used. Reproduced when ρ is within tolerance with
    p < 0.05 in both datasets; partially reproduced when both are positive with p < 0.05 only, or one
    dataset passes in full. Uncorrected p-values are shown too.
- id: fig9b-bai-hci-no-correlation
  statement: >-
    The behavioral adaptation index does not correlate with the hunger change index in either earlier
    dataset.
  source: >-
    Results, Reanalyses of data from Pool et al. and Gera et al., paragraph 4; Figure 9B
  quote: >-
    subsequent analyses revealed no significant correlation between HCI and BAI variables in either
    the Pool dataset (ρ = 0.049, p = .785) or the Gera dataset (ρ = −0.164, p = .138)
  statistics:
  - {about: Pool, test: Spearman's rank correlation, statistic: ρ = 0.049, p: 0.785}
  - {about: Gera, test: Spearman's rank correlation, statistic: ρ = -0.164, p: 0.138}
  data: elsewhere
  where: *prior
  criterion: >-
    A claim of absence. As fig9a-bai-pci-correlation, for BAI and HCI, with Holm's correction over the
    three pairs (reanalysis code). Reproduced when both have p >= 0.05.
E
python tools/claims_check.py claims/vazquez-millan-2026.yaml paper/10.3758-s13428-026-03099-6.txt
grep -n -i "rather\|—" claims/vazquez-millan-2026.yaml
python3 -c "
import yaml
c=yaml.safe_load(open('claims/vazquez-millan-2026.yaml'))['claims'];print(len(c))
for k in('quote','statistics','criterion','expected'):print(k,sum(k in x for x in c))
print([x['id'] for x in c if x.get('data')], [d for x in c for d in x.get('depends_on',[]) if d not in {y['id'] for y in c}])"; git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i '315s/conditions—except for the devalued outcome after devaluation—compared to/conditions ... except for the devalued outcome after devaluation ... compared to/' claims/vazquez-millan-2026.yaml
sed -n 308,318p claims/vazquez-millan-2026.yaml; grep -c "—" claims/vazquez-millan-2026.yaml
python tools/claims_check.py claims/vazquez-millan-2026.yaml paper/10.3758-s13428-026-03099-6.txt; git status --short claims paper docs tools
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/vazquez-millan-2026.yaml`, and the quote checker reports 0 problems. I did not commit anything or open any data file, neither the dataset's nor the processed tables stored beside the code.

## Text and code read
- **Paper:** version of record from Europe PMC (PMC13342024), main text with Methods, plus Supplemental Material 1 (30 pages, sections A to C).
- **Code (OSF tfhea):** the scripts for preprocessing, preregistered, exploratory and reanalysis steps, and the main MATLAB task script. File ids and md5 prefixes of the R scripts are in the opening comment.
- **Also on OSF:** the preregistration, and the authors' manuscript PDF for numbers printed only inside Figures 3 and 4.

## Claims
There are 38 claims: 37 findings and 1 link check on the sample (123 participants, 107 kept, 55 and 52 per group).

| | Claims |
|---|---|
| With a quote | 38 |
| With a criterion | 38 |
| With statistics | 28 |
| With expected values | 23 |

- **On this dataset:** 27 claims.
- **`with_inputs`:** 1 claim also needs the Pool et al. (2022) and Gera et al. (2023) data.
- **`elsewhere`:** 10 claims rest only on those two datasets.

## Open details and the readings named
- **"Comparable" cluster means (Discussion):** no margin or test is given. The readings are closer to the earlier sensitive mean than to the insensitive one, or within 1 SD of the sensitive mean. Neither comes from the paper.
- **Correlation of the stress factors, "r² = 0.61":** the readings are the factor correlation, Pearson's r of the factor scores, or its square.
- **"Validity coefficients":** the readings are multiple R², or the correlation of scores with factors.
- **"Very low" baseline and "mostly" above zero:** the paper gives no thresholds, so the criteria state the rule used.

## Where the paper and its code or supplement disagree
- **Devaluation efficacy index:** the code z-scores only the valued rating, and Figure 6A was plotted that way. The Methods' formula decides; the code's version is a variant.
- **Bayes factors for liking:** the code's ratio appears to be the inverse of what the text says. The text decides; the code's direction is a variant.
- **Mixture model:** the code includes training group, which the Methods omit. Table 2's parameter counts confirm the code.
- **Reanalysis correlations:** the text says Tukey, the code uses Holm. Holm is used.
- **Hunger interaction in Pool:** the sign differs between text and supplement. The supplement's sign is used.

## Missing from the paper
- The sample sizes of the two reanalyses.
- A commit for either GitHub repository.
- The seed for the Bayes factors.

None of these stopped a claim from being written.

## End of run

32 turns, 6 minutes, $2.84 at API prices, result: success.
