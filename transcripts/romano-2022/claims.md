# romano-2022 · claims · run 50789837710

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  grep -n "^#" docs/protocol.md | head -50; ls paper/; wc -l paper/*
```

Result: not kept, because it reads the paper's text.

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
cd  cat papers/datasets/romano-2022.yaml 2>/dev/null; grep -n romano papers/keys.yaml; ls claims | head -50; head -40 tools/claims_check.py; head -60 paper/10.1016-j.cub.2021.12.020.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -l "ebrains" claims/*.yaml | head -3; git log --format=%H -n 30 --diff-filter=A --name-only -- claims | grep claims/ | head -3; python -c "import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['required']));print(list(s['properties']))"
```

```
claims/domhof-2021.yaml
claims/jacobsen-2022.yaml
claims/modi-2019.yaml
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/aksenov-2026.yaml
["schema_version", "paper", "claims"]
['schema_version', 'dataset', 'paper', 'claims', 'checks']
```

**Agent calls Bash**

```bash
cd  head -50 claims/modi-2019.yaml
```

```
# Claims for Modi, Pimpinella, Pazienti, Zacchi, Cherubini & Griguoli (2019), Frontiers in
# Psychiatry 10:513, "Possible Implication of the CA2 Hippocampal Circuit in Social Cognition
# Deficits Observed in the Neuroligin 3 Knock-Out Mouse, a Non-Syndromic Animal Model of Autism",
# doi:10.3389/fpsyt.2019.00513, tested on EBRAINS 9wbs-pk4 (doi:10.25493/9WBS-PK4) and by0j-9p9
# (doi:10.25493/BY0J-9P9).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-15,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read. The version of record as served by Europe PMC (PMC6659102, open access JATS XML
# flattened to text), paper/10.3389-fpsyt.2019.00513.txt: main text, Methods, the legends of
# Figures 1 to 8 and of the four supplementary figures (S1 western blot, S2 open field, S3 band
# occurrence frequency, S4 short-term plasticity). The supplementary files are figures only; their
# legends are in the text and their numbers are in the Results. No PDF was supplied, so no figure
# was read; values shown only in figures (the sociability and social novelty scores of Figure 1B
# and 1D, the CA3 firing frequencies of Figure 5F, the pre-spike STA values of Figure 2D and 2E)
# have no numbers here. The equation of the IPSC decay fit is lost in the extracted text. The
# paper links no code; its analyses used Clampfit and pClamp 10.4, GraphPad Prism 8, custom MATLAB
# scripts (not published), wave_clus (Chaure et al.), chronux and MATLAB pwelch.
#
# Data the paper used, as it reports them. Male NLG3 knock-out mice and wild-type littermates
[... 30 more lines not kept]
```

**Agent**

Read the protocol and format. Now reading the paper text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2021.12.020.txt",
 "offset": 60,
 "limit": 700
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  awk 'length($0)>35 {print NR": "$0}' paper/10.1016-j.cub.2021.12.020.txt | awk -F: '$1>760 && $1<2600'
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4948aa29-d3b2-423a-941e-8041c7100897/tool-results/bvvr0ixza.txt"
}
```

```
1	865: Current Biology 32, 654–670, February 7, 2022
2	870: were defined by using the mean and the standard deviation (SD)
3	871: of all the ISSR values: more than 0.5 SD below the mean, low,
4	872: within 0.5 SD above or below the mean, middle, and greater
5	873: than 0.5 SD above the mean, high. Most (82 out of 127) Purkinje
6	874: cell recordings contained all three groups during whisker movements and could be used for this analysis. In line with our prediction, CS-related whisker protractions were larger in amplitude
7	875: and faster in velocity for both ipsilateral and contralateral whisker
8	876: movements when the ISSR was higher around the CS timing (Figure 4). Notably, the preceding ISSR had the largest impact on the
9	877: amplitude of the ipsilateral whisker movement (Figures 4E–4H).
10	878: Using the ISSR classification, only the CS-related whisker protractions with a low ISSR were not significantly different from
11	879: the corresponding randomized data (at a population level, the
12	880: low pre-CS ISSR Z scores did not exceed ±2; Figures 4A, 4E,
13	881: 4I, and 4M). Middle and high pre-CS ISSRs were associated
14	882: with average Z scores that abundantly exceeded ±2. This indicates that those CS-related whisker protractions were larger
15	883: and faster compared with the corresponding randomized data.
16	884: These results cannot be attributed to a direct impact of the
17	885: ISSR itself because the Z score was calculated by comparing
18	886: whisker protraction with high ISSR and CS to whisker protraction
19	887: with the high ISSR but without a CS (i.e., by randomly shuffling the
20	888: CS timing). Thus, the relationship between the preceding ISSR
[... 491 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "STAR.?METHODS|KEY RESOURCES|RESOURCE AVAILABILITY|QUANTIFICATION AND|Data and code|github|=== page",
 "path": "paper/10.1016-j.cub.2021.12.020.txt",
 "output_mode": "content",
 "-i": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2021.12.020.txt",
 "offset": 2022,
 "limit": 260
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  awk 'NR>=2276 && NR<=2773 && length($0)>30 {print NR": "$0}' paper/10.1016-j.cub.2021.12.020.txt; echo ----; awk 'NR>=5039 && length($0)>30 {print NR": "$0}' paper/10.1016-j.cub.2021.12.020.txt | head -150
```

Result: not kept, because it reads the paper's text.

**Agent**

Full text, Methods and both supplements (S1 to S7 legends) are present. Reading the remaining legend fragments.

**Agent calls Bash**

```bash
cd  sed -n '891,892p;944,946p;1342,1344p;1445,1453p;1659,1666p' paper/10.1016-j.cub.2021.12.020.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the linked code (BWTT_PP) and the dataset's archive description.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/elifesciences-publications/BWTT_PP 2>&1 | tail -2; git clone -q https://github.com/MRIO/BWTT_PP mrio_bwtt 2>&1|tail -2; for d in BWTT_PP mrio_bwtt; do echo "== $d"; git -C $d log -1 --format='%H %ad %s'; find $d -type f -not -path '*/.git/*' | head -50; done
```

```
== BWTT_PP
d83415c17f9b61f3813214e769d2c5a20846ad36 Mon Oct 15 13:08:09 2018 +0200 Scripts for BWTT post processing
BWTT_PP/bwtt_postprocessingC_step1.txt
BWTT_PP/bwtt_postprocessingC_step2.txt
BWTT_PP/bwtt_postprocessingC_step3.txt
BWTT_PP/LICENSE
== mrio_bwtt
d83415c17f9b61f3813214e769d2c5a20846ad36 Mon Oct 15 13:08:09 2018 +0200 Scripts for BWTT post processing
mrio_bwtt/bwtt_postprocessingC_step1.txt
mrio_bwtt/bwtt_postprocessingC_step2.txt
mrio_bwtt/bwtt_postprocessingC_step3.txt
mrio_bwtt/LICENSE
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/BWTT_PP && wc -l *.txt && cat bwtt_postprocessingC_step1.txt bwtt_postprocessingC_step2.txt bwtt_postprocessingC_step3.txt | head -300
```

```
416 bwtt_postprocessingC_step1.txt
   44 bwtt_postprocessingC_step2.txt
  102 bwtt_postprocessingC_step3.txt
  562 total
% close all;
clear
close all;

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Run all bwtt-output files in this folder
% This is usefull when the output is splitted in multiple smaller files
tic
% folder = 'Y:\BWTT_output\_BWTT_raw_data\161109\';
result_foldername = '\\whiskhost\WhiskStore\BWTT_output\';

exp_date = '180427';
blocks = {'003'};

folder = [result_foldername, '_BWTT_raw_data', filesep, exp_date, filesep];

[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/BWTT_PP && sed -n 300,416p bwtt_postprocessingC_step1.txt | grep -v "^\s*%" ; echo ======; cat bwtt_postprocessingC_step2.txt bwtt_postprocessingC_step3.txt
```

```
curr_valid_tracks(current_tracks(valid_track_pos(curr_track_update))).validity_flag = 1;
                                        curr_valid_tracks(current_tracks(valid_track_pos(curr_track_update))).fit_to_angle_vector   = [];
                                        curr_valid_tracks(current_tracks(valid_track_pos(curr_track_update))).fit_error           = 999;
                                    end
                                    curr_valid_tracks(current_tracks(valid_track_pos(curr_track_update))).fit_error_vector = ...
                                        [curr_valid_tracks(current_tracks(valid_track_pos(curr_track_update))).fit_error_vector ...
                                        curr_valid_tracks(current_tracks(valid_track_pos(curr_track_update))).fit_error];
                                    new_angle_vector(new_data_pos(curr_track_update)) = NaN;
                                    new_x1pos_vector(new_data_pos(curr_track_update)) = NaN;
                                end
                            else
                            end
                            non_updated_tracks = setxor(current_tracks', valid_track_pos');
                            if ~isempty(non_updated_tracks)
                                for curr_non_updated_track = size(non_updated_tracks, 2): -1: 1
                                    curr_valid_tracks(non_updated_tracks(curr_non_updated_track)).missed_frames = ...
                                        curr_valid_tracks(non_updated_tracks(curr_non_updated_track)).missed_frames + 1;
                                    curr_valid_tracks(non_updated_tracks(curr_non_updated_track)).fit_to_angle_vector   = [];
                                    curr_valid_tracks(non_updated_tracks(curr_non_updated_track)).fit_error             = 999;
                                    if curr_valid_tracks(non_updated_tracks(curr_non_updated_track)).missed_frames > missed_frames_threshold
[... 218 more lines not kept]
```

**Agent**

The linked code is whisker-tracking post-processing only (commit d83415c). Now the dataset's archive description.

**Agent calls Bash**

```bash
cd  ls datasets 2>/dev/null | grep -i 42nk; grep -ril "42nk" --include=*.yaml --include=*.md . 2>/dev/null | grep -v "^./transcripts" | head; curl -sL -m 30 "https://doi.org/10.25493/42NK-RYF" -o $TMPDIR/ds.html -w "%{http_code} %{url_effective}\n"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  cat papers/match/ebrains-42nk-ryf.yaml | head -60; grep -n -i -B2 -A12 "42nk" targets/ebrains_choices.yaml | head -40
```

```
# Whether each paper EBRAINS:42nk-ryf names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: ebrains
  id: 42nk-ryf
date: '2026-12-15'
papers:
- doi: 10.1016/j.cub.2021.12.020
  relation: IsDocumentedBy
  checks:
    text: false
  verdict: partial
  by: agent
  reason: The dataset's creators are the paper's first, second and last authors, and it holds Purkinje cell complex and simple spikes from Crus1 and Crus2 with tracked spontaneous whisking, the recordings behind the paper's spike-whisker findings. The paper's text was not available, so it is uncertain whether its sessions are all here; its left-right symmetry analyses need bilateral whisker traces while the dataset gives movement averaged across whiskers, and its optogenetic, cerebellar nuclei and tracer data are not in the dataset.
  evidence:
  - source: Abstract (Europe PMC)
    quote: complex spike activity is correlated with a prominent left-right symmetry of spontaneous whisker movements within parts, but not all, of Crus1 and Crus2
  - source: Abstract (Europe PMC)
    quote: Optogenetic stimulation of climbing fibers in the areas with high and low correlations resulted in symmetric and asymmetric whisker movements
  - source: archive metadata
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -rn -A8 "42nk-ryf\|42NK-RYF" papers/manifest.yaml | head -30; python3 - <<'E'
import re,os
t=open(os.environ['TMPDIR']+'/ds.html',errors='ignore').read()
print(len(t)); print(re.findall(r'<title>(.*?)</title>',t)); 
for m in re.findall(r'content="([^"]{40,})"',t)[:5]: print(m)
E
```

```
4419:  ebrains-42nk-ryf:
4420-  - doi: 10.1016/j.cub.2021.12.020
4421-    status: stored
4422-    version: version of record, with its supplements
4423-    source: PDF supplied by a person
4424-    pdf: true
4425-    supplements: 2
4426-  - doi: 10.1016/j.celrep.2020.107867
4427-    status: stored
4390
['EBRAINS - Knowledge Graph Search', 'EBRAINS Knowledge Graph Search']
width=device-width,initial-scale=1,maximum-scale=1, minimum-scale=1
```

**Agent calls Bash**

```bash
curl -sL -m 30 "https://search.kg.ebrains.eu/api/groups/public/documents/ebbe3627-7411-4e8f-966f-3f12a050b5e4" | python3 -c "
import json,sys
d=json.load(sys.stdin); 
def walk(o,k=''):
  if isinstance(o,dict):
    for a,b in o.items(): walk(b,k+'/'+a)
  elif isinstance(o,list):
    for b in o[:3]: walk(b,k)
  elif isinstance(o,str) and len(o)>3 and any(s in k.lower() for s in ['title','description','value']): print(k,':',o[:1500])
walk(d)" | head -40
```

Result: the fetched text is not kept.

**Agent**

Dataset is described as 233 Purkinje cells with whisker traces averaged across whiskers and spike times; no nuclei, optogenetic or tracer data are mentioned. Checking the schema before writing.

**Agent calls Bash**

```bash
cd  python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'))
c=s['properties']['claims']['items']; print(json.dumps(c,indent=1)[:6000])
print(json.dumps(s.get('\$defs',s.get('definitions',{})),indent=1)[:5000])"
```

```
{
 "type": "object",
 "additionalProperties": false,
 "required": [
  "id",
  "statement",
  "source"
 ],
 "properties": {
  "id": {
   "description": "Stable within the file, e.g. fig2b.",
   "type": "string",
   "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"
  },
  "statement": {
   "description": "The finding in one or two sentences, in words. Not a copy of the figure.",
   "type": "string",
   "minLength": 1
  },
  "source": {
[... 227 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -m5 "^[a-z]" claims/modi-2019.yaml; sed -n 50,75p claims/modi-2019.yaml
```

```
73:schema_version: 2
74:paper: doi:10.3389/fpsyt.2019.00513
75:claims:
1104:checks:
# Method details the paper leaves open, named in the criteria with the readings it allows: how
# three-chamber interaction time is measured (time in the compartment or time investigating the
# cup) and how the two sociability trials are combined; the unit of n for the in vivo analyses
# (recording file or animal); the filters (type and order) of the STA analysis and the sign of the
# MUA threshold; the STA window (1 s in the Methods, -1 to +1 s in the Results; it does not affect
# the 0 to 250 ms mean); the CEEMDAN settings and the rule for assigning IMFs to bands; the
# normalization of relative power (centering, and length in samples or seconds) and whether the
# Results' Welch method is meant instead; the length of LFP analyzed; the amplitude used for band
# occurrence counts; which region the printed band occurrence values are from; which pre-spike
# bins form the "power before spikes"; the burst-detection interval (20 to 50 ms) and spike
# detection for juxtacellular recordings; how bursting principal cells were selected.
#
# Inconsistencies in the text, kept as printed. The KO and control exploration times of Figure 1B
# are given as "111 +/- 10.2 s vs 84 +/- 6.6 s ... and 155 +/- 8.4 s vs 85.4 +/- 5.3 s ... in NLG3
# KO and control mice, respectively", read here as animal against object within each genotype.
# CA2 and CA3 half widths are printed with the same values and p (0.33 +/- 0.3 and 0.3 +/- 0.02 ms,
[... 10 more lines not kept]
```

**Agent**

Paper and data scope are clear. I'll check Figure 2H's map layout in the PDF, since the text doesn't say how the 8x4 grid maps onto the subregions.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -c "
import fitz
d=fitz.open('paper/10.1016-j.cub.2021.12.020.pdf')
for i in [4,8]:
  d[i].get_pixmap(dpi=110).save(f'p{i+1}.png')
print('ok')"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && which pdftoppm && pdftoppm -f 5 -l 5 -r 100 -png paper/10.1016-j.cub.2021.12.020.pdf p && ls p*
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2021.12.020.pdf",
 "pages": "5"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

I have what I need: full text, Methods, and S1 to S7 legends are all present; the code is whisker-tracking post-processing only. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/romano-2022.yaml",
 "content": "# Claims for Romano, Zhai, van der Horst, Mazza, Jacobs, Bauer, Wang, White & De Zeeuw (2022),\n# Current Biology 32, 654-670, \"Olivocerebellar control of movement symmetry\",\n# doi:10.1016/j.cub.2021.12.020, tested on EBRAINS 42nk-ryf (doi:10.25493/42NK-RYF).\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-21,\n# protocol as stated in docs/protocol.md (Reader), version pilot-20.\n#\n# Text read. The version of record (PDF supplied by a person, extracted to\n# paper/10.1016-j.cub.2021.12.020.txt): main text, figure legends, STAR Methods (pages e1 to e4)\n# and both supplements (supp1, the Supplemental Information with the legends of Figures S1 to S7;\n# supp2, the article with the same supplemental pages). Figure panels were not rendered (no PDF\n# renderer was available); every number used here is in the text or a legend.\n#\n# Code read. The paper links only its whisker tracking post-processing,\n# github.com/elifesciences-publications/BWTT_PP (the same as github.com/MRIO/BWTT_PP), commit\n# d83415c17f9b61f3813214e769d2c5a20846ad36 (2018). It holds three MATLAB scripts as .txt files: step 1\n# computes each tracked whisker's angle to the nose axis per frame (1 kHz) and links whiskers into\n# tracks; step 2 combines tracks and averages whiskers (its helper function is not in the\n# repository); step 3 joins the blocks into one angle trace per block and low-pass filters it at\n# 50 Hz (10th order Butterworth, filtfilt). None of the paper's analyses (coherence,\n# cross-correlation, shuffling, protraction detection, ISSR, CNN correlation) is in it. The\n# Methods say \"All data are available from the Lead Contact upon request\".\n#\n# Data the paper used, as it reports them. Awake head-fixed, restrained mice (C57BL/6J, 6 to 34\n# weeks; 31 mice for the Purkinje cell recordings of Figures 1 to 4), whisking spontaneously.\n# Whiskers on both sides filmed from above at 1 kHz; the whisker signal is the average angle of all\n# trackable whiskers per frame, left (contralateral to the recordings) and right (ipsilateral).\n# Extracellular recordings with an 8 x 4 electrode matrix (305 um spacing, a grid of about 2 x 1\n# mm) in right Crus1 and Crus2, 25 kHz, spikes sorted offline in SpikeTrain. Single Purkinje cells\n# had complex spikes (CSs) with spikelets, simple spikes (SSs) with a minimal interval of 3 ms, and\n# an SS pause of at least 8 ms after each CS; only stable recordings of at least 40 s that contained\n# whisker movements were kept. 127 Purkinje cells (349 +/- 206 s, range 49 to 1039 s) and 73\n# cerebellar nuclei neurons (CNNs, 351 +/- 228 s), with 35 simultaneously recorded PC and CNN\n# pairs. Optogenetics in 5 mice (ChrimsonR in the left inferior olive, 595 nm light on eight\n# locations of right Crus1/Crus2, 50 stimulations per location, with light near the mouse as a\n# control, and in some mice a fiber in the olive). Anterograde trans-synaptic tracing\n# (AAV-CAGsm-myc) in Crus1/Crus2 and AAV9-hSyn-FLEX-tdTomato in the cerebellar nuclei of 3\n# Gad2-ires-Cre and 3 VGluT2-ires-Cre mice, read on histological sections.\n#\n# Dataset. The archive describes ebrains-42nk-ryf (\"Simple and complex spikes of cerebellar Purkinje\n# cells and simultaneously tracked whisker voluntary movement\") as 233 single Purkinje cell units\n# recorded in Crus I and Crus II of awake head-fixed mice (6 to 34 weeks) during free whisking, with\n# spike times from SpikeTrain and the whisker movement \"averaged across whiskers\" as a time series.\n# It mentions no CNN, optogenetic or histological data. Which of its 233 units are the paper's 127,\n# whether its whisker traces are given per side (the symmetry claims need left and right), and\n# whether it gives each cell's electrode position on the grid (claim fig2h) are the author's to\n# find. Claims on CNNs, optogenetics and tracing are listed because they are main findings.\n#\n# Method details the paper leaves open, named in the criteria with the readings it allows: how a\n# whisking epoch and its onset are defined, and when an epoch counts as \"with CSs\"; whether the\n# Figure 1 Z score is of the coherence in CS epochs or of the with-minus-without difference; the\n# xcorr normalization and lag range of the 25 ms windows, and which window gives the 125 ms count\n# of Figure 2 (after the CS, or around it); what \"maximal Z score\" is for Figure 2F and 2H (largest\n# value or largest absolute value); how the 8 x 4 grid maps onto medial and lateral Crus1 and\n# Crus2; the type and order of the 30 Hz protraction filter; how a protraction is tied to a CS;\n# how the two Gaussian kernels (5 and 20 ms) of the ISSR are combined; the analysis windows of the\n# optogenetic Z scores; and which stimulation sites are which subregion. The paper reports no test\n# for the phase distribution (fig1b), the latency distribution (fig2g), the spatial map (fig2h)\n# or the ISSR grading (fig4); the criteria fix one and say so.\n#\n# Inconsistencies in the text, kept as printed. The ISSR \"middle\" group is \"within 0.5 SD above or\n# below the mean\" in the Results and \"within 1 SD of the overall ISSR\" in the Methods. The Figure 2\n# count window is \"the 125 ms around the CSs\" in the Results and \"the first 125 ms after the CS\" in\n# the legend. The Figure 2H legend groups all of Crus1 with lateral Crus2 as positive, while the\n# Results call lateral Crus1 intermediate. The Methods cite the anatomical map as \"Figure 2C\"; it\n# is Figure 2H. The Results say the Figure 7 tracer was injected \"in 6 mice\"; the Methods say five\n# mice (two medial Crus2, three elsewhere), and 14 mice in all for the anatomy.\nschema_version: 2\npaper: doi:10.1016/j.cub.2021.12.020\nclaims:\n- id: fig1b-in-phase-at-high-coherence\n  statement: Left and right whisker movements can switch from out-of-phase to in-phase, and during\n    epochs of high left-right coherence (MSC above 0.9) the phase difference between the two sides\n    is concentrated near zero (8 mice).\n  source: Results, Onset of symmetric whisking is associated with occurrence of CSs and vice versa,\n    paragraph 1; Figure 1A and 1B\n  quote: can suddenly change from, for example, an almost perfectly out-of-phase to an inphase state\n    with zero or almost no lag (Figures 1A and 1B ... Plot showing the distribution of phase\n    differences of the whisker movements during the epochs of high coherence (i.e.,\n    magnitude-squared coherence or MSC > 0.9). Shaded lines indicate individual mice (n = 8)\n  criterion: Wavelet coherence of the left and right whisker angle traces with MATLAB wcoherence\n    (Methods, Statistics and visualization), its phase (the angle of the wavelet cross-spectrum)\n    taken at every time and frequency point between 3 and 30 Hz where MSC exceeds 0.9 (Figure 1B\n    legend; the 3 to 30 Hz band from Figure 1C legend and Methods), pooled per mouse. The paper\n    reports no test; fixed here, the distribution is binned in pi/8 bins from -pi to pi (a plotting\n    choice). Reproduced when the bin holding zero, or one adjacent to it, is the mode of the\n    average distribution and of the distribution of at least 6 of the 8 mice; partially reproduced\n    when it holds for the average only.\n- id: fig1d-coherence-higher-with-cs\n  statement: Left-right whisker coherence (3 to 30 Hz) in the first 500 ms after the onset of\n    whisking is higher in whisking epochs associated with CSs than in those without, across 127\n    Purkinje cells (paired t test, p < 0.001).\n  source: Results, Onset of symmetric whisking is associated with occurrence of CSs and vice versa,\n    paragraph 1; Figure 1C and 1D\n  quote: The average level of left-right coherence (during the first 500 ms after the beginning of\n    the whisker movements) was higher in whisking epochs with CSs (p < 0.001, paired t test)\n  statistics:\n  - test: paired t test\n    p: 0.001\n    p_relation: \"<\"\n    n: 127 Purkinje cells\n  criterion: Per cell, MSC from wcoherence averaged over 3 to 30 Hz (Methods; Figure 1C legend) and\n    over 0 to 500 ms after movement onset, averaged over the cell's epochs with CSs and over those\n    without; paired t test across cells. The paper does not define a whisking epoch or its onset,\n    nor when an epoch is \"with CSs\". Readings for the onset, (a) the start of a protraction larger\n    than 3 degrees (the Methods' protraction rule, 30 Hz low-pass) after at least 200 ms without\n    one (the pre-onset span of the Figure 6 baseline), (b) the same after at least 500 ms without\n    one (the analysis window); readings for \"with CSs\", (i) one or more CSs in 0 to 500 ms after\n    onset (the window the Results name as when CSs were observed), (ii) one or more CSs anywhere in\n    the epoch. Reproduced when, under one reading, the mean with CSs is higher with p < 0.001;\n    partially reproduced when it is higher with p < 0.05 only.\n- id: fig1d-difference-in-whisking-band\n  statement: The excess coherence of CS epochs over epochs without CSs is specific to the whisking\n    frequency band (3 to 30 Hz), larger there than at 1 to 3 Hz and at 30 to 300 Hz, which do not\n    differ from each other.\n  source: Figure 1D legend\n  quote: The coherence level of epochs with CSs minus those without CS was higher specifically in the\n    frequency band of whisking (right) (wf, whisking frequencies = 3–30 Hz indicated in gray; lf,\n    lower frequencies = 1–3 Hz in black, hf, higher frequencies = 30–300 Hz in white; one-way ANOVA,\n    p < 0.001; post hoc test Bonferroni correction wf-lf and wf-hf, p < 0.001; lf-hf, p > 0.05)\n  statistics:\n  - about: across the three frequency bands\n    test: one-way ANOVA\n    p: 0.001\n    p_relation: \"<\"\n  - about: wf against lf and wf against hf\n    test: post hoc test\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Bonferroni\n  - about: lf against hf\n    test: post hoc test\n    p: 0.05\n    p_relation: \">\"\n    corrected: Bonferroni\n  depends_on:\n  - fig1d-coherence-higher-with-cs\n  criterion: Per cell, the with-CS minus without-CS MSC in 0 to 500 ms averaged over each band (1 to\n    3, 3 to 30, 30 to 300 Hz, as in the legend), epochs as fixed in fig1d-coherence-higher-with-cs\n    under the reading that reproduced it (all readings shown). One-way ANOVA over the three bands\n    with Bonferroni-corrected pairwise tests (t tests, the post hoc test the paper names only by its\n    correction). Reproduced when the ANOVA has p < 0.001, the 3 to 30 Hz band is higher than each\n    other band at corrected p < 0.001, and lf against hf has corrected p > 0.05.\n- id: fig1f-coherence-zscore-counts\n  statement: Against 100 shuffles of CS timing, 17 of 127 Purkinje cells have more left-right\n    coherence than expected by chance (mean Z score above 2 over the first 500 ms) in whisking\n    epochs with CSs, and 8 have less (Z below -2).\n  source: Results, Onset of symmetric whisking is associated with occurrence of CSs and vice versa,\n    paragraph 1; Figure 1E to 1G\n  quote: In 17 out of the 127 cells, the mean difference in Z score during the first 500 ms, i.e., the\n    period at which on average the CSs were observed, was higher than 2 ... In contrast, only 8\n    Purkinje cells showed the opposite relation\n  expected:\n  - quantity: cells with mean Z above 2 in 0 to 500 ms\n    value: 17\n    tolerance: 1.7\n    unit: cells of 127\n  - quantity: cells with mean Z below -2 in 0 to 500 ms\n    value: 8\n    tolerance: 0.8\n    unit: cells of 127\n  depends_on:\n  - fig1d-coherence-higher-with-cs\n  criterion: CS times shuffled 100 times by permuting the inter-CS intervals and adding their\n    cumulative sum to the first CS (Figure S1B; the Methods use the same shuffle for Figures 1 to\n    4); at each time point the Z score of the observed coherence against the mean and SD of the\n    shuffles (Methods, Statistics and visualization), averaged over 0 to 500 ms; cells counted at Z\n    above 2 and below -2. Epochs as in fig1d-coherence-higher-with-cs. What is Z scored is open,\n    (a) the 3 to 30 Hz coherence of the epochs with CSs, (b) the with-minus-without difference\n    (\"mean difference in Z score\"). If the units selected from the dataset are not 127, the counts\n    are compared as fractions of the cells analysed (13.4% and 6.3%, each with a 10% relative\n    tolerance). Reproduced when, under one reading, both counts are within tolerance.\n- id: fig1i-ss-not-different\n  statement: At the population level, SS modulation in the 500 ms after movement onset does not\n    differ between whisking epochs with and without CSs (p = 0.149, Wilcoxon matched-pairs signed\n    rank test).\n  source: Results, Onset of symmetric whisking is associated with occurrence of CSs and vice versa,\n    paragraph 1; Figure 1H and 1I\n  quote: The difference in SS modulation (from 0 to 500 ms after the movement onset) was not\n    significant at population level (p = 0.149, Wilcoxon matched-paired signed test)\n  statistics:\n  - test: Wilcoxon matched-paired signed test\n    p: 0.149\n    n: 127 Purkinje cells\n  depends_on:\n  - fig1d-coherence-higher-with-cs\n  criterion: A claim of absence, judged on the paper's test. Per cell, mean SS rate in 0 to 500 ms\n    after movement onset in epochs with CSs and in epochs without (epochs as in\n    fig1d-coherence-higher-with-cs, same reading); two-sided Wilcoxon signed-rank test across cells.\n    Reproduced when p >= 0.05, not reproduced when p < 0.05; the median paired difference is\n    reported either way. The paper does not say how \"modulation\" is scaled (rate, or rate minus\n    the pre-onset baseline); the raw rate is the main test, baseline subtraction (-200 to -100 ms)\n    a variant.\n- id: fig2e-crosscorr-zscore-counts\n  statement: Left-right whisker cross-correlation increases around the CS in 34 of 127 Purkinje\n    cells (Z above 2 in 125 ms), indicating symmetric movement, and decreases in 21 of 127 (Z below\n    -2), indicating asymmetric movement.\n  source: Results, Onset of symmetric whisking is associated with occurrence of CSs and vice versa,\n    paragraph 2; Figure 2E legend\n  quote: The level of cross-correlation was increased around the time of a CS occurrence in 34 out of\n    127 cells (Z score > 2 in the 125 ms around the CSs) ... in 21 out of 127 cells, a CS was\n    associated with a decrease in symmetry\n  expected:\n  - quantity: cells with Z above 2\n    value: 34\n    tolerance: 3.4\n    unit: cells of 127\n  - quantity: cells with Z below -2\n    value: 21\n    tolerance: 2.1\n    unit: cells of 127\n  criterion: As in Figure S1 and the Methods. Around each CS, -500 to +500 ms cut into 40 windows of\n    25 ms; in each window the cross-correlogram of left and right whisker traces (MATLAB xcorr) and\n    its maximum value; averaged over the cell's CSs; the same for 100 shuffles of the CS times\n    (inter-CS intervals permuted, Figure S1B); Z per window from the shuffle mean and SD; cells\n    sorted by the mean Z of the windows in the first 125 ms after the CS (Figure 2E legend) and\n    counted at above 2 and below -2. Open, the xcorr normalization ('coeff' is the reading that\n    makes windows comparable; 'none' a variant) and lag range (all lags within the 25 ms window);\n    the 125 ms window, (a) 0 to 125 ms after the CS (legend), (b) the five windows centred on the\n    CS (Results, \"around\"). If the units analysed are not 127, the counts are compared as\n    fractions (26.8% and 16.5%, 10% relative tolerance). Reproduced when, under one reading, both\n    counts are within tolerance.\n- id: fig2g-symmetry-change-after-cs\n  statement: The latency of the largest change in cross-correlation Z score relative to the CS is\n    roughly normally distributed around the CS, with the change often following it, and in the 55\n    cells with Z above 2 or below -2 it occurs after the CS.\n  source: Results, Onset of symmetric whisking is associated with occurrence of CSs and vice versa,\n    paragraph 2; Figure 2G legend\n  quote: the timing of the maximal change of Z score, relative to the CS time, was approximately\n    normally distributed with the highest symmetry often occurring after the CS (Figure 2G). This\n    became particularly evident when considering only the 55 cells showing a significant correlation\n  expected:\n    quantity: cells with Z above 2 or below -2\n    value: 55\n    tolerance: 5.5\n    unit: cells of 127\n  depends_on:\n  - fig2e-crosscorr-zscore-counts\n  criterion: Per cell, the latency of the largest change of Z between two consecutive 25 ms windows\n    (the differential of the Z score, Figure 2G legend), from fig2e-crosscorr-zscore-counts under\n    the reading that reproduced it. \"Largest change\" is read as the largest absolute differential.\n    The paper reports no test; fixed here, reproduced when the median latency of the significant\n    cells (Z above 2 or below -2) is after the CS (above 0 ms) and more of them have positive than\n    negative latencies, and their number is within tolerance; the latency distribution of all\n    cells is shown.\n- id: fig2h-spatial-map\n  statement: Cells whose CSs go with more left-right symmetry (positive Z) lie in medial Crus1 and\n    lateral Crus2, cells with negative Z concentrate in medial Crus2, and lateral Crus1 is\n    intermediate.\n  source: Results, Onset of symmetric whisking is associated with occurrence of CSs and vice versa,\n    paragraph 3; Figure 2H\n  quote: it was possible to distinguish areas populated with cells with positive Z scores (such as\n    medial Crus1 and lateral Crus2) from other areas where negative Z scores tended to be\n    concentrated (medial Crus2) (Figure 2H). The Z scores of CS responses in lateral Crus1 showed an\n    intermediate level\n  depends_on:\n  - fig2e-crosscorr-zscore-counts\n  criterion: Each cell's maximal Z score (fig2e) placed at its electrode on the 8 x 4 grid (Methods,\n    Anatomical maps). Needs each cell's grid position. The paper does not say which electrodes are\n    medial or lateral Crus1 or Crus2; the reading taken is the grid split in half along its long\n    axis into Crus1 and Crus2 and in half along its short axis into medial and lateral, both\n    orientations of the long axis shown. \"Maximal Z score\" is read as (a) the largest Z over the\n    windows, or (b) the Z of largest absolute value, signed. The paper reports no test; fixed here,\n    reproduced when, under one reading, the mean Z of medial Crus2 cells is the lowest of the four\n    subregions and negative, and those of medial Crus1 and lateral Crus2 are positive and above that\n    of lateral Crus1; partially reproduced when medial Crus2 is lowest only.\n- id: fig3-subset-larger-faster-protractions\n  statement: In a subset of Purkinje cells, CS-related whisker protractions are larger and faster\n    than protractions taken after shuffling CS times, but this does not appear in the average over\n    all recordings.\n  source: Results, CS activity and kinematics of whisker protractions, paragraph 1; Figure 3A to 3H\n  quote: In a subset of Purkinje cell recordings, we found that CSs were associated with larger and\n    faster whisker protractions, compared with those selected after shuffling the CS times (Figure\n    3). However, this was not apparent when we averaged all recordings\n  criterion: Protractions as in the Methods and Figure S2, whisker angle low-pass filtered at 30 Hz\n    (type and order open; a zero-phase Butterworth is used, the filter family of the paper's code),\n    segments of positive velocity between a minimum and the next maximum with amplitude above 3\n    degrees, double pumps (two such segments in succession) left out, each resampled to 1000 points\n    of normalized duration 1, velocity its first derivative. How a protraction is tied to a CS is\n    open, (a) the CS falls within the protraction, (b) the protraction is the first to start after\n    the CS. Z per phase point of the average CS-related protraction against 100 CS shuffles\n    (Methods). Subset, at least one cell with a maximal Z above 2 for both angle and velocity on\n    one side. Population, the mean Z over all cells stays between -2 and 2 at every phase (the\n    Methods' chance limits; the 1st to 99th percentile band of the Figure 3A legend is a variant).\n    Reproduced when both hold under one reading.\n- id: fig3kl-velocity-zscore-counts\n  statement: The velocity profile of CS-related protractions differs from shuffled data in 35 of\n    127 cells for the ipsilateral (right) whiskers and 27 of 127 for the contralateral (left), the\n    most extreme Z scores being for faster ipsilateral protractions.\n  source: Results, CS activity and kinematics of whisker protractions, paragraph 1; Figure 3K and 3L\n  quote: (35 out of 127 cells for the ipsilateral side compared with 27 out 127 of the contralateral\n    side) (Figures 3K and 3L) ... Note that the most extreme Z score values are observed for faster\n    right whisker protraction\n  expected:\n  - quantity: cells with velocity Z beyond chance, ipsilateral (right) whiskers\n    value: 35\n    tolerance: 3.5\n    unit: cells of 127\n  - quantity: cells with velocity Z beyond chance, contralateral (left) whiskers\n    value: 27\n    tolerance: 2.7\n    unit: cells of 127\n  depends_on:\n  - fig3-subset-larger-faster-protractions\n  criterion: Velocity Z profiles as in fig3-subset-larger-faster-protractions under the reading that\n    reproduced it. Which cells are counted is open, (a) maximal velocity Z above 2 (bigger and\n    faster), (b) maximal Z above 2 or minimal Z below -2 (the pie charts count both). If the units\n    analysed are not 127, the counts are compared as fractions (27.6% and 21.3%, 10% relative\n    tolerance). Reproduced when, under one reading, both counts are within tolerance and the\n    largest velocity Z of any cell is on the right side.\n- id: figs3-ss-during-cs-protractions\n  statement: Averaged over the 127 Purkinje cells, SS activity is higher at the beginning and end of\n    CS-related whisker protractions and lower in the middle.\n  source: Figure S3D legend\n  quote: The average SS activity of the 127 PCs tend to be higher at the beginning and end of\n    CS-related whisker protractions and lower in the middle\n  depends_on:\n  - fig3-subset-larger-faster-protractions\n  criterion: SS rate over the normalized duration of the CS-related right-side protractions (Figure\n    S3 shows the right side), per cell then averaged. The paper reports no test; fixed here, the\n    normalized duration is split in thirds and the claim is reproduced when the population mean SS\n    rate of the middle third is below those of the first and last thirds, and more cells than not\n    show the same order (Wilcoxon signed-rank, middle against the mean of the outer thirds, p <\n    0.05).\n- id: fig4-cells-with-three-issr-groups\n  statement: 82 of the 127 Purkinje cells had CS-related protractions in all three groups of pre-CS\n    instantaneous SS rate (low, middle, high) and were used for the ISSR analysis.\n  source: Results, SS rate before a CS predicts the magnitude of whisker protractions, paragraph 2\n  quote: Most (82 out of 127) Purkinje cell recordings contained all three groups during whisker\n    movements and could be used for this analysis\n  expected:\n    quantity: cells with all three ISSR groups\n    value: 82\n    tolerance: 8.2\n    unit: cells of 127\n  depends_on:\n  - fig3-subset-larger-faster-protractions\n  criterion: ISSR as in the Methods and Figure S4, the reciprocal of each SS interval placed at the\n    interval midpoint, smoothed with Gaussian kernels of 5 and 20 ms and interpolated to 1 ms; the\n    pre-CS ISSR is its mean over the 5 ms before the CS. Low is more than 0.5 SD below the mean of\n    the cell's ISSR, high more than 0.5 SD above. Open, how the two kernels are combined, (a) the\n    mean of the two smoothed series, (b) one convolution after the other, kernel size read as the\n    Gaussian SD; and the middle group, (i) within 0.5 SD (Results), (ii) within 1 SD (Methods). A\n    cell counts when each group holds at least one CS-related protraction. If the units analysed are\n    not 127, the count is compared as a fraction (64.6%, 10% relative tolerance). Reproduced when,\n    under one reading, the count is within tolerance.\n- id: fig4-higher-issr-larger-protractions\n  statement: CS-related whisker protractions are larger and faster on both sides when the SS rate\n    just before the CS is higher, the effect being largest on the amplitude of ipsilateral (right)\n    protractions.\n  source: Results, SS rate before a CS predicts the magnitude of whisker protractions, paragraph 2;\n    Figure 4\n  quote: CS-related whisker protractions were larger in amplitude and faster in velocity for both\n    ipsilateral and contralateral whisker movements when the ISSR was higher around the CS timing\n    (Figure 4). Notably, the preceding ISSR had the largest impact on the amplitude of the\n    ipsilateral whisker movement\n  depends_on:\n  - fig4-cells-with-three-issr-groups\n  criterion: In the cells with all three groups, per cell and side, the average CS-related\n    protraction of each group (fig3 and fig4-cells-with-three-issr-groups, same readings), its\n    amplitude (end minus start angle, Figure S2B) and peak velocity, and their maximal Z against\n    100 shuffles grouped the same way (Methods). The paper reports no test; fixed here, reproduced\n    when the median across cells of amplitude and of peak velocity rises from low to middle to high\n    on both sides and, for amplitude, the high minus low difference in median maximal Z is larger\n    on the right side than on the left; partially reproduced when the order holds on one side or\n    for one measure only. A Friedman test across the three groups is reported as support.\n- id: fig4-low-issr-at-chance\n  statement: Only CS-related protractions with a low pre-CS ISSR do not differ from shuffled data\n    (population Z within plus or minus 2); those with middle and high pre-CS ISSR have average Z\n    scores well beyond 2.\n  source: Results, SS rate before a CS predicts the magnitude of whisker protractions, paragraph 2;\n    Figure 4A, 4E, 4I, 4M and 4D, 4H, 4L, 4P\n  quote: only the CS-related whisker protractions with a low ISSR were not significantly different\n    from the corresponding randomized data (at a population level, the low pre-CS ISSR Z scores did\n    not exceed ±2; Figures 4A, 4E, 4I, and 4M). Middle and high pre-CS ISSRs were associated with\n    average Z scores that abundantly exceeded ±2\n  depends_on:\n  - fig4-cells-with-three-issr-groups\n  criterion: Population mean Z profile over the normalized protraction for each group, side and\n    measure (angle and velocity), from 100 shuffles grouped the same way (Methods). Reproduced when,\n    under one reading of fig4-cells-with-three-issr-groups, the low-group profiles stay within -2\n    and 2 at every phase for both sides and both measures, and the middle and high profiles exceed\n    2 in absolute value somewhere for both sides and both measures; partially reproduced when the\n    pattern holds for one side or one measure.\n- id: fig5-opto-cs-latency-and-pause\n  statement: Optogenetic stimulation of climbing fibers evokes CSs within 3 to 6 ms in nearly all\n    trials when the recorded Purkinje cell is near the fiber, always followed by an SS pause of at\n    least 20 ms.\n  source: Results, Optogenetically induced CSs drive either symmetric or asymmetric whisker movement,\n    paragraph 1; Figure 5A to 5D and S5\n  quote: Optogenetic stimulation induced CSs within 3–6 ms in nearly all trials when the recorded\n    Purkinje cell was close to the optic fiber (Figures 5A–5D and S5). This always resulted in a SS\n    pause lasting at least 20 ms\n  expected:\n  - quantity: lower bound of CS latency range\n    value: 3\n    tolerance: 0.3\n    unit: ms\n  - quantity: upper bound of CS latency range\n    value: 6\n    tolerance: 0.6\n    unit: ms\n  criterion: Needs optogenetic recordings, which the archive's description does not list. Reproduced\n    when, in cells near the fiber, the evoked CS latencies lie within 2.7 to 6.6 ms (the range\n    widened by 10% of each bound), CSs follow at least 90% of stimuli (\"nearly all\", fixed here),\n    and every evoked CS is followed by an SS pause of at least 20 ms.\n- id: fig5gh-opto-symmetry-by-location\n  statement: Climbing fiber stimulation in medial and lateral Crus1 and lateral Crus2 mostly evokes\n    symmetric left-right whisker movements, while stimulation in medial Crus2 evokes asynchronous\n    bilateral movements (5 mice).\n  source: Results, Optogenetically induced CSs drive either symmetric or asymmetric whisker movement,\n    paragraph 1; Figure 5E to 5H and S5C, S5D\n  quote: Symmetric whisker movements on the left and right were predominantly induced when\n    stimulating medial and lateral Crus1, as well as lateral Crus2 (Figures 5G and S5D). Instead,\n    asynchronous, bilateral whisker movements were induced when stimulating medial Crus2\n  criterion: Needs optogenetic whisker data, which the archive's description does not list. As in\n    the Methods, per trial the left-right cross-correlogram in 25 ms sliding windows, its most\n    extreme peak kept with its sign; per location the Z of the 50 trials' mean against 100 groups of\n    50 trials drawn from all 8 locations. Open, the window summarized (readings 0 to 125 ms as in\n    Figure 2, or 0 to 400 ms, the span shown) and the subregion of each of the 8 sites. Reproduced\n    when, under one reading, the medial Crus2 site has the lowest mean Z across the 5 mice and is\n    negative, and the Crus1 and lateral Crus2 sites have positive mean Z.\n- id: fig5-lateral-crus1-ipsilateral-only\n  statement: Stimulating the rostrolateral part of lateral Crus1 can also evoke movements of the\n    ipsilateral whiskers only.\n  source: Results, Optogenetically induced CSs drive either symmetric or asymmetric whisker movement,\n    paragraph 1\n  quote: stimulation of the rostrolateral part of lateral Crus1 could also elicit ipsilateral\n    movements only\n  criterion: Needs optogenetic whisker data. Fixed here, reproduced when, in at least one mouse, the\n    mean evoked movement after rostrolateral Crus1 stimulation exceeds 3 degrees (the Methods'\n    protraction threshold) on the right side and stays below it on the left within 0 to 400 ms.\n- id: figs5b-not-antidromic\n  statement: CSs evoked by light on the cerebellar cortex peak earlier than those evoked by light on\n    the olivary somata, so they are not produced by antidromic activation of olivary neurons.\n  source: Results, Optogenetically induced CSs drive either symmetric or asymmetric whisker movement,\n    paragraph 1; Figure S5B\n  quote: the fact that the light stimulation of the cerebellar cortex induces a response peak that\n    starts before the peak induced by olivary neuron stimulation indicates that CSs are not\n    generated by antidromic activation of olivary neurons\n  criterion: Needs optogenetic recordings with cortical and olivary stimulation. Reproduced when the\n    CS probability after cortical stimulation rises and peaks earlier than after olivary\n    stimulation, within the first 7 ms (the inset of Figure S5B).\n- id: fig6-cnn-coherence-correlation\n  statement: The firing of cerebellar nuclei neurons correlates with left-right whisker coherence\n    after movement onset, positively in 23 of 73 CNNs and negatively in 24 of 73.\n  source: Results, Bidirectional modulation of cerebellar nuclei activity encodes CSs and synchronous\n    whisker movements, paragraph 1; Figure 6C and 6F\n  quote: In 23 out of the 73 CNNs, we found a significant positive correlation (Figures 6C–6F) ... In\n    24 out of 73 CNNs, we found a significant negative correlation instead\n  expected:\n  - quantity: CNNs with positive correlation\n    value: 23\n    tolerance: 2.3\n    unit: cells of 73\n  - quantity: CNNs with negative correlation\n    value: 24\n    tolerance: 2.4\n    unit: cells of 73\n  criterion: Needs CNN recordings, which the archive's description does not list. As in the\n    Methods, per movement epoch the maximum MSC over 3 to 30 Hz and the CNN spike density (1 ms\n    bins, 8 ms Gaussian kernel), both in 10 ms bins from -200 to +400 ms around movement onset;\n    Pearson R across epochs on the diagonal of the 60 x 60 matrix; significant when any R in 0 to\n    300 ms lies more than two SDs from the mean of R in -200 to -100 ms (above for positive, below\n    for negative; the Results say \"two SDs above the mean\"). Epochs as in\n    fig1d-coherence-higher-with-cs. Reproduced when, under one reading, both counts are within\n    tolerance.\n- id: figs6-cnn-bidirectional-around-cs\n  statement: Around the CSs of simultaneously recorded Purkinje cells, CNN activity is modulated in\n    both directions, some CNNs increasing and others decreasing their firing (35 pairs).\n  source: Results, Bidirectional modulation of cerebellar nuclei activity encodes CSs and synchronous\n    whisker movements, paragraph 2; Figure S6C\n  quote: We also observed a bidirectional modulation when CNN spike activity was aligned to the CS\n    timing of simultaneously recorded PCs\n  criterion: Needs the 35 PC and CNN pairs. Per pair, the CNN peri-CS histogram; the paper gives no\n    window or test, so fixed here, the mean rate in 0 to 50 ms after the CS against -200 to -100\n    ms. Reproduced when at least one pair increases and one decreases by more than two SDs of the\n    baseline bins.\n- id: fig7-contralateral-projections\n  statement: Anterograde trans-synaptic tracing from Crus1 and lateral Crus2 labels the contralateral\n    cerebellar nuclei and mossy fiber terminals in the contralateral cerebellar cortex, whereas\n    injections in medial Crus2 do not.\n  source: Results, Regions related to whisker symmetry share anatomical connections with the\n    contralateral cerebellum, paragraph 1; Figure 7\n  quote: labeling in the contralateral cerebellar nuclei was found following injections in\n    mediolateral Crus1, as well as lateral Crus1 and Crus2, but not following those in medial Crus2\n  criterion: Histology, which the archive's description does not list. Reproduced when every\n    injection outside medial Crus2 shows contralateral nuclear or cortical labeling and no medial\n    Crus2 injection does.\n- id: figs7-glutamatergic-contralateral\n  statement: Contralateral projections from the cerebellar nuclei arise from glutamatergic neurons,\n    as nuclear injections label the contralateral side in VGluT2-Cre but not Gad2-Cre mice.\n  source: Results, Regions related to whisker symmetry share anatomical connections with the\n    contralateral cerebellum, paragraph 1; Figure S7\n  quote: Contralateral projections via the cerebellar nuclei likely originate from glutamatergic\n    neurons as injections directly into the cerebellar nuclei only led to contralateral labeling in\n    Vglut2-cre, but not Gad2-cre mice\n  criterion: Histology, which the archive's description does not list. Reproduced when the VGluT2-Cre\n    injections show contralateral labeling and the Gad2-Cre injections show none.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/romano-2022.yaml paper/10.1016-j.cub.2021.12.020.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -i "rather\|—" claims/romano-2022.yaml; grep -n ": .*: " claims/romano-2022.yaml | grep -v "^\s*#" | head; git status --short
```

```
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? claims/romano-2022.yaml
?? scripts
```

**Agent**

I wrote `claims/romano-2022.yaml` with 22 claims. The checker passes it with 0 problems: 22 claims, 22 quotes and 5 statistical values found in the text.

**Text read.** The version of record (Current Biology 32, 654–670): main text, figure legends, STAR Methods (e1 to e4), and both supplements, which carry the legends of Figures S1 to S7. Nothing the claims need is missing. No PDF page was opened because no renderer was installed; every number used is in the text or a legend.

**Code read.** The paper links one repository, `elifesciences-publications/BWTT_PP` (the same as `MRIO/BWTT_PP`), commit d83415c. It holds only the whisker-tracking post-processing: each whisker's angle to the nose axis, averaged across whiskers, then a 50 Hz Butterworth low-pass. It fixes how the whisker signal is made and nothing else. None of the analyses behind the findings is in it, and the data are "available upon request".

**Claims.**
- 22 claims, all with quotes. 7 carry expected values, all cell counts except the 3 to 6 ms CS latency range.
- 3 carry statistics, 5 tests in all: the paired t test for coherence (p < 0.001); the one-way ANOVA with Bonferroni post hoc tests across frequency bands (p < 0.001, and p > 0.05 for low against high frequencies); and the Wilcoxon test for simple spikes (p = 0.149).
- All 22 have criteria.
- 8 claims need data the archive description doesn't list: 4 on optogenetics, 2 on cerebellar nuclei neurons and 2 on tracing. The archive describes 233 Purkinje cells with whisker traces "averaged across whiskers". It is for the author to find out which units are the paper's 127, whether the traces are given per side (the symmetry claims need left and right), and whether electrode positions are there (needed for the spatial map claim).

**Details the paper leaves open, with the readings named:**
- **Whisking epoch onset:** a protraction over 3° after at least 200 ms without one, or after at least 500 ms.
- **Epoch "with CSs":** a CS in the first 0 to 500 ms, or anywhere in the epoch.
- **What the Figure 1 Z score is of:** the coherence in epochs with CSs, or the with-minus-without difference.
- **Window for the Figure 2 counts:** 0 to 125 ms after the CS (legend) or centred on it (Results). The xcorr normalization is open too: 'coeff', with 'none' as a variant.
- **"Maximal Z score":** the largest value, or the largest absolute value.
- **Grid to subregions:** which of the 8 x 4 electrodes are medial or lateral Crus1 and Crus2 is not given; the grid is split in halves, with both orientations shown.
- **Linking a protraction to a CS:** the CS falls inside the protraction, or the protraction is the first to start after it.
- **Cells counted in Figure 3K/L:** Z above 2 only, or beyond ±2.
- **Combining the 5 and 20 ms ISSR kernels:** the mean of the two smoothed series, or one after the other.
- **The ISSR "middle" group:** within 0.5 SD (Results) or within 1 SD (Methods).
- **Optogenetic Z scores:** summarized over 0 to 125 ms or 0 to 400 ms, and which of the 8 sites is which subregion.
- **No test reported:** the paper gives none for the phase distribution, the latency distribution, the spatial map, the ISSR grading or the simple spike profile. I fixed one for each in its criterion and said so.

**Inconsistencies, recorded in the file's opening comment:**
- The Results put the Figure 7 tracer injections in 6 mice; the Methods say 5.
- The Figure 2H legend groups all of Crus1 as positive; the Results call lateral Crus1 intermediate.
- The Methods cite the anatomical map as "Figure 2C"; it is 2H.

## End of run

29 turns, 5 minutes, $2.08 at API prices, result: success.
