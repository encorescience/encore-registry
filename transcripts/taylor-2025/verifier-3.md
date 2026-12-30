# taylor-2025 · verifier-3 · run 52719389609

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | head -60; python3 - <<'E'
import json,glob
for f in glob.glob('*.json')+glob.glob('*.y*ml'):
    s=open(f).read(); print('=====',f,len(s)); 
    if 'proposed' in s: print(s[:60000])
E
```

```
<persisted-output>
Output too large (62KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/b6c54627-52e5-4d62-b74e-7ddf2e0f412d/tool-results/bpmwsjp0r.txt

Preview (first 2KB):
.:
total 1276
drwxr-xr-x 6 runner runner    4096 Dec 30 11:14 .
drwxr-xr-x 8 runner runner    4096 Dec 30 11:14 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 09:15 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 09:15 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 30 11:14 .claude
-rw-r--r-- 1 runner runner       0 Dec 30 11:14 .env
-rw-r--r-- 1 runner runner       0 Dec 30 11:14 .env.development
-rw-r--r-- 1 runner runner       0 Dec 30 11:14 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 30 11:14 .env.local
-rw-r--r-- 1 runner runner       0 Dec 30 11:14 .env.production
-rw-r--r-- 1 runner runner       0 Dec 30 11:14 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 30 11:14 .env.test
-rw-r--r-- 1 runner runner       0 Dec 30 11:14 .env.test.local
drwx------ 2 runner runner    4096 Dec 30 11:14 .git
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la | awk '$5>0' | grep -v nobody; ls -R paper; for f in *.json *.y*ml; do echo "$f $(wc -c <$f) $(grep -c proposed $f)"; done; cat README.md
```

```
drwxr-xr-x 6 runner runner    4096 Dec 30 11:14 .
drwxr-xr-x 8 runner runner    4096 Dec 30 11:14 ..
drwxr-xr-x 5 runner runner    4096 Dec 30 11:14 .claude
drwx------ 2 runner runner    4096 Dec 30 11:14 .git
-rw-r--r-- 1 runner runner    4650 Dec 30 10:56 README.md
-rw-r--r-- 1 runner runner   52121 Dec 30 10:56 arial_light_and_networks.ipynb
-rw-r--r-- 1 runner runner    4078 Dec 30 10:56 authors_repo.py
-rw-r--r-- 1 runner runner    2319 Dec 30 10:56 controls.py
-rw-r--r-- 1 runner runner  196988 Dec 30 10:56 geometric_variants.ipynb
-rw-r--r-- 1 runner runner  310687 Dec 30 10:56 ica_and_distance_checks.ipynb
-rw-r--r-- 1 runner runner   18381 Dec 30 10:56 letter_models.py
-rw-r--r-- 1 runner runner   24199 Dec 30 10:56 letters_eeg.py
-rw-r--r-- 1 runner runner    5636 Dec 30 10:56 networks.py
drwxr-xr-x 3 runner runner    4096 Dec 30 11:14 node_modules
drwxr-xr-x 2 runner runner    4096 Dec 30 11:14 paper
-rw-r--r-- 1 runner runner  455167 Dec 30 10:56 reproduce_taylor_2025.ipynb
-rw-r--r-- 1 runner runner   11109 Dec 30 10:56 round-1-report.md
-rw-r--r-- 1 runner runner    9862 Dec 30 10:56 round-2-report.md
-rw-r--r-- 1 runner runner    5911 Dec 30 10:56 rsa_stats.py
-rw-r--r-- 1 runner runner   96910 Dec 30 10:56 taylor-2025-01.yaml
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,glob
def walk(o,p=''):
    if isinstance(o,dict):
        if 'proposed' in o: print('##',p,json.dumps(o,indent=1,ensure_ascii=False)[:6000])
        for k,v in o.items(): walk(v,p+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): walk(v,p+'/'+str(i))
for f in glob.glob('*.json'):
    d=json.load(open(f)); print('=====',f, list(d) if isinstance(d,dict) else type(d)); walk(d)
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 9, in <module>
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/json/__init__.py", line 298, in load
    return loads(fp.read(),
        cls=cls, object_hook=object_hook,
        parse_float=parse_float, parse_int=parse_int,
        parse_constant=parse_constant, object_pairs_hook=object_pairs_hook, **kw)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/json/__init__.py", line 352, in loads
    return _default_decoder.decode(s)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
```

**Agent calls Bash**

```bash
pip list 2>/dev/null | grep -i yaml; python3 - <<'E'
import yaml
a=yaml.safe_load(open('taylor-2025-01.yaml')); c=yaml.safe_load(open('taylor-2025.yaml'))
print({k:(type(v).__name__,len(v) if hasattr(v,'__len__') else v) for k,v in a.items()}); print({k:(type(v).__name__,len(v) if hasattr(v,'__len__') else v) for k,v in c.items()})
E
grep -n proposed taylor-2025-01.yaml | cut -c1-200
```

```
PyYAML                    6.0.5
{'schema_version': ('int', 3), 'id': ('str', 14), 'datasets': ('list', 1), 'paper': ('str', 20), 'date': ('str', 10), 'entry': ('str', 11), 'provenance': ('dict', 4), 'inputs': ('list', 6), 'outcomes': ('list', 33), 'findings': ('list', 10), 'verifications': ('list', 2)}
{'schema_version': ('int', 2), 'paper': ('str', 20), 'claims': ('list', 33), 'checks': ('list', 1)}
40:    distances and the layer RDMs of the six networks, for the proposed changes; the authors' neural RDMs,
197:  proposed:
233:  proposed:
292:  proposed:
339:  proposed:
466:  proposed:
503:  proposed:
668:  proposed:
789:    claim is now tested in arial_light_and_networks.ipynb; see the proposed change. For the two public
794:  proposed:
806:    claim is now tested in arial_light_and_networks.ipynb; see the proposed change. For the two public
810:  proposed:
822:    claim is now tested in arial_light_and_networks.ipynb; see the proposed change. For the two public
826:  proposed:
1239:      median. Partially reproduced is proposed. The attribution to the paper's text and code now names
1249:      is proposed. The sentence blaming the paper's text and code is removed, and the notebook says that
1263:      reproduced is proposed. The V1 Bayes factors of all fonts are now given, and the font is named as
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n######## [{i}] {c['cell_type']} ec={c.get('execution_count')}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--out--'); print(''.join(o['text']))
        elif 'data' in o: print('--data--',list(o['data'])); print(''.join(o['data'].get('text/plain',''))[:6000])
        else: print('--ERR--',str(o)[:3000])
E
python3 $TMPDIR/nb.py arial_light_and_networks.ipynb > $TMPDIR/n4.txt; wc $TMPDIR/n4.txt; head -c 29000 $TMPDIR/n4.txt
```

```
453  5748 40703 /tmp/claude-1001/n4.txt

######## [0] markdown ec=None
# Taylor et al. (2025), OPENNEURO:ds005594: the paper's own font, and the neural networks

Fourth notebook of the entry, added after the second round of verification. It repeats the tests of [Taylor et al. (2025)](https://doi.org/10.1162/nol.a.19) that need letter images with **Arial Light, the paper's own font**, and tests the three claims of Figure 8 on the authors' network RDMs. EEG: 15 participants of [OPENNEURO:ds005594](https://openneuro.org/datasets/ds005594/versions/1.0.3), snapshot 1.0.3, Methods' preprocessing.

**Why now.** The authors' repository (https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa, commit cb102ba9, the one the claims file cites) refused every request in the first two author runs (HTTP 403) and answered in the third. `authors_repo.py` reads it and lists what is used. If the server refuses again, the cells below say so.

**What it decides.** The outcomes in the attempt record are those the verifier agreed with, from the other notebooks, where the letters are drawn in a stand-in font. Where this notebook gives another outcome, the record holds it as *proposed*, for a further round of verification. The criteria are those of the claims file.

**Main analysis and variants.** The Methods decide the main analysis: samples concatenated, reading (a) of O1. V1 averages the samples over time, V2 mislabels the last four letters, "O1 b" is the other reading of the response rule. V3 (the code's ICA) was not run with this font.

| Claims | Data | Inputs from the authors' repository |
|---|---|---|
| Figures 2D, 4, 5, Supplement F | dataset (2D uses no EEG) | the font |
| Supplement D (five claims) | with inputs | the font, frequency and phoneme RDMs |
| Figure 7 (six claims) | dataset | the font, Gromov-Wasserstein distances |
| Figure 8 (three claims) | with inputs | the font, layer RDMs of the six networks |

[... 315 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/n4.txt
```

```
invariance-no-gain-poi", k, "N" if up["W"] or up["J"] else "R")
        e, l, j1, j2 = med(first, k, "W"), med(late, k, "W"), med(first, k, "J"), med(late, k, "J"); g = FIT[first, k, "G-W"]["med"]; low = R.noise_ceiling(NR[first, k])[0]
        ra, rb = bool((e >= low).all()), bool((e > l).all()); note("fig7a-p1-gromov-lowest", k, "R" if (ra or rb) and g < e.min() else "P" if ra or rb or g < e.min() else "N")
        parts = [np.ptp(j1) > np.ptp(e), "S" in M.VARIANTS[int(j1.argmax())], bool((j1[1:] < j1[0]).any())]; note("fig7b-p1-jaccard-variability", k, "R" if all(parts) else "P" if sum(parts) == 2 else "N")
        rank = int((j2 < j2[3]).sum()) + 1; note("fig7b-jaccard-translation-worst", k, "R" if rank <= 4 else "N")
        a, b = int((l > j2).sum()), int((e > j1).sum()); note("fig7-wasserstein-outperforms-jaccard", k, "R" if a > 4 or a + b > 8 else "N")
        print(f"\n{k}: wholly above '-' at 150 to 225 ms: {up}; largest gains W {(l - l[0]).max():+.3f}, J {(j2 - j2[0]).max():+.3f} | 80 to 130 ms: W {e.min():.3f} to {e.max():.3f}, at the ceiling {int((e >= low).sum())} of 8, above the later window {bool(rb)}, G-W {g:.3f} lowest {bool(g < e.min())}"
              f"\n    J spans {np.ptp(j1):.3f}, W {np.ptp(e):.3f}, best J {M.VARIANTS[int(j1.argmax())]} ({j1.max():.3f}), below '-' {int((j1[1:] < j1[0]).sum())} of 7 | T is number {rank} from the bottom at 150 to 225 ms ({j2[3]:.3f}) | W above J in {a} of 8 and {b} of 8 pairs")
    print("\nseeds, main, wholly above '-':", [(s, gains(lambda c: one(NR[late, "main"], V[c], s7 + list(V).index(c) + s))) for s in (1000, 2000, 3000, 4000)])
    up = gains(lambda c: one(NR[late, "V1+V2"], G[c], s7)); print("the authors' stored variants (two fonts), V1+V2, wholly above '-':", up)
    for k in KS:
        c = np.array([[one(rdms(k, b, b + 10), V[x], R.seed_of("fig7a-gromov-later") + i, 20_000)["med"] for i, x in enumerate(V)] for b in R.BINS])
        c = c[:, [list(V).index(f"W {v}") for v in M.VARIANTS] + [list(V).ind
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
a=yaml.safe_load(open('taylor-2025-01.yaml')); c=yaml.safe_load(open('taylor-2025.yaml'))
C={x['id']:x for x in c['claims']}
from collections import Counter
print(len(C),len(a['outcomes']),Counter(o['outcome'] for o in a['outcomes']))
print(yaml.dump({k:a[k] for k in('provenance','inputs')},sort_keys=False,width=200))
for o in a['outcomes']:
    if 'proposed' in o:
        print('\n#########'); print(yaml.dump(o,sort_keys=False,width=200)); print('--claim'); print(yaml.dump(C[o['claim']] if 'claim' in o else C.get(o.get('id')),sort_keys=False,width=200))
E
```

```
<persisted-output>
Output too large (34.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/b6c54627-52e5-4d62-b74e-7ddf2e0f412d/tool-results/b4hgl2q3t.txt

Preview (first 2KB):
33 33 Counter({'reproduced': 17, 'not_reproduced': 7, 'partially_reproduced': 5, 'blocked': 4})
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
    platform: GitHub Actions
    url: https://github.com/encorescience/encore-registry/actions/runs/52570548011
inputs:
- what: Stand-in fonts for the letter images (Arimo, Roboto and Open Sans, variable fonts), in place of the paper's Arial Light. The main one is Arimo, made lighter in the notebook.
  source: https://github.com/google/fonts at commit d50d12f162efc7bde4ce60f64b03949c56c9f317
- what: SUBTLEX-DE word counts, for the letter frequency control RDM (data_repository/corpora/SUBTLEX-DE.tsv).
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat round-2-report.md authors_repo.py; sed -n 1225,1420p taylor-2025-01.yaml
```

```
**Round 2 verification, taylor-2025-01**

Counts from the claims file and the attempt record: 33 claims, 33 outcomes. 17 are reproduced, 5 partially reproduced, 7 not reproduced and 4 blocked. The README table and the notebook summaries give the same outcomes.

Cell numbers are 0-based. R = `reproduce_taylor_2025`, I = `ica_and_distance_checks`, G = `geometric_variants`.

## 1. Outcomes

I agree with all 33 outcomes as the criteria are written. One is lenient.

| Claim | Outcome | Agree | Basis |
|---|---|---|---|
| preprocessing-epochs-kept | not reproduced | yes | Mean 8.67 (a) or 8.53 (b), limit 8.217 (R16) |
| preprocessing-channels-interpolated | reproduced | yes | 1.533, max 5 (R20) |
| supp-c-no-exclusions | reproduced | yes | At most 12 errors and 5 bad channels, at least 20 epochs (R23) |
| supp-b-ica-64-components-fail | partial | yes | 0.00% against 96.08%; eye component only with 32 (I5) |
| supp-b-ica-lowpass-similar | reproduced | yes | 0.376 µV, below 0.861 and 0.914 (I8) |
| fig2d-model-rdm-correlation | reproduced | yes | 0.614, limit 0.627 (R26) |
| fig4-h1-wasserstein-positive | reproduced | yes | 0.0363, BF 508 (R29) |
| fig4-jaccard-correlation | not reproduced | yes | 0.0402, above Wasserstein's 0.0363 (R32) |
[... 373 more lines not kept]
```

**Agent calls Bash**

```bash
for n in arial_light_and_networks geometric_variants reproduce_taylor_2025 ica_and_distance_checks; do python3 $TMPDIR/nb.py $n.ipynb > $TMPDIR/$n.txt; echo "== $n"; grep -niE "403|NOT RUN|refus|--ERR|Arial Light|Arial-Lgt" $TMPDIR/$n.txt | cut -c1-400 | head -40; done; python3 -c "
import json;print(json.load(open('arial_light_and_networks.ipynb'))['metadata'])"; cat rsa_stats.py
```

```
== arial_light_and_networks
5:Fourth notebook of the entry, added after the second round of verification. It repeats the tests of [Taylor et al. (2025)](https://doi.org/10.1162/nol.a.19) that need letter images with **Arial Light, the paper's own font**, and tests the three claims of Figure 8 on the authors' network RDMs. EEG: 15 participants of [OPENNEURO:ds005594](https://openneuro.org/datasets/ds005594/versions/1.0.3), sn
7:**Why now.** The authors' repository (https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa, commit cb102ba9, the one the claims file cites) refused every request in the first two author runs (HTTP 403) and answered in the third. `authors_repo.py` reads it and lists what is used. If the server refuses again, the cells below say so.
11:**Main analysis and variants.** The Methods decide the main analysis: samples concatenated, reading (a) of O1. V1 averages the samples over time, V2 mislabels the last four letters, "O1 b" is the other reading of the response rule. V3 (the code's ICA) was not run with this font.
41:NOT_RUN = "NOT RUN: the authors' server refused the repository. The text around this cell describes the run in which it answered."
46:the authors' repository answered HTTP 403 (try 1 of 4)
49:the authors' repository answered HTTP 403 (try 2 of 4)
52:the authors' repository answered HTTP 403 (try 3 of 4)
55:the authors' repository answered HTTP 403 (try 4 of 4)
74:NOT RUN: the authors' server refused the repository. The text around this cell describes the run in which it answered.
80:The planned distances are calculated from Arial Light at 250 pixels as in the main notebook, with one more detail taken from the code. When the cross-correlation of two letters has several peaks of equal height, as for l against most letters, the code takes the one nearest to the centred position (`scold/arr_sim.py`, `translate_ov`). The other notebooks take the first. The stored tables of the 
86:    light, small = M.draw_file(repo.read("Arial-Lgt.ttf"), 75
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 /home/runner/.claude/projects/-home-runner-work--temp-work/b6c54627-52e5-4d62-b74e-7ddf2e0f412d/tool-results/b4hgl2q3t.txt | tail -c +1900
```

```
########
claim: fig4-jaccard-correlation
outcome: not_reproduced
notebook: reproduce_taylor_2025.ipynb
output: claim:fig4-jaccard-correlation
measured: 0.04
notes: The Jaccard median is 0.040, outside the tolerance around 0.014, its 89% HDI (0.020 to 0.060) excludes zero, and it is not below the Wasserstein median (0.036). With each of the four other fonts
  it is below, which would make the outcome partially reproduced. With the samples of the window averaged, as the paper's code does (V1), the median is 0.009 with an HDI that includes zero, as in the paper.
  Both the stand-in font, the only one of five that puts Jaccard above Wasserstein distance, and the concatenation of samples bear on this failure. The authors' own neural RDMs match averaged samples in
  all 15 participants. Question for the authors. Was the averaging intended, and should the Methods say so?
deviations:
- The paper's font, Arial Light, could not be fetched for this outcome (the authors' GIN repository answered HTTP 403 to every request of the first two author runs). It answered in the third, and arial_light_and_networks.ipynb
  repeats the test with that font. Assumed that Arimo, an open font with Arial's metrics, made lighter along its weight axis by 0.73 of the step from bold to regular, stands in for it. The amount makes
  the mean ink per letter equal to that of Supplementary Figure 8. It replaces the first round's stand-in (Arimo with eroded strokes), as its ink per letter agrees better with that figure, and it was chosen
  before it was compared with neural data. Four other fonts are shown.
- For the Wasserstein distance the letters are drawn and aligned at the paper's 250 pixels, and the mass of each block of 2 x 2 pixels (3 x 3 for the other fonts) is put at its centre before the exact transport,
  which takes hours without this. On eight pairs the result is within 0.06% of the exact one.
- The posterior is sampled with an independence Metropolis chain in place of Stan, a standard choi
[... 228 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 /home/runner/.claude/projects/-home-runner-work--temp-work/b6c54627-52e5-4d62-b74e-7ddf2e0f412d/tool-results/b4hgl2q3t.txt; sed -n 1,60p taylor-2025-01.yaml; grep -n -iE "answered|refus" taylor-2025-01.yaml | head -40
```

```
poi
notes: 'For Wasserstein distance no optimised variant has an 89% HDI wholly above that of the default one; the largest gain is 0.033 (RST). For Jaccard distance the variant optimised for rotation and scale
  does: its lower bound is about 0.006 above the default''s upper bound, under all five seeds and both readings of O1, a gain of 0.045. With samples averaged over time (V1) no variant is above the default,
  as in the paper. With Roboto Light the outcome is the same and the exceptions are more. The Wasserstein variants ST and RST and the Jaccard variants R and RS lie wholly above the default.'
deviations:
- The paper's font, Arial Light, could not be fetched for this outcome (the authors' GIN repository answered HTTP 403 to every request of the first two author runs). It answered in the third, and arial_light_and_networks.ipynb
  repeats the test with that font. Assumed that Arimo made lighter along its weight axis, matched to the ink of Supplementary Figure 8 before any comparison with neural data, stands in for it, drawn at
  the 75 pixels of the claims file. One other font, Roboto Light, is shown at 50 pixels.
- The optimiser alternates between the transport plan and the transformation for Wasserstein distance, from the five starting values per dimension of the Methods for rotation and scale and from the meeting
  of the centres of mass for translation, and keeps the default position when it is better. The paper runs Nelder-Mead on the distance itself. The code's optimiser was read only in the third author run.
- The posterior is sampled with an independence Metropolis chain in place of Stan, a standard choice.
- Which responses drop an epoch is open (O1); both readings were run and give the same outcome.
- The paper names no test for 'did not seem to greatly increase'. The criterion reads it as a comparison of 89% HDIs, and the outcome rests on that reading.
assumed: true
proposed:
  outcome: reproduced
  reason: With the paper's own font no optimised vari
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 480,560p $TMPDIR/geometric_variants.txt | cut -c1-1500; echo ==========; sed -n 780,850p $TMPDIR/reproduce_taylor_2025.txt | cut -c1-1500; echo; grep -nE "^######## \[(26|29|32|35|41|47|74|77)\]" $TMPDIR/reproduce_taylor_2025.txt; grep -nE "^######## \[(7|25|26)\]" $TMPDIR/geometric_variants.txt
```

```
main, eta 1.0: (1) True; (2) local maxima near 160 ms [(155, np.float64(0.137), 'highest W', np.float64(0.098))]: True; (3) of 83 bins from 170 ms, G-W above the highest W in 62 (a), above their mean in 76 (b); mean median G-W 0.049, W 0.013

--out--
V1, eta 1.5: (1) True; (2) local maxima near 160 ms [(155, np.float64(0.134), 'highest W', np.float64(0.094))]: True; (3) of 83 bins from 170 ms, G-W above the highest W in 62 (a), above their mean in 75 (b); mean median G-W 0.048, W 0.013

--out--
V2, eta 1.5: (1) True; (2) local maxima near 160 ms [(155, np.float64(0.139), 'highest W', np.float64(0.097))]: True; (3) of 83 bins from 170 ms, G-W above the highest W in 61 (a), above their mean in 75 (b); mean median G-W 0.047, W 0.012

--out--
V1+V2, eta 1.5: (1) True; (2) local maxima near 160 ms [(155, np.float64(0.136), 'highest W', np.float64(0.093))]: True; (3) of 83 bins from 170 ms, G-W above the highest W in 59 (a), above their mean in 75 (b); mean median G-W 0.046, W 0.012

--out--
O1 b, eta 1.5: (1) True; (2) local maxima near 160 ms [(155, np.float64(0.136), 'highest W', np.float64(0.097))]: True; (3) of 83 bins from 170 ms, G-W above the highest W in 62 (a), above their mean in 76 (b); mean median G-W 0.049, W 0.013

--out--
Roboto, eta 1.5: (1) True; (2) local maxima near 160 ms [(155, np.float64(0.15), 'highest W', np.float64(0.105))]: True; (3) of 83 bins from 170 ms, G-W above the highest W in 56 (a), above their mean in 72 (b); mean median G-W 0.052, W 0.019
[39.4 min]


######## [23] markdown ec=None
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,75p taylor-2025.yaml; grep -niE "greatly increase|phonolog|overlap|final layer|deep|all (64 )?channels|prior" paper/*.txt | cut -c1-600 | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
T=$TMPDIR/reproduce_taylor_2025.txt; sed -n 850,913p $T | cut -c1-420; for n in 47 74 77; do awk -v n="[$n]" '/^########/{p=($2==n)} p' $T | cut -c1-900; done; awk '/^########/{p=($2=="[7]")} p' $TMPDIR/geometric_variants.txt | cut -c1-900
python3 - <<'E'
import json
nb=json.load(open('arial_light_and_networks.ipynb'))
print([(i,c['metadata']) for i,c in enumerate(nb['cells']) if c['cell_type']=='code'])
print({len(c['outputs']) for c in nb['cells'] if c['cell_type']=='code'})
E
```

```
--out--
('code', 'a', 'main'):  W          r = +0.0353 [+0.015, +0.055]   partial = +0.0127 [-0.007, +0.033]  |  J          r = +0.0413 [+0.021, +0.060]   partial = +0.0248 [+0.005, +0.044]  | BF H1 420, H2a 0.4, H2b 0.4
('code', 'a', 'V1'):  W          r = +0.0348 [+0.015, +0.055]   partial = +0.0304 [+0.010, +0.050]  |  J          r = +0.0178 [-0.002, +0.037]   partial = -0.0047 [-0.025, +0.015]  | BF H1 363, H2a 16.2, H2b 16.2
('code', 'a', 'V2'):  W          r = +0.0409 [+0.021, +0.061]   partial = +0.0261 [+0.006, +0.046]  |  J          r = +0.0331 [+0.013, +0.052]   partial = +0.0101 [-0.010, +0.030]  | BF H1 1904, H2a 3.2, H2b 3.2

--out--
('code', 'a', 'V1+V2'):  W          r = +0.0322 [+0.012, +0.052]   partial = +0.0335 [+0.013, +0.053]  |  J          r = +0.0095 [-0.011, +0.029]   partial = -0.0131 [-0.033, +0.006]  | BF H1 201, H2a 52.1, H2b 52.1
('code', 'b', 'main'):  W          r = +0.0352 [+0.015, +0.055]   partial = +0.0128 [-0.007, +0.033]  |  J          r = +0.0411 [+0.021, +0.060]   partial = +0.0246 [+0.005, +0.044]  | BF H1 411, H2a 0.4, H2b 0.4
('code', 'b', 'V1'):  W          r = +0.0348 [+0.015, +0.055]   partial = +0.0303 [+0.010, +0.050]  |  J          r = +0.0178 [-0.002, +0.037]   partial = -0.0046 [-0.025, +0.015]  | BF H1 363, H2a 16.0, H2b 16.0

--out--
('code', 'b', 'V2'):  W          r = +0.0408 [+0.021, +0.061]   partial = +0.0261 [+0.006, +0.046]  |  J          r = +0.0330 [+0.013, +0.052]   partial = +0.0100 [-0.010, +0.030]  | BF H1 1904, H2a 3.3, H2b 3.3
('code', 'b', 'V1+V2'):  W          r = +0.0322 [+0.012, +0.052]   partial = +0.0334 [+0.013, +0.053]  |  J          r = +0.0096 [-0.011, +0.029]   partial = -0.0130 [-0.033, +0.006]  | BF H1 198, H2a 51.4, H2b 51.4

other fonts
Arimo lightened (main) main   W          r = +0.0363 [+0.016, +0.056]   partial = +0.0146 [-0.005, +0.035]  |  J          r = +0.0404 [+0.020, +0.060]   partial = +0.0229 [+0.003, +0.043]  | BF H1 518, H2a 0.6, H2b 0.6

--out--
Arimo lightened (main) V1
[... 276 more lines not kept]
```

**Agent calls Bash**

```bash
cat letter_models.py; awk '/^findings:/{p=1} /^verifications:/{p=0} p' taylor-2025-01.yaml
```

```
"""Letter images and model RDMs: Jaccard, Wasserstein and Gromov-Wasserstein distance (Taylor et al. 2025).

"M" and "G" are the definitions in the opening comment of claims/taylor-2025.yaml (Methods, Model RDMs and
Analyses of Geometric Invariance; Supplement A; the paper's 00_get_orth_model_rdms.py as the claims file reports it).

THE FONT IS A STAND-IN. The paper's Arial Light (Arial-Lgt.ttf) is in the authors' GIN repository, which refused
every request in the first two author runs (HTTP 403), and is not free. The fourth notebook uses it (authors_repo.py). The main stand-in is Arimo, an open font
drawn to Arial's metrics, made lighter along its own weight axis: each outline point is moved from the regular weight by
0.73 of the step from bold to regular, continued in the same direction (`lighten`). The amount makes the mean ink per
letter equal to that in the paper's Supplementary Figure 8 (letter size, pixel sums at 250 pixels, read from the figure
while preparing). This replaces the first round's stand-in, Arimo with its strokes eroded by 0.0134 em on every side, which
also shortened the letters. Over the 30 letters the ink of the lightened font agrees better with the figure (rank
correlation 0.99 against 0.98; spread of the ratio 4.2% against 5.5%). It was chosen on those numbers alone, before it was
compared with neural data. The other fonts are shown as variants.

Assumption on the optimiser (G): for a given transport plan the best rotation, scale and translation of the point
cloud are found with Nelder-Mead, and the plan is solved again, until the distance stops falling. The starting values are
the paper's five equidistant ones for rotation and scale; translation starts where the centres of mass meet (T alone also
at the cross-correlation peak). The paper runs Nelder-Mead on the exact distance itself. Both minimise the same quantity.
The default position is always allowed, so the smaller of the distance found and the default distance is kept.
[... 464 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,re,subprocess,glob
n=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
t=n(open('paper/10.1162-nol.a.19.txt').read())
try:
    s=subprocess.run(['pdftotext',glob.glob('paper/*.pdf')[0],'-'],capture_output=True,text=True).stdout
except Exception as e:
    print(e); s=''
    try:
        import pypdf; s=' '.join(p.extract_text() for p in pypdf.PdfReader(glob.glob('paper/*.pdf')[0]).pages)
    except Exception as e: print(e)
print(len(s)); S=n(s)
a=yaml.safe_load(open('taylor-2025-01.yaml')); C={c['id']:c for c in yaml.safe_load(open('taylor-2025.yaml'))['claims']}
P=[o for o in a['outcomes'] if 'proposed' in o]; print(len(P))
for o in P:
    q=n(C[o['claim']]['quote']); print(o['claim'],o['outcome'],'->',o['proposed']['outcome'],'main',q in t,'supp',q in S)
for k in ['phonological variables','very similar results','biased']:
    for m in re.finditer(k,s): print('..',s[max(0,m.start()-300):m.end()+300].replace('\n',' '))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

**Round 3 verification, taylor-2025-01**

The attempt record holds 10 proposed changes among its 33 outcomes. **I agree with none of them. All ten verified outcomes should stand for now.**

The reason is the same for all ten: the analysis behind them did not run in the re-executed notebook. This is a lack of evidence, not evidence that the proposed outcomes are wrong.

Cell numbers are 0-based. A = `arial_light_and_networks`, R = `reproduce_taylor_2025`, G = `geometric_variants`.

## 1. What the re-executed notebook shows

- **The server refused again.** A1 prints "the authors' repository answered HTTP 403" for tries 1 to 4 of 4.
- **Nothing was computed.** The other ten code cells (A2, A4, A5, A8, A11, A14, A17, A20, A23, A26) print only "NOT RUN: the authors' server refused the repository…". There are no distances, fits, figures or outcome table.
- **The proposed numbers appear only as typed text.** They are in A6, A9, A12, A15, A18, A21, A24 and A27, and in the record. I cannot trace any of them to the data.
- **The cells the record cites are empty of results.** These are `arial-light-planned` (A11), `arial-light-controls` (A17), `arial-light-geometry` (A20) and `arial-light-networks` (A23).

## 2. Proposed changes

| Claim | Proposed outcome | Agree | My outcome | Reason |
|---|---|---|---|---|
| fig4-jaccard-correlation | partially reproduced | no | not reproduced | A11 did not run. The 0.040 against 0.048 is only in A12. The executed main analysis has Jaccard 0.0402 above Wasserstein 0.0363 (R29). The four other stand-in fonts would give partial (R29), so the proposal is plausible. |
| fig4-partial-wasserstein | reproduced | no | partially reproduced | A11 did not run. The 0.030 (0.010 to 0.049) is only in A12. The executed main analysis gives 0.0146 with an HDI that includes zero (R29). All four other fonts meet the full criterion (R29), so this is plausible too. |
| fig4-h2-wasserstein-above-jaccard | partially reproduced | no | not reproduced | A11 did not run. The Bayes factors of 2.8 are only in A12. The executed main analysis gives 0.55 for both (R29). The other fonts give 1.8 to 10.6, which would be partial. |
| supp-f-prior-sensitivity | reproduced | no | not reproduced | A11 did not run. "All 50 values" is only in A12. The executed sweep holds for 0 of 50 (R47). No sweep with another font was executed with concatenated samples. |
| supp-d-no-phonological-effect | not reproduced | no | reproduced | A17 did not run. The HDI of 0.002 to 0.041 is only in A18. In the executed main analysis all four HDIs include zero (R74). The lower bound is close to zero, so this needs the printed output. |
| supp-d-all-channels-similar | reproduced | no | partially reproduced | A17 did not run. The negative Jaccard partial is only in A18, and is 0.0002 or less in size. The executed value is +0.0015, so part (b) fails (R77). The four other fonts give the pattern (R77). |
| fig7-invariance-no-gain-poi | reproduced | no | not reproduced | A20 did not run. "No variant above" is only in A21. In the executed run Jaccard RS lies wholly above "-" by about 0.006 with all five seeds (G7). Roboto Light also fails, so other fonts do not support the change. |
| fig8-anns-similar-to-wasserstein | reproduced | no | blocked (other) | A23 did not run, so the six networks' RDMs were not read in this execution. With the two public networks, the best ResNet-50 layer overlaps Wasserstein in neither window (G25). |
| fig8-architectures-compared | reproduced | no | blocked (other) | A23 did not run. The training-set ranges (0.008 and 0.009 against 0.032 and 0.065) are only in A24. The public networks cannot test that part. |
| fig8-deep-not-final-layers | reproduced | no | blocked (other) | A23 did not run. "8 of 12" is only in A24. In the main analysis of the public networks, one of four cases qualifies (G25). |

## 3. The code and the criteria

I read the unexecuted code to see whether a successful run could settle these claims.

- **Criteria.** The outcome rules in A11, A17, A20 and A23 match the claims file for all ten claims. I found no error that would change an outcome.
- **Choice of font.** Arial Light is the paper's font and the one the claims file names. The choice is justified without reference to the result.
- **Rule for equal correlation peaks.** A3 adds a new alignment rule, said to come from the authors' code. A11 would separate its effect from the font's by rerunning the stand-in font with it. That output is missing, so "the font caused the failures" (A12) is also unverified.
- **supp-d-all-channels-similar.** Even if confirmed, this would meet the criterion by almost nothing. A18 says half the draws are above zero. The outcome should say so.
- **fig8-deep-not-final-layers.** By A24's own text it would hold only under reading (a). At 150 to 225 ms it holds in 2 of 6 cases.

**Claims file.** I found no misreading of the paper for these ten claims. Eight quotes are in the supplied main text. The two Supplement D quotes are in the PDF, which I could not extract here, so I did not recheck them.

## 4. Statements to correct

These follow from the same missing output:

- **README and record.** Both say the server answered in the third author run. Neither says that it refused in the re-execution, so the cited cells show no result.
- **Unchanged claims.** Many responses in the record say the test "was repeated with the paper's own font… which gives the same outcome". No executed output shows this.
- **Neural RDMs.** The statement that the authors' neural RDMs match averaged samples in all 15 participants has no output (A8). It is in the README, several outcome notes and one finding.
- **Findings.** Four findings cite `authors-neural-rdms` or `geometry-fonts`, which are empty. The mislabelled letters and the two-font Jaccard variants rest on them entirely. The averaging and excluded-epochs findings rest on them in part. The noise-ceiling evidence for averaging was executed and still stands.

## 5. What would settle it

The ten changes can be reviewed once a re-executed notebook shows the outputs of A4, A5, A11, A17, A20, A23 and A26. This needs a run in which the server answers, or a copy of the needed files at the cited commit, with checksums, that the re-execution can read. Until then the changes should stay out of the outcomes.

## End of run

17 turns, 1 minutes, $1.12 at API prices, result: success.
