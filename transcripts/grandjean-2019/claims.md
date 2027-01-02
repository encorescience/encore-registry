# grandjean-2019 · claims · run 52997348527

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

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
ls -la paper claims schemas; wc paper/*.txt; grep -n '^#' docs/protocol.md; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md | head -c 28000
```

```
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*; cat schemas/claims.schema.json; ls papers/datasets | grep -i grandj; cat papers/datasets/grandjean-2019.yaml; grep -rl "ds001541" --include=*.y*ml --include=*.md --include=*.json . | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-018-08256-w.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftotext pdftoppm; for i in 1 2; do pdftotext -layout paper/*MOESM${i}_ESM.pdf $TMPDIR/s$i.txt; wc $TMPDIR/s$i.txt; done; cat $TMPDIR/s1.txt; head -c 3000 $TMPDIR/s2.txt; cat papers/match/openneuro-ds001541.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-018-08256-w.supp-41467_2018_8256_MOESM1_ESM.pdf",
 "pages": "1-20"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "import fitz" ; python -c "import pypdf"; python -c "import pdfminer"; pip list 2>/dev/null | grep -i pdf; echo $TMPDIR
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pdfminer
ModuleNotFoundError: No module named 'pdfminer'
/tmp/claude-1001
```

**Agent**

The main text has been read and includes the Methods. The supplement comes only as PDFs, and this machine has no PDF tool, so I'm trying to install one in the temp directory.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/pylib && pip install --target $TMPDIR/pylib pymupdf 2>&1 | tail -3
cat > $TMPDIR/ext.py <<'E'
import sys,os
sys.path.insert(0,os.environ['TMPDIR']+'/pylib')
import fitz,glob
for i in (1,2):
    d=fitz.open(glob.glob(f'paper/*MOESM{i}_ESM.pdf')[0])
    t=''.join(f'\n=== page {k+1}\n'+p.get_text() for k,p in enumerate(d))
    open(os.environ['TMPDIR']+f'/s{i}.txt','w').write(t)
    print(i,len(d),len(t))
    if i==1:
        for k,p in enumerate(d): p.get_pixmap(dpi=110).save(os.environ['TMPDIR']+f'/p{k+1}.png')
E
python -I $TMPDIR/ext.py && cat $TMPDIR/s1.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement is now readable (16 pages, plus the reporting summary). Next I'll look at the result figures in it.

**Agent calls Bash**

```bash
cat $TMPDIR/s2.txt; python -I - <<'E'
import sys,os
T=os.environ['TMPDIR'];sys.path.insert(0,T+'/pylib')
import pymupdf,glob
d=pymupdf.open(glob.glob('paper/*MOESM1_ESM.pdf')[0])
for k in (7,11,12): d[k].get_pixmap(dpi=170).save(f'{T}/h{k+1}.png')
d=pymupdf.open(glob.glob('paper/*MOESM2_ESM.pdf')[0]); print(len(d)); d[0].get_pixmap(dpi=100).save(f'{T}/r1.png')
E
ls -la $TMPDIR/*.png
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 40 "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1038/s41467-018-08256-w&resultType=core&format=json" | head -c 1500; echo; curl -sS -m 40 -H 'Content-Type: application/json' -d '{"query":"{dataset(id:\"ds001541\"){latestSnapshot{tag description{Name Authors ReferencesAndLinks}readme}}}"}' https://openneuro.org/crn/graphql | head -c 5000; echo; curl -sSL -m 60 -A 'Mozilla/5.0' -o $TMPDIR/main.pdf https://www.nature.com/articles/s41467-018-08256-w.pdf; file $TMPDIR/main.pdf
```

Result: the fetched text is not kept.

**Agent**

The reporting summary is an XFA form, which holds its text as embedded XML, so I'll pull that out. The PDF I downloaded has only one page, so I'm checking what it is.

**Agent calls Bash**

```bash
cat > $TMPDIR/xfa.py <<'E'
import sys,os,re,glob,html
T=os.environ['TMPDIR'];sys.path.insert(0,T+'/pylib')
import pymupdf
m=pymupdf.open(T+'/main.pdf'); print(len(m), m[0].get_text()[:600]); print('=====')
d=pymupdf.open(glob.glob('paper/*MOESM2_ESM.pdf')[0])
for x in range(1,d.xref_length()):
    if d.xref_is_stream(x):
        try: s=d.xref_stream(x)
        except Exception: continue
        if s and b'<xfa:data' in s or (s and b'xfa:datasets' in s):
            t=s.decode('utf8','replace')
            open(T+'/xfa.xml','w').write(t)
            t=re.sub(r'<[^>]+>','\n',t); t=html.unescape(t)
            print(x,re.sub(r'\n\s*\n+','\n',t)[:14000])
E
python -I $TMPDIR/xfa.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/h12.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/h13.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/h8.png"
}
```

Result: no output.

Result: no output.

**Agent**

The downloaded PDF is the full 10-page version of record. I'll read Figures 2 to 5 from it.

**Agent calls Bash**

```bash
cat > $TMPDIR/mf.py <<'E'
import sys,os
T=os.environ['TMPDIR'];sys.path.insert(0,T+'/pylib')
import pymupdf
m=pymupdf.open(T+'/main.pdf')
for k,p in enumerate(m):
    t=p.get_text()
    c=[f for f in range(1,6) if f'Fig. {f} ' in t and any(l.startswith(f'Fig. {f} ') for l in t.splitlines())]
    print(k+1,c)
    if c: p.get_pixmap(dpi=170).save(f'{T}/m{k+1}.png')
t=''.join(p.get_text() for p in m)
i=t.find('Data availability'); print(t[i:i+900]); print('code' in t.lower(), [t[j-80:j+120] for j in range(len(t)) if t.startswith('github',j)])
E
python -I $TMPDIR/mf.py
```

```
1 []
2 []
3 [1]
4 [2]
5 [3]
6 [4]
7 [5]
8 []
9 []
10 []
Data availability
Study data are available in BIDS format at the https://openneuro.org/
DataRepository (Project_ID: Mouse_opto_DRN, https://doi.org/10.18112/
openneuro.ds001541.v1.1.2).
Received: 24 April 2018 Accepted: 26 December 2018
Published online: 21 January 2019
References
1.
Barnes, N. M. & Sharp, T. A review of central 5-HT receptors and their
function. Neuropharmacology 38, 1083–1152 (1999).
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m6.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m7.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p14.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
head -c 9000 claims/abadchi-2020.yaml; grep -n "BROCCOLI\|HRF\|gamma" -ril claims | head
```

```
# Claims for Karimi Abadchi et al. (2020), "Spatiotemporal patterns of neocortical activity
# around hippocampal sharp-wave ripples", eLife, doi:10.7554/eLife.51972.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text from PubMed Central (PMC7096182), with its Methods
# and the legends of every figure supplement, video and source data file. No PDF was supplied, so
# the figure images (main figures and figure supplements) were read on the publisher's site
# (iiif.elifesciences.org, version 3) for what only they show: which regions form each
# subnetwork, the order of regions, and p-values printed in panels. The source data files (.mat)
# for Figures 2, 3, 5 and 7 are part of the paper but were not opened, as they are data. The
# dataset was not looked at beyond its title and description on Dryad, which repeats the abstract.
#
# Code: the paper links no analysis code of its own. It names third-party tools only: Chronux
# (locdetrend), CircStat (Kuiper test), the Optical-Flow Analysis Toolbox of Afrashteh et al.
# (2017), Bonsai (pupil) and MATLAB built-in functions. None was read, so no repository or commit
# is recorded and nothing below is settled by code.
#
# Data the paper used
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p broc && cd broc && curl -sS -m 60 "https://api.github.com/repos/wanderine/BROCCOLI/commits?until=2015-09-12T00:00:00Z&per_page=3" | python3 -I -c "
import json,sys
for c in json.load(sys.stdin): print(c['sha'],c['commit']['committer']['date'],c['commit']['message'][:80])"
SHA=$(curl -sS -m 60 "https://api.github.com/repos/wanderine/BROCCOLI/commits?until=2015-09-12T00:00:00Z&per_page=1" | python3 -I -c "import json,sys;print(json.load(sys.stdin)[0]['sha'])")
curl -sSL -m 600 "https://codeload.github.com/wanderine/BROCCOLI/tar.gz/$SHA" | tar xz --wildcards '*.cpp' '*.cl' '*.h' '*.txt' '*.sh' 2>&1 | tail -2
grep -rn --include=*.cpp -i "hrf\|SPM_Gpdf\|gpdf" . | grep -v "/old" | head -40; ls; find . -iname "*FirstLevel*" -o -iname "*RandomiseGroup*" | head
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp.py <<'E'
import sys,os,re,unicodedata
T=os.environ['TMPDIR'];sys.path.insert(0,T+'/pylib')
import pymupdf
m=pymupdf.open(T+'/main.pdf')
a=re.sub(r'\s+','',unicodedata.normalize('NFKC',''.join(p.get_text() for p in m)))
b=open('paper/10.1038-s41467-018-08256-w.txt').read()
norm=lambda s:re.sub(r'\s+','',unicodedata.normalize('NFKC',s))
bn=norm(b)
from collections import Counter
na=Counter(re.findall(r'\d+\.\d+',a)); nb=Counter(re.findall(r'\d+\.\d+',bn))
print('decimals in txt not in pdf',[k for k in nb if k not in na]); print('in pdf not txt',[k for k in na if k not in nb][:40])
E
python -I $TMPDIR/cmp.py; curl -sS -m 40 "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:30664643&resultType=core&format=json" | python3 -I -c "import json,sys;r=json.load(sys.stdin)['resultList']['result'][0];print(r.get('commentCorrectionList'))"
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent**

An erratum was published in 2021, so I need to see what it changed. I'm reading the BROCCOLI defaults at the same time.

**Agent calls Bash**

```bash
curl -sSL -m 40 -A 'Mozilla/5.0' https://www.nature.com/articles/s41467-021-21192-6 | python3 -I -c "
import sys,re,html
t=sys.stdin.read(); t=re.sub(r'(?s)<(script|style).*?</\1>','',t); t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
i=t.find('Correction to'); print(t[i:i+2500])"
```

**Agent calls Bash**

```bash
cd $TMPDIR/broc/BROCCOLI*/code; sed -n 17795,17875p BROCCOLI_LIB/broccoli_lib.cpp; grep -n "default" Bash_Wrapper/FirstLevelAnalysis.cpp | head -50; echo ----; grep -n "default" Bash_Wrapper/RandomiseGroupLevel.cpp | head -40
```

Result: the fetched text is not kept.

```
// Gamma probability density function
float BROCCOLI_LIB::Gpdf(double value, double shape, double scale)
{
	return (exp( (shape - 1.0) * log(value) + shape * log(scale) - scale * value - LogGamma(shape) ));
}

