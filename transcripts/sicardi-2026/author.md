# sicardi-2026 · author · run 50872899290

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper
```

```
<persisted-output>
Output too large (75.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cae6903e-e6ba-409c-bf7f-c0611b50a039/tool-results/b6ngkzo6c.txt

Preview (first 2KB):
Mon Dec 21 19:03:06 UTC 2026
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cae6903e-e6ba-409c-bf7f-c0611b50a039/tool-results/b6ngkzo6c.txt"
}
```

```
1	Mon Dec 21 19:03:06 UTC 2026
2	# Protocol for an attempt
3	
4	Version: `pilot-20`. Record this version in the attempt's provenance.
5	
6	This is what agents, or people, do to attempt a target and deposit the
7	result. A target is a dataset in a public archive and a paper it names. How
8	each archive's datasets are named, versioned and read is in
9	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
10	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
11	
12	An attempt has three roles, each a separate run with a separate context:
13	
14	- The **reader** reads the paper and writes the claims file: every finding,
15	  and how each is to be tested, taken from the paper. A second reader checks
16	  it against the paper. Readers never see the dataset's data.
17	- The **author** tests the claims on the dataset. It reads the paper to
18	  understand the claims, but the claims file binds it: it cannot change a
19	  claim's statement, expected values or criterion. A method detail the file
20	  lacks it takes from the paper, citing the passage, and it asks a reader
[... 1051 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/sicardi-2026.yaml; ls paper; cat docs/archives/ebrains.md; cat papers/datasets/sicardi-2026.yaml
```

```
<persisted-output>
Output too large (51.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cae6903e-e6ba-409c-bf7f-c0611b50a039/tool-results/bjwhnsp57.txt

Preview (first 2KB):
# Claims for Sicardi, Labouré-Santavicca, Uszynski, Boumezbeur, Poupon, Vernier, Ciofi, Risold, Prévot
# & Ciobanu (2026), "A 17.2T MRI atlas and multiparametric exploration of the mouse hypothalamus reveal
# sexual dimorphism and lateralization" (preprint title "An Ultra-High-Resolution 17.2 T MRI Atlas
# (HypoAtlas) and Multimodal Pipeline to Study the Mouse Hypothalamus: Sexual Dimorphism and
# Lateralization Insights"), doi:10.64898/2026.01.08.698542, tested on EBRAINS:YWYK-MGF.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. paper/10.64898-2026.01.08.698542.txt. Its header calls it the preprint with its
# supplements, but the main text it holds is the Nature Communications "Article in Press" (doi
# 10.1038/s41467-026-79208-y, received 8 February 2026, accepted 12 October 2026): Results, Discussion,
# Methods, Table 1 and the legends of Figures 1 to 9. Three supplements: supp1, the Supplementary
# Material (Supplementary Figures 1 to 3 legends, Tables S1 to S5); supp2, the Nature Portfolio
# Reporting Summary; supp3, the Peer Review File with the authors' rebuttals. The figures could not be
# viewed (no PDF renderer in this run), so values shown only in figure panels are not recorded. The
# Source Data file the legends cite was not supplied.
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cae6903e-e6ba-409c-bf7f-c0611b50a039/tool-results/bjwhnsp57.txt"
}
```

```
1	# Claims for Sicardi, Labouré-Santavicca, Uszynski, Boumezbeur, Poupon, Vernier, Ciofi, Risold, Prévot
2	# & Ciobanu (2026), "A 17.2T MRI atlas and multiparametric exploration of the mouse hypothalamus reveal
3	# sexual dimorphism and lateralization" (preprint title "An Ultra-High-Resolution 17.2 T MRI Atlas
4	# (HypoAtlas) and Multimodal Pipeline to Study the Mouse Hypothalamus: Sexual Dimorphism and
5	# Lateralization Insights"), doi:10.64898/2026.01.08.698542, tested on EBRAINS:YWYK-MGF.
6	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
7	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
8	#
9	# Text read. paper/10.64898-2026.01.08.698542.txt. Its header calls it the preprint with its
10	# supplements, but the main text it holds is the Nature Communications "Article in Press" (doi
11	# 10.1038/s41467-026-79208-y, received 8 February 2026, accepted 12 October 2026): Results, Discussion,
12	# Methods, Table 1 and the legends of Figures 1 to 9. Three supplements: supp1, the Supplementary
13	# Material (Supplementary Figures 1 to 3 legends, Tables S1 to S5); supp2, the Nature Portfolio
14	# Reporting Summary; supp3, the Peer Review File with the authors' rebuttals. The figures could not be
15	# viewed (no PDF renderer in this run), so values shown only in figure panels are not recorded. The
16	# Source Data file the legends cite was not supplied.
17	#
18	# Code read. None. The paper links no analysis code. It names the software: Ginkgo
19	# (framagit.org/cpoupon/gkg) for diffusion; AFNI 3dTshift and 3dWarp, FSL TOPUP, ANTs, RABIES 0.5.1,
20	# FSL Melodic and dual regression, NBS 1.2 (MATLAB) and Python (nilearn 0.11.1, scipy 1.14.1,
[... 882 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la entries/fouke-2025/; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml | head -150; grep -n -i -B2 -A30 'ywyk' targets/ebrains.json | head -120
```

```
total 140
drwxr-xr-x   2 runner runner  4096 Dec 21 18:47 .
drwxr-xr-x 497 runner runner 20480 Dec 21 18:47 ..
-rw-r--r--   1 runner runner  2144 Dec 21 18:47 README.md
-rw-r--r--   1 runner runner   907 Dec 21 18:47 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 21 18:47 omr.py
-rw-r--r--   1 runner runner 79403 Dec 21 18:47 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 21 18:47 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 21 18:47 requirements.lock.txt
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
license: Apache-2.0
notebooks:
[... 209 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s 'https://data-proxy.ebrains.eu/api/v1/public/datasets/44a0194f-febb-425a-ae6a-dd1321f586d3?limit=500' > list.json; python -c "
import json;d=json.load(open('list.json'));print(d.keys())
for o in d['objects']: print(o['bytes'], o['name'])"; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -n -i -B3 -A60 '2sn7-jh7\|bczd-t18' targets/ebrains.json | grep -v etag | head -150; grep -n -i -A3 '2sn7\|bczd\|ywyk' targets/ebrains_choices.yaml
```

```
16166-   ],
16167-   "released": "2026-10-07",
16168-   "license": "Creative Commons Attribution 4.0 International",
16169:   "description": "This dataset contains resting-state functional magnetic resonance imaging (rs-fMRI) volumes acquired from 13 adult mice (6 male, 7 female) at 17.2 T under dexmedetomidine anesthesia. Each recording consists of 400 frames acquired with temporal resolution of 1.5 s for a total acquisition time of 20 minutes. Data were head-motion-corrected and normalized to the HypoAtlas ([Sicardi et al., (2026a)](https://doi.org/10.25493/BCZD-T18); [Sicardi et al., (2026b)](https://doi.org/10.25493/2SN7-JH7)). These data can serve as a reference for the resting-state functional activity of the mouse, including the hypothalamic nuclei.",
16170-   "data_descriptor": "https://data-proxy.ebrains.eu/api/permalinks/a25e413d-b3d8-4a5d-b211-34230fc4edee",
16171-   "asset_count": 51,
16172-   "size_gb": 3.2875,
16173-   "data_standards": [
16174-    "CSV",
16175-    "NIfTI",
16176-    "PNG"
16177-   ],
16178-   "files": [
16179-    {
16180-     "path": "Licence-CC-BY.pdf",
16181-     "size": 127919,
16183-    },
16184-    {
16185-     "path": "data-descriptor_dd1321f586d3.pdf",
16186-     "size": 360791,
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for d in 2SN7-JH7 BCZD-T18 YWYK-MGF; do curl -s https://api.datacite.org/dois/10.25493/$d | python -c "
import json,sys;a=json.load(sys.stdin)['data']['attributes'];print(a['doi'],a['url'],a.get('version'),a['publicationYear'],a['titles'][0]['title']);print([ (r.get('relationType'),r.get('relatedIdentifier')) for r in a['relatedIdentifiers']])"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; for k in 3162a2f8-54a9-4389-80c0-7fb0097d1db4 0f7ad746-a295-46c0-8428-67ff11a00197; do curl -s "https://data-proxy.ebrains.eu/api/v1/public/datasets/$k?limit=500" | python -c "
import json,sys;d=json.load(sys.stdin)
for o in d.get('objects',[d]): print(o.get('bytes'), o.get('name'), o.get('hash',''))"; done
```

Result: the fetched text is not kept.

**Agent**

Let me set up a Python env and inspect the atlas, labels, a motion table and one fMRI header.

**Agent calls Bash**

```bash
cd $TMPDIR; uv venv -q env 2>&1|tail -1; . env/bin/activate; uv pip install -q nibabel fsspec aiohttp requests numpy scipy pandas pypdf statsmodels scikit-learn 2>&1 | tail -2; python -c "import nibabel, fsspec; print('ok')"
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; cat > peek.py <<'EOF'
import fsspec, gzip, io, nibabel as nib, numpy as np, pandas as pd
A="https://data-proxy.ebrains.eu/api/v1/public/datasets/3162a2f8-54a9-4389-80c0-7fb0097d1db4/"
D="https://data-proxy.ebrains.eu/api/v1/public/datasets/44a0194f-febb-425a-ae6a-dd1321f586d3/"
with fsspec.open(A+"HypoAtlas_labels.txt","rb") as f: print(f.read().decode('latin1'))
with fsspec.open(A+"HypoAtlas.nii.gz","rb") as f: b=f.read()
img=nib.Nifti1Image.from_bytes(gzip.decompress(b))
print(img.shape,img.header.get_data_dtype(),img.affine, img.header.get_zooms())
a=np.asarray(img.dataobj); u,c=np.unique(a,return_counts=True); print(len(u)); print(dict(zip(u.tolist(),c.tolist())))
with fsspec.open(D+"fMRI_HypoAtlas/motCorrTables/sub-HAMBURGERSfmrirsmale1/_run_03/sub-HAMBURGERSfmrirsmale1_task-rest_run-03_bold_motion_params.csv","rb") as f: m=pd.read_csv(f)
print(m.shape); print(m.columns.tolist()); print(m.describe().T)
# header of one bold
f=fsspec.open(D+"fMRI_HypoAtlas/fMRI/sub-HAMBURGERSfmrirsmale1/_run_03/sub-HAMBURGERSfmrirsmale1_task-rest_run-03_bold_combined.nii.gz","rb").open()
g=gzip.GzipFile(fileobj=f); h=g.read(352)
hd=nib.Nifti1Header.from_fileobj(io.BytesIO(h)); print(hd)
EOF
python peek.py
```

```
################################################
# ITK-SnAP Label Description File
# File format: 
# IDX   -R-  -G-  -B-  -A--  VIS MSH  LABEL
# Fields: 
#    IDX:   Zero-based index 
#    -R-:   Red color component (0..255)
#    -G-:   Green color component (0..255)
#    -B-:   Blue color component (0..255)
#    -A-:   Label transparency (0.00 .. 1.00)
#    VIS:   Label visibility (0 or 1)
#    IDX:   Label mesh visibility (0 or 1)
#  LABEL:   Label description 
################################################
    0     0    0    0        0  0  0    "Clear Label"
  400     0   95  190        1  1  1    "vascular_organ_of_lamina_terminalis"
  401    32  178  170        1  1  1    "left_medial_preoptic_area"
  402   184   10  181     0.98  1  1    "right_medial_preoptic_area"
  403   182  182  230        1  1  1    "left_lateral_preotic_area"
  404   167  147   81        1  1  1    "right_lateral_preoptic_area"
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; wc -l *.txt; grep -n -i 'atlas integration\|DSURQE\|fMRI processing\|Functional connectivity$\|Independent component\|lateralization index\|fLi\b' 10.64898-2026.01.08.698542.txt | head -60
```

```
6630 10.64898-2026.01.08.698542.txt
31:priori assumptions. Resting-state fMRI combined with independent component analysis identified novel hypothalamic networks, demonstrating the
140:hypothalamic nuclei, identified visually based on anatomical landmarks derived from histological cross-sections, with additional guidance from previously published atlases, including the DSURQE MRI
551:Atlas integration and automated analysis. Segmentations of the
552:hypothalamic nuclei (HypoAtlas) were integrated into the DSURQE
746:segmented in the DSURQE MRI atlas, had to be excluded. Our dataset
864:to the increased contribution of small blood vessels to the bloodoxygen-level dependent (BOLD) signal96. Independent component
884:gray matter (Fig. 8d). Functional lateralization indices (fLi) did not
946:MPOA, and MPN of the hypothalamus. Structural and functional connectivity
1216:VMH, and ARH of the hypothalamus. Structural and functional connectivity
1255:work based on the DSURQE template and atlas, the resulting template
1256:was reoriented to match the DSURQE orientation using the FSL tools
1258:co-registered to the DSURQE reference space using antsRegistrationSyN, incorporating the DSURQE brain mask to improve the
1263:atlases, including the DSURQE, the Allen Brain Atlas, and the Franklin
1265:template and the DSURQE atlas exhibited a slight ventral-to-dorsal tilt
1340:between the left ROI and the left hemisphere. A structural lateralization index was defined as the difference between the right and the left
1422:fMRI processing. Raw data were denoised using the Smart Noise
1485:Independent component analysis. ICA (n = 30) was performed on
1515:designed a functional lateralization index. For each ROI, we computed
1518:for the left ROI and left hemisphere. A functional lateralization index
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n 545,575p 10.64898-2026.01.08.698542.txt; echo ----; sed -n 735,760p 10.64898-2026.01.08.698542.txt; echo ----; sed -n 855,900p 10.64898-2026.01.08.698542.txt; echo -----; sed -n 1245,1275p 10.64898-2026.01.08.698542.txt; echo ----; sed -n 1395,1560p 10.64898-2026.01.08.698542.txt
```

```
Article
https://doi.org/10.1038/s41467-026-79208-y
Nature Communications
Article in Press

=== page 6 ===
Atlas integration and automated analysis. Segmentations of the
hypothalamic nuclei (HypoAtlas) were integrated into the DSURQE
MRI atlas25–27, resulting in a hypothalamus-enriched atlas that was then
used for all subsequent analyses.
Sexual dimorphism and lateralization in the volumes of
hypothalamic nuclei
Automated segmentation of the hypothalamus was performed on a set
of high-resolution 3D T2-weighted ex vivo 17.2 T MRI acquisitions from
perfusion-fixed female (n = 7) and male (n = 7) wild-type C57BL/6J mice
(Fig.
2a1).
Consistent
with
existing
[... 284 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for u in https://www.mouseimaging.ca/repo/DSURQE_40micron/nifti/DSURQE_40micron_labels.nii https://www.mouseimaging.ca/repo/DSURQE_40micron/DSURQE_40micron_R_mapping.csv https://www.mouseimaging.ca/repo/DSURQE_40micron/nifti/DSURQE_40micron_average.nii; do curl -s -r 0-351 -o /dev/null -w "%{http_code} %{size_download} %{url_effective}\n" -L --max-time 30 $u; done
```

```
404 282 https://www.mouseimaging.ca/repo/DSURQE_40micron/nifti/DSURQE_40micron_labels.nii
404 282 https://www.mouseimaging.ca/repo/DSURQE_40micron/DSURQE_40micron_R_mapping.csv
404 282 https://www.mouseimaging.ca/repo/DSURQE_40micron/nifti/DSURQE_40micron_average.nii
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s -L --max-time 30 https://www.mouseimaging.ca/repo/ | head -50; curl -s -L --max-time 30 https://www.mouseimaging.ca/repo/DSURQE_40micron/ | head -40; curl -s --max-time 20 "https://zenodo.org/api/records?q=DSURQE&size=5" | python -c "import json,sys;d=json.load(sys.stdin);[print(h['doi'],h['metadata']['title'],[f['key'] for f in h.get('files',[])][:8]) for h in d['hits']['hits']]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://www.mouseimaging.ca/repo/DSURQE_40micron/Dorr_2008_Steadman_2013_Ullmann_2013_Richards_2011_Qiu_2016_Egan_2015_40micron/; curl -s -L $B | grep -o 'href="[^"]*"' ; curl -s -L $B/nifti/ | grep -o 'href="[^"]*"\|[0-9.]*[KMG] '
```

```
href="?C=N;O=D"
href="?C=M;O=A"
href="?C=S;O=A"
href="?C=D;O=A"
href="/repo/DSURQE_40micron/"
href="Dorr_2008_Steadman_2013_Ullmann_2013_Richards_2011_Egan_2015_40micron/"
href="ex-vivo/"
href="mappings/"
href="nifti/"
href="notes_on_DSURQE_atlas"
href="?C=N;O=D"
href="?C=M;O=A"
href="?C=S;O=A"
href="?C=D;O=A"
href="/repo/DSURQE_40micron/Dorr_2008_Steadman_2013_Ullmann_2013_Richards_2011_Qiu_2016_Egan_2015_40micron/"
href="DSURQE_40micron_average.nii"
href="DSURQE_40micron_labels.nii"
href="DSURQE_40micron_mask.nii"
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; B=https://www.mouseimaging.ca/repo/DSURQE_40micron/Dorr_2008_Steadman_2013_Ullmann_2013_Richards_2011_Qiu_2016_Egan_2015_40micron; curl -s -L $B/mappings/ | grep -o 'href="[^"]*"'; curl -s -L $B/../notes_on_DSURQE_atlas; python - <<EOF
import fsspec, nibabel as nib, io
f=fsspec.open("$B/nifti/DSURQE_40micron_labels.nii","rb").open()
h=nib.Nifti1Header.from_fileobj(io.BytesIO(f.read(352))); print(h.get_data_shape(), h.get_data_dtype(), h.get_zooms()); print(h.get_best_affine()); print(h['sform_code'],h['qform_code'])
EOF
```

```
href="?C=N;O=D"
href="?C=M;O=A"
href="?C=S;O=A"
href="?C=D;O=A"
href="/repo/DSURQE_40micron/Dorr_2008_Steadman_2013_Ullmann_2013_Richards_2011_Qiu_2016_Egan_2015_40micron/"
href="DSURQE_40micron_R_mapping.csv"
href="DSURQE_40micron_itksnap_mapping.txt"
href="DSURQE_40micron_itksnap_mapping_ABIcolours.txt"
href="DSURQE_40micron_itksnap_mapping_ABIcolours_nudged.txt"
href="old/"
Based on the following atlases:
* Dorr et.al., 2008, High resolution three-dimensional brain atlas using an average magnetic resonance image of 40 adult C57Bl/6J mice.
* Steadman et.al., 2014, Genetic effects on cerebellar structure across mouse models of autism using a magnetic resonance imaging atlas.
* Ullmann et.al., 2013, A segmentation protocol and MRI atlas of the C57BL/6J mouse neocortex.
* Richards et.al, 2011, Segmentation of the mouse hippocampal formation in magnetic resonance images.
* Shannon Egan (2015) – added olfactory bulb segmentation based on data from the Allen Brain Institute 
* Lily Qiu (2016) – added the medial amygdala and medial preoptic area

Compared to DSURE
=================
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://www.mouseimaging.ca/repo/DSURQE_40micron/Dorr_2008_Steadman_2013_Ullmann_2013_Richards_2011_Qiu_2016_Egan_2015_40micron; curl -s -L $B/mappings/DSURQE_40micron_R_mapping.csv | tee dsurqe_map.csv | head -5; wc -l dsurqe_map.csv; grep -n 'Table 1' paper/*.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 200,545p paper/10.64898-2026.01.08.698542.txt | tr '\n' ' ' | fold -w 250; echo; cat dsurqe_map.csv | cut -d, -f1-5
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://www.mouseimaging.ca/repo/DSURQE_40micron/Dorr_2008_Steadman_2013_Ullmann_2013_Richards_2011_Qiu_2016_Egan_2015_40micron; curl -s -L $B/mappings/DSURQE_40micron_itksnap_mapping.txt > itk.txt; wc -l itk.txt; grep -v '^#' itk.txt | awk '{$2=$3=$4=$5=$6=$7="";print}' | tr -s ' ' | tr '\n' ';' | head -c 9000; echo; tail -5 dsurqe_map.csv
```

```
352 itk.txt
0 "Clear Label";1 "dentate nucleus right";2 "Label 2";3 "nucleus interpositus left";4 "thalamus left";5 "olfactory bulbs right";7 "striatum right";8 "corpus callosum right";9 "colliculus: superior right";10 "periaqueductal grey";11 "fimbria left";12 "internal capsule left";14 "cerebral peduncle left";15 "fastigial nucleus right";17 "striatum left";18 "corticospinal tract/pyramids left";19 "facial nerve (cranial nerve 7) right";20 "medial lemniscus/medial longitudinal fasciculus right";21 "anterior lobule white matter right";22 "fornix left";23 "anterior commissure: pars posterior right";24 "Cingulate cortex: area 24a right";25 "fasciculus retroflexus right";26 "Cingulate cortex: area 24a' right";27 "Cingulate cortex: area 24b right";28 "Cingulate cortex: area 24b' right";29 "Cingulate cortex: area 25 right";30 "Cingulate cortex: area 29a right";31 "anterior lobule white matter left";32 "lobules 1-2: lingula and central lobule (ventral) left";33 "lobule 3 white matter left";34 "lobules 4-5: culmen (ventral and dorsal) left";35 "Cingulate cortex: area 29b right";36 "lobule 6: declive left";37 "Cingulate cortex: area 29c right";38 "lobule 8: pyramis left";39 "Cingulate cortex: area 30 right";40 "lobule 10: nodulus left";41 "Cingulate cortex: area 32 right";42 "Amygdalopiriform transition area right";43 "colliculus: inferior left";44 "globus pallidus right";45 "cerebellar peduncle: middle right";46 "Primary auditory cortex right";47 "trunk of arbor vita left";48 "Secondary auditory cortex: dorsal area right";49 "Secondary auditory cortex: ventral area right";50 "Caudomedial entorhinal cortex right";51 "amygdala right";52 "basal forebrain right";53 "medial septum right";54 "fundus of striatum right";55 "nucleus accumbens right";56 "Cingulum right";57 "lateral ventricle right";58 "Claustrum right";59 "stria terminalis right";60 "Cortex-amygdala transition zones right";61 "mammillary bodies left";62 "Claustrum: dorsal part right";65 "Dorsal nucleus of the endop
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'EOF'
import fsspec, io, pypdf
D="https://data-proxy.ebrains.eu/api/v1/public/datasets/44a0194f-febb-425a-ae6a-dd1321f586d3/"
with fsspec.open(D+"data-descriptor_dd1321f586d3.pdf","rb") as f: r=pypdf.PdfReader(io.BytesIO(f.read()))
print("\n".join(p.extract_text() for p in r.pages))
EOF
```

```
Title: HypoAtlas - fMRI| version: 1  
1 
 
DATA DESCRIPTOR 
TITLE  
17.2 T resting-state fMRI dataset from adult mouse brains normalized to the HypoAtlas 
AUTHORS  
Pierre Labouré-Santavicca1,3, Alicia Sicardi2,3, Vincent Prévot1*, Luisa Ciobanu2* 
AFFILIATIONS 
1 CEA, NeuroSpin, Paris-Saclay University, CNRS, Gif-sur-Yvette, France  
2Univ. Lille, Inserm, CHU Lille, Development and Plasticity and the Neuroendocrine Brain, Lille Neurosci-
ence & Cognition, UMR_S1172, Lille, France  
3These authors contributed equally: Pierre Labouré-Santavicca and Alicia Sicardi 
CORRESPONDING AUTHOR(S):  
Luisa Ciobanu: [removed: an e-mail address] 
Vincent Prevot: [removed: an e-mail address] 
SUMMARY 
This dataset contains resting-state functional magnetic resonance imaging (rs-fMRI) volumes acquired 
from 13 adult mice (6 male, 7 female) at 17.2 T under dexmedetomidine anesthesia. Each recording con-
sists of 400 frames acquired with temporal resolution of 1.5 s for a total acquisition time of 20 minutes.  
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n -i 'framewise\|edge cutoff\|RABIES\|censor\|CSF' paper/10.64898-2026.01.08.698542.txt | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 5205,5285p paper/10.64898-2026.01.08.698542.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p entries/sicardi-2026; cat > entries/sicardi-2026/hypo.py <<'EOF'
"""Loading and measures for the rs-fMRI of Sicardi et al. (2026) on EBRAINS:YWYK-MGF (v1).

Every file is streamed into memory from the EBRAINS data proxy (docs/archives/ebrains.md); nothing
is written to disk.

Sources of the parameters (the paper is the Nature Communications text under paper/, "Methods"):
- Atlas: the HypoAtlas segmentation (EBRAINS doi:10.25493/2SN7-JH7, v1) merged into the DSURQE
  40 um labels ("Segmentations of the hypothalamic nuclei (HypoAtlas) were integrated into the
  DSURQE MRI atlas", Results, Atlas integration). Both are on the same 40 um grid (checked in the
  notebook). HypoAtlas labels replace DSURQE labels where they overlap: an assumption, as the paper
  does not say how the two were merged; it is the reading that keeps the 24 nuclei whole.
- The non-hypothalamic ROIs are the DSURQE structures Table 1 lists (numbers 101 to 243), matched by
  name; the claims file names this list (fig8a, figs3, fc-subiculum-mpoa).
- Resampling of the atlas to the functional grid by nearest neighbour: the claims file
  (fig8b-excluded-nuclei criterion).
- Exclusion of nuclei with < 6 voxels (left plus right) within the intersection of all subjects'
  masks: Methods, fMRI processing. The intersection is of the voxels nonzero in every run (the
  claims file's reading; the RS2-Net masks are not deposited).
- Smoothing 0.3 mm FWHM, band-pass 0.01-0.1 Hz, linear detrending, six motion parameters and mean
  CSF regressed, edge volumes removed (20 volumes, Methods; or 20 s, Reporting Summary): the claims
  file's "FC pipeline" (Methods, fMRI processing; Reporting Summary).
- Frame censoring at framewise displacement 0.05 mm: the Reporting Summary lists it under "Volume
  censoring" ("RABIES 0.5.1: 0.05 mm framewise displacement threshold"). FD is computed here as the
  mean displacement of the brain voxels between frames from the deposited rigid parameters
  (translations in mm, rotations in radians about the brain centroid): an assumption that
  approximates RABIES's voxelwise FD, which is not deposited.
- Order of the temporal steps follows RABIES 0.5.1 confound correction: censoring, detrending,
  band-pass (censored frames interpolated linearly before filtering: a standard choice, RABIES uses
  Lomb-Scargle), edge cut, censored frames removed, confound regression. The filter is a
  Butterworth band-pass of order 5 applied forward and backward (nilearn's default order, used by
  RABIES; a standard choice).
- The CSF regressor is the mean over the DSURQE ventricle labels (lateral, third, fourth ventricles,
  cerebral aqueduct) within the run's nonzero voxels: an assumption standing for RABIES's
  commonspace CSF mask, which is derived from the DSURQE labels and is not deposited.
- Spatial smoothing is linear and the temporal steps are linear for a fixed censoring pattern, so
  ROI means of the smoothed data are taken first and the temporal steps are applied to the ROI
  series. This gives the same ROI series as cleaning every voxel and then averaging.
"""
import gzip
import io
import re

import fsspec
import nibabel as nib
import numpy as np
import pandas as pd
from scipy import ndimage, signal

PROXY = "https://data-proxy.ebrains.eu/api/v1/public/datasets/"
FMRI_KG = "44a0194f-febb-425a-ae6a-dd1321f586d3"  # EBRAINS:YWYK-MGF v1
ATLAS_KG = "3162a2f8-54a9-4389-80c0-7fb0097d1db4"  # EBRAINS:2SN7-JH7 v1, HypoAtlas segmentation
DSURQE = ("https://www.mouseimaging.ca/repo/DSURQE_40micron/"
          "Dorr_2008_Steadman_2013_Ullmann_2013_Richards_2011_Qiu_2016_Egan_2015_40micron/")
TR = 1.5

# HypoAtlas label values (HypoAtlas_labels.txt) to Table 1 abbreviations; side None for midline.
HYPO = {400: ("VOLT", None), 401: ("MPOA", "L"), 402: ("MPOA", "R"), 403: ("LPO", "L"),
        404: ("LPO", "R"), 405: ("VMPO", "L"), 406: ("VMPO", "R"), 407: ("MnPO", None),
        408: ("AVPV", "L"), 409: ("AVPV", "R"), 410: ("VLPO", "L"), 411: ("VLPO", "R"),
        412: ("MPN", "L"), 413: ("MPN", "R"), 414: ("PeVN", "L"), 415: ("PeVN", "R"),
        416: ("PVH", "L"), 417: ("PVH", "R"), 418: ("SCN", "L"), 419: ("SCN", "R"),
        420: ("SO", "L"), 421: ("SO", "R"), 422: ("AHA", "L"), 423: ("AHA", "R"),
        424: ("LA", "L"), 425: ("LA", "R"), 426: ("LHA", "L"), 427: ("LHA", "R"),
        428: ("VMH", "L"), 429: ("VMH", "R"), 430: ("ARH", "L"), 431: ("ARH", "R"),
        432: ("DMH", "L"), 433: ("DMH", "R"), 434: ("ME", None), 435: ("PH", "L"),
        436: ("PH", "R"), 437: ("PMv", "L"), 438: ("PMv", "R"), 439: ("PMd", "L"),
        440: ("PMd", "R"), 441: ("SuM", None), 442: ("MBs", "L"), 443: ("MBs", "R"),
        444: ("ZI", "L"), 445: ("ZI", "R")}
TABLE1_HYPO = ["AHA", "ARH", "AVPV", "DMH", "LA", "LHA", "LPO", "MBs", "ME", "MnPO", "MPN", "MPOA",
               "PeVN", "PH", "PMd", "PMv", "PVH", "SCN", "SO", "SuM", "VLPO", "VMH", "VMPO", "VOLT"]

# Table 1, numbers 101 to 243: the non-hypothalamic regions "used and present in the analyses",
# by their DSURQE names (Table 1 spelling where it differs is noted).
TABLE1_OTHER = [
    "CA1Oriens", "CA1LMol", "CA1Rad", "CA2Py", "CA2Oriens", "CA2Rad", "CA3Oriens", "CA3Rad",
    "SLu", "MoDG", "GrDG", "PoDG", "CA1Py",
    "ventral tegmental area", "substantia nigra", "amygdala", "striatum", "nucleus accumbens",
    "basal forebrain", "bed nucleus of stria terminalis", "colliculus: inferior",
    "colliculus: superior", "globus pallidus", "interpedunclar nucleus", "lateral septum",
    "midbrain", "olfactory peduncle", "olfactory tubercle", "periaqueductal grey", "pons",
    "pontine nucleus", "pre-para subiculum", "stria medullaris", "stria terminalis", "thalamus",
    "anterior lobule (lobules 4-5)", "simple lobule (lobule 6)", "flocculus (FL)",
    "Cingulate cortex: area 24a", "Cingulate cortex: area 24a'", "Cingulate cortex: area 24b",
    "Cingulate cortex: area 25", "Cingulate cortex: area 29a", "Cingulate cortex: area 29b",
    "Cingulate cortex: area 29c", "Cingulate cortex: area 30", "Cingulate cortex: area 32",
    "Primary auditory cortex", "Secondary auditory cortex: dorsal area",
    "Secondary auditory cortex: ventral area", "Caudomedial entorhinal cortex", "Claustrum",
    "Dorsal nucleus of the endopiriform", "Dorsolateral entorhinal cortex", "Dorsal tenia tecta",
    "Frontal cortex: area 3", "Intermediate nucleus of the endopiriform claustrum",
    "Insular region: not subdivided", "Lateral parietal association cortex",
    "Primary motor cortex", "Medial entorhinal cortex", "Piriform cortex",
    "Primary somatosensory cortex: barrel field", "Primary somatosensory cortex: dysgranular zone",
    "Primary somatosensory cortex: forelimb region", "Primary somatosensory cortex: trunk region",
    "Secondary somatosensory cortex", "Temporal association area", "Primary visual cortex",
    "Primary visual cortex: monocular area", "Secondary visual cortex: lateral area",
    "Secondary visual cortex: mediomedial area",
    "Ventral nucleus of the endopiriform claustrum", "Ventral tenia tecta",
    "Anterior olfactory nucleus", "subiculum", "Medial amygdala"]
CSF_NAMES = ["lateral ventricle", "third ventricle", "fourth ventricle", "cerebral aqueduct"]


def open_url(url):
    return fsspec.open(url, "rb", block_size=2**22).open()


def fmri_files():
    """List the dataset's files from the data proxy: {(subject, run): (bold path, motion path)}."""
    with open_url(PROXY + FMRI_KG + "?limit=500") as f:
        objs = pd.read_json(f, typ="series")["objects"]
    names = [o["name"] for o in objs]
    out = {}
    for n in names:
        m = re.search(r"sub-(\w+?)_task-rest_run-(\d+)_bold_combined\.nii\.gz$", n)
        if m:
            sub, run = m.group(1), int(m.group(2))
            mot = n.replace("/fMRI/", "/motCorrTables/").replace("_bold_combined.nii.gz",
                                                                   "_bold_motion_params.csv")
            assert mot in names, mot
            out[(sub, run)] = (n, mot)
    return out, objs


def load_nifti(url):
    with open_url(url) as f:
        raw = f.read()
    return nib.Nifti1Image.from_bytes(gzip.decompress(raw) if url.endswith(".gz") else raw)


def load_dsurqe_names():
    """DSURQE label value -> (structure name, side) from the ITK-SNAP mapping."""
    with open_url(DSURQE + "mappings/DSURQE_40micron_itksnap_mapping.txt") as f:
        txt = f.read().decode("latin1")
    out = {}
    for line in txt.splitlines():
        if line.startswith("#") or not line.strip():
            continue
        val = int(line.split()[0])
        name = line.split('"')[1]
        side = None
        if name.endswith(" left"):
            name, side = name[:-5], "L"
        elif name.endswith(" right"):
            name, side = name[:-6], "R"
        out[val] = (name, side)
    return out


def load_atlas():
    """Merged atlas on the 40 um grid: (label array, affine, {label: (name, side, group)})."""
    hyp = load_nifti(PROXY + ATLAS_KG + "/HypoAtlas.nii.gz")
    dsq = load_nifti(DSURQE + "nifti/DSURQE_40micron_labels.nii")
    h = np.asarray(hyp.dataobj).astype(np.int32)
    d = np.rint(np.asarray(dsq.dataobj)).astype(np.int32)
    assert h.shape == d.shape and np.allclose(hyp.affine, dsq.affine)
    names = {k: (v[0], v[1], "other") for k, v in load_dsurqe_names().items()}
    for k, v in HYPO.items():
        names[k] = (v[0], v[1], "hypo")
    merged = np.where(h > 0, h, d)
    return merged, h, d, hyp.affine, names


def func_index(atlas_shape, atlas_affine, func_shape, func_affine):
    """Nearest-neighbour index of each functional voxel centre into the atlas grid."""
    ijk = np.indices(func_shape[:3]).reshape(3, -1)
    xyz = func_affine[:3, :3] @ ijk + func_affine[:3, 3:4]
    a = np.linalg.inv(atlas_affine)
    aijk = np.rint(a[:3, :3] @ xyz + a[:3, 3:4]).astype(int)
    ok = np.all((aijk >= 0) & (aijk < np.array(atlas_shape)[:, None]), axis=0)
    return aijk, ok


def resample_labels(labels, atlas_affine, func_shape, func_affine):
    aijk, ok = func_index(labels.shape, atlas_affine, func_shape, func_affine)
    out = np.zeros(int(np.prod(func_shape[:3])), labels.dtype)
    out[ok] = labels[aijk[0, ok], aijk[1, ok], aijk[2, ok]]
    return out.reshape(func_shape[:3])


def smooth_sigma(zooms, fwhm=0.3):
    """Gaussian sigma in voxels for a FWHM in mm (claims file: 0.3 mm FWHM)."""
    return [fwhm / (2 * np.sqrt(2 * np.log(2))) / z for z in zooms]


def load_run(path):
    """Stream one BOLD run; return (float32 4D array, affine, zooms)."""
    img = load_nifti(PROXY + FMRI_KG + "/" + path)
    data = np.asarray(img.dataobj, dtype=np.float32)
    return data, img.affine, img.header.get_zooms()


def load_motion(path):
    with open_url(PROXY + FMRI_KG + "/" + path) as f:
        return pd.read_csv(f, index_col=0)


def framewise_displacement(mot, coords_mm):
    """Mean displacement (mm) of brain voxels between consecutive frames (assumption, see module).

    mot: DataFrame with mov1-3 (mm) and rot1-3 (radians); coords_mm: (n, 3) voxel positions
    relative to the brain centroid. Small-angle rigid motion: d = dt + dw x r.
    """
    t = mot[["mov1", "mov2", "mov3"]].to_numpy()
    w = mot[["rot1", "rot2", "rot3"]].to_numpy()
    dt, dw = np.diff(t, axis=0), np.diff(w, axis=0)
    sub = coords_mm[:: max(1, len(coords_mm) // 5000)]
    disp = dt[:, None, :] + np.cross(dw[:, None, :], sub[None, :, :])
    return np.concatenate([[0.0], np.linalg.norm(disp, axis=2).mean(axis=1)])


def bandpass(x, censor=None, low=0.01, high=0.1, order=5):
    """Linear detrend, then Butterworth band-pass forward and backward along axis 0.

    Censored frames (boolean mask, True = removed) are replaced by linear interpolation
    before filtering and are dropped later by the caller.
    """
    x = np.asarray(x, float)
    t = np.arange(len(x))
    keep = np.ones(len(x), bool) if censor is None else ~censor
    A = np.c_[np.ones(keep.sum()), t[keep]]
    beta, *_ = np.linalg.lstsq(A, x[keep], rcond=None)
    x = x - np.c_[np.ones(len(x)), t] @ beta
    if censor is not None and censor.any():
        for j in range(x.shape[1]):
            x[~keep, j] = np.interp(t[~keep], t[keep], x[keep, j])
    sos = signal.butter(order, [low, high], btype="band", fs=1 / TR, output="sos")
    return signal.sosfiltfilt(sos, x, axis=0)


def clean(roi_ts, confounds, censor, edge):
    """RABIES-order cleaning of ROI series (T x R) with confounds (T x C).

    Returns the cleaned series with edge frames and censored frames removed.
    """
    y = bandpass(roi_ts, censor)
    c = bandpass(confounds, censor)
    T = len(y)
    keep = np.zeros(T, bool)
    keep[edge:T - edge] = True
    if censor is not None:
        keep &= ~censor
    y, c = y[keep], c[keep]
    c = np.c_[np.ones(len(c)), c - c.mean(0)]
    beta, *_ = np.linalg.lstsq(c, y, rcond=None)
    return y - c @ beta


def fisher_z(ts):
    r = np.corrcoef(ts.T)
    np.fill_diagonal(r, np.nan)
    return np.arctanh(np.clip(r, -0.999999, 0.999999))


def bh(p):
    """Benjamini-Hochberg adjusted p-values (ignores NaN)."""
    p = np.asarray(p, float)
    out = np.full(p.shape, np.nan)
    ok = ~np.isnan(p)
    q = p[ok]
    n = len(q)
    order = np.argsort(q)
    adj = q[order] * n / np.arange(1, n + 1)
    adj = np.minimum.accumulate(adj[::-1])[::-1]
    res = np.empty(n)
    res[order] = np.minimum(adj, 1)
    out[ok] = res
    return out
EOF
date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -v '^#' itk.txt | sed 's/.*"\(.*\)".*/\1/' | sed 's/ left$//; s/ right$//' | sort -u > dnames.txt; wc -l dnames.txt; grep -i 'CA\|dentate\|gyrus\|lacun\|nigra\|tegmental\|subic\|amyg\|olfactory\|lucid' dnames.txt
```

```
184 dnames.txt
Accessory olfactory bulb: glomerular, external plexiform and mitral cell layer
Accessory olfactory bulb: granule cell layer
Amygdalopiriform transition area
Anterior olfactory nucleus
CA1Or
CA1Py
CA1Rad
CA2Or
CA2Py
CA2Rad
CA3Or
CA3Py Inner
CA3Py Outer
CA3Rad
Caudomedial entorhinal cortex
Cortex-amygdala transition zones
Medial amygdala
Olfactory bulb: external plexiform layer
Olfactory bulb: glomerular layer
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat dnames.txt | tr '\n' '|'
```

```
Accessory olfactory bulb: glomerular, external plexiform and mitral cell layer|Accessory olfactory bulb: granule cell layer|Amygdalopiriform transition area|Anterior olfactory nucleus|CA1Or|CA1Py|CA1Rad|CA2Or|CA2Py|CA2Rad|CA3Or|CA3Py Inner|CA3Py Outer|CA3Rad|Caudomedial entorhinal cortex|Cingulate cortex: area 24a|Cingulate cortex: area 24a'|Cingulate cortex: area 24b|Cingulate cortex: area 24b'|Cingulate cortex: area 25|Cingulate cortex: area 29a|Cingulate cortex: area 29b|Cingulate cortex: area 29c|Cingulate cortex: area 30|Cingulate cortex: area 32|Cingulum |Claustrum|Claustrum: dorsal part|Claustrum: ventral part|Clear Label|Cortex-amygdala transition zones|Dorsal intermediate entorhinal cortex|Dorsal nucleus of the endopiriform|Dorsal tenia tecta|Dorsolateral entorhinal cortex|Dorsolateral orbital cortex|Ectorhinal cortex|Frontal association cortex|Frontal cortex: area 3|GrDG|Insular region: not subdivided|Intermediate nucleus of the endopiriform claustrum|LMol|Label 2|Lateral orbital cortex|Lateral parietal association cortex|Medial amygdala|Medial entorhinal cortex|Medial orbital cortex|Medial parietal association cortex|Medial preoptic nucleus|MoDG|Olfactory bulb: external plexiform layer|Olfactory bulb: glomerular layer|Olfactory bulb: granule cell layer|Olfactory bulb: internal plexiform layer|Olfactory bulb: mitral cell layer|Parietal cortex: posterior area: rostral part|Perirhinal cortex|Piriform cortex|PoDG|Posterolateral cortical amygdaloid area |Posteromedial cortical amygdaloid area |Primary auditory cortex|Primary motor cortex|Primary somatosensory cortex|Primary somatosensory cortex: barrel field|Primary somatosensory cortex: dysgranular zone|Primary somatosensory cortex: forelimb region|Primary somatosensory cortex: hindlimb region|Primary somatosensory cortex: jaw region|Primary somatosensory cortex: shoulder region|Primary somatosensory cortex: trunk region|Primary somatosensory cortex: upper lip region|Primary visual cortex|Primary visual corte
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/sicardi-2026; python - <<'EOF'
s=open('hypo.py').read()
s=s.replace('''    "CA1Oriens", "CA1LMol", "CA1Rad", "CA2Py", "CA2Oriens", "CA2Rad", "CA3Oriens", "CA3Rad",
    "SLu", "MoDG", "GrDG", "PoDG", "CA1Py",
    "ventral tegmental area", "substantia nigra", "amygdala",''','''    "CA1Or", "LMol", "CA1Rad", "CA2Py", "CA2Or", "CA2Rad", "CA3Or", "CA3Rad",
    "SLu", "MoDG", "GrDG", "PoDG", "CA1Py",
    "ventral tegmental area", "substantia nigra", "amygdala",''')
s=s.replace('"Anterior olfactory nucleus", "subiculum", "Medial amygdala"]','"Anterior olfactory nucleus", "Subiculum", "Medial amygdala"]')
s=s.replace('''        name = line.split('"')[1]
''','''        name = " ".join(line.split('"')[1].split())
''')
s=s.replace('''# by their DSURQE names (Table 1 spelling where it differs is noted).''','''# by their DSURQE names. The ventral tegmental area (117) and substantia nigra (118) have no DSURQE
# label; they are kept here so that the notebook reports them as missing.''')
open('hypo.py','w').write(s)
EOF
grep -n '"anterior lobule' hypo.py
```

```
83:    "anterior lobule (lobules 4-5)", "simple lobule (lobule 6)", "flocculus (FL)",
```

**Agent**

Now a timing test on one run.

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; cat > t1.py <<'EOF'
import sys, time, resource
sys.path.insert(0,'entries/sicardi-2026')
import numpy as np, hypo
t=time.time()
files,objs=hypo.fmri_files(); print(len(files), sorted(files)[:3])
merged,h,d,aff,names=hypo.load_atlas(); print('atlas',time.time()-t)
t=time.time()
data,faff,zooms=hypo.load_run(files[('HAMBURGERSfmrirsmale1',3)][0]); print('load',time.time()-t, data.shape, zooms, data.dtype)
print(faff)
nz=(data!=0).all(-1); anyz=(data!=0).any(-1); print('nonzero all',nz.sum(),'any',anyz.sum())
print('mean in mask', data[nz].mean(), 'std over time median', np.median(data[nz].std(-1)), 'min',data.min(),'max',data.max())
lab=hypo.resample_labels(merged,aff,data.shape,faff)
u,c=np.unique(lab[nz],return_counts=True); print(len(u))
print({names[k][0]+str(names[k][1]):c_ for k,c_ in zip(u,c) if k>=400})
t=time.time()
from scipy import ndimage
sm=ndimage.gaussian_filter(data,sigma=hypo.smooth_sigma(zooms[:3])+[0]); print('smooth',time.time()-t)
print('maxrss GB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
# temporal check: mean ts spectrum
m=data[nz].mean(0); print('global mean ts first/last', m[:3], m[-3:])
EOF
python t1.py
```

```
24 [('HAMBURGERSfmrirsfemale1', 3), ('HAMBURGERSfmrirsfemale1', 4), ('HAMBURGERSfmrirsfemale2', 3)]
atlas 11.336775064468384
load 11.52603006362915 (72, 54, 55, 400) (np.float32(0.17297298), np.float32(0.35), np.float32(0.17297298), np.float32(1.5)) float32
[[ 0.17297298  0.          0.         -6.26999998]
 [ 0.          0.34999999  0.         -8.18999958]
 [ 0.          0.          0.17297298 -4.19999981]
 [ 0.          0.          0.          1.        ]]
nonzero all 72941 any 74136
mean in mask 13292.149 std over time median 592.21045 min 0.0 max 64291.45
310
{'VOLTNone': np.int64(6), 'MPOAL': np.int64(30), 'MPOAR': np.int64(32), 'LPOL': np.int64(41), 'LPOR': np.int64(45), 'VMPOL': np.int64(1), 'VMPOR': np.int64(3), 'MnPONone': np.int64(4), 'AVPVR': np.int64(1), 'VLPOL': np.int64(2), 'VLPOR': np.int64(2), 'MPNL': np.int64(11), 'MPNR': np.int64(11), 'PeVNR': np.int64(5), 'PVHL': np.int64(7), 'PVHR': np.int64(9), 'SCNL': np.int64(1), 'SCNR': np.int64(2), 'SOL': np.int64(3), 'SOR': np.int64(2), 'AHAL': np.int64(25), 'AHAR': np.int64(21), 'LAL': np.int64(5), 'LAR': np.int64(6), 'LHAL': np.int64(86), 'LHAR': np.int64(89), 'VMHL': np.int64(33), 'VMHR': np.int64(33), 'ARHL': np.int64(10), 'ARHR': np.int64(8), 'DMHL': np.int64(14), 'DMHR': np.int64(19), 'MENone': np.int64(6), 'PHL': np.int64(12), 'PHR': np.int64(14), 'PMvL': np.int64(2), 'PMvR': np.int64(3), 'PMdL': np.int64(1), 'PMdR': np.int64(2), 'SuMNone': np.int64(34), 'MBsL': np.int64(31), 'MBsR': np.int64(29), 'ZIL': np.int64(51), 'ZIR': np.int64(55)}
smooth 0.8474361896514893
maxrss GB 2.385252
global mean ts first/last [13428.221 13415.468 13423.1  ] [13176.491 13173.517 13174.642]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; date -u; python - <<'EOF'
import fsspec, hashlib
B="https://www.mouseimaging.ca/repo/DSURQE_40micron/Dorr_2008_Steadman_2013_Ullmann_2013_Richards_2011_Qiu_2016_Egan_2015_40micron/"
for p in ["nifti/DSURQE_40micron_labels.nii","mappings/DSURQE_40micron_itksnap_mapping.txt"]:
    with fsspec.open(B+p,"rb") as f: b=f.read()
    print(p, len(b), hashlib.sha256(b).hexdigest())
EOF
curl -sI -L https://www.mouseimaging.ca/repo/DSURQE_40micron/Dorr_2008_Steadman_2013_Ullmann_2013_Richards_2011_Qiu_2016_Egan_2015_40micron/nifti/DSURQE_40micron_labels.nii | grep -i 'last-mod\|etag'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd entries/sicardi-2026; python - <<'EOF'
s=open('hypo.py').read()
s=s.replace('''TR = 1.5
''','''TR = 1.5
# DSURQE has no DOI or versioned release; the files read are pinned by their SHA-256
# (Last-Modified 2025-05-16 on www.mouseimaging.ca), and the loader refuses any other content.
DSURQE_SHA256 = {
    "nifti/DSURQE_40micron_labels.nii":
        "410bac00b9cb91a3d0d9376f17c2dfbbe36f37a2d100aeca8c60912cd59dd320",
    "mappings/DSURQE_40micron_itksnap_mapping.txt":
        "c19eaf378a1adebb060b6739ecc817289efedadad34f7d1bd934d809dc46c4a4",
}
''')
s=s.replace('''import gzip
import io
import re
''','''import gzip
import hashlib
import io
import re
''')
s=s.replace('''def load_nifti(url):
    with open_url(url) as f:
        raw = f.read()
    return nib.Nifti1Image.from_bytes(gzip.decompress(raw) if url.endswith(".gz") else raw)
''','''def fetch(url, sha256=None):
    """Read a whole file into memory; check its SHA-256 when one is given."""
    with open_url(url) as f:
        raw = f.read()
    if sha256 is not None:
        assert hashlib.sha256(raw).hexdigest() == sha256, url
    return raw


def load_nifti(url, sha256=None):
    raw = fetch(url, sha256)
    return nib.Nifti1Image.from_bytes(gzip.decompress(raw) if url.endswith(".gz") else raw)


def dsurqe(path):
    return fetch(DSURQE + path, DSURQE_SHA256[path])
''')
s=s.replace('''    with open_url(DSURQE + "mappings/DSURQE_40micron_itksnap_mapping.txt") as f:
        txt = f.read().decode("latin1")''','''    txt = dsurqe("mappings/DSURQE_40micron_itksnap_mapping.txt").decode("latin1")''')
s=s.replace('''    dsq = load_nifti(DSURQE + "nifti/DSURQE_40micron_labels.nii")''','''    p = "nifti/DSURQE_40micron_labels.nii"
    dsq = load_nifti(DSURQE + p, DSURQE_SHA256[p])''')
open('hypo.py','w').write(s)
EOF
grep -n sha256 hypo.py | head
```

```
133:def fetch(url, sha256=None):
137:    if sha256 is not None:
138:        assert hashlib.sha256(raw).hexdigest() == sha256, url
142:def load_nifti(url, sha256=None):
143:    raw = fetch(url, sha256)
```

**Agent calls Bash**

```bash
cd entries/sicardi-2026; cat >> hypo.py <<'EOF'


def read_runs(files, labels_func, csf_func, log=print):
    """Stream every run once and keep what the analyses need.

    labels_func: merged atlas on the functional grid (3D int); csf_func: 3D bool CSF mask.
    For each run returns a dict with the header values, the voxels nonzero in every frame,
    the smoothed series at the atlas voxels (T x V float32, V = voxels with any label), the CSF
    series of the unsmoothed data, the global mean series, the temporal mean at the atlas voxels,
    and the motion table.
    """
    vox = labels_func > 0
    out = {}
    for key in sorted(files):
        bold, mot = files[key]
        data, aff, zooms = load_run(bold)
        nonzero = (data != 0).all(axis=-1)
        csf = data[csf_func & nonzero].mean(axis=0)
        glob = data[nonzero].mean(axis=0)
        sm = ndimage.gaussian_filter(data, sigma=smooth_sigma(zooms[:3]) + [0])
        out[key] = dict(shape=data.shape, zooms=tuple(float(z) for z in zooms), affine=aff,
                        nonzero=nonzero, ts=sm[vox].T.copy(), csf=csf, glob=glob,
                        tmean=data[vox].mean(axis=-1), motion=load_motion(mot))
        del data, sm
        log(key, out[key]["shape"])
    return out
EOF
echo ok
```

```
/bin/bash: line 1: cd: entries/sicardi-2026: No such file or directory
ok
```

**Agent calls Bash**

```bash
pwd; tail -3 entries/sicardi-2026/hypo.py; ls entries/sicardi-2026/
```

```
entries/sicardi-2026
        del data, sm
        log(key, out[key]["shape"])
    return out
__pycache__
hypo.py
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/build; cat > $TMPDIR/build/cells_a.py <<'PYEOF'
CELLS = []
def md(s, tags=None): CELLS.append(("markdown", s.strip("\n"), tags or []))
def code(s, tags=None): CELLS.append(("code", s.strip("\n"), tags or []))

md(r'''
# Reproducing Sicardi et al. (2026) from EBRAINS:YWYK-MGF

**Paper.** Sicardi, Labouré-Santavicca, Uszynski, Boumezbeur, Poupon, Vernier, Ciofi, Risold, Prévot and
Ciobanu (2026), "An Ultra-High-Resolution 17.2 T MRI Atlas (HypoAtlas) and Multimodal Pipeline to Study
the Mouse Hypothalamus: Sexual Dimorphism and Lateralization Insights", doi:10.64898/2026.01.08.698542.
The claims file (`claims/sicardi-2026.yaml`) was written from the text under `paper/`, which holds the
Nature Communications Article in Press (doi:10.1038/s41467-026-79208-y) with its Supplementary Material,
Reporting Summary and Peer Review File.

**Dataset.** EBRAINS:YWYK-MGF, "17.2 T resting-state fMRI dataset from adult mouse brains normalized to
the HypoAtlas", version v1 (doi:10.25493/YWYK-MGF, Knowledge Graph id
44a0194f-febb-425a-ae6a-dd1321f586d3), read anonymously through the EBRAINS data proxy. Why this
version: the paper cites no version, and v1 is the only published version (DataCite lists one DOI, and
the registry's target list gives v1 as the latest); it is the version the paper's Data availability
section points to.

**Other inputs.** The HypoAtlas segmentation (EBRAINS doi:10.25493/2SN7-JH7, v1, Knowledge Graph id
3162a2f8-54a9-4389-80c0-7fb0097d1db4), deposited by the paper's authors for this paper; and the DSURQE
40 um labels into which the paper merged it (Results, Atlas integration), from www.mouseimaging.ca,
which has no DOI and is pinned by the SHA-256 of the two files read (`hypo.py`).

**Claims.** The dataset holds only the rs-fMRI. The ex vivo volumes, diffusion, tractography and MRS
are available from the authors on request (Data availability), so those claims are blocked.

| claim | status |
|---|---|
| fmri-dataset-link | tested |
| atlas-24-nuclei | tested (HypoAtlas segmentation, EBRAINS:2SN7-JH7) |
| fig8b-excluded-nuclei | tested |
| fc-no-sex-difference | tested |
| fig8cd-significant-connections | tested |
| fc-arh-vmh, fc-subiculum-mpoa, fc-lha-dmh | tested |
| fli-no-lateralization | tested |
| ica-no-sex-difference, fig8a-novel-hypothalamic-components, figs3-known-networks | tested with a Python substitute for FSL Melodic and dual regression (see their sections) |
| fig4-7-wdsc | blocked, data_missing (tractography not public) |
| fig2b-*, volume-no-other-dimorphism, fig2c-*, fig2d-*, md-rd-no-difference, ndi-range, fig2e-*, fig2f-*, noddi-no-sex-difference, sc-no-sex-difference, fig3bc-sli-right, fig3de-lha-connections, arh-vmh-me-structural | blocked, data_missing (ex vivo anatomy and diffusion not public) |
| fig9c-*, mrs-no-other-differences, mrs-serine-detected | blocked, data_missing (MRS not public) |
''')

code(r'''
import os, sys, time, zlib, resource
os.environ.setdefault("OMP_NUM_THREADS", "2")
import numpy as np
import pandas as pd
from scipy import stats, ndimage
from scipy.sparse.csgraph import connected_components
import hypo

SUBSET = None  # None runs every subject
PAPER = "sicardi-2026"
def seed(claim):
    return zlib.crc32(f"{PAPER}/{claim}".encode())
t0 = time.time()
pd.set_option("display.width", 200, "display.max_columns", 50, "display.max_rows", 200)
''')

md(r'''
## Files and metadata

The data proxy's file list, the dataset's subjects and runs, and the atlas files.
''')

code(r'''
files, objs = hypo.fmri_files()
print(len(objs), "objects in the dataset;", len(files), "BOLD runs, each with a motion table")
for o in objs:
    if not o["name"].startswith("fMRI_HypoAtlas/"):
        print("  other file:", o["name"], o["bytes"])
subjects = sorted({k[0] for k in files})
if SUBSET:
    subjects = subjects[:SUBSET]
    files = {k: v for k, v in files.items() if k[0] in subjects}
sex = {s: ("M" if "fmrirsmale" in s else "F") for s in subjects}
tab = pd.DataFrame([(s, sex[s], sorted(r for (ss, r) in files if ss == s)) for s in subjects],
                   columns=["subject", "sex from name", "runs"])
print(tab.to_string(index=False))
print("subjects:", len(subjects), "females:", sum(v == "F" for v in sex.values()),
      "males:", sum(v == "M" for v in sex.values()))
''')

code(r'''
merged, hyp40, dsq40, aff40, names = hypo.load_atlas()
print("atlas grid", merged.shape, "voxel", np.diag(aff40)[:3], "origin", aff40[:3, 3])
hv, hc = np.unique(hyp40[hyp40 > 0], return_counts=True)
print("HypoAtlas labels:", len(hv))
nuc = sorted({names[v][0] for v in hv})
print("distinct structures (left and right as one):", len(nuc), nuc)
''')
PYEOF
echo ok
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/build/cells_b.py <<'PYEOF'
md(r'''
## Reading the runs

Each run is streamed once (about 130 MB compressed, 680 MB as float64). The helper keeps, per run, the
voxels nonzero in every frame, the smoothed series at the atlas voxels, the CSF and global mean
series, the temporal mean image and the motion table (`hypo.read_runs`).
''')

code(r'''
first = hypo.load_run(files[sorted(files)[0]][0])
fshape, faff, fzooms = first[0].shape, first[1], first[2]
del first
labels_func = hypo.resample_labels(merged, aff40, fshape, faff)
csf_ids = [k for k, v in names.items() if v[0] in hypo.CSF_NAMES]
csf_func = np.isin(labels_func, csf_ids)
print("functional grid", fshape, "zooms", fzooms, "affine origin", faff[:3, 3])
print("atlas voxels on the functional grid:", int((labels_func > 0).sum()), "CSF voxels:", int(csf_func.sum()))
t1 = time.time()
runs = hypo.read_runs(files, labels_func, csf_func, log=lambda *a: None)
print(f"read {len(runs)} runs in {time.time() - t1:.0f} s; peak memory "
      f"{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.1f} GB")
vox = labels_func > 0
vox_labels = labels_func[vox]
''')

code(r'''
rows = []
for k, r in runs.items():
    m = r["motion"]
    rows.append(dict(subject=k[0], sex=sex[k[0]], run=k[1], frames=r["shape"][3], TR_s=r["zooms"][3],
                     voxel_mm="x".join(f"{z:.3f}" for z in r["zooms"][:3]),
                     same_affine=bool(np.allclose(r["affine"], faff)), nonzero_vox=int(r["nonzero"].sum()),
                     motion_rows=len(m), mean_signal=float(r["glob"].mean()),
                     max_abs_trans_mm=float(m[["mov1", "mov2", "mov3"]].abs().max().max()),
                     max_abs_rot=float(m[["rot1", "rot2", "rot3"]].abs().max().max())))
runtab = pd.DataFrame(rows)
print(runtab.to_string(index=False))
print("\nruns per subject:", runtab.groupby("subject").size().to_dict())
print("frames per run:", sorted(set(runtab.frames)), " TR (s):", sorted(set(runtab.TR_s)),
      " voxel sizes:", sorted(set(runtab.voxel_mm)))
print("motion table columns:", list(runs[sorted(runs)[0]]["motion"].columns))
print("subjects by sex:", runtab.drop_duplicates("subject").groupby("sex").size().to_dict())
''', ["sanity"])

md(r'''
Checks of the description against the values. The description (archive and data descriptor) says 13
mice, 6 male and 7 female, two runs of 400 frames at 1.5 s, normalized to the HypoAtlas. The data
descriptor calls the strain C57BL/6N, the paper C57BL/6J. The motion tables are antsMotionCorr
parameters through RABIES; translations are read as mm and rotations as radians (RABIES convention;
the ranges above, translations below 0.1 mm and rotations below 0.01, are consistent with it).
The functional grid and the atlas grid share their origin; the functional voxels are 0.173 x 0.35 x
0.173 mm, the in-plane resolution and slice thickness of the acquisition (Methods, fMRI acquisitions),
with the slices along the second axis.
''')

code(r'''
n_sub = runtab.subject.nunique()
print("subjects in the files:", n_sub, "| described: 13 (6 male, 7 female)")
print(runtab.drop_duplicates("subject").groupby("sex").size().rename("subjects").to_string())
''', ["finding-subject-count"])

md(r'''
### Recordings deposited twice

The global mean series, the motion tables and the temporal mean images are compared between every pair
of runs. Two copies of one recording would give correlations near 1 for the series.
''')

code(r'''
keys = sorted(runs)
G = np.array([runs[k]["glob"] for k in keys])
M = np.array([runs[k]["motion"][["mov1", "mov2", "mov3", "rot1", "rot2", "rot3"]].to_numpy().ravel() for k in keys])
common = np.all([runs[k]["nonzero"][vox] for k in keys], axis=0)
I = np.array([runs[k]["tmean"][common] for k in keys])
def offdiag_max(C):
    C = C.copy(); np.fill_diagonal(C, -np.inf)
    i, j = np.unravel_index(np.argmax(C), C.shape)
    return C[i, j], keys[i], keys[j]
print("largest correlation of global series between two runs: %.3f (%s, %s)" % offdiag_max(np.corrcoef(G)))
print("largest correlation of motion tables between two runs: %.3f (%s, %s)" % offdiag_max(np.corrcoef(M)))
CI = np.corrcoef(I)
print("largest correlation of temporal mean images between two runs: %.4f (%s, %s)" % offdiag_max(CI))
same = [CI[i, i + 1] for i in range(0, len(keys), 2) if keys[i][0] == keys[i + 1][0]]
diff = [CI[i, j] for i in range(len(keys)) for j in range(len(keys)) if keys[i][0] != keys[j][0] and i < j]
print("mean-image correlation, runs of one subject: median %.4f (range %.4f to %.4f); runs of different subjects: median %.4f (range %.4f to %.4f)"
      % (np.median(same), min(same), max(same), np.median(diff), min(diff), max(diff)))
ident = [(keys[i], keys[j]) for i in range(len(keys)) for j in range(i + 1, len(keys)) if np.array_equal(G[i], G[j])]
print("pairs of runs with identical global series:", ident)
''')

md(r'''
### Shared clock of the BOLD series and the motion tables

There is no task, so the clock is checked between the two streams that the confound regression
pairs: the framewise displacement from each motion table and the frame-to-frame change of the global
signal (DVARS of the unsmoothed global series). Motion and signal change share a clock when their
correlation peaks at lag 0.
''')

code(r'''
iv = np.argwhere(vox)
cent = iv.mean(axis=0)
coords_mm = (iv - cent) * np.array(fzooms[:3])
lags = range(-5, 6)
cc = []
for k in keys:
    fd = hypo.framewise_displacement(runs[k]["motion"], coords_mm)
    runs[k]["fd"] = fd
    dv = np.r_[0, np.abs(np.diff(runs[k]["glob"]))]
    cc.append([stats.spearmanr(fd[5:-5], np.roll(dv, -l)[5:-5])[0] for l in lags])
cc = np.array(cc)
print("median over runs of corr(FD, |d global|) by lag (frames):")
print(pd.Series(np.median(cc, axis=0), index=list(lags)).round(3).to_string())
print("runs whose largest correlation is at lag 0:", int((np.argmax(cc, axis=1) == 5).sum()), "of", len(keys))
fdall = np.concatenate([runs[k]["fd"][1:] for k in keys])
print("FD (mm): median %.4f, 95th percentile %.4f, max %.4f; frames above 0.05 mm: %d of %d (%.1f%%)"
      % (np.median(fdall), np.percentile(fdall, 95), fdall.max(), (fdall > 0.05).sum(), fdall.size, 100 * (fdall > 0.05).mean()))
print("censored frames per run:", {f"{k[0][-8:]}-{k[1]}": int((runs[k]['fd'] > 0.05).sum()) for k in keys})
''', ["sanity"])
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/build/cells_c.py <<'PYEOF'
md(r'''
## fmri-dataset-link

> The dataset holds the paper's rs-fMRI, 13 mice with two runs each of 400 volumes at TR 1.5 s,
> normalized to the HypoAtlas template, and the paper's atlas labels can be placed on it.

Alignment of the atlas with the series is checked on the temporal mean EPI image: the ventricles
(DSURQE CSF labels) are bright in T2*-weighted EPI, so the ratio of the mean image in the CSF labels to
that in the rest of the atlas should peak when the atlas is not shifted. The atlas is shifted by up to
three functional voxels along each axis.
''')

code(r'''
tm = np.mean([runs[k]["tmean"] for k in keys], axis=0)  # mean image over runs, at atlas voxels
full = np.zeros(fshape[:3], np.float32); full[vox] = tm
comm3 = np.zeros(fshape[:3], bool); comm3[vox] = common
res = {}
for ax in range(3):
    for s in range(-3, 4):
        lab = np.roll(labels_func, s, axis=ax)
        c = np.isin(lab, csf_ids) & comm3
        b = (lab > 0) & ~np.isin(lab, csf_ids) & comm3
        res[(ax, s)] = full[c].mean() / full[b].mean()
shift = pd.Series(res).unstack().rename(index={0: "x", 1: "y (slices)", 2: "z"})
print("mean EPI in CSF labels / mean EPI in other atlas labels, by atlas shift (functional voxels):")
print(shift.round(3).to_string())
print("shift with the largest ratio per axis:", shift.idxmax(axis=1).to_dict())
hyp_func = hypo.resample_labels(hyp40, aff40, fshape, faff)
print("HypoAtlas voxels on the functional grid:", int((hyp_func > 0).sum()),
      "of which nonzero in every run:", int(((hyp_func > 0) & comm3).sum()))
print("voxels nonzero in every run:", int(np.all([runs[k]["nonzero"] for k in keys], axis=0).sum()),
      "| of these outside every atlas label:",
      int((np.all([runs[k]["nonzero"] for k in keys], axis=0) & (labels_func == 0)).sum()))
print("subjects:", n_sub, "(F %d, M %d); runs per subject:" % (sum(v == "F" for v in sex.values()), sum(v == "M" for v in sex.values())),
      sorted(set(runtab.groupby("subject").size())), "; frames per run:", sorted(set(runtab.frames)),
      "; TR:", sorted(set(runtab.TR_s)))
''', ["claim:fmri-dataset-link"])

md(r'''
## atlas-24-nuclei

> A 40 um isotropic template was built from twelve ex vivo T2-weighted images, and 24 hypothalamic
> nuclei were segmented manually on it, with left and right labelled apart.

Tested on the deposited segmentation (EBRAINS:2SN7-JH7 v1). Its label names are matched to Table 1 by
hand in `hypo.HYPO` (each name is printed here with the abbreviation it was given).
''')

code(r'''
lab_names = hypo.fetch(hypo.PROXY + hypo.ATLAS_KG + "/HypoAtlas_labels.txt").decode("latin1")
rows = []
for line in lab_names.splitlines():
    if line.strip().startswith("#") or not line.strip():
        continue
    v = int(line.split()[0])
    if v == 0:
        continue
    nm = line.split('"')[1]
    rows.append(dict(value=v, file_name=nm, abbrev=hypo.HYPO[v][0], side=hypo.HYPO[v][1],
                     voxels=int((hyp40 == v).sum()), volume_mm3=round(float((hyp40 == v).sum()) * 0.04**3, 3)))
lt = pd.DataFrame(rows)
print(lt.to_string(index=False))
struct = lt.groupby("abbrev").side.apply(lambda s: "L/R" if set(s) == {"L", "R"} else "midline")
print("\ndistinct structures:", len(struct))
print("in Table 1's 24:", sorted(set(struct.index) & set(hypo.TABLE1_HYPO)), len(set(struct.index) & set(hypo.TABLE1_HYPO)))
print("not in Table 1:", sorted(set(struct.index) - set(hypo.TABLE1_HYPO)))
print("Table 1 nuclei missing:", sorted(set(hypo.TABLE1_HYPO) - set(struct.index)))
print("with left and right labels:", int((struct == "L/R").sum()), "| single midline labels:", sorted(struct[struct == "midline"].index))
print("labels whose values the segmentation holds but its label file lacks, or the reverse:",
      sorted(set(hv.tolist()) ^ set(lt.value)))
''', ["claim:atlas-24-nuclei"])

md(r'''
## fig8b-excluded-nuclei

> In the rs-fMRI images the ME, SCN, VLPO, VMPO, AVPV and PeVN were not distinguishable or were
> cropped and were excluded from the functional connectivity analysis; the VMH was partly altered by
> susceptibility artifacts but kept.

The criterion's rule: the HypoAtlas resampled to the functional grid by nearest neighbour, intersected
with the voxels nonzero in every run, and the voxels of each nucleus counted, left and right together;
< 6 is excluded (Methods, fMRI processing). As variants: the count without the intersection, and a
majority-vote resampling (the label most of a functional voxel's 40 um voxels carry), which is how a
label-aware resampler treats small structures.
''')

code(r'''
# majority-vote resampling of the HypoAtlas labels (variant)
ainv = np.linalg.inv(faff)
def func_of_atlas(idx):
    xyz = aff40[:3, :3] @ idx + aff40[:3, 3:4]
    f = np.rint(ainv[:3, :3] @ xyz + ainv[:3, 3:4]).astype(int)
    ok = np.all((f >= 0) & (f < np.array(fshape[:3])[:, None]), axis=0)
    return np.where(ok, np.ravel_multi_index(np.clip(f, 0, np.array(fshape[:3])[:, None] - 1), fshape[:3]), -1)
hidx = np.argwhere(hyp40 > 0).T
fh = np.unique(func_of_atlas(hidx)); fh = fh[fh >= 0]
# every 40 um voxel inside these functional voxels
bb0, bb1 = hidx.min(axis=1) - 10, hidx.max(axis=1) + 11
sub = np.indices(bb1 - bb0).reshape(3, -1) + bb0[:, None]
fs = func_of_atlas(sub)
keep = np.isin(fs, fh)
labs = hyp40[sub[0, keep], sub[1, keep], sub[2, keep]]
fsk = fs[keep]
maj = np.zeros(int(np.prod(fshape[:3])), int)
dfm = pd.DataFrame(dict(f=fsk, l=labs)).value_counts().reset_index()
dfm = dfm.sort_values(["f", "count"], ascending=[True, False]).drop_duplicates("f")
maj[dfm.f.to_numpy()] = dfm.l.to_numpy()
maj = maj.reshape(fshape[:3])

retained_paper = ["MPOA", "LPO", "MPN", "PVH", "SO", "AHA", "LA", "LHA", "VMH", "ARH", "DMH", "PH", "PMv",
                  "PMd", "MBs", "VOLT", "MnPO", "SuM"]
excluded_paper = ["ME", "SCN", "VLPO", "VMPO", "AVPV", "PeVN"]
rows = []
for nm in hypo.TABLE1_HYPO:
    ids = [v for v, (a, s) in hypo.HYPO.items() if a == nm]
    rows.append(dict(nucleus=nm, paper=("excluded" if nm in excluded_paper else "retained"),
                     nn_in_all_runs=int((np.isin(hyp_func, ids) & comm3).sum()),
                     nn_any=int(np.isin(hyp_func, ids).sum()),
                     majority_in_all_runs=int((np.isin(maj, ids) & comm3).sum()),
                     voxels_40um=int(np.isin(hyp40, ids).sum())))
cnt = pd.DataFrame(rows).set_index("nucleus")
for c in ["nn_in_all_runs", "nn_any", "majority_in_all_runs"]:
    cnt[c + "_kept"] = cnt[c] >= 6
print(cnt.to_string())
for c in ["nn_in_all_runs", "nn_any", "majority_in_all_runs"]:
    ex = cnt.index[cnt[c] < 6].tolist()
    print(f"\n{c}: excluded (<6) {ex}")
    print(f"  of the paper's six excluded, below 6: {sum(cnt.loc[excluded_paper, c] < 6)} of 6;"
          f" of the 18 retained, at 6 or more: {sum(cnt.loc[retained_paper, c] >= 6)} of 18;"
          f" retained below 6: {[n for n in retained_paper if cnt.loc[n, c] < 6]}")
print("\nVMH:", cnt.loc["VMH"].to_dict())
print("ARH:", cnt.loc["ARH"].to_dict())
''', ["claim:fig8b-excluded-nuclei"])
PYEOF
echo ok; date -u
```

```
ok
Mon Dec 21 19:10:44 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/build/cells_d.py <<'PYEOF'
md(r'''
## Functional connectivity: ROI series and matrices

ROIs: the HypoAtlas nuclei (the 18 the paper retains, Figures 4 to 7 and Supplementary Figure 1),
left and right apart and combined, and the DSURQE regions of Table 1 (numbers 101 to 243) on each side,
each restricted to the voxels nonzero in every run. The cleaning follows the claims file's "FC
pipeline" (`hypo.clean`): detrending, band-pass 0.01 to 0.1 Hz, edge volumes removed, six motion
parameters and the mean CSF signal regressed; frames with FD > 0.05 mm censored (Reporting Summary,
Volume censoring); the two runs of a mouse concatenated; Pearson correlation and Fisher z.

Readings run: edge cut of 20 volumes (Methods; the main reading, as the claims file lists it first) or
of 20 s, 13 volumes (Reporting Summary); with censoring (main) or without.
''')

code(r'''
roi_defs = []  # (name, group, side, label ids)
for nm in retained_paper:
    ids = [v for v, (a, s) in hypo.HYPO.items() if a == nm]
    sides = sorted({hypo.HYPO[v][1] for v in ids}, key=str)
    if sides == [None]:
        roi_defs.append((nm, "hypo", None, ids))
    else:
        for sd in ["L", "R"]:
            roi_defs.append((f"{nm}_{sd}", "hypo", sd, [v for v in ids if hypo.HYPO[v][1] == sd]))
        roi_defs.append((nm, "hypo_comb", None, ids))
missing_other = []
for nm in hypo.TABLE1_OTHER:
    ids = [v for v, (a, s, g) in names.items() if a == nm and g == "other"]
    if not ids:
        missing_other.append(nm); continue
    for v in ids:
        sd = names[v][1]
        roi_defs.append((nm if sd is None else f"{nm}_{sd}", "other", sd, [v]))
roi_vox = {}
for name, g, sd, ids in roi_defs:
    roi_vox[name] = np.flatnonzero(np.isin(vox_labels, ids) & common)
roi = pd.DataFrame([(n, g, sd, len(roi_vox[n])) for n, g, sd, ids in roi_defs], columns=["roi", "group", "side", "voxels"])
print("Table 1 regions with no DSURQE label:", missing_other)
print("ROIs with no voxel in every run, dropped:", roi.roi[roi.voxels == 0].tolist())
roi = roi[roi.voxels > 0].reset_index(drop=True)
print(roi.groupby("group").voxels.describe().to_string())
print("hypothalamic ROIs:", roi[roi.group != "other"][["roi", "voxels"]].to_string(index=False))
names_roi = roi.roi.tolist()

# ROI mean series of the smoothed data, per run
roi_ts = {k: np.stack([runs[k]["ts"][:, roi_vox[n]].mean(axis=1) for n in names_roi], axis=1) for k in keys}
mot_cols = ["mov1", "mov2", "mov3", "rot1", "rot2", "rot3"]
def zmats(edge, censor):
    Z = {}
    dropped = {}
    for s in subjects:
        parts = []
        for k in [k for k in keys if k[0] == s]:
            conf = np.c_[runs[k]["motion"][mot_cols].to_numpy(), runs[k]["csf"]]
            cen = runs[k]["fd"] > 0.05 if censor else None
            parts.append(hypo.clean(roi_ts[k], conf, cen, edge))
        ts = np.concatenate(parts)
        dropped[s] = 2 * 400 - len(ts)
        Z[s] = hypo.fisher_z(ts)
    return np.stack([Z[s] for s in subjects]), dropped
READINGS = {"20 vol, censored": (20, True), "20 vol, uncensored": (20, False),
            "13 vol (20 s), censored": (13, True), "13 vol (20 s), uncensored": (13, False)}
ZR = {}
for rd, (e, c) in READINGS.items():
    ZR[rd], dr = zmats(e, c)
    print(f"{rd}: frames kept per mouse {min(800 - v for v in dr.values())} to {max(800 - v for v in dr.values())} of 800")
MAIN = "20 vol, censored"
Z = ZR[MAIN]
males = np.array([sex[s] == "M" for s in subjects])
ri = {n: i for i, n in enumerate(names_roi)}
grp = dict(zip(roi.roi, roi.group)); side = dict(zip(roi.roi, roi.side))
iu = np.triu_indices(len(names_roi), 1)
print("Fisher z over all mice and ROI pairs: min %.2f, median %.3f, max %.2f" % (np.nanmin(Z), np.nanmedian(Z), np.nanmax(Z)))
''')
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/build/cells_e.py <<'PYEOF'
md(r'''
## fc-no-sex-difference

> Functional connectivity does not differ between males and females, within the hypothalamus or
> between the hypothalamus and the rest of the brain.

Two-tailed Mann-Whitney U test of male against female Fisher z for every pair of hypothalamic ROIs
(left and right apart) and every pair of a hypothalamic ROI with a non-hypothalamic ROI,
Benjamini-Hochberg over all of them (the deciding family); each network apart as a variant; NBS (t
threshold 3.0, 5000 permutations) as a variant that does not decide.
''')

code(r'''
hyp_sep = [n for n in names_roi if grp[n] == "hypo"]
oth = [n for n in names_roi if grp[n] == "other"]
pairs_hh = [(a, b) for i, a in enumerate(hyp_sep) for b in hyp_sep[i + 1:]]
pairs_ho = [(a, b) for a in hyp_sep for b in oth]
def mw_pairs(Zs, pairs):
    v = np.array([Zs[:, ri[a], ri[b]] for a, b in pairs]).T  # mice x pairs
    p = stats.mannwhitneyu(v[males], v[~males], alternative="two-sided", axis=0).pvalue
    d = v[males].mean(axis=0) - v[~males].mean(axis=0)
    return p, d
def sexdiff(Zs, label):
    p1, d1 = mw_pairs(Zs, pairs_hh); p2, d2 = mw_pairs(Zs, pairs_ho)
    q_all = hypo.bh(np.r_[p1, p2]); q1 = hypo.bh(p1); q2 = hypo.bh(p2)
    allp = pairs_hh + pairs_ho; d = np.r_[d1, d2]
    j = np.nanargmin(q_all)
    print(f"[{label}] pairs: {len(pairs_hh)} within the hypothalamus, {len(pairs_ho)} with the rest; "
          f"smallest uncorrected p {np.nanmin(np.r_[p1, p2]):.4f}; uncorrected p<0.05: {(np.r_[p1, p2] < 0.05).sum()}")
    print(f"   all together: smallest BH p {np.nanmin(q_all):.3f} ({allp[j]}); significant at 0.05: {(q_all < 0.05).sum()}")
    print(f"   within hypothalamus: smallest BH p {np.nanmin(q1):.3f}, significant {(q1 < 0.05).sum()}; "
          f"with the rest: smallest BH p {np.nanmin(q2):.3f}, significant {(q2 < 0.05).sum()}")
    k = np.nanargmax(np.abs(d))
    print(f"   largest |male - female| mean z: {d[k]:+.3f} ({allp[k]}); median |difference| {np.nanmedian(np.abs(d)):.3f}")
    return q_all
print("males", int(males.sum()), "females", int((~males).sum()))
for rd in READINGS:
    q = sexdiff(ZR[rd], rd)
    if rd == MAIN:
        q_main = q
''', ["claim:fc-no-sex-difference"])

code(r'''
def nbs(Zs, pairs, thr, nperm, rng):
    v = np.array([Zs[:, ri[a], ri[b]] for a, b in pairs]).T
    nodes = sorted({x for p in pairs for x in p}); ni = {n: i for i, n in enumerate(nodes)}
    e0 = np.array([ni[a] for a, b in pairs]); e1 = np.array([ni[b] for a, b in pairs])
    def maxcomp(lab, sign):
        t = stats.ttest_ind(v[lab], v[~lab], axis=0).statistic * sign
        sup = t > thr
        if not sup.any():
            return 0
        from scipy.sparse import coo_matrix
        A = coo_matrix((np.ones(sup.sum()), (e0[sup], e1[sup])), shape=(len(nodes),) * 2)
        _, cl = connected_components(A, directed=False)
        return np.bincount(cl[e0[sup]]).max()
    out = {}
    for sign, nm in [(1, "M>F"), (-1, "F>M")]:
        obs = maxcomp(males, sign)
        null = np.array([maxcomp(rng.permutation(males), sign) for _ in range(nperm)])
        out[nm] = (obs, (np.sum(null >= obs) + 1) / (nperm + 1) if obs > 0 else 1.0)
    return out
res_nbs = {}
for k in range(5):
    sd = seed("fc-no-sex-difference") + 1000 * k
    res_nbs[sd] = nbs(Z, pairs_hh + pairs_ho, 3.0, 5000, np.random.default_rng(sd))
    print("NBS seed", sd, {kk: f"largest component {o} edges, p = {p:.4f}" for kk, (o, p) in res_nbs[sd].items()})
''', ["claim:fc-no-sex-difference"])

md(r'''
## fig8cd-significant-connections

> With the sexes pooled, the hypothalamic nuclei show significant functional connections among
> themselves and with whole-brain grey matter.

Readings of the test: (a) Wilcoxon signed-rank of the mice's z against 0, (b) Mann-Whitney U of the
z against as many zeros. Nuclei left and right combined (with the midline VOLT, MnPO and SuM), or apart.
BH over the pairs of each matrix (8c nucleus pairs, 8d nucleus by non-hypothalamic ROI), p < 0.01.
''')

code(r'''
hyp_comb = [n for n in names_roi if grp[n] == "hypo_comb" or (grp[n] == "hypo" and side[n] is None)]
def onegroup(Zs, pairs, reading):
    v = np.array([Zs[:, ri[a], ri[b]] for a, b in pairs]).T
    if reading == "a":
        p = stats.wilcoxon(v, axis=0).pvalue
    else:
        p = stats.mannwhitneyu(v, np.zeros_like(v), alternative="two-sided", axis=0).pvalue
    return v.mean(axis=0), p, hypo.bh(p)
sig = {}
for rd in READINGS:
    for setname, hs in [("combined", hyp_comb), ("apart", hyp_sep)]:
        p8c = [(a, b) for i, a in enumerate(hs) for b in hs[i + 1:]]
        p8d = [(a, b) for a in hs for b in oth]
        for reading in "ab":
            for mat, pr in [("8c", p8c), ("8d", p8d)]:
                m, p, q = onegroup(ZR[rd], pr, reading)
                s = q < 0.01
                sig[(rd, setname, reading, mat)] = pd.DataFrame(dict(a=[x[0] for x in pr], b=[x[1] for x in pr], mean_z=m, p=p, q=q, sig=s))
                if rd == MAIN or setname == "combined":
                    print(f"[{rd}] {setname:8s} reading {reading} {mat}: {s.sum():4d} of {len(pr):4d} pairs at BH p<0.01 "
                          f"({(s & (m > 0)).sum()} positive, {(s & (m < 0)).sum()} negative); smallest uncorrected p {p.min():.5f}")
''', ["claim:fig8cd-significant-connections"])

code(r'''
d = sig[(MAIN, "combined", "a", "8c")]
mz = pd.DataFrame(np.nan, index=hyp_comb, columns=hyp_comb)
for _, r in d.iterrows():
    mz.loc[r.a, r.b] = mz.loc[r.b, r.a] = r.mean_z
print("mean z between nuclei (combined, main reading), significant pairs marked *:")
star = pd.DataFrame("", index=hyp_comb, columns=hyp_comb)
for _, r in d[d.sig].iterrows():
    star.loc[r.a, r.b] = star.loc[r.b, r.a] = "*"
print((mz.round(2).astype(str) + star).to_string())
print("range of mean z between nuclei: %.3f to %.3f" % (np.nanmin(mz.values), np.nanmax(mz.values)))
d = sig[(MAIN, "combined", "a", "8d")]
print("8d, per nucleus: significant ROIs (of %d), and the three with largest mean z" % len(oth))
for n in hyp_comb:
    x = d[d.a == n]
    print(f"  {n:5s} {int(x.sig.sum()):3d}  ", ", ".join(f"{b} {m:.2f}" for b, m in x.sort_values("mean_z", ascending=False)[["b", "mean_z"]].head(3).values))
''', ["claim:fig8cd-significant-connections"])

md(r'''
## fc-arh-vmh, fc-subiculum-mpoa, fc-lha-dmh

> The ARH and VMH, strongly connected structurally, also show strong resting-state functional connectivity.
> Functional connectivity is found between the subiculum and the MPOA.
> Functional connectivity is found between the LHA and the DMH.

Nuclei left and right combined; the tests of fig8cd-significant-connections, both readings.
''')

code(r'''
def pair_row(rd, reading, mat, a, b):
    d = sig[(rd, "combined", reading, mat)]
    x = d[((d.a == a) & (d.b == b)) | ((d.a == b) & (d.b == a))]
    return x.iloc[0]
for rd in READINGS:
    for reading in "ab":
        r = pair_row(rd, reading, "8c", "ARH", "VMH")
        d = sig[(rd, "combined", reading, "8c")]
        arh = d[(d.a == "ARH") | (d.b == "ARH")].copy()
        arh["other"] = np.where(arh.a == "ARH", arh.b, arh.a)
        top = arh.sort_values("mean_z", ascending=False).iloc[0]
        sigz = d[d.sig].mean_z
        q75 = np.percentile(sigz, 75) if len(sigz) else np.nan
        print(f"[{rd}, {reading}] ARH-VMH mean z {r.mean_z:.3f}, BH p {r.q:.2g}, significant {bool(r.sig)}; "
              f"ARH's strongest partner {top.other} ({top.mean_z:.3f}); top quarter of {len(sigz)} significant pairs starts at {q75:.3f}: "
              f"{'yes' if r.mean_z >= q75 else 'no'} (rank {int((sigz > r.mean_z).sum()) + 1})")
''', ["claim:fc-arh-vmh"])

code(r'''
for rd in READINGS:
    for reading in "ab":
        out = []
        for sub_ in ["Subiculum_L", "Subiculum_R"]:
            r = pair_row(rd, reading, "8d", "MPOA", sub_)
            out.append(f"{sub_} mean z {r.mean_z:.3f}, BH p {r.q:.2g}, sig {bool(r.sig)}")
        print(f"[{rd}, {reading}] MPOA with " + "; ".join(out))
v = np.array([Z[:, ri["MPOA"], ri[s_]] for s_ in ["Subiculum_L", "Subiculum_R"]]).T
print("per mouse z, MPOA-Subiculum L and R (main reading):")
print(pd.DataFrame(v, index=subjects, columns=["L", "R"]).round(3).to_string())
''', ["claim:fc-subiculum-mpoa"])

code(r'''
for rd in READINGS:
    for reading in "ab":
        r = pair_row(rd, reading, "8c", "LHA", "DMH")
        print(f"[{rd}, {reading}] LHA-DMH mean z {r.mean_z:.3f}, uncorrected p {r.p:.2g}, BH p {r.q:.2g}, significant {bool(r.sig)}")
print("per mouse z (main reading):", np.round(Z[:, ri["LHA"], ri["DMH"]], 3).tolist())
''', ["claim:fc-lha-dmh"])

md(r'''
## fli-no-lateralization

> The functional lateralization index does not differ from zero for any hypothalamic nucleus, and
> does not depend on sex.

fLi = (mean z of the right ROI with the right hemisphere minus mean z of the left ROI with the left
hemisphere) / overall mean; hemisphere = all ROIs on that side but the ROI itself. Overall mean (a)
the mean of the two hemispheric means, (b) the mean z of the combined nucleus with all other ROIs.
OLS of fLi on mean-centred sex; intercept and sex tested by t; BH over the 15 nuclei.
''')

code(r'''
FLI = ["MPOA", "LPO", "MPN", "PVH", "SO", "AHA", "LA", "LHA", "VMH", "ARH", "DMH", "PH", "PMv", "PMd", "MBs"]
sided = {sd: [n for n in names_roi if side[n] == sd] for sd in "LR"}
nonside_other = [n for n in names_roi if grp[n] != "hypo_comb"]
def fli(Zs, nuc, reading):
    R = np.nanmean(Zs[:, ri[nuc + "_R"], [ri[n] for n in sided["R"] if n != nuc + "_R"]], axis=1)
    L = np.nanmean(Zs[:, ri[nuc + "_L"], [ri[n] for n in sided["L"] if n != nuc + "_L"]], axis=1)
    if reading == "a":
        den = (R + L) / 2
    else:
        den = np.nanmean(Zs[:, ri[nuc], [ri[n] for n in nonside_other if n not in (nuc + "_L", nuc + "_R")]], axis=1)
    return (R - L) / den, R, L, den
sc = males.astype(float) - males.mean()
X = np.c_[np.ones(len(sc)), sc]
def ols(y):
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    r = y - X @ b; dfree = len(y) - 2
    se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * (r @ r) / dfree)
    t = b / se
    return b, t, 2 * stats.t.sf(np.abs(t), dfree)
for rd in READINGS:
    for reading in "ab":
        rows = []
        for n in FLI:
            f, R, L, den = fli(ZR[rd], n, reading)
            b, t, p = ols(f)
            rows.append(dict(nucleus=n, mean_fLi=f.mean(), min_fLi=f.min(), max_fLi=f.max(), min_den=np.abs(den).min(),
                             b0=b[0], p0=p[0], b_sex=b[1], p_sex=p[1], p_wilcoxon=stats.wilcoxon(f).pvalue))
        ft = pd.DataFrame(rows).set_index("nucleus")
        ft["q0"], ft["q_sex"], ft["q_wil"] = hypo.bh(ft.p0), hypo.bh(ft.p_sex), hypo.bh(ft.p_wilcoxon)
        if rd == MAIN:
            print(f"[{rd}, overall mean ({reading})]"); print(ft.round(4).to_string())
        print(f"[{rd}, ({reading})] intercepts BH p<0.05: {ft.index[ft.q0 < 0.05].tolist()} (smallest {ft.q0.min():.3f}); "
              f"sex BH p<0.05: {ft.index[ft.q_sex < 0.05].tolist()} (smallest {ft.q_sex.min():.3f}); "
              f"Wilcoxon BH p<0.05: {ft.index[ft.q_wil < 0.05].tolist()} (smallest {ft.q_wil.min():.3f}); uncorrected intercept p<0.05: {ft.index[ft.p0 < 0.05].tolist()}")
''', ["claim:fli-no-lateralization"])
PYEOF
echo ok; date -u
```

```
ok
Mon Dec 21 19:11:52 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/build; sed -i 's|    subjects = subjects\[:SUBSET\]|    subjects = subjects[:SUBSET // 2] + subjects[-(SUBSET // 2):]|' cells_a.py; cat > build.py <<'EOF'
import sys, nbformat
sub = sys.argv[1] if len(sys.argv) > 1 else None
out = sys.argv[2] if len(sys.argv) > 2 else "entries/sicardi-2026/reproduce_sicardi_2026.ipynb"
g = {}
for f in ["cells_a.py", "cells_b.py", "cells_c.py", "cells_d.py", "cells_e.py", "cells_f.py", "cells_g.py"]:
    try:
        exec(open(f).read(), g)
    except FileNotFoundError:
        pass
nb = nbformat.v4.new_notebook()
for kind, src, tags in g["CELLS"]:
    if sub and "SUBSET = None" in src:
        src = src.replace("SUBSET = None", f"SUBSET = {sub}")
    c = nbformat.v4.new_markdown_cell(src) if kind == "markdown" else nbformat.v4.new_code_cell(src)
    if tags:
        c.metadata["tags"] = tags
    nb.cells.append(c)
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbformat.write(nb, out)
print(out, len(nb.cells))
EOF
. ../env/bin/activate; uv pip install -q nbformat nbclient ipykernel jupyter nbconvert 2>&1|tail -1; python build.py 4 $TMPDIR/dev.ipynb; date -u
```

```
/tmp/claude-1001/dev.ipynb 34
Mon Dec 21 19:12:03 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/sicardi-2026 && . $TMPDIR/env/bin/activate && cp $TMPDIR/dev.ipynb ./dev_tmp.ipynb && time jupyter nbconvert --to notebook --execute dev_tmp.ipynb --output $TMPDIR/dev_out.ipynb --ExecutePreprocessor.timeout=3000 2>&1 | tail -30; rm -f dev_tmp.ipynb
```

```
[NbConvertApp] Converting notebook dev_tmp.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 87486 bytes to /tmp/claude-1001/dev_out.ipynb

real	3m36.231s
user	1m29.708s
sys	0m11.708s
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; cat > show.py <<'EOF'
import nbformat, sys
nb = nbformat.read(sys.argv[1], 4)
start = int(sys.argv[2]) if len(sys.argv) > 2 else 0
for i, c in enumerate(nb.cells):
    if c.cell_type != "code" or i < start: continue
    print(f"=== cell {i} {c.metadata.get('tags', '')}")
    for o in c.outputs:
        if o.output_type == "stream": print(o.text[:6000])
        elif o.output_type == "error": print("ERROR", o.ename, o.evalue)
        elif "data" in o: print(o["data"].get("text/plain", "")[:2000])
EOF
python show.py dev_out.ipynb
```

```
<persisted-output>
Output too large (33.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cae6903e-e6ba-409c-bf7f-c0611b50a039/tool-results/bqns6vcyd.txt

Preview (first 2KB):
=== cell 1 
=== cell 3 
51 objects in the dataset; 24 BOLD runs, each with a motion table
  other file: Licence-CC-BY.pdf 127919
  other file: data-descriptor_dd1321f586d3.pdf 360791
  other file: preview-image_dd1321f586d3.png 37751
                subject sex from name   runs
HAMBURGERSfmrirsfemale1             F [3, 4]
HAMBURGERSfmrirsfemale2             F [3, 4]
  HAMBURGERSfmrirsmale4             M [3, 4]
  HAMBURGERSfmrirsmale5             M [3, 4]
subjects: 4 females: 2 males: 2

=== cell 4 
atlas grid (315, 478, 241) voxel [0.04 0.04 0.04] origin [-6.26999998 -8.18999958 -4.19999981]
HypoAtlas labels: 46
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 30,400p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cae6903e-e6ba-409c-bf7f-c0611b50a039/tool-results/bqns6vcyd.txt | cut -c1-400
```

```
<persisted-output>
Output too large (29.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cae6903e-e6ba-409c-bf7f-c0611b50a039/tool-results/bu0wlpqab.txt

Preview (first 2KB):
HAMBURGERSfmrirsfemale2   F    4     400   1.5 0.173x0.350x0.173         True        85785          400 12403.565430          0.017198     0.000655
  HAMBURGERSfmrirsmale4   M    3     400   1.5 0.173x0.350x0.173         True        80959          400 12856.004883          0.011508     0.002866
  HAMBURGERSfmrirsmale4   M    4     400   1.5 0.173x0.350x0.173         True        80650          400 12703.316406          0.014125     0.003092
  HAMBURGERSfmrirsmale5   M    3     400   1.5 0.173x0.350x0.173         True        82987          400 13304.684570          0.027781     0.005627
  HAMBURGERSfmrirsmale5   M    4     400   1.5 0.173x0.350x0.173         True        83219          400 13174.735352          0.039495     0.006136

runs per subject: {'HAMBURGERSfmrirsfemale1': 2, 'HAMBURGERSfmrirsfemale2': 2, 'HAMBURGERSfmrirsmale4': 2, 'HAMBURGERSfmrirsmale5': 2}
frames per run: [400]  TR (s): [1.5]  voxel sizes: ['0.173x0.350x0.173']
motion table columns: ['mov1', 'mov2', 'mov3', 'rot1', 'rot2', 'rot3', 'mov1_der', 'mov2_der', 'mov3_der', 'rot1_der', 'rot2_der', 'rot3_der', 'mov1^2', 'mov2^2', 'mov3^2', 'rot1^2', 'rot2^2', 'rot3^2', 'mov1_der^2', 'mov2_der^2', 'mov3_der^2', 'rot1_der^2', 'rot2_der^2', 'rot3_der^2']
subjects by sex: {'F': 2, 'M': 2}

=== cell 9 ['finding-subject-count']
subjects in the files: 4 | described: 13 (6 male, 7 female)
sex
F    2
M    2
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,300p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cae6903e-e6ba-409c-bf7f-c0611b50a039/tool-results/bu0wlpqab.txt | cut -c1-300 | grep -v '^\s*$' | head -230
```

```
=== cell 13 ['sanity']
median over runs of corr(FD, |d global|) by lag (frames):
-5    0.002
-4    0.019
-3   -0.037
-2   -0.043
-1    0.029
 0    0.039
 1    0.016
 2   -0.038
 3    0.036
 4    0.002
 5   -0.012
runs whose largest correlation is at lag 0: 2 of 8
FD (mm): median 0.0034, 95th percentile 0.0131, max 0.0403; frames above 0.05 mm: 0 of 3192 (0.0%)
censored frames per run: {'sfemale1-3': 0, 'sfemale1-4': 0, 'sfemale2-3': 0, 'sfemale2-4': 0, 'irsmale4-3': 0, 'irsmale4-4': 0, 'irsmale5-3': 0, 'irsmale5-4': 0}
=== cell 15 ['claim:fmri-dataset-link']
mean EPI in CSF labels / mean EPI in other atlas labels, by atlas shift (functional voxels):
               -3     -2     -1      0      1      2      3
x           1.083  1.161  1.295  1.407  1.327  1.191  1.111
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; sed -n 300,420p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cae6903e-e6ba-409c-bf7f-c0611b50a039/tool-results/bu0wlpqab.txt | cut -c1-300 | grep -v '^\s*$' | tail -60
```

```
Mon Dec 21 19:16:04 UTC 2026
[13 vol (20 s), uncensored, a] ARH-VMH mean z 0.194, BH p 0.35, significant False; ARH's strongest partner PMd (0.216); top quarter of 0 significant pairs starts at nan: no (rank 1)
[13 vol (20 s), uncensored, b] ARH-VMH mean z 0.194, BH p 0.058, significant False; ARH's strongest partner PMd (0.216); top quarter of 0 significant pairs starts at nan: no (rank 1)
=== cell 30 ['claim:fc-subiculum-mpoa']
[20 vol, censored, a] MPOA with Subiculum_L mean z 0.054, BH p 0.89, sig False; Subiculum_R mean z 0.087, BH p 0.77, sig False
[20 vol, censored, b] MPOA with Subiculum_L mean z 0.054, BH p 0.42, sig False; Subiculum_R mean z 0.087, BH p 0.42, sig False
[20 vol, uncensored, a] MPOA with Subiculum_L mean z 0.054, BH p 0.89, sig False; Subiculum_R mean z 0.087, BH p 0.77, sig False
[20 vol, uncensored, b] MPOA with Subiculum_L mean z 0.054, BH p 0.42, sig False; Subiculum_R mean z 0.087, BH p 0.42, sig False
[13 vol (20 s), censored, a] MPOA with Subiculum_L mean z 0.052, BH p 0.91, sig False; Subiculum_R mean z 0.088, BH p 0.77, sig False
[13 vol (20 s), censored, b] MPOA with Subiculum_L mean z 0.052, BH p 0.42, sig False; Subiculum_R mean z 0.088, BH p 0.42, sig False
[13 vol (20 s), uncensored, a] MPOA with Subiculum_L mean z 0.052, BH p 0.91, sig False; Subiculum_R mean z 0.088, BH p 0.77, sig False
[13 vol (20 s), uncensored, b] MPOA with Subiculum_L mean z 0.052, BH p 0.42, sig False; Subiculum_R mean z 0.088, BH p 0.42, sig False
per mouse z, MPOA-Subiculum L and R (main reading):
                             L      R
HAMBURGERSfmrirsfemale1  0.045  0.172
HAMBURGERSfmrirsfemale2  0.047 -0.027
HAMBURGERSfmrirsmale4    0.183  0.065
HAMBURGERSfmrirsmale5   -0.060  0.139
=== cell 31 ['claim:fc-lha-dmh']
[20 vol, censored, a] LHA-DMH mean z 0.026, uncorrected p 0.88, BH p 0.93, significant False
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/build/cells_f.py <<'PYEOF'
md(r'''
## Group ICA and dual regression (ica-no-sex-difference, fig8a-novel-hypothalamic-components, figs3-known-networks)

The paper ran FSL Melodic (30 components) and FSL dual_regression (Methods, Independent component
analysis). FSL cannot be installed in the entry's pip-locked environment, so a Python substitute is used
and recorded as a deviation: the voxel series cleaned as for the FC (main reading), each voxel
variance-normalized per mouse, the mice concatenated in time (Melodic's group "concat" mode), reduced to
30 dimensions by PCA, and unmixed by spatial FastICA (scikit-learn) with the claim's seed; maps scaled
to z by their spatial standard deviation and signed so that the larger tail is positive. Voxels: the
atlas voxels nonzero in every run, ventricles left out.

Thresholds: (a) z > 2; (b) a mixture-model threshold at 0.5, approximated by a three-class Gaussian
mixture of the map's values (the positive class's posterior > 0.5), standing for Melodic's
Gaussian/Gamma mixture model.
''')

code(r'''
from sklearn.decomposition import FastICA
from sklearn.utils.extmath import randomized_svd
from sklearn.mixture import GaussianMixture
ica_mask = common & ~np.isin(vox_labels, csf_ids)
ica_lab = vox_labels[ica_mask]
print("ICA voxels:", int(ica_mask.sum()))
subj_data = {}
for s in subjects:
    parts = []
    for k in [k for k in keys if k[0] == s]:
        conf = np.c_[runs[k]["motion"][mot_cols].to_numpy(), runs[k]["csf"]]
        parts.append(hypo.clean(runs[k]["ts"][:, ica_mask], conf, runs[k]["fd"] > 0.05, 20).astype(np.float32))
    x = np.concatenate(parts)
    x /= x.std(axis=0, keepdims=True) + 1e-12
    subj_data[s] = x
Xcat = np.concatenate([subj_data[s] for s in subjects])
print("concatenated data", Xcat.shape, f"{Xcat.nbytes / 1e9:.2f} GB")
def group_ica(sd):
    U, Sv, Vt = randomized_svd(Xcat, 30, random_state=sd)
    ica = FastICA(n_components=30, whiten="unit-variance", random_state=sd, max_iter=1000)
    S = ica.fit_transform(Vt.T)  # voxels x components
    S = (S - S.mean(0)) / S.std(0)
    sk = stats.skew(S, axis=0)
    S *= np.where(sk < 0, -1, 1)
    return S, Sv
t1 = time.time()
maps, Sv = group_ica(seed("fig8a-novel-hypothalamic-components"))
print(f"group ICA in {time.time() - t1:.0f} s; variance explained by the 30 PCs: {(Sv**2).sum() / (Xcat.astype(np.float64)**2).sum():.3f}")
def thr_maps(M, reading):
    if reading == "a":
        return M > 2
    out = np.zeros_like(M, bool)
    for c in range(M.shape[1]):
        g = GaussianMixture(3, random_state=0).fit(M[:, c:c + 1])
        pos = np.argmax(g.means_.ravel())
        out[:, c] = (g.predict_proba(M[:, c:c + 1])[:, pos] > 0.5) & (M[:, c] > 0)
    return out
SUP = {r: thr_maps(maps, r) for r in "ab"}
for r in "ab":
    print(f"threshold ({r}): suprathreshold voxels per component, median {np.median(SUP[r].sum(0)):.0f}, range {SUP[r].sum(0).min()} to {SUP[r].sum(0).max()}")
''')

code(r'''
cing = ["Cingulate cortex: area 24a", "Cingulate cortex: area 24a'", "Cingulate cortex: area 24b",
        "Cingulate cortex: area 24b'", "Cingulate cortex: area 25", "Cingulate cortex: area 29a",
        "Cingulate cortex: area 29b", "Cingulate cortex: area 29c", "Cingulate cortex: area 30", "Cingulate cortex: area 32"]
hipp = ["CA1Or", "LMol", "CA1Rad", "CA2Py", "CA2Or", "CA2Rad", "CA3Or", "CA3Rad", "SLu", "MoDG", "GrDG", "PoDG", "CA1Py"]
latc = [n for n in sorted({v[0] for v in names.values()}) if n.startswith(("Primary somatosensory", "Secondary somatosensory",
        "Primary motor", "Secondary motor", "Insular", "Primary auditory", "Secondary auditory"))]
GROUPS = {"default mode": cing, "hippocampus": hipp, "hypothalamus": hypo.TABLE1_HYPO, "lateral cortex": latc}
def ids_of(nl, hyp=False):
    return [v for v, (a, s, g) in names.items() if a in nl and ((g == "hypo") == hyp)]
gid = {g: np.isin(ica_lab, ids_of(nl, g == "hypothalamus")) for g, nl in GROUPS.items()}
print({g: int(m.sum()) for g, m in gid.items()}, "voxels per group")
def name_components(sup, with_other=False):
    rows = []
    for c in range(sup.shape[1]):
        n = {g: int((sup[:, c] & m).sum()) for g, m in gid.items()}
        n_other = int(sup[:, c].sum() - sum(n.values()))
        best = max(n, key=n.get)
        if with_other and n_other > n[best]:
            best = "other"
        rows.append(dict(component=c, n_sup=int(sup[:, c].sum()), **n, other=n_other, name=best,
                         frac=n[best] / max(1, sup[:, c].sum()) if best != "other" else np.nan))
    return pd.DataFrame(rows).set_index("component")
def known(nt):
    out = {}
    for g in GROUPS:
        x = nt[nt.name == g]
        if len(x):
            out[g] = int(x.frac.idxmax())
    return out
NAMES = {}
for r in "ab":
    for wo in [False, True]:
        nt = name_components(SUP[r], wo)
        NAMES[(r, wo)] = nt
        kn = known(nt)
        print(f"threshold ({r}), {'groups plus other' if wo else 'the four groups'}: networks found {len(kn)} of 4: {kn}")
print(NAMES[("a", False)].to_string())
''', ["claim:figs3-known-networks"])

code(r'''
lpo_ids = [v for v, (a, s) in hypo.HYPO.items() if a == "LPO"]
bf_ids = [v for v, (a, s, g) in names.items() if a == "basal forebrain" and g == "other"]
db_ids = [v for v, (a, s, g) in names.items() if "diagonal" in a.lower()]
print("DSURQE labels named for the diagonal band:", db_ids, "-> the basal forebrain is used:", bf_ids)
is_lpo, is_bf = np.isin(ica_lab, lpo_ids), np.isin(ica_lab, bf_ids)
print("LPO voxels:", int(is_lpo.sum()), "basal forebrain voxels:", int(is_bf.sum()))
for r in "ab":
    nt = NAMES[(r, False)]
    kn = set(known(nt).values())
    hits = [c for c in range(30) if (SUP[r][:, c] & is_lpo).any() and (SUP[r][:, c] & is_bf).any()]
    novel = [c for c in hits if c not in kn]
    print(f"threshold ({r}): components with LPO and basal forebrain voxels: {hits}; not one of the four networks: {novel}")
    for c in hits:
        top = pd.Series(ica_lab[SUP[r][:, c]]).map(lambda v: names[v][0]).value_counts().head(5)
        print(f"   component {c}: LPO {int((SUP[r][:, c] & is_lpo).sum())}, BF {int((SUP[r][:, c] & is_bf).sum())} voxels, "
              f"hypothalamic {nt.loc[c, 'hypothalamus']} of {nt.loc[c, 'n_sup']}; largest labels: {dict(top)}")
''', ["claim:fig8a-novel-hypothalamic-components"])

code(r'''
# seed dependence of the ICA claims
for k in range(1, 5):
    sd = seed("fig8a-novel-hypothalamic-components") + 1000 * k
    m2, _ = group_ica(sd)
    for r in "a":
        sup2 = thr_maps(m2, r)
        nt2 = name_components(sup2, False)
        kn2 = known(nt2)
        hits = [c for c in range(30) if (sup2[:, c] & is_lpo).any() and (sup2[:, c] & is_bf).any()]
        print(f"seed {sd}, threshold ({r}): networks found {len(kn2)} {sorted(kn2)}; LPO+BF components {len(hits)}, "
              f"not among the four: {len([c for c in hits if c not in kn2.values()])}")
''', ["claim:figs3-known-networks", "claim:fig8a-novel-hypothalamic-components"])
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/build/cells_g.py <<'PYEOF'
md(r'''
### ica-no-sex-difference

> The resting-state networks found by group ICA do not differ between males and females in FSL dual
> regression.

Dual regression as FSL's dual_regression does it (stage 1, spatial regression of each mouse's data on
the 30 group maps; stage 2, temporal regression on the variance-normalized time courses), then for each
component a two-sample t test of male against female maps, both directions, family-wise corrected over
voxels by permutation of the sex labels: (a) TFCE (H = 2, E = 0.5, 26-connectivity, 100 height steps, as
randomise -T), the deciding reading; (b) voxelwise maximum t, a variant. With 12 mice there are 792
distinct relabelings, fewer than the 5000 permutations the claims file names, so all of them are used,
as randomise does when the exhaustive set is smaller than the number requested; no random draw is
involved.
''')

code(r'''
from itertools import combinations
Mg = maps - maps.mean(0)
dr = []
for s in subjects:
    x = subj_data[s] - subj_data[s].mean(axis=1, keepdims=True)
    tc = np.linalg.lstsq(Mg, x.T, rcond=None)[0].T        # T x 30
    tc = (tc - tc.mean(0)) / tc.std(0)
    xs = x - x.mean(0)
    dr.append(np.linalg.lstsq(tc, xs, rcond=None)[0])      # 30 x V
DR = np.stack(dr)  # mice x 30 x V
print("stage-2 maps", DR.shape)
pos = np.argwhere(vox)[ica_mask]
lo, hi = pos.min(0), pos.max(0) + 1
box = tuple(hi - lo)
pidx = tuple((pos - lo).T)
st26 = np.ones((3, 3, 3), bool)
def tfce_max(vals, steps=100):
    m = vals.max()
    if m <= 0:
        return 0.0, None
    vol = np.zeros(box, np.float32); vol[pidx] = vals
    out = np.zeros(box, np.float64)
    dh = m / steps
    for h in np.arange(1, steps + 1) * dh:
        lab, n = ndimage.label(vol >= h, st26)
        if n == 0:
            break
        sz = np.bincount(lab.ravel()).astype(float); sz[0] = 0
        out += (sz[lab] ** 0.5) * (h ** 2) * dh
    return out.max(), out[pidx]
def tstats(lab):
    a, b = DR[lab], DR[~lab]
    na, nb = len(a), len(b)
    sp = ((na - 1) * a.var(0, ddof=1) + (nb - 1) * b.var(0, ddof=1)) / (na + nb - 2)
    return (a.mean(0) - b.mean(0)) / np.sqrt(sp * (1 / na + 1 / nb))   # 30 x V
n = len(subjects); nm = int(males.sum())
perms = [np.isin(np.arange(n), c) for c in combinations(range(n), nm)]
print("distinct relabelings:", len(perms))
t1 = time.time()
T0 = tstats(males)
obs = {}
for c in range(30):
    for sg in [1, -1]:
        obs[(c, sg)] = tfce_max(sg * T0[c])[0]
print(f"observed TFCE in {time.time() - t1:.1f} s")
''', ["claim:ica-no-sex-difference"])

code(r'''
t1 = time.time()
null_tfce = np.zeros((len(perms), 30, 2)); null_t = np.zeros((len(perms), 30, 2))
for i, lab in enumerate(perms):
    T = tstats(lab)
    for c in range(30):
        for j, sg in enumerate([1, -1]):
            null_t[i, c, j] = (sg * T[c]).max()
            null_tfce[i, c, j] = tfce_max(sg * T[c])[0]
print(f"{len(perms)} relabelings in {time.time() - t1:.0f} s")
rows = []
for c in range(30):
    for j, (sg, d) in enumerate([(1, "M>F"), (-1, "F>M")]):
        p_tfce = (null_tfce[:, c, j] >= obs[(c, sg)] - 1e-9).mean()
        tmax = (sg * T0[c]).max()
        p_t = (null_t[:, c, j] >= tmax - 1e-9).mean()
        rows.append(dict(component=c, direction=d, tfce_max=obs[(c, sg)], p_fwe_tfce=p_tfce, t_max=tmax, p_fwe_t=p_t))
drt = pd.DataFrame(rows)
print(drt.sort_values("p_fwe_tfce").head(8).round(4).to_string(index=False))
print("components with TFCE FWE p < 0.05:", drt[drt.p_fwe_tfce < 0.05][["component", "direction"]].values.tolist())
print("components with voxelwise FWE p < 0.05:", drt[drt.p_fwe_t < 0.05][["component", "direction"]].values.tolist())
print("smallest TFCE FWE p: %.4f; smallest voxelwise FWE p: %.4f" % (drt.p_fwe_tfce.min(), drt.p_fwe_t.min()))
''', ["claim:ica-no-sex-difference"])
PYEOF
cd $TMPDIR/build && . ../env/bin/activate && python build.py 4 $TMPDIR/dev.ipynb >/dev/null && cd entries/sicardi-2026 && cp $TMPDIR/dev.ipynb dev_tmp.ipynb && (time jupyter nbconvert --to notebook --execute dev_tmp.ipynb --output $TMPDIR/dev_out.ipynb --ExecutePreprocessor.timeout=3000 2>&1 | grep -v WARNING | tail -5); rm -f dev_tmp.ipynb; python $TMPDIR/show.py $TMPDIR/dev_out.ipynb 34 | cut -c1-300
```

```
[NbConvertApp] Converting notebook dev_tmp.ipynb to notebook
[NbConvertApp] Writing 122913 bytes to /tmp/claude-1001/dev_out.ipynb

real	5m14.325s
user	3m5.895s
sys	0m14.600s
=== cell 35 
ICA voxels: 32532

concatenated data (2880, 32532) 0.37 GB

/tmp/claude-1001/env/lib/python3.13/site-packages/sklearn/decomposition/_fastica.py:132: ConvergenceWarning: FastICA did not converge. Consider increasing tolerance or the maximum number of iterations.
  warnings.warn(

group ICA in 4 s; variance explained by the 30 PCs: 0.083

threshold (a): suprathreshold voxels per component, median 784, range 713 to 832
threshold (b): suprathreshold voxels per component, median 7532, range 6630 to 8262

=== cell 36 ['claim:figs3-known-networks']
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd entries/sicardi-2026; . $TMPDIR/env/bin/activate; cat > $TMPDIR/q.py <<'EOF'
import sys; sys.path.insert(0,'.')
import numpy as np, hypo
from scipy import ndimage
files,_=hypo.fmri_files()
merged,h,d,aff,names=hypo.load_atlas()
k=('HAMBURGERSfmrirsmale1',3)
data,faff,z=hypo.load_run(files[k][0]); mot=hypo.load_motion(files[k][1])
lab=hypo.resample_labels(merged,aff,data.shape,faff)
nz=(data!=0).all(-1)
csf=np.isin(lab,[kk for kk,v in names.items() if v[0] in hypo.CSF_NAMES])
sm=ndimage.gaussian_filter(data,hypo.smooth_sigma(z[:3])+[0])
def roi(nm,sd): ids=[kk for kk,v in names.items() if v[0]==nm and v[1]==sd]; return sm[np.isin(lab,ids)&nz].mean(0)
pairs=[("Primary somatosensory cortex: barrel field",),("Primary motor cortex",),("CA1Py",),("striatum",),("thalamus",),("Cingulate cortex: area 29c",)]
R=np.array([roi(p[0],s) for p in pairs for s in "LR"]).T
conf=np.c_[mot[["mov1","mov2","mov3","rot1","rot2","rot3"]].to_numpy(), data[csf&nz].mean(0)]
for nm,cl in [("full",hypo.clean(R,conf,None,20)),("no csf",hypo.clean(R,conf[:,:6],None,20)),("no regression",hypo.clean(R,conf[:,:0],None,20))]:
    c=np.corrcoef(cl.T); print(nm, [round(c[2*i,2*i+1],2) for i in range(len(pairs))], "S1L-M1L",round(c[0,2],2),"S1L-thalL",round(c[0,8],2))
# voxel-level: correlation of a seed in S1 barrel L with all voxels
EOF
python $TMPDIR/q.py
```

```
Mon Dec 21 19:22:55 UTC 2026
full [np.float64(-0.05), np.float64(0.04), np.float64(0.05), np.float64(0.09), np.float64(0.19), np.float64(0.38)] S1L-M1L 0.12 S1L-thalL 0.08
no csf [np.float64(-0.08), np.float64(0.03), np.float64(0.1), np.float64(0.1), np.float64(0.2), np.float64(0.38)] S1L-M1L 0.11 S1L-thalL 0.07
no regression [np.float64(-0.07), np.float64(0.11), np.float64(0.12), np.float64(0.12), np.float64(0.23), np.float64(0.34)] S1L-M1L 0.17 S1L-thalL 0.04
```

**Agent calls Bash**

```bash
cd entries/sicardi-2026; cat >> hypo.py <<'EOF'


# Dual-regression group test (ica-no-sex-difference) --------------------------------------------
# TFCE as FSL randomise -T: H = 2, E = 0.5, 26-connectivity (FSL defaults). The height step is the
# map maximum over `steps`; 50 steps is a standard choice (FSL uses a finer step), which changes the
# TFCE values slightly and not which voxels are enhanced.
_G = {}
_ST26 = np.ones((3, 3, 3), bool)


def tfce_max(vals, pidx, box, steps=50):
    m = float(vals.max())
    if m <= 0:
        return 0.0
    vol = np.zeros(box, np.float32)
    vol[pidx] = vals
    out = np.zeros(box, np.float64)
    dh = m / steps
    for h in np.arange(1, steps + 1) * dh:
        lab, n = ndimage.label(vol >= h, _ST26)
        if n == 0:
            break
        sz = np.bincount(lab.ravel()).astype(float)
        sz[0] = 0
        out += (sz[lab] ** 0.5) * (h ** 2) * dh
    return float(out.max())


def tstats(DR, lab):
    """Two-sample t (pooled variance, as the randomise GLM) of group lab against the rest."""
    a, b = DR[lab], DR[~lab]
    na, nb = len(a), len(b)
    sp = ((na - 1) * a.var(0, ddof=1) + (nb - 1) * b.var(0, ddof=1)) / (na + nb - 2)
    return (a.mean(0) - b.mean(0)) / np.sqrt(sp * (1 / na + 1 / nb))


def _perm_chunk(ix):
    DR, perms, pidx, box, steps = (_G[k] for k in ("DR", "perms", "pidx", "box", "steps"))
    nc = DR.shape[1]
    tf = np.zeros((len(ix), nc, 2))
    tm = np.zeros((len(ix), nc, 2))
    for r, i in enumerate(ix):
        T = tstats(DR, perms[i])
        for c in range(nc):
            for j, sg in enumerate((1, -1)):
                tm[r, c, j] = (sg * T[c]).max()
                tf[r, c, j] = tfce_max(sg * T[c], pidx, box, steps)
    return tf, tm


def perm_null(DR, perms, pidx, box, steps=50, workers=3):
    """Maximum TFCE and maximum t per relabeling, component and direction (both signs)."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    _G.update(DR=DR, perms=perms, pidx=pidx, box=box, steps=steps)
    chunks = np.array_split(np.arange(len(perms)), max(1, workers * 4))
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        res = list(ex.map(_perm_chunk, chunks))
    return np.concatenate([r[0] for r in res]), np.concatenate([r[1] for r in res])
EOF
python - <<'EOF'
p='/tmp/claude-1001/build/cells_g.py'
import os
p=os.environ.get('TMPDIR','/tmp')+'/build/cells_g.py'
s=open(p).read()
a=s.index('pos = np.argwhere(vox)[ica_mask]')
b=s.index("n = len(subjects); nm = int(males.sum())")
s=s[:a]+'''pos = np.argwhere(vox)[ica_mask]
lo, hi = pos.min(0), pos.max(0) + 1
box = tuple(hi - lo)
pidx = tuple((pos - lo).T)
'''+s[b:]
s=s.replace('''T0 = tstats(males)
obs = {}
for c in range(30):
    for sg in [1, -1]:
        obs[(c, sg)] = tfce_max(sg * T0[c])[0]''','''T0 = hypo.tstats(DR, males)
obs = {}
for c in range(30):
    for sg in [1, -1]:
        obs[(c, sg)] = hypo.tfce_max(sg * T0[c], pidx, box)''')
s=s.replace('''null_tfce = np.zeros((len(perms), 30, 2)); null_t = np.zeros((len(perms), 30, 2))
for i, lab in enumerate(perms):
    T = tstats(lab)
    for c in range(30):
        for j, sg in enumerate([1, -1]):
            null_t[i, c, j] = (sg * T[c]).max()
            null_tfce[i, c, j] = tfce_max(sg * T[c])[0]
''','''null_tfce, null_t = hypo.perm_null(DR, perms, pidx, box, steps=50, workers=3)
''')
s=s.replace("TFCE (H = 2, E = 0.5, 26-connectivity, 100 height steps, as\nrandomise -T)","TFCE (H = 2, E = 0.5, 26-connectivity, as randomise -T, with 50\nheight steps)")
open(p,'w').write(s)
EOF
grep -n "tfce\|height" $TMPDIR/build/cells_g.py | head
```

```
11:height steps), the deciding reading; (b) voxelwise maximum t, a variant. With 12 mice there are 792
41:        obs[(c, sg)] = hypo.tfce_max(sg * T0[c], pidx, box)
47:null_tfce, null_t = hypo.perm_null(DR, perms, pidx, box, steps=50, workers=3)
52:        p_tfce = (null_tfce[:, c, j] >= obs[(c, sg)] - 1e-9).mean()
55:        rows.append(dict(component=c, direction=d, tfce_max=obs[(c, sg)], p_fwe_tfce=p_tfce, t_max=tmax, p_fwe_t=p_t))
57:print(drt.sort_values("p_fwe_tfce").head(8).round(4).to_string(index=False))
58:print("components with TFCE FWE p < 0.05:", drt[drt.p_fwe_tfce < 0.05][["component", "direction"]].values.tolist())
60:print("smallest TFCE FWE p: %.4f; smallest voxelwise FWE p: %.4f" % (drt.p_fwe_tfce.min(), drt.p_fwe_t.min()))
```

**Agent calls Bash**

```bash
cd $TMPDIR/build; sed -n 8,12p cells_g.py; python - <<'EOF'
s=open('cells_b.py').read()
s=s.replace('print("functional grid", fshape, "zooms", fzooms, "affine origin", faff[:3, 3])','print("functional grid", fshape, "zooms", tuple(round(float(z), 4) for z in fzooms), "affine origin", faff[:3, 3])')
s=s.replace('''print("largest correlation of global series between two runs: %.3f (%s, %s)" % offdiag_max(np.corrcoef(G)))''','''print("largest correlation of the frame-to-frame change of the global series between two runs: %.3f (%s, %s)" % offdiag_max(np.corrcoef(np.diff(G, axis=1))))''')
s=s.replace('''    dv = np.r_[0, np.abs(np.diff(runs[k]["glob"]))]''','''    dv = np.r_[0, np.sqrt((np.diff(runs[k]["ts"], axis=0) ** 2).mean(axis=1))]  # DVARS of the atlas voxels''')
s=s.replace('''signal (DVARS of the unsmoothed global series)''','''signal (DVARS over the atlas voxels)''')
s=s.replace('''print("median over runs of corr(FD, |d global|) by lag (frames):")''','''print("median over runs of the Spearman correlation of FD with DVARS shifted by a lag (frames):")''')
open('cells_b.py','w').write(s)
s=open('cells_e.py').read()
s=s.replace('''hyp_comb = [n for n in names_roi if grp[n] == "hypo_comb" or (grp[n] == "hypo" and side[n] is None)]''','''hyp_comb = [n for n in names_roi if grp[n] == "hypo_comb" or (grp[n] == "hypo" and pd.isna(side[n]))]
print("nuclei, left and right combined:", hyp_comb)''')
open('cells_e.py','w').write(s)
s=open('cells_d.py').read()
s=s.replace('''grp = dict(zip(roi.roi, roi.group)); side = dict(zip(roi.roi, roi.side))''','''grp = dict(zip(roi.roi, roi.group)); side = {n: (None if pd.isna(x) else x) for n, x in zip(roi.roi, roi.side)}''')
open('cells_d.py','w').write(s)
s=open('cells_f.py').read()
s=s.replace('''    ica = FastICA(n_components=30, whiten="unit-variance", random_state=sd, max_iter=1000)
    S = ica.fit_transform(Vt.T)  # voxels x components''','''    ica = FastICA(n_components=30, whiten="unit-variance", random_state=sd, max_iter=2000, tol=1e-3)
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        S = ica.fit_transform(Vt.T)  # voxels x components
    print(f"  FastICA seed {sd}: {ica.n_iter_} iterations, converged: {not any('converge' in str(x.message) for x in w)}")''')
s=s.replace('''from sklearn.decomposition import FastICA''','''import warnings
from sklearn.decomposition import FastICA''')
open('cells_f.py','w').write(s)
EOF
grep -n "is None" cells_*.py
```

```
the 30 group maps; stage 2, temporal regression on the variance-normalized time courses), then for each
component a two-sample t test of male against female maps, both directions, family-wise corrected over
voxels by permutation of the sex labels: (a) TFCE (H = 2, E = 0.5, 26-connectivity, as randomise -T, with 50
height steps), the deciding reading; (b) voxelwise maximum t, a variant. With 12 mice there are 792
distinct relabelings, fewer than the 5000 permutations the claims file names, so all of them are used,
cells_d.py:33:        roi_defs.append((nm if sd is None else f"{nm}_{sd}", "other", sd, [v]))
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/build/cells_h.py <<'PYEOF'
md(r'''
## Blocked claims

The paper's ex vivo T2-weighted volumes, diffusion and tractography data and its 1H-MRS spectra are not in
this dataset, and the paper says they are available from the corresponding authors on request (Data
availability); no public deposit of them was found (the authors' other EBRAINS deposits for this paper
are the template, EBRAINS:BCZD-T18, and the segmentation, EBRAINS:2SN7-JH7). The claims that rest on them
are blocked as `data_missing`: fig2b-mpn-volume, fig2b-volumes-male-larger, volume-no-other-dimorphism,
fig2c-so-volume-left, fig2d-fa-female-higher, md-rd-no-difference, ndi-range, fig2e-lpo-fa-right,
fig2e-pmv-fa-female, fig2e-mpn-mpoa-fa-male, fig2f-lpo-odi-male, noddi-no-sex-difference,
sc-no-sex-difference, fig3bc-sli-right, fig3de-lha-connections, arh-vmh-me-structural, fig9c-gaba-male,
fig9c-naa-male, fig9c-ins-gly-male, mrs-no-other-differences, mrs-serine-detected, and fig4-7-wdsc,
which needs the group tractography matrix as well as the rs-fMRI.
''')

code(r'''
print(f"notebook run time {(time.time() - t0) / 60:.1f} min; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.1f} GB")
''')
PYEOF
sed -i 's/"cells_f.py", "cells_g.py"\]/"cells_f.py", "cells_g.py", "cells_h.py", "cells_i.py"]/' $TMPDIR/build/build.py
cd $TMPDIR/build && . ../env/bin/activate && python build.py && cd entries/sicardi-2026 && date -u && (time jupyter nbconvert --to notebook --execute reproduce_sicardi_2026.ipynb --output $TMPDIR/full_out.ipynb --ExecutePreprocessor.timeout=6000 2>&1 | grep -v WARNING | tail -5); date -u
```

```
entries/sicardi-2026/reproduce_sicardi_2026.ipynb 44
Mon Dec 21 19:24:08 UTC 2026
[NbConvertApp] Converting notebook reproduce_sicardi_2026.ipynb to notebook
[NbConvertApp] Writing 126712 bytes to /tmp/claude-1001/full_out.ipynb

real	24m7.829s
user	44m29.336s
sys	0m43.374s
Mon Dec 21 19:48:16 UTC 2026
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; python $TMPDIR/show.py $TMPDIR/full_out.ipynb 0 | cut -c1-260 > $TMPDIR/full.txt; wc -l $TMPDIR/full.txt; sed -n 1,140p $TMPDIR/full.txt
```

```
567 /tmp/claude-1001/full.txt
=== cell 1 
=== cell 3 
51 objects in the dataset; 24 BOLD runs, each with a motion table
  other file: Licence-CC-BY.pdf 127919
  other file: data-descriptor_dd1321f586d3.pdf 360791
  other file: preview-image_dd1321f586d3.png 37751
                 subject sex from name   runs
 HAMBURGERSfmrirsfemale1             F [3, 4]
 HAMBURGERSfmrirsfemale2             F [3, 4]
 HAMBURGERSfmrirsfemale3             F [3, 4]
 HAMBURGERSfmrirsfemale4             F [3, 4]
HAMBURGERSfmrirsfemale51             F [3, 4]
HAMBURGERSfmrirsfemale52             F [3, 4]
 HAMBURGERSfmrirsfemale6             F [3, 4]
   HAMBURGERSfmrirsmale1             M [3, 4]
   HAMBURGERSfmrirsmale2             M [3, 4]
   HAMBURGERSfmrirsmale3             M [3, 4]
   HAMBURGERSfmrirsmale4             M [3, 4]
   HAMBURGERSfmrirsmale5             M [3, 4]
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 160,330p $TMPDIR/full.txt
```

```
labels whose values the segmentation holds but its label file lacks, or the reverse: []

=== cell 19 ['claim:fig8b-excluded-nuclei']
            paper  nn_in_all_runs  nn_any  majority_in_all_runs  voxels_40um  nn_in_all_runs_kept  nn_any_kept  majority_in_all_runs_kept
nucleus                                                                                                                                  
AHA      retained              46      46                    43         7302                 True         True                       True
ARH      retained              18      18                    18         3315                 True         True                       True
AVPV     excluded               1       1                     1          233                False        False                      False
DMH      retained              33      33                    29         4667                 True         True                       True
LA       retained              11      11                    11         2467                 True         True                       True
LHA      retained             175     175                   177        27811                 True         True                       True
LPO      retained              86      86                    81        14814                 True         True                       True
MBs      retained              60      60                    55         8759                 True         True                       True
ME       excluded               6       6                     4         1043                 True         True                      False
MnPO     retained               4       4                     3          850                False        False                      False
MPN      retained              22      22                    28         3755                 True         True                       True
MPOA     retained              62      62                    56         9
[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 340,567p $TMPDIR/full.txt
```

```
SuM    0.04   0.06   0.02   0.02   0.03   0.05   0.05   0.08   0.01   0.02  -0.04    0.2*   0.03   0.05  0.47*  -0.01    0.02    NaN
range of mean z between nuclei: -0.052 to 0.710
8d, per nucleus: significant ROIs (of 142), and the three with largest mean z
  MPOA    0   midbrain 0.12, periaqueductal grey 0.10, basal forebrain_R 0.10
  LPO     0   basal forebrain_L 0.31, basal forebrain_R 0.30, bed nucleus of stria terminalis_R 0.19
  MPN     0   basal forebrain_R 0.07, CA1Py_L 0.06, colliculus: superior_L 0.06
  PVH     0   Anterior olfactory nucleus_R 0.07, bed nucleus of stria terminalis_R 0.07, Cingulate cortex: area 29c_L 0.07
  SO      0   basal forebrain_L 0.16, basal forebrain_R 0.14, Medial amygdala_L 0.11
  AHA     0   Cingulate cortex: area 29c_L 0.07, Cingulate cortex: area 29c_R 0.07, thalamus_L 0.07
  LA      0   GrDG_L 0.08, Temporal association area_L 0.07, MoDG_L 0.07
  LHA     0   basal forebrain_R 0.19, basal forebrain_L 0.19, MoDG_L 0.16
  VMH     0   amygdala_L 0.10, Ventral nucleus of the endopiriform claustrum_L 0.08, Primary motor cortex_R 0.07
  ARH     0   Secondary auditory cortex: dorsal area_R 0.08, Secondary auditory cortex: ventral area_L 0.06, thalamus_R 0.06
  DMH     0   Cingulate cortex: area 30_L 0.05, Intermediate nucleus of the endopiriform claustrum_L 0.05, thalamus_L 0.05

  PH      0   midbrain 0.08, Dorsal tenia tecta_L 0.08, SLu_R 0.08
  PMv     0   Frontal cortex: area 3_L 0.08, Primary motor cortex_L 0.08, midbrain 0.06
  PMd     0   colliculus: inferior_L 0.06, Primary visual cortex_R 0.06, Insular region: not subdivided_L 0.06
  MBs     0   colliculus: superior_L 0.07, midbrain 0.07, Ventral nucleus of the endopiriform claustrum_L 0.06
  VOLT    0   periaqueductal grey 0.06, Cingulate cortex: area 30_L 0.06, Cingulate cortex: area 24a_R 0.06
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py --help 2>&1 | head -20; sed -n 1,60p entries/fouke-2025/README.md; grep -n "python\|requires" entries/fouke-2025/entry.yaml; ls executed | head -3
```

```
Mon Dec 21 19:49:14 UTC 2026
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/build; python - <<'EOF'
s=open('cells_b.py').read()
s=s.replace('''ident = [(keys[i], keys[j])''','''i51 = [i for i, k in enumerate(keys) if k[0].endswith("female51")]
i52 = [i for i, k in enumerate(keys) if k[0].endswith("female52")]
c5152 = [CI[i, j] for i in i51 for j in i52]
print("mean-image correlation between female51 and female52 runs: %s; between-subject pairs above the smallest of these: %d of %d"
      % (np.round(c5152, 4).tolist(), sum(x >= min(c5152) for x in diff), len(diff)))
ident = [(keys[i], keys[j])''')
open('cells_b.py','w').write(s)
s=open('cells_g.py').read()
s+='''
code(r\'\'\'
# seed dependence: the group ICA under the four other seeds, then dual regression and the test; the TFCE
# null from 99 random relabelings (seeded from this claim) to keep the run short, the voxelwise null
# from all 792
print("main seed: TFCE FWE p<0.05 in", int((drt.p_fwe_tfce < 0.05).sum()), "component-directions; voxelwise", int((drt.p_fwe_t < 0.05).sum()))
def dual_regression(M):
    Mg = M - M.mean(0)
    out = []
    for s in subjects:
        x = subj_data[s] - subj_data[s].mean(axis=1, keepdims=True)
        tc = np.linalg.lstsq(Mg, x.T, rcond=None)[0].T
        tc = (tc - tc.mean(0)) / tc.std(0)
        out.append(np.linalg.lstsq(tc, x - x.mean(0), rcond=None)[0])
    return np.stack(out)
rng = np.random.default_rng(seed("ica-no-sex-difference"))
sub_perms = [males] + [rng.permutation(males) for _ in range(99)]
for k in range(1, 5):
    sd = seed("fig8a-novel-hypothalamic-components") + 1000 * k
    m2, _ = group_ica(sd)
    D2 = dual_regression(m2)
    T2 = hypo.tstats(D2, males)
    ob = np.array([[hypo.tfce_max(sg * T2[c], pidx, box) for sg in (1, -1)] for c in range(30)])
    nt_, _ = hypo.perm_null(D2, sub_perms, pidx, box, steps=50, workers=3)
    p_tf = (nt_ >= ob[None] - 1e-9).mean(0)
    tmx = np.array([[(sg * T2[c]).max() for sg in (1, -1)] for c in range(30)])
    nullt = np.array([[[(sg * hypo.tstats(D2, lab)[c]).max() for sg in (1, -1)] for c in range(30)] for lab in perms[:0]]) if False else None
    tt = np.stack([hypo.tstats(D2, lab).max(axis=1) for lab in perms]), np.stack([(-hypo.tstats(D2, lab)).max(axis=1) for lab in perms])
    p_t = np.stack([(tt[0] >= tmx[None, :, 0] - 1e-9).mean(0), (tt[1] >= tmx[None, :, 1] - 1e-9).mean(0)], axis=1)
    print(f"seed {sd}: TFCE FWE p<0.05 (100 relabelings) in {(p_tf < 0.05).sum()} component-directions, smallest p {p_tf.min():.3f}; "
          f"voxelwise FWE p<0.05 (792) in {(p_t < 0.05).sum()}, smallest {p_t.min():.4f}")
\'\'\', ["claim:ica-no-sex-difference"])
'''
open('cells_g.py','w').write(s)
EOF
grep -n "if False" cells_g.py
```

```
88:    nullt = np.array([[[(sg * hypo.tstats(D2, lab)[c]).max() for sg in (1, -1)] for c in range(30)] for lab in perms[:0]]) if False else None
Shell cwd was reset to
```

**Agent**

Remove that leftover line.

**Agent calls Bash**

```bash
cd $TMPDIR/build; sed -i '88d' cells_g.py; sed -n 80,95p cells_g.py
```

```
sd = seed("fig8a-novel-hypothalamic-components") + 1000 * k
    m2, _ = group_ica(sd)
    D2 = dual_regression(m2)
    T2 = hypo.tstats(D2, males)
    ob = np.array([[hypo.tfce_max(sg * T2[c], pidx, box) for sg in (1, -1)] for c in range(30)])
    nt_, _ = hypo.perm_null(D2, sub_perms, pidx, box, steps=50, workers=3)
    p_tf = (nt_ >= ob[None] - 1e-9).mean(0)
    tmx = np.array([[(sg * T2[c]).max() for sg in (1, -1)] for c in range(30)])
    tt = np.stack([hypo.tstats(D2, lab).max(axis=1) for lab in perms]), np.stack([(-hypo.tstats(D2, lab)).max(axis=1) for lab in perms])
    p_t = np.stack([(tt[0] >= tmx[None, :, 0] - 1e-9).mean(0), (tt[1] >= tmx[None, :, 1] - 1e-9).mean(0)], axis=1)
    print(f"seed {sd}: TFCE FWE p<0.05 (100 relabelings) in {(p_tf < 0.05).sum()} component-directions, smallest p {p_tf.min():.3f}; "
          f"voxelwise FWE p<0.05 (792) in {(p_t < 0.05).sum()}, smallest {p_t.min():.4f}")
''', ["claim:ica-no-sex-difference"])
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/build/cells_i.py <<'PYEOF'
RESULTS = {
"fmri-dataset-link": r'''
**Result: partially reproduced.** The dataset holds 12 mice (7 named female, 5 male), not 13, each with
two runs of 400 frames at TR 1.5 s on a grid that shares the HypoAtlas origin. The atlas lies on the
series: the CSF to tissue contrast of the mean EPI is largest with no shift along x and the slice axis
(1.419) and with a shift of one functional voxel (0.17 mm) along z (1.464 against 1.419). All 807
HypoAtlas voxels on the functional grid are nonzero in every run. The sex split is neither Table S5's
(6 and 6) nor the archive's (6 male, 7 female).
''',
"atlas-24-nuclei": r'''
**Result: partially reproduced.** The deposited segmentation holds all 24 nuclei of Table 1, and one
more structure, the zona incerta (labels 444 and 445), so it holds 25 distinct structures, not 24. Of
the 24, 20 have left and right labels and 4 (ME, MnPO, SuM, VOLT) are single midline labels. Labels
424 and 425, which stand in Table 1's place of the LA (lateroanterior hypothalamic nucleus), are named
"lateral_amygdlaloid" in the label file.
''',
"fig8b-excluded-nuclei": r'''
**Result: partially reproduced.** With the criterion's nearest-neighbour resampling and the voxels
nonzero in every run, five of the six excluded nuclei have fewer than 6 voxels (AVPV 1, SCN 3, VLPO 4,
VMPO 4, PeVN 5), and the ME has 6. Of the 18 nuclei the paper keeps, 14 have 6 or more; the SO (5), PMv
(5), PMd (3) and MnPO (4) fall below 6. The VMH keeps 66 voxels and the ARH 18. With the majority-vote
resampling the ME also falls below 6 (4), so all six excluded nuclei fall below 6, but 13 of the 18 kept
nuclei reach 6 (the VOLT falls to 2).
''',
"fc-no-sex-difference": r'''
**Result: reproduced.** No pair differs between the 5 males and 7 females after Benjamini-Hochberg
correction over all 5214 pairs (528 within the hypothalamus, 4686 with the rest): the smallest corrected
p is 0.675 (MPN_L with ARH_L) in the main reading and at least 0.333 in every reading and network. Of the
uncorrected tests, 280 of 5214 (5.4%) are below 0.05. The largest male-female difference of mean z is
0.18. NBS (a variant) finds no significant component (M>F p 0.055 to 0.064 over the five seeds, F>M
0.20 to 0.21).
''',
"fig8cd-significant-connections": r'''
**Result: reproduced.** Under reading (b) (Mann-Whitney U against zeros), with the nuclei left and
right combined, 59 of 153 nucleus pairs (8c) and 120 of 2556 nucleus by region pairs (8d) are
significant at BH p < 0.01, nearly all positive. Under reading (a) (Wilcoxon signed-rank against 0), 39
of 153 pairs of 8c are significant and none of 8d: with 12 mice the smallest Wilcoxon p is 0.00049,
which BH over 2556 pairs passes at 0.01 only when at least 125 pairs reach it. The edge-cut and
censoring readings change the counts by at most 5.
''',
"fc-arh-vmh": r'''
**Result: reproduced.** The ARH-VMH pair (mean z 0.213) is significant under both readings of the test
(BH p 0.0029 and 6e-05), the VMH is the ARH's strongest partner among the retained nuclei, and the pair
ranks 9th of the 39 (a) or 59 (b) significant pairs, inside the top quarter. Every edge-cut and
censoring reading gives the same.
''',
"fc-subiculum-mpoa": r'''
**Result: not reproduced.** The MPOA's mean z with the subiculum is 0.041 (left) and 0.083 (right), and
neither pair is significant at BH p < 0.01 under any reading (smallest corrected p 0.026, right
subiculum, reading b).
''',
"fc-lha-dmh": r'''
**Result: not reproduced.** The LHA-DMH mean z is 0.027 (per mouse -0.063 to 0.143), uncorrected p 0.27
(a) and 0.48 (b), not significant under any reading.
''',
"fli-no-lateralization": r'''
**Result: reproduced.** No intercept and no sex effect of fLi is significant after BH correction over
the 15 nuclei, under either overall mean or any edge-cut and censoring reading (smallest corrected p
0.323 for the intercepts and 0.155 for sex). Uncorrected, the PMv intercept is below 0.05 under reading
(a) of the main pipeline. The one-sample Wilcoxon variant finds none (smallest corrected p 0.183). The
index is unstable: its denominator, a mean z near zero, comes as close to 0 as 0.0001 (MPN), giving fLi
up to 198.
''',
"figs3-known-networks": r'''
**Result: reproduced.** Under threshold (a), z > 2, the naming rule finds all four networks among the
30 components (default mode, component 25; hippocampus, 2; hypothalamus, 24; lateral cortex, 23);
under (b) three (no hypothalamic component). With the other four seeds the count under (a) is 4, 3, 4
and 4. The rule names most components after the lateral cortex, the largest group; with voxels outside
the four groups counted as a fifth group, only two networks are found under either threshold.
''',
"fig8a-novel-hypothalamic-components": r'''
**Result: reproduced.** Under threshold (a), seven components have suprathreshold voxels in both the
LPO and the basal forebrain (standing for the diagonal band, which DSURQE does not label) and are not
one of the four network components. In these seven the LPO holds 1 to 3 voxels; the component with
most LPO and basal forebrain voxels (24: 42 and 200 voxels, 136 hypothalamic) is the one named the
hypothalamic network. Each of the other seeds gives at least 7 such components.
''',
"ica-no-sex-difference": r'''
**Result: not reproduced.** Under the deciding reading, TFCE with family-wise correction over voxels
within each component and all 792 relabelings, four component-directions show a sex difference at
p < 0.05 (components 28, 16 and 14 female > male, 15 male > female; smallest p 0.019); the voxelwise
variant finds five. These are 60 tests (30 components, two directions) each corrected only over voxels,
and about three would pass by chance. The seed check below shows how many pass with the group ICA
redone under other seeds. The ICA and dual regression are a Python substitute for FSL's.
''',
}
PYEOF
python - <<'EOF'
import os
p=os.environ['TMPDIR']+'/build/build.py'
s=open(p).read()
s=s.replace('''nb = nbformat.v4.new_notebook()
for kind, src, tags in g["CELLS"]:''','''cells = list(g["CELLS"])
R = g.get("RESULTS", {})
for cid, txt in R.items():
    last = max(i for i, c in enumerate(cells) if f"claim:{cid}" in c[2])
    cells.insert(last + 1, ("markdown", txt.strip("\\n"), []))
nb = nbformat.v4.new_notebook()
for kind, src, tags in cells:''')
s=s.replace('"cells_h.py", "cells_i.py"]','"cells_h.py", "cells_i.py", "cells_j.py"]')
open(p,'w').write(s)
EOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd $TMPDIR/build; sed -i 's/The seed check below shows how many pass with the group ICA\nredone/X/' cells_i.py; python - <<'EOF'
s=open('cells_i.py').read()
s=s.replace("The seed check below shows how many pass with the group ICA\nredone under other seeds.","The seed check above shows how many pass with the group ICA\nredone under other seeds.")
open('cells_i.py','w').write(s)
EOF
cat > cells_j.py <<'PYEOF'
md(r'''
## Summary

| claim | outcome |
|---|---|
| fmri-dataset-link | partially reproduced (12 mice, not 13) |
| atlas-24-nuclei | partially reproduced (24 nuclei plus the zona incerta; 4 midline nuclei have one label) |
| fig8b-excluded-nuclei | partially reproduced (5 of 6 below 6 voxels; 4 of the 18 kept nuclei also below 6) |
| fc-no-sex-difference | reproduced |
| fig8cd-significant-connections | reproduced (under reading b; reading a gives none for 8d) |
| fc-arh-vmh | reproduced |
| fc-subiculum-mpoa | not reproduced |
| fc-lha-dmh | not reproduced |
| fli-no-lateralization | reproduced |
| figs3-known-networks | reproduced (seed sensitive; Python substitute for Melodic) |
| fig8a-novel-hypothalamic-components | reproduced (Python substitute for Melodic) |
| ica-no-sex-difference | not reproduced (Python substitute for Melodic and dual regression) |
| fig4-7-wdsc | blocked, data missing |
| 21 claims on the ex vivo volumes, diffusion, tractography and MRS | blocked, data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

**How the analysis differs from the paper's.** The deposited series are RABIES outputs before confound
correction; the cleaning was redone here from the Methods and the Reporting Summary, with the CSF mask
and the framewise displacement approximated (the RABIES masks and FD are not deposited) and censoring
removing 2 of 9600 frames. The atlas is the HypoAtlas over the DSURQE labels, merged here; three Table 1
regions have no DSURQE label (VTA, substantia nigra, olfactory peduncle). The brain mask is the voxels
nonzero in every run, not the RS2-Net masks. Group ICA and dual regression are a Python substitute for
FSL Melodic and dual_regression, with maps scaled to z by their spatial spread and a Gaussian mixture
standing for Melodic's mixture model; the TFCE uses 50 height steps. The analysis has 12 mice where the
paper has 13.

**What was found about the dataset.** 12 mice (7 named female, 5 male) where the description says 13
(6 male, 7 female) and Table S5 lists 12 (6 female, 6 male). The data descriptor gives the strain as
C57BL/6N, the paper C57BL/6J. The motion tables' 24 columns carry no units or definitions. Checks that
passed: every run has 400 frames at 1.5 s on one grid aligned with the atlas; no recording is deposited
twice (the largest correlation of frame-to-frame global signal change between runs is 0.18); the motion
tables share the clock of the series (FD and DVARS correlate most at lag 0 in all 24 runs).
''')
PYEOF
python build.py; date -u
```

```
entries/sicardi-2026/reproduce_sicardi_2026.ipynb 58
Mon Dec 21 19:50:11 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/sicardi-2026; rm -rf __pycache__; cat > requirements.in <<'EOF'
aiohttp
fsspec
nibabel
numpy
pandas
requests
scikit-learn
scipy
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: sicardi-2026
type: reproduction
title: Resting-state fMRI of the mouse hypothalamus on the HypoAtlas (Sicardi et al. 2026)
description: Tests the resting-state fMRI findings of Sicardi, Labouré-Santavicca, Prévot, Ciobanu and
  colleagues (2026) on EBRAINS dataset YWYK-MGF, which holds two runs of 12 mice normalized to the
  HypoAtlas. It places the paper's hypothalamic segmentation, merged into the DSURQE atlas, on the
  series, checks which nuclei survive at functional resolution, and tests sex differences, significant
  connections, lateralization and group ICA networks. The paper's ex vivo anatomy, diffusion,
  tractography and MRS data are not public.
license: Apache-2.0
notebooks:
- path: reproduce_sicardi_2026.ipynb
  title: Reproducing Sicardi et al. (2026) from EBRAINS:YWYK-MGF
  runtime_minutes: 40
helpers:
- hypo.py
related:
- id: ebrains:YWYK-MGF/v1
  relation: uses_data
- id: doi:10.64898/2026.01.08.698542
  relation: reproduces
EOF
grep -rn "ebrains:" ../*/entry.yaml | head -3; cd ../..; python tools/entry.py lock entries/sicardi-2026 2>&1 | tail -5; date -u
```

```
../arsenault-2019/entry.yaml:19:- id: ebrains:12X0-NBY/v1
../bianchi-2022/entry.yaml:23:- id: ebrains:VAV5-BXU/v1
../celotto-2020/entry.yaml:18:- id: ebrains:QFZK-FXS/v2
wrote sicardi-2026/requirements.lock.txt (Python 3.13, with hashes)
Mon Dec 21 19:50:20 UTC 2026
```

**Agent calls Bash**

```bash
cd  python tools/entry.py check entries/sicardi-2026 2>&1 | tail -20
```

```
0 error(s)
```

**Agent calls Bash**

```bash
cd  date -u; time python tools/entry.py all entries/sicardi-2026 2>&1 | tail -15; date -u
```

```
Mon Dec 21 19:50:32 UTC 2026
Installed kernelspec registry-sicardi-2026 in executed/sicardi-2026/.venv/share/jupyter/kernels/registry-sicardi-2026
0 error(s)
pass  reproduce_sicardi_2026.ipynb  (2208 s)

real	36m55.689s
user	70m59.622s
sys	1m42.422s
Mon Dec 21 20:27:28 UTC 2026
```

**Agent calls Bash**

```bash
cd  ls executed/sicardi-2026/; . $TMPDIR/env/bin/activate; python $TMPDIR/show.py executed/sicardi-2026/reproduce_sicardi_2026.ipynb 0 | cut -c1-260 > $TMPDIR/ex.txt; diff <(grep -v "in [0-9]* s\|run time\|peak memory" $TMPDIR/full.txt | sed 's/=== cell [0-9]*//') <(grep -v "in [0-9]* s\|run time\|peak memory" $TMPDIR/ex.txt | sed 's/=== cell [0-9]*//') | head -80
```

```
reproduce_sicardi_2026.ipynb
result.json
74a75
> mean-image correlation between female51 and female52 runs: [0.8775, 0.8846, 0.874, 0.8804]; between-subject pairs above the smallest of these: 167 of 264
353d353
< 
366a367
> 
560a562,580
> 
>  ['claim:ica-no-sex-difference']
> main seed: TFCE FWE p<0.05 in 4 component-directions; voxelwise 5
> 
>   FastICA seed 1194361463: 34 iterations, converged: True
> 
> seed 1194361463: TFCE FWE p<0.05 (100 relabelings) in 3 component-directions, smallest p 0.010; voxelwise FWE p<0.05 (792) in 4, smallest 0.0025
> 
>   FastICA seed 1194362463: 28 iterations, converged: True
> 
> seed 1194362463: TFCE FWE p<0.05 (100 relabelings) in 1 component-directions, smallest p 0.020; voxelwise FWE p<0.05 (792) in 3, smallest 0.0076
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/build; python - <<'EOF'
s=open('cells_i.py').read()
old="""and about three would pass by chance. The seed check above shows how many pass with the group ICA
redone under other seeds. The ICA and dual regression are a Python substitute for FSL's."""
new="""and about three would pass by chance. With the group ICA redone under the four other seeds (TFCE
null from 100 relabelings), 3, 1, 1 and 2 component-directions pass, so every seed gives the same
outcome. The ICA and dual regression are a Python substitute for FSL's."""
assert old in s; s=s.replace(old,new); open('cells_i.py','w').write(s)
s=open('cells_j.py').read()
old="censoring\nremoving 2 of 9600 frames"
assert old in s; s=s.replace(old,"censoring\nremoving 2 of 9600 frames (FD > 0.05 mm)")
old="""twice (the largest correlation of frame-to-frame global signal change between runs is 0.18);"""
new="""twice (the largest correlation of frame-to-frame global signal change between runs is 0.18), and
the two mice named female51 and female52 differ as two mice do (mean-image correlation 0.874 to 0.885,
below 167 of the 264 correlations between different mice);"""
assert old in s; s=s.replace(old,new); open('cells_j.py','w').write(s)
EOF
python build.py; sed -i 's/runtime_minutes: 40/runtime_minutes: 37/' entries/sicardi-2026/entry.yaml; date -u
```

```
entries/sicardi-2026/reproduce_sicardi_2026.ipynb 58
Mon Dec 21 20:27:46 UTC 2026
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "entries/sicardi-2026/README.md",
 "content": "# Sicardi et al. (2026) from EBRAINS:YWYK-MGF\n\nTests the resting-state fMRI findings of\n[Sicardi et al. (2026)](https://doi.org/10.64898/2026.01.08.698542) on\n[EBRAINS:YWYK-MGF](https://doi.org/10.25493/YWYK-MGF) (v1), which holds two runs of 400 frames from each\nof 12 mice, motion-corrected and normalized to the paper's HypoAtlas template. The paper's\nhypothalamic segmentation ([EBRAINS:2SN7-JH7](https://doi.org/10.25493/2SN7-JH7)) is merged into the\nDSURQE atlas, as the paper did, to give the regions. The ex vivo volumes, diffusion, tractography and\nMRS of the paper are available from its authors on request and are not tested.\n\n| Claim | Outcome |\n|---|---|\n| The dataset holds the paper's rs-fMRI (13 mice) and the atlas can be placed on it | Partially reproduced (12 mice) |\n| 24 hypothalamic nuclei segmented, left and right apart | Partially reproduced |\n| ME, SCN, VLPO, VMPO, AVPV and PeVN too small at fMRI resolution | Partially reproduced |\n| No sex difference in functional connectivity | Reproduced |\n| Significant connections among the nuclei and with the rest of the brain | Reproduced |\n| Strong ARH-VMH functional connectivity | Reproduced |\n| Subiculum-MPOA functional connectivity | Not reproduced |\n| LHA-DMH functional connectivity | Not reproduced |\n| No functional lateralization | Reproduced |\n| Group ICA recovers four known networks | Reproduced (seed sensitive) |\n| ICA components involving the LPO and the diagonal band | Reproduced |\n| No sex difference in the ICA networks (dual regression) | Not reproduced |\n| Structure-function coupling (wDSC) | Blocked: data missing |\n| Volumes, diffusion, tractography and MRS (21 claims) | Blocked: data missing |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nThe deposited series are RABIES outputs before confound correction, so the cleaning (smoothing,\nband-pass, confound regression, edge cut, censoring) is redone here from the paper's Methods and\nReporting Summary. FSL cannot be installed in the entry's environment, so the group ICA and dual\nregression are a Python substitute. The dataset holds 12 mice (7 named female, 5 male) where its\ndescription says 13 (6 male, 7 female).\n\nChecks made on the data: frame counts, TR and grid of every run; the atlas's alignment with the mean\nEPI image; recordings deposited twice (none); the shared clock of the motion tables and the series\n(framewise displacement and DVARS peak together at lag 0 in all 24 runs).\n\nThe attempt record, with the reasons and the differences from the paper's method, is\n[`attempts/sicardi-2026-01.yaml`](../../attempts/sicardi-2026-01.yaml).\n\n- `reproduce_sicardi_2026.ipynb`: the analysis. It takes about 37 minutes: about 7 to stream the 24\n  runs (3.3 GB), and most of the rest for the permutation tests of the dual regression.\n- `hypo.py`: loading the runs and the merged atlas, the cleaning, and the permutation test with TFCE.\n  Other notebooks on this dataset can import it.\n"
}
```

```
File created successfully at: entries/sicardi-2026/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  ls schemas; sed -n '/^findings:/,$p' attempts/fouke-2025-01.yaml | head -60; grep -n "blocked_by\|missing_datasets\|seed_sensitive\|assumed" attempts/fouke-2025-01.yaml | head
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
findings:
- kind: data_missing
  statement: The dandiset holds only the freely swimming tracking of Figure 1 and Figure S1. The
    two-photon imaging and the head-fixed tail tracking behind Figures 2 to 4 are not in it, and
    the GitLab repository the paper names for all behavioural and imaging data holds analysis
    notebooks only. Nine of the paper's main findings cannot be tested.
- kind: metadata_insufficient
  statement: The stimulus codes 0 to 20 have no names or description in the files or the
    dandiset metadata. They can be named only from the paper's analysis notebook and the protocol
    file of its stimulus software.
- kind: code_mismatch
  statement: The paper's analysis notebook labels code 9 as lateral right and 11 as lateral left,
    while its conversion of the stimulus software's names gives the reverse (it carries a remap
    that swaps them). The data do not settle which is right; zebrafish barely turn to either, and
    Danionella turn more to the right for code 11, which fits the stimulus software's assignment
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
def show(d,ind=0,depth=0):
    if depth>4: return
    for k,v in d.get('properties',{}).items():
        print(' '*ind+k, v.get('type',''), v.get('enum',''), ('REQ' if k in d.get('required',[]) else ''))
        if v.get('type')=='object': show(v,ind+2,depth+1)
        if v.get('type')=='array' and isinstance(v.get('items'),dict): show(v['items'],ind+2,depth+1)
print(s.get('required'))
show(s)
print(json.dumps(s.get('$defs',{}).keys().__repr__()))
EOF
```

```
['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes']
schema_version   REQ
id string  REQ
datasets array  REQ
  archive string  REQ
  id string  REQ
  version string  REQ
  modified string  
  doi string  
  relation  ['primary', 'reuses'] REQ
missing_datasets array  
  archive string  
  id string  
  name string  
  why string  REQ
paper string  REQ
date string  REQ
entry string  
deprecated object  
  date string  REQ
[... 92 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "attempts/sicardi-2026-01.yaml",
 "content": "schema_version: 3\nid: sicardi-2026-01\ndatasets:\n- archive: ebrains\n  id: YWYK-MGF\n  version: v1\n  doi: 10.25493/YWYK-MGF\n  relation: primary\npaper: doi:10.64898/2026.01.08.698542\ndate: 2026-12-21\nentry: sicardi-2026\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/50872899290\ninputs:\n- what: The HypoAtlas segmentation of 24 hypothalamic nuclei (HypoAtlas.nii.gz and\n    HypoAtlas_labels.txt), deposited by the paper's authors for this paper and placed on the\n    functional series to define the hypothalamic regions. The paper is not yet listed on it in\n    the registry.\n  source: EBRAINS doi:10.25493/2SN7-JH7, version v1 (Knowledge Graph id\n    3162a2f8-54a9-4389-80c0-7fb0097d1db4)\n- what: The DSURQE 40 um labels and their ITK-SNAP name mapping, into which the paper merged the\n    HypoAtlas (Results, Atlas integration); they give the non-hypothalamic regions of Table 1 and\n    the ventricles used for the CSF regressor. DSURQE has no DOI or versioned release; the two\n    files are pinned by SHA-256 (labels 410bac00b9cb91a3d0d9376f17c2dfbbe36f37a2d100aeca8c60912cd59dd320,\n    mapping c19eaf378a1adebb060b6739ecc817289efedadad34f7d1bd934d809dc46c4a4), and the helper\n    refuses other content.\n  source: https://www.mouseimaging.ca/repo/DSURQE_40micron/Dorr_2008_Steadman_2013_Ullmann_2013_Richards_2011_Qiu_2016_Egan_2015_40micron/\n    (nifti/DSURQE_40micron_labels.nii and mappings/DSURQE_40micron_itksnap_mapping.txt, Last-Modified\n    2025-05-16)\noutcomes:\n- claim: fmri-dataset-link\n  outcome: partially_reproduced\n  notebook: reproduce_sicardi_2026.ipynb\n  output: claim:fmri-dataset-link\n  notes: The dataset holds 12 mice, not 13; 7 are named female and 5 male, against 6 and 6 in Table\n    S5 and 6 male and 7 female in the archive's description. Every mouse has two runs (run 03 and\n    run 04) of 400 frames at TR 1.5 s, on one grid of 72 x 54 x 55 voxels of 0.173 x 0.35 x 0.173 mm\n    whose origin is the HypoAtlas's. The atlas lies on the series. The ratio of the mean EPI in the\n    ventricles to that in the other atlas labels is largest with no shift along x and the slice\n    axis (1.419) and with a shift of one functional voxel along z (1.464), so the alignment is\n    within one voxel. All 807 HypoAtlas voxels on the functional grid are nonzero in every run.\n    The dependent claims are tested on the 12 mice; their sex comparisons have 5 males and 7\n    females where the paper had 13 mice.\n  deviations:\n  - The paper's brain masks (RS2-Net) are not deposited; the voxels nonzero in every run stand for\n    their intersection.\n- claim: atlas-24-nuclei\n  outcome: partially_reproduced\n  notebook: reproduce_sicardi_2026.ipynb\n  output: claim:atlas-24-nuclei\n  measured: 25\n  notes: The deposited segmentation (EBRAINS:2SN7-JH7 v1) has 46 labels for 25 structures, the 24\n    nuclei of Table 1 and the zona incerta (labels 444 and 445), which Table 1 does not list. Of\n    the 24, 20 have separate left and right labels and the ME, MnPO, SuM and VOLT are single\n    midline labels. Labels 424 and 425 stand in Table 1's place of the LA, the lateroanterior\n    hypothalamic nucleus, but the label file names them lateral amygdaloid. The twelve images of\n    the template cannot be checked from the deposits.\n  deviations:\n  - Tested on the segmentation deposited on EBRAINS (data elsewhere), as the claims file says.\n- claim: fig8b-excluded-nuclei\n  outcome: partially_reproduced\n  notebook: reproduce_sicardi_2026.ipynb\n  output: claim:fig8b-excluded-nuclei\n  notes: Under the criterion's rule (nearest-neighbour resampling, voxels nonzero in every run, left\n    and right together), five of the six excluded nuclei have fewer than 6 voxels (AVPV 1, SCN 3,\n    VLPO 4, VMPO 4, PeVN 5) and the ME has 6. Of the 18 nuclei with connectograms, 14 have 6 or more,\n    and the SO (5), PMv (5), PMd (3) and MnPO (4) fall below 6, so the rule would also exclude these\n    four, which the paper keeps. The VMH has 66 voxels and the ARH 18. The counts are the same\n    without the intersection, as every HypoAtlas voxel on the grid is nonzero in every run. With a\n    majority-vote resampling (a variant), all six excluded nuclei fall below 6 (ME 4) and 13 of the\n    18 kept nuclei reach 6 (the VOLT falls to 2). The criterion's partial clause (five of six) is\n    met; the retained half of the criterion is not, under either resampling.\n  deviations:\n  - The paper does not say how the atlas was resampled to the functional grid; the criterion fixes\n    nearest neighbour and the notebook also shows a majority vote. Neither keeps all 18 nuclei the\n    paper keeps.\n  - The RS2-Net brain masks are not deposited; the voxels nonzero in every run are used.\n- claim: fc-no-sex-difference\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_sicardi_2026.ipynb\n  output: claim:fc-no-sex-difference\n  notes: With 5 males and 7 females, no ROI pair differs after Benjamini-Hochberg correction over\n    all 5214 pairs (528 among hypothalamic ROIs, left and right apart, and 4686 of a hypothalamic\n    ROI with a Table 1 region). The smallest corrected p is 0.675 (MPN_L with ARH_L) in the main\n    reading (20 edge volumes, censored), 0.693 to 0.752 in the other readings, and at least 0.333\n    within either network alone. Uncorrected, 280 of 5214 tests (5.4%) are below 0.05. The largest\n    male-female difference of mean z is 0.18 (MnPO with CA1Rad_L) and the median absolute difference\n    0.031. NBS (t threshold 3.0, 5000 permutations, a variant) finds no significant component,\n    M>F 24 edges with p 0.055 to 0.064 over the five seeds and F>M 15 edges with p 0.201 to 0.206.\n  deviations:\n  - 12 mice (5 male, 7 female) where the paper had 13.\n  - The deposited series carry motion correction and normalization only; the confound correction\n    was redone from the Methods and the Reporting Summary (smoothing 0.3 mm FWHM, linear detrending,\n    band-pass 0.01 to 0.1 Hz, six motion parameters and mean CSF regressed, edge volumes removed,\n    runs concatenated), in the order of RABIES 0.5.1 confound correction.\n  - Frames with framewise displacement above 0.05 mm are censored, taken from the Reporting Summary's\n    Volume censoring entry (\"RABIES 0.5.1, 0.05 mm framewise displacement threshold\"). Assumed, the\n    FD is the mean displacement of the brain voxels computed from the deposited rigid parameters, as\n    RABIES's voxelwise FD is not deposited; it censors 2 of 9600 frames, and results without\n    censoring are shown and agree.\n  - Assumed, the CSF regressor is the mean over the DSURQE ventricle labels, standing for RABIES's\n    commonspace CSF mask, which the paper does not name and which is not deposited.\n  - Assumed, the HypoAtlas labels replace the DSURQE labels where both are set; the paper says only\n    that the HypoAtlas was integrated into DSURQE.\n  - The edge cut is 20 volumes (Methods) in the main reading and 13 volumes (20 s, Reporting Summary)\n    as a variant, as the claims file lists them; both give the same outcome.\n  - Three Table 1 regions have no DSURQE label (ventral tegmental area, substantia nigra, olfactory\n    peduncle) and the ventral tenia tecta has no voxel in every run; 142 non-hypothalamic ROIs are\n    used.\n- claim: fig8cd-significant-connections\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_sicardi_2026.ipynb\n  output: claim:fig8cd-significant-connections\n  notes: Sexes pooled, nuclei left and right combined (the 18 kept nuclei), BH over each matrix at\n    p < 0.01. Under reading (b), Mann-Whitney U of the 12 z values against 12 zeros, 59 of 153\n    nucleus pairs (8c, 58 positive) and 120 of 2556 nucleus by region pairs (8d, 119 positive) are\n    significant. Under reading (a), Wilcoxon signed-rank against 0, 39 of 153 pairs in 8c and none of\n    8d; with 12 mice the smallest attainable Wilcoxon p is 0.00049, which BH over 2556 pairs passes\n    at 0.01 only if at least 125 pairs reach it, so reading (a) cannot detect sparse 8d connections.\n    With the nuclei apart, 71 of 528 and 142 of 4686 (b), 55 and 0 (a). The edge-cut and censoring\n    readings change these counts by at most 5. The largest mean z between nuclei is 0.71 (MPOA-MPN).\n    The claim holds under reading (b) and holds for 8c only under reading (a).\n  deviations:\n  - The same pipeline, mice and assumptions as fc-no-sex-difference.\n  - The main analysis uses the 18 nuclei the paper keeps, although four of them (SO, PMv, PMd, MnPO)\n    have fewer than 6 voxels here (fig8b-excluded-nuclei).\n- claim: fc-arh-vmh\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_sicardi_2026.ipynb\n  output: claim:fc-arh-vmh\n  notes: The ARH-VMH mean z is 0.213, significant under reading (a) (BH p 0.0029) and (b) (BH p\n    6e-05). The VMH is the ARH's strongest partner among the kept nuclei (reading a of \"strong\"), and\n    the pair ranks 9th among the 39 (a) or 59 (b) significant pairs, inside the top quarter (reading\n    b). Every edge-cut and censoring reading gives the same.\n  deviations:\n  - The pipeline and assumptions of fc-no-sex-difference.\n- claim: fc-subiculum-mpoa\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_sicardi_2026.ipynb\n  output: claim:fc-subiculum-mpoa\n  notes: The MPOA's mean z is 0.041 with the left subiculum and 0.083 with the right. Neither pair is\n    significant at BH p < 0.01 under any reading; the smallest corrected p is 0.026 (right\n    subiculum, reading b), 0.069 under reading (a). The right-side z is positive in 10 of 12 mice.\n  deviations:\n  - The pipeline and assumptions of fc-no-sex-difference; the subiculum is the DSURQE label of that\n    name on each side.\n- claim: fc-lha-dmh\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_sicardi_2026.ipynb\n  output: claim:fc-lha-dmh\n  notes: The LHA-DMH mean z is 0.027 (per mouse -0.063 to 0.143), uncorrected p 0.27 under reading\n    (a) and 0.48 under (b), BH p 0.40 and 0.55; not significant under any reading.\n  deviations:\n  - The pipeline and assumptions of fc-no-sex-difference.\n- claim: fli-no-lateralization\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_sicardi_2026.ipynb\n  output: claim:fli-no-lateralization\n  notes: For the 15 nuclei, OLS of fLi on mean-centred sex finds no intercept and no sex effect at BH\n    p < 0.05 under either overall mean and every edge-cut and censoring reading. In the main\n    pipeline the smallest corrected p is 0.323 for the intercepts and 0.940 for sex with overall mean\n    (a), and 0.722 and 0.155 with (b). Uncorrected, only the PMv intercept is below 0.05 (p 0.022,\n    reading a). The one-sample Wilcoxon variant finds none (smallest corrected p 0.183). The\n    denominator, a mean z near 0, reaches 0.0001 for one mouse (MPN), where fLi is 198, so the index\n    is unstable for some nuclei.\n  deviations:\n  - The pipeline and assumptions of fc-no-sex-difference. The hemisphere is every ROI with a side\n    label on that side except the ROI itself, as the claims file says.\n- claim: figs3-known-networks\n  outcome: reproduced\n  assumed: true\n  seed_sensitive: true\n  notebook: reproduce_sicardi_2026.ipynb\n  output: claim:figs3-known-networks\n  notes: Under threshold (a), z > 2, the naming rule finds all four networks among the 30 components\n    (default mode, component 25 with 576 of 1076 suprathreshold voxels in the cingulate areas;\n    hippocampus, 2; hypothalamus, 24; lateral cortex, 23); under (b) three (no hypothalamic\n    component). With the seed plus 1000 to 4000 the count under (a) is 4, 3, 4 and 4, so one seed\n    gives the partial outcome. The rule names 21 of 30 components after the lateral cortex, the\n    largest group (5980 voxels); counting the voxels outside the four groups as a fifth group, two\n    networks are found under either threshold.\n  deviations:\n  - FSL Melodic cannot be installed in the entry's pip-locked environment. The group ICA is a\n    Python substitute (temporal concatenation of the variance-normalized cleaned data of the 12\n    mice, PCA to 30 dimensions, spatial FastICA), with maps scaled to z by their spatial standard\n    deviation in place of Melodic's z statistics; this scaling is an assumption that bears on\n    threshold (a).\n  - Threshold (b), Melodic's mixture model at 0.5, is approximated by a three-class Gaussian mixture\n    of each map's values.\n  - The group ICA is computed once for the three ICA claims, with the seed of\n    fig8a-novel-hypothalamic-components.\n  - The pipeline and assumptions of fc-no-sex-difference for the cleaning; voxels are the atlas\n    voxels nonzero in every run, ventricles left out (32091 voxels).\n- claim: fig8a-novel-hypothalamic-components\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_sicardi_2026.ipynb\n  output: claim:fig8a-novel-hypothalamic-components\n  notes: DSURQE has no diagonal band label, so the basal forebrain stands for it, as the criterion\n    says. Under threshold (a), 9 components have suprathreshold voxels in both the LPO and the basal\n    forebrain, and 7 of them (4, 7, 8, 11, 15, 19, 29) are not among the four network components.\n    These hold 1 to 3 LPO voxels each; component 4 holds 165 basal forebrain voxels and is mostly\n    amygdala, piriform cortex and olfactory tubercle. The component with the most LPO and basal\n    forebrain voxels (24, with 42 and 200, and 136 hypothalamic voxels) is the one named the\n    hypothalamic network. Under (b) 20 components meet the rule. Every other seed gives at least 7\n    such components. The criterion's one-voxel rule is met easily, so the result says little about\n    a component involving these regions as Figure 8a shows.\n  deviations:\n  - The ICA substitute of figs3-known-networks.\n- claim: ica-no-sex-difference\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_sicardi_2026.ipynb\n  output: claim:ica-no-sex-difference\n  notes: Dual regression of the 30 group maps, then per component a two-sample t test of male\n    against female stage-2 maps, both directions, with family-wise correction over voxels by all 792\n    relabelings of the 12 mice. Under TFCE (the deciding reading) four component-directions have a\n    voxel at p < 0.05 (component 28 F>M p 0.019, 15 M>F 0.023, 16 F>M 0.030, 14 F>M 0.039); the\n    voxelwise maximum-t variant finds five (smallest p 0.015). With the group ICA redone under the\n    seed plus 1000 to 4000 (TFCE null from 100 relabelings), 3, 1, 1 and 2 component-directions pass,\n    so the outcome is the same under all five seeds. These are 60 tests each corrected only over\n    voxels, as FSL dual_regression reports them, and about three would pass by chance alone; across\n    all 60 the evidence for a sex difference is weak.\n  deviations:\n  - The ICA substitute of figs3-known-networks; dual regression and the permutation test are\n    reimplemented in Python (stage 2 with variance-normalized time courses, pooled-variance t as\n    the randomise GLM).\n  - 792 relabelings, the exhaustive set for 12 mice, in place of the 5000 permutations the claims\n    file names; randomise also runs the exhaustive set when it is smaller.\n  - TFCE with H 2, E 0.5 and 26-connectivity as randomise -T, with 50 height steps per map, a\n    standard choice coarser than FSL's.\n- claim: fig4-7-wdsc\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the group-averaged tractography matrix, which is not in the dataset or any public\n    deposit found; the paper's Data availability says the diffusion data are available from the\n    corresponding authors on request. The functional half of the computation is in the notebook\n    (the combined-nucleus matrices of fig8cd-significant-connections).\n- claim: fig2b-mpn-volume\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The ex vivo T2-weighted volumes are not in the dataset; the paper's Data availability says\n    they are available on request. The authors' EBRAINS deposits for this paper hold the template\n    (EBRAINS:BCZD-T18) and the segmentation (EBRAINS:2SN7-JH7), not the individual brains.\n- claim: fig2b-volumes-male-larger\n  outcome: blocked\n  blocked_by: data_missing\n  notes: As fig2b-mpn-volume; the individual ex vivo volumes are not public.\n- claim: volume-no-other-dimorphism\n  outcome: blocked\n  blocked_by: data_missing\n  notes: As fig2b-mpn-volume; the individual ex vivo volumes are not public.\n- claim: fig2c-so-volume-left\n  outcome: blocked\n  blocked_by: data_missing\n  notes: As fig2b-mpn-volume; the individual ex vivo volumes are not public.\n- claim: fig2d-fa-female-higher\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The ex vivo diffusion data are not in the dataset or any public deposit found (available on\n    request, Data availability).\n- claim: md-rd-no-difference\n  outcome: blocked\n  blocked_by: data_missing\n  notes: As fig2d-fa-female-higher; the diffusion data are not public.\n- claim: ndi-range\n  outcome: blocked\n  blocked_by: data_missing\n  notes: As fig2d-fa-female-higher; the diffusion data are not public.\n- claim: fig2e-lpo-fa-right\n  outcome: blocked\n  blocked_by: data_missing\n  notes: As fig2d-fa-female-higher; the diffusion data are not public.\n- claim: fig2e-pmv-fa-female\n  outcome: blocked\n  blocked_by: data_missing\n  notes: As fig2d-fa-female-higher; the diffusion data are not public.\n- claim: fig2e-mpn-mpoa-fa-male\n  outcome: blocked\n  blocked_by: data_missing\n  notes: As fig2d-fa-female-higher; the diffusion data are not public.\n- claim: fig2f-lpo-odi-male\n  outcome: blocked\n  blocked_by: data_missing\n  notes: As fig2d-fa-female-higher; the diffusion data are not public.\n- claim: noddi-no-sex-difference\n  outcome: blocked\n  blocked_by: data_missing\n  notes: As fig2d-fa-female-higher; the diffusion data are not public.\n- claim: sc-no-sex-difference\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The tractography and the diffusion data it comes from are not public.\n- claim: fig3bc-sli-right\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The tractography and the diffusion data it comes from are not public.\n- claim: fig3de-lha-connections\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The tractography and the diffusion data it comes from are not public.\n- claim: arh-vmh-me-structural\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The tractography and the diffusion data it comes from are not public.\n- claim: fig9c-gaba-male\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The 1H-MRS spectra and LCModel outputs are not in the dataset or any public deposit found\n    (available on request, Data availability).\n- claim: fig9c-naa-male\n  outcome: blocked\n  blocked_by: data_missing\n  notes: As fig9c-gaba-male; the MRS data are not public.\n- claim: fig9c-ins-gly-male\n  outcome: blocked\n  blocked_by: data_missing\n  notes: As fig9c-gaba-male; the MRS data are not public.\n- claim: mrs-no-other-differences\n  outcome: blocked\n  blocked_by: data_missing\n  notes: As fig9c-gaba-male; the MRS data are not public.\n- claim: mrs-serine-detected\n  outcome: blocked\n  blocked_by: data_missing\n  notes: As fig9c-gaba-male; the MRS data are not public.\nfindings:\n- kind: data_missing\n  about: data\n  severity: major\n  notebook: reproduce_sicardi_2026.ipynb\n  output: finding-subject-count\n  statement: The dataset holds 12 mice (24 runs), 7 named female and 5 male, where its description\n    and data descriptor say 13 mice, 6 male and 7 female, and the paper's Table S5 lists 12 fMRI\n    mice, 6 female and 6 male. One male is missing against the description, and the sex split\n    matches neither source, so the paper's sex comparisons cannot be repeated on the same mice.\n- kind: metadata_insufficient\n  about: data\n  severity: minor\n  notebook: reproduce_sicardi_2026.ipynb\n  output: sanity\n  statement: The motion tables have 24 columns (mov1 to mov3, rot1 to rot3, their derivatives and\n    squares) with no units, axes or rotation centre stated; the data descriptor says only that they\n    come from antsMotionCorr through RABIES. The values are consistent with mm and radians.\n- kind: metadata_insufficient\n  about: data\n  severity: minor\n  statement: The deposited series are RABIES outputs after motion correction and normalization only,\n    without the confound correction the paper applied, and the masks the paper used (the RS2-Net\n    brain masks, the CSF mask of the confound regression, the framewise displacement) are not\n    deposited, so the paper's ROI time series cannot be rebuilt exactly.\n- kind: metadata_error\n  about: data\n  severity: minor\n  statement: The data descriptor gives the strain as C57BL/6N; the paper gives C57BL/6J for all its\n    mice.\n- kind: other\n  about: paper\n  statement: The segmentation the authors deposited with the paper (EBRAINS:2SN7-JH7 v1) holds a\n    25th structure, the zona incerta, which Table 1 does not list, and names the labels that stand\n    for Table 1's LA (lateroanterior hypothalamic nucleus) \"lateral_amygdlaloid\". Table 1 lists the\n    ventral tegmental area, substantia nigra and olfactory peduncle among the regions of the merged\n    atlas, but the DSURQE atlas it names has no label for them.\n- kind: methods_unavailable\n  statement: Questions for the paper's authors, each a choice this attempt had to make. (1) How was\n    the HypoAtlas resampled to the fMRI grid? Nearest neighbour, which the claims file fixes, leaves\n    the SO, PMv, PMd and MnPO with fewer than 6 voxels, so the stated rule would exclude them, and\n    keeps the ME at 6. (2) How were the HypoAtlas and DSURQE labels merged where both are set? The\n    HypoAtlas was taken to replace DSURQE. (3) Which CSF mask gave the CSF regressor, and how was\n    framewise displacement computed for the 0.05 mm censoring? The DSURQE ventricles and a voxelwise\n    displacement from the rigid parameters were used. (4) What were the z values compared with in the\n    one-group tests of Figure 8c and 8d, named as Mann-Whitney U? A Wilcoxon signed-rank test\n    against 0 gives no significant connection with the rest of the brain, a Mann-Whitney test\n    against zeros gives 120. (5) Were the dual-regression results corrected across the 30\n    components? Corrected only within components, 4 of 60 component-directions pass here.\n"
}
```

```
File created successfully at: attempts/sicardi-2026-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  sed -i 's/The rule names 21 of 30 components after the lateral cortex/The rule names 22 of 30 components after the lateral cortex/' attempts/sicardi-2026-01.yaml; python -c "import yaml;d=yaml.safe_load(open('attempts/sicardi-2026-01.yaml'));print(len(d['outcomes']))"; grep -c "^- id:" claims/sicardi-2026.yaml; python tools/entry.py check entries/sicardi-2026 2>&1 | tail -15; date -u
```

```
34
34
0 error(s)
Mon Dec 21 20:29:39 UTC 2026
```

**Agent calls Bash**

```bash
cd  grep -n "—\|rather\|\*\*" attempts/sicardi-2026-01.yaml entries/sicardi-2026/README.md entries/sicardi-2026/hypo.py $TMPDIR/build/cells_*.py | grep -v "\*\*Result\|\*\* 0.5\|\*\* 2\|\*\* 2)\|ts\"\]\|\*\*Paper\|\*\*Dataset\|\*\*Other\|\*\*Claims\|\*\*How\|\*\*What"
```

```
entries/sicardi-2026/hypo.py:113:    return fsspec.open(url, "rb", block_size=2**22).open()
/tmp/claude-1001/build/cells_c.py:60:                     voxels=int((hyp40 == v).sum()), volume_mm3=round(float((hyp40 == v).sum()) * 0.04**3, 3)))
/tmp/claude-1001/build/cells_f.py:49:print(f"group ICA in {time.time() - t1:.0f} s; variance explained by the 30 PCs: {(Sv**2).sum() / (Xcat.astype(np.float64)**2).sum():.3f}")
/tmp/claude-1001/build/cells_f.py:84:        rows.append(dict(component=c, n_sup=int(sup[:, c].sum()), **n, other=n_other, name=best,
```

**Agent calls Bash**

```bash
cd $TMPDIR/build; sed -i 's/\*\*Paper\.\*\*/Paper./; s/\*\*Dataset\.\*\*/Dataset./; s/\*\*Other inputs\.\*\*/Other inputs./; s/\*\*Claims\.\*\*/Claims./' cells_a.py; sed -i 's/\*\*How the analysis differs from the paper.s\.\*\*/How the analysis differs from the paper'"'"'s./; s/\*\*What was found about the dataset\.\*\*/What was found about the dataset./' cells_j.py; grep -n '\*\*' cells_a.py cells_j.py; . ../env/bin/activate; python build.py; cd  date -u; python tools/entry.py all entries/sicardi-2026 2>&1 | tail -5; date -u
```

```
entries/sicardi-2026/reproduce_sicardi_2026.ipynb 58
Mon Dec 21 20:29:48 UTC 2026
Installed kernelspec registry-sicardi-2026 in executed/sicardi-2026/.venv/share/jupyter/kernels/registry-sicardi-2026
0 error(s)
pass  reproduce_sicardi_2026.ipynb  (2244 s)
Mon Dec 21 21:07:20 UTC 2026
```

**Agent calls Bash**

```bash
cd  . $TMPDIR/env/bin/activate; python $TMPDIR/show.py executed/sicardi-2026/reproduce_sicardi_2026.ipynb 0 | cut -c1-260 > $TMPDIR/ex2.txt; diff <(grep -v "in [0-9]* s\|run time\|peak memory" $TMPDIR/ex.txt | sed 's/=== cell [0-9]*//') <(grep -v "in [0-9]* s\|run time\|peak memory" $TMPDIR/ex2.txt | sed 's/=== cell [0-9]*//'); grep "run time" $TMPDIR/ex2.txt; grep -c '"output_type": "error"' executed/sicardi-2026/reproduce_sicardi_2026.ipynb; python tools/entry.py handover entries/sicardi-2026 2>&1 | tail -5; ls executed/sicardi-2026/handover; git status --short | head
```

```
363a364
> 
367d367
< 
notebook run time 37.3 min; peak memory 7.2 GB
0
wrote executed/sicardi-2026/handover
hypo.py
reproduce_sicardi_2026.ipynb
sicardi-2026.yaml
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
```

**Agent calls Bash**

```bash
cd  git status --short | tail -15; ls -la .bashrc .profile .idea .mcp.json 2>&1 | head; date -u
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
?? attempts/sicardi-2026-01.yaml
?? entries/sicardi-2026/
?? scripts
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 21 18:45 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 21 18:45 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 21 18:45 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 21 18:45 .profile
Mon Dec 21 21:07:50 UTC 2026
```

**Agent calls Bash**

```bash
cd  rm -rf entries/sicardi-2026/__pycache__; ls entries/sicardi-2026; git diff --stat
```

```
README.md
entry.yaml
hypo.py
reproduce_sicardi_2026.ipynb
requirements.in
requirements.lock.txt
```

**Agent**

I've done steps 1 to 5 of the Author section, locked, checked and run the entry, and built the verifier's handover (step 6). The `all` run passed with 0 check errors and no errors in the notebook, which took 37.3 minutes. The conclusions match the executed copy. Nothing is committed.

## 1. Outcomes

| claim | outcome |
|---|---|
| fmri-dataset-link | partially reproduced: 12 mice, not 13; runs, frames, TR and atlas alignment all hold |
| atlas-24-nuclei | partially reproduced: all 24 Table 1 nuclei are there, plus the zona incerta (25 structures); the ME, MnPO, SuM and VOLT have one midline label each |
| fig8b-excluded-nuclei | partially reproduced: 5 of the 6 excluded nuclei have fewer than 6 voxels (the ME has 6), but the SO, PMv, PMd and MnPO, which the paper keeps, are also below 6 |
| fc-no-sex-difference | reproduced: smallest corrected p 0.675 |
| fig8cd-significant-connections | reproduced under reading (b); under reading (a) Figure 8d has no significant pair, because the smallest p possible with 12 mice is too large |
| fc-arh-vmh | reproduced |
| fc-subiculum-mpoa | not reproduced: smallest corrected p 0.026, against the 0.01 threshold |
| fc-lha-dmh | not reproduced: mean z 0.027 |
| fli-no-lateralization | reproduced |
| figs3-known-networks | reproduced; seed sensitive (one seed finds 3 networks, not 4) |
| fig8a-novel-hypothalamic-components | reproduced, but the matching components hold only 1 to 3 LPO voxels |
| ica-no-sex-difference | not reproduced: 4 of 60 component-directions pass (TFCE, corrected within each component); the same outcome under all five seeds |
| fig4-7-wdsc and 21 volume, diffusion, tractography and MRS claims | blocked, `data_missing` (the paper says these data are available on request) |

All the fMRI outcomes are marked `assumed: true`. The ICA claims use a Python stand-in for FSL Melodic and dual regression, because FSL can't be installed in the pip-locked environment.

## 2. Dataset, assumptions and questions

**Dataset findings:**
- **Mouse count (major):** the files hold 12 mice, 7 named female and 5 male. The archive says 13 (6 male, 7 female) and Table S5 says 12 (6 and 6).
- **Motion tables (minor):** their 24 columns have no stated units or definitions.
- **Missing preprocessing (minor):** the series are RABIES outputs before confound correction. The masks and framewise displacement the paper used are not deposited, so I redid the cleaning.
- **Strain (minor):** the data descriptor says C57BL/6N; the paper says C57BL/6J.

**Checks that passed:** no recording is deposited twice; the motion tables share the clock of the series (motion and signal change peak together at lag 0 in all 24 runs); the atlas aligns within one functional voxel.

**Finding about the paper:** the deposited segmentation (EBRAINS:2SN7-JH7) adds the zona incerta and names the LA labels "lateral_amygdlaloid". The DSURQE atlas lacks the VTA, substantia nigra and olfactory peduncle that Table 1 lists.

**The paper should be listed on EBRAINS:2SN7-JH7 and EBRAINS:BCZD-T18.** Both were deposited by its authors for this paper. I used 2SN7-JH7 and listed it under `inputs`.

**Assumptions:**
- HypoAtlas labels replace DSURQE labels where they overlap.
- The CSF regressor is the mean over the DSURQE ventricles.
- Framewise displacement is computed from the rigid motion parameters. Censoring at 0.05 mm, taken from the Reporting Summary's "Volume censoring" entry, removed 2 frames.
- In the ICA stand-in, maps are scaled to z by their spatial spread, and a Gaussian mixture stands in for Melodic's mixture model.

**Questions for the paper's authors** (one `methods_unavailable` finding):
1. How was the atlas resampled to the fMRI grid?
2. How were the HypoAtlas and DSURQE labels merged?
3. Which CSF mask and which framewise displacement were used?
4. What were the z values compared with in the one-group tests of Figure 8c and 8d?
5. Was dual regression corrected across the 30 components?

I asked a reader nothing.

## 3. Where the protocol was unclear or didn't fit
1. **Outside data without a DOI:** step 1.4 asks for a DOI or a repository at a commit. DSURQE has neither, so I pinned its two files by SHA-256 and the helper refuses any other content.
2. **The authors' atlas deposits:** they are the paper's own datasets but the claims file treats them as outside inputs, and the protocol doesn't say whether they go under `datasets` or `inputs`. I put them under `inputs` and named them in this report.
3. **Seeds for a shared computation:** the protocol gives each claim its own seed, but one group ICA serves three claims. I used the seed of fig8a-novel-hypothalamic-components and recorded it as a deviation.
4. **Required software that can't be installed:** for FSL, `not_runnable` would apply to the exact method, but a substitute was feasible. I tested with the substitute and recorded it as a deviation.
5. **Clock check for resting-state data:** the protocol's examples need a task. I used framewise displacement against DVARS at shifted lags.
6. **Runtime:** "aim for under ten minutes" can't be met. Streaming the 3.3 GB takes about 7 minutes and the exhaustive permutation tests most of the rest, giving 37 minutes, within the 60-minute limit.
7. **Partial clause:** fig8b's partial clause covers only the excluded half. I applied it as written and said in the notes that the retained half fails.

## 4. Runtime and failures
The run took about 2 h 20 min (18:48 to 21:08 UTC). Each full notebook run took 37 minutes, with peak memory 7.2 GB. Nothing failed. The only fetch that failed was an early attempt at DSURQE paths that turned out to be wrong; I found the correct ones and used those.

## End of run

73 turns, 125 minutes, $6.44 at API prices, result: success.
