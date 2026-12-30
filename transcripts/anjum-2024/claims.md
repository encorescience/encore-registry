# anjum-2024 · claims · run 52528119466

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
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
grep -n '^#' docs/protocol.md; awk '/^## .*Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md; ls -la paper; ls claims | wc -l; wc paper/*.txt; cat tools/claims_check.py | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 60000 paper/*.txt | head -c 30000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 60000 paper/*.txt | tail -c 30000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +60001 paper/*.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +88001 paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json | head -c 20000; ls papers papers/datasets 2>/dev/null | grep -i -n anjum; grep -rl "ds004584" --include=*.yaml . | head; ls claims | grep -i -E "park|cavan|singh|anjum"; pdfinfo paper/*.pdf | grep Pages
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/anjum-2024.yaml papers/match/openneuro-ds004584.yaml; grep -n -B3 -A25 "s41531-023-00602-0" papers/manifest.yaml; ls claims | xargs -I{} grep -l "openneuro" claims/{} | head
```

**Agent calls Bash**

```bash
which pdftotext pdftoppm mutool; python -c "import fitz" ; python -c "import pypdf"; ls -la $TMPDIR; curl -sS -m 30 "https://api.github.com/users/MDFahimAnjum/repos?per_page=100" | grep -E '"(full_name|description|pushed_at)"'
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41531-023-00602-0
title: Resting-state EEG measures cognitive impairment in Parkinson’s disease
datasets:
- archive: openneuro
  id: ds004584
  relation: primary
# Whether each paper OpenNeuro:ds004584 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds004584
date: '2026-12-29'
papers:
- doi: 10.1038/s41531-023-00602-0
  relation: given
  checks:
    text: true
    title_in_text: true
[... 64 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41531-023-00602-0.supp-41531_2023_602_MOESM1_ESM.pdf"
}
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p dl code; for u in http://narayanan.lab.uiowa.edu https://narayanan.lab.uiowa.edu/datasets https://narayanan.lab.uiowa.edu/article/datasets; do echo "== $u"; curl -sSL -m 40 -o dl/p.html -w '%{http_code} %{url_effective}\n' $u; grep -oiE '<a [^>]*href="[^"]+"[^>]*>[^<]*' dl/p.html | grep -iE 'data|code|git|eeg|leapd|anjum|zip' | head -40; done
for r in EEG-Data-Processing-Toolbox TurboLPC LiPCoT LightCNNforPD MDFahimAnjum.github.io; do git clone -q --depth 1 https://github.com/MDFahimAnjum/$r dl/$r; echo "$r $(git -C dl/$r rev-parse HEAD)"; git -C dl/$r ls-files | head -40; done
curl -sS -m 30 "https://api.github.com/search/repositories?q=LEAPD+EEG" | grep full_name; grep -ril leapd dl | head
```

Result: the fetched text is not kept.

**Agent**

The full text and supplement are complete. None of the author's GitHub repositories holds the LEAPD code, so I'm now checking the lab site the paper links to.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sSL -m 40 -o dl/ds.html https://narayanan.lab.uiowa.edu/datasets; python3 -I - dl/ds.html <<'E'
import re,sys,html
t=open(sys.argv[1]).read()
t=re.sub(r'<a [^>]*href="([^"]+)"[^>]*>',r' [\1] ',t); t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
for m in re.finditer(r'CogPDEEG|PDCogNetworks|Anjum2020|ds004584|33AAL2d|3tMnMUM',t): print(t[max(0,m.start()-600):m.end()+200],'\n---')
E
for u in CogPDEEG PDCogNetworks Anjum2020; do echo "== $u"; curl -sSIL -m 40 https://bit.ly/$u | grep -iE '^HTTP|^location|^content-(type|length|disp)'; done
```

Result: the fetched text is not kept.

**Agent**

The lab page has a zip for this paper. It may hold data as well as code, so I'll read its index by HTTP range, print only the code files, and fetch only those.

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat > rz.py <<'E'
import urllib.request,zipfile,io,sys,os,collections
U=sys.argv[1]
class R(io.RawIOBase):
    def __init__(s):
        r=urllib.request.urlopen(urllib.request.Request(U,headers={'Range':'bytes=0-0','User-Agent':'curl/8'}))
        s.u=r.url; print(r.status,r.headers.get('Content-Range')); s.n=int(r.headers['Content-Range'].split('/')[1]); s.p=0
    def seekable(s):return True
    def readable(s):return True
    def tell(s):return s.p
    def seek(s,o,w=0): s.p=o if w==0 else (s.p+o if w==1 else s.n+o); return s.p
    def readinto(s,b):
        if s.p>=s.n or not len(b): return 0
        e=min(s.n,s.p+len(b))-1
        d=urllib.request.urlopen(urllib.request.Request(s.u,headers={'Range':f'bytes={s.p}-{e}','User-Agent':'curl/8'})).read()
        b[:len(d)]=d; s.p+=len(d); return len(d)
z=zipfile.ZipFile(io.BufferedReader(R(),1<<18))
CODE=('.m','.r','.rmd','.py','.ipynb','.txt','.md','.mlx','.docx')
print(collections.Counter(os.path.splitext(i.filename)[1].lower() for i in z.infolist()))
out=sys.argv[2]
for i in z.infolist():
    if i.filename.lower().endswith(CODE) and '__MACOSX' not in i.filename:
        print(i.file_size,i.date_time[:3],i.filename)
        if i.filename.lower().endswith(('.m','.r','.rmd','.py','.md')) and i.file_size<3e5:
            z.extract(i,out)
E
mkdir -p ../dl/lab; python3 -I rz.py 'https://www.dropbox.com/scl/fi/a5ib07b51iutjrr20dryx/public-folder-Fahim-Anjum.zip?rlkey=ulq1416i7l9fi0ckxooakzzh1&dl=1' ../dl/lab | head -150
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/code/rz.py", line 16, in <module>
    z=zipfile.ZipFile(io.BufferedReader(R(),1<<18))
                                        ~^^
  File "/tmp/claude-1001/code/rz.py", line 6, in __init__
    s.u=r.url; print(r.status,r.headers.get('Content-Range')); s.n=int(r.headers['Content-Range'].split('/')[1]); s.p=0
                                                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'split'
