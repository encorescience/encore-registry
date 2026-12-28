# semenov-2025 · verifier-2 · run 51776567126

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | head -60; cat round-1-report.md; wc -c $(find . -type f -size +0 | grep -v '^./\.') | tail -40
```

```
.:
total 3224
drwxr-xr-x 6 runner runner     4096 Dec 25 11:40 .
drwxr-xr-x 8 runner runner     4096 Dec 25 11:40 ..
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 25 11:15 .bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 25 11:15 .bashrc
drwxr-xr-x 5 runner runner     4096 Dec 25 11:40 .claude
-rw-r--r-- 1 runner runner        0 Dec 25 11:40 .env
-rw-r--r-- 1 runner runner        0 Dec 25 11:40 .env.development
-rw-r--r-- 1 runner runner        0 Dec 25 11:40 .env.development.local
-rw-r--r-- 1 runner runner        0 Dec 25 11:40 .env.local
-rw-r--r-- 1 runner runner        0 Dec 25 11:40 .env.production
-rw-r--r-- 1 runner runner        0 Dec 25 11:40 .env.production.local
-rw-r--r-- 1 runner runner        0 Dec 25 11:40 .env.test
-rw-r--r-- 1 runner runner        0 Dec 25 11:40 .env.test.local
drwx------ 2 runner runner     4096 Dec 25 11:40 .git
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 25 11:15 .gitconfig
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 25 11:15 .github
-rw-r--r-- 1 runner runner        0 Dec 25 11:40 .gitmodules
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 25 11:15 .idea
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open('reproduce_semenov_2025.ipynb'))
src=open(sys.argv[1]+'/src.txt','w');out=open(sys.argv[1]+'/nb.txt','w')
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='markdown': out.write(f'\n##### [{i}] MD\n{s}\n')
    else:
        src.write(f'\n##### [{i}] CODE\n{s}\n')
        out.write(f'\n##### [{i}] CODE OUT\n')
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
            out.write(t+'\n')
            if o['output_type']=='error': out.write('ERROR '+o['ename'])
