# glassburn-2026 · claims-check · run 51774087773

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims tools docs; wc paper/*; python tools/claims_check.py claims/glassburn-2026.yaml paper/*.txt; grep -n -A60 'Reader' docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/glassburn-2026.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Glassburn, Havener, Stangler, Marron Fernandez de Velasco & Krook-Magnuson (2026),
2	# "Hippocampal long-range GABAergic neurons target hippocampal-projecting cells of the
3	# supramammillary area", The Journal of Physiology, doi:10.1113/jp291809, tested on DANDI:001510
4	# ("Whole-Cell Patch-Clamp and Fluorescence Imaging of SuM Neurons in Mouse Brain Slices").
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
6	# protocol as stated in docs/protocol.md.
7	#
8	# Text read. The version of record (paper/10.1113-jp291809.txt, JATS XML of PMC13577689): main text,
9	# figure legends, Materials and methods, and the appendix (Tables A1 and A2, legends of Figures A1
10	# to A5). The only supplement is the peer review history, read in the same file; it adds no method.
11	# No PDF of the article was supplied, so the figures themselves were not seen: panels were read from
12	# their legends and the Results sentences that cite them.
13	#
14	# Code. The paper links none. It says that data and analysis are available on request and that the
15	# imaging files for the SypEGFP+ synapses and the slice electrophysiology are on DANDI 001510 (Data
16	# availability statement). It gives no dandiset version. Tests were run in MATLAB R2024b, traces
17	# measured in Clampfit 11.4, and puncta counted in a custom Nikon Elements pipeline that is not
18	# published.
19	#
20	# Data the paper describes. Adult mice of both sexes, older than P45.
[... 1033 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 103,330p docs/protocol.md; grep -ln '^checks:' claims/*.yaml | head -5; f=$(grep -ln '^checks:' claims/*.yaml | head -1); grep -n -A25 '^checks:' $f
```

```
better fit, p < 0.05") is a method, not a result, and is left out.
     Leave the field out when the paper reports no test or interval for the
     finding.
   - `expected`: each reported number the claim rests on, with a tolerance.
     Use the paper's own uncertainty when it gives one (a confidence
     interval, or the stated spread); otherwise 10% of the reported value.
     For a reported range ("2 to 13%"), the claim holds inside the range
     widened by 10% of each bound. Give the reason for any other tolerance.
   - `criterion`: how the claim will be judged, for any claim that is not
     settled by its expected values alone ("similar", "many", "tended to").
     It is written from the paper alone, before anyone analyses the data.
   - When a reported number can be read in more than one way (which trials
     form the denominator, which subset is meant), list in the criterion the
     readings the paper's text plausibly allows, before the analysis. The
     claim is reproduced if the result matches under any of them. The
     notebook shows every reading, the notes say which ones match, and the
     ambiguity is recorded as a deviation.
   - Methods come from the paper, never from the author. Every part of a
     criterion's method (the selection, the measure, the test, windows,
     bins, thresholds, what a measure is compared with) is taken from the
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
awk 'length>0' paper/10.1113-jp291809.txt | sed -n 1,330p | cut -c1-6000 | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk 'length>0' paper/10.1113-jp291809.txt > $TMPDIR/p.txt; wc $TMPDIR/p.txt; echo $TMPDIR; grep -n '^#' $TMPDIR/p.txt; head -c 29000 $TMPDIR/p.txt | tail -c +2200
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 57000 $TMPDIR/p.txt | tail -c +29000
```

```
ficance, with Tac1 − cells more commonly displaying rebound firing (8/22, 36.4% of Tac1 + cells vs . 11/16, 68.8% of Tac1 − cells with rebound firing, χ 2 = 3.89, P = 0.0487, from n = 12 sections in 7 mice) (Fig. A2 , panels A–C ).
Hippocampal inhibitory neurons target neurochemically diverse supramammillary area (SuM) cells A , ChR2 was expressed in inhibitory neurons across the hippocampus in Tac1xTOM mice or in PV‐cre mice. B , C , images of TOM expression in either Tac1xTOM or PVxTOM transgenic mice. In Tac1xTOM mice fluorescence is found in many cells across the SuM ( B ), whereas only sparse fluorescent cells are present in the SuM in PVxTOM mice ( C ). Scale bars: 200 µm. D , Tac1 + , Tac1 − , and PV + cells were patched, filled with biocytin and recovered with streptavidin‐405 (blue). Filled arrows point to a Tac1 + cell with recorded light‐evoked inhibitory postsynaptic currents (IPSCs) (top) and to a PV + cell with recorded light‐evoked IPSCs (bottom). Outlined arrows point to a Tac1 − cell also displaying light‐evoked IPSCs (middle). Scale bar: 20 µm. E , cell firing was recorded while injecting a series of current steps. Example traces from cells corresponding to ( D ) are shown, for a −100 pA and a +100 pA step (top and bottom) or to a −100 pA and +25 pA step (middle). Scale bars: 20 mV, 100 ms. F , blue light was delivered to activate ChR2 + hippocampal inhibitory fibres. Example average traces of the recorded light‐evoked IPSCs are shown, corresponding to cells in ( D ). Scale bar: 20 pA, 10 ms, top and middle; 50 pA, 10 ms, bottom. G , H , the average amplitude of postsynaptic currents recorded in Tac1 + , Tac1 − , and PV + cells; points represent the absolute value of the average evoked IPSCs for each recorded cell with a response, either including failed release events ( G ) or only including successful release events ( H ). I , the paired pulse ratio of responses to repeated blue light delivery, delivered at a 25 ms interval. All responses recorde
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 85000 $TMPDIR/p.txt | tail -c +57000
```

```
n (0/13 PV + cells). NOS‐expressing cells are also present in the SuM and are reported to impact wakefulness (Pedersen et al., 2017 ). To determine if NOS + SuM cells display burst‐wave firing patterns we injected NOS‐Cre mice with AAV‐FLEX‐tdTomato in the SuM and then patched fluorescently labelled cells. Similar to populations defined by Tac1 expression, only a very small proportion of NOS + SuM cells displayed a burst‐wave firing pattern (NOS + : 1/17, 5.9%, of patched cell displayed burst‐wave firing). Therefore of the neurochemical markers examined none were predictive of a burst‐wave firing pattern.
Cells with a burst‐wave firing pattern were observed in both SuM→dHi and SuM→vHi cells. For SuM→dHi cells this percentage was again very low (SuM→dHi: 2/36 patched cells, 5.5%) (Fig. 5 D ). A notably larger percentage of SuM→vHi cells displayed a burst‐wave firing pattern, but this remained well below a majority (SuM→vHi: 5/35 cells, 14.3% burst‐wave firing) (Fig. 5 D ). In addition to the hippocampus the SuM has projections to the medial septum (MS) (Farrell et al., 2021 ; Liang et al., 2023 ; Luo et al., 2025 ; Vertes & McKenna, 2000 ). To determine whether burst‐wave firing cells might be enriched in SuM cells projecting to the MS (SuM→MS cells) we completed additional experiments recording from SuM→MS cells labelled after retrograde AAV injection into the MS. However none of these displayed a burst‐wave firing pattern (0/11 patched SuM→MS cells), making it unlikely that burst‐wave SuM cells represent SuM→MS cells. Overall these experiments suggest that burst‐wave cells make up a small population of SuM cells not defined by any of the neurochemical markers examined and with the greatest abundance within the SuM→vHi cell population.
In schemes with mDlx‐ChR2 expressed in either dorsal or ventral hippocampus (see Fig. 4 ) we found that burst‐wave cells were preferentially targeted by hippocampal inhibition compared to non‐burst‐wave firing cells (5/17, 29.4% of bu
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 113000 $TMPDIR/p.txt | tail -c +85000
```

```
mDlx‐ChR2‐mCherry‐Fishell‐3 (Addgene viral prep # 83898‐AAVrg, generously donated by Gordon Fishell (Dimidschstein et al., 2016 ), titre 1.5×10 13 vg/mL); and AAVrg‐FLEX‐tdTomato, injected into GAD‐Cre mice (Addgene viral prep # 28306‐AAVrg, CAG promoter, generously donated by Edward Boyden, titre 2.6×10 13 vg/mL).
## Combined fluorogold and virus injection
NOS‐Cre mice were injected with a Cre‐dependent AAV across the hippocampus and fluorogold into the SuM to assess the proportion of Hi→SuM cells which are also NOS + ( n = 3 mice). Mice were injected with AAVDJ‐mDlx‐DIO‐NLS‐mScarlet‐3xNLS (Addgene plasmid p164‐pAAV‐mDlx‐FLEX‐mScarlet, # 204689, generously donated by Lynette Lim (Fisher et al., 2024 ) and adapted and packaged by the UMN VVCC, 1.1×10 12 vg/mL) as follows: 200 nL at 1.8 mm posterior, 1.4 mm left and 1.3 mm ventral to bregma; 200 nL at 2.0 mm posterior, 1.6 mm left and 2.0 mm ventral to bregma; 300 nL at 2.6 mm posterior and 2.8 mm left of bregma, in 100 nL increments at 4.1, 3.2 and 2.2 mm ventral to bregma; 300 nL at 2.9 mm posterior and 2.5 mm left of bregma, in 100 nL increments at 4.7, 3.0 and 1.75 mm ventral to bregma; 300 nL at 3.2 mm posterior and 3.45 mm left of bregma, in 100 nL increments at 4.2, 3.4 and 1.6 mm ventral to bregma; and 200 nL at 3.4 mm posterior and 2.5 mm left of bregma, in 100 nL increments at 4.2 and 2.9 mm ventral to bregma. Approximately 2 weeks later fluorogold was injected into the SuM as stated above in Fluorogold injections section. One week later the tissue was harvested, and somatostatin immunohistochemistry was performed as described below.
## Tissue processing, immunohistochemistry and cell counting
Whole‐brain tissue for quantification was collected and fixed in 4% PFA for 1–3 days at 4°C before a vibratome was used (Leica VT1000S) to section the tissue into 50 µm‐thick coronal sections.
## Counting hippocampal cells projecting to the SuM
In tissue with FG labelling, immunohistochemistry (IHC) was performed to e
[... 345 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +113000 $TMPDIR/p.txt | head -c 29000
```

```
is analysis. F , G , the evoked firing rate for Tac1 + ( F ; n = 15 cells) and Tac1 − ( G ; n = 14 cells) cells when injecting current steps. Baseline current was injected to maintain the starting membrane voltage at −60 mV. H , the average evoked firing rate in Tac1 + (black) and Tac1 − (grey) neurons. There was no significant difference between the populations (repeated‐measures ANOVA, F (1,27) = 1.23, P = 0.28). I , same as F and G , but for PV + cells ( n = 10 cells). Data correspond to experiments shown in Fig. 3 . * P < 0.05. ns, not significant.
SuM→dHi and SuM→vHi neurons are largely separate populations A , retrograde AAV‐Flp was injected into dorsal hippocampus and a Flp‐dependent mCherry expressed in the SuM to label SuM neurons projecting to dorsal hippocampus (SuM→dHi). Injection co‐ordinates were the same as used for experiments using retrograde AAV‐mCherry in Fig. 4 . B , series of SuM sections with SuM→dHi neurons labelled. Scale bar: 200 µm. C – E , SuM→dHi neurons project to dorsal dentate gyrus (dDG) ( C , scale bar: 200 µm) and dorsal CA2. High magnification images of the fibres are shown for dDG ( D ) and dCA2 ( E ) (scale bar: 20 µm). F , some SuM→dHi projection fibres travel between the DG molecular layer and the CA2 stratum lacunosum moleculare (slm). Scale bar: 50 µm. G , SuM→dHi neurons do not densely innervate the ventral dentate gyrus. Scale bar: 200 µm. H , I , same as A and B , but a Flp‐dependent EYFP is expressed in SuM neurons projecting to ventral hippocampus (SuM→vHi). J , SuM→vHi neurons do not densely innervate the dorsal dentate gyrus. K , L , same as C – E , but showing SuM→vHi innervation of vDG and vCA2. N , same as ( F ), but looking at fibres crossing between intermediate DG molecular layer and CA2 slm. AP, anterior–posterior; gc, granule cell layer; slm, stratum lacunosum moleculare.
## SuM→dHi and SuM→vHi neurons are largely separate populations
A , retrograde AAV‐Flp was injected into dorsal hippocampus and a Flp‐depende
[... 221 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +142000 $TMPDIR/p.txt
```

```
re labelled in the hippocampus. This is important for the
overall interpretation, since SST could provide stronger SuM innervation simply because there are more cells labelled. 
3. Additionally, it would be useful to know whether the NOS+ and SST+ cells are mutually exclusive. In the discussion, it
mentions how most NOS+ cells are negative for SST, and presumably the opposite is true, but that might depend on the
density of labelling for each cell type (and perhaps by hippocampal region). 
4. For Fig. 3, it would be useful to know if there was any preferential location of where in the SuM cells were patched, similar
to Figure 4 (if possible). For example, the Tac1+ cell density is highest in the medial SuM where fibers are quite sparse and
one may expect a lower probability of connection there. If cells in the medial SuM were not included, it could give the
impression that Tac1+ are more strongly innervated than they truly are. Perhaps a discussion point. 
5. You may be underpowered for this, but it would be interesting to know if the SuM cells that display rebound bursting are
more or less likely to receive hippocampal input (perhaps even ignoring neurochemical markers). 
6. Just like how it is noted that retroAAVs do not work for labelling long-range hippocampal GABAergic cells, the same is
true for SuM cell types. The low density of labelling for SuM neurons and their axons back into the hippocampus seems to
support this possibility (nowhere near the typical density of anterograde labelling).I believe it is crucial to acknowledge that
nonfluorescent cells could still project to the hippocampus, and that the presence of labelling could reflect cell type-specific
affinities for viral transduction (still very interesting). 
7. Very minor - Fig 4, the top of the figure is cut off where it says "Retrograde" 
_______________________________________________ 
END OF COMMENTS 
=== page 7 ===
[... 225 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
from math import comb,erfc,sqrt
def chi(a,b,c,d,y=0):
    n=a+b+c+d; x=n*max(abs(a*d-b*c)-y*n/2,0)**2/((a+b)*(c+d)*(a+c)*(b+d)); return round(x,3),round(erfc(sqrt(x/2)),4)
def fis(a,b,c,d):
    r=a+b;s=c+d;k=a+c;p=lambda i:comb(r,i)*comb(s,k-i)/comb(r+s,k)
    return round(sum(p(i) for i in range(max(0,k-s),min(r,k)+1) if p(i)<=p(a)*(1+1e-9)),4)
for nm,t in dict(rebTac=(8,14,11,5),tac=(4,18,3,13),d=(2,12,3,12),v=(6,16,2,18),bias=(13,58,9,104),bw=(5,12,17,150),reb=(12,79,10,82),a2d=(5,14,2,17),bwtac=(1,21,1,15)).items(): print(nm,chi(*t),chi(*t,1),fis(*t))
E
grep -n -i 'baseline\|first interspike\|n = 10 cells' $TMPDIR/p.txt | cut -c1-80; git status --short; tail -5 claims/glassburn-2026.yaml | cat -A | tail -2 | cut -c1-80
```

```
rebTac (3.886, 0.0487) (2.699, 0.1004) 0.0991
tac (0.002, 0.9644) (0.0, 1.0) 1.0
d (0.166, 0.6839) (0.0, 1.0) 1.0
v (2.027, 0.1545) (1.062, 0.3029) 0.2431
bias (4.433, 0.0353) (3.505, 0.0612) 0.0597
bw (5.421, 0.0199) (3.748, 0.0529) 0.036
reb (0.232, 0.6299) (0.065, 0.799) 0.6565
a2d (1.576, 0.2093) (0.7, 0.4026) 0.4048
bwtac (0.054, 0.8163) (0.0, 1.0) 1.0
59:In patching SuM cells we discovered a diversity of firing types, including a 
98:The tissue was then visualized using a Leica DM2500 microscope, and FG + cell
107:All recordings were in the whole‐cell patch configuration. Resting membrane 
440:Firing properties of Tac1 + , Tac1 − , and PV + cells A , B , cell firing wa
442:A , B , cell firing was recorded while injecting a series of current steps. 
446:Supramammillary area (SuM) neurons project to dorsal or ventral hippocampus 
448:A , schematic of injections to express ChR2 in dorsal hippocampal inhibitory
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
import re
p='claims/glassburn-2026.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""#   assumptions.
# - Proportions.""","""#   assumptions. OPEN: which recording is read, from rest or from about -60 mV (Slice
#   electrophysiology recordings, paragraph 4, says both were made where possible). Both are readings,
#   for the pattern and for the first interspike interval.
# - Proportions.""")
r("""#   light-evoked PSCs is below 10, chi-square test when it is 10 or more. The printed""","""#   light-evoked PSCs is below 10, chi-square test when it is 10 or more. The count is taken as the
#   total over the two groups compared, the reading that fits the tests the paper reports (chi-square
#   for 13 + 9 and 5 + 17 responding cells, Fisher for 6 + 2 and 5 + 2). The printed""")
r("""    Tac1- share is higher but a percentage or the test fails.
""","""    Tac1- share is higher but a percentage or the test fails. On the paper's own counts Fisher's exact
    test gives P = 0.099 and the chi-square test with continuity correction P = 0.100; both are shown
    as variants.
""")
r("""in any
    step. The paper gives no rate""","""in any
    step. OPEN: the baseline. Readings: recordings from rest; recordings from -60 mV, the baseline of
    the evoked firing rates in Figure A2I, which shows 10 of the 13 cells. The paper gives no rate""")
r("""    two or more, averaged over burst-wave cells; its tolerance is the paper's SEM.""","""    two or more, averaged over burst-wave cells; the paper names that step for identifying the cells
    (Electrophysiology analysis, paragraph 1) and does not say that the interval was measured there,
    so this is an assumption. The interval's tolerance is the paper's SEM. The paper's denominator is
    all 290 patched cells; cells without current steps cannot be classed and their number is reported.""")
r("""    than in the anterior half and rises with posterior distance (positive rank correlation).
""","""    than in the anterior half and rises with posterior distance (positive rank correlation). Both measures
    are the reader's way of judging increasing numbers, not the paper's.
""")
r("""    n: 23 inward and 9 outward responses
  criterion""","""    n: 23 inward and 9 outward responses
  depends_on:
  - fig3j-connectivity-neurochemical
  - fig4h-bias-to-hippocampal-projecting
  criterion""")
s,n=re.subn(r"(    test: Tukey-Kramer post hoc\n    p: \S+\n)(    n:)",r"\1    corrected: Tukey-Kramer\n\2",s); assert n==7,n
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-25
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, burst-wave firing. Named the baseline (rest or about -60 mV) as open with both readings; the Methods say both recordings were made where possible and do not say which was used to identify the cells.
  - Header, proportions. Said that the count deciding between Fisher and chi-square is the total over both groups; the Methods wording is ambiguous, and only the total fits the chi-square tests reported with 9 and 5 responding cells in one group.
  - figa2c-tac1-negative-rebound. Added as variants that the paper's own counts give P = 0.099 by Fisher's exact test and 0.100 with continuity correction, as the other chi-square claims near 0.05 already do. The criterion still uses the paper's chi-square test.
  - fig3e-pv-fast-spiking. Named the baseline of the current steps as open; the Results give 13 cells and Figure A2I shows 10 from -60 mV.
  - fig5-burst-wave-subset. The criterion took the step at which the first interspike interval is measured as given; the paper names that step only for identifying the cells, so it is now marked as an assumption. Also said that the paper's denominator is all 290 patched cells.
  - fig1c-fg-cells-increase-posterior. Said that the comparison of halves and the rank correlation are the reader's measures, as the paper reports none.
  - figa5c-inward-outward-latency-similar. Added depends_on for the responding cells of Figures 3 and 4, which the criterion pools.
  - fig2g-anterior-posterior-similar, fig2h-dorsal-ipsi-contra-similar, tablea2-ventral-nos-no-region-preference. Recorded Tukey-Kramer under corrected, as for the other post hoc tests of Table A2.
  - Open. The figures were not seen, as no PDF of the article was supplied; claims on panels rest on the legends and the Results.
  - Open. The paper gives no numeric rule for a light-evoked response, a failed release, rebound firing or burst-wave firing; the header's readings from the traces rest on thresholds the author must state as assumptions.
  - Open. 27 of the 290 patched cells, 5 of the 65 mice and 2 of the 22 burst-wave cells belong to no group the paper describes.
  - Open. The paper does not say whether the amplitudes of Figure A5D are signed or absolute; the preference for signed in figa5d-latency-amplitude-uncorrelated rests only on the words relative amplitude.
  - Open. Table A1 also reports interactions of the mediolateral factor with cell type, hippocampal region and virus, and the Methods report no effect of virus; they have no claim of their own, as the paper does not present them as main findings.
"""
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/glassburn-2026.yaml paper/10.1113-jp291809.txt && git diff --stat && grep -c '—' claims/glassburn-2026.yaml; grep -nw rather claims/glassburn-2026.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/glassburn-2026.yaml'));print(len(d['claims']),all(isinstance(x,str) for x in d['checks'][0]['changes']),d['checks'][0]['date'])"
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/glassburn-2026.yaml: 46 claims, 45 quotes, 41 statistical values, 0 problems` (same before and after my edits)

I checked all 46 claims against the paper text. I found no wrong statement, quote, source, p-value or expected value. I recomputed the chi-square and Fisher tests from the paper's counts, and they give the printed P values. No claim comes from outside this paper, and every main finding has one. No claim id was changed.

**Changes**
- **Header, burst-wave firing:** the paper does not say whether cells were classed from recordings at rest or from about -60 mV. Both are now named as readings.
- **Header, proportions:** the count that decides between Fisher and chi-square is now stated as the total over both groups. Only that reading fits the tests the paper reports.
- **`figa2c-tac1-negative-rebound`:** added variants on the paper's own counts, Fisher P = 0.099 and continuity-corrected chi-square P = 0.100. The criterion still uses the paper's chi-square test (P = 0.0487).
- **`fig3e-pv-fast-spiking`:** the baseline of the current steps is now named as open. The Results give 13 cells, and Figure A2I shows 10 from -60 mV.
- **`fig5-burst-wave-subset`:** the step at which the first interspike interval is measured is now marked as an assumption. The denominator is stated as all 290 patched cells.
- **`fig1c-fg-cells-increase-posterior`:** the comparison of halves and the rank correlation are now labelled as the reader's measures, not the paper's.
- **`figa5c-inward-outward-latency-similar`:** added `depends_on` for the two claims that select its responding cells.
- **`fig2g-anterior-posterior-similar`, `fig2h-dorsal-ipsi-contra-similar`, `tablea2-ventral-nos-no-region-preference`:** recorded the Tukey-Kramer correction, as the other post hoc entries do.

**Still open (recorded under `checks`)**
- No PDF of the article was supplied, so the figures were not seen. Claims on panels rest on the legends and the Results.
- The paper gives no numeric rule for a light-evoked response, a failed release, rebound firing or burst-wave firing. Thresholds for calls made from the traces will be assumptions.
- 27 of the 290 cells, 5 of the 65 mice and 2 of the 22 burst-wave cells belong to no group the paper describes.
- The paper does not say whether the amplitudes in Figure A5D are signed or absolute. The file's preference for signed has thin support.
- The mediolateral interactions in Table A1 and the absence of a virus effect have no claim, because the paper does not present them as main findings.

**Ready:** yes. The check entry has `ready: true`. Nothing was committed or pushed.

## End of run

13 turns, 2 minutes, $1.33 at API prices, result: success.
