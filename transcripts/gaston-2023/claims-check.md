# gaston-2023 · claims-check · run 52640222312

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims docs; wc paper/*.txt claims/gaston-2023.yaml; cat docs/protocol.md; for f in paper/*.txt; do python tools/claims_check.py claims/gaston-2023.yaml $f; done
```

**Agent calls Read**

```json
{
 "file_path": "claims/gaston-2023.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Gaston, Brodbeck, Phillips & Lau (2023), Neurobiology of Language 4(1), 29-52,
2	# "Auditory Word Comprehension Is Less Incremental in Isolated Words", doi:10.1162/nol_a_00084.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
4	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
5	#
6	# Text read. The published article as served by PubMed Central (PMC10205071, JATS flattened to text):
7	# main text, Methods and figure legends. The article cites no supplement. No PDF and no figure images
8	# were available, so nothing here is read off a figure. The bioRxiv preprint (2021.09.09.459631) was
9	# not read.
10	#
11	# Code read. The article points to https://osf.io/u56ea/ for its analysis code. That page holds the
12	# stimulus table (item_data_from_MALD.txt), the probe list (probes.txt) and the two Presentation
13	# scripts. Its wiki sends the reader for the analysis code to
14	# https://github.com/christianbrodbeck/TRF-Tools, read at commit
15	# 238081a43f05d333b723bca9d3f5373c3c1c8a0a (2022-06-17, the state of the default branch when the wiki
16	# was last edited, 2022-09-23). TRF-Tools is a general toolbox. It holds no script of this study: no
17	# experiment definition, no list of model names or parameters, no participant list, no ICA selection,
18	# no cohort calculation and no stored result. Its defaults are cited below as "the code". Also read:
19	# Eelbrain v0.34 (commit dc8b464d9a649abfc649860fd46dfdc31e35ef0e), the version the Methods name, and
20	# the Methods of Brodbeck et al. (2022b, eLife 11:e72056, PMC8830882), to which this paper refers
[... 644 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; for f in paper/*.txt; do python tools/claims_check.py claims/gaston-2023.yaml $f; done; grep -n -i "^#" docs/protocol.md; wc docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Grep**

```json
{
 "pattern": "Reader",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

```
15:  it against the paper. Readers never see the dataset's data.
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
43:## Reader
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 375
}
```

**Agent calls Bash**

```bash
head -c 40000 paper/*.txt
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
[... 355 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +40001 paper/*.txt | head -c 37000; grep -l "^checks" claims/*.yaml | head -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-nol_a_00084.txt",
 "limit": 230
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -l "^checks" claims/*.yaml | wc -l; f=$(grep -l "^checks" claims/*.yaml | head -1); echo $f; sed -n '/^checks/,$p' $f; sed -n 1,200p tools/claims_check.py; ls; ls questions papers/author-notes 2>/dev/null | grep gaston
```

```
656
claims/abadchi-2020.yaml
checks:
- date: 2026-12-27
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text and the figure images on the publisher's site (version 3). The six
    p-values the checker does not find were in the file before and are in the text as powers of ten.
  - Opening comment, M8, the length of the peri-SWR trace and whether later ripples of a bundle count as
    events of their own are open in the Methods and were not named; added, with readings.
  - fig1c-voltage-tracks-lfp, Pearson at zero lag was not marked as a choice; the paper names no
    coefficient.
  - fig1s2-emg-pupil, the 50 ms limit on zero lag was the only reading and is not in the paper; the panel
    spans 100 s, so 1 s is added as a reading. The maximum must be positive, as drawn, in place of
    the largest absolute value.
  - fig2s5-unrestrained-lfp, the criterion put M2 in the somatomotor subnetwork, but Figure 2C i does not,
    and the legend counts four regions of the five plotted; both sets are now readings.
  - fig2s2e-intervals-not-poisson, the detection joins SWRs under 50 ms apart, so the first bin is empty by
[... 168 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-nol_a_00084.txt",
 "offset": 230
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The mechanical check passes, and I've read the paper. Next I'm checking the code-based details and the arithmetic behind the printed statistics.

**Agent calls Bash**

```bash
python - <<'E'
import json,math
s=json.load(open('schemas/claims.schema.json'))
def f(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if k in('p_relation','checks','tolerance'): print(p,k,json.dumps(v)[:900])
            f(v,p+'/'+k)
f(s)
try:
    from scipy.stats import t
    for a,d in((1.74,11),(1.74,17),(2.42,17),(2.42,28),(2.8,28),(3.67,28)): print(a,d,2*t.sf(a,d))
except Exception as e: print(e)
E
mkdir -p $TMPDIR/c; cd $TMPDIR/c
T=https://raw.githubusercontent.com/christianbrodbeck/TRF-Tools/238081a43f05d333b723bca9d3f5373c3c1c8a0a
E=https://raw.githubusercontent.com/christianbrodbeck/Eelbrain/dc8b464d9a649abfc649860fd46dfdc31e35ef0e
curl -sSfm 60 $T/trftools/pipeline/_experiment.py -o trfexp.py
curl -sSfm 60 $T/trftools/neural/_edge_detector.py -o edge.py
curl -sSfm 60 $E/eelbrain/_trf/boosting.py -o boosting.py
curl -sSfm 60 $E/eelbrain/_stats/testnd.py -o testnd.py
curl -sSfm 60 "https://api.osf.io/v2/nodes/u56ea/files/osfstorage/" -o osf.json
curl -sSfm 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8830882/fullTextXML" -o elife.xml
ls -la
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/c
E=https://raw.githubusercontent.com/christianbrodbeck/Eelbrain/dc8b464d9a649abfc649860fd46dfdc31e35ef0e
curl -sSfm 20 https://api.github.com/repos/christianbrodbeck/Eelbrain/git/trees/dc8b464d9a649abfc649860fd46dfdc31e35ef0e?recursive=1 -o tree.json &
curl -sSLm 20 https://osf.io/download/$(python3 -I -c "
import json
for f in json.load(open('osf.json'))['data']:
  if f['attributes']['name']=='probes.txt': print(f['links']['download'].rstrip('/').split('/')[-1])") -o probes.txt &
curl -sSLm 20 https://osf.io/download/$(python3 -I -c "
import json
for f in json.load(open('osf.json'))['data']:
  if 'MALD' in f['attributes']['name']: print(f['links']['download'].rstrip('/').split('/')[-1])") -o mald.txt &
wait
python3 -I - <<'P'
import json,re,html
for f in json.load(open('osf.json'))['data']: print(f['attributes']['name'],f['links'].get('download'))
print([x['path'] for x in json.load(open('tree.json'))['tree'] if 'boosting' in x['path']])
t=html.unescape(re.sub(r'<[^>]+>',' ',open('elife.xml').read())); t=re.sub(r'\s+',' ',t)
for k in ('COCA','SUBTLEX','0\\.6','posterior 2/3','insula','xhemi|symmetric','delta|step size','one-tailed','stress','middle temporal','saturat'):
    print('##',k)
    for m in list(re.finditer(k,t))[:4]: print('  -',t[max(0,m.start()-200):m.end()+250])
P
head -4 probes.txt; head -2 mald.txt|cut -c1-600
grep -n "delta\|filter_x\|selective_stopping\|partitions\b.*=\|error=" trfexp.py|head -40
grep -n "class OmitComparison" -A40 trfexp.py|head -60; grep -n "'det'\|xhemi\|split_label\|proportion_explained\|smooth" trfexp.py|head -40
grep -n "tfce" testnd.py|head -30
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/c
R=https://raw.githubusercontent.com/christianbrodbeck
curl -sSfm 20 $R/Eelbrain/dc8b464d9a649abfc649860fd46dfdc31e35ef0e/eelbrain/_trf/_boosting.py -o _boosting.py &
curl -sSfm 20 "https://api.github.com/repos/christianbrodbeck/TRF-Tools/git/trees/238081a43f05d333b723bca9d3f5373c3c1c8a0a?recursive=1" -o tt.json &
for n in $(grep -o '"[^"]*files/osfstorage/[0-9a-f]\{24\}/"' osf.json|tr -d '"'|sort -u); do curl -sSfm 20 "$n" -o sub_$(basename $n).json & done
wait
python3 -I - <<'P'
import json,re,html,glob,urllib.request
for g in glob.glob('sub_*.json'):
    for f in json.load(open(g))['data']:
        n=f['attributes']['name'];d=f['links'].get('download');print(n,d)
        if d and n.endswith('.txt'): open(n,'wb').write(urllib.request.urlopen(d,timeout=20).read())
print([x['path'] for x in json.load(open('tt.json'))['tree'] if re.search('compar|model',x['path'])])
t=html.unescape(re.sub(r'<[^>]+>',' ',open('elife.xml').read())); t=re.sub(r'\s+',' ',t)
for k in ('one.tail','two.tail','effect size','Cohen','tail','A preliminary analysis','coordinate descent','peak','smoothed'):
    print('##',k)
    for m in list(re.finditer(k,t))[:3]: print('  -',t[max(0,m.start()-150):m.end()+300])
P
head -3 probes.txt; head -2 item_data_from_MALD.txt|cut -c1-500
python3 -I - <<'P'
import csv,collections
r=list(csv.DictReader(open('item_data_from_MALD.txt'),delimiter='\t'))
print(len(r),list(r[0])[:40]); print(collections.Counter(x.get('NumSylls') for x in r), sum(int(x['NumPhones']) for x in r if x.get('NumPhones','').isdigit()))
P
grep -n "proportion_explained" -B2 -A14 _boosting.py|head -60; grep -n "selective_stopping" -A4 _boosting.py|sed -n 1,25p; cat edge.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/c; R=https://raw.githubusercontent.com/christianbrodbeck/TRF-Tools/238081a43f05d333b723bca9d3f5373c3c1c8a0a
for p in trftools/pipeline/_model.py trftools/pipeline/_expression.py trftools/pipeline/_results.py; do curl -sSfm 20 $R/$p -o $(basename $p) & done; wait; grep -n "OmitComparison\|tail" *.py | grep -v testnd | head -40
```

Result: the fetched text is not kept.

```
curl: (22) The requested URL returned error: 404
_boosting.py:1167:    pad_tail_n_times = -min(0, h_i_start)
_boosting.py:1168:    if pad_tail_n_times:
_boosting.py:1169:        pad_tail = np.zeros(pad_tail_n_times)
_boosting.py:1170:        for i in range(pad_tail_n_times):
_boosting.py:1171:            pad_tail[i:] += h_pad[i]
_boosting.py:1176:        if pad_tail_n_times:
_boosting.py:1177:            out[stop - pad_tail_n_times: stop] += pad_tail
_model.py:530:        tail = TAIL[self.operator]
_model.py:531:        return Comparison(x, x0, tail, public_name)
_model.py:535:class OmitComparison(ComparisonSpec):
_model.py:627:    tail: int = 1
_model.py:632:        return COMP[self.tail]
_model.py:741:omit_comparison.addParseAction(lambda s,l,t: OmitComparison(*t))
edge.py:80:    .. [2] Brodbeck, C., Jiao, A., Hong, L. E., & Simon, J. Z. (2020). Neural speech restoration at the cocktail party: Auditory cortex recovers masked speech of both attended and ignored speakers. PLOS Biology, 18(10), e3000883. https://doi.org/10.1371/journal.pbio.3000883
trfexp.py:46:Whole models can be compared with comparisons indicating tailedness::
trfexp.py:1955:            tail: int = None,
trfexp.py:2034:            ``tstop=1.000, parameter='tstop', compare_to=0.500, tail=1``
trfexp.py:2039:        tail
trfexp.py:2040:            Tailedness for ``parameter`` test (default 0, i.e. two-tailed).
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/c
curl -sSfLm 40 "https://journals.plos.org/plosbiology/article/file?id=10.1371/journal.pbio.3000883&type=manuscript" -o plos.xml
python3 -I - <<'P'
import re,html
t=html.unescape(re.sub(r'<[^>]+>',' ',open('plos.xml').read())); t=re.sub(r'\s+',' ',t)
for k in ('saturat','exponent|power of'):
    for m in list(re.finditer(k,t))[:5]: print('  -',t[max(0,m.start()-250):m.end()+300])
t=html.unescape(re.sub(r'<[^>]+>',' ',open('elife.xml').read())); t=re.sub(r'\s+',' ',t)
i=t.find('acoustic onset spectrogram ( Brodbeck'); print(t[i-100:i+900])
P
curl -sSfm 20 https://raw.githubusercontent.com/christianbrodbeck/Eelbrain/dc8b464d9a649abfc649860fd46dfdc31e35ef0e/eelbrain/_stats/connectivity_opt.pyx | grep -n -i "tfce_increment" -A25 | head -60
grep -n "E=\|H=\|dh\b\|tfce_increment" testnd.py | head
cd - >/dev/null; grep -n "—\|rather" claims/gaston-2023.yaml
```

Result: the fetched text is not kept.

**Agent**

Both are settled. The paper's cited source gives the saturation constant (C = 30), and Eelbrain fixes the TFCE defaults. Applying the corrections now.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'P'
p='claims/gaston-2023.yaml'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("# ROI (Results, paragraph 3; Figure 3 legend)","# ROI (Results, paragraph 4; Figure 3 legend)")
r("# RATIO (Results, paragraph 3)","# RATIO (Results, paragraph 4)")
r("""The edge detector's saturation
#     constant is not given here either; the paper cites Brodbeck et al. (2020) for it.
""","""Brodbeck et al. (2020,
#     PLOS Biology 18:e3000883), which this paper cites for the edge detector, also scale by 0.6.
#     The edge detector's saturation constant is not given here; that cited paper gives C = 30, which is
#     used. The function in the code defaults to c = 0 (no saturation), a variant.
""")
r("""#   analysed area. Significant at p <= 0.05 (Methods, paragraph 4).
""","""#   analysed area. Significant at p <= 0.05 (Methods, mTRF analysis, paragraph 4). TFCE parameters are not
#   stated; Eelbrain 0.34 has E = 0.5, H = 2 and a step of 0.1, which are used.
""")
r("""The formula for d is not given. It is
    taken as the mean over the standard deviation (n - 1) of the participants' values, the one-sample
    form for a difference between two models, as a standard choice.""","""The formula for d is not given. It is
    taken as the mean over the standard deviation (n - 1) of the participants' values, the one-sample
    form for a difference between two models. eLife 2022 (Table 1) uses this form for the same kind of
    value, since its printed d equals its printed t divided by the square root of 12.""")
r("""    test: t test between hemispheres
    p: 0.11
""","""    test: t test between hemispheres
    statistic: t ≤ 1.74
    p: 0.11
""",2)
r("""    participant. The printed pair t = 1.74, p = 0.110 fits 11 degrees of freedom two-tailed, that is 12
    paired values.""","""    participant. The printed pair t = 1.74, p = 0.110 fits 11 degrees of freedom two-tailed, that is 12
    paired values, so it belongs to continuous speech. For single words the paper gives only the
    bounds (t at most 1.74, p at least 0.110).""")
r("""  statement: In single words, the ratio of the predictive power of entropy to that of surprisal is close to
    zero on average (mean 0.10, SD 0.59).""","""  statement: In single words, the ratio of the predictive power of entropy to that of surprisal is 0.10 on
    average across participants (SD 0.59).""")
r("effect sizes shrink but stay large (surprisal d = 1.45, entropy d = 1.36).","effect sizes for continuous speech are reduced (surprisal d = 1.45, entropy d = 1.36).")
s=s.rstrip("\n")+"""
- id: fig5d-dipole-auditory-cortex
  statement: The average anatomical distribution of the first principal component of the surprisal response is
    consistent with a current dipole in auditory cortex in both hemispheres.
  source: Results, last paragraph; Figure 5D
  quote: The result in both hemispheres is consistent with a current dipole in auditory cortex, whose average
    direction is indicated by the arrows in Figure 5D .
  data: with_inputs
  depends_on:
  - fig3a-surprisal-improves-model
  criterion: PC1, the spatial topography of the component with its sign aligned, averaged over the 18
    participants (Figure 5D legend), with both readings of D8. The paper judges the map by eye and gives no
    measure. The measure here is the place of the largest absolute value in each hemisphere. Reproduced
    when it lies in Heschl's gyrus or the superior temporal gyrus (aparc) in both hemispheres, partially
    reproduced when it does in one. The outcome rests on this measure as an assumption, and the
    maps are shown with the average current direction. The component is computed only inside TRFROI, so
    the share of TRFROI that lies in those two labels is reported, as a high share makes the test weak.
checks:
- date: 2026-12-29
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text. Details cited to the code were spot-checked in TRF-Tools and Eelbrain at the
    commits named, in the OSF stimulus and probe tables, and in eLife 2022. The dataset was not looked at.
  - Opening comment, ROI and RATIO, the source was given as Results paragraph 3; both are in paragraph 4.
  - Opening comment, D4, the edge detector's saturation constant was left without a value; Brodbeck et al.
    (2020), which the Methods cite, give C = 30. The code's default (none) is named as a variant, and
    the exponent 0.6 in that paper is added as support for reading (b).
  - Opening comment, MAPTEST, the TFCE parameters were not named as open; the defaults of the software the
    Methods name are added.
  - fig3b-effect-size-surprisal-single, the form of d was called a standard choice; Table 1 of eLife 2022
    supports it (d equals t over the square root of 12), now cited.
  - fig3-roi-hemispheres-single and fig3-roi-hemispheres-continuous, the printed bound on t was missing from
    the statistics; added. The criterion for single words now says that the printed p fits the
    continuous-speech data, so only the bounds apply to single words.
  - fig3b-ratio-single-words, the statement said "close to zero", which the paper does not say; removed.
  - fig4-effect-sizes-matched, the statement said the effect sizes "stay large", which the paper does not say
    of the matched data; removed.
  - fig5d-dipole-auditory-cortex, new claim; the Results state this finding and no claim covered it.
  - Not settled, results-syllables-surprisal-greater, the printed 28 degrees of freedom do not fit 18
    participants, while p = 0.027 fits 17. The statistic is recorded as printed.
  - Not settled, results-syllables-surprisal-greater, the paper counts 453 monosyllabic words and the OSF table
    436; the definition is open, with two readings.
  - Not settled, behavior-probe-accuracy-all, the paper does not say how the participant with 13 correct
    answers enters the mean and SD; two readings are given.
  - Not settled, D1 and D2, the ICA components removed and the identifiers of the 18 participants are not
    given by the paper or its code.
  - Not settled, fig3a-surprisal-in-stg, fig5b-peaks-in-stg and fig5d-dipole-auditory-cortex, the paper judges
    these maps by eye; the peak location measures are the readers' assumptions.
  - Not settled, the Figure 3 legend says surprisal improves the fit in almost all participants and entropy
    only in continuous speech. It gives no count, so it has no claim of its own; the effect size
    claims cover the same panels.
"""
open(p,'w').write(s)
P
python $TMPDIR/e.py && python tools/claims_check.py claims/gaston-2023.yaml paper/*.txt; git status --short; grep -n "—\|rather" claims/gaston-2023.yaml; git diff --stat; python -c "
import yaml;d=yaml.safe_load(open('claims/gaston-2023.yaml'));c=d['checks'][0];print(c['date'],c['ready'],len(c['changes']),all(isinstance(x,str) for x in c['changes']))
i=[x['id'] for x in d['claims']];print([y for x in d['claims'] for y in x.get('depends_on',[]) if y not in i])"
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker result:** `claims/gaston-2023.yaml: 30 claims, 30 quotes, 14 statistical values, 0 problems`. It also reported 0 problems before my edits, with 29 claims.

**The file is ready for an attempt** (`ready: true`, dated 2026-12-29).

## Changes
- **Opening comment, `ROI` and `RATIO`:** the source is Results paragraph 4, not 3.
- **Opening comment, `D4`:** the edge detector's saturation constant had no value. Brodbeck et al. (2020), which the Methods cite, give C = 30. The code's default, no saturation, is now a variant. That paper also scales by 0.6, which supports reading (b).
- **Opening comment, `MAPTEST`:** the paper does not state its TFCE parameters. I added the Eelbrain 0.34 defaults.
- **`fig3b-effect-size-surprisal-single`:** the formula for d was called a standard choice. It now cites Table 1 of the companion eLife 2022 paper, whose numbers fit it.
- **`fig3-roi-hemispheres-single` and `fig3-roi-hemispheres-continuous`:** I added the printed bound, t ≤ 1.74. The single-word criterion now says the printed p = 0.110 fits the continuous-speech data.
- **`fig3b-ratio-single-words`:** removed "close to zero", which the paper does not say.
- **`fig4-effect-sizes-matched`:** removed "stay large", which the paper does not say of the matched data.
- **`fig5d-dipole-auditory-cortex`:** new claim for a finding stated in the Results that no claim covered.

I spot-checked the code-based details against TRF-Tools, Eelbrain, the OSF tables and eLife 2022, not every one. I did not look at the dataset.

## Still open
- **Syllable test:** the printed 28 degrees of freedom do not fit 18 participants, while p = 0.027 fits 17. The paper counts 453 monosyllabic words and the OSF table 436.
- **Probe accuracy:** the paper does not say how the participant with 13 correct answers enters the mean and SD.
- **Unrecoverable details:** neither the removed ICA components nor the identities of the 18 participants are given.
- **Maps judged by eye:** the peak-location measures for Figures 3A, 5B and 5D are assumptions. The Figure 5D test may be weak, because the component is computed only inside the surprisal region.
- **Figure 3 legend:** "almost all participants" comes with no count, so it has no claim of its own. The effect-size claims cover the same panels.

## End of run

17 turns, 2 minutes, $1.19 at API prices, result: success.
