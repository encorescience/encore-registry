# linde-2025 · claims-check · run 51927911580

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -40; wc paper/*.txt; for f in paper/*.txt; do python tools/claims_check.py claims/linde-2025.yaml $f; done
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

Result: not kept, because it reads the paper's text.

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
 "file_path": "claims/linde-2025.yaml"
}
```

```
1	# Claims for Linde, Yildiz, et al. & Zimmer-Bensch (2025), "DNMT1 Coordinates PV Interneuron-Glia
2	# Coupling to Maintain Cortical Network Stability and Regulate Behavior".
3	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-26, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the bioRxiv preprint posted November 19, 2025 (10.1101/2025.11.18.689032), full text with
7	# Methods, Extended Data Figures 1 to 8 and Extended Data Tables 1 and 2, all in one PDF. Figures 1, 2,
8	# 3, 4 and 5 and Extended Data Figures 1, 2, 3, 6 and 7 were also read as images. Supplementary Videos
9	# 1 and 2 were not supplied; no claim rests on them.
10	# Code: the paper has no data or code availability section and links no analysis code. It says the
11	# spikes and LFPs were analysed with "custom Matlab code (2020b, MathWorks)". So a detail the Methods
12	# and legends leave out is open, and is named as open in the criterion.
13	# Dataset: only its title and description on figshare were read. They say it holds Neuropixels
14	# recordings, with pre-processed LFP and spiking data, from 4 mice that are PV-Cre or PV-specific Dnmt1
15	# knockout. No file list or data were seen.
16	#
17	# Data the paper used.
18	#   Genotypes: Pvalb-Cre/tdTomato (control, Ctrl) and Pvalb-Cre/tdTomato/Dnmt1 loxP2 (knockout, KO);
19	#     male mice of 3 to 6 months unless stated.
20	#   Naive recordings (Figure 1, Extended Data Figure 1): 2 mice per genotype, about 6 months old, awake
[... 881 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2025.11.18.689032.txt",
 "limit": 1150,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2025.11.18.689032.txt",
 "offset": 1150,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; which pdftoppm; python -c "import fitz" ; grep -ln "^checks" claims/*.yaml | head -3; f=$(grep -ln "^checks" claims/*.yaml | head -1); grep -n -A25 "^checks" $f; ls papers/datasets | grep linde; cat papers/datasets/linde-2025.yaml
```

```
total 6988
drwxr-xr-x  2 runner runner    4096 Dec 26 09:38 .
drwxr-xr-x 20 runner runner    4096 Dec 26 09:38 ..
-rw-r--r--  1 runner runner 7025177 Dec 26 09:38 10.1101-2025.11.18.689032.pdf
-rw-r--r--  1 runner runner  118758 Dec 26 09:38 10.1101-2025.11.18.689032.txt
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/aksenov-2026.yaml
423:checks:
424-- date: 2026-12-03
425-  kind: agent
426-  model: claude-opus-5-5
427-  ready: true
428-  changes:
429-  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
430-  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
[... 20 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2025.11.18.689032.pdf",
 "pages": "28-38"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
for m in ["pypdfium2","pypdf","PIL","pdfplumber","pikepdf"]:
    try: __import__(m); print(m,"ok")
    except Exception as e: print(m,"no")
E
which pdftoppm mutool gs convert pdfimages
```

```
Exit code 1
pypdfium2 no
pypdf no
PIL no
pdfplumber no
pikepdf no
```

**Agent calls Bash**

```bash
cd $TMPDIR && python -m venv v 2>&1 | tail -2; v/bin/pip install -q pymupdf 2>&1 | tail -3; cat > r.py <<'E'
import fitz,sys
d=fitz.open(sys.argv[1])
for p in [28,30,31,33,35,37,38,39,40,41,44,45,46]:
    d[p-1].get_pixmap(dpi=170).save(f"p{p}.png")
print(len(d))
E
v/bin/python r.py paper/*.pdf; pwd; ls *.png
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p28.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p38.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p39.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p35.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p33.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p31.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p40.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p45.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p46.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p44.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p30.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p37.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > c.py <<'E'
import pymupdf as f,sys
d=f.open(sys.argv[1])
def c(p,n,x0,y0,x1,y1,dpi=170,out=450):
    s=72/dpi; d[p-1].get_pixmap(dpi=out,clip=f.Rect(x0*s,y0*s,x1*s,y1*s)).save(n)
c(28,"a.png",590,410,1240,650)
c(38,"b.png",730,510,1210,820)
c(33,"c.png",160,1010,740,1470)
c(35,"d.png",470,180,860,480)
c(35,"e.png",180,540,1240,1400,out=300)
E
v/bin/python c.py paper/*.pdf
cd  ls; grep -rn "corrected" schema* tools/*.py | head; sed -n 1,60p claims/adams-2017.yaml | head -5; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/a.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/e.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
sed -n 285,350p schemas/claims.schema.json
```

```
"required": [
            "ci"
          ]
        }
      ],
      "properties": {
        "about": {
          "description": "What the test compares or the interval bounds, when the claim has more than one, e.g. 'GPi against VLa onset times'.",
          "type": "string"
        },
        "test": {
          "description": "The test as the paper names it, e.g. 'Wilcoxon rank-sum', 'two-tailed t-test'.",
          "type": "string"
        },
        "statistic": {
          "description": "The test statistic as reported, e.g. 't(14) = 3.2', 'F(2, 40) = 5.1', 'r = 0.38'.",
          "type": "string"
        },
        "p": {
          "description": "The reported p-value as printed, or its bound when the paper gives one ('p < 0.05' is p 0.05 with p_relation '<'). A paper that prints 'P = 0' (below the precision it reports) is recorded as 0.",
[... 46 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p41.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import re,textwrap
P="claims/linde-2025.yaml"; s=open(P).read()
def sub(cid,field,old,new):
    global s
    a=s.index(f"- id: {cid}\n"); b=s.find("\n- id: ",a+5); b=len(s) if b<0 else b+1
    blk=s[a:b]
    m=re.search(rf"^  {field}: (.*\n(?:    .*\n)*)",blk,re.M)
    t=" ".join(m.group(1).split())
    assert t.count(old)==1,(cid,field,old,t.count(old))
    t=t.replace(old,new); assert ": " not in t,(cid,t)
    w="\n".join(textwrap.wrap(f"{field}: {t}",96,initial_indent="  ",subsequent_indent="    ",break_on_hyphens=False,break_long_words=False))+"\n"
    s=s[:a]+blk[:m.start()]+w+blk[m.end():]+s[b:]
def raw(o,n):
    global s; assert s.count(o)==1,o; s=s.replace(o,n)

sub("fig1f-visual-peak-weaker","criterion","and no rule is given.","and no rule is given. They are 35% and 17% of those neurons, which also differ from the 31% and 22% responsive in Extended Data Figure 1c.")
sub("edfig1b-visual-response-broader","criterion","(b) 1-ms bins, with any smoothing stated.","(b) 1-ms bins without smoothing, since the paper mentions none.")
sub("edfig1c-fewer-responsive","criterion","Open, what the ROC compares;","Open, the neurons the shares are taken of, read as all V1 neurons of Figure 1c. The 293 and 74 neurons of Figure 1f are 35% and 17% of those 838 and 448, so the paper's own counts do not give 31% and 22%, and it does not explain the difference. Open, what the ROC compares;")
sub("fig1g-control-laminar","criterion","The maps are averaged over control recordings (Figure 1g).","Figure 1g shows one map per genotype and does not say whether it is a mean over recordings or an example; it is read as the mean over control recordings, and each recording's map is shown too.")
sub("fig1h-lfp-reduced","criterion","in the superficial, layer 4 and deep thirds of Figure 1g (above 0.3 mm, 0.3 to 0.5 mm, below 0.5 mm)","in the superficial, layer 4 and deep ranges (above 0.3 mm, 0.3 to 0.5 mm, below 0.5 mm, from the depth the Results give for layer 4)")
sub("edfig1f-s1-pv-suppression","criterion","Open, the measure of the reduction,","The figure shows this weakly. By eye the control peak goes from about -110 to -70 uV and the KO one from about -80 to -60 uV, and the KO minimum with laser comes later, near 80 ms. Open, the KO peak with laser, with the readings (a) the first negative deflection, at the latency of the peak without laser, and (b) the minimum of the trace. Open, the measure of the reduction,")
sub("edfig2h-alm-visual-weaker","criterion","The baseline-subtracted firing rate of ALM neurons in response to visual stimuli (Methods; axis \"Change in firing rate\")","The baseline-subtracted firing rate of ALM neurons in response to the 0.1-s noise patterns, the stimulus the Methods give for sensory responses in V1 and ALM (axis \"Change in firing rate\")")
sub("edfig2h-alm-visual-weaker","criterion","Open, the test, the selection of neurons, the response window, and whether the stimuli are the noise patterns the Methods name for ALM or the task cues; the paper fixes none.","The medians are about 0.95 and 0.55 Hz, by eye. The test is not named. Open, the selection of neurons, with the readings (a) those whose rate increases, as all plotted values are above zero, and (b) all ALM neurons. Open, the measure, with the readings (a) the mean change and (b) the peak, as in Figure 1f. Open, the response window, with the readings of fig1f-visual-peak-weaker.")
sub("edfig2i-alm-pv-inhibition-weaker","criterion","(legend), with","(legend, which calls them PFC neurons), with")
sub("edfig3-food-intake","statement","KO mice eat as much as control mice, whether group-housed or housed alone.","KO mice eat as much as control mice, whether group-housed or housed alone, and drink as much when housed alone.")
sub("edfig4-pv-hypothalamus-count","criterion","A claim of absence for counts of tdTomato-positive cells per region in coronal slices of 4 Ctrl and 3 KO mice. No test is named in the legend.","A claim of absence for tdTomato-positive cells per mm2 in coronal slices of 4 Ctrl and 3 KO mice, in the five regions of Extended Data Figure 4b (hypothalamus, arcuate nucleus, lateral hypothalamus, mammillary area, anterior hypothalamic nucleus). The figure marks each \"n.s.\" and names no test. The unchanged distribution (Extended Data Figure 4a) is shown by overlays only, with no measure.")
sub("fig3e-arena-latency","criterion","The latency in the arena after 24 h without food,","The latency in the arena, taken when the mouse starts chewing the pellet (Figure 3d legend), after 24 h without food,")
sub("fig3f-home-cage-latency","criterion","The latency in the home cage straight after the arena test,","The latency to approach and consume the pellet (Figure 3d legend) in the home cage straight after the arena test,")
sub("fig4c-deg-layers-4-6","statement","Many genes are differentially expressed in KO mice, most prominently in excitatory neurons of layers 4 to 6.","Gene expression is changed in multiple cell types in KO mice, with prominent changes in excitatory neurons of layers 4 to 6.")
sub("fig4c-deg-layers-4-6","criterion","Reproduced when the four clusters of Figure 4c (layer 4 sensory, layer 5/6 IT, layer 5a IT, layer 6 CT) are among those with the most such genes. The paper prints no counts,","Reproduced when several clusters have such genes and each of the four in Figure 4c (layer 4 sensory, layer 5/6 IT, layer 5a IT, layer 6 CT) has more than the median cluster; partially reproduced when at least two of the four do. The median is this file's reading of \"prominent\", for which the paper gives no measure or ranking. The paper prints no counts,")
sub("fig4ef-pv-output-shift","statement","rises most toward layer 4 neurons,","rises, among excitatory neurons, most toward layer 4 neurons,")
sub("fig5de-incoming-more-altered","criterion","The size of change needed to count is not stated.","The count runs over all pairs and not over those plotted, because Figures 5d and 5e each plot 40 increases and 40 decreases, which looks like a fixed number shown per panel and cannot show a difference in extent. Number is the measure because the Results say PV-to-glia signaling showed \"fewer\" changes. The size of change needed to count is not stated.")
sub("fig6e-wfa-density","criterion","How the replicates were paired is not stated.","Neither how the pairs were formed nor whether they are replicates or slices is stated; readings are pairs of (a) replicate means and (b) slices.")
sub("fig6f-enwrapped-fraction","criterion","(legend; QuPath, Methods).","(legend; QuPath, Methods), with the pairs open as in fig6e-wfa-density.")
raw("  data: with_inputs\n  criterion: Enrichment of the up-","""  data: with_inputs
  statistics:
  - about: upregulated genes, Htt HTT exon1 142Q mouse
    test: enrichment, tool not named
    p: 2.7e-06
    corrected: FDR
    n: 21 genes
  - about: downregulated genes, Htt CAG 7/16 knock-in mouse
    test: enrichment, tool not named
    p: 4.9e-05
    corrected: FDR
    n: 14 genes
  criterion: Enrichment of the up-""")
raw("#   Figure 5e: the Results say","""#   Figure 1f and Extended Data Figure 1c: 293 and 74 neurons are 35% and 17% of the 838 and 448 in
#     Figure 1c, while the responsive shares are given as 31% and 22%.
#   Figure 2e and 2f: the asterisks (*** and *) do not match the printed p-values (0.0068 and 0.006).
#   Figure 5e: the Results say""")
s=s.rstrip("\n")+"\n"+open("/dev/stdin").read()
open(P,"w").write(s)
E
python $TMPDIR/edit.py <<'E'
checks:
- date: 2026-12-26
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header. Added two inconsistencies of the paper, the neuron counts of Figure 1f against the shares of Extended Data Figure 1c, and the asterisks of Figure 2e and 2f against their p-values.
  - fig1f-visual-peak-weaker, edfig1c-fewer-responsive. Noted that 293 of 838 and 74 of 448 are 35% and 17%, not 31% and 22%, and named the denominator of the shares as open.
  - edfig1b-visual-response-broader. Reading (b) left the smoothing to the author; it is now unsmoothed, since the paper mentions no smoothing.
  - fig1g-control-laminar. The criterion cited Figure 1g for averaging the maps over recordings, which the legend does not say; it is now a stated reading.
  - fig1h-lfp-reduced. The depth ranges were called thirds of Figure 1g; they are not thirds, and come from the 0.3 to 0.5 mm the Results give for layer 4.
  - edfig1f-s1-pv-suppression. Named which KO peak is measured with laser as open, because in Extended Data Figure 1f the KO minimum comes later than the first deflection; added the plotted values, by eye.
  - edfig2h-alm-visual-weaker. The criterion said the paper does not fix the stimulus; Methods, Neuropixels recordings, gives the noise patterns for V1 and ALM. Added readings for the selection, measure and window, which were open without any.
  - edfig2i-alm-pv-inhibition-weaker. Noted that the legend calls the neurons PFC neurons.
  - ed-tables-depression-models. Added as statistics the two FDR values the criterion quotes from Extended Data Tables 1 and 2.
  - edfig3-food-intake. The statement left out the unchanged water intake, which the legend reports and the criterion tests.
  - edfig4-pv-hypothalamus-count. The measure is cells per mm2 in five named regions (Extended Data Figure 4b), not counts; noted that the distribution is shown without a measure.
  - fig3e-arena-latency, fig3f-home-cage-latency. Added how the latency was defined, from the legend of Figure 3d.
  - fig4c-deg-layers-4-6. The statement said "most prominently" and the criterion asked for the most genes; the Results say "prominent changes" and rank nothing. Both reworded, with the median cluster as a stated reading.
  - fig4ef-pv-output-shift. The rise toward layer 4 is the largest among excitatory targets only; Figure 4e shows a rise of similar size toward VIP interneurons.
  - fig5de-incoming-more-altered. Figures 5d and 5e each plot 40 increases and 40 decreases, so the count must run over all pairs, not the plotted ones; cited the word "fewer" in the Results as the basis for counting.
  - fig6e-wfa-density, fig6f-enwrapped-fraction. Named the unit of the paired test, replicates or slices, as open with both readings.
  - Open. The paper does not explain the mismatch between the counts of Figure 1f and the shares of Extended Data Figure 1c, so the two expected shares may not be reachable from the 838 and 448 neurons.
  - Open. The paper links no analysis code, so the spontaneous period, the rule for inhibited and responsive neurons, the ROC comparison and the spectral estimator stay open, with readings in the criteria.
  - Open. For findings the paper supports by a plot without a test (LFP, CSD, gamma, S1), the SEM-overlap rules and partial outcomes are this file's reading of the plots, not a method of the paper.
  - Open. The Results and Figure 5e disagree on the sign of NRG1-ERBB4 from OPCs to PV cells; the claim follows the Results and says so.
E
python tools/claims_check.py claims/linde-2025.yaml paper/*.txt
grep -nE "—|\brather\b" claims/linde-2025.yaml; git diff --stat; git diff | grep '^-' | head -90
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,200p tools/claims_check.py; python tools/claims_check.py claims/linde-2025.yaml paper/*.txt >/dev/null; echo exit $?; grep -rn "claims_check" .github docs --include=* | head; sed -n 2950,2951p paper/*.txt; sed -n 3054,3059p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat >> claims/linde-2025.yaml <<'E'
  - Note. The checker reports the two FDR values of ed-tables-depression-models as not found, because the tables print them with a trailing zero (2.70E-06 and 4.90E-05). Both were confirmed by reading Extended Data Tables 1 and 2.
E
python tools/claims_check.py claims/linde-2025.yaml paper/*.txt
python - <<'E'
import yaml,subprocess
n=yaml.safe_load(open("claims/linde-2025.yaml")); o=yaml.safe_load(subprocess.check_output(["git","show","HEAD:claims/linde-2025.yaml"]))
print([c["id"] for c in n["claims"]]==[c["id"] for c in o["claims"]])
for a,b in zip(o["claims"],n["claims"]):
    d=[k for k in b if a.get(k)!=b[k]]
    if d: print(b["id"],d)
print(n["checks"][0]["date"],n["checks"][0]["ready"],all(isinstance(x,str) for x in n["checks"][0]["changes"]))
E
git status --short | grep -v '^??'
```

Result: not kept, because it reads the paper's text.

**Agent**

## Claims check: `linde-2025`

**The file is ready for an attempt (`ready: true`).** I checked all 56 claims against the full text and most of the figures. The main findings each have a claim, and no claim comes from outside the paper. No ids changed, and nothing was committed.

**Checker:** `claims/linde-2025.yaml: 56 claims, 56 quotes, 43 statistical values, 2 problems`

It showed 0 problems before my edits. The two "problems" are FDR values I added. Extended Data Tables 1 and 2 print them as 2.70E-06 and 4.90E-05, and the checker does not recognise the trailing zero. I confirmed both by reading the tables, but the checker now exits non-zero on this file.

### Changes, by claim
**Statements**
- **`fig4c-deg-layers-4-6`**: "most prominently" is now "prominent changes", because the paper ranks nothing. The criterion now compares each of the four clusters with the median cluster, marked as this file's reading.
- **`fig4ef-pv-output-shift`**: the rise toward layer 4 is the largest among excitatory targets only; VIP interneurons show a similar one.
- **`edfig3-food-intake`**: added the unchanged water intake.

**Criteria**
- **`edfig2h-alm-visual-weaker`**: it said the stimulus was not fixed, but the Methods name the noise patterns. I added readings for selection, measure and window.
- **`fig5de-incoming-more-altered`**: Figures 5d and 5e each plot 40 increases and 40 decreases, so the count must cover all pairs, not only those plotted.
- **`edfig4-pv-hypothalamus-count`**: the measure is cells per mm² in five named regions, not counts.
- **`fig1g-control-laminar`, `fig1h-lfp-reduced`**: removed two details wrongly credited to Figure 1g.
- **`edfig1b-visual-response-broader`**: smoothing is no longer left to the author.
- **`edfig1f-s1-pv-suppression`**: which knockout peak to measure is now named as open.
- **`fig3e-arena-latency`, `fig3f-home-cage-latency`**: added how the legend defines latency.
- **`fig6e-wfa-density`, `fig6f-enwrapped-fraction`**: the unit of the paired test is now named as open.
- **`fig1f-visual-peak-weaker`, `edfig1c-fewer-responsive`**: noted the count mismatch described below.
- **`edfig2i-alm-pv-inhibition-weaker`**: noted that the legend calls these PFC neurons.

**Statistics and header**
- **`ed-tables-depression-models`**: added the two FDR values.
- **Header**: added two inconsistencies in the paper, the count mismatch and asterisks in Figure 2e and 2f that do not match their p-values.

### Still open
- **Responsive shares:** Figure 1f's neuron counts are 35% and 17% of those in Figure 1c, but the paper reports 31% and 22% responsive. The expected values in `edfig1c-fewer-responsive` may not be reachable.
- **No analysis code:** the spontaneous period, the rules for inhibited and responsive neurons, the ROC comparison and the spectral estimator all rest on named readings.
- **Plots without a test (LFP, CSD, gamma, S1):** the pass rules, mostly SEM overlap, are this file's reading, not the paper's method.
- **NRG1-ERBB4:** the Results say it falls, while Figure 5e shows it rising. The claim follows the Results and says so.

## End of run

33 turns, 3 minutes, $2.25 at API prices, result: success.