E
python3 -I $TMPDIR/d.py $TMPDIR; wc -c $TMPDIR/*.txt; head -c 1500 semenov-2025.yaml; echo; echo ======; head -c 1500 semenov-2025-06.yaml; cat README.md; echo $TMPDIR
```

**Agent calls Bash**

```bash
cat semenov-2025-06.yaml | head -c 58000
```

**Agent calls Bash**

```bash
cat semenov-2025-06.yaml | tail -c +58001
```

```
203432 /tmp/claude-1001/nb.txt
 99417 /tmp/claude-1001/src.txt
302849 total
# Claims for Semenov, Kim, Silkuniene & Pakhomov (2025), "Excitation and polarization of isolated
# neurons by high-frequency sine waves for temporal interference stimulation", Cell Reports Physical
# Science 6, 102660, doi:10.1016/j.xcrp.2025.102660, tested on DANDI:001030 to 001035, 001048 and
# 001271 to 001274.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (pilot-20). It replaces five files, one per dataset, read on
# 2026-10-22 (claims/semenov-2025/). Their ids are kept where the finding is the same; where those
# files used several ids for one finding, one of them was kept. The attempts, questions and
# transcripts made on those files were not read.
#
# TEXT READ. The NIH author manuscript (NIHMS2098259, PMC12320893) as served by Europe PMC, with main
# text, figure legends and Methods, and the supplement (Figures S1 to S4 and Table S1), all in
# paper/10.1016-j.xcrp.2025.102660.txt. The version of record was not read. The pages of Figures S1 to
# S4 were looked at in the supplement PDF. There is no PDF of the main text, so the images of Figures 1
# to 6 were not seen, and values given only in them are not used (the bars and n of Figure 2D, the
# points of Figure 3B, the group means of Figures 4D and 4E, the ROI positions of Figure 5E). The text
# has no paragraph breaks, so sources name the section and the figure, and the place where needed.
[... 142 more lines not kept]
```

```
<persisted-output>
Output too large (53KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/53aba1cc-bdf8-4228-bd2b-94cc2289fde5/tool-results/b5l4p2o25.txt

Preview (first 2KB):
ore than
    150 s between sessions (the paper gives about 5 min).'
- claim: fig4-polarized-poles-face-electrodes
  outcome: reproduced
  notebook: reproduce_semenov_2025.ipynb
  output: claim:fig4-polarized-poles-face-electrodes
  assumed: true
  notes: The most depolarized and most hyperpolarized pixels lie on opposite sides of the cell's centroid
    along the field in all 13 experiments whose direction is given, 76% of all 17. The image changes by
    a median of 7.6% at the extremes and 1.0% in the parts of the cell more than 110 pixels from the centre.
    The centroid is taken within 128 pixels of the image centre, which the criterion does not give. Within
    64 to 224 pixels 10 to 13 of 13 pass, and at least 9 are needed. With the whole outline, second neurons
    included, 7 of 13 do, which would fail. The files give no polarity, so whether the depolarized pole
    faces the cathode is not tested.
  deviations:
  - The dataset holds 17 combinations of cell and field direction, not 19. Two of them were recorded at
[... 16 more lines not kept]
```

```
<persisted-output>
Output too large (56.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/53aba1cc-bdf8-4228-bd2b-94cc2289fde5/tool-results/bm9napych.txt

Preview (first 2KB):
schema_version: 3
id: semenov-2025-06
datasets:
- archive: dandi
  id: '001030'
  version: 0.240520.1924
  doi: 10.48324/dandi.001030/0.240520.1924
  relation: primary
- archive: dandi
  id: '001031'
  version: 0.240520.1924
  doi: 10.48324/dandi.001031/0.240520.1924
  relation: primary
- archive: dandi
  id: '001032'
  version: 0.240527.1432
[... 67 more lines not kept]
```

**Agent**

Persisted outputs are large; I'll read in chunks.

**Agent calls Read**

```json
{
 "file_path": "semenov-2025-06.yaml",
 "offset": 60,
 "limit": 560
}
```

```
60	date: 2026-12-25
61	entry: semenov-2025
62	provenance:
63	  kind: agent
64	  accountable:
65	    name: CatalystNeuro
66	  agent:
67	    harness: Claude Code
68	    model: claude-opus-5-6
69	    protocol: pilot-20
70	  runner:
71	    platform: GitHub Actions
72	    url: https://github.com/encorescience/encore-registry/actions/runs/51756464139
73	outcomes:
74	- claim: ap-amplitude-duration
75	  outcome: partially_reproduced
76	  notebook: reproduce_semenov_2025.ipynb
77	  output: claim:ap-amplitude-duration
78	  measured:
79	  - 10.0
[... 540 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "semenov-2025-06.yaml",
 "offset": 620,
 "limit": 560
}
```

```
620	    Here F is the mean of the whole stored 16 x 16 frame. The files hold the movies cropped to the soma,
621	    and ROIs stored in the dataset come before any reading (claims file). In these frames the outlines
622	    of O1 pick strips or specks of membrane (median 36 of 256 pixels), and the Otsu one fires the AP rule
623	    before the stimulus in 58% of sessions and in 42% of those with tetrodotoxin or no stimulus. Both
624	    outlines are shown beside the readings, and the notes say where they would change the outcome.
625	  - 'Assumption: the peaks and lowest points of O3 are read on a 1-ms (3-frame) running mean, as the criterion
626	    ignores anything narrower than 1 ms. Read on single frames, reading (b) finds an AP in 35% of the
627	    sessions with tetrodotoxin or no stimulus, against 0% on the running mean. The literal rule is shown
628	    as a variant (b0).'
629	  - The first frame of every movie, 2 to 4 times brighter than the rest, is left out of F0, which the
630	    paper does not mention.
631	  - The field is half the peak-to-peak volts of the files times 36 V/cm (O6). The files say that the amplitude
632	    delivered was somewhat smaller, by a frequency-dependent factor that they do not give, so the fields
633	    are upper bounds.
634	  - Three neurons, not eight.
635	  - 'The two readings of O4 disagree. Assumption: reading (b), the baseline after the stimulus, is adopted
636	    as best supported.'
637	- claim: figs1-noisier-than-fluovolt
638	  outcome: reproduced
639	  notebook: reproduce_semenov_2025.ipynb
[... 540 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l semenov-2025-06.yaml $TMPDIR/*.txt; head -c 29000 $TMPDIR/nb.txt
```

```
1721 semenov-2025-06.yaml
  2123 /tmp/claude-1001/nb.txt
  1570 /tmp/claude-1001/src.txt
  5414 total

##### [0] MD
# Semenov et al. (2025): excitation of neurons by high-frequency sine waves

Reproduces findings of Semenov, Kim, Silkuniene and Pakhomov (2025), "Excitation and polarization of isolated neurons by high-frequency sine waves for temporal interference stimulation", Cell Reports Physical Science 6, 102660, [doi:10.1016/j.xcrp.2025.102660](https://doi.org/10.1016/j.xcrp.2025.102660).

Text. The claims file was written from the NIH author manuscript (PMC12320893) with its supplement. The paper links no code.

Data. The eleven dandisets listed for the paper, streamed from the DANDI archive:

| Dandiset | Version | Holds | Used for |
|---|---|---|---|
| 001032 | 0.240527.1432 | APs during 250-ms sine waves, part 1 | Figures 1 and 2 |
| 001033 | 0.240527.1432 | part 2 | Figures 1 and 2 |
| 001034 | 0.240527.1431 | part 3, a copy of part 1 | the check for copies only |
| 001035 | 0.240527.1432 | part 4 | Figures 1 and 2 |
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/nb.txt | head -c 29500
```

```
##### [34] MD
**Result: reproduced.** Between the lowest field with APs and the field of the highest rate, the number of APs rises with field in 36 of 36 cases and their duration in 24 of 36 (to the return to F0) or 27 of 36 (at half height). Every reading agrees, as do the outlines of O1 and the single-frame variant.

##### [35] MD
### fig1-excitation-block

> At the highest fields, APs coalesced into low-amplitude oscillations on a continuous depolarization, which could flatten and leave the membrane depolarized for the rest of the sine wave (an excitation block).

Quote: "At the highest field strengths, multiple APs coalesced into low-amplitude oscillations on top of a continuous depolarization. These oscillations could flatten after several cycles, leaving the membrane depolarized for the rest of the sine wave"

##### [36] CODE OUT
           O1 O2 O3 O4              outcome sustained depolarization at the highest field 2 kHz 20 kHz
   reading  w  a  b  b partially_reproduced                                           3/7   3/7    0/0
   reading  w  b  b  b partially_reproduced                                           3/7   3/7    0/0
   reading  w  a  a  b partially_reproduced                                          4/13  4/12    0/1
   reading  w  b  a  b partially_reproduced                                          4/11  4/10    0/1
   reading  w  a  b  a           reproduced                                           4/7   4/7    0/0
   reading  w  b  b  a           reproduced                                           4/7   4/7    0/0
   reading  w  a  a  a partially_reproduced                                          5/13  5/12    0/1
   reading  w  b  a  a partially_reproduced                                          5/11  5/10    0/1
[... 278 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58501 $TMPDIR/nb.txt | head -c 29500
```

```
2': []}


##### [60] MD
### fig3c-sustained-firing-2s

> In the low-conductivity solution, a 2-s unmodulated 2-kHz sine wave ramped up over 250 ms evoked firing for its whole duration; the rate rose with field until replaced by a firing block with sustained depolarization, which had developed before the end of the ramp.

Quote: "we observed sustained firing for the entire duration of the sine wave ( Figure 3C ). The rate of firing increased with the electric field strength until it was replaced by a firing block and sustained depolarization. The block had already developed before the end of the 250-ms ramp-up period"

##### [61] CODE OUT
Solution in the files: {'NaGlu'} ; species: {'Mus musculus'} ; frames: [6000, 7000] = up to 2233 ms

           O1 O2 O3 O4              outcome  neurons  all three parts  parts (i) and (ii)
   reading  w  a  b  b partially_reproduced        4                2                   4
   reading  w  b  b  b partially_reproduced        4                2                   4
   reading  w  a  a  b partially_reproduced        4                2                   3
   reading  w  b  a  b partially_reproduced        4                2                   3
   reading  w  a  b  a partially_reproduced        4                2                   4
   reading  w  b  b  a partially_reproduced        4                2                   4
[... 323 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88001 $TMPDIR/nb.txt | head -c 29500
```

```
8, ''), (72.0, 1, 2.2, 'S'), (72.0, 3, 2.8, 'S')]
  15_20240731 (vehicle): [(81.0, 4, 0.8, ''), (90.0, 8, 1.7, ''), (99.0, 10, 2.7, ''), (108.0, 12, 3.5, ''), (126.0, 15, 4.5, ''), (135.0, 15, 4.8, '')]
  15_20240801 (vehicle): [(72.0, 3, 0.4, ''), (81.0, 7, 1.4, ''), (90.0, 11, 2.8, ''), (99.0, 13, 3.7, ''), (108.0, 14, 4.2, ''), (117.0, 10, 4.1, '')]
  16_20240801 (vehicle): [(54.0, 0, -0.6, ''), (72.0, 2, -0.4, ''), (81.0, 4, 0.1, ''), (90.0, 6, 0.6, ''), (99.0, 9, 1.4, ''), (108.0, 11, 1.8, ''), (117.0, 13, 3.0, ''), (126.0, 15, 3.4, '')]
  17_20240801 (no change of solution seen): [(72.0, 4, -0.1, ''), (81.0, 6, -0.0, ''), (90.0, 8, 0.6, ''), (99.0, 11, 1.3, ''), (108.0, 12, 2.0, ''), (117.0, 9, 2.4, ''), (126.0, 4, 2.6, '')]
  18_20240801 (TTX): [(72.0, 6, 0.4, ''), (81.0, 7, 0.6, ''), (90.0, 8, 1.5, ''), (99.0, 8, 1.6, ''), (108.0, 4, 1.7, 'S'), (117.0, 2, 1.7, 'S')]
  2_20240730 (TTX): [(45.0, 3, -0.5, ''), (54.0, 4, -0.6, ''), (63.0, 5, -0.0, ''), (72.0, 7, 0.4, ''), (90.0, 6, 1.2, ''), (108.0, 1, 1.7, 'S'), (108.0, 2, 1.6, 'S')]
  4_20240730 (no change of solution seen): [(81.0, 0, -0.1, 'S'), (84.60000000000001, 0, 0.1, 'S'), (86.39999999999999, 0, -0.2, ''), (90.0, 2, 0.2, 'S'), (90.0, 1, 0.2, 'S'), (90.0, 0, 0.2, 'S'), (99.0, 5, 0.6, ''), (99.0, 2, 0.3, 'S'), (102.60000000000001, 4, 0.7, 'S'), (108.0, 3, 0.9, 'S'), (117.0, 1, 1.5, 'S'), (120.60000000000001, 1, 1.6, 'S'), (120.60000000000001, 1, 1.4, 'S')]
  5_20240730 (TTX): [(72.0, 3, -0.6, ''), (72.0, 1, -0.5, ''), (90.0, 6, -0.2, ''), (90.0, 3, -0.5, ''), (108.0, 1, 0.5, 'S'), (108.0, 1, 0.4, 'S'), (117.0, 0, 0.7, 'S'), (117.0, 2, 1.1, 'S')]
  5_20240801 (vehicle): [(72.0, 0, -1.0, ''), (108.0, 1, -0.1, 'S'), (126.0, 4, 0.5, ''), (135.0, 6, 0.9, ''), (144.0, 7, 1.4, ''), (153.0, 8, 1.7, ''), (162.0, 9, 2.1, ''), (171.0, 7, 2.4, ''), (180.0, 5, 2.4, 'S')]
  6_20240801 (vehicle): [(54.0, 3, 0.2, ''), (63.0, 7, 0.8, ''), (72.0, 3, 1.1, 'S'), (72.0, 3, 1.3, ''), (81.0, 1, 1.3, 'S')]
  7_20240801 (vehicle
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +117501 $TMPDIR/nb.txt | head -c 29500
```

```
criterion does not give. Within 64 to 224 pixels 10 to 13 of 13 pass, and at least 9 are needed. With the whole outline, second neurons included, 7 of 13 do, which would fail. The files give no polarity, so whether the depolarized pole faces the cathode is not tested. The outcome rests on an assumption (see the differences in the Summary).

##### [131] MD
### Fits of charging and discharging (F8)

##### [132] CODE OUT
      cell      field  volts  cathode dFmax  cathode tau up  cathode amp  cathode tau down  anode dFmax  anode tau up  anode amp  anode tau down
1_20240117  not given   40.0           6.15            0.64         5.48              1.10        -5.32          0.85      -4.56            1.23
1_20240119   vertical   40.0          14.28            0.99        11.48              2.34        -6.89          0.57      -5.51            1.48
1_20240119 horizontal   40.0           3.36            0.71         2.26              0.80        -3.35          0.38      -2.56            1.97
1_20240311   vertical   40.0           7.02            0.30         6.45              1.01       -10.48          0.61      -8.53            0.93
2_20240117  not given   40.0           6.05            0.57         6.13              0.60        -5.93          0.43      -5.50            0.48
2_20240119 horizontal   40.0           5.37            0.83         4.40              2.25        -7.48          1.93      -4.97            1.06
2_20240119   vertical   40.0           4.39            0.35         4.95              2.80        -5.58          2.05      -3.08            0.47
2_20240311   vertical   40.0           4.45            0.59         4.45              2.03        -5.55          0.63      -4.51            0.58
3_20240117  not given   40.0           5.76            0.57         3.59              1.80        -7.73          0.81      -7.82            0.89
3_20240119   vertical   40.0           6.60            0.54         5.73              1.45        -6.20          1.48      -4.33
[... 193 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +147001 $TMPDIR/nb.txt | head -c 29500
```

```
fixed            not_reproduced         59.9      21/34         1.8    5.2 ± 3.4 19.4 ± 6.6
    reading unscaled  a    none      free            not_reproduced         59.9      22/34         1.8    5.1 ± 3.4 16.3 ± 6.1
    reading unscaled  a    none     fixed            not_reproduced         59.9      22/34         1.8    5.1 ± 3.4 16.3 ± 6.1
    reading unscaled  a  1/SEM2      free            not_reproduced         59.9      21/34         1.6    5.2 ± 3.4 19.2 ± 6.6
    reading unscaled  a  1/SEM2     fixed            not_reproduced         59.9      21/34         1.6    5.2 ± 3.4 19.2 ± 6.6
  level off   scaled  b    none      free subtracted not_reproduced          8.7      29/34         1.9    2.1 ± 0.2  2.6 ± 0.5
  level off   scaled  b    none     fixed subtracted not_reproduced          8.7      29/34         1.9    2.1 ± 0.2  2.6 ± 0.5
  level off   scaled  b  1/SEM2      free subtracted not_reproduced          9.9      27/34         2.1    2.3 ± 0.3  2.6 ± 0.5
  level off   scaled  b  1/SEM2     fixed subtracted not_reproduced          9.9      27/34         2.1    2.3 ± 0.3  2.6 ± 0.5
  level off   scaled  a    none      free subtracted not_reproduced          7.0      28/34         1.9    2.3 ± 0.3  2.6 ± 0.4
  level off   scaled  a    none     fixed subtracted not_reproduced          7.0      28/34         1.9    2.3 ± 0.3  2.6 ± 0.4
  level off   scaled  a  1/SEM2      free subtracted not_reproduced          6.8      25/34         2.0    2.3 ± 0.2  2.4 ± 0.4
  level off   scaled  a  1/SEM2     fixed subtracted not_reproduced          6.8      25/34         2.0    2.3 ± 0.2  2.4 ± 0.4
  level off unscaled  b    none      free subtracted not_reproduced         59.9      22/34         1.7    5.3 ± 3.5 16.2 ± 6.1
  level off unscaled  b    none     fixed subtracted not_reproduced         59.9      22/34         1.7    5.3 ± 3.5 16.2 ± 6.1
  level off unscaled  b  1/SEM2      free subtracted not_reproduced         59.9      22/34         1.8    5.1 ± 3.4
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +176501 $TMPDIR/nb.txt
```

```
of the cell oscillated with the carrier in opposite phases, in proportion to the sine wave amplitude.

> During the beat the whole cell gradually depolarized as the sine wave amplitude increased.

> In the cell of Figure 5, the 2-us pulse polarized the depolarized ROI 2 about 30% less than the hyperpolarized ROI 1, while sine wave oscillations in ROI 2 were up to 90% smaller than in ROI 1.

> In a second neuron (Figure S3), polarization in the hyperpolarized ROI 1 was 20% smaller than in ROI 2 with the 2-us pulse and 40% smaller with sine waves, and the antiphasic oscillations did not migrate to a new area.

> Over 16 further ROIs around the cell of Figure 5, strong oscillations were found on one side only, and the relatively large oscillations of ROIs 12 to 14 on the other side were not antiphasic to them, so the small oscillations in ROI 2 probably did not result from a detectable migration of the polarized area.

The files do not say which recordings these two cells are, and hold no ROIs. The measures are shown for the six cells with waves at both rates.

##### [163] CODE OUT
cell                            2_20240523      3_20240523      4_20240523      5_20240523     6_20240523        7_20240523
pulse 2 vs 1 %                         -42             -32             -31              -5            -13               -47
100: r                                0.15             0.2           -0.15            0.34          -0.07              0.23
100: antiphasic at 2 kHz             False           False            True           False          False             False
100: sine 2 vs 1 %                     -24             -14              77              13            270               -93
100: LOESS ROI 1          -0.4 (p=0.00057)   -0.4 (p=0.12)   -0.4 (p=0.25)    -0.2 (p=0.1)  +0.0 (p=0.97)  +1.4 (p=0.00011)
100: LOESS ROI 2             -0.8 (p=0.06)   -0.4 (p=0.13)   -0.0 (p=0.98)  -0.5 (p=0.018)  +0.3 (p=0.54)   +1.0 (p=0.0016)
[... 251 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "semenov-2025-06.yaml",
 "offset": 1176
}
```

```
1176	- kind: data_missing
1177	  statement: The files hold no 250-ms sine-wave session in the low-conductivity sodium gluconate solution,
1178	    so the experiments of the paper's Figures 3A and 3B are missing. Carriers between 2 and 20 kHz were
1179	    recorded in one neuron only. They may be among the recordings that 001034 should hold.
1180	  severity: major
1181	  datasets:
1182	  - '001032'
1183	  - '001033'
1184	  - '001035'
1185	  notebook: reproduce_semenov_2025.ipynb
1186	  output: finding-no-250-ms-sessions-in-gluconate
1187	- kind: data_missing
1188	  statement: The dataset holds three neurons recorded with Di-8-ANEPPS. The paper reports eight.
1189	  severity: major
1190	  datasets:
1191	  - '001272'
1192	  notebook: reproduce_semenov_2025.ipynb
1193	  output: claim:figs1-eight-neurons
1194	- kind: metadata_insufficient
1195	  statement: The change to the vehicle solution is not marked. Sessions of the control neurons have the
[... 527 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "semenov-2025.yaml",
 "limit": 420
}
```

```
1	# Claims for Semenov, Kim, Silkuniene & Pakhomov (2025), "Excitation and polarization of isolated
2	# neurons by high-frequency sine waves for temporal interference stimulation", Cell Reports Physical
3	# Science 6, 102660, doi:10.1016/j.xcrp.2025.102660, tested on DANDI:001030 to 001035, 001048 and
4	# 001271 to 001274.
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
6	# protocol as stated in docs/protocol.md (pilot-20). It replaces five files, one per dataset, read on
7	# 2026-10-22 (claims/semenov-2025/). Their ids are kept where the finding is the same; where those
8	# files used several ids for one finding, one of them was kept. The attempts, questions and
9	# transcripts made on those files were not read.
10	#
11	# TEXT READ. The NIH author manuscript (NIHMS2098259, PMC12320893) as served by Europe PMC, with main
12	# text, figure legends and Methods, and the supplement (Figures S1 to S4 and Table S1), all in
13	# paper/10.1016-j.xcrp.2025.102660.txt. The version of record was not read. The pages of Figures S1 to
14	# S4 were looked at in the supplement PDF. There is no PDF of the main text, so the images of Figures 1
15	# to 6 were not seen, and values given only in them are not used (the bars and n of Figure 2D, the
16	# points of Figure 3B, the group means of Figures 4D and 4E, the ROI positions of Figure 5E). The text
17	# has no paragraph breaks, so sources name the section and the figure, and the place where needed.
18	#
19	# CODE. The paper says "This paper does not report original code" and links none, so nothing below is
20	# settled by code. Software named in it are Fiji ImageJ 1.53C or MetaMorph 7.7 (emission), Grapher 16
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "semenov-2025.yaml",
 "offset": 420
}
```

```
420	    unit: V/cm
421	  criterion: From the mean 2-kHz 1-AP thresholds of fig3b-low-conductivity-halves-threshold. The paper
422	    does not name its extrapolation. "This trend" is a halving of the threshold for a halving of
423	    conductivity, which is proportionality, and with the paper's own 57.7 V/cm it gives 57.7 x 2/16.4 =
424	    7.0 V/cm. The value is therefore the NaCl mean times 2/16.4. Reproduced when it is within
425	    tolerance. A straight line through the two solutions' means, and the NaGlu mean times 2/8.4, are
426	    shown as variants.
427	- id: fig3-not-heating
428	  statement: Excitation by pure sine waves was not caused by heating. The calculated adiabatic rise was
429	    2.5 C after 250 ms at 63 V/cm in NaCl solution and at most 1.24 C for the same stimulus in the
430	    low-conductivity solution, where it evoked sustained firing like that at 81 V/cm in NaCl (4.1 C).
431	  source: Results, Decreased extracellular conductivity lowers excitation thresholds; Figure 3A
432	  quote: the maximum theoretical temperature rise (assuming no heat dissipation 43 ) was 2.5°C after 250
433	    ms of near-threshold stimulation at 2 kHz, 63 V/cm, in the NaCl-based solution ... The same
434	    stimulation in the low-conductance solution elicited sustained neuron firing while the
435	    temperature rise would not exceed 1.24°C. This sustained firing response was similar to the effect
436	    of 81 V/cm in the NaCl solution, which would heat by 4.1°C in the adiabatic conditions. These
437	    observations prove that excitation by pure sine waves was not caused by heating
438	  datasets: ['001032', '001033', '001034', '001035']
439	  expected:
[... 587 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I - <<'E'
import yaml,json,re,collections
a=yaml.safe_load(open('semenov-2025-06.yaml'));c=yaml.safe_load(open('semenov-2025.yaml'))
cl=c['claims'] if 'claims' in c else c
print(len(cl),collections.Counter(o['outcome'] for o in a['outcomes']),len(a['findings']))
print([x.get('id') for x in cl]==[o['claim'] for o in a['outcomes']] , set(x.get('id') for x in cl)^set(o['claim'] for o in a['outcomes']))
nb=json.load(open('reproduce_semenov_2025.ipynb'))
for i,cc in enumerate(nb['cells']):
    print(i,cc['cell_type'][0],cc.get('id'),cc.get('metadata',{}).get('tags'),cc.get('execution_count'),''.join(cc['source'])[:40].replace('\n',' ')) if (cc.get('metadata') or cc['cell_type']=='code') else None
# conclusion text vs notes
md='\n'.join(''.join(x['source']) for x in nb['cells'] if x['cell_type']=='markdown')
n=lambda s:re.sub(r'\s+',' ',s)
for o in a['outcomes']:
    if n(o['notes'])[:5000].strip() not in n(md): print('NOTE DIFF',o['claim'])
E
```

```
44 Counter({'not_reproduced': 15, 'reproduced': 11, 'partially_reproduced': 10, 'blocked': 8}) 29
True set()
3 c cell-003 None 1 import collections import re import time
4 c cell-004 ['sanity'] 2 table = pd.DataFrame([{**{k: s[k] for k 
6 c cell-006 ['sanity'] 3 # Timing of the stimulus. Strong unmodul
8 c cell-008 ['sanity'] 4 # How often the AP rule fires where no A
10 c cell-010 ['finding-duplicate-dataset'] 5 import membrane as M a, b = ([s for s in
12 c cell-012 ['finding-neuron-labels'] 6 import numpy as np def alike(p, q, shift
14 c cell-014 ['finding-unlit-and-first-frames'] 7 fast = [s for s in sessions if s["ds"] !
16 c cell-016 ['finding-voltage-scale'] 8 for d in ("001030", "001032", "001271", 
18 c cell-018 None 9 sine = [s for s in sessions if s["ds"] i
19 c cell-019 None 10 fig, axes = plt.subplots(1, 4, figsize=(
21 c cell-021 ['claim:ap-amplitude-duration'] 11 def change_time(rows):     """001271: wh
24 c cell-024 ['claim:fig1-pure-sine-excites-all'] 12 def test(**reading):     rows = [r for r
27 c cell-027 ['claim:fig1-onset-delay'] 13 def test(**reading):     rows = [r for r
30 c cell-030 ['claim:fig1-max-rate-ceiling'] 14 def ceilings(rows):     """Per neuron an
33 c cell-033 ['claim:fig1-more-and-longer-aps'] 15 def test(**reading):     rows = [r for r
36 c cell-036 ['claim:fig1-excitation-block'] 16 def test(**reading):     rows = [r for r
39 c cell-039 None 17 def thresholds(rows, bracketed):     """
41 c cell-041 ['claim:fig1-20khz-needs-twice-the-field'] 18 def test(t):     ratios, ps, out = [], [
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 50000 $TMPDIR/src.txt | tail -c 50000 | grep -n "" | sed -n '1,40p' >/dev/null; cat membrane.py
```

```
"""Loading and measures for Semenov et al. (2025), DANDI:001030 to 001035, 001048 and 001271 to 001274.

Where each parameter comes from. "F1 to F9" and "O1 to O12" are the items of the header of
claims/semenov-2025.yaml, which cite the paper. Anything else is marked in the docstrings as taken
from a passage of the paper, as an assumption, or as a standard choice.

Files are streamed: the small ones (under 4 MB) are fetched whole into memory, the strobe movies
(about 50 to 180 MB) are read by remfile and h5py, one per process, and reduced to a small image
and a few traces before the next is read. Nothing is written to disk.
"""
import datetime
import hashlib
import io
import re
import time
from concurrent.futures import ProcessPoolExecutor

import h5py
import numpy as np
import remfile
[... 568 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/f.py <<'E'
import json,base64,sys
nb=json.load(open('reproduce_semenov_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    for j,o in enumerate(c.get('outputs',[])):
        d=o.get('data',{})
        if 'image/png' in d:
            open(f'{sys.argv[1]}/c{i}_{j}.png','wb').write(base64.b64decode(''.join(d['image/png']))); print(i,j)
E
python3 -I $TMPDIR/f.py $TMPDIR
python3 -I - <<'E'
import json
nb=json.load(open('reproduce_semenov_2025.ipynb'))
for i in (12,41,84,87,90,98,101,119,176): print('#####',i); print(''.join(nb['cells'][i]['source']))
E
```

```
8 1
19 0
30 1
39 1
53 1
61 2
119 1
125 1
127 0
132 1
157 1
163 1
164 0
##### 12
import numpy as np
def alike(p, q, shift=2):
    """Highest correlation of two mean images over shifts of up to 2 pixels."""
    best = -1
    for dy, dx in product(range(-shift, shift + 1), repeat=2):
        x = p[max(0, dy):16 + min(0, dy), max(0, dx):16 + min(0, dx)]
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I - <<'E'
import yaml,re,json
a=yaml.safe_load(open('semenov-2025-06.yaml'))
nb=json.load(open('reproduce_semenov_2025.ipynb'))
s=''.join(nb['cells'][177]['source']);r=open('README.md').read()
for o in a['outcomes']:
    lab=o['outcome'].replace('_',' ').capitalize()+(f" ({o['blocked_by']})" if 'blocked_by' in o else '')
    row=f"| `{o['claim']}` | {lab} | {'yes' if o.get('assumed') else ''} |"
    n=lambda t:t.replace('|  |','||').replace(' ','')
    for nm,t in (('sum',s),('readme',r)):
        if n(row) not in n(t): print(nm,row)
tags={t for c in nb['cells'] for t in c['metadata'].get('tags',[])}
for i,f in enumerate(a['findings'],1): print(i,f.get('severity'),f['kind'],f.get('output'),f.get('output') in tags,f.get('versions'),f.get('fixed_in'))
for o in a['outcomes']:
    if o['output'] not in tags: print('no tag',o['claim'])
E
grep -n -i -o ".\{200\}debris.\{300\}" paper/*.txt | head -5
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c119_1.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent**

**Counts from the files.** The claims file has 44 claims, and the attempt record has an outcome for each: 11 reproduced, 10 partially reproduced, 15 not reproduced, 8 blocked. The README and Summary tables match the record row by row, and the notes match the notebook's conclusions word for word. Cell indices are those of this notebook, counted from 0.

## 1. Outcomes and assumptions

**I agree with all 44 stated outcomes.** This includes `fig3-extrapolated-threshold`, now tested and not reproduced (11.4 and 9.2 V/cm against 7 ± 0.7, cell 68). I found no misreading of the paper in the claims file that changes an outcome.

**The assumptions marked `assumed: true` are stated and reasonable.** They are:
- the 1-ms running mean for finding action potentials (APs)
- O3 (b), O4 (b) and O7 (b)
- stated volts taken as delivered
- the camera level left in F
- the centroid within 128 pixels
- the last long pause read as the vehicle change
- AP height over SD as the noise measure

Using the whole 16 × 16 frame departs from the claims file's best-supported O1 (a). It is now declared as a departure and is justified by cell 8.

**One flag is missing.** `fig4-full-charge-within-3us` should be `assumed: true`. Its criterion gives "partially reproduced" if reading (b), the mean of the elongated parallel group, holds. Cell 143 says (b) "cannot be tested". "Not reproduced" therefore rests on adopting reading (a). The note mentions (b), but the flag does not reflect it.

## 2. Sentences against the printed outputs

Nearly all the numbers match. These sentences are not supported, or say more than the outputs do:

1. **README:** "The notebook's summary lists each outcome that hangs on one choice." It does not. The table in cell 177 leaves out:
   - `figs1-effects-same-as-fluovolt`, which becomes reproduced under O4 (a), because `figs1-culminates` does (cells 84 and 90).
   - `figs1-noisier-than-fluovolt`, which is not reproduced under the criterion's own reading (b), the SD alone, in every row (cell 87).
   - `figs1-near-threshold-delayed-aps`, which fails with the Otsu outline and O3 (a), and with single frames (cell 78).
   - `figs2-ttx-abolishes-aps`, which is partial with the Otsu outline and with single frames (cell 104).
   - `figs2-depolarization-reversible`, which is reproduced with single frames, on 4 sessions (cell 101).

2. **Cell 176** prints `readings_agree True` for `figs1-noisier-than-fluovolt`. The code judges only reading (a), and reading (b) disagrees, as the claim's own deviations say.

3. **README:** "with it subtracted, the claims on Figures 6B and 6C would be reproduced". This holds only for the adopted ROI, scaling and regression.
   - With the level subtracted, 6B is reproduced in 1 of 4 readings (cell 151) and 6C in 3 of 24, which differ only in LOESS span (cell 154).
   - The 6B conclusion (cell 152) says this. The 6C conclusion (cell 155) does not. It also omits that 21 of 24 readings give "not reproduced" with or without the level.

4. **Cell 135 and the note of `fig4-pooled-time-constants`:** "standard errors two to three times the paper's". This is wrong for one of the four. Charging at the cathode pole has an SEM of 0.04 against the paper's 0.08, which is half (cell 134).

5. **README, "Checks that passed":** "The reference region of the strobe recordings does not react to the pulse."
   - The check is largely circular. `make_rois` selects the reference tiles because their RATIO, taken from the same images, is within 1% of the field's median.
   - The more independent check, during sine waves, shows a small reaction of −1.5 ± 0.6% per kV/cm (cell 119). The Summary gives it and the README does not.

6. **README, "Checks that failed":** "The files give no delivered amplitudes". This is too broad. The text of 001273 gives measured amplitudes, 25 V for 40 V and 62 V for 80 V (cell 16).

7. **Cell 15:** "All also say that the amplitude delivered was smaller". The excerpt printed for 001030 has no such statement, and 001271 and 001272 say only that it "may be smaller" (cell 16). The deviations of the 001272 claims repeat the stronger wording.

8. **Cell 138:** "The maximum change (p = 0.18) … do not differ". This is true for the 17 experiments. With all 22 sets dFmax also differs (p = 0.017, cell 137), which the conclusion does not say. The outcome is unaffected.

9. **Cell 147:** "the charging time constants differ by at most 1.4-fold". This is correct but selective. Discharging differs by up to 2.0-fold (1.13 against 0.56 us, cell 146), and the criterion also has a reading that uses discharging.

**Round-1 reasons.** The record states them faithfully, in my words or close condensations. The one disagreement, on `fig3-extrapolated-threshold`, is recorded as `agrees: false`. My wrong count of 16/18 is kept and corrected to 15/17, which cell 175 supports.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 stated volts | Resolved. The threshold claims are conditional on them, with the shares needed (cells 41, 50, 68, 160). |
| B2 extrapolated threshold | Resolved. |
| B3 camera level | Resolved in the analysis, since every reading is run both ways. The wording in item 3 above remains. |
| B4 tiny groups | Resolved by disclosure. |
| B5 fragile outcomes | Partly resolved. The table is incomplete (items 1 and 2). |
| B6 centroid and polarity | Resolved (10 to 13 of 13 for limits of 64 to 224 pixels, cell 129). |
| B7 whole frame | Resolved, declared as a departure. |
| B8 22 sets, 40 V only | Resolved. No Figure 4 outcome changes. |
| B9 cell C8 | Resolved. The images and measures are shown, and the block stands. |
| B10 bleaching correction | Resolved (11/14, 79%, cell 101). |
| B11 O4 fallback | Resolved (59 of 623 sessions; it decides one, cell 36). |
| B12 vehicle change | Resolved (4/6 under both variants, cell 110). |
| B13 fit limit, B14 labelling | Resolved. |
| Section C: original neuron names | Resolved. No outcome changes (cell 175). |
| Section C: reference region | Only partly resolved (item 5). |

**What remains that bears on a conclusion:**
- the missing rows in the fragile-outcomes table, and the `readings_agree` entry for `figs1-noisier-than-fluovolt`
- the 6C conclusion and the README line on 6B and 6C, which should say how few readings pass
- the `assumed` flag on `fig4-full-charge-within-3us`

None of these changes an outcome. The delivered field, the camera-level treatment and the identity of C7 and C8 cannot be settled from the files.

## 4. Findings rated `critical`

Two findings are rated `critical`. Neither gives `versions` or `fixed_in`, so there is no version claim to check.

**Finding 1 (001034 is a copy of 001032).**
- **Shown:** yes, in the cell it names (`finding-duplicate-dataset`, cell 10). All 178 of 178 recordings have identical pixel values, start times and stimuli, and only the subject names differ. Cell 4 shows the 14 subjects.
- **Not shown by that cell:** that the real part 3 is "not in the archive". The cell shows only that 001034 does not hold it.
- **Rating:** `critical` is right. Pooling the parts counts 14 neurons twice, and nothing in the files says so.

**Finding 2 (sessions filed under the wrong subject).**
- **Shown for 13_1 and 14_1:** yes, in the cell it names (`finding-neuron-labels`, cell 12).
  - The first 14_1 session (23:33) matches the nine later 13_1 sessions at 0.99.
  - It matches the earlier 13_1 sessions at 0.49 to 0.50 and the later 14_1 sessions at 0.47.
- **Weaker for 5_1:** the evidence is one correlation of 0.42, with no matching cell elsewhere and no image printed. The same cell gives 0.49 for 12_4 of 001035, whose label the notebook keeps "by its brightness and framing" (cell 11). The 5_1 part should be worded as probable, or its images shown.
- **001034 affected too:** this follows from cell 10, not cell 12.
- **Rating:** `critical` is right for 13_1 and 14_1, as data are filed under the wrong subject with nothing to show it. In this analysis the effect is small, since no outcome tested in cell 175 changes with the original names.

I would not raise any other finding to `critical`.

## End of run

22 turns, 3 minutes, $2.36 at API prices, result: success.
