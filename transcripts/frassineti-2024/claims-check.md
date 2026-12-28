# frassineti-2024 · claims-check · run 52154238099

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims docs; wc paper/*.txt; for t in paper/*.txt; do python tools/claims_check.py claims/frassineti-2024.yaml $t; done; cat claims/frassineti-2024.yaml
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4ddcd02b-e0c3-4665-9ac4-9d666d278957/tool-results/bpso30foz.txt

Preview (first 2KB):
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
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; for t in paper/*.txt; do echo "== $t"; python tools/claims_check.py claims/frassineti-2024.yaml $t; done; wc claims/frassineti-2024.yaml; grep -n -i 'reader' docs/protocol.md | head -60
```

**Agent calls Read**

```json
{
 "file_path": "claims/frassineti-2024.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Frassineti, Catrambone, Lanata & Valenza (2024), Network Neuroscience volume 8(2), from page 541,
2	# on PhysioNet siena-scalp-eeg.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
4	# protocol as stated in docs/protocol.md. The dataset's data and files were not looked at.
5	#
6	# Text read: the version of record as served by PubMed Central (PMC11168720, JATS flattened), main
7	# text and Methods, and the supplement PDF (netn-8-2-541-s001, Figures S1 to S4). The main PDF was
8	# not supplied; the images of Figures 1 to 3 were read from the Europe PMC package of the article.
9	#
10	# Data the paper used: the Siena Scalp EEG Database, 14 subjects (9 male, 5 female, 20 to 71 years),
11	# simultaneous EEG and ECG at 512 Hz, 128 hours in all, 47 seizures labelled by clinicians with
12	# onset and offset; focal left temporal (9 subjects), focal right temporal (4) and focal to
13	# bilateral tonic-clonic (1). 29 EEG channels: Fp1, F3, C3, P3, O1, F7, T3, T5, Fc1, Fc5, Cp1, Cp5,
14	# F9, Fz, Cz, Pz, Fp2, F4, C4, P4, O2, F8, T4, T6, Fc2, Fc6, Cp2, Cp6, F10. Subject PN10 lacks Fc1,
15	# Fc5, Cp1, Cp5, F9, Fc2, Fc6, Cp2, Cp6 and F10 (19 channels used). PN12 was excluded for too little
16	# preictal and postictal data, leaving 38 seizures from 13 subjects. The paper does not list them.
17	#
18	# Code: the paper links github.com/CatramboneVincenzo/Brain-Heart-Interaction-Indices, which returned
19	# 404 on 2026-12-27. The same author's Brain-Heart-Interaction-Indexes describes itself as the 2019
20	# model the paper cites, and was read in its place, at two commits.
[... 529 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 160
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +24501 paper/*.txt | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pdftotext -layout paper/*.pdf - | head -150; pdfinfo paper/*.pdf | grep Pages; mkdir -p $TMPDIR/s; pdftoppm -r 90 -png paper/*.pdf $TMPDIR/s/p; ls $TMPDIR/s; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "
import importlib
for m in ['fitz','pypdf','PyPDF2','pdfplumber','pypdfium2','PIL','numpy']:
    try: importlib.import_module(m); print(m,'ok')
    except Exception as e: print(m,e)"; which mutool gs convert qpdf uv pip; ls tools; git status --short | head
```

```
fitz No module named 'fitz'
pypdf No module named 'pypdf'
PyPDF2 No module named 'PyPDF2'
pdfplumber No module named 'pdfplumber'
pypdfium2 No module named 'pypdfium2'
PIL No module named 'PIL'
numpy No module named 'numpy'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/fig $TMPDIR/code; cd $TMPDIR/fig; curl -sSL -m 120 -o pkg.zip "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11168720/supplementaryFiles?includeInlineImage=true"; ls -la; unzip -l pkg.zip; cd ../code; for r in Brain-Heart-Interaction-Indices Brain-Heart-Interaction-Indexes; do curl -s -o /dev/null -w "$r %{http_code}\n" https://github.com/CatramboneVincenzo/$r; done; git clone -q https://github.com/CatramboneVincenzo/Brain-Heart-Interaction-Indexes r && git -C r log --format='%h %ad %s' --date=short | head -30; ls r
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; (uv venv -q v && uv pip install -q -p v/bin/python pypdfium2 pillow && v/bin/python -I -c "
import pypdfium2 as p,sys
d=p.PdfDocument(sys.argv[1]);print(len(d))
for i in range(len(d)):
    print('---',i,d[i].get_textpage().get_text_range()[:2500]); d[i].render(scale=1.6).to_pil().save(f's/{i}.png')
" paper/*.pdf) 2>&1 &
cd $TMPDIR/fig
curl -sSL -m 55 -o a.zip "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11168720/supplementaryFiles?includeInlineImage=true" 2>&1 &
curl -sSL -m 50 "https://pmc.ncbi.nlm.nih.gov/articles/PMC11168720/" -A "Mozilla/5.0" -o pmc.html 2>&1 &
wait; ls -la; grep -o 'https://cdn[^" ]*\(jpg\|png\)' pmc.html | sort -u; ls ../s
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; git show f538e7a:BHImodel.m; git show f538e7a:README.md | head -60; echo =======; cat SDGM_LFHF.m; echo ======; head -150 BHImodel_wT.m
```

Result: the fetched text is not kept.

```
function [HeartToBrain, BrainToLF, BrainToHF, HeartToBrain_sigma, HeartToBrain_mc]...
    = BHImodel(TFR_EEG, TFR_HRV, FS, RR, win_RR, window)
% This function quantifies directional Brain-Heart Interplay (BHI) 
% through the model proposed by Catrambone et al.(2019) [1].

% INPUT variables:
% TFR_EEG = Time course of EEG power spectral density (PSD). This must be a matrix (Dimension: Channels X time)
%           samples. Each series in each row should be filtered in the desired frequency band of
%           interest (psi)
% TFR_HRV = Time course of HRV PSD (Dimension: 1 X time). This should be filtered in the
% desired frequency band of interest (phi: e.g., LF or HF band)
% FS      = Sampling Frequency of the two TFRs
% RR      = HRV series (expressed in seconds)
% win_RR  = windows length (expressed in seconds) in which the heartbeat generation model (IPFM) is
% reconstructed (default = 15s)
% window  = windows length (in seconds) in which the parameters are
% calculated (default: window*FS >= 15 )

% OUTPUT variables:
% - HeartToBrain = Functional coupling index (c_rrTOeeg(T)) from 
[... 478 more lines not kept]
```

**Agent**

The mechanical check passes, and the code details in the shared criterion match the repository. Next I'm checking the figure-based statements against the figures themselves.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; unzip -oq a.zip -d x; find x -type f | xargs ls -la; ../v/bin/python -I -c "
from PIL import Image
import glob
for f in sorted(glob.glob('x/**/*g00*.jpg',recursive=True)):
    im=Image.open(f);print(f,im.size)
    im=im.convert('RGB');im.thumbnail((1500,1500));im.save(f.split('/')[-1][:-4]+'.png')
