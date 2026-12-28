# zemel-2023 · claims · run 50801451586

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
grep -l "archive: dryad" claims/*.yaml | head -3; cat papers/datasets/zemel-2023.yaml; ls targets 2>/dev/null | head; grep -rl "1zcrjdfvs" --include=*.yaml . | head; wc -l paper/*.txt; head -30 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 30,585p paper/10.7554-elife.81992.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.81992.txt",
 "offset": 30,
 "limit": 160
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper && awk 'length($0)>0 && !seen[$0]++ {print NR": "$0}' 10.7554-elife.81992.txt | awk -F': ' '$1>189' > $TMPDIR/z.txt; wc -c $TMPDIR/z.txt
```

```
113135 /tmp/claude-1001/z.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/z.txt"
}
```

```
1	191: 185.2±15.02* N=10
2	193: 129.08±8.81 N=12
3	195: Abbreviations - Spont. AP frequency: AP spikes produced per second, AP thresh.: AP threshold, AP amp.: AP amplitude as measured from the peak of the after-hyperpolarization to the AP peak, Max. depol. rate: maximum depolarization rate derived from the AP phase plane plot. Max. repol. rate: maximum repolarization rate derived from the AP phase plane plot, AHP: peak of the AP after-hyperpolarization, t m : membrane time constant, R in : input resistance, C m : membrane capacitance.
4	197: ## RAPNs fire ultranarrow spikes at higher frequencies than AId neurons
5	199: RAPNs produce remarkably narrow APs (half-width = ~0.2 ms at 40°C; Zemel et al., 2021 ), making them well suited for orchestrating rapid movements of the syringeal and respiratory muscles required for song production. Upon examining properties of spontaneous APs, we found that RAPNs and AId neurons shared similar threshold, amplitude, peak, and after-hyperpolarization at both temperatures examined ( Figure 2C ; Table 1 ). However, AId neurons had an AP half-width that was twice as broad as the RAPN APs ( Figure 2C–D , and F–G ; Table 1 ). The shorter half-width of RAPNs could be due to either a faster AP depolarization and/or repolarization rate. To determine which phase of the AP was responsible for this difference, we derived phase plane plots from averaged spontaneous APs and compared the maximum rates of depolarization and repolarization. At room temperature, the maximum rate of repolarization was 76% larger in RAPNs compared to AId neurons (mean ± SEM in V/s: 181.9±7.8 vs 64.5±3.7, respectively; Figure 2E ; Table 1 ), whereas the maximum rate of depolarization was only 29% larger in RAPNs compared to AId neurons (mean ± SEM in V/s: 658.4±26.5 vs 477.1±24.6, respectively; Table 1 ). At 40°C the difference in the maximum depolarization rate was not significant, while the maximum repolarization rate was still 37% greater in RAPNs (mean ± SEM in V/s:
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && awk 'NR>=50' z.txt | grep -v "^[0-9]*: ## " | awk '{k=substr($0, index($0,": ")+2); sub(/^Figure [0-9]+—figure supplement [0-9]+\. /,"",k); if(!seen[substr(k,1,200)]++) print}' > z2.txt; wc -c z2.txt
```

```
60807 z2.txt
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && awk 'NR>=50' z.txt | awk '{k=substr($0, index($0,": ")+2); sub(/^Figure [0-9]+—figure supplement [0-9]+\. /,"",k); sub(/^## /,"",k); if(!seen[substr(k,1,150)]++) print}' > z2.txt; wc -c z2.txt
```

```
62178 z2.txt
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/z2.txt"
}
```

```
1	289: Previous investigations of the zebra finch genome (taeGut1, Warren et al., 2010 ) reported that zebra finches lacked a KCNC3 /Kv3.3 ortholog ( Lovell et al., 2013 ). Recent long-read sequencing technology, however, has facilitated a more complete assembly of genomes ( Rhie et al., 2021 ), elucidating the presence of some genes previously thought to be absent. Using RefSeq release 106 (GCF_003957565.2 assembly), we observed a locus (LOC115491734) described as similar to member 1 of the KCNC family on the newly assembled zebra finch chromosome 37, one of the smallest and hardest to sequence avian microchromosomes. LOC115491734, however, exhibited the highest alignment scores and conserved upstream synteny with KCNC3 /Kv3.3 in humans and various vertebrate lineages, noting that NAPSA in zebra finch and other songbirds is misannotated as cathepsin D-like (LOC121468878) ( Figure 7—figure supplement 1C ). We conclude that LOC115491734 is the zebra finch ortholog of mammalian KCNC3 , previously thought to be missing in birds ( Lovell et al., 2013 ), and not KCNC1 . We have also identified an avian KCNC3 locus in a few other songbird and non-songbird species, noting that in most cases the gene is incorrectly annotated in NCBI as KCNC1 or KCNC1 -like, whereas conversely, a large set of avian genes in this family are incorrectly annotated as KCNC3 -like ( Figure 7—figure supplement 1B–C ). Also notably, a KCNC3 locus ( XM_009582050.1 ) previously described as the ortholog of KCNC3 in two seabirds ( De Paoli-Iseppi et al., 2017 ) was misidentified in that study and most likely represents KCNC4 in those species. Interestingly, the downstream immediate synteny is not conserved across vertebrate lineages, with the ancestral condition in tetrapods likely being TBC1D17 downstream of KCNC3 . The predicted zebra finch KCNC3 protein showed only moderate conservation with human (68.32% residue identity), some domains including the BTB/POZ and transmembrane domain being fairly co
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n 101,173p z2.txt | cut -c1-400
```

```
501: ## Raw data from all figure panels and tables.
503: Geometrical properties and spine densities measured from the reconstructions of the neuronal morphologies. Values of the axon area include only the visible portions connected to the soma. Axons excluded from volume measurements.
509: ## Data availability
511: A source Excel data file is included with the manuscript and a raw data file has been uploaded to the DRYAD data base (DOI https://doi.org/10.5061/dryad.1zcrjdfvs ).
513: The following dataset was generated:
515: Zemel BM, Nevue AA, Tavares LES, Dagostin A, Lovell PV, Jin DZ, Mello CV, von Gersdorff H. 2023. Data from Motor Cortex Analogue Neurons in Songbirds Utilize Kv3 Channels to Generate Ultranarrow Spikes. Dryad Digital Repository.
517: ## References
519: ##### Supplement: elife-81992-supp1.docx (Supplementary file 1. Raw data from all figure panels and tables.Geometrical properties and spine densities measured from the reconstructions of the...; from PubMed Central's open-data files of PMC10241522 (pmc-oa-opendata))
521: RA1
522: RA2
523: RA3
524: AId1
525: AId2
526: Soma area (μm2)
527: 1125
528: 599
529: 915
530: 721
531: 733
532: Dendrite area (μm2)
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/match/dryad-1zcrjdfvs.yaml; python3 -c "
import json;d=json.load(open('targets/dryad.json'))
items=d if isinstance(d,list) else d.get('datasets',d)
for x in (items if isinstance(items,list) else items.values()):
  if '1zcrjdfvs' in json.dumps(x): print(json.dumps(x,indent=1)[:3000])
"; head -40 claims/dias-2025.yaml
```

```
# Whether each paper Dryad:1zcrjdfvs names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dryad
  id: 1zcrjdfvs
date: '2026-12-21'
papers:
- doi: 10.7554/elife.81992
  relation: primary_article
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names Dryad:1zcrjdfvs and no other dataset.
[
 {
  "id": "bvq83bkk9",
[... 149 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;d=json.load(open('targets/dryad.json'))
for x in d:
  if x['id']=='1zcrjdfvs': print(json.dumps(x,indent=1))
"; sed -n 40,120p claims/dias-2025.yaml
```

```
Traceback (most recent call last):
  File "<string>", line 4, in <module>
    if x['id']=='1zcrjdfvs': print(json.dumps(x,indent=1))
       ~^^^^^^
TypeError: string indices must be integers, not 'str'
#   PrevPrecipBreedBase, PrevMinTempFallMig, MinTempFallMig and year. Each with an intercept
#   column. The rows of Tables 1 to 3 are these, in this order.
# - Year coded per decade, (Year - 1998)/10 for HY and autumn AHY and (y_id - 1999)/10 for spring
#   AHY, whose y_id the environmental file shifts by one (code comments). Climate used as
#   deposited (already scaled, Dryad description).
# - Species-years with a missing value in any column the code selects from the environmental file
#   (G1, G2 and G3 in Script01, chosen by column number; these hold more climate columns than the
#   model's predictors) are dropped, with their specimens. The code lists the missing values and
#   then drops hard-coded row indices (3 and 75 for HY; 1, 37, 73, 109, 115 and 145 for spring
#   AHY; 1, 36, 106, 111, 112 and 142 for autumn AHY).
# - Model (lm_mod.stan). Scaled wing ~ Normal(B0[species-year] + B1[species-year] * tarsus +
#   A1[species] * sex + A2[species] * sex * tarsus, sd_y), sex 1 for female and 0 for male;
#   (B0, B1)[species-year] ~ Normal((G I[species], G S[species]), sd_b), where G is the
#   species-year row of predictors; I and S per species ~ Normal(mu_i, sd_i) and Normal(mu_s,
#   sd_s); A per species ~ Normal(mu_stl, sd_stl); mu priors Normal(0, 2); every sd half
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;d=json.load(open('targets/dryad.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else '')
s=json.dumps(d); i=s.find('\"1zcrjdfvs\"'); print(s[i-50:i+2500])
"
```

```
<class 'dict'> ['schema_version', 'archive', 'generated', 'source', 'note']
"preprint": false}], "catalystneuro": []}, {"id": "1zcrjdfvs", "name": "Motor cortex analogue neurons in songbirds utilize Kv3 subunits to generate ultranarrow spikes", "url": "https://datadryad.org/dataset/doi:10.5061/dryad.1zcrjdfvs", "doi": "10.5061/dryad.1zcrjdfvs", "published_version": "245933", "version_number": 5, "published": "2023-07-26", "license": "https://spdx.org/licenses/CC0-1.0.html", "asset_count": 2, "size_gb": 0.0005, "data_standards": ["Excel"], "files": [{"path": "dryad_raw_data_jun_19_2023.xlsx", "size": 509042, "file_id": 2432760, "sha256": "a4f42b3565fcf1767b78686dddac412ed91c8fd9f35ab61e64e566de20579773"}, {"path": "README.md", "size": 9779, "file_id": 2432759, "sha256": "c8b79d42fc96812709d4d49dc80979796436a420912c2958d1441470f3a27f8c"}], "readme": true, "code": [], "species": [], "approaches": [], "keywords": ["Electrophysiology", "In situ hybridization", "Neuronal morphology", "Zebra finch"], "papers": [{"doi": "10.7554/elife.81992", "title": "Motor cortex analogue neurons in songbirds utilize Kv3 channels to generate ultranarrow spikes", "relation": "primary_article", "resource_type": "JournalArticle", "preprint": false}, {"doi": "10.1101/2022.08.22.504741", "title": "Cortical Betz cells analogue in songbirds utilizes Kv3.1 to generate ultranarrow spikes", "relation": "preprint", "resource_type": "Preprint", "preprint": true}], "catalystneuro": []}, {"id": "xd2547dcx", "name": "Attention-related modulation of caudate  neurons depends on superior colliculus activity", "url": "https://datadryad.org/dataset/doi:10.5061/dryad.xd2547dcx", "doi": "10.5061/dryad.xd2547dcx", "published_version": "79965", "version_number": 3, "published": "2020-08-28", "license": "https://spdx.org/licenses/CC0-1.0.html", "asset_count": 53, "size_gb": 0.0005, "data_standards": ["mat", "text"], "files": [{"path": "figure1_panelsCD.mat", "size": 427, "file_id": 408038, "sha256": "1ef7d39d3c83
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,200p tools/claims_check.py | grep -n -i -E "statistic|field|key|allowed|p_relation|kind|data" | head -60
```

```
18:import unicodedata
35:    s = unicodedata.normalize("NFKC", html.unescape(s))
92:        for s in c.get("statistics", []):
101:          f"{values} statistical values, {problems} problems")
```

**Agent calls Bash**

```bash
sed -n 20,110p tools/claims_check.py; grep -rh "statistic:" claims/*.yaml | head -5
```

```
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))

from entry import _plain, schema  # noqa: E402

# Inline markup removed without leaving a space, so that "p<sub>1</sub>" reads "p1".
INLINE = (r"</?(italic|bold|sup|sub|sc|underline|xref|ext-link|named-content|inline-formula|mml:[a-z]+"
          r"|i|b|em|strong|span|a)\b[^>]*>")
SAME = {"−": "-", "–": "-", "—": "-", "‐": "-", "‑": "-", "‘": "'", "’": "'", "“": '"', "”": '"',
        " ": " ", " ": " ", " ": " "}


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", html.unescape(s))
    for a, b in SAME.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip().lower()


[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
ls tools/api_schemas docs | head -40; python3 -c "
import sys;sys.path.insert(0,'tools')
from entry import schema; import json
s=schema('claims').schema; print(json.dumps(s,indent=1)[:6000])"
```

```
docs:
agents
archives
archives.md
author-responses.md
badges.md
conversion-tracker.md
design.md
encore.md
fixing-conversions.md
outside-runs.md
paper-first.md
pilot-notes
pilot-notes.md
pipeline.md
protocol.md
queue.md
replicates.md

tools/api_schemas:
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import sys;sys.path.insert(0,'tools')
from entry import schema; import json
s=schema('claims').schema; print(json.dumps(s['\$defs'],indent=1)); print(json.dumps({k:v for k,v in s['properties'].items() if k not in ('claims','dataset','paper')},indent=1)[:3000])"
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
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
ls -t claims/*.yaml | head -3; f=$(ls -t claims/*.yaml | head -1); sed -n 1,80p $f
```

```
claims/zynudheen-2026.yaml
claims/zhuang-2025.yaml
claims/zhu-2023.yaml
# Claims for Aliyam Veetil Zynudheen, Nicolaidou, Groh, Dürr, Rössler & Strube-Bloss (2026),
# Frontiers in Physiology, "Form informs function: innervation patterns of projection neurons
# correspond to response profiles of mushroom body output neurons during olfactory-visual
# integration", doi:10.3389/fphys.2026.1898182, on dandiset 002133.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record: the open access JATS text from Europe PMC (PMC13531775; main
# text, Methods, figure legends; the article carries a correction note saying the changes do not
# touch the scientific content), the text of the publisher's PDF for the displayed equations the
# JATS text lacks (the contrasts of section 2.9.4 and model Equations 1 to 10), and the
# Supplementary Material (DataSheet1.pdf; Figures S1 to S3, Tables S1 and S2). No figure page was
# opened (no renderer was available); no number below is read from a figure.
#
# Code read. None. The paper links no analysis or model code; its Data availability statement says
# the raw data "will be made available by the authors". Analysis was done in MATLAB R2022b and the
# model in MATLAB, neither published. Every method detail below is from the Methods (sections 2.9
[... 63 more lines not kept]
```

**Agent**

The paper text includes the Methods, all figure legends and Supplementary file 1, and it links no code. Next I'm writing the claims file.

**Agent calls Write**

```json
{
 "file_path": "claims/zemel-2023.yaml",
 "content": "# Claims for Zemel, Nevue, Tavares, Dagostin, Lovell, Jin, Mello & von Gersdorff (2023), eLife,\n# \"Motor cortex analogue neurons in songbirds utilize Kv3 channels to generate ultranarrow\n# spikes\", doi:10.7554/elife.81992, on Dryad dataset doi:10.5061/dryad.1zcrjdfvs.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-21,\n# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).\n#\n# Text read. The version of record, open access JATS text from Europe PMC (PMC10241522): main text,\n# Methods, Table 1, all figure legends including the figure supplements, and Supplementary file 1\n# (elife-81992-supp1.docx, the per-neuron ShuTu morphology table, whose text is appended to the\n# paper text). No PDF was supplied and no figure was opened; no number below is read from a figure.\n# Numbers and p-values that the legends say \"are included in the graphs\" are therefore not\n# recorded; the t statistics the legends print are given in the criteria.\n#\n# Code read. None. The paper links no code. Electrophysiology was analysed with custom routines in\n# IGOR Pro and statistics were run in Prism 4.0 (Methods, Statistical data analysis), neither\n# published. Every method detail below is from the Methods, Table 1 and the figure legends.\n#\n# Data the paper used, as it reports them. Adult male zebra finches (Taeniopygia guttata), more\n# than 120 days post hatch, from the authors' colony. Whole-cell patch clamp in frontal slices (180\n# um current clamp, 150 um voltage clamp) of RA projection neurons (RAPNs) and neurons of the\n# dorsal intermediate arcopallium (AId), putative AId interneurons excluded, sampled at 100 kHz,\n# filtered at 2.9 kHz. Experiments and cells per group:\n# - Spontaneous APs and passive properties (Table 1, Figure 2) at about 24 C (39 RAPNs, 36 AId)\n#   and about 40 C (13 RAPNs, 11 AId); passive properties on fewer cells (24 C 8 and 6; 40 C 10\n#   and 12).\n# - Evoked firing with 1 s current steps (Figure 3), 24 C (39 and 36) and 40 C (13 and 12).\n# - Spontaneous and evoked APs before and after 500 uM TEA, 100 uM 4-AP, 100 nM alpha-dendrotoxin,\n#   30 uM XE991, 100 nM iberiotoxin and 1 uM AUT5, at room temperature (Figures 4, 5, 8 and their\n#   supplements; 4 to 8 cells per group), and washout of TEA and 4-AP.\n# - Voltage clamp of K+ currents, steps from -80 mV to -30 and 0 mV, before and after 500 uM TEA\n#   (Figure 6; 6 RAPNs and 6 AId neurons, 5 AId for TEA-sensitive currents).\n# - Biocytin fills (6 RAPNs and 6 AId neurons; soma area, Sholl analysis, spine density) and ShuTu\n#   3D reconstructions of 3 RAPNs and 2 AId neurons (segment spine densities, spine areas, surface\n#   areas and volumes; Figure 1, its supplement 1, Supplementary file 1).\n# - In situ hybridization in RA and AId for KCNC1 to KCNC4, KCNMA1, KCNA1, KCNA2, KCNA6, KCNQ2 and\n#   KCNQ3: background-subtracted optical density and labelled cell counts in 200 x 200 um windows,\n#   with RA/AId ratios (Figure 7), per bird (biological replicates; the number of birds is not\n#   given in the text).\n# - Comparative genomics from NCBI RefSeq (zebra finch Annotation Release 106, GCF_003957565.2) and\n#   other genomes; not in the dataset.\n# The Dryad title matches the paper and its keywords are electrophysiology, in situ hybridization,\n# neuronal morphology and zebra finch; the Data availability statement calls it the raw data file.\n#\n# Methods common to the electrophysiology claims (Methods, Patch-clamp electrophysiology; Results;\n# legends). AP threshold is where dV/dt reaches 10 V/s; half-width is the width at half the way\n# from threshold to peak; maximum depolarization and repolarization rates come from phase plane\n# plots of averaged spontaneous APs. Instantaneous frequency is that of the first two spikes and\n# steady-state frequency that of the last two (Results, RAPNs fire ultranarrow spikes, paragraph\n# 2). Fold change is post-drug over pre-drug per cell (Figure 4C legend). Significance is p < 0.05\n# (Table 1 legend; \"* indicates p<0.05\" in the legends). Electrophysiology and morphology\n# replicates are cells (Methods, Statistical data analysis). Where the deposit holds per-cell\n# values these are used as deposited; where it holds traces they are measured as above.\n#\n# Details the paper leaves open, named here and referred to by letter in the criteria:\n#   A. Spike averaging. How many spontaneous APs are averaged, and over what window, is not given.\n#      Standard choice, all spontaneous APs of the pre-drug (or post-drug) recording, aligned on\n#      the peak. It could shift values slightly; it is used only if the deposit lacks per-cell\n#      values.\n#   B. Percent change. Readings (a) the mean over cells of each cell's percent change, with its\n#      SE; (b) the change of the group means. Several printed percentages fit (a) only (e.g. 77%\n#      for TEA against 74% from the means), so (a) is the main reading and (b) is shown.\n#   C. ANOVA term. Legends give one F and p per two-way ANOVA without naming the term. The degrees\n#      of freedom identify it where they can (each criterion says how); a remaining choice is\n#      named in the criterion. Fractional degrees of freedom indicate a Geisser-Greenhouse\n#      correction, which is then applied.\n#   D. Current steps. The step levels are not stated. F(5, 438) with 75 cells (Figure 3B) and\n#      F(5, 30) with 7 cells (Figure 8B) imply six levels; reading 0 to +500 pA in 100 pA steps\n#      (the legends use +500 and +300 pA, and the Results mention firing without injected\n#      current). The levels in the deposit decide.\n#   E. Test choice in Table 1. Student's t-test when normal with equal variances, else\n#      Mann-Whitney; the normality and variance tests are not named. Each row uses the test Table\n#      1 reports for it (t stat or U).\n#   F. Group sizes that differ between places. 4-AP RAPNs, 7 in Figure 4G and 4H, 8 in Figure 4,\n#      figure supplement 1C. AId at 40 C, 11 in Table 1, 12 in Figure 3D. Each claim uses the N of\n#      its own legend and shows the other.\nschema_version: 2\ndataset:\n  archive: dryad\n  id: 1zcrjdfvs\n  doi: 10.5061/dryad.1zcrjdfvs\npaper: doi:10.7554/elife.81992\nclaims:\n- id: fig1f-soma-area-similar\n  statement: RAPNs and AId neurons have similar soma areas (Student's t-test, t = 0.91, 6 cells\n    each).\n  source: Figure 1F; Discussion, Songbird upper motor neurons have distinct morphologies, paragraph\n    1\n  quote: We found that RAPNs and AId neurons share similar soma size and elaborate branched\n    dendrites\n  criterion: A claim of absence, judged on the paper's test (Figure 1F legend), a two-tailed\n    Student's t-test of the 2D soma areas from maximum projections (Methods, Morphology) of 6\n    RAPNs against 6 AId neurons. Reproduced when p is at least 0.05; not reproduced when below.\n    The t statistic (reported 0.91) and the group means are reported either way.\n- id: fig1g-sholl-aid-more-complex\n  statement: Sholl analysis shows greater dendritic complexity in AId neurons than in RAPNs, with\n    dendrites of both restricted to about 200 um from the soma (two-way ANOVA, p = 0.004, F(9,\n    100) = 2.92, 6 cells each, Tukey post hoc).\n  source: Figure 1G; Results, Morphological features of RAPNs and AId neurons, paragraph 1\n  quote: A Sholl analysis ... revealed the extent of dendritic complexity for AId neurons to be\n    significantly greater than that of RAPNs, although dendrites of AId neurons were restricted to\n    ~200 µm from the cell body\n  statistics:\n  - test: two-way ANOVA\n    statistic: F(9, 100) = 2.92\n    p: 0.004\n    n: 6 RAPNs and 6 AId neurons\n  criterion: Intersections per concentric circle per cell, a two-way ANOVA of region by radius.\n    F(9, 100) with 12 cells implies 10 radii; the step is not stated, reading 20 um steps from 20\n    to 200 um (the stated extent of the dendrites), and the radii in the deposit decide. The\n    nine-degree term is (a) the region by radius interaction or (b) the radius main effect (C);\n    (a) is the main reading, since the radius effect alone would not show a difference between\n    regions. Reproduced when the term has p < 0.05, AId exceed RAPNs in mean intersections at most\n    radii, and Tukey's test finds at least one radius with AId higher at p < 0.05.\n- id: fig1h-spine-density\n  statement: AId neurons have about twice the spine density of RAPNs on tertiary dendrites (0.9 +-\n    0.07 against 0.4 +- 0.05 spines/um, Student's t-test, t = 6.29, 6 cells each).\n  source: Figure 1H; Results, Morphological features of RAPNs and AId neurons, paragraph 1\n  quote: \"AId neurons also had approximately twice the number of spines compared to RAPNs as\n    measured from a 30 µm segment of the tertiary branch of the filled cells (mean ± SE: 0.9±0.07\n    vs 0.4±0.05 spines/µm\"\n  expected:\n  - quantity: AId spine density\n    value: 0.9\n    tolerance: 0.07\n    unit: spines/um\n  - quantity: RAPN spine density\n    value: 0.4\n    tolerance: 0.05\n    unit: spines/um\n  criterion: Per cell, the mean over its 2 to 4 measured 30 um segments of spines counted, divided\n    by 30 (Figure 1H legend). Reproduced when both means are within tolerance and a two-tailed\n    Student's t-test of AId against RAPN gives p < 0.05 with AId higher (reported t = 6.29).\n- id: figs1c-shutu-segment-density\n  statement: In the ShuTu reconstructions, pooled dendritic segments confirm the roughly twofold\n    higher spine density of AId neurons (Welch's t-test, t = 7.75, p = 3.76e-12, 62 RA and 56 AId\n    segments).\n  source: Figure 1, figure supplement 1C; Results, Morphological features of RAPNs and AId neurons,\n    paragraph 2\n  quote: We were able to confirm the approximately twofold larger spine density when pooling all\n    branch segments together\n  statistics:\n  - test: Welch's t-test\n    statistic: t = 7.75\n    p: 3.76e-12\n    n: 62 RA and 56 AId segments, from 3 RAPNs and 2 AId neurons\n  criterion: Segment densities from a rolling window of 20 SWC points stepped by one point,\n    averaged per segment; segments branching off the soma with fewer than 10 spines and segments\n    shorter than 20 um excluded (Methods, Morphology). Reproduced when Welch's t-test gives p <\n    0.05 with AId higher and the ratio of AId to RA mean density is between 1.5 and 2.5 (reading\n    \"approximately twofold\"). If the deposit holds only per-cell values, the per-cell densities\n    of Supplementary file 1 (0.25, 0.28 and 0.2 against 0.45 and 0.39 spines/um) are compared\n    instead and the segment test is not run.\n- id: figs1d-spine-areas\n  statement: AId neurons have a larger proportion of small spines than RAPNs, whose spine area\n    distribution has a longer tail (Kolmogorov-Smirnov, D = 0.19, p = 7.8e-16, 1194 RA and 1824\n    AId spines).\n  source: Figure 1, figure supplement 1D; Results, Morphological features of RAPNs and AId neurons,\n    paragraph 2\n  quote: Upon manually tracing >1000 individual spines for each group we found that AId neurons\n    display a larger proportion of spines with smaller 2D surface areas compared to RAPNs\n  statistics:\n  - test: Kolmogorov-Smirnov two-sample test\n    statistic: D = 0.19\n    p: 7.8e-16\n    n: 1194 RA and 1824 AId spines\n  expected:\n  - quantity: two-sample KS statistic D\n    value: 0.19\n    tolerance: 0.019\n  criterion: Spine areas as in Methods, Morphology (single-point spines as spheres on cylindrical\n    necks of radius 0.066 um; multi-point spines as trapezoidal cylinders with a dome cap).\n    Reproduced when the two-sample KS test gives p < 0.05, D within tolerance, and the AId median\n    spine area is below the RA median.\n- id: supp1-shutu-surface-areas\n  statement: In the ShuTu reconstructions the mean surface areas of RAPNs and AId neurons are, for\n    soma, 879.7 and 727 um2, dendrites 5047.7 and 5548 um2, and spines 638.7 and 937 um2; the\n    surface to volume ratio is 1.5 to 2.3 per um for RAPNs and 2.5 to 2.9 per um for AId neurons.\n  source: Results, Morphological features of RAPNs and AId neurons, paragraph 2; Supplementary file\n    1\n  quote: \"The average surface area for different compartments were (in µm 2 ) soma: 879.7 vs 727;\n    dendrites: 5047.7 vs 5548; spines: 638.7 and 937, for RAPN and AId neurons, respectively ...\n    For RAPNs we find 1.5–2.3 µm –1 and for AId neurons 2.5–2.9 µm –1\"\n  expected:\n  - quantity: RAPN soma surface area, mean of 3 cells\n    value: 879.7\n    tolerance: 88\n    unit: um2\n  - quantity: AId soma surface area, mean of 2 cells\n    value: 727\n    tolerance: 72.7\n    unit: um2\n  - quantity: RAPN dendrite surface area\n    value: 5047.7\n    tolerance: 504.8\n    unit: um2\n  - quantity: AId dendrite surface area\n    value: 5548\n    tolerance: 554.8\n    unit: um2\n  - quantity: RAPN spine surface area\n    value: 638.7\n    tolerance: 63.9\n    unit: um2\n  - quantity: AId spine surface area\n    value: 937\n    tolerance: 93.7\n    unit: um2\n  criterion: Means over the reconstructed cells (3 RAPNs, 2 AId). The surface to volume ratios\n    hold when every RAPN value lies in 1.35 to 2.53 per um and every AId value in 2.25 to 3.19 per\n    um (the ranges widened by 10% of each bound). Supplementary file 1 itself lists AId spine\n    areas of 827 and 1074 um2, a mean of 950.5, not 937; both are reported, and the value is\n    judged against 937 as printed in the Results.\n- id: cm-surface-area-similar\n  statement: Surface area estimated from membrane capacitance does not differ between RAPNs and\n    AId neurons (11 563.6 +- 2277.5 against 7578.6 +- 1564.7 um2, Student's t-test, t = 1.331,\n    p = 0.2), and approximates the shrinkage-adjusted ShuTu totals (8207.5 against 9031.9 um2).\n  source: Results, RAPNs and AId neurons, passive properties, paragraph 1\n  quote: \"we determined that the estimated average surface area was not significantly different\n    between RAPNs and AId neurons (mean ± SEM: 11,563.6±2277.5 µm 2 vs. 7578.6±1564.7 µm 2 for\n    RAPNs and AId neurons, respectively; Student’s t-test, t stat = 1.331, p=0.2) ... adjusted\n    mean: 8207.5 µm 2 vs 9031.9 µm 2\"\n  statistics:\n  - test: Student's t-test\n    statistic: t = 1.331\n    p: 0.2\n    n: 8 RAPNs and 6 AId neurons (room temperature Cm, Table 1)\n  expected:\n  - quantity: RAPN surface area from Cm\n    value: 11563.6\n    tolerance: 2277.5\n    unit: um2\n  - quantity: AId surface area from Cm\n    value: 7578.6\n    tolerance: 1564.7\n    unit: um2\n  - quantity: RAPN ShuTu total area adjusted for shrinkage\n    value: 8207.5\n    tolerance: 820.8\n    unit: um2\n  - quantity: AId ShuTu total area adjusted for shrinkage\n    value: 9031.9\n    tolerance: 903.2\n    unit: um2\n  criterion: A claim of absence on the paper's test, a two-tailed Student's t-test of per-cell\n    areas from the room temperature Cm; reproduced when p is at least 0.05, with the means within\n    tolerance. The specific membrane capacitance is not stated; reading 1 uF/cm2 (100 pF per\n    10 000 um2), the standard value, with which the Table 1 means (115.4 and 75.8 pF) give 11 540\n    and 7580 um2. The adjustment is not stated; reading the ShuTu soma, dendrite and spine total\n    (Supplementary file 1, axon excluded) divided by 0.8 for 20% shrinkage, averaged over cells,\n    which gives 8207.5 and 9031.9 from the supplement.\n- id: table1-passive-minor-differences\n  statement: Passive properties differ little between RAPNs and AId neurons. At 24 C membrane time\n    constant, capacitance and input resistance do not differ; at 40 C RAPNs have a longer time\n    constant (p = 0.01) and higher input resistance (p = 0.004), and capacitance does not differ.\n  source: Table 1; Results, RAPNs and AId neurons, passive properties, paragraph 1\n  quote: revealed only minor differences in several passive membrane properties, including the\n    membrane time constant, input resistance, and the calculated membrane capacitance\n  statistics:\n  - about: tau_m, 24 C\n    test: Student's t-test\n    statistic: t = 0.7259\n    p: 0.5\n    n: 8 RAPNs and 6 AId neurons\n  - about: Cm, 24 C\n    test: Student's t-test\n    statistic: t = 1.326\n    p: 0.2\n    n: 8 RAPNs and 6 AId neurons\n  - about: Rin, 24 C\n    test: Student's t-test\n    statistic: t = 1.160\n    p: 0.3\n    n: 8 RAPNs and 6 AId neurons\n  - about: tau_m, 40 C\n    test: Student's t-test\n    statistic: t = 2.735\n    p: 0.01\n    n: 10 RAPNs and 12 AId neurons\n  - about: Cm, 40 C\n    test: Student's t-test\n    statistic: t = 1.027\n    p: 0.3\n    n: 10 RAPNs and 12 AId neurons\n  - about: Rin, 40 C\n    test: Student's t-test\n    statistic: t = 3.280\n    p: 0.004\n    n: 10 RAPNs and 12 AId neurons\n  expected:\n  - {quantity: RAPN tau_m 24 C, value: 17.4, tolerance: 1.9, unit: ms}\n  - {quantity: AId tau_m 24 C, value: 15.2, tolerance: 2.3, unit: ms}\n  - {quantity: RAPN tau_m 40 C, value: 17.2, tolerance: 1.36, unit: ms}\n  - {quantity: AId tau_m 40 C, value: 13.3, tolerance: 0.6, unit: ms}\n  - {quantity: RAPN Cm 24 C, value: 115.4, tolerance: 22.77, unit: pF}\n  - {quantity: AId Cm 24 C, value: 75.8, tolerance: 15.65, unit: pF}\n  - {quantity: RAPN Cm 40 C, value: 96.1, tolerance: 7.39, unit: pF}\n  - {quantity: AId Cm 40 C, value: 106.8, tolerance: 7.44, unit: pF}\n  - {quantity: RAPN Rin 24 C, value: 176.6, tolerance: 22.11, unit: MOhm}\n  - {quantity: AId Rin 24 C, value: 209.2, tolerance: 13.03, unit: MOhm}\n  - {quantity: RAPN Rin 40 C, value: 185.2, tolerance: 15.02, unit: MOhm}\n  - {quantity: AId Rin 40 C, value: 129.08, tolerance: 8.81, unit: MOhm}\n  criterion: Tolerances are the SEMs of Table 1. Per cell, tau_m from a single or double\n    exponential fit (amplitude-weighted average) at the onset of a negative current step, Rin\n    the slope of the V-I plot, both from onset to peak voltage change, Cm = tau_m / Rin (Methods,\n    Patch-clamp electrophysiology). Two-tailed Student's t-tests as Table 1 reports. Reproduced\n    when the means are within tolerance and the six tests fall on the same side of 0.05 as\n    reported (none at 24 C; tau_m and Rin at 40 C); partially reproduced when the pattern of\n    significance holds and some means fall outside tolerance.\n- id: fig2dg-halfwidth\n  statement: Spontaneous APs of AId neurons are about twice as broad as those of RAPNs, at 24 C\n    (1.23 +- 0.05 against 0.57 +- 0.02 ms, Mann-Whitney U = 11, p = 2.4e-13) and at 40 C (0.32 +-\n    0.01 against 0.16 +- 0.01 ms, Student's t = 11.33, p = 1.2e-10).\n  source: Figure 2D and 2G; Table 1; Results, RAPNs fire ultranarrow spikes at higher frequencies\n    than AId neurons, paragraph 1\n  quote: However, AId neurons had an AP half-width that was twice as broad as the RAPN APs\n  statistics:\n  - about: half-width at 24 C\n    test: Mann-Whitney U test, two-tailed\n    statistic: U = 11\n    p: 2.4e-13\n    n: 39 RAPNs and 36 AId neurons\n  - about: half-width at 40 C\n    test: Student's t-test, two-tailed\n    statistic: t = 11.33\n    p: 1.2e-10\n    n: 13 RAPNs and 11 AId neurons\n  expected:\n  - {quantity: RAPN half-width 24 C, value: 0.57, tolerance: 0.02, unit: ms}\n  - {quantity: AId half-width 24 C, value: 1.23, tolerance: 0.05, unit: ms}\n  - {quantity: RAPN half-width 40 C, value: 0.16, tolerance: 0.01, unit: ms}\n  - {quantity: AId half-width 40 C, value: 0.32, tolerance: 0.01, unit: ms}\n  criterion: Half-width of the averaged spontaneous AP per cell (threshold at 10 V/s; open detail\n    A). Reproduced when the four means are within their SEMs, both tests give p < 0.05 with AId\n    broader, and the AId to RAPN ratio of means is between 1.8 and 2.2 at both temperatures\n    (twice, with 10%).\n- id: fig2eh-max-repolarization\n  statement: The maximum repolarization rate is higher in RAPNs than in AId neurons, at 24 C (181.9\n    +- 7.8 against 64.5 +- 3.7 V/s, reported as 76% larger; Mann-Whitney U = 14, p = 3.1e-13) and\n    at 40 C (764.7 +- 92.4 against 482.3 +- 52.8 V/s, 37% greater; Student's t = 2.50, p = 0.02).\n  source: Figure 2E and 2H; Table 1; Results, RAPNs fire ultranarrow spikes at higher frequencies\n    than AId neurons, paragraph 1\n  quote: \"At room temperature, the maximum rate of repolarization was 76% larger in RAPNs compared\n    to AId neurons (mean ± SEM in V/s: 181.9±7.8 vs 64.5±3.7 ... the maximum repolarization rate\n    was still 37% greater in RAPNs (mean ± SEM in V/s: 764.7±92.4 vs 482.3±52.8\"\n  statistics:\n  - about: 24 C\n    test: Mann-Whitney U test, two-tailed\n    statistic: U = 14\n    p: 3.1e-13\n    n: 39 RAPNs and 36 AId neurons\n  - about: 40 C\n    test: Student's t-test, two-tailed\n    statistic: t = 2.504\n    p: 0.02\n    n: 13 RAPNs and 11 AId neurons\n  expected:\n  - {quantity: RAPN max repolarization rate 24 C, value: 181.9, tolerance: 7.75, unit: V/s}\n  - {quantity: AId max repolarization rate 24 C, value: 64.5, tolerance: 3.71, unit: V/s}\n  - {quantity: RAPN max repolarization rate 40 C, value: 764.7, tolerance: 92.41, unit: V/s}\n  - {quantity: AId max repolarization rate 40 C, value: 482.3, tolerance: 52.83, unit: V/s}\n  - {quantity: percent larger in RAPNs 24 C, value: 76, tolerance: 7.6, unit: \"%\"}\n  - {quantity: percent greater in RAPNs 40 C, value: 37, tolerance: 3.7, unit: \"%\"}\n  criterion: Maximum repolarization rate from the phase plane plot of the averaged spontaneous AP\n    per cell (open detail A). The definition of \"% larger\" is not given. Readings (a) (RAPN -\n    AId) / RAPN of the group means, which gives 37% at 40 C and 64.5% at 24 C; (b) (RAPN - AId) /\n    AId, which gives 182% and 59%; (c) the reported value is taken as printed and only the means\n    and tests are judged. No reading of the reported means gives 76%. Reproduced when the four\n    means are within tolerance, both tests give p < 0.05 with RAPNs higher, and the percentages\n    match under (a) or (b); partially reproduced when only reading (c) holds.\n- id: fig2-max-depolarization\n  statement: The maximum depolarization rate is only modestly larger in RAPNs at 24 C (658.4 +-\n    26.5 against 477.1 +- 24.6 V/s, reported as 29% larger; t = 4.988, p = 4.0e-6) and does not\n    differ at 40 C (t = 0.4644, p = 0.6).\n  source: Table 1; Results, RAPNs fire ultranarrow spikes at higher frequencies than AId neurons,\n    paragraph 1\n  quote: \"whereas the maximum rate of depolarization was only 29% larger in RAPNs compared to AId\n    neurons (mean ± SEM in V/s: 658.4±26.5 vs 477.1±24.6, respectively; Table 1 ). At 40°C the\n    difference in the maximum depolarization rate was not significant\"\n  statistics:\n  - about: 24 C\n    test: Student's t-test, two-tailed\n    statistic: t = 4.988\n    p: 4.0e-6\n    n: 39 RAPNs and 36 AId neurons\n  - about: 40 C\n    test: Student's t-test, two-tailed\n    statistic: t = 0.4644\n    p: 0.6\n    n: 13 RAPNs and 11 AId neurons\n  expected:\n  - {quantity: RAPN max depolarization rate 24 C, value: 658.4, tolerance: 26.53, unit: V/s}\n  - {quantity: AId max depolarization rate 24 C, value: 477.1, tolerance: 24.59, unit: V/s}\n  - {quantity: RAPN max depolarization rate 40 C, value: 1288.5, tolerance: 67.11, unit: V/s}\n  - {quantity: AId max depolarization rate 40 C, value: 1339.4, tolerance: 85.34, unit: V/s}\n  - {quantity: percent larger in RAPNs 24 C, value: 29, tolerance: 2.9, unit: \"%\"}\n  criterion: As for the repolarization claim. The 24 C test must give p < 0.05 with RAPNs higher;\n    the 40 C part is a claim of absence on the paper's Student's t-test, reproduced when p is at\n    least 0.05. The percentage under the readings of fig2eh-max-repolarization ((a) gives 27.5%,\n    (b) 38%).\n- id: table1-shared-spike-properties\n  statement: RAPNs and AId neurons share similar AP threshold, amplitude, peak and\n    after-hyperpolarization at both temperatures.\n  source: Table 1; Results, RAPNs fire ultranarrow spikes at higher frequencies than AId neurons,\n    paragraph 1\n  quote: we found that RAPNs and AId neurons shared similar threshold, amplitude, peak, and\n    after-hyperpolarization at both temperatures examined\n  statistics:\n  - {about: threshold 24 C, test: Student's t-test, statistic: t = 1.696, p: 0.09}\n  - {about: amplitude 24 C, test: Student's t-test, statistic: t = 1.971, p: 0.05}\n  - {about: peak 24 C, test: Student's t-test, statistic: t = 1.255, p: 0.2}\n  - {about: AHP 24 C, test: Student's t-test, statistic: t = 4.090, p: 0.0001}\n  - {about: threshold 40 C, test: Student's t-test, statistic: t = 0.3301, p: 0.7}\n  - {about: amplitude 40 C, test: Student's t-test, statistic: t = 1.302, p: 0.2}\n  - {about: peak 40 C, test: Student's t-test, statistic: t = 1.568, p: 0.1}\n  - {about: AHP 40 C, test: Student's t-test, statistic: t = 3.025, p: 0.006}\n  expected:\n  - {quantity: RAPN threshold 24 C, value: -55.3, tolerance: 0.66, unit: mV}\n  - {quantity: AId threshold 24 C, value: -53.7, tolerance: 0.62, unit: mV}\n  - {quantity: RAPN threshold 40 C, value: -52.0, tolerance: 1.0, unit: mV}\n  - {quantity: AId threshold 40 C, value: -52.7, tolerance: 1.71, unit: mV}\n  - {quantity: RAPN amplitude 24 C, value: 92.8, tolerance: 1.53, unit: mV}\n  - {quantity: AId amplitude 24 C, value: 89.0, tolerance: 1.39, unit: mV}\n  - {quantity: RAPN amplitude 40 C, value: 96.3, tolerance: 3.57, unit: mV}\n  - {quantity: AId amplitude 40 C, value: 102.8, tolerance: 3.28, unit: mV}\n  - {quantity: RAPN peak 24 C, value: 37.4, tolerance: 0.96, unit: mV}\n  - {quantity: AId peak 24 C, value: 35.5, tolerance: 1.19, unit: mV}\n  - {quantity: RAPN peak 40 C, value: 44.5, tolerance: 2.87, unit: mV}\n  - {quantity: AId peak 40 C, value: 50.3, tolerance: 2.09, unit: mV}\n  - {quantity: RAPN AHP 24 C, value: -71.9, tolerance: 0.53, unit: mV}\n  - {quantity: AId AHP 24 C, value: -68.4, tolerance: 0.67, unit: mV}\n  - {quantity: RAPN AHP 40 C, value: -65.7, tolerance: 0.92, unit: mV}\n  - {quantity: AId AHP 40 C, value: -69.2, tolerance: 0.61, unit: mV}\n  criterion: A claim of absence on the paper's tests, the eight two-tailed Student's t-tests of\n    Table 1 (39 and 36 cells at 24 C, 13 and 11 at 40 C). Amplitude is from the AHP trough to the\n    AP peak (Table 1 abbreviations). Each property and temperature is reproduced when its test\n    gives p of at least 0.05, and the claim is reproduced when all eight are. Table 1 itself\n    reports p = 0.0001 and 0.006 for the AHP (without an asterisk), so the AHP parts are expected\n    not to reproduce on the paper's own numbers; the outcome is then partially reproduced if\n    threshold, amplitude and peak hold. The means are judged against the Table 1 SEMs.\n- id: table1-spontaneous-rate\n  statement: Spontaneous firing rates are similar at 24 C (13.6 +- 1.71 against 12.9 +- 1.14 Hz,\n    p = 0.7) but higher in RAPNs at 40 C (41 +- 6.70 against 13.2 +- 2.47 Hz, Mann-Whitney U = 14,\n    p = 0.0002).\n  source: Table 1; Results, RAPNs fire ultranarrow spikes at higher frequencies than AId neurons,\n    paragraph 2\n  quote: RAPNs exhibited significantly higher firing rates than AId neurons at high temperatures\n  statistics:\n  - about: 24 C\n    test: Student's t-test\n    statistic: t = 0.3825\n    p: 0.7\n    n: 39 RAPNs and 36 AId neurons\n  - about: 40 C\n    test: Mann-Whitney U test\n    statistic: U = 14\n    p: 0.0002\n    n: 13 RAPNs and 11 AId neurons\n  expected:\n  - {quantity: RAPN spontaneous rate 24 C, value: 13.6, tolerance: 1.71, unit: Hz}\n  - {quantity: AId spontaneous rate 24 C, value: 12.9, tolerance: 1.14, unit: Hz}\n  - {quantity: RAPN spontaneous rate 40 C, value: 41, tolerance: 6.7, unit: Hz}\n  - {quantity: AId spontaneous rate 40 C, value: 13.2, tolerance: 2.47, unit: Hz}\n  criterion: Spikes per second without injected current, per cell. Reproduced when the means are\n    within tolerance, the 40 C Mann-Whitney test gives p < 0.05 with RAPNs higher, and the 24 C\n    Student's t-test gives p of at least 0.05.\n- id: fig3bd-evoked-rate\n  statement: AId neurons fire at lower evoked rates than RAPNs across injected currents, at 24 C\n    (two-way ANOVA, p = 5.5e-22, F(5, 438) = 24.76) and at 40 C (p = 3.9e-7, F(5, 138) = 8.69).\n  source: Figure 3B and 3D; Results, RAPNs fire ultranarrow spikes at higher frequencies than AId\n    neurons, paragraph 2\n  quote: Moreover, we consistently observed lower firing rates in AId neurons\n  statistics:\n  - about: 24 C\n    test: two-way ANOVA, Tukey post hoc\n    statistic: F(5, 438) = 24.76\n    p: 5.5e-22\n    n: 39 RAPNs and 36 AId neurons\n  - about: 40 C\n    test: two-way ANOVA, Tukey post hoc\n    statistic: F(5, 138) = 8.69\n    p: 3.9e-7\n    n: 13 RAPNs and 12 AId neurons\n  criterion: Spikes per second during each 1 s step, per cell, at six current levels (open detail\n    D). Two-way ANOVA of region by current, not repeated measures (the error degrees of freedom,\n    438 = 450 - 12 and 138 = 150 - 12, are those of an ordinary two-way ANOVA). The five-degree\n    term is (a) the region by current interaction or (b) the current main effect (C); (a) is the\n    main reading. Reproduced when the term has p < 0.05 at both temperatures, the AId mean is below\n    the RAPN mean at every current above zero, and Tukey's test finds at least one level with a\n    difference at p < 0.05 at each temperature. The 40 C AId group has 12 cells here and 11 in\n    Table 1 (open detail F).\n- id: fig3-instantaneous-steady-state\n  statement: AId neurons have lower instantaneous (first two spikes) and steady-state (last two\n    spikes) firing frequencies than RAPNs at every level of injected current.\n  source: Results, RAPNs fire ultranarrow spikes at higher frequencies than AId neurons, paragraph\n    2; Figure 3A and 3C\n  quote: with lower instantaneous (frequency of the first two spikes) and steady-state (frequency of\n    the last two spikes) firing frequencies at all levels of current injected\n  criterion: The paper shows this on representative traces and reports no test. Per cell and\n    current level, instantaneous frequency is 1 / the first interspike interval and steady-state\n    frequency 1 / the last interspike interval of the 1 s step. Reproduced when the AId mean is\n    below the RAPN mean for both measures at every level that evokes at least two spikes, at both\n    temperatures. A Mann-Whitney test per level (two-sided, p < 0.05) is shown as a variant; it is\n    not the paper's.\n- id: fig3-temperature-raises-rate\n  statement: Evoked firing rates are higher at physiological temperature than at room temperature\n    in both regions.\n  source: Results, RAPNs fire ultranarrow spikes at higher frequencies than AId neurons, paragraph\n    2; Figure 3B and 3D\n  quote: As expected, a higher firing rate was observed in both brain regions at physiological\n    temperature compared to room temperature.\n  criterion: The paper reports no test. Reproduced when, in each region, the mean evoked rate at 40\n    C exceeds that at 24 C at every current level above zero; partially reproduced when it does at\n    most levels in both regions.\n- id: fig4c-tea-halfwidth\n  statement: 500 uM TEA broadens spontaneous APs more in RAPNs (0.53 +- 0.01 to 0.92 +- 0.04 ms,\n    77% change) than in AId neurons (1.24 +- 0.06 to 1.71 +- 0.15 ms, 36%; Student's t-test on fold\n    changes, t = 4.184, 6 RAPNs and 5 AId).\n  source: Figure 4C; Results, Spikes are more sensitive to Kv3 blockers in RAPNs than in AId\n    neurons, paragraph 2\n  quote: \"In response to TEA, spontaneous APs in RAPNs showed significantly more broadening ( Figure\n    4C ; mean ± SEM [ms]: 0.53±0.01–0.92±0.04 [77% change] and 1.24±0.06–1.71±0.15 [36% change]\n    for RAPNs and AId neurons\"\n  expected:\n  - {quantity: RAPN half-width before TEA, value: 0.53, tolerance: 0.01, unit: ms}\n  - {quantity: RAPN half-width with TEA, value: 0.92, tolerance: 0.04, unit: ms}\n  - {quantity: AId half-width before TEA, value: 1.24, tolerance: 0.06, unit: ms}\n  - {quantity: AId half-width with TEA, value: 1.71, tolerance: 0.15, unit: ms}\n  - {quantity: RAPN percent change, value: 77, tolerance: 7.7, unit: \"%\"}\n  - {quantity: AId percent change, value: 36, tolerance: 3.6, unit: \"%\"}\n  criterion: Per cell, the half-width after about 3 min of TEA over that before (Figure 4C legend;\n    Methods, Pharmacological compounds). Two-tailed Student's t-test of RAPN against AId fold\n    changes (reported t = 4.184; p is only in the figure). Reproduced when the test gives p < 0.05\n    with the RAPN fold change larger and the values are within tolerance, the percentages under\n    open detail B, reading (a).\n- id: fig4d-tea-repolarization\n  statement: TEA reduces the maximum repolarization rate more in RAPNs (196.8 +- 7.7 to 101.8 +-\n    8.0 V/s, 49% change) than in AId neurons (51.6 +- 2.5 to 39.5 +- 5.1 V/s, 24%; Student's\n    t-test on fold changes, t = 3.782).\n  source: Figure 4D; Results, Spikes are more sensitive to Kv3 blockers in RAPNs than in AId\n    neurons, paragraph 2\n  quote: \"and decreases in the maximum repolarization rate ( Figure 4D ; mean ± SEM [ms]:\n    196.8±7.7–101.8±8.0 [49% change] and 51.6±2.5–39.5±5.1 [24% change]\"\n  expected:\n  - {quantity: RAPN max repolarization before TEA, value: 196.8, tolerance: 7.7, unit: V/s}\n  - {quantity: RAPN max repolarization with TEA, value: 101.8, tolerance: 8.0, unit: V/s}\n  - {quantity: AId max repolarization before TEA, value: 51.6, tolerance: 2.5, unit: V/s}\n  - {quantity: AId max repolarization with TEA, value: 39.5, tolerance: 5.1, unit: V/s}\n  - {quantity: RAPN percent change, value: 49, tolerance: 4.9, unit: \"%\"}\n  - {quantity: AId percent change, value: 24, tolerance: 2.4, unit: \"%\"}\n  criterion: As fig4c-tea-halfwidth, on the maximum repolarization rate (the text prints the unit\n    as ms; the values are rates in V/s, as in Table 1). Reproduced when the t-test of fold changes\n    (6 RAPNs, 5 AId; reported t = 3.782) gives p < 0.05 with the RAPN decrease larger and the values\n    are within tolerance.\n- id: fig4g-4ap-halfwidth\n  statement: 100 uM 4-AP broadens spontaneous APs more in RAPNs (0.53 +- 0.04 to 0.98 +- 0.04 ms,\n    93% change) than in AId neurons (1.10 +- 0.05 to 1.49 +- 0.13 ms, 36%; Student's t-test on\n    fold changes, t = 2.759, 7 RAPNs and 6 AId).\n  source: Figure 4G; Results, Spikes are more sensitive to Kv3 blockers in RAPNs than in AId\n    neurons, paragraph 2\n  quote: \"In response to 4-AP, spontaneous APs in RAPNs also showed significantly more broadening (\n    Figure 4G ; mean ± SEM [ms]: 0.53±0.04–0.98±0.04 [93% change] and 1.10±0.05–1.49±0.13 [36%\n    change]\"\n  expected:\n  - {quantity: RAPN half-width before 4-AP, value: 0.53, tolerance: 0.04, unit: ms}\n  - {quantity: RAPN half-width with 4-AP, value: 0.98, tolerance: 0.04, unit: ms}\n  - {quantity: AId half-width before 4-AP, value: 1.10, tolerance: 0.05, unit: ms}\n  - {quantity: AId half-width with 4-AP, value: 1.49, tolerance: 0.13, unit: ms}\n  - {quantity: RAPN percent change, value: 93, tolerance: 9.3, unit: \"%\"}\n  - {quantity: AId percent change, value: 36, tolerance: 3.6, unit: \"%\"}\n  criterion: As fig4c-tea-halfwidth (reported t = 2.759). The RAPN group is 7 cells here and 8 in\n    Figure 4, figure supplement 1C (open detail F); readings (a) the 7 cells (main) and (b) all 8,\n    both run. Reproduced when, under one reading, the test gives p < 0.05 with RAPNs broadening\n    more and the values are within tolerance.\n- id: fig4h-4ap-repolarization\n  statement: 4-AP reduces the maximum repolarization rate more in RAPNs (185.9 +- 21.7 to 109.9 +-\n    3.4 V/s, 35% change) than in AId neurons (66.3 +- 3.3 to 61.9 +- 7.0 V/s, 8%; Student's t-test\n    on fold changes, t = 2.499).\n  source: Figure 4H; Results, Spikes are more sensitive to Kv3 blockers in RAPNs than in AId\n    neurons, paragraph 2\n  quote: \"( Figure 4H ; mean ± SEM [ms]: 185.9±21.7–109.9±3.4 [35% change] and 66.3±3.3–61.9±7.0\n    [8% change]\"\n  expected:\n  - {quantity: RAPN max repolarization before 4-AP, value: 185.9, tolerance: 21.7, unit: V/s}\n  - {quantity: RAPN max repolarization with 4-AP, value: 109.9, tolerance: 3.4, unit: V/s}\n  - {quantity: AId max repolarization before 4-AP, value: 66.3, tolerance: 3.3, unit: V/s}\n  - {quantity: AId max repolarization with 4-AP, value: 61.9, tolerance: 7.0, unit: V/s}\n  - {quantity: RAPN percent change, value: 35, tolerance: 3.5, unit: \"%\"}\n  - {quantity: AId percent change, value: 8, tolerance: 0.8, unit: \"%\"}\n  criterion: As fig4g-4ap-halfwidth, on the maximum repolarization rate (reported t = 2.499), with\n    the same readings for the RAPN group. The ratio of the RAPN means gives 41%, not 35%, so the\n    percentages are judged under open detail B, reading (a).\n- id: figs4-1-paired-broadening\n  statement: Within cells, TEA and 4-AP both broaden spontaneous APs and slow repolarization in\n    RAPNs and in AId neurons (paired t-tests, TEA RAPN t = 10.90 and 20.28, AId t = 4.51 and 4.26;\n    4-AP RAPN t = 8.06 and 3.28, AId t = 3.38 and 1.03).\n  source: Figure 4, figure supplement 1A to 1D\n  quote: Kv3.1 antagonists broaden the robustus arcopallialis projection neuron (RAPN) and dorsal\n    intermediate arcopallium (AId) neuron spontaneous action potentials (APs).\n  criterion: Two-tailed paired Student's t-tests of before against after, per drug, cell type and\n    measure (TEA 6 RAPNs and 5 AId; 4-AP 8 RAPNs and 6 AId, open detail F). The p-values are only\n    in the figure. Reproduced when the half-width tests give p < 0.05 for both drugs in both cell\n    types, with the half-width larger after the drug. The repolarization tests are reported\n    against the printed t statistics; the AId 4-AP repolarization test (t = 1.03 on 5 degrees of\n    freedom) is expected to be non-significant.\n- id: figs4-2-other-blockers-no-effect\n  statement: Selective blockers of Kv1 (100 nM alpha-dendrotoxin), Kv7 (30 uM XE991) and BK (100 nM\n    iberiotoxin) channels have no significant effect on spontaneous AP half-width or maximum\n    repolarization rate in RAPNs or AId neurons.\n  source: Figure 4, figure supplement 2A to 2F; Results, Spikes are more sensitive to Kv3 blockers\n    in RAPNs than in AId neurons, paragraph 5\n  quote: Upon exposing RAPNs and AId neurons to these antagonists, we observed no significant\n    effects on spontaneous AP half-width or maximum repolarization rate\n  criterion: A claim of absence on the paper's tests, two-tailed paired Student's t-tests of before\n    against after for each drug, cell type and measure, twelve tests (DTX 6 RAPNs and 6 AId,\n    XE991 5 and 5, iberiotoxin 6 and 5). Reproduced when all twelve give p of at least 0.05; not\n    reproduced when any is below, which is named. The printed t statistics (DTX 1.34, 0.05, 0.38,\n    2.17; XE991 2.16, 0.09, 0.14, 0.144; iberiotoxin 0.91, 0.26, 0.86, 0.49) and the mean changes\n    are reported.\n- id: fig5a-tea-evoked-rapn\n  statement: TEA reduces evoked firing in RAPNs (repeated measures two-way ANOVA, p = 6.0e-4, 7\n    cells), by 35 +- 4.1% in spikes/s, 29.3 +- 10.4% in instantaneous and 33.7 +- 3.8% in\n    steady-state frequency at +500 pA, while AId neurons show no significant effect (p = 0.73).\n  source: Figure 5A and 5B; Results, Spikes are more sensitive to Kv3 blockers in RAPNs than in AId\n    neurons, paragraph 3\n  quote: Upon exposure to TEA, RAPNs showed significant decreases in the evoked firing rate ( Figure\n    5A ; 35 ± 4.1% decrease in spikes/s, 29.3 ± 10.4% decrease in instantaneous firing, and 33.7 ±\n    3.8% decrease in steady-state firing frequency upon the +500 pA current injection), whereas\n    trends, but no significant effects, were seen in AId\n  statistics:\n  - about: RAPNs\n    test: repeated measures two-way ANOVA\n    statistic: F(1.279, 7.672) = 27.69\n    p: 6.0e-4\n    n: 7 RAPNs\n  - about: AId neurons\n    test: repeated measures two-way ANOVA\n    statistic: F(1.863, 11.18) = 0.3056\n    p: 0.73\n    n: 7 AId neurons\n  expected:\n  - {quantity: RAPN decrease in spikes/s at +500 pA, value: 35, tolerance: 4.1, unit: \"%\"}\n  - {quantity: RAPN decrease in instantaneous frequency at +500 pA, value: 29.3, tolerance: 10.4, unit: \"%\"}\n  - {quantity: RAPN decrease in steady-state frequency at +500 pA, value: 33.7, tolerance: 3.8, unit: \"%\"}\n  criterion: Spikes/s per cell and current level before and with TEA, a repeated measures two-way\n    ANOVA (drug by current) per cell type. The term is the drug by current interaction with a\n    Geisser-Greenhouse correction (open detail C; the numerator degrees of freedom are fractions of\n    5 and the error degrees of freedom are those times n - 1, which fits a term with the current\n    factor, and the current main effect could not give p = 0.73 in AId). Reproduced when the RAPN\n    test gives p < 0.05, the AId test gives p of at least 0.05, and the three RAPN percentages are\n    within tolerance (open detail B, reading (a)).\n- id: fig5c-4ap-evoked-rapn\n  statement: 4-AP reduces evoked firing in RAPNs (repeated measures two-way ANOVA, p = 8.0e-5, 8\n    cells), by 36.8 +- 10.9% in spikes/s, 63.7 +- 4.8% in instantaneous and 36.5 +- 12.9% in\n    steady-state frequency at +500 pA, while AId neurons show no significant effect (p = 0.26).\n  source: Figure 5C and 5D; Results, Spikes are more sensitive to Kv3 blockers in RAPNs than in AId\n    neurons, paragraph 3\n  quote: Upon exposure to 4-AP, RAPNs also showed significant decreases in the evoked firing rate (\n    Figure 5C ; 36.8 ± 10.9% decrease in spikes/s, 63.7 ± 4.8% decrease in instantaneous firing\n    frequency, and 36.5 ± 12.9% decrease in steady-state firing frequency upon the +500 pA current\n    injection), whereas trends, but no significant effects, were seen in AId\n  statistics:\n  - about: RAPNs\n    test: repeated measures two-way ANOVA\n    statistic: F(1.256, 8.794) = 41.87\n    p: 8.0e-5\n    n: 8 RAPNs\n  - about: AId neurons\n    test: repeated measures two-way ANOVA\n    statistic: F(1.133, 5.665) = 1.575\n    p: 0.26\n    n: 6 AId neurons\n  expected:\n  - {quantity: RAPN decrease in spikes/s at +500 pA, value: 36.8, tolerance: 10.9, unit: \"%\"}\n  - {quantity: RAPN decrease in instantaneous frequency at +500 pA, value: 63.7, tolerance: 4.8, unit: \"%\"}\n  - {quantity: RAPN decrease in steady-state frequency at +500 pA, value: 36.5, tolerance: 12.9, unit: \"%\"}\n  criterion: As fig5a-tea-evoked-rapn, for 4-AP.\n- id: figs5-1-tea-washout\n  statement: The effects of TEA on RAPNs wash out within 3 min, with 82% recovery of AP half-width\n    (repeated measures one-way ANOVA, p = 0.0003, 6 cells) and 98% recovery of spikes/s at +300 pA\n    (p = 0.03, 4 cells); 4-AP effects show only a trend to recover (p > 0.05).\n  source: Figure 5, figure supplement 1; Results, Spikes are more sensitive to Kv3 blockers in\n    RAPNs than in AId neurons, paragraph 4\n  quote: We observed a washout of the effects of TEA within 3 min, both on the AP half-width ...\n    82% recovery) and the spikes per second during a +300 pA current injection ... 98% recovery)\n  statistics:\n  - about: TEA, RAPN half-width, baseline, drug and washout\n    test: repeated measures one-way ANOVA, Tukey post hoc\n    statistic: F(1.189, 5.946) = 53.07\n    p: 0.0003\n    n: 6 RAPNs\n  - about: TEA, RAPN spikes/s at +300 pA\n    test: repeated measures one-way ANOVA, Tukey post hoc\n    statistic: F(1.092, 3.275) = 13.13\n    p: 0.03\n    n: 4 RAPNs\n  expected:\n  - {quantity: recovery of half-width after TEA washout, value: 82, tolerance: 8.2, unit: \"%\"}\n  - {quantity: recovery of spikes/s after TEA washout, value: 98, tolerance: 9.8, unit: \"%\"}\n  criterion: Repeated measures one-way ANOVAs over baseline, drug and washout (3 min for TEA, 12 min\n    for 4-AP), Geisser-Greenhouse corrected as the fractional degrees of freedom show. Recovery is\n    not defined; readings (a) (drug - washout) / (drug - baseline), the share of the effect\n    reversed; (b) washout / baseline. Reproduced when both TEA ANOVAs give p < 0.05, the two 4-AP\n    ANOVAs give p of at least 0.05, and both recoveries are within tolerance under one reading.\n- id: figs5-2-other-blockers-evoked\n  statement: Dendrotoxin, XE991 and iberiotoxin have little to no effect on evoked firing in RAPNs\n    or AId neurons (repeated measures two-way ANOVA; DTX RAPN p = 1.9e-3, AId p = 0.3; XE991 RAPN\n    p = 6.7e-4, AId p = 0.04; iberiotoxin RAPN p = 0.27, AId p = 0.18).\n  source: Figure 5, figure supplement 2A to 2F; Results, Spikes are more sensitive to Kv3 blockers\n    in RAPNs than in AId neurons, paragraph 5\n  quote: We also observed little to no effects on spontaneous and evoked firing frequency in RAPNs\n    or AId neurons\n  statistics:\n  - {about: DTX, RAPNs, test: repeated measures two-way ANOVA, statistic: \"F(1.269, 6.347) = 23.52\", p: 1.9e-3, n: 6 RAPNs}\n  - {about: DTX, AId, test: repeated measures two-way ANOVA, statistic: \"F(1.376, 6.878) = 1.445\", p: 0.3, n: 6 AId neurons}\n  - {about: XE991, RAPNs, test: repeated measures two-way ANOVA, statistic: \"F(5, 20) = 6.922\", p: 6.7e-4, n: 5 RAPNs}\n  - {about: XE991, AId, test: repeated measures two-way ANOVA, statistic: \"F(5, 20) = 2.933\", p: 0.04, n: 5 AId neurons}\n  - {about: iberiotoxin, RAPNs, test: repeated measures two-way ANOVA, statistic: \"F(1.074, 5.368) = 1.546\", p: 0.27, n: 6 RAPNs}\n  - {about: iberiotoxin, AId, test: two-way ANOVA, statistic: \"F(1.686, 6.743) = 2.298\", p: 0.18, n: 5 AId neurons}\n  criterion: The paper's own tests are significant for DTX in RAPNs and XE991 in both cell types,\n    so \"little to no\" cannot be judged by absence of significance. Reading, from the paragraph's\n    contrast with TEA and 4-AP. (1) Each of the six ANOVAs, drug by current as in\n    fig5a-tea-evoked-rapn, falls on the same side of 0.05 as reported. (2) In RAPNs, the mean\n    percent change in spikes/s at +500 pA under each of these drugs is smaller in magnitude than\n    under TEA (35%) and 4-AP (36.8%). Reproduced when both hold; partially reproduced when only\n    (1) holds. The direction and size of every change are reported.\n- id: fig6b-high-threshold-ik\n  statement: RAPNs have larger outward K+ currents than AId neurons 200 ms into a step to 0 mV\n    (12.2 +- 1.2 against 4.8 +- 0.7 nA), while currents at -30 mV are indistinguishable (0.8 +- 0.1\n    against 0.4 +- 0.04 nA; two-way ANOVA, p = 3.8e-5, F(1, 20) = 27.62, Tukey post hoc).\n  source: Figure 6A and 6B; Results, RAPNs have a faster, larger, high threshold TEA-sensitive IK+\n    than AId neurons, paragraph 1\n  quote: \"RAPNs produced significantly larger peak outward currents 200 ms (I 200ms ) after stepping\n    to 0 mV ( Figure 6A–B ; mean ± SE: 12.2±1.2 nA vs. 4.8±0.7 nA for RAPNs and AId neurons,\n    respectively), whereas outward currents were indistinguishable between RA and AId during the\n    –30 mV step ( Figure 6B ; mean ± SE: 0.8±0.1 nA vs. 0.4±0.04 nA\"\n  statistics:\n  - test: two-way ANOVA, Tukey post hoc\n    statistic: F(1, 20) = 27.62\n    p: 3.8e-5\n    n: 6 RAPNs and 6 AId neurons\n  expected:\n  - {quantity: RAPN I200ms at 0 mV, value: 12.2, tolerance: 1.2, unit: nA}\n  - {quantity: AId I200ms at 0 mV, value: 4.8, tolerance: 0.7, unit: nA}\n  - {quantity: RAPN I200ms at -30 mV, value: 0.8, tolerance: 0.1, unit: nA}\n  - {quantity: AId I200ms at -30 mV, value: 0.4, tolerance: 0.04, unit: nA}\n  criterion: Current 200 ms into the 200 ms steps to -30 and 0 mV from -80 mV, after isolation with\n    CdCl2, TTX and synaptic blockers, P/4 leak subtraction (Methods). Two-way ANOVA of region by\n    voltage, 24 observations (error df 20). All three terms have one degree of freedom (open\n    detail C); readings (a) the interaction, (b) the region main effect, both run. Reproduced\n    when, under one reading, the term gives p < 0.05, Tukey's test finds RAPN above AId at 0 mV (p\n    < 0.05) and no difference at -30 mV (p of at least 0.05), and the means are within tolerance.\n- id: fig6c-faster-a-type-peak\n  statement: The A-type component of the K+ current at 0 mV peaks sooner in RAPNs than in AId\n    neurons (4.7 +- 0.4 against 6.2 +- 0.3 ms; Student's t-test, t = 2.951, 6 cells each).\n  source: Figure 6C; Results, RAPNs have a faster, larger, high threshold TEA-sensitive IK+ than\n    AId neurons, paragraph 1\n  quote: \"Interestingly, the time to this peak was shorter in RAPNs than in AId neurons ( Figure 6C\n    ; mean ± SE: 4.7±0.4 ms vs. 6.2±0.3 ms\"\n  expected:\n  - {quantity: RAPN time to A-type peak, value: 4.7, tolerance: 0.4, unit: ms}\n  - {quantity: AId time to A-type peak, value: 6.2, tolerance: 0.3, unit: ms}\n  criterion: Time from step onset to the peak of the initial A-type component at 0 mV (Figure 6C\n    legend). Reproduced when a Student's t-test gives p < 0.05 with RAPNs earlier (reported t =\n    2.951; p only in the figure) and the means are within tolerance.\n- id: fig6ef-tea-reduces-ik-more-in-rapn\n  statement: 500 uM TEA reduces the A-type peak of the K+ current more in RAPNs than in AId neurons\n    (55.7 +- 4.4% against 22.0 +- 4.9%, t = 5.062), and the current at 200 ms by 41.2 +- 5.2%\n    against 22.2 +- 7.0% (t = 2.200).\n  source: Figure 6D to 6F; Results, RAPNs have a faster, larger, high threshold TEA-sensitive IK+\n    than AId neurons, paragraph 2\n  quote: \"with RAPNs showing a larger fold change in both the peak of the A-type current component (\n    Figure 6E ; mean ± SE: 55.7±4.4% vs 22.0 ± 4.9% decrease for RAPNs and AId neurons,\n    respectively) and in the peak current at I 200ms ( Figure 6F ; mean ± SE: 41.2±5.2% vs 22.2 ±\n    7.0% decrease\"\n  expected:\n  - {quantity: RAPN decrease of A-type peak, value: 55.7, tolerance: 4.4, unit: \"%\"}\n  - {quantity: AId decrease of A-type peak, value: 22.0, tolerance: 4.9, unit: \"%\"}\n  - {quantity: RAPN decrease of I200ms, value: 41.2, tolerance: 5.2, unit: \"%\"}\n  - {quantity: AId decrease of I200ms, value: 22.2, tolerance: 7.0, unit: \"%\"}\n  criterion: Per cell, the fold change with TEA at 0 mV; two-tailed Student's t-tests, 6 cells\n    each. Reproduced when the A-type test gives p < 0.05 with RAPNs reduced more, the I200ms change\n    is larger in RAPNs, and the four values are within tolerance. The I200ms test is reported\n    (printed t = 2.200 on 10 degrees of freedom is near p = 0.05; the text does not call it\n    significant), and is not required to be below 0.05.\n- id: figs6-1-inactivation-similar\n  statement: The inactivation of the TEA-sensitive current, the current 8 ms after the A-type peak\n    over the peak, does not differ between RAPNs and AId neurons (Student's t-test, t = 0.08).\n  source: Figure 6, figure supplement 1; Results, RAPNs have a faster, larger, high threshold\n    TEA-sensitive IK+ than AId neurons, paragraph 2\n  quote: By dividing the current 8 ms after the initial A-type peak by the peak A-type current, we\n    found that the degree of inactivation was indistinguishable between RAPNs and AId neurons\n  criterion: A claim of absence on the paper's test, a Student's t-test of the per-cell ratio of\n    the TEA-sensitive current (pre-TEA minus post-TEA traces) 8 ms after the A-type peak to the\n    peak, 6 RAPNs and 5 AId neurons. Reproduced when p is at least 0.05; the t statistic\n    (reported 0.08) and group means are reported.\n- id: fig6hij-tea-sensitive-current\n  statement: The TEA-sensitive current is larger in RAPNs than in AId neurons at its A-type peak\n    (4.7 +- 0.4 against 1.1 +- 0.3 nA, t = 7.528) and at 200 ms (5.0 +- 0.7 against 1.3 +- 0.5 nA,\n    t = 4.028), and its A-type time to peak shows only a trend toward being shorter in RAPNs (4.5 +-\n    0.4 against 5.8 +- 0.4 ms, t = 2.118).\n  source: Figure 6G to 6J; Results, RAPNs have a faster, larger, high threshold TEA-sensitive IK+\n    than AId neurons, paragraph 2\n  quote: \"Notably, the time to peak of the A-type component was preserved (mean ± SE: 4.5±0.4 ms\n    vs. mean ± SE: 5.8±0.4 ms for RAPNs and AId neurons, respectively), with RAPNs maintaining a\n    trend toward smaller values ... whether measuring the A-type current peak ( Figure 6I ; mean ±\n    SE: 4.7±0.4 nA vs. 1.1±0.3 nA for RAPNs and AId neurons, respectively) or the I 200ms peak (\n    Figure 6J ; mean ± SE: 5.0±0.7 nA vs. 1.3±0.5 nA for RAPNs and AId neurons, respectively),\n    RAPNs had a significantly larger TEA-sensitive I K+ than AId neurons\"\n  expected:\n  - {quantity: RAPN TEA-sensitive time to A-type peak, value: 4.5, tolerance: 0.4, unit: ms}\n  - {quantity: AId TEA-sensitive time to A-type peak, value: 5.8, tolerance: 0.4, unit: ms}\n  - {quantity: RAPN TEA-sensitive A-type peak, value: 4.7, tolerance: 0.4, unit: nA}\n  - {quantity: AId TEA-sensitive A-type peak, value: 1.1, tolerance: 0.3, unit: nA}\n  - {quantity: RAPN TEA-sensitive I200ms, value: 5.0, tolerance: 0.7, unit: nA}\n  - {quantity: AId TEA-sensitive I200ms, value: 1.3, tolerance: 0.5, unit: nA}\n  criterion: TEA-sensitive current is the pre-TEA trace minus the post-TEA trace at 0 mV (Methods).\n    Student's t-tests, 6 RAPNs and 5 AId neurons. Reproduced when the peak and I200ms tests give p\n    < 0.05 with RAPNs larger, the time-to-peak difference has RAPNs earlier (a trend; its test is\n    reported, not required to be significant; printed t = 2.118 on 9 degrees of freedom), and the\n    means are within tolerance.\n- id: fig7-kcnc1-higher-in-ra\n  statement: KCNC1 (Kv3.1) mRNA is more highly expressed in RA than in AId, and uniformly across\n    RA.\n  source: Figure 7A to 7C; Results, Differential mRNA expression of the TEA-sensitive ion channel\n    subunit Kv3.1 in RAPNs vs. AId neurons, paragraph 3\n  quote: We replicated our previous finding that KCNC1 /Kv3.1 expression is higher in RA than in\n    AId\n  criterion: Per bird, background-subtracted mean pixel intensity (OD) in a 200 x 200 um window\n    over RA and over AId, background from an adjacent intermediate arcopallium area, and labelled\n    cells counted above 2.5 times background with FIJI Analyze Particles (Methods, In situ\n    hybridization). The ratio RA/AId above 1 means higher in RA. The paper reports no test and the\n    number of birds is not in the text. Readings (a) the mean OD ratio is above 1 and a paired\n    t-test of RA against AId OD across birds gives p < 0.05; (b) the OD ratio is above 1 in every\n    bird. Reproduced when (a) or (b) holds for OD; the cell count ratio is reported. Uniformity\n    across RA is shown only in images and is not tested.\n- id: fig7-kcnc2-4-not-differential\n  statement: Kv3.2, Kv3.3 and Kv3.4 mRNAs are not differentially expressed between RA and AId;\n    Kv3.3 is more strongly expressed in both than in the surrounding arcopallium.\n  source: Figure 7A to 7C; Results, Differential mRNA expression of the TEA-sensitive ion channel\n    subunit Kv3.1 in RAPNs vs. AId neurons, paragraph 3\n  quote: whereas expression of both Kv3.2 ( Figure 7A , top right) and Kv3.4 ( Figure 7A , bottom\n    right) was non-differential between RA and AId ... We also found that Kv3.3, while more\n    strongly expressed in both brain regions compared to the surrounding arcopallium, is\n    non-differentially expressed between RA and AId\n  criterion: A claim of absence; the paper names no test, so the test of fig7-kcnc1-higher-in-ra\n    reading (a), a paired t-test across birds at p < 0.05, is applied to OD and to cell counts for\n    KCNC2, KCNC3 and KCNC4. Reproduced when no test is significant; the ratios and their spread\n    are reported. The comparison with the surrounding arcopallium is shown only in images and is\n    not tested unless the deposit holds a measure of it.\n- id: fig7-other-tea-sensitive-similar\n  statement: Other TEA-sensitive K+ channel subunits (Kv1, BK and Kv7 families) have similar\n    expression in RA and AId, except KCNQ2, which has a lower proportion of labelled cells in RA.\n  source: Figure 7B and 7C; Results, Differential mRNA expression of the TEA-sensitive ion channel\n    subunit Kv3.1 in RAPNs vs. AId neurons, paragraph 3\n  quote: other TEA-sensitive potassium channel subunits examined, namely members of the Kv1 ( KCNA\n    ), BK ( KCNMA ), and Kv7 ( KCNQ ) families, had similar expression in RA and AId, with the\n    exception of KCNQ2 , which had a lower proportion of labeled cells in RA than in AId\n  criterion: As fig7-kcnc2-4-not-differential, for KCNA1, KCNA2, KCNA6, KCNMA1, KCNQ2 and KCNQ3\n    (OD and cell counts). Reproduced when the KCNQ2 cell count ratio RA/AId is below 1 with a\n    paired t-test p < 0.05 and no other gene and measure differs at p < 0.05. Partially reproduced\n    when one of the two parts holds.\n- id: genomics-kcnc3-in-zebra-finch\n  statement: The zebra finch locus LOC115491734 on chromosome 37, annotated as KCNC1-like, is the\n    ortholog of mammalian KCNC3 (Kv3.3), a gene previously thought absent in birds; its predicted\n    protein shares 68.32% identity with human and lacks the N-terminal inactivation domain.\n  source: Results, Differential mRNA expression of the TEA-sensitive ion channel subunit Kv3.1 in\n    RAPNs vs. AId neurons, paragraph 2; Figure 7, figure supplements 1C and 3\n  quote: We conclude that LOC115491734 is the zebra finch ortholog of mammalian KCNC3 , previously\n    thought to be missing in birds ... The predicted zebra finch KCNC3 protein showed only moderate\n    conservation with human (68.32% residue identity)\n  data: elsewhere\n  where: NCBI RefSeq, zebra finch Annotation Release 106, assembly GCF_003957565.2\n  expected:\n  - {quantity: zebra finch to human KCNC3 protein identity, value: 68.32, tolerance: 6.83, unit: \"%\"}\n  criterion: Not testable on the dataset, which holds no sequence data. From RefSeq, reciprocal best\n    cross-species BLAST alignments and conserved synteny (Methods, Comparative genomics).\n- id: genomics-kv31-conserved\n  statement: The predicted zebra finch Kv3.1 protein (Kv3.1b isoform) has 96.5% residue identity\n    with human.\n  source: Results, Differential mRNA expression of the TEA-sensitive ion channel subunit Kv3.1 in\n    RAPNs vs. AId neurons, paragraph 1; Figure 7, figure supplement 2\n  quote: Importantly, the predicted zebra finch Kv3.1 protein (Kv3.1b isoform) is remarkably\n    conserved (96.5% residue identity) with human\n  data: elsewhere\n  where: NCBI RefSeq, zebra finch Annotation Release 106, assembly GCF_003957565.2 (KCNC1, GeneID\n    100144433)\n  expected:\n  - {quantity: zebra finch to human Kv3.1b protein identity, value: 96.5, tolerance: 3.5, unit: \"%\"}\n  criterion: Not testable on the dataset. The tolerance is 3.5 points, not 10% of the value,\n    since identity cannot exceed 100%.\n- id: genomics-kcnc1l-paralog\n  statement: A previously undescribed KCNC1-like paralog (KCNC1L) is present in several non-songbird\n    birds and non-avian sauropsids but absent from songbirds, mammals, amphibians and fish.\n  source: Results, Differential mRNA expression of the TEA-sensitive ion channel subunit Kv3.1 in\n    RAPNs vs. AId neurons, paragraph 4; Figure 7, figure supplement 1B\n  quote: we discovered a previously undescribed KCNC family member in the genomes of several bird\n    species, but notably absent in songbirds\n  data: elsewhere\n  where: NCBI genome and RefSeq annotations of the species listed in the Figure 7, figure\n    supplement 1 legend\n  criterion: Not testable on the dataset.\n- id: fig8a-aut5-rapn-spike\n  statement: 1 uM AUT5 narrows RAPN spontaneous APs (6.5 +- 2.1% decrease, paired t = 2.838) and\n    raises their maximum repolarization rate (12.2 +- 4.3% increase, t = 3.095), without changing\n    the maximum depolarization rate (t = 1.04, p = 0.3); AId half-width and repolarization do not\n    change (t = 1.483 and 1.523).\n  source: Figure 8A and 8C; Results, AUT5 narrows the AP half-width and increases the firing rate of\n    RAPNs, paragraph 1\n  quote: \"Compared to pre-drug measurements, RAPNs showed a significant narrowing of the AP waveform\n    (mean ± SE: 6.5 ± 2.1% decrease; Figure 8A , middle) and an increase of the maximum\n    repolarization rate (mean ± SE: 12.2 ± 4.3% increase; Figure 8A , right) but not of the\n    maximum depolarization rate (paired t-test, t stat = 1.04, p=0.3), whereas no significant\n    effects were seen in AId neurons\"\n  statistics:\n  - about: RAPN maximum depolarization rate, before against AUT5\n    test: paired t-test\n    statistic: t = 1.04\n    p: 0.3\n    n: 7 RAPNs\n  expected:\n  - {quantity: RAPN half-width decrease with AUT5, value: 6.5, tolerance: 2.1, unit: \"%\"}\n  - {quantity: RAPN max repolarization increase with AUT5, value: 12.2, tolerance: 4.3, unit: \"%\"}\n  criterion: Two-tailed paired Student's t-tests of before against about 3 min of AUT5, 7 RAPNs and\n    7 AId neurons (Figure 8 legend). Reproduced when the RAPN half-width and repolarization tests\n    give p < 0.05 in the stated directions, the RAPN depolarization test and both AId tests give p\n    of at least 0.05, and the two percentages are within tolerance (open detail B, reading (a)).\n- id: fig8-aut5-waveform-shifts\n  statement: With AUT5, RAPN AP peak (35.1 +- 1.1 to 38.9 +- 1.2 mV, p = 0.03) and threshold (-58.9\n    +- 1.8 to -57.0 +- 1.6 mV, p = 0.01) depolarize and the AHP shows a non-significant trend (p =\n    0.06); in AId only the AHP changes (-69.6 +- 1.1 to -67.3 +- 0.6 mV, p = 0.03).\n  source: Results, AUT5 narrows the AP half-width and increases the firing rate of RAPNs, paragraph\n    1\n  quote: \"Spontaneous APs from RAPNs also displayed significant depolarizations in the peak (mean ±\n    SE: 35.1±1.1 mV to 38.9±1.2 mV, paired t-test, t stat = 2.72, p=0.03), threshold (mean ± SE:\n    –58.9±1.8 mV to –57.0±1.6 mV, paired t-test, t stat = 3.542, p=0.01), with a non-significant\n    trend observed for the peak after-hyperpolarization\"\n  statistics:\n  - {about: RAPN AP peak, test: paired t-test, statistic: t = 2.72, p: 0.03, n: 7 RAPNs}\n  - {about: RAPN threshold, test: paired t-test, statistic: t = 3.542, p: 0.01, n: 7 RAPNs}\n  - {about: RAPN AHP, test: paired t-test, statistic: t = 2.3, p: 0.06, n: 7 RAPNs}\n  - {about: AId AHP, test: paired t-test, statistic: t = 2.874, p: 0.03, n: 7 AId neurons}\n  expected:\n  - {quantity: RAPN AP peak before AUT5, value: 35.1, tolerance: 1.1, unit: mV}\n  - {quantity: RAPN AP peak with AUT5, value: 38.9, tolerance: 1.2, unit: mV}\n  - {quantity: RAPN threshold before AUT5, value: -58.9, tolerance: 1.8, unit: mV}\n  - {quantity: RAPN threshold with AUT5, value: -57.0, tolerance: 1.6, unit: mV}\n  - {quantity: RAPN AHP before AUT5, value: -72.0, tolerance: 0.7, unit: mV}\n  - {quantity: RAPN AHP with AUT5, value: -71.1, tolerance: 0.7, unit: mV}\n  - {quantity: AId AHP before AUT5, value: -69.6, tolerance: 1.1, unit: mV}\n  - {quantity: AId AHP with AUT5, value: -67.3, tolerance: 0.6, unit: mV}\n  criterion: Two-tailed paired t-tests, 7 cells per type. Reproduced when the four tests fall on\n    the same side of 0.05 as reported and the means are within tolerance. The AId peak and\n    threshold tests, not reported (\"only showed a modest change in the after-hyperpolarization\"),\n    are shown and expected to give p of at least 0.05.\n- id: fig8bd-aut5-evoked\n  statement: AUT5 increases evoked firing in RAPNs (25.7 +- 6.1% at +500 pA; repeated measures\n    two-way ANOVA, p = 3.1e-12, F(5, 30) = 32.40) but not in AId neurons (p = 0.18), and in RAPNs\n    raises steady-state frequency (24.3 +- 8.2%) without changing instantaneous frequency.\n  source: Figure 8B and 8D; Results, AUT5 narrows the AP half-width and increases the firing rate of\n    RAPNs, paragraph 1\n  quote: \"These changes in the spike waveform correlated with a significant increase in evoked\n    spikes produced in RAPNs that was not seen in AId neurons ( Figure 8B and D ; mean ± SE: 25.7%\n    ± 6.1% for RAPNs during the 1 s + 500 pA current injection)\"\n  statistics:\n  - about: RAPNs\n    test: repeated measures two-way ANOVA, Tukey post hoc\n    statistic: F(5, 30) = 32.40\n    p: 3.1e-12\n    n: 7 RAPNs\n  - about: AId neurons\n    test: repeated measures two-way ANOVA\n    statistic: F(5, 30) = 1.658\n    p: 0.18\n    n: 7 AId neurons\n  expected:\n  - {quantity: RAPN increase in spikes/s at +500 pA, value: 25.7, tolerance: 6.1, unit: \"%\"}\n  - {quantity: RAPN increase in steady-state frequency at +500 pA, value: 24.3, tolerance: 8.2, unit: \"%\"}\n  criterion: As fig5a-tea-evoked-rapn; here F(5, 30) with 7 cells is the uncorrected drug by\n    current interaction ((2 - 1)(6 - 1) and 5 x 6 error degrees of freedom), reading (a) of open\n    detail C. Reproduced when the RAPN test gives p < 0.05, the AId test p of at least 0.05, the\n    percentages are within tolerance (open detail B, reading (a)), and the RAPN instantaneous\n    frequency at +500 pA does not change by a two-tailed paired t-test (the paper names no test\n    for this; a paired t-test at p < 0.05 is the test the paper uses for other within-cell\n    comparisons).\n"
}
```

```
File created successfully at: claims/zemel-2023.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/zemel-2023.yaml paper/10.7554-elife.81992.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i -E 's/\{about: (DTX|XE991|iberiotoxin), (RAPNs|AId),/{about: "\1, \2",/' claims/zemel-2023.yaml && grep -n 'about: "' claims/zemel-2023.yaml && python tools/claims_check.py claims/zemel-2023.yaml paper/10.7554-elife.81992.txt; grep -n -E "—|rather" claims/zemel-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/zemel-2023.yaml`. It passes the schema and every quote is found word for word. The checker still flags two p-values, which I confirmed by reading: 4.0 × 10⁻⁶ (Table 1 legend) and 6.0 × 10⁻⁴ (Figure 5A legend). Its number matcher doesn't recognise the trailing zero in "4.0" and "6.0".

**Text read:** the version of record of the eLife paper, open access JATS text from Europe PMC (PMC10241522). It covers the main text, Methods, Table 1, every figure legend including the figure supplements, and Supplementary file 1 (the per-neuron ShuTu morphology table, as text appended to the paper). No PDF was supplied, so no number comes from a figure. The paper links no code: the analysis was done in custom IGOR Pro routines and Prism 4.0, neither published. Nothing the results rest on is missing.

**Counts:**
- 40 claims, all with quotes.
- 3 are comparative-genomics claims marked as data held elsewhere (NCBI RefSeq).
- 22 claims carry statistics, 48 p-values in all.
- All 40 have a criterion.
- 6 are claims of absence, judged on the paper's own test.

**Details the paper leaves open, and the readings named:**
- **Spike averaging:** how many spontaneous APs are averaged, and over what window, isn't given. The standard choice is all APs, aligned on the peak; it matters only if the deposit lacks per-cell values.
- **Percent changes:** (a) the mean of each cell's percent change, or (b) the change of the group means. Several printed values fit (a) only, so (a) is the main reading.
- **Which ANOVA term:** the legends don't name it. Degrees of freedom identify it where they can: the region by current interaction for Figures 3, 5 and 8, Geisser-Greenhouse corrected where the degrees of freedom are fractional. Readings are named where they can't:
  - Figure 1G: interaction or radius effect.
  - Figure 6B: interaction or region effect.
- **Current steps:** six levels are implied by the degrees of freedom; the reading is 0 to +500 pA in 100 pA steps.
- **Sholl radii:** 10 radii are implied by the degrees of freedom; the reading is 20 µm steps to 200 µm.
- **Specific membrane capacitance:** 1 µF/cm² is assumed. It reproduces the reported surface areas. The shrinkage adjustment is read as dividing the ShuTu totals by 0.8, which gives exactly the printed 8207.5 and 9031.9 µm².
- **Table 1 tests:** each row uses the test the table reports for it; the normality and variance tests behind that choice aren't named.
- **Group sizes that differ:** 7 or 8 RAPNs for 4-AP, and 11 or 12 AId neurons at 40 °C. Both are run.
- **Washout "% recovery":** the share of the drug effect reversed, or washout over baseline.
- **In situ hybridization:** no test and no number of birds are reported. The readings are a paired t-test across birds, or the RA/AId ratio above 1 in every bird.
- **"Little to no" effect of the other blockers on evoked firing:** the paper's own tests are significant for DTX in RAPNs and XE991 in both cell types. The reading compares effect sizes with those of TEA and 4-AP.
- **The "76% larger" repolarization rate:** no reading of the reported means gives it (they give 64.5% or 182%). It is judged with a fallback to the means and tests.
- **Internal inconsistencies in the paper:**
  - Table 1 reports significant AHP differences (p = 0.0001 and 0.006), but the text calls the AHP "similar", so that part of that claim is expected to fail.
  - Supplementary file 1 gives an AId spine-area mean of 950.5 µm², not the 937 in the Results.
  - Two "trend" t-tests sit near p = 0.05 (Figure 6F, Figure 6H); they are reported but not required to be significant.

**Missing from the paper:** p-values that the legends say "are included in the graphs" (Figures 1F and 1H, 4, 6C, 6E, 6F, 6H to 6J, 8A and 8C, and the supplements) can't be read from the text, so those claims carry only the printed t statistics. The in situ values in Figure 7B and 7C are shown only in the figure, so those claims have no expected numbers.

## End of run

25 turns, 7 minutes, $2.67 at API prices, result: success.
