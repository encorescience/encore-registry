# hjorth-2020 · claims · run 49485383763

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ | head -50; ls
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ claims/ | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,200p docs/protocol.md; ls paper/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml | head -150; cat papers/datasets/hjorth-2020.yaml; wc -l paper/*.txt; head -30 paper/*.txt; grep -n -i "supplement\|SI Appendix" paper/*.txt | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 30,200p claims/fouke-2025.yaml; cat papers/datasets/hjorth-2020.yaml; wc -l paper/*.txt; head -20 paper/*.txt; grep -n -i "supplement\|SI Appendix" paper/*.txt | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/hjorth-2020.yaml; wc -l paper/*.txt; head -20 paper/*.txt; grep -n -i "supplement\|SI Appendix" paper/*.txt | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2000671117.txt",
 "offset": 20,
 "limit": 160
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the supplement.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2000671117.txt",
 "offset": 180,
 "limit": 500
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2000671117.txt",
 "offset": 680,
 "limit": 500
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2000671117.txt",
 "offset": 1180,
 "limit": 300
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2000671117.txt",
 "offset": 1480,
 "limit": 480
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
git show --stat HEAD | head -30; grep -rl -i "3nts-q0b\|487v-4aq\|5ge0-6mf\|mze0-bh5" --include=*.yaml --include=*.md --include=*.json --include=*.txt . 2>/dev/null | grep -v "^./paper/" | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/ebrains-*.yaml; python3 -c "
import json
d=json.load(open('targets/ebrains.json'))
items = d if isinstance(d,list) else d.get('datasets', d.get('targets', list(d.values())))
for x in items:
  s=json.dumps(x)
  if any(k in s.upper() for k in ['3NTS-Q0B','487V-4AQ','5GE0-6MF','MZE0-BH5']): print(json.dumps(x,indent=1)[:3000])
"
```

```
# Whether each paper EBRAINS:12x0-nby names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: ebrains
  id: 12x0-nby
date: '2026-12-15'
papers:
- doi: 10.1038/s41467-019-11527-9
  relation: IsDocumentedBy
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: partial
  by: agent
  reason: The dataset holds the paper's VTA multi-unit recordings (Fig. 1) and the Experiment 2 motion discrimination d-prime and c-criterion data (Fig. 4f, g), so those findings can be tested on it. It holds no fMRI data, so the Experiment 1 and 3 fMRI and searchlight classification findings cannot.
  evidence:
  - source: archive metadata
    quote: motion_discrimination_d_prime.csv
[... 619 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/Hjorthmedh/Snudda.git && cd Snudda && git log --oneline --before=2020-05-01 | head -3 && git log --oneline | wc -l
```

```
ff6e2bad Tegner install (#22)
7d519fda Tegner install (#21)
7f1030b9 Tegner install (#20)
4621
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/Snudda && git log -1 --format='%H %ad' ff6e2bad && git checkout -q ff6e2bad && ls -R | head -80 && git ls-files | wc -l
```

```
ff6e2bad22af4122c1190b450a0ba4104f439c3a Thu Apr 30 20:43:24 2020 +0200
.:
LICENSE
README.md
bin
codecov.yml
requirements.txt
setup.py
snudda
tests

./bin:
runSnuddaCalibrateSynapses.sh
runSnuddaCalibrateSynapsesLTS.sh
runSnuddaSmall.sh
runSnuddaSynapseCalibration.sh
runSnuddaTiny.sh
run_snudda.bat

./snudda:
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Snudda && find snudda/data -maxdepth 4 | head -60; ls snudda/plotting snudda/examples
```

```
snudda/data
snudda/data/synapses
snudda/data/synapses/v2
snudda/data/synapses/v2/M1LH_Analysis_191001.h5-parameters-FS.json
snudda/data/synapses/v2/TH_Analysis_191001.h5-parameters-MS.json
snudda/data/synapses/v2/M1RH_Analysis_190925.h5-parameters-CHAT.json
snudda/data/synapses/v2/S1_Analysis_191001.h5-parameters-MS.json
snudda/data/synapses/v2/S1_Analysis_191001.h5-parameters-FS.json
snudda/data/synapses/v2/partial
snudda/data/synapses/v2/partial/trace_table.txt-parameters-DD.json
snudda/data/synapses/v2/partial/trace_table.txt-parameters-FD.json
snudda/data/synapses/v2/partial/trace_table.txt-parameters-DI.json
snudda/data/synapses/v2/partial/trace_table.txt-parameters-FI.json
snudda/data/synapses/v2/partial/trace_table.txt-parameters-II.json
snudda/data/synapses/v2/partial/trace_table.txt-parameters-ID.json
snudda/data/synapses/v2/partial/trace_table.txt-parameters-LI.json
snudda/data/synapses/v2/M1RH_Analysis_190925.h5-parameters-LTS.json
snudda/data/synapses/v2/PlanertFitting-ID-tmgaba-fit.json
snudda/data/synapses/v2/PlanertFitting-DI-tmgaba-fit.json
snudda/data/synapses/v2/PlanertFitting-DD-tmgaba-fit.json
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Snudda && ls snudda/data/cellspecs-var/*/ | head -40; find snudda/data/cellspecs-var -name "*.json" | sed 's#.*/##' | sort | uniq -c
```

```
snudda/data/cellspecs-var/chin/:
str-chin-e170614_cell6-m17JUL301751_170614_no6_MD_cell_1_x63-v20190710