"; ls *.png
```

```
-rw-r--r-- 1 runner runner   14611 Dec 27 18:57 x/netn-8-2-541-g001.gif
-rw-r--r-- 1 runner runner  157749 Dec 27 18:57 x/netn-8-2-541-g001.jpg
-rw-r--r-- 1 runner runner   12401 Dec 27 18:57 x/netn-8-2-541-g002.gif
-rw-r--r-- 1 runner runner  118635 Dec 27 18:57 x/netn-8-2-541-g002.jpg
-rw-r--r-- 1 runner runner   16097 Dec 27 18:57 x/netn-8-2-541-g003.gif
-rw-r--r-- 1 runner runner  135288 Dec 27 18:57 x/netn-8-2-541-g003.jpg
-rw-r--r-- 1 runner runner 1461115 Dec 27 18:57 x/netn-8-2-541-s001.pdf
x/netn-8-2-541-g001.jpg (800, 552)
x/netn-8-2-541-g002.jpg (800, 459)
x/netn-8-2-541-g003.jpg (800, 337)
netn-8-2-541-g001.png
netn-8-2-541-g002.png
netn-8-2-541-g003.png
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/1.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; ../v/bin/python -I -c "
from PIL import Image
for i in (1,2,3):
    im=Image.open(f'x/netn-8-2-541-g00{i}.jpg').convert('RGB'); im=im.resize((im.width*2,im.height*2),3); im.save(f'big{i}.png')
