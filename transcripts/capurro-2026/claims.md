# capurro-2026 · claims · run 52145412727

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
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
[... 800 more lines not kept]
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
ls -la paper claims tools; wc paper/*; head -c 3000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper tools | grep -v '^total'; wc paper/*; head -c 2500 paper/*.txt; cat papers/datasets/capurro-2026.yaml; ls claims | grep capurro; grep -ln 'sleep-edfx' claims/* papers/datasets/* | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-pnasnexus-pgag108.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftotext pdftoppm; pdftotext -layout paper/*supp*.pdf $TMPDIR/supp.txt && cat $TMPDIR/supp.txt; cat tools/claims_check.py; ls docs schemas 2>/dev/null | head -60; grep -n -i 'inferred' -r --include=*.json . | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "schemas/claims.schema.json"
}
```

```
1	{
2	  "$schema": "https://json-schema.org/draft/2020-12/schema",
3	  "title": "Claims proposed for one target (a dataset and one of its papers)",
4	  "description": "Draft. To be revised after the pilot.",
5	  "type": "object",
6	  "additionalProperties": false,
7	  "required": [
8	    "schema_version",
9	    "paper",
10	    "claims"
11	  ],
12	  "properties": {
13	    "schema_version": {
14	      "const": 2
15	    },
16	    "dataset": {
17	      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
18	      "type": "object",
19	      "additionalProperties": false,
20	      "required": [
[... 334 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "import pypdf" ; python -c "import fitz"; python -m pip install --target $TMPDIR/pk pymupdf 2>&1 | tail -2; which pdftoppm mutool uv; ls docs/agents; cat tools/get_papers.sh | head -60
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'

Successfully installed flatbuffers-26.12.11 networkx-3.7 numpy-2.5.5 onnxruntime-1.32.0 packaging-26.4 protobuf-7.37.1 psutil-7.2.2 pymupdf-2.3 pymupdf-layout-2.3 pymupdf4llm-2.3 pyyaml-6.0.5 tabulate-0.10.0
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
answer.md
author-again.md
author-answers.md
author-revise-3.md
author-revise.md
author.md
claims-check.md
claims.md
paper-match.md
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/s; cat > $TMPDIR/s/x.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import fitz
d=fitz.open(sys.argv[2])
o=open(sys.argv[3],'w')
for i,p in enumerate(d):
    o.write(f"\n=== PAGE {i+1}\n"+p.get_text(sort=True))
    p.get_pixmap(dpi=110).save(f"{sys.argv[4]}/p{i+1}.png")
print(len(d))
E
python -I $TMPDIR/s/x.py $TMPDIR/pk paper/*.pdf $TMPDIR/supp.txt $TMPDIR/s; wc $TMPDIR/supp.txt; echo $TMPDIR; cat docs/agents/claims.md docs/agents/claims-check.md; ls -d claims/* | grep -v 'yaml$' | head -3
```

**Agent calls Bash**

```bash
head -c 45000 $TMPDIR/supp.txt | sed 's/  */ /g' | head -c 29000
```

Result: not kept, because it reads the paper's text.

```
=== PAGE 1






Supplementary Information for

Aging disrupts the temporal organization of slow oscillations beyond
density reduction

