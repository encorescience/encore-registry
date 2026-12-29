# pimentel-2017 · claims · run 52314791565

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
ls -la paper claims | head -60; wc paper/*.txt; ls claims/pimentel* ; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1109-tbme.2016.2613124.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; cat schemas/claims.schema.json; ls papers | head; cat papers/datasets/pimentel-2017.yaml; grep -rl physionet papers/datasets | head; ls datasets 2>/dev/null | head; grep -n -A12 -i physionet docs/archives.md | head -60
```

```
total 580
drwxr-xr-x  2 runner runner   4096 Dec 28 14:48 .
drwxr-xr-x 20 runner runner   4096 Dec 28 14:48 ..
-rw-r--r--  1 runner runner 520819 Dec 28 14:48 10.1109-tbme.2016.2613124.pdf
-rw-r--r--  1 runner runner  57364 Dec 28 14:48 10.1109-tbme.2016.2613124.txt
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "paper",
    "claims"
  ],
  "properties": {
    "schema_version": {
      "const": 2
    },
[... 365 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1109-tbme.2016.2613124.pdf",
 "pages": "5-7"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch,WebSearch"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat docs/agents/claims.md 2>/dev/null | head -80; grep -liE "supplement[a-z]* (material |file )?(is|was|were|are|could) not" claims/*.yaml | head; grep -hiE -A2 "supplement[a-z]* (material |file )?(is|was|were|are|could) not" claims/*.yaml | head -50; sed -n 1,60p claims/bhogal-2017.yaml
```

```
You are the reader for paper `{key}` in the reproduction registry; its data are in {dataset}.{reader_several} The repository is checked out in the current directory. Read docs/protocol.md, the "Reader" section, first: it is the whole method for this run. Look at claims/fouke-2025.yaml for the file format.

Paper: doi:{paper}, "{title}". Its full text is under `paper/`: a `.txt` file per paper (main text, Methods and supplement, with a header saying where it came from), and the PDF where there is one. Read the text; open a PDF page only to read a figure or a table that the text garbles. If the full text, the Methods, or a supplement the results rest on is missing, stop and say what is missing: write no claims. Never write claims from the abstract. You may read the code the paper links to. Do not look at the dataset's data or its files; its title and description on the archive are enough to know which experiments it is meant to hold.

{existing}

Write the claims file as steps 1 to 4 of the Reader section say. Every part of every criterion's method comes from the paper or its code, cited; a detail none of them fixes is named as open, with the readings the paper allows. Check every quote with `python tools/claims_check.py {claims} paper/<text>.txt` and fix the quote, never the checker. Do not commit or push: the workflow commits your changes. Only `{claims}` is kept.

Provenance for the opening comment: written by an agent (model "{model}", Claude Code, runner "{runner}"), {date}, protocol as stated in docs/protocol.md.

Write prose plainly: no em dashes, never the word "rather". YAML plain scalars must not contain ": " (colon space).

Your final message is a report: the text read (version, supplement), the number of claims and how many have quotes, statistics and criteria; the details the paper leaves open and the readings named for each; anything missing from the paper that a claim needed. Be concise.

Run every command in the foreground and wait for it to finish.
cl
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; for u in "https://www.robots.ox.ac.uk/~davidc/" "http://www.robots.ox.ac.uk/~davidc/publications_rr.php" "https://pmc.ncbi.nlm.nih.gov/articles/PMC6051482/" "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6051482/supplementaryFiles"; do echo "== $u"; curl -sSL -m 40 -o out -w "%{http_code} %{content_type} %{size_download}\n" "$u"; file out; grep -aoiE '(href|src)="[^"]*(suppl|zip|\.m|code|rr|github|bidmc)[^"]*"' out | head -30; done
```

```
== https://www.robots.ox.ac.uk/~davidc/
200 text/html 141
out: HTML document, ASCII text
== http://www.robots.ox.ac.uk/~davidc/publications_rr.php
403 text/html; charset=iso-8859-1 199
out: HTML document, ASCII text
== https://pmc.ncbi.nlm.nih.gov/articles/PMC6051482/
200 text/html; charset=utf-8 222667
out: HTML document, Unicode text, UTF-8 text, with very long lines (730)
href="https://scholar.google.com/scholar_lookup?journal=BMC%20Med.%20Inf.%20Decision%20Making&amp;title=Predicting%20out%20of%20intensive%20care%20unit%20cardiopulmonary%20arrest%20or%20death%20using%20electronic%20medical%20record%20data&amp;author=C.%20Alvarez&amp;volume=13&amp;issue=28&amp;publication_year=2013&amp;pages=1-11&amp;pmid=23442316&amp;doi=10.1186/1472-6947-13-28&amp;"
href="https://scholar.google.com/scholar_lookup?journal=Resuscitation&amp;title=The%20ability%20of%20the%20national%20early%20warning%20score%20(NEWS)%20to%20discriminate%20patients%20at%20risk%20of%20early%20cardiac%20arrest,%20unanticipated%20intensive%20care%20unit%20admission,%20and%20death&amp;author=G.%20Smith&amp;volume=84&amp;issue=4&amp;publication_year=2013&amp;pages=465-470&amp;pmid=23295778&amp;doi=10.1016/j.resuscitation.2012.12.016&amp;"
href="https://scholar.google.com/scholar_lookup?journal=PloS%20one&amp;title=Estimating%20respiratory%20and%20heart%20rates%20from%20the%20correntropy%20spectral%20density%20of%20the%20photoplethysmogram&amp;author=A.%20Garde&amp;volume=9&amp;issue=1&amp;publication_year=2014&amp;pmid=24466088&amp;doi=10.1371/journal.pone.0086427&amp;"
href="https://scholar.google.com/scholar_lookup?journal=J.%20Clin.%20Monitoring%20Comput.&amp;title=Developing%20an%20algorithm%20for%20pulse%20oximetry%20derived%20respiratory%20rate%20(rr\documentclass[12pt]{minimal}%20\usepackage{amsmath}%20\usepackage{wasysym}%20\usepackage{amsfonts}%20\usepackage{amssymb}%20\usepackage{amsbsy}%20\usepackage{upgreek}%20\usepackage{mathrsfs}%20\setlength{\oddsidemargin}{-69pt}%20\begin{document}%20}{}
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/w/out | head -c 300 >/dev/null; curl -sSL -m 15 "https://www.robots.ox.ac.uk/~davidc/" | head -c 1500; echo; curl -sSL -m 15 -o /dev/null -w "%{http_code} %{url_effective}\n" "http://www.eng.ox.ac.uk/chi/"
```

**Agent calls Bash**

```bash
curl -sSL -m 20 "https://physionet.org/content/bidmc/1.0.0/" | python3 -I -c "
import sys,re,html
t=sys.stdin.read()
t=re.sub(r'(?s)<(script|style).*?</\1>','',t)
t=html.unescape(re.sub(r'<[^>]+>',' ',t))
t=re.sub(r'\s+',' ',t)
i=t.find('Abstract'); j=t.find('Files',i+3000)
print(t[i:i+7000])"
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sSL -m 20 "https://pmc.ncbi.nlm.nih.gov/articles/PMC6051482/" | grep -aoiE '(https?:)?//?[^" ]*(blobs|/bin/|supp)[^" ]*' | sort -u | head -20; grep -n -i suppl <(curl -sSL -m 20 "https://pmc.ncbi.nlm.nih.gov/articles/PMC6051482/" | sed 's/<[^>]*>/ /g') | cut -c1-300 | head; python3 -c "import fitz" 2>&1; python3 -c "import pypdf" 2>&1; which mutool gs convert pdftotext uv pip
```

**Agent calls WebSearch**

```json
{
 "query": "Pimentel \"Toward a Robust Estimation of Respiratory Rate From Pulse Oximeters\" MATLAB code multiple autoregressive models github BIDMC"
}
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/fig; cd $TMPDIR/fig; curl -sSL -m 20 "https://pmc.ncbi.nlm.nih.gov/articles/PMC6051482/" -o p.html; grep -oE 'https://cdn[^" ]*pimen[^" ]*jpg' p.html | sort -u > u; cat u; for u in $(cat u); do curl -sSL -m 20 -O "$u" & done; wait; ls -la; pwd; sed 's/<[^>]*>/ /g' p.html | grep -n -i supplem | cut -c1-400
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sSL -m 20 -w "\n%{http_code} %{size_download}\n" "https://physionet.org/content/bidmc/1.0.0/" | sed 's/<[^>]*>/ /g' | grep -v '^\s*$' | cut -c1-1500 | sed -n '30,150p'
```

**Agent calls Bash**

```bash
curl -sSL -m 20 "https://api.github.com/repos/peterhcharlton/RRest/git/trees/HEAD?recursive=1" | python3 -I -c "
import json,sys
d=json.load(sys.stdin); print(d.get('sha'),d.get('truncated'),d.get('message'))
[print(x['path']) for x in d.get('tree',[]) if x['path'].endswith('.m')]"; curl -sSL -m 20 https://api.github.com/repos/peterhcharlton/RRest/commits?per_page=1 | grep -m1 sha
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent**

The paper links no code. The archive page names the RRest toolbox, by co-author Charlton, and it seems to include this algorithm. I'll read the relevant files along with the figures.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; B=https://raw.githubusercontent.com/peterhcharlton/RRest/f5022e7029c5b6d6b8159b665dccc2c8f267976e/RRest_v3.0/Algorithms; for f in estimate_rr/ARM estimate_rr/ARP estimate_rr/WCH fuse_rr/SFu setup_universal_params calculate_sqi/calculate_sqi estimate_ref_rr/estimate_ref_rr; do curl -sSL -m 20 "$B/$f.m" -o $(basename $f).m & done; wait; wc -l *.m; cat ARM.m ARP.m WCH.m SFu.m; grep -nE "winLeng|winStep|resample|filt_resample|range|ar_|sqi|buffer" setup_universal_params.m | head -60; grep -n -i -E "bidmc|ann|agree|mean|diff" estimate_ref_rr.m | head -50
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/pimen3ab-2613124.jpg"
}
```

```
66 ARM.m
   76 ARP.m
   37 SFu.m
   65 WCH.m
  308 calculate_sqi.m
  770 estimate_ref_rr.m
  386 setup_universal_params.m
 1708 total
function rr = ARM(rel_data, wins, up)
%ARM calculates the power spectral density of a signal using
% autoregressive modelling, and finds the RR, using the median spectral
% method.
%
%	            ARM(option, up)
%
%	Inputs:
%       rel_data    .t  vector of times
%                   .v  vector of resp Sig values
%                   .fs sampling freq
%       up              universal parameters structure
[... 295 more lines not kept]
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/pimen4ab-2613124.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/pimen2abcdefg-2613124.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
curl -sSL -m 20 -H "Accept: application/vnd.citationstyles.csl+json" https://doi.org/10.5683/SP2/NLB8IT | python3 -I -c "
import json,sys;d=json.load(sys.stdin);print(d.get('title'),d.get('publisher'),d.get('issued'),d.get('version'),str(d.get('abstract'))[:900])"
curl -sSL -m 20 "https://borealisdata.ca/api/datasets/:persistentId/versions/:latest?persistentId=doi:10.5683/SP2/NLB8IT" | python3 -I -c "
import json,sys;d=json.load(sys.stdin)['data'];print(d['versionNumber'],d['versionMinorNumber'],d.get('releaseTime'))"
python3 -c "
from math import exp,erfc,sqrt
for x in (8.75,10.87,46.26,38.12): print('df4',x,exp(-x/2)*(1+x/2))
for x in (2.33,2.61): print('df1',x,erfc(sqrt(x/2)))"
grep -h -A1 "data: elsewhere" claims/*.yaml | grep where | head -4
```

Result: the fetched text is not kept.

**Agent**

The printed p-values match 4 degrees of freedom for methods and 1 for window size. That means the window-size test pooled the errors of all five methods. Now I'll write the file.

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'EOF'
import textwrap, sys
out=[]
HEAD = open(sys.argv[1]).read()
def w(key,text,ind=2):
    text=" ".join(text.split())
    assert ": " not in text and "—" not in text and " rather " not in text,(key,text)
    out.append(" "*ind+key+": >-"); out.extend(textwrap.wrap(text,92,initial_indent=" "*(ind+2),subsequent_indent=" "*(ind+2),break_long_words=False,break_on_hyphens=False))
CB="Borealis doi:10.5683/SP2/NLB8IT, version 1.1 (CapnoBase IEEE TBME Respiratory Rate Benchmark, the 42 test recordings; the paper gives www.capnobase.org)"
def claim(id,st,src,quote=None,inferred=None,stats=(),exp=(),crit=None,dep=(),cb=False):
    out.append(f"- id: {id}"); w("statement",st); w("source",src)
    if quote: w("quote",quote)
    if inferred: w("inferred",inferred)
    if stats:
        out.append("  statistics:")
        for s in stats:
            first=True
            for k,v in s.items():
                pre="  - " if first else "    "; first=False
                if k=="ci":
                    out.append(pre+"ci:"); out.extend([f"      level: 0.95",f"      low: {v[0]}",f"      high: {v[1]}","      unit: breaths per minute"])
                elif isinstance(v,str): out.append(f'{pre}{k}: "{v}"')
                else: out.append(f"{pre}{k}: {v}")
    if cb:
        out.append("  data: elsewhere"); w("where",CB)
    if dep:
        out.append("  depends_on:"); out.extend(f"  - {d}" for d in dep)
    if exp:
        out.append("  expected:")
        for q,v,t,u in exp:
            out.extend([f"  - quantity: {q}",f"    value: {v}",f"    tolerance: {t}",f"    unit: {u}"])
    if crit: w("criterion",crit)
B="breaths per minute"
P="percent of windows"
def mae(name,vals): return [(f"{name}, {l} of per-record MAE",v,round(v*.1,3),B) for l,v in zip(("median","25th percentile","75th percentile"),vals)]
def med(ds): return [(f"{m}, median of per-record MAE",v,round(v*.1,3),B) for m,v in ds]
def cis(ds,n): return [{"about":f"{m} minus proposed, difference of median MAEs","test":"confidence interval for a difference of two medians (Bonett and Price 2002, reference 38)","ci":c,"n":n} for m,c in ds]
KW="Kruskal-Wallis test"
BON="Bonferroni post-hoc pairwise comparison after Kruskal-Wallis"
def ph(m,p,n,rel=None):
    d={"about":f"proposed against {m}","test":BON,"p":p}
    if rel: d["p_relation"]=rel
    d["corrected"]="Bonferroni, 10 pairwise comparisons"; d["n"]=n; return d
nb="53 recordings, one MAE per recording and method"; nc="42 recordings, one MAE per recording and method"

# ---- BIDMC
claim("bidmc-valid-reference-windows",
 "In the BIDMC dataset the two annotators' respiratory rates agree within 2 breaths per minute in 97.5% of the 32 s windows, which are kept as valid reference windows.",
 "Section IV-A, 2) The BIDMC Dataset, paragraph 2",
 "using a window size of 32 s, for example, resulted in 97.5% of all available reference windows being deemed to be \"valid\" according to our criterion",
 exp=[("reference windows with annotators within 2 breaths per minute, 32 s windows",97.5,1.0,P)],
 crit="""Reference RR as in the header (R1 to R3; Section IV-A), 32 s windows every 3 s (Section IV-B). The value is the
 percentage of windows of all 53 recordings in which the two annotators' RR differ by no more than 2 breaths per minute.
 Readings the text allows are (a) all windows pooled and (b) the mean over recordings of each recording's percentage; and for a
 window where an annotator has fewer than two breaths, so no RR, (i) it is not an available window or (ii) it is counted as not valid.
 Reproduced when any reading is within tolerance. The tolerance is 1 point, not 10%, because 10% would reach 100% and accept any
 agreement; the calculation is deterministic on the same recordings and annotations. The value for 64 s windows is reported too.""")
claim("bidmc-reference-rr-range",
 "The reference respiratory rates of the BIDMC windows fall in the range of 5 to 25 breaths per minute.",
 "Results, paragraph on Figure 4 (after the Kruskal-Wallis results); Figure 4(b)",
 "In the BIDMC dataset, it may be seen that the distribution of RR values falls into the range 5 - 25 breaths per min.",
 dep=["bidmc-valid-reference-windows"],
 crit="""Reference RR (header, R1 to R3) of the valid 32 s windows, the windows of Figure 4 (its legend). Two readings of which
 windows are plotted are (a) those valid by reference and by SQI, since Figure 4 compares reference with estimate, and (b) all valid by reference. The
 protocol's rule for a range applies, so the bounds are widened by 10% to 4.5 and 27.5. Reproduced when every window is inside under
 either reading. Partially reproduced when at least 95% of windows are inside, an allowance set here because the Discussion says "concentrated in"
 this range. The minimum, maximum and the share inside 5 to 25 are reported.""")
RETB="""The value is the mean over the 53 recordings of the percentage of windows retained (Table I caption, "per record"), windows
 every 3 s for 32 s and every 6 s for 64 s (Section IV-B). SQI as in the header (S1 to S4). The denominator is open. Readings are
 (a) all windows of the recording, those with SQI of at least 0.9 retained; (b) the same among windows with a valid reference; (c) all windows of the recording, retained
 only when both SQI and reference are valid. """
claim("bidmc-proposed-retention",
 "On the BIDMC dataset the signal quality index keeps on average 94% of the windows of a recording for the proposed method, at both window sizes, so about 6% are discarded.",
 "Table I, columns N (SD), BIDMC dataset, row Proposed; Results, last paragraph",
 "while a substantially reduced number of estimations (6%) were discarded by the approach proposed here",
 exp=[("windows retained by the proposed method, 32 s, mean over recordings",94,9.4,P),("windows retained by the proposed method, 64 s, mean over recordings",94,9.4,P)],
 crit=RETB+"""Reproduced when both values are within tolerance under a denominator reading. The SDs over recordings (Table I gives 16 and 18)
 are reported beside them. The Fleming, Shelley and Nilsson rows have the same N by construction, since all use the same SQI (Section IV-B).""")
claim("bidmc-karlen-retention",
 "On the BIDMC dataset the smart fusion of Karlen et al. gives an estimate for only about a third of the windows (35% at 32 s, 34% at 64 s), far fewer than the proposed method, because windows where the three estimates disagree are discarded.",
 "Table I, columns N (SD), BIDMC dataset, row Karlen (2013); Results, last paragraph",
 "using the BIDMC dataset, for a window size of 32 secs, in average, 65% of the windows in each record were discarded using the fusion approach proposed by Karlen et al. in [16]",
 dep=["bidmc-proposed-retention"],
 exp=[("windows retained by Karlen (2013), 32 s, mean over recordings",35,3.5,P),("windows retained by Karlen (2013), 64 s, mean over recordings",34,3.4,P)],
 crit=RETB+"""A window is further discarded when the standard deviation of the three FFT estimates exceeds 4 breaths per minute (Section
 II-B; header, K1 to K3). Reproduced when both values are within tolerance under a denominator reading and both are below the proposed method's. Partially reproduced when
 Karlen (2013) keeps fewer windows than the proposed method at both sizes but a value is outside tolerance. Not reproduced when it does not keep fewer.""")
MT="""Reproduced when all values are within tolerance. Partially reproduced when the median is outside its tolerance but within the
 interquartile range the paper prints, or when the median is within tolerance and a quartile is not. Not reproduced otherwise. """
MW="Per-record MAE (equation 2) over windows with SQI of at least 0.9 and a valid reference (Sections IV-A and IV-B), then the median and quartiles over the 53 recordings. "
for s,v,o in ((32,(4.0,1.8,5.5),"a window size of 32 seconds"),(64,(2.7,1.5,5.3),None)):
    claim(f"bidmc-proposed-mae-{s}s",
     f"On the BIDMC dataset with {s} s windows, the proposed multiple autoregressive model method has a median per-record mean absolute error of {v[0]} breaths per minute (quartiles {v[1]} and {v[2]}).",
     f"Table I, window size {s} secs, BIDMC dataset, row Proposed; Figure 3(b)"+("; Abstract, Results" if s==32 else ""),
     quote="mean absolute errors (median, 25th-75th percentiles for a window size of 32 seconds) of 1.5 (0.3-3.3) and 4.0 (1.8-5.5) breaths per minute (for each dataset respectively)" if s==32 else None,
     inferred=None if s==32 else "Numbers from Table I and Figure 3(b); no sentence of the paper states them for 64 s windows.",
     dep=["bidmc-valid-reference-windows"],exp=mae(f"proposed method, BIDMC, {s} s",v),
     crit=MW+"Proposed method, reference and SQI as in the header (A1 to A7, R1 to R3, S1 to S4), with the rule there for open details. "+MT)
CT="""Reproduced when all four medians are within tolerance. Partially reproduced when two or three are. Not reproduced otherwise. The
 tolerance is 10% (header, Tolerances). The table's differences from the proposed method and their intervals (Bonett and Price 2002, reference 38) are computed and
 shown; the table calls them mean differences, but the Methods (Section IV-B) and the numbers show that they are differences of medians."""
CM="""Per-record MAE (equation 2) of each method over the windows it gives an estimate for, among those with SQI of at least 0.9 and a valid
 reference (Section IV-B), and its median over recordings. The four methods are as in the header (K, F, L and N), with the rule there for their open details. """
tb={32:([("Karlen (2013)",5.8),("Fleming (2007)",5.2),("Shelley (2006)",3.5),("Nilsson (2000)",5.4)],[("Karlen (2013)",(-0.8,4.4)),("Fleming (2007)",(-0.6,2.9)),("Shelley (2006)",(-3.2,2.1)),("Nilsson (2000)",(-0.2,2.9))]),
    64:([("Karlen (2013)",5.7),("Fleming (2007)",5.5),("Shelley (2006)",2.3),("Nilsson (2000)",4.6)],[("Karlen (2013)",(0.1,6.0)),("Fleming (2007)",(0.7,4.9)),("Shelley (2006)",(-2.1,1.3)),("Nilsson (2000)",(0.2,3.7))])}
tc={32:([("Karlen (2013)",1.2),("Fleming (2007)",1.4),("Shelley (2006)",4.5),("Nilsson (2000)",10.5)],[("Karlen (2013)",(-1.6,1.2)),("Fleming (2007)",(-1.4,1.3)),("Shelley (2006)",(0.2,5.8)),("Nilsson (2000)",(6.9,10.6))]),
    64:([("Karlen (2013)",0.8),("Fleming (2007)",1.1),("Shelley (2006)",2.2),("Nilsson (2000)",10.2)],[("Karlen (2013)",(-2.2,0.2)),("Fleming (2007)",(-1.9,0.5)),("Shelley (2006)",(-3.0,3.7)),("Nilsson (2000)",(6.5,10.3))])}
def comp(ds,s,t,cb):
    m,c=t[s]; D="CapnoBase" if cb else "BIDMC"
    claim(f"{D.lower()}-comparators-mae-{s}s",
     f"On the {D} dataset with {s} s windows, the median per-record mean absolute errors of the four published methods are "+", ".join(f"{v} ({a})" for a,v in m)+" breaths per minute.",
     f"Table I, window size {s} secs, {D} dataset; Figure 3({'a' if cb else 'b'})",
     inferred="Numbers from Table I and Figure 3; no sentence of the paper states them."+(" The table's rows print Shelley (2016) for the method the text calls Shelley (2006)."),
     stats=cis(c,nc if cb else nb),exp=med(m),cb=cb,
     dep=[] if cb else ["bidmc-valid-reference-windows"],
     crit=CM+CT+(" For Nilsson (2000) the table prints a median of 10.5, while its difference of 8.7 from the proposed 1.5 and the line in Figure 3(a) imply 10.2; the tolerance covers both." if cb and s==32 else ""))
comp("b",32,tb,False); comp("b",64,tb,False)
KWT="""Kruskal-Wallis test on the per-record MAEs of the five methods (Section IV-B, "to compare the median of the MAEs of the different
 methods"), five groups, 4 degrees of freedom (the printed statistic and p-value agree with 4), at the 5% level. A recording for which a method gives
 no estimate is left out of that method's group. Methods as in the header. """
claim("bidmc-methods-no-difference-32s",
 "On the BIDMC dataset with 32 s windows, the errors of the five methods do not differ significantly.",
 "Results, paragraph after Table I on the Kruskal-Wallis test, 32 s windows",
 "For the BIDMC dataset, the Kruskall-Wallis test showed that there was no statistical difference between the errors of the methods tested at a level of significance of 5%",
 stats=[{"test":KW,"statistic":"chi-square = 8.75","p":0.068,"n":nb}],dep=["bidmc-proposed-mae-32s","bidmc-comparators-mae-32s"],
 crit=KWT+"A claim of absence, judged on this test alone. Reproduced when p is 0.05 or more, not reproduced when it is below. The statistic and the five medians are given either way.")
claim("bidmc-methods-differ-64s",
 "On the BIDMC dataset with 64 s windows, the errors of the five methods differ significantly.",
 "Results, paragraph on the 64 s window size",
 "Using a window size of 64 secs, the Kruskal-Wallis test showed that there were significant differences between the RR estimation methods for both the CapnoBase ... and BIDMC",
 stats=[{"test":KW,"statistic":"chi-square = 10.87","p":0.028,"n":nb}],dep=["bidmc-proposed-mae-64s","bidmc-comparators-mae-64s"],
 crit=KWT+"Reproduced when p is below 0.05, not reproduced otherwise.")
PH="""Pairwise comparisons of the mean ranks of the Kruskal-Wallis test, Bonferroni corrected for the 10 pairs, at 0.05 (Section IV-B).
 The text does not say whether its p-values are printed after correction. Readings are (a) corrected p (times 10, at most 1) below 0.05, and (b) printed p uncorrected, below 0.05.
 Reading (a) is the one the Methods state. """
claim("bidmc-proposed-better-than-nilsson-64s",
 "On the BIDMC dataset with 64 s windows, the proposed method's error differs significantly from that of Nilsson (2000), being lower, and is comparable with those of the other three methods.",
 "Results, paragraph on the 64 s window size, last sentence; Table I for the direction",
 "Our method was found to have a significantly different performance than the approach proposed by Nilsson (p < 0.001 and p = 0.041 for CapnoBase and BIDMC datasets, respectively), but comparable performances to the other methods",
 stats=[ph("Nilsson (2000)",0.041,nb)],dep=["bidmc-methods-differ-64s"],
 crit=PH+"""Reproduced when the proposed method differs from Nilsson (2000) with the lower median MAE, and does not differ from Karlen (2013),
 Fleming (2007) or Shelley (2006). Partially reproduced when the difference from Nilsson (2000) holds and another method differs too. Not reproduced when it does not differ from Nilsson (2000).
 Table I's intervals for Karlen (2013) (0.1 to 6.0) and Fleming (2007) (0.7 to 4.9) leave out zero, so the paper's interval and its test do not agree for these; the test decides.""")
WS="""Kruskal-Wallis test of the per-record MAEs at 32 s against those at 64 s, the errors of all five methods pooled in each group
 (Section IV-B, "between the two window sizes across the different methods"), two groups, 1 degree of freedom (the printed statistic and p-value agree
 with 1). A claim of absence, judged on this test at the 5% level. Reproduced when p is 0.05 or more, not reproduced when it is below. The two medians
 are given either way, and the same test within each method as a variant."""
WQ="The different window sizes used for estimating RR did not show a substantial difference in error for both CapnoBase (χ2 = 2.61, p = 0.106) and BIDMC (χ2 = 2.33, p = 0.127) datasets."
claim("bidmc-window-size-no-difference",
 "On the BIDMC dataset the errors with 32 s and 64 s windows do not differ significantly across the five methods.",
 "Results, paragraph 2",WQ,stats=[{"test":KW,"statistic":"chi-square = 2.33","p":0.127,"n":"5 methods by 53 recordings at each window size"}],
 dep=["bidmc-proposed-mae-32s","bidmc-comparators-mae-32s","bidmc-proposed-mae-64s","bidmc-comparators-mae-64s"],crit=WS)
TQ="In general, however, a trend for lower error rates when larger windows are used can be observed for all methods (Fig. 3)."
def TR(ex): return f"""For each of the five methods, the per-record MAE at 64 s against 32 s. The paper gives no test and does not say which summary shows the
 trend. Readings from Figure 3, which plots them, are (a) the median and (b) the mean over recordings. Reproduced when all five methods have the lower error at 64 s under
 either reading. Partially reproduced when three or four do. Not reproduced otherwise. {ex} The size of each change is reported."""
claim("bidmc-larger-window-trend","On the BIDMC dataset, errors tend to be lower with 64 s than with 32 s windows, for all methods.",
 "Results, paragraph 2; Figure 3(b)",TQ,dep=["bidmc-proposed-mae-32s","bidmc-comparators-mae-32s","bidmc-proposed-mae-64s","bidmc-comparators-mae-64s"],
 crit=TR("The paper's own Table I has one exception on this dataset, the median of Fleming (2007), 5.2 at 32 s and 5.5 at 64 s."))
claim("bidmc-karlen-larger-error",
 "Discarding windows whose three estimates disagree (Karlen 2013) does not improve accuracy on the BIDMC dataset, where it gives larger errors than the proposed method.",
 "Discussion, paragraph on Karlen et al., last sentence; Figure 3(b), Table I",
 "While this strategy led to a good performance (compared to that of the proposed method) using CapnoBase recordings, it generated larger estimations errors with the BIDMC dataset",
 stats=cis([("Karlen (2013), 32 s",(-0.8,4.4)),("Karlen (2013), 64 s",(0.1,6.0))],nb),
 dep=["bidmc-proposed-mae-32s","bidmc-proposed-mae-64s","bidmc-comparators-mae-32s","bidmc-comparators-mae-64s"],
 crit="""Median over recordings of the per-record MAE (Table I) of Karlen (2013) against the proposed method. Reproduced when it is
 larger for Karlen (2013) at both window sizes, partially reproduced when at one, not reproduced when at neither. The 95% interval of the difference (Bonett and Price 2002, reference 38) is
 reported, as is the comparison on only the windows both methods estimate. The paper's interval at 32 s includes zero.""")
claim("bidmc-proposed-underestimates",
 "On the BIDMC dataset with 32 s windows, the proposed method underestimates the respiratory rate in a substantial proportion of windows with reference rates of 12 to 25 breaths per minute.",
 "Results, paragraph on Figure 4; Figure 4(b); repeated in the Discussion",
 "our method underestimated RR for a substantial proportion of windows through the range of 12 to 25 breaths per min for this dataset (Fig. 4)",
 dep=["bidmc-proposed-mae-32s"],
 crit="""Windows of 32 s with SQI of at least 0.9 and a valid reference of 12 to 25 breaths per minute; the error is the estimate minus the
 reference, as plotted in Figure 4(b). The paper gives no threshold or proportion, so both are set here. A window is underestimated when the estimate is more than 2 breaths per minute
 below the reference, 2 being the agreement the paper asks of its annotators (Section IV-A), and overestimated when more than 2 above. Reproduced when at least 10% of
 the windows are underestimated and they outnumber the overestimated ones. Partially reproduced when they outnumber them but are under 10%. Not reproduced otherwise. The proportions at
 thresholds of 1 and 5, the mean error, and the number of recordings that contribute are reported.""")
claim("bidmc-underestimation-low-frequency",
 "The underestimation on the BIDMC dataset is caused by low-frequency, non-respiratory processes in the PPG, such as Mayer waves near 0.12 Hz and variations near 0.05 Hz, which the method does not tell apart from breathing.",
 "Discussion, paragraph beginning \"We also observe that the proposed method underestimates RR\"",
 "This is caused by the presence of low-frequency, non-respiratory processes that our method was not able to distinguish from the true underlying respiratory process.",
 dep=["bidmc-proposed-underestimates"],
 crit="""The paper offers this as an explanation, without a test. What its text allows to be checked is whether the wrong estimates lie at the
 frequencies it names (about 0.12 Hz, 7.2 per minute, and about 0.05 Hz, 3 per minute). Among the underestimated windows of bidmc-proposed-underestimates, the share with an
 estimate of at most 0.15 Hz (9 per minute), which is 0.12 Hz plus the 1/32 Hz resolution of a 32 s window, a bound set here. Reproduced when the share is over half, and not reproduced
 otherwise. This shows consistency with the explanation and not the cause, and the outcome rests on this operational rule.""")
claim("bidmc-spectrum-magnitude-weights-noise",
 "A noisier respiratory-induced variation gives an autoregressive spectrum of lower magnitude, so that it weighs less in the fused median spectrum.",
 "Discussion, paragraph beginning \"With patients who are elderly\"; Figure 2(b) to 2(g) and its legend",
 "The magnitude of the spectrum corresponding to a noisy waveform is lower than that corresponding to a less noisier waveform (Fig. 2).",
 dep=["bidmc-proposed-mae-32s"],
 crit="""The paper shows this on one example 32 s window, whose recording and dataset it does not name, and gives no measure of noise, so the
 example cannot be repeated and a test is set here. For each window of bidmc-proposed-mae-32s, each of the three signals (RIIV, RIAV, RIFV) has its own spectrum, the median of its spectra over
 orders 2 to 19 (Section III-B), with a peak height and a peak frequency within the respiratory range. The noisiest signal is the one whose peak frequency is farthest from the
 reference RR, the least noisy the nearest. The value for a recording is the share of its windows where the noisiest signal has the lower peak. Reproduced when the median over
 recordings exceeds 0.5 with p below 0.05 in a two-sided Wilcoxon signed-rank test against 0.5, not reproduced otherwise. Both spectrum readings (header, A5) are run, and the outcome rests on this operational rule.""")
FQ="implemented with a fixed model order of 11, which was seen to achieve the best performance on both datasets from all other model orders and strategies for determining a single best model order (such as the AIC and BIC)"
FC="""Fleming (2007) as in the header (F1 to F3), with each fixed order from 2 to 19 (the orders of the proposed method, Section III-B; the paper
 does not list those it tried) and with the order chosen per window by AIC and by BIC over the same range. Performance is the median over recordings of the per-record MAE (Section IV-B). The
 window size is not given, so both are readings. Reproduced when order 11 has the lowest median MAE, or is within 0.1 breaths per minute (the precision of Table I) of the lowest, at either size.
 Partially reproduced when it is within 10% of the lowest. Not reproduced otherwise. The footnote says that the analysis is not included in the paper, so there are no numbers to match."""
claim("bidmc-fleming-order-11-best","On the BIDMC dataset, the single-model method of Fleming (2007) performs best with an autoregressive order of 11, compared with other fixed orders and with orders chosen by AIC or BIC.",
 "Discussion, paragraph on model fusion, and footnote 1",FQ,dep=["bidmc-comparators-mae-32s","bidmc-comparators-mae-64s"],crit=FC)

# ---- CapnoBase
CC=lambda t:t.replace("53 recordings","42 recordings").replace("Table I gives 16 and 18","Table I gives 18 and 19").replace(" and a valid reference (Sections IV-A and IV-B)"," (Section IV-B)").replace("(b) the same among windows with a valid reference; (c) all windows of the recording, retained only when both SQI and reference are valid. ","(b) the same among windows in which the reference has at least two breaths. ")
RETC=CC(" ".join(RETB.split())+" ")
claim("capnobase-proposed-retention","On the CapnoBase dataset the signal quality index keeps on average 92% of the windows of a recording for the proposed method, at both window sizes.",
 "Table I, columns N (SD), CapnoBase dataset, row Proposed",
 inferred="Numbers from Table I; the abstract says only that over 90% of the input data are kept.",cb=True,
 exp=[("windows retained by the proposed method, 32 s, mean over recordings",92,9.2,P),("windows retained by the proposed method, 64 s, mean over recordings",92,9.2,P)],
 crit=RETC+"Reproduced when both values are within tolerance under a denominator reading.")
claim("capnobase-karlen-retention","On the CapnoBase dataset the fusion of Karlen et al. keeps fewer windows than the proposed method (61% at 32 s and 64% at 64 s, against 92%).",
 "Results, last paragraph; Table I, columns N (SD), CapnoBase dataset, row Karlen (2013)",
 "The proposed approach retains more estimations than that by Karlen (2013) in both datasets (Table I).",cb=True,dep=["capnobase-proposed-retention"],
 exp=[("windows retained by Karlen (2013), 32 s, mean over recordings",61,6.1,P),("windows retained by Karlen (2013), 64 s, mean over recordings",64,6.4,P)],
 crit=RETC+"""A window is further discarded when the standard deviation of the three FFT estimates exceeds 4 breaths per minute (Section II-B; header,
 K1 to K3). Reproduced when both values are within tolerance and below the proposed method's. Partially reproduced when they are below it but one is outside tolerance. Not reproduced otherwise.
 The Discussion gives 36% as the windows eliminated by the disagreement of the three estimates on this dataset; it equals 100 minus 64, the 64 s value, and so includes windows the SQI
 removed. The share removed by disagreement alone is reported beside it.""")
for s,v in ((32,(1.5,0.3,3.3)),(64,(1.9,0.3,3.4))):
    claim(f"capnobase-proposed-mae-{s}s",
     f"On the CapnoBase dataset with {s} s windows, the proposed method has a median per-record mean absolute error of {v[0]} breaths per minute (quartiles {v[1]} and {v[2]}).",
     f"Table I, window size {s} secs, CapnoBase dataset, row Proposed; Figure 3(a)"+("; Abstract, Results" if s==32 else ""),
     quote="mean absolute errors (median, 25th-75th percentiles for a window size of 32 seconds) of 1.5 (0.3-3.3)" if s==32 else None,
     inferred=None if s==32 else "Numbers from Table I and Figure 3(a); no sentence of the paper states them for 64 s windows.",
     cb=True,exp=mae(f"proposed method, CapnoBase, {s} s",v),
     crit=CC(MW)+"The reference is 60 over the average time between consecutive breaths annotated on the capnogram (Section IV-A). Proposed method and SQI as in the header. "+MT)
comp("c",32,tc,True); comp("c",64,tc,True)
claim("capnobase-methods-differ-32s","On the CapnoBase dataset with 32 s windows, the errors of the five methods differ significantly.",
 "Results, paragraph after Table I on the Kruskal-Wallis test, 32 s windows",
 "The Kruskal-Wallis test showed that there were significant differences between the RR estimation methods, using a window size of 32 secs, for the CapnoBase dataset",
 stats=[{"test":KW,"statistic":"chi-square = 46.26","p":0.001,"p_relation":"<","n":nc}],cb=True,dep=["capnobase-proposed-mae-32s","capnobase-comparators-mae-32s"],
 crit=KWT+"Reproduced when p is below 0.05, not reproduced otherwise. Whether it is below 0.001 is reported.")
claim("capnobase-proposed-posthoc-32s",
 "On the CapnoBase dataset with 32 s windows, the proposed method's error is significantly different from (and lower than) those of Shelley (2006) and Nilsson (2000), and comparable with those of Karlen (2013) and Fleming (2007).",
 "Results, paragraph after Table I on the Kruskal-Wallis test, 32 s windows; Table I for the direction",
 "the performance of the proposed method was significantly different from that of the approaches of Shelley (2006) [24] (p = 0.016) and Nilsson (2000) [23] (p < 0.001). Comparable MAEs between our proposed method and the approaches by Karlen (2013) [16] (p = 0.974) and Fleming (2007) [25] (p = 0.897) were observed",
 stats=[ph("Shelley (2006)",0.016,nc),ph("Nilsson (2000)",0.001,nc,"<"),ph("Karlen (2013)",0.974,nc),ph("Fleming (2007)",0.897,nc)],cb=True,dep=["capnobase-methods-differ-32s"],
 crit=PH+"Reproduced when all four comparisons have the paper's result, with the proposed method's median MAE the lower where they differ. Partially reproduced when three do. Not reproduced otherwise.")
claim("capnobase-methods-differ-64s",
 "On the CapnoBase dataset with 64 s windows, the errors of the five methods differ significantly, and the proposed method differs from Nilsson (2000), with the lower error, but not from the other three.",
 "Results, paragraph on the 64 s window size; Table I for the direction",
 "Using a window size of 64 secs, the Kruskal-Wallis test showed that there were significant differences between the RR estimation methods for both the CapnoBase ... Our method was found to have a significantly different performance than the approach proposed by Nilsson (p < 0.001 ... but comparable performances to the other methods",
 stats=[{"about":"five methods","test":KW,"statistic":"chi-square = 38.12","p":0.001,"p_relation":"<","n":nc},ph("Nilsson (2000)",0.001,nc,"<")],cb=True,
 dep=["capnobase-proposed-mae-64s","capnobase-comparators-mae-64s"],
 crit=KWT+PH+"Reproduced when the Kruskal-Wallis p is below 0.05 and, of the proposed method's four comparisons, only that with Nilsson (2000) is significant. Partially reproduced when the first part holds and the comparisons differ from the paper's. Not reproduced when the Kruskal-Wallis p is 0.05 or more.")
claim("capnobase-window-size-no-difference","On the CapnoBase dataset the errors with 32 s and 64 s windows do not differ significantly across the five methods.",
 "Results, paragraph 2",WQ,stats=[{"test":KW,"statistic":"chi-square = 2.61","p":0.106,"n":"5 methods by 42 recordings at each window size"}],cb=True,
 dep=["capnobase-proposed-mae-32s","capnobase-comparators-mae-32s","capnobase-proposed-mae-64s","capnobase-comparators-mae-64s"],crit=WS)
claim("capnobase-larger-window-trend","On the CapnoBase dataset, errors tend to be lower with 64 s than with 32 s windows, for all methods.",
 "Results, paragraph 2; Figure 3(a)",TQ,cb=True,dep=["capnobase-proposed-mae-32s","capnobase-comparators-mae-32s","capnobase-proposed-mae-64s","capnobase-comparators-mae-64s"],
 crit=TR("The paper's own Table I has one exception on this dataset, the median of the proposed method, 1.5 at 32 s and 1.9 at 64 s."))
claim("capnobase-reference-rr-range","Most CapnoBase windows have reference respiratory rates of about 10 to 20 breaths per minute, with a tail up to about 45.",
 "Results, paragraph on Figure 4; Figure 4(a)",
 "the majority of windows in the CapnoBase dataset have reference RR values around 10 - 20 breaths per min, with a tail that extends to approximately 45 breaths per min",cb=True,
 crit="""Reference RR (Section IV-A, capnogram annotations) of the 32 s windows with SQI of at least 0.9 (Figure 4 legend). Reproduced when over half
 the windows lie in the range widened by 10% (9 to 22), and the highest reference RR is 45 within 10% (40.5 to 49.5). Partially reproduced when one of the two holds. Not reproduced otherwise.""")
claim("capnobase-largest-errors-low-rr","On the CapnoBase dataset, the proposed method's largest errors occur at the lower respiratory rates.",
 "Results, paragraph on Figure 4; Figure 4(a)",
 "using the CapnoBase dataset, the largest estimation errors of the proposed method occurred for lower RR values",cb=True,dep=["capnobase-proposed-mae-32s"],
 crit="""Windows of capnobase-proposed-mae-32s (32 s, Figure 4 legend). The paper gives no test and does not define lower or largest, so both are set
 here. The largest errors are the 5% of windows with the largest absolute error. Reproduced when over half of them have a reference RR below the median reference RR of all the windows, not
 reproduced otherwise. The shares for the largest 1% and 10%, and the number of recordings they come from, are reported.""")
claim("capnobase-fleming-order-11-best","On the CapnoBase dataset, the single-model method of Fleming (2007) performs best with an autoregressive order of 11, compared with other fixed orders and with orders chosen by AIC or BIC.",
 "Discussion, paragraph on model fusion, and footnote 1",FQ,cb=True,dep=["capnobase-comparators-mae-32s","capnobase-comparators-mae-64s"],crit=FC)
claim("controlled-vs-spontaneous-no-difference",
 "The performance of the proposed method does not differ significantly between subjects under controlled ventilation and subjects breathing spontaneously.",
 "Discussion, paragraph on validation studies; Supplementary Material (not read)",
 "no significant differences in the performance of the proposed method between controlled and spontaneous breathing subjects were observed (see Supplementary Material)",cb=True,dep=["capnobase-proposed-mae-32s","capnobase-proposed-mae-64s"],
 crit="""The supplement that holds this analysis was not available, so the paper's test, its dataset and its numbers are not known. CapnoBase is taken as the
 dataset because the main text describes only its recordings as spontaneous or controlled breathing (Section IV-A). The test is taken from the main text's methods, a Kruskal-Wallis test at the 5% level (Section IV-B) of the
 proposed method's per-record MAE, controlled against spontaneous recordings, at each window size. A claim of absence. Reproduced when p is 0.05 or more at both sizes, not
 reproduced when it is below at either. The two medians are given either way. The outcome rests on the assumption that this is the supplement's test.""")
open("claims/pimentel-2017.yaml","w").write(HEAD+"schema_version: 2\npaper: doi:10.1109/tbme.2016.2613124\nclaims:\n"+"\n".join(out)+"\n")
EOF
cat > $TMPDIR/head.txt <<'EOF'
# Claims for Pimentel et al. (2017), IEEE Transactions on Biomedical Engineering 64(8):1914-1923,
# on PhysioNet bidmc.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-28, protocol as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by PubMed Central (PMC6051482), PDF
# text in paper/10.1109-tbme.2016.2613124.txt. Main text, Methods, Table I and legends. Figures 2
# to 4 were seen as the images on the PubMed Central page. The supplement ("supplementary
# downloadable material" at ieeexplore.ieee.org) is not under paper/ and not on PubMed Central, and
# was not read. The main text cites it once, for the comparison of controlled with spontaneous
# breathing (controlled-vs-spontaneous-no-difference). Every other claim rests on the main text.
#
# Code: the paper links none. Its data link (www.robots.ox.ac.uk/~davidc) now redirects to a
# department page with neither data nor code. The archive's description of the dataset names the RRest
# toolbox of a co-author (github.com/peterhcharlton/RRest). Some of its v3.0 scripts were read at commit
# f5022e7029c5b6d6b8159b665dccc2c8f267976e (ARM.m, ARP.m, WCH.m, SFu.m, part of
# setup_universal_params.m and estimate_ref_rr.m). It is not the paper's code and its settings differ
# from the paper's (ARM.m takes orders 2 to 20 of one signal at 5 Hz, and the range is 4 to 60), so no
# criterion takes a method from it.
#
# Data the paper used.
#   BIDMC (this dataset): 53 recordings of 8 minutes from 53 adult intensive care patients of the
#   MIMIC-II waveform database (median age 64.81, range 19 to 90+, 32 female). PPG and impedance
#   pneumography (IP), both at 125 Hz. Every breath in the IP signal marked by two annotators
#   independently.
#   CapnoBase (Karlen et al.): the test set of 42 recordings of 8 minutes (29 children, 13 adults),
#   PPG and capnogram at 300 Hz, spontaneous or controlled breathing, breaths marked on the capnogram by one
#   research assistant. Collected by others and public elsewhere, so its claims are data
#   elsewhere. The benchmark's page at Borealis (doi:10.5683/SP2/NLB8IT) describes the same 42 cases.
#
# Methods common to the claims. Sections are the paper's. "Open" marks what neither the paper nor
# any linked code fixes, with the readings; the first reading listed is the main one.
#
# Windows and error (Section IV-B)
#   32 s windows every 3 s and 64 s windows every 6 s. All rates are sought within 4 to 65 breaths per
#   minute. MAE is the mean absolute difference of estimate and reference over a recording's
#   windows (equation 2). Table I gives the median and quartiles over recordings.
# Reference RR, BIDMC (Section IV-A)
#   R1 per annotator, 60 over the average time between consecutive breaths within the window;
#   R2 a window is valid when the two agree within 2 breaths per minute; R3 the reference is
#   their mean.
# Signal quality index (Section III-A)
#   S1 SQI = F1 x K, and windows with SQI below 0.9 are discarded for every method.
#   S2 F1 is the F1-score of the agreement of two beat detectors, Li et al. 2010 (reference 18) and
#      Zong et al. 2003 (reference 19), beats coincident within a 150 ms window. Open: (a) at most 150
#      ms apart; (b) within 75 ms either side. Open: which point of the beat is matched, as
#      reference 19 marks onsets and reference 18 peaks and troughs: (a) troughs with
#      onsets; (b) each detector's following peak.
#   S3 K is the proportion of samples that are not flat-line, by a hysteresis threshold on the
#      fluctuation. Open: the threshold, for which the paper gives no value or unit. Readings: (a) only
#      samples that do not change at all are flat; (b) a small threshold, shown at 1% and 5% of
#      the recording's PPG range (values set here, to show whether it matters).
#   S4 the index is computed for each window on its own (Section VI, "each single window").
# Proposed method (Sections II-A, III-A and III-B)
#   A1 beats by the segmentation of Li et al. 2010 (reference 18).
#   A2 RIAV is peak minus trough of consecutive pairs, at the peak's time; RIFV is the time between
#      successive peaks, at the first peak's time. RIIV: the paper disagrees with itself. (a) The PPG
#      peaks, as the text of Section II-A says and Figure 2(a) draws; (b) the troughs, as the
#      formula in Section II-A has it.
#   A3 each series resampled at 4 Hz by linear interpolation, then set to zero mean and unit
#      variance within the window (Section III-A, Figure 2).
#   A4 AR models by Burg's algorithm, every order from 2 to 19, for each of the three signals.
#   A5 amplitude spectrum |H| of each model. Open: its scale, which matters as the median is taken
#      across signals. (a) H = 1/(1 - sum of a_k z^-k), with no noise term, as Section III-B
#      writes it; (b) the AR spectrum scaled by the model's estimated noise variance, the usual
#      AR spectral estimate.
#   A6 the median of the 54 spectra (3 signals by 18 orders) at each frequency; the RR is
#      the peak of maximum amplitude. The number of frequencies is not given: a standard choice, fine
#      enough not to matter (0.1 breaths per minute or finer).
#   A7 the peak is sought in 4 to 65 breaths per minute (Section IV-B). Figure 4 shows estimates near 3.3,
#      below that range. Readings: (a) 4 to 65; (b) a lower limit of 3.3. Open: when no local
#      maximum lies in the range, (i) the largest value in it; (ii) no estimate.
# Karlen (2013) (Section II-B, Section IV-B)
#   K1 the same RIIV, RIAV and RIFV and the same SQI as the proposed method ("we used our own PPG
#      segmentation algorithm"). K2 for each, the RR is the largest FFT peak within the range. Open: FFT
#      length and taper: (a) zero-padded, no taper; (b) no padding, no taper (Section
#      IV-B says the windows "did not need zero padding"). K3 the mean of the three, discarded when their standard deviation
#      exceeds 4 breaths per minute.
# Fleming (2007) (Sections II-B and VI)
#   F1 one respiratory signal, "which corresponds to the RIIV component" (Results, last
#      paragraph). Open: (a) the PPG low-pass or band-pass filtered to remove the cardiac component,
#      as Section II-B describes; (b) the RIIV series at 4 Hz. The filter and sampling rate of (a)
#      are not in the paper; it cites Fleming and Tarassenko 2007 (reference 25) for them.
#   F2 one AR model of order 11 (Discussion). F3 the RR is the angle of the pole of greatest magnitude within the range.
# Shelley (2006) (Section II-B)
#   L1 the short-time Fourier transform of the PPG with a Hann window; the RR is the frequency of the
#      maximum in the respiratory range. L2 open: the original's Hann window lasts 82 s, longer than
#      the 32 and 64 s windows here. (a) A Hann window over each analysis window; (b) an 82 s Hann
#      window centred on it, cut at the ends of the recording.
# Nilsson (2000) (Section II-B)
#   N1 3rd-order Butterworth band-pass filter, 0.1 to 0.3 Hz, on the PPG. N2 open: the
#      original counted breaths by eye, and the paper does not say how it automated this. (a) 60 over
#      the mean interval between peaks of the filtered signal in the window, the way the
#      reference RR is formed; (b) the largest spectral peak of the filtered signal. Open: (i) filter the
#      whole recording and then cut windows; (ii) filter each window.
#
# How the open details are used. The main analysis takes the first reading of each. Each other
# reading is then run changed one at a time, with the rest at the main reading. As the protocol says, a
# claim takes the outcome they all give. When they differ, the author adopts the reading the paper
# best supports as an assumption, or blocks the claim as methods_underspecified when no choice is defensible, and
# shows every result. Readings of what a reported number counts (a denominator, pooled or per
# recording) are named in the criterion, and there a match under any of them is enough.
#
# Tolerances. Errors and percentages take 10% of the printed value. Table I's quartiles and SDs
# describe the spread over recordings, not the uncertainty of the median or mean, and the
# method is deterministic on the same recordings, so they are not used as tolerances.
#
# Not made claims: the processing time (1.6 s for a recording), which depends on the authors' computer, and
# the dataset's demographics above, which are description.
EOF
python3 $TMPDIR/gen.py $TMPDIR/head.txt && python tools/claims_check.py claims/pimentel-2017.yaml paper/10.1109-tbme.2016.2613124.txt
grep -nE "—|–|\brather\b" claims/pimentel-2017.yaml; python3 - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/pimentel-2017.yaml'));C=d['claims'];ids={c['id'] for c in C}
print(len(C),len(ids),[k+':'+str(sum(k in c for c in C)) for k in('quote','inferred','statistics','criterion','expected','data')],[x for c in C for x in c.get('depends_on',[]) if x not in ids])
for c in C: 
  if c['id'] in('capnobase-proposed-retention','capnobase-proposed-mae-32s'): print(c['criterion'])
EOF
git status --short; ls tools | grep -i -E "check|test"
```

Result: not kept, because it reads the paper's text.

**Agent**

The mismatches come from words the PDF text hyphenates across lines ("win- dow"). I'll cut those words out of the quotes with "...".

**Agent calls Bash**

```bash
python3 - <<'EOF'
import os
p=os.environ['TMPDIR']+'/gen.py'; s=open(p).read()
R=[("using the BIDMC dataset, for a window size of 32 secs, in average, 65%","using the BIDMC dataset, for a ... size of 32 secs, in average, 65%"),
("a significantly different performance than the approach","a significantly different ... than the approach"),
("distinguish from the true underlying respiratory process","distinguish from the true ... respiratory process"),
("\"The magnitude of the spectrum corresponding to a noisy","\"The magnitude of the spectrum ... to a noisy"),
("strategies for determining a single best","strategies for ... a single best"),
("approach retains more estimations than that","approach retains more ... than that"),
("estimation methods, using a window size of 32 secs, for","estimation methods, using a ... size of 32 secs, for"),
("different from that of the approaches of Shelley","different from that of the ... of Shelley"),
("subjects were observed (see Supplementary Material)\"","subjects were observed\"")]
for a,b in R:
    assert a in s,a; s=s.replace(a,b)
open(p,'w').write(s)
EOF
python3 $TMPDIR/gen.py $TMPDIR/head.txt && python tools/claims_check.py claims/pimentel-2017.yaml paper/10.1109-tbme.2016.2613124.txt; sed -n 135,330p claims/pimentel-2017.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/pimentel-2017.yaml`, and the checker reports 0 problems. The paper's supplement was missing, and one claim depends on it.

**Text read**
- I read the version of record (PubMed Central PMC6051482): main text, Methods, Table I and legends. Figures 2 to 4 I viewed as images on the PubMed Central page, because the PDF would not render here.
- The supplement is not under `paper/` or on PubMed Central; the paper points to IEEE Xplore for it. The main text cites it once, for "no difference between controlled and spontaneous breathing". The other claims rest on the main text, so I went ahead.
- The paper links no code, and its data link now leads to a department page. I looked at a co-author's RRest toolbox, which the archive page names. Its settings differ from the paper's, so no criterion uses it.

**Claims: 33**

| | Count |
|---|---|
| Tested on `bidmc` | 18 |
| Tested on CapnoBase (`data: elsewhere`) | 15 |
| With a quote | 26 |
| `inferred` (Table I numbers no sentence states) | 7 |
| With statistics | 13 |
| With expected values | 13 |
| With a criterion | 33 |

**Details the paper leaves open, with the readings named**
- **RIIV signal:** PPG peaks (text and Figure 2a) or troughs (the formula).
- **Autoregressive spectrum scale:** without the noise term (as written) or scaled by noise variance.
- **Lower rate limit:** 4 breaths per minute (text) or about 3.3 (visible in Figure 4). What to do when no peak lies in the range is also open.
- **Signal quality index:**
  - The flat-line threshold has no value; the readings are no change at all, or 1% and 5% of range (my values).
  - The 150 ms window is total or either side.
  - Beats are matched at troughs or at peaks.
- **Karlen:** FFT with or without zero padding.
- **Fleming:** filtered PPG or the RIIV series. The filter settings are only in the cited paper.
- **Shelley:** Hann window over each analysis window, or the original 82 s.
- **Nilsson:** the original counted breaths by eye. The readings are peak intervals or the spectral peak, filtering the whole recording or each window.
- **Percentage retained:** three possible denominators on `bidmc`, two on CapnoBase.
- **Post-hoc p-values:** printed before or after Bonferroni correction.

**Points for the second reader**
- **Thresholds set by me:** the paper gives no test for the underestimation claim, its low-frequency cause, the noise weighting of spectra, or the largest errors at low rates. Each criterion says so. Smaller allowances, such as the bands for partial reproduction, are also mine.
- **Inconsistencies in the paper:**
  - Lower error with larger windows "for all methods" has one exception per dataset in Table I.
  - Nilsson's 10.5 on CapnoBase conflicts with the 10.2 implied by the difference column and Figure 3.
  - Two confidence intervals at 64 s exclude zero although the post-hoc test finds no difference.

**Missing**
- **Supplement:** `controlled-vs-spontaneous-no-difference` needs it. Its test and dataset are assumed from the main text until it is supplied.
- **Fleming order-11 comparison:** the paper says these results are not included, so those two claims have no numbers to match.
- **CapnoBase:** it is public (Borealis doi:10.5683/SP2/NLB8IT) but is not listed in `papers/datasets/pimentel-2017.yaml`.

## End of run

24 turns, 5 minutes, $1.98 at API prices, result: success.