import pypdfium2 as p
d=p.PdfDocument('x/netn-8-2-541-s001.pdf'); d[2].render(scale=2.5).to_pil().save('s2.png')
"
```

**Agent calls Bash**

```bash
sleep 2; ls -la $TMPDIR/fig/*.png
```

```
Shell cwd was reset to
```

```
-rw-r--r-- 1 runner runner 1199905 Dec 27 18:57 /tmp/claude-1001/fig/big1.png
-rw-r--r-- 1 runner runner  773011 Dec 27 18:57 /tmp/claude-1001/fig/big2.png
-rw-r--r-- 1 runner runner  987477 Dec 27 18:57 /tmp/claude-1001/fig/big3.png
-rw-r--r-- 1 runner runner  400877 Dec 27 18:57 /tmp/claude-1001/fig/netn-8-2-541-g001.png
-rw-r--r-- 1 runner runner  256246 Dec 27 18:57 /tmp/claude-1001/fig/netn-8-2-541-g002.png
-rw-r--r-- 1 runner runner  328764 Dec 27 18:57 /tmp/claude-1001/fig/netn-8-2-541-g003.png
-rw-r--r-- 1 runner runner 2489229 Dec 27 18:57 /tmp/claude-1001/fig/s2.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/big1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/big2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/big3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s2.png"
}
```

Result: no output.

## Prompt

[Image: original 1489x2105, displayed at 1415x2000. Multiply coordinates by 1.05 to map to original image.]

**Agent calls Bash**

```bash
grep -o '4\.07.\{0,200\}' $TMPDIR/fig/pmc.html | head -3; grep -n -A12 '^  checks\|^checks' claims/ammann-2025.yaml claims/bech-2026.yaml claims/adams-2017.yaml | head -60; grep -n 'elsewhere\|with_labels' tools/claims_check.py | head; grep -n "checks" tools/claims_check.py
```

```
4.07<em>e</em>; five minimum detected).</p>
4.07<em>e</em>; five minimum detected).</p></figcaption></figure><p>Specifically, looking at the HtB interplay (lower two rows in <a href="#F1" class="usa-link">Figure 1</a>), the HRV-LF component exhibit
claims/ammann-2025.yaml:1076:checks:
claims/ammann-2025.yaml-1077-- date: 2026-12-27
claims/ammann-2025.yaml-1078-  kind: agent
claims/ammann-2025.yaml-1079-  model: claude-opus-5-6
claims/ammann-2025.yaml-1080-  ready: true
claims/ammann-2025.yaml-1081-  changes:
claims/ammann-2025.yaml-1082-  - Table S2 was read again from its picture in s003.docx. Every p-value, interval and Bayes factor recorded from it agrees; the checker's "VALUE NOT FOUND" lines are these values. The printed Bayes factors were recomputed from the printed t, z, r, tau and n to test the recipes in the header.
claims/ammann-2025.yaml-1083-  - Header [C]. It gave a uniform prior from -1 to 1 for Kendall's tau as well as for Pearson's r. Data S1 says only "default flat priors", and the printed Kendall values fit the JASP default (the prior a uniform Pearson correlation implies for tau) and not a uniform prior on tau. Corrected, since it moves values near a threshold, such as the controls' 9.86.
claims/ammann-2025.yaml-1084-  - Header [M]. It cited Data S1 for measuring ICF and SICF as SICI is and for pooling SICF over three intervals. Data S1 does not say so; it is now marked as a reading that rests on the pooling rule in Methods, Data Analysis.
claims/ammann-2025.yaml-1085-  - Header, data the paper used. Added that in SICF the conditioning stimulus follows the test stimulus (Data S1, Transcranial magnetic stimulation), because the MEP window is timed from the test stimulus.
claims/ammann-2025.yaml-1086-  - Header, disagreements inside the paper. Added (6) the RMT Bayes factor marked one-tailed with a two-tailed value, (7) the exchanged pair in the direct effect without the outlier, (8) three wordings of the evidence in levodopa-naive patients.
claims/
[... 30 more lines not kept]
```

**Agent**

The figures support most of the statements. One problem so far: the δ→HF map in Figure 1 seems to show the C row as not significant. I'm zooming in on that, and checking the last code details.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; ../v/bin/python -I -c "
from PIL import Image
im=Image.open('x/netn-8-2-541-g001.jpg').convert('RGB').crop((128,140,400,270)); im.resize((im.width*5,im.height*5),3).save('z.png')"; cat ../code/r/BHI_InsideModel.m
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/z.png"
}
```

```
function [HToB, BToLF, BToHF, HToB_sigma, HToB_mc, time_bhi] = BHI_InsideModel(TFR_ch, TFR_rr, CPr, CSr, window, time_tfr, TV)

Nt = length(TFR_ch);
Cs1 = 0; % .25; 
Cp1 = 0; 

if TV

for i = 1:min([length(CPr),Nt-window, length(TFR_rr)-window])
    
%% EEG parameter estimation, during the first period in which the RR model connot be calculated
    arx_data = iddata(TFR_ch(i:i+window)', TFR_rr(i:i+window)',1);                      % iddata-format is necessary for the arx function
    model_eegP = arx(arx_data,[1 1 1]);                                                 % here the model is estimated
    HToB_sigma(i) = sqrt(model_eegP.NoiseVariance); HToB_mc(i) = -model_eegP.A(2);      % the parameters are extracted
    HToB(i) = model_eegP.B(2);
    time_HToB(i) = time_tfr(window/2+i);
    medianTime_P_eeg(1,i) = median(TFR_ch(i:i+window));     % this operation is needed for the following RR-model

    try        % Brain to HF
        BToHF(i) = (CPr(i)-Cp1)./medianTime_P_eeg(i);
[... 39 more lines not kept]
```

Result: no output.

**Agent**

Confirmed: C3, Cz and C4 are white in the paper's own δ→HF map, so the claim's narrow central reading can't reproduce it. Applying the corrections now.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
import re
f='claims/frassineti-2024.yaml'; s=open(f).read()
def block(i):
    a=s.index('- id: '+i+'\n'); b=s.find('\n- id: ',a); return a,(len(s) if b<0 else b+1)
def sub(i,old,new):
    global s
    a,b=block(i); t=s[a:b]
    pat=r'\s+'.join(map(re.escape,old.split()))
    assert len(re.findall(pat,t))==1,(i,old)
    s=s[:a]+re.sub(pat,lambda m:new,t)+s[b:]
def nostats(i):
    global s
    a,b=block(i); t=s[a:b]
    t2=re.sub(r'  statistics:\n(?:  - .*\n|    .*\n)+(?=  criterion:)','',t); assert t2!=t,i
    s=s[:a]+t2+s[b:]
for i in ['fig1-htb-lf-minimum-p','fig1-htb-hf-less-spread','fig1-htb-more-than-bth','fig1-right-lateralization','figs1-short-windows-weaker','figs1-direction-consistent']: nostats(i)
sub('fig1-htb-lf-minimum-p','Uses the uncorrected channel p values, as the colour scale of Figure 1 does.',
'''Uses the channel p values of
    the Wilcoxon test. The paper does not say whether the p values it plots are corrected; the
    uncorrected ones are used, since neither reading of the cluster correction gives a channel a
    new p value.''')
sub('fig1-bth-hf-central','''By electrode name they are read narrowly as C3, Cz and C4, or broadly with Fc1, Fc2, Fc5, Fc6, Cp1, Cp2, Cp5 and Cp6 added.''',
'''By electrode name they are read
    broadly as C3, Cz, C4, Fc1, Fc2, Fc5, Fc6, Cp1, Cp2, Cp5 and Cp6, and this list decides. The
    narrow list C3, Cz and C4 is shown as a variant only, since in the delta to HF map of
    Figure 1 these three electrodes are white (not significant) while the Fc and Cp electrodes
    around them are red, so it cannot be what the paper calls central.''')
sub('figs1-direction-consistent','Both are shown.','''Both are shown. If they
    differ, (b) is adopted as an assumption, since the paper's own 3-min and 1-min maps
    contradict (a).''')
sub('fig3-lf-delta-time-course','(3) No rebound, read as neither minute +1 nor +2 being above the preictal mean.',
'''(3) No rebound, with a rebound defined as in fig3-theta-hf-time-course, the
    claim the text contrasts it with. It is present when minute +2 is above minute +1 and above
    each of minutes +3 to +5.''')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-27
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Read for this check were the full text, the supplement PDF with its figures, Figures 1 to 3 from the Europe PMC package, and the model code at f538e7a and 99069a5. The header and the shared criterion agree with them.
  - fig1-htb-lf-minimum-p. Statistics removed, since the entry recorded the 0.01 threshold and not a result. The criterion said the colour scale of Figure 1 uses uncorrected p values; the paper does not say so, and it is now stated as an open detail.
  - fig1-htb-hf-less-spread, fig1-htb-more-than-bth, fig1-right-lateralization, figs1-short-windows-weaker, figs1-direction-consistent. Statistics removed. These findings compare counts or patterns of significant channels, which the paper does not test; p < 0.01 only selects the channels counted (protocol, Reader, step 3).
  - fig1-bth-hf-central. The narrow list C3, Cz and C4 no longer decides and is a variant. In the paper's own delta to HF map these three are not significant, so that reading would fail on the published result.
  - fig3-lf-delta-time-course. Part (3) called a rebound only a value above the preictal mean, a definition under which the theta to HF rebound the paper describes would not count (Figure 3, first row, minute +2 is below the preictal minutes). It now uses the definition of fig3-theta-hf-time-course.
  - figs1-direction-consistent. Added which reading is adopted if the two differ, (b), because Figure S1b and S1d show more brain-to-heart than heart-to-brain channels.
  - Not settled. The minimum p value is garbled in the text ("4.07 e ; five minimum detected"), and 4.07e-5 is the likely reading. The main PDF was not supplied to confirm it.
  - Not settled. The code link in the paper returns 404, so the model version, the value taken per window, the cluster procedure and the 38 seizures used stay open, with their readings in fig1-htb-lf-widespread.
  - Not settled. The paper does not say how the 28 and 25 events of Figures S3 and S4 were counted, nor where the far window sits around the 1 hour mark; the readings are in those claims.
  - Not settled. The bars for "most", "almost all", "limited" and "several", and the electrode lists of the regions, are readings of the text and maps, since the paper gives no counts or lists.
'''
open(f,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/frassineti-2024.yaml paper/*.txt; git diff --stat; git diff | grep '^[+-]' | head -150; grep -nE '—|\brather\b' claims/frassineti-2024.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker result:** `claims/frassineti-2024.yaml: 26 claims, 25 quotes, 15 statistical values, 0 problems`. Before my edits it recorded 21 statistical values, also with 0 problems.

I checked the file against the full text, the supplement (text and figures), the images of Figures 1 to 3, and the model code at the two cited commits.

**Changes, by claim**
- **`fig1-bth-hf-central`**: the narrow central list (C3, Cz, C4) is now only a variant, and the broad list decides. In the paper's own δ → HF map those three electrodes are not significant, so the narrow reading would have failed on the published result.
- **`fig3-lf-delta-time-course`**: "no rebound" was defined so loosely that the θ → HF rebound the paper describes would not have counted as one. It now uses the definition in `fig3-theta-hf-time-course`.
- **`fig1-htb-lf-minimum-p`**:
  - The statistics entry held the 0.01 threshold, not a result, so I removed it.
  - The criterion said Figure 1's colours show uncorrected p values. The paper does not say this, so it is now named as open.
- **`figs1-direction-consistent`**: it now says which reading applies if the two differ. That is (b), preictal above postictal at every length, because the paper's own 3-min and 1-min maps contradict (a).
- **Statistics removed from five claims**: `fig1-htb-hf-less-spread`, `fig1-htb-more-than-bth`, `fig1-right-lateralization`, `figs1-short-windows-weaker` and `figs1-direction-consistent`. They compare counts or patterns of significant channels, which the paper does not test; p < 0.01 only selects the channels.

No claims were added and no ids changed. The paper's main findings are all covered, and no claim comes from outside the paper.

**What remains open** (recorded under `checks`)
- The minimum p value is garbled in the text; 4.07e-5 is the likely reading. The main PDF was not supplied to confirm it.
- The paper's code link returns 404. The model version, the value taken per window, the cluster procedure and the list of 38 seizures therefore stay open, with their readings named.
- The paper does not say how the 28 and 25 events in Figures S3 and S4 were counted, or exactly where the "1 hour before" window sits.
- The bars for "most", "almost all", "limited" and "several", and the electrode lists for regions, are readings of the text and maps.

**Ready:** yes, `ready: true`. Nothing was committed or pushed.

## End of run

29 turns, 5 minutes, $1.15 at API prices, result: success.