snudda/data/cellspecs-var/dspn/:
str-dspn-e150602_c1_D1-mWT-0728MSN01-v20190508-var0
str-dspn-e150602_c1_D1-mWT-0728MSN01-v20190508-var1
str-dspn-e150602_c1_D1-mWT-0728MSN01-v20190508-var2
str-dspn-e150602_c1_D1-mWT-0728MSN01-v20190508-var3
str-dspn-e150602_c1_D1-mWT-0728MSN01-v20190508-var4
str-dspn-e150602_c1_D1-mWT-0728MSN01-v20190508-var5
str-dspn-e150602_c1_D1-mWT-0728MSN01-v20190508-var6
str-dspn-e150602_c1_D1-mWT-0728MSN01-v20190508-var7
str-dspn-e150602_c1_D1-mWT-0728MSN01-v20190508-var8
str-dspn-e150917_c10_D1-mWT-P270-20-v20190521-var0
str-dspn-e150917_c10_D1-mWT-P270-20-v20190521-var1
str-dspn-e150917_c10_D1-mWT-P270-20-v20190521-var2
str-dspn-e150917_c10_D1-mWT-P270-20-v20190521-var3
str-dspn-e150917_c10_D1-mWT-P270-20-v20190521-var4
str-dspn-e150917_c10_D1-mWT-P270-20-v20190521-var5
str-dspn-e150917_c10_D1-mWT-P270-20-v20190521-var6
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Snudda && ls snudda/data/cellspecs-var/*/ | sed 's/-var[0-9]*$//' | sort -u; ls snudda/data/cellspecs* -d
```

```
Kv3_ch.mod
LTS_Experiment-9862_20181211
bk_ch.mod
bk_fs.mod
bk_ms.mod
ca_ch.mod
cadyn_fs.mod
cadyn_ms.mod
cal12_ms.mod
cal13_ms.mod
cal_ch.mod
caldyn_ms.mod
can_fs.mod
can_ms.mod
cap_ch.mod
caq_fs.mod
caq_ms.mod
car_fs.mod
car_ms.mod
cat32_ms.mod
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Snudda/snudda/SynapticFitting && wc -l *.py && grep -n "def \|peak\|Peak" OptimiseSynapsesFull.py | head -80; cat ../data/synapses/v2/readme.txt
```

```
2024 OptimiseSynapses.py
  1949 OptimiseSynapsesFull.py
   264 OptimiseSynapsesPlanert.py
   564 Planert2010.py
   690 Planert2010part2.py
   414 RunLittleSynapseRun.py
   618 RunSynapseRun.py
    74 filterJSON.py
    49 filterJSONPlanert.py
  6646 total
32:  def default(self, obj):
51:  def __init__(self, fileName, synapseType="glut",loadCache=False,
112:  def __delete__(self):
126:  def saveParameterCache(self):
147:  def loadParameterCache(self):
173:  def getSubDictionary(self,cellID):
195:  def addParameterCache(self,cellID,name,value):
204:  def getParameterCache(self,cellID,name):
213:  def getData(self,dataType,cellID=None):
245:  def getCellType(self,cellID):
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Snudda/snudda/SynapticFitting && sed -n 640,845p OptimiseSynapsesFull.py; diff <(grep -n "def " OptimiseSynapses.py) <(grep -n "def " OptimiseSynapsesFull.py) | head; grep -rn "OptimiseSynapses" ../../bin *.sh | head
```

```
return peakInfo["peakIdx"]
   
   
  
  ############################################################################
    
  def getStimTime(self,dataType,cellID,
                  firstSpike=0.4,delayToLast=None):
 
    try:
      freq = float(re.findall(r'H\d+',dataType)[0][1:])
    except:
      self.writeLog("Unable to extract frequency from " + str(dataType))
      import pdb
      pdb.set_trace()

    if(delayToLast is None):
      if(freq == 20.0):
        delayToLast = 0.55
      else:
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Snudda/snudda/SynapticFitting && grep -n "pWindow\|firstSpike\|delayToLast\|H20\|getStimTime(" OptimiseSynapses.py | head -30; grep -n "vBase = \|peakHeight\[0\]" OptimiseSynapses.py
```

```
334:        tStim = self.getStimTime(dataType,cellID)
400:      tStim = self.getStimTime(dataType,cellID)*1e3
661:                 firstSpike=0.1,delayToLast=None):
663:    pTime = self.getStimTime(dataType=dataType,
665:                              firstSpike=firstSpike,
666:                              delayToLast=delayToLast)
669:    pWindow = 1.0/(2*freq)*np.ones(pTime.shape)
670:    pWindow[-1] *= 5
675:                                    pWindow=pWindow)
684:    pWindow = 1.0/(2*freq)*np.ones(stimTime.shape)
685:    pWindow[-1] *= 5
688:                                    pWindow=pWindow,
698:  def getStimTime(self,dataType,cellID,
699:                  firstSpike=0.1,delayToLast=None):
708:    if(delayToLast is None):
710:        delayToLast = 0.55
712:        delayToLast = 0.5
715:    pTime = np.append(pTime,pTime[-1] + delayToLast)
721:  # Find peaks within pStart[i] and pStart[i]+pWindow[i]
724:  def findPeaksHelper(self,pTime,pWindow,
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Snudda/snudda/SynapticFitting && sed -n 698,720p OptimiseSynapses.py; sed -n 200,300p OptimiseSynapses.py
```

```
def getStimTime(self,dataType,cellID,
                  firstSpike=0.1,delayToLast=None):
    
    try:
      freq = float(re.findall(r'H\d+',dataType)[0][1:])
    except:
      self.writeLog("Unable to extract frequency from " + str(dataType))
      import pdb
      pdb.set_trace()

    if(delayToLast is None):
      if(freq == 20.0):
        delayToLast = 0.55
      else:
        delayToLast = 0.5
      
    pTime = 0.1 + np.arange(0,8)*1.0/freq
    pTime = np.append(pTime,pTime[-1] + delayToLast)

    return pTime
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Snudda/snudda && head -60 model_current_injections.py; grep -rn "rheobase\|efel\|IGOR\|ibw" --include=*.py . | head -20
```

```
# In Chuhma et al 2011 they stimulate 10% of MS population and record the
# response in MS, ChIN and FS.
#
# Let us do the same thing but in our model network.
#
# Before you run this network you need to create a network with reduced MS
# density, no point in simulating the silent 90%.
#
# Suggestion: create a slice that is 0.6 x 0.6 mm in length, and 0.15 mm deep.
#
#
# Example usage:
#
# python3 snudda_model_current_injections.py setup Chuhma2011 networks/Chuhma2011-v15 
#
# mpiexec -n 12 -map-by socket:OVERSUBSCRIBE python3 snudda_model_current_injections.py run Chuhma2011 networks/Chuhma2011-v15/ 
#
# python3 snudda_model_current_injections.py analyse Chuhma2011 networks/Chuhma2011-v15/ 
#
# OR
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "with_labels\|with_inputs\|elsewhere" docs/protocol.md | head -30; grep -n "kind:" claims/*.yaml | awk '{print $NF}' | sort | uniq -c
```

```
149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
156:     rests on it. A claim on data in none of them is `data: elsewhere`, or
161:     recordings of its own, or on other data, are `data: elsewhere` when they
237:4. Decide what comes from outside the dataset. Data from elsewhere may be
246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
249:   - `with_labels` is for outside sources that only name or map codes the
279:   - `elsewhere` is for a claim whose data the dataset does not hold at
288:   - The notes of a `with_inputs` claim say which side a difference comes
299:     `data: elsewhere` instead (step 4).
    394 agent
      1 finding
    117 link
```

**Agent calls Bash**

```bash
sed -n 215,300p docs/protocol.md
```

```
### 1. Establish what can be tested

Do this before any analysis.

1. List the dataset's files and read its metadata from the archive. Open a
   file and list everything it holds, including every column of every table.
2. Work out which of the subjects, sessions, conditions and measured
   variables that the claims file describes are in the dataset. A dataset
   that names a paper may hold only part of its data. Check for recordings
   deposited more than once (identical traces, frame counts or annotations),
   report each pair, and count each recording once. Where the analysis treats
   a unit as the same across sessions, show that it is, or state it as an
   assumption and also give results per session.
3. Choose the version to pin. Pin the version the paper cites, as the claims
   file gives it. If it cites none, pin the most recent published version,
   unless an earlier one matches the claims file's description better. Say
   why in the notebook's header. If versions differ in content the analysis
   uses, show the difference. When the version you pin is not the newest
   published one, look for each problem you find in the data in the newest
   version too, and record which versions have it (step 5, `findings`): a
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B2 -A6 "data: elsewhere" claims/*.yaml | head -60; grep -l "^- id\|datasets:" claims/*.yaml | xargs grep -l "  datasets:" | head -3
```

```
claims/adams-2017.yaml-289-    not taking Levodopa, and with at least 500 keystrokes) was used to validate the accuracy of
claims/adams-2017.yaml-290-    the ML predictions
claims/adams-2017.yaml:291:  data: elsewhere
claims/adams-2017.yaml-292-  where: PhysioNet nqmitcsxpd (neuroQWERTY MIT-CSXPD)
claims/adams-2017.yaml-293-  expected:
claims/adams-2017.yaml-294-  - quantity: Group B participants
claims/adams-2017.yaml-295-    value: 50
claims/adams-2017.yaml-296-    tolerance: 5
claims/adams-2017.yaml-297-  - quantity: Group B PD participants
--
claims/aimon-2019.yaml-65-    and from 6 to 35 μm axially for 20x 1.0 NA objective and varying from 2 to 7 μm laterally and
claims/aimon-2019.yaml-66-    from 4 to 22 μm axially for 40x 0.8 NA objective
claims/aimon-2019.yaml:67:  data: elsewhere
claims/aimon-2019.yaml-68-  where: The bead widths are in the paper's S1 Data (sheet Figure S2; under paper/ as the .s037.xlsx
claims/aimon-2019.yaml-69-    supplement); the paper deposits no bead recordings in CRCNS fly-1.
claims/aimon-2019.yaml-70-  expected:
claims/aimon-2019.yaml-71-  - quantity: smallest lateral FWHM, 20x objective
claims/aimon-2019.yaml-72-    value: 3.5
claims/aimon-2019.yaml-73-    tolerance: 0.35
--
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
head -60 claims/costabile-2023.yaml; grep -n "with_inputs" -A4 claims/*.yaml | head -30; cat tools/claims_check.py | head -60
```

```
# Claims for Costabile, Balakrishnan, Schwinn & Haesemeyer (2023), "Model discovery to link neural
# activity to behavioral tasks", eLife 12:e83289, tested on DANDI:000235, 000236, 000237 and 000238.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-25,
# protocol as stated in docs/protocol.md (version pilot-19, Reader).
#
# Text read. The version of record (eLife, published 6 June 2023), paper/10.7554-elife.83289.txt,
# extracted from the publisher PDF (also under paper/): main text, the legends of Figures 1 to 7,
# Table 1, Methods, Data availability. The PDF was opened only to read Figure 6 (panels F and G)
# and Figure 7 (panel E), whose values the text does not give. eLife's figure supplements
# (Figure 1, 2, 3, 4, 5, 6 and 7, figure supplement 1) are online only: neither their panels nor
# their legends are in the PDF or the text. The Results state what each of them shows, and the
# claims that rest on them (region enrichments, Figure 6, figure supplement 1D, E, G to I;
# Figure 7, figure supplement 1A to E) are written from those Results sentences and from the
# code that draws them. Supplementary file 1 (Z-Brain region abbreviations) and the MDAR checklist
# are not under paper/; neither holds results.
#
# Code read. github.com/haesemeyer/mine_pub at commit 368d75650a1de92d9dd6c7dd1aadff24be6ba379,
# the revision the paper archives (Software Heritage, Haesemeyer 2023). It holds the CNN
# (model.py), the Taylor routines (taylorDecomp.py), the MINE interface (mine.py), the simulation
# scripts for Figures 1 to 4 (cnn_fit_test.py, cnn_nonlin_test.py, cnn_sta_test.py, mine_edf.py,
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B3 -A3 "^  datasets:" claims/costabile-2023.yaml | head -20; head -12 claims/costabile-2023.yaml | tail -2; grep -n "^dataset\|^datasets\|^schema\|^paper" -A5 claims/costabile-2023.yaml | head -30; python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"
```

```
352-    Processing of zebrafish data, paragraph 2
353-  quote: We imaged a total of 750 planes across 25 larval zebrafish ... The number of analyzed
354-    components was thereby reduced from 706,543 to 432,882
355:  datasets:
356-  - "000235"
357-  - "000236"
358-  - "000237"
--
379-    figure supplement 1D
380-  quote: Using cyclic permutations of the data as a control revealed that this cutoff corresponds to
381-    a 93-fold enrichment over control data
382:  datasets:
383-  - "000235"
384-  - "000236"
385-  - "000237"
--
396-  source: Results, Functional characterization of thermoregulatory circuits, paragraph 5; Figure 6D
397-  quote: At the designated cutoff, a total of ... neurons were identified using either MINE or
398-    regression. 40% of these neurons, however, were exclusively identified by MINE
399:  datasets:
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[6000:])"
```

```
required": [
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
    "properties": {
[... 133 more lines not kept]
```

**Agent**

The full text and supplement are present (the supplement is extracted into the `.txt`). I've read both and the Snudda code at the commit closest to publication. Now writing the claims file.

**Agent calls Bash**

```bash
cd $TMPDIR/Snudda && cat snudda/data/cellspecs-var/lts/LTS_Experiment-9862_20181211/modulation.json | head -30; ls snudda/data/cellspecs-var/lts/LTS_Experiment-9862_20181211/; grep -rn "ChIN\|chin" snudda/init.py | head -5; grep -n "f1\|softMax\|mu2\|a3" snudda/init.py | head -20
```

```
[
    [
        {
            "dist_type": "uniform",
            "mech": "hd_lts",
            "mech_param": "maxMod",
            "param_name": "maxMod_hd_lts",
            "sectionlist": "somatic",
            "type": "range",
            "value": 1.081078819028194
        },
        {
            "dist_type": "uniform",
            "mech": "na3_lts",
            "mech_param": "maxMod",
            "param_name": "maxMod_na3_lts",
            "sectionlist": "somatic",
            "type": "range",
            "value": 1.1885444052484788
        },
[... 41 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/hjorth-2020.yaml",
 "content": "# Claims for Hjorth, Kozlov, Carannante, Frost Nylen, Lindroos, Johansson, Tokarska, Dorst,\n# Suryanarayana, Silberberg, Hellgren Kotaleski & Grillner (2020), \"The microcircuits of striatum\n# in silico\", PNAS 117(17):9554-9565, doi:10.1073/pnas.2000671117, tested on EBRAINS:3NTS-Q0B,\n# EBRAINS:487V-4AQ, EBRAINS:5GE0-6MF and EBRAINS:MZE0-BH5.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-15,\n# protocol as stated in docs/protocol.md (version pilot-20, Reader).\n#\n# Text read. The version of record as served by Europe PMC (PMC7197017, open access JATS),\n# paper/10.1073-pnas.2000671117.txt: Significance, introduction, Results, figure legends,\n# Discussion and the short Materials and Methods of the main text, and the SI Appendix\n# (pnas.2000671117.sapp.pdf, 39 pages, extracted into the same text file): the full Materials and\n# Methods, Figs. S1 to S9 legends, Tables S1 to S11 and the SI references. The main-text reference\n# list is not in the extracted text; references are named here by the paper's numbers. No PDF page\n# was opened; the figures themselves were not read. This is a modelling paper: it reports no\n# statistical tests, and most of its findings are properties of its model.\n#\n# Code read. github.com/Hjorthmedh/Snudda at commit ff6e2bad22af4122c1190b450a0ba4104f439c3a\n# (30 April 2020, the last commit before publication). It holds the network builder (init.py,\n# place.py, detect.py, prune.py), input generation (input.py), the simulator (simulate.py,\n# NrnSimulatorParallel.py), the virtual slice experiments (model_current_injections.py: Chuhma\n# 2011 and Straub 2016 replications), analysis of connectivity (analyse.py, analyse_striatum.py),\n# the synapse fitting (SynapticFitting/: OptimiseSynapses.py and OptimiseSynapsesFull.py for the\n# cortical and thalamic data, Planert2010.py and Planert2010part2.py for the intrastriatal\n# surrogate data) and the fitted results (data/synapses/v2), and the optimized single-cell models\n# (data/cellspecs-var: parameters.json, mechanisms.json, modulation.json per model). It does not\n# hold the BluePyOpt and eFEL single-cell optimization setup (feature list, protocols, feature\n# extraction), so the definitions of the single-cell features are not fixed by any code the paper\n# links.\n#\n# Data the paper used, as it reports them (SI Appendix, Materials and Methods). Mice P30 to P60,\n# D1-Cre, D2-Cre, SOM-Cre, PV-Cre, ChAT-Cre or DAT-Cre crossed with the Ai9 tdTomato reporter, on\n# C57BL/6J. Parasagittal slices 250 um thick; whole-cell current clamp at 35 C, filtered at 5 kHz\n# and digitized at 10 to 20 kHz (Igor Pro); the liquid junction potential (estimated 9.5 mV) was\n# not corrected in the recordings and is subtracted during feature extraction and model fitting;\n# recordings with access resistance above 30 MOhm were discarded. Intrinsic properties came from\n# hyperpolarizing and depolarizing current steps and ramps.\n# - EBRAINS:MZE0-BH5 (folder ebrains-mze0-bh5), \"Electrophysiological recordings of striatal\n#   projection neurons\": the somatic voltage responses to square current steps of the SPNs to\n#   which the four dSPN and four iSPN models were fitted (SI, Optimization, SPN). The model names\n#   in Snudda give the recorded cells: dSPN e150602_c1, e150917_c6, e150917_c9, e150917_c10; iSPN\n#   e150908_c4, e150917_c11, e151123_c1, e160118_c10.\n# - EBRAINS:5GE0-6MF (ebrains-5ge0-6mf), \"Electrophysiological recordings of striatal low\n#   threshold-spiking interneuron\": the LTS recordings; one cell (Snudda model LTS_Experiment-9862)\n#   was used for the model, and Fig. 4C shows nine experiments on that cell.\n# - EBRAINS:3NTS-Q0B (ebrains-3nts-q0b), \"Electrophysiological recordings of striatal cholinergic\n#   interneuron\": the ChIN recordings; the model cell is e170614_cell6 (Snudda model name).\n# - EBRAINS:487V-4AQ (ebrains-487v-4aq), \"Recordings of excitatory postsynaptic potentials from\n#   striatal neurons\": optogenetic (AAV2-CamKIIa-ChR2-YFP) activation of ipsilateral M1,\n#   contralateral M1, S1 and thalamic (parafascicular) inputs, recorded in SPN, FS, LTS and ChIN in\n#   10 uM gabazine; 2 ms light pulses, eight pulses at 20 Hz and a recovery pulse, at least eight\n#   sweeps at 0.1 Hz; cells held at -75 +/- 2 mV; a 2 ms hyperpolarizing pulse gives the membrane\n#   time constant and input resistance. The code reads four files (M1LH_Analysis_191001.h5,\n#   M1RH_Analysis_190925.h5, S1_Analysis_191001.h5, TH_Analysis_191001.h5), data type\n#   \"GBZ_CC_H20\", cell type labels from the \"w_cell\" field. Which of M1LH and M1RH is ipsilateral\n#   is not stated in the paper or the code read.\n# Other deposits the paper names, not among this paper's listed datasets: FS recordings and models\n# (doi:10.25493/E883-NFA), SPN morphologies (10.25493/YP8N-HD2), FS morphologies\n# (10.25493/3FNQ-5KG), LTS morphology (10.25493/DVPH-RDE), ChIN morphologies (10.25493/3EV4-TDG,\n# 10.25493/ADRK-VJP). The model itself is in Snudda and on EBRAINS (Model a6458de3).\n#\n# Method fixed by the code where the Methods are silent (cited as \"code\"). PSP amplitudes of the\n# cortical and thalamic trains (OptimiseSynapses.py, the script optimiseAll.sh runs): pulses at\n# 0.1 s + k/20 s (k = 0 to 7) and a recovery pulse 0.55 s after the eighth; each peak is the\n# maximum voltage within half an inter-pulse interval (25 ms; 125 ms for the recovery pulse) after\n# the pulse; the first amplitude is the peak minus the mean voltage between 30% and 80% of the time\n# to the first peak; each later amplitude is the peak minus the single-exponential decay of the\n# previous PSP extrapolated to the time of the peak (fitted from 10% to 90% of the interval, and\n# over the last half of the interval for the recovery pulse). OptimiseSynapsesFull.py places the\n# first pulse at 0.4 s; which timing the deposited traces need is for the author to see.\n#\n# Details the paper leaves open, and the readings named (in the criteria): the measure of\n# facilitation and depression (second to first PSP, or eighth to first); the cells counted as\n# dSPN in the input data (D1-labelled only, or all SPNs as the fitted files \"-MS\" pool them); the\n# reference population of the optimizer's 2 SD acceptance rule (sweeps of the same cell, or the\n# recorded cells of the type); the full single-cell feature list; the definition of rheobase\n# (step amplitude alone, or with the holding current) and which SPNs enter it; what \"high\" input\n# resistance, membrane time constant and variability are compared with; the sag measure and its\n# threshold; the windows that define activity before, during and after the dopamine signal in\n# Fig. 10; and what \"similar\" to in vivo rates means.\nschema_version: 2\npaper: doi:10.1073/pnas.2000671117\nclaims:\n- id: fig2bc-dspn-model-fit\n  statement: The four dSPN models, each optimized to one recorded dSPN, reproduce the sub- and\n    suprathreshold responses of their recorded cells to somatic current steps, in their\n    voltage-current and frequency-current relations.\n  source: Results, Simulations of Striatal Projection Neurons, paragraph 2; Figure 2B and C\n  quote: In Fig. 2 C , the response to current steps is shown for several pairs of experimental and\n    simulated cells. The control and the simulated traces establish, in each case, the close\n    similarity in the membrane responses over the physiological range.\n  data: with_inputs\n  datasets:\n  - ebrains-mze0-bh5\n  criterion: The recorded cells are the four dSPNs whose identifiers the Snudda model names give\n    (e150602_c1, e150917_c6, e150917_c9, e150917_c10; code, data/cellspecs-var/dspn); the models\n    are the parameter sets in those folders at the Snudda commit read. Voltages are corrected by\n    the 9.5 mV liquid junction potential (SI, Ex vivo experiments). For each cell and each current\n    step of the recorded protocol, the steady-state subthreshold voltage and the firing frequency\n    over the step are measured in the recording and in the model given the same step and holding\n    current. The paper's acceptance rule (SI, Optimization of multi-compartmental neurons) is that\n    the model features lie less than 2 standard deviations from the population average. Open,\n    with two readings of the population, both run, the population is (a) the repeated sweeps of\n    the same cell at that step, or (b) the four recorded dSPNs. The full feature list is not\n    given (the paper names baseline voltage, action potential width and height and mean firing\n    rate); these four plus the steady-state voltage and firing frequency per step are used.\n    Reproduced when, for each of the four cells, at least one of the model's parameter sets has\n    every feature within 2 SD under a reading; partly reproduced when this holds for some cells.\n- id: figs3c-ispn-model-fit\n  statement: The four iSPN models, each optimized to one recorded iSPN, reproduce the sub- and\n    suprathreshold responses of their recorded cells to somatic current steps.\n  source: Results, Simulations of Striatal Projection Neurons, paragraph 3; SI Appendix, Fig. S3B\n    and C\n  quote: Population behavior for models and experiment ... shown for 4 iSPN models optimized to\n    corresponding data\n  data: with_inputs\n  datasets:\n  - ebrains-mze0-bh5\n  criterion: As fig2bc-dspn-model-fit, for the iSPNs e150908_c4, e150917_c11, e151123_c1 and\n    e160118_c10 (code, data/cellspecs-var/ispn), with the population of reading (b) the four\n    recorded iSPNs.\n- id: figs3c-ispn-lower-rheobase\n  statement: iSPNs are on average more excitable than dSPNs, with a lower rheobase.\n  source: Results, Simulations of Striatal Projection Neurons, paragraph 3; SI Appendix, Fig. S3C\n    compared with Figure 2C\n  quote: They show on average higher excitability ( 42 ), as is evident from the lower rheobase in\n    SI Appendix , Fig. S3 C (compare with Fig. 2 C )\n  datasets:\n  - ebrains-mze0-bh5\n  criterion: Tested on the recordings. Rheobase of a cell is the smallest depolarizing step of its\n    current-step protocol that evokes at least one action potential (the standard definition; the\n    paper gives none). Open, with two readings of the current, both run, (a) the step amplitude\n    alone, or (b) the step plus the holding current. Open, with two readings of the cells, both\n    run, (i) the four dSPNs and four iSPNs the models were fitted to (as fig2bc-dspn-model-fit and\n    figs3c-ispn-model-fit), or (ii) every dSPN and iSPN recording in the dataset with a\n    suprathreshold step. The paper reports no test. Reproduced when the mean iSPN rheobase is\n    lower than the mean dSPN rheobase; the medians and a Mann-Whitney U test are shown as a\n    variant.\n- id: fig4bc-lts-high-input-resistance\n  statement: The recorded LTS interneuron has a high input resistance and a large membrane time\n    constant.\n  source: Results, Simulations of LTS Interneurons, paragraph 3; Figure 4B\n  quote: A characteristic electrophysiological feature of the LTS cells is their high input\n    resistance and large membrane time constant ( Fig. 4 B )\n  datasets:\n  - ebrains-5ge0-6mf\n  - ebrains-mze0-bh5\n  - ebrains-3nts-q0b\n  criterion: The paper gives no value and no comparison group. Input resistance is the steady-state\n    voltage deflection over the injected current for hyperpolarizing steps (the slope of the\n    subthreshold voltage-current relation as a variant); the membrane time constant is a single\n    exponential fitted to the onset of the response to the smallest hyperpolarizing step (standard\n    choices, named as such). Open, with two readings of \"high\" and \"large\", both run, the LTS\n    values are larger than (a) those of the SPNs recorded in the same study (ebrains-mze0-bh5),\n    or (b) those of both the SPNs and the ChIN (ebrains-3nts-q0b). Reproduced when the LTS input\n    resistance and time constant both exceed the mean of the comparison cells under a reading.\n    The values are reported in MOhm and ms.\n- id: fig4c-lts-subthreshold-variability\n  statement: Nine experiments on the same LTS cell show high variability of the subthreshold\n    membrane potential in response to nearly the same injected current.\n  source: Results, Simulations of LTS Interneurons, paragraph 3; Figure 4C\n  quote: Set of nine experiments performed on the same cell (red dots) emphasize the high membrane\n    potential variability in response to similar current amplitude (the difference in the current\n    injection is in the order of a few hundredths of picoampères)\n  expected:\n  - quantity: experiments on the same LTS cell\n    value: 9\n    tolerance: 0\n  datasets:\n  - ebrains-5ge0-6mf\n  criterion: The nine experiments are the repeated subthreshold step series of the LTS cell the\n    model was fitted to (Snudda model LTS_Experiment-9862; code). The measure is the steady-state\n    voltage over the last 100 ms of each step (a standard choice). The paper does not quantify\n    \"high\". Reproduced when the dataset holds nine such series and, at currents that differ by\n    less than 1 pA across series, the range of steady-state voltage across the series is larger\n    than the voltage change between neighbouring current steps of one series, so that the\n    voltage-current relations of different experiments overlap, as Fig. 4C shows. The range and\n    standard deviation at each current are reported.\n- id: fig4bd-lts-model-fit\n  statement: The LTS model reproduces the sub- and suprathreshold responses of the recorded LTS\n    cell to somatic current injection.\n  source: Results, Simulations of LTS Interneurons, paragraph 3; Figure 4B and D\n  quote: The model and the data show similar membrane responses during both subthreshold ( Fig. 4 B\n    ) and suprathreshold ( Fig. 4 D ) activation.\n  data: with_inputs\n  datasets:\n  - ebrains-5ge0-6mf\n  depends_on:\n  - fig4c-lts-subthreshold-variability\n  criterion: As fig2bc-dspn-model-fit, for the LTS model in data/cellspecs-var/lts at the Snudda\n    commit read and its recorded cell. Only one cell was modelled, so the population of the 2 SD\n    rule is (a) the repeated sweeps of that cell (the nine experiments of\n    fig4c-lts-subthreshold-variability for subthreshold steps), or (b) every LTS recording in the\n    dataset.\n- id: fig5b-chin-ih-sag\n  statement: The recorded ChIN shows a prominent Ih-mediated sag in its responses to\n    hyperpolarizing current steps.\n  source: Results, Simulation of ChINs, paragraph 2; Figure 5B\n  quote: which largely reproduces the biological counterpart (red trace) with a prominent I h\n    current characteristic of ChINs\n  datasets:\n  - ebrains-3nts-q0b\n  criterion: The cell is the ChIN the model was fitted to (e170614_cell6; code). Sag ratio is the\n    peak hyperpolarization minus the steady state (last 100 ms of the step), over the peak minus\n    the baseline, at the largest hyperpolarizing step (a standard measure; the paper gives none).\n    The paper does not quantify \"prominent\". Open, with two readings, both run, reproduced when\n    (a) the sag ratio exceeds 0.1, or (b) the peak lies below the steady state by more than two\n    standard deviations of the steady-state voltage. The sag ratio at each hyperpolarizing step is\n    reported.\n- id: fig5bd-chin-model-fit\n  statement: The ChIN model reproduces the subthreshold responses (with Ih) and the spiking\n    responses to suprathreshold current steps of the recorded ChIN.\n  source: Results, Simulation of ChINs, paragraph 2; Figure 5B and D\n  quote: The spiking responses produced by suprathreshold current steps in both the experimental\n    and the simulated cells are similar ( Fig. 5 D ).\n  data: with_inputs\n  datasets:\n  - ebrains-3nts-q0b\n  criterion: As fig2bc-dspn-model-fit, for the ChIN model in data/cellspecs-var/chin at the Snudda\n    commit read and its recorded cell e170614_cell6, with the population of the 2 SD rule (a) the\n    repeated sweeps of that cell or (b) every ChIN recording in the dataset. The sag ratio of\n    fig5b-chin-ih-sag is added to the features.\n- id: fig9a-cortical-depressing-thalamic-facilitating\n  statement: Cortical inputs to dSPNs (ipsilateral and contralateral M1, S1) are depressing during\n    20 Hz trains, while thalamic input to dSPNs is facilitating.\n  source: Results, Properties of the Dynamic Models of Intra- and Extrastriatal Synapses,\n    paragraph 2; Figure 9A\n  quote: Whereas the afferent input to dSPNs from several sources are depressing, including the\n    contralateral M1, they are facilitating from thalamus and other dSPNs.\n  datasets:\n  - ebrains-487v-4aq\n  criterion: Tested on the recordings, data type GBZ_CC_H20 (gabazine, current clamp, 20 Hz; code)\n    of the four input files. PSP amplitudes as the code computes them (opening comment). Fig. 9A\n    shows example traces, and the paper defines no index. Open, with two readings of the measure,\n    both run, (a) the second over the first PSP amplitude, or (b) the eighth over the first.\n    Open, with two readings of the cells, both run, (i) cells labelled as D1 or dSPN, or (ii) all\n    SPNs (the fitted parameter files pool them as \"MS\"). Per input source the median over cells of\n    the per-cell ratio is taken (the ratio of mean amplitudes as a variant). Reproduced when, under\n    a reading, the median ratio is below 1 for contralateral M1 and for at least one other cortical\n    source, and above 1 for thalamus; the paper's \"several sources\" allows either two or all three\n    cortical sources, and both are reported. The ratio for each source and cell type is reported.\n- id: fig9b-dspn-dspn-facilitating\n  statement: Synaptic input from other dSPNs to dSPNs is facilitating, in the surrogate data drawn\n    from Planert et al. and in the fitted model.\n  source: Results, Properties of the Dynamic Models of Intra- and Extrastriatal Synapses,\n    paragraph 2; Figure 9B\n  quote: Whereas the afferent input to dSPNs from several sources are depressing, including the\n    contralateral M1, they are facilitating from thalamus and other dSPNs.\n  data: elsewhere\n  where: Planert et al. 2010 (paper ref. 43, SI ref. 20), Table 1, as used in GitHub\n    Hjorthmedh/Snudda at commit ff6e2bad22af4122c1190b450a0ba4104f439c3a\n    (snudda/SynapticFitting/Planert2010.py, data/synapses/v2/PlanertFitting-DD-tmgaba-fit.json)\n  criterion: Surrogate peak sequences are generated as the SI describes (Synaptic dynamics) and the\n    code implements (Planert2010.py, Planert2010part2.py), and the fitted Tsodyks-Markram model in\n    PlanertFitting-DD-tmgaba-fit.json is run on the eight-pulse 20 Hz protocol. Reproduced when\n    the second over first peak (reading a) or the eighth over first peak (reading b) exceeds 1 in\n    both the surrogate data and the model.\n- id: figs8-input-models-match-data\n  statement: The fitted Tsodyks-Markram models of cortical and thalamic synapses match the\n    short-term dynamics recorded in each striatal cell type (SPN, FS, LTS, ChIN).\n  source: Results, Properties of the Dynamic Models of Intra- and Extrastriatal Synapses,\n    paragraph 2; SI Appendix, Fig. S8\n  quote: In conclusion, we have for each of the many types of synapses adapted the dynamic\n    properties to make the model synapse match its biological counterpart for each of the many\n    input synapses.\n  data: with_inputs\n  datasets:\n  - ebrains-487v-4aq\n  depends_on:\n  - fig9a-cortical-depressing-thalamic-facilitating\n  criterion: The fitted parameters are those in data/synapses/v2 (*-parameters-MS, -FS, -LTS,\n    -CHAT.json) at the Snudda commit read, run with the code's single-compartment model\n    (RunLittleSynapseRun.py) for each recorded cell, with the cell's membrane time constant and\n    input resistance from the 2 ms hyperpolarizing pulse (SI, Synaptic dynamics). PSP amplitudes as\n    the code computes them, on the recording and on the model trace. The paper gives no tolerance\n    for \"match\". Reproduced when, for every source and target cell type in Fig. S8, the median over\n    cells of the model's second over first and eighth over first amplitude ratios falls on the same\n    side of 1 as the recordings'; the code's error (absolute amplitude differences, first and last\n    weighted three times) and the median relative amplitude error are reported.\n- id: fig3c-fs-model-fit\n  statement: The four FS models reproduce the subthreshold voltage-current and suprathreshold\n    frequency-current responses of the four recorded parvalbumin-positive cells.\n  source: Results, Simulation of FS Interneurons, paragraph 2; Figure 3B and C\n  quote: Fig. 3 C , Left shows the subthreshold current–voltage response for four experimental\n    neurons (red traces) and the corresponding data for the model neurons, which are very close to\n    each other.\n  data: elsewhere\n  where: EBRAINS doi:10.25493/E883-NFA (FS recordings and models), with the FS models in GitHub\n    Hjorthmedh/Snudda at commit ff6e2bad22af4122c1190b450a0ba4104f439c3a (data/cellspecs-var/fs)\n  expected:\n  - quantity: recorded and modelled FS cells\n    value: 4\n    tolerance: 0\n  criterion: As fig2bc-dspn-model-fit, for the four FS models (e160628_FS2, e161024_FS16,\n    e161205_FS1, e180418_FS5; code) and their recordings, with 1 s steps in 40 pA increments\n    (Figure 3B legend).\n- id: figs2-terminal-branches-80-percent\n  statement: Terminal dendritic branches make up about 80% of the total dendritic length of SPNs.\n  source: Results, Simulations of Striatal Projection Neurons, paragraph 2; SI Appendix, Fig. S2D\n  quote: The terminal branches of the dendrites represent 80% of the dendritic length\n  data: elsewhere\n  where: NeuroMorpho.Org SPN reconstructions (n = 499, SI Appendix Fig. S2C); the paper gives no\n    list of the reconstructions\n  expected:\n  - quantity: terminal branches, percent of total dendritic length\n    value: 80\n    tolerance: 8\n    unit: percent\n  criterion: Per reconstruction, the length of sections of topological degree 1 (Strahler order as\n    defined in the Fig. S2 legend) over total dendritic length, averaged over the 499 SPN\n    reconstructions.\n- id: fig2d-spn-plateau-potentials\n  statement: Clustered sequential synaptic input to distal dendrites (90 to 120 um from the soma)\n    triggers NMDA-dependent plateau potentials at the soma in the dSPN models as in experiments,\n    and iSPN models share this ability.\n  source: Results, Simulations of Striatal Projection Neurons, paragraphs 2 and 3; Figure 2D; SI\n    Appendix, Fig. S3D\n  quote: In Fig. 2 D , a dendritic plateau potential is produced by clustered synaptic inputs to the\n    distal dendrites (90- to 120-μm somatic distance) leading to an activation of the\n    voltage-dependent NMDA receptors that provide the long-lasting response in model neurons as in\n    experiments ( 18 ).\n  data: elsewhere\n  where: GitHub Hjorthmedh/Snudda at commit ff6e2bad22af4122c1190b450a0ba4104f439c3a (SPN models);\n    experimental plateaus digitized from Du et al. 2017 (paper ref. 18)\n  criterion: Protocol from the SI (Optimization, SPN), 16 glutamatergic synapses at 90 to 120 um\n    activated sequentially 1 ms apart, NMDA maximal conductance 1880 pS (dSPN) or 1400 pS (iSPN),\n    AMPA to NMDA ratio 1 to 5, a constant somatic current holding about -75 mV. Open, with two\n    readings, both run, reproduced when (a) the models' mean plateau midpoint (half duration, half\n    amplitude; Figure 2D legend) lies within the spread of the experimental midpoints of Du et al.,\n    or (b) the somatic depolarization is long-lasting and is abolished when the NMDA conductance is\n    set to zero, in every dSPN and iSPN model.\n- id: fig2e-bap-calcium-falloff\n  statement: Calcium entry from a backpropagating action potential falls off within about 100 um of\n    the soma in dSPN models as in experiments, and decays more slowly with distance in iSPNs than in\n    dSPNs.\n  source: Results, Simulations of Striatal Projection Neurons, paragraphs 2 and 3; Figure 2E; SI\n    Appendix, Fig. S3E\n  quote: it falls off within ∼100 μm from the soma in both the experimental and the simulated cell\n    ... Backpropagating action potentials elicit a transient influx of calcium which decays\n    noticeably more slowly with distance from the soma in the dendrites of the iSPNs than in dSPNs\n  data: elsewhere\n  where: GitHub Hjorthmedh/Snudda at commit ff6e2bad22af4122c1190b450a0ba4104f439c3a (SPN models);\n    experimental data from Day et al. 2008 (paper ref. 41)\n  criterion: Protocol from the SI (Optimization, SPN), one action potential triggered by a 2 ms\n    somatic current (2.5 nA for dSPN, 2.0 nA for iSPN per the Fig. S3 legend), dendritic calcium\n    normalized to the response at 30 to 40 um (dSPN) or 40 to 50 um (iSPN), more proximal points\n    discarded, and an exponential fitted against somatic distance. Open, with two readings of\n    \"falls off within 100 um\", both run, (a) the fitted normalized response at 100 um is below\n    0.5, or (b) the fitted length constant is below 100 um. Reproduced when this holds for the dSPN\n    models and the mean iSPN length constant exceeds the mean dSPN length constant.\n- id: fig5ce-chin-rebound-pause\n  statement: The ChIN model fires spontaneously, shows postinhibitory rebound spiking after\n    hyperpolarizing current, and pauses after a depolarizing current pulse during activity.\n  source: Results, Simulation of ChINs, paragraph 2; Figure 5C and E; SI Appendix, Optimization,\n    ChIN\n  quote: Additionally, the model also reproduces other behaviors like postinhibitory rebound\n    spiking, illustrated in the simulated cell in Fig. 5 C , as well as the pause response ( Fig. 5\n    E ) reported in several experiments as noted above.\n  data: elsewhere\n  where: GitHub Hjorthmedh/Snudda at commit ff6e2bad22af4122c1190b450a0ba4104f439c3a\n    (data/cellspecs-var/chin)\n  criterion: Pause protocol from the Figure 5E legend, 100 pA for 300 ms during spontaneous\n    activity. The hyperpolarizing amplitude and duration of Fig. 5C are not given; the largest\n    hyperpolarizing step of the recorded protocol is used (open). Reproduced when the model fires\n    with no injected current, fires at a higher rate in the 300 ms after the end of the\n    hyperpolarizing step than before it, and has an interspike interval after the depolarizing\n    pulse longer than its mean spontaneous interval.\n- id: fig6-dopamine-modulation\n  statement: Simulated dopamine increases the excitability of dSPN and FS models, decreases that of\n    iSPN models, increases the time to spike of ChIN models after a burst-pause protocol, and\n    depolarizes LTS models, in line with experiments.\n  source: Results, Dopaminergic Modulation of SPNs, FSs, LTSs, and ChINs; Figure 6A and B; SI\n    Appendix, Dopamine modulation of ion channels and receptors\n  quote: Fig. 6 A shows the increased activity of dSPNs and FSs when dopamine is applied (gray\n    trace) and the opposite effect with decreased activity for iSPNs and ChINs.\n  data: elsewhere\n  where: GitHub Hjorthmedh/Snudda at commit ff6e2bad22af4122c1190b450a0ba4104f439c3a (models and\n    modulation.json files in data/cellspecs-var)\n  criterion: Static modulation with the accepted factor sets in modulation.json (SI). dSPN, iSPN\n    and FS, spike counts for step depolarizing currents, four protocols per model and four models\n    per type (Figure 6 legend). ChIN, time to spike after 800 ms of 50 pA (SI). LTS, membrane\n    potential and spiking under a constant -16.5 pA (about -60 mV) with transient dopamine (SI).\n    Reproduced when the mean spike count rises with dopamine for dSPN and FS and falls for iSPN, the\n    ChIN time to spike increases, and the LTS depolarizes; the relative activity is compared with\n    the experimental values of refs. 42 and 110 as a variant. The step amplitudes are not given\n    (open); the models' optimization step protocols are used.\n- id: fig8a-connection-probabilities-match\n  statement: After pruning, the model's pairwise connection probabilities onto dSPNs, iSPNs, FS,\n    LTS and ChINs as a function of distance match the experimental connection probabilities\n    within their Wilson score intervals.\n  source: Results, Distributing Cells and Predicting Intrastriatal Synapse Statistics, paragraphs 7\n    and 8; Figure 8A; SI Appendix, Figs. S4A to S7A\n  quote: All these steps are probability based, and together they allow the pairwise connection\n    probability as shown in Fig. 8 A\n  data: elsewhere\n  where: GitHub Hjorthmedh/Snudda at commit ff6e2bad22af4122c1190b450a0ba4104f439c3a; experimental\n    probabilities from refs. 43, 81, 112, 80 and SI refs. 32, 45 to 48\n  criterion: Network of a 1 mm3 cube with 80,500 neurons, pruning parameters of Table S11,\n    probabilities computed for about 10 million pairs with the presynaptic neuron in the center\n    and binned by distance (SI, Analyzing the network connectivity). The experimental values the\n    text gives are dSPN-dSPN 26%, dSPN-iSPN 6%, iSPN-dSPN 36%, iSPN-iSPN 28% within 50 um (ref.\n    81); dSPN-dSPN 7%, dSPN-iSPN 4.5%, iSPN-iSPN 23%, iSPN-dSPN 13% within 100 um (ref. 43);\n    FS-dSPN 89%, FS-iSPN 67% within 100 um (ref. 43); FS-LTS 2 of 12 pairs (SI ref. 32); ChIN\n    from SPN about 0.7% (Fig. S7A). Reproduced when the model's probability over each experimental\n    distance range lies within the 95% Wilson score interval of the experimental proportion, with\n    the pair counts taken from the cited papers; partly reproduced when this holds for most pairs.\n    The LTS-dSPN probability was tuned up to match ref. 90 (Results, paragraph 8) and is reported\n    apart.\n- id: fig7-chin-spn-probability-estimate\n  statement: From the finding that 75% of nearby ChINs respond when about 10% of SPNs are\n    activated, with about 2000 SPNs in range of each ChIN, the SPN to ChIN connection probability is\n    estimated at about 0.7%.\n  source: SI Appendix, Fig. S7A legend\n  quote: we have (1-p)200 = 0.25, i.e. an estimated connection probability of around 0.7%\n  data: elsewhere\n  where: Chuhma et al. 2011 (SI ref. 31), as summarized in the Fig. S7 legend\n  expected:\n  - quantity: SPN to ChIN connection probability\n    value: 0.7\n    tolerance: 0.07\n    unit: percent\n  criterion: Solve (1 - p) to the power 200 = 0.25 for p.\n- id: fig10-network-6-46-million-synapses\n  statement: The 10,000-neuron network simulated in Figure 10 holds 6.46 million synapses after\n    pruning.\n  source: Results, Simulation of the Striatal Microcircuit, paragraph 1\n  quote: with altogether 10,000 neurons, representing dSPNs, iSPNs, FSs, LTSs, and ChINs in\n    proportion ... (after pruning 6.46 million synapses)\n  data: elsewhere\n  where: GitHub Hjorthmedh/Snudda at commit ff6e2bad22af4122c1190b450a0ba4104f439c3a\n  expected:\n  - quantity: synapses after pruning\n    value: 6460000\n    tolerance: 646000\n  criterion: A 10,000-neuron striatal network built with snudda init, detect and prune at the commit\n    read, cell proportions 47.5% dSPN, 47.5% iSPN, 1.3% FS, 1.1% ChIN, 0.8% LTS. The random seed is\n    not given (a standard choice is used; it cannot change the count beyond the tolerance).\n- id: fig10-dopamine-network-response\n  statement: In the network simulation, a dopamine signal further activates dSPNs and FS\n    interneurons and inhibits iSPNs, ChINs and LTS interneurons, and ChINs fire more at the end of\n    the dopamine signal (postinhibitory rebound).\n  source: Results, Simulation of the Striatal Microcircuit, paragraph 1; Figure 10A and B\n  quote: During this signal, the dSPN and FS populations expressing D1R were further activated,\n    while iSPNs and ChINs that express D2Rs were inhibited, as were LTSs. ChINs marked the end of\n    the dopamine signal with increased activity (postinhibitory rebound).\n  data: elsewhere\n  where: GitHub Hjorthmedh/Snudda at commit ff6e2bad22af4122c1190b450a0ba4104f439c3a\n  depends_on:\n  - fig10-network-6-46-million-synapses\n  criterion: Network of fig10-network-6-46-million-synapses; baseline cortical input 1 to 5 Hz and\n    thalamic 1 to 2 Hz (SI, Simulating the microcircuit), a cortical command to all types except\n    ChINs, and transient dopamine modulation with maximal effects set to 50% (SI). The timing and\n    rates of the command and dopamine signals are not given (open); the input configuration in the\n    repository is used. Population firing rate in the dopamine window is compared with (a) the\n    equal-length window just before dopamine onset, and (b) the same window of a run without\n    dopamine. Reproduced when, under a reading, the rate rises for dSPN and FS and falls for iSPN,\n    ChIN and LTS, and the ChIN rate in the window after dopamine ends exceeds that in the dopamine\n    window.\n- id: si-network-rates-similar-in-vivo\n  statement: With baseline cortical input at 1 to 5 Hz and thalamic input at 1 to 2 Hz, the\n    average firing of SPNs, FS interneurons and ChINs in the simulated microcircuit is similar to\n    rates recorded in vivo.\n  source: SI Appendix, Materials and Methods, Simulating the microcircuit\n  quote: When simulated with these values for the cortical and thalamic inputs, the average activity\n    of SPN, FS and ChIN in our striatal microcircuit simulation was similar to frequencies recorded\n    in vivo (39).\n  data: elsewhere\n  where: GitHub Hjorthmedh/Snudda at commit ff6e2bad22af4122c1190b450a0ba4104f439c3a; in vivo rates\n    from Bakhurin et al. 2016 (SI ref. 39)\n  depends_on:\n  - fig10-network-6-46-million-synapses\n  criterion: The paper gives neither the simulated rates nor a tolerance. Open, with two readings,\n    both run, the mean rate of each type in the baseline period lies (a) within the range of rates\n    reported for that type in SI ref. 39, or (b) within a factor of two of the mean reported there.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/Snudda/snudda/SynapticFitting && grep -n "RunLittleSynapseRun\|import" OptimiseSynapses.py | head; head -20 RunLittleSynapseRun.py
```

```
1:import os
2:import re
3:import numpy as np
4:import h5py
5:import scipy
6:import scipy.optimize
7:import matplotlib.pyplot as plt
8:import matplotlib
9:import neuron
10:import json
import neuron
import numpy as np

# Plot all sections
# [neuron.h.psection(x) for x in neuron.h.allsec()]

##############################################################################

class RunLittleSynapseRun(object):
  
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Snudda/snudda/SynapticFitting && grep -n "RunLittleSynapseRun" *.py | head
```

```
OptimiseSynapses.py:16:from RunLittleSynapseRun import RunLittleSynapseRun
OptimiseSynapses.py:336:        plotModel = RunLittleSynapseRun(stimTimes=tStim,
OptimiseSynapses.py:531:    self.rsrDeltaModel = RunLittleSynapseRun(stimTimes=np.array([]),
OptimiseSynapses.py:917:    self.rsrSynapseModel = RunLittleSynapseRun(stimTimes=tStim,
OptimiseSynapses.py:1810:      from RunLittleSynapseRun import RunLittleSynapseRun
OptimiseSynapsesPlanert.py:203:      from RunLittleSynapseRun import RunLittleSynapseRun
Planert2010part2.py:10:from RunLittleSynapseRun import RunLittleSynapseRun
Planert2010part2.py:423:    self.rsrSynapseModel = RunLittleSynapseRun(stimTimes=tStim,
RunLittleSynapseRun.py:9:class RunLittleSynapseRun(object):
RunLittleSynapseRun.py:386:  rlsr = RunLittleSynapseRun(stimTimes,synapseType="glut")
Shell cwd was reset to
```

**Agent**

Good. Fixing paragraph numbers and an id, then running the checker.

**Agent calls Bash**

```bash
python3 - <<'EOF'
p='claims/hjorth-2020.yaml'
s=open(p).read()
s=s.replace("Predicting Intrastriatal Synapse Statistics, paragraphs 7\n    and 8;","Predicting Intrastriatal Synapse Statistics, paragraphs 9\n    and 10;")
s=s.replace("(Results, paragraph 8)","(Results, same section, paragraph 10)")
s=s.replace("fig7-chin-spn-probability-estimate","figs7-chin-spn-probability-estimate")
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/hjorth-2020.yaml paper/10.1073-pnas.2000671117.txt; python3 -c "
import yaml
d=yaml.safe_load(open('claims/hjorth-2020.yaml'))
def walk(x):
  if isinstance(x,dict):
    for v in x.values(): yield from walk(v)
  elif isinstance(x,list):
    for v in x: yield from walk(v)
  elif isinstance(x,str): yield x
print(len(d['claims']))
" ; grep -n "—\|rather" claims/hjorth-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'EOF'
p='claims/hjorth-2020.yaml'
s=open(p).read()
s=s.replace("ChINs marked the end of\n    the dopamine signal with increased activity","ChINs marked the end of\n    the dopaminergic signal with increased activity")
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/hjorth-2020.yaml paper/10.1073-pnas.2000671117.txt; grep -nE "^[^#]*[^ ]: [^ ].*: " claims/hjorth-2020.yaml | grep -v "^\s*#" | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -nE "^    [^-].*: " claims/hjorth-2020.yaml | head; grep -c "" claims/hjorth-2020.yaml
```

```
166:    value: 9
167:    tolerance: 0
291:    value: 4
292:    tolerance: 0
305:    value: 80
306:    tolerance: 8
307:    unit: percent
418:    value: 0.7
419:    tolerance: 0.07
420:    unit: percent
473
```

**Agent**

I wrote `claims/hjorth-2020.yaml` with 22 claims. The quote checker passes with no problems.

**Text read.** I read the version of record from Europe PMC (PMC7197017): the main text, figure legends and short Methods, plus the full SI Appendix extracted into the same `.txt` (Methods, Figs. S1–S9 legends, Tables S1–S11). The main-text reference list is not in the extraction, so the claims cite references by number. I did not open the PDF.

**Code read.** Hjorthmedh/Snudda at commit ff6e2bad (30 April 2020, the last commit before publication). It settles three things the Methods leave open:
- how PSP amplitudes are measured: pulse timing, peak windows, and the baseline taken from the exponential decay of the previous PSP;
- which recorded cells each model was fitted to: dSPN e150602_c1, e150917_c6/c9/c10; iSPN e150908_c4, e150917_c11, e151123_c1, e160118_c10; ChIN e170614_cell6; LTS Experiment-9862;
- the input file names and data type for the 487V-4AQ recordings.

**Claims.** All 22 have quotes. None have statistics, because the paper reports no tests. Four have expected values: 9 LTS experiments, 4 FS cells, terminal branches at 80% of dendritic length, and the 0.7% SPN-to-ChIN connection estimate. The network's 6.46 million synapses is a fifth expected value. All the others are judged by a criterion.
- **Tested on the recordings alone (5):**
  - iSPNs have a lower rheobase than dSPNs (MZE0-BH5);
  - the LTS has high input resistance and a large time constant;
  - nine experiments on one LTS cell show high subthreshold variability (5GE0-6MF);
  - the ChIN shows a prominent Ih sag (3NTS-Q0B);
  - cortical inputs are depressing and thalamic input is facilitating (487V-4AQ).
- **Recordings plus the Snudda models (6, `with_inputs`):** model fits for dSPN, iSPN, LTS and ChIN, and the synaptic model fits in Fig. S8.
- **Model or literature data only (11, `elsewhere`):** FS fits, dendritic plateaus, calcium falloff from backpropagating spikes, ChIN rebound and pause, dopamine modulation, connection probabilities, the 0.7% estimate, the 6.46 million synapses, the dopamine response of the network, in vivo rates, and dSPN-to-dSPN facilitation.

**Details the paper leaves open, with the readings named in each criterion:**
- **Facilitation and depression:** measured as 2nd/1st or 8th/1st PSP. "dSPN" means D1-labelled cells only, or all SPNs, since the fitted files pool them as "MS". "Several" cortical sources means two or all three.
- **The optimizer's 2 SD acceptance rule:** the population is either the repeated sweeps of one cell or all recorded cells of that type. The full feature list is not given.
- **Rheobase:** the step amplitude alone or with the holding current; computed on the four modelled cells or on every recording.
- **"High" input resistance and time constant:** compared with the SPNs, or with the SPNs and the ChIN.
- **"Prominent" sag:** a sag ratio above 0.1, or a sag larger than 2 SD of the steady-state voltage.
- **"High" LTS variability:** the voltage-current curves of the nine experiments overlap. This is the only reading I could fix.
- **Plateaus:** match the experimental midpoints, or are NMDA-dependent and long-lasting.
- **Calcium falloff:** the fitted value at 100 µm is below half, or the length constant is under 100 µm.
- **Fig. 10:** the dopamine window is compared with the window before it, or with a run without dopamine. The signal timings are not given.
- **"Similar" to in vivo rates:** within the reported range, or within a factor of two.
- **Not fixed by anything:** whether M1LH or M1RH is the ipsilateral input, and the hyperpolarizing step used for the rebound in Fig. 5C.

**Missing from the paper.**
- **Feature extraction code:** the single-cell optimization setup (BluePyOpt and eFEL feature definitions and protocols) is not in the linked code.
- **Literature counts:** the per-pair counts for the Wilson intervals of the connection probabilities have to come from the cited papers.
- **NeuroMorpho list:** the 499 reconstructions used for Fig. S2 are not listed.
- **Unlisted deposits:** the paper names other EBRAINS deposits that are not listed as its datasets. These are the FS recordings and models (10.25493/E883-NFA) and the morphologies YP8N-HD2, 3FNQ-5KG, DVPH-RDE, 3EV4-TDG and ADRK-VJP. E883-NFA is needed for the FS fit claim.

## End of run

37 turns, 6 minutes, $2.63 at API prices, result: success.