Lucila Capurro1, Michael Radloff2, María C. González1, María L. Gorosito1, Luis I. Brusco3,4, Rodrigo
Ramele5, Cecilia Forcato1*
1 Laboratorio de Sueño y Memoria, Departamento de Ciencias de la Vida, Instituto Tecnológico de
Buenos Aires (ITBA), C1437 Ciudad Autónoma de Buenos Aires, Argentina.
2 Department of Health Psychology, Institute for Psychology, University of Klagenfurt, 9020 Klagenfurt,
Austria.
3 Centro de Neuropsiquiatría y Neurología de la Conducta-CENECON, Facultad de Ciencias Médicas,
Universidad de Buenos Aires (UBA), C1121A6B Ciudad Autónoma de Buenos Aires, Argentina.
[... 683 more lines not kept]
```

**Agent**

The supplement is complete: 26 pages, with Tables S1 to S15 readable. I still need its last pages (including the subject list) and the dataset 3 figures.

**Agent calls Bash**

```bash
sed -n '/=== PAGE 24/,$p' $TMPDIR/supp.txt | sed 's/  */ /g'; grep -n 'b6afs\|github' -r paper/*.txt; for u in https://api.osf.io/v2/nodes/b6afs/ https://api.osf.io/v2/nodes/b6afs/files/osfstorage/ https://api.osf.io/v2/nodes/b6afs/children/; do curl -sS -m 40 $u | head -c 3500; echo; done
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/p6.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sS -m 60 https://api.github.com/repos/raphaelvallat/yasa/tags | grep '"name"' | head -20; curl -sS -m 60 https://raw.githubusercontent.com/raphaelvallat/yasa/v0.6.5/src/yasa/detection.py -o yd.py; [ $(wc -l <yd.py) -gt 100 ] || curl -sS -m 60 https://raw.githubusercontent.com/raphaelvallat/yasa/v0.6.5/yasa/detection.py -o yd.py; wc yd.py; n=$(grep -n '^def sw_detect(' yd.py | cut -d: -f1); sed -n "$n,$((n+20))p" yd.py; awk -v n=$n 'NR>n+190 && NR<n+470' yd.py
curl -sS -m 60 https://physionet.org/content/sleep-edfx/1.0.0/ -o pn.html; python -I - <<'E'
import re,html,os
t=open(os.environ.get('TMPDIR','.')+'/pn.html').read()
t=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>','',t,flags=re.S)))
t=re.sub(r'\s+',' ',t)
i=t.find('Database Description'); i=i if i>0 else t.find('Sleep Cassette')
print(t[max(0,i-200):i+5000])
E
```

**Agent calls Bash**

```bash
cd  grep -l 'data: with_inputs' claims/*.yaml | wc -l; grep -n -i 'SEM' claims/*.yaml | grep -i 'toler' | head -25; grep -n -i 'pooled.*dataset\|datasets pooled' claims/*.yaml | head -15; grep -n -A12 'with_inputs' tools/entry.py | head -60
```

Result: the fetched text is not kept.

```
151
claims/agarwal-2018.yaml:109:# Tolerances. The SEM the paper prints with each mean, or 10% where it prints none (Epac2 in FRAP).
claims/aimon-2019.yaml:405:  criterion: Tolerance is the paper's SEM. For each pair (a V-shaped and a claw-like component of
claims/allen-2026.yaml:367:  criterion: Tolerances are the SEMs of Supplementary Table 5, the uncertainty of each weekly mean.
claims/armstrong-2026.yaml:228:    shown. The SEM is the regression's standard error. The tolerance is the paper's SEM. The
claims/armstrong-2026.yaml:257:    the tolerance is the paper's SEM. The ratio uses the first-ramp slope under the same reading.
claims/atanas-2023.yaml:144:    The tolerance is the paper's stated spread, which the text does not name (SD or SEM). The mean
claims/azimi-2020.yaml:66:# Tolerances are the paper's SEM where it prints one, otherwise 10%. Other tolerances are explained in
claims/azimi-2020.yaml:235:    tolerance. How the coefficients' SEM was obtained is not stated; the regression's standard errors
claims/azimi-2020.yaml:709:    12.5 and 6.25% contrast. The tolerance at 6% is the rounding of the printed value, as the printed SEM
claims/azimi-2020.yaml:913:    one-sample t tests. The awake SEM is printed as 0.3; the tolerance is 0.03, which the error bar in Figure
claims/barzo-2025.yaml:91:# the spread of cells, not an uncertainty of the means, and no SEM is given. Other tolerances carry
claims/bayles-2018.yaml:74:# Tolerances. The stated SD (Tables 1 and 2) or SEM (body weight); otherwise 10%.
claims/bayles-2018.yaml:90:  criterion: Reproduced when both means are within tolerance (the paper's SEM) and males are heavier
claims/bayles-2019.yaml:80:# Tolerances. The stated SEM where there is one; otherwise 10%. Partial outcomes are grading rules of
claims/bayles-2019.yaml:95:  criterion: Reproduced when both means are within tolerance (the paper's SEM) and males are heavier at p <
claims/bayles-2019.yaml:207:    the four means are within tolerance (the SEM of 
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat yd.py | head -5; for v in v0.6.5 v0.6.3; do for p in src/yasa/detection.py yasa/detection.py; do curl -sSL -m 60 https://raw.githubusercontent.com/raphaelvallat/yasa/$v/$p -o yd_$v.$(echo $p|cut -c1-3).py; done; done; wc -l yd_*; f=$(wc -l yd_* | grep -v total | sort -n | tail -1 | awk '{print $2}'); echo $f; n=$(grep -n '^def sw_detect(' $f | cut -d: -f1); sed -n "${n},$((n+22))p;$((n+185)),$((n+455))p" $f; grep -n 'hypno is not None' -A12 $f | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 1,75p claims/huang-2025.yaml; grep -l 'physionet\|openneuro' papers/datasets/*.yaml | head -400 | xargs -n1 basename | sed 's/.yaml//' | while read k; do [ -f claims/$k.yaml ] && grep -l 'with_inputs' claims/$k.yaml; done | head; ls papers/datasets | wc -l
```

```
# Claims for Huang, Hess, Bajpai, Li, Hobson, Xu, Barton & Lu (2025), iScience 28, 112104, on
# DANDI:001349.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-10,
# protocol pilot-14 as stated in docs/protocol.md.
#
# Text read. The version of record as served by Europe PMC (PMC11930745), full text with Results,
# Discussion, figure legends and STAR Methods, and the supplement (Document S1, Figures S1 to S9,
# text of the PDF appended to the same file). There is no PDF of the main article, so no main
# figure image was read; Videos S1 to S3 were not read. The dataset's archive title is the paper's
# title; its description says it holds two-photon awake imaging of the somatosensory cortex of
# developing mice from P11 to P21 with synchronized behavioral video.
#
# Code read. github.com/EdnaHuang/SubnetworkAssembley2024, commit 28e1b6d79c830b77831ceb97738ab423f9fc333f
# (the repository the paper links for code, statistics and post-analyzed files). It holds the MATLAB
# preprocessing (Calcium_Image_PreProcess_EventActivity, Steps 0 to 8, and calculate_mi_matrix_trace.m),
# the k-means clustering adapted from Modol et al. 2020 (Clustering_Analysis_Kmean/Modol_script.m and
# Cossart_Lab helpers), the Louvain and DBSCAN variants, the tetrachoric correlation and distance
# code (Post_Clustering_Analysis), the R statistics (Statistical_Script_Data) with knitted HTML
# outputs for Figures 1, 2, 3, 5, S2, S3, S6, S7, S8 and S9 (none for Figure 4 or S4; those panels
# use the same fitted models as Figures 1 to 3), and per-dataset summary tables (xlsx) with one row
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p w; python -m pip download --no-deps yasa==0.6.5 -d w 2>&1 | tail -2; ls w; cd w && python -c "
import zipfile,glob,tarfile
for f in glob.glob('*.whl'): zipfile.ZipFile(f).extractall('u')
for f in glob.glob('*.tar.gz'): tarfile.open(f).extractall('u')
"; f=$(find u -name detection.py); n=$(grep -n '^def sw_detect(' $f | cut -d: -f1); a=$((n+22)); b=$((n+185)); c=$((n+455)); sed -n "${n},${a}p" $f; sed -n "${b},${c}p" $f; grep -n 'hypno is not None' -A12 $f | head -40; python -m pip index versions yasa 2>/dev/null | head -2
cd  sed -n '/with_inputs/,+3p' claims/richardson-2018.yaml claims/rose-2025.yaml | head -30
```

```
Saved ./w/yasa-0.6.5-py2.py3-none-any.whl
Successfully downloaded yasa
yasa-0.6.5-py2.py3-none-any.whl
def sw_detect(
    data,
    sf=None,
    ch_names=None,
    hypno=None,
    include=(2, 3),
    freq_sw=(0.3, 1.5),
    dur_neg=(0.3, 1.5),
    dur_pos=(0.1, 1),
    amp_neg=(40, 200),
    amp_pos=(10, 150),
    amp_ptp=(75, 350),
    coupling=False,
    coupling_params={"freq_sp": (12, 16), "time": 1, "p": 0.05},
    remove_outliers=False,
    verbose=False,
):
[... 349 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sSL -m 90 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13091574/fullTextXML -o pmc.xml; wc -c pmc.xml; python -I - <<'E'
import re,html,os
t=open(os.environ.get('TMPDIR','.')+'/pmc.xml',errors='replace').read()
for m in re.finditer(r'<ref id=.*?</ref>',t,flags=re.S):
    s=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',m.group())))
    n=re.match(r'\s*(\d+)',s)
    if n and int(n.group(1)) in (34,46,47,48,49,50,56,60,61,62): print(s[:420])
E
cd  grep -rln 'ds005555' papers targets claims 2>/dev/null | head; head -c 1500 papers/datasets/$(ls papers/datasets | sed -n 5p)
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > claims/capurro-2026.yaml <<'E'
# Claims for Capurro, Radloff, Gonzalez, Gorosito, Brusco, Ramele & Forcato (2026), PNAS Nexus,
# doi:10.1093/pnasnexus/pgag108, on PHYSIONET:sleep-edfx.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record as served by PubMed Central (PMC13091574, JATS), full text with
# Results, legends and Methods, and the supplement (PDF, 26 pages, Supplementary Results, Figures S1 to
# S4, Tables S1 to S15). There is no PDF of the main article, so no main figure image was read (Figures
# 2 to 4 from their legends and the Results); Figure S2 was read as an image. The stored text has an
# empty reference list; references 46 to 48, 61 and 62 were read from the same article's XML at Europe PMC.
# Quotes whose source is the Supplementary Results come from the supplement PDF, which has no .txt under
# paper/. To check them, extract the PDF's text (PyMuPDF, get_text(sort=True)) and give it to
# tools/claims_check.py with the main text.
#
# Code. The paper links no analysis code. Its OSF project (osf.io/b6afs) has two folders, "data" and
# "metadata", which were not opened. The Methods name YASA's slow-wave detection function; its source
# was read (yasa 0.6.5, detection.py, sw_detect). The paper does not give the YASA version.
#
# Data the paper used. 57 young (20 to 35 y) and 51 elderly (60 to 85 y) adults from three datasets.
# - Dataset 3 is PHYSIONET:sleep-edfx, cited as "Sleep-EDF Database Expanded v1.0.0" (reference 48,
#   10.13026/C2X676). Sleep Cassette recordings only, 19 young (25 to 35 y, 10 women) and 21 elderly (65 to
#   85 y, 10 women), one night each. Table S15 gives the subjects by file-name stem (SC4 and two digits)
#   young SC400 to SC412 and SC414 to SC419; elderly SC440 to SC459 and SC477. Fpz-Cz at 100 Hz; R&K
#   scoring in 30-s epochs, S3 and S4 merged as SWS.
# - Dataset 1, 15 young (Forcato et al. 2020, reference 46, Commun Biol 3:733; this paper gives no
#   repository identifier for them) and 14 elderly (OSF osf.io/b6afs, reference 62). C3 or C4.
# - Dataset 2, 23 young and 16 elderly from the Bitbrain Open Access Sleep Dataset (OpenNeuro ds005555
#   v1.1.0, reference 47; subject codes in Table S15). C3 or C4.
# The dataset 3 results (Fig. 4C, F, I, L, O; Table S8) rest on sleep-edfx alone. The pooled results
# (Figs. 2, 3, S2, S3, S4; Tables S1 to S5, S9 to S14) need all three datasets and are data: with_inputs;
# a run on dataset 3 alone may be shown as a variant and does not decide them. The results of datasets 1
# and 2 alone are data: elsewhere.
#
# Pipeline, cited in the criteria.
# P1 Signal. One central derivation per subject, Fpz-Cz in dataset 3, C3 or C4 (best by visual
#    inspection) in datasets 1 and 2; band-pass 0.3 to 35 Hz, zero-phase FIR, in MNE 1.7.1. In dataset 3
#    from the "lights off" mark to the end of the night (Methods, Dataset 3; Preprocessing).
# P2 Stages. Stage 1 is S1 or N1, stage 2 is S2 or N2, SWS is S3 + S4 or N3, NREM is stage 2 + SWS; only
#    artifact-free NREM epochs (Methods, Preprocessing; SO detection).
# P3 Detection. yasa.sw_detect with freq_sw 0.3 to 1.5 Hz, dur_neg 0.3 to 1.5 s, dur_pos 0.1 to 1 s,
#    negative peak below -40 uV with no upper limit, positive peak amplitude unspecified, peak-to-peak
#    minimum 75 uV in young and 60 uV in elderly with no upper limit (Methods, SO detection). Other
#    arguments at YASA's defaults (none is mentioned), so remove_outliers is False.
# P4 Classification. ISOI is the time between successive negative peaks. With delta = 2 s, an SO is
#    isolated when it is more than delta from both neighbours, and consecutive otherwise. A train is a run
#    of consecutive SOs and its length their number (at least 2). Proportions are per subject, relative to
#    all the subject's SOs (Methods, SO classification).
# P5 Train lengths. Per subject, the proportion of trains of each length, then the group mean (Methods, SO
#    classification). The means in Tables S1 and S8 add up to 1 in each group, so subjects without a
#    train are left out and not averaged as zeros.
# P6 SO density. SOs per minute of NREM (or of the stage) per subject (Fig. 2 and Fig. S2 legends).
# P7 Randomization. SO markers placed at random within each stage's epochs, keeping each subject's count
#    per stage, with ISOIs of at least 0.5 s; P4 and P5 recomputed; 10 repeats, averaged (Methods, SO
#    density control analysis).
# P8 Epoch analysis. For each 30-s NREM epoch, the proportion of each SO type, averaged over epochs with
#    the same number of SOs (Methods, SO density control analysis; Fig. 3 legend).
#
# Tests, cited in the criteria. Alpha 0.05, elderly the reference group (Methods, Statistics). The paper
# mentions no correction for multiple comparisons.
# T1 Beta regression with random intercepts (glmmTMB 1.1.10) for two-part proportions.
# T2 Dirichlet regression (DirichletReg 0.7.1) for train lengths. The tables give one coefficient for each
#    length, length 2 included, which is the package's "common" parameterization. Its coefficients are on
#    the log of each alpha and need not have the sign of the difference in mean proportion (Table S1, length
#    2, is 1.069 with the young mean lower), so direction is judged on the means and significance on T2.
# T3 Ordinary linear regression of the consecutive proportion on mean-centred SO density, group (young
#    against elderly) and their product, one row per subject. The centre is the mean over all subjects
#    in the test (the paper's 2.51 is the pooled mean of Table S11's 3.3 and 1.6).
# T4 Wilcoxon rank-sum test (SciPy) between groups. The printed "W" are signed and small, as the z value of
#    scipy.stats.ranksums is.
#
# Open details. Neither the paper nor YASA fixes these; the readings are run as docs/protocol.md says.
# O1 Night, dataset 3. "Only the experimental night was analyzed", but the Sleep Cassette study has two
#    nights per subject and no such label, and Table S15 leaves out the night digit. Readings (a) the second
#    night, (b) the first. (a) is best supported. Dataset 1 calls the first night adaptation, and the
#    archive's description says the first night of subject 52 (used) and the second of subject 13 (the only
#    one of 00 to 19 not used) were lost. Under (b), SC452 has only its second night.
# O2 End of the night, dataset 3. Not defined. Readings (a) the last sleep epoch of the main sleep period
#    after lights off, later naps left out, (b) the end of the recording's scoring. The Methods' reason (to
#    exclude naps) supports (a).
# O3 Artifacts. "Additional unmarked artifacts were visually identified and excluded", with no list and no
#    rule. The visual choice cannot be repeated. The reading is to exclude only what the scoring itself does
#    not mark as stage 2 or SWS; an automatic rejection is not in the paper and is a variant only.
# O4 T1's model. Readings (a) one row per subject, consecutive proportion on group, intercept per subject
#    (the positive coefficients with elderly as reference fit the consecutive proportion as response), (b)
#    two rows per subject (isolated, consecutive), with group, type and their product, intercept per subject,
#    the group term taken at the consecutive type, and, for pooled data, (c) as (a) with an intercept
#    per dataset. Proportions of exactly 0 or 1 occur (Fig. S2C, D) and cannot enter a beta regression;
#    how they were treated is not said. The standard choice is (y(n - 1) + 0.5)/n, from the beta
#    regression paper the Methods cite (reference 61). The coefficient is reported under each reading.
# O5 Longest train in T2. Tables S1 and S8 stop at 11, S3 at 10, S4 at 7. Readings (a) up to the longest
#    length present in the data of the test, (b) up to the table's last length, longer trains left out
#    and the proportions renormalized. Zeros are handled by DirichletReg's own default transformation.
# O6 ISOIs across breaks. Not said whether intervals that span wake, REM, another stage or an excluded
#    epoch count. Readings (a) all successive detections, clock time, (b) only those within one unbroken run
#    of the analysed stages.
# O7 ISOI samples. The KS test and log-normal fit are read as run on all ISOIs of a group pooled over
#    subjects (D = 0.051 at P < 0.001 in Table-free stage 2 results needs thousands of values). Histogram
#    bins are 0.5 s wide (bin "1 to 1.5 s"), with 30 s and longer gathered in the last bin (Fig. S2A, B
#    axis). Peak densities, readings (a) mean of the subjects' histograms (Methods, SO classification), (b)
#    pooled. Log-normal fit, readings (a) location fixed at 0, (b) location free. The interval of the
#    difference in sigma has no stated method; the reading is a percentile bootstrap over ISOIs.
# O8 Epoch analysis. Readings (a) SOs keep the type P4 gives them in the whole night, (b) they are
#    classified from the SOs of the same epoch alone ("analyzed 30-s NREM epochs independently"). The
#    average is over all epochs of a group (Fig. 3 legend, "averaged across epochs"); per-subject means
#    first is a second reading.
# O9 Total sleep time. Not defined. Readings (a) time in all sleep stages, (b) sleep onset to final
#    awakening. In Table S9 the stage 1, 2, SWS, REM and WASO means add up to about the TST (433 of 442 min
#    young, 410 of 412 min elderly), which supports (b). SFI and the percentages use it.
# O10 Placement in P7. How the 0.5 s minimum was enforced is not said (redraw or shifted placement). Either
#    is a standard choice. For KS and histograms, the ISOIs of the 10 repeats are pooled; one repeat is a
#    second reading.
# O11 Slope. The Fig. 5 legend divides the negative peak by the rise time; YASA divides the peak-to-peak
#    amplitude by it. The text also says that YASA gave the features, and Table S12 fits YASA (118.8 uV at
#    446.7 uV/s is a rise of 0.27 s; 66.6 uV would be 0.15 s). Readings (a) YASA's column, (b) the legend.
#
# Tolerances and grading. A mean printed with an SEM takes the SEM (Tables' last digit where the SEM is
# printed as 0.0). A regression coefficient takes its standard error, the coefficient over its t, or half
# its last printed digit where that is larger. Other values take 10%. Unless a criterion says otherwise,
# a claim is reproduced when its expected values are within tolerance and its test holds, both under one
# reading; partially reproduced when the direction and the test hold and a value is outside its tolerance;
# and not reproduced when the test or the direction fails. These partial grades are rules of this file.
#
# Inconsistencies in the paper, for the author's findings.
# - The log-normal values given for the randomized data (Results, SO density alone, paragraph 2) are the
#   same, digit for digit, as those of the observed data. They are not used as expected values.
# - The Results say the randomized data differ between groups for trains of length 2 and 3 (P < 0.05, Table
#   S3); Table S3 has length 2 at p = 0.423 and lengths 3 and 4 significant.
# - Table S1, length 7, prints z = 4.10 with p = 0.035.
# - Dataset 1's regression prints t(25) = 3.96 with p = 0.008 (it would be about 0.0005) and a density
#   coefficient of 0.65, about ten times those of the other datasets.
schema_version: 2
paper: doi:10.1093/pnasnexus/pgag108
claims:
- id: ds3-isolated-higher
  statement: In the Sleep-EDF recordings (dataset 3), elderly adults have a higher proportion of isolated
    SOs than young adults (0.87 against 0.59).
  source: Supplementary Results, SO dynamics analyses across individual datasets, paragraph 1; Figure 4C
  quote: in dataset 3, 0.87 ± 0.02 versus 0.59 ± 0.04 (Fig. 4C
  statistics:
  - test: beta regression with random intercepts
    statistic: β1 = 1.1633, z = 4.692
    p: 0.001
    p_relation: "<"
    n: 19 young and 21 elderly adults
  expected:
  - quantity: mean isolated proportion, young
    value: 0.59
    tolerance: 0.04
  - quantity: mean isolated proportion, elderly
    value: 0.87
    tolerance: 0.02
  criterion: P1 to P4 on the Table S15 subjects, NREM, delta 2 s; T1 for the group difference (Methods,
    Statistics). Open details O1 to O4. Reproduced when, under one reading, both means are within
    tolerance (the SEM) and T1 has p < 0.05 with the elderly proportion higher. Partially reproduced when
    T1 and the direction hold and a mean is outside its tolerance.
- id: ds3-shorter-trains
  statement: In dataset 3, elderly adults have a higher proportion of the shortest trains (length 2) and
    young adults a higher proportion of trains of length 3 to 8.
  source: Supplementary Results, SO dynamics analyses across individual datasets, paragraph 2; Figure 4F;
    Table S8
  quote: Elderly adults showed a higher proportion of the shortest possible trains (length = 2), which was
    significant in datasets 2 and 3 ... Conversely, young adults consistently exhibited higher proportions
    of longer trains (lengths 3-7 in datasets 1 and 2, 3-8 in
  statistics:
  - about: trains of length 2
    test: Dirichlet regression
    statistic: β1 = 1.436, z = 6.77
    p: 0.001
    p_relation: "<"
  - about: trains of length 3
    test: Dirichlet regression
    statistic: β1 = 2.436, z = 9.66
    p: 0.001
    p_relation: "<"
  - about: trains of length 4
    test: Dirichlet regression
    statistic: β1 = 1.993, z = 7.49
    p: 0.001
    p_relation: "<"
  - about: trains of length 5
    test: Dirichlet regression
    statistic: β1 = 1.213, z = 4.22
    p: 0.001
    p_relation: "<"
  - about: trains of length 6
    test: Dirichlet regression
    statistic: β1 = 0.759, z = 2.55
    p: 0.011
  - about: trains of length 7
    test: Dirichlet regression
    statistic: β1 = 0.799, z = 2.68
    p: 0.007
  - about: trains of length 8
    test: Dirichlet regression
    statistic: β1 = 0.724, z = 2.42
    p: 0.016
  expected:
  - quantity: mean proportion of trains of length 2, young
    value: 0.679
    tolerance: 0.026
  - quantity: mean proportion of trains of length 2, elderly
    value: 0.857
    tolerance: 0.048
  - quantity: mean proportion of trains of length 3, young
    value: 0.191
    tolerance: 0.016
  - quantity: mean proportion of trains of length 3, elderly
    value: 0.115
    tolerance: 0.048
  criterion: P1 to P5 and T2. Open details O1 to O3 and O5. Reproduced when the four means are within
    tolerance (the SEM of Table S8), the length 2 proportion is higher in elderly and those of lengths 3
    to 8 higher in young, each with T2 p < 0.05. Partially reproduced when length 2 and at least length 3
    hold in direction and test. The number of subjects without a train is reported.
- id: ds3-threshold-robust
  statement: In dataset 3 the group difference does not depend on the 2-s threshold. Young adults have more
    consecutive SOs across thresholds and a steeper decline of the isolated proportion as delta grows.
  source: Supplementary Results, SO dynamics analyses across individual datasets, paragraph 3; Figure 4I
  quote: Young adults showed a steeper decline in the proportion of isolated SOs with increasing δ, and the
    smoothness of the curve supports that the age-related differences in SO temporal structure are not
    dependent on the exact choice of δ.
  criterion: P1 to P4 with delta from 0.5 to 10 s (Fig. 4 legend); the step is not given, and 0.5 s is a
    standard choice. Open details O1 to O3. The paper reports no test. Reproduced when the mean consecutive
    proportion is higher in young at every delta from 1.5 to 10 s, and the mean isolated proportion falls
    more in young between 0.5 and 2 s. Partially reproduced when only one of the two holds. At delta below
    1 s nearly all SOs are isolated (Results), so those points do not decide.
- id: ds3-density-group-effect
  statement: In dataset 3 the consecutive proportion rises with NREM SO density, and at the same (mean)
    density young adults have a higher consecutive proportion than elderly adults.
  source: Supplementary Results, SO dynamics analyses across individual datasets, paragraph 4; Figure 4L
  quote: "dataset 3: density = 0.08, t(36) = 6.78, p < 0.001; group = 0.18, t(36) = 7.937, p < 0.001"
  statistics:
  - about: SO density
    test: multiple linear regression, mean-centred density
    statistic: t(36) = 6.78
    p: 0.001
    p_relation: "<"
  - about: group
    test: multiple linear regression, mean-centred density
    statistic: t(36) = 7.937
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: density coefficient
    value: 0.08
    tolerance: 0.012
    unit: per SO/min
  - quantity: group coefficient (young minus elderly at mean density)
    value: 0.18
    tolerance: 0.023
  - quantity: R squared of the model
    value: 0.89
    tolerance: 0.089
  criterion: P1 to P4, P6 and T3. Open details O1 to O3. Reproduced when the three values are within
    tolerance and both coefficients are positive with p < 0.05. Partially reproduced when both are positive
    with p < 0.05 and a value is outside its tolerance.
- id: ds3-density-group-interaction
  statement: In dataset 3 the relation between SO density and the consecutive proportion differs between
    groups, with a flatter slope in young adults.
  source: Supplementary Results, SO dynamics analyses across individual datasets, paragraph 4; Figure 4L
  quote: Multiple linear regression showed significant density x group interactions in dataset 2 and
    dataset 3, but not in dataset 1.
  statistics:
  - test: multiple linear regression, density by group interaction
    statistic: coefficient = -0.03, t(36) = -2.69
    p: 0.011
  expected:
    quantity: density by group coefficient
    value: -0.03
    tolerance: 0.011
    unit: per SO/min
  criterion: The model of ds3-density-group-effect. Reproduced when the interaction is negative with p <
    0.05 and within tolerance (its standard error). Partially reproduced when negative with p < 0.05 and
    outside it.
- id: ds3-density-matched-epochs
  statement: In dataset 3, in 30-s NREM epochs with the same number of SOs, young adults have a higher
    proportion of consecutive SOs than elderly adults, for 2 to 7 SOs per epoch.
  source: Supplementary Results, SO dynamics analyses across individual datasets, paragraph 5; Figure 4O
  quote: Young adults maintained higher proportions of consecutive SOs than elderly adults within
    intermediate density ranges (dataset 1:3-6 SOs/epoch; dataset 2:3-8 SOs/epoch; dataset 3:2-7
    SOs/epoch).
  criterion: P1 to P4 and P8. Open details O1 to O3 and O8. The paper reports no test. Reproduced when the
    mean consecutive proportion is higher in young at each count from 2 to 7. Partially reproduced when it
    is at four or five of the six. The number of epochs and the 95% confidence intervals (Fig. 4 legend)
    are given for each count.
- id: ds2-isolated-higher
  statement: In dataset 2, elderly adults have a higher proportion of isolated SOs than young adults (0.80
    against 0.57).
  source: Supplementary Results, SO dynamics analyses across individual datasets, paragraph 1; Figure 4B
  quote: In dataset 2, elderly adults had 0.80 ± 0.04 compared to 0.57 ± 0.03 for young adults
  statistics:
  - test: beta regression with random intercepts
    statistic: β1 = 0.7645, z = 3.012
    p: 0.003
    n: 23 young and 16 elderly adults
  expected:
  - quantity: mean isolated proportion, young
    value: 0.57
    tolerance: 0.03
  - quantity: mean isolated proportion, elderly
    value: 0.80
    tolerance: 0.04
  criterion: As ds3-isolated-higher, on the dataset 2 subjects of Table S15 with C3 or C4. The channel chosen
    for each subject is not listed; both are run as readings. Open details O3 and O4.
  data: elsewhere
  where: OpenNeuro ds005555 v1.1.0, doi:10.18112/openneuro.ds005555.v1.1.0
- id: ds2-shorter-trains
  statement: In dataset 2, elderly adults have a higher proportion of trains of length 2 and young adults a
    higher proportion of trains of length 3 to 7.
  source: Supplementary Results, SO dynamics analyses across individual datasets, paragraph 2; Figure 4E;
    Table S7
  quote: which was significant in datasets 2 and 3 (dataset 2:p = 0.003 ... young adults consistently
    exhibited higher proportions of longer trains (lengths 3-7 in datasets 1 and 2
  statistics:
  - about: trains of length 2
    test: Dirichlet regression
    statistic: β1 = 0.576, z = 2.96
    p: 0.003
  - about: trains of length 3
    test: Dirichlet regression
    statistic: β1 = 2.144, z = 9.03
    p: 0.001
    p_relation: "<"
  - about: trains of length 7
    test: Dirichlet regression
    statistic: β1 = 0.706, z = 2.37
    p: 0.018
  expected:
  - quantity: mean proportion of trains of length 2, young
    value: 0.685
    tolerance: 0.021
  - quantity: mean proportion of trains of length 2, elderly
    value: 0.854
    tolerance: 0.032
  criterion: As ds3-shorter-trains, with lengths 3 to 7, on dataset 2 and Table S7. Open details O3 and O5
    and the channel (ds2-isolated-higher).
  data: elsewhere
  where: OpenNeuro ds005555 v1.1.0, doi:10.18112/openneuro.ds005555.v1.1.0
- id: ds2-density-regression
  statement: In dataset 2 the consecutive proportion rises with SO density, is higher in young adults at mean
    density, and has a density by group interaction.
  source: Supplementary Results, SO dynamics analyses across individual datasets, paragraph 4; Figure 4K
  quote: "dataset 2: density = 0.094, t(35) = 11.63, p < 0.001; group = 0.11, t(35) = 5.494, p < 0.001 ;
    density x group = -0.023, t(35) = -2.28, p = 0.029"
  statistics:
  - about: SO density
    test: multiple linear regression, mean-centred density
    statistic: t(35) = 11.63
    p: 0.001
    p_relation: "<"
  - about: group
    test: multiple linear regression, mean-centred density
    statistic: t(35) = 5.494
    p: 0.001
    p_relation: "<"
  - about: density by group interaction
    test: multiple linear regression, mean-centred density
    statistic: t(35) = -2.28
    p: 0.029
  expected:
  - quantity: density coefficient
    value: 0.094
    tolerance: 0.008
    unit: per SO/min
  - quantity: group coefficient (young minus elderly at mean density)
    value: 0.11
    tolerance: 0.02
  - quantity: density by group coefficient
    value: -0.023
    tolerance: 0.01
    unit: per SO/min
  criterion: P1 to P4, P6 and T3 on dataset 2. Open detail O3 and the channel (ds2-isolated-higher).
    Reproduced when the three values are within tolerance and each term has p < 0.05 with the printed
    sign. Partially reproduced when density and group hold in sign and test.
  data: elsewhere
  where: OpenNeuro ds005555 v1.1.0, doi:10.18112/openneuro.ds005555.v1.1.0
- id: ds2-density-matched-epochs
  statement: In dataset 2, in epochs with the same number of SOs, young adults have a higher proportion of
    consecutive SOs than elderly adults, for 3 to 8 SOs per epoch.
  source: Supplementary Results, SO dynamics analyses across individual datasets, paragraph 5; Figure 4N
  quote: Young adults maintained higher proportions of consecutive SOs than elderly adults within
    intermediate density ranges (dataset 1:3-6 SOs/epoch; dataset 2:3-8 SOs/epoch
  criterion: As ds3-density-matched-epochs, with counts 3 to 8. Partially reproduced when it holds at four or
    five of the six. Open details O3 and O8 and the channel (ds2-isolated-higher).
  data: elsewhere
  where: OpenNeuro ds005555 v1.1.0, doi:10.18112/openneuro.ds005555.v1.1.0
- id: ds1-isolated-higher
  statement: In dataset 1, elderly adults have a higher proportion of isolated SOs than young adults (0.77
    against 0.52).
  source: Supplementary Results, SO dynamics analyses across individual datasets, paragraph 1; Figure 4A
  quote: In dataset 1, the mean ± SEM was 0.77 ± 0.03 for elderly versus 0.52 ± 0.04 for young adults
  statistics:
  - test: beta regression with random intercepts
    statistic: β1 = 0.8454, z = 4.033
    p: 0.001
    p_relation: "<"
    n: 15 young and 14 elderly adults
  expected:
  - quantity: mean isolated proportion, young
    value: 0.52
    tolerance: 0.04
  - quantity: mean isolated proportion, elderly
    value: 0.77
    tolerance: 0.03
  criterion: As ds3-isolated-higher, on dataset 1 with C3 or C4. The channel chosen for each subject is not
    listed; both are run as readings. Open details O3 and O4.
  data: elsewhere
  where: OSF osf.io/b6afs (elderly); the young adults are those of Forcato et al. 2020 (reference 46, Commun
    Biol 3:733, experiment 3, group NR, S61 to S75), for which this paper gives no repository identifier
- id: ds1-shorter-trains
  statement: In dataset 1, young adults have a higher proportion of trains of length 3 to 7, while the
    difference in trains of length 2 is not significant.
  source: Supplementary Results, SO dynamics analyses across individual datasets, paragraph 2; Figure 4D;
    Table S6
  quote: but not in dataset 1 (p = 0.592). Conversely, young adults consistently exhibited higher
    proportions of longer trains (lengths 3-7 in datasets 1 and 2
  statistics:
  - about: trains of length 2
    test: Dirichlet regression
    statistic: β1 = 0.112, z = 0.54
    p: 0.592
  - about: trains of length 3
    test: Dirichlet regression
    statistic: β1 = 1.757, z = 7.26
    p: 0.001
    p_relation: "<"
  - about: trains of length 7
    test: Dirichlet regression
    statistic: β1 = 0.688, z = 2.11
    p: 0.035
  criterion: P1 to P5 and T2 on dataset 1. Open details O3 and O5 and the channel (ds1-isolated-higher).
    Reproduced when lengths 3 to 7 are each higher in young with T2 p < 0.05 and length 2 has p of at
    least 0.05. Partially reproduced when at least length 3 holds. The means are compared with Table S6.
  data: elsewhere
  where: OSF osf.io/b6afs (elderly); young adults of Forcato et al. 2020 (reference 46), no repository
    identifier in this paper
- id: ds1-density-regression
  statement: In dataset 1 the consecutive proportion rises with SO density and is higher in young adults at
    mean density, without a density by group interaction.
  source: Supplementary Results, SO dynamics analyses across individual datasets, paragraph 4; Figure 4J
  quote: "dataset 1: density = 0.65, t(25) = 4.993, p < 0.001; group = 0.12, t(25) = 3.96, p = 0.008;
    density x group = -0.007, t(25) = -0.44, p = 0.663"
  statistics:
  - about: SO density
    test: multiple linear regression, mean-centred density
    statistic: t(25) = 4.993
    p: 0.001
    p_relation: "<"
  - about: group
    test: multiple linear regression, mean-centred density
    statistic: t(25) = 3.96
    p: 0.008
  - about: density by group interaction
    test: multiple linear regression, mean-centred density
    statistic: t(25) = -0.44
    p: 0.663
  expected:
    quantity: group coefficient (young minus elderly at mean density)
    value: 0.12
    tolerance: 0.03
  criterion: P1 to P4, P6 and T3 on dataset 1. Open detail O3 and the channel (ds1-isolated-higher).
    Reproduced when the group value is within tolerance, density and group are positive with p < 0.05, and
    the interaction has p of at least 0.05. Partially reproduced when density and group hold in sign and
    test. The density coefficient is reported and does not decide, as the printed 0.65 is about ten times
    that of the other datasets and may be a misprint.
  data: elsewhere
  where: OSF osf.io/b6afs (elderly); young adults of Forcato et al. 2020 (reference 46), no repository
    identifier in this paper
- id: ds1-density-matched-epochs
  statement: In dataset 1, in epochs with the same number of SOs, young adults have a higher proportion of
    consecutive SOs than elderly adults, for 3 to 6 SOs per epoch.
  source: Supplementary Results, SO dynamics analyses across individual datasets, paragraph 5; Figure 4M
  quote: Young adults maintained higher proportions of consecutive SOs than elderly adults within
    intermediate density ranges (dataset 1:3-6 SOs/epoch
  criterion: As ds3-density-matched-epochs, with counts 3 to 6. Partially reproduced when it holds at three
    of the four. Open details O3 and O8 and the channel (ds1-isolated-higher).
  data: elsewhere
  where: OSF osf.io/b6afs (elderly); young adults of Forcato et al. 2020 (reference 46), no repository
    identifier in this paper
- id: pooled-isoi-distributions-differ
  statement: The distributions of inter-SO intervals in NREM sleep differ between young and elderly adults
    (Kolmogorov-Smirnov D = 0.218).
  source: Results, Elderly adults showed a higher proportion of isolated SOs and shorter SO trains,
    paragraph 1; Figure 2A
  quote: "ISOI distributions (Fig. 2 A) showed significant differences in the temporal structure of SOs
    between age groups (two-sample Kolmogorov–Smirnov test: D = 0.218, P < 0.001)"
  statistics:
  - test: two-sample Kolmogorov-Smirnov test
    statistic: D = 0.218
    p: 0.001
    p_relation: "<"
  data: with_inputs
  expected:
    quantity: Kolmogorov-Smirnov D, young against elderly
    value: 0.218
    tolerance: 0.022
  criterion: P1 to P4 on the three datasets. Open details O1 to O3, O6 and O7. Reproduced when D is within
    tolerance with p < 0.05 and elderly intervals are longer (larger median).
- id: pooled-isoi-peak
  statement: Both groups' interval distributions peak between 1 and 1.5 s, and the peak is higher in young
    adults (density 0.317 against 0.191).
  source: Results, Elderly adults showed a higher proportion of isolated SOs and shorter SO trains,
    paragraph 1; Figure 2A
  quote: in both groups, the bin with the highest event count corresponded to ISOIs between 1 and 1.5 s ...
    the distribution for young adults was more sharply peaked and declined more steeply (peak density =
    0.317), whereas that of elderly adults was flatter with a lower peak (0.191)
  data: with_inputs
  expected:
  - quantity: peak density, young
    value: 0.317
    tolerance: 0.032
    unit: 1/s
  - quantity: peak density, elderly
    value: 0.191
    tolerance: 0.019
    unit: 1/s
  criterion: P1 to P4 and the 0.5-s histogram of O7, both readings. Open details O1 to O3 and O6. Reproduced
    when the highest bin is 1 to 1.5 s in both groups and both densities are within tolerance. Partially
    reproduced when the bin holds and the young peak is higher.
- id: pooled-isoi-lognormal-broader
  statement: A log-normal fit gives elderly adults a larger shape parameter than young adults (1.544 against
    1.449), a heavier-tailed interval distribution.
  source: Results, Elderly adults showed a higher proportion of isolated SOs and shorter SO trains,
    paragraph 1
  quote: This broader dispersion in the elderly group was further supported by the log-normal fit, which
    showed a significantly larger shape parameter
  statistics:
  - about: difference in sigma, young minus elderly (-0.095)
    test: log-normal fit
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: -0.116
      high: -0.075
  data: with_inputs
  expected:
  - quantity: sigma, elderly
    value: 1.544
    tolerance: 0.154
  - quantity: sigma, young
    value: 1.449
    tolerance: 0.145
  - quantity: sigma, young minus elderly
    value: -0.095
    tolerance: 0.021
  criterion: Log-normal fit to the ISOIs of each group, O7 (both location readings, bootstrap interval of the
    difference). Open details O1 to O3 and O6. The tolerance of the difference is its confidence
    interval. Reproduced when the three values are within tolerance and the 95% interval of the difference
    is below zero. Partially reproduced when only the interval is.
- id: pooled-isolated-higher
  statement: Over the three datasets, elderly adults have a higher proportion of isolated SOs and a lower
    proportion of consecutive SOs than young adults (isolated 0.82 against 0.56).
  source: Results, Elderly adults showed a higher proportion of isolated SOs and shorter SO trains,
    paragraph 2; Figure 2B
  quote: we found that the elderly adults exhibited a higher proportion of isolated SOs and a reduced
    proportion of consecutive SOs compared with younger adults
  statistics:
  - test: beta regression with random intercepts
    statistic: β1 = 0.94, z = 6.58
    p: 0.001
    p_relation: "<"
    n: 57 young and 51 elderly adults
  data: with_inputs
  expected:
  - quantity: mean isolated proportion, young
    value: 0.56
    tolerance: 0.02
  - quantity: mean isolated proportion, elderly
    value: 0.82
    tolerance: 0.02
  criterion: P1 to P4 and T1 on the three datasets. Open details O1 to O4. Graded as ds3-isolated-higher.
- id: pooled-shorter-trains
  statement: Over the three datasets, elderly adults have a higher proportion of trains of length 2 and a
    lower proportion of trains of each length from 3 to 11.
  source: Results, Elderly adults showed a higher proportion of isolated SOs and shorter SO trains,
    paragraph 2; Figure 2C; Table S1
  quote: elderly adults exhibited a higher proportion of the shortest possible trains (length = 2; P <
    0.001) and a lower proportion of trains with lengths ranging from 3 to 11 (all P s < 0.05)
  statistics:
  - about: trains of length 2
    test: Dirichlet regression
    statistic: β1 = 1.069, z = 7.99
    p: 0.001
    p_relation: "<"
  - about: trains of each length from 3 to 11
    test: Dirichlet regression
    p: 0.05
    p_relation: "<"
  data: with_inputs
  expected:
  - quantity: mean proportion of trains of length 2, young
    value: 0.671
    tolerance: 0.014
  - quantity: mean proportion of trains of length 2, elderly
    value: 0.861
    tolerance: 0.023
  - quantity: mean proportion of trains of length 3, young
    value: 0.197
    tolerance: 0.007
  - quantity: mean proportion of trains of length 3, elderly
    value: 0.110
    tolerance: 0.022
  criterion: P1 to P5 and T2 on the three datasets. Open details O1 to O3 and O5. Reproduced when the four
    means are within tolerance, length 2 is higher in elderly and lengths 3 to 11 higher in young, each with
    T2 p < 0.05. Partially reproduced when at least lengths 2 and 3 hold in direction and test.
- id: pooled-threshold-robust
  statement: The isolated proportion falls as the threshold delta grows, more steeply in young adults, who
    have more consecutive SOs than elderly adults across thresholds.
  source: Results, Elderly adults showed a higher proportion of isolated SOs and shorter SO trains,
    paragraph 3; Figure 2D
  quote: This shift was markedly steeper in young adults, who consistently showed more consecutive SOs across
    the full range of thresholds.
  data: with_inputs
  criterion: As ds3-threshold-robust, on the three datasets. Open details O1 to O3.
- id: pooled-density-group-effect
  statement: The consecutive proportion rises with SO density in both groups, and at the same mean density
    (2.51 per minute) young adults have a higher consecutive proportion than elderly adults.
  source: Results, Elderly adults showed a higher proportion of isolated SOs and shorter SO trains,
    paragraph 4; Figure 2E
  quote: The significant group effect indicates that younger adults with an average SO density (2.51) had a
    higher predicted proportion of consecutive SOs when compared with elderly adults with the same SO
    density.
  statistics:
  - about: SO density
    test: multiple regression, mean-centred density
    statistic: t(104) = 13.56
    p: 0.001
    p_relation: "<"
  - about: group
    test: multiple regression, mean-centred density
    statistic: t(104) = 9.758
    p: 0.001
    p_relation: "<"
  data: with_inputs
  expected:
  - quantity: density coefficient
    value: 0.084
    tolerance: 0.006
    unit: per SO/min
  - quantity: group coefficient (young minus elderly at mean density)
    value: 0.134
    tolerance: 0.014
  - quantity: R squared of the model
    value: 0.89
    tolerance: 0.089
  criterion: P1 to P4, P6 and T3 on the three datasets. Open details O1 to O3. Graded as
    ds3-density-group-effect.
- id: pooled-density-group-interaction
  statement: The relation between SO density and the consecutive proportion differs between young and elderly
    adults (density by group -0.030).
  source: Results, Elderly adults showed a higher proportion of isolated SOs and shorter SO trains,
    paragraph 4; Figure 2E
  quote: Multiple regression analysis with mean-centered SO density revealed a significant interaction
    between group and SO density, indicating that the relationship between density and the proportion of
    consecutive SOs differs between younger and elderly adults
  statistics:
  - test: multiple regression, density by group interaction
    statistic: coefficient = -0.030, t(104) = -4.25
    p: 0.001
    p_relation: "<"
  data: with_inputs
  expected:
    quantity: density by group coefficient
    value: -0.030
    tolerance: 0.007
    unit: per SO/min
  criterion: The model of pooled-density-group-effect. Graded as ds3-density-group-interaction.
- id: randomized-isoi-flatter
  statement: Randomizing SO times within NREM epochs changes the interval distribution in both groups (D =
    0.284 young, 0.181 elderly). The peak at 1 to 1.5 s disappears and the distributions become flatter.
  source: Results, SO density alone cannot account for the observed group differences, paragraph 2; Figure 2A
    and 2F
  quote: "A significant Kolmogorov–Smirnov test indicates differences between real and randomized
    distributions (young: D = 0.284, P < 0.001; elderly: D = 0.181, P < 0.001) ... in the randomized
    dataset, this peak disappeared in both groups, and the distributions became flatter"
  statistics:
  - about: observed against randomized, young
    test: Kolmogorov-Smirnov test
    statistic: D = 0.284
    p: 0.001
    p_relation: "<"
  - about: observed against randomized, elderly
    test: Kolmogorov-Smirnov test
    statistic: D = 0.181
    p: 0.001
    p_relation: "<"
  data: with_inputs
  expected:
  - quantity: D, observed against randomized, young
    value: 0.284
    tolerance: 0.028
  - quantity: D, observed against randomized, elderly
    value: 0.181
    tolerance: 0.018
  - quantity: peak density, randomized, young
    value: 0.102
    tolerance: 0.010
    unit: 1/s
  - quantity: peak density, randomized, elderly
    value: 0.077
    tolerance: 0.008
    unit: 1/s
  criterion: P1 to P4 and P7 on the three datasets. Open details O1 to O3, O6, O7 and O10. Reproduced when the
    four values are within tolerance, both tests have p < 0.05 and both randomized peaks are lower than the
    observed ones. Partially reproduced when the tests and the lower peaks hold.
- id: randomization-reduces-isolated-difference
  statement: Randomization changes the group difference in the isolated proportion, which shrinks to 0.81
    in young against 0.90 in elderly adults (group by dataset interaction).
  source: Results, SO density alone cannot account for the observed group differences, paragraph 3; Figure 2B
    and 2G
  quote: Randomization significantly altered group differences in the proportion of isolated SOs
  statistics:
  - about: group by dataset (observed or randomized) interaction
    test: beta regression
    statistic: β3 = -0.56, z = -2.92
    p: 0.004
  data: with_inputs
  expected:
  - quantity: mean isolated proportion, randomized, young
    value: 0.81
    tolerance: 0.02
  - quantity: mean isolated proportion, randomized, elderly
    value: 0.90
    tolerance: 0.01
  criterion: P1 to P4 and P7; T1 with group, dataset and their product, elderly and observed as references
    (Results). Open details O1 to O4 and O10; an intercept per subject links its two rows. Reproduced when
    both means are within tolerance and the interaction has p < 0.05 with a smaller group difference after
    randomization. Partially reproduced when only the interaction holds.
- id: randomization-train-length-interaction
  statement: Randomization changes the group differences in the proportions of trains of length 2 to 8.
  source: Results, SO density alone cannot account for the observed group differences, paragraph 3; Figure 2C
    and 2H; Table S2
  quote: and in train lengths between 2 and 8 (all P s < 0.05; Fig. 2 C and H)
  statistics:
  - about: group by dataset interaction, each length from 2 to 8
    test: Dirichlet regression
    p: 0.05
    p_relation: "<"
  data: with_inputs
  expected:
  - quantity: mean proportion of trains of length 2, randomized, young
    value: 0.899
    tolerance: 0.010
  - quantity: mean proportion of trains of length 2, randomized, elderly
    value: 0.947
    tolerance: 0.007
  criterion: P1 to P5 and P7; T2 with group, dataset and their product, elderly and observed as references
    (Table S2). Open details O1 to O3, O5 and O10. Reproduced when both means are within tolerance and the
    interaction has p < 0.05 at each length from 2 to 8. Partially reproduced when it does at four or more of
    the seven lengths.
- id: randomized-isolated-difference-remains
  statement: In the randomized data alone, elderly adults still have a higher isolated proportion than young
    adults.
  source: Results, SO density alone cannot account for the observed group differences, paragraph 3; Figure 2G
  quote: Even though the group difference in the randomized dataset reaches significance when analyzed
    individually
  statistics:
  - test: beta regression with random intercepts
    statistic: β1 = 0.67, z = 4.49
    p: 0.001
    p_relation: "<"
  data: with_inputs
  criterion: P1 to P4, P7 and T1 on the randomized proportions. Open details O1 to O4 and O10. Reproduced when
    T1 has p < 0.05 with the elderly proportion higher. The means are judged in
    randomization-reduces-isolated-difference.
- id: randomized-train-length-differences
  statement: In the randomized data alone, group differences in train length remain only for the shortest
    trains (length 2 and 3 in the text, length 3 and 4 in Table S3).
  source: Results, SO density alone cannot account for the observed group differences, paragraph 3; Figure 2H;
    Table S3
  quote: with additional significant effects for trains of length 2 and 3 ( P < 0.05; Fig. 2 H; Table S3 )
  statistics:
  - about: trains of length 2 (Table S3)
    test: Dirichlet regression
    statistic: β1 = -0.100, z = -0.80
    p: 0.423
  - about: trains of length 3 (Table S3)
    test: Dirichlet regression
    statistic: β1 = 1.004, z = 6.78
    p: 0.001
    p_relation: "<"
  - about: trains of length 4 (Table S3)
    test: Dirichlet regression
    statistic: β1 = 0.453, z = 2.62
    p: 0.009
  data: with_inputs
  criterion: P1 to P5, P7 and T2 on the randomized data. Open details O1 to O3, O5 and O10. The text and Table
    S3 disagree, and give two readings of the significant lengths, (a) 2 and 3, (b) 3 and 4. Reproduced when
    the lengths with p < 0.05 are exactly those of one reading. Partially reproduced when length 3 is
    significant and no length above 4 is.
- id: randomized-threshold-flatter
  statement: After randomization the isolated proportion changes less steeply with the threshold delta in both
    groups, and most of all in young adults.
  source: Results, SO density alone cannot account for the observed group differences, paragraph 4; Figure 2D
    and 2I
  quote: In the randomized dataset, this transition became flatter in both groups, reflecting a general loss
    of oscillatory structure, particularly in the younger group
  data: with_inputs
  criterion: P1 to P4 and P7 with delta from 0.5 to 10 s in steps of 0.5 s (a standard choice, the step is not
    given). Open details O1 to O3 and O10. The paper gives no measure of steepness; the fall in the mean
    isolated proportion from 0.5 to 2 s, the main threshold, is used. Reproduced when the fall is smaller
    after randomization in both groups and the reduction is larger in young. Partially reproduced when it
    is smaller in both groups only.
- id: density-group-dataset-interaction
  statement: How the relation between SO density and the consecutive proportion differs between groups depends
    on the temporal structure of the SOs (three-way interaction of density, group and observed or randomized
    dataset).
  source: Results, SO density alone cannot account for the observed group differences, paragraph 5; Figure 2E
    and 2J
  quote: The significant three-way interaction between group, density, and dataset is in line with that
    observation
  statistics:
  - about: density by group by dataset
    test: multiple linear regression, mean-centred density
    statistic: coefficient = 0.02, t(208) = 2.89
    p: 0.004
  - about: group by dataset
    test: multiple linear regression, mean-centred density
    statistic: coefficient = -0.14, t(208) = -9.61
    p: 0.001
    p_relation: "<"
  data: with_inputs
  expected:
  - quantity: density by group by dataset coefficient
    value: 0.02
    tolerance: 0.007
    unit: per SO/min
  - quantity: group by dataset coefficient
    value: -0.14
    tolerance: 0.015
  criterion: P1 to P4, P6, P7 and T3 with dataset (observed the reference) and all products, two rows per
    subject and no subject term (the printed 208 degrees of freedom are 216 rows less 8 coefficients). Open
    details O1 to O3 and O10. Reproduced when both values are within tolerance with p < 0.05. Partially
    reproduced when both have p < 0.05 with the printed sign.
- id: randomized-no-group-effect-at-mean-density
  statement: In the randomized data the consecutive proportion does not differ between groups at the mean SO
    density, unlike in the observed data.
  source: Results, SO density alone cannot account for the observed group differences, paragraph 5; Figure 2J
  quote: the group difference between simulated elderly and simulated young participants at average SO density
    levels was estimated close to zero and nonsignificant
  statistics:
  - about: group
    test: multiple linear regression, mean-centred density
    statistic: coefficient = -0.00, t(104) = -0.432
    p: 0.67
  data: with_inputs
  depends_on:
  - pooled-density-group-effect
  criterion: A claim of absence, judged on the paper's test, the group coefficient of T3 on the randomized
    proportions (P1 to P4, P6, P7). Open details O1 to O3 and O10. Reproduced when its p is at least 0.05;
    not reproduced when it is below. The coefficient and its interval are given either way, beside that of
    the observed data.
- id: randomized-density-slopes
  statement: In the randomized data the consecutive proportion rises with SO density, and a density by group
    interaction remains.
  source: Results, SO density alone cannot account for the observed group differences, paragraph 5; Figure 2J
  quote: We found a significant interaction between group and density.
  statistics:
  - about: SO density
    test: multiple linear regression, mean-centred density
    statistic: coefficient = 0.13, t(104) = 39.42
    p: 0.001
    p_relation: "<"
  - about: density by group
    test: multiple linear regression, mean-centred density
    statistic: coefficient = -0.02, t(104) = -5.34
    p: 0.001
    p_relation: "<"
  data: with_inputs
  expected:
  - quantity: density coefficient, randomized
    value: 0.13
    tolerance: 0.005
    unit: per SO/min
  - quantity: density by group coefficient, randomized
    value: -0.02
    tolerance: 0.005
    unit: per SO/min
  - quantity: R squared of the model, randomized
    value: 0.98
    tolerance: 0.098
  criterion: The model of randomized-no-group-effect-at-mean-density. Tolerances of the coefficients are half
    their last digit. Reproduced when the values are within tolerance and both terms have p < 0.05.
    Partially reproduced when both have p < 0.05 with the printed sign.
- id: stage2-isolated-higher
  statement: In stage 2 sleep, elderly adults have a higher proportion of isolated SOs than young adults (0.87
    against 0.76).
  source: Supplementary Results, Stage-specific analyses, paragraph 2; Figure S2C
  quote: "Elderly adults consistently displayed a higher proportion of isolated SOs across both stage 2 (Fig.
    S2C; mean ± SEM isolated proportion: young = 0.76 ± 0.01, elderly = 0.87 ± 0.02"
  statistics:
  - test: beta regression with random intercepts
    statistic: β1 = 0.52, z = 4.24
    p: 0.001
    p_relation: "<"
  data: with_inputs
  expected:
  - quantity: mean isolated proportion in stage 2, young
    value: 0.76
    tolerance: 0.01
  - quantity: mean isolated proportion in stage 2, elderly
    value: 0.87
    tolerance: 0.02
  criterion: P1 to P4 and T1 on the SOs of stage 2 epochs alone. Open details O1 to O4 and O6. Graded as
    ds3-isolated-higher.
- id: sws-isolated-higher
  statement: In slow-wave sleep, elderly adults have a higher proportion of isolated SOs than young adults
    (0.70 against 0.47).
  source: Supplementary Results, Stage-specific analyses, paragraph 2; Figure S2D
  quote: "and SWS (Fig. S2D; mean ± SEM isolated proportion: young = 0.47 ± 0.02, elderly = 0.70 ± 0.03"
  statistics:
  - test: beta regression with random intercepts
    statistic: β1 = 0.65, z = 5.02
    p: 0.001
    p_relation: "<"
  data: with_inputs
  expected:
  - quantity: mean isolated proportion in SWS, young
    value: 0.47
    tolerance: 0.02
  - quantity: mean isolated proportion in SWS, elderly
    value: 0.70
    tolerance: 0.03
  criterion: P1 to P4 and T1 on the SOs of SWS epochs alone. Open details O1 to O4 and O6. Graded as
    ds3-isolated-higher.
- id: stage2-shorter-trains
  statement: In stage 2, elderly adults have a higher proportion of trains of length 2 and a lower proportion
    of trains of length 3.
  source: Supplementary Results, Stage-specific analyses, paragraph 2; Figure S2E; Table S4
  quote: elderly adults exhibited shorter trains, with a higher proportion of trains of length 2 (p < 0.001)
    in both stage 2 and SWS, and a lower proportion of trains of length 3 (p = 0.023) in stage 2
  statistics:
  - about: trains of length 2
    test: Dirichlet regression
    statistic: β1 = -0.944, z = -5.36
    p: 0.001
    p_relation: "<"
  - about: trains of length 3
    test: Dirichlet regression
    statistic: β1 = 0.420, z = 2.27
    p: 0.023
  data: with_inputs
  expected:
  - quantity: mean proportion of trains of length 2 in stage 2, young
    value: 0.816
    tolerance: 0.020
  - quantity: mean proportion of trains of length 2 in stage 2, elderly
    value: 0.910
    tolerance: 0.017
  criterion: P1 to P5 and T2 on stage 2 alone. Open details O1 to O3, O5 and O6. Reproduced when both means are
    within tolerance and lengths 2 and 3 hold in direction with p < 0.05. Partially reproduced when one of
    the lengths holds, or both with a mean outside tolerance.
- id: sws-shorter-trains
  statement: In SWS, elderly adults have a higher proportion of trains of length 2 and a lower proportion of
    trains of length 3 to 8.
  source: Supplementary Results, Stage-specific analyses, paragraph 2; Figure S2F; Table S5
  quote: elderly adults exhibited shorter trains, with a higher proportion of trains of length 2 (p < 0.001)
    in both stage 2 and SWS ... and of trains of length 3-8 in SWS (all ps < 0.01)
  statistics:
  - about: trains of length 2
    test: Dirichlet regression
    statistic: β1 = 0.713, z = 5.08
    p: 0.001
    p_relation: "<"
  - about: trains of each length from 3 to 8
    test: Dirichlet regression
    p: 0.01
    p_relation: "<"
  data: with_inputs
  expected:
  - quantity: mean proportion of trains of length 2 in SWS, young
    value: 0.626
    tolerance: 0.016
  - quantity: mean proportion of trains of length 2 in SWS, elderly
    value: 0.812
    tolerance: 0.035
  criterion: P1 to P5 and T2 on SWS alone. Open details O1 to O3, O5 and O6. Reproduced when both means are
    within tolerance and lengths 2 to 8 hold in direction with p < 0.05. Partially reproduced when at least
    lengths 2 and 3 do.
- id: stage2-isoi
  statement: In stage 2 the interval distributions differ modestly between groups (D = 0.051; peak density
    0.236 young, 0.176 elderly, at 1 to 1.5 s).
  source: Supplementary Results, Stage-specific analyses, paragraph 1; Figure S2A
  quote: "In both stage 2 and SWS, ISOI distributions (Fig. S2A,B) differed significantly between age groups
    (stage 2: two-sample Kolmogorov-Smirnov test: D = 0.051, p < 0.001 ... In stage 2, age differences were
    modest (peak density: 0.236 vs. 0.176)"
  statistics:
  - test: two-sample Kolmogorov-Smirnov test
    statistic: D = 0.051
    p: 0.001
    p_relation: "<"
  data: with_inputs
  expected:
  - quantity: Kolmogorov-Smirnov D in stage 2
    value: 0.051
    tolerance: 0.0051
  - quantity: peak density in stage 2, young
    value: 0.236
    tolerance: 0.024
    unit: 1/s
  - quantity: peak density in stage 2, elderly
    value: 0.176
    tolerance: 0.018
    unit: 1/s
  criterion: As pooled-isoi-distributions-differ and pooled-isoi-peak, on stage 2 alone. Open details O1 to
    O3, O6 and O7. Partially reproduced when the test has p < 0.05 and the young peak is higher.
- id: stage2-isoi-shape-equal
  statement: In stage 2 the log-normal shape parameter of the intervals does not differ between groups (1.720
    young, 1.725 elderly).
  source: Supplementary Results, Stage-specific analyses, paragraph 1
  quote: and log-normal fits showed no significant difference in the shape parameter (σ young = 1.720, σ
    elderly = 1.725
  statistics:
  - about: difference in sigma, young minus elderly (-0.005)
    test: log-normal fit
    p: 0.672
    ci:
      level: 0.95
      low: -0.033
      high: 0.021
  data: with_inputs
  criterion: A claim of absence, judged as pooled-isoi-lognormal-broader is, on stage 2 alone. Open details O1
    to O3, O6 and O7. Reproduced when the 95% interval of the difference includes zero; not reproduced when
    it does not. Both sigmas and the difference are given.
- id: sws-isoi
  statement: In SWS the interval distributions differ strongly between groups (D = 0.242; peak 0.350 young,
    0.215 elderly), and elderly adults have the broader log-normal fit (1.357 against 1.140).
  source: Supplementary Results, Stage-specific analyses, paragraph 1; Figure S2B
  quote: "In SWS, differences were more pronounced: young adults showed a much higher peak (0.350 vs. 0.215)
    and a steeper decay, and elderly adults exhibited a significantly broader distribution"
  statistics:
  - about: interval distributions, young against elderly
    test: two-sample Kolmogorov-Smirnov test
    statistic: D = 0.242
    p: 0.001
    p_relation: "<"
  - about: difference in sigma, young minus elderly (-0.217)
    test: log-normal fit
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: -0.254
      high: -0.181
  data: with_inputs
  expected:
  - quantity: Kolmogorov-Smirnov D in SWS
    value: 0.242
    tolerance: 0.024
  - quantity: peak density in SWS, young
    value: 0.350
    tolerance: 0.035
    unit: 1/s
  - quantity: peak density in SWS, elderly
    value: 0.215
    tolerance: 0.022
    unit: 1/s
  - quantity: sigma in SWS, young minus elderly
    value: -0.217
    tolerance: 0.037
  criterion: As pooled-isoi-distributions-differ, pooled-isoi-peak and pooled-isoi-lognormal-broader, on SWS
    alone. Open details O1 to O3, O6 and O7. Reproduced when the values are within tolerance, the KS test
    has p < 0.05 and the interval of the difference in sigma is below zero. Partially reproduced when the
    last two hold.
- id: stages-threshold-robust
  statement: The group difference in SO types holds across thresholds delta in stage 2 and in SWS.
  source: Supplementary Results, Stage-specific analyses, paragraph 3; Figure S2G and S2H
  quote: varying δ supports that the observed group effects are robust and not contingent on the exact choice
    of δ = 2 s (Fig. S2G,H)
  data: with_inputs
  criterion: As ds3-threshold-robust, in each stage, judged on the higher mean consecutive proportion in young
    at every delta from 1.5 to 10 s. Open details O1 to O3 and O6. Partially reproduced when it holds in one
    stage.
- id: stage2-density-regression
  statement: In stage 2 the consecutive proportion rises with SO density and is higher in young adults at mean
    density, without a density by group interaction.
  source: Supplementary Results, Stage-specific analyses, paragraph 4; Figure S2I
  quote: Multiple linear regression showed significant density x group interaction in SWS, but not in stage
    2.
  statistics:
  - about: SO density
    test: multiple regression, mean-centred density
    statistic: coefficient = 0.11, t(104) = 9.875
    p: 0.001
    p_relation: "<"
  - about: group
    test: multiple regression, mean-centred density
    statistic: coefficient = 0.08, t(104) = 6.539
    p: 0.001
    p_relation: "<"
  - about: density by group interaction
    test: multiple regression, mean-centred density
    statistic: coefficient = -0.00, t(104) = -0.21
    p: 0.828
  data: with_inputs
  expected:
  - quantity: density coefficient in stage 2
    value: 0.11
    tolerance: 0.011
    unit: per SO/min
  - quantity: group coefficient in stage 2
    value: 0.08
    tolerance: 0.012
  criterion: P1 to P4, P6 and T3 on stage 2 alone. Open details O1 to O3 and O6. Reproduced when both values are
    within tolerance, density and group have p < 0.05 and the interaction p of at least 0.05. Partially
    reproduced when density and group hold in sign and test.
- id: sws-density-regression
  statement: In SWS the consecutive proportion rises with SO density, is higher in young adults at mean
    density, and has a density by group interaction.
  source: Supplementary Results, Stage-specific analyses, paragraph 4; Figure S2J
  quote: "SWS: density = 0.038, t(104) = 12.42, p < 0.001; group = 0.10, t(104) = 5.14, p < 0.001; density x
    group = -0.01, t(104) = -3.22, p = 0.002"
  statistics:
  - about: SO density
    test: multiple regression, mean-centred density
    statistic: t(104) = 12.42
    p: 0.001
    p_relation: "<"
  - about: group
    test: multiple regression, mean-centred density
    statistic: t(104) = 5.14
    p: 0.001
    p_relation: "<"
  - about: density by group interaction
    test: multiple regression, mean-centred density
    statistic: t(104) = -3.22
    p: 0.002
  data: with_inputs
  expected:
  - quantity: density coefficient in SWS
    value: 0.038
    tolerance: 0.003
    unit: per SO/min
  - quantity: group coefficient in SWS
    value: 0.10
    tolerance: 0.019
  - quantity: density by group coefficient in SWS
    value: -0.01
    tolerance: 0.005
    unit: per SO/min
  criterion: P1 to P4, P6 and T3 on SWS alone. Open details O1 to O3 and O6. Reproduced when the three values
    are within tolerance and each term has p < 0.05 with the printed sign. Partially reproduced when density
    and group hold in sign and test.
- id: pooled-density-matched-epochs
  statement: In NREM epochs with the same number of SOs, young adults have a higher proportion of consecutive
    SOs than elderly adults at intermediate densities (4 to 9 SOs per epoch), and the consecutive proportion
    rises with density in both groups.
  source: Results, Elderly adults showed a higher proportion of isolated SOs even in density-matched epochs,
    paragraph 1; Figure 3
  quote: While both groups showed an increase in the proportion of consecutive SOs with density, younger
    adults consistently exhibit higher proportions of trains across intermediate densities (4–9 SOs/epoch
  data: with_inputs
  criterion: P1 to P4 and P8 on the three datasets. Open details O1 to O3 and O8. The paper reports no test.
    Reproduced when the mean consecutive proportion is higher in young at each count from 4 to 9 and higher
    at 9 than at 4 in both groups. Partially reproduced when the first holds at four or five of the six
    counts. The number of epochs and 95% confidence intervals are given for each count.
- id: sleep-more-fragmented
  statement: Elderly adults have more fragmented sleep, with more awakenings, a higher sleep fragmentation
    index, more time awake after sleep onset and more time in stage 1.
  source: Supplementary Results, Sleep architecture; Table S9
  quote: Elderly adults showed greater sleep fragmentation, with more awakenings, increased time spent awake
    after sleep onset (WASO), and more time spent in stage 1.
  statistics:
  - about: awakenings
    test: Wilcoxon rank-sum
    statistic: W = 2.5
    p: 0.011
  - about: sleep fragmentation index
    test: Wilcoxon rank-sum
    statistic: W = 3.1
    p: 0.002
  - about: WASO, minutes
    test: Wilcoxon rank-sum
    statistic: W = 5.1
    p: 0.001
    p_relation: "<"
  - about: stage 1, minutes
    test: Wilcoxon rank-sum
    statistic: W = 4.0
    p: 0.001
    p_relation: "<"
  data: with_inputs
  expected:
  - quantity: awakenings, young
    value: 10.9
    tolerance: 1.0
  - quantity: awakenings, elderly
    value: 13.5
    tolerance: 0.8
  - quantity: sleep fragmentation index, young
    value: 2.8
    tolerance: 0.2
    unit: 1/h
  - quantity: sleep fragmentation index, elderly
    value: 3.7
    tolerance: 0.2
    unit: 1/h
  - quantity: WASO, young
    value: 22.6
    tolerance: 3.3
    unit: min
  - quantity: WASO, elderly
    value: 54.8
    tolerance: 5.6
    unit: min
  - quantity: stage 1, young
    value: 22.3
    tolerance: 2.4
    unit: min
  - quantity: stage 1, elderly
    value: 41.0
    tolerance: 4.4
    unit: min
  criterion: From the hypnograms (P1, P2). Sleep onset is the first stage 2 epoch, awakenings the transitions
    from NREM or REM to wake, and SFI the awakenings plus shifts to stage 1 from NREM or REM, over TST in
    hours (Methods, Sleep structure). T4. Open details O1, O2 and O9. Reproduced when the eight means are
    within tolerance and the four tests have p < 0.05 with elderly higher. Partially reproduced when at
    least three tests do.
- id: tst-comparable
  statement: Total sleep time does not differ significantly between young and elderly adults (441.9 against
    411.7 min, p = 0.072).
  source: Supplementary Results, Sleep architecture; Table S9
  quote: Despite comparable TST, both NREM and REM sleep were markedly reduced
  statistics:
  - test: Wilcoxon rank-sum
    statistic: W = -1.8
    p: 0.072
  data: with_inputs
  criterion: A claim of absence, judged on T4 of TST at 0.05. Open details O1, O2 and O9; the reading of TST
    that O9 supports, sleep onset to final awakening, decides, and time in sleep stages is a variant.
    Reproduced when p is at least 0.05; not reproduced when it is below. The means are given.
- id: nrem-rem-sws-reduced
  statement: Elderly adults spend less time in NREM, REM and slow-wave sleep than young adults, with the most
    marked decline in SWS.
  source: Supplementary Results, Sleep architecture; Table S9
  quote: Despite comparable TST, both NREM and REM sleep were markedly reduced, particularly SWS, which showed
    the most pronounced decline.
  statistics:
  - about: NREM, minutes
    test: Wilcoxon rank-sum
    statistic: W = -4.9
    p: 0.001
    p_relation: "<"
  - about: REM, minutes
    test: Wilcoxon rank-sum
    statistic: W = -2.5
    p: 0.014
  - about: SWS, minutes
    test: Wilcoxon rank-sum
    statistic: W = -4.2
    p: 0.001
    p_relation: "<"
  data: with_inputs
  expected:
  - quantity: NREM, young
    value: 305.3
    tolerance: 6.6
    unit: min
  - quantity: NREM, elderly
    value: 246.2
    tolerance: 7.7
    unit: min
  - quantity: REM, young
    value: 83.1
    tolerance: 4.0
    unit: min
  - quantity: REM, elderly
    value: 68.4
    tolerance: 3.8
    unit: min
  - quantity: SWS, young
    value: 55.7
    tolerance: 4.4
    unit: min
  - quantity: SWS, elderly
    value: 29.4
    tolerance: 4.5
    unit: min
  criterion: Minutes per stage from the hypnograms (P1, P2), T4. Open details O1 and O2. Reproduced when the six
    means are within tolerance, the three tests have p < 0.05 with elderly lower, and SWS has the largest
    relative decline. Partially reproduced when at least two tests hold.
- id: nrem-shifted-to-stage2
  statement: Within NREM sleep, elderly adults spend a higher proportion of time in stage 2 and a lower
    proportion in SWS (stage 2 share 88.2% against 81.4%).
  source: Supplementary Results, Sleep architecture; Table S9
  quote: Within NREM, elderly adults spent a higher proportion of time in stage 2 and a lower proportion in
    SWS, reflecting a redistribution toward lighter sleep.
  statistics:
  - test: beta regression with random intercepts
    statistic: β1 = -0.079, z = -2.90
    p: 0.004
  data: with_inputs
  expected:
  - quantity: stage 2 share of NREM, young
    value: 81.4
    tolerance: 1.4
    unit: "%"
  - quantity: stage 2 share of NREM, elderly
    value: 88.2
    tolerance: 1.7
    unit: "%"
  criterion: P1, P2 and T1 on the stage 2 share. Open details O1, O2 and O4 (here the coefficient is negative,
    with the stage 2 share the response). Graded as ds3-isolated-higher.
- id: so-delta-power-reduced
  statement: Elderly adults have lower SO (0.5 to 1 Hz) and delta (1 to 4 Hz) power than young adults in stage
    2, SWS and REM sleep.
  source: Supplementary Results, Power analysis; Table S10
  quote: elderly adults showed a significant reduction in low-frequency activity (SO and delta bands) across
    all sleep stages, particularly during stage 2 and SWS
  statistics:
  - about: SO band, stage 2
    test: Wilcoxon rank-sum
    statistic: W = -3.6
    p: 0.001
    p_relation: "<"
  - about: delta band, stage 2
    test: Wilcoxon rank-sum
    statistic: W = -4.0
    p: 0.001
    p_relation: "<"
  - about: SO band, SWS
    test: Wilcoxon rank-sum
    statistic: W = -3.2
    p: 0.002
  - about: delta band, SWS
    test: Wilcoxon rank-sum
    statistic: W = -3.5
    p: 0.001
    p_relation: "<"
  - about: SO band, REM
    test: Wilcoxon rank-sum
    statistic: W = -2.3
    p: 0.020
  - about: delta band, REM
    test: Wilcoxon rank-sum
    statistic: W = -2.6
    p: 0.011
  data: with_inputs
  criterion: Per subject and stage, the PSD of the P1 signal by psd_array_welch (MNE), 10-s blocks, 50%
    overlap, Hann window, 0.1 Hz resolution, artifact-free epochs, averaged over blocks; band power is the
    area under the PSD (Methods, Sleep structure and power analysis). T4 per band and stage. Open details O1
    to O3. Reproduced when all six tests have p < 0.05 with elderly lower; partially reproduced when the
    four of stage 2 and SWS do. The means are compared with Table S10.
- id: fast-spindle-power-reduced
  statement: Elderly adults have lower fast spindle power (12 to 15 Hz) than young adults in stage 2 and SWS.
  source: Supplementary Results, Power analysis; Table S10
  quote: particularly during stage 2 and SWS, where fast spindle power was also significantly decreased
  statistics:
  - about: stage 2
    test: Wilcoxon rank-sum
    statistic: W = -3.2
    p: 0.002
  - about: SWS
    test: Wilcoxon rank-sum
    statistic: W = -2.7
    p: 0.007
  data: with_inputs
  expected:
  - quantity: fast spindle power in stage 2, young
    value: 81
    tolerance: 6
    unit: uV2
  - quantity: fast spindle power in stage 2, elderly
    value: 53
    tolerance: 4
    unit: uV2
  - quantity: fast spindle power in SWS, young
    value: 75
    tolerance: 8
    unit: uV2
  - quantity: fast spindle power in SWS, elderly
    value: 46
    tolerance: 4
    unit: uV2
  criterion: Power as in so-delta-power-reduced, 12 to 15 Hz, T4. Open details O1 to O3. Reproduced when the
    means are within tolerance and both tests have p < 0.05 with elderly lower. Partially reproduced when at
    least one test does.
- id: theta-power-reduced
  statement: Elderly adults have lower theta power (4 to 8 Hz) than young adults in SWS and REM sleep.
  source: Supplementary Results, Power analysis; Table S10
  quote: In addition, theta power was reduced in both SWS and REM sleep.
  statistics:
  - about: SWS
    test: Wilcoxon rank-sum
    statistic: W = -2.0
    p: 0.047
  - about: REM
    test: Wilcoxon rank-sum
    statistic: W = -2.3
    p: 0.022
  data: with_inputs
  expected:
  - quantity: theta power in SWS, young
    value: 354
    tolerance: 33
    unit: uV2
  - quantity: theta power in SWS, elderly
    value: 275
    tolerance: 31
    unit: uV2
  - quantity: theta power in REM, young
    value: 261
    tolerance: 19
    unit: uV2
  - quantity: theta power in REM, elderly
    value: 209
    tolerance: 20
    unit: uV2
  criterion: Power as in so-delta-power-reduced, 4 to 8 Hz, T4. Open details O1 to O3. Graded as
    fast-spindle-power-reduced.
- id: so-count-density-lower
  statement: Elderly adults have fewer SOs and a lower SO density in NREM sleep than young adults, with the
    largest reductions in SWS.
  source: Supplementary Results, SO quantity and features analysis; Table S11
  quote: Elderly adults exhibited a lower number and density of SOs across NREM sleep compared to young adults,
    with the strongest reductions during SWS
  statistics:
  - about: SO count, NREM
    test: Wilcoxon rank-sum
    statistic: W = -5.2
    p: 0.001
    p_relation: "<"
  - about: SO density, NREM
    test: Wilcoxon rank-sum
    statistic: W = -4.3
    p: 0.001
    p_relation: "<"
  - about: SO density, SWS
    test: Wilcoxon rank-sum
    statistic: W = -4.9
    p: 0.001
    p_relation: "<"
  - about: SO density, stage 2
    test: Wilcoxon rank-sum
    statistic: W = -2.1
    p: 0.038
  data: with_inputs
  expected:
  - quantity: SO count in NREM, young
    value: 1009.5
    tolerance: 101.5
  - quantity: SO count in NREM, elderly
    value: 403.2
    tolerance: 58.4
  - quantity: SO density in NREM, young
    value: 3.3
    tolerance: 0.3
    unit: 1/min
  - quantity: SO density in NREM, elderly
    value: 1.6
    tolerance: 0.2
    unit: 1/min
  - quantity: SO density in SWS, young
    value: 10.7
    tolerance: 0.8
    unit: 1/min
  - quantity: SO density in SWS, elderly
    value: 5.4
    tolerance: 0.6
    unit: 1/min
  criterion: P1 to P3 and P6, T4. Open details O1 to O3. Reproduced when the six means are within tolerance,
    the four tests have p < 0.05 with elderly lower, and the relative reduction in density is larger in SWS
    than in stage 2. Partially reproduced when the NREM count and density tests hold.
- id: so-share-shifted-to-stage2
  statement: A larger share of the NREM SOs of elderly adults falls in stage 2 (0.7 against 0.4).
  source: Supplementary Results, SO quantity and features analysis; Table S11
  quote: and a relative redistribution toward stage 2 (Table S11)
  statistics:
  - test: beta regression with random intercepts
    statistic: β1 = -1.097, z = -5.50
    p: 0.001
    p_relation: "<"
  data: with_inputs
  expected:
  - quantity: share of NREM SOs in stage 2, young
    value: 0.4
    tolerance: 0.05
  - quantity: share of NREM SOs in stage 2, elderly
    value: 0.7
    tolerance: 0.07
  criterion: P1 to P3 and T1 on the per-subject share of SOs in stage 2. Open details O1 to O4. The SEM prints as
    0.0, so the tolerance is half the last digit or 10%, whichever is larger. Graded as ds3-isolated-higher.
- id: so-features-attenuated
  statement: The SOs of elderly adults are smaller, shallower, slower and slightly longer than those of young
    adults, with attenuated negative and positive peaks.
  source: Supplementary Results, SO quantity and features analysis; Table S12
  quote: elderly adults exhibited SOs with lower amplitudes, shallower slopes, attenuated peaks, slower
    frequency, and slightly longer durations (Table S12)
  statistics:
  - about: peak-to-peak amplitude
    test: Wilcoxon rank-sum
    statistic: W = -7.5
    p: 0.001
    p_relation: "<"
  - about: negative peak
    test: Wilcoxon rank-sum
    statistic: W = 6.5
    p: 0.001
    p_relation: "<"
  - about: positive peak
    test: Wilcoxon rank-sum
    statistic: W = -7.9
    p: 0.001
    p_relation: "<"
  - about: slope
    test: Wilcoxon rank-sum
    statistic: W = -8.6
    p: 0.001
    p_relation: "<"
  - about: duration
    test: Wilcoxon rank-sum
    statistic: W = 5.4
    p: 0.001
    p_relation: "<"
  - about: frequency
    test: Wilcoxon rank-sum
    statistic: W = -5.1
    p: 0.001
    p_relation: "<"
  data: with_inputs
  expected:
  - quantity: peak-to-peak amplitude, young
    value: 118.8
    tolerance: 2.3
    unit: uV
  - quantity: peak-to-peak amplitude, elderly
    value: 90.9
    tolerance: 1.6
    unit: uV
  - quantity: negative peak, young
    value: -66.6
    tolerance: 1.3
    unit: uV
  - quantity: negative peak, elderly
    value: -54.4
    tolerance: 0.7
    unit: uV
  - quantity: positive peak, young
    value: 52.2
    tolerance: 1.1
    unit: uV
  - quantity: positive peak, elderly
    value: 36.6
    tolerance: 0.9
    unit: uV
  - quantity: slope, young
    value: 446.7
    tolerance: 9.2
    unit: uV/s
  - quantity: slope, elderly
    value: 292.6
    tolerance: 7.2
    unit: uV/s
  criterion: P1 to P3; YASA's features averaged per subject, then over subjects (Methods, SO detection); T4.
    Open details O1 to O3 and O11. Reproduced when the eight means are within tolerance and the six tests have
    p < 0.05 in the printed direction (duration 1.2 against 1.3 s, frequency 0.9 against 0.8 Hz). Partially
    reproduced when at least four tests do. The detection threshold is lower in elderly (60 against 75 uV),
    which by itself lowers their amplitudes; the same threshold in both groups is shown as a variant.
- id: fragmentation-does-not-explain-isolated
  statement: Neither the number of awakenings nor the sleep fragmentation index, nor their interaction with
    group, has a significant effect on the isolated proportion.
  source: Results, Standard sleep analyses replicate known age-related changes, paragraph 3; Figure S3
  quote: multiple linear regression models revealed a significant group effect but no significant effect of
    fragmentation nor a group × fragmentation interaction
  statistics:
  - about: awakenings
    test: multiple linear regression
    statistic: coefficient = 0.001, t(104) = 0.20
    p: 0.841
  - about: awakenings by group
    test: multiple linear regression
    statistic: coefficient = 0.002, t(104) = 0.41
    p: 0.683
  - about: sleep fragmentation index
    test: multiple linear regression
    statistic: coefficient = 0.010, t(104) = 0.82
    p: 0.413
  - about: sleep fragmentation index by group
    test: multiple linear regression
    statistic: coefficient = 0.009, t(104) = 0.51
    p: 0.611
  data: with_inputs
  criterion: A claim of absence, judged on the paper's test, two linear regressions of the isolated proportion
    (P1 to P4) on group, the fragmentation measure (as in sleep-more-fragmented) and their product, one row
    per subject. Open details O1 to O3 and O9. Centring is not mentioned here, so the measures enter as they
    are; centred values are a variant. Reproduced when the four terms have p of at least 0.05; not
    reproduced when any is below. The coefficients are given either way.
- id: group-effect-beyond-fragmentation
  statement: Elderly adults have a higher isolated proportion than young adults when sleep fragmentation is
    taken into account, as awakenings or as the sleep fragmentation index.
  source: Results, Standard sleep analyses replicate known age-related changes, paragraph 3; Figure S3
  quote: "with elderly adults consistently exhibiting higher isolated SO proportions across the full range of
    fragmentation values ... (awakenings model: group = −0.273, t (104) = −4.43, P < 0.001"
  statistics:
  - about: group, awakenings model
    test: multiple linear regression
    statistic: t(104) = -4.43
    p: 0.001
    p_relation: "<"
  - about: group, sleep fragmentation index model
    test: multiple linear regression
    statistic: t(104) = -4.13
    p: 0.001
    p_relation: "<"
  data: with_inputs
  expected:
  - quantity: group coefficient, awakenings model
    value: -0.273
    tolerance: 0.062
  - quantity: group coefficient, sleep fragmentation index model
    value: -0.272
    tolerance: 0.066
  criterion: The two models of fragmentation-does-not-explain-isolated. Reproduced when both group
    coefficients are within tolerance (their standard errors) and negative with p < 0.05. Partially
    reproduced when they are negative with p < 0.05 in at least one model.
- id: isolated-consecutive-morphology
  statement: Isolated and consecutive SOs differ in waveform in both age groups. Consecutive SOs have larger
    peak-to-peak amplitudes and positive peaks, steeper slopes, shorter durations and higher frequencies.
  source: Supplementary Results, Morphological differences between isolated and consecutive SOs; Tables S13 and
    S14; Figure S4
  quote: This analysis shows that isolated and consecutive SOs differ in several morphological characteristics
    (e.g., amplitude, slope, and duration) ... these differences were consistent across young and elderly
    adults
  statistics:
  - about: peak-to-peak amplitude, positive peak, slope, duration and frequency, young (each)
    test: Wilcoxon signed-rank
    p: 0.001
    p_relation: "<"
  - about: negative peak, young
    test: Wilcoxon signed-rank
    statistic: W = 393
    p: 0.001
  - about: peak-to-peak amplitude, positive peak, slope and frequency, elderly (each)
    test: Wilcoxon signed-rank
    p: 0.001
    p_relation: "<"
  - about: duration, elderly
    test: Wilcoxon signed-rank
    statistic: W = 192
    p: 0.001
  - about: negative peak, elderly
    test: Wilcoxon signed-rank
    statistic: W = 372
    p: 0.154
  data: with_inputs
  expected:
  - quantity: peak-to-peak amplitude, consecutive minus isolated, young
    value: 12.5
    tolerance: 1.6
    unit: uV
  - quantity: peak-to-peak amplitude, consecutive minus isolated, elderly
    value: 14.9
    tolerance: 2.5
    unit: uV
  criterion: P1 to P4; YASA's features averaged per subject and SO type, compared within subjects that have both
    types by the Wilcoxon signed-rank test, in each group (Tables S13 and S14). Open details O1 to O3 and
    O11. Reproduced when both differences are within tolerance and the five features of the statement have p
    < 0.05 in the stated direction in both groups. Partially reproduced when amplitude, slope and duration do
    in at least one group.
E
sed -i 's/ in Table-free stage 2 results needs/ in stage 2, Supplementary Results, needs/' claims/capurro-2026.yaml
python tools/claims_check.py claims/capurro-2026.yaml paper/10.1093-pnasnexus-pgag108.txt $TMPDIR/supp.txt; grep -n '—\|rather' claims/capurro-2026.yaml; awk 'length>120' claims/capurro-2026.yaml | head
python - <<'E'
import yaml,collections
d=yaml.safe_load(open('claims/capurro-2026.yaml'))['claims']
print(len(d),{k:sum(k in c for c in d) for k in('quote','statistics','criterion','expected','inferred')},collections.Counter(c.get('data','dataset') for c in d))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/s/fix.py <<'E'
import re
p='claims/capurro-2026.yaml'; t=open(p).read()
def q(m):
    b=m.group(2)
    if not re.search(r'dataset [123]:(?=\S)',b): return m.group(0)
    b=re.sub(r'(dataset [123]):(?=\S)',r'\1: ',b)
    assert '"' not in b
    return m.group(1)+'"'+b+'"\n'
t=re.sub(r'(  quote: )(?!")((?:.*\n)(?:    .*\n)*)',lambda m:q(re.match(r'(  quote: )([\s\S]*?)\n$',m.group(0))) if re.search(r'dataset [123]:\S',m.group(0)) else m.group(0),t)
def rows(rs):
    o=''
    for l,b,z,pv,lt in rs:
        o+=f"  - about: trains of length {l}\n    test: Dirichlet regression\n    statistic: β1 = {b}, z = {z}\n    p: {pv}\n"+('    p_relation: "<"\n' if lt else '')
    return o
def ins(anchor,rs):
    global t
    a=f"  - about: trains of length 7\n    test: Dirichlet regression\n    statistic: {anchor}\n"
    assert t.count(a)==1; t=t.replace(a,rows(rs)+a)
ins('β1 = 0.706, z = 2.37',[(4,'1.496','5.59','0.001',1),(5,'1.396','4.98','0.001',1),(6,'0.904','3.09','0.002',0)])
ins('β1 = 0.688, z = 2.11',[(4,'1.750','6.21','0.001',1),(5,'1.088','3.59','0.001',1),(6,'1.132','3.60','0.001',1)])
open(p,'w').write(t)
E
python $TMPDIR/s/fix.py; grep -n 'dataset [123]:' claims/capurro-2026.yaml
python tools/claims_check.py claims/capurro-2026.yaml paper/10.1093-pnasnexus-pgag108.txt $TMPDIR/supp.txt
python tools/claims_check.py claims/capurro-2026.yaml paper/10.1093-pnasnexus-pgag108.txt | cut -d' ' -f1-3 | sort | uniq -c
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/capurro-2026.yaml'))['claims']; ids={c['id'] for c in d}
print(len(ids),[x for c in d for x in c.get('depends_on',[]) if x not in ids])
E
grep -n -A2 'O7 ISOI' claims/capurro-2026.yaml; git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/capurro-2026.yaml` with 55 claims. It validates, and all 55 quotes and 115 statistical values are found when the checker gets both the main text and the supplement's text.

**Checker problem to know about:** run on the main `.txt` alone, the checker reports 35 quotes and 29 values as not found. Those come from the supplement, which is only a PDF in `paper/`. The file's opening comment says how to extract its text; putting a supplement `.txt` in the paper store would fix it.

**Text read**
- **Main text:** the version of record from PubMed Central (PMC13091574), with Results, legends and Methods.
- **Supplement:** all 26 pages, with Figures S1 to S4 and Tables S1 to S15.
- **Code:** the paper links no analysis code. I read YASA 0.6.5, the slow-oscillation (SO) detector it names, but the paper does not say which version it used.

**Claims**

| | Count |
|---|---|
| With a quote | 55 |
| With a criterion | 55 |
| With statistics | 46 |
| With expected values | 39 |
| Testable on sleep-edfx alone (dataset 3) | 6 |
| Pooled over all three datasets (`with_inputs`) | 41 |
| On dataset 1 or 2 only (`elsewhere`) | 8 |

**Details the paper leaves open, with the readings named**
- **O1, night used:** second or first. The second is best supported: the paper uses SC452, whose first night was lost, and omits SC413, whose second was.
- **O2, end of night:** last sleep epoch of the main sleep period, or end of scoring.
- **O3, artifacts:** they were removed by eye with no list or rule, so this cannot be repeated. The only reading is no extra exclusion.
- **O4, beta regression:** one or two rows per subject, or a per-dataset intercept for pooled data. How proportions of 0 and 1 were handled is also open.
- **O5, longest train:** longest observed, or cut at the table's last length.
- **O6, intervals across breaks in sleep:** counted or not.
- **O7, interval histogram and log-normal fit:** averaged per subject or pooled; location fixed or free.
- **O8, epoch analysis:** SOs classified over the whole night or within the epoch; averaged over epochs or subjects.
- **O9, total sleep time:** time asleep, or sleep onset to final awakening. Table S9's sums support the second.
- **O10, randomization:** 10 repeats pooled, or one repeat. How the 0.5 s minimum interval was enforced is also open.
- **O11, slope:** YASA's formula or the Fig. 5 legend's. Table S12 fits YASA's.
- **Channel, datasets 1 and 2:** C3 or C4.

**Missing from the paper**
- There is no repository identifier for the dataset 1 young recordings, so all 41 pooled claims and 4 dataset 1 claims depend on finding them.
- There is no main-article PDF, so I took Figures 2 to 4 from their legends and the Results.
- The stored text has an empty reference list; I read the references I needed from Europe PMC.

**Inconsistencies in the paper, noted in the file**
- The log-normal values for the randomized data are identical to those for the observed data, so I did not use them as expected values.
- The text says trains of length 2 and 3 differ after randomization; Table S3 shows 3 and 4.
- Table S1 (length 7) and the dataset 1 regression print p-values that do not match their test statistics.
- The dataset 1 density coefficient (0.65) is about ten times the other datasets' and may be a misprint.

The partial-reproduction grades are my own rules, not the paper's, and the file says so.

## End of run

21 turns, 7 minutes, $2.52 at API prices, result: success.