200 None
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dl; curl -sSIL -m 60 'https://www.dropbox.com/scl/fi/a5ib07b51iutjrr20dryx/public-folder-Fahim-Anjum.zip?rlkey=ulq1416i7l9fi0ckxooakzzh1&dl=1' | cut -c1-200 | grep -iE '^HTTP|location|content|range'; curl -sSL -m 60 -r 0-600 'https://www.dropbox.com/scl/fi/a5ib07b51iutjrr20dryx/public-folder-Fahim-Anjum.zip?rlkey=ulq1416i7l9fi0ckxooakzzh1&dl=1' | head -c 600 | strings | head; curl -sSL -m 60 'https://www.dropbox.com/scl/fi/a5ib07b51iutjrr20dryx/public-folder-Fahim-Anjum.zip?rlkey=ulq1416i7l9fi0ckxooakzzh1&dl=0' | grep -oiE '<title>[^<]*|deleted|no longer|not found|expired' | sort | uniq -c
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code; for u in https://bit.ly/33AAL2d http://bit.ly/2QD3N7j https://bit.ly/Anjum2020; do L=$(curl -sSI -m 40 $u | grep -i ^location | tr -d '\r' | cut -d' ' -f2-); echo "=== $u -> $L"; L1=$(echo "$L" | sed 's/dl=0/dl=1/; s/ /%20/g'); d=../dl/$(basename $u); mkdir -p $d; timeout 600 python3 -I rz.py "$L1" $d 2>&1 | tail -80 | cut -c1-200; done
```

**Agent calls Bash**

```bash
grep -n "Anjum\|LEAPD\|Linear predictive\|depression" paper/*.txt | grep -E "^[0-9]+:.{0,400}$" | tail -8; tail -c 14000 paper/*.txt | grep -iE "anjum|espinoza" ; curl -sS -m 30 "https://api.github.com/search/repositories?q=user:MDFahimAnjum" | grep -c full_name; curl -sS -m 40 https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{dataset(id:\"ds004584\"){latestSnapshot{tag description{Name ReferencesAndLinks DatasetDOI} readme}}}"}'
```

```
=== https://bit.ly/33AAL2d -> https://www.dropbox.com/sh/im5s6111qdqniq6/AACAMgMaVgMpx3of00JkmHd8a?dl=0
200 None
Traceback (most recent call last):
  File "/tmp/claude-1001/code/rz.py", line 16, in <module>
    z=zipfile.ZipFile(io.BufferedReader(R(),1<<18))
                                        ~^^
  File "/tmp/claude-1001/code/rz.py", line 6, in __init__
    s.u=r.url; print(r.status,r.headers.get('Content-Range')); s.n=int(r.headers['Content-Range'].split('/')[1]); s.p=0
                                                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'split'
=== http://bit.ly/2QD3N7j -> https://www.dropbox.com/s/neaxtum8zb9xmnc/Data and Code.zip?dl=0
1050 (2020, 4, 4) sharable code/Vanneste 2018/Code/sLoretaoutputFiles/913_1_128_PD_REST-LogVoxW-sLorRoi.txt
1050 (2020, 4, 4) sharable code/Vanneste 2018/Code/sLoretaoutputFiles/914_1_128_PD_REST-LogVoxW-sLorRoi.txt
690 (2019, 2, 5) sharable code/Vanneste 2018/Code/wekaFiles/import to weka/boxplotCustom.m
1767 (2020, 4, 4) sharable code/Vanneste 2018/Code/wekaFiles/import to weka/classification_step.m
3165 (2020, 4, 4) sharable code/Vanneste 2018/Code/wekaFiles/import to weka/import_for_weka.m
29558 (2019, 1, 31) sharable code/Vanneste 2018/Code/wekaFiles/import to weka/New Result after 64 chanel and 1024 length.txt
1050 (2020, 4, 4) sharable code/Vanneste 2018/Code/wekaFiles/import to weka/outputFrom sLoreta/801_1_128_PD_REST-LogVoxW-sLorRoi.txt
1050 (2020, 4, 4) sharable code/Vanneste 2018/Code/wekaFiles/import to weka/outputFrom sLoreta/802_2_128_PD_REST-LogVoxW-sLorRoi.txt
1050 (2020, 4, 4) sharable code/Vanneste 2018/Code/wekaFiles/import to weka/outputFrom sLoreta/804_1_128_PD_REST-LogVoxW-sLorRoi.txt
[... 153 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/dl/2QD3N7j; find . -type f | grep -v -E 'Vanneste|Yuvaraj' | head -80; grep -rlE "lpc\(|svd\(|pca\(" . | head -40
```

```
./Dataset/UNMDataset/Jim_rest_data_organizerEYESOPEN.m
./Dataset/UNMDataset/Jim_rest_data_organizerEYESCLOSED.m
./Dataset/UNMDataset/Jim_rest_data_organizer.m
./Dataset/IowaDataset/CodesForProcess/EEGProjectDataProcess-master/README.md
./Dataset/IowaDataset/CodesForProcess/EEGProjectDataProcess-master/ImporterWithGUI.m
./Dataset/IowaDataset/CodesForProcess/EEGProjectDataProcess-master/OrganizerWithGUI.m
./Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/Contents.m
./Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/popfunc/eeg_mergechan.m
./Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/popfunc/pop_select.m
./Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/popfunc/pop_plottopo.m
./Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/popfunc/eeg_oldica.m
./Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/popfunc/pop_prop.m
./Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/popfunc/pop_chancenter.m
./Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/popfunc/eeg_interp.m
./Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/popfunc/pop_reref.m
./Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/popfunc/pop_topochansel.m
./Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/popfunc/pop_compareerps.m
./Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/popfunc/pop_newset.m
./Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/popfunc/eeg_timeinterp.m
./Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/popfunc/pop_selectevent.m
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dl/2QD3N7j; find . -type f -not -path '*eeglab_current*' | grep -v -E 'sLoreta|loreta' | grep -iE "sharable code|2020|LPC|LEAPD" | grep -v -E "Vanneste|Yuvaraj"| head -60; grep -rlE "\blpc\(|butter\(|LEAPD" . --include=*.m --exclude-dir=eeglab_current | head -30; ls "sharable code"; cat $TMPDIR/dl/Anjum2020/*/Codes/for_response/{myeegfilt,de_noise,psd_signal,power_calc,LPC1stOrder}.m
```

```
./sharable code/UNM_OFFresult/Code/FilterDataNewGeneralized.m
./sharable code/UNM_OFFresult/Code/performance_evaluation.m
./sharable code/UNM_OFFresult/Code/create_filter.m
./sharable code/UNM_OFFresult/Code/PreFilterDataNewGeneralized.m
./sharable code/UNM_OFFresult/Code/kfold_acc_helper_funcOriginal.m
./sharable code/UNM_OFFresult/Code/kfold_acc_helper_func.m
./sharable code/UNM_OFFresult/Code/training_test_get_fold.m
./sharable code/UNM_OFFresult/Code/arburg_ongpu.m
./sharable code/UNM_OFFresult/Code/pca2.m
./sharable code/UNM_OFFresult/Code/hyperplane_finder.m
./sharable code/UNM_OFFresult/Code/lpf_smooth_x4.m
./sharable code/UNM_OFFresult/Code/parfor_wait.m
./sharable code/UNM_OFFresult/Code/data_load.m
./sharable code/UNM_OFFresult/Code/data_loadOFF.m
./sharable code/UNM_OFFresult/Code/performance_helperON.m
./sharable code/UNM_OFFresult/Code/data_formatter.m
./sharable code/UNM_OFFresult/Code/performance_helper.m
./sharable code/UNM_OFFresult/Code/hyperplane_classifier.m
./sharable code/UNM_OFFresult/Code/combined_classifier.m
./sharable code/UNM_OFFresult/Code/YWcalculateGeneralized.m
[... 187 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dl; cat LiPCoT/data/raw/description.txt "LightCNNforPD/MatLab Codes/matlab_process.m" LightCNNforPD/data/raw/description.txt; cat LiPCoT/data/processed/description.txt | head -20; L=$(curl -sSI -m 40 https://bit.ly/33AAL2d | grep -i ^location | tr -d '\r' | cut -d' ' -f2-); curl -sSIL -m 40 "${L%dl=0}dl=1" | grep -iE '^HTTP|content-length|disposition' ; curl -sSL -m 40 "$L" | grep -oiE '<title>[^<]*'
```

**Agent calls Bash**

```bash
cat tools/claims_check.py | sed -n '80,200p'; cat claims/washington-2024.yaml | head -90; ls docs; git status --short | head
```

Result: the fetched text is not kept.

```
texts = [t for p in paper_paths for t in flattenings(p.read_text(encoding="utf-8", errors="replace"))]
    problems = 0
    for err in schema("claims").iter_errors(_plain(doc)):
        print("SCHEMA", "/".join(str(x) for x in err.path) or "(top level)", err.message)
        problems += 1
    quotes = values = 0
    for c in doc.get("claims", []):
        if c.get("quote"):
            quotes += 1
            if not quote_found(c["quote"], texts):
                print("QUOTE NOT FOUND", c["id"])
                problems += 1
        for s in c.get("statistics", []):
            for v in [s.get("p")] + ([s["ci"]["low"], s["ci"]["high"]] if "ci" in s else []):
                if v is None:
                    continue
                values += 1
                if not any(f in t for f in printed_forms(v) for t in texts):
                    print("VALUE NOT FOUND (confirm by reading)", c["id"], v)
                    problems += 1
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/dl/2QD3N7j/sharable code"; ls */Code | head -150; cd "Best Channel Selection OptVer/Code"; for f in create_filter FilterDataNewGeneralized PreFilterDataNewGeneralized YWcalculateGeneralized pca2 hyperplane_finder hyperplane_classifier combined_classifier best_channel_finder training_test_get_fold data_splitter_CV kfold_acc_helper_func; do echo "##### $f"; cat $f.m 2>/dev/null; done; cat ../../"Fig 1/code/"{power_finder,power_helper,psd_signal}.m
```

```
Best Channel Selection OptVer/Code:
FilterDataNewGeneralized.m
PreFilterDataNewGeneralized.m
YWcalculateGeneralized.m
arburg_ongpu.m
best_channel_finder.m
create_filter.m
data_formatter.m
data_load.m
data_splitter_CV.m
file_load.m
hyperparameter_finder.m
hyperplane_classifier.m
hyperplane_finder.m
kfold_cv.m
lpf_smooth_x4.m
parfor_wait.m
pca2.m
training_test_get_fold.m

[... 533 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 90,330p claims/washington-2024.yaml
```

```
#   before or after the blocks is not said, and is taken from the recorded onsets if there are any,
#   otherwise both are run. Onsets are shifted by the five volumes removed.
# - Tolerances. For a mean correlation, the half width of the 95% interval that its printed variance
#   implies with nine bats (2.306 times the square root of variance over 9, rounded to two
#   decimals). For means over jack-knife runs, the printed SD. Everything else 10%.
#
# Inconsistencies in the paper, named in the claims they touch.
# - Methods, Preprocessing, says eight bats were used for rsfMRI; Animals, Results and every figure
#   say nine. Nine is taken as the paper's sample.
# - Results say Te-OC-IC falls below the seed threshold in 6 of 9 bats; Figure S23D shows 7.
# - Results say PCC-RSC-IC-Hpc is more connected to ACC than the cochlear nucleus is in all bats;
#   Figure S23A shows one bat at about -2.9, below its cochlear nucleus values.
# - The bats listed for Far-Left-AC are 1, 3, 4 and 9 in the Results; the Figure S28 legend repeats
#   the list of Quasi-Left-AC. For the three added networks the Results call the listed bats a
#   "required inclusion", but the counts (five bats listed, 5 of 9 runs) and the legend's "exclusion of
#   Bats 1 and 3" and "exclusion of Bat 4" show that they are the bats left out of the runs in which
#   the network appears.
# - The Results list LAPC, L-Hpc-MGB and CG-CN-LL among the ten networks with more than 5% of the
#   cingulate cortex on both sides. The bars of Figures S9, S11 and S15 put the right side at about 4%,
#   0% and 0%, and those of Figures S10 and S14 put Te-OC-IC and MGB-Dien, which are not listed, above
[... 221 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/dl/2QD3N7j/sharable code/EyesOpenAnalysis OptVer/Code"; for f in lpf_smooth_x4 hyperparameter_finder kfold_cv combined_classifier kfold_acc_helper_func performance_evaluation performance_helper data_formatter data_load; do echo "##### $f"; cat $f.m; done; head -40 arburg_ongpu.m; cat "../../Fig Supp A3/Code/"{yw2psd,PSD_LPC_inspection}.m; cat "../../Fig 1/code/display_psdB.m" | head -60
```

```
##### lpf_smooth_x4
%% this is SMOOTH filter for X. each collum of X is considered a DTS
% Fahim Anjum ------ filter is the filter design :
% each row is one band pass filter: [start frequ end freq  (0 stop band)/(1 pass band)]
% inf means the maximum freq.
% for example, a low pass filter at 15Hz : [0 15 1; 15 inf 0]
% another way: [15 inf 0] (because by default filter is all pass)
% Fs is the sampling freq (Hz)
% s=1 shows the plot
%
% log: edited 2/8/17 - now it outputs real valued series
% log edited 2/90/17- corrected for odd stop band middle value
% log edited 2/10/17- corrected the stop band
%%

function y=lpf_smooth_x4(X,Fs,filtr,s)

%make the signal odd length
if mod(size(X,1),2)==0
    X=X(2:end,:);
[... 783 more lines not kept]
```

**Agent calls Bash**

```bash
P=$(ls paper/*.txt); python3 - "$P" <<'E'
import sys,re
t=open(sys.argv[1]).read()
for k in ['partial η','4 × 10','9 × 10','3 × 10','z = −4.4','p value = 0.98','p value = 0.86','p value = 0.77','likelihood ratio']:
    for m in re.finditer(k,t): print(k,'|',repr(re.sub(r'\\documentclass.*?end\{document\}','<TEX>',t[max(0,m.start()-160):m.end()+80])))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/dl; mkdir -p figs; for i in 1 2 3; do curl -sSL -m 50 -o figs/f$i.png -w '%{http_code} %{content_type} %{size_download}\n' "https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41531-023-00602-0/MediaObjects/41531_2023_602_Fig${i}_HTML.png" & done; wait; file figs/*; pwd; python3 -c "import PIL; print(PIL.__version__)"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/dl/figs; curl -sSL -m 50 -A 'Mozilla/5.0' -o pmc.html -w '%{http_code} %{size_download}\n' https://pmc.ncbi.nlm.nih.gov/articles/PMC10764756/ ; grep -oE 'https://cdn[^"]+\.(jpg|png)' pmc.html | sort -u | head; curl -sSL -m 50 -o n.html -w '%{http_code} %{size_download}\n' https://www.nature.com/articles/s41531-023-00602-0; grep -oE '//media[^" ]+Fig[0-9]_HTML[^" ]*' n.html | sort -u | head; curl -sSL -m 50 -o ep.zip -w 'epmc %{http_code} %{content_type} %{size_download}\n' "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10764756/supplementaryFiles?includeInlineImage=true"; curl -sSL -m 30 "https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id=PMC10764756" | head -c 800
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/dl/figs; for v in 1; do timeout 20 curl -sS -m 18 "https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC10764756" | tr '>' '\n' | grep -E '^PMC' | head -40; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/dl/figs; B=https://pmc-oa-opendata.s3.amazonaws.com/PMC10764756.1; for f in 41531_2023_602_Fig2_HTML.jpg 41531_2023_602_Fig3_HTML.jpg PMC10764756.1.pdf; do curl -sS -m 50 -o $f -w "$f %{http_code} %{size_download}\n" $B/$f & done; wait; file *.jpg *.pdf; pwd
```

```
41531_2023_602_Fig3_HTML.jpg 200 178843
41531_2023_602_Fig2_HTML.jpg 200 297716
PMC10764756.1.pdf 200 13595928
41531_2023_602_Fig2_HTML.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 96x96, segment length 16, baseline, precision 8, 765x1004, components 3
41531_2023_602_Fig3_HTML.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 96x96, segment length 16, baseline, precision 8, 800x780, components 3
PMC10764756.1.pdf:            PDF document, version 1.4
/tmp/claude-1001/dl/figs
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dl/figs/41531_2023_602_Fig2_HTML.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dl/figs/41531_2023_602_Fig3_HTML.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dl/figs/PMC10764756.1.pdf",
 "pages": "5-7"
}
```

```
pdftoppm is not installed. Install poppler-utils (e.g. `brew install poppler` or `apt-get install poppler-utils`) to enable PDF page rendering.
```

**Agent**

The figure images came through, and Fig. 2d gives each electrode's band. Now writing the file.

**Agent calls Bash**

```bash
cat > claims/anjum-2024.yaml <<'EOF'
# Claims for Anjum, Espinoza, Cole, Singh, May, Uc, Dasgupta & Narayanan (2024), "Resting-state EEG
# measures cognitive impairment in Parkinson's disease", npj Parkinson's Disease,
# doi:10.1038/s41531-023-00602-0, tested on OpenNeuro ds004584.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record as served by PubMed Central (PMC10764756, open access JATS), main
# text, Methods, legends and tables, in paper/10.1038-s41531-023-00602-0.txt; and the supplement
# (Supplementary Tables 1 and 2, Supplementary Figures 1 to 3, legend and one frame of Supplementary
# Video 1) in the PDF beside it. No PDF of the main text was supplied, so the images of Figures 2 and
# 3 were read from PMC's open access bucket (pmc-oa-opendata, PMC10764756.1). The Reporting Summary
# and the video itself were not read; no claim rests on them. The reference list is empty in the text.
#
# Code. The paper's Code availability names https://github.com/MDFahimAnjum and
# http://narayanan.lab.uiowa.edu. On 2026-12-29 neither gave the code of this paper. None of the
# GitHub account's repositories holds LEAPD code, and the lab site's link for this paper
# (bit.ly/CogPDEEG, a Dropbox zip) says the file was deleted. The same lab page links the code of the
# group's 2020 LEAPD paper ("Linear predictive coding distinguishes spectral EEG features of
# Parkinson's disease"; bit.ly/2QD3N7j, "Data and Code.zip", folder "sharable code", MATLAB files dated
# 2019 and 2020, no commit). It was read and is called "the 2020 code" below. It is the code of an
# earlier paper, not of this one, so it is used only where this paper is silent, after the Methods, and
# each use is named. Only its code files were opened. The site's link for the group's depression paper
# (bit.ly/33AAL2d, 7.4 GB) was not read.
#
# The dataset. By its archive title and description, OpenNeuro ds004584 ("Rest eyes open") holds
# eyes-open resting EEG of 149 subjects, 100 with Parkinson's disease (PD) and 49 controls. No data
# file was opened by this reader. The description does not mention the 32 out-of-sample participants.
#
# Data the paper used, as it reports them.
# - 100 PD participants and 49 demographically matched controls, University of Iowa, 2017 to 2022, PD
#   participants on their usual medication. 32 further PD participants from the trial NCT03808675 as an
#   out-of-sample test.
# - Resting EEG, eyes open, a few minutes (2.60 min in PD, 2.83 min in controls, Table 1), 64-channel
#   actiCAP, Brain Vision, 500 Hz, 0.1 Hz high pass, online reference Pz. 60 electrodes used; Iz, I1
#   and I2 left out.
# - Per participant: group, sex, age, MoCA; five NIH-Toolbox tests (PVT, PCPST for 94 PD and 46
#   controls; DCCST, FICAT, PSMT for 93 PD and 46 controls); UPDRS III, disease duration, LEDD, GDS.
# - Cognitive impairment is MoCA < 26 (64 participants, 53 PD and 11 controls), normal is MoCA >= 26
#   (85 participants, 47 PD and 38 controls).
#
# Method details used throughout, cited by letter in the criteria.
# - E, preprocessing (Methods, EEG recordings). 60 electrodes; each electrode's series divided by the
#   square root of its total energy; line noise at 60, 180 and 200 Hz removed in the frequency domain by
#   FFT; no other cleaning, no re-referencing mentioned, so none is applied. The width of the removed
#   bands is not given; the 2020 code (data_load.m, lpf_smooth_x4.m) replaces 57 to 63, 177 to 183 and
#   197 to 203 Hz by the neighbouring Fourier values, after normalizing, and that is used. It touches
#   only the gamma band. The full recording is used, as no trimming is described.
# - S, spectral power (Methods, Performance evaluation). Power in delta (1 to 4 Hz), theta (4 to 8),
#   alpha (8 to 13), beta (13 to 30) and gamma (31 to 100) at each of the 60 electrodes, after E, and
#   the log ratio of alpha to theta power. The spectral estimator is not given. The 2020 code uses
#   Welch's method with 600-sample windows, 300 overlap and 600-point FFT (display_psdB.m) and
#   trapezoidal integration over the band (power_finder.m), and that is used. Open, with two readings.
#   (S-a) band power of the series normalized as in E, which is what the Methods describe and the
#   reading best supported; (S-b) the spectrum divided further by its total area before
#   integration, as psd_signal.m of the 2020 code does. They differ because S-a depends on recording
#   length and S-b does not. The logarithm does not matter to a rank correlation.
# - R, correlation (Methods, Statistical analysis). Spearman partial correlation controlling for age
#   (Matlab partialcorr, R pcor), two-sided. No correction over electrodes is mentioned, so p-values are
#   uncorrected.
# - L, LEAPD index of one electrode (Methods, LEAPD: theoretical framework). Zero-phase 6th order
#   Butterworth bandpass; LPC of order K over the whole recording; in the training set, principal
#   components of the K coefficients in each class about that class's mean (equations 2 to 4); distance
#   from a participant's coefficients to the n-dimensional affine subspace of each class (equation 5);
#   index = distance to the impaired subspace over the sum of the two distances. Equations 5 and 6 as
#   lettered would put the distance to the normal subspace on top, which contradicts the text around
#   them ("high values corresponding to high cognitive scores"; index < 0.5 is closer to impairment)
#   and the Figure 1 legend, which letters the distances the other way. The text and legend are
#   followed. Not in the Methods, taken from the 2020 code: MATLAB butter(6, band) applied with filtfilt
#   (create_filter.m, FilterDataNewGeneralized.m), and Burg's estimator of the LPC coefficients
#   (YWcalculateGeneralized.m). The autocorrelation (Yule-Walker) estimator, the usual meaning of LPC,
#   is a variant to show.
# - H, parameters (Methods, theoretical framework, last paragraphs). For each electrode, exhaustive
#   search over the band (between 2 and 34 Hz), K (2 to 10) and n (below K), maximizing the
#   Spearman correlation of the held-out single-electrode index with the score in one round of 10-fold
#   cross-validation over the 149 participants; then the eight electrodes with the highest correlation.
#   These are then fixed for every analysis. So electrodes and parameters are chosen on the same
#   participants that later test them; that is the paper's procedure and is followed as written. Open
#   details: the step of the band edges and the narrowest band allowed (neither given; 1 Hz steps and
#   bands wider than 4 Hz, as in hyperparameter_finder.m of the 2020 code); and whether the correlation
#   maximized is age-adjusted, with two readings, (H-a) as in R, since Methods, Performance evaluation,
#   says LEAPD performance was quantified with the age-adjusted correlation, the reading best
#   supported; (H-b) plain Spearman, as the Methods word the cost function.
#   Of the chosen parameters the paper prints the eight electrodes (P8, PO7, CP1, CP2, P6, O2, P4,
#   F4), the band and order of P8 (2 to 29 Hz, order 7, Figure 2e legend) and the bands as bars (Figure
#   2d). Orders of the other electrodes and all n are not given. A run with the paper's eight electrodes
#   and bands, searching only K and n, is shown as a variant, and does not decide.
# - G, combined index. Geometric mean of the single-electrode indices of the eight electrodes (equation
#   7). The 2020 code (combined_classifier.m) takes the geometric mean of index/(1 - index) and converts
#   back; that is a variant to show, the Methods come first.
# - V, validation (Methods, Performance evaluation). Leave-one-out (LOOCV), and 5-fold and 10-fold, each
#   in 100 rounds of shuffling. In each fold the class subspaces are refitted on the training
#   participants with the parameters of H. The held-out indices are pooled before a statistic is
#   computed. For the k-fold schemes the F-statistics of Supplementary Table 1 fit regressions over the
#   14,900 pooled indices (R2 0.37 gives F near 8750, printed 8800.46). Whether folds are stratified is
#   not said; the 2020 code stratifies by class (cvpartition on the classes) and that is used. The seed
#   is a standard choice.
#   PD-only and controls-only results are the same held-out indices, taken from the run on all 149
#   participants and split by group. Table 2 shows it. Its percentages give 44 of 53 and 7 of 11 impaired
#   detected, and 35 of 47 and 33 of 38 normal, which add up to the 51 of 64 and 68 of 85 of Figure 3d.
# - D, detection. Impairment is called when the index is below 0.5; the positive class is impairment;
#   AUC is of the combined index against MoCA-defined class.
# - Q, regression (Methods, Performance evaluation; Table 2; Figure 3a). The index is the response and
#   MoCA the predictor. The Table 2 footnote calls the index the predictor, but RMSE of 0.12 "of the
#   combined LEAPD index", negative AIC and the axes of Figure 3a fit only the index as response. The
#   quadratic model adds MoCA squared.
# - N, NIH-Toolbox indices (Methods, last paragraph of the theoretical framework; Supplementary Figure
#   2 legend). For each test, L, H, G and V are run anew with classes split at the median score of all
#   participants with that test. Open, with readings. Side of the median: (N-a) scores at the median go
#   to the high group, as for MoCA, whose median is 26 and whose normal group is 26 and above, the
#   reading best supported; (N-b) to the low group. Number of electrodes combined: (N-1) eight, as for
#   MoCA, the only number the text gives; (N-2) the electrodes marked white in Supplementary Figure
#   2, which look fewer than eight in some panels. N-1 is best supported by the text.
# - X, randomization (Methods, Performance evaluation; Supplementary Table 2). Scores are shuffled among
#   all participants, classes follow the shuffled scores (the control percentages of Supplementary Table
#   2 give 22 impaired and 27 normal, so classes did move), parameters stay as in H, and LOOCV is run.
#   Ages stay with the participants, as only scores are shuffled. The paper reports one shuffle; its
#   seed cannot be known and one shuffle can be significant by chance. So 100 shuffles are run and the
#   median decides. That number is this file's choice and not the paper's.
#
# Rule for open details. Each criterion names the readings that apply. The outcome is the one they all
# give; where they differ, the reading marked best supported decides, as an assumption, and all are shown.
#
# Tolerances are 10% of the printed value. The paper's "±" values are spreads over cross-validation
# schemes (or over subsamples), not the uncertainty of an estimate, and are not used as tolerances.
#
# Inconsistencies in the paper, named in the claims they touch.
# - Equations 5 and 6 against the text and Figure 1 legend (L above).
# - Figure 2d draws the P8 band from about 1 to 30 Hz; the legends of Figures 1c and 2e say 2 to 29 Hz. Its
#   CP2 bar ends near 35 Hz and several bars start below 2 Hz, outside the 2 to 34 Hz searched.
# - DCCST with beta power at PO8, rho = 0.23, is printed with p < 0.001; with 139 participants a rho of
#   0.23 has p near 0.007.
# - Figure 3b legend says every comparison has rank-sum p < 0.001; the figure marks no difference for the
#   shuffled data and the Results give p = 0.86.
# - Partial eta squared of 0.28 does not follow from F(1,91) = 63.9, which gives 0.41.
schema_version: 2
paper: doi:10.1038/s41531-023-00602-0
claims:
- id: methods-impairment-counts
  statement: >-
    By MoCA (score below 26), 53 of the 100 PD participants and 11 of the 49 controls are cognitively
    impaired; the median MoCA of all 149 is 26, with a range of 22 to 30 in controls and 9 to 30 in PD.
  source: Methods, Participants and cognitive measures, paragraph 1; Table 1
  quote: >-
    Among the 149 participants, 53 PD and 11 control participants had MoCA-defined cognitive impairment
    (MoCA score <26). ... The median MoCA score among the 149 participants was 26, and the range for
    controls was 22–30 while the range for PD participants was 9–30.
  expected:
  - quantity: PD participants with MoCA below 26
    value: 53
    tolerance: 5.3
    unit: participants
  - quantity: controls with MoCA below 26
    value: 11
    tolerance: 1.1
    unit: participants
  - quantity: median MoCA of all participants
    value: 26
    tolerance: 0
  criterion: >-
    Counted from the MoCA scores with the cutoff of the Methods. The median has no tolerance, as it is an
    integer score that also is the class cutoff. Reproduced when all three values hold; the ranges are
    shown.
- id: table1-moca-lower-in-pd
  statement: >-
    MoCA scores are lower in PD participants (24.31, SD 4.02) than in controls (26.67, SD 1.86).
  source: Table 1, row MoCA, columns PD and Control of the 149 participants
  inferred: >-
    Numbers and significance marks from Table 1; no sentence of the text states the comparison.
  statistics:
  - test: two-sided Wilcoxon rank-sum test
    p: 0.001
    p_relation: "<"
    n: 100 PD and 49 controls
  expected:
  - quantity: mean MoCA, PD
    value: 24.31
    tolerance: 2.43
  - quantity: mean MoCA, controls
    value: 26.67
    tolerance: 2.67
  criterion: >-
    Two-sided Wilcoxon rank-sum test (Table 1 legend; Methods, Statistical analysis). Reproduced when p <
    0.001, PD is lower and both means are within tolerance; partially reproduced when PD is lower with p
    < 0.05 only.
- id: table1-nih-lower-in-pd
  statement: >-
    PD participants score lower than controls on all five NIH-Toolbox cognitive tests.
  source: Table 1, rows NIH PVT, PCPST, DCCST, FICAT and PSMT, columns PD and Control
  inferred: >-
    Numbers and significance marks from Table 1; no sentence of the text states the comparisons.
  statistics:
  - about: PVT, PD against controls
    test: two-sided Wilcoxon rank-sum test
    p: 0.01
    p_relation: "<"
    n: 94 PD and 46 controls
  - about: PCPST, PD against controls
    test: two-sided Wilcoxon rank-sum test
    p: 0.001
    p_relation: "<"
    n: 94 PD and 46 controls
  - about: DCCST, PD against controls
    test: two-sided Wilcoxon rank-sum test
    p: 0.01
    p_relation: "<"
    n: 93 PD and 46 controls
  - about: FICAT, PD against controls
    test: two-sided Wilcoxon rank-sum test
    p: 0.001
    p_relation: "<"
    n: 93 PD and 46 controls
  - about: PSMT, PD against controls
    test: two-sided Wilcoxon rank-sum test
    p: 0.001
    p_relation: "<"
    n: 93 PD and 46 controls
  criterion: >-
    Two-sided Wilcoxon rank-sum test per test score (Table 1 legend). Reproduced when PD is lower with p <
    0.05, the largest level the table marks, on all five; partially reproduced on three or four. The
    means are shown beside the table's.
- id: fig2a-beta-power
  statement: >-
    MoCA scores correlate with higher beta (13 to 30 Hz) power in the central-parietal region, most
    strongly at P4 (rho = 0.37), the strongest correlation of any band.
  source: Results, Correlation of EEG spectral features and LEAPD with cognitive measures, paragraph 1; Figure 2a
  quote: >-
    MoCA score showed statistically significant correlations with increased beta (13–30 Hz) power in
    central-parietal region (highest at P4: rho = 0.37, p value < 0.001, Fig. 2a )
  statistics:
  - test: age-adjusted Spearman partial correlation, at P4
    statistic: rho = 0.37
    p: 0.001
    p_relation: "<"
    n: 149 participants
  expected:
    quantity: age-adjusted Spearman rho of MoCA with beta power at P4
    value: 0.37
    tolerance: 0.037
  criterion: >-
    E, S and R (header), under readings S-a and S-b. Reproduced when rho at P4 is within tolerance with p
    < 0.001. Partially reproduced when rho at P4 is positive with p < 0.05 but outside tolerance. The
    electrode with the highest rho and the map are shown.
- id: fig2a-alpha-power
  statement: >-
    MoCA scores correlate with higher alpha (8 to 13 Hz) power in the parietal region, most strongly at P2
    (rho = 0.29).
  source: Results, Correlation of EEG spectral features and LEAPD with cognitive measures, paragraph 1; Figure 2a
  quote: >-
    increased alpha (8–13 Hz) power in parietal region (highest at P2: rho = 0.29, p value < 0.001)
  statistics:
  - test: age-adjusted Spearman partial correlation, at P2
    statistic: rho = 0.29
    p: 0.001
    p_relation: "<"
    n: 149 participants
  expected:
    quantity: age-adjusted Spearman rho of MoCA with alpha power at P2
    value: 0.29
    tolerance: 0.029
  criterion: >-
    E, S and R (header), under readings S-a and S-b. Reproduced when rho at P2 is within tolerance with p
    < 0.001. Partially reproduced when it is positive with p < 0.05 but outside tolerance. The electrode
    with the highest rho is shown.
- id: fig2a-gamma-power
  statement: >-
    MoCA scores correlate with higher gamma (31 to 100 Hz) power in the central-parietal region, most
    strongly at C4 (rho = 0.25).
  source: Results, Correlation of EEG spectral features and LEAPD with cognitive measures, paragraph 1; Figure 2a
  quote: >-
    increased gamma (31–100 Hz) power in central-parietal region (highest at C4: rho = 0.25, p value =
    0.002)
  statistics:
  - test: age-adjusted Spearman partial correlation, at C4
    statistic: rho = 0.25
    p: 0.002
    n: 149 participants
  expected:
    quantity: age-adjusted Spearman rho of MoCA with gamma power at C4
    value: 0.25
    tolerance: 0.025
  criterion: >-
    E, S and R (header), under readings S-a and S-b. The width of the line-noise band removed near 60 Hz
    comes from the 2020 code (E). Reproduced when rho at C4 is within tolerance with p < 0.05. Partially
    reproduced when it is positive with p < 0.05 but outside tolerance. The electrode with the highest rho
    is shown.
- id: fig2a-delta-power
  statement: >-
    MoCA scores correlate with higher delta (1 to 4 Hz) power in the central-parietal region, most strongly
    at P2 (rho = 0.25).
  source: Results, Correlation of EEG spectral features and LEAPD with cognitive measures, paragraph 1; Figure 2a
  quote: >-
    increased delta (1–4 Hz) power in central-parietal region (highest at P2: rho = 0.25, p value = 0.002)
  statistics:
  - test: age-adjusted Spearman partial correlation, at P2
    statistic: rho = 0.25
    p: 0.002
    n: 149 participants
  expected:
    quantity: age-adjusted Spearman rho of MoCA with delta power at P2
    value: 0.25
    tolerance: 0.025
  criterion: >-
    E, S and R (header), under readings S-a and S-b. Reproduced when rho at P2 is within tolerance with p
    < 0.05. Partially reproduced when it is positive with p < 0.05 but outside tolerance. The electrode
    with the highest rho is shown.
- id: fig2a-theta-power
  statement: >-
    MoCA scores correlate with lower theta (4 to 8 Hz) power in the left frontal region (F5, rho = -0.17).
  source: Results, Correlation of EEG spectral features and LEAPD with cognitive measures, paragraph 1; Figure 2a
  quote: >-
    reduced theta (4–8 Hz) power in left frontal region (F5: rho = −0.17, p value = 0.04)
  statistics:
  - test: age-adjusted Spearman partial correlation, at F5
    statistic: rho = -0.17
    p: 0.04
    n: 149 participants
  expected:
    quantity: age-adjusted Spearman rho of MoCA with theta power at F5
    value: -0.17
    tolerance: 0.017
  criterion: >-
    E, S and R (header), under readings S-a and S-b. Reproduced when rho at F5 is within tolerance with p
    < 0.05. Partially reproduced when it is negative with p < 0.05 but outside tolerance.
- id: fig2b-alpha-theta-ratio
  statement: >-
    The log ratio of alpha to theta power correlates with MoCA at electrodes in almost all regions, most
    strongly at P4 (rho = 0.36), the electrode where beta power also correlates best.
  source: Results, Correlation of EEG spectral features and LEAPD with cognitive measures, paragraph 1; Figure 2b
  quote: >-
    The alpha/theta ratio showed a statistically significant correlation in almost all regions with MoCA
    (highest at P4: rho = 0.36 p value < 0.001, Fig. 2b ). Furthermore, the highest correlation in beta
    power and alpha/theta ratio were both in the parietal region (P4)
  statistics:
  - test: age-adjusted Spearman partial correlation, at P4
    statistic: rho = 0.36
    p: 0.001
    p_relation: "<"
    n: 149 participants
  expected:
    quantity: age-adjusted Spearman rho of MoCA with the log alpha/theta ratio at P4
    value: 0.36
    tolerance: 0.036
  criterion: >-
    E, S and R (header); S-a and S-b give the same ratio. "Almost all regions" has no number; Figure 2b
    marks most electrodes behind the frontal rows and none in the front rows. Reproduced when rho at P4 is
    within tolerance with p < 0.001 and more than half of the 60 electrodes have p < 0.05 with positive
    rho. More than half is this file's operational form of the phrase. Partially reproduced when only the
    P4 part, or only the spread, holds.
- id: fig2c-single-electrode-leapd
  statement: >-
    LEAPD indices of single electrodes correlate with MoCA, with rho above 0.41 at eight electrodes (P8,
    PO7, CP1, CP2, P6, O2, P4 and F4), which are then used for the combined index.
  source: Results, Correlation of EEG spectral features and LEAPD with cognitive measures, paragraph 2; Figure 2c
  quote: >-
    LEAPD indices from single electrodes strongly correlated with MoCA score (Fig. 2c ; Spearman’s rho >
    0.41 noted for P8, PO7, CP1, CP2, P6, O2, P4, and F4). ... We selected these eight top-performing
    electrodes to calculate a combined LEAPD index across all participants.
  criterion: >-
    E, L and H (header), one round of 10-fold cross-validation over the 149 participants, readings H-a and
    H-b. The seed of the fold split can change the ranking, so several seeds are shown. Reproduced when all
    eight named electrodes reach rho above 0.369 (0.41 less 10%) and at least half of the eight best
    electrodes are among those named. Partially reproduced when all eight reach that rho but the ranking
    differs more, or when at least four of them reach it. The half is this file's choice, as the paper
    gives no measure of how stable the ranking is.
- id: fig2d-frequency-ranges
  statement: >-
    The bands that give the best single-electrode LEAPD correlation are broad at P6, CP1, CP2 and P8, and
    confined to lower frequencies at PO7, O2, P4 and F4.
  source: Results, Correlation of EEG spectral features and LEAPD with cognitive measures, paragraph 2; Figure 2d
  quote: >-
    The best-performing LEAPD frequency ranges for the central-parietal electrodes (P6, CP1, CP2, and P8)
    were broad while PO7, O2, P4, and F4 were focused on lower frequencies (Fig. 2d ).
  depends_on:
  - fig2c-single-electrode-leapd
  criterion: >-
    E, L and H (header), the best band of each named electrode, readings H-a and H-b. The bars of Figure
    2d, read by eye to about 0.5 Hz, span F4 2 to 10, P4 2 to 11, O2 1.5 to 15, P6 1 to 29, CP2 3 to 35,
    CP1 6 to 29, PO7 1.5 to 10 and P8 1 to 30 Hz, though the legend of Figure 2e gives P8 as 2 to 29 Hz.
    Reproduced when the upper edge is above 20 Hz at P6, CP1, CP2 and P8 and at or below 20 Hz at PO7, O2,
    P4 and F4 (20 Hz lies in the gap between the two sets in Figure 2d and is this file's cut). Partially
    reproduced when six or seven of the eight fall on their side.
- id: fig2e-spectral-differences
  statement: >-
    At a central-parietal electrode (P8), cognitively impaired and normal participants differ in EEG
    spectral density over a broad range, and the LPC spectra show this as shifted theta-alpha (7 to 13 Hz)
    and beta (13 to 25 Hz) peaks.
  source: Results, Correlation of EEG spectral features and LEAPD with cognitive measures, paragraph 2; Figure 2e
  quote: >-
    Differences in EEG spectral densities on a broad spectrum were evident in the data-driven
    central-parietal electrodes between cognitively impaired and cognitively normal participants, regardless
    of whether they had PD ... These differences were captured by the EEG spectral profiles of LPC models
    through the shift of oscillations in theta-alpha (7–13 Hz) and beta oscillations (13–25 Hz; Fig. 2e, f )
  criterion: >-
    P8, E and the filter and LPC of L with the band 2 to 29 Hz and order 7 (Figure 2e legend). The paper
    judges this by eye from group mean spectra and gives no test. In Figure 2e the LPC theta-alpha peak lies
    at a higher frequency in normal than in impaired participants, and the raw spectrum of normal
    participants is higher from about 10 Hz up. Reproduced when, in the group mean spectra, the LPC peak
    between 7 and 13 Hz is at a higher frequency in the normal group and the raw density of the normal
    group is higher over all of 13 to 29 Hz; partially reproduced when one of the two holds. The figure's
    arrow for beta points to a lower frequency in the normal group; that shift is shown and does not
    decide, as it is barely visible in the mean spectra. The same spectra within PD and within controls
    are shown.
- id: fig2f-theta-alpha-frequency
  statement: >-
    The frequency of the theta-alpha (7 to 13 Hz) oscillation captured by LPC at P8 rises with MoCA score
    (slope 0.9 MoCA points per Hz).
  source: Results, Correlation of EEG spectral features and LEAPD with cognitive measures, paragraph 2; Figure 2f
  quote: >-
    theta-alpha oscillation frequency and beta oscillation amplitude increased with MoCA scores (Fig. 2f ,
    MoCA vs theta-alpha oscillation frequency: ... β = 0.9, p value = 0.000009
  statistics:
  - test: linear regression of MoCA on theta-alpha oscillation frequency
    statistic: β = 0.9
    p: 0.000009
    n: 149 participants
  expected:
    quantity: slope of MoCA on theta-alpha oscillation frequency
    value: 0.9
    tolerance: 0.09
    unit: MoCA points per Hz
  criterion: >-
    P8, E, then filter and LPC as in L with 2 to 29 Hz and order 7 (Figure 2e legend, which Figure 2f
    refers to). MoCA is the response (Figure 2f, right). How the frequency of a mode is read from the LPC model is
    not said. Open, with two readings. (a) the frequency of the peak of the LPC spectrum in 7 to 13 Hz, as
    Figure 2e shows peaks, the best supported; (b) the angle of the complex pole of the LPC model in that
    range. A participant with no mode in range is left out and counted. Reproduced when the slope is
    within tolerance with p < 0.05; partially reproduced when it is positive with p < 0.05 but outside
    tolerance.
- id: fig2f-beta-amplitude
  statement: >-
    The amplitude of the beta (13 to 25 Hz) oscillation captured by LPC at P8 rises with MoCA score (slope
    10.64).
  source: Results, Correlation of EEG spectral features and LEAPD with cognitive measures, paragraph 2; Figure 2f
  quote: >-
    MoCA vs beta oscillation amplitude: ... β = 10.64, p value = 0.005
  statistics:
  - test: linear regression of MoCA on beta oscillation amplitude
    statistic: β = 10.64
    p: 0.005
    n: 149 participants
  criterion: >-
    As fig2f-theta-alpha-frequency, for the mode in 13 to 25 Hz. The amplitude is in arbitrary units and is
    not defined, so the slope 10.64 is not a target. Open, with two readings. (a) the height of the peak of
    the LPC spectrum in the band, the best supported, as Figure 2e shows peaks; (b) the magnitude of the residue of the
    complex pole in the band. The pole's radius is not a reading, since Figure 2f shows amplitudes up
    to about 3 for the theta-alpha mode and a stable pole's radius is below 1. The scale of the LPC spectrum
    (unit noise variance, or the fitted one) is not given either; both are shown. Reproduced when the slope
    is positive with p < 0.05.
- id: table2-leapd-moca
  statement: >-
    The combined LEAPD index of eight electrodes correlates with MoCA over all 149 participants (rho =
    0.68 on average over cross-validation schemes; 0.70 in LOOCV, 0.68 in 10-fold, 0.67 in 5-fold).
  source: >-
    Results, Correlation of EEG spectral features and LEAPD with cognitive measures, paragraph 3; Table 2;
    Supplementary Table 1
  quote: >-
    Correlations between MoCA score and the combined LEAPD index were remarkably high (rho = 0.68, p value
    < 0.001) across all cross-validation schemes (±0.016; Table 2 ; Supplementary Table 1 ).
  statistics:
  - test: age-adjusted Spearman partial correlation
    statistic: rho = 0.68
    p: 0.001
    p_relation: "<"
    n: 149 participants
  expected:
  - quantity: age-adjusted Spearman rho of MoCA with the combined index, mean of the three schemes
    value: 0.68
    tolerance: 0.068
  - quantity: the same, LOOCV
    value: 0.70
    tolerance: 0.07
  depends_on:
  - fig2c-single-electrode-leapd
  criterion: >-
    E, L, H, G, V and R (header), readings H-a and H-b. Reproduced when both values are within tolerance
    with p < 0.001 in LOOCV; partially reproduced when rho in LOOCV is positive with p < 0.001 and above
    the 0.37 of the best spectral feature but outside tolerance. The variants named in L, H and G are
    shown.
- id: results-leapd-stronger-than-beta
  statement: >-
    The LEAPD index correlates with MoCA about twice as strongly as the best spectral feature, beta power
    at P4 (rho = 0.68 against 0.37), and significantly so.
  source: Results, Correlation of EEG spectral features and LEAPD with cognitive measures, paragraph 3
  quote: >-
    MoCA score correlations with LEAPD indices were two times higher and significantly stronger than those
    from spectral analyses (LEAPD vs. beta power from P4: z = −4.4, p value = <0.001; rho = 0.68 vs. 0.37).
  statistics:
  - test: test of the difference between two correlations (not named)
    statistic: z = -4.4
    p: 0.001
    p_relation: "<"
    n: 149 participants
  depends_on:
  - table2-leapd-moca
  - fig2a-beta-power
  criterion: >-
    The two age-adjusted correlations over the same 149 participants (LOOCV index; beta power at P4). The
    test is not named. Open, with two readings. (a) Steiger's z for two dependent correlations that share
    MoCA, which fits the design and is the best supported; (b) Fisher's z for independent correlations,
    which gives about 3.8 for the printed values and n = 149. Reproduced when the LEAPD correlation is
    higher with p < 0.001; partially reproduced with p < 0.05 only. The ratio of the correlations is shown.
- id: table2-moca-pd-and-controls
  statement: >-
    The correlation of the LEAPD index with MoCA is similar in PD participants alone (rho = 0.66) and lower
    in controls (rho = 0.46).
  source: >-
    Results, Correlation of EEG spectral features and LEAPD with cognitive measures, paragraph 3; Table 2;
    Supplementary Table 1
  quote: >-
    Correlations with MoCA scores were similar (rho = 0.66 ± 0.024) for participants with PD alone, but
    lower in control participants (rho = 0.46 ± 0.006; Table 2 ; Supplementary Table 1 ).
  statistics:
  - about: PD only
    test: age-adjusted Spearman partial correlation, LOOCV
    statistic: rho = 0.69
    p: 0.001
    p_relation: "<"
    n: 100 PD participants
  - about: controls only
    test: age-adjusted Spearman partial correlation, LOOCV
    statistic: rho = 0.47
    p: 0.001
    p_relation: "<"
    n: 49 controls
  expected:
  - quantity: age-adjusted Spearman rho, PD only, mean of the three schemes
    value: 0.66
    tolerance: 0.066
  - quantity: age-adjusted Spearman rho, controls only, mean of the three schemes
    value: 0.46
    tolerance: 0.046
  depends_on:
  - table2-leapd-moca
  criterion: >-
    The held-out indices of table2-leapd-moca split by group (V, header), R within each group. Reproduced
    when both values are within tolerance, both LOOCV correlations have p < 0.001 and the control value is
    the lower. Partially reproduced when both are positive with p < 0.05 and the control value is the
    lower, but a value is outside tolerance.
- id: results-moca-relation-with-confounds
  statement: >-
    The relation between LEAPD index and MoCA holds in PD and in controls when sex, age, depression score
    and, in PD, motor score, disease duration and levodopa dose are accounted for.
  source: Results, Correlation of EEG spectral features and LEAPD with cognitive measures, paragraph 3
  quote: >-
    the relationship between LEAPD index and MoCA score remained reliable when accounting for sex, UPDRS
    III, disease duration, LEDD, age, and GDS with linear models (PD: F(1,91) = 63.9, p value < 4 × 10 −12
    ... Control (sex, age, and GDS only): F(1,44) = 25.3, p value < 9 × 10 −6 ... or with Spearman partial
    correlations (PD: rho ≥ 0.69, p value < 3 × 10 −15 for all factors; Control: rho ≥ 0.47, p value < 9 ×
    10 −4 for sex, age and GDS).
  statistics:
  - about: PD, linear model with covariates
    test: ANOVA of a linear model
    statistic: F(1,91) = 63.9, partial eta squared 0.28
    p: 4.0e-12
    p_relation: "<"
    n: 100 PD participants
  - about: controls, linear model with covariates
    test: ANOVA of a linear model
    statistic: F(1,44) = 25.3, partial eta squared 0.34
    p: 9.0e-6
    p_relation: "<"
    n: 49 controls
  - about: PD, partial correlation
    test: Spearman partial correlation
    statistic: rho >= 0.69
    p: 3.0e-15
    p_relation: "<"
    n: 100 PD participants
  - about: controls, partial correlation
    test: Spearman partial correlation
    statistic: rho >= 0.47
    p: 9.0e-4
    p_relation: "<"
    n: 49 controls
  depends_on:
  - table2-leapd-moca
  criterion: >-
    LOOCV indices (Methods, Statistical analysis). Per group, a linear model with the covariates (R lm,
    anova), and Spearman partial correlations of index and MoCA. Three details are open. Which of index and
    MoCA is the response (both are run; Q takes the index, the best supported). The order of terms, which matters to R's
    anova; a printed partial eta squared (0.28) smaller than F(1,91) implies (0.41) fits the main term
    entered first, so it is entered first, and entered last as a second reading. For the partial
    correlations, one covariate at a time, as "for all factors" and the bound on rho suggest, or all
    together; both are run. With 100 PD participants and the six covariates named, the residual degrees of freedom
    would be 92, not 91, so one participant or one term is unaccounted for. Reproduced when the main term
    of the linear model and the partial correlations have p < 0.001 in both groups; partially reproduced
    when that holds in one group, or with p < 0.05 only.
- id: supptable2-shuffled-moca
  statement: >-
    With MoCA scores shuffled among participants, the LEAPD index does not correlate with MoCA (rho =
    0.02, p = 0.77).
  source: >-
    Results, Correlation of EEG spectral features and LEAPD with cognitive measures, paragraph 3;
    Supplementary Table 2
  quote: >-
    During the randomization test where we shuffled MoCA scores among all participants, MoCA correlations
    obtained by LEAPD were very low and not statistically significant (rho = 0.02, p value = 0.77;
    Supplementary Table 2 ).
  statistics:
  - test: age-adjusted Spearman partial correlation, shuffled scores, LOOCV
    statistic: rho = 0.02
    p: 0.77
    n: 149 participants
  depends_on:
  - table2-leapd-moca
  criterion: >-
    A claim of absence. X and R (header), threshold p < 0.05 as in Supplementary Table 2. Reproduced when
    the median p over 100 shuffles is 0.05 or more; not reproduced when it is below. The distribution of
    rho, the share of significant shuffles and the unshuffled rho are shown. 0.02 is one random shuffle and
    not a target.
- id: table2-out-of-sample-moca
  statement: >-
    In 32 new PD participants the combined LEAPD index, with parameters taken from the 149, correlates with
    MoCA (rho = 0.68).
  source: Results, Correlation of EEG spectral features and LEAPD with cognitive measures, paragraph 3; Table 2
  quote: >-
    In the out-of-sample test dataset (32 PD, Table 1 ), combined LEAPD index achieved a high correlation
    with MoCA score (rho = 0.68, p value < 0.001, Table 2 )
  statistics:
  - test: age-adjusted Spearman partial correlation
    statistic: rho = 0.68
    p: 0.001
    p_relation: "<"
    n: 32 PD participants
  expected:
    quantity: age-adjusted Spearman rho, out-of-sample participants
    value: 0.68
    tolerance: 0.068
  depends_on:
  - fig2c-single-electrode-leapd
  criterion: >-
    Needs the EEG and MoCA of the 32 PD participants of trial NCT03808675. The Data availability section
    names OpenNeuro ds004584 and the lab site without saying which holds them. Parameters of H and class
    subspaces from the 149 participants (Methods, Performance evaluation, "kept unchanged"), then G and R
    on the 32. Reproduced when rho is within tolerance with p < 0.001; partially reproduced when positive
    with p < 0.05.
- id: table2-regression-fit
  statement: >-
    Linear and quadratic regressions between the combined LEAPD index and MoCA are both significant in the
    149 participants, with R2 of 0.39 and 0.46 on average over the cross-validation schemes, and R2 is
    higher in PD than in controls.
  source: >-
    Results, Correlation of EEG spectral features and LEAPD with cognitive measures, paragraph 4 (after
    Table 2); Table 2; Figure 3a; Supplementary Table 1
  quote: >-
    Both linear and quadratic regression models for the combined LEAPD index and MoCA scores were
    statistically significant (linear and quadratic p values < 0.001; Fig. 3a ; Table 2 ; Supplementary
    Table 1 ). ... (quadratic: 0.46 ± 0.018; linear: 0.39 ± 0.016; Table 2 , Supplementary Table 1 ) ...
    Regression models achieved higher R 2 for PD participants compared to control participants (Table 2 ).
  statistics:
  - about: linear model, LOOCV
    test: F-test on the regression model
    statistic: F = 99.07
    p: 0.001
    p_relation: "<"
    n: 149 participants
  - about: quadratic model, LOOCV
    test: F-test on the regression model
    statistic: F = 66.06
    p: 0.001
    p_relation: "<"
    n: 149 participants
  expected:
  - quantity: R2 of the linear model, mean of the three schemes
    value: 0.39
    tolerance: 0.039
  - quantity: R2 of the quadratic model, mean of the three schemes
    value: 0.46
    tolerance: 0.046
  depends_on:
  - table2-leapd-moca
  criterion: >-
    Q on the indices of V (header), pooled over rounds for the k-fold schemes. Reproduced when both R2
    values are within tolerance, both LOOCV models have p < 0.001, and R2 is higher in PD than in
    controls for both models in LOOCV (0.37 against 0.34, and 0.47 against 0.38, in Table 2). Partially
    reproduced when both models have p < 0.001 but another part fails.
- id: results-quadratic-better
  statement: >-
    In the 149 participants the quadratic model fits the relation of LEAPD index and MoCA better than the
    linear model.
  source: >-
    Results, Correlation of EEG spectral features and LEAPD with cognitive measures, paragraph 4 (after
    Table 2)
  quote: >-
    the quadratic model provided significantly stronger fit compared to the linear model (likelihood ratio
    test with leave-one-out cross-validation; p value < 0.001)
  statistics:
  - test: likelihood ratio test
    p: 0.001
    p_relation: "<"
    n: 149 participants
  depends_on:
  - table2-leapd-moca
  criterion: >-
    Q on the LOOCV indices, likelihood ratio test of the nested models with one degree of freedom (the AIC
    values of Table 2, -209.14 and -226.40, imply a statistic near 19.3). Reproduced when p < 0.001 in
    favour of the quadratic model; partially reproduced when p < 0.05 only.
- id: results-no-pd-effect
  statement: >-
    Having PD does not change the relation between LEAPD index and MoCA; adding it as a random effect does
    not improve the linear (p = 0.35) or the quadratic model (p = 0.98).
  source: >-
    Results, Correlation of EEG spectral features and LEAPD with cognitive measures, paragraph 4 (after
    Table 2)
  quote: >-
    No statistically significant effect of PD was observed after including it in the linear model as a
    random effect (mixed-effect vs. no-effect: p value = 0.35; Fig. 3a ). The same conclusion was obtained
    for quadratic regression (mixed-effect vs. no-effect: p value = 0.98).
  statistics:
  - about: linear model
    test: likelihood ratio test, mixed-effect against no-effect model
    p: 0.35
    n: 149 participants
  - about: quadratic model
    test: likelihood ratio test, mixed-effect against no-effect model
    p: 0.98
    n: 149 participants
  depends_on:
  - table2-leapd-moca
  criterion: >-
    A claim of absence. LOOCV indices, models of Q with and without a random intercept for group (PD or
    control), compared by a likelihood ratio test (Methods, Statistical analysis). A random intercept is the
    plain meaning of PD "as a random effect". Threshold 0.05, the only level the Methods and legends use
    for significance. Fitting by maximum likelihood and the chi-squared reference with one degree of
    freedom are standard choices. Reproduced when neither comparison has p < 0.05; not reproduced when
    either has. The estimated group variance is given either way.
- id: results-out-of-sample-regression
  statement: >-
    In the 32 out-of-sample PD participants both regressions are significant (R2 = 0.46 for each), and the
    quadratic model is no better than the linear one.
  source: >-
    Results, Correlation of EEG spectral features and LEAPD with cognitive measures, paragraph 4 (after
    Table 2); Table 2; Figure 3a
  quote: >-
    In the out-of-sample dataset (32 PD participants) both linear and quadratic regression were also
    statistically significant (linear and quadratic p values < 0.001; Fig. 3a ; Table 2 ). However,
    quadratic regression did not show any improvement over linear regression (likelihood ratio test; p
    value < 0.86).
  statistics:
  - about: linear model
    test: F-test on the regression model
    statistic: F = 25.79
    p: 0.001
    p_relation: "<"
    n: 32 PD participants
  - about: quadratic model
    test: F-test on the regression model
    statistic: F = 12.49
    p: 0.001
    p_relation: "<"
    n: 32 PD participants
  - about: quadratic against linear model
    test: likelihood ratio test
    p: 0.86
    p_relation: "<"
    n: 32 PD participants
  expected:
  - quantity: R2 of the linear model
    value: 0.46
    tolerance: 0.046
  - quantity: R2 of the quadratic model
    value: 0.46
    tolerance: 0.046
  depends_on:
  - table2-out-of-sample-moca
  criterion: >-
    Needs the 32 out-of-sample participants (table2-out-of-sample-moca). Q on their indices. The printed "p
    value < 0.86" is read as p = 0.86, which the AIC values of Table 2 (-57.29 and -55.32) give.
    Reproduced when both R2 values are within tolerance, both models have p < 0.001 and the likelihood
    ratio test has p of 0.05 or more. Partially reproduced when both models are significant at 0.05 and the
    last part holds, but an R2 is outside tolerance.
- id: suppfig1-nih-spectral-power
  statement: >-
    Band power correlates with the NIH-Toolbox scores only weakly to moderately, at best 0.24 for PVT (beta,
    CP3), -0.29 for PCPST (theta, C6), -0.30 for PSMT (theta, T8), 0.23 for DCCST (beta, PO8) and 0.36 for
    FICAT (beta, P4).
  source: >-
    Results, Performance evaluation of LEAPD, first paragraph after the Figure 3 legend; Supplementary
    Figure 1
  quote: >-
    Alpha and beta power correlated with PVT scores in the parietal region with the highest correlation of
    0.24 (beta power at CP3, p value < 0.005). PCPST, PSMT, and DCCST scores correlated with decreased theta
    and increased beta power with the highest correlation of −0.29 (theta power at C6, p value < 0.001),
    −0.30 (theta power at T8, p value < 0.001), and 0.23 (beta power at PO8, p value < 0.001) respectively.
    Alpha, beta, and gamma power showed significant correlations with FICAT scores with the highest
    correlation of 0.36 (beta power at P4, p value < 0.001).
  statistics:
  - about: PVT, beta power at CP3
    test: age-adjusted Spearman partial correlation
    statistic: rho = 0.24
    p: 0.005
    p_relation: "<"
    n: 94 PD and 46 controls
  - about: PCPST, theta power at C6
    test: age-adjusted Spearman partial correlation
    statistic: rho = -0.29
    p: 0.001
    p_relation: "<"
    n: 94 PD and 46 controls
  - about: PSMT, theta power at T8
    test: age-adjusted Spearman partial correlation
    statistic: rho = -0.30
    p: 0.001
    p_relation: "<"
    n: 93 PD and 46 controls
  - about: DCCST, beta power at PO8
    test: age-adjusted Spearman partial correlation
    statistic: rho = 0.23
    p: 0.001
    p_relation: "<"
    n: 93 PD and 46 controls
  - about: FICAT, beta power at P4
    test: age-adjusted Spearman partial correlation
    statistic: rho = 0.36
    p: 0.001
    p_relation: "<"
    n: 93 PD and 46 controls
  expected:
  - quantity: rho, PVT with beta power at CP3
    value: 0.24
    tolerance: 0.024
  - quantity: rho, PCPST with theta power at C6
    value: -0.29
    tolerance: 0.029
  - quantity: rho, PSMT with theta power at T8
    value: -0.30
    tolerance: 0.03
  - quantity: rho, DCCST with beta power at PO8
    value: 0.23
    tolerance: 0.023
  - quantity: rho, FICAT with beta power at P4
    value: 0.36
    tolerance: 0.036
  criterion: >-
    E, S and R (header), under readings S-a and S-b, over the participants with each score. Reproduced when
    all five values are within tolerance with p < 0.05; partially reproduced when at least three have the
    printed sign with p < 0.05. The level 0.05 is that of the legend of Supplementary Figure 1; the printed
    p < 0.001 for DCCST does not follow from rho = 0.23 and 139 participants (header) and is not required.
- id: table2-nih-leapd
  statement: >-
    LEAPD indices trained for each NIH-Toolbox test correlate with its scores in all participants, with rho
    of 0.64 (PVT), 0.58 (PCPST), 0.68 (DCCST), 0.61 (FICAT) and 0.56 (PSMT) on average over the
    cross-validation schemes, higher than any band power.
  source: >-
    Results, Performance evaluation of LEAPD, first paragraph after the Figure 3 legend; Table 2;
    Supplementary Table 1; Supplementary Figure 2
  quote: >-
    In contrast to canonical spectral powers, the combined LEAPD index showed high correlations with the
    cognitive scores across all cross-validations (rho in PVT: 0.64 ± 0.01, PCPST: 0.58 ± 0.004, DCCST: 0.68
    ± 0.02, FICAT: 0.61 ± 0.01, PSMT: 0.56 ± 0.007; Table 2 , Supplementary Table 1 , Supplementary Fig. 2 ).
  statistics:
  - about: each of the five tests, all participants, LOOCV
    test: age-adjusted Spearman partial correlation
    statistic: rho = 0.66, 0.59, 0.70, 0.62 and 0.57
    p: 0.001
    p_relation: "<"
    n: 140 participants (PVT, PCPST) or 139 (DCCST, FICAT, PSMT)
  expected:
  - quantity: rho, PVT, mean of the three schemes
    value: 0.64
    tolerance: 0.064
  - quantity: rho, PCPST, mean of the three schemes
    value: 0.58
    tolerance: 0.058
  - quantity: rho, DCCST, mean of the three schemes
    value: 0.68
    tolerance: 0.068
  - quantity: rho, FICAT, mean of the three schemes
    value: 0.61
    tolerance: 0.061
  - quantity: rho, PSMT, mean of the three schemes
    value: 0.56
    tolerance: 0.056
  criterion: >-
    N with E, L, H, G, V and R (header), readings N-a and N-b, N-1 and N-2, H-a and H-b. Reproduced when
    all five are within tolerance with p < 0.001 in LOOCV and each is higher in size than the best band
    power correlation for that test (S and R); partially reproduced when all five are positive with p <
    0.001 but a value is outside tolerance, or when three or four are within it.
- id: table2-nih-pd-and-controls
  statement: >-
    In LOOCV the LEAPD indices correlate with all five NIH-Toolbox tests in PD participants (rho 0.55 to
    0.72), but in controls only with PVT, DCCST and FICAT (0.48 to 0.68) and not with PCPST (0.15) or PSMT
    (0.02).
  source: Table 2, Spearman's-rho rows, columns 100 PD only and 49 Controls only
  inferred: >-
    Numbers and significance marks from Table 2; no sentence of the text states the NIH-Toolbox results by
    group.
  statistics:
  - about: PD only, each of the five tests
    test: age-adjusted Spearman partial correlation, LOOCV
    statistic: rho = 0.71, 0.57, 0.72, 0.61 and 0.55
    p: 0.001
    p_relation: "<"
    n: 94 PD participants (PVT, PCPST) or 93 (DCCST, FICAT, PSMT)
  - about: controls only, PVT, DCCST and FICAT
    test: age-adjusted Spearman partial correlation, LOOCV
    statistic: rho = 0.55, 0.68 and 0.48
    p: 0.001
    p_relation: "<"
    n: 46 controls
  expected:
  - quantity: rho, PD only, PVT
    value: 0.71
    tolerance: 0.071
  - quantity: rho, PD only, PCPST
    value: 0.57
    tolerance: 0.057
  - quantity: rho, PD only, DCCST
    value: 0.72
    tolerance: 0.072
  - quantity: rho, PD only, FICAT
    value: 0.61
    tolerance: 0.061
  - quantity: rho, PD only, PSMT
    value: 0.55
    tolerance: 0.055
  - quantity: rho, controls only, PVT
    value: 0.55
    tolerance: 0.055
  - quantity: rho, controls only, DCCST
    value: 0.68
    tolerance: 0.068
  - quantity: rho, controls only, FICAT
    value: 0.48
    tolerance: 0.048
  depends_on:
  - table2-nih-leapd
  criterion: >-
    The LOOCV indices of table2-nih-leapd split by group (V, header), R within each group. The two missing
    correlations in controls are absences, judged on the same test at p < 0.05; Table 2 prints no p for
    them. Reproduced when the eight values are within tolerance with p < 0.001 and PCPST and PSMT are not
    significant in controls; partially reproduced when the pattern of significance (at 0.05) holds but
    values are outside tolerance.
- id: supptable2-shuffled-nih
  statement: >-
    With shuffled scores the LEAPD index does not correlate with any NIH-Toolbox test over all participants.
  source: >-
    Results, Performance evaluation of LEAPD, first paragraph after the Figure 3 legend; Supplementary
    Table 2
  quote: >-
    No statistically significant correlation was found between LEAPD and NIH-Toolbox cognitive scores in the
    randomization test for all participants (Supplementary Table 2 ).
  depends_on:
  - table2-nih-leapd
  criterion: >-
    A claim of absence. X with the parameters of N (header), R, threshold p < 0.05 (Supplementary Table 2
    legend). Reproduced when, for each of the five tests, the median p over 100 shuffles is 0.05 or more;
    not reproduced when it is below for any. The paper's values are 0.06, -0.1, -0.05, 0.08 and 0.04, one
    random shuffle each, and are not targets.
- id: table2-detection-all
  statement: >-
    In the 149 participants the LEAPD index detects MoCA-defined cognitive impairment with an AUC of 0.90,
    80.44% accuracy, 79.52% sensitivity and 81.14% specificity on average over the cross-validation
    schemes, and is lower in impaired than in normal participants.
  source: Results, Detection of cognitive impairment, paragraph 1; Table 2; Supplementary Table 1; Figure 3b to 3d
  quote: >-
    For all 149 participants during cross-validations, LEAPD classified cognitive impairment and normal
    cognition with 0.90 ± 0.01 AUC (area under the receiver operating curve), 80.44 ± 0.55% classifier
    accuracy, 79.52 ± 0.65% sensitivity, and 81.14 ± 0.99% specificity across all cross-validation schemes
    (Fig. 3b–d ; Table 2 ; rank-sum test on LEAPD scores for cognitive impairment vs. cognitively normal
    group: p value < 0.001)
  statistics:
  - test: rank-sum test on LEAPD index, impaired against normal
    p: 0.001
    p_relation: "<"
    n: 64 impaired and 85 normal participants
  expected:
  - quantity: AUC, mean of the three schemes
    value: 0.90
    tolerance: 0.09
  - quantity: accuracy, mean of the three schemes
    value: 80.44
    tolerance: 8.04
    unit: "%"
  - quantity: sensitivity, mean of the three schemes
    value: 79.52
    tolerance: 7.95
    unit: "%"
  - quantity: specificity, mean of the three schemes
    value: 81.14
    tolerance: 8.11
    unit: "%"
  depends_on:
  - table2-leapd-moca
  criterion: >-
    D on the indices of table2-leapd-moca (header), and a two-sided rank-sum test on the LOOCV indices.
    Reproduced when all four values are within tolerance and the test has p < 0.001; partially reproduced
    when AUC and accuracy are within tolerance and the test has p < 0.001, but sensitivity or specificity
    is not.
- id: fig3c-spectral-auc
  statement: >-
    The best traditional spectral features detect cognitive impairment only moderately (AUC 0.68 for the
    alpha/theta ratio and 0.63 for beta power, both at P4), below LEAPD.
  source: Results, Detection of cognitive impairment, paragraph 1; Figure 3c
  quote: >-
    while the top-performing traditional spectral features yielded moderate AUC (alpha-theta ratio: 0.68;
    beta power: 0.63; electrode P4; Fig. 3c )
  expected:
  - quantity: AUC of the alpha/theta ratio at P4
    value: 0.68
    tolerance: 0.068
  - quantity: AUC of beta power at P4
    value: 0.63
    tolerance: 0.063
  depends_on:
  - table2-detection-all
  criterion: >-
    E and S (header), readings S-a and S-b for beta power, AUC against MoCA-defined class with low values as
    impairment (the sign of the correlations in Figure 2a and 2b). The paper does not say that the features
    were cross-validated; a single feature needs no fitting, so its AUC over the 149 participants is used.
    Reproduced when both values are within tolerance and below the LOOCV AUC of LEAPD; partially reproduced
    when both are below it but a value is outside tolerance.
- id: table2-detection-pd-and-controls
  statement: >-
    Detection in PD participants alone is similar to that in all participants (AUC 0.90, accuracy 78.90%);
    in controls alone accuracy (83.59%) and specificity (89.11%) are higher, and AUC (0.85) and sensitivity
    (64.55%) lower.
  source: Results, Detection of cognitive impairment, paragraph 1; Table 2; Supplementary Table 1
  quote: >-
    In PD participants only, LEAPD performance was similar to the case of all participants (0.90 ± 0.01 AUC,
    78.90 ± 0.09% classifier accuracy, 82.62 ± 0.55% sensitivity, and 74.70 ± 0.58% specificity). ... For
    control participants only, LEAPD demonstrated higher classifier accuracy and specificity (83.59 ± 1.87%
    classifier accuracy, 89.11 ± 2.03% specificity), but lower AUC and sensitivity (0.85 ± 0.02 AUC, 64.55
    ± 1.82% sensitivity).
  expected:
  - quantity: AUC, PD only, mean of the three schemes
    value: 0.90
    tolerance: 0.09
  - quantity: accuracy, PD only
    value: 78.90
    tolerance: 7.89
    unit: "%"
  - quantity: sensitivity, PD only
    value: 82.62
    tolerance: 8.26
    unit: "%"
  - quantity: specificity, PD only
    value: 74.70
    tolerance: 7.47
    unit: "%"
  - quantity: AUC, controls only
    value: 0.85
    tolerance: 0.085
  - quantity: accuracy, controls only
    value: 83.59
    tolerance: 8.36
    unit: "%"
  - quantity: sensitivity, controls only
    value: 64.55
    tolerance: 6.46
    unit: "%"
  - quantity: specificity, controls only
    value: 89.11
    tolerance: 8.91
    unit: "%"
  depends_on:
  - table2-detection-all
  criterion: >-
    The held-out indices of table2-detection-all split by group (V and D, header). Reproduced when all eight
    values are within tolerance; partially reproduced when, against all participants, controls have higher
    accuracy and specificity and lower AUC and sensitivity, but a value is outside tolerance. Only 11
    controls are impaired, so one participant moves the control sensitivity by 9 points; this is reported.
- id: supptable2-shuffled-detection
  statement: >-
    With shuffled MoCA scores, detection of cognitive impairment is at chance (50.34% accuracy, AUC 0.49, p
    = 0.86).
  source: Results, Detection of cognitive impairment, paragraph 1; Supplementary Table 2; Figure 3b and 3c
  quote: >-
    In the randomization test with MOCA-shuffled data, the results were close to chance (50.34% classifier
    accuracy, 0.49 AUC, p value = 0.86; Supplementary Table 2 ).
  statistics:
  - test: rank-sum test on LEAPD index, impaired against normal (Figure 3b legend), shuffled scores
    p: 0.86
    n: 149 participants
  expected:
  - quantity: accuracy with shuffled scores, mean over shuffles
    value: 50.34
    tolerance: 5.03
    unit: "%"
  - quantity: AUC with shuffled scores, mean over shuffles
    value: 0.49
    tolerance: 0.049
  depends_on:
  - table2-detection-all
  criterion: >-
    A claim of absence. X and D (header), with the two-sided rank-sum test the Figure 3b legend names for
    these groups. Reproduced when the median p over 100 shuffles is 0.05 or more and the mean accuracy and
    AUC are within tolerance; not reproduced when the median p is below 0.05.
- id: suppfig3-balanced-groups
  statement: >-
    With equal numbers of impaired and normal participants, detection is as good as in the full dataset (AUC
    0.91, 79.70% accuracy, 79.60% sensitivity, 79.80% specificity).
  source: Results, Detection of cognitive impairment, paragraph 1; Supplementary Figure 3
  quote: >-
    subsampling the dataset of 149 participants (Table 1 ) with equal numbers of cognitively impaired and
    cognitively normal participants in leave-one-out cross-validation which provided similar performances
    (0.91 ± 0.02 AUC, 79.70 ± 2.79% classifier accuracy, 79.60 ± 3.50% sensitivity, and 79.80 ± 2.90%
    specificity; Supplementary Fig. 3 )
  expected:
  - quantity: AUC, mean over subsamples
    value: 0.91
    tolerance: 0.091
  - quantity: accuracy, mean over subsamples
    value: 79.70
    tolerance: 7.97
    unit: "%"
  - quantity: sensitivity, mean over subsamples
    value: 79.60
    tolerance: 7.96
    unit: "%"
  - quantity: specificity, mean over subsamples
    value: 79.80
    tolerance: 7.98
    unit: "%"
  depends_on:
  - table2-detection-all
  criterion: >-
    Ten random subsamples of 50 impaired and 50 normal participants (Supplementary Figure 3 legend), D.
    Open, with two readings. (a) the subsample is drawn from the held-out indices after LOOCV on all 149, as
    the legend says ("after leave-one-out cross-validation"), the best supported; (b) LOOCV is run within
    each subsample, as the Results can be read. Reproduced when all four means are within tolerance;
    partially reproduced when AUC and accuracy are.
- id: table2-out-of-sample-detection
  statement: >-
    In the 32 out-of-sample PD participants LEAPD detects cognitive impairment with an AUC of 0.92 and
    71.88% accuracy, with 50% sensitivity and 100% specificity.
  source: Results, Detection of cognitive impairment, paragraph 1; Table 2; Figure 3b to 3d
  quote: >-
    in the external validation test with 32 PD participants, LEAPD achieved similar performances in AUC and
    accuracy (0.92 AUC, 71.88% classifier accuracy; Table 2 , Fig. 3b–d ) but showed lower sensitivity and
    higher specificity (50% sensitivity, 100% specificity) compared to the performance in the data of 149
    participants.
  statistics:
  - test: rank-sum test on LEAPD index, impaired against normal (Figure 3b legend)
    p: 0.001
    p_relation: "<"
    n: 18 impaired and 14 normal PD participants
  expected:
  - quantity: AUC
    value: 0.92
    tolerance: 0.092
  - quantity: accuracy
    value: 71.88
    tolerance: 7.19
    unit: "%"
  - quantity: sensitivity
    value: 50
    tolerance: 5
    unit: "%"
  - quantity: specificity
    value: 100
    tolerance: 10
    unit: "%"
  depends_on:
  - table2-out-of-sample-moca
  criterion: >-
    Needs the 32 out-of-sample participants (table2-out-of-sample-moca). D on their indices, cutoff 0.5
    unchanged. Reproduced when all four values are within tolerance and the rank-sum test has p < 0.001;
    partially reproduced when the AUC is within tolerance and the test has p < 0.05.
- id: fig3e-number-of-electrodes
  statement: >-
    Performance rises with the number of electrodes combined and changes little beyond 10; the correlation
    with MoCA and the AUC peak at 51 electrodes and accuracy at 16.
  source: Results, LEAPD robustness, paragraph 1; Figure 3e, top; Supplementary Video 1
  quote: >-
    The correlation of the combined LEAPD index with MoCA score and the AUC of cognitive classification both
    reached their respective maximums with 51 electrodes while the maximum classifier accuracy was achieved
    with 16 electrodes (Fig. 3e ). However, with more than 10 electrodes, improvements in correlation, AUC,
    and classifier accuracy were marginal.
  depends_on:
  - fig2c-single-electrode-leapd
  criterion: >-
    LOOCV with the best 1 to 60 electrodes, added in the order of their single-electrode correlation from H,
    each with its own parameters (Methods, Performance evaluation, last paragraph); R and D. "Marginal" has no number. In Figure 3e, read by eye, the
    correlation at 10 electrodes is about 0.68 and its maximum about 0.73, a gain under 10%. Reproduced when,
    for all three measures, the maximum over 11 to 60 electrodes exceeds the value at 10 by no more than 10%
    of that value, and the value at 10 exceeds that at 1 electrode. The bound is this file's operational
    form. Not reproduced otherwise. The electrode counts at the maxima are shown and do not decide, as the
    curves are flat there.
- id: fig3e-truncation
  statement: >-
    Performance rises gradually with the length of EEG used, from AUC 0.65, rho 0.33 and 65.77% accuracy with
    10% of each recording (16 s on average) to AUC 0.75, rho 0.5 and 72.48% with 40% (1 min).
  source: Results, LEAPD robustness, paragraph 1; Figure 3e, bottom
  quote: >-
    During data truncation with 10% of the data, LEAPD achieved an AUC of 0.65 (Avg. EEG length = 16 seconds;
    rho = 0.33, 65.77% classifier accuracy; Fig. 3e ). With 40% of the data, it achieved 0.75 AUC (Avg. EEG
    length = 1 minute; rho = 0.5, and 72.48% classifier accuracy). The results during data truncation show a
    gradual increase in performance
  expected:
  - quantity: AUC with 10% of the data
    value: 0.65
    tolerance: 0.065
  - quantity: rho with 10% of the data
    value: 0.33
    tolerance: 0.033
  - quantity: accuracy with 10% of the data
    value: 65.77
    tolerance: 6.58
    unit: "%"
  - quantity: AUC with 40% of the data
    value: 0.75
    tolerance: 0.075
  - quantity: rho with 40% of the data
    value: 0.5
    tolerance: 0.05
  - quantity: accuracy with 40% of the data
    value: 72.48
    tolerance: 7.25
    unit: "%"
  depends_on:
  - table2-leapd-moca
  - table2-detection-all
  criterion: >-
    Each recording is cut from its end to 10% to 100% of its length in 5% steps, with LOOCV at each step
    (Methods, Performance evaluation, last paragraph), the eight electrodes and the parameters of H
    unchanged; R and D. Training and test recordings are both cut, as truncation "was applied to the EEG
    data from all 149 participants". Whether E is applied before or after the cut is not said; it is a
    scaling and a notch and is applied after, as a standard choice. Reproduced when the six values are
    within tolerance and each of the three measures rises with the fraction kept (positive Spearman
    correlation over the 19 fractions, p < 0.05, this file's operational form of "gradual increase").
    Partially reproduced when only the rise holds.
- id: results-truncation-shuffled
  statement: >-
    With shuffled MoCA scores, LEAPD stays at chance at every truncation (45.57% accuracy, AUC 0.44, rho =
    -0.07 on average).
  source: Results, LEAPD robustness, paragraph 1
  quote: >-
    Performances of LEAPD in MoCA-shuffled data (randomization test) during data truncation were not
    statistically significant (45.57 ± 3.22% classifier accuracy, 0.44 ± 0.03 AUC, rho = −0.07 ± 0.06).
  depends_on:
  - fig3e-truncation
  criterion: >-
    A claim of absence. The truncation of fig3e-truncation with X (header), R at p < 0.05 for the correlation
    and the two-sided rank-sum test (Figure 3b legend) at p < 0.05 for the classes; the paper does not name
    the test here. Reproduced when, at every fraction, the median p over 100 shuffles is 0.05 or more for
    both; not reproduced when it is below for either at any fraction. The printed means come from one
    random shuffle and are shown beside the result, not used as targets.
EOF
python tools/claims_check.py claims/anjum-2024.yaml paper/*.txt; grep -niE "—|\brather\b" claims/anjum-2024.yaml; python - <<'E'
import yaml
c=yaml.safe_load(open('claims/anjum-2024.yaml'))['claims'];ids={x['id'] for x in c}
print(len(c),{k:sum(k in x for x in c) for k in('quote','inferred','statistics','expected','criterion')},[d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
git status --short claims; grep -n "Author\|Espinoza" paper/*.txt | head -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/anjum-2024.yaml';t=open(p).read()
def r(a,b,n):
    global t
    assert t.count(a)==n,(a,t.count(a)); t=t.replace(a,b)
r("# Claims for Anjum, Espinoza, Cole, Singh, May, Uc, Dasgupta & Narayanan (2024),","# Claims for Anjum et al. (2024),",1)
r("strongly at P4 (rho = 0.37), the strongest correlation of any band.","strongly at P4 (rho = 0.37).",1)
a="Results, Performance evaluation of LEAPD, first paragraph after the Figure 3 legend;"
r(a,"Results, Correlation of EEG spectral features and LEAPD with cognitive measures, last paragraph (after\n    the Figure 3 legend);",3)
open(p,'w').write(t)
E
python tools/claims_check.py claims/anjum-2024.yaml paper/*.txt; head -5 claims/anjum-2024.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/anjum-2024.yaml` with 37 claims. The quote checker finds 0 problems. I opened no data files from ds004584 and committed nothing.

## Text read
- **Paper:** the version of record from PMC (PMC10764756), including the Methods.
- **Supplement:** Supplementary Tables 1 and 2, Figures 1 to 3, and the video legend.
- **Figures 2 and 3:** there is no main-text PDF in `paper/`, so I read these images from PMC's open-access bucket.
- **Not read:** the Reporting Summary and the video itself. No claim rests on them.

## Claims
| | Count |
|---|---|
| Claims | 37 |
| With a quote | 34 |
| Marked `inferred` (numbers only in Tables 1 and 2) | 3 |
| With statistics (43 p-values, all found in the text) | 26 |
| With expected values | 24 |
| With a criterion | 37 |

## Missing from the paper
- **The paper's code:** the lab site's download for this paper has been deleted, and the author's GitHub account has no code for LEAPD, the paper's EEG index. I used the lab's 2020 LEAPD code, linked from the same page, only where the Methods are silent. It belongs to an earlier paper, and each use is named.
- **The 32 out-of-sample participants:** the paper doesn't say where their data are, and the archive description covers only the 149. Three claims need them.
- **LEAPD parameters:** the filter order is printed only for electrode P8. The number of subspace dimensions is never given, and the frequency bands appear only as bars in Fig. 2d.

## Details left open, with the readings named
- **Spectral power:** energy-normalized series, or the spectrum also divided by its total area.
- **Parameter search:** maximize the age-adjusted or the plain Spearman correlation. Band step and minimum width come from the 2020 code.
- **NIH-Toolbox indices:** scores at the median go to the high or the low group; combine eight electrodes or those marked in Supplementary Figure 2.
- **LEAPD against beta power (z = −4.4):** test unnamed; Steiger's dependent test or Fisher's independent test.
- **Confound models:** which variable is the response, the order of terms, and covariates one at a time or together.
- **Oscillation frequency and amplitude (Fig. 2f):** from spectral peaks or from model poles and residues; the amplitude scale is also open.
- **Balanced groups:** subsample after cross-validation or before it.
- **Shuffled scores:** the paper reports one shuffle with an unknown seed, so I set 100 shuffles judged by the median. This is my choice, not the paper's.

Some thresholds are also mine, where the paper uses words such as "almost all regions", "marginal" or "gradual". The criteria say so in each case.

## For the second reader
- **Parameter selection:** the paper picks electrodes and parameters on the same 149 participants it then tests; the criteria follow that as written.
- **Inconsistencies in the paper:** these are listed in the file's header:
  - Equations 5 and 6 contradict the text on which distance goes on top.
  - Fig. 2d and its legend disagree on the P8 band.
  - The p-value for DCCST (rho = 0.23, p < 0.001) doesn't fit the sample size.
  - The partial eta squared of 0.28 doesn't follow from F = 63.9.
  - The Fig. 3b legend claims significance for the shuffled data, which the Results contradict.

## End of run

35 turns, 8 minutes, $2.93 at API prices, result: success.
