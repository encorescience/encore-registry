# inagaki-2022 · claims · run 48188737174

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

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml | head -150; wc -l claims/fouke-2025.yaml paper/*.txt; cat papers/datasets/inagaki-2022.yaml; head -30 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^## \|^### \|^Figure\|^Fig" paper/*.txt | head -150; sed -n 150,321p claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 27,135p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0dcbbc11-2dfa-4db5-9b9e-a027a787a26e/tool-results/bi122m8d6.txt"
}
```

```
1	## Results
2	
3	## A mode switch before movement initiation
4	
5	We studied head-restrained mice performing a delayed-response task ( Guo et al., 2014b ) ( Figures 1A and 1B , Movie S1 ). A tactile stimulus, an object presented to the right whiskers at one of two locations during the sample epoch, instructed lick direction (left or right). Mice were trained to withhold licking during the following delay epoch (1.2 s). After an auditory Go cue (3 or 3.4 kHz, 0.1s), licking in the correct direction was rewarded. In this task mice plan upcoming movements during the delay epoch and release planned movements following the Go cue.
6	
7	We performed extracellular recordings in left ALM (5136 putative pyramidal neurons). Consistent with previous reports ( Guo et al., 2014b ; Inagaki et al., 2018 ), ALM neurons showed spike rates selective for lick direction (selectivity; p < 0.05, ranksum test) during the delay (1926/5136 neurons) and the response epochs (2641/5136 neurons). An early hypothesis suggested that preparatory activity is a subthreshold version of the activity that later causes the movement ( Tanji and Evarts, 1976 ). This would imply that the Go cue enhances each neuron’s preparatory activity to trigger movement. Some neurons have activity consistent with this view. For example, cell #653 shows delay selectivity, and consistent selectivity peaks after the Go cue ( Figure 1C ). More generally, activity patterns changed qualitatively after the Go cue ( Figures 1C , S1A , and S1D ) ( Kaufman et al., 2014 ). For example, cell #2484 shows lick-left selectivity during the delay epoch, but the selectivity collapses during the response epoch. In addition, a subset of cells (177/5136 cells) switched selectivity. The simple notion that preparatory activity is a subthreshold motor command therefore does not explain ALM activity around the time of movement initiation.
8	
9	To quantify how movement-related selectivity in ALM evolves at a population level we analyzed neural
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 135,300p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0dcbbc11-2dfa-4db5-9b9e-a027a787a26e/tool-results/bkgbth4sp.txt"
}
```

```
1	## RESOURCE AVAILABILITY
2	
3	## Lead contact
4	
5	Further information and requests for resources and reagents should be directed to and will be fulfilled by the lead contact, Hidehiko K. Inagaki ( [removed: an e-mail address] ).
6	
7	## Materials availability
8	
9	This study did not generate new unique reagents.
10	
11	This study did not generate new mouse lines.
12	
13	## Data and code availability
14	
15	Recording data with example codes will be deposited at Dandiarchive.org . Accession numbers are listed in the key resources table .
16	
17	This paper does not report the original code.
18	
19	Any additional information required to reanalyse the data reported in this work paper is available from the Lead Contact upon request.
20	
[... 147 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; awk 'NR>300 && length($0)>0 {print NR": "substr($0,1,160)}' *.txt | head -300
```

```
301: Figure S2. Related to Figure 2 . Attenuated CD response but intact D go with silencing of ALM output A. Coronal brain sections showing bilateral expression of s
303: Figure S2. Related to Figure 2 . Attenuated CD response but intact D go with silencing of ALM output
305: A. Coronal brain sections showing bilateral expression of stGtACR1 in PT lower cells. Left, ALM. Right, injection sites in the medulla (see Supplementary Table 
307: B. Schema of PT lower silencing experiments.
309: C. Calibration of laser power. Behavioral effect of PT lower silencing with different laser intensities. Thin lines, individual animals (n = 4 mice). Thick line
311: D. PT lower silencing resulted in loss of lick within 0.6 s after the Go cue ( Figure 2C ), whereas the probability to lick within 1.5 s after the Go cue (laser
313: E. Example putative PT lower cells (cells with a significant decrease in activity during the silencing; left three cells) and PT lower -inhibited cells (cells w
315: F. Grand average PSTH of putative PT lower cells (n = 150 cells), and PT lower -inhibited cells (n = 129 cells). Note that putative PT lower cells do not have a
317: G. Projection of activity along CD response defined only using putative PT lower cells (left) and all putative pyramidal cells excluding putative PT lower cells
319: H. Lack of stGtACR-mediated axonal excitation of ALM neurons in the PT lower silencing experiments in contrast to PPN/MRN neurons in the PPN/MRN silencing exper
321: I. Projection of activity along CD delay , CD response, and D go in “no response” trials. Activity along CD delay during the delay epoch is attenuated in no res
323: J. Quantification of Figures 2G and S2I . CD delay during the delay epoch and the change in activity after the Go cue along each direction (activity after the G
325: Figure S3. Related to Figure 3 . Thalamic and mibrain activity. Latency to Go cue across brain areas ( B-D ) are similar (latency in PPN/MRN < latency in thal A
327: Figure S3. Re
[... 286 more lines not kept]
```

**Agent**

Full text, STAR Methods, and the main and supplementary figure legends are all present. Now reading the full legends for the reported numbers.

**Agent calls Bash**

```bash
cd  sed -n '301,490p' paper/*.txt | awk 'length($0)>0' | grep -v "^Figure S[0-9]\. Related"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '519,636p' paper/*.txt | awk 'length($0)>0' | grep -v "^## "
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,80p tools/claims_check.py; for f in paper/*.pdf; do echo "== $f"; pdftotext -l 1 "$f" - 2>/dev/null | head -8; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftotext pdfinfo; python -c "import fitz" 2>&1; python -c "import pypdf; print('pypdf')" 2>&1; ls -la paper/
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cell.2022.02.006.supp-NIHMS1784450-supplement-11.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the dataset's archive title and description (metadata only).

**Agent calls Bash**

```bash
curl -s https://api.dandiarchive.org/api/dandisets/000221/ | python -c "import json,sys; d=json.load(sys.stdin); print(d.get('most_recent_published_version') or d.get('draft_version'))"; curl -s https://api.dandiarchive.org/api/dandisets/000221/versions/draft/info/ | python -c "import json,sys; d=json.load(sys.stdin)['metadata']; print(d['name']); print(d.get('description')); print(d.get('assetsSummary',{}).get('numberOfSubjects'), d.get('assetsSummary',{}).get('numberOfFiles'), d.get('assetsSummary',{}).get('approach'), d.get('assetsSummary',{}).get('measurementTechnique'))"
```

Result: the fetched text is not kept.

**Agent**

The dataset description links example code (github.com/hidehikoinagaki/InagakiAndChenEtAl2022), which the paper refers to as "Recording data with example codes". Reading it.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/hidehikoinagaki/InagakiAndChenEtAl2022 && cd InagakiAndChenEtAl2022 && git log -1 --format='%H %cd' && find . -type f -not -path './.git/*' | head -50
```

```
52dc9da06651c34402fb75f69eea4891a1245447 Tue Jun 14 09:54:20 2022 -0400
./plotNWBdata_PPNsilencing.m
./Session_spreadsheet.csv
./README.md
./plotNWBdata_PTsilencing.m
./plotNWBdata_PPNstim.m
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/InagakiAndChenEtAl2022 && cat README.md && head -5 Session_spreadsheet.csv && wc -l Session_spreadsheet.csv && cut -d, -f1-20 Session_spreadsheet.csv | awk -F, 'NR==1' && cat plotNWBdata_PPNstim.m
```

```
# InagakiAndChenEtAl2022
Example codes to extarct info and plot PSTH from our nwb data.
NWB files are at https://gui.dandiarchive.org/#/dandiset/000221/
﻿Animal_name,Session_name,Exp_type,Recording_site,Num_of_units,Relavant Fig,Used in session based analysis of Fig6? (see Methods for the criteria)
SC008,SC008_112618,PT silencing,ALM,23,Fig.2,
SC008,SC008_112718,PT silencing,ALM,39,Fig.2,
SC008,SC008_112818,PT silencing,ALM,36,Fig.2,
SC008,SC008_112918,PT silencing,ALM,10,Fig.2,
262 Session_spreadsheet.csv
﻿Animal_name,Session_name,Exp_type,Recording_site,Num_of_units,Relavant Fig,Used in session based analysis of Fig6? (see Methods for the criteria)
function [] = plotNWBdata_PPNstim()
% original code to plot NWB data @ https://neurodatawithoutborders.github.io/matnwb/tutorials/html/basicUsage.html
% modified the original code by Hidehiko to plot PPN stim data 2/23/2022 


% add matnwb to your path 
addpath('matnwb-2.4.0.0');

% example nwb file to read
nwb = nwbRead('out/HI168_111418.nwb');
[... 325 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/InagakiAndChenEtAl2022 && python3 - <<'E'
import csv,collections
r=list(csv.DictReader(open('Session_spreadsheet.csv',encoding='utf-8-sig')))
print(r[0].keys())
c=collections.Counter((x['Exp_type'],x['Recording_site'],x['Relavant Fig']) for x in r)
for k,v in c.items():
    rows=[x for x in r if (x['Exp_type'],x['Recording_site'],x['Relavant Fig'])==k]
    print(k,v,'sessions; animals',len({x['Animal_name'] for x in rows}),'units',sum(int(x['Num_of_units'] or 0) for x in rows))
print(collections.Counter(x[list(x.keys())[-1]] for x in r))
E
diff <(sed -n 1,400p plotNWBdata_PTsilencing.m) <(sed -n 1,400p plotNWBdata_PPNstim.m) | head -80
```

```
dict_keys(['Animal_name', 'Session_name', 'Exp_type', 'Recording_site', 'Num_of_units', 'Relavant Fig', 'Used in session based analysis of Fig6? (see Methods for the criteria)'])
('PT silencing', 'ALM', 'Fig.2') 32 sessions; animals 4 units 1093
('PPN/MRN stim', 'ALM', 'Fig.6') 77 sessions; animals 19 units 2571
('PPN/MRN perturbation (hsyn+)', 'ALM', 'Fig.7') 23 sessions; animals 4 units 846
('PPN/MRN perturbation (CamKII+)', 'ALM', 'Fig.7') 20 sessions; animals 4 units 765
('PPN/MRN perturbation (Chat+)', 'ALM', 'Fig.7') 8 sessions; animals 2 units 251
('PPN/MRN perturbation (hsyn+)', 'Midbrain', 'Fig.7') 11 sessions; animals 3 units 361
('PPN/MRN perturbation (CamKII+)', 'Midbrain', 'Fig.7') 15 sessions; animals 4 units 554
('Recording', 'Midbrain', 'Fig.5') 76 sessions; animals 11 units 1893
Counter({'': 239, 'Y': 23})
1c1
< function [] = plotNWBdata_PTsilencing()
---
> function [] = plotNWBdata_PPNstim()
3c3
< % modified the original code by Hidehiko to plot PT silencing data 2/23/2022 
---
> % modified the original code by Hidehiko to plot PPN stim data 2/23/2022 
10c10
< nwb = nwbRead('out/SC009_112118.nwb');
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json | head -200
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
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "kind: \|inferred:" claims/*.yaml | head; grep -h "^  kind:\|^- kind\|  kind:" claims/*.yaml | sort | uniq -c
```

```
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/aksenov-2026.yaml
claims/alasfour-2024.yaml
claims/allen-2026.yaml
claims/alonso-2020.yaml
claims/alvarez-estevez-2022.yaml
claims/amjad-2025.yaml
claims/andreassen-2022.yaml
claims/andrews-2024.yaml
    343   kind: agent
      1   kind: finding
    103   kind: link
```

**Agent calls Bash**

```bash
sed -n 200,320p schemas/claims.schema.json; ls -t claims/*.yaml | head -3; head -40 $(ls -t claims/*.yaml | head -1)
```

```
"then": {
              "required": [
                "where"
              ]
            }
          }
        ]
      }
    },
    "checks": {
      "description": "Checks of the claims file against the paper by a second reader (docs/protocol.md, Reader, step 5), oldest first. The file is ready for an attempt when the last says so.",
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "date",
          "kind",
          "ready"
        ],
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
grep -h -i "s\.e\.m\|SEM" claims/*.yaml | grep -i toler | head -8; grep -h -B2 -A3 "inferred:" claims/zhuang-2025.yaml | head -20
```

```
criterion: Tolerance is the paper's SEM. For each pair (a V-shaped and a claw-like component of
  criterion: Tolerances are the SEMs of Supplementary Table 5, the uncertainty of each weekly mean.
    shown. The SEM is the regression's standard error. The tolerance is the paper's SEM. The
    the tolerance is the paper's SEM. The ratio uses the first-ramp slope under the same reading.
    the tolerance, and the SD and SEM over mice are both reported. Reproduced when the four means
    Tolerances are the paper's SEM. VBN units come from DANDI:000713 (reference 29).
    plot_phasemod.m) on the 4 s control, with cells per open details 2 and 4. Tolerance is 36
# Tolerances. The paper's SEM where it gives one; otherwise 10% of the reported value.
    (22, 15 against 34, 45).
  source: Figure S8C-F legend
  inferred: Counts from the Figure S8 legend for sessions 1 to 4; the Results state only the
    direction of the change (Figure 6J and K, Figure S8E and F).
  expected:
  - quantity: increase type, session 1
```

**Agent calls Bash**

```bash
cd $TMPDIR/InagakiAndChenEtAl2022 && grep -n '"[0-9]*"--\|stim_type ==\|== unit_stim_type\|GoodTrials' plotNWBdata_PPNsilencing.m plotNWBdata_PTsilencing.m | head -30
```

```
plotNWBdata_PPNsilencing.m:61:        'columns', {'SampleOnset', 'DelayOnset', 'CueTime', 'GoodTrials', 'HitR', 'HitL',...
plotNWBdata_PPNsilencing.m:66:    unit_good_trials = logical(trial.GoodTrials);
plotNWBdata_PPNsilencing.m:82:%         '"0"--non-stimulation trials',...
plotNWBdata_PPNsilencing.m:83:%         '"3"--  PPN silneicng 1.2s 0.25mW; stim start at 600ms after the Go cue ',...
plotNWBdata_PPNsilencing.m:85:    unit_no_stim    = unit_good_trials & 0 == unit_stim_type;
plotNWBdata_PPNsilencing.m:86:    unit_stim   = unit_good_trials & 3 == unit_stim_type; % Perturbation 0.25mW
plotNWBdata_PPNsilencing.m:95:        'columns', {'GoodTrials', 'HitR', 'HitL',...
plotNWBdata_PPNsilencing.m:99:        trial_in_range.GoodTrials & trial_in_range.PhotostimulationType == 0);
plotNWBdata_PPNsilencing.m:101:        trial_in_range.GoodTrials & trial_in_range.PhotostimulationType == 0);
plotNWBdata_PPNsilencing.m:105:        trial_in_range.GoodTrials & trial_in_range.PhotostimulationType == 3);
plotNWBdata_PPNsilencing.m:107:        trial_in_range.GoodTrials & trial_in_range.PhotostimulationType == 3);
plotNWBdata_PTsilencing.m:62:        'columns', {'SampleOnset', 'DelayOnset', 'CueTime', 'GoodTrials', 'HitR', 'HitL',...
plotNWBdata_PTsilencing.m:67:    unit_good_trials = logical(trial.GoodTrials);
plotNWBdata_PTsilencing.m:83:%         '"0"--non-stimulation trials',...
plotNWBdata_PTsilencing.m:84:%         '"7"--  PT silencing 0.5mW start at the Go cue for 1.0s',...
plotNWBdata_PTsilencing.m:86:    unit_no_stim    = unit_good_trials & 0 == unit_stim_type;
plotNWBdata_PTsilencing.m:87:    unit_stim       = unit_good_trials & 7 == unit_stim_type; % Perturbation PT lower 0.5mW
plotNWBdata_PTsilencing.m:96:        'columns', {'GoodTrials', 'HitR', 'HitL',...
plotNWBdata_PTsilencing.m:100:        trial_in_range.GoodTrials & trial_in_range.PhotostimulationType == 0);
plotNWBdata_PTsilencing.m:102:        trial_in_range.GoodTrials & trial_in_range.PhotostimulationType ==
[... 3 more lines not kept]
```

**Agent**

I have what I need: the paper (full text, STAR Methods, all main and supplementary legends, Tables S1 to S4) and the example code. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/inagaki-2022.yaml",
 "content": "# Claims for Inagaki, Chen et al. (2022), Cell 185:1065-1081, \"A midbrain-thalamus-cortex circuit\n# reorganizes cortical dynamics to initiate movement\", on dandiset 000221.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-08,\n# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dandiset's data or\n# files; only its title and description on the archive were read.\n#\n# Text read: the accepted author manuscript (NIHMS1784450) as served by Europe PMC (PMC8990337, open\n# access JATS), flattened to text: main text, STAR Methods, the legends of Figures 1 to 7 and S1 to\n# S8, and the key resources table. Supplementary Table S1 (mice and conditions per experiment) was\n# read from supplement-11.pdf. The other supplement PDFs hold Tables S2 to S4 and the supplementary\n# figures; they were not needed, as every number used here is printed in the text or legends.\n#\n# Code read. The paper says \"Recording data with example codes will be deposited at\n# Dandiarchive.org\" and \"This paper does not report the original code\". The dandiset's description\n# links the example code, github.com/hidehikoinagaki/InagakiAndChenEtAl2022, commit 52dc9da (2022-06-14).\n# It holds three MATLAB scripts (plotNWBdata_PTsilencing.m, plotNWBdata_PPNstim.m,\n# plotNWBdata_PPNsilencing.m) that read one NWB file each and plot rasters and PSTHs, and\n# Session_spreadsheet.csv, which lists each session's animal, experiment, recording site, number of\n# units and figure. No analysis or statistics code is included. What the code fixes:\n# - Trial columns: SampleOnset, DelayOnset, CueTime, GoodTrials, HitR, HitL, ErrR, ErrL, NoLickR,\n#   NoLickL, StimTrials, PhotostimulationType. The scripts keep trials with GoodTrials true; its\n#   meaning is not documented.\n# - PhotostimulationType codes: 0 no stimulation; 1 Go cue omitted (\"Go cue late\", the Go cue given\n#   1.2 s after the normal time); 2 PPN/MRN-Th axon stimulation, 5 ms 20 mW at the time of the\n#   normal Go cue; 3 PPN/MRN-Th perturbation 1.2 s at 0.25 mW (the comment says it starts 600 ms\n#   \"after the Go cue\"; the Methods say it starts at T_delay + 0.6 s, 0.6 s before the Go cue, and\n#   the Methods are followed); 7 PT-lower silencing 0.5 mW from the Go cue for 1.0 s.\n# - The spreadsheet lists 262 sessions: PT silencing, ALM (Fig 2), 32 sessions, 4 mice; PPN/MRN\n#   stimulation, ALM (Fig 6), 77 sessions, 19 mice; PPN/MRN perturbation in ALM (Fig 7; hsyn+ 23,\n#   CamKII+ 20, Chat+ 8 sessions) and in midbrain (hsyn+ 11, CamKII+ 15 sessions); midbrain\n#   recordings (Fig 5), 76 sessions, 11 mice. Its midbrain totals (102 sessions, 2808 units) equal\n#   the Methods' midbrain totals. It marks 23 sessions as used in the session-based analysis of\n#   Figure 6, where the paper reports 21. It lists no thalamus, M1, auditory-task or whole-cell\n#   sessions. Whether the dandiset holds any data is the author's to find.\n#\n# Data the paper used (STAR Methods).\n# - Mice: male and female, older than P60; C57Bl/6J, PV-IRES-Cre x Ai32, ChAT-IRES-Cre,\n#   Vglut2-IRES-Cre and others (Table S1). Head-restrained, water-restricted.\n# - Tactile delayed-response task (all experiments but Figures S3A-D and S7): pole in reach for the\n#   sample epoch (1.4 s from pole movement onset to end of retraction), delay 1.2 s, Go cue a pure\n#   tone (3 or 3.4 kHz, 0.1 s). Licking the correct of two spouts is rewarded; licks before the Go\n#   cue (early lick) are punished with a 1 s timeout; no lick within 1.5 s of the Go cue is a no\n#   response trial. Trials: correct (hit), incorrect (error) and no lick, by instructed direction.\n#   For Figure 5G, mice trained on a 3 (or 12) kHz Go cue and to ignore the other tone, with Go cue\n#   omitted and different-tone trials on 25% of trials.\n# - Auditory delayed-response task (Figures S3A-D, S7): 3 or 12 kHz sample tones, Go cue 6 kHz FM\n#   (360 Hz modulation, 0.1 s); fake-cue variant with the Go cue sound 0.6 s into the delay.\n# - Extracellular recordings: Janelia HH-2 probes or Neuropixels; JRClust with manual curation (all\n#   but Figure S3A-D) or Kilosort2 with quality metrics. Tactile task: 9472 neurons, 300 sessions,\n#   53 mice; ALM 6030 neurons, 173 sessions, 37 mice; thalamus 640 neurons, 23 sessions, 4 mice;\n#   midbrain 2808 neurons, 102 sessions, 18 mice. Also published data: 611 thalamus and 116 SNr\n#   neurons (Guo et al., 2017, Nature 545:181, doi:10.1038/nature22324; the key resources table\n#   names no archive) and 554 DCN neurons (Gao et al., 2018; CRCNS, doi:10.6080/K0NS0S26).\n#   Auditory task: 13139 units, 76 sessions, 15 animals; analysed 5072 ALM, 655 M1, 607 thal-ALM,\n#   1145 SC and 1560 PPN/MRN units. Unit types: ALM putative pyramidal cells have trough-to-peak\n#   spike width > 0.5 ms; thalamus units > 0.35 ms; SNr units < 0.35 ms. ALM recording depth from\n#   manipulator readings; subcortical sites from CM-DiI tracks registered to the Allen CCF.\n# - Optogenetics on about 25% of trials, with a masking flash. PT-lower silencing (Fig 2): bilateral\n#   ALM, 8 spots, 0.5 mW per spot, 1 s from the Go cue with 100 ms ramp down. ALM photoinhibition\n#   during thalamus recording (Fig 3D-F): PV x Ai32, 1.6 s from delay onset. PPN/MRN-Th axon\n#   stimulation (Fig 6): 20 mW, 5 or 10 ms at T_delay + 1.2 s, in Go cue omitted trials' timing, with\n#   a delayed Go cue at T_delay + 2.4 s in omitted and stimulation trials. PPN/MRN-Th perturbation\n#   (Fig 7): stGtACR1, bilateral, from T_delay + 0.6 s for 1.2 s, 40 Hz sinusoid, 0.25 and 1 mW (10\n#   mW excluded). Muscimol in PPN/MRN (Fig S7): first 20 trials after infusion.\n# - Videography at 400 Hz, tongue, jaw and nose tracked with DeepLabCut.\n#\n# Methods used by many criteria (STAR Methods, Quantification and statistical analysis).\n# - Single-neuron latency (Extracellular recording analysis, paragraph 4): neurons with at least 40\n#   correct lick-right and 40 correct lick-left trials; 40 trials of each subsampled. Baseline rate\n#   in the 100 ms before the Go cue (T_go); the first time after T_go at which the rate is above or\n#   below the Poisson level alpha = 0.001 given the baseline (T_p=0.001); the latency is the last\n#   time in (T_go, T_p=0.001] at which the rate crosses alpha = 0.05. Go-up and go-down cells are\n#   those with increases and decreases. Area latency is \"the time when 1% of cells show increase in\n#   spike rate\", mean and S.E.M. by bootstrap.\n# - Selectivity (same section, paragraph 5): ranksum test of spike counts in correct lick-right\n#   against correct lick-left trials in (T_go - 0.6 s, T_go) for delay and (T_go, T_go + 0.6 s) for\n#   response selectivity, 40 trials of each subsampled, p < 0.05.\n# - Modes (Coding direction analysis, paragraph 1): w_t = r_lick-right,t - r_lick-left,t from\n#   correct unperturbed trials. CD_delay is w_t averaged over (T_go - 0.6 s, T_go), CD_response over\n#   (T_go, T_go + 0.4 s), orthogonalized to CD_delay by Gram-Schmidt. D_go is the mean of the two\n#   trial types' rate vectors in (T_go, T_go + 0.1 s) minus that in (T_go - 0.1 s, T_go), normalized.\n#   D_ramp separates mean activity in the 0.6 s before trial onset from that in the 0.1 s before\n#   the Go cue. In Figures 1F and S1I all directions are orthogonalized to each other.\n# - Session-based mode analysis (paragraph 2; Figures 2, 6, 7, S1H, S1J-L, S2, S6, S7, S8): in each\n#   session a random 50% of unperturbed correct trials define the directions; the other trials are\n#   projected. Projections are normalized per session: CD_delay so that the mean over (T_go - 0.1 s,\n#   T_go) is 0 in lick-left and 1 in lick-right trials; CD_response the same over (T_go, T_go +\n#   0.4 s); D_go so that the mean change across the Go cue (100 ms windows) is 1. Plots show grand\n#   medians; S.E.M. by hierarchical bootstrap. Neurons below 2 spikes per s are excluded. Sessions\n#   with fewer than five cells or without significant selectivity before the Go cue (100 ms window,\n#   ranksum p > 0.05) are excluded (34/129 sessions).\n# - Cell-pooled mode analysis (paragraph 3; Figures 1, S1I, 5): for each cell 20 correct trials of\n#   each direction define the directions and the other 20 are projected; cells with fewer than 40\n#   correct trials per direction excluded; projections causal-boxcar filtered (10 ms); 1000 cells\n#   subsampled with replacement (Figure 1, S1I), 226 per area in Figure 5 (116 for SNr, 23 for NLL);\n#   1000 iterations. Mode latency: the first time after T_go at which the projection passes 5 SD,\n#   then the last time in (T_go, T_std=5] at which it passes 2 SD. D_go is shown as the mean of\n#   lick-right and lick-left trials, CD_delay and CD_response as their difference.\n# - Hierarchical bootstrap (Behavioral analysis, paragraph 2): resample animals, then sessions of\n#   each animal, then trials of each session, with replacement; 1000 iterations (Statistics).\n#   Ranksum and signed rank tests are two-sided (Statistics).\n#\n# Details these sources leave open that several criteria share, with the readings allowed:\n# - Time resolution of spike-rate traces for latencies and projections: not stated. Readings, 1 ms\n#   bins (the reported latency bounds are whole milliseconds) and 2 ms bins.\n# - The Poisson test's counting window for single-neuron latency: not stated. Readings, (a) the\n#   count in a 5 ms causal boxcar (the filter of zoomed PSTHs, Extracellular recording analysis,\n#   paragraph 6) at each 1 ms step, over the 80 subsampled trials; (b) the count in each 1 ms bin.\n# - The SD for mode latency: the paper standardizes Figure 5E-F projections by (T_go - 0.1 s, T_go);\n#   the same baseline is the reading for Figure 1G.\n# - The 2 spikes per s exclusion: over what period is not stated. Readings, the mean rate over the\n#   whole trial, and over the session.\n# - Session inclusion (\"significant selectivity before the Go cue\"): readings, (a) a ranksum test of\n#   the held-out CD_delay projection, lick-right against lick-left, over (T_go - 0.1 s, T_go); (b) at\n#   least one neuron selective in that window by ranksum.\n# - Significance level for bootstrap tests reported only in figures: the paper uses p < 0.05\n#   throughout the Results; 0.05 is the reading.\n# Inconsistencies in the paper, each handled in its claim: 248 altered cells against 150 + 129 in\n# Figure 2E; Figure S2D's \"n = 3 mice\" against n = 4 in Figure 2C; M1 latency 20.6 +/- 5.1 ms, p =\n# 0.41 (Results) against 20.3 +/- 4.9 ms, P = 0.402 (Figure S3C), and 655 (Methods) against 674 M1\n# units (S3C); 3 (Results) against 4 (Figure S6G) mice with unilateral injection; 21 Figure 6E\n# sessions against 23 marked in the code's spreadsheet; session-based panels show n = 129 sessions\n# while 34/129 are said to be excluded.\nschema_version: 2\npaper: doi:10.1016/j.cell.2022.02.006\nclaims:\n- id: fig1-selective-neurons\n  statement: Of 5136 putative pyramidal ALM neurons, 1926 are selective for lick direction during\n    the delay epoch and 2641 during the response epoch.\n  source: Results, A mode switch before movement initiation, paragraph 2\n  quote: ALM neurons showed spike rates selective for lick direction (selectivity; p < 0.05, ranksum\n    test) during the delay (1926/5136 neurons) and the response epochs (2641/5136 neurons)\n  expected:\n  - quantity: putative pyramidal ALM neurons analysed\n    value: 5136\n    tolerance: 514\n  - quantity: delay-selective neurons\n    value: 1926\n    tolerance: 193\n  - quantity: response-selective neurons\n    value: 2641\n    tolerance: 264\n  criterion: Neurons are ALM putative pyramidal cells (spike width > 0.5 ms) from tactile-task\n    sessions with at least 40 correct trials of each direction (Methods, Extracellular recording\n    analysis, paragraphs 3 and 4). Selectivity is the ranksum test of the Methods (paragraph 5),\n    with 40 trials of each direction subsampled. Open, with readings run each way, (1) whether\n    neurons below 2 spikes per s are excluded (that rule is stated for the session-based analysis\n    only); (2) the random subsample, a standard seed. Reproduced when the two counts are within\n    tolerance; when the pool differs from 5136, the fractions 0.375 and 0.514 within 10% are used.\n- id: fig1-selectivity-switch\n  statement: A subset of ALM neurons (177 of 5136) switch the sign of their selectivity between the\n    delay and the response epoch.\n  source: Results, A mode switch before movement initiation, paragraph 2; Figure S1D\n  quote: In addition, a subset of cells (177/5136 cells) switched selectivity\n  expected:\n    quantity: neurons switching selectivity\n    value: 177\n    tolerance: 18\n  depends_on:\n  - fig1-selective-neurons\n  criterion: The paper does not define a switch. Readings, (a) neurons significantly selective in\n    both the delay and the response window of fig1-selective-neurons with opposite signs of the\n    mean lick-right minus lick-left rate; (b) the same with signs taken from Figure S1D's windows,\n    the last 600 ms of the delay and the first 400 ms of the response epoch. Reproduced when the\n    count is within tolerance under one reading.\n- id: fig1d-population-selectivity-correlation\n  statement: The ALM population selectivity vector is highly correlated across time within the\n    delay epoch but weakly correlated between time points before and after the Go cue; the\n    population activity vector within each trial type behaves the same way.\n  source: Results, A mode switch before movement initiation, paragraph 3; Figure 1D; Figure S1B\n  quote: Pearson’s correlation of this population selectivity vector is high across time within the\n    delay epoch ... In contrast, population selectivity has a low correlation between time points\n    before and after the Go cue ... Similarly, the population activity of ALM neurons within each\n    trial type ( r lick-right, t, or r lick-left, t ) shows low correlation before versus after the\n    Go cue\n  depends_on:\n  - fig1-selective-neurons\n  criterion: w_t from the trial-averaged rates of the fig1-selective-neurons pool in correct trials,\n    10 ms bins (Figure 1D legend); Pearson's r between every pair of time bins. The extents of the\n    figure's boxes are not given. Readings, (a) within-delay pairs in (T_go - 0.6 s, T_go) against\n    cross pairs between (T_go - 0.6 s, T_go) and (T_go, T_go + 0.4 s), the mode windows; (b)\n    within-delay pairs over the whole 1.2 s delay against cross pairs between the whole delay and\n    (T_go, T_go + 0.4 s). No threshold for high or low is given. Reproduced when, under each\n    reading, the mean within-delay r exceeds the mean cross r, for w_t and for each trial type's\n    rate vector; all values are reported.\n- id: fig1f-selectivity-explained\n  statement: CD_delay and CD_response together explain 71.2% (95% interval 65.3 to 76.0%) of ALM\n    selectivity within 200 ms of the Go cue.\n  source: Results, A mode switch before movement initiation, paragraph 4; Figure 1F\n  quote: These two modes together explain 71.2 (65.3–76.0) % (mean, 2.5 – 97.5 % confidence\n    interval) of selectivity in ALM around the movement initiation (±200 ms from the Go cue\n  statistics:\n  - test: subsampling of cells with replacement, 1000 iterations\n    ci: [65.3, 76.0]\n  expected:\n    quantity: selectivity explained by CD_delay and CD_response, +/-200 ms from the Go cue\n    value: 71.2\n    tolerance: 5.9\n    unit: percent\n  depends_on:\n  - fig1-selective-neurons\n  criterion: The cell-pooled mode analysis of the opening comment (Methods, Coding direction\n    analysis, paragraph 3), 1000 cells with replacement, 1000 iterations; directions orthogonalized\n    to each other by Gram-Schmidt in the order CD_delay, CD_response, D_go, D_ramp (the Methods'\n    order of definition; the order is not stated). Selectivity explained is the squared sum of the\n    projected selectivity over the modes divided by the squared sum of selectivity across neurons.\n    Open, (1) whether the ratio is averaged over time points in +/-200 ms or taken from squares\n    summed over that window; (2) whether selectivity is from the 20 held-out trials or all 40.\n    Each reading is run. Reproduced when the mean lies in 65.3 to 76.0% (tolerance set to the wider\n    side of the paper's interval) under one reading.\n- id: figs1i-activity-explained\n  statement: CD_delay, CD_response, D_go and a ramping direction together account for 87.4% (95%\n    interval 84.8 to 89.6%) of ALM population activity within 200 ms of the Go cue.\n  source: Results, A mode switch before movement initiation, paragraph 5; Figure S1I\n  quote: account for nearly all (87.4, 84.8–89.6 %; mean, 2.5–97.5% confidence interval) of\n    population activity around the Go cue\n  statistics:\n  - test: subsampling of cells with replacement, 1000 iterations\n    ci: [84.8, 89.6]\n  expected:\n    quantity: activity explained by four modes, +/-200 ms from the Go cue\n    value: 87.4\n    tolerance: 2.6\n    unit: percent\n  depends_on:\n  - fig1f-selectivity-explained\n  criterion: As fig1f-selectivity-explained, with activity explained defined in the Methods\n    (Coding direction analysis, paragraph 3) as the squared sum of baseline-subtracted rates\n    (baseline, mean rate in the 0.6 s before sample onset) and its projection on the four modes.\n    Open, whether the two trial types are summed or averaged; both readings run, with the two\n    readings of fig1f for the window. Reproduced when the mean lies in 84.8 to 89.6% under one\n    reading.\n- id: fig1g-mode-latencies\n  statement: After the Go cue, activity along D_go changes at 20.0 ms (95% interval 16 to 24) and\n    activity along CD_response at 30.4 ms (18 to 44).\n  source: Results, A mode switch before movement initiation, paragraph 6; Figure 1G\n  quote: activity along D go and CD response changed rapidly after the Go cue (latencies, 20.0\n    (16–24) ms, 30.4 (18–44) ms, respectively; mean (2.5–97.5% confidence interval)\n  statistics:\n  - about: D_go latency\n    test: subsampling of cells with replacement, 1000 iterations\n    ci: [16, 24]\n  - about: CD_response latency\n    test: subsampling of cells with replacement, 1000 iterations\n    ci: [18, 44]\n  expected:\n  - quantity: D_go latency after the Go cue\n    value: 20.0\n    tolerance: 4\n    unit: ms\n  - quantity: CD_response latency after the Go cue\n    value: 30.4\n    tolerance: 13.6\n    unit: ms\n  depends_on:\n  - fig1f-selectivity-explained\n  criterion: Cell-pooled projections (opening comment), causal 10 ms boxcar; D_go as the mean of\n    lick-right and lick-left held-out trials, CD_response as their difference; latency by the\n    5 SD then 2 SD rule of the Methods (Coding direction analysis, paragraph 3) with the SD of\n    (T_go - 0.1 s, T_go); 1000 cells, 1000 iterations. Open, the time resolution (1 ms and 2 ms\n    readings). Reproduced when each mean latency lies in the paper's interval (tolerance set to\n    the wider side) under one reading.\n- id: fig1g-precede-tongue\n  statement: The changes along D_go and CD_response precede movement onset, the first tongue\n    detection at 64.3 ms (95% interval 56 to 75) after the Go cue.\n  source: Results, A mode switch before movement initiation, paragraph 6; Figure 1G; STAR Methods,\n    Videography analysis, paragraph 4\n  quote: These changes precede movement onset (64.3 (56–75) ms; mean (2.5–97.5% confidence\n    interval); blue dashed line in Figure 1G )\n  statistics:\n  - test: hierarchical bootstrap, 1000 iterations\n    ci: [56, 75]\n  expected:\n    quantity: tongue movement onset after the Go cue\n    value: 64.3\n    tolerance: 10.7\n    unit: ms\n  depends_on:\n  - fig1g-mode-latencies\n  criterion: Tongue onset as in the Methods (Videography analysis, paragraph 3) from DeepLabCut\n    tongue detection in 400 Hz video; the c.d.f. of the first tongue detection after the Go cue\n    minus the c.d.f. of Go cue omitted trials; onset where the difference passes 0.05;\n    hierarchical bootstrap, 1000 iterations. Open, which sessions form Figure 1G's estimate; the\n    Methods give the same value for Figure 6D Go cue trials, so the reading is the Figure 6\n    stimulation sessions, which hold Go cue omitted trials. Reproduced when the onset is within\n    tolerance and exceeds both latencies of fig1g-mode-latencies.\n- id: figs1h-mode-angles\n  statement: Without explicit orthogonalization, CD_delay and CD_response are far from parallel and\n    closer to orthogonal, and D_go is near orthogonal to both.\n  source: Figure S1H\n  quote: angles between C D delay = w t ¯ (−0.6 s < t < 0 s; time from Go cue) and C D response = w\n    t ¯ (0 s < t < 0.4 s; time from Go cue) are significantly larger than 0 and closer to π/2\n    without explicit orthogonalization ... Middle and right, D go is near orthogonal to CD delay\n    and CD response\n  criterion: Per session (n = 129 in the legend), directions from the session-based analysis\n    without Gram-Schmidt; the angle between unit vectors. No test or threshold is given. Reading,\n    closer to pi/2 means the median angle over sessions exceeds pi/4; near orthogonal is read the\n    same way for D_go. Reproduced when all three median angles exceed pi/4; the distributions are\n    reported.\n- id: figs1j-mode-decoding\n  statement: Activity along CD_delay and CD_response decodes lick direction, whereas activity along\n    D_go is non-selective and cannot decode it.\n  source: Results, A mode switch before movement initiation, paragraphs 4 and 5; Figures 1E, S1J\n  quote: Activity along D go is non-selective ( Figure 1E ) and cannot decode lick direction (\n    Figure S1J )\n  criterion: Per session, ROC analysis of held-out correct lick-right against lick-left trials on\n    the projection along each mode in 50 ms bins (Figure S1J legend), AUC per bin. No test is given.\n    Readings (written here, not the paper's), CD_delay AUC over (T_go - 0.6 s, T_go) and\n    CD_response AUC over (T_go, T_go + 0.4 s) exceed 0.5 across sessions (two-sided signed rank,\n    p < 0.05), and the D_go AUC over (T_go, T_go + 0.4 s) does not differ from 0.5 by the same\n    test. Reproduced when all three hold; mean AUCs are reported.\n- id: figs1l-trial-correlation\n  statement: On single trials, activity along CD_delay before the Go cue is correlated with\n    activity along CD_response after it, unlike trial-shuffled controls and unlike activity along\n    D_go.\n  source: Results, A mode switch before movement initiation, paragraph 5; Figure S1L\n  quote: Activity projected onto CD delay and CD response is correlated at the level of single\n    trials ( Figure S1L )\n  criterion: Per session, held-out correct lick-right trials; Pearson's r across trials between the\n    CD_delay projection at times before the Go cue and the CD_response projection after it;\n    mean over sessions (Figure S1L legend). Window and test not given. Readings, (a) mean\n    projections over (T_go - 0.6 s, T_go) and (T_go, T_go + 0.4 s); (b) (T_go - 0.1 s, T_go) and\n    (T_go, T_go + 0.1 s). Reproduced when, under one reading, the mean r exceeds the 97.5th\n    percentile of trial-shuffled means and the mean r between CD_delay and D_go is lower; lick-left\n    trials are reported.\n- id: figs1ef-conductance-increase\n  statement: Whole-cell recordings in ALM show rapid increases in excitatory and inhibitory\n    conductance after the Go cue.\n  source: Results, A mode switch before movement initiation, paragraph 3; Figure S1E-F\n  quote: intracellular recordings of ALM neurons show that membrane conductances increase rapidly\n    after the Go cue\n  criterion: The recordings are those published with Guo et al. (2017) (Methods, In vivo whole-cell\n    recording); the paper names no archive for them. Membrane potential change from the 100 ms\n    before the Go cue, under negative current (depolarization after the Go cue) and positive\n    current (hyperpolarization). No test is given. Reproduced when the mean change in the 100 ms\n    after the Go cue has the stated sign under each current.\n- id: fig2c-ptlower-silencing-licks\n  statement: Bilateral silencing of PT-lower cells in ALM from the Go cue reduces the proportion of\n    trials with licks within 600 ms in both lick-right and lick-left trials.\n  source: Results, Mode switches without licking, paragraph 2; Figure 2C\n  quote: Bilateral optogenetic silencing of PT lower cells in ALM ... resulted in a loss of\n    cue-triggered licking\n  statistics:\n  - test: hierarchical bootstrap, null that the lick proportion in silencing trials is the same or\n      higher than in control\n    p: 0.001\n    p_relation: \"<\"\n    n: 4 mice, lick-right and lick-left trials each\n  criterion: Proportion of trials with a lick within 0.6 s of the Go cue, early-lick trials\n    excluded (Methods, Behavioral analysis, paragraph 1), control against 0.5 mW silencing trials\n    (code PhotostimulationType 7); hierarchical bootstrap of the opening comment. Reproduced when\n    p < 0.001 in both trial types.\n- id: figs2d-ptlower-lick-recovery\n  statement: After the end of PT-lower silencing mice lick, in the correct direction; licking\n    within 1.5 s of the Go cue is less affected than licking within 0.6 s.\n  source: Results, Mode switches without licking, paragraph 2; Figure S2D\n  quote: Following the end of the photostimulus, mice licked in the correct direction\n  statistics:\n  - test: bootstrap\n    p: 0.003\n    n: 3 mice (legend), 4 in Figure 2C\n  depends_on:\n  - fig2c-ptlower-silencing-licks\n  criterion: The comparison behind p = 0.003 is not stated. Reading, the control minus silencing\n    difference in lick proportion within 1.5 s is smaller than within 0.6 s, by hierarchical\n    bootstrap (one-sided). Run on all 4 mice and, as a variant, on each 3-mouse subset. Correct\n    rate excludes early-lick and no-response trials. Reproduced when the bootstrap p < 0.05 and\n    the correct rate in silencing trials exceeds 0.5.\n- id: fig2e-ptlower-modulated-cells\n  statement: During PT-lower silencing, 248 of 899 ALM cells change spike rate; 150 are silenced\n    (putative PT-lower cells) and 129 excited (PT-lower-inhibited cells).\n  source: Results, Mode switches without licking, paragraph 3; Figure 2E\n  quote: Spike rates were altered in 248/899 cells ( p < 0.05, ranksum test; Figures 2D – 2F , S2E\n    and S2F ). Cells silenced by the photostimulus (150/899) ... whereas excited cells (129/899)\n  expected:\n  - quantity: cells analysed\n    value: 899\n    tolerance: 90\n  - quantity: cells with altered rate\n    value: 248\n    tolerance: 25\n  - quantity: silenced cells\n    value: 150\n    tolerance: 15\n  - quantity: excited cells\n    value: 129\n    tolerance: 13\n  criterion: Ranksum test (p < 0.05) of spike rate, control against silencing trials, with correct,\n    incorrect and no-lick trials pooled (Methods, Extracellular recording analysis, paragraph 6).\n    Cells are putative pyramidal cells of the PT-silencing sessions (a reading; 899 is not\n    defined). Open, (1) the window, readings (a) the laser period (T_go, T_go + 1.0 s) and (b)\n    (T_go, T_go + 0.6 s); (2) the counts, as 150 + 129 = 279 exceeds 248, readings (i) 248 from\n    one test over all trials and 150 and 129 from tests in each trial type separately, a cell\n    counted if significant in either; (ii) all counts from one test. Reproduced when all counts\n    are within tolerance under one combination of readings.\n- id: fig2-silenced-cell-depth\n  statement: Strongly silenced cells (p < 0.001) lie in deep cortical layers, at 821 +/- 185 um\n    (56 cells), consistent with PT-lower cells.\n  source: Results, Mode switches without licking, paragraph 3\n  quote: Strongly silenced cells ( p < 0.001, ranksum test) were in deep cortical layers (821 ±\n    185μm; mean ± std.; 56 cells)\n  expected:\n  - quantity: mean depth of strongly silenced cells\n    value: 821\n    tolerance: 185\n    unit: um\n  - quantity: strongly silenced cells\n    value: 56\n    tolerance: 6\n  depends_on:\n  - fig2e-ptlower-modulated-cells\n  criterion: Cells with a decrease at ranksum p < 0.001 under the readings of\n    fig2e-ptlower-modulated-cells; depth from the recording site (manipulator reading, Methods,\n    Extracellular electrophysiology). The tolerance on depth is the paper's stated spread.\n    Reproduced when both values are within tolerance under one reading.\n- id: fig2g-ptlower-cdresponse-not-dgo\n  statement: PT-lower silencing attenuates activity along CD_response in lick-right trials without\n    affecting activity along D_go.\n  source: Results, Mode switches without licking, paragraph 4; Figures 2G and S2J\n  quote: The PT lower silencing attenuated activity along CD response in lick-right trials (when\n    recording in the left hemisphere), without affecting activity along D go\n  criterion: Session-based mode analysis (opening comment) on the PT-silencing sessions (24\n    sessions, 4 mice after exclusions). Quantified as in Figure S2J, the change after the Go cue\n    (mean over (T_go, T_go + 0.2 s) minus (T_go - 0.2 s, T_go)) along each direction; hierarchical\n    bootstrap, 1000 iterations, null that the change in control trials is smaller than or equal\n    to that in silencing trials. Open, which silencing trials are projected, readings (a) all\n    outcomes pooled, as in Figure 2F, (b) correct trials only. The attenuation holds at p < 0.05\n    for CD_response in lick-right trials; the absence for D_go is judged on the same test, not\n    reproduced if p < 0.05. Reproduced when both hold under one reading; effect sizes reported.\n- id: figs2g-network-effect\n  statement: CD_response defined from putative PT-lower cells collapses in both trial types during\n    silencing, whereas CD_response defined from the other pyramidal cells drops only in lick-right\n    trials, so the contralateral reduction is a network effect.\n  source: Results, Mode switches without licking, paragraph 4; Figure S2F-G\n  quote: CD response based on non-PT lower cells alone shows a contralateral reduction in CD\n    response activity during PT lower silencing\n  depends_on:\n  - fig2e-ptlower-modulated-cells\n  criterion: Cells pooled across sessions (150 putative PT-lower and 749 other cells, Figure S2G\n    legend) from fig2e-ptlower-modulated-cells. Directions from unperturbed correct trials,\n    projections of held-out control and silencing trials, by the cell-pooled method (the reading;\n    the legend gives no split). No test is given. Reproduced when the mean CD_response projection\n    over (T_go, T_go + 0.4 s) falls in both trial types for PT-lower cells, and for the other cells\n    falls in lick-right trials by more than in lick-left trials.\n- id: figs2ij-no-response-trials\n  statement: In no-response trials, activity along CD_delay is attenuated during the delay and\n    activity along D_go still increases after the Go cue, but activity along CD_response does not\n    develop.\n  source: Results, Mode switches without licking, paragraph 5; Figures S2I-J\n  quote: Although activity along D go increases, activity along CD response does not develop after\n    the Go cue ( Figures S2I and S2J )\n  criterion: As fig2g-ptlower-cdresponse-not-dgo (24 sessions), control correct trials against\n    no-response unperturbed trials; CD_delay as the mean during the delay, D_go and CD_response as\n    the change across the Go cue (200 ms windows); hierarchical bootstrap. Reproduced when CD_delay\n    and the lick-right CD_response change are lower in no-response trials (p < 0.05) and the D_go\n    change in no-response trials is above zero (bootstrap interval excludes 0).\n- id: fig3b-thalamus-earlier-than-alm\n  statement: Go cue responses arrive earlier in ALM-projecting thalamus (16.5 +/- 1.5 ms) than in\n    ALM (25.0 +/- 0.8 ms).\n  source: Results, Thalamus conveys the Go cue signal to ALM, paragraph 2; Figure 3B\n  quote: The latency was shorter in thalamus (16.5 ± 1.5 ms; mean ± S.E.M.; time when 1% of cells\n    show increase in spike rate) compared to ALM (25.0 ± 0.8 ms; mean ± S.E.M.) ( p < 0.001;\n    bootstrap; Figures 3A and 3B )\n  statistics:\n  - test: bootstrap\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: thal-ALM latency (1% of cells)\n    value: 16.5\n    tolerance: 1.5\n    unit: ms\n  - quantity: ALM latency (1% of cells)\n    value: 25.0\n    tolerance: 0.8\n    unit: ms\n  criterion: Single-neuron latency of the opening comment, go-up cells; the area latency is the time\n    at which the cumulative fraction of cells with an increase reaches 1%; mean and S.E.M. over\n    bootstrap resamples of cells (the reading; the unit of resampling is not stated). Thal-ALM is\n    the thalamus within the ALM-projecting region defined by retrograde labeling (Methods,\n    Histology analysis). Open, which thalamic neurons, readings (a) this paper's 640; (b) these with\n    the 611 of Guo et al. (2017). Tolerances are the paper's S.E.M. Reproduced when both values are\n    within tolerance and thal-ALM is earlier at bootstrap p < 0.001.\n- id: fig3c-short-latency-segregated\n  statement: Short-latency (< 20 ms) thalamic neurons are widespread in thal-ALM and partly separate\n    from delay-selective neurons; 5.4% of delay-selective thal-ALM cells have short latency.\n  source: Results, Thalamus conveys the Go cue signal to ALM, paragraph 2; Figure 3C\n  quote: Neurons with short latencies (< 20 ms) were widespread in thal ALM , and appeared to be\n    partially spatially segregated from delay-selective neurons ( Figure 3C ; 5.4% of thal ALM\n    cells with delay selectivity had short latency)\n  expected:\n    quantity: delay-selective thal-ALM cells with latency < 20 ms\n    value: 5.4\n    tolerance: 0.54\n    unit: percent\n  depends_on:\n  - fig3b-thalamus-earlier-than-alm\n  criterion: Delay selectivity and latency as in the opening comment, on the thal-ALM cells of\n    fig3b under its readings. Reproduced when the percentage is within tolerance under one reading.\n- id: fig3e-alm-silencing-thalamus-delay\n  statement: Photoinhibition of ALM reduces delay-epoch activity in ALM-projecting thalamus.\n  source: Results, Thalamus conveys the Go cue signal to ALM, paragraph 3; Figure 3E\n  quote: Photoinhibition of ALM reduced the activity of thal ALM during the delay epoch\n  statistics:\n  - test: signed rank test across neurons, with against without silencing\n    n: 58 cells\n  criterion: Thal-ALM cells recorded with ALM photoinhibition (PV x Ai32, 2 mice, 1.6 s from delay\n    onset). The p-value is in the figure only. Delay window not stated; reading, the delay epoch\n    (T_go - 1.2 s, T_go). Reproduced when the two-sided signed rank test gives p < 0.05 with lower\n    rates during silencing.\n- id: fig3f-thalamus-go-response-unchanged\n  statement: ALM photoinhibition does not change the amplitude of the Go cue response in\n    ALM-projecting thalamus.\n  source: Results, Thalamus conveys the Go cue signal to ALM, paragraph 3; Figure 3F\n  quote: but did not change the amplitude of the Go cue response in thal ALM , although the\n    photoinhibition lasts until the response epoch\n  statistics:\n  - test: signed rank test across neurons, with against without silencing\n    n: 58 cells\n  depends_on:\n  - fig3e-alm-silencing-thalamus-delay\n  criterion: A claim of absence, judged on the paper's test. Go cue activity is the change in\n    spike rate in the 100 ms after the Go cue from the 100 ms before (Figure 3F legend); two-sided\n    signed rank test across the 58 cells. Reproduced when p >= 0.05; the median change is reported.\n- id: fig3-m1-latency-similar\n  statement: M1 Go cue latency is similar to ALM's (20.6 +/- 5.1 ms, p = 0.41).\n  source: Results, Thalamus conveys the Go cue signal to ALM, paragraph 4; Figure S3C\n  quote: M1 showed latencies similar to ALM ( Figure S3 ; 20.6± 5.1 ms; mean ± S.E.M.; p = 0.41,\n    Bootstrap)\n  statistics:\n  - test: bootstrap, null that the M1 latency is equal to or shorter than ALM's\n    p: 0.41\n  expected:\n    quantity: M1 latency (1% of cells)\n    value: 20.6\n    tolerance: 5.1\n    unit: ms\n  criterion: Auditory-task recordings (Figure S3). Latency as in fig3b-thalamus-earlier-than-alm.\n    The Figure S3C legend gives 20.3 +/- 4.9 ms and P = 0.402 with ALM 21.1 +/- 0.5 ms; both\n    values fall within the tolerance. A claim of absence judged on the paper's one-sided bootstrap;\n    reproduced when M1 is within tolerance and p >= 0.05.\n- id: figs3d-auditory-task-latency-order\n  statement: In the auditory delayed-response task, Go cue latency is shortest in PPN/MRN, then SC,\n    thal-ALM and ALM (7.2, 10.1, 16.0 and 21.1 ms).\n  source: Figure S3D\n  quote: 'Latency (mean ± S.E.M.; time point in which 1% of recorded cells increase activity): 21.1\n    ± 0.5 ms (ALM; n = 5072 units); 16.0 ± 1.5 ms (thal ALM ; n = 607 units); 10.1 ± 0.8 ms (SC; n\n    = 1145 units); and 7.2 ± 0.5 ms (PPN/MRN; n = 1560 units)'\n  expected:\n  - quantity: ALM latency\n    value: 21.1\n    tolerance: 0.5\n    unit: ms\n  - quantity: thal-ALM latency\n    value: 16.0\n    tolerance: 1.5\n    unit: ms\n  - quantity: SC latency\n    value: 10.1\n    tolerance: 0.8\n    unit: ms\n  - quantity: PPN/MRN latency\n    value: 7.2\n    tolerance: 0.5\n    unit: ms\n  criterion: Auditory-task units (Methods, Extracellular recording analysis, paragraph 2), latency\n    as in fig3b-thalamus-earlier-than-alm. Tolerances are the paper's S.E.M. Reproduced when all\n    four are within tolerance; partially when the order holds but a value is outside.\n- id: fig4b-ppn-widespread-projection\n  statement: PPN/MRN neurons project widely across ALM-projecting thalamus, whereas SNr, SC and DCN\n    projections are localized, and PPN/MRN output overlaps the short-latency Go cue region.\n  source: Results, Inputs to ALM-projecting thalamus, paragraph 2; Figures 4A-B, S4D, S4F\n  quote: PPN/MRN neurons have widespread projections to thal ALM , whereas other structures have\n    relatively localized projections ( Figure 4B )\n  criterion: Anatomy (anterograde AAV labeling registered to the Allen CCF, normalized pixel\n    intensity averaged per thal-ALM nucleus; Methods, Histology analysis). No test is given.\n    Reproduced when PPN/MRN has labeling above baseline in more thal-ALM nuclei than any other\n    source.\n- id: fig4d-ppnth-no-medulla\n  statement: Thalamus-projecting PPN/MRN neurons lack a projection to the medulla and form a\n    population distinct from medulla-projecting PPN/MRN neurons.\n  source: Results, Inputs to ALM-projecting thalamus, paragraph 3; Figure 4C-D\n  quote: These experiments revealed that PPN/MRN Th neurons lack a projection to the medulla\n  criterion: Anatomy (AAV-retro-Cre in thal-ALM with AAV-FLEX-YFP in PPN/MRN). Reproduced when the\n    medulla shows no labeled axons above background in the intersectional labeling.\n- id: figs4h-ppnth-glutamatergic\n  statement: Most (75%) thalamus-projecting PPN/MRN neurons are glutamatergic (vglut2+), not\n    cholinergic or GABAergic.\n  source: Results, Inputs to ALM-projecting thalamus, paragraph 3; Figure S4G-J\n  quote: However, the majority (75%) of PPN/MRN Th neurons are glutamatergic ( vglut2 +), not\n    cholinergic or GABAergic ( gad1 +)\n  expected:\n    quantity: vglut2+ fraction of labeled PPN/MRN-Th cells\n    value: 75\n    tolerance: 7.5\n    unit: percent\n  criterion: FISH (HCR) of cells labeled by AAV-retro-CamKII-GFP (n = 880) or AAV-retro-CAG-GFP\n    (n = 404) from thal-ALM; cells with no transmitter probe excluded. Which population the 75% is\n    from is not stated; readings, the CAG-labeled cells, and both pooled.\n- id: figs4l-ppn-to-vm-synapses\n  statement: PPN/MRN glutamatergic axons make direct glutamatergic synapses on VM neurons; 48 of 74\n    VM neurons received input, at 2.8 +/- 0.7 ms latency, resistant to TTX and 4-AP and blocked by\n    CNQX, with paired-pulse depression.\n  source: Results, Inputs to ALM-projecting thalamus, paragraph 3; Figure S4K-Q\n  quote: Whole-cell patch-clamp recordings in acute brain slices confirmed direct glutamatergic\n    input from PPN/MRN to thal ALM neurons\n  statistics:\n  - about: EPSC before against after CNQX\n    test: two-tailed paired t-test\n    p: 0.05\n    p_relation: \"<\"\n    n: 11 neurons\n  expected:\n  - quantity: VM neurons receiving PPN input\n    value: 48\n    tolerance: 5\n  - quantity: VM neurons tested\n    value: 74\n    tolerance: 7\n  - quantity: EPSC latency\n    value: 2.8\n    tolerance: 0.7\n    unit: ms\n  criterion: Slice recordings (Methods, Acute slice recording). The latency tolerance is the\n    stated spread (SD, n = 37). Reproduced when the counts and latency are within tolerance and the\n    CNQX test gives p < 0.05.\n- id: fig5a-fast-go-responses\n  statement: Neurons with fast Go cue responses (< 15 ms) are found in NLL, PRN, MGB and PPN/MRN.\n  source: Results, Latency after the Go cue in thalamus-projecting brain areas, paragraph 1; Figure\n    5A-C\n  quote: We found neurons with fast Go cue responses (<15 ms) in multiple areas\n  criterion: Midbrain and hindbrain units of the tactile task assigned to areas in the Allen CCF;\n    single-neuron latency of the opening comment, go-up cells. Reproduced when each of NLL, PRN,\n    MGB and PPN/MRN has at least one cell with latency < 15 ms; counts per area reported.\n- id: figs5d-ppn-fast-fraction\n  statement: In PPN/MRN, 4.5% of neurons are go-up cells with latency under 15 ms and 0.15% are\n    go-down cells.\n  source: Figure S5D\n  quote: Fraction of Go-up cells (<15 ms latency) is 4.5 % and Go-down cells is 0.15 % in PPN/MRN\n  expected:\n  - quantity: PPN/MRN go-up cells with latency < 15 ms\n    value: 4.5\n    tolerance: 0.45\n    unit: percent\n  - quantity: PPN/MRN go-down cells with latency < 15 ms\n    value: 0.15\n    tolerance: 0.015\n    unit: percent\n  depends_on:\n  - fig5a-fast-go-responses\n  criterion: As fig5a, over PPN/MRN cells with at least 40 correct trials of each direction.\n    Reproduced when both are within tolerance.\n- id: fig5d-subcortical-earlier-than-thalamus\n  statement: Every subcortical area projecting to ALM-projecting thalamus (DCN, SNr, SC, PPN/MRN)\n    contains cells with Go cue latencies shorter than thal-ALM.\n  source: Results, Latency after the Go cue in thalamus-projecting brain areas, paragraph 2; Figure\n    5D\n  quote: All thal ALM -projecting subcortical areas contain cells with Go cue latencies shorter than\n    thal ALM\n  data: with_inputs\n  depends_on:\n  - fig3b-thalamus-earlier-than-alm\n  criterion: DCN units from Gao et al. (2018), CRCNS doi:10.6080/K0NS0S26; SNr units from Guo et\n    al. (2017), for which no archive is named; SC and PPN/MRN from this paper's midbrain recordings.\n    Latency as in the opening comment. The comparison is not defined. Readings, (a) each area's\n    shortest single-cell latency is below thal-ALM's shortest; (b) each area's 1%-of-cells latency\n    is below thal-ALM's. Reproduced when every area satisfies one reading; areas lacking data are\n    reported as such.\n- id: fig5e-dgo-ppn-first\n  statement: Among thal-ALM-projecting areas, D_go activity emerges first, or among the first, in\n    PPN/MRN after the Go cue.\n  source: Results, Latency after the Go cue in thalamus-projecting brain areas, paragraph 2; Figure\n    5E\n  quote: Among the thal ALM -projecting areas, PPN/MRN is one of the first where D go emerges after\n    the Go cue ( Figure 5E ; p = 0.07, the probability that PPN/MRN has the shortest latency,\n    hierarchical bootstrap)\n  statistics:\n  - test: hierarchical bootstrap\n    p: 0.07\n  data: with_inputs\n  depends_on:\n  - fig5d-subcortical-earlier-than-thalamus\n  criterion: Per area, cell-pooled D_go from 226 cells with replacement (116 for SNr), 1000\n    iterations; projections standardized by (T_go - 0.1 s, T_go); latency by the 5 SD then 2 SD\n    rule (Methods, Coding direction analysis, paragraph 3). Inputs as in fig5d. The meaning of\n    p = 0.07 is open; readings, (a) the fraction of iterations in which PPN/MRN is not the shortest\n    among DCN, SNr, SC and PPN/MRN is 0.07; (b) the fraction in which it is the shortest is 0.07.\n    Reproduced when PPN/MRN has the shortest median latency among those areas, or is within one\n    bootstrap S.E.M. of the shortest, and the fraction under either reading is within 10% of 0.07.\n- id: fig5f-cdresponse-simultaneous-later\n  statement: Activity along CD_response emerges almost simultaneously across brain areas and later\n    than D_go.\n  source: Results, Latency after the Go cue in thalamus-projecting brain areas, paragraph 2; Figure\n    5F\n  quote: the selective component of the Go cue response, i.e. activity along CD response in each\n    brain area, emerged almost simultaneously across brain areas, and later than D go\n  data: with_inputs\n  depends_on:\n  - fig5e-dgo-ppn-first\n  criterion: As fig5e for CD_response (the difference between lick-right and lick-left\n    projections). No threshold for almost simultaneous is given. Reading, the range of median\n    CD_response latencies across areas is smaller than the range of median D_go latencies, and in\n    each area the median CD_response latency exceeds the median D_go latency.\n- id: fig5g-ppn-cue-specific\n  statement: Fast PPN/MRN responses are specific to the tone learned as the Go cue; there is no\n    response to the other tone or at the expected Go cue time without a sound.\n  source: Results, Latency after the Go cue in thalamus-projecting brain areas, paragraph 3; Figure\n    5G\n  quote: The fast Go cue responses in PPN/MRN are not simple auditory responses ... The response\n    does not reflect timing of the task because there was no response without the Go cue (\n    Figure 5G )\n  criterion: Mice trained on a 3 or 12 kHz Go cue with the other tone and Go cue omitted trials (25%\n    of trials) (Methods, Behavior, paragraph 3); n = 178 neurons (legend). The increase in spike\n    rate is read as the 100 ms after the sound (or expected time) minus the 100 ms before, the\n    window of the paper's Go cue activity (Figures 3F, S1C). No test is given. Reading (written\n    here), two-sided signed rank across neurons, Go cue against different tone and Go cue against\n    omitted, p < 0.05, with the Go cue increase larger. Reproduced when both hold.\n- id: figs5g-thalamus-cue-specific\n  statement: Responses in ALM-projecting thalamus are also specific to the Go cue, with no\n    response to the other tone.\n  source: Results, Latency after the Go cue in thalamus-projecting brain areas, paragraph 3; Figure\n    S5G\n  quote: Responses in thal ALM were also specific to the Go cue, with no response to the other tone\n  depends_on:\n  - fig5g-ppn-cue-specific\n  criterion: As fig5g-ppn-cue-specific for thal-ALM neurons in the different-tone sessions, lick\n    directions pooled (Figure S5G legend).\n- id: fig6b-stimulation-triggers-licks\n  statement: Brief photostimulation of PPN/MRN-Th axons in thalamus increases licking responses.\n  source: Results, Phasic stimulation of thalamus-projecting PPN/MRN neurons mimics the Go cue,\n    paragraph 1; Figure 6B\n  quote: Mimicking the phasic Go cue response with brief (5 or 10 ms) photostimulation of PPN/MRN\n    axons increased licking responses ( Figures 6B and S6H ; p < 0.001, bootstrap\n  statistics:\n  - test: hierarchical bootstrap, null that the lick proportion in stimulation trials is the same\n      or lower than in control\n    p: 0.001\n    p_relation: \"<\"\n    n: 20 mice\n  criterion: Proportion of trials with the first lick in (T_delay + 1.2 s, T_delay + 1.8 s), early-\n    lick trials excluded (Methods, Behavioral analysis, paragraphs 1 and 2). Control is the Go cue\n    omitted trials (code PhotostimulationType 1), as the Methods define the increase in lick\n    against them (Figure S6D, F, H). Hierarchical bootstrap. Reproduced when p < 0.001.\n- id: fig6c-stimulation-correct-direction\n  statement: When mice lick in response to PPN/MRN-Th stimulation, they lick in the direction\n    instructed by the trial type.\n  source: Results, Phasic stimulation of thalamus-projecting PPN/MRN neurons mimics the Go cue,\n    paragraph 1; Figure 6C\n  quote: Importantly, when mice licked in response to photostimulation, they licked in the correct\n    direction defined by the trial type\n  depends_on:\n  - fig6b-stimulation-triggers-licks\n  criterion: Correct rate of stimulation trials, the first lick direction in (T_delay + 1.2 s,\n    T_delay + 1.8 s), early-lick and no-response trials excluded; control, the correct rate of Go\n    cue trials (Methods, Behavioral analysis, paragraph 2). No test is printed. Reading, the\n    hierarchical bootstrap interval of the stimulation correct rate lies above 0.5. Control rate\n    reported.\n- id: figs6g-unilateral-correct-direction\n  statement: Mice with unilateral ChR2 expression in PPN/MRN and ipsilateral stimulation in thalamus\n    also lick in the correct direction.\n  source: Results, Phasic stimulation of thalamus-projecting PPN/MRN neurons mimics the Go cue,\n    paragraph 1; Figure S6G\n  quote: This was the case even in mice with unilateral injection of ChR2-expressing AAV in PPN/MRN\n    and ipsilateral photostimulation in thal ALM ( Figure S6G ; n = 3 mice\n  depends_on:\n  - fig6c-stimulation-correct-direction\n  criterion: Mice with unilateral injection (Table S1 lists 4; the S6G legend says one of 4 did not\n    lick). Correct rate of stimulation trials per mouse as in fig6c. Reproduced when each of the\n    mice that licked has a correct rate above 0.5 in both lick-right and lick-left trials.\n- id: fig6d-orofacial-onsets\n  statement: Stimulation-triggered movements have onsets not significantly later than Go\n    cue-triggered ones; tongue 64.3 against 75.5 ms, jaw 33.2 against 69.7 ms, nose 43.0 against\n    61.9 ms.\n  source: STAR Methods, Videography analysis, paragraph 4; Figure 6D\n  quote: 'tongue detection onset in Fig6D : (Go cue) 64.3 (56.0–75.0) ms; mean (2.5–97.5% confidence\n    interval); (stim followed by lick) 75.5 (50.0–118.0) ms; p = 0.194 (hierarchical bootstrap).\n    Jaw movement onse in Fig6D t: (Go cue) 33.2 (20.0–42.5) ms; (stim followed by lick) 69.7\n    (8.8–102.5) ms; p = 0.114 (hierarchical bootstrap). Nose movement onset in Fig6D : (Go cue)\n    43.0 (32.5–50.0) ms; (stim followed by lick) 61.9 (7.5–117.1) ms; p = 0.139'\n  statistics:\n  - about: tongue onset\n    test: hierarchical bootstrap\n    p: 0.194\n  - about: jaw onset\n    test: hierarchical bootstrap\n    p: 0.114\n  - about: nose onset\n    test: hierarchical bootstrap\n    p: 0.139\n  expected:\n  - quantity: tongue onset, Go cue\n    value: 64.3\n    tolerance: 10.7\n    unit: ms\n  - quantity: tongue onset, stim followed by lick\n    value: 75.5\n    tolerance: 42.5\n    unit: ms\n  - quantity: jaw onset, Go cue\n    value: 33.2\n    tolerance: 13.2\n    unit: ms\n  - quantity: jaw onset, stim followed by lick\n    value: 69.7\n    tolerance: 60.9\n    unit: ms\n  - quantity: nose onset, Go cue\n    value: 43.0\n    tolerance: 10.5\n    unit: ms\n  - quantity: nose onset, stim followed by lick\n    value: 61.9\n    tolerance: 55.2\n    unit: ms\n  criterion: Methods, Videography analysis, paragraphs 2 and 3; jaw and nose dorsoventral position\n    normalized per session, detrended on (T_delay + 0.6 s, T_delay + 1.2 s), onset when movement\n    exceeds 3 SD of the 100 ms baseline; tongue as in fig1g-precede-tongue; hierarchical bootstrap,\n    1000 iterations. Tolerances are the wider side of each interval. Reproduced when the values are\n    within tolerance; the tests are reported (p >= 0.05 under the paper's null).\n- id: fig6e-stimulation-mode-switch\n  statement: In trials with stimulation-triggered licks, ALM activity changes along D_go and\n    CD_response, and activity along CD_delay collapses, as after the Go cue, within 50 ms of\n    stimulation and before movement.\n  source: Results, Phasic stimulation of thalamus-projecting PPN/MRN neurons mimics the Go cue,\n    paragraph 4; Figures 6E, S6L-M\n  quote: Namely, we observed a significant change in activity along D go and CD response ( Figures\n    6E and S6L ). Furthermore, activity along CD delay collapsed after the photostimulation,\n    similar to changes observed after the Go cue ( Figure 6E ). These changes happen before the\n    onset of movement (within 50 ms after the onset of stimulation\n  criterion: Session-based mode analysis (opening comment) on stimulation sessions with\n    stimulation-triggered licks (21 sessions, 12 mice); the code's spreadsheet marks 23 sessions,\n    run as a variant. As Figure S6L, the change along each direction in the 50 ms and 100 ms after\n    stimulation (or the normal Go cue time) from before; hierarchical bootstrap, null that the\n    change in Go cue omitted trials is at least that in stimulation trials. The before window is\n    not stated for S6L; reading, the same length before T_go. Reproduced when stimulation-followed-\n    by-lick trials exceed omitted trials at p < 0.05 for D_go and CD_response in the 50 ms window,\n    and the CD_delay projection after stimulation falls toward that of the opposite trial type\n    (lick-right and lick-left traces converge within (T_go, T_go + 0.4 s)).\n- id: fig6e-no-lick-and-omitted\n  statement: In stimulation trials without licks the activity changes are much attenuated, and no\n    change occurs in Go cue omitted trials.\n  source: Results, Phasic stimulation of thalamus-projecting PPN/MRN neurons mimics the Go cue,\n    paragraph 4; Figure 6E\n  quote: In trials in which mice did not lick in response to photostimulation, changes in activity\n    were much attenuated ... No activity change was observed in Go cue omitted trials consistent\n    with the lack of movement\n  depends_on:\n  - fig6e-stimulation-mode-switch\n  criterion: As fig6e-stimulation-mode-switch. Reproduced when the D_go and CD_response changes in\n    stimulation-without-lick trials are smaller than in stimulation-followed-by-lick trials, and\n    the changes in Go cue omitted trials have bootstrap intervals that include 0.\n- id: figs6n-dgo-predicts-licks\n  statement: Trial by trial, the amplitude of activity along D_go predicts whether stimulation\n    triggers a lick, significantly in 4 of 7 sessions.\n  source: Results, Phasic stimulation of thalamus-projecting PPN/MRN neurons mimics the Go cue,\n    paragraph 5; Figure S6N\n  quote: The amplitude of activity along D go predicted whether photostimulation triggered licks on\n    a trial-by-trial basis ( Figure S6N ; p < 0.05 in 4 out of 7 sessions)\n  expected:\n  - quantity: sessions with significant prediction\n    value: 4\n    tolerance: 0\n  - quantity: sessions analysed\n    value: 7\n    tolerance: 0\n  depends_on:\n  - fig6e-stimulation-mode-switch\n  criterion: Sessions with more than five stimulation-triggered-lick trials; ROC of the increase\n    along D_go in the 100 ms after stimulation, lick against no lick; bootstrap with null AUC <=\n    0.5, p < 0.05 (Figure S6N legend). Counts are small, so exact. Reproduced when 4 of 7 sessions\n    are significant; partially when the count of significant sessions differs by one.\n- id: figs6k-population-similarity\n  statement: ALM population activity after stimulation-triggered licks resembles that after the Go\n    cue, with both increases and decreases in spike rate.\n  source: Results, Phasic stimulation of thalamus-projecting PPN/MRN neurons mimics the Go cue,\n    paragraph 3; Figures S6I-K\n  quote: in trials in which mice licked in response to photostimulation, neural activity in ALM\n    resembled activity triggered by the Go cue at the level of individual cells ( Figure S6I ) and\n    at the population level ( Figures S6J and S6K ) by both increasing and decreasing spike rates\n  criterion: Pearson's correlation of the population activity vector (mean of the two trial types)\n    across time and trial types, n = 211 cells pooled, the same number of trials subsampled per\n    trial type (Figure S6K legend). No threshold is given. Reproduced when the correlation between\n    Go cue trials and stimulation-followed-by-lick trials over (T_go, T_go + 0.4 s) exceeds that\n    between Go cue trials and Go cue omitted trials.\n- id: figs6op-dgo-cddelay-shape-cdresponse\n  statement: Activity along CD_response after the Go cue or stimulation depends on both the D_go\n    increase and the CD_delay activity before it.\n  source: Results, Phasic stimulation of thalamus-projecting PPN/MRN neurons mimics the Go cue,\n    paragraph 5; Figures S6O-P\n  quote: Activity along CD response is determined by both activity along D go and CD delay (\n    Figures S6O and S6P )\n  depends_on:\n  - fig6e-stimulation-mode-switch\n  criterion: S6O, across 1000 bootstrap iterations the change along CD_response is correlated with\n    that along D_go (50 and 100 ms windows). S6P, single trials pooled over the 21 sessions, mean\n    CD_delay and CD_response in the 100 ms after the Go cue time; Fisher LDA separating lick-right\n    and lick-left trials; a negative boundary slope in Go cue and stimulation-followed-by-lick\n    trials and a near-vertical boundary in omitted trials. No test or threshold is given. Reading,\n    Pearson r > 0 with bootstrap interval excluding 0 for S6O, and the stated slopes for S6P.\n- id: figs6h-stim-licks-decline\n  statement: The proportion of stimulation-triggered licks decreases over sessions, as these licks\n    were not rewarded.\n  source: STAR Methods, Optogenetics, paragraph 5; Figure S6H\n  quote: Consequently, mice decreased stimulation-triggered licks over trials/sessions, presumably by\n    learning to distinguish stimulation and the actual Go cue\n  criterion: Per mouse, the proportion of stimulation trials with a lick in (T_delay + 1.2 s,\n    T_delay + 1.8 s) per session in order. No test is given. Reading, the slope over session index\n    is negative in a majority of mice that licked to stimulation.\n- id: figs7b-muscimol-blocks-licks\n  statement: Bilateral muscimol infusion in PPN/MRN reduces the response rate.\n  source: Results, Perturbation of thalamus-projecting PPN/MRN neurons blocks movement initiation,\n    paragraph 1; Figure S7B\n  quote: First, infusion of the GABA A receptor agonist muscimol bilaterally (2.5–5ng) in PPN/MRN\n    prevented mice from licking\n  statistics:\n  - test: two-tailed paired t-test, 0 against 5 ng muscimol\n    p: 0.00012\n    n: 6 animals\n  criterion: Auditory task; response rate over the first 20 trials after infusion (Methods,\n    Muscimol infusion). Reproduced when the paired t-test gives p < 0.05 with a lower rate under\n    muscimol.\n- id: figs7c-muscimol-alm-go-response\n  statement: Muscimol in PPN/MRN rapidly reduces the Go cue response in ALM.\n  source: Results, Perturbation of thalamus-projecting PPN/MRN neurons blocks movement initiation,\n    paragraph 1; Figures S7C-H\n  quote: Similar to licking, the Go cue response decreased rapidly after infusion ( Figures S7C – H )\n  depends_on:\n  - figs7b-muscimol-blocks-licks\n  criterion: ALM cells, n = 73 control and 250 muscimol cells in 6 mice; first 20 trials after\n    infusion; Go cue response per cell as the 100 ms after minus 100 ms before the Go cue. The test\n    behind \"significantly attenuated\" is not given. Reading, two-sided signed rank across cells,\n    before against after infusion, p < 0.05 with a smaller absolute response after muscimol, and\n    no such drop after control infusion.\n- id: fig7b-perturbation-blocks-licks\n  statement: Perturbing thalamus-projecting Syn+ or CamKII+ PPN/MRN neurons around the Go cue blocks\n    cue-triggered licks, whereas perturbing Chat+ neurons does not.\n  source: Results, Perturbation of thalamus-projecting PPN/MRN neurons blocks movement initiation,\n    paragraph 2; Figure 7B\n  quote: Optogenetic perturbation during the Go cue presentation blocked cue-triggered licks ...\n    Perturbation of glutamatergic PPN/MRN Th neurons (using AAV retro -CamKII-Cre; Figure S4H )\n    resulted in a similar behavioral effect ( Figure 7B ; in contrast, perturbation of cholinergic\n    neurons did not affect movement initiation)\n  statistics:\n  - test: hierarchical bootstrap, null that the lick proportion in perturbation trials is the same\n      or higher than in control\n    n: 4 Syn+ mice, 4 CamKII+ mice, 2 Chat+ mice\n  criterion: Proportion of trials with licks, early-lick trials excluded (Methods, Behavioral\n    analysis), control against perturbation (0.25 and 1 mW; 10 mW excluded). The lick window is\n    not stated; readings, (a) 0.6 s after the Go cue (as Figure 2C), (b) 1.5 s (the response\n    window). Reproduced when Syn+ and CamKII+ give p < 0.05 and Chat+ gives p >= 0.05 (absence\n    judged on the same test) under one reading.\n- id: figs8c-licks-reduced-after-perturbation\n  statement: Licks remain reduced after the end of PPN/MRN-Th perturbation, unlike after PT-lower\n    silencing.\n  source: Results, Perturbation of thalamus-projecting PPN/MRN neurons blocks movement initiation,\n    paragraph 2; Figure S8C\n  quote: Even after the end of the perturbation, mice showed reduced licks ( Figure S8C )\n  depends_on:\n  - fig7b-perturbation-blocks-licks\n  criterion: Proportion of trials with a first lick after the laser ends (T_go + 0.6 s) up to\n    T_go + 1.5 s, control against perturbation; hierarchical bootstrap (the reading; no test is\n    printed). Reproduced when lower in perturbation trials at p < 0.05.\n- id: fig7c-ppn-cells-perturbed\n  statement: Among PPN/MRN cells with Go cue latency under 50 ms, stGtACR1 perturbation excites 23\n    of 45 time-locked to the laser and silences 13 of 45, and the Go cue response is abolished in\n    both.\n  source: Results, Perturbation of thalamus-projecting PPN/MRN neurons blocks movement initiation,\n    paragraph 3; Figures 7C, S8D\n  quote: A subset of PPN/MRN neurons showed increases in spike rate time-locked to the sinusoidal\n    laser modulation (23/45 cells; p < 0.05, ranksum test; analyzed cells with latency to the Go\n    cue shorter than 50 ms) ... Other PPN/MRN neurons (13/45; p < 0.05, ranksum test) were silenced\n    ( Figures 7C and S8D ). In both cases, the Go cue response was abolished in perturbation trials\n  expected:\n  - quantity: PPN/MRN cells with Go cue increase within 50 ms\n    value: 45\n    tolerance: 5\n  - quantity: PPN/MRN cells analysed\n    value: 292\n    tolerance: 29\n  - quantity: excited cells\n    value: 23\n    tolerance: 2\n  - quantity: silenced cells\n    value: 13\n    tolerance: 1\n  criterion: CamKII+ perturbation sessions, midbrain units (Figure 7C legend, 45/292). Latency as in\n    the opening comment. Ranksum of spike rate, control against perturbation trials; the window is\n    not stated; readings, (a) the laser period before the Go cue (T_go - 0.6 s, T_go), (b) the whole\n    laser period (T_go - 0.6 s, T_go + 0.6 s). Abolished is read as a perturbation-trial Go cue\n    response (100 ms after minus 100 ms before) not above 0 across these cells by signed rank.\n    Reproduced when the counts are within tolerance under one reading and the Go cue response is\n    abolished in both groups.\n- id: fig7c-alm-go-response-lost\n  statement: ALM neurons lose their Go cue response when thalamus-projecting Syn+ or CamKII+ PPN/MRN\n    neurons are perturbed, but not when Chat+ neurons are.\n  source: Results, Perturbation of thalamus-projecting PPN/MRN neurons blocks movement initiation,\n    paragraph 4; Figures 7C, S8E, S8G\n  quote: ALM neurons showed a loss of Go cue response when Syn+ or CamKII+ PPN/MRN Th neurons were\n    perturbed, but not when Chat+ PPN/MRN neurons were perturbed\n  expected:\n  - quantity: ALM cells with Go cue increase within 50 ms (CamKII+ sessions)\n    value: 44\n    tolerance: 4\n  - quantity: ALM cells (CamKII+ sessions)\n    value: 635\n    tolerance: 64\n  criterion: ALM units of each perturbation group; Go cue response per cell as the 100 ms after\n    minus 100 ms before the Go cue (the paper's Go cue activity, Figure 3F). No test is given for\n    S8G. Reading, the grand-average response in perturbation trials is below half of that in\n    control trials for Syn+ and CamKII+ and at least half for Chat+, with a two-sided signed rank\n    across the go-up cells reported.\n- id: fig7d-modes-go-response-lost\n  statement: In activity space, the Go cue response disappears along all directions during\n    PPN/MRN-Th perturbation.\n  source: Results, Perturbation of thalamus-projecting PPN/MRN neurons blocks movement initiation,\n    paragraph 5; Figures 7D, S8I\n  quote: In activity space, the Go cue response disappeared across all directions ( Figures 7D and\n    S8I )\n  criterion: Session-based mode analysis on CamKII+ perturbation sessions in ALM (17 sessions, 4\n    mice). As Figure S8I, the change along each direction in the 50 and 100 ms after the Go cue;\n    hierarchical bootstrap, null that the control change is at most the perturbation change, per\n    lick direction. Reproduced when p < 0.05 for D_go and CD_response (in its preferred lick-right\n    trials) in the 100 ms window; all p-values reported.\n- id: fig7e-attenuation-predicts-no-lick\n  statement: Larger attenuation of the Go cue response corresponds to a lower probability of\n    licking.\n  source: Results, Perturbation of thalamus-projecting PPN/MRN neurons blocks movement initiation,\n    paragraph 5; Figure 7E\n  quote: First, logistic regression showed that larger attenuation of the Go cue response\n    corresponds to lower probability of licking ( Figure 7E )\n  depends_on:\n  - fig7d-modes-go-response-lost\n  criterion: Logistic regression of lick (yes or no) on mean mode activity in 200 ms windows (Figure\n    7E legend), hierarchical bootstrap over 17 sessions. The regressors and window placement are\n    shown only in the figure schema. Readings, (a) D_go activity in (T_go, T_go + 0.2 s) alone; (b)\n    D_go in (T_go, T_go + 0.2 s) and at laser onset (T_go - 0.6 s, T_go - 0.4 s) together.\n    Reproduced when the Go cue window coefficient is positive at bootstrap p < 0.05 under one\n    reading.\n- id: fig7f-onset-not-correlated\n  statement: The amplitude of the laser-onset response along D_go is not correlated with the loss\n    of the Go cue response.\n  source: Results, Perturbation of thalamus-projecting PPN/MRN neurons blocks movement initiation,\n    paragraph 5; Figures 7F, S8H\n  quote: Second, the amplitude of the onset response was not correlated with the loss of the Go cue\n    response ( Figures 7F and S8H )\n  depends_on:\n  - fig7d-modes-go-response-lost\n  criterion: A claim of absence, judged on the paper's test, correlation between D_go activity at\n    the Go cue and at the laser onset (200 ms windows) across 17 sessions, hierarchical bootstrap\n    with null that the coefficient is below 0 (Figure 7F legend). Reproduced when p >= 0.05; the\n    coefficient is reported.\n- id: figs7ik-fake-cue\n  statement: A Go cue sound in the middle of the delay excites ALM but does not stop mice and ALM\n    from responding to the Go cue at the end of the delay.\n  source: Results, Perturbation of thalamus-projecting PPN/MRN neurons blocks movement initiation,\n    paragraph 5; Figures S7I-K\n  quote: Third, presenting a Go cue in the middle of the delay epoch does not preclude mice and ALM\n    activity from responding to another Go cue presented at the end of the delay epoch\n  criterion: Auditory task with a fake cue 0.6 s into the delay; n = 180 cells, 3 mice; all trial\n    outcomes pooled (Figure S7K legend). No test is given. Reading, the per-cell Go cue response\n    (100 ms after minus 100 ms before) in fake-cue trials does not differ from control by two-sided\n    signed rank, and mice lick after the real Go cue in fake-cue trials.\n- id: figs8f-sinusoidal-modulation\n  statement: PPN/MRN neurons follow the 40 Hz laser modulation, which is attenuated in ALM.\n  source: Results, Perturbation of thalamus-projecting PPN/MRN neurons blocks movement initiation,\n    paragraphs 3 and 4; Figure S8F\n  quote: The sinusoidal modulation was attenuated in ALM ( Figure S8F )\n  depends_on:\n  - fig7c-ppn-cells-perturbed\n  criterion: Amplitude and phase of mean spike activity at 40 Hz by FFT during the perturbation, for\n    the 45 PPN/MRN and 44 ALM cells of Figure 7C (Figure S8F legend). Reading, the median 40 Hz\n    amplitude increase over control is larger in PPN/MRN than in ALM (two-sided ranksum).\n"
}
```

```
File created successfully at: claims/inagaki-2022.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/inagaki-2022.yaml paper/10.1016-j.cell.2022.02.006.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -A25 '"ci"' schemas/claims.schema.json | head -40
```

```
286:            "ci"
287-          ]
288-        }
289-      ],
290-      "properties": {
291-        "about": {
292-          "description": "What the test compares or the interval bounds, when the claim has more than one, e.g. 'GPi against VLa onset times'.",
293-          "type": "string"
294-        },
295-        "test": {
296-          "description": "The test as the paper names it, e.g. 'Wilcoxon rank-sum', 'two-tailed t-test'.",
297-          "type": "string"
298-        },
299-        "statistic": {
300-          "description": "The test statistic as reported, e.g. 't(14) = 3.2', 'F(2, 40) = 5.1', 'r = 0.38'.",
301-          "type": "string"
302-        },
303-        "p": {
304-          "description": "The reported p-value as printed, or its bound when the paper gives one ('p < 0.05' is p 0.05 with p_relation '<'). A paper that prints 'P = 0' (below the precision it reports) is recorded as 0.",
305-          "type": "number",
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd claims && python3 - <<'E'
import re
p='inagaki-2022.yaml'; s=open(p).read()
s=re.sub(r"ci: \[([\d.]+), ([\d.]+)\]", r"ci: {low: \1, high: \2, level: 0.95}", s)
for blk in ["""  statistics:
  - test: signed rank test across neurons, with against without silencing
    n: 58 cells
""","""  statistics:
  - test: hierarchical bootstrap, null that the lick proportion in perturbation trials is the same
      or higher than in control
    n: 4 Syn+ mice, 4 CamKII+ mice, 2 Chat+ mice
"""]:
    assert blk in s; s=s.replace(blk,"")
open(p,'w').write(s)
E
cd .. && python tools/claims_check.py claims/inagaki-2022.yaml paper/10.1016-j.cell.2022.02.006.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd claims && python3 - <<'E'
p='inagaki-2022.yaml'; s=open(p).read()
a="""    analysis), control against perturbation (0.25 and 1 mW; 10 mW excluded). The lick window is"""
b="""    analysis), control against perturbation (0.25 and 1 mW; 10 mW excluded); hierarchical
    bootstrap, null that the lick proportion in perturbation trials is the same or higher than in
    control (Figure 7B legend; n = 4 Syn+, 4 CamKII+ and 2 Chat+ mice). The lick window is"""
assert a in s; s=s.replace(a,b)
a="""  criterion: Thal-ALM cells recorded with ALM photoinhibition (PV x Ai32, 2 mice, 1.6 s from delay
    onset)."""
b="""  criterion: Thal-ALM cells recorded with ALM photoinhibition (n = 58 cells; PV x Ai32, 2 mice, 1.6 s
    from delay onset); signed rank test across neurons (Figure 3E legend)."""
assert a in s; s=s.replace(a,b)
open(p,'w').write(s)
E
grep -n -i "—\|rather" inagaki-2022.yaml; cd .. && python tools/claims_check.py claims/inagaki-2022.yaml paper/10.1016-j.cell.2022.02.006.txt && git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
import yaml;d=yaml.safe_load(open('claims/inagaki-2022.yaml'))['claims']
print(len(d),sum('statistics' in c for c in d),sum('criterion' in c for c in d),sum('expected' in c for c in d),[c['id'] for c in d if c.get('data')])"
```

```
56 13 56 19 ['fig5d-subcortical-earlier-than-thalamus', 'fig5e-dgo-ppn-first', 'fig5f-cdresponse-simultaneous-later']
```

**Agent**

I wrote `claims/inagaki-2022.yaml` with 56 claims. Every claim has a quote, and the quote checker reports 0 problems. Nothing is committed.

**Text read.** The accepted author manuscript (NIHMS1784450) from Europe PMC (PMC8990337). It includes the main text, STAR Methods, the key resources table and the legends of Figures 1–7 and S1–S8. I also read Table S1 from the supplement PDF. Nothing the claims rest on was missing.

**Code read.** The paper says it "does not report the original code". The dataset description links example code: github.com/hidehikoinagaki/InagakiAndChenEtAl2022, commit 52dc9da. It holds three MATLAB scripts that plot rasters and PSTHs from the NWB files, plus a session spreadsheet; there is no analysis code. From it the claims take:
- **Trial columns and stimulation codes:** 0 no stimulation, 1 Go cue omitted, 2 PPN/MRN stimulation, 3 PPN/MRN perturbation, 7 PT-lower silencing.
- **What the deposit should hold:** ALM recordings from Figures 2, 6 and 7, and midbrain recordings from Figures 5 and 7. The midbrain totals match the Methods exactly (102 sessions, 2808 units). The spreadsheet lists no thalamus, M1, auditory-task or whole-cell sessions.

**Counts.** 56 claims, all with a quote and a criterion. 19 have expected values and 13 have statistics (21 values in all). Three claims (Figure 5D–F) are `data: with_inputs`. They need DCN units from Gao 2018 (CRCNS, doi:10.6080/K0NS0S26) and SNr units from Guo 2017, for which the paper names no archive.

**Details left open, with the readings named.** Shared across claims (in the opening comment):
- Time resolution of traces: 1 ms or 2 ms bins.
- Counting window for the single-neuron Poisson latency test: a 5 ms causal boxcar or 1 ms bins.
- The period over which the 2 spikes/s exclusion is measured: the whole trial or the session.
- The session "significant selectivity" test: on the CD_delay projection, or at least one selective neuron.
- Significance level for tests whose p-values appear only in figures: 0.05.

Specific to single claims:
- What counts as a selectivity "switch" (177 cells): two sign rules.
- Figure 1D box extents: the mode windows or the whole delay.
- Figure 1F: averaging over time, which trials give the selectivity, and the Gram-Schmidt order.
- Figure 2E: the test window, and how 150 + 129 = 279 fits with 248 altered cells.
- Figure 2G: which silencing trials are used.
- Figure 3B: whether the thalamic neurons include Guo 2017's 611.
- Figure 5D: what "shorter than thalamus" compares.
- Figure 5E: what "p = 0.07" means.
- Figures 7B and 7C: lick and test windows.
- Figure 7E: the regressors.

**Gaps in the paper.** Where a claim needed a test the paper does not print, the criterion names the reading it uses and says it is not the paper's. This applies to S1H, S1J, S1L, 5G, 6C, S7C, S7K and S8G. The paper also contradicts itself in places; each claim names both versions:
- M1 latency: 20.6 ± 5.1 ms, p = 0.41 in the Results against 20.3 ± 4.9 ms, P = 0.402 in the Figure S3C legend.
- M1 units: 655 in the Methods against 674 in Figure S3C.
- Mice in the PT-lower silencing experiment: n = 3 in Figure S2D against n = 4 in Figure 2C.
- Mice with unilateral injection: 3 in the Results against 4 in Figure S6G.
- Figure 6E sessions: 21 in the paper against 23 marked in the code's spreadsheet.
- Excluded sessions: 34 of 129, yet the session-based panels still report n = 129.
- PPN/MRN perturbation start: 0.6 s after the Go cue in the code comment against 0.6 s before it in the Methods. The claims follow the Methods.

Whole-cell data (Figure S1E–F) come from Guo 2017 with no archive named. The anatomy and slice claims (Figure 4, S4) rest on data that the dataset description does not mention.

## End of run

31 turns, 8 minutes, $2.95 at API prices, result: success.
