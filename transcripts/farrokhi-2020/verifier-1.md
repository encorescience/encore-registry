# farrokhi-2020 · verifier-1 · run 51117001938

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./\.' | xargs ls -la; ls docs docs/archives 2>/dev/null; for f in *.yaml *.yml *.json; do [ -f $f ] && echo "== $f" && cat $f; done; for f in *.py; do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (87.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/b4252598-687b-48dc-8fa6-dd248f25603e/tool-results/b62qaud2j.txt

Preview (first 2KB):
-rw-r--r-- 1 runner runner   15291 Dec 22 17:12 ./decode.py
-rw-r--r-- 1 runner runner   55823 Dec 22 17:12 ./farrokhi-2020.yaml
-rw-r--r-- 1 runner runner    3450 Dec 22 17:12 ./judge.py
-rw-r--r-- 1 runner runner   14151 Dec 22 17:12 ./mc1.py
-rw-r--r-- 1 runner runner 3983518 Dec 22 17:22 ./paper/10.1088-1741-2552-ab848b.pdf
-rw-r--r-- 1 runner runner   71864 Dec 22 17:22 ./paper/10.1088-1741-2552-ab848b.txt
-rw-r--r-- 1 runner runner    5519 Dec 22 17:22 ./paper/mc-1.data-description.txt
-rw-r--r-- 1 runner runner 1918419 Dec 22 17:12 ./reproduce_farrokhi_2020.ipynb
== farrokhi-2020.yaml
# Claims for Farrokhi & Erfanian (2020), J. Neural Eng. 17 026042, on CRCNS mc-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md. The dataset's data and files were not looked at; its
# published description was read only to know which experiments it holds.
#
# TEXT READ. The full text under paper/ (main text, Methods, all 15 figures). Its header calls it the
# version of record, but every page is stamped "AUTHOR SUBMITTED MANUSCRIPT - JNE-103206.R2", so it is
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 farrokhi-2020.yaml
```

```
# Claims for Farrokhi & Erfanian (2020), J. Neural Eng. 17 026042, on CRCNS mc-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md. The dataset's data and files were not looked at; its
# published description was read only to know which experiments it holds.
#
# TEXT READ. The full text under paper/ (main text, Methods, all 15 figures). Its header calls it the
# version of record, but every page is stamped "AUTHOR SUBMITTED MANUSCRIPT - JNE-103206.R2", so it is
# the revised manuscript and page numbers below are its own. The paper cites no supplement and links no
# code ("customized algorithms written in MATLAB", Results, paragraph 2). Figures 1 to 15 were
# read from the PDF where the text loses their content.
#
# DATA THE PAPER USED (sections 2.1 to 2.3). One adult male rhesus macaque. A 64-channel subdural ECoG
# array over the RIGHT hemisphere, primary motor to frontal cortex, sampled at 1 kHz. Wrist position
# (X backward-forward, Y right-left, Z down-up) by motion capture at 50 Hz, z-scored within each session.
# Food retrieval from an experimenter at random locations, no cues.
#   ipsilateral     right hand, 10 sessions of 15 min; first 10 min training, last 5 min testing
#   contralateral   left hand, 10 sessions of 15 min; first 10 min training, last 5 min testing
#   bilateral       hands alternate every 2 min, 6 sessions of 12 min; first 8 min training, last 4 testing
#
# COMMON METHOD, cited in the criteria as D1 to D8. All from the paper.
[... 277 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 farrokhi-2020.yaml | head -c 32000 | head -c 29000
```

```
d contralateral movements, paragraph 1; Figure 9(a)
  quote: the correlation coefficients enhanced by 0.19, 0.19, and 0.20 in X ... and the NRMS decoding errors
    by 0.02, 0.03, and 0.03
  expected:
  - {quantity: "r gain over PLSR, X", value: 0.19, tolerance: 0.019}
  - {quantity: "r gain over PLSR, Y", value: 0.19, tolerance: 0.019}
  - {quantity: "r gain over PLSR, Z", value: 0.20, tolerance: 0.02}
  - {quantity: "NRMS reduction from PLSR, X", value: 0.02, tolerance: 0.01}
  - {quantity: "NRMS reduction from PLSR, Y", value: 0.03, tolerance: 0.01}
  - {quantity: "NRMS reduction from PLSR, Z", value: 0.03, tolerance: 0.01}
  - {quantity: "state-based r, X", value: 0.71, tolerance: 0.071}
  - {quantity: "state-based r, Y", value: 0.72, tolerance: 0.072}
  - {quantity: "state-based r, Z", value: 0.75, tolerance: 0.075}
  - {quantity: "PLSR r, X", value: 0.52, tolerance: 0.052}
  - {quantity: "PLSR r, Y", value: 0.53, tolerance: 0.053}
  - {quantity: "PLSR r, Z", value: 0.55, tolerance: 0.055}
  - {quantity: "state-based NRMS, X", value: 0.10, tolerance: 0.01}
  - {quantity: "state-based NRMS, Y", value: 0.12, tolerance: 0.012}
  - {quantity: "state-based NRMS, Z", value: 0.12, tolerance: 0.012}
  - {quantity: "PLSR NRMS, X", value: 0.12, tolerance: 0.012}
[... 409 more lines not kept]
```

**Agent calls Bash**

```bash
cat mc1.py; cat judge.py
```

```
"""Streaming and low-level features for CRCNS mc-1 (Farrokhi and Erfanian 2020).

The data set is one tar.gz in the public bucket crcnsarchive. `stream_sessions` reads it once, as a
stream, holding one session in memory at a time and writing nothing to disk. `band_power` reduces each
session to the paper's low-level features.

Where the parameters come from (paper section numbers; D and O codes are those of the claims file):
- common average reference (2.3); AR model of order 20 by the modified covariance method, 1 s interval,
  100 ms step, seven bands, mean power, log (2.4.1; D1).
- the paper does not say at which frequencies the AR spectrum is averaged. Mains interference at 50 Hz, on the
  border of gamma1 and gamma2, makes peaks far narrower than any usual spacing, so a grid misjudges them. The base
  (`lp`) is the mean of the AR spectrum over the band itself: a sum over 40 midpoints after every sharp peak is
  subtracted as a Lorentzian, plus the Lorentzians' exact integrals. The notebook checks it against 20000
  points. The mean over 40 equally spaced points per band (`lp40`) is kept as another reading.
- the lower edge of delta is the Methods' 0.3 Hz (D1).
"""
import hashlib
import io
import queue
import tarfile
[... 384 more lines not kept]
```

**Agent calls Bash**

```bash
cat decode.py; cat paper/mc-1.data-description.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c 3500 farrokhi-2020.yaml; python3 - <<'E'
import json,os
nb=json.load(open('reproduce_farrokhi_2020.ipynb'))
f=open('nb.txt','w')
n=0
os.makedirs('figs',exist_ok=True)
import base64
for i,c in enumerate(nb['cells']):
    f.write(f"\n##### [{i}] {c['cell_type']} ec={c.get('execution_count')}\n"+''.join(c['source'])+'\n')
    for o in c.get('outputs',[]):
        if 'text' in o: f.write('--out--\n'+''.join(o['text']))
        d=o.get('data',{})
        if 'text/plain' in d: f.write('--out plain--\n'+''.join(d['text/plain'])+'\n')
        if 'image/png' in d:
            open(f'figs/c{i}_{n}.png','wb').write(base64.b64decode(d['image/png']));f.write(f'<img c{i}_{n}>\n');n+=1
        if o['output_type']=='error': f.write('ERR '+str(o['evalue']))
f.close()
E
wc nb.txt; ls figs; python3 -c "import numpy,scipy,numba,sklearn;print('ok')"
```

```
Exit code 1
hand pairs differs; not reproduced when more do. The
    sizes of the differences are given either way, and the notes say whether p exceeds 0.5.
checks:
- date: 2026-12-22
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, TEXT READ and D8. The MATLAB sentence and the statistical tests were cited to Results, paragraph 1; they are in paragraph 2 (page 12).
  - Header, inconsistencies. Added the differing p bounds for LDA+PLS against PLS and PCA (Abstract, 3.5.2, 4.2) and for the bilateral comparison of methods (3.5.2, 4.1), and the difference between 3.1 and 4.4 on which information maps differ.
  - fig4-informative-sites-low-bands, statement. "Highest" said more than the paper's "more informative regions", and more than the criterion tests; now "higher than elsewhere".
  - fig4-ipsi-contra-maps-differ, criterion and source. It said the paper does not call the delta and beta maps different, but Discussion 4.4 says the informative sites in delta, theta-alpha, beta and gamma1 differ for different states of movement. That sentence is removed, the contrast with delta and beta is kept as the reading of 3.1, and a contrast with gamma2, gamma3 and hfECoG is added as the reading of 4.4.
  - fig6-lda-separates-states, criterion. Whether the low-level features are normalised was not named as open; the points of Figure 6(a) are not centred on zero as z-scored features would be. Both readings are named.
  - fig7-erd-theta-alpha-beta, fig7-weak-ers-delta, fig7-ers-gamma-after-movement, criteria. The deciding test was a signed-rank test, which the paper never names; it is now the rank-sum test of Results, paragraph 2, with the signed-rank test as a variant.
  - fig7-erd-theta-alpha-beta, fig7-ers-gamma-after-movement, criteria. "Strong" is in the statements but was not addressed; the criteria now say where sizes are compared, and that the paper gives no measure.
  - fig8-contra-better-high-bands, criterion. The p < 0.001 is printed once, after 
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,420p nb.txt | cut -c1-600 | head -c 29000
```

```
##### [0] markdown ec=None
# Reproducing Farrokhi and Erfanian (2020) from CRCNS mc-1

Paper. Farrokhi B, Erfanian A (2020). A state-based probabilistic method for decoding hand position during movement from ECoG signals in non-human primate. *Journal of Neural Engineering* 17, 026042. [doi:10.1088/1741-2552/ab848b](https://doi.org/10.1088/1741-2552/ab848b).

Text the claims were written from. The full text in the registry. Its header calls it the version of record, but its pages are stamped as the revised manuscript, JNE-103206.R2.

Dataset. CRCNS mc-1, [doi:10.6080/K0FN14DZ](https://doi.org/10.6080/K0FN14DZ), version `unversioned`. The paper cites no version, and CRCNS publishes one set of files without a version number. The archive's MD5 sum of `data.tar.gz`, printed below from its `checksums.md5`, says which files these are (67c01682ae5f67077783f105d59dee54). The description in the archive is version 0.6 of Dec 30, 2022.

What it holds. 64-channel ECoG at 1 kHz and wrist positions at 50 Hz of one macaque, in 10 ipsilateral, 10 contralateral and 6 bilateral sessions, which are the sessions of the paper. No outside data are used.

What the paper leaves open. It links no code. The claims file lists eight open details, O1 to O8. Each is run under every reading, varied one at a time from a base reading, the first the claims file lists. The outcome is the one all readings give. Where they differ it is that of the base reading and rests on an assumption. The assumptions and their reasons:

- O1, movement labels. A sample is movement while the hand's height is more than 0.5 session SD above its median, that is from leaving the rest position to returning to it. The paper gives no rule. Its Figure 2 treats Resting as a phase of its own and the dashed lines of Figure 7 enclose whole excursions. Heights of 0.25 and 1 SD and a speed rule at 0.5, 1 and 2 SD per s are run as well.
- O2, interval. The 1 s interval ends at the sampling time, as a decoder that runs while data arr
[... 331 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-600 nb.txt | tail -c +29001 | head -c 29500
```

```
Bilateral        6.0  12.58  16.16  17.07
Contralateral   10.0  15.12  15.43  15.58
Ipsilateral     10.0  15.34  15.48  17.23 
described: 15 min unilateral, 12 min bilateral
bilateral: {'2018-07-12_(S1)': 17.07, '2018-07-19_(S2)': 16.31, '2018-07-26_(S3)': 16.2, '2018-08-14_(S4)': 16.11, '2018-09-27_(S5)': 12.77, '2018-10-04_(S6)': 12.58}

##### [14] code ec=9
# share of samples with a channel at the limit of the recorder (+-3413 in the file's units), and the channels that reach it
for k, d in D.items():
    if d["clip"] > 0.001: print(k, "%.1f%% of samples; channels clipped in more than 0.1%% of samples: %d, worst channel %d in %.1f%%" % (100 * d["clip"], (d["clip_ch"] > .001).sum(), d["clip_ch"].argmax() + 1, 100 * d["clip_ch"].max()))
print("sessions with less than 0.1%:", sum(d["clip"] <= 0.001 for d in D.values()), "of", len(D))
--out--
('Ipsilateral', '2018-04-29_(S2)') 1.9% of samples; channels clipped in more than 0.1% of samples: 7, worst channel 30 in 0.8%
('Ipsilateral', '2018-05-03_(S3)') 0.2% of samples; channels clipped in more than 0.1% of samples: 1, worst channel 7 in 0.2%
('Ipsilateral', '2018-05-03_(S4)') 3.5% of samples; channels clipped in more than 0.1% of samples: 6, worst channel 7 in 3.3%
('Ipsilateral', '2018-05-03_(S5)') 7.5% of samples; channels clipped in more than 0.1% of samples: 64, worst channel 7 in 7.1%
('Ipsilateral', '2018-05-06_(S6)') 5.6% of samples; channels clipped in more than 0.1% of samples: 13, worst channel 7 in 4.1%
('Ipsilateral', '2018-05-10_(S7)') 10.4% of samples; channels clipped in more than 0.1% of samples: 14, worst channel 7 in 9.2%
('Ipsilateral', '2018-05-10_(S8)') 13.3% of samples; channels clipped in more than 0.1% of samples: 13, worst channel 7 in 11.6%
sessions with less than 0.1%: 19 of 26
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-600 nb.txt | tail -c +58501 | head -c 29500
```

```
movements are different

Results, 3.1 Spatial mutual information analysis, paragraph 1; Figure 4; Discussion, 4.4. Claim: The spatial distributions of mutual information in the theta-alpha and gamma1 bands differ between ipsilateral and contralateral movements.

##### [31] code ec=19
def differ(res, u, t):
    A, B = res["Ipsilateral"], res["Contralateral"]
    r = np.array([np.corrcoef(A[:, b], B[:, b])[0, 1] for b in range(7)]); l = np.abs(A - B).mean(0) / ((A + B) / 2).mean(0)
    x = -r if t == "shape" else l; ref = [0, 2] if u == "delta, beta" else [4, 5, 6]; n = sum(x[b] > x[ref].max() for b in (1, 3))
    return [NOT, PART, FULL][n], f"map correlation {r.round(2)}, level difference {l.round(2)}"
O["fig4-ipsi-contra-maps-differ"] = verdict("fig4-ipsi-contra-maps-differ", differ, MI, [(u, t) for u in ("delta, beta", "high bands") for t in ("shape", "level")])
--out--
base | unit delta, beta, test shape partially_reproduced  map correlation [0.83 0.91 0.92 0.46 0.46 0.46 0.25], level difference [0.3  0.19 0.19 0.2  0.19 0.2  0.11]
base | unit delta, beta, test level not_reproduced        map correlation [0.83 0.91 0.92 0.46 0.46 0.46 0.25], level difference [0.3  0.19 0.19 0.2  0.19 0.2  0.11]
base | unit high bands, test shape not_reproduced        map correlation [0.83 0.91 0.92 0.46 0.46 0.46 0.25], level difference [0.3  0.19 0.19 0.2  0.19 0.2  0.11]
base | unit high bands, test level not_reproduced        map correlation [0.83 0.91 0.92 0.46 0.46 0.46 0.25], level difference [0.3  0.19 0.19 0.2  0.19 0.2  0.11]
8 bins                             partially_reproduced  map correlation [0.83 0.9  0.92 0.56 0.48 0.38 0.6 ], level difference [0.49 0.21 0.24 0.24 0.23 0.19 0.18]
32 bins                            partially_reproduced  map correlation [0.84 0.92 0.92 0.33 0.42 0.47 0.1 ], level difference [0.17 0.13 0.15 0.2  0.14 0.18 0.12]
O8b nearest neighbours             partially_reproduced  map correlation [0.79 0.91 0.93 0.24 0.33 0.59 0.1 ], level differ
[... 253 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-600 nb.txt | tail -c +88001 | head -c 29500
```

```
8  0.03  0.15  0.06] p [0.7 0.9 0.3 0.8], delta +0.17
AR spectrum on 40 points, 0-6 s    not_reproduced        0/8; Ipsil gamma1..hf [-0.02  0.05  0.22  0.09] p [0.7  0.8  0.08 0.4 ], delta +0.25; Contr gamma1..hf [-0.14 -0.04  0.15  0.04] p [0.3 0.4 0.4 0.8], delta +0.14
==> fig7-ers-gamma-after-movement: not_reproduced
sessions with a rise (base), gamma1 to hfECoG: {'Ipsil': array([3, 2, 7, 6]), 'Contr': array([3, 3, 6, 4])}
--out--
Ipsilateral movements followed by 15 s of rest: 295 in 10 sessions; gamma3 minus idle at -1, 1, 2, 3, 5, 8, 12 s: [-0.63, 0.02, 0.28, 0.39, 0.35, 0.29, 0.08] hfECoG: [-0.32, -0.08, 0.16, 0.26, 0.2, 0.19, 0.1]
Contralateral movements followed by 15 s of rest: 143 in 10 sessions; gamma3 minus idle at -1, 1, 2, 3, 5, 8, 12 s: [-0.34, 0.5, 0.62, 0.57, 0.5, 0.45, 0.24] hfECoG: [-0.44, 0.47, 0.57, 0.52, 0.46, 0.52, 0.3]
--out plain--
<Figure size 1300x360 with 2 Axes>
<img c47_4>
--out--
variant, 0-3 s after movement minus during movement, gamma1 to hfECoG: {'Ipsil': [0.1, 0.39, 0.63, 0.32], 'Contr': [0.5, 0.37, 0.57, 0.67]} p: {'Ipsil': [0.9, 0.02, 0.002, 0.07], 'Contr': [0.0004, 0.004, 0.0005, 0.0002]}
sessions drawn in Figure 7, after minus idle, gamma1 to hfECoG: {'ipsilateral S3': array([-0.11, -0.09,  0.29,  0.14]), 'contralateral S10': array([0.29, 0.61, 0.57, 0.42])}

##### [48] markdown ec=None
## Decoding from single bands (Figure 8)
The state-based decoder on the 64 features of one band at a time (section 4.5).

##### [49] code ec=28
def bt(res, p): return np.array([table(res[b], "state", paradigm=p) for b in range(7)])     # bands x sessions x directions
[... 217 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-600 nb.txt | tail -c +117501 | head -c 29500
```

**Agent calls Bash**

```bash
cut -c1-600 nb.txt | tail -c +147001 | head -c 29500
```

```
p< 0.05) during unilateral movements

Discussion, 4.1 Decoding, paragraph 2; Figure 12, bottom. Claim: The state-based method decodes significantly better than PLSR and Kalman filtering during unilateral movements.

##### [82] code ec=43
def nimp(res, u, t):
    n, txt = 0, []
    for p in ("Ipsilateral", "Contralateral"):
        v = [table(res, m, "NRMS", paradigm=p) for m in ("state", "kalman", "plsr")]
        for m, x, pv in zip(("Kalman", "PLSR"), v[1:], pvals(v, u, t)): g = x.mean() - v[0].mean(); n += g > 0 and pv < .05; txt.append(f"{p[:5]} {m} -{g:.3f} (p={pv:.2g})")
    return (FULL if n == 4 else PART if n >= 2 else NOT), f"{n}/4; reduction: " + ", ".join(txt)
c = "fig12-unilateral-nrms-improvement"; O[c] = verdict(c, nimp, runs(c, keep=uniR), STAT); five(c, lambda r: nimp(r, "a", "a")[1])
--out--
base | unit a, test a              reproduced            4/4; reduction: Ipsil Kalman -0.055 (p=5.6e-13), Ipsil PLSR -0.018 (p=0.0014), Contr Kalman -0.022 (p=9.4e-12), Contr PLSR -0.007 (p=0.0055)
base | unit b, test a              partially_reproduced  2/4; reduction: Ipsil Kalman -0.055 (p=6.4e-05), Ipsil PLSR -0.018 (p=0.17), Contr Kalman -0.022 (p=6.4e-05), Contr PLSR -0.007 (p=0.17)
base | unit a, test b              partially_reproduced  3/4; reduction: Ipsil Kalman -0.055 (p=1.9e-05), Ipsil PLSR -0.018 (p=0.0052), Contr Kalman -0.022 (p=0.0017), Contr PLSR -0.007 (p=0.18)
base | unit b, test b              partially_reproduced  3/4; reduction: Ipsil Kalman -0.055 (p=0.023), Ipsil PLSR -0.018 (p=0.049), Contr Kalman -0.022 (p=0.01), Contr PLSR -0.007 (p=0.23)
O1a low                            reproduced            4/4; reduction: Ipsil Kalman -0.057 (p=5.6e-13), Ipsil PLSR -0.019 (p=0.0014), Contr Kalman -0.022 (p=9.4e-12), Contr PLSR -0.007 (p=0.0055)
O1a high                           reproduced            4/4; reduction: Ipsil Kalman -0.055 (p=5.6e-13), Ipsil PLSR -0.017 (p=0.0014), Contr Kalman -0.023 (p=2.1e-13), Contr PLSR -0.008 (p=0.00053)
O1b s
[... 212 more lines not kept]
```

```
reproduced        3/15 within tolerance; state r [0.73 0.73 0.83] NRMS [0.102 0.128 0.152], PLSR r [0.71 0.7  0.83] NRMS [0.105 0.134 0.141]
O1b low                            partially_reproduced  3/15 within tolerance; state r [0.73 0.74 0.84] NRMS [0.102 0.128 0.14 ], PLSR r [0.71 0.7  0.83] NRMS [0.105 0.134 0.141]
O1b high                           not_reproduced        2/15 within tolerance; state r [0.72 0.71 0.82] NRMS [0.104 0.132 0.156], PLSR r [0.71 0.7  0.83] NRMS [0.105 0.134 0.141]
O2b centred                        partially_reproduced  3/15 within tolerance; state r [0.71 0.72 0.86] NRMS [0.108 0.136 0.133], PLSR r [0.63 0.67 0.81] NRMS [0.123 0.147 0.133]
O4b constant                       not_reproduced        1/15 within tolerance; state r [0.67 0.74 0.76] NRMS [0.127 0.124 0.189], PLSR r [0.71 0.7  0.83] NRMS [0.105 0.134 0.141]
O5b position                       not_reproduced        3/15 within tolerance; state r [0.71 0.77 0.84] NRMS [0.112 0.117 0.161], PLSR r [0.71 0.7  0.83] NRMS [0.105 0.134 0.141]
O5b joint                          not_reproduced        3/15 within tolerance; state r [0.71 0.77 0.84] NRMS [0.112 0.117 0.161], PLSR r [0.71 0.7  0.83] NRMS [0.105 0.134 0.141]
test = last min                    not_reproduced        3/15 within tolerance; state r [0.71 0.77 0.84] NRMS [0.112 0.117 0.161], PLSR r [0.71 0.7  0.83] NRMS [0.105 0.134 0.141]
test = all after training          not_reproduced        3/15 within tolerance; state r [0.71 0.77 0.84] NRMS [0.112 0.117 0.161], PLSR r [0.71 0.7  0.83] NRMS [0.105 0.134 0.141]
AR spectrum on 40 points           not_reproduced        2/15 within tolerance; state r [0.71 0.76 0.84] NRMS [0.114 0.119 0.163], PLSR r [0.7  0.69 0.82] NRMS [0.106 0.137 0.141]
O3b random folds (own seed)        partially_reproduced  2/15 within tolerance; state r [0.71 0.72 0.86] NRMS [0.109 0.127 0.132], PLSR r [0.66 0.66 0.82] NRMS [0.114 0.137 0.141]
==> fig9b-contra-example: not_reproduced  (rests on the bas
[... 256 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-600 nb.txt | tail -c +176501 | head -c 29500
```

```
/4; r right 0.587, left 0.560; NRMS right 0.132, left 0.131; paper 0.67, 0.66, 0.12, 0.13
v standardised                     reproduced            4/4; r right 0.631, left 0.603; NRMS right 0.130, left 0.132; paper 0.67, 0.66, 0.12, 0.13
AR spectrum on 40 points           reproduced            4/4; r right 0.632, left 0.612; NRMS right 0.130, left 0.131; paper 0.67, 0.66, 0.12, 0.13
O3b random folds (own seed)        reproduced            4/4; r right 0.600, left 0.569; NRMS right 0.133, left 0.135; paper 0.67, 0.66, 0.12, 0.13
==> fig14-average-performance: reproduced  (rests on the base reading; readings give ['partially_reproduced', 'reproduced'])
random folds, five seeds: ['4/4; r right 0.600, left 0.569; NRMS right 0.133, left 0.135; paper 0.67, 0.66, 0.12, 0.13', '4/4; r right 0.596, left 0.574; NRMS right 0.134, left 0.135; paper 0.67, 0.66, 0.12, 0.13', '4/4; r right 0.601, left 0.566; NRMS right 0.133, left 0.135; paper 0.67, 0.66, 0.12, 0.13', '4/4; r right 0.598, left 0.567; NRMS right 0.133, left 0.135; paper 0.67, 0.66, 0.12, 0.13', '4/4; r right 0.605, left 0.581; NRMS right 0.133, left 0.134; paper 0.67, 0.66, 0.12, 0.13']
variant, hands exchanged in S1, S3 and S4: ('reproduced', '4/4; r right 0.561, left 0.679; NRMS right 0.135, left 0.127; paper 0.67, 0.66, 0.12, 0.13')

##### [96] markdown ec=None
### fig14-right-hand-improvement

> When compared to the Kalman filtering and PLSR, the state-based method significantly improves the correlation coefficients by 0.14 and 0.15 (p< 0.001), respectively, and decreases the average of the NRMS errors by 0.10 and 0.02 (p< 0.05) for the right hand

Results, 3.5.2 Bilateral movement, paragraph 3; Figure 14, left. Claim: For the right hand during bilateral movement, the state-based method raises r by 0.14 over the Kalman filter and 0.15 over PLSR, and lowers NRMS by 0.10 and 0.02, all significant.

##### [97] code ec=50
def four(get, want, tol, names):
    def f(res, u, t):
        g, pv = [], []
        for meas
[... 183 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-600 nb.txt | tail -c +206001 | head -c 29500
```

```
ignificant difference between the decoding performances of the LDA+PLS and LDA+PCA (p> 0.5)

Results, 3.5.2 Bilateral movement, paragraph 4; Figure 15. Claim: Decoding performance with LDA+PLS features does not differ significantly from that with LDA+PCA features.

##### [109] code ec=56
def nodiff(res, u, t):
    n, txt = 0, []
    for h in H2:
        for meas in ("r", "NRMS"): v = g15(h)(res, meas); p = pvals(v, u, t)[2]; n += p < .05; txt.append(f"{h[:5]} {meas} {v[0].mean() - v[3].mean():+.3f} (p={p:.2g})")
    return (FULL if n == 0 else PART if n == 1 else NOT), "LDA+PLS minus LDA+PCA: " + ", ".join(txt)
c = "fig15-lda-pca-no-difference"; O[c] = verdict(c, nodiff, r15(c), STAT); five(c, lambda r: nodiff((r, "PCA"), "a", "a")[1], G15r)
print("variant, hands exchanged in S1, S3 and S4:", nodiff((swapped(G15["base"]), "PCA"), "a", "a"))
--out--
base | unit a, test a              reproduced            LDA+PLS minus LDA+PCA: Right r +0.039 (p=0.21), Right NRMS -0.005 (p=0.27), Left_ r +0.043 (p=0.49), Left_ NRMS -0.004 (p=0.57)
base | unit b, test a              reproduced            LDA+PLS minus LDA+PCA: Right r +0.039 (p=0.4), Right NRMS -0.005 (p=0.81), Left_ r +0.043 (p=0.81), Left_ NRMS -0.004 (p=0.97)
base | unit a, test b              reproduced            LDA+PLS minus LDA+PCA: Right r +0.039 (p=0.36), Right NRMS -0.005 (p=0.49), Left_ r +0.043 (p=0.39), Left_ NRMS -0.004 (p=0.43)
base | unit b, test b              reproduced            LDA+PLS minus LDA+PCA: Right r +0.039 (p=0.42), Right NRMS -0.005 (p=0.63), Left_ r +0.043 (p=0.42), Left_ NRMS -0.004 (p=0.75)
O1a low                            reproduced            LDA+PLS minus LDA+PCA: Right r +0.021 (p=0.34), Right NRMS -0.003 (p=0.65), Left_ r +0.039 (p=0.8), Left_ NRMS -0.004 (p=0.57)
O1a high                           reproduced            LDA+PLS minus LDA+PCA: Right r +0.049 (p=0.093), Right NRMS -0.005 (p=0.34), Left_ r +0.041 (p=0.73), Left_ NRMS -0.004 (p=0.34)
O1b speed                     
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/10.1088-1741-2552-ab848b.txt | sed -n 1,2000p | head -c 29500 | tail -c 22500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 57000 paper/10.1088-1741-2552-ab848b.txt | tail -c 27500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/mc-1/live/filelist.txt | head -80; curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/mc-1/live/checksums.md5; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy numba scikit-learn 2>&1 | tail -3; for i in 23 47 60; do ls figs | grep c$i; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/t; cat > $TMPDIR/t/t.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np, mc1, decode as de
from scipy.stats import norm
rng=np.random.default_rng(0)
# 1. AR modified covariance vs independent lstsq + dense grid, with a mains line
n=3000; t=np.arange(n)/1000
x=rng.standard_normal((n,64)).cumsum(0)*.1+rng.standard_normal((n,64))+20*np.sin(2*np.pi*50*t)[:,None]*rng.random(64)
lp,g,end=mc1.band_power(x)
xc=x-x.mean(1,keepdims=True); md=0
for iw in (0,7,20):
  for c in (0,33):
    s=xc[iw*100:iw*100+1000,c]; p=20
    F=np.array([s[i-1::-1][:p] if i>=p else 0 for i in range(p,1000)]); F=np.array([s[i-p:i][::-1] for i in range(p,1000)]); B=np.array([s[i+1:i+p+1] for i in range(0,1000-p)])
    M=np.r_[F,B]; y=np.r_[s[p:],s[:1000-p]]; a=np.linalg.lstsq(M,-y,rcond=None)[0]; e=np.mean((y+M@a)**2)
    for b,(lo,hi) in enumerate(mc1.EDGES):
      f=np.linspace(lo,hi,200001); w=2*np.pi*f/1000
      A=1+sum(a[k]*np.exp(-1j*w*(k+1)) for k in range(p)); md=max(md,abs(np.log(e*np.mean(1/abs(A)**2))-lp[iw,c,b]))
print('AR max log diff',md,'end',end[:2])
# 2. PLS vs sklearn
from sklearn.cross_decomposition import PLSRegression
X=rng.standard_normal((500,30))@rng.standard_normal((30,30)); y=X[:,:3].sum(1)+rng.standard_normal(500)
R=X-X.mean(0); _,B=de.pls1(R.T@R,R.T@(y-y.mean()),6)
sk=PLSRegression(6,scale=False).fit(X,y); print('PLS diff',np.abs(B[:,-1]-sk.coef_.ravel()).max())
# 3. posterior
s=(rng.random(500)<.3).astype(int); Z=rng.standard_normal((500,2))+s[:,None]*1.5
from sklearn.discriminant_analysis import QuadraticDiscriminantAnalysis as Q
P=de.posterior(Z,s,Z); print('post diff',np.abs(P-Q().fit(Z,s).predict_proba(Z)).max())
# 4. LDA direction
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis as L
W=de.lda_filters(Z,np.where(s==1,1,np.where(rng.random(500)<.5,-1,0))); print('lda',W.round(2).tolist())
# 5. Tukey-Friedman null false positive rate and rank test
fp=np.mean([de.tukey_friedman(rng.standard_normal((30,3)))[1][0,1:].min()<.05 for _ in range(2000)]); print('TK FWER-ish (2 of 3 pairs)',fp)
# 6. MI on gaussians
r=.6; a=rng.standard_normal(9000); b=r*a+np.sqrt(1-r*r)*rng.standard_normal(9000)
print('MI true',-.5*np.log2(1-r*r),'hist',de.mi_hist(a[:,None],b),'knn',mc1.mi_knn(a[:,None],b[:,None]))
# 7. kalman recovers noisy observation of smooth trajectory
tr=np.convolve(rng.standard_normal(6000),np.ones(20)/20,'same'); O=tr[:,None]*np.array([1,.5])+rng.standard_normal((6000,2))*.2
for k in ('p','pva'): e=de.kalman(O[:4000],tr[:4000,None],O[4000:],k)[:,0]; print('kalman',k,np.corrcoef(e,tr[4000:])[0,1],'raw',np.corrcoef(O[4000:,0],tr[4000:])[0,1])
# 8. electrodes
xy=mc1.electrodes(); print(len(xy), len(np.unique(xy.round(2),axis=0)))
for rr in np.unique(xy[:,1]): print(rr, [int(i)+1 for i in np.where(np.isclose(xy[:,1],rr))[0]], end='; ')
# 9. movement ends flicker: brief dip
tm=np.arange(0,60,.02); z=np.zeros_like(tm); z[(tm>10)&(tm<14)]=3; z[(tm>12)&(tm<12.3)]=.2
d=dict(tm=tm,pos={'R':np.c_[z,z,z]}); m=de.moving(d,np.arange(0,60,.1))['R']; print('\nends',np.where(m[:-1]&~m[1:])[0]/10)
# 10 split
tt=np.arange(.999,930,.1); 
for pl in (0,.5):
  a,b=de.split('Ipsilateral',tt-pl); print('last train ECoG end',tt[a][-1],'first test ECoG start',tt[b][0]-.999, 'n',b.sum())
E
$TMPDIR/v/bin/python $TMPDIR/t/t.py $PWD
$TMPDIR/v/bin/pip -q install pymupdf 2>&1 | grep -v notice; $TMPDIR/v/bin/python -c "
import fitz,os
d=fitz.open('paper/10.1088-1741-2552-ab848b.pdf')
for p in (5,16,17,18,19,22): d[p-1].get_pixmap(dpi=110).save(os.environ['TMPDIR']+f'/p{p}.png')
"; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p18.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p19.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p22.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p16.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "figs/c47_4.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "figs/c60_6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "figs/c19_0.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/t/v.py <<'E'
import pymupdf,sys
d=pymupdf.open(sys.argv[1]); p=d[18]
for g in p.get_drawings():
    c=g['color']
    if c and c[0]>.5 and c[2]<.6 and len(g['items'])>5: print(c,len(g['items']),[tuple(round(v,1) for v in i[1]) for i in g['items'] if i[0]=='l'][:16])
E
$TMPDIR/v/bin/python -I $TMPDIR/t/v.py paper/10.1088-1741-2552-ab848b.pdf | head -12
grep -n -A3 '^ *\[77\]\|^ *\[71\]' paper/*b.txt; head -c 6500 paper/10.1088-1741-2552-ab848b.txt | tail -c 4500; grep -n "PCA\b.*orders\|'PCA'" nb.txt | cut -c1-300 | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p17.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/t/v2.py <<'E'
import pymupdf,sys
d=pymupdf.open(sys.argv[1]); p=d[18]; G=p.get_drawings(); print(len(G), len(p.get_images()))
for g in G:
    r=g['rect']
    if 110<r.x0<175 and 330<r.y0<460 and len(g['items'])>3: print([round(v,2) for v in (g['color'] or ())],len(g['items']),[tuple(round(v,1) for v in i[1]) for i in g['items'] if i[0]=='l'][:16])
E
$TMPDIR/v/bin/python -I $TMPDIR/t/v2.py paper/10.1088-1741-2552-ab848b.pdf | cut -c1-500 | head -12
grep -n "orders chosen, PCA" nb.txt | cut -c1-200
```

Result: not kept, because it reads the paper's text.

**Agent**

**Verifier report, round 1: Farrokhi & Erfanian (2020) on CRCNS mc-1**

The claims file has 36 claims; the notebook tests 35 and blocks 1. My outcomes are 18 reproduced, 15 partially_reproduced, 2 not_reproduced and 1 blocked.

`docs/protocol.md` was not in my materials. Where readings disagree I used the rule in the `judge.py` docstring: the base reading decides. Such rows are marked "base".

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig4-informative-sites-low-bands | reproduced (base) | Cell 27: 10/10 pairs, but gamma1 is marginal (region/outside 1.04 and 1.05). Region reading (b) gives 8/10; 8 bins and the centred window give 9/10. |
| fig4-high-bands-widespread | reproduced | Cell 29: high-band coverage exceeds low-band in both paradigms (0.98 vs 0.61; 0.89 vs 0.45) under every reading. |
| fig4-ipsi-contra-maps-differ | partially_reproduced (base) | Cell 31: against delta and beta, by shape, only gamma1 differs more (r 0.46; theta-alpha 0.91). The other three contrast/measure combinations give not_reproduced. |
| fig5-lda-patterns-differ | reproduced (base) | Cell 35: 7/7 bands with all correlations below 0.5. Unit-norm weights and the high threshold give 6/7. |
| fig5-idle-weights-opposite-sign | reproduced | Cell 37: opposite-sign fraction is above 0.5 in 7/7 bands under all readings. |
| fig6-lda-separates-states | reproduced | Cell 39: 6/6 sessions, including on testing samples (LDA 1.32–1.99, low-level 0.23–0.52). |
| fig7-erd-theta-alpha-beta | reproduced | Cell 43: 4/4 falls, −0.79 to −1.00 z, p=0.0002, in all readings. |
| fig7-weak-ers-delta | partially_reproduced | Cell 45: contralateral +0.33 (p=0.0002), ipsilateral +0.03 (p=0.9). |
| fig7-ers-gamma-after-movement | not_reproduced | Cell 47: 0/8 in the base, at most 1/8 in any reading. Rests on how "movement end" is detected (B2). |
| fig8-contra-better-high-bands | reproduced (base) | Cell 51: all four bands p≤0.02 with session × direction units. Per-session units fail for gamma2 (p=0.2). p<0.001 is not reached for gamma2. Confounded (B3). |
| fig8-ipsi-better-low-bands | partially_reproduced (base) | Cell 53: theta-alpha p=0.001, beta p=0.2. The pooled test gives reproduced; centred window and random folds give not_reproduced. |
| fig8-ipsi-best-bands | partially_reproduced (base) | Cell 55: beta is in the top two and above the median band (p=9e-6). Gamma2 is itself the median band. |
| fig8-contra-best-bands | partially_reproduced (base) | Cell 57: gamma3 is best (p=0.004). Gamma2 is third and does not differ from the median band (p=0.94). |
| fig9a-ipsi-example | partially_reproduced | Cells 9, 60: session S5 matches uniquely (0.017 min; next 0.148). The state-based method wins all six comparisons, with 14/18 values within tolerance. |
| fig9b-contra-example | not_reproduced (base) | Cell 62: 3/15 values. State-based NRMS is worse than PLSR in X (0.112 vs 0.105) and Z (0.161 vs 0.141). Four readings give partial. |
| fig10-contra-reach-example | blocked (metadata_insufficient) | The archive has no reach or trial labels, and the path match is not unique (cell 65). See B6 for a part that could be tested. |
| fig11ab-r-all-above-diagonal | partially_reproduced (base) | Cell 68: 118/120, at least 29/30 per panel. Two speed-label readings give 120/120. |
| fig11ab-nrms-below-diagonal | partially_reproduced (base) | Cell 70: contralateral 29/30 and 27/30, where all 30 are required. |
| fig12-ipsi-performance | reproduced | Cell 72: 0.739, 0.610, 0.624 against 0.76, 0.66, 0.63; all readings agree. |
| fig12-ipsi-improvement | partially_reproduced (base) | Cell 74: gains +0.129 and +0.116, both significant. The Kalman gain and, just barely, the PLSR gain are outside tolerance. |
| fig12-contra-performance | partially_reproduced (base) | Cell 76: state-based 0.767 and Kalman 0.699 fit. PLSR 0.721 is outside 0.62±0.08. |
| fig12-contra-improvement | partially_reproduced | Cell 78: +0.067 and +0.046 against 0.05 and 0.16; both positive and significant. |
| fig12-unilateral-nrms | reproduced | Cell 80: 0.133 and 0.133 against 0.12±0.03 and 0.12±0.02. |
| fig12-unilateral-nrms-improvement | reproduced (base) | Cell 82: 4/4 in the base. The other three unit/test choices give 2/4 or 3/4. |
| ipsi-contra-no-difference | reproduced (base) | Cell 84: r p=0.41, NRMS p=0.15. The centred window finds a difference in r (p=0.003). |
| fig13-bilateral-example | partially_reproduced (base) | Cell 89: 7/12, but only after exchanging the file's hand names (B1). The 4 min window gives 1/12. |
| fig11c-bilateral-better-than-others | reproduced (base) | Cell 87: better on both measures against both methods. Per-session rank-sum gives partial (NRMS against PLSR, p=0.073). |
| fig14-right-hand-performance | reproduced (base) | Cell 91: 6/6. The two other test windows, and exchanged hands, give 5/6. |
| fig14-left-hand-performance | reproduced (base) | Cell 93: 6/6. Speed labels and the other test windows give 3/6 to 5/6. |
| fig14-average-performance | reproduced (base) | Cell 95: 4/4. Three readings give 3/4. |
| fig14-right-hand-improvement | partially_reproduced (base) | Cell 97: all signs right and significant. NRMS against Kalman is +0.043, not 0.10. |
| fig14-left-hand-improvement | partially_reproduced | Cell 99: all signs right and significant. NRMS against Kalman is +0.032, not 0.08. |
| left-right-hand-no-difference | reproduced (base) | Cell 101: p=0.53 and 0.97. With hands exchanged, r differs (p=0.014) (B1). |
| fig15-right-hand-lda-pls-better | reproduced (base, fragile) | Cell 105: all four within tolerance, two only just (0.318 against a 0.315 limit; 0.032 against 0.030). Most readings give partial, one gives not. |
| fig15-left-hand-lda-pls-better | partially_reproduced (base) | Cell 107: r gain over PLS is 0.222, just under the 0.225 limit. All signs right and significant. |
| fig15-lda-pca-no-difference | reproduced | Cell 109: no p below 0.05 in any reading. The paper's p>0.5 is not met for three of four pairs (0.21, 0.27, 0.49). |

## B. Problems

1. **[affects a conclusion] Hand names are treated inconsistently (cells 9, 12, 89 against 91–107).**
   - Figure 13 matches S1 only with the hands exchanged (0.039 min). Under the file's names the best match is 0.165 min, so read strictly the claim "cannot be judged".
   - The exchange is well supported, because the heights and the Y direction also agree.
   - All other bilateral claims keep the file's names in the base, although S1 is then shown to be mislabelled relative to the paper.
   - With S1, S3 and S4 exchanged, three outcomes drop from reproduced to partial: fig14-right-hand-performance, left-right-hand-no-difference and fig15-right-hand-lda-pls-better.
   - For S3 and S4 the evidence is only the sign of Y. That is weak, because ipsilateral S3 has a reversed Y with one hand recorded. Exchanging S1 alone was not run.

2. **[affects a conclusion] "Movement end" is every downward threshold crossing (`changes`, cell 41; `decode.moving`).**
   - Nothing merges brief dips or sets a minimum duration. In my synthetic test a 0.3 s dip inside one reach counted as an extra movement end.
   - Speed labels are heavily fragmented (figure in cell 19), so the O1b rows of cell 47 do not measure "after the movement".
   - For isolated movements, cell 47 shows contralateral gamma3 and hfECoG about 0.5–0.6 z above idle at 1–3 s. The tested means are only +0.15 and +0.05.
   - No test was run on isolated or merged movements, so not_reproduced is less secure than its uniform rows suggest.

3. **[affects a conclusion] Recording quality is confounded with paradigm in Figure 8 (cells 14, 15, 49).**
   - Median 50 Hz interference is 2958 in ipsilateral and 104 in contralateral sessions. Seven ipsilateral sessions also clip.
   - Against the three cleaner ipsilateral sessions, only gamma3 and hfECoG remain better contralaterally. Gamma1 reverses sign (−0.019).
   - The criterion is met, but the result cannot be attributed to the hand used. This must accompany the outcome.

4. **[affects a conclusion] Random folds (O3b) are not run as the claims file asks (`Moments.fit`, `Lmax=40`).**
   - The file says to search "until the error stops falling". Cell 19 shows 100% of ipsilateral and 93% of contralateral position models at the limit of 40.
   - The unilateral O3b rows are therefore truncated.
   - O3b is the only dissenting reading for fig12-contra-performance and fig11ab-nrms-below-diagonal, so their "rests on the base reading" label depends on it. Base outcomes are unaffected.

5. **[affects a conclusion] The bilateral test window is uncertain (`split`, cells 9, 13).**
   - Four bilateral sessions last 16–17 min, not 12.
   - The Figure 13 stretch runs to about 12.11 min, slightly past the base window. That rules out "last 4 min" for S1 but does not confirm 8–12 min.
   - Using all data after training lowers both fig14 single-hand performance claims to partial. This is disclosed as an assumption.

6. **[does not affect a conclusion] fig10 could be partly tested (cell 65).**
   - The closest five paths overall, and four of the closest five in testing data, come from contralateral S7.
   - Reading (b), NRMS over the session's testing data, needs only the session. Those values are already computed in `G["base"]` but not printed.
   - The criterion still requires the reach itself, so blocked stands. The spot-checked path vertices agree with the PDF drawing.

7. **[does not affect a conclusion] Units are not independent.** Three directions of one session count as three values (n=30, 18 or 36). This is the claims file's base reading, but several results weaken with one value per session: fig8-contra-better-high-bands, fig12-unilateral-nrms-improvement and fig15-right-hand-lda-pls-better.

8. **[does not affect a conclusion] A statement in cell 0 needs qualifying.** It says no outcome rests on random numbers. In cell 93 the O3b row changes with the seed (6/6, 5/6, 5/6, 6/6, 5/6), so that reading's outcome does depend on it.

9. **[does not affect a conclusion] Rounding is inconsistent.** `perf`, `nrms`, `hand` and `f14` round before the tolerance check; `gain`, `four`, `example` and `f13` do not. The O3b contralateral NRMS (0.142) passes only through rounding.

10. **[does not affect a conclusion] There is a small overlap at the train/test boundary (`split`).** The first test windows share up to 0.9 s of ECoG with the last training windows, about 9 of 3000 samples. Normalisation, LDA, PLS and model fits otherwise use training data only.

**Checks that passed**
- On synthetic data, AR band power agreed with an independent fit to 0.012 log units, and PLS and the state posterior agreed with scikit-learn.
- Mutual information was close to the Gaussian value (0.309 and 0.329 against 0.322 bits). The Tukey-Friedman test was not anti-conservative, and the Kalman filter improved on its raw input.
- The electrode layout follows Figure 1(c), and cell 25 supports the channel order.
- I found no misreading of the paper in the claims file for the passages and figures I compared (sections 2–4.5; Figures 1, 7–10 and 13).
- No chance level is stated in the paper for any selection.

## C. What I could not check

- **Protocol wording:** `docs/protocol.md` and `docs/archives/` were absent, so the base-reading rule is taken from `judge.py`.
- **Raw data:** loading, clipping and clock results are taken from the outputs. The archive's file list and checksums confirm one `data.tar.gz` with the MD5 sum in cell 3, and no annotation files.
- **Movement ends:** needed are the number of ends per session, the gaps between them, and the cell 47 test repeated on merged or isolated movements.
- **Hand exchange:** needed are the bilateral claims with S1 alone exchanged, and independent evidence for S3 and S4.
- **Session matches for Figures 9(b) and 13:** needed are measured traces drawn over those stretches, as cell 60 does for Figure 9(a).
- **PLS and PCA orders:** needed are random-fold results with a higher limit, and the largest PCA order. Cell 19 prints only every sixth value, up to 70 of 100.
- **fig10:** needed are the NRMS of the three decoders for contralateral S7, over all testing data and for the 13.90 min reach.

## End of run

30 turns, 3 minutes, $2.27 at API prices, result: success.