// Creates an HRF as in SPM
void BROCCOLI_LIB::CreateHRF()
{
	/*
	% p    - parameters of the response function (two gamma functions)
	%
	%							defaults
	%							(seconds)
	%	p(1) - delay of response (relative to onset)	   6
	%	p(2) - delay of undershoot (relative to onset)    16
	%	p(3) - dispersion of response			   1
	%	p(4) - dispersion of undershoot			   1
	%	p(5) - ratio of response to undershoot		   6
	%	p(6) - onset (seconds)				   0
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/z.py <<'E'
import sys,os
T=os.environ['TMPDIR'];sys.path.insert(0,T+'/pylib')
import pymupdf
m=pymupdf.open(T+'/main.pdf'); k=72/170
for n,pg,b in(('z4',5,(170,425,940,770)),('z5',6,(200,440,1200,770)),('z2',3,(270,120,1150,325))):
    m[pg].get_pixmap(dpi=330,clip=pymupdf.Rect(*[v*k for v in b])).save(f'{T}/{n}.png')
E
python -I $TMPDIR/z.py; grep -hi "data: with_" claims/*.yaml | sort | uniq -c; grep -il "atlas" claims/*.yaml | head -20; grep -h -i -B2 -A2 "atlas.*with_\|with_.*atlas" docs/*.md claims/*.yaml | head -50
```

```
1359   data: with_inputs
    623   data: with_labels
      1 #    Claims that use the priors are `data: with_inputs`; claims that use nothing but the deposit are
      1 #   the code that uses them is the deposited Matlab. These claims are data: with_inputs.
      1 # (Figs. 2, 3, S2, S3, S4; Tables S1 to S5, S9 to S14) need all three datasets and are data: with_inputs;
      1 # data: elsewhere, and the cross-species comparisons are data: with_inputs. The stimulus sounds, from
      1 # data: with_inputs and claims on transcriptomes alone are data: elsewhere. The Scala et al. mouse
      1 # listed it under depends_on, with data: with_labels, for the claims that use cells tracked across
      1 # metadata-table-link, and on the claims that need labels the files lack, `data: with_inputs` and the
      1 # need word frequencies, phonology or ANNs, or that use no EEG at all, are data: with_inputs.
      1 # needs them, so those claims are data: with_inputs as well. The author pins both.
      1 # results/m0/m0_molecular_join.csv. Claims that need labels or counts are data: with_inputs.
claims/aerts-2018.yaml
claims/aminoff-2015.yaml
claims/arbabi-2023.yaml
claims/arsenault-2019.yaml
claims/atanas-2023.yaml
claims/bakalar-2023.yaml
claims/bakker-2025.yaml
claims/bech-2026.yaml
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "atlas\|with_inputs" docs/protocol.md | head -30
```

```
149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
288:   - The notes of a `with_inputs` claim say which side a difference comes
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/z4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/z5.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/z2.png"
}
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
sed -n 235,260p docs/protocol.md; sed -n 280,292p docs/protocol.md
```

```
problem that a later version fixed matters for the paper, and no longer
   for someone who takes the dataset today.
4. Decide what comes from outside the dataset. Data from elsewhere may be
   used only when the claims file says the paper relies on it, it is public,
   and it is pinned: a DOI, or a repository at a commit. Record each under
   `inputs` in the attempt. A claim whose outside input is not public is
   blocked with `data_missing`, and its notes say where you looked.

   The registry judges the dataset, so claims that use outside data are
   kept apart:
   - Each claim says what its test uses: `data: dataset` (the default),
     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
     `with_inputs` and `elsewhere` claims are counted apart, each group on
     its own; the others count towards what is said about the dataset.
   - `with_labels` is for outside sources that only name or map codes the
     dataset already holds, such as stimulus names for its stimulus codes.
     They bring in no measurements. A link claim must confirm the names, and
     the missing names are recorded as a finding (`metadata_insufficient`).
   - When outside data has to be matched to the dataset's cells, sessions
     or subjects, a claim of its own (`kind: link`) tests the link. Link
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B2 -A8 "claims_check" .github/workflows/papers.yml | head -60; grep -rhi "VALUE NOT FOUND\|printed only in\|only in the figure\|only in the image" claims/*.yaml | head -8
cd $TMPDIR/broc/BROCCOLI*/code; grep -n -i "fabs\|two-sided\|two sided\|one-sided" Bash_Wrapper/RandomiseGroupLevel.cpp BROCCOLI_LIB/broccoli_lib.cpp | head -20; sed -n 156,175p Bash_Wrapper/RandomiseGroupLevel.cpp; grep -n -i "smoothing\|NUMBER_OF_TOTAL_GLM_REGRESSORS =" BROCCOLI_LIB/broccoli_lib.cpp | head -20; grep -n "whitening\|Cochrane\|AR(4)" Bash_Wrapper/FirstLevelAnalysis.cpp BROCCOLI_LIB/broccoli_lib.cpp | head
```

```
# printed only inside figures (the counts by the FIT and p-value metrics, the per-animal counts,
    prints the percentages only in the figure.
  - Not settled, figs1-fit-metric. Whether the published FIT counts used a ratio above 0.5 (Equation 4) or above 0.75 (the code). The counts are printed only in the figure, which was not available.
  - Checker. The one VALUE NOT FOUND (fig1e-blood-pco2, -1655.776) is printed so in Supplementary Table 2; the checker formats it as -1655.78. Unchanged.
# bounds read from the Table S2 picture as "VALUE NOT FOUND", since that table is not in the text; each was confirmed by
  - Table S2 was read again from its picture in s003.docx. Every p-value, interval and Bayes factor recorded from it agrees; the checker's "VALUE NOT FOUND" lines are these values. The printed Bayes factors were recomputed from the printed t, z, r, tau and n to test the recipes in the header.
# p-values printed only in those images (0.233 in Table S1; 0.008 and 0.030 in Table S10); they
  inferred: Values only in the Figure 8A legend, whose symbols are garbled in the text extraction
BROCCOLI_LIB/broccoli_lib.cpp:17763:        return log(fabs(Gamma(x)));
        printf(" -design                    The design matrix to apply in each permutation \n");
        printf(" -contrasts                 The contrast vector(s) to apply to the estimated beta values \n");
	    printf(" -groupmean                 Test for group mean, using sign flipping (design and contrast not needed) \n");
        printf(" -mask                      A mask that defines which voxels to permute (default none) \n");
        printf(" -permutations              Number of permutations to use (default 5,000) \n");
        printf(" -teststatistics            Test statistics to use, 0 = GLM t-test, 1 = GLM F-test  (default 0) \n");
        printf(" -inferencemode             Inference mode to use, 0 = voxel, 1 = cluster extent, 2 = cluster mass, 3 = TFCE (default 1) \n");
        printf(" -cdt       
[... 43 more lines not kept]
```

**Agent**

Precedent accepts values printed only in images, as long as they're declared. Writing the claims file now.

**Agent calls Bash**

```bash
cat > claims/grandjean-2019.yaml <<'E'
# Claims for Grandjean et al. (2019), "A brain-wide functional map of the serotonergic responses to
# acute stress and fluoxetine", Nature Communications 10:350, doi:10.1038/s41467-018-08256-w.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text of the article from PubMed Central (PMC6341094) with its Methods, the
# Supplementary Information (16 pages) and the Reporting Summary (a form whose text was taken from
# the PDF's embedded XML). The article's PDF was not under paper/; the open-access PDF was taken
# from the publisher to read Figures 2 to 5. It carries the 2021 correction (doi:10.1038/
# s41467-021-21192-6), which adds an author, funding and a permit number and changes no result.
# Values printed only in images, which tools/claims_check.py reports as "VALUE NOT FOUND" and which
# were confirmed by reading, are the r and p values of Supplementary Figure 12. The dataset was not
# looked at beyond its title and description on OpenNeuro: mice expressing ChR2-YFP or YFP in DRN
# 5-HT neurons, imaged with cerebral blood volume (CBV) or BOLD fMRI at 7 T. By that description
# the histology, slice and in vivo electrophysiology are not in it.
#
# Code: the paper links no analysis code of its own. It names FSL 5.0.8, AFNI 2011_12_21_1014 and
# BROCCOLI 2015-09-11. BROCCOLI was read (github.com/wanderine/BROCCOLI, commit
# 90da15814b7c1cfddd14224761a4da038dcc4618, 2015-09-11) for the defaults the Methods lean on.
#
# Data the paper used
# - ePet-Cre mice, both sexes, 8 to 16 weeks. ChR2-eYFP (or eYFP, control) in the dorsal raphe
#   nucleus (DRN), optic fibre over the DRN, 0.5% isoflurane with medetomidine.
# - CBV fMRI after an iron oxide contrast agent, gradient echo EPI, 64 x 64, 14 slices, TE 5.6 ms.
#   BOLD at TE 15 ms, n = 8. TR 1000 ms with 2 segments and 360 repetitions in 12 min, so one
#   volume takes 2 s (a 20 s block is "10 volumes").
# - Short protocol, 12 min, 6 blocks of 20 s ON and 40 s OFF; the first block starts at 3 min
#   (Figure 5a). Long protocol, 24 min, 720 volumes, 6 blocks of 20 s ON and 160 s OFF, n = 7.
#   Light 20 Hz, 5 ms pulses.
# - Short CBV sessions of 3 scans (Methods, MRI, Conditions): (a) 3 scans at 100% laser power, the
#   control group, n = 4; (b) 100%, 66% and 33% in varying order, n = 6; (c) one baseline scan,
#   fluoxetine 4.5 mg/kg i.v., two scans, n = 9; (d) 60 min restraint before the session, 3 scans,
#   n = 7. ChR2 short protocol of Figure 2, n = 10; eYFP, n = 4. Mice took part in several
#   conditions in different sessions (Reporting Summary).
# - Electrophysiology: 5 ChR2 and 2 control mice in the DRN; 15 cortical sites in 7 mice.
#
# Shared methods, cited by the criteria as M1 to M8
# M1 Preprocessing (Methods, Data processing). Anatomical images of all sessions linearly aligned,
#    flipped and merged into a symmetric template; FLIRT and FNIRT to it; functional images realigned
#    (3dVolreg), then the anatomical transformations applied. Voxel-wise analysis smooths with a
#    0.45 mm kernel (3dBlurToFWHM; printed "0.45 mm2"). For CBV the sign is inverted, so that a
#    positive value is a CBV increase; BOLD keeps its sign (Supplementary Figure 9g).
# M2 Region time series (Methods, Data processing). Mean signal of the region, linearly detrended,
#    percent change to baseline, sign inverted. Open: the baseline. Readings: (a) the volumes
#    before the first block; (b) the mean of the scan.
# M3 First-level GLM, per scan (Methods, Data processing; BROCCOLI). Each of the six blocks is its own
#    regressor (Methods, "separate regressors"; Supplementary Figure 9d), convolved with the
#    default response function, with temporal derivatives and polynomial detrending. The code fixes
#    the default as SPM's two-gamma function (delays 6 and 16 s, dispersions 1, ratio 6, length 32 s,
#    normalised to sum 1), 4 detrending regressors, and voxel-wise whitening. Results call it "a
#    gamma function model"; the code is followed. Motion parameters are not in the model
#    (Supplementary Figure 9c legend). The COPE is a contrast over the blocks in % change of CBV.
#    Open: the contrast weights and the scaling of voxels to percent. The mean of the six blocks
#    is used, with voxels divided by their baseline of M2; a different constant changes the scale
#    of all COPEs alike, not a test or a correlation.
# M4 Regions (Supplementary Figure 9 legend; Reporting Summary). 39 regions from an "Anatomical atlas
#    derived from Allen Institute for Brain Science atlas": DRN, MBd, MBv, MnR, PAG, RtTg, SC, SN,
#    HT, Pa, Tons, CA1, CA3, DG, PaS, Post, PrS, Str, Amy, Cpu, NAc, Pal, Sep, AC, Cg, Ect, Ent, FC,
#    IC, MC, mPFC, OC, ON, PC, PRh, PtA, SSC, TeA, VC, with the full names in that legend. The paper
#    gives no masks or label lists. Open: the masks. Masks deposited with the dataset are used if there
#    are any; otherwise the Allen atlas structures with the legend's names, an assumption. Claims on
#    regions are data with_inputs for this reason.
# M5 Second level, voxel-wise (Methods, Statistical analysis). Permutation test in BROCCOLI, 5000
#    permutations (or all, if there are fewer), t-statistic, scan order and gender as covariates,
#    cluster-extent correction, corrected p <= 0.05. The code fixes the cluster-defining threshold,
#    which the paper does not state, at its default t of 2.5, and tests each contrast in one
#    direction. The random seed is free.
# M6 Averaging of scans (Methods, Statistical analysis). Restraint against control: the 3 scans of a
#    session averaged. Fluoxetine against control: mean of scans 2 and 3 minus scan 1, in both
#    groups. The unit is then the animal. ChR2 against eYFP: not stated. Readings: (a) the scans of
#    a session averaged; (b) every scan entered, with scan order as covariate and animals permuted
#    whole.
# M7 Region-wise tests (Methods, Statistical analysis; legends of Figures 4c and 5c). FDR over the 39
#    regions, p < 0.05; Benjamini-Hochberg is the standard choice. The test is not named. Readings:
#    (a) two-sided two-sample t-test on animals, the test of the sample-size calculation in the
#    Reporting Summary; (b) the t-statistic of M5 with gender as covariate, by permutation of
#    animals, two-sided. The box plots of Figure 4c show more points than animals, so scans are
#    drawn; a test on scans as units is a variant only, as M6 averages them.
# M8 The n = 10 ChR2 mice of Figure 2. The paper does not say which sessions they come from. Readings:
#    (a) the 4 control mice (condition a) and the 100% scans of the 6 laser-power mice (condition
#    b), which add up to 10; (b) every ChR2 mouse with a short CBV scan at 100% laser power
#    before any fluoxetine and without restraint.
# Exclusion: ChR2 "non-responder, as determined from fMRI were excluded, as defined a priori"
# (Reporting Summary), with no rule given. Open. Readings: all deposited mice; or without those the
# dataset marks as excluded. No rule is to be made up from the responses.
#
# Left out: the comparison with the chemogenetic maps of reference 8, a remark on another paper's
# figures with no measure or test.
schema_version: 2
paper: doi:10.1038/s41467-018-08256-w
claims:
- id: fig1c-targeting-specificity
  statement: ChR2 expression in the DRN of ePet-Cre mice is specific to serotonergic neurons. 96.1%
    of ChR2-expressing DRN neurons co-stain for 5-HT, and 75.4% of 5-HT-positive neurons express
    ChR2-eYFP.
  source: Results, A whole-brain functional map of the DRN 5-HT circuit, paragraph 1; Figure 1b, 1c
  quote: 96.1 ± 0.8% (mean ± 1 standard deviation) of ChR2-expressing DRN neurons co-stained for 5-HT,
    demonstrating highly specific targeting of serotonergic neurons, with 75.4 ± 5.4% of
    5-HT-immunopositive neurons coexpressing ChR2-eYFP
  expected:
  - quantity: ChR2-expressing DRN neurons that co-stain for 5-HT, mean over 3 mice
    value: 96.1
    tolerance: 0.8
    unit: "%"
  - quantity: 5-HT-positive DRN neurons that express ChR2-eYFP, mean over 3 mice
    value: 75.4
    tolerance: 5.4
    unit: "%"
- id: fig1de-axons-in-projection-areas
  statement: No ChR2-eYFP-positive cell bodies are found outside the DRN, while axons positive for
    ChR2-eYFP and 5-HT end in neocortex, thalamus, amygdala, dorsal hippocampus and striatum.
  source: Results, A whole-brain functional map of the DRN 5-HT circuit, paragraph 1; Figure 1b to 1e;
    Supplementary Figures 2 to 6
  quote: While no ChR2-eYFP-positive cell bodies were found outside the DRN ... axons co-expressing
    ChR2-eYFP and 5-HT were found terminating in the neocortex
- id: fig1h-slice-fidelity
  statement: In slices, DRN neurons stimulated with 5 ms light pulses follow a 20 s, 20 Hz train, even
    with anaesthetic present.
  source: Results, A whole-brain functional map of the DRN 5-HT circuit, paragraph 1; Figure 1f to 1i;
    Supplementary Figure 7
  quote: neurons stimulated with a 5 ms pulse remained faithful to a 20 s, 20 Hz stimulus train, even
    in the presence of anaesthetic
- id: fig1k-drn-firing-increases
  statement: In anaesthetised ePet-DRN ChR2-eYFP mice the firing rate of DRN neurons increases during
    blue light stimulation.
  source: Results, A whole-brain functional map of the DRN 5-HT circuit, paragraph 2; Figure 1j, 1k
  quote: the firing rate of DRN neurons increased in response to blue light stimulation
- id: figs8-waveform-types-recruited-alike
  statement: Putative unit waveform subtypes in the DRN do not differ in their probability of spiking to
    single light pulses or to 20 Hz trains.
  source: Results, A whole-brain functional map of the DRN 5-HT circuit, paragraph 2; Supplementary
    Figure 8b, 8c
  quote: Putative unit waveform subtypes did not exhibit any significant differences in the probability
    of spiking in response to single low-frequency light pulses (Kruskal–Wallis = 0.76, p = 0.68)
    or 20 Hz pulse trains (Kruskal–Wallis = 1.51, p = 0.47)
  statistics:
  - about: probability of spiking to single low-frequency pulses, three waveform subtypes
    test: Kruskal-Wallis test
    statistic: Kruskal-Wallis = 0.76
    p: 0.68
  - about: probability of spiking during 20 Hz trains, three waveform subtypes
    test: Kruskal-Wallis test
    statistic: Kruskal-Wallis = 1.51
    p: 0.47
  criterion: A claim of absence, judged on the paper's Kruskal-Wallis test across the three waveform
    subtypes (Methods, Analysis of electrophysiological data). Reproduced when neither test
    gives p < 0.05, the level of the Supplementary Figure 8 legend.
- id: figs8-waveform-types-differ
  statement: Type 1 waveform units show less reverberant activity in the 10 ms after single light pulses
    than types 2 and 3, and type 3 units have higher spontaneous spike rates than types 1 and 2.
  source: Supplementary Figure 8 legend
  inferred: Stated in the legend of Supplementary Figure 8, not in the main text. The supplement is
    supplied only as a PDF, which the quote checker does not read.
  statistics:
  - about: reverberant activity after single pulses, type 1 against type 2
    test: Kruskal-Wallis test, Dunn's post-hoc
    p: 0.05
    p_relation: "<"
  - about: reverberant activity after single pulses, type 1 against type 3
    test: Kruskal-Wallis test, Dunn's post-hoc
    p: 0.001
    p_relation: "<"
  - about: spontaneous spike rate, type 3 against type 1
    test: Kruskal-Wallis test, Dunn's post-hoc
    p: 0.0001
    p_relation: "<"
  - about: spontaneous spike rate, type 3 against type 2
    test: Kruskal-Wallis test, Dunn's post-hoc
    p: 0.01
    p_relation: "<"
- id: figs8c-no-20hz-in-vivo
  statement: In the intact DRN putative units never fire at or close to 20 Hz during light trains, unlike
    5-HT cells in slices.
  source: Results, A whole-brain functional map of the DRN 5-HT circuit, paragraph 2; Supplementary
    Figure 8c
  quote: putative units in the intact DRN never fired at or close to 20 Hz in vivo ... despite the fact
    that patched 5-HT cells in acute midbrain slices remained faithful to the train up to 20 Hz
- id: fmri-minimal-motion
  statement: The fMRI images show minimal motion, with a mean frame-wise displacement of 0.021 mm
    (SD 0.008).
  source: Results, A whole-brain functional map of the DRN 5-HT circuit, paragraph 3; Supplementary
    Figure 9c
  quote: The acquired images presented minimal motion (mean frame-wise displacement 0.021 ± 0.008 mm)
  expected:
    quantity: mean frame-wise displacement
    value: 0.021
    tolerance: 0.008
    unit: mm
  criterion: Motion parameters from 3dVolreg (Methods, Data processing) on each scan; the frame-wise
    displacement averaged over the scan, then over scans. The tolerance is the paper's SD. Open, the
    formula. Readings are (a) the sum of the absolute changes of the six parameters, rotations as arc
    length on a sphere; (b) the Euclidean norm of the changes of the three translations. For
    (a) the paper gives no radius; 5 mm, about half a mouse brain's width, is an assumption. Open,
    the scans. Readings are (i) all short-protocol CBV scans; (ii) all scans. Reproduced when one
    reading falls within tolerance.
- id: figs9g-cbv-larger-than-bold
  statement: CBV contrast gives a response about seven times larger than BOLD contrast.
  source: Results, A whole-brain functional map of the DRN 5-HT circuit, paragraph 3; Supplementary
    Figure 9g
  quote: CBV contrast leads to a seven-fold increase in response amplitude relative to that recorded
    with BOLD
  data: with_inputs
  expected:
    quantity: ratio of CBV to BOLD response amplitude
    value: 7
    tolerance: 0.7
  criterion: The paper is not consistent. The Results say seven-fold, the legend of Supplementary Figure
    9g "nearly 10 fold" for the prefrontal cortex, and the traces drawn there peak near -1.35% and
    -0.3%. The ratio is taken on mPFC (M4) block-averaged time courses (M2) of the ChR2 mice at 100%
    laser power (M8) and of the BOLD mice (n = 8). Open, the measure of amplitude. Readings are (a) the
    peak change of the group-mean block average; (b) the group-mean COPE (M3). Reproduced when one
    reading lies in 6.3 to 7.7, or in 9 to 11, the legend's value with the same 10%. Partially
    reproduced when the CBV response is larger than BOLD in both readings but no ratio is in range.
- id: figs9f-bold-same-pattern
  statement: BOLD fMRI recapitulates the features seen with CBV, a positive response at the DRN and
    negative responses in cortex.
  source: Supplementary Figure 9f and its legend
  inferred: Stated in the legend of Supplementary Figure 9f ("One-sample t-test of BOLD contrast fMRI
    (n=8) recapitulate features observed with CBV contrast"). The supplement is supplied only as a
    PDF, which the quote checker does not read.
  data: with_inputs
  criterion: One-sample t-test on the COPEs (M1, M3) of the 8 BOLD mice, the test the legend names. Open,
    the threshold, which the legend does not give. Readings are (a) sign-flipping with the
    cluster correction of M5; (b) uncorrected p < 0.05. Reproduced when the map has significant positive voxels
    in the DRN and significant negative voxels in the isocortex (M4). Partially reproduced when one
    of the two holds.
- id: fig2a-opposite-responses
  statement: In both the short and the long protocol, CBV increases in the DRN during illumination, while
    projection areas including the mPFC show a CBV decrease locked to the stimulus.
  source: Results, A whole-brain functional map of the DRN 5-HT circuit, paragraph 3; Figure 2a
  quote: In both stimulus paradigms, we found that CBV increased within the DRN during illumination,
    while projection areas including the medial prefrontal cortex predominately exhibited a
    tightly stimulus-locked CBV decrease
  data: with_inputs
  criterion: Shown in the paper by group-mean traces, with no test. Region time series (M2) of DRN and
    mPFC (M4), averaged over scans and mice, for the short (M8, n = 10) and long (n = 7) protocols,
    and COPEs (M3). Reproduced when in both protocols the group-mean COPE is positive in the DRN and
    negative in the mPFC, and the block-averaged trace moves in the same direction from its value at
    light onset to its value at light offset. Partially reproduced when this holds in one protocol.
- id: fig2a-rebound-overshoot
  statement: In projection areas the CBV decrease is followed by an immediate return to baseline and a
    rebound overshoot.
  source: Results, A whole-brain functional map of the DRN 5-HT circuit, paragraph 3; Figure 2a
  quote: CBV decrease, followed by an immediate return to baseline and rebound overshoot
  data: with_inputs
  criterion: No measure or window is given. The group-mean mPFC trace (M2, M4), averaged over the six
    blocks with the 20 s before each block as its baseline, is followed from the trough to the next
    block. Reproduced when it returns to that baseline before the next block and its mean from then
    to the next block is above it. Open, the protocol. Readings are (a) short; (b) long.
- id: fig2a-adaptation
  statement: Over the six stimulation blocks the response in projection areas shrinks from 2.6% to 1.7%,
    while the response in the DRN does not.
  source: Results, A whole-brain functional map of the DRN 5-HT circuit, paragraph 3; Figure 2a
  quote: the amplitude of the response decreased over the course of the six stimulation blocks in the
    projection areas, from 2.6% to 1.7%, but not in the DRN
  data: with_inputs
  expected:
  - quantity: response amplitude in projection areas, first block
    value: 2.6
    tolerance: 0.26
    unit: "% CBV"
  - quantity: response amplitude in projection areas, sixth block
    value: 1.7
    tolerance: 0.17
    unit: "% CBV"
  criterion: Magnitude of the CBV decrease in each block of the ChR2 mice at 100% laser power. The paper
    names no protocol, region or measure for the two numbers. Readings of the protocol are (a) short,
    which the scale bar of Figure 2a supports, as the drawn mPFC dips go from about 2.8% to 1.8% there
    and from about 4% to 3% in the long protocol; (b) long. Readings of the region are (i) mPFC, the
    one drawn; (ii) the mean over the regions with a negative group COPE. The amplitude is the peak of
    the group-mean trace (M2) in the block or the OFF period after it, against (x) the scan's baseline
    or (y) the 20 s before that block. Reproduced when under one reading both values are within
    tolerance and the DRN amplitude, measured the same way, is not smaller in the sixth
    block than in the first by more than 10%. Partially reproduced when the decrease is present in
    the projection areas and not in the DRN but the values are out of tolerance.
- id: fig2b-cope-by-region
  statement: Across the 39 regions the response is positive in the DRN and predominantly negative
    elsewhere, in the hippocampal formation, cortical subplate, cerebral nuclei and isocortex.
  source: Figure 2b; Results, A whole-brain functional map of the DRN 5-HT circuit, paragraph 3;
    Discussion, paragraph 1
  quote: this stimulation leads to an increase in CBV within the DRN that coincides with decreases in
    CBV throughout much of the brain
  data: with_inputs
  criterion: COPEs (M3) of the 39 regions (M4) in the 10 ChR2 mice (M8), short protocol. The box plots
    carry no test. Reproduced when the median COPE is positive in the DRN and negative in more than
    half of the other 38 regions. Medians are taken (a) over scans; (b) over animals, as the legend
    does not say which is drawn. The regions the figure shows with a clearly negative median include
    RtTg, HT, PrS, Cpu, Pal, Sep, Cg, Ect and mPFC; their signs are reported.
- id: fig2c-voxelwise-map
  statement: Compared with eYFP controls, ChR2 mice show a positive response confined to the DRN and a
    negative response over the hippocampal formation, cortical subplate, striatum and isocortex.
  source: Results, A whole-brain functional map of the DRN 5-HT circuit, paragraph 3 (cited there as
    Figure 2d); Figure 2c
  quote: revealed the extent of the elicited response, including a positive response confined within the
    DRN, and a negative CBV response distributed among the hippocampal formation, cortical subplate
    and striatum, and isocortex
  statistics:
  - test: non-parametric permutation test, voxel-wise t-statistic
    p: 0.05
    p_relation: "<"
    corrected: cluster corrected
    n: 10 ChR2-eYFP and 4 eYFP mice
  data: with_inputs
  criterion: Voxel-wise test (M1, M3, M5) of ChR2 (M8, n = 10) against eYFP (n = 4) mice, each direction
    as its own contrast, scans as in M6. The figure prints p <= 0.05, recorded as "<". Reproduced when
    a significant positive cluster includes the DRN, no positive cluster lies wholly outside it, and
    significant negative voxels lie in the hippocampal formation, the amygdala (cortical subplate),
    the striatum and the isocortex (M4). Partially reproduced when only the DRN part or only the
    negative part holds.
- id: figs9e-no-response-without-chr2
  statement: Illumination in mice without ChR2 (eYFP only) gives no significant response.
  source: Results, A whole-brain functional map of the DRN 5-HT circuit, paragraph 3; Figure 2a;
    Supplementary Figure 9e
  quote: Illumination in the absence of ChR2 produced no significant response, ruling out the
    possibility of light-induced heating artefacts
  data: with_inputs
  criterion: A claim of absence for which the paper names no test. The one-sample t-test it uses for a
    single group (Supplementary Figure 9f legend) is applied to the region COPEs (M3, M4) of the 4 eYFP
    mice at 100% laser power, scans averaged per mouse, with FDR over regions (M7). Reproduced when
    no region is significant at p < 0.05. As n = 4 gives little power, the mean COPEs are reported
    next to those of the ChR2 mice.
- id: figs9e-laser-power
  statement: The response does not differ between 33%, 66% and 100% laser power.
  source: Supplementary Figure 9e and its legend
  inferred: Stated in the legend of Supplementary Figure 9e (no statistical difference between the 3
    power levels, ANOVA, FDR corrected). The supplement is supplied only as a PDF, which the quote
    checker does not read.
  data: with_inputs
  criterion: A claim of absence, judged on the paper's test, an ANOVA of the region COPEs (M3, M4) over the
    3 power levels in the 6 mice of condition b, FDR corrected over regions at p < 0.05. The legend
    does not say whether the ANOVA is one-way or has mouse as a repeated factor; one-way is
    the test as written, and the repeated-measures form is shown as a variant. Reproduced when
    no region is significant.
- id: fig2d-no-correlation-with-projections
  statement: The regional response does not correlate with the density of DRN projections.
  source: Results, ofMRI response is independent of projection density, paragraph 1; Figure 2d;
    Supplementary Figure 12a
  quote: Surprisingly, we did not find significant correlations ... indicating that the anatomical
    architecture of the central 5-HT circuitry as such does not determine the functional
    consequences of its activation
  statistics:
  - test: correlation of group-averaged COPE with DRN projection density
    statistic: r = -0.005
    p: 0.972
    n: 38 regions
  data: with_inputs
  depends_on:
  - fig2b-cope-by-region
  criterion: A claim of absence, judged on the paper's correlation at p < 0.05. Pearson correlation (the
    coefficient named in the Figure 3 legend; the variances explained in the Results are the squares of
    the r values printed) over 38 regions of the group-averaged COPE against the regional mean
    of Allen experiment 114155190 (Supplementary Figure 11 legend), white matter removed (Results). The
    region left out of the 39 is the DRN, as its COPE of about 0.4 is absent from the plot. Open, the
    Allen measure (projection density or energy); both are shown, and density, the word on the axis,
    decides. Reproduced when p >= 0.05.
- id: figs12f-htr1f-correlation
  statement: The regional response correlates with 5-HT1F receptor gene expression, with a more negative
    response where expression is higher, explaining 52.6% of the variance.
  source: Results, ofMRI response is independent of projection density, paragraph 2; Supplementary
    Figure 12f
  quote: 5-HT 1F/2A/2C explain 52.6%, 21.2% and 30.8% of the variance in the hemodynamic response
    elicited by DRN 5-HT photostimulation, respectively
  statistics:
  - test: correlation of group-averaged COPE with 5-HT1F expression
    statistic: r = -0.725
    p: 2.0e-07
    n: 38 regions
  data: with_inputs
  depends_on:
  - fig2b-cope-by-region
  expected:
    quantity: variance in the response explained by 5-HT1F expression (r squared)
    value: 52.6
    tolerance: 5.26
    unit: "%"
  criterion: Pearson correlation over the same 38 regions as fig2d-no-correlation-with-projections, against
    the regional mean of Allen in situ experiment 69859867 (Supplementary Figure 11 legend).
    Open, the Allen expression measure. Readings are (a) energy; (b) density; (c) intensity.
    Reproduced when under one reading r is negative, p < 0.05 and the variance is within
    tolerance. Partially reproduced when sign and significance hold but the variance does not.
- id: fig2e-htr2a-correlation
  statement: The regional response correlates with 5-HT2A receptor gene expression, with a more negative
    response where expression is higher, explaining 21.2% of the variance.
  source: Results, ofMRI response is independent of projection density, paragraph 2; Figure 2e;
    Supplementary Figure 12d
  quote: 5-HT 1F/2A/2C explain 52.6%, 21.2% and 30.8% of the variance in the hemodynamic response
    elicited by DRN 5-HT photostimulation, respectively
  statistics:
  - test: correlation of group-averaged COPE with 5-HT2A expression
    statistic: r = -0.460
    p: 0.003
    n: 38 regions
  data: with_inputs
  depends_on:
  - fig2b-cope-by-region
  expected:
    quantity: variance in the response explained by 5-HT2A expression (r squared)
    value: 21.2
    tolerance: 2.12
    unit: "%"
  criterion: As figs12f-htr1f-correlation, with the same three readings, against Allen experiment 81671344
    (Supplementary Figure 11 legend). Reproduced when under one reading r is negative, p < 0.05
    and the variance is within tolerance; partially reproduced when only sign and significance hold.
- id: figs12e-htr2c-correlation
  statement: The regional response correlates with 5-HT2C receptor gene expression, explaining 30.8% of
    the variance. The correlation is positive, so the response is less negative where expression is
    higher, opposite in sign to 5-HT1F and 5-HT2A.
  source: Results, ofMRI response is independent of projection density, paragraph 2; Supplementary
    Figure 12e, which alone gives the sign
  quote: 5-HT 1F/2A/2C explain 52.6%, 21.2% and 30.8% of the variance in the hemodynamic response
    elicited by DRN 5-HT photostimulation, respectively
  statistics:
  - test: correlation of group-averaged COPE with 5-HT2C expression
    statistic: r = 0.555
    p: 0.0002
    n: 38 regions
  data: with_inputs
  depends_on:
  - fig2b-cope-by-region
  expected:
    quantity: variance in the response explained by 5-HT2C expression (r squared)
    value: 30.8
    tolerance: 3.08
    unit: "%"
  criterion: As figs12f-htr1f-correlation, with the same three readings, against Allen experiment 73636098
    (Supplementary Figure 11 legend). Reproduced when under one reading r is positive, p < 0.05
    and the variance is within tolerance; partially reproduced when only sign and significance hold.
- id: figs12bc-htr1a-htr1b-no-correlation
  statement: The regional response does not match the expression of the 5-HT1A and 5-HT1B receptors.
  source: Results, ofMRI response is independent of projection density, paragraph 2; Supplementary
    Figure 12b, 12c
  quote: distribution of 5-HT 1A and 5-HT 1B receptors did not match the ofMRI response pattern
  statistics:
  - about: 5-HT1A
    test: correlation of group-averaged COPE with expression
    statistic: r = -0.016
    p: 0.921
    n: 38 regions
  - about: 5-HT1B
    test: correlation of group-averaged COPE with expression
    statistic: r = -0.119
    p: 0.474
    n: 38 regions
  data: with_inputs
  depends_on:
  - fig2b-cope-by-region
  criterion: A claim of absence, judged on the paper's correlation (as in figs12f-htr1f-correlation) against
    Allen experiments 79556616 (5-HT1A) and 583 (5-HT1B) of the Supplementary Figure 11 legend. The
    expression measure is open there; the one that best matches the printed r of the five receptors
    together decides, as an assumption, and the others are shown. Reproduced when neither
    correlation has p < 0.05; partially reproduced when one has.
- id: fig3b-cortical-suppression
  statement: During DRN photoactivation MUA and LFP power decrease in frontal, somatosensory, motor and
    anterior cingulate cortex and return to baseline when the stimulus ends.
  source: Results, DRN photoactivation suppresses cortical neuronal activity, paragraph 2; Figure 3b
  quote: cells in the frontal, somatosensory, motor and anterior cingulate cortex exhibited
    stimulus-evoked decreases in both MUA and LFP power that rapidly returned to baseline upon
    stimulus termination
- id: fig3cd-delta-most-affected
  statement: The delta band of the cortical LFP is the most affected, falling gradually during the
    stimulus, with changes in LFP power starting about 5 s after stimulus onset.
  source: Results, DRN photoactivation suppresses cortical neuronal activity, paragraph 2; Figure 3c, 3d
  quote: Wavelet analysis revealed that delta bands were most affected, gradually declining in power upon
    optogenetically-triggered 5-HT release in the cortex ... Changes to LFP power occurred following a
    post-stimulus delay of about 5 s
- id: fig3e-delta-power-correlates-cope
  statement: Across cortical sites the CBV response correlates with the fractional change in delta power
    (r = 0.69), with stronger CBV decreases where delta power falls more.
  source: Figure 3e and its legend (lettered d in the legend); Results, DRN photoactivation suppresses
    cortical neuronal activity, paragraph 2, which calls the relation inverse to response amplitude
  quote: COPEs from various cortical regions correlate strongly with fractional changes in both the d
    delta power (Pearson r = 0.69; p = 0.004)
  statistics:
  - test: Pearson correlation
    statistic: r = 0.69
    p: 0.004
    n: 15 recording sites from 7 mice
  expected:
    quantity: Pearson r, COPE against fractional change in delta power
    value: 0.69
    tolerance: 0.069
- id: fig3f-burst-frequency-correlates-cope
  statement: Across cortical sites the CBV response correlates with the fractional change in burst
    frequency (r = 0.78).
  source: Figure 3f and its legend (lettered e in the legend)
  quote: e burst frequency (Pearson r = 0.78; p = 0.0006) recorded in 15 recording sites from 7 mice
  statistics:
  - test: Pearson correlation
    statistic: r = 0.78
    p: 0.0006
    n: 15 recording sites from 7 mice
  expected:
    quantity: Pearson r, COPE against fractional change in burst frequency
    value: 0.78
    tolerance: 0.078
- id: figs10-delta-tracks-cbv
  statement: LFP band power convolved with a hemodynamic response function correlates with the CBV
    response, markedly for delta (r = 0.75) and less for gamma (r = 0.24), while convolved MUA does
    not (r = -0.1).
  source: Results, DRN photoactivation suppresses cortical neuronal activity, paragraph 2; Supplementary
    Figure 10
  quote: The convolved LFP-derived band power correlated markedly with the CBV response evoked by 5-HT
    release ( r delta = 0.75 ± 0.16, r gamma = 0.24 ± 0.6, Supplementary Figure 10 ), while no
    discernible correlations could be established between convolved MUA signal and CBV ( r MUA = -0.1
    ± 0.34)
  expected:
  - quantity: mean r, convolved delta power against CBV
    value: 0.75
    tolerance: 0.16
  - quantity: mean r, convolved gamma power against CBV
    value: 0.24
    tolerance: 0.6
  - quantity: mean r, convolved MUA against CBV
    value: -0.1
    tolerance: 0.34
- id: fig4b-restraint-blunts-voxelwise
  statement: After acute restraint the negative CBV response to DRN photoactivation is reduced across the
    brain compared with controls.
  source: Results, Acute stress occludes the ofMRI response, paragraph 1; Figure 4b; Supplementary
    Figure 13
  quote: Second level analysis comparing restraint ( n = 7) to control ( n = 4) condition indicate a
    decrease in negative response amplitude in the restraint group relative to control across the brain
  statistics:
  - test: non-parametric permutation test, voxel-wise t-statistic
    p: 0.05
    p_relation: "<"
    corrected: cluster corrected
    n: 7 restraint and 4 control mice
  criterion: Voxel-wise test (M1, M3, M5) of restraint (condition d) against control (condition a) on the
    mean of each session's 3 scans (M6). The contrast is restraint greater than control, a less
    negative COPE after restraint, which the figure draws in blue. The figure prints p <= 0.05,
    recorded as "<". Reproduced when significant clusters of this contrast lie in both cortex and
    subcortex, as the figure shows, and the COPE there is less negative after restraint. Not
    reproduced when no cluster is significant. The opposite contrast is reported.
- id: fig4c-restraint-blunts-regions
  statement: After restraint the response amplitude is reduced in the majority of responding regions,
    including the DRN itself.
  source: Figure 4c and its legend; Results, Acute stress occludes the ofMRI response, paragraph 1
  quote: COPEs comparing restraint (blue) and control (red) indicate reduced response amplitudes in the
    majority of responding ROIs, including DRN (* p < 0.05, FDR corrected)
  statistics:
  - test: comparison of region COPEs, restraint against control (test not named)
    p: 0.05
    p_relation: "<"
    corrected: FDR
    n: 7 restraint and 4 control mice
  data: with_inputs
  criterion: Region COPEs (M3, M4), scans averaged per session (M6), restraint against control by the tests
    of M7. The figure stars 28 of the 39 regions, all but MBv, MnR, PAG, Pa, PaS, Post, NAc, FC,
    MC, PtA and VC. Open, which regions count as responding. Readings are (a) all 39; (b) those whose
    control COPE differs from zero by a one-sample t-test, FDR corrected. Reproduced when the DRN and more
    than half of the responding regions have a significantly smaller amplitude (COPE nearer zero) after
    restraint. Partially reproduced when more than half do but the DRN does not, or the DRN does but
    at most half of the regions do.
- id: fig4d-blunting-persists
  statement: The blunted response after restraint persists over the three consecutive scans of the session.
  source: Results, Acute stress occludes the ofMRI response, paragraph 1; Figure 4d
  quote: this effect persisted throughout three successive ofMRI scans
  data: with_inputs
  criterion: The paper shows group means with SD per scan for the DRN and the mPFC, with no test. Region COPEs
    (M3, M4) per scan. Reproduced when in each of the three scans the restraint mean is lower than the
    control mean in the DRN and less negative in the mPFC. Partially reproduced when this holds in all
    scans for one of the two regions only.
- id: figs14-normalised-no-difference
  statement: Once the responses of projection areas are normalised to that of the DRN, restrained mice and
    controls do not differ.
  source: Results, Acute stress occludes the ofMRI response, paragraph 2; Supplementary Figure 14
  quote: we normalised the COPEs of projection areas to the COPE of the DRN ... No statistical difference
    between acutely restrained animals and controls was apparent
  data: with_inputs
  depends_on:
  - fig4c-restraint-blunts-regions
  criterion: A claim of absence. Region COPEs of fig4c-restraint-blunts-regions are divided by the DRN COPE
    of the same condition and compared between the groups over the 38 projection areas. The DRN
    bars of Supplementary Figure 14 equal 1 and carry error bars, so the divisor is the group's mean
    DRN COPE and not each animal's own; division by the animal's own is a variant. The paper
    names no test for this comparison; the region-wise test of M7 with FDR is used, reading (a)
    deciding and (b) shown. Reproduced when no projection area is significant at p < 0.05.
- id: fig5b-fluoxetine-voxelwise
  statement: Fluoxetine strengthens the negative response in scans 2 and 3 relative to scan 1, compared with
    controls, in prefrontal, cingulate and peri-hippocampal cortex, amygdala and parts of the striatum.
  source: Figure 5b and its legend; Supplementary Figure 15; Results, Circuit regulation of DRN 5-HT
    connectivity by fluoxetine, paragraph 1
  quote: Second level analysis comparing fluoxetine ( n = 9) to control ( n = 4) condition indicate an
    increase in negative response amplitude in scan 2 and 3 relative to scan 1 in the prefrontal,
    cingulate and peri-hippocampal cortex, as well as amygdala and parts of the striatum, in the
    fluoxetine group
  statistics:
  - test: non-parametric permutation test, voxel-wise t-statistic
    p: 0.05
    p_relation: "<"
    corrected: cluster corrected
    n: 9 fluoxetine and 4 control mice
  data: with_inputs
  criterion: Voxel-wise test (M1, M3, M5) on the mean of scans 2 and 3 minus scan 1 (M6), condition c
    against condition a. The contrast is fluoxetine less than control, as the main figure has it; the
    legend of Supplementary Figure 15 prints ">" for the same map. The figure prints p <= 0.05,
    recorded as "<". Regions are those of M4, mPFC, Cg, Amy and Cpu; peri-hippocampal cortex is not
    defined and is read as any of Ect, Ent and PRh. Reproduced when significant voxels lie in all five
    areas; partially reproduced when they lie in one to four; not reproduced when no cluster is
    significant.
- id: fig5c-fluoxetine-regions
  statement: Fluoxetine gives a larger negative response relative to scan 1 than in controls in prefrontal and
    cingulate cortex, amygdala and striatum.
  source: Figure 5c and its legend; Results, Circuit regulation of DRN 5-HT connectivity by fluoxetine,
    paragraph 1
  quote: Fluoxetine administration elicited greater response amplitude in the prefrontal and cingulate
    cortex, as well as amygdala and striatum
  statistics:
  - test: comparison of region COPEs relative to scan 1, fluoxetine against control (test not named)
    p: 0.05
    p_relation: "<"
    corrected: FDR
    n: 9 fluoxetine and 4 control mice
  data: with_inputs
  criterion: Region COPEs (M3, M4), mean of scans 2 and 3 minus scan 1 (M6), fluoxetine against control by the
    tests of M7, FDR over the 39 regions. The figure stars 14 regions, RtTg, CA1, CA3, PrS, Amy, Cpu,
    Pal, Sep, Cg, Ect, Ent, IC, mPFC and SSC. Reproduced when the change is significantly more negative
    with fluoxetine in mPFC, Cg, Amy and Cpu, the four areas the text names. Partially reproduced
    when this holds in one to three of them. The other starred regions are reported.
E
python tools/claims_check.py claims/grandjean-2019.yaml paper/10.1038-s41467-018-08256-w.txt; python tools/claims_check.py claims/grandjean-2019.yaml paper/10.1038-s41467-018-08256-w.txt $TMPDIR/s1.txt | tail -8
grep -nP "—|\brather\b" claims/grandjean-2019.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/grandjean-2019.yaml'))['claims']
print(len(c),*(sum(k in x for x in c) for k in('quote','inferred','statistics','criterion','expected')))
print('no criterion:',[x['id'] for x in c if 'criterion' not in x])
from collections import Counter;print(Counter(x.get('data','dataset') for x in c))
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/grandjean-2019.yaml';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('''# Values printed only in images, which tools/claims_check.py reports as "VALUE NOT FOUND" and which
# were confirmed by reading, are the r and p values of Supplementary Figure 12. The dataset was not
''','''# tools/claims_check.py reports 9 p-values as "VALUE NOT FOUND" against the article text, as they are
# only in the supplement: 3 in the legend of Supplementary Figure 8 and 6 printed in the image of
# Supplementary Figure 12. Each was confirmed by reading. The dataset was not
''')
r('''The
    expression measure is open there; the one that best matches the printed r of the five receptors
    together decides, as an assumption, and the others are shown. Reproduced when neither
    correlation has p < 0.05; partially reproduced when one has.''','''The
    test is run under each of the three expression measures open there. Reproduced when neither
    correlation has p < 0.05, partially reproduced when one has, not reproduced when both have. If
    the measures disagree, the one adopted for the other receptors decides, as an assumption.''')
r('with the 20 s before each block as its baseline, is followed','with the 20 s before each block as its baseline (an assumption), is followed')
open(p,'w').write(s)
E
python tools/claims_check.py claims/grandjean-2019.yaml paper/10.1038-s41467-018-08256-w.txt | tail -1; git diff --stat; sed -n 1,30p claims/grandjean-2019.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/grandjean-2019.yaml` with 33 claims. It matches the schema and every quote is found word for word. The checker still exits non-zero, because it can't find 9 p-values in the article text. They appear only in the supplement (3 in the Supplementary Fig. 8 legend, 6 inside the Supplementary Fig. 12 image), and I confirmed each by reading.

## Text read
- **Article:** the PubMed Central full text (PMC6341094), including the Methods.
- **Supplement:** the 16-page Supplementary Information and the Reporting Summary.
- **Figures:** the article PDF was not under `paper/`, so I downloaded the open-access version from the publisher to read Figures 2 to 5.
- **Correction:** the 2021 correction changes authorship, funding and a permit number, not results.
- **Code:** the paper links no analysis code of its own. I read BROCCOLI, the fMRI tool it names, at commit `90da158` (2015-09-11). It fixes the response function, the detrending, a cluster-defining threshold of t = 2.5 and one-directional tests.

## Counts

| Item | Claims |
|---|---|
| Quotes | 30 (the other 3 are marked `inferred`, stated only in supplement legends) |
| Statistics | 14 |
| Criteria | 22 |
| Expected values | 10 |
| Need outside data (`with_inputs`: region atlas or Allen maps) | 19 |

The 11 claims without a criterion are histology or electrophysiology. By its archive description, the dataset holds only fMRI.

## Details the paper leaves open
- **Region masks:** none are given. Use deposited masks if there are any, otherwise Allen atlas structures.
- **Region-wise test:** not named. Either a two-sample t-test or a permutation test with gender as covariate.
- **The 10 ChR2 mice in Figure 2:** either the 4 controls plus the 6 laser-power mice, or every eligible mouse.
- **Scans in ChR2 against eYFP:** either averaged per session or all entered.
- **"Non-responder" exclusion:** no rule is given. Either all deposited mice, or without those the dataset marks as excluded.
- **Percent-change baseline:** either the volumes before the first block or the scan mean.
- **First-level contrast:** the block weights and percent scaling are not given. The criteria use the mean of the six blocks.
- **Frame-wise displacement:** no formula or set of scans is given. There are two readings of each, and the 5 mm radius is my assumption.
- **2.6% to 1.7% adaptation:** the protocol, region and baseline are not stated, with two readings of each. Figure 2a favours the short protocol.
- **Rebound overshoot:** no measure or window is given. The baseline is my assumption, and it is read on each protocol.
- **Allen expression measure:** energy, density or intensity.
- **"Responding" regions in Figure 4c:** either all 39 or only those with a significant control response.
- **Smaller choices:** the BOLD map threshold, the test for the eYFP mice, the form of the laser-power ANOVA, the test on normalised responses and the extent of "peri-hippocampal" cortex. Each is handled in its claim.

## Inconsistencies in the paper
- **CBV against BOLD:** the gain is "seven-fold" in the Results and "nearly 10 fold" in the supplement, while the drawn traces suggest about 4.5. The criterion accepts 7 or 10, each ±10%.
- **5-HT2C:** its correlation is positive, opposite to 5-HT1F and 5-HT2A. Only Supplementary Fig. 12 shows this.
- **Fluoxetine contrast:** the direction is printed as "<" in Figure 5 and ">" in Supplementary Fig. 15. I followed Figure 5.

## Missing
No text a claim needed was missing. The paper does not supply the region masks, the exclusion rule or its analysis scripts. I left out the comparison with the chemogenetic maps of reference 8, because the paper gives no measure or test for it.

## End of run

37 turns, 5 minutes, $2.16 at API prices, result: success.
