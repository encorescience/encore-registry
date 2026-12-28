# horiuchi-2020 · verifier-1 · run 51902016646

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '/\.' | head -100; wc -c $(find . -name "*.py" -o -name "*.md" -o -name "*.yaml" -o -name "*.ipynb" -o -name "*.json" | head -40)
```

```
Exit code 1
./reproduce_horiuchi_2020.ipynb
./horiuchi-2020.yaml
./protonmaps.py
./paper/10.1038-s41467-020-14571-y.txt
./paper/10.1038-s41467-020-14571-y.supp-41467_2020_14571_MOESM1_ESM.pdf
      0 ./package-lock.json
      0 ./package.json
1573153 ./reproduce_horiuchi_2020.ipynb
  35505 ./horiuchi-2020.yaml
   9580 ./protonmaps.py
      0 ./pnpm-lock.yaml
wc: ./.mcp.json: Permission denied
1618238 total
```

**Agent calls Bash**

```bash
cat horiuchi-2020.yaml
```

```
<persisted-output>
Output too large (34.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/8ceff923-e7f6-4d83-9749-478bde3399ce/tool-results/bvby61y4o.txt

Preview (first 2KB):
# Claims for Horiuchi, Agetsuma et al. (2020), Nature Communications, "CMOS-based bio-image sensor
# spatially resolves neural activity-dependent proton dynamics in the living brain", on Figshare
# item 11378433.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the version of record (open access, PMC7002452), as served by Europe PMC, in
# paper/10.1038-s41467-020-14571-y.txt: main text, legends, Methods and Statistics, with the
# Supplementary Information (Supplementary Figs. 1 to 4 and their legends) appended. The text file
# drops Eqs. 1 to 7 of the Methods; they were read from the JATS XML of the same article at
# Europe PMC. No PDF of the main article was supplied, so Figs. 1 to 5 were read from their
# legends and the Results, not from the images. The Peer Review File and the Reporting Summary
# were not supplied; no claim rests on them. The dataset was known by its title only.
#
# Code read: none. The paper links no analysis code (analysis was in MATLAB, Methods) and has no
# code availability statement.
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat protonmaps.py; python3 -I - <<'E' > $TMPDIR/nb.txt
import json
nb=json.load(open('reproduce_horiuchi_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        d=o.get('data',{})
        print('--- OUT', o['output_type'], list(d))
        print(''.join(o.get('text',[])) or ''.join(d.get('text/plain',[])))
        if o['output_type']=='error': print(o['evalue'])
E
wc $TMPDIR/nb.txt
```

```
"""Loading and measures for the source data of Horiuchi, Agetsuma et al. (2020), FIGSHARE:11378433.

Nature Communications, doi:10.1038/s41467-020-14571-y. The dataset, version 1
(doi:10.6084/m9.figshare.11378433.v1), is one workbook with five sheets and one TIFF image. Both are
read into memory from Figshare; nothing is written to disk.

Where the parameters come from:

- Thresholds from saline: the "95% confidence interval" of the saline values (Methods, Data analysis
  for pH changes; legends of Figs. 3 and 4). How it is computed is open; `saline_interval` has the
  readings (a), (b) and (c) of the claims file (fig4-more-pixels-beyond-threshold).
- STIM_S = 2 s of grating, with 2 s before and 4 s after it in the time courses (legend of
  Supplementary Fig. 4a; Methods, Visual stimulation).
- Pixels in the brain: the files do not give the border. `BRAIN_ROWS` holds two stand-ins, both
  assumptions: the last 85 rows (2.0 mm of insertion, Results, "Visualized pH changes", paragraph 2,
  over the 23.55 um pitch) and the last 70 rows (about 2240 pixels, read by eye from the pixel axis of
  Supplementary Fig. 4a, which shows the brain pixels of the Fig. 2c mouse). Row 128 is taken as the
  tip, since the defective rows are at the end of the maps, as in Supplementary Fig. 1b.
- The two-component exponential: "a sum of two rising exponentials starting from zero" or the same
  with a free constant (claims file, suppfig4b-time-constants). Rising is taken as both amplitudes
[... 178 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*.txt; head -c 60000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 29000 horiuchi-2020.yaml | tail -c +2000
```

```
said to
# be given for Figs. 2c, 2d, 4, 5b, 5c and Supplementary Figs. 1c, 1d, 3a and 4b (Data
# availability); the other recordings are "available from the author upon request".
#
# Measures (Methods, Data analysis for pH changes during visual stimulation, Eqs. 1 to 7), at each
# pixel. pH_interval is the mean pH in the intervals between stimuli, averaged over the 30 trials
# of an angle, then over the 8 angles. dpH_trial = pH_stim,trial - pH_interval. dpH_theta is
# the mean of dpH_trial over the 30 trials of an angle. dpH is the mean of dpH_theta over the 8
# angles. ddpH = dpH_theta - dpH (the "visual response at each angle"). ddpH_trial = dpH_trial -
# dpH. The criteria below use these names. By construction ddpH sums to zero over the eight angles
# at each pixel, so a rise for some directions implies a fall for others.
#
# Inconsistencies inside the paper, handled in the claims they touch: the two-way ANOVA of Fig. 5b
# is described as inside against outside the brain (Results) and as brain against HEPES saline
# (legend, Statistics), and its F is called an interaction though it has 1 numerator degree of
# freedom; the middle calibration buffer is pH 6.81 (Results) or 6.86 (Methods, Supplementary
# Fig. 1), and the highest is 9.18 or 10.01 (Supplementary Fig. 1a, b); the sensitivity is from
# five central pixels (Results, Methods) or from all pixels (Supplementary Fig. 1a legend); the
# pixel test of Fig. 5a compares a direction with the mean over directions (legend, Methods,
# Statistics) or the stimulus with the interval (Results).
[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29000 horiuchi-2020.yaml
```

```
s (Methods, Data analysis, last paragraph).
    Significant increases are alkaline, decreases acidic, the rest neutral. The value per trial is
    not stated; the mean over each 2 s window is the plain reading. The paper prints no counts; in
    Supplementary Fig. 4a alkaline pixels are the largest group and neutral pixels the smallest,
    which is reported beside the result. Reproduced when all three categories are present and more
    than the 5% of pixels expected by chance are alkaline or acidic together. That limit is an
    assumption.
- id: suppfig4b-time-constants
  statement: Over all pixels in the brain, directions and animals, brain pH changes on a sub-second
    order during visual stimulation, with fast time constants of 250.2 ms (alkaline) and 231.0 ms
    (acidic) and slow ones of 14.19 s and 6.99 s.
  source: Results, Temporal change in pH by visual stimulation, paragraph 1; Supplementary Figure 4b
  quote: calculated the time constant of acidic and alkaline change in brain pH during visual stimulation (
    τ alkali, fast = 250.2 ms, τ alkali, slow = 14.19 s, τ acid, fast = 231.0 ms, τ acid, slow = 6.99
    s). These results demonstrate that our sensor successfully detected the sub-second order temporal
    change in brain pH during visual stimulation
  expected:
  - quantity: alkaline response, fast time constant
    value: 250.2
    tolerance: 25.02
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 $TMPDIR/nb.txt
```

```
##### [0] markdown
# Reproducing Horiuchi, Agetsuma et al. (2020) from FIGSHARE:11378433

**Paper.** Horiuchi H, Agetsuma M, Ishida J, Nakamura Y, Cheung DL, Nanasaki S, Kimura Y, Iwata T, Takahashi K, Sawada K, Nabekura J (2020). CMOS-based bio-image sensor spatially resolves neural activity-dependent proton dynamics in the living brain. *Nature Communications*. [doi:10.1038/s41467-020-14571-y](https://doi.org/10.1038/s41467-020-14571-y). The claims file was written from the version of record (PMC7002452) and its Supplementary Information.

**Dataset.** [FIGSHARE:11378433](https://doi.org/10.6084/m9.figshare.11378433.v1), version 1. The paper links the item by a private share address and names no version. Version 1 is the only published one. It holds two files, read into memory:

| File | id | MD5 |
|---|---|---|
| Source Data.xlsx | 20222829 | 6ddd819fedac2db39f55e0117eb5c7ca |
| Source data_Supplementary Figure 3.tif | 20222835 | 439c0b23103eac86ddaedc52a7db60a4 |

These are the source data of the figures: values after the paper's processing, without recordings or trials. Several claims are therefore tested from the paper's own intermediate values (pixel counts, proportions, SDs), and the steps before them are not checked.

| Claim | Tested or blocked |
|---|---|
| fig1-sensor-specifications | tested, without the pixel pitch |
| suppfig1a-ph-sensitivity | tested on the calibration of Supplementary Fig. 1c |
| suppfig1b-defective-pixels | blocked, data missing |
| suppfig1c-ph-levels-distinct | tested |
[... 363 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/nb.txt | head -c 28000
```

**Agent calls Bash**

```bash
tail -c +56001 $TMPDIR/nb.txt
```

```
rimary visual cortex.

##### [22] code
small = section[::8, ::8]
r0, r1, c0, c1 = 700, 2250, 1100, 2900            # crop around the tract, in image pixels
crop = section[r0:r1:3, c0:c1:3]
fig, ax = plt.subplots(1, 2, figsize=(12, 4.6), gridspec_kw={"width_ratios": [1.6, 1]})
ax[0].imshow(small, cmap="gray", vmin=600, vmax=1800, extent=(0, section.shape[1] * um_per_px / 1000, section.shape[0] * um_per_px / 1000, 0))
ax[0].add_patch(plt.Rectangle((c0 * um_per_px / 1000, r0 * um_per_px / 1000), (c1 - c0) * um_per_px / 1000, (r1 - r0) * um_per_px / 1000, fill=False, color="r"))
ax[1].imshow(crop, cmap="gray", vmin=600, vmax=1800, extent=(c0 * um_per_px / 1000, c1 * um_per_px / 1000, r1 * um_per_px / 1000, r0 * um_per_px / 1000))
for a in ax: a.set(xlabel="mm", ylabel="mm")
plt.show()
# The open part of the tract is a bright slit in grey tissue: intensity along rows that cross it.
print("bright slit between columns 1850 and 2100, by row (position in mm, brightness against the tissue on both sides):")
found = []
for y in range(1450, 1900, 50):
    band = section[y - 10:y + 10, 1850:2100].mean(0)
    band = np.convolve(band, np.ones(15) / 15, "same")[10:-10]
    x = int(band.argmax())
    found.append((x + 1860, y))
[... 371 more lines not kept]
```

```
"fast ms, fits within 2%": "%.0f-%.0f" % tuple(1000 * np.array(f["fast_range"])), "slow s, within 2%": "%.2f-%.1f" % f["slow_range"],
                             "fast ok": abs(f["fast"] / pf - 1) <= 0.1, "slow ok": abs(f["slow"] / ps - 1) <= 0.1})
                free.append((name, end, tr, "+ constant" if const else "from zero", *np.round(pm.fit_free(t, z, const), 3)))
fits = pd.DataFrame(fits)
print(f"onset at frame {ON + 1}, {RATE} frames/s. Amplitudes in 1e-4 pH.")
print(fits.to_string(index=False))
key = ["end", "trace", "equation"]
print("\ncombinations with all four constants within tolerance:", int(fits.groupby(key)[["fast ok", "slow ok"]].all().all(axis=1).sum()), "of 8; single constants within tolerance:",
      int(fits["fast ok"].sum()), "fast and", int(fits["slow ok"].sum()), "slow of 16")
print(f"fast constants: {fits['fast ms'].min()} to {fits['fast ms'].max()} ms; below 1 s in {int((fits['fast ms'] < 1000).sum())} of 16. One frame is {1000 / RATE:.0f} ms.")
print(f"fast constants shorter than one frame: {int((fits['fast ms'] < 1000 / RATE).sum())} of 16. Slow constants: {fits['slow s'].min()} to {fits['slow s'].max()} s")
print(f"at 50 frames/s every constant is {RATE / 50:.2f} times these: fast up to {fits['fast ms'].max() * RATE / 50:.0f} ms")
--- OUT stream []
onset at frame 88, 43.5 frames/s. Amplitudes in 1e-4 pH.
response              end    s                 trace       equation  fast ms  slow s  a fast  a slow    c fast ms, fits within 2% slow s, within 2%  fast ok  slow ok
alkaline (a) stimulus end 1.98  (a) median over mice  (a) from zero      9.1    0.47    4.28    1.99 0.00                    5-17          0.32-0.8    False    False
alkaline (a) stimulus end 1.98  (a) median over mice (b) + constant     67.7    0.51    0.45    1.89 3.95                   5-518        0.36-100.0    False    False
alkaline         (b) peak 1.66  (a) median over mice  (a) from zero     10.3    0.70    4.44    2.13 0.00                    5-18          0.39
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 27000 paper/*.txt | tail -c +2000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +27001 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; python3 -I - <<'E'
import json,base64,os
nb=json.load(open('reproduce_horiuchi_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    for j,o in enumerate(c.get('outputs',[])):
        d=o.get('data',{}).get('image/png')
        if d: p=os.environ['TMPDIR']+f'/w/c{i}_{j}.png'; open(p,'wb').write(base64.b64decode(''.join(d))); print(p)
E
python3 -c "
import fitz,os
d=fitz.open('paper/10.1038-s41467-020-14571-y.supp-41467_2020_14571_MOESM1_ESM.pdf')
for i in (1,2,3,4): d[i].get_pixmap(dpi=130).save(os.environ['TMPDIR']+f'/w/s{i+1}.png')
" ; which pdftoppm; ls -la $TMPDIR/w; echo $TMPDIR
curl -s https://api.figshare.com/v2/articles/11378433/versions/1 | python3 -c "
import json,sys;d=json.load(sys.stdin);print(d['title'],d['version'],d['description'],[(f['name'],f['id'],f['size']) for f in d['files']],d.get('references'),d.get('related_materials'))"
curl -s https://api.figshare.com/v2/articles/11378433/versions
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np, protonmaps as pm
rng=np.random.default_rng(0)
t=np.arange(87)/43.5
for noise in (0,.1,.3):
    y=3*(1-np.exp(-t/.2502))+6*(1-np.exp(-t/14.19))
    y=y+noise*rng.normal(size=87)
    for c in (False,True):
        f=pm.fit_rising(t,y+(2 if c else 0),c); print(noise,c,{k:(np.round(v,3)) for k,v in f.items()})
# onset frame offset: truth with 250ms, sampled with one-frame-late zero and step of baseline smoothing
for shift in (0,1,2):
    y=6*(1-np.exp(-(t+shift/43.5)/.05)) + 2*(1-np.exp(-(t+shift/43.5)/.5))
    f=pm.fit_rising(t,y,False); print('late zero by',shift,round(f['fast'],4),round(f['slow'],3))
# interval / outside
m=rng.normal(size=(8,128,32)); 
for r in 'abc': print(r,[x.mean().round(2) for x in pm.outside(m,pm.saline_interval(m,r))])
# anova vs statsmodels
s=rng.normal(size=(3,8));q=rng.normal(size=(9,8))+.5
print(pm.two_way(s,q))
try:
    import statsmodels.formula.api as smf, statsmodels.api as sm, pandas as pd
    d=pd.DataFrame([(v,g,k) for g,a in (('s',s),('m',q)) for row in a for k,v in enumerate(row)],columns=['y','g','d'])
    for ff in ('y~C(g)*C(d)','y~C(g)+C(d)'): print(sm.stats.anova_lm(smf.ols(ff,d).fit(),typ=2))
except ImportError as e: print(e)
tr=np.r_[np.zeros(87),np.ones(87)*5,np.zeros(174)]+.3*rng.normal(size=348)
print(pm.step_frame(tr,40,130),pm.step_frame(tr,140,230))
E
python3 $TMPDIR/t.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 2, in <module>
    import numpy as np, protonmaps as pm
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy pandas statsmodels fsspec openpyxl requests tifffile pymupdf 2>&1 | tail -3
$TMPDIR/v/bin/python $TMPDIR/t.py
$TMPDIR/v/bin/python -c "
import fitz,os
d=fitz.open('paper/10.1038-s41467-020-14571-y.supp-41467_2020_14571_MOESM1_ESM.pdf')
for i in (1,2,3,4): d[i].get_pixmap(dpi=120).save(os.environ['TMPDIR']+f'/w/s{i+1}.png')
"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/c22_0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/c43_2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/c26_1.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

Result: no output.

Result: no output.

**Agent**

The helper functions pass on synthetic inputs, and the archive holds only the two source-data files. Next I'm comparing the notebook with the supplementary figures.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/s2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/s4.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/s5.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/s3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/c18_1.png"
}
```

Result: no output.

**Agent**

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1-sensor-specifications | partially_reproduced | The maps are 128 x 32 (cell 14). The traces run at 43.5 frames/s, outside 45 to 55. The 0 to 2 s and -2 to 6 s axis of Supp. Fig. 4b supports this, as 348 frames / 8 s = 43.5. The pitch is untestable, and the criterion has no "partial" rule, so this grade is my judgment. |
| suppfig1a-ph-sensitivity | not_reproduced | With pH 4.01/6.86/9.18, the central pixels give 43.4 to 45.0 mV/pH and all pixels 38.9 (cell 16); the lower limit is 46.44. The slopes do exceed 32.8. The recording behind 51.6 (about 2.30 V at pH 4.01, buffer 10.01) is not deposited, so this is a miss on another calibration, not a refutation. |
| suppfig1b-defective-pixels | blocked (data_missing) | Neither the 12 sensor maps nor the Supp. Fig. 1b map is in the archive. The paper gives no threshold for "dark". |
| suppfig1c-ph-levels-distinct | partially_reproduced | All Tukey p values are far below 0.001. The ranges overlap with all pixels and under every dark-pixel exclusion (cell 18). They separate only when 14 to 17% of pixels are trimmed on both sides, which is close to circular. |
| suppfig1d-inter-pixel-variation | reproduced | Medians are 0.0061, 0.00369 and 0.01712, and the means are also within tolerance. All are below 0.027 (cell 20). |
| suppfig2-insertion-depth | blocked (data_missing) | There are no white-light voltages and no border in the archive. |
| suppfig3-histology-v1 | reproduced (weak, by eye) | The tract is plain in caudal dorsal cortex above the hippocampus (cell 22). Placing it in V1 is an assumption, as the criterion says. |
| fig2c-direction-specific-patterns | reproduced (weak) | (a) Both signs occur under every measure. (b) The mouse is higher in 8 of 8 directions under all intervals and regions (cell 26). Part (a) is nearly guaranteed because ddpH sums to zero. |
| fig2d-no-change-in-saline | reproduced | 0.60, 0.66 and 0.47% of pixels are significant in the three saline experiments, against a 5% limit (cell 28). It does not matter which one is the representative. |
| fig3-more-large-changes-in-brain | reproduced | The mouse is higher in 8 of 8 directions under (a), (b) and (c). Under (a) the totals are 5063 against 1648 pixels (cell 30). |
| fig3a-direction-of-shift | partially_reproduced | 4 of 6 directions agree by median and by interval (a) counts; 135 and 270 degrees fail (cell 32). The mean gives 3 of 6 and interval (b) gives 2 of 6, so this holds only under the more favorable readings. |
| fig3b-no-shift-in-saline | reproduced | 8 of 8 saline medians lie inside interval (a) (cell 34). The mouse medians do too, so the test does not discriminate. |
| fig4-more-pixels-beyond-threshold | reproduced | The mouse median is higher in 8 of 8 directions for acid plus alkali (cell 36). |
| fig5a-significant-pixels-differ-by-direction | blocked (data_missing) | There are no trial values and no significance map. The counts do bear on part of it; see B1. |
| fig5b-anova-brain-vs-saline | reproduced | The group effect in the model with interaction is F = 8.322, p = 0.0050, with brain higher (cell 38). The error df is 80; the printed 95 is the total. |
| fig5c-pooled-brain-vs-saline | partially_reproduced | Student p = 0.0034 (72 against 24) and 0.032 (9 against 3), with brain higher (cell 40). Neither reaches 0.001. |
| suppfig4a-three-response-types | blocked (data_missing) | There are no trial values, pixel time courses or category counts. |
| suppfig4b-time-constants | partially_reproduced | 0 of 8 combinations match, and no single constant is within tolerance. Every fast constant is below 1 s (5 to 332 ms, cell 42), which meets the partial rule. |

**Archive check for the blocked claims.** The Figshare API lists one version with two files, the workbook and the Supp. Fig. 3 TIFF. The description names only Figs. 2c, 2d, 4, 5b, 5c and Supp. Figs. 1c, 1d, 3 and 4b. The four blocks are justified, but three have testable fragments:
- **suppfig1b:** the Supp. Fig. 1c map has 1.0 to 3.3% dark pixels, depending on the cut (0.2 to 0.05 V, cell 18). This brackets 2.89% but comes from another recording.
- **suppfig4a:** the Supp. Fig. 4b sheet shows that all three categories occur in every mouse, pooled over directions. It does not give their shares.
- **fig5a:** see B1.

## B. Problems

1. **[affects a conclusion] Cell 12, fig5a.** "None can be run" leaves out evidence the notebook already has. The Fig. 5b counts come from the paper's own test. Over eight directions, no mouse exceeds 1.46% of 4096 pixels, or 2.67% of 2240 brain pixels (cell 28). Whichever reading the paper used, the ">5% of pixels" condition therefore fails for every mouse. The claim can stay blocked for the other readings, but this should be stated.

2. **[affects a conclusion] Cell 40, fig5c.** The outcome depends on the pooling.
   - The workbook's "Fig. 5c" rows are per-direction means. An 8 against 8 test on them gives p = 3.5e-5, which probably explains the printed p < 0.001.
   - The claims file does not list this reading, and it conflicts with the legend's n of 9 and 3. By the criterion the outcome is partial.
   - The conclusion should state this. It should also say that Welch on 72 against 24 gives 3e-6, and that directions within an animal are not independent.

3. **[affects a conclusion] Cell 16, suppfig1a.** Only half of the criterion's combinations were run, and on a different recording from the one behind 51.6. A "not reproduced" verdict must carry that limit.

4. **[does not affect a conclusion] Cells 42 and 43, `fit_rising`: the "sub-second" result is nearly empty.**
   - 12 of 16 fast constants are shorter than one 23 ms frame, and several sit on the 5 ms search limit. They describe a step at onset, not a resolved time course.
   - Slow constants run from 0.45 to 100 s, so they are not identified.
   - With free amplitude signs, only 13 of 16 fast constants are below 1 s.

5. **[does not affect a conclusion] Cell 42: time zero is fixed and not varied.**
   - The from-zero equation forces y = 0 at a frame where the response has already jumped. The trace is already at 18 to 25% of its plateau one frame earlier.
   - In my synthetic test, a zero one frame late halved a 50 ms constant to 26 ms.
   - The bias pushes the fast constant down, so it is unlikely to turn the partial result into a match.

6. **[does not affect a conclusion] Cell 42: the printed constants are not shown to be excluded.** For the fit to the peak of the median with a constant, the separate 2% ranges contain the paper's fast and slow values for both responses. The notebook shows that the best fits differ, not that the paper's values fit badly.

7. **[does not affect a conclusion] Cells 5, 6 and 43: possible selection effect, not mentioned.** Pixels were sorted by stimulus against pre-stimulus on the same trials that are then plotted. This alone can produce steps exactly at 0 and 2 s, as seen here. The traces are weak evidence for real kinetics.

8. **[does not affect a conclusion] Cell 26, fig2c.** Correlations between direction maps have nearly the same median in mouse (-0.137) and saline (-0.131), both near the -0.143 expected for unrelated maps. They give no support for "distinct patterns". The mouse maps also have defective-looking end rows that inflate the means and the counts outside the interval. The count result survives without them (cell 24).

9. **[does not affect a conclusion] Cell 24.** Thresholds come from one saline map, so 5% of its pixels are outside by construction. The paper used three experiments. The notebook states this.

10. **[does not affect a conclusion] Cell 28, fig2d.** The deposited rates are far below the nominal 5%, or the 3.7% the notebook derives, so the 5% limit is very lenient. All nine mice would also pass as "no change".

11. **[does not affect a conclusion] Cell 36, fig4.** Acid alone gives 7 of 8 directions, mice 1 and 3 are below every saline experiment, and a per-experiment test gives p = 0.28. The result is a difference in medians, not a demonstrated group effect.

12. **[does not affect a conclusion] Cell 22, histology.** No basis for placing the tract in V1 is stated. The 1.10 mm surface-to-tip length is at odds with 2.0 mm insertion. At rows 1450 and 1500 the "slit" is the edge of the search window (column 1860), not the slit.

13. **[does not affect a conclusion] Claims file, suppfig1d.** It says the ± at pH 4.01 "cannot be an SD". Cell 20 shows it is: the SDs over 12 sensors are 0.00122, 0.00274 and 0.0117, matching the printed values. The inference failed because sensors 11 and 12 (0.041 and 0.050) lie beyond the drawn axis. The printed central values are medians.

14. **[does not affect a conclusion] Tension inside the paper, not noted.** Supp. Fig. 4a shows most brain pixels as significant at 90 degrees. The Fig. 5b counts never exceed 4.44% of the sensor in any mouse and direction.

**Helper checks on synthetic data.** `two_way` matches statsmodels for both models. `saline_interval` and `outside` give the expected 5% for (a) and (b). `step_frame` finds the true edges. `fit_rising` recovers a 250 ms constant, but not a 14 s one from a 2 s window, even without noise. I found no hard-coded results, unit errors or train/test leakage.

## C. What I could not check

- **Workbook block offsets in `load`.** I did not download the data. The zero sums, whole-number percentages and Fig. 5c row match support them. Printing the header cells beside each block would settle it.
- **Whether the paper's time constants fit acceptably.** This needs the residual sum of squares at (250.2 ms, 14.19 s) and (231.0 ms, 6.99 s) beside the best fit, plus fits with time zero shifted by one or two frames.
- **Whether the deposited traces are baseline-subtracted.** The notebook does not print the pre-stimulus mean per mouse.
- **fig3a in brain rows without the defective tip.** The notebook runs rows 25 to 110, not the brain rows with the tip removed (for example 59 to 111).
- **Brain border, trial-level tests and three-experiment thresholds.** The deposited data do not allow these.
- **Main-text figures, Eqs. 1 to 7, `docs/protocol.md` and `docs/archives/`.** These were not among my materials. I followed the instructions in the request and queried the public Figshare API directly.

## End of run

23 turns, 2 minutes, $1.08 at API prices, result: success.
