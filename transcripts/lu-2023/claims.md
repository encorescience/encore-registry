# lu-2023 · claims · run 52920340694

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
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
ls -la paper; ls claims | grep -i -E "lu-|002718"; wc paper/*; grep -n "^#" docs/protocol.md; awk '/^## .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 45000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.isci.2023.108501.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.isci.2023.108501.supp-mmc1.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls papers/datasets | grep -i lu-; cat papers/datasets/lu-2023.yaml; ls claims | wc -l; which pdftotext; head -40 claims/lu-2019.yaml
```

```
lu-2019.yaml
lu-2023.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1016/j.isci.2023.108501
title: Bridging the gap between EEG and DCNNs reveals a fatigue mechanism of facial repetition suppression
datasets:
- archive: openneuro
  id: ds002718
  relation: primary
751
# Claims for "Music Reduces Pain Unpleasantness: Evidence from an EEG Study", Journal of Pain
# Research 2019;12, doi:10.2147/jpr.s212080, tested on OPENNEURO:ds005284.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The full text as served by Europe PMC (PMC6916681, open access JATS, flattened):
# main text, Materials and Methods, Results, Tables 1 and 2, figure legends, Discussion. No PDF was
# supplied. Figures 1 to 4 were read as images from the Europe PMC file bundle of the same article.
# The supplement (Supplementary Tables 1 and 2, Supplementary Figure 1) was not supplied and is not
[... 31 more lines not kept]
```

**Agent**

Full text, Methods and supplement are present. Next, the paper's code on OSF.

**Agent calls Bash**

```bash
curl -sS -m 60 "https://api.osf.io/v2/nodes/unhzm/" | head -c 1500; echo; curl -sS -m 60 "https://api.osf.io/v2/nodes/unhzm/files/osfstorage/?page[size]=100" -g | python3 -c "
import json,sys
for f in json.load(sys.stdin)['data']:
  a=f['attributes'];print(a['kind'],a['materialized_path'],a['size'],a['date_modified'],f['links'].get('download'),f['relationships'].get('files',{}).get('links',{}).get('related',{}).get('href'))"
```

Result: the fetched text is not kept.

**Agent**

EEGdata.zip holds the EEG data themselves, so I'm leaving it alone. From the other archives I'll extract only the scripts and notes.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/osf && cd $TMPDIR/osf && for p in vhswj:analysis_info.md kbxeq:dcnn-model.zip acjxb:eeg.zip t73cb:eeg-dcnn.zip 8as4h:eeg-model.zip ha92u:models.zip wd23q:plot.zip 8rtue:pre.zip spb5x:stimuli.zip wh3cb:figures.zip; do curl -sSL -m 600 -o ${p#*:} https://osf.io/download/${p%%:*}/; done; ls -la; cat analysis_info.md; for z in *.zip; do echo "== $z"; unzip -l $z | grep -v -i -E "\.(bmp|jpg)$|__MACOSX" | head -60; done
```

Result: the fetched text is not kept.

**Agent**

The `dcnn/` folder that `analysis_info.md` lists is not deposited. Extracting only `.py` files; I'll skip `ntrials_info.txt`, which describes the data.

**Agent calls Bash**

```bash
cd $TMPDIR/osf; mkdir code; for z in eeg eeg-dcnn eeg-model plot pre dcnn-model; do unzip -q -o $z.zip '*.py' -d code; done; cd code; find . -name '*.py' | xargs wc -l; for f in pre/*.py eeg/*.py eeg-dcnn/*.py; do echo "=== $f"; cat $f; done
```

```
12 ./plot/dcnn/plot_rdm_1350.py
   37 ./plot/dcnn/activation_demo/plot_activations_standard.py
   39 ./plot/dcnn/activation_demo/plot_activations_sharpening.py
   40 ./plot/dcnn/activation_demo/plot_activations_fatigue.py
   56 ./plot/dcnn/plot_similarities_3faces.py
    6 ./plot/dcnn/plot_rdm.py
   65 ./plot/dcnn/plot_decoding_acc_3faces.py
   47 ./plot/dcnn/plot_tsne.py
   18 ./plot/dcnn/plot_rdm_corrs.py
    9 ./plot/model/dcnn/plot_model_rdms.py
    9 ./plot/model/eeg/plot_model_rdms.py
   13 ./plot/eeg/add_border.py
   20 ./plot/eeg/decoding/plot_ct_accs.py
  109 ./plot/eeg/decoding/plot_tbt_accs_3curves_nel.py
  105 ./plot/eeg/decoding/plot_tbt_accs_3curves_fus.py
   15 ./plot/eeg/plot_rdm_demo.py
   47 ./plot/eeg/plot_mds.py
   10 ./plot/eeg/plot_rdm.py
   37 ./plot/dcnn-model/plot_corrs.py
   22 ./plot/eeg-model/plot_ct_corrs.py
[... 524 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf/code; for f in $(find plot/eeg plot/eeg-dcnn plot/dcnn/activation_demo plot/dcnn/plot_rdm_1350.py -name '*.py'); do echo "=== $f"; cat $f; done | head -c 28000
```

```
=== plot/eeg/add_border.py
from PIL import Image

img_path = "demo_stimuli/"
imgs = ["f.bmp", "f.bmp", "f.bmp", "u.bmp", "u.bmp", "u.bmp", "s.bmp", "s.bmp", "s.bmp"]
colors = ["#FF0000", "#FF6347", "#FFA07A", "#2E8B57", "#32CD32", "#98FB98", "#0000FF", "#6495ED", "#87CEFA"]
newimgs = ["fn", "fe", "fl", "un", "ue", "ul", "sn", "se", "sl"]

for i in range(9):
    current_img = Image.open(img_path + imgs[i])
    x, y = current_img.size
    print(x, y)
    new_pic = Image.new('RGB', (x + 18, y + 18), color=colors[i])
    new_pic.paste(current_img, (9, 9))
    new_pic.save(img_path + newimgs[i] + ".jpg")=== plot/eeg/decoding/plot_ct_accs.py
import numpy as np
import h5py

from neurora.rsa_plot import plot_ct_decoding_acc
49
[... 681 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf/code; cat plot/dcnn/activation_demo/plot_activations_{fatigue,sharpening}.py plot/dcnn/plot_rdm_1350.py; tail -n +8 plot/eeg-dcnn/plot_corrs_valid_sharpening_hotmap.py | head -45; mkdir -p $TMPDIR/nr && cd $TMPDIR/nr && curl -sS -m 60 https://pypi.org/pypi/neurora/json | python3 -c "
import json,sys;d=json.load(sys.stdin)
for v,r in d['releases'].items(): print(v,[ (x['packagetype'],x['upload_time'][:10],x['url']) for x in r])" | tail -12
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/fig && cd $TMPDIR/fig && curl -sSL -m 300 -o s.zip "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10711494/supplementaryFiles?includeInlineImage=true"; file s.zip; unzip -o -q s.zip; ls -la
```

Result: the fetched text is not kept.

**Agent**

The decoding outputs date from June 2022, so I'll read NeuroRA 1.1.6.4 for the defaults the code relies on, and try to get the main figures at the same time.

**Agent calls Bash**

```bash
cd $TMPDIR/nr && curl -sSL -m 60 -o n.whl https://files.pythonhosted.org/packages/19/23/5baebec4ea9d4c7623b6f2207ee51fabec1ee96c995d5d9d0e5644de4f38/neurora-1.1.6.4-py3-none-any.whl && unzip -q -o n.whl -d w && python3 -I - w/neurora <<'E'
import ast,sys,re
want={'decoding.py':['ct_decoding_holdout'],'stuff.py':['clusterbased_permutation_1d_1samp_1sided','clusterbased_permutation_2d_1samp_1sided','clusterbased_permutation_2d_1samp_2sided'],'corr_cal_by_rdm.py':['rdms_corr'],'ctcorr_cal.py':['ctsim_ctrdms_cal'],'rsa_plot.py':['plot_ct_decoding_acc']}
for f,ns in want.items():
    s=open(sys.argv[1]+'/'+f).read()
    for n in ast.parse(s).body:
        if isinstance(n,ast.FunctionDef) and n.name in ns:
            t=ast.get_source_segment(s,n)
            t=re.sub(r'"""[\s\S]*?"""','',t,count=1)
            print('#####',f); print(t[:7500])
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/fig && cat s.zip; echo; (curl -sSL -m 40 "https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id=PMC10711494" | head -c 600) & (curl -sSL -m 40 -A "Mozilla/5.0" "https://pmc.ncbi.nlm.nih.gov/articles/PMC10711494/" | grep -o 'https://cdn.ncbi[^"]*\.jpg' | sort -u | head) & wait
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/fig && for u in 5411f630db9e/gr2 3b58774d6fe1/gr4 f20183fe6ffd/gr1; do curl -sSL -m 60 -A "Mozilla/5.0" -O https://cdn.ncbi.nlm.nih.gov/pmc/blobs/6f4f/10711494/$u.jpg & done; wait; file *.jpg; pwd; grep -v '^\s*$' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b586ced3-231a-4a99-9f13-deccf3a33253/tool-results/bidh9i61p.txt | awk '/for i in range\(iter\)/{p=1} p' | head -420 | cut -c1-150
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/nr/w/neurora && F=$(awk '/^def ct_decoding_holdout/{p=1} /^def /&&!/ct_decoding_holdout/{p=0} p' decoding.py); echo "$F" | grep -v '^\s*$' | tail -45; echo "$F" | grep -n -A3 "smooth"|head -20; awk '/^def plot_ct_decoding_acc/{p=1} /^def /&&!/plot_ct_decoding_acc/{p=0} p' rsa_plot.py | grep -v '^\s*$' | sed -n '55,130p'; awk '/^def ctrdm_correlation_spearman/{p=1;print;next} /^def /{p=0} p' rdm_corr.py ctcorr_cal.py | grep -v '^\s*$' | head -60; awk '/^def plot_tbyt_diff_decoding_acc/{p=1;print;next} /^def /{p=0} p' rsa_plot.py | grep -n -E "clusterb|smooth|average|iter"
```

```
svm = SVC(kernel='linear', tol=1e-4, probability=False)
                        svm.fit(x_train, y_train)
                        subacc[i, t, t] = svm.score(scaler.transform(x_test), y_test)
                        for tt in range(newnts - 1):
                            if tt < t:
                                xtt = x[:, :, tt]
                                x_train, x_testt, y_train, y_test = train_test_split(xtt, y, test_size=test_size,
                                                                                     random_state=state)
                                subacc[i, t, tt] = svm.score(scaler.transform(x_testt), y_test)
                            if tt >= t:
                                xtt = x[:, :, tt + 1]
                                x_train, x_testt, y_train, y_test = train_test_split(xtt, y, test_size=test_size,
                                                                                     random_state=state)
                                subacc[i, t, tt + 1] = svm.score(scaler.transform(x_testt), y_test)
                    if normalization is False:
                        state = np.random.randint(0, 100)
                        xt = x[:, :, t]
                        x_train, x_test, y_train, y_test = train_test_split(xt, y, test_size=test_size,
                                                                            random_state=state)
                        svm = SVC(kernel='linear', tol=1e-4, probability=False)
[... 130 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/gr2.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/gr4.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/gr1.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
curl -sS -m 40 -H 'Content-Type: application/json' https://openneuro.org/crn/graphql -d '{"query":"{dataset(id:\"ds002718\"){name latestSnapshot{tag description{Name DatasetDOI Authors}}}}"}'; grep -rl "ds002718" claims papers 2>/dev/null | head; git status --short
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/nr/w/neurora && awk '/^def smooth_2d/{p=1;print;next} /^def /{p=0} p' stuff.py | grep -v '^\s*$'; grep -v '^\s*$' ../neurora/rdm_corr.py | awk '/^def rdm_correlation_spearman/{p=1;print;next} /^def /{p=0} p' | tail -45; grep -rn "def ctrdm_correlation_spearman" . ; cd $TMPDIR/osf; unzip -Z1 stimuli.zip | grep -v withborder | sed -E 's/[0-9]+/N/' | sort | uniq -c; cd $TMPDIR/fig; python3 -c "
from PIL import Image
im=Image.open('gr2.jpg');im.crop((0,10,500,165)).resize((2000,620),3).save('a.png')" || which convert
```

```
Exit code 1
def smooth_2d(x, n=5):
    """
    smoothing for 2-D results
    Parameters
    ----------
    x : array
        The results.
        The shape of x should be [n_sub, n_ts1, n_ts2]. n_subs represents the number of subjects. n_ts1 & n_ts2
        represent the numbers of time-points.
    n : int. Default is 5.
        The smoothing step is n.
    Returns
    -------
    x_smooth : array
        The results after smoothing.
        The shape of x should be [n_sub, n_ts1, n_ts2]. n_subs represents the number of subjects. n_ts1 & n_ts2
        represent the numbers of time-points.
    """
    nsubs, nts1, nts2 = np.shape(x)
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/fig && python3 -m pip install -q --target $TMPDIR/pil pillow 2>&1 | tail -1; PYTHONPATH=$TMPDIR/pil python3 -c "
from PIL import Image
im=Image.open('gr2.jpg');im.crop((0,10,255,165)).resize((1530,930),3).save('a.png');im.crop((490,10,748,165)).resize((1548,930),3).save('b.png')"; ls
```

```
a.png
b.png
gr1.jpg
gr2.jpg
gr4.jpg
s.zip
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/a.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/b.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > claims/lu-2023.yaml <<'E'
# Claims for Lu & Ku (2023), "Bridging the gap between EEG and DCNNs reveals a fatigue mechanism of
# facial repetition suppression", iScience 26, doi:10.1016/j.isci.2023.108501, tested on
# OPENNEURO:ds002718.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The full text as served by PubMed Central (PMC10711494, JATS, flattened): main text,
# STAR Methods, figure legends. The supplement (Document S1, Figures S1 to S3) was read as a PDF.
# Figures 1, 2 and 4 were read as images from the same PMC article. Of the dataset, only the title
# on the archive was seen ("Face processing EEG dataset for EEGLAB", snapshot 1.1.0).
#
# Code read. OSF project unhzm (https://osf.io/unhzm), files dated 2022-12-26, no version tag. Read:
# analysis_info.md and the Python scripts in eeg.zip, eeg-dcnn.zip, eeg-model.zip, dcnn-model.zip,
# plot.zip and pre.zip. The archives also hold derived results (.h5, .txt, images); none was opened.
# EEGdata.zip (2.2 GB, by its name and by eeg/decoding.py the authors' preprocessed epochs) was not
# downloaded. stimuli.zip holds 450 images (150 f, 150 u, 150 s); only its file list was seen.
# NOT deposited, though analysis_info.md lists it: the dcnn/ folder, which held the scripts that
# extract the VGG features and apply the Fatigue and Sharpening models. There is also no
# preprocessing script. The scripts call NeuroRA, whose version is not given; its defaults below
# were read in NeuroRA 1.1.6.4 (PyPI, 2022-06-19), the release before the decoding outputs in
# eeg.zip (dated 2022-06-25).
#
# The data, as the paper reports them. EEG of 18 participants (19 recruited, sub-01 left out by the
# dataset), from Wakeman & Henson. 70 valid channels, already partly preprocessed and resampled to
# 250 Hz. 450 grayscale stimuli (150 familiar, 150 unfamiliar, 150 scrambled faces), each shown
# twice, 900 trials; the repeat comes immediately or after 5 to 15 trials. Nine conditions: familiar
# (F), unfamiliar (U) or scrambled (S) by new (N, 150 trials each), immediate repeat (I, 75 each)
# or delayed repeat (D, 75 each). The task was a symmetry judgement.
#
# METHODS COMMON TO THE CRITERIA
#   M1 Preprocessing (Methods, Data and experimental information). Band-pass 0.1 to 30 Hz; ICA in
#      EEGLAB to remove blinks and eye movements; epochs -500 to 1500 ms from stimulus onset; no
#      baseline correction. The 70 channels are those left after dropping channels 61 to 64 of the
#      recording's 74 (eeg/decoding.py).
#   M2 Decoding (Methods, Time-by-time EEG decoding). Per participant and pair of conditions: average
#      every five time points (500 to 100 bins of 20 ms); shuffle trials; under-sample to equal
#      trials per condition; average every five trials; linear SVM, C = 1, tolerance 1e-3, trained
#      on 2/3 and tested on 1/3, separately per bin; 100 iterations, accuracies averaged. The code
#      balances the conditions before averaging and splits without stratification or scaling
#      (NeuroRA ct_decoding_holdout). Bin k (from 0) covers -500 + 20k to -480 + 20k ms.
#   M3 Cross-temporal decoding (Methods, Cross-temporal EEG decoding). As M2, each classifier tested
#      on all 100 bins, giving a 100 x 100 matrix (training time by test time).
#   M4 Cluster test (Methods, Quantification and statistical analysis; Figure 2 and 4 legends).
#      t values per time point over the 18 participants against chance (0.5) or zero; clusters; the
#      sum of t in each cluster; 5000 permutations of the maximum cluster statistic. The code
#      settles the rest: one-sided tests (greater); the printed level (0.01 for decoding, 0.05 for
#      similarity) is the threshold per time point, and the cluster-level threshold is 0.05; the
#      permutation shuffles the participants' values with the chance values, independently at each
#      time point; clusters under 2 bins (time courses) or 4 bins (matrices) are dropped. Two face
#      conditions are compared by the same test on the difference of accuracies against zero.
#      Time courses are tested over all 100 bins with results shown from 0 ms; matrices over 0 to
#      1500 ms.
#   M5 EEG RDMs (Methods, EEG RDMs). 9 x 9, the decoding accuracy (M2, M3) of each of the 36 pairs of
#      conditions as dissimilarity, zero diagonal, per bin or per pair of bins.
#   M6 Model activations (Methods, DCNN models to Modified DCNN RDMs). The 450 images through
#      VGG-Face and an untrained VGG-16 with random weights; activations of the even layers 2 to 16,
#      numbered and pooled as in Figure S1A. For repeats, each image's activation vector (before
#      PCA) is changed by Equation 1 (Fatigue) or Equation 2 (Sharpening, theta 0.5 for immediate and
#      0.05 for delayed); then PCA keeping components for over 95% of the variance; then 1 minus
#      Pearson r between all vectors, a 1350 x 1350 RDM per layer, network and model.
#   M7 Similarity (Methods, RSA between EEG and DCNNs). The 1350 x 1350 RDM averaged within blocks to
#      9 x 9 (every cell of a 150 x 150 block, diagonal then set to zero, in the code); Spearman
#      correlation of the 36 upper cells with the EEG RDM, per participant. Valid similarity is the
#      value for VGG-Face minus that for untrained VGG (Equation 3), tested against zero by M4.
#
# HOW A TIME WINDOW IS JUDGED (W). Onset is the start of the first significant bin after 0 ms and
#   offset the end of the last. Reproduced when both are within tolerance (10% of the reported
#   time). Partially reproduced when a significant cluster overlaps the reported window and an edge
#   is out of tolerance. Not reproduced when no significant cluster overlaps it. All significant
#   intervals are reported. This rule of judgement is the reader's; the paper gives no uncertainty
#   for the times.
#
# WHERE METHODS AND CODE DISAGREE. The Methods are followed; the code is a variant to be shown.
#   V1 Decoding iterations: 100 in the Methods, 10 in eeg/decoding.py.
#   V2 SVM tolerance: 1e-3 in the Methods, 1e-4 in NeuroRA.
#   V3 Permutations: 5000 in the Methods, 1000 in the plotting scripts.
#   V4 Figure 4A: the legend names the cluster test at p < 0.05. The scripts that draw it
#      (plot/eeg-dcnn/plot_corrs_valid_fatigure_hotmap.py and plot_corrs_valid_sharpening_hotmap.py)
#      use a two-sided paired t-test per bin at p < 0.05 with t > 0, with no cluster correction, on
#      similarities first smoothed over five bins (in place, so later bins use smoothed values).
#
# DETAILS LEFT OPEN, with the readings the paper allows. Each is a deviation to record.
#   O1 ICA. Neither the algorithm, the rule for choosing components, nor their number is given.
#      Readings: (a) EEGLAB's default algorithm, with components for blinks and eye movements picked
#      by inspection or by an automatic label; (b) the authors' own preprocessed epochs in
#      EEGdata.zip at OSF unhzm, which embody their choice (an outside input).
#   O2 Filter design, and whether filtering and ICA come before epoching. The text's order (filter,
#      ICA, epoch) is followed with EEGLAB's default filter, a standard choice.
#   O3 Smoothing of decoding accuracies. The paper mentions none. eeg/decoding.py leaves NeuroRA's
#      default on, a 5 x 5 bin moving average of each participant's matrix, from whose diagonal the
#      time courses are taken. Readings: (a) smoothed, as the code; (b) not smoothed, as the text.
#   O4 What "p < 0.01 (cluster-based permutation test)" bounds. Readings: (a) the threshold per time
#      point, with 0.05 for clusters, as the code; (b) the p-value of the cluster, as the legend can
#      be read, with 0.01 per time point too. The same applies to 0.05 for similarity, where the two
#      coincide.
#   O5 Fatigue parameters. Equation 1 defines alpha as the maximum fatigue coefficient and beta as the
#      proportion of nodes attenuated, but Modified DCNN RDMs sets "alpha" to 0.9 as the proportion
#      and "beta" to 0.5 and 0.05 as the coefficient. Readings: (a) by meaning, proportion 0.9 and
#      coefficient 0.5 (immediate) or 0.05 (delayed); (b) by symbol, coefficient 0.9 and
#      proportion 0.5 or 0.05. The sentences explain the meaning, so (a) is the better supported.
#   O6 The node count in Equations 1 and 2. Readings: (a) nodes with nonzero activation, as Modified
#      DCNN RDMs says for Fatigue; (b) all n nodes, as the equations are written.
#   O7 PCA. Readings: (a) fitted once on the 1350 vectors of a layer, network and model; (b) fitted on
#      the 450 original vectors and applied to the modified ones; (c) fitted per presentation
#      condition. "Then, we input these vectors into PCA" best supports (a).
#   O8 Layer output before or after the ReLU, for layers 2 to 14. Equation 1 orders activations down to
#      zero, which supports after the ReLU. Layer 16 has no ReLU in VGG-16, and how its negative
#      values are ranked is not said. Readings for layer 16: (a) by signed value; (b) by absolute
#      value, as the drawing scripts in plot/dcnn/activation_demo do.
#   O9 VGG-Face weights (which port), image resizing and normalisation, and the random initialisation
#      and seed of the untrained network, or whether several were averaged. Not given. The port of
#      the cited VGG-Face with its own preprocessing, and the framework's default initialisation, are
#      standard choices; the result is to be shown for several seeds, as the baseline depends on
#      them. The claim layer2-pca-307 checks the choice.
#   O10 Smoothing of similarities for Figure 4A. The paper mentions none; the scripts do it (V4).
#      Readings: (a) not smoothed; (b) smoothed over five bins; each followed by the M4 test.
#   O11 Parameter sets. eeg-dcnn/ has two sets of modified RDMs, "fatigue" and "fatigue_3faces" (and
#      likewise for sharpening), whose parameters are in the scripts not deposited. The Methods give
#      one set of values for all three face types, which is followed. The script for Figure 4B
#      (plot_corrs_valid_ct_ly16.py) uses the set without "_3faces".
#   Random seeds are not given; any fixed seed is a standard choice.
schema_version: 2
paper: doi:10.1016/j.isci.2023.108501
claims:
- id: fig2a-new-immediate-faces
  statement: New and immediately repeated presentations can be decoded from the EEG above chance
    from 200 to 1500 ms after onset, for familiar and for unfamiliar faces.
  source: Results, Facial repetition suppression in human brains, paragraph 1, item (1); Figure 2A,
    left
  quote: Decoding accuracies for both familiar and unfamiliar faces were consistently above chance
    levels from 200ms to 1500ms
  statistics:
  - about: accuracy against 50%, FN vs. FI and UN vs. UI
    test: cluster-based permutation test
    p: 0.01
    p_relation: "<"
    n: 18 participants
  expected:
  - quantity: onset of above-chance decoding, FN vs. FI
    value: 200
    tolerance: 20
    unit: ms
  - quantity: offset of above-chance decoding, FN vs. FI
    value: 1500
    tolerance: 150
    unit: ms
  - quantity: onset of above-chance decoding, UN vs. UI
    value: 200
    tolerance: 20
    unit: ms
  - quantity: offset of above-chance decoding, UN vs. UI
    value: 1500
    tolerance: 150
    unit: ms
  criterion: Decoding of FN vs. FI and of UN vs. UI (M1, M2), accuracy tested against 0.5 (M4, 0.01).
    Each window judged by rule W; the claim takes the weaker of the two outcomes. Open details O1 to
    O4; variants V1 to V3.
- id: fig2a-new-immediate-scrambled
  statement: New and immediately repeated scrambled faces can be decoded above chance from 360 to
    1500 ms.
  source: Results, Facial repetition suppression in human brains, paragraph 1, item (1); Figure 2A,
    left
  quote: decoding accuracies for scrambled faces exceeded chance levels from 360ms to 1500ms
  statistics:
  - about: accuracy against 50%, SN vs. SI
    test: cluster-based permutation test
    p: 0.01
    p_relation: "<"
    n: 18 participants
  expected:
  - quantity: onset of above-chance decoding, SN vs. SI
    value: 360
    tolerance: 36
    unit: ms
  - quantity: offset of above-chance decoding, SN vs. SI
    value: 1500
    tolerance: 150
    unit: ms
  criterion: Decoding of SN vs. SI (M1, M2), accuracy tested against 0.5 (M4, 0.01), judged by rule
    W. The paper gives two offsets. The text says 1500 ms, while the row of squares for scrambled
    faces in Figure 2A ends at about 1060 ms (read from the image). Readings (a) offset 1500 ms, the
    text; (b) offset 1060 ms, the figure, tolerance 106 ms. Reproduced when the onset and either
    offset are within tolerance; say which. Open details O1 to O4; variants V1 to V3.
- id: fig2a-new-immediate-familiar-over-unfamiliar
  statement: New vs. immediate decoding is more accurate for familiar than for unfamiliar faces in
    three intervals, 620 to 800, 880 to 1100 and 1120 to 1220 ms.
  source: Results, Facial repetition suppression in human brains, paragraph 1, item (1); Figure 2A,
    left
  quote: "decoding accuracies for familiar faces surpassed those for unfamiliar faces: from 620ms to
    800ms, 880ms–1100ms, and 1120ms–1220ms"
  statistics:
  - about: accuracy of FN vs. FI against UN vs. UI
    test: cluster-based permutation test
    p: 0.01
    p_relation: "<"
    n: 18 participants
  expected:
  - quantity: onset of the first interval with familiar above unfamiliar
    value: 620
    tolerance: 62
    unit: ms
  - quantity: offset of the last interval with familiar above unfamiliar
    value: 1220
    tolerance: 122
    unit: ms
  criterion: Per participant, accuracy of FN vs. FI minus accuracy of UN vs. UI (M1, M2), tested
    against zero (M4, 0.01). Judged by rule W on the span from the first onset to the last offset;
    the short gaps between the three intervals are reported and not required. Open details O1 to
    O4; variants V1 to V3.
  depends_on:
  - fig2a-new-immediate-faces
- id: fig2a-new-immediate-faces-over-scrambled
  statement: New vs. immediate decoding is more accurate for familiar than for scrambled faces from
    240 to 1500 ms, and for unfamiliar than for scrambled faces from 240 to 960 ms.
  source: Results, Facial repetition suppression in human brains, paragraph 1, item (1); Figure 2A,
    left
  quote: decoding accuracies for familiar faces were consistently superior to those for scrambled
    faces from 240ms to 1500ms. Furthermore, decoding accuracies for unfamiliar faces were
    significantly better than those for scrambled faces from 240ms to 960ms
  statistics:
  - about: accuracy of FN vs. FI against SN vs. SI
    test: cluster-based permutation test
    p: 0.01
    p_relation: "<"
    n: 18 participants
  - about: accuracy of UN vs. UI against SN vs. SI
    test: cluster-based permutation test
    p: 0.01
    p_relation: "<"
    n: 18 participants
  expected:
  - quantity: onset of familiar above scrambled
    value: 240
    tolerance: 24
    unit: ms
  - quantity: offset of familiar above scrambled
    value: 1500
    tolerance: 150
    unit: ms
  - quantity: onset of unfamiliar above scrambled
    value: 240
    tolerance: 24
    unit: ms
  - quantity: offset of unfamiliar above scrambled
    value: 960
    tolerance: 96
    unit: ms
  criterion: Per participant, accuracy of FN vs. FI, and of UN vs. UI, minus accuracy of SN vs. SI
    (M1, M2), each tested against zero (M4, 0.01). Each window judged by rule W; the claim takes the
    weaker of the two outcomes. Open details O1 to O4; variants V1 to V3.
  depends_on:
  - fig2a-new-immediate-faces
  - fig2a-new-immediate-scrambled
- id: fig2a-new-delayed-familiar
  statement: New and delayed presentations of familiar faces can be decoded above chance only in
    limited intervals, 660 to 780, 860 to 920 and 1100 to 1160 ms.
  source: Results, Facial repetition suppression in human brains, paragraph 2, item (2); Figure 2A,
    middle
  quote: Significant decoding accuracies for familiar faces were detected within limited time
    intervals, specifically from 660ms to 780ms, 860ms–920ms, and 1100ms–1160ms
  statistics:
  - about: accuracy against 50%, FN vs. FD
    test: cluster-based permutation test
    p: 0.01
    p_relation: "<"
    n: 18 participants
  expected:
  - quantity: onset of the first interval of above-chance decoding, FN vs. FD
    value: 660
    tolerance: 66
    unit: ms
  - quantity: offset of the last interval of above-chance decoding, FN vs. FD
    value: 1160
    tolerance: 116
    unit: ms
  criterion: Decoding of FN vs. FD (M1, M2), accuracy tested against 0.5 (M4, 0.01). Judged by rule W
    on the span from the first onset to the last offset; the gaps between the three intervals are
    reported and not required. Open details O1 to O4; variants V1 to V3.
- id: fig2a-new-delayed-none-unfamiliar-scrambled
  statement: New and delayed presentations of unfamiliar faces, and of scrambled faces, are not
    decoded above chance at any time.
  source: Figure 2A, middle; Results, Facial repetition suppression in human brains, paragraph 2,
    item (2)
  inferred: Read from Figure 2A, where the New vs. Delayed plot has squares above chance for familiar
    faces only. The Results name familiar faces alone and do not state the absence for the others.
  criterion: A claim of absence, judged on the paper's test. Decoding of UN vs. UD and of SN vs. SD
    (M1, M2), accuracy tested against 0.5 (M4, 0.01, code reading of O3 and O4), from 0 to 1500 ms.
    Reproduced when neither has a significant cluster; not reproduced when either has. The highest
    group-mean accuracy of each is given either way. Open details O1 and O2; the other readings of
    O3 and O4 and variants V1 to V3 are shown.
- id: fig2a-new-delayed-familiar-over-scrambled
  statement: New vs. delayed decoding is more accurate for familiar than for scrambled faces from 580
    to 800 ms.
  source: Results, Facial repetition suppression in human brains, paragraph 2, item (2); Figure 2A,
    middle
  quote: during the period from 580ms to 800ms, decoding accuracies for familiar faces were
    significantly higher than those for scrambled faces
  statistics:
  - about: accuracy of FN vs. FD against SN vs. SD
    test: cluster-based permutation test
    p: 0.01
    p_relation: "<"
    n: 18 participants
  expected:
  - quantity: onset of familiar above scrambled
    value: 580
    tolerance: 58
    unit: ms
  - quantity: offset of familiar above scrambled
    value: 800
    tolerance: 80
    unit: ms
  criterion: Per participant, accuracy of FN vs. FD minus accuracy of SN vs. SD (M1, M2), tested
    against zero (M4, 0.01), judged by rule W. Open details O1 to O4; variants V1 to V3.
- id: fig2a-immediate-delayed-above-chance
  statement: Immediate and delayed repeats can be decoded above chance from 280 to 1180 ms for
    familiar faces, 240 to 980 ms for unfamiliar faces and 560 to 900 ms for scrambled faces.
  source: Results, Facial repetition suppression in human brains, paragraph 3, item (3); Figure 2A,
    right
  quote: Decoding accuracies for familiar faces consistently outperformed chance levels from 280ms to
    1180ms. Similarly, decoding accuracies for unfamiliar faces exceeded chance levels from 240ms to
    980ms, and those for scrambled faces from 560ms to 900ms
  statistics:
  - about: accuracy against 50%, FI vs. FD, UI vs. UD and SI vs. SD
    test: cluster-based permutation test
    p: 0.01
    p_relation: "<"
    n: 18 participants
  expected:
  - quantity: onset of above-chance decoding, FI vs. FD
    value: 280
    tolerance: 28
    unit: ms
  - quantity: offset of above-chance decoding, FI vs. FD
    value: 1180
    tolerance: 118
    unit: ms
  - quantity: onset of above-chance decoding, UI vs. UD
    value: 240
    tolerance: 24
    unit: ms
  - quantity: offset of above-chance decoding, UI vs. UD
    value: 980
    tolerance: 98
    unit: ms
  - quantity: onset of above-chance decoding, SI vs. SD
    value: 560
    tolerance: 56
    unit: ms
  - quantity: offset of above-chance decoding, SI vs. SD
    value: 900
    tolerance: 90
    unit: ms
  criterion: Decoding of FI vs. FD, UI vs. UD and SI vs. SD (M1, M2), accuracy tested against 0.5 (M4,
    0.01). Each window judged by rule W. Reproduced when all three are; not reproduced when none
    has a significant cluster overlapping its window; partially reproduced otherwise. Open details
    O1 to O4; variants V1 to V3.
- id: fig2a-immediate-delayed-faces-over-scrambled
  statement: Immediate vs. delayed decoding is more accurate for familiar than for scrambled faces
    from 440 to 840 ms, and for unfamiliar than for scrambled faces from 440 to 780 ms.
  source: Results, Facial repetition suppression in human brains, paragraph 3, item (3); Figure 2A,
    right
  quote: during the interval from 440ms to 840ms, decoding accuracies for familiar faces were
    significantly better than those for scrambled faces, while decoding accuracies for unfamiliar
    faces surpassed those for scrambled faces from 440ms to 780ms
  statistics:
  - about: accuracy of FI vs. FD against SI vs. SD
    test: cluster-based permutation test
    p: 0.01
    p_relation: "<"
    n: 18 participants
  - about: accuracy of UI vs. UD against SI vs. SD
    test: cluster-based permutation test
    p: 0.01
    p_relation: "<"
    n: 18 participants
  expected:
  - quantity: onset of familiar above scrambled
    value: 440
    tolerance: 44
    unit: ms
  - quantity: offset of familiar above scrambled
    value: 840
    tolerance: 84
    unit: ms
  - quantity: onset of unfamiliar above scrambled
    value: 440
    tolerance: 44
    unit: ms
  - quantity: offset of unfamiliar above scrambled
    value: 780
    tolerance: 78
    unit: ms
  criterion: Per participant, accuracy of FI vs. FD, and of UI vs. UD, minus accuracy of SI vs. SD (M1,
    M2), each tested against zero (M4, 0.01). Each window judged by rule W; the claim takes the
    weaker of the two outcomes. Open details O1 to O4; variants V1 to V3.
  depends_on:
  - fig2a-immediate-delayed-above-chance
- id: fig2b-new-immediate-most-pronounced
  statement: In cross-temporal decoding, the differences in neural patterns are most pronounced
    between new and immediately repeated presentations.
  source: Results, Facial repetition suppression in human brains, paragraph 4; Figure 2B, left column
  quote: The most pronounced differences in neural patterns were observed between the New and
    Immediate conditions
  criterion: Cross-temporal decoding of the nine pairs (M1, M3), each matrix tested against 0.5 (M4,
    0.01). The paper names no measure of "pronounced" and compares the pairs by eye. Figure 2B shows
    two quantities, so the readings are (a) the number of significant cells from 0 to 1500 ms on
    both axes; (b) the group-mean accuracy over those cells of the matrix. Reproduced when, under
    one reading, New vs. Immediate is the largest of the three presentation pairs for each of the
    three face types; partially reproduced when it is for one or two face types. Open details O1 to
    O4; variants V1 to V3.
- id: fig2b-new-delayed-minimal
  statement: In cross-temporal decoding there are few significant differences between new and delayed
    presentations.
  source: Results, Facial repetition suppression in human brains, paragraph 4; Figure 2B, middle
    column
  quote: there were minimal significant differences between the New and Delayed conditions
  criterion: Cross-temporal decoding of the nine pairs (M1, M3), each matrix tested against 0.5 (M4,
    0.01). "Minimal" has no threshold in the paper and is set there against the New vs. Immediate
    pair. The measure is the number of significant cells from 0 to 1500 ms on both axes, the outline
    of Figure 2B. Reproduced when New vs. Delayed has the fewest of the three presentation pairs
    for each of the three face types; partially reproduced when it does for one or two. The share
    of the matrix that is significant is given for each. Open details O1 to O4; variants V1 to V3.
- id: fig2b-familiar-more-substantial
  statement: In cross-temporal decoding, the differences between presentation conditions are larger
    for familiar faces than for unfamiliar and scrambled faces.
  source: Results, Facial repetition suppression in human brains, paragraph 4; Figure 2B, rows
  quote: the differences in neural patterns for familiar faces were more substantial compared to those
    for unfamiliar faces and scrambled faces
  criterion: The matrices and tests of fig2b-new-immediate-most-pronounced. The paper names no
    measure and no test between face types here. Readings of the measure are (a) the number of
    significant cells and (b) the group-mean accuracy, both from 0 to 1500 ms on both axes.
    Reproduced when, under one reading, familiar is the largest of the three face types for each of
    the three presentation pairs; partially reproduced when it is for one or two pairs. Open
    details O1 to O4; variants V1 to V3.
- id: suppression-diminishes-with-delay
  statement: The repetition effect in the EEG weakens as the interval between repeats grows; after
    several trials the response to a repeated image is closer to that of its first presentation.
  source: Results, Facial repetition suppression in human brains, paragraph 5; Figure 2
  quote: This suppression effect diminished as the interval between repetitions increased.
    Consequently, when the same face image was repeatedly shown after several trials, the neural
    representation became more similar to that of the initial presentation
  criterion: The paper draws this from Figure 2 and makes no direct test. It rests on New vs. Delayed
    being decoded less than New vs. Immediate. From the time courses (M1, M2) and their tests against
    0.5 (M4, 0.01), reproduced when, for each of the three face types, New vs. Delayed has fewer
    significant bins from 0 to 1500 ms than New vs. Immediate; partially reproduced when that holds
    for one or two. The group-mean accuracies are given beside the counts. Open details O1 to O4;
    variants V1 to V3.
  depends_on:
  - fig2a-new-immediate-faces
  - fig2a-new-immediate-scrambled
  - fig2a-new-delayed-familiar
  - fig2a-new-delayed-none-unfamiliar-scrambled
- id: layer2-pca-307
  statement: The activations of VGG-Face layer 2 to the 450 stimuli reduce to 307 principal components
    that hold over 95% of the variance.
  source: Methods, DCNN RDMs, paragraph 1; Figure S1B
  quote: the dimensionality of layer 2 was trimmed to 307 after PCA
  expected:
    quantity: principal components kept for VGG-Face layer 2
    value: 307
    tolerance: 30.7
    unit: components
  criterion: The 450 images through VGG-Face, layer 2 taken after its max pooling (64 x 112 x 112,
    Figure S1A), PCA over the 450 vectors, components in descending order kept until they hold over
    95% of the variance (Methods, DCNN RDMs). Settled by the expected value. It uses no EEG. Open
    detail O9, for which this number is the paper's only check.
  data: elsewhere
  where: OSF unhzm (stimuli.zip, the 450 images); the pretrained VGG-Face weights of the paper's
    reference 50, for which it gives no address
- id: fig4a-fatigue-layer16
  statement: VGG-Face layer 16 modified by the Fatigue model resembles the EEG more than untrained VGG
    does (valid similarity above zero) from 200 to 1320 ms.
  source: Results, Comparisons between brains and DCNNs revealing a fatigue mechanism, paragraph 1;
    Figure 4A, left
  quote: "We observed significant valid similarities in many layers ... layer 16: 200ms–1320ms"
  statistics:
  - about: valid similarity against zero, layer 16, Fatigue
    test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    n: 18 participants
  expected:
  - quantity: onset of significant valid similarity, layer 16
    value: 200
    tolerance: 20
    unit: ms
  - quantity: offset of significant valid similarity, layer 16
    value: 1320
    tolerance: 132
    unit: ms
  criterion: Valid similarity per bin for the Fatigue model at layer 16 (M1, M2, M5 to M7), tested
    against zero (M4, 0.05), judged by rule W. Open details O1 to O3 and O5 to O11; variants V1 to V4.
  data: with_inputs
- id: fig4a-fatigue-layer14
  statement: VGG-Face layer 14 modified by the Fatigue model shows significant valid similarity with
    the EEG from 160 to 1000 ms.
  source: Results, Comparisons between brains and DCNNs revealing a fatigue mechanism, paragraph 1;
    Figure 4A, left
  quote: "We observed significant valid similarities in many layers ... layer 14: 160ms–1000ms"
  statistics:
  - about: valid similarity against zero, layer 14, Fatigue
    test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    n: 18 participants
  expected:
  - quantity: onset of significant valid similarity, layer 14
    value: 160
    tolerance: 16
    unit: ms
  - quantity: offset of significant valid similarity, layer 14
    value: 1000
    tolerance: 100
    unit: ms
  criterion: As fig4a-fatigue-layer16, at layer 14, judged by rule W. The onset tolerance is under one
    20 ms bin, so the onset must fall in the same bin.
  data: with_inputs
- id: fig4a-fatigue-early-layers
  statement: The Fatigue model also gives significant valid similarity in early layers, in layer 2 from
    120 to 640 and 700 to 1420 ms, and in layer 4 from 120 to 460 and 1040 to 1220 ms.
  source: Results, Comparisons between brains and DCNNs revealing a fatigue mechanism, paragraph 1;
    Figure 4A, left; Discussion, paragraph 3
  quote: "We observed significant valid similarities in many layers (layer 2: 120ms–640ms,
    700ms–1420ms; layer 4: 120ms–460ms, 1040ms–1220ms"
  statistics:
  - about: valid similarity against zero, layers 2 and 4, Fatigue
    test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    n: 18 participants
  expected:
  - quantity: onset of the first significant interval, layer 2
    value: 120
    tolerance: 12
    unit: ms
  - quantity: offset of the last significant interval, layer 2
    value: 1420
    tolerance: 142
    unit: ms
  - quantity: onset of the first significant interval, layer 4
    value: 120
    tolerance: 12
    unit: ms
  - quantity: offset of the last significant interval, layer 4
    value: 1220
    tolerance: 122
    unit: ms
  criterion: As fig4a-fatigue-layer16, at layers 2 and 4. Each layer is judged by rule W on the span
    from the first onset to the last offset, with every interval reported; the claim takes the
    weaker of the two outcomes. The onset tolerance is under one 20 ms bin, so the onset must fall in
    the same bin.
  data: with_inputs
- id: fig4a-fatigue-layers-10-12
  statement: The Fatigue model gives shorter intervals of significant valid similarity in layer 10 (480
    to 560 and 1380 to 1500 ms) and layer 12 (260 to 380, 420 to 560 and 1380 to 1500 ms).
  source: Results, Comparisons between brains and DCNNs revealing a fatigue mechanism, paragraph 1;
    Figure 4A, left
  quote: "layer 10: 480ms–560ms, 1380ms–1500ms; layer 12: 260ms–380ms, 420ms–560ms, 1380ms–1500ms"
  statistics:
  - about: valid similarity against zero, layers 10 and 12, Fatigue
    test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    n: 18 participants
  expected:
  - quantity: onset of the early interval, layer 10
    value: 480
    tolerance: 48
    unit: ms
  - quantity: offset of the early interval, layer 10
    value: 560
    tolerance: 56
    unit: ms
  - quantity: onset of the first interval, layer 12
    value: 260
    tolerance: 26
    unit: ms
  - quantity: offset of the second interval, layer 12
    value: 560
    tolerance: 56
    unit: ms
  - quantity: onset of the late interval, layers 10 and 12
    value: 1380
    tolerance: 138
    unit: ms
  - quantity: offset of the late interval, layers 10 and 12
    value: 1500
    tolerance: 150
    unit: ms
  criterion: As fig4a-fatigue-layer16, at layers 10 and 12. In each layer the early activity (layer 12's
    first two intervals taken as one span) and the late interval are judged apart by rule W.
    Reproduced when all four are; not reproduced when no significant cluster overlaps any of them;
    partially reproduced otherwise.
  data: with_inputs
- id: fig4a-fatigue-none-layers-6-8
  statement: The Fatigue model gives no significant valid similarity in layers 6 and 8.
  source: Figure 4A, left; Results, Comparisons between brains and DCNNs revealing a fatigue mechanism,
    paragraph 1
  inferred: Read from Figure 4A, where layers 6 and 8 have no outline, and from the Results' list of
    significant layers, which leaves them out. No sentence states the absence.
  criterion: A claim of absence, judged on the paper's test. As fig4a-fatigue-layer16, at layers 6 and
    8, from 0 to 1500 ms, unsmoothed (O10 a) and by the better supported readings of O5 and O7.
    Reproduced when neither layer has a significant cluster; not reproduced when either has. The
    largest mean valid similarity is given either way, and the other readings and V4 are shown.
  data: with_inputs
- id: fig4a-sharpening-almost-none
  statement: The Sharpening model gives almost no significant valid similarity with the EEG in any
    layer, the only interval being 640 to 680 ms in layer 8.
  source: Results, Comparisons between brains and DCNNs revealing a fatigue mechanism, paragraph 1;
    Figure 4A, right
  quote: DCNN representations modified by the Sharpening model showed almost no significant similarity
    with human brains. We only found significant valid similarities from 640ms to 680ms in layer 8
  statistics:
  - about: valid similarity against zero, layer 8, Sharpening
    test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    n: 18 participants
  expected:
  - quantity: onset of significant valid similarity, layer 8
    value: 640
    tolerance: 64
    unit: ms
  - quantity: offset of significant valid similarity, layer 8
    value: 680
    tolerance: 68
    unit: ms
  criterion: Valid similarity per bin for the Sharpening model at the eight even layers (M1, M2, M5 to
    M7), tested against zero (M4, 0.05) from 0 to 1500 ms. The claim has two parts, (i) the seven
    layers other than 8 have no significant cluster, a claim of absence judged on this test
    unsmoothed (O10 a); (ii) layer 8 meets rule W. Reproduced when both hold; partially reproduced
    when (i) holds and (ii) does not; not reproduced when (i) fails. Open details O1 to O3 and O6 to
    O11; variants V1 to V4.
  data: with_inputs
- id: fig4b-fatigue-layer16-extensive
  statement: Across pairs of training and test times, layer 16 modified by the Fatigue model has strong
    and extensive valid similarity with the EEG.
  source: Results, Comparisons between brains and DCNNs revealing a fatigue mechanism, paragraph 2;
    Figure 4B, left
  quote: When modified by the Fatigue model, the DCNN’s representations exhibited strong and extensive
    valid similarity with human brains
  statistics:
  - about: cross-temporal valid similarity against zero, layer 16, Fatigue
    test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    n: 18 participants
  criterion: Cross-temporal valid similarity for the Fatigue model at layer 16 (M1, M3, M5 to M7),
    tested against zero (M4, 0.05) from 0 to 1500 ms on both axes. "Strong and extensive" has no
    threshold in the paper; Figure 4B shows one main cluster along the diagonal from about 200 ms to
    beyond 1000 ms (read from the image). Reproduced when a significant cluster holds the diagonal
    without a break from 300 to 1000 ms, which lies inside that outline; partially reproduced when
    there is a significant cluster that does not. The number of significant cells and the peak
    group-mean value are given. Open details O1 to O3, O5 to O9 and O11; variants V1 to V3.
  data: with_inputs
- id: fig4b-sharpening-layer16-weak
  statement: Across pairs of training and test times, layer 16 modified by the Sharpening model has only
    weak similarity with the EEG, less than with the Fatigue model.
  source: Results, Comparisons between brains and DCNNs revealing a fatigue mechanism, paragraph 2;
    Figure 4B, right
  quote: representations of the DCNN modified by the Sharpening model only displayed weak similarities
    with brain activity
  statistics:
  - about: cross-temporal valid similarity against zero, layer 16, Sharpening (small outlined clusters)
    test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    n: 18 participants
  criterion: As fig4b-fatigue-layer16-extensive, for the Sharpening model. "Weak" is not absence, as
    Figure 4B outlines some small clusters, and the paper sets it against the Fatigue model.
    Reproduced when Sharpening has both fewer significant cells and a lower peak group-mean valid
    similarity than Fatigue, from 0 to 1500 ms on both axes; partially reproduced when only one of
    the two holds. Whether Sharpening has any significant cluster is reported.
  data: with_inputs
  depends_on:
  - fig4b-fatigue-layer16-extensive
- id: fatigue-over-sharpening
  statement: Simulating repetition in the network by fatigue gives representations closer to the EEG
    than simulating it by sharpening, so fatigue is the more likely mechanism of facial repetition
    suppression.
  source: Results, Comparisons between brains and DCNNs revealing a fatigue mechanism, paragraph 3;
    Figure 4
  quote: the facial repetition suppression effect in face perception is more likely caused by the
    fatigue mechanism
  criterion: The paper concludes this from Figure 4, by which model gives more significant valid
    similarity, and reports no direct test between the models. From the time courses at the eight
    even layers (M1, M2, M5 to M7; M4 at 0.05), reproduced when Fatigue has more layers with a
    significant cluster and more significant bins in total from 0 to 1500 ms than Sharpening;
    partially reproduced when only one of the two holds. Shown as a variant, the direct comparison in
    the authors' code (plot/eeg-dcnn/plot_corrs_deltavalid_hotmap.py), Fatigue minus Sharpening valid
    similarity by a two-sided one-sample t-test per bin at p < 0.01, uncorrected, after smoothing over
    five bins. The outcome bears on the comparison of the two models, not on mechanisms the paper did
    not model. Open details O1 to O3 and O5 to O11; variants V1 to V4.
  data: with_inputs
  depends_on:
  - fig4a-fatigue-layer16
  - fig4a-fatigue-layer14
  - fig4a-fatigue-early-layers
  - fig4a-fatigue-layers-10-12
  - fig4a-fatigue-none-layers-6-8
  - fig4a-sharpening-almost-none
E
python tools/claims_check.py claims/lu-2023.yaml paper/10.1016-j.isci.2023.108501.txt; grep -n -i -E "rather|—" claims/lu-2023.yaml; python3 -c "
import yaml;c=yaml.safe_load(open('claims/lu-2023.yaml'))['claims'];print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','criterion','inferred','expected')])"; awk 'length>104' claims/lu-2023.yaml; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/lu-2023.yaml` with 23 claims. The quote checker reports 0 problems. A second reader has not checked it yet.

**Text read**
- **Paper:** the PubMed Central full text (PMC10711494, main text and STAR Methods), the supplement PDF (Figures S1 to S3), and Figures 1, 2 and 4 as images.
- **Code:** the scripts on OSF `unhzm`, plus the defaults of NeuroRA, the toolbox they call. I read NeuroRA 1.1.6.4, picked by date because the paper gives no version.
- **Not opened:** the EEG data, the authors' `EEGdata.zip` and their stored results. Of the dataset I saw only its archive title and version.

**Claims**

| | Count |
|---|---|
| With a quote | 21 |
| Read from a figure (`inferred`) | 2 |
| With statistics | 15 |
| With a criterion | 23 |
| With expected values | 14 |

Eight model-to-EEG claims need outside inputs (the stimuli and VGG-Face weights). One claim, the 307 PCA components, uses no EEG. The rules for judging time windows (10% tolerance on each edge) and for partial reproduction are mine, because the paper gives no uncertainty.

**Details left open, with readings named**
- **ICA:** the algorithm and the component choice are not given. Use the EEGLAB default, or the authors' own epochs.
- **Filter:** its design and order are not given; a standard choice is stated.
- **Smoothing of decoding accuracies:** the code smooths by default and the text doesn't mention it. Both are named.
- **"p < 0.01":** it is either the threshold per time point (as in the code) or the p-value of the cluster.
- **Fatigue parameters:** α and β are swapped between Equation 1 and the parameter section. Read them by meaning (better supported) or by symbol.
- **Model steps:** readings are named for the node count, how PCA is fitted, and how layer 16's negative values are ranked. The code has two parameter sets; the Methods' single set is followed.
- **Networks:** the VGG-Face version, image preprocessing and random initialisation are not given. Standard choices are stated, with several seeds to be shown.
- **Smoothing of similarities (Figure 4A):** with or without.

**Conflicts in the paper**
- **Scrambled faces, New vs. Immediate:** the text says decoding lasts to 1500 ms, but Figure 2A shows it ending near 1060 ms. Both are readings.
- **Figure 4A:** the legend names a cluster test, but the scripts that draw it use uncorrected t-tests on smoothed values. The legend is followed and the code is a variant.
- **Repeats:** the Methods say 100 decoding iterations and 5000 permutations; the code uses 10 and 1000. The Methods are followed.

**Missing**
- The `dcnn/` scripts, which extract the network features and apply the Fatigue and Sharpening models, are listed by the authors but not deposited. All eight model-to-EEG claims rest on them.
- There is no preprocessing script and no address for the VGG-Face weights.
- The paper gives no measure for "most pronounced", "minimal", "more substantial", "extensive" or "weak", so those criteria use quantities shown in the figures.

## End of run

27 turns, 5 minutes, $2.01 at API prices, result: success.
