# jernigan-2026 · verifier-1 · run 52388965402

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | grep -v '/dev/null' | head -60; wc -c paper/* *.py *.y* *.json *.ipynb 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat jernigan-2026.yaml
```

```
<persisted-output>
Output too large (64.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/6436fd4b-c462-4b3a-9636-a362417de46c/tool-results/br8m42zej.txt

Preview (first 2KB):
# Claims for Jernigan et al. (2026), Cell, "Neural correlates of facial recognition in a social
# wasp", doi:10.1016/j.cell.2026.10.052, on dandiset 000578.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The accepted author manuscript as served by PubMed Central (PMC13795034, JATS
# flattened): Summary, Introduction, Results, Discussion, Limitations, STAR Methods, figure legends
# of Figures 1 to 6, the list of supplementary items and the Key Resources Table. Not supplied: the
# Cell supplement (Figures S1 to S12, Tables S1 to S3, Video S1) and Data S1 to S9, of which Data S9
# is the paper's R script for its statistics and figure panels. Supplied instead, and read: five
# tables of the bioRxiv preprint (doi:10.1101/2024.04.11.589095), stored as paper/...supp-media-1
# to -5.csv, which may differ from the Cell files. By their columns they are (1) per-unit
# selectivity indices, depth, neuropil and label for 794 stimulus set 1 units (the paper reports
# 785; 47 have front wasp SI > 0.33 and 35 are labelled Wasp_cell, as the paper reports); (2) the
# same for 311 stimulus set 2 units; (3) 472 units with stimulus set and tract, probably the ANOVA
# list of Data S3; (4) the per-cell face against body F-tests of Table S2 for 35 wasp cells; (5)
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat wasp.py
```

```
"""Loading and measures for Jernigan et al. (2026) on dandiset 000578.

Streams the NWB files of the pinned version with remfile and h5py, and reads
only the stimulus table and the units' spike times (the raw voltage traces and
the stimulus videos are not read).

Where the parameters come from:
- Total response window 0 to 1080 ms after onset: STAR Methods, "Stimulus
  category selectivity" and "Quantification and Statistical Analyses".
- Selectivity index (SI): STAR Methods, "Stimulus category selectivity". The
  handling of front wasp, front silhouette and scramble follows the readings
  S(a), S(b), S(c) of the claims file.
- Net rate: STAR Methods, "Quantification and Statistical Analyses" (mean rate
  in the 40 ms before onset over the session, subtracted per trial).
- Peak window: chosen by hand per unit in the paper and not given; the readings
  P(b) (0 to 600 ms) and P(c) (200 ms centred on the peak of the mean front wasp
  PSTH in 10 ms bins within 0 to 600 ms) of the claims file.
- 10 ms bins for counting spikes: a standard choice that cannot change a result,
  as every window used is a whole number of 10 ms bins.
"""
[... 317 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I - <<'E' > $TMPDIR/nb.txt
import json
nb=json.load(open('reproduce_jernigan_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- OUT', o['output_type'])
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback') or ''
        print(''.join(t))
        if 'image/png' in o.get('data',{}): print('[PNG]')
E
wc $TMPDIR/nb.txt; head -c 45000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (44KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/6436fd4b-c462-4b3a-9636-a362417de46c/tool-results/bhq70b0b7.txt

Preview (first 2KB):
  1782  13867 104342 /tmp/claude-1001/nb.txt

##### [0] markdown
# Jernigan et al. (2026), "Neural correlates of facial recognition in a social wasp", on dandiset 000578

Paper: doi:10.1016/j.cell.2026.10.052 (Cell). Claims: `claims/jernigan-2026.yaml`, written from the
accepted author manuscript (PubMed Central), its STAR Methods and figure legends, and five tables of the
bioRxiv preprint (doi:10.1101/2024.04.11.589095), read from its public copy in PubMed Central (PMC11042187).
The Cell supplement (Figures S1 to S12, Tables S1 to S3, Data S1 to S9) was not available.

Dataset: DANDI:000578, version 0.261027.1550 (doi:10.48324/dandi.000578/0.261027.1550). The paper cites
the dandiset without a version (its Key Resources Table links the draft). 0.261027.1550 is the only
published version and the most recent; its release note says it changed only the funding information,
and the draft has the same 93 assets. It holds 31 NWB files, one per wasp, each with the raw 64-channel
recording, two analog sync channels, the stimulus images, a stimulus table and the spike-sorted units.
The files are streamed; only the stimulus tables and spike times are read.
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "jernigan-2026.yaml",
 "allow_large": true
}
```

```
1	# Claims for Jernigan et al. (2026), Cell, "Neural correlates of facial recognition in a social
2	# wasp", doi:10.1016/j.cell.2026.10.052, on dandiset 000578.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
4	# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
5	#
6	# Text read. The accepted author manuscript as served by PubMed Central (PMC13795034, JATS
7	# flattened): Summary, Introduction, Results, Discussion, Limitations, STAR Methods, figure legends
8	# of Figures 1 to 6, the list of supplementary items and the Key Resources Table. Not supplied: the
9	# Cell supplement (Figures S1 to S12, Tables S1 to S3, Video S1) and Data S1 to S9, of which Data S9
10	# is the paper's R script for its statistics and figure panels. Supplied instead, and read: five
11	# tables of the bioRxiv preprint (doi:10.1101/2024.04.11.589095), stored as paper/...supp-media-1
12	# to -5.csv, which may differ from the Cell files. By their columns they are (1) per-unit
13	# selectivity indices, depth, neuropil and label for 794 stimulus set 1 units (the paper reports
14	# 785; 47 have front wasp SI > 0.33 and 35 are labelled Wasp_cell, as the paper reports); (2) the
15	# same for 311 stimulus set 2 units; (3) 472 units with stimulus set and tract, probably the ANOVA
16	# list of Data S3; (4) the per-cell face against body F-tests of Table S2 for 35 wasp cells; (5)
17	# recording metadata of Table S1 for 28 wasps (stimulus sets 1 to 3; the stimulus set 4 wasps are
18	# missing). No PDF was supplied and no figure was read; no number below is read from a figure.
19	#
20	# Code read. None. The paper links no repository; its code is Data S9, not supplied. Two details
[... 1051 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "allow_large": true
}
```

```
1	
2	##### [0] markdown
3	# Jernigan et al. (2026), "Neural correlates of facial recognition in a social wasp", on dandiset 000578
4	
5	Paper: doi:10.1016/j.cell.2026.10.052 (Cell). Claims: `claims/jernigan-2026.yaml`, written from the
6	accepted author manuscript (PubMed Central), its STAR Methods and figure legends, and five tables of the
7	bioRxiv preprint (doi:10.1101/2024.04.11.589095), read from its public copy in PubMed Central (PMC11042187).
8	The Cell supplement (Figures S1 to S12, Tables S1 to S3, Data S1 to S9) was not available.
9	
10	Dataset: DANDI:000578, version 0.261027.1550 (doi:10.48324/dandi.000578/0.261027.1550). The paper cites
11	the dandiset without a version (its Key Resources Table links the draft). 0.261027.1550 is the only
12	published version and the most recent; its release note says it changed only the funding information,
13	and the draft has the same 93 assets. It holds 31 NWB files, one per wasp, each with the raw 64-channel
14	recording, two analog sync channels, the stimulus images, a stimulus table and the spike-sorted units.
15	The files are streamed; only the stimulus tables and spike times are read.
16	
17	This is a repeat attempt, made blind to the earlier ones.
18	
19	The claims on stimulus sets 1 and 2 are tested through the preprint's per-unit tables, which name the
20	visually responsive units and their neuropil; the dandiset itself marks neither. The claims that need the
[... 1763 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n -i -E "STAR|Potential for wasp cell|Quantification" *.txt | cut -c1-150 | head -40; wc -l *.txt; for i in 1 2 3 4 5; do echo == $i; head -4 *media-$i.csv; done
```

```
25:Using large scale multi-channel extracellular electrophysiological recordings ( Figure 1B ), we identified over 100 units (single neurons or cells,
27:We identified wasp selective units using selectivity indices following prior studies 36 ( Figure 2A , see STAR Methods for additional discussion on
51:All units that were co-selective for front wasps and scrambles were also strongly selective to the front-facing silhouettes, indicating that they d
59:Wasp cells showed greater variation in response to facial pattern than body shape. This is especially notable as the face covered a relatively smal
63:We found that wasp cell population activity was significantly influenced by facial pattern variation. Wasp cell population activity significantly d
67:Identity encoding responses of wasp cells appeared to also be limited to the population identified in the lateral protocerebrum. When we conducted 
69:To further explore what aspects of facial features individual wasp cells may be attending to, we designed a new stimulus set with 42 unique faces m
105:## STAR Methods
191:## Quantification and Statistical Analyses
217:## Potential for wasp cell information content encoding across stimuli and stimuli components
261:Data S4. PCA summary of face phenotype PCA analysis for wasp face stimuli used in stimulus set 1, related to Figure 5 and STAR Methods .
263:Data S4. PCA summary of face phenotype PCA analysis for wasp face stimuli used in stimulus set 1, related to Figure 5 and STAR Methods .
265:Data S5. Square matrix of face phenotype distances for wasp face stimuli used in stimulus set 1, related to Figure 5 and STAR Methods .
267:Data S5. Square matrix of face phenotype distances for wasp face stimuli used in stimulus set 1, related to Figure 5 and STAR Methods .
273:Data S7. Front wasp color pixel area for front wasp stimuli shown in stimulus set 1, related to Figure 6 and STAR Methods .
275:Data S7. Front wasp color pixel area for front wasp stimuli shown in stimulus set 1,
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I - <<'E'
import re
t=open('paper/10.1016-j.cell.2026.10.052.txt').read()
i=[m.start() for m in re.finditer('Quantification and Statistical|QUANTIFICATION',t)]
print(len(t),i)
j=t.find('Method details'); print(j)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '105,135p;160,256p' *.txt
```

```
<persisted-output>
Output too large (36.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/6436fd4b-c462-4b3a-9636-a362417de46c/tool-results/brpiqxbae.txt

Preview (first 2KB):
## STAR Methods

## Experimental Model and Study Participant details

Polistes fuscatus wasps were wild caught from Ithaca, NY, USA.

## Animal care and housing

Wasps were provided ad libitum sugar and water, and housed under a 12/12 light/dark cycle. They were housed socially and received blue, green, and violet colored paper for visual enrichment.

## Method Details

## Stimulus generation

Digital images of 16 natural objects including flowers, wasp nests, and barns were obtained from Wikimedia commons and personal photographs. Digital images of 16 cars, 16 front-facing views of non-wasp arthropods, and 16 side-views of Polistes wasps were obtained from Wikimedia commons. We also created 16 solid wasp colored geometric shape stimuli that matched the three primary colors used in wasp facial patterns: yellow, brown, and black in Adobe Illustrator and then moved them to Adobe Photoshop where they were resized to match other stimuli. These images had their backgrounds manually removed in Adobe Photoshop (CC21), centered, and exported as a PNG to 504 by 324 pixel size at 72 dpi with a 50% grey background.

[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '20,104p' *.txt
```

```
<persisted-output>
Output too large (35.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/6436fd4b-c462-4b3a-9636-a362417de46c/tool-results/b3p088fbi.txt

Preview (first 2KB):
## Results

## Neurons selective for forward-facing wasp images are enriched in the lateral protocerebrum

Using large scale multi-channel extracellular electrophysiological recordings ( Figure 1B ), we identified over 100 units (single neurons or cells, spikes sorted via kilosort 34 , see STAR Methods ) that selectively responded to front-facing conspecific wasp images. These units were identified from a total of 1616 visually responsive units recorded across 31 reproductive female P. fuscatus using 4 different image stimulus sets, indicating that wasp selective neurons are a robust feature of paper wasp visual circuits ( Figures 1 & 2 , Tables S1 , Data S1 ). The raster plots in Figure 1 ( Figures 1D – F , S1 – S2 ) show example visually responsive units with elevated firing rates towards front-facing wasp images. Following studies on face cell selectivity in primates 35 , we compared responses of neurons towards front-facing conspecifics with a range of other natural and artificial stimulus categories including: natural objects, cars, geometric shapes, non-wasp arthropods, and side-view images of wasps ( Figure 1C ). Each stimulus category contained multiple unique images presented against a 50% grey background with a standardized minor looming motion that mimicked the natural movement of wasps during social interactions (see STAR Methods for additional details).

...
</persisted-output>
```

**Agent**

I've read the notebook, helper module and claims file; next I'm checking the paper's Methods and Results text.

**Agent calls Bash**

```bash
sed -n '105,204p' paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '205,256p' paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '24,68p' paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*media-4.csv; grep -n -A2 "Figure 4\.\|Figure 5\.\|^( A ) Response\|Table S" paper/*.txt | cut -c1-3000 | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; cat > $TMPDIR/a.py <<'E'
import pandas as pd,numpy as np,glob
from scipy import stats
g=lambda n:pd.read_csv(glob.glob(f'paper/*media-{n}.csv')[0])
m1,m2,m3,m4,m5=[g(i) for i in range(1,6)]
print(m3.groupby(['Stimulus.set','tract','overlap']).size())
s3=m3[m3['Stimulus.set']==3]; print(s3.groupby('waspID').size()); print(s3[s3.overlap==True].to_string())
print(m5[['Wasp label','WaspID','Stimulus set','tract','ExperimentID','Electrode type']].to_string())
print(m2.label.value_counts()); 
print(pd.crosstab(m2.label,[m2.wasp_pic_index>.33,m2.wasp_pattern_index>.33]))
for nm,d in (('label26',m2[m2.label=='Wasp_cell']),('pic38',m2[m2.wasp_pic_index>.33]),('pat',m2[m2.wasp_pattern_index>.33])):
    print(nm,len(d),'pic~scr',stats.pearsonr(d.wasp_pic_index,d.scramble_index),'pat~scr',stats.pearsonr(d.wasp_pattern_index,d.scramble_index),'pic~sil',stats.pearsonr(d.wasp_pic_index,d.wasp_front_sil_index), 'sil>.33',(d.wasp_front_sil_index>.33).sum(),'scr',(d.scramble_index>.33).sum())
w1=m1[m1.label=='Wasp_cell'][['front_wasp_index','scramble_index','front_sil_index']].set_axis(list('fsl'),axis=1)
for c in ('wasp_pic_index','wasp_pattern_index'):
    w2=m2[m2.label=='Wasp_cell'][[c,'scramble_index','wasp_front_sil_index']].set_axis(list('fsl'),axis=1)
    a=pd.concat([w1,w2]); print('pooled61',c,len(a),stats.pearsonr(a.f,a.s),stats.pearsonr(a.f,a.l),'sil',(a.l>.33).sum(),'scr',(a.s>.33).sum(),'both',((a.s>.33)&(a.l>.33)).sum())
print(m1.label.value_counts())
m1['date']=m1.CellID.str.rsplit('_',n=1).str[0]
print(m1.groupby(['tract','est_neuropil']).depth.describe().round(0).to_string())
for n,d,c in ((1,m1,'front_wasp_index'),(2,m2,'wasp_pic_index')):
    print(n,d.groupby('depth_bin').agg(n=(c,'size'),sel=(c,lambda x:(x>.33).sum())),d[d.label=='Wasp_cell'].groupby('depth_bin').size())
print(m1[m1.front_wasp_index>.33].groupby(['date','est_neuropil']).depth.describe().round(0).to_string())
print('front sil share',(m1.front_sil_index>.33).mean(), 'S2 F median',m4.F.median())
print('01Feb',(m1.date=='01Feb2023').sum())
E
python3 -I $TMPDIR/a.py
```

**Agent calls Bash**

```bash
python3 -I - <<'E'
import json,urllib.request as u
b="https://api.dandiarchive.org/api/dandisets/000578/versions/0.261027.1550/"
g=lambda x:json.load(u.urlopen(x,timeout=60))
m=g(b); print({k:m.get(k) for k in ('name','description','assetsSummary','relatedResource')})
n=b+"assets/?page_size=200"
A=[]
while n:
    j=g(n);A+=j['results'];n=j['next']
print(len(A))
for a in sorted(A,key=lambda a:a['path']): print(a['path'],round(a['size']/1e6,1))
E
```

Result: not kept, because it reads the paper's text.

```
{'name': 'Neural correlates of individual facial recognition in a social wasp', 'description': 'Raw electrophysiological dataset using 64-channel silicon probes and affiliated meta data: animal information, raw voltage data, stimulus set video and images, presentation order, and meta.', 'assetsSummary': {'species': [{'name': 'Polistes fuscatus', 'schemaKey': 'SpeciesType', 'identifier': 'http://purl.obolibrary.org/obo/NCBITaxon_30207'}], 'approach': [{'name': 'electrophysiological approach', 'schemaKey': 'ApproachType'}], 'schemaKey': 'AssetsSummary', 'dataStandard': [{'name': 'Neurodata Without Borders (NWB)', 'schemaKey': 'StandardsType', 'identifier': 'RRID:SCR_015242'}], 'numberOfBytes': 2019128490289, 'numberOfFiles': 93, 'numberOfSubjects': 31, 'variableMeasured': ['ElectricalSeries', 'Units', 'ElectrodeGroup'], 'measurementTechnique': [{'name': 'surgical technique', 'schemaKey': 'MeasurementTechniqueType'}, {'name': 'multi electrode extracellular electrophysiology recording technique', 'schemaKey': 'MeasurementTechniqueType'}, {'name': 'spike sorting technique', 'schemaKey': 'MeasurementTechniqueType'}]}, 'relatedResource': []}
93
sub-14-Aug-25/sub-14-Aug-25_ses-14-Aug-25_ecephys+image.nwb 87758.6
sub-14-Aug-25/sub-14-Aug-25_ses-14-Aug-25_ecephys+image/0b78fa50-c80e-47d4-92dd-c540d14f4707_external_file_0.mp4 397.8
sub-14-Aug-25/sub-14-Aug-25_ses-14-Aug-25_ecephys+image/5ceaca1e-c1ea-4624-a90f-0691cd27653d_external_file_0.mp4 397.8
sub-8-Aug-25/sub-8-Aug-25_ses-8-Aug-25_ecephys+image.nwb 88729.6
sub-8-Aug-25/sub-8-Aug-25_ses-8-Aug-25_ecephys+image/92efd298-3d88-4d8d-89f6-133f2f5982e2_external_file_0.mp4 359.0
sub-8-Aug-25/sub-8-Aug-25_ses-8-Aug-25_ecephys+image/c3a8152b-70c4-47b2-87dd-dadb180a8197_external_file_0.mp4 359.0
sub-CR36/sub-CR36_ses-CR36_ecephys+image.nwb 85718.2
sub-CR36/sub-CR36_ses-CR36_ecephys+image/33aaca45-9599-4c4e-8945-ae2af5571f97_external_file_0.mp4 349.4
sub-CR36/sub-CR36_ses-CR36_ecephys+image/88d256aa-4433-4e91-b0e0-000e4d33a3e6_extern
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -m venv v && v/bin/pip -q install pandas numpy scipy 2>&1 | tail -2; v/bin/python -I a.py
```

**Agent calls Bash**

```bash
python3 -I - <<'E'
import json,urllib.request as u
b="https://api.dandiarchive.org/api/dandisets/000578/versions/0.261027.1550/assets/"
g=lambda x:json.load(u.urlopen(x,timeout=60))
for p in ("sub-EXP3-0-Pfus-10/","sub-8-Aug-25/"):
    a=[x for x in g(b+"?page_size=50&path="+p)['results'] if x['path'].endswith('nwb')][0]
    m=g(b+a['asset_id']+"/"); print(json.dumps({k:v for k,v in m.items() if k not in('contentUrl','digest','access','@context')},indent=0)[:3500])
E
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
Stimulus.set  tract  overlap
1             OT_CB  False      112
                     True        66
              lat    False       39
                     True        28
              med    False       11
                     True         5
2             OT_CB  False       36
                     True       146
3             OT_CB  False       25
                     True         4
dtype: int64
waspID
10Oct2023_Pfus    9
18Oct2023_Pfus    4
23Oct2023_Pfus    5
25Oct2023_Pfus    6
30Oct2023_Pfus    5
[... 102 more lines not kept]
```

```
{
"id": "dandiasset:57fae9a0-6da6-4cf5-930e-b9042ab3b806",
"path": "sub-EXP3-0-Pfus-10/sub-EXP3-0-Pfus-10_ses-EXP3-0-Pfus-10_ecephys+image.nwb",
"approach": [
{
"name": "electrophysiological approach",
"schemaKey": "ApproachType"
}
],
"keywords": [
"Polistes fuscatus, paper wasp, social selectivity, extracellular electrophysiology"
],
"schemaKey": "Asset",
"identifier": "57fae9a0-6da6-4cf5-930e-b9042ab3b806",
"contentSize": 59059146968,
"publishedBy": {
"id": "urn:uuid:69d10e14-975a-4792-bb5b-d08521fa0026",
"name": "DANDI publish",
"endDate": "2026-10-27T15:50:52.253787+00:00",
"schemaKey": "PublishActivity",
[... 218 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > b.py <<'E'
import pandas as pd,numpy as np,glob,sys,types
from scipy import stats
for m in('h5py','remfile'): sys.modules[m]=types.ModuleType(m)
try: import requests
except ImportError: sys.modules['requests']=types.ModuleType('requests')
sys.path.insert(0,' import wasp
P='paper/'
g=lambda n:pd.read_csv(glob.glob(P+f'*media-{n}.csv')[0])
m1,m2,m4=g(1),g(2),g(4)
# helpers
rng=np.random.default_rng(0)
cats=np.array(['front_wasp']*30+['front_sil']*16+['scramble']*30+['car']*16+['shape']*16)
r=rng.poisson(5,(4,len(cats))).astype(float)
s=wasp.si_set(r,cats,['car','shape'],reading='a')
f=lambda c,i=0:r[i,cats==c].mean()
o=(f('car')+f('shape'))/2; print('SI fw',s.front_wasp[0],(f('front_wasp')-o)/(f('front_wasp')+o))
pool=r[0,np.isin(cats,wasp.TRIAD)].mean(); o=(f('shape')+pool)/2; print('SI car',s.car[0],(f('car')-o)/(f('car')+o))
p=m4['p-value']; print('bh maxdiff vs S2',np.abs(wasp.bh(p)-m4.padj).max(),'p from F',np.abs(2*stats.f.sf(m4.F,29,9)-p).max())
tr=[np.sort(rng.uniform(0,100,5000))]; on=np.arange(2,90,1.8); c=wasp.binned(tr,on)
print('bin check',all(c[0,i,wasp.bins_for(0,1.08)].sum()==((tr[0]>=t)&(tr[0]<t+1.08)).sum() for i,t in enumerate(on)))
# link null: match table units of one date to table units of OTHER dates (pool of size like files)
m1['date']=m1.CellID.str.rsplit('_',n=1).str[0]
cols=list(wasp.SET1_TABLE.values()); idc={c:c for c in cols}
fd=[];ld=[]
for d,t in m1.groupby('date'):
    o=m1[m1.date!=d].sample(300,random_state=1).reset_index(drop=True); t=t.reset_index(drop=True)
    row,dist=wasp.match_units(o,t,idc)
    fd+=list(np.abs(o.front_wasp_index.to_numpy()[row]-t.front_wasp_index)); ld+=list(dist)
fd,ld=np.array(fd),np.array(ld)
print('wrong-session link: fw within .05',(fd<=.05).mean(),' maxdiff<=.05',(ld<=.05).mean(),'<=.1',(ld<=.1).mean())
# depth by probe
for n,d in (('H8 (04/05,10 May)',m1[m1.date.isin(['05May2022','10May2022'])]),('H5 set1',m1[~m1.date.isin(['05May2022','10May2022'])])):
    print(n,'max',d.depth.max(),d.groupby('depth_bin').front_wasp_index.agg(n='size',sel=lambda x:(x>.33).sum()).T.to_string())
for n,d,c in((1,m1,'front_wasp_index'),(2,m2,'wasp_pic_index')):
    x=d[d[c]>.33]; print('set',n,'selective with depth>=400',(x.depth>=400).sum(),len(x))
# F expected under null of no face/body effect
F=[]
for _ in range(4000):
    x=rng.normal(size=(30,10)); F.append(x.mean(1).var(ddof=1)/x.mean(0).var(ddof=1))
F=np.array(F); print('null F median',np.median(F),'P(F>1)',(F>1).mean(),'frac p<.05',(2*stats.f.sf(F,29,9)<.05).mean(),'S2 median F',m4.F.median())
E
v/bin/python b.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -i "tumulty\|patternize\|depth\|tip of" paper/*.txt | cut -c1-260; sed -n '290,330p' paper/*.txt | grep -n -i "Figure [2345]\|peak\|depth\|variation" | cut -c1-1800
```

Result: not kept, because it reads the paper's text.

**Agent**

**Verifier report, round 1: jernigan-2026 on DANDI:000578 v0.261027.1550**

The conclusions were not fully stripped from the notebook. Cells 14 and 75 still state results, cell 72 states part of one, and cells 0 and 83 list the blocked claims. I saw them, but judged from the outputs.

My own checks used only the claims file, the paper, the five preprint tables, synthetic inputs and the archive API. I streamed no NWB data.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| data-s1-unit-link | partially_reproduced | By number, 80.0% / 74.9% of units are found, and 41.4% / 24.0% of those agree (cell 13). The criterion's "50 to 90% are matched or agree" is met on matching. The selectivity index (SI) link is a variant, not the criterion's link. |
| methods-unit-counts | partially_reproduced | Wasps are 17/3/7/4, 31 in all. Units are 785 and 311 for sets 1 and 2 (763 and 298 linked). Sets 3 and 4 cannot be counted (cell 17). |
| fig1-example-units | reproduced | Under the six-category reading, all 3 units have p < 0.05 with front wasp highest. For unit 270, 0/5 Tukey pairs differ (reported, not judged). |
| fig2a-positive-si | blocked (metadata_insufficient) | Needs all four sets. Sets 1+2 give 871/1061 above 0. |
| fig2a-selective-units | blocked (metadata_insufficient) | Same reason. Sets 1+2 give 83. |
| figs3b-little-overlap | blocked (metadata_insufficient) | Same reason. Sets 1+2 already give 3. |
| fig2a-other-categories-near-zero | reproduced, sets 1+2 only | Front wasp median is 0.071; the other five are -0.047 to -0.014, with 0 to 5 selective units each (cell 25). |
| fig2b-body-context-unit | reproduced | t = 14.03, df 29, p = 1.9e-14; 6.80 against 2.01 Hz. |
| figs4-body-context-population | partially_reproduced | The body effect is strong and in the right direction (F 1097 to 1454). Face F (0.66 to 0.78) and interaction F (1.34 to 1.64) are far outside tolerance. There are 20 units, against 55 implied. |
| fig2g-localization-set1 | reproduced | 45 selective, 33 CB, 11 MB under S(a), all within tolerance. See B2 on independence. |
| wasp-cell-count | partially_reproduced | Set 1 gives 33 (35 ± 3.5). Sets 3, 4 and the total are not countable. |
| figs5-tip-of-shank | partially_reproduced | The notebook takes the wrong end of the shank as the tip (B1). With large depth as the tip, set 1 holds in 200 µm bins on the H5 probes. In set 2 the peak is one bin short of the tip (21 against 5). |
| fig3c-silhouette-coselective | blocked (metadata_insufficient) | Needs all 77 cells. Sets 1+2 give 70/71. |
| fig3d-silhouette-si-correlation | reproduced, sets 1+2 only | r = 0.837 (lateral protocerebrum), 0.755 (all units), 0.648 (wasp cells); all p < 1e-8. |
| fig3c-side-silhouette-few | blocked (metadata_insufficient) | Set 1 gives 2/33. Set 2 side views are pooled in the files. |
| fig3c-front-only | blocked (metadata_insufficient) | Sets 1+2 give 1/71. |
| fig3c-scramble-coselective | blocked (metadata_insufficient) | Sets 1+2 give 37/71. |
| fig3c-silhouette-and-scramble | blocked (metadata_insufficient) | Sets 1+2 give 37/71. |
| scramble-coselective-also-silhouette | blocked (metadata_insufficient) | The testable part agrees: 0 exceptions among 37 cells in sets 1+2. |
| fig3e-scramble-si-correlation | reproduced, sets 1+2 only | All units r = 0.580; wasp cells r = 0.088, p = 0.47. Set 2 alone is significant (r = 0.407, p = 0.011), see B9. |
| fig4a-strongest-trial-colored | not_reproduced | 15, 16 and 12 of 33 under the three windows. Counting every tie as a win gives at most 22, against 27 to 33. |
| fig4a-variance-wasp-higher | not_reproduced | For unit 330, front wasp against silhouette gives p = 0.438. The three-way test, highest variance and highest trial hold. Only 8/33 cells show the population pattern. |
| fig4b-cv-wasp-vs-silhouette | partially_reproduced | Direction and p < 0.05 hold in all four readings. \|t\| is 5.4 to 11.3, against 3.309 ± 0.331. |
| figs3a-silhouette-selective-broad | partially_reproduced | The share is 17.7% or 29.5%, not 24 ± 2.4%. The spread across neuropils and the low side-silhouette and shape shares hold. |
| figs6b-scramble-lateral | partially_reproduced | Neither "similar" reading holds: 63.9% against 67.5 to 82.5%, and 8.2% against 11.7%. The shape part holds (2 against 23). |
| fig4c-scramble-not-size-color | reproduced | 1/33 significant uncorrected, 0 after correction. |
| fig4d-scramble-si-declines | partially_reproduced | Scramble SI is lower than both (p < 1e-8). After its peak, the scramble curve is below both in only 12 of 25 bins. Per-cell agreement is 4/33. |
| fig4f-scramble-u-shape | blocked (metadata_insufficient) | Set 4 wasp cells and unit 90 cannot be identified. |
| fig5c-face-variation-exceeds-body | not_reproduced | Face coefficient of variation (CV) is higher in 13/33 cells; t = -1.85, p = 0.073. |
| fig5b-ftest-face-vs-body | not_reproduced | 9 cells are significant, but only 1 with F > 1. Unit 206 has padj 0.87. |
| face-cv-subsampled | not_reproduced | Every t is negative, and 0% of 1000 draws pass. |
| si-positive-units-face-variation | not_reproduced | The population fits (235), but 69 units (29.4%) have body CV above face CV, against 5. |
| lmm-face-population | reproduced | P(b): F = 2.456, p ≈ 2e-5. No single cell is significant after correction. P(c) gives F = 2.278, just outside tolerance. See B10. |
| fig5d-idiosyncratic-preferences | reproduced | The top three cells have 3 distinct top faces, with maximum rho 0.29 / 0.40. The all-cells variant fails (maximum 0.75). |
| fig5e-neural-face-dimensionality | reproduced, conditional on B3 | Neural 10 PCs, face 9 PCs. |
| fig5f-mantel-neural-face | not_reproduced, conditional on B3 | R is -0.010 to 0.073, p ≥ 0.22. |
| figs9-mantel-single-wasps | not_reproduced, conditional on B3 | All p ≥ 0.12. Wasp 4 has 6 cells, outside 7 ± 0.7. |
| scramble-mantel-null | partially_reproduced, conditional on B3 | The null part holds (all p ≥ 0.17). No reading reproduces fig5f, so there is no correlation to "disappear". |
| mb-mantel-null | reproduced by the letter, uninformative | All p ≥ 0.12. The positive result it contrasts with is absent, and SI > 0.24 gives 20 units, not 26 ± 2.6. |
| lp-relaxed-cutoff-mantel | not_reproduced, conditional on B3 | 235 units: R 0.034 to 0.114, p ≥ 0.12. The relaxed cutoff also fails. |
| fig6-set3-face-discrimination | blocked (metadata_insufficient) | Set 3 wasp cells cannot be identified. |
| fig6-region-tuning-examples | blocked (metadata_insufficient) | Units 365, 254 and 51 cannot be mapped; wasp 6 ids stop at 320. |
| figs10-top-faces-across-bodies | blocked (metadata_insufficient) | As above. |
| set3-pigment-proportion-null | blocked (metadata_insufficient) | As above. |
| set4-pigment-location | blocked (metadata_insufficient) | Set 4 wasp cells cannot be identified. |

**Blocked claims, checked on the archive.** The version has 93 assets: 31 NWB files and 62 stimulus videos, with no unit table or sidecar file. The asset metadata of the two files I opened (wasp 6, wasp 31) has no unit or region information. The blocks therefore stand under the claims file's readings, with two qualifications:
- The six co-selectivity claims and the three count claims can be tested on sets 1 and 2, as cells 23 and 82 show.
- The raw voltage is archived, so main channel and depth could in principle be recomputed for sets 3 and 4. An exploratory selection by SI and depth is possible, but it would not be the paper's hand selection.

## B. Problems

1. **[affects a conclusion] Shank orientation is reversed (cell 35; also the claims file, figs5).**
   - Depth 0 is read as the tip. In the preprint table's central tract, mushroom body units average 169 µm and CB units 576 µm.
   - The probe enters through the mushroom bodies, so large depth is the tip.
   - The printed "False" for both sets tests the wrong end.
   - The notebook also says reading (b) cannot be made, but the table's `depth` column allows it.

2. **[does not affect a conclusion] The link acceptance rule is weak and partly circular (cell 13, `match_units`).**
   - A unit counts as linked if its front wasp SI alone is within 0.05. I matched table units to units from other sessions, and about 70% passed that rule.
   - The link itself looks real: the median largest difference over all indices is 0.011, and face CV matches Table S2 in 26/33 cells.
   - Some links are doubtful. In wasp 3, 34 units pass but only 29 pass the 0.1 rule. Wasp cells fall from 33 to 30, and CB to 30, below the 31.5 limit.
   - Counts of SI > 0.33 on units selected to match published SIs are not independent confirmation.
   - Results after cell 33 are not repeated for the stricter link, though cell 12 says later counts are given under both.

3. **[affects a conclusion] The facial pattern space is the author's own substitute (cell 74).**
   - It replaces patternize with fixed RGB centres (no source given), nearest-colour assignment and no alignment. About 10% of region pixels lie more than 30 RGB units from any centre.
   - It is stated as an assumption, but no alternative was run (per-colour PCA, raw RGB, yellow only).
   - Face distances always use all PCs; only the neural PCs are varied.
   - All six facial-space claims rest on it. The only check is the PC count of 9.
   - The non-reproductions should be worded as conditional on this space.

4. **[affects a conclusion] The body CV conflict is unresolved (cells 57, 59, 65).**
   - Face CV matches Table S2 for 26/33 cells, but body CV matches for 0/33 (median 0.822 against 0.387).
   - Cell 65 checks image names for three faces in wasp 4 only. Wasp 3, with 26 of the 33 cells, is not checked.
   - Four claims depend on the body labels being right.

5. **[does not affect a conclusion] The paper's face-against-body test is biased, and the notebook does not say so.**
   - Face means average 10 trials and body means average 30, so pure noise gives F near 3.
   - In my simulation the null median F was 3.2, F exceeded 1 in 99% of runs, and p < 0.05 in 42%.
   - Table S2's median F is 3.75. The paper's result is close to what noise alone would give.

6. **[affects a conclusion] An allowed reading was not run for fig4b (cell 51; claims file).**
   - The Methods also say "Peak firing rate was also used to compare variation in firing across stimulus categories for identified wasp cells".
   - Neither the claims file nor the notebook tries a peak window for the CV. It could change \|t\| and so the partial outcome.

7. **[affects a conclusion] The fig4d model is not the criterion's (cell 55).**
   - The mgcv GAM is replaced by a B-spline with 6 df, tried at one setting.
   - Category is tested in an additive model, although the Methods specify interacting category and time.
   - The 12-of-25-bins result depends on that spline.

8. **[does not affect a conclusion] The statement that no table names set 3 units is wrong (cells 0, 83).**
   - Preprint media-3 lists 29 set 3 units that passed the ANOVA, including wasp 6 unit 365 and wasp 7 unit 51. The helper never loads media-3.
   - It has no SI values, so these units still cannot be linked.

9. **[does not affect a conclusion] The set 2 "wasp cell" population is loose (cells 33, 39, 41).**
   - The notebook uses 38 units with photo SI > 0.33; the table labels 26 as `Wasp_cell`.
   - With those 26, the table's own values give r = 0.40, p = 0.045 in set 2, and r = 0.12, p = 0.35 pooled with set 1.
   - The pooled null hides a set 2 correlation, which should be reported.

10. **[does not affect a conclusion] The P(b) population mixed model did not converge (cell 67).** It is the only window within tolerance. The converged variant without the wasp term gives the same F, 2.456.

11. **[does not affect a conclusion] Blocking is inconsistent.** Fig3d, fig3e and fig2a-other-categories are tested on sets 1+2, while the co-selectivity counts on the same units are blocked. The scope limit should be stated in each result.

12. **[does not affect a conclusion] The figs4 population is not explored (cell 29).** The 20 units are far from the 55 implied. Silhouette-selective units, which the Methods mention, were not tried.

13. **[does not affect a conclusion] Cell 14's ordering claim is not shown.** It says linked ids keep the table's order with a growing offset. Only minimum and maximum offsets are printed, and two sessions include positive offsets (+97, +38).

**Helper checks that passed:**
- `si_set` reading (a) and `binned` with `bins_for` were correct on synthetic data.
- `bh` reproduces Table S2's padj, and the two-sided F(29, 9) formula reproduces its p-values.
- I found no hard-coded results and no unit errors. There is no train/test step, so leakage does not arise.

## C. What I could not check

- **Trial body labels in wasps 2 and 3.** Needed: the trial `body` column against the `stim_name` suffix for every file, an image check in wasp 3's file, and body CVs with shuffled body labels against Table S2.
- **Which wasp cells are doubtful links.** Needed: `link_dist`, second-best distance and face CV difference per wasp cell, plus the fig4 and fig5 results for the 30-cell set.
- **Whether the face space resembles the paper's.** Needed: the segmented faces, the face distance matrix, and Mantel results under two or three alternative face spaces and with reduced face PCs.
- **Electrode locations in the files.** The helper reads `electrode_locations` and `electrode_y`, but no cell prints them. Printing them per file would show whether any region information exists for sets 3 and 4.
- **fig4b with peak windows.** Needed: the cell 51 table for P(b) and P(c).
- **fig4d robustness.** Needed: an mgcv fit, or several spline df, and the observed mean SI per 40 ms bin.
- **The wasp 19 onset fault and the clock check.** I took these from the printed outputs, as I did not open the files.

## End of run

21 turns, 4 minutes, $1.93 at API prices, result: success.
