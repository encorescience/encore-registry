# racz-2025 · author-revise-1 · run 52107150487

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git log --oneline | head -3; ls; ls -la entries/racz-2025 paper transcripts/racz-2025; cat transcripts/racz-2025/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/514d3ab2-2f92-42c3-bcd4-c7d95def6cd2/tool-results/bxm3qu586.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

```
Sun Dec 27 12:27:40 UTC 2026
21cdfce8 Agent run on racz-2025: verifier-1 (success)
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,420p docs/protocol.md | cut -c1-1500
```

```
Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
variant. When more sources disagree (the Methods, the analysis code, the
stimulus software), the Methods come first, then the paper's analysis code,
then other software.

### 3. Write the claims file

Write `claims/<paper>.yaml`, one file for the paper, across all its datasets. Its opening comment
says which text was read (the version of record or a preprint version, and the
supplement), and describes the data the paper used: the subjects, sessions,
conditions and measured variables, as the paper reports them, so that the
author can find them in the dataset.

   - One claim per finding, at the level of a figure panel or a reported
     number when the full text is available. Cover the paper's main findings,
     including those the dataset cannot test.
   - `statement`: the finding in words. `source`: where the paper shows it,
[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,900p docs/protocol.md | cut -c1-1500
```

```
the notes. The outcome is the one under the claim's own seed: the criterion
  is applied as it is written. When the five do not all give that outcome,
  set `seed_sensitive: true` on the outcome (step 5).
- **Put loading and reusable measures in a helper module**, so later notebooks
  on the dataset can import it. Say in its docstring where a parameter comes
  from: the claim's criterion (which cites the paper or its code), the
  passage of the paper it was taken from (author, step 1.6), an assumption
  (say what and why), or a standard choice for a detail that cannot change a
  result (say so).
- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
  Aim for under ten minutes, and keep every notebook under sixty in your own
  run. The verifier's re-run and the pull request's checks allow eighty, as a
  download from the archive can be slower there; that margin is not for
  using. If the analysis
  runs many small model fits, limit linear-algebra threads to one.
- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
  with the agent itself. Read a large file as a stream (decompress and iterate
  over it, or read the slices needed), not whole into memory; hold one large
  file's contents at a time; and run in parallel only as many as fit. A run
  that exhausts the memory ends the whole job, with nothing saved: on
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep racz; ls questions claims targets queue summaries papers executed| grep -i racz; cat entries/racz-2025/README.md entries/racz-2025/entry.yaml; wc attempts/*racz* claims/*racz*
```

```
racz-2025-01.yaml
racz-2025.yaml
racz-2025
# Racz et al. (2025) from Zenodo 14808296

Tests the findings of [Racz et al. (2025)](https://doi.org/10.1038/s41537-025-00568-3) on the raw EEG and clinical
data they deposited as [ZENODO:14808296](https://zenodo.org/records/14808296), 38 patients with schizophrenia (SZ) and
39 healthy controls (HC).

| Claim | From the raw EEG | From the authors' preprocessed EEG |
|---|---|---|
| The groups match in age, sex and education | Reproduced | Not applicable |
| Clinical characteristics of the patients | Reproduced | Not applicable |
| MARA removes about 27 components, no group difference | Partially reproduced | Partially reproduced (27.59, HC 26.68, SZ 28.53) |
| Low and high slopes equal at F5, not at P3 | Not reproduced | Reproduced |
| High range steeper at 36 of 55 channels, HC | Partially reproduced | Reproduced (36) |
| High range steeper at 35 of 55 channels, SZ | Partially reproduced | Reproduced (35) |
| Bimodality strongest over parieto-occipital and central regions | Not reproduced | Reproduced |
| Mean slopes do not differ between groups | Reproduced | Reproduced |
| Broadband slope does not differ | Reproduced | Reproduced |
[... 52 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/racz-2025-01.yaml"
}
```

**Agent calls Bash**

```bash
sed -n 1,270p claims/racz-2025.yaml
```

```
1	schema_version: 3
2	id: racz-2025-01
3	datasets:
4	- archive: zenodo
5	  id: '14808296'
6	  version: '14808296'
7	  doi: 10.5281/zenodo.14808296
8	  relation: primary
9	paper: doi:10.1038/s41537-025-00568-3
10	date: '2026-12-27'
11	entry: racz-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 498 more lines not kept]
```

```
# Claims for Racz et al. (2025), "Reduced temporal variability of cortical excitation/inhibition ratio
# in schizophrenia", Schizophrenia 11, 20, doi:10.1038/s41537-025-00568-3, tested on Zenodo 14808296.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The published open access article as served by Europe PMC (PMC11836122, JATS XML
# flattened), with main text, Table 1, legends and Methods, and its supplement
# (41537_2025_568_MOESM1_ESM.docx, the IRASA theory and Figure S1). There is no PDF under paper/.
# Figures 1, 3, 4 and S1 were viewed as the image files of those figures in the paper's own code
# repository (figures/). A value or count read from an image is marked as such.
#
# Seen of the dataset: its title and its description on the archive. No file list, file or data.
#
# Dataset. The Data availability statement cites https://zenodo.org/records/14808296
# (10.5281/zenodo.14808295), raw EEG with demographic and clinical information.
#
# Data the paper used. 38 patients with schizophrenia (SZ) and 39 healthy controls (HC) enrolled; 8 of
# each excluded for low data quality, leaving 30 SZ and 31 HC. One resting-state recording each, eyes
# closed, two minutes, 64-channel Neuroscan at 1000 Hz, 10-10 locations, linked mastoid reference.
# Also age, sex, years in education, and for SZ illness duration, chlorpromazine (CPZ) equivalent dose
[... 250 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 270,530p claims/racz-2025.yaml
```

```
expected:
    quantity: channels with mu(beta_hi) significantly above mu(beta_lo), SZ
    value: 35
    tolerance: 3.5
    unit: channels of 55
  criterion: As for fig3-bimodality-hc, over the 30 SZ patients. 35 asterisks were counted in the lower
    right map of the Figure 3 image.
- id: fig3-bimodality-topography
  statement: The difference between the high- and low-range slopes is most prominent over
    parieto-occipital and central regions, while spectra over temporal and frontal regions are closer to
    unimodal.
  source: Results, Bimodality of power spectra; Figure 3, right column
  quote: This bimodality could be observed most prominently over parieto-occipital and central regions,
    while EEG spectra over temporal-frontal brain regions were found ... unimodal
  depends_on:
  - fig3-bimodality-hc
  - fig3-bimodality-sz
  criterion: The paper reads this from the maps of Figure 3 and gives no test and no list of channels per
    region. The measures are the figure's own, the channels significant in fig3-bimodality-hc and
    fig3-bimodality-sz and the difference mu(beta_hi) - mu(beta_lo) of the group's mean (or
[... 233 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/racz-2025/ei_slopes.py"
}
```

```
1	"""Time-resolved spectral slopes of resting EEG, after Racz et al. (2025), from Zenodo 14808296.
2	
3	Where the parameters come from. "Claims (P)", "(I)" and so on are the shared methods at the top of
4	claims/racz-2025.yaml, which cite the paper and its code. "Code" is
5	github.com/samuelracz/schizophrenia_EI_variability at CODE_COMMIT.
6	
7	- Participants and epochs: miscellaneous/fnames_times_ec.mat of the code (claims S).
8	- 55 channels, 256 Hz, 0.5 to 100 Hz Butterworth, notches, extended Infomax ICA, MARA, common average:
9	  claims (P). Filter order is open, so `preprocess` takes it: reading (a) is butter(4) run forward and
10	  backward, reading (b) is butter(2) run forward and backward (order 4 in total).
11	- IRASA and the slope fits: claims (I), from amri_sig_fractal.m, amri_sig_filtfft.m, amri_sig_plawfit.m.
12	- Networks: claims (N), from func_map_to_RSN.m.
13	- Resampling filter to 256 Hz, FIR notch length and edge padding: the defaults of EEGLAB's pop_resample
14	  (Kaiser FIR, cutoff 0.9 and transition 0.2 of the new Nyquist limit) and pop_eegfiltnew (Hamming FIR,
15	  order 3.3 / transition width), the functions script_00_preproc_ec_mara.m calls.
16	- Infomax constants: the defaults of EEGLAB's runica (learning rate 0.00065/log(channels), block
17	  5*log(frames), annealing 0.98 above 60 degrees, stop at 1e-7, at most 512 steps).
18	- MARA: features and linear discriminant written after MARA.m at MARA_COMMIT, trained on the plugin's own
19	  files fv_training_MARA.mat and inv_matrix_icbm152.mat, which are read from its repository. The curve
20	  fit uses SciPy's least squares in place of MATLAB's lsqcurvefit.
[... 582 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/racz-2025; ls -la . handover; cat *.json 2>/dev/null | head -c 1500; cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]));a,b=int(sys.argv[2]),int(sys.argv[3]);out=len(sys.argv)>4
for i,c in enumerate(nb['cells'][a:b],a):
    print(f"\n##### {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    if out and c['cell_type']=='code':
        for o in c['outputs']:
            t=o.get('text') or o.get('data',{}).get('text/plain','')
            print('>>>',''.join(t) if o['output_type']!='error' else o)
E
python3 $TMPDIR/show.py reproduce_racz_2025.ipynb 0 24 o | cut -c1-900
```

```
ls: cannot access 'handover': No such file or directory
.:
total 684
drwxr-xr-x 3 runner runner   4096 Dec 27 12:05 .
drwxr-xr-x 3 runner runner   4096 Dec 27 12:27 ..
-rw-r--r-- 1 runner runner    313 Dec 27 12:05 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 27 11:22 .venv
-rw-r--r-- 1 runner runner 675909 Dec 27 12:05 reproduce_racz_2025.ipynb
-rw-r--r-- 1 runner runner    167 Dec 27 12:05 result.json
{
 "entry": "racz-2025",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_racz_2025.ipynb",
   "ok": true,
   "seconds": 2560,
   "error": null
  }
 ]
[... 430 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; python3 $TMPDIR/show.py executed/racz-2025/reproduce_racz_2025.ipynb 24 44 o | cut -c1-1200
```

```
Sun Dec 27 12:27:53 UTC 2026

##### 24 markdown c024 
## table1-groups-matched

> The 30 SZ patients and 31 HC participants of the final sample do not differ in age, in the proportion of women and men, or in years of education.

##### 25 code c025 ['claim:table1-groups-matched']
D = demo.loc[sample].copy()
D["age"], D["edu"] = D.age.astype(float), D.edu_years.astype(float)
f = np.array([[(D.sex[sz] == "f").sum(), (D.sex[sz] == "m").sum()], [(D.sex[hc] == "f").sum(), (D.sex[hc] == "m").sum()]])
c = ss.chi2_contingency(f, correction=False)
print(f"Sex: SZ {f[0, 0]} F / {f[0, 1]} M, HC {f[1, 0]} F / {f[1, 1]} M; chi2 = {c.statistic:.4f}, p = {c.pvalue:.4f}  (paper 11/19, 13/18, 0.1773, 0.6737)")
t = ei.group_test(D.age[hc].values, D.age[sz].values)
print(f"Age: SZ {D.age[sz].mean():.2f} +- {D.age[sz].std():.2f}, HC {D.age[hc].mean():.2f} +- {D.age[hc].std():.2f}; test {t[0]}, statistic {t[3]:.4f}, p = {t[4]:.4f}  (paper 33.07, 33.06, t = -0.0008, p = 0.9993)")
e1, e0 = D.edu[sz].dropna(), D.edu[hc].dropna()
t = ei.group_test(e0.values, e1.values)
print(f"Education: SZ median {e1.median():.1f} [{e1.min():.0f}; {e1.max():.0f}] (n {len(e1)}), HC {e0.median():.1f} [{e0.min():.0f}; {e0.max():.0f}] (n {len(e0)}); test {t[0]}, statistic {t[3]:.4f}, p = {t[4]:.4f}  (paper 16, 16, z = 1.0439, p = 0.2965)")
own = pd.read_excel(ei.CODE + "miscellaneous/demographics_table.xlsx", sheet_name=None)
o1 = own["SZ"].set_index("code").edu_years.astype(float)
[... 245 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/show.py executed/racz-2025/reproduce_racz_2025.ipynb 44 70 o | cut -c1-1500
```

```
<persisted-output>
Output too large (48.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/514d3ab2-2f92-42c3-bcd4-c7d95def6cd2/tool-results/bpp8ycs0b.txt

Preview (first 2KB):
##### 44 code c044 ['claim:fig3-bimodality-topography']
pre = lambda *q: np.array([re.match(r"[A-Z]+", ch.replace("Z", "")).group() in q if ch != "CZ" else "C" in q for ch in ei.CH])
PO, CE = pre("P", "PO", "O"), pre("C", "CP")
TF = {"without FC": pre("FP", "AF", "F", "FT", "T"), "with FC": pre("FP", "AF", "F", "FT", "T", "FC")}
print("Channels:", {"parieto-occipital": int(PO.sum()), "central": int(CE.sum()), **{"temporal-frontal " + k: int(v.sum()) for k, v in TF.items()}}, "; all 55 covered:", bool((PO | CE | TF["with FC"]).all()))
for c in A5 + B5 + CONDS[2:]:
    line, full, po = [], [], []
    for nm, g_ in (("HC", hc), ("SZ", sz)):
        b = bimodal(c, g_)
        d = b["hi"] - b["lo"]
        frac = {k: b["sig"][v].mean() for k, v in {"PO": PO, "C": CE, **TF}.items()}
        dif = {k: d[v].mean() for k, v in {"PO": PO, "C": CE, **TF}.items()}
        p_ = all(frac["PO"] > frac[k] and dif["PO"] > dif[k] for k in TF)
        c_ = all(frac["C"] > frac[k] and dif["C"] > dif[k] for k in TF)
        full.append(p_ and c_)
        po.append(p_)
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/entry.py --help | head -40; cat questions/racz-2025.yaml 2>&1 | head; ls questions | head -3; python3 - <<'E'
import json
s=json.load(open([__import__('glob').glob('schemas/*attempt*')][0][0]))
print(json.dumps(s,indent=0)[:9000])
E
grep -l "round: 1" attempts/*.yaml | head -3; cat executed/racz-2025/.clean-run.json; tail -60 transcripts/racz-2025/author-report.md; nproc; free -g|head -2
```

```
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
[... 567 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py executed/racz-2025/reproduce_racz_2025.ipynb 44 56 o | cut -c1-900 | head -c 29000
```

```
##### 44 code c044 ['claim:fig3-bimodality-topography']
pre = lambda *q: np.array([re.match(r"[A-Z]+", ch.replace("Z", "")).group() in q if ch != "CZ" else "C" in q for ch in ei.CH])
PO, CE = pre("P", "PO", "O"), pre("C", "CP")
TF = {"without FC": pre("FP", "AF", "F", "FT", "T"), "with FC": pre("FP", "AF", "F", "FT", "T", "FC")}
print("Channels:", {"parieto-occipital": int(PO.sum()), "central": int(CE.sum()), **{"temporal-frontal " + k: int(v.sum()) for k, v in TF.items()}}, "; all 55 covered:", bool((PO | CE | TF["with FC"]).all()))
for c in A5 + B5 + CONDS[2:]:
    line, full, po = [], [], []
    for nm, g_ in (("HC", hc), ("SZ", sz)):
        b = bimodal(c, g_)
        d = b["hi"] - b["lo"]
        frac = {k: b["sig"][v].mean() for k, v in {"PO": PO, "C": CE, **TF}.items()}
        dif = {k: d[v].mean() for k, v in {"PO": PO, "C": CE, **TF}.items()}
        p_ = all(frac["PO"] > frac[k] and dif["PO"] > dif[k] for k in TF)
        c_ = all(frac["C"] > frac[k] and dif["C"] > dif[k] for k in TF)
        full.append(p_ and c_)
        po.append(p_)
        line.append(f"{nm} significant PO {frac['PO']:.2f} C {frac['C']:.2f} TF {frac['without FC']:.2f}/{frac['with FC']:.2f}, difference PO {dif['PO']:.2f} C {dif['C']:.2f} TF {dif['without FC']:.2f}/{dif['with FC']:.2f}")
    v = "reproduced" if all(full) else "partially" if all(po) or any(full) else "not reproduced"
    print(f"{NAMES.get(c, c):34s} {v:15s} " + " | ".join(line))
>>> Channels: {'parieto-occipital': 19, 'central': 14, 'temporal-frontal without FC': 16, 'temporal-frontal with FC': 22} ; all 55 covered: True
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py executed/racz-2025/reproduce_racz_2025.ipynb 56 80 o | cut -c1-1500 | head -c 29500
```

```
##### 56 code c056 ['claim:fig4-vn-tendency']
print("VN (paper: mean 0.1299 against 0.1004, t = 2.3317, p = 0.0232, not significant after FDR)")
by_condition("VN", "mean", 0.1299, 0.013, 0.1004, 0.01)
>>> VN (paper: mean 0.1299 against 0.1004, t = 2.3317, p = 0.0232, not significant after FDR)

>>>                              condition test  HC mean  SZ mean   stat      p  p_FDR  HC in tol.  SZ in tol.
                       raw, filter (a)  MWU   0.1368   0.1074 2.1856 0.0288 0.0865        True        True
          raw, filter (a), seed + 1000  MWU   0.1360   0.1075 2.0702 0.0384 0.2040        True        True
          raw, filter (a), seed + 2000  MWU   0.1349   0.1089 1.7672 0.0772 0.2207        True        True
          raw, filter (a), seed + 3000  MWU   0.1381   0.1089 2.1567 0.0310 0.1113        True        True
          raw, filter (a), seed + 4000    t   0.1341   0.1071 2.0240 0.0475 0.1427        True        True
                       raw, filter (b)    t   0.1386   0.1069 2.3499 0.0221 0.0914        True        True
          raw, filter (b), seed + 1000    t   0.1361   0.1063 2.2241 0.0300 0.1073        True        True
          raw, filter (b), seed + 2000    t   0.1367   0.1068 2.2036 0.0315 0.1888        True        True
          raw, filter (b), seed + 3000    t   0.1348   0.1075 2.0112 0.0489 0.1483        True        True
          raw, filter (b), seed + 4000    t   0.1343   0.1073 2.0072 0.0493 0.1480        True        True
                 authors' preprocessed    t   0.1299   0.1004 2.3317 0.0232 0.0695        True        True
         raw, filter (a), authors' ICA    t   0.1355   0.1002 2.7147 0.0087 0.0261        True        True
          raw, authors' filter and ICA    t   0.1313   0.1000 2.4696 0.0164 0.0493        True        True
         raw, authors' filter, own ICA    t   0.1225   0.0997 1.9800 0.0524 0.1048        True        True
[... 354 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A45 '"verifications"' schemas/attempt*.json | tail -60; python3 - <<'E'
import glob,json
s=json.load(open(glob.glob('schemas/*attempt*')[0]))
print(json.dumps(s['properties']['verifications']['items']['properties'].get('findings'))[:1500])
E
for f in $(grep -l "^verifications" attempts/*.yaml | tail -2); do grep -n -A25 "^verifications" $f; done; sed -n '/Statistic/,/Results/p' paper/*.txt | grep -n -i "butterworth\|filter" | head; grep -n -i "butterworth\|high-pass\|IRASA.*filter" paper/*.txt | cut -c1-1200 | head; grep -rn "racz" questions/README.md | head -2; sed -n 1,30p questions/adams-2017.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; ls executed/racz-2025/.venv/bin | head -30; mkdir -p $TMPDIR/dev; cat > $TMPDIR/dev/t1.py <<'E'
import sys,time,resource
sys.path.insert(0,'entries/racz-2025')
import ei_slopes as ei, numpy as np, zlib
t=time.time()
ar=ei.Archive(); ep=ei.read_epoch_list(); lab=ar.labels("sch_002")
tr,iv=ei.fetch(ei.MARA_URL+"fv_training_MARA.mat"),ei.fetch(ei.MARA_URL+"inv_matrix_icbm152.mat")
m=ei.Mara(tr,iv); print("load",time.time()-t)
ei.runica(np.random.default_rng(0).standard_normal((4,2000)),0)
S=zlib.crc32(b"racz-2025/methods-rejected-components")
for pid in list(ep)[:2]+list(ep)[-1:]:
    x=ar.epoch(pid,*ep[pid],lab)
    for r in "a","b","fir":
        t=time.time(); y=ei.filter_epoch(x,r); t1=time.time()-t
        t=time.time(); W,s=ei.runica(y,S); t2=time.time()-t
        t=time.time(); ei.window_slopes(y,[np.eye(55)]*6); print(pid,r,"filt %.1f ica %.1f steps %d slopes6 %.1f"%(t1,t2,s,time.time()-t),flush=True)
E
executed/racz-2025/.venv/bin/python $TMPDIR/dev/t1.py
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev; cd $TMPDIR/dev && curl -sS -o script_00.m https://raw.githubusercontent.com/samuelracz/schizophrenia_EI_variability/c8acc84f7ae4f00ec48b9f9df54ae05dbd317e3e/script_00_preproc_ec_mara.m && cat -n script_00.m | cut -c1-220; cd - >/dev/null; which octave
```

```
Sun Dec 27 12:28:36 UTC 2026
activate
activate.bat
activate.csh
activate.fish
activate.nu
activate.ps1
activate.xsh
activate_this.py
deactivate.bat
debugpy
debugpy-adapter
f2py
fonttools
idna
ipython
ipython3
jsonschema
jupyter
jupyter-dejavu
[... 21 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit.py <<'E'
p='entries/racz-2025/ei_slopes.py'; s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:60]); s=s.replace(a,b)
R('''  fit uses SciPy's least squares in place of MATLAB's lsqcurvefit.
"""''','''  fit uses SciPy's least squares in place of MATLAB's lsqcurvefit.
- Controls on the preprocessing, not in the paper: noise with one known slope through each filter
  (`synthetic_slopes`), component removal found with one filter and applied to the epoch filtered with
  another ("open_a", "open_b" in `participant`), and `participant_controls` (filtering the whole recording
  before the epoch is cut, more ICA seeds and more ICA steps with the authors' filters).
"""''')
R('''        return x[start * fs :, [labels.index(c) for c in CH]].T.astype(float)

''','''        return x[start * fs :, [labels.index(c) for c in CH]].T.astype(float)

    def recording(self, pid, labels, n_channels=69):
        """The 55 analyzed channels of the whole recording (checked against its CRC-32), channels x samples."""
        x = np.frombuffer(self.member(f"{pid}_ec.dat"), "<f4").reshape(-1, n_channels)
        return x[:, [labels.index(c) for c in CH]].T

''')
R('''its notches, no high-pass."""
    y = _pad_fir(x, _resample_fir(32, 125), 32, 125)
''','''its notches, no high-pass. "none" only resamples."""
    y = _pad_fir(x, _resample_fir(32, 125), 32, 125)
    if reading == "none":
        return y
''')
# infomax snapshot
R('def _infomax(X, seed, lrate, block, nochange, maxsteps, annealdeg, anneal, pdfsize):\n','def _infomax(X, seed, lrate, block, nochange, maxsteps, annealdeg, anneal, pdfsize, snap):\n')
R('''        B = np.empty((block, n))
        while step''','''        B, early = np.empty((block, n)), W.copy()
        while step''')
R('''            oldW = W.copy()
            step += 1
''','''            oldW = W.copy()
            step += 1
            if step <= snap:
                early = oldW  # the weights had the run stopped at snap steps
''')
R("            return W, step\n","            return W, step, early\n")
R('''def runica(y, seed):
    """Extended Infomax. Returns the unmixing matrix (weights x sphere) and the number of steps."""''','''def runica(y, seed, maxsteps=512):
    """Extended Infomax. Returns the unmixing matrix (weights x sphere) and the number of steps. With maxsteps
    above EEGLAB's 512 it returns a third value, the matrix the same run had at 512 steps."""''')
R("    W, steps = _infomax(","    W, steps, early = _infomax(")
R("1e-7, 512, 60.0, 0.98, min(6000, T))\n    return W @ S, steps\n","1e-7, maxsteps, 60.0, 0.98, min(6000, T), 512)\n    return (W @ S, steps) if maxsteps == 512 else (W @ S, steps, early @ S)\n")
R('''    W, steps = runica(y, seed)
    bad = mara.artifacts(W, y)
    P = np.eye(len(y)) - np.linalg.pinv(W)[:, bad] @ W[bad]
    return P - P.mean(0), int(bad.sum()), steps
''','''    W, steps = runica(y, seed)
    return *remover(W, y, mara), steps


def remover(W, y, mara):
    """The matrix that removes the components MARA rejects and re-references, and their number."""
    bad = mara.artifacts(W, y)
    P = np.eye(len(y)) - np.linalg.pinv(W)[:, bad] @ W[bad]
    return P - P.mean(0), int(bad.sum())
''')
R('''def gain(a, y0):''','''def agreement(a, y):
    """Median over channels of the correlation between two cleaned epochs, 1 to 45 Hz."""
    q = butter(4, (1, 45), "band", fs=FS, output="sos")
    a, y = (sosfiltfilt(q, v, axis=1)[:, FS:-FS] for v in (a, y))
    return float(np.median([np.corrcoef(p, r)[0, 1] for p, r in zip(a, y)]))


def gain(a, y0):''')
R('''    r["r2_band"] = explained(a, y0, (1, 45))
''','''    r["r2_band"] = explained(a, y0, (1, 45))
    first = {}
''')
R('''        proj = [c[0] for c in C] + [mixture(a, y)]
        for name, o in zip([f"{reading}{i}" for i in range(len(C))] + ["mix_" + reading], window_slopes(y, proj)):
            r[name] = o  # one per seed, and one with the authors' own component removal
''','''        r["agree_" + reading] = [agreement(a, c[0] @ y) for c in C]
        proj = {f"{reading}{i}": c[0] for i, c in enumerate(C)}
        proj["mix_" + reading] = mixture(a, y)  # the authors' own component removal
        if reading == "fir":  # components found with the Butterworth filter, slopes on an epoch it did not touch
            proj.update({"open_" + k: P for k, P in first.items()})
        first[reading] = C[0][0]
        r.update(zip(proj, window_slopes(y, list(proj.values()))))
''')
R('''def run_all(archive, labels, epochs, seeds, train, inv, workers=4, readers=3, log=print):
    """Stream every participant's epoch (threads) and analyze it (processes). Raw epochs are not kept."""
''','''def participant_controls(pid, x, start, stop, seeds, long_steps=2048):
    """Controls of one participant. x: the whole recording (55 channels, 1000 Hz). "full_a" and "full_b": the
    recording is filtered whole and the epoch cut from it afterwards. "fir0" and so on: the authors' filters
    on the cut epoch, one ICA per seed. "fir_long": the first of them continued to long_steps."""
    t1 = time.time()
    r = {"pid": pid}
    for k in ("a", "b"):
        y = filter_epoch(x, k)[:, start * FS : stop * FS]
        P, n, steps = cleaner(y, seeds[0], _mara)
        r["full_" + k], r["removed_full_" + k] = window_slopes(y, [P])[0], n
    y = filter_epoch(x[:, start * 1000 : stop * 1000].astype(float), "fir")
    W, steps, early = runica(y, seeds[0], long_steps)
    C = [remover(early, y, _mara) + (min(steps, 512),)] + [cleaner(y, s, _mara) for s in seeds[1:]]
    L = remover(W, y, _mara)
    r["removed_fir"], r["steps_fir"] = [c[1] for c in C], [c[2] for c in C]
    r["removed_fir_long"], r["steps_fir_long"] = L[1], steps
    names = [f"fir{i}" for i in range(len(C))] + ["fir_long"]
    r.update(zip(names, window_slopes(y, [c[0] for c in C] + [L[0]])))
    r["seconds"] = time.time() - t1
    return r


def noise(beta, seed, seconds=30, fs=1000):
    """55 channels of Gaussian noise whose power falls as frequency to the power -beta, cut from a series more
    than four times as long."""
    n = 2 ** int(np.ceil(np.log2(4 * seconds * fs)))
    z = np.random.default_rng(seed).standard_normal((2, len(CH), n // 2 + 1))
    f = np.arange(n // 2 + 1) / n * fs
    f[0] = np.inf
    v = sfft.irfft((z[0] + 1j * z[1]) * f ** (-beta / 2), n, axis=1)
    return v[:, n // 2 : n // 2 + seconds * fs]


def synthetic_slopes(job):
    """job: (true slope, filter, seed). Low- and high-range slope of each channel, averaged over windows."""
    beta, reading, seed = job
    o = window_slopes(filter_epoch(noise(beta, seed), reading))
    return o["lo"].mean(1), o["hi"].mean(1)


def run_synthetic(jobs, workers=4):
    with cf.ProcessPoolExecutor(workers, mp.get_context("fork")) as pool:
        return dict(zip(jobs, pool.map(synthetic_slopes, jobs)))


def run_all(archive, labels, epochs, seeds, train, inv, workers=4, readers=3, log=print, controls=False):
    """Stream every participant's epoch (threads) and analyze it (processes). Raw epochs are not kept. With
    controls, the whole recording is read and participant_controls is run, seeds being a list."""
''')
R('''                x, a = archive.epoch(pid, *epochs[pid], labels), read_author_edf(pid)
                r = pool.submit(participant, pid, x, a, seeds).result()
''','''                if controls:
                    r = pool.submit(participant_controls, pid, archive.recording(pid, labels), *epochs[pid], seeds).result()
                else:
                    x, a = archive.epoch(pid, *epochs[pid], labels), read_author_edf(pid)
                    r = pool.submit(participant, pid, x, a, seeds).result()
''')
R('''def network_measure(slopes, stat):
    """slopes: participants x 55 x 12. Mean over a network's channels per window, then mean or SD in time."""
''','''def network_measure(slopes, stat):
    """slopes: participants x 55 x windows. Mean over a network's channels per window, then mean or SD in time."""
''')
open(p,'w').write(s)
E
python3 $TMPDIR/dev/edit.py
cat > $TMPDIR/dev/cache.py <<'E'
import sys,time,pickle,concurrent.futures as cf
sys.path.insert(0,'entries/racz-2025'); import ei_slopes as ei
D=sys.argv[1]; T=time.time()
def tm(n,f):
    t=time.time(); r=f(); print(n,round(time.time()-t,1),flush=True); return r
ar=tm("zip",ei.Archive); ep=tm("ep",ei.read_epoch_list); lab=tm("lab",lambda:ar.labels("sch_002"))
tr=tm("tr",lambda:ei.fetch(ei.MARA_URL+"fv_training_MARA.mat")); iv=tm("iv",lambda:ei.fetch(ei.MARA_URL+"inv_matrix_icbm152.mat"))
P=list(ep); P=[P[0],P[20],P[40],P[60]]
with cf.ThreadPoolExecutor(4) as ex:
    X=dict(zip(P,ex.map(lambda p:tm(p,lambda:(ar.recording(p,lab),ei.read_author_edf(p))),P)))
pickle.dump((ep,lab,tr,iv,X),open(D+"/c.pkl","wb")); print(time.time()-T)
E
executed/racz-2025/.venv/bin/python $TMPDIR/dev/cache.py $TMPDIR/dev; date -u
```

```
zip 133.4
ep 0.2
lab 10.1
tr 0.2
iv 0.3
sch_113 25.2
sch_033 30.7
sch_333 33.0
sch_002 35.4
179.718323469162
Sun Dec 27 12:40:20 UTC 2026
```

**Agent calls Bash**

```bash
D=$TMPDIR/dev; mkdir -p $D/old; git show HEAD:entries/racz-2025/ei_slopes.py > $D/old/ei_old.py
cat > $D/ta.py <<'E'
import sys,time,pickle
sys.path[:0]=['entries/racz-2025',sys.argv[1]+'/old']; import ei_slopes as ei, ei_old, numpy as np, zlib
S=zlib.crc32(b"racz-2025/methods-rejected-components")
ep,lab,tr,iv,X=pickle.load(open(sys.argv[1]+"/c.pkl","rb"))
pid=sys.argv[2]; x,a=X[pid]; s,e=ep[pid]
ei._init_worker(tr,iv); ei_old._init_worker(tr,iv)
xe=x[:,s*1000:e*1000].astype(float)
if sys.argv[3]=="old":
    r=ei_old.participant(pid,xe,a,{"a":[S],"fir":[S]}); n=ei.participant(pid,xe,a,{"a":[S],"fir":[S]})
    print("same as before:",all(np.array_equal(r[c][b],n[c][b]) for c in("a0","fir0","mix_a","authors") for b in("lo","hi")), r["seconds"],n["seconds"])
    print({k:n[k] for k in n if k.startswith(("agree","r2","removed","steps"))})
    for c in ("a0","open_a","fir0","mix_a","mix_fir","authors"): print(c,n[c]["lo"].mean().round(3),n[c]["hi"].mean().round(3))
else:
    r=ei.participant_controls(pid,x,s,e,[S,S+1000]); print({k:r[k] for k in r if k.startswith(("rem","steps","sec"))})
    for c in ("full_a","full_b","fir0","fir1","fir_long"): print(c,r[c]["lo"].mean().round(3),r[c]["hi"].mean().round(3))
E
cat > $D/ts.py <<'E'
import sys,time; sys.path.insert(0,'entries/racz-2025'); import ei_slopes as ei, zlib
t=time.time(); S=zlib.crc32(b"racz-2025/fig3-bimodality-hc")
J=[(b,r,S) for b in (1.0,1.5) for r in ("none","a","b","fir")]
for k,(l,h) in ei.run_synthetic(J,2).items(): print(k[:2],l.mean().round(3),h.mean().round(3),l.std().round(3),h.std().round(3))
print(time.time()-t)
E
P=executed/racz-2025/.venv/bin/python
(time $P $D/ta.py $D sch_002 old) >$D/o1 2>&1 & (time $P $D/ta.py $D sch_002 new) >$D/o2 2>&1 & $P $D/ts.py >$D/o3 2>&1 & wait; cat $D/o1 $D/o2 $D/o3
```

```
same as before: True 49.25035357475281 33.668811082839966
{'removed_authors': 22, 'r2_band': np.float64(0.9975893959954786), 'r2_a': np.float64(0.8036162967270926), 'removed_a': [12], 'steps_a': [238], 'agree_a': [0.9065687162146563], 'r2_fir': np.float64(0.9846024001529374), 'removed_fir': [29], 'steps_fir': [512], 'agree_fir': [0.8029995336558006]}
a0 0.242 2.337
open_a 0.64 2.113
fir0 0.564 1.588
mix_a 0.212 2.004
mix_fir 0.518 1.789
authors 0.513 1.792

real	1m26.225s
user	1m24.720s
sys	0m0.959s
{'removed_full_a': 9, 'removed_full_b': 11, 'removed_fir': [29, 28], 'steps_fir': [512, 512], 'removed_fir_long': 29, 'steps_fir_long': 686, 'seconds': 69.25425744056702}
full_a 0.246 2.35
full_b 0.171 2.37
fir0 0.564 1.588
fir1 0.572 1.616
fir_long 0.564 1.586

real	1m12.537s
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
D=$TMPDIR/dev
cat > $D/full.py <<'E'
import sys,time,pickle
sys.path.insert(0,'entries/racz-2025'); import ei_slopes as ei, zlib
D,mode=sys.argv[1:3]; S=zlib.crc32(b"racz-2025/methods-rejected-components")
ep0,lab,tr,iv,_=pickle.load(open(D+"/c.pkl","rb")); del _
ar=ei.Archive(); P=list(ep0); out=[]; t=time.time()
for i in range(0,61,16):
    ep={p:ep0[p] for p in P[i:i+16]}
    sd=[S+1000*k for k in range(5)]
    out+=ei.run_all(ar,lab,ep,{"a":[S],"b":[S],"fir":[S]} if mode=="main" else sd,tr,iv,workers=2,readers=2,controls=mode!="main",log=lambda *a:0)
    pickle.dump(out,open(f"{D}/res_{mode}.pkl","wb")); print(mode,len(out),round((time.time()-t)/60,1),flush=True)
E
P=executed/racz-2025/.venv/bin/python
$P $D/full.py $D main >$D/f1 2>&1 & $P $D/full.py $D controls >$D/f2 2>&1 & wait; cat $D/f1 $D/f2; date -u
```

```
entries/racz-2025/ei_slopes.py:375: RuntimeWarning: overflow encountered in power
  f = lambda p, x: np.exp(p[0]) / x ** np.exp(p[1]) - p[2]
entries/racz-2025/ei_slopes.py:375: RuntimeWarning: overflow encountered in power
  f = lambda p, x: np.exp(p[0]) / x ** np.exp(p[1]) - p[2]
main 16 10.0
entries/racz-2025/ei_slopes.py:375: RuntimeWarning: overflow encountered in power
  f = lambda p, x: np.exp(p[0]) / x ** np.exp(p[1]) - p[2]
entries/racz-2025/ei_slopes.py:375: RuntimeWarning: overflow encountered in power
  f = lambda p, x: np.exp(p[0]) / x ** np.exp(p[1]) - p[2]
main 32 20.9
entries/racz-2025/ei_slopes.py:375: RuntimeWarning: overflow encountered in power
  f = lambda p, x: np.exp(p[0]) / x ** np.exp(p[1]) - p[2]
entries/racz-2025/ei_slopes.py:375: RuntimeWarning: overflow encountered in power
  f = lambda p, x: np.exp(p[0]) / x ** np.exp(p[1]) - p[2]
main 48 31.9
entries/racz-2025/ei_slopes.py:375: RuntimeWarning: overflow encountered in power
  f = lambda p, x: np.exp(p[0]) / x ** np.exp(p[1]) - p[2]
entries/racz-2025/ei_slopes.py:375: RuntimeWarning: overflow encountered in power
  f = lambda p, x: np.exp(p[0]) / x ** np.exp(p[1]) - p[2]
main 61 39.7
[... 19 more lines not kept]
```

**Agent**

Both passes are done. Before editing I need the summary section.

**Agent calls Bash**

```bash
date -u; python3 $TMPDIR/show.py entries/racz-2025/reproduce_racz_2025.ipynb 72 80; python3 - <<'E'
import json
nb=json.load(open('entries/racz-2025/reproduce_racz_2025.ipynb'))
print(len(nb['cells']),nb['metadata'],nb['nbformat_minor'],nb['cells'][6])
E
```

```
Sun Dec 27 13:40:26 UTC 2026

##### 72 markdown c072 
**Result: not reproduced.** The correlation is negative but weaker and not significant, Spearman r = -0.2445 (p = 0.1929) with filter (a) and -0.1933 (p = 0.3060) with (b), and -0.1933 to -0.2445 over all ten seed runs. Complete cases and the authors' table of confounders give the same outcome. The authors' preprocessed EEG with their table gives the paper's r = -0.3989 (p = 0.0290); with the dataset's CPZ doses in place of the shifted ones it is -0.4154 (p = 0.0225), so the row shift does not carry the finding. The raw EEG with the authors' component removal gives -0.3851 and -0.4305. The choice of components decides this result.

##### 73 markdown c073 
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

| Claim | Outcome | From the authors' preprocessed EEG |
|---|---|---|
| table1-groups-matched | reproduced | not applicable |
| table1-clinical-characteristics | reproduced | not applicable |
| methods-rejected-components | partially reproduced | partially (27.59, HC 26.68, SZ 28.53) |
| fig1-representative-slopes | not reproduced | reproduced |
| fig3-bimodality-hc | partially reproduced | reproduced (36) |
| fig3-bimodality-sz | partially reproduced | reproduced (35) |
| fig3-bimodality-topography | not reproduced | reproduced |
| mean-slopes-no-group-difference | reproduced | reproduced |
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/q.py <<'E'
import sys,pickle; sys.path.insert(0,'entries/racz-2025'); import ei_slopes as ei, numpy as np, scipy.stats as ss
D=sys.argv[1]; m=pickle.load(open(D+"/res_main.pkl","rb")); k=pickle.load(open(D+"/res_controls.pkl","rb"))
assert [r["pid"] for r in m]==[r["pid"] for r in k]
sz=np.array([r["pid"]<"sch_100" for r in m]); hc=~sz
def rep(R,c):
    lo,hi=(np.stack([r[c][b] for r in R]) for b in("lo","hi")); o=[]
    for g in(hc,sz):
        t=[ei.paired_test(lo[g][:,j].mean(1),hi[g][:,j].mean(1)) for j in range(55)]
        q=ei.fdr([x[3] for x in t]); d=np.array([x[2]>x[1] for x in t]); o+=[int(((q<.05)&d).sum()),int(d.sum())]
    v=ei.network_measure(hi,"sd"); T=[ei.group_test(v[hc,j],v[sz,j]) for j in range(6)]; q=ei.fdr([t[4] for t in T])
    v2=ei.network_measure(hi[:,:,1:-1],"sd"); T2=[ei.group_test(v2[hc,j],v2[sz,j])[4] for j in range(6)]
    print(f"{c:9s} bimod {o} lo {lo[hc].mean():.2f}/{lo[sz].mean():.2f} hi {hi[hc].mean():.2f}/{hi[sz].mean():.2f} | DA {T[2][1]:.4f} {T[2][2]:.4f} p {T[2][4]:.4f} q {q[2]:.4f} VN {T[0][4]:.4f} SM {T[1][4]:.4f} | noedge",np.round(T2,3))
for c in("a0","b0","fir0","mix_a","mix_b","mix_fir","open_a","open_b","authors"): rep(m,c)
for c in("full_a","full_b","fir0","fir1","fir2","fir3","fir4","fir_long"): rep(k,c)
for n in("a","b","fir"): print(n,"agree",np.median([r["agree_"+n][0] for r in m]).round(3),np.percentile([r["agree_"+n][0] for r in m],[5,95]).round(3))
for n in("full_a","full_b","fir_long"):
    x=np.array([r["removed_"+n] for r in k]); print(n,x.mean(),x[hc].mean(),x[sz].mean())
print("fir removed",np.mean([r["removed_fir"] for r in k],0),"at limit",(np.array([r["steps_fir"] for r in k])>=512).sum(0),"long steps max",max(r["steps_fir_long"] for r in k),sum(r["steps_fir_long"]>=2048 for r in k))
E
executed/racz-2025/.venv/bin/python $TMPDIR/dev/q.py $TMPDIR/dev
```

```
a0        bimod [55, 55, 55, 55] lo 0.59/0.53 hi 1.85/1.68 | DA 0.1300 0.1008 p 0.0260 q 0.0865 VN 0.0288 SM 0.0957 | noedge [0.033 0.096 0.09  0.27  0.475 0.344]
b0        bimod [55, 55, 55, 55] lo 0.56/0.48 hi 1.91/1.76 | DA 0.1287 0.1008 p 0.0295 q 0.0885 VN 0.0217 SM 0.1683 | noedge [0.025 0.234 0.132 0.599 0.512 0.276]
fir0      bimod [0, 22, 0, 20] lo 1.19/1.09 hi 1.18/1.07 | DA 0.1077 0.0848 p 0.0310 q 0.0931 VN 0.0501 SM 0.0096 | noedge [0.049 0.01  0.017 0.062 0.407 0.217]
mix_a     bimod [55, 55, 55, 55] lo 0.65/0.58 hi 1.59/1.47 | DA 0.1210 0.0870 p 0.0085 q 0.0261 VN 0.0087 SM 0.0346 | noedge [0.111 0.06  0.018 0.16  0.153 0.06 ]
mix_b     bimod [55, 55, 55, 55] lo 0.57/0.49 hi 1.67/1.55 | DA 0.1197 0.0858 p 0.0074 q 0.0447 VN 0.0384 SM 0.0384 | noedge [0.121 0.058 0.018 0.187 0.157 0.064]
mix_fir   bimod [34, 55, 31, 55] lo 1.04/0.93 hi 1.40/1.27 | DA 0.1271 0.0959 p 0.0079 q 0.0476 VN 0.0164 SM 0.0322 | noedge [0.207 0.087 0.024 0.143 0.194 0.16 ]
open_a    bimod [46, 54, 43, 54] lo 1.13/1.06 hi 1.65/1.48 | DA 0.1250 0.1007 p 0.0485 q 0.1593 VN 0.0541 SM 0.0796 | noedge [0.059 0.114 0.068 0.289 0.569 0.355]
open_b    bimod [45, 54, 43, 54] lo 1.14/1.05 hi 1.64/1.48 | DA 0.1273 0.1016 p 0.0366 q 0.1097 VN 0.0325 SM 0.1821 | noedge [0.045 0.289 0.151 0.559 0.282 0.217]
authors   bimod [36, 54, 35, 55] lo 1.02/0.92 hi 1.40/1.27 | DA 0.1264 0.0955 p 0.0082 q 0.0493 VN 0.0232 SM 0.0398 | noedge [0.24  0.096 0.024 0.212 0.188 0.155]
full_a    bimod [55, 55, 55, 55] lo 0.62/0.53 hi 1.87/1.70 | DA 0.1209 0.0883 p 0.0358 q 0.0979 VN 0.0074 SM 0.0489 | noedge [0.009 0.093 0.121 0.177 0.337 0.383]
full_b    bimod [55, 55, 55, 55] lo 0.55/0.48 hi 1.94/1.76 | DA 0.1231 0.0939 p 0.0198 q 0.0667 VN 0.0222 SM 0.0489 | noedge [0.044 0.077 0.056 0.323 0.549 0.264]
fir0      bimod [0, 22, 0, 20] lo 1.19/1.09 hi 1.18/1.07 | DA 0.1077 0.0848 p 0.0310 q 0.0931 VN 0.0501 SM 0.0096 | noedge [0.049 0.01  0.017 0.062 0.407 0.217]
fir1      bimod [0, 31, 0, 22] lo 1.17/1.09 hi 1
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit2.py <<'E'
p='entries/racz-2025/ei_slopes.py'; s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
R('''        r["agree_" + reading] = [agreement(a, c[0] @ y) for c in C]
''','''        r["agree_" + reading] = [agreement(a, c[0] @ y) for c in C]
        r["agree_none_" + reading] = agreement(a, y - y.mean(0))  # nothing removed, only re-referenced
        if len(C) > 1:  # what another random start changes, as a reference
            r["agree_seeds_" + reading] = agreement(C[0][0] @ y, C[1][0] @ y)
''')
R('''    r["removed_fir_long"], r["steps_fir_long"] = L[1], steps
''','''    r["removed_fir_long"], r["steps_fir_long"] = L[1], steps
    r["agree_seeds_fir"], r["agree_long_fir"] = agreement(C[0][0] @ y, C[1][0] @ y), agreement(C[0][0] @ y, L[0] @ y)
''')
open(p,'w').write(s)
E
python3 $TMPDIR/dev/edit2.py
cat > $TMPDIR/dev/seeds.py <<'E'
import sys,time,pickle,json
sys.path.insert(0,'entries/racz-2025'); import ei_slopes as ei, zlib, numpy as np
D=sys.argv[1]; S=zlib.crc32(b"racz-2025/methods-rejected-components")
ep0,lab,tr,iv,_=pickle.load(open(D+"/c.pkl","rb")); del _
ar=ei.Archive(); pickle.dump(ar.positions("sch_002"),open(D+"/pos.pkl","wb"))
P=list(ep0); out=[]; t=time.time(); sd=[S+1000*k for k in range(1,5)]
for i in range(0,61,21):
    out+=ei.run_all(ar,lab,{p:ep0[p] for p in P[i:i+21]},{"a":sd,"b":sd},tr,iv,log=lambda *a:0)
    pickle.dump(out,open(D+"/res_seeds.pkl","wb")); print(len(out),round((time.time()-t)/60,1),flush=True)
E
executed/racz-2025/.venv/bin/python -W ignore $TMPDIR/dev/seeds.py $TMPDIR/dev; date -u
```

```
21 11.8
42 24.0
61 35.8
Sun Dec 27 14:17:15 UTC 2026
```

**Agent calls Bash**

```bash
grep -n "max.minutes\|max_minutes\|timeout\|runtime_minutes" tools/entry.py | head -30
```

```
29:that takes longer than --max-minutes fails, even if it ran without error.
561:def upgrade_python(entry_dir: Path, version: str, before: Path, output_dir: Path, timeout: int,
562:                   max_minutes: float) -> int:
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
615:def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
626:            if not r["ok"] or r["seconds"] > max_minutes * 60 or file_hash(output_dir / r["notebook"]) != r["sha256"]:
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
664:             f"--ExecutePreprocessor.timeout={timeout}", f"--ExecutePreprocessor.kernel_name={kernel}",
671:        if ok and seconds > max_minutes * 60:
673:            error = f"took {seconds / 60:.0f} minutes; the limit is {max_minutes:.0f}"
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
740:    parser.add_argument("--max-minutes", type=float, default=60,
781:                              args.timeout, args.max_minutes)
791:    return run(entry_dir, output_dir, args.timeout, args.max_minutes, args.fresh)
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/q2.py <<'E'
import sys,pickle; sys.path.insert(0,'entries/racz-2025'); import ei_slopes as ei, numpy as np
D=sys.argv[1]; m=pickle.load(open(D+"/res_main.pkl","rb")); k=pickle.load(open(D+"/res_seeds.pkl","rb"))
for a,b in zip(m,k):
    assert a["pid"]==b["pid"]
    for r in "ab":
        for i in range(4): a[f"{r}{i+1}"]=b[f"{r}{i}"]
        for q in("removed_","steps_","agree_"): a[q+r]=a[q+r]+b[q+r]
        a["agree_none_"+r]=b["agree_none_"+r]; a["agree_seeds_"+r]=b["agree_seeds_"+r]
    a["agree_none_fir"]=np.nan
pickle.dump(m,open(D+"/res_all.pkl","wb"))
for r in "ab": print(r,np.median([x["agree_none_"+r] for x in m]),np.median([x["agree_seeds_"+r] for x in m]))
E
executed/racz-2025/.venv/bin/python $TMPDIR/dev/q2.py $TMPDIR/dev
```

```
a 0.8223407276012442 0.9966315447973593
b 0.8226555803191339 0.995779091502383
```

**Agent**

Both notebooks should fit under the limit: about 51 min and 40 min. Now the notebook edits, which I'll test against the cached results.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/nb.py <<'E'
import json
p='entries/racz-2025/reproduce_racz_2025.ipynb'; nb=json.load(open(p)); C={c['id']:c for c in nb['cells']}
src=lambda i:''.join(C[i]['source'])
def put(i,t): C[i]['source']=t.splitlines(keepends=True)
def R(i,a,b,n=1):
    t=src(i); assert t.count(a)==n,(i,t.count(a),a[:70]); put(i,t.replace(a,b))
def add(after,id_,kind,t,tags=None):
    c={"cell_type":kind,"id":id_,"metadata":{"tags":tags} if tags else {},"source":t.splitlines(keepends=True)}
    if kind=="code": c.update(execution_count=None,outputs=[])
    nb['cells'].insert([x['id'] for x in nb['cells']].index(after)+1,c); C[id_]=c

R('c000','''shown beside them as variants, to tell a difference in preprocessing from a difference in the finding.
''','''shown beside them as variants, to tell a difference in preprocessing from a difference in the finding. The section "What the
Methods' filter does to the slopes" measures the bias of the filter itself. Controls that need more ICA runs are in
`preprocessing_controls.ipynb`.
''')
R('c007','The claims are tested on the paper\'s sample of 30, and again without `sch_021` and without `sch_002`.',
 'The claims are tested on the\npaper\'s sample of 30. Every claim that uses patients is tested again without `sch_021` and again without `sch_002`, and each section prints both.')
R('c018','which ties each raw file and its epoch to the one the paper analyzed.','which ties each raw file and its epoch to the one the paper analyzed. It does not show that the same components were removed; the section on rejected components looks at that.')
R('c020','''fig, ax = plt.subplots(1, 2, figsize=(9, 2.8), sharey=True)''','''print("\\nThe lines of the authors' script_00_preproc_ec_mara.m on filters, epoch, ICA and MARA:")
script = ei.fetch(ei.CODE + "script_00_preproc_ec_mara.m").decode("latin1").splitlines()
for i, line in enumerate(script, 1):
    if re.search(r"In the article|filter of order|EEGLAB\\. $|not intended|'time'|pop_eegfiltnew|pop_resample|pop_runica|options =|processMARA\\(ALLEEG", line):
        print(f"  {i:3d}  {line.strip()}")
print("\\nThe epoch list, first five of", len(epochs), "(participant: start and stop in s):", dict(list(epochs.items())[:5]))

fig, ax = plt.subplots(1, 2, figsize=(9, 2.8), sharey=True)''')
R('c021','''This matters for the slopes: IRASA at 45 Hz with a factor of 2.6 uses power at 117 Hz, so the low-pass reaches beta_hi, and the
high-pass reaches beta_lo.''','''This matters for the slopes. IRASA at 45 Hz with a factor of 2.6 uses power at 117 Hz, so the low-pass reaches beta_hi. At 1 Hz it uses
power at 0.38 Hz, so the high-pass reaches beta_lo. The next cell measures how much.''')
add('c021','c021a','markdown','''### What the Methods' filter does to the slopes

A control with a known answer: noise with one slope over all frequencies, 55 independent channels of 30 s, goes through the same resampling, filters and
IRASA as the EEG. Its low- and high-range slopes should be equal.''')
add('c021a','c021b','code','''noise_seed = zlib.crc32(b"racz-2025/fig3-bimodality-hc")
jobs = [(b, k, noise_seed) for b in (0.5, 1.0, 1.5, 2.0) for k in ("none", "a", "b", "fir")]
syn = ei.run_synthetic(jobs)
label = {"none": "none", "a": "Butterworth (a)", "b": "Butterworth (b)", "fir": "authors' filters"}
print("Noise with one slope: mean over 55 channels of the slope found in each range")
print(pd.DataFrame([[b, label[k], lo.mean(), hi.mean(), (hi - lo).mean(), (hi - lo).std(ddof=1) / 55**0.5, int((hi > lo).sum())] for (b, k, _), (lo, hi) in syn.items()],
                   columns=["true slope", "filter", "beta_lo", "beta_hi", "hi - lo", "SE", "channels hi > lo"]).round(3).to_string(index=False))
BIAS = {k: np.mean([(hi - lo).mean() for (b, q, _), (lo, hi) in syn.items() if q == k]) for k in label}
print("\\nBias of beta_hi - beta_lo, averaged over the four slopes:", {label[k]: round(v, 3) for k, v in BIAS.items()})''',['control-filter-bias'])
add('c021b','c021c','markdown','''@@BIAS@@''')
# conditions
R('c023','CONDS = ["a0", "b0", "authors", "mix_a", "mix_fir", "fir0"]','CONDS = ["a0", "b0", "authors", "mix_a", "mix_b", "mix_fir", "fir0", "open_a", "open_b"]')
R('c023','''"mix_a": "raw, filter (a), authors' ICA",''','''"mix_a": "raw, filter (a), authors' ICA", "mix_b": "raw, filter (b), authors' ICA",
         "open_a": "ICA from (a), filter gain removed", "open_b": "ICA from (b), filter gain removed",''')
R('c023','''no2 = np.array([p != "sch_002" for p in sample])
''','''no2 = np.array([p != "sch_002" for p in sample])
EXCLUDE = {"sch_021": no21, "sch_002": no2}  # one recording, two patients
''')
R('c023','''def networks(cond, band, stat, keep=None):
    """Group test per network (claims G), BH-adjusted over the six."""''','''def networks(cond, band, stat, keep=None, windows=slice(None)):
    """Group test per network (claims G), BH-adjusted over the six."""''')
R('c023','ei.network_measure(S[cond][band], stat)','ei.network_measure(S[cond][band][:, :, windows], stat)')
R('c023','def channels(cond, band, stat):','def channels(cond, band, stat, keep=None):')
R('c023','''    x = S[cond][band]
    v = x.mean(2)''','''    x = S[cond][band]
    k = np.ones(len(sample), bool) if keep is None else keep
    v = x.mean(2)''')
R('c023','ei.group_test(v[hc, j], v[sz, j]) for j in range(55)]','ei.group_test(v[hc & k, j], v[sz & k, j]) for j in range(55)]')
R('c023','''within = lambda''','''# every condition and seed on the full sample, then the main conditions without either copy of the shared recording
RUNS = [(c, None, NAMES.get(c, c)) for c in A5 + B5 + CONDS[2:]] + [(c, k, f"{NAMES[c]}, no {n}") for c in ("a0", "b0", "authors") for n, k in EXCLUDE.items()]
within = lambda''')
add('c023','c023a','markdown','''"ICA from (a), filter gain removed" finds and removes the components on the epoch filtered as in (a), and applies that removal to the epoch with the authors' filters, which leave
the ranges of both slopes untouched. It keeps the attempt's own ICA and MARA and takes out the filter's bias. It is a control and not a reading of the Methods.''')
# table 1
R('c025','''own = pd.read_excel''','''for n, k in EXCLUDE.items():
    g = sz & k
    q = ss.chi2_contingency([[(D.sex[g] == "f").sum(), (D.sex[g] == "m").sum()], f[1]], correction=False)
    print(f"Without {n}: SZ {(D.sex[g] == 'f').sum()} F / {(D.sex[g] == 'm').sum()} M, sex p = {q.pvalue:.4f}; mean age {D.age[g].mean():.2f}, p = {ei.group_test(D.age[hc].values, D.age[g].values)[4]:.4f}; median education {D.edu[g].median():.1f}, p = {ei.group_test(e0.values, D.edu[g].dropna().values)[4]:.4f}")
own = pd.read_excel''')
put('c028',src('c028').rstrip()+'''
print("\\nMeans without either copy of the shared recording:")
print(pd.DataFrame({f"without {n}": clin.drop(n).mean() for n in EXCLUDE} | {"within 10%": [all(within(clin.drop(n)[k].mean(), v[0], v[1]) for n in EXCLUDE) for k, v in paper.items()]}).round(2).to_string())''')
R('c034','''print(f"sch_002 and sch_021''','''for k in ("a", "b"):
    n = np.array([r["removed_" + k][0] for r in res])
    print(f"Filter ({k}), SZ mean and p without sch_021: {n[sz & no21].mean():.2f}, {ss.ttest_ind(n[hc], n[sz & no21]).pvalue:.3f}; without sch_002: {n[sz & no2].mean():.2f}, {ss.ttest_ind(n[hc], n[sz & no2]).pvalue:.3f}")
print("\\nHow alike the cleaned epochs are: correlation per channel, 1 to 45 Hz, median over channels and then over participants")
for k in ("a", "b", "fir"):
    line = [f"own ICA and MARA against the authors' epoch {np.median([r['agree_' + k][0] for r in res]):.3f}", f"no component removed against the authors' epoch {np.median([r['agree_none_' + k] for r in res]):.3f}"]
    if len(res[0]["agree_" + k]) > 1:
        line.append(f"own under two seeds {np.median([r['agree_seeds_' + k] for r in res]):.3f}")
    print(f"  filters {k:4s}", "; ".join(line))
n = np.array([r["removed_authors"] for r in res])
print(f"sch_002 and sch_021''')
# bimodality
R('c037','''print("SZ without sch_021: filter (a)", bimodal("a0", sz, keep=no21)["sig"].sum(), ", filter (b)", bimodal("b0", sz, keep=no21)["sig"].sum(), ", authors' preprocessed", bimodal("authors", sz, keep=no21)["sig"].sum())''',
'''for n, k in EXCLUDE.items():
    print(f"SZ without {n}:", {NAMES[c]: int(bimodal(c, sz, keep=k)["sig"].sum()) for c in ("a0", "b0", "authors", "open_a", "open_b")})
print("Channel average of beta_hi - beta_lo (HC, SZ):", {NAMES[c]: [round(float(np.mean(bimodal(c, g_)["hi"] - bimodal(c, g_)["lo"])), 3) for g_ in (hc, sz)] for c in ("a0", "b0", "open_a", "open_b", "authors")})
print("Bias of the filter on noise with one slope, for comparison:", {label[k]: round(v, 3) for k, v in BIAS.items()})''')
# fig1
R('c041','for c in A5 + B5 + CONDS[2:]:','for c, keep, name in RUNS:')
R('c041','for r, k in zip(res, g_) if k]','for r, k in zip(res, g_ if keep is None else g_ & keep) if k]')
R('c041','b = bimodal(c, g_)','b = bimodal(c, g_, keep=keep)')
R('c041','{NAMES.get(c, c):34s}','{name:38s}')
R('c044','for c in A5 + B5 + CONDS[2:]:','for c, keep, name in RUNS:')
R('c044','b = bimodal(c, g_)','b = bimodal(c, g_, keep=keep)')
R('c044','{NAMES.get(c, c):34s}','{name:38s}')
# mean/bb/lo: add no2
R('c047','''q = [networks(c, b, "mean", no21).p_FDR.min() for c in ("a0", "b0") for b in ("lo", "hi")]
print("Without sch_021, smallest''','''for n, k in EXCLUDE.items():
    q = [networks(c, b, "mean", k).p_FDR.min() for c in ("a0", "b0") for b in ("lo", "hi")]
    print(f"Without {n}, smallest''')
R('c050','''q = [networks(c, "bb", st, no21).p_FDR.min() for c in ("a0", "b0") for st in ("mean", "sd")]
print("Without sch_021, smallest''','''for n, k in EXCLUDE.items():
    q = [networks(c, "bb", st, k).p_FDR.min() for c in ("a0", "b0") for st in ("mean", "sd")]
    print(f"Without {n}, smallest''')
R('c068','''print("Without sch_021, smallest adjusted p (filters a, b):", [round(float(networks(c, "lo", "sd", no21)''','''for n, k in EXCLUDE.items():
    print(f"Without {n}, smallest adjusted p (filters a, b):", [round(float(networks(c, "lo", "sd", k)''')
# DA
R('c053','''v = {c: ei.network_measure(S[c]["hi_noint"], "sd")[:, 2] for c in ("a0", "b0")}
print("\\nWithout log interpolation, DA:", {c: [round(float(q), 4) for q in ei.group_test(x[hc], x[sz])[1:]] for c, x in v.items()})
''','''

def variant(title, **kw):
    """The six networks with another choice in the measure, for the main conditions and all seeds."""
    band = kw.pop("band", "hi")
    print("\\n" + title)
    for c in ("a0", "b0", "authors"):
        d = networks(c, band, "sd", **kw)
        print(f"  {NAMES[c]:24s}", "; ".join(f"{n} {r.HC:.4f} / {r.SZ:.4f}, p {r.p:.4f}, adj. {r.p_FDR:.4f}" for n, r in d.iterrows()))
    for k, runs in (("a", A5), ("b", B5)):
        d = [networks(c, band, "sd", **kw) for c in runs]
        print(f"  filter ({k}), runs of {len(runs)} with SZ lower and unadjusted p < 0.05:", {n: sum(bool(q.p[n] < 0.05 and q.stat[n] > 0) for q in d) for n in NETS}, "; with adjusted p < 0.05:", {n: sum(bool(q.p_FDR[n] < 0.05 and q.stat[n] > 0) for q in d) for n in NETS})


print("\\nHC / SZ centre, unadjusted and adjusted p of sigma(beta_hi) in all networks:")
variant("As the claims file has it (log interpolation, 12 windows)")
variant("Fit without log interpolation", band="hi_noint")
variant("Without the first and the last window, where the filters' edge effects fall", windows=slice(1, -1))
''')
# topo
R('c065','for c in A5 + B5 + CONDS[2:]:','for c, keep, name in RUNS:')
R('c065','channels(c, "hi", "sd")','channels(c, "hi", "sd", keep)')
R('c065','    maps[c] = (h, s_)\n','    if keep is None:\n        maps[c] = (h, s_)\n')
R('c065','{NAMES.get(c, c):34s}','{name:38s}')
# fig5
R('c071','''drop = np.array([p != "sch_021" for p in s])
''','')
R('c071','''    rows.append([NAMES[c], "dataset, filled, without sch_021", *corr(c, filled, drop)[0]])
''','''    for n in EXCLUDE:
        rows.append([NAMES[c], f"dataset, filled, without {n}", *corr(c, filled, np.array([p != n for p in s]))[0]])
''')
C['c070']['source']=(src('c070')+'''

Assumption about missing values: the dataset has no years in education for `sch_046` and no CPZ dose for `sch_050`, and the paper does not say how it handled this. Both are filled with the mean of
the other patients, because the authors' table does so (its sheet SZ_correlation_analysis has 14.91 and 394.155). Complete cases and the authors' table are shown beside it.''').splitlines(keepends=True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
git checkout entries/racz-2025/reproduce_racz_2025.ipynb; tail -c 20 entries/racz-2025/reproduce_racz_2025.ipynb | xxd | tail -2; python3 $TMPDIR/dev/nb.py; git diff --stat
cat > $TMPDIR/dev/run_nb.py <<'E'
import sys,json,pickle,re
sys.path.insert(0,'entries/racz-2025'); import ei_slopes as ei, matplotlib; matplotlib.use("Agg")
D,nbp=sys.argv[1:3]
class A:
    url=''; 
    def __init__(s): s.pos=pickle.load(open(D+"/pos.pkl","rb"))
    def positions(s,p): return s.pos
ei.Archive=A
R=pickle.load(open(D+("/res_controls.pkl" if "controls" in nbp else "/res_all.pkl"),"rb"))
ei.run_all=lambda *a,**k:R
nb=json.load(open(nbp)); G={}
for c in nb['cells']:
    if c['cell_type']!='code': continue
    t=''.join(c['source'])
    if c['id'] in('c006','c009'): continue
    if c['id']=='c003': t=t.split('with ThreadPoolExecutor')[0].replace('rec = archive.ids','rec = list(epochs)')
    print('\n#####',c['id'],flush=True); exec(compile(t,c['id'],'exec'),G)
E
(time executed/racz-2025/.venv/bin/python -W ignore $TMPDIR/dev/run_nb.py $TMPDIR/dev entries/racz-2025/reproduce_racz_2025.ipynb) > $TMPDIR/dev/out1 2>&1; grep -n "Error\|real" $TMPDIR/dev/out1; date -u; grep -v "seed + " $TMPDIR/dev/out1 | cut -c1-900 | sed -n '/c020/,/c047/p'
```

```
Updated 0 paths from the index
00000000: 6266 6f72 6d61 745f 6d69 6e6f 7222 3a20  bformat_minor": 
00000010: 350a 7d0a                                5.}.
 entries/racz-2025/ei_slopes.py              | 118 ++++++++++++++++---
 entries/racz-2025/reproduce_racz_2025.ipynb | 175 ++++++++++++++++++++++------
 2 files changed, 242 insertions(+), 51 deletions(-)
39:NameError: name 'labels' is not defined
41:real	0m8.484s
Sun Dec 27 14:18:31 UTC 2026
```

**Agent calls Bash**

```bash
sed -i "s/G={}/G={'labels':0,'BIAS':0}/" $TMPDIR/dev/run_nb.py
(time executed/racz-2025/.venv/bin/python -W ignore $TMPDIR/dev/run_nb.py $TMPDIR/dev entries/racz-2025/reproduce_racz_2025.ipynb) > $TMPDIR/dev/out1 2>&1; grep -n "Error\|real" $TMPDIR/dev/out1; date -u; grep -v "seed + " $TMPDIR/dev/out1 | cut -c1-800 | sed -n '/c020/,/c047/p'
```

```
836:real	1m0.540s
Sun Dec 27 14:19:35 UTC 2026
##### c020
Power gain by frequency: the authors' preprocessed EEG, and the Methods' Butterworth filter read as (a) and (b)
   Hz  authors     a     b
  0.2    0.952 0.000 0.001
  0.3    0.990 0.000 0.013
  0.5    0.998 0.250 0.250
  0.7    1.003 0.879 0.632
  1.0    1.002 0.993 0.889
  2.0    1.005 1.000 0.993
 10.0    1.000 1.000 1.000
 30.0    1.018 1.000 1.000
 49.7    0.466 1.000 0.993
 50.0    0.000 1.000 0.993
 50.3    0.482 1.000 0.993
 70.0    1.008 0.998 0.946
 90.0    1.024 0.883 0.637
 99.0    1.012 0.332 0.290
100.0    0.001 0.250 0.250
[... 176 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/##### c047/,$p' $TMPDIR/dev/out1 | grep -v "^VN \|^SM \|^DA \|^VAL \|^FP \|^DMN \|^net" | grep "^[A-Z#]\|^ \|^raw" | cut -c1-620 | awk '/^#####/{print;next}{print}' | grep -v "^ *test" | head -c 36000 | sed -n '/c047/,/c053/p;/HC \/ SZ centre/,$p' | head -230
```

```
##### c047
Smallest unadjusted and adjusted p over networks, and channels significant after FDR over the 55:
raw, filter (a)                    {'lo': (0.244, 0.748, 0), 'hi': (0.138, 0.377, 0)}
raw, filter (a), seed + 1000       {'lo': (0.266, 0.697, 0), 'hi': (0.139, 0.373, 0)}
raw, filter (a), seed + 2000       {'lo': (0.168, 0.683, 0), 'hi': (0.133, 0.378, 0)}
raw, filter (a), seed + 3000       {'lo': (0.291, 0.85, 0), 'hi': (0.124, 0.384, 0)}
raw, filter (a), seed + 4000       {'lo': (0.211, 0.655, 0), 'hi': (0.15, 0.412, 0)}
raw, filter (b)                    {'lo': (0.118, 0.395, 0), 'hi': (0.181, 0.396, 0)}
raw, filter (b), seed + 1000       {'lo': (0.099, 0.545, 0), 'hi': (0.137, 0.39, 0)}
raw, filter (b), seed + 2000       {'lo': (0.109, 0.441, 0), 'hi': (0.187, 0.36, 0)}
raw, filter (b), seed + 3000       {'lo': (0.105, 0.463, 0), 'hi': (0.141, 0.346, 0)}
raw, filter (b), seed + 4000       {'lo': (0.087, 0.382, 0), 'hi': (0.158, 0.375, 0)}
raw, filter (a), authors' ICA      {'lo': (0.321, 0.672, 0), 'hi': (0.197, 0.427, 0)}
raw, filter (b), authors' ICA      {'lo': (0.185, 0.525, 0), 'hi': (0.194, 0.414, 0)}
raw, authors' filter and ICA       {'lo': (0.101, 0.24, 0), 'hi': (0.181, 0.391, 0)}
raw, authors' filter, own ICA      {'lo': (0.065, 0.36, 0), 'hi': (0.104, 0.444, 0)}
ICA from (a), filter gain removed  {'lo': (0.256, 0.661, 0), 'hi': (0.126, 0.343, 0)}
ICA from (b), filter gain removed  {'lo': (0.155, 0.466, 0), 'hi': (0.17, 0.379, 0)}
Without sch_021, smallest adjusted p (filter a lo, hi; filter b lo, hi): [0.857 0.308 0.504 0.316]
Without sch_002, smallest adjusted p (filter a lo, hi; filter b lo, hi): [0.871 0.298 0.502 0.313]
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A22 "DA under every\|^VN (paper\|^SM (paper\|^VAL (paper\|^FP (paper\|^DMN (paper" $TMPDIR/dev/out1 | cut -c1-170
```

```
517:DA under every condition (paper: mean 0.1264 against 0.0955, t = 2.7353, p = 0.0082, significant after FDR)
518-                             condition test  HC mean  SZ mean   stat      p  p_FDR  HC in tol.  SZ in tol.
519-                       raw, filter (a)    t   0.1300   0.1008 2.2842 0.0260 0.0865        True        True
520-          raw, filter (a), seed + 1000  MWU   0.1286   0.1010 1.8249 0.0680 0.2040        True        True
521-          raw, filter (a), seed + 2000  MWU   0.1284   0.1023 1.6662 0.0957 0.2207        True        True
522-          raw, filter (a), seed + 3000  MWU   0.1302   0.1006 2.0846 0.0371 0.1113        True        True
523-          raw, filter (a), seed + 4000    t   0.1274   0.1005 2.0234 0.0476 0.1427        True        True
524-                       raw, filter (b)    t   0.1287   0.1008 2.2308 0.0295 0.0885        True        True
525-          raw, filter (b), seed + 1000    t   0.1280   0.1006 2.1534 0.0354 0.1062        True        True
526-          raw, filter (b), seed + 2000  MWU   0.1275   0.1027 1.5797 0.1142 0.2284        True        True
527-          raw, filter (b), seed + 3000    t   0.1259   0.1002 2.0076 0.0493 0.1478        True        True
528-          raw, filter (b), seed + 4000  MWU   0.1257   0.1002 1.7095 0.0874 0.2092        True        True
529-                 authors' preprocessed    t   0.1264   0.0955 2.7353 0.0082 0.0493        True        True
530-         raw, filter (a), authors' ICA  MWU   0.1307   0.0952 2.6328 0.0085 0.0261        True        True
531-         raw, filter (b), authors' ICA  MWU   0.1291   0.0945 2.6761 0.0074 0.0447        True        True
532-          raw, authors' filter and ICA    t   0.1271   0.0959 2.7483 0.0079 0.0476        True        True
533-         raw, authors' filter, own ICA  MWU   0.1186   0.0958 2.1567 0.0310 0.0931        True        True
534-     ICA from (a), filter gain removed    t   0.1250   0.1007 2.0146 0.0485 0.1593        True        True
5
[... 124 more lines not kept]
```

**Agent**

Now fig 5's rows, and the second notebook.

**Agent calls Bash**

```bash
sed -n '/##### c071/,$p' $TMPDIR/dev/out1 | cut -c1-170
cat > $TMPDIR/dev/nb2.py <<'E'
import json
cells=[]
def md(t): cells.append({"cell_type":"markdown","id":f"p{len(cells):03d}","metadata":{},"source":t.strip('\n').splitlines(keepends=True)})
def code(t,tags=None): cells.append({"cell_type":"code","execution_count":None,"id":f"p{len(cells):03d}","metadata":{"tags":tags} if tags else {},"outputs":[],"source":t.strip('\n').splitlines(keepends=True)})
md('''
# Controls on the preprocessing of Racz et al. (2025), Zenodo 14808296

**Paper.** Racz et al. (2025), *Schizophrenia* 11, 20, [doi:10.1038/s41537-025-00568-3](https://doi.org/10.1038/s41537-025-00568-3). The claims file was written from the published open access article
with its supplement. **Dataset.** [Zenodo 14808296](https://zenodo.org/records/14808296), doi:10.5281/zenodo.14808296, version 14808296.

The claims are tested in `reproduce_racz_2025.ipynb`. **This notebook decides no outcome.** It answers two questions about that analysis that need more ICA runs.

1. Does it matter that the 30 s epoch is cut out before it is filtered? The claims file fixes that order. Here the whole recording is filtered and the epoch is cut from it afterwards, so that no filter edge
   falls inside the epoch.
2. With the authors' filters and a new ICA the main notebook finds no bimodal channel. That was one ICA seed, and in many participants the ICA stopped at EEGLAB's limit of 512 steps. Here it has five seeds, and the first is
   continued until it converges (at most 2048 steps).

The outside inputs are the authors' epoch list (`samuelracz/schizophrenia_EI_variability` at commit c8acc84) and MARA's training data and head model (`irenne/MARA` at commit 24e3671). The seeds are those of the main notebook,
from `racz-2025/methods-rejected-components`.

| Claims these controls bear on | Status |
|---|---|
| fig3-bimodality-hc, fig3-bimodality-sz, methods-rejected-components, the five claims on sigma(beta_hi) of Figure 4 and fig5-da-variability-panss-positive | tested in the main notebook; controls here |
| the other claims | tested in the main notebook; no control here |
''')
code('''
import os

# one thread per process, set before NumPy loads: the helper runs four processes
os.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")

import time
import warnings
import zlib

import numpy as np
import pandas as pd
import scipy.stats as ss

import ei_slopes as ei

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 220, "display.max_columns", 40)
SEEDS = [zlib.crc32(b"racz-2025/methods-rejected-components") + 1000 * k for k in range(5)]
t_start = time.time()
''')
md('''
## Data check and computation

Every recording is read whole and checked against the CRC-32 the zip stores for it.
''')
code('''
archive, epochs = ei.Archive(), ei.read_epoch_list()
labels = archive.labels("sch_002")
sample = list(epochs)
sz = np.array([p < "sch_100" for p in sample])  # script_02: sch_002 to sch_050 are SZ
hc = ~sz
print(f"Participants: {sz.sum()} SZ and {hc.sum()} HC (paper: 30 and 31); channels analyzed: {len(ei.CH)}; epoch lengths (s): {sorted({b - a for a, b in epochs.values()})}")
length = {p: archive.info[f"{p}_ec.dat"].file_size / 4 / 69 / 1000 for p in sample}
before = np.array([epochs[p][0] for p in sample])
after = np.array([length[p] - epochs[p][1] for p in sample])
print(f"Recording around the epoch (s): before it median {np.median(before):.0f}, {before.min()} to {before.max()}; after it median {np.median(after):.0f}, {after.min():.0f} to {after.max():.0f}")
print("Epochs with less than 5 s of recording on one side:", [p for p, a, b in zip(sample, before, after) if min(a, b) < 5])
train, inverse = ei.fetch(ei.MARA_URL + "fv_training_MARA.mat"), ei.fetch(ei.MARA_URL + "inv_matrix_icbm152.mat")
res = ei.run_all(archive, labels, epochs, SEEDS, train, inverse, controls=True)
print(f"analyzed {len(res)} participants, {(time.time() - t_start) / 60:.1f} min since the start")
''',['sanity'])
code('''
FIR = [f"fir{k}" for k in range(5)]
NAMES = {"full_a": "whole recording filtered, (a)", "full_b": "whole recording filtered, (b)", "fir_long": "authors' filters, ICA converged"}
NAMES.update({f"fir{k}": f"authors' filters, seed + {k}000" for k in range(5)})
S = {c: {b: np.stack([r[c][b] for r in res]) for b in ("lo", "hi")} for c in NAMES}
NETS = list(ei.RSN)
no21 = np.array([p != "sch_021" for p in sample])


def bimodal(c, group):
    """Channels with mu(beta_hi) significantly above mu(beta_lo) after FDR, and channels with it above at all."""
    a, b = S[c]["lo"][group].mean(2), S[c]["hi"][group].mean(2)
    t = [ei.paired_test(a[:, j], b[:, j]) for j in range(55)]
    up = np.array([q[2] > q[1] for q in t])
    return int(((ei.fdr([q[3] for q in t]) < 0.05) & up).sum()), int(up.sum())


def networks(c, keep=slice(None)):
    """sigma(beta_hi) per network, HC against SZ (claims G), BH-adjusted over the six."""
    v = ei.network_measure(S[c]["hi"], "sd")
    k = np.zeros(len(sample), bool)
    k[keep] = True
    d = pd.DataFrame([[n, *ei.group_test(v[hc & k, j], v[sz & k, j]), v[hc & k, j].mean(), v[sz & k, j].mean()] for j, n in enumerate(NETS)],
                     columns=["net", "test", "HC", "SZ", "stat", "p", "HC_mean", "SZ_mean"]).set_index("net")
    d.insert(5, "p_FDR", ei.fdr(d.p))
    return d


sheets, _ = ei.read_tables()
s = [p for p in sample if p < "sch_100"]
demo, pharm, panss = (sheets[k].set_index("code") for k in ("Demographic", "pharmacotheraphy", "PANSS"))
Z = pd.DataFrame({"age": demo.age[s].astype(float), "sex": (demo.sex[s] == "m").astype(float), "edu": demo.edu_years[s].astype(float),
                  "dur": demo.years_scz[s].astype(float), "cpz": pharm["CPZ equivalent dose"][s].astype(float)})
X = np.column_stack([np.ones(len(s)), Z.fillna(Z.mean())])  # missing values filled with the mean, as in the main notebook
pos = panss["SUM(p)"][s].astype(float).values


def panss_correlation(c):
    y = np.column_stack([ei.network_measure(S[c]["hi"], "sd")[sz, 2], pos])
    e = y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
    return ss.spearmanr(e[:, 0], e[:, 1])


def table(conds):
    rows = []
    for c in conds:
        h, z, d, r = bimodal(c, hc), bimodal(c, sz), networks(c), panss_correlation(c)
        rows.append([NAMES[c], h[0], z[0], h[1], z[1], d.HC_mean["DA"], d.SZ_mean["DA"], d.p["DA"], d.p_FDR["DA"], r.statistic, r.pvalue])
    print(pd.DataFrame(rows, columns=["condition", "HC sig", "SZ sig", "HC higher", "SZ higher", "DA HC", "DA SZ", "DA p", "DA adj. p", "PANSS r", "PANSS p"]).round(4).to_string(index=False))
''')
md('''
## Filtering the whole recording before the epoch is cut
''')
code('''
table(["full_a", "full_b"])
print("(channels of 55 with beta_hi above beta_lo, significant after FDR and at all; mean sigma(beta_hi) in DA; Spearman correlation of adjusted sigma(beta_hi) in DA with adjusted positive PANSS)")
for c in ("full_a", "full_b"):
    print(f"\\nsigma(beta_hi), {NAMES[c]}")
    print(networks(c).round(4).to_string())
    print("  without sch_021, p in DA, VN, SM:", networks(c, no21).p[["DA", "VN", "SM"]].round(4).to_dict())
n = {k: np.array([r["removed_full_" + k] for r in res]) for k in "ab"}
print("\\nRemoved components, all, HC, SZ:", {k: [round(float(v[g].mean()), 2) for g in (hc | sz, hc, sz)] for k, v in n.items()})
''',['control-whole-recording-filter'])
md('''@@FULL@@''')
md('''
## The authors' filters with five ICA seeds, and with the ICA run to convergence
''')
code('''
table(FIR + ["fir_long"])
steps = np.array([r["steps_fir"] for r in res])
long = np.array([r["steps_fir_long"] for r in res])
print("\\nICA runs that reached 512 steps, of 61 per seed:", (steps >= 512).sum(0).tolist(), f"; seed 0 continued: longest run {long.max()} steps, not converged at 2048: {(long >= 2048).sum()}")
n = np.array([r["removed_fir"] for r in res])
print("Mean number of removed components per seed:", n.mean(0).round(2).tolist(), "; converged:", round(float(np.mean([r["removed_fir_long"] for r in res])), 2))
print(f"Correlation of the cleaned epochs, 1 to 45 Hz, median over channels and participants: seed 0 against seed 1 {np.median([r['agree_seeds_fir'] for r in res]):.3f}; stopped at 512 steps against converged {np.median([r['agree_long_fir'] for r in res]):.3f}")
d = {c: networks(c) for c in FIR + ["fir_long"]}
print("\\nUnadjusted p of sigma(beta_hi), HC against SZ:")
print(pd.DataFrame({NAMES[c]: q.p for c, q in d.items()}).T.round(4).to_string())
print(f"{(time.time() - t_start) / 60:.1f} min since the start")
''',['control-authors-filter-ica'])
md('''@@FIR@@''')
nb={"cells":cells,"metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}},"nbformat":4,"nbformat_minor":5}
json.dump(nb,open('entries/racz-2025/preprocessing_controls.ipynb','w'),indent=1,ensure_ascii=False); open('entries/racz-2025/preprocessing_controls.ipynb','a').write('\n')
E
python3 $TMPDIR/dev/nb2.py
cat > $TMPDIR/dev/run2.py <<'E'
import sys,pickle,json
sys.path.insert(0,'entries/racz-2025'); import ei_slopes as ei, numpy as np
D=sys.argv[1]; R=pickle.load(open(D+"/res_controls.pkl","rb"))
for r in R: r.setdefault("agree_seeds_fir",np.nan); r.setdefault("agree_long_fir",np.nan)
class I: file_size=120000*4*69
class A:
    def __init__(s): s.info={f"{r['pid']}_ec.dat":I for r in R}
    def labels(s,p): return 0
ei.Archive=A; ei.run_all=lambda *a,**k:R
G={}
for c in json.load(open('entries/racz-2025/preprocessing_controls.ipynb'))['cells']:
    if c['cell_type']=='code': print('#####',c['id']); exec(compile(''.join(c['source']),c['id'],'exec'),G)
E
executed/racz-2025/.venv/bin/python -W ignore $TMPDIR/dev/run2.py $TMPDIR/dev; date -u
```

```
##### c071
Positive scores equal the authors' table: True
Paper: Spearman r = -0.3989, p = 0.0298, n = 30; tolerance 0.0399
                           slopes                           confounders  n  Spearman r      p  Pearson r     p_ code rule selects
                  raw, filter (a) dataset, missing filled with the mean 30     -0.2445 0.1929    -0.1581 0.4040          Spearman
     raw, filter (a), seed + 1000 dataset, missing filled with the mean 30     -0.2445 0.1929    -0.1788 0.3446          Spearman
     raw, filter (a), seed + 2000 dataset, missing filled with the mean 30     -0.2236 0.2350    -0.1839 0.3306          Spearman
     raw, filter (a), seed + 3000 dataset, missing filled with the mean 30     -0.1960 0.2993    -0.1641 0.3863          Spearman
     raw, filter (a), seed + 4000 dataset, missing filled with the mean 30     -0.2169 0.2496    -0.1675 0.3762          Spearman
                  raw, filter (b) dataset, missing filled with the mean 30     -0.1933 0.3060    -0.1436 0.4489          Spearman
     raw, filter (b), seed + 1000 dataset, missing filled with the mean 30     -0.2303 0.2209    -0.1483 0.4342          Spearman
     raw, filter (b), seed + 2000 dataset, missing filled with the mean 30     -0.2231 0.2359    -0.1701 0.3688          Spearman
     raw, filter (b), seed + 3000 dataset, missing filled with the mean 30     -0.1960 0.2993    -0.1664 0.3796          Spearman
     raw, filter (b), seed + 4000 dataset, missing filled with the mean 30     -0.2427 0.1962    -0.1619 0.3927          Spearman
            authors' preprocessed dataset, missing filled with the mean 30     -0.4154 0.0225    -0.4276 0.0184          Spearman
    raw, filter (a), authors' ICA dataset, missing filled with the mean 30     -0.3851 0.0356    -0.3801 0.0383          Spearman
    raw, filter (b), authors' ICA dataset, missing filled with the mean 30     -0.4016 0.0278    -0.3889 0.0337          Spearman
     raw, authors' filter and ICA dataset, missing fille
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/text.py <<'E'
import json
p='entries/racz-2025/reproduce_racz_2025.ipynb'; nb=json.load(open(p)); C={c['id']:c for c in nb['cells']}
src=lambda i:''.join(C[i]['source'])
def put(i,t): C[i]['source']=t.strip('\n').splitlines(keepends=True)
def R(i,a,b):
    t=src(i); assert t.count(a)==1,(i,t.count(a),a[:60]); put(i,t.replace(a,b))
R('c021b','{label[k]: round(v, 3) for k, v in BIAS.items()})','{label[k]: round(float(v), 3) for k, v in BIAS.items()})')
R('c037','{label[k]: round(v, 3) for k, v in BIAS.items()})','{label[k]: round(float(v), 3) for k, v in BIAS.items()})')
put('c021c','''The Methods' filter makes a spectrum with one slope look bimodal. On noise it lowers beta_lo and raises beta_hi, so that beta_hi exceeds beta_lo by 0.55 with reading (a) and 0.73 with (b), at all 55 channels and whatever the true slope.
Without a filter, or with the filters of the authors' files, the difference is between -0.07 and 0.05. A difference of this size in the EEG after the Methods' filter is therefore no evidence of bimodality in the brain signal.
The bias is the same in both groups, so it does not by itself create or hide a group difference.''')
put('c026','''**Result: reproduced.** None of the three differs. Sex is 11 F and 19 M against 13 F and 18 M (p = 0.6737), mean age 33.07 against 33.06 years (p = 0.9993), and median education 16 against 16 years (p = 0.2643 on the 29 patients with a value). With the 17 years the authors' table has for `sch_046` the paper's z = 1.0439 and p = 0.2965 come out. Without either copy of the shared recording no test is significant either (smallest p 0.2330).''')
put('c029','''**Result: reproduced.** All six means are within 10%, also without either copy of the shared recording. Duration and the four PANSS scores equal the paper's to its last digit. The CPZ dose is 410.5 over the 29 patients with a value, against 394.16; the next cell shows why it differs.''')
put('c035','''**Result: partially reproduced.** The groups do not differ (t-test p = 0.51 with filter (a) and 0.70 with (b), and 0.51 or more under all five seeds), but MARA removes fewer components than the paper says, 18.8 on average with either filter (HC 19.6 and SZ 18.0 with (a)) against 26.55, and all three means are out of tolerance. With the authors' filters the same port removes 28.1 (HC 26.9, SZ 29.3), so the gap goes with the filter; in that variant 33 of 61 ICA runs reached the step limit. The authors' preprocessed files show 27.59 removed (HC 26.68, SZ 28.53, p = 0.349), which is not the printed 26.55, 24.94 and 28.37 either.

A similar number does not mean the same components. With the authors' filters the cleaned epochs of this attempt correlate with the authors' at only 0.49 (median), although two seeds of this attempt's ICA with filter (a) agree at 0.997. ICA and MARA are Python ports that could not be compared with EEGLAB and MARA in MATLAB, so a difference between the ports and the originals is not excluded as a cause.''')
put('c038','''**Result: not reproduced.** HC. The high range is significantly steeper at all 55 channels under both filter readings and all seeds, not at 36, so the count is out of tolerance. This is a failure of the preprocessing the Methods describe and does not contradict the paper's finding. The filter alone makes beta_hi exceed beta_lo by 0.55 (a) or 0.73 (b) on noise with one slope, against 1.27 and 1.36 in the EEG. When the same component removal is applied to EEG that the filter did not touch, 46 (a) and 45 (b) channels remain significant, and the difference falls to 0.53 and 0.51. The authors' preprocessed EEG has 0.36 and gives 36 channels.

The count also depends on the components removed. With the authors' component removal the Butterworth filter gives 55 channels and the authors' filters 34; with the authors' filters and a new ICA no channel is significant (`preprocessing_controls.ipynb` repeats this with five seeds).''')
put('c039','''**Result: not reproduced.** SZ. As in HC, all 55 channels are significant under both filter readings and all seeds, not 35, and the same filter bias applies. With the filter's gain removed, 43 channels are significant with either reading, and 34 to 37 without one copy of the shared recording. The authors' preprocessed EEG gives 35, and 29 without `sch_021` or without `sch_002`, so the paper's count depends on counting that recording twice. With the authors' component removal the Butterworth filter gives 55 and the authors' filters 31.''')
put('c042','''**Result: not reproduced.** The high range is significantly steeper at F5 as well as at P3 in both groups (all adjusted p below 0.0001) under both filter readings and all seeds, so the pattern does not hold, and none of the eight slopes is within 10%. With filter (a), F5 in HC has 0.747 and 1.502 where the figure prints 1.26 and 1.32. Leaving out either copy of the shared recording changes nothing.

This too is a failure of the described filter and not evidence against the figure. With the filter's gain removed and this attempt's own ICA the pattern holds in both groups (F5 adjusted p 0.088 and 0.183, P3 0.0004 and 0.0009 with (a)), with three of the eight slopes within 10%. The authors' preprocessed EEG gives the pattern and all eight slopes, and the raw EEG with the authors' filters and components gives the pattern and seven of eight.''')
put('c045','''**Result: not reproduced.** Every channel is significant, so the fraction of significant channels is 1.00 in every region and cannot be higher in one. The filter's bias causes this (see Figure 3 above), so the test cannot show the paper's topography and does not contradict it. The size of the difference does follow the paper in both groups and under both readings of the regions: with filter (a) it is 1.36 parieto-occipital and 1.33 central against 1.11 and 1.16 temporal-frontal in HC, and 1.30 and 1.20 against 0.97 and 1.03 in SZ. With the filter's gain removed the whole criterion is met under (a) and (b), as it is with the authors' preprocessed EEG. Leaving out either copy of the shared recording changes none of these.''')
put('c048','''**Result: reproduced.** No network differs in mu(beta_lo) or mu(beta_hi). The smallest adjusted p is 0.377 with filter (a) and 0.395 with filter (b), and it is 0.34 or more under all seeds. No single channel differs after FDR either. The authors' preprocessed EEG agrees (smallest adjusted p 0.239), and so do the samples without `sch_021` and without `sch_002` (0.298 or more).''')
put('c051','''**Result: reproduced.** No network differs in mu(beta_bb) or sigma(beta_bb). The smallest adjusted p is 0.925 with filter (a) and 0.846 with (b), and the smallest unadjusted p is 0.549 and 0.561. Over all seeds the smallest unadjusted p is 0.223. No channel differs after FDR, and neither copy of the shared recording matters.''')
put('c054','''**Result: partially reproduced, and dependent on the ICA seed.** sigma(beta_hi) in DA is lower in SZ, and both means are within tolerance (0.1300 against 0.1008 with filter (a), 0.1287 against 0.1008 with (b)), but only the unadjusted p is below 0.05 (0.0260 and 0.0295; adjusted 0.0865 and 0.0885). Over the five seeds the unadjusted p is 0.026 to 0.096 with (a) and 0.030 to 0.114 with (b). It is above 0.05 in four of the ten runs, which would be not reproduced, and the adjusted p is never below 0.05. The means stay within tolerance in all ten.

The outcome is fragile in other ways too. Without log interpolation of the spectrum, which the claims file makes the main method, the unadjusted p is 0.0847 and 0.0558 and no seed gives a value below 0.05. Without the first and last window it is 0.0901 and 0.1317. In the authors' own preprocessed EEG, which gives the paper's result exactly (0.1264 against 0.0955, t = 2.7353, adjusted p = 0.0493), either change leaves an unadjusted p below 0.05 but an adjusted p above it (0.0562 and 0.1438).

What decides the FDR result is the component removal: with the authors' components the raw EEG has an adjusted p below 0.05 under every filter (0.0261, 0.0447 and 0.0476), and with this attempt's own ICA it has none, also when the filter's gain is removed (0.1593 and 0.1097). Dropping one of the two patients who share a recording strengthens the difference in the authors' data (adjusted p 0.0321 and 0.0242) and leaves the outcome from the raw EEG as it is.''')
put('c057','''**Result: reproduced, with one of ten seed runs disagreeing.** In VN sigma(beta_hi) is lower in SZ with an unadjusted p of 0.0288 with filter (a) and 0.0217 with (b), adjusted 0.0865 and 0.0885, and both means are within tolerance (0.1368 against 0.1074, 0.1386 against 0.1067). With (a) the normality test selects the Mann-Whitney test, where the paper reports a t-test. One of the ten seed runs (filter (a), plus 2000) has p = 0.0772, which would be not reproduced. Without log interpolation (table in the DA section) p is 0.0578 and 0.0436, and below 0.05 in only two of the ten runs. Dropping either copy of the shared recording changes nothing.''')
put('c060','''**Result: not reproduced.** In SM the median of sigma(beta_hi) is lower in SZ (0.1090 against 0.0846 with filter (a), 0.1038 against 0.0849 with (b)), but the unadjusted p is 0.0957 and 0.1683, and it is above 0.05 in all ten seed runs, without log interpolation, without the edge windows, and without either copy of the shared recording. The median in SZ is out of tolerance in every one of the ten runs. The authors' preprocessed EEG gives the paper's medians and p = 0.0398, and the raw EEG with the authors' component removal gives p = 0.0346 (a) and 0.0384 (b), so the difference lies in the components removed.''')
put('c063','''**Result: partially reproduced.** SZ is lower and not significant in VAL, FP and DMN under both filter readings and all seeds (smallest unadjusted p 0.1175). Not all values are within tolerance: the DMN mean in SZ is 0.1341 with (a) and 0.1274 with (b) against 0.1134, and it is out in all ten runs; with (a) the VAL median in HC (0.1177) and the FP mean in SZ (0.1194) are out too. Without log interpolation the median in SZ is not lower in DMN with (a) (0.1218 against 0.1267; table in the DA section).''')
put('c066','''**Result: partially reproduced, resting on an assumption and dependent on the ICA seed.** With filter (a), sigma(beta_hi) is higher in HC at 51 of 55 channels, and the difference is largest over the parieto-occipital channels (0.0296 against 0.0204 and 0.0200 over the channels in neither region). The left frontal channels do not stand out (0.0176 without the FC channels, 0.0200 with them). With filter (b) they do, narrowly (0.0168 against 0.0156, 0.0187 against 0.0150), which would be reproduced. Reading (a) is adopted.

The left frontal part is not stable. Over the seeds it holds in two of five runs with (a) and three of five with (b), and with (a) it also appears when `sch_002` is left out. The majority of channels and the parieto-occipital part hold in all ten. The authors' preprocessed EEG shows both regions.''')
put('c069','''**Result: reproduced.** No network differs in sigma(beta_lo). The smallest adjusted p is 0.563 with filter (a) and 0.901 with (b), and 0.449 or more under all seeds. No channel differs after FDR. The authors' preprocessed EEG agrees (smallest adjusted p 0.891), and so do the samples without either copy of the shared recording.''')
put('c072','''**Result: not reproduced.** The correlation is negative but weaker and not significant, Spearman r = -0.2445 (p = 0.1929) with filter (a) and -0.1933 (p = 0.3060) with (b), and -0.1933 to -0.2445 over all ten seed runs. Complete cases, the authors' table of confounders and leaving out either copy of the shared recording give the same outcome, so the filled values do not decide it. The authors' preprocessed EEG with their table gives the paper's r = -0.3989 (p = 0.0290); with the dataset's CPZ doses in place of the shifted ones it is -0.4154 (p = 0.0225), so the row shift does not carry the finding.

The component removal decides this result. With the authors' components the raw EEG gives -0.3851, -0.4016 and -0.4305 under the three filters. With this attempt's own ICA it gives no significant correlation under any of them, -0.2343 and -0.2156 with the filter's gain removed and 0.0207 with the authors' filters.''')
t=src('c073')
def T(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:50]); t=t.replace(a,b)
T("| fig3-bimodality-hc | partially reproduced |","| fig3-bimodality-hc | not reproduced |")
T("| fig3-bimodality-sz | partially reproduced |","| fig3-bimodality-sz | not reproduced |")
T("| fig4-da-variability-reduced | partially reproduced |","| fig4-da-variability-reduced | partially reproduced (seed sensitive) |")
T("| fig4-vn-tendency | reproduced |","| fig4-vn-tendency | reproduced (seed sensitive) |")
T("| fig4-topography | partially reproduced |","| fig4-topography | partially reproduced (assumed, seed sensitive) |")
a,b=t.index("**What decides the differences.**"),t.index("**How the analysis differs")
t=t[:a]+'''**What decides the differences.** They lie in the preprocessing. With the authors' preprocessed EEG the port of the analysis gives the paper's numbers for every test except the number of removed components, and the dataset's raw EEG gives
them closely once the authors' own filters and component removal are applied (DA 0.1271 against 0.0959, adjusted p = 0.0476; 34 and 31 bimodal channels). Two things separate the raw EEG, preprocessed as the Methods say, from that.

- *The filter.* The authors' files did not go through the Butterworth filter the Methods describe. That filter makes noise with one slope look bimodal at every channel. The outcomes for Figures 1 and 3 are therefore failures of the described preprocessing and do not contradict
  the paper's finding: with the filter's gain removed, and still with this attempt's own ICA, the pattern of Figure 1 and the topography of Figure 3 are found, at 46 and 43 significant channels in place of 36 and 35.
- *The components removed.* The adjusted significance in DA and the correlation with PANSS appear with the authors' component removal under every filter, and with this attempt's own ICA under none. With the authors' filters and this attempt's ICA the bimodality disappears too.
  Whether that is a property of the data or a difference between these ports of ICA and MARA and the MATLAB originals is not settled here.

The reduction of sigma(beta_hi) in SZ keeps its direction and size in DA and VN, but its unadjusted p depends on the ICA seed, and so does the left frontal part of the topography. The last digits of the ICA runs can differ between processors, so a run
elsewhere can count the seeds with p below 0.05 slightly differently.

'''+t[b:]
T("Missing values in the regression of Figure 5 are filled with the mean, as in the authors' table.","Missing values in the regression of Figure 5 are filled with the mean, an assumption that follows the authors' table.")
T("Its 30 patients include one recording twice.","Its 30 patients include one recording twice, and with it counted once its preprocessed EEG gives 29 bimodal channels in SZ, not 35.")
put('c073',t)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')

p='entries/racz-2025/preprocessing_controls.ipynb'; s=open(p).read()
F='''Filtering the whole recording first leaves the picture as it is. All 55 channels stay bimodal in both groups with either reading. In DA sigma(beta_hi) is lower in SZ with an unadjusted p of 0.0358 (a) and 0.0198 (b) and an adjusted p of 0.0979 and 0.0667, which is what the main notebook finds with the epoch cut first. The correlation with PANSS is -0.28 and -0.30 and not significant.\\n\\nThe tendency in SM moves across the threshold: p = 0.0489 with both readings, where the main notebook has 0.0957 and 0.1683, with the median in SZ (0.0856 and 0.0813) still more than 10% above the paper's 0.0728. In VN the difference survives adjustment with (a) (0.0442) and not with (b) (0.0667). These are one seed each. The claims file fixes that the epoch is cut first, so no outcome follows from them.'''
G='''With the authors' filters and this attempt's ICA no channel is bimodal in either group under any of the five seeds, and none when the ICA is run until it converges (all 61 within 2030 steps). The absence of bimodality in this variant is therefore not an accident of one seed or of the step limit. The unadjusted p in DA is 0.031 to 0.164 over the seeds and 0.0322 after convergence, never below 0.05 after adjustment, and the correlation with PANSS is -0.29 to 0.02, never significant.\\n\\nThis shows that the result depends on which components are removed. It does not show whose removal is better, or whether the ports of ICA and MARA differ from the MATLAB originals.'''
def cell(s,k,v):
    n=json.loads(s)
    for c in n['cells']:
        if ''.join(c['source'])==k: c['source']=v.replace('\\n','\n').splitlines(keepends=True); return json.dumps(n,indent=1,ensure_ascii=False)+'\n'
    raise 1
s=cell(cell(s,'@@FULL@@',F),'@@FIR@@',G); open(p,'w').write(s)

p='entries/racz-2025/entry.yaml'; s=open(p).read()
s=s.replace('''  runtime_minutes: 45
''','''  runtime_minutes: 53
- path: preprocessing_controls.ipynb
  title: Controls on the preprocessing of Racz et al. (2025), more ICA runs and filtering before the epoch is cut
  runtime_minutes: 42
'''); open(p,'w').write(s)
p='entries/racz-2025/README.md'; s=open(p).read()
for g in ("36 of 55 channels, HC","35 of 55 channels, SZ"):
    a=f"| High range steeper at {g} | Partially reproduced |"; assert a in s; s=s.replace(a,a.replace("Partially","Not"))
a=s.index("The outcomes are those of the raw EEG"); b=s.index("Two pairs of participants share")
s=s[:a]+'''The outcomes are those of the raw EEG, preprocessed as the Methods say. The authors' preprocessed EEG, from their code
repository, gives the paper's statistics to the printed digits, except the number of removed components. It did not go through the filter the Methods describe.
That filter makes even noise with a single slope look bimodal at every channel, so the outcomes for the bimodality (Figures 1
and 3) are failures of the described preprocessing and do not contradict the paper's finding. With the filter's gain taken out, the
raw EEG shows the paper's pattern, at more channels. The significance in the dorsal attention network after correction and the correlation with
PANSS depend on which ICA components are removed, and three outcomes of Figure 4 depend on the random seed of the ICA.

'''+s[b:]
a='''It takes about 45 minutes, most of it ICA under ten combinations of filter reading and seed.
'''; assert a in s
s=s.replace(a,'''It takes about 53 minutes, most of it ICA under ten combinations of filter reading and seed.
- `preprocessing_controls.ipynb`: controls that decide no outcome. Filtering the whole recording before the epoch is cut, and
  the authors' filters with more ICA seeds and steps. It takes about 42 minutes.
''')
open(p,'w').write(s)
E
python3 $TMPDIR/dev/text.py && grep -rn "—\|rather\|@@" entries/racz-2025/*.ipynb entries/racz-2025/README.md entries/racz-2025/*.py | cut -c1-120
P=executed/racz-2025/.venv/bin/python
$P -W ignore $TMPDIR/dev/run_nb.py $TMPDIR/dev entries/racz-2025/reproduce_racz_2025.ipynb > $TMPDIR/dev/o1 2>&1 & $P -W ignore $TMPDIR/dev/run2.py $TMPDIR/dev > $TMPDIR/dev/o2 2>&1 & python tools/entry.py check entries/racz-2025 & wait; grep -n Error $TMPDIR/dev/o1 $TMPDIR/dev/o2; git status --short; date -u
```

```
0 error(s)
 M entries/racz-2025/README.md
 M entries/racz-2025/ei_slopes.py
 M entries/racz-2025/entry.yaml
 M entries/racz-2025/reproduce_racz_2025.ipynb
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? entries/racz-2025/preprocessing_controls.ipynb
?? scripts
Sun Dec 27 14:22:31 UTC 2026
```

**Agent**

Both notebooks run cleanly on the cached results and the entry check passes. One wording fix, then the real clean run. I won't run the notebooks in parallel, because each already uses all 4 CPUs.

**Agent calls Bash**

```bash
sed -i 's/Leaving out either copy of the shared recording changes nothing\.\\n/Leaving out either copy of the shared recording changes neither.\\n/' entries/racz-2025/reproduce_racz_2025.ipynb; grep -c "changes neither" entries/racz-2025/reproduce_racz_2025.ipynb; ls -la scripts | head -5; date -u
python tools/entry.py all entries/racz-2025 2>&1 | tail -30; date -u; cat executed/racz-2025/result.json
```

```
1
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 27 12:13 scripts
Sun Dec 27 14:22:41 UTC 2026
Installed kernelspec registry-racz-2025 in executed/racz-2025/.venv/share/jupyter/kernels/registry-racz-2025
0 error(s)
pass  reproduce_racz_2025.ipynb  (3059 s)
pass  preprocessing_controls.ipynb  (2126 s)
Sun Dec 27 15:49:27 UTC 2026
{
 "entry": "racz-2025",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_racz_2025.ipynb",
   "ok": true,
   "seconds": 3059,
   "error": null
  },
  {
   "notebook": "preprocessing_controls.ipynb",
[... 6 more lines not kept]
```

**Agent**

Both passed, at 51 and 35 min. Now I'll compare the clean run with the outputs the conclusions were written from.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/cmp.py <<'E'
import json,sys
def outs(p,ids=None):
    r=[]
    for c in json.load(open(p))['cells']:
        if c['cell_type']=='code':
            r.append('##### '+c['id']); 
            r+=''.join(''.join(o['text']) for o in c['outputs'] if 'text' in o).splitlines()
    return r
open(sys.argv[2],'w').write('\n'.join(l.rstrip() for l in outs(sys.argv[1])))
E
D=$TMPDIR/dev; for x in "reproduce_racz_2025 1" "preprocessing_controls 2"; do set -- $x; python3 $D/cmp.py executed/racz-2025/$1.ipynb $D/e$2; echo "=== $1"; diff -bB $D/e$2 $D/o$2 | cut -c1-330 | grep "^[<>]" | sed -n '1,400p' | grep -v "min since\|^[<>] *$" | grep -v "Recordings with\|recording dates" | tail -n +1 | head -90; done
```

```
=== reproduce_racz_2025
< EEG recordings in the zip: 77 (38 SZ, 39 HC). Paper: 38 SZ and 39 HC enrolled.
> EEG recordings in the zip: 61 (30 SZ, 31 HC). Paper: 38 SZ and 39 HC enrolled.
< Header values over all recordings:
< n_channels   fs format order unit
<         69 1000  FLOAT  SAMP   uV
< File size equals samples x channels x 4 bytes in 77 of 77
< Duration (s): median 121.6, 109.7 to 304.2; over 150 s: {'sch_033': 303.6, 'sch_034': 300.6, 'sch_036': 304.2, 'sch_122': 302.5, 'sch_132': 227.2} (Methods: two minutes)
< Recording dates: 2016-11-10 19:28:38 to 2018-06-04 14:53:30 (Methods: May 2016 to July 2018)
< Every epoch ends inside its recording: True
< ##### c006
< sch_002 and sch_021: 33589200 bytes, identical bytes: True; start in header 2016-12-02 14:25:01 and 2016-12-02 14:25:01
<   in the paper's final sample: {'sch_002': True, 'sch_021': True} ; epochs (s): {'sch_002': (5, 35), 'sch_021': (6, 36)}
<         age sex edu_years  years_scz
< code
< sch_002  34   m        16       10.0
< sch_021  27   m        17       10.0
< sch_108 and sch_110: 33202800 bytes, identical bytes: True; start in header 2017-01-24 18:41:04 and 2017-01-24 18:41:04
<   in the paper's final sample: {'sch_108': True, 'sch_110': False} ; epochs (s): {'sch_108': (80, 110)}
<         age sex edu_years  years_scz
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/rec.py <<'E'
import yaml,re
p='attempts/racz-2025-01.yaml'; raw=open(p).read(); d=yaml.safe_load(raw)
dump=lambda d: yaml.dump(d,sort_keys=False,allow_unicode=True,width=115,default_flow_style=False)
O={o['claim']:o for o in d['outcomes']}
def N(c,t): O[c]['notes']=' '.join(t.split())
NB2="preprocessing_controls.ipynb"
O['table1-groups-matched']['notes']+=" Without either copy of the shared recording no test is significant (smallest p 0.2330)."
O['table1-clinical-characteristics']['notes']+=" The means stay within 10% without either copy of the shared recording."
N('methods-rejected-components','''The groups do not differ (t-test p = 0.51 with filter (a) and 0.70 with (b), and 0.51 or more under all five seeds), but MARA
removes fewer components than the paper says, 18.8 on average with either filter (HC 19.6 and SZ 18.0 with (a)) against 26.55, and all three means are out of tolerance. With the authors' filters the same port
removes 28.1 (HC 26.9, SZ 29.3), so the gap goes with the filter; 33 of its 61 ICA runs reached the step limit, and run to convergence it removes 28.15. The authors' preprocessed files show 27.59 removed (HC 26.68, SZ
28.53, p = 0.349), which is not the printed 26.55, 24.94 and 28.37 either. Range of the mean over the five seeds, all participants, 18.64 to 18.84 with (a) and with (b). The port's
counts correlate with those read from the authors' files (r = 0.87 with (a)), but a similar count is not the same removal. With the authors' filters the cleaned epochs correlate with the authors' at 0.49 (median), while two
seeds of the port agree at 0.85. A difference between the Python ports and EEGLAB and MARA in MATLAB is not excluded. Question for the authors, which filters and ICA run gave the printed counts.''')
N('fig1-representative-slopes','''The high range is significantly steeper at F5 as well as at P3 in both groups (all adjusted p below 0.0001) under both filter readings and all seeds, so the pattern does not hold, and none of the eight slopes is
within 10%. With filter (a), F5 in HC has 0.747 and 1.502 where the figure prints 1.26 and 1.32. This is a failure of the filter the Methods describe and not evidence against the figure. On noise with one slope the filter
makes beta_hi exceed beta_lo by 0.55 (a) and 0.73 (b). With the filter's gain removed and this attempt's own ICA the pattern holds in both groups under (a) and (b), with three of eight slopes within 10%. The authors' preprocessed EEG gives
the pattern and all eight slopes, and the raw EEG with the authors' filters and components gives the pattern and seven of eight. Question for the authors, what makes two slopes roughly equal.''')
N('fig3-bimodality-hc','''HC. All 55 channels are significant under both filter readings and all seeds, not 36, so the count is out of tolerance. This is a failure of the described preprocessing and does not contradict the paper's finding.
The filter alone makes beta_hi exceed beta_lo by 0.55 (a) and 0.73 (b) on noise with one slope, at every channel; in the EEG the difference is 1.27 and 1.36. With the same component removal and the filter's gain removed it is 0.53 and 0.51, and 46 (a) and 45 (b) channels are
significant. The authors' preprocessed EEG gives 36. The count also depends on the components removed. With the authors' component removal the Butterworth filter gives 55 and the authors' filters give 34; with the authors' filters and a new ICA no channel is
significant, under any of five seeds or with the ICA run to convergence (preprocessing_controls.ipynb). Filtering the whole recording before the epoch is cut also gives 55. Question for the authors, which filters the published result used (see the findings).''')
N('fig3-bimodality-sz','''SZ. As in HC, all 55 channels are significant under both filter readings and all seeds, not 35, and the same filter bias applies, so this does not contradict the paper's finding. With the filter's gain removed 43 channels are significant under (a) and (b), and
34 to 37 without one copy of the shared recording. The authors' preprocessed EEG gives 35, and 29 without sch_021 or without sch_002, which is out of tolerance, so the paper's count depends on counting one recording as two patients. With the authors' component
removal the Butterworth filter gives 55 and the authors' filters give 31. Question for the authors, which filters the published result used (see the findings).''')
N('fig3-bimodality-topography','''Every channel is significant, so the fraction of significant channels is 1.00 in every region and cannot be higher in one. The filter's bias causes this (see fig3-bimodality-hc), so the test cannot show the paper's topography and does not contradict it. The size of the
difference does follow the paper in both groups and under both readings of the regions, with filter (a) it is 1.36 parieto-occipital and 1.33 central against 1.11 and 1.16 temporal-frontal in HC, and 1.30 and 1.20 against 0.97 and 1.03 in SZ. With the filter's gain removed
the whole criterion is met under (a) and (b), as it is with the authors' preprocessed EEG. Question for the authors, which channels form each region. The outcome is the same under both readings.''')
N('mean-slopes-no-group-difference','''No network differs in mu(beta_lo) or mu(beta_hi). The smallest adjusted p is 0.377 with filter (a) and 0.395 with filter (b), and it is 0.34 or more under all seeds. No single channel differs after FDR either. The
authors' preprocessed EEG agrees (smallest adjusted p 0.239), and so do the samples without sch_021 and without sch_002 (0.298 or more).''')
N('broadband-no-group-difference','''No network differs in mu(beta_bb) or sigma(beta_bb). The smallest adjusted p is 0.925 with filter (a) and 0.846 with (b), and the smallest unadjusted p is 0.549 and 0.561. Over all seeds the smallest unadjusted p is
0.223. No channel differs after FDR.''')
N('fig4-da-variability-reduced','''sigma(beta_hi) in DA is lower in SZ, and both means are within tolerance (0.1300 against 0.1008 with filter (a), 0.1287 against 0.1008 with (b)), but only the unadjusted p is below 0.05 (0.0260 and 0.0295; adjusted 0.0865 and 0.0885).
The outcome depends on the ICA seed. The unadjusted p is 0.0260, 0.0680, 0.0957, 0.0371 and 0.0476 over the five seeds with (a) and 0.0295, 0.0354, 0.1142, 0.0493 and 0.0874 with (b), above 0.05 in four of the ten runs, which would be not reproduced; the adjusted p is never below 0.05.
The means stay within tolerance in all ten (HC 0.1257 to 0.1302, SZ 0.1001 to 0.1027). It is fragile in other ways too. Without log interpolation p is 0.0847 (a) and 0.0558 (b), and below 0.05 in none of the ten runs; without the first and last window it is 0.0901 and 0.1317. Filtering the whole
recording before the epoch is cut gives 0.0358 and 0.0198 (adjusted 0.0979 and 0.0667). The authors' preprocessed EEG gives the paper's result exactly (0.1264 against 0.0955, t = 2.7353, adjusted p = 0.0493), and there too the adjusted p rises above 0.05 without
interpolation (0.0562) or without the edge windows (0.1438). The component removal decides the FDR result. With the authors' components the raw EEG has an adjusted p of 0.0261, 0.0447 and 0.0476 under filters (a), (b) and the authors', and with this attempt's own ICA it is above 0.05 under each. Dropping one of the two patients
who share a recording strengthens the difference in the authors' data (adjusted p 0.0321 and 0.0242). With the raw EEG no network is significant after adjustment.''')
N('fig4-vn-tendency','''In VN sigma(beta_hi) is lower in SZ with an unadjusted p of 0.0288 with filter (a) and 0.0217 with (b), adjusted 0.0865 and 0.0885, and both means are within tolerance (0.1368 against 0.1074, 0.1386 against 0.1067). With (a)
the normality test selects the Mann-Whitney test, where the paper reports a t-test. The unadjusted p over the five seeds is 0.0288, 0.0384, 0.0772, 0.0310 and 0.0475 with (a) and 0.0217, 0.0300, 0.0315, 0.0490 and 0.0491 with (b), so one of the ten runs would be not reproduced. Range over the ten runs, mean HC 0.1341 to 0.1386 and SZ
0.1063 to 0.1089. Without log interpolation p is 0.0578 and 0.0436, and below 0.05 in two of the ten runs. Filtering the whole recording first gives 0.0074 and 0.0222, and with (a) the difference then survives adjustment (0.0442).''')
N('fig4-sm-tendency','''In SM the median of sigma(beta_hi) is lower in SZ (0.1090 against 0.0846 with filter (a), 0.1038 against 0.0849 with (b)), but the unadjusted p is 0.0957 and 0.1683, and it is above 0.05 in all ten seed runs. The authors' preprocessed
EEG gives the paper's medians and p = 0.0398, and the raw EEG with the authors' component removal gives 0.0346 (a) and 0.0384 (b). Range over the seeds, median HC 0.1017 to 0.1105 and SZ 0.0805 to 0.0860, Mann-Whitney p 0.0957 to 0.1917. In one run (filter (b), plus 2000) the normality test selects a t-test (p =
0.0734). Filtering the whole recording before the epoch is cut, which the claims file does not do, gives p = 0.0489 with both readings in one seed, with the median in SZ (0.0856 and 0.0813) still out of tolerance.''')
N('fig4-val-fp-dmn-not-significant','''SZ is lower and not significant in VAL, FP and DMN under both filter readings and all seeds (smallest unadjusted p 0.1175). Not all values are within tolerance, the DMN mean in SZ is 0.1341 with (a) and 0.1274 with (b) against 0.1134, and it is out in all
ten runs; with (a) the VAL median in HC (0.1177) and the FP mean in SZ (0.1194) are out too. Range over the ten seed runs, DMN mean in SZ 0.1268 to 0.1350. Without log interpolation the DMN median is not lower in SZ with (a) (0.1218 against 0.1267).''')
N('fig4-topography','''With filter (a), sigma(beta_hi) is higher in HC at 51 of 55 channels, and the difference is largest over the parieto-occipital channels (0.0296 against 0.0204 and 0.0200 over the channels in neither region). The left frontal channels do not
stand out (0.0176 without the FC channels, 0.0200 with them). With filter (b) they do, narrowly (0.0168 against 0.0156, 0.0187 against 0.0150), which would be reproduced. Reading (a) is adopted. The left frontal part is not stable. Over the seeds it holds in two of five runs with (a) and three of five with (b),
and with (a) also when sch_002 is left out, while the majority of channels and the parieto-occipital part hold in all ten. The authors' preprocessed EEG shows both regions. Questions for the authors, which channels form the left frontal cluster, and which filter order is meant.''')
N('figs1-low-range-variability-no-difference','''No network differs in sigma(beta_lo). The smallest adjusted p is 0.563 with filter (a) and 0.901 with (b), and 0.449 or more under all seeds. No channel differs after FDR. The authors' preprocessed EEG agrees (smallest adjusted p 0.891).''')
N('fig5-da-variability-panss-positive','''The correlation is negative but weaker and not significant, Spearman r = -0.2445 (p = 0.1929) with filter (a) and -0.1933 (p = 0.3060) with (b), and -0.1933 to -0.2445 over all ten seed runs. Complete cases, the authors' table of confounders and leaving out either copy of the shared recording give the
same outcome. The authors' preprocessed EEG with their table gives the paper's r = -0.3989 (p = 0.0290); with the dataset's CPZ doses in place of the shifted ones it is -0.4154 (p = 0.0225), so the row shift does not carry the finding. The component removal decides this result. The raw EEG with the authors' component removal gives
-0.3851, -0.4016 and -0.4305 under filters (a), (b) and the authors'. With this attempt's own ICA it is -0.2343 and -0.2156 with the filter's gain removed, and -0.29 to 0.02 over five seeds with the authors' filters, never significant.''')
for c in('fig3-bimodality-hc','fig3-bimodality-sz'): O[c]['outcome']='not_reproduced'
x=O['fig5-da-variability-panss-positive']['deviations']; i=[k for k,v in enumerate(x) if v.startswith('The dataset lacks years')][0]
x[i]="Assumed, as the paper does not say how missing values were handled. The years in education of sch_046 and the CPZ dose of sch_050 are missing in the dataset and are filled with the mean of the other patients, as the authors' table does (sheet SZ_correlation_analysis of miscellaneous/demographics_table.xlsx). Complete cases and the authors' table are variants with the same outcome."
f=d['findings']
f[0]['statement']+=" With either left out, the authors' preprocessed EEG gives 29 bimodal channels in SZ in place of the paper's 35."
f[6]['statement']+=" On noise with one known slope the Butterworth filter makes the high-range slope exceed the low-range slope by 0.55 or 0.73, depending on the reading of its order, so a study that applied it as described would find bimodality without any in the signal; the filters of the files add 0.05 or less."
agree="No change of outcome."
excl=" The notebook now also prints the result without sch_021 and without sch_002."
V=[('table1-groups-matched',1,'reproduced',"Cell 25: sex counts are exact (chi2 0.1773, p 0.6737). Age is 33.07 vs 33.06 (p 0.9993). Education medians are 16 and 16 (p 0.2643, SZ n = 29). With the authors' value for sch_046 the paper's z = 1.0439 is recovered. Neither exclusion (sch_021, sch_002) is run for Table 1.",agree+excl),
('table1-clinical-characteristics',1,'reproduced',"Cell 27: all six means are within 10%. CPZ is 410.5 against 394.16 (n = 29); the others match to rounding. Neither exclusion is run for Table 1.",agree+excl),
('methods-rejected-components',1,'partially_reproduced',"Cell 32: there is no group difference (p 0.51 to 0.77 over ten runs). The means are about 18.8 (all), 19.6/19.2 (HC, a/b) and 18.0/18.3 (SZ), all below tolerance. MARA and Infomax are Python rewrites, not the original toolboxes; indirect support is good. A per-component comparison with EEGLAB/MARA output for a few participants would settle it.",agree+excl+" MATLAB is not available here, so the comparison with EEGLAB and MARA was not made. In its place the notebook prints how the cleaned epochs correlate with the authors' own (0.49 with their filters, against 0.85 between two seeds of the port), and the conclusion now says that a difference between the ports and the originals is not excluded."),
('fig1-representative-slopes',1,'not_reproduced',"Cell 36: beta_hi is significantly above beta_lo at F5 in both groups under every seed and both filters, so the pattern fails. 0 of 8 slopes are within tolerance. The Methods' filter itself produces bimodality; the not_reproduced outcomes for Figures 1 and 3 should be described as failures of the described preprocessing. They do not contradict the paper's finding.",agree+" Described as the verifier asks. A new cell passes noise with one slope through each filter, and a new control applies the component removal to EEG without the filter's gain; the pattern of Figure 1 then holds."+excl),
('fig3-bimodality-hc',0,'not_reproduced',"Cell 34: 55 channels against 36 ± 3.6, under both filters and all seeds. 55 of 55 channels is at least partly a filter artifact, not evidence about the brain signal. With the authors' filter but the notebook's own ICA and MARA, significant bimodal channels fall to 0 and 0; this variant has one seed, and 33 of its 61 ICA runs hit the 512-step limit, so it is weak evidence about the cause.","Outcome changed from partially_reproduced to not_reproduced. The count is far out of tolerance, the criterion has no partial outcome, and the steeper high range that the first version counted as a partial result is in large part made by the filter. Added the noise control (bias 0.55 and 0.73), the count with the filter's gain removed (46 and 45), and, in preprocessing_controls.ipynb, five seeds and a converged ICA for the authors' filters (0 channels in all)."),
('fig3-bimodality-sz',0,'not_reproduced',"Cell 34: 55 channels against 35 ± 3.5, under both filters and all seeds. On the authors' EEG, dropping either sch_002 or sch_021 makes the SZ bimodality count fall from 35 to 29, outside tolerance.","Outcome changed from partially_reproduced to not_reproduced, for the reasons given for fig3-bimodality-hc. The count without either copy of the shared recording is now printed for every main condition, and the notes say that the paper's count depends on it."),
('fig3-bimodality-topography',1,'not_reproduced',"Cell 38: the significant fraction is 1.00 in every region, so it is not higher in parieto-occipital or central. The average difference does follow the paper's order (HC, filter a: 1.36 and 1.33 against 1.11/1.16).",agree+" The conclusion now says that the filter's bias causes this and that it does not contradict the paper. With the filter's gain removed the criterion is met."+excl),
('mean-slopes-no-group-difference',1,'reproduced',"Cell 40: the smallest adjusted p at seed 0 is 0.377 (a) and 0.396 (b). No channel is significant after FDR.",agree+" The result without sch_002 is added beside that without sch_021."),
('broadband-no-group-difference',1,'reproduced',"Cell 42: the smallest adjusted p at seed 0 is 0.925 (a) and 0.823 (b). Unadjusted p is also never below 0.05.",agree+" The result without sch_002 is added. In the re-run on another processor the value with (b) is 0.846."),
('fig4-da-variability-reduced',1,'partially_reproduced',"Cell 44: SZ is lower and both means are in tolerance (a: 0.1300 vs 0.1008; b: 0.1287 vs 0.1010). Unadjusted p is 0.026/0.031, but adjusted p is 0.087/0.091. Three of ten filter-seed runs have unadjusted p above 0.05. It should not be reported from seed 0 alone. Without log interpolation, DA has unadjusted p = 0.085 (a) and 0.058 (b), which would lower that claim to not reproduced; the outcome stands but is fragile. Edge effects of filtering the cut epoch fall in the first and last windows; a run without those windows, or with full-recording filtering, would show the effect.",agree+" The conclusion opens with the seed dependence and gives all ten runs (four above 0.05 in the re-run on another processor, three before). The fit without interpolation and the measure without the first and last window are now shown for all six networks, and preprocessing_controls.ipynb filters the whole recording first."),
('fig4-vn-tendency',1,'reproduced',"Cell 46: p is 0.029/0.022 and adjusted p 0.087/0.091, with means in tolerance. One of ten runs (a, seed + 2000) gives p = 0.077. It should not be reported from seed 0 alone.",agree+" The conclusion opens with the disagreeing seed run, and the result without log interpolation is added (p 0.0578 and 0.0436)."),
('fig4-sm-tendency',1,'not_reproduced',"Cell 48: SZ is lower, but p is 0.096 (a) and 0.168 (b), and above 0.05 in all ten runs. The SZ median is always out of tolerance.",agree+" The variants without log interpolation and without the edge windows are added and agree. Filtering the whole recording first gives p = 0.0489, which the notes report."),
('fig4-val-fp-dmn-not-significant',1,'partially_reproduced',"Cell 50: SZ is lower and not significant in all three networks. The DMN SZ mean is out of tolerance in all ten runs (0.134/0.128 against 0.1134 ± 0.0113).",agree+" The variant without log interpolation is added."),
('fig4-topography',1,'partially_reproduced',"Rests on an assumption. Cell 52: HC is above SZ at 51 (a) and 50 (b) of 55 channels, and parieto-occipital stands out in every run. The left frontal cluster passes in only 5 of 10 runs: seed 0 is partial under (a) and reproduced under (b). It should not be reported from seed 0 alone.",agree+" The conclusion opens with the assumption and the seed dependence."+excl),
('figs1-low-range-variability-no-difference',1,'reproduced',"Cell 54: the smallest adjusted p at seed 0 is 0.563 (a) and 0.903 (b). No channel is significant after FDR.",agree+" The result without sch_002 is added."),
('fig5-da-variability-panss-positive',1,'not_reproduced',"Cell 56: Spearman r is -0.24 (p 0.19) under (a) and -0.19 (p 0.31) under (b). No raw-EEG run with the Methods' filter and the notebook's own ICA is significant. One education value and one CPZ dose are filled with the mean, a choice not stated in prose as an assumption. Complete cases and the authors' table give the same outcome.",agree+" The filling of missing values is now stated as an assumption in the notebook and the deviations. The result without sch_002 and, in preprocessing_controls.ipynb, with five ICA seeds under the authors' filters is added.")]
assert [v[0] for v in V]==[o['claim'] for o in d['outcomes']]
d['verifications']=[{'date':'2026-12-27','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
'reviewed':"Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper's full text. The verifier passed synthetic noise through the helper's filters and IRASA, and checked the resampling, Infomax and fdr helpers on synthetic inputs. It found no place where the claims file misreads the paper. Its report is transcripts/racz-2025/verifier-1-report.md.",
'results':[{'claim':c,'agrees':bool(a),'outcome':o,'reason':r,'response':s} for c,a,o,r,s in V]}]
open(p,'w').write(dump(d))
E
python3 - <<'E'
import yaml
raw=open('attempts/racz-2025-01.yaml').read(); r=yaml.dump(yaml.safe_load(raw),sort_keys=False,allow_unicode=True,width=115,default_flow_style=False)
import difflib; print("roundtrip diff lines", sum(l[0] in '+-' for l in difflib.unified_diff(raw.splitlines(),r.splitlines(),n=0)))
E
python3 $TMPDIR/dev/rec.py; python tools/entry.py check entries/racz-2025; python tools/entry.py handover entries/racz-2025 2>&1 | tail -5; grep -n "—\|rather" attempts/racz-2025-01.yaml; ls tests | head; git diff --stat; date -u
grep -n "0\.85\|0\.998\|removed components" -r $TMPDIR/dev/e1 $TMPDIR/dev/e2 | cut -c1-260 | head
```

```
roundtrip diff lines 575
0 error(s)
wrote executed/racz-2025/handover
conftest.py
test_build_site.py
test_build_targets.py
test_intake.py
test_notify.py
test_protocol_pin.py
test_publish_site.py
test_readme_row.py
test_replicates.py
test_reuse_targets.py
 attempts/racz-2025-01.yaml                  | 678 +++++++++++++++++-----------
 entries/racz-2025/README.md                 |  15 +-
 entries/racz-2025/ei_slopes.py              | 118 ++++-
 entries/racz-2025/entry.yaml                |   5 +-
 entries/racz-2025/reproduce_racz_2025.ipynb | 251 +++++++---
 5 files changed, 727 insertions(+), 340 deletions(-)
Sun Dec 27 15:51:29 UTC 2026
[... 10 more lines not kept]
```

**Agent**

The record passes the check. I'll add the 0.997/0.998 mismatch to it so round 2 sees it, then do a last check of the numbers against the executed outputs.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
p='attempts/racz-2025-01.yaml'; d=yaml.safe_load(open(p))
r=[x for x in d['verifications'][0]['results'] if x['claim']=='methods-rejected-components'][0]
r['response']+=" One number in that conclusion cell is off in the last digit, the agreement of two seeds with filter (a) is 0.998 in the output and 0.997 in the text; it is left for the next revision, since a new run did not fit the time."
open(p,'w').write(yaml.dump(d,sort_keys=False,allow_unicode=True,width=115,default_flow_style=False))
# every 4-decimal number and each |r| in notes must be in an executed output
import re,json
out=open(__import__('os').environ['TMPDIR']+'/dev/e1').read()+open(__import__('os').environ['TMPDIR']+'/dev/e2').read()
paper=open('claims/racz-2025.yaml').read()
for o in d['outcomes']:
    miss=[n for n in re.findall(r'\d\.\d{3,4}\b',o['notes']) if n not in out and n not in paper]
    print(o['claim'],o['outcome'],miss)
nb=json.load(open('entries/racz-2025/reproduce_racz_2025.ipynb'))['cells']+json.load(open('entries/racz-2025/preprocessing_controls.ipynb'))['cells']
for c in nb:
    if c['cell_type']=='markdown':
        m=[n for n in re.findall(r'\d\.\d{3,4}\b',''.join(c['source'])) if n not in out and n not in paper]
        if m: print(c['id'],m)
E
python tools/entry.py check entries/racz-2025 & python -m pytest -q tests/test_protocol_pin.py 2>&1 | tail -3 & wait; git status --short | grep racz; date -u
```

```
table1-groups-matched reproduced []
table1-clinical-characteristics reproduced []
methods-rejected-components partially_reproduced []
fig1-representative-slopes not_reproduced ['0.0001']
fig3-bimodality-hc not_reproduced []
fig3-bimodality-sz not_reproduced []
fig3-bimodality-topography not_reproduced []
mean-slopes-no-group-difference reproduced []
broadband-no-group-difference reproduced []
fig4-da-variability-reduced partially_reproduced ['0.1001']
fig4-vn-tendency reproduced []
fig4-sm-tendency not_reproduced []
fig4-val-fp-dmn-not-significant partially_reproduced []
fig4-topography partially_reproduced []
figs1-low-range-variability-no-difference reproduced []
fig5-da-variability-panss-positive not_reproduced []
c042 ['0.0001']
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python: No module named pytest
0 error(s)
 M attempts/racz-2025-01.yaml
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/0\.1001 to 0\.1027/0.1002 to 0.1027/; s/SZ 0\.1001$/SZ 0.1002/' attempts/racz-2025-01.yaml; grep -n "0\.1001\|0\.1002" attempts/racz-2025-01.yaml; python tools/entry.py check entries/racz-2025; ls executed/racz-2025/handover
```

```
270:    0.1257 to 0.1302, SZ 0.1002 to 0.1027). It is fragile in other ways too. Without log interpolation p is 0.0847 (a)
0 error(s)
ei_slopes.py
preprocessing_controls.ipynb
racz-2025.yaml
reproduce_racz_2025.ipynb
[This command modified 1 file you've previously read: attempts/racz-2025-01.yaml. Call Read before editing.]
```

**Agent**

The round-1 revision of `racz-2025-01` is done: two outcomes changed, and every point in the verifier's report is fixed or answered. Both notebooks passed a clean run (51 and 35 minutes) and the entry check gives 0 errors. Nothing is committed.

## Outcomes changed
`fig3-bimodality-hc` and `fig3-bimodality-sz` go from partially reproduced to **not reproduced**, as the verifier judged. The high range is steeper at all 55 channels, where the paper has 36 and 35, and the criterion has no partial outcome. The verifier agreed with the other 14, which stand.

The attempt now has 6 reproduced, 5 partially reproduced and 5 not reproduced.

## Added or corrected
- **Filter bias:** on noise with a single slope, the Methods' filter makes the high range look steeper by 0.55 or 0.73, depending on how its order is read.
    - With that effect removed, the raw EEG shows the Figure 1 pattern and the Figure 3 topography, with 43 to 46 significant channels.
    - The text now calls the Figure 1 and 3 outcomes failures of the described preprocessing, not contradictions of the paper.
- **Component removal:** a new notebook, `preprocessing_controls.ipynb`, repeats the authors' filters with five ICA seeds and one ICA run to convergence. No channel is bimodal in any of them.
- **Dorsal attention result:** it stays partial but is fragile. The unadjusted p is above 0.05 in 4 of 10 seed runs, and in all 10 without log interpolation.
- **Filtering the whole recording first:** this leaves the bimodality and dorsal attention results as they were. The somatomotor p drops to 0.0489 (one seed), which is noted but does not change the outcome.
- **Shared recording:** every claim that uses patients is now also run without `sch_021` and without `sch_002`. In the authors' own EEG, the SZ count of 35 falls to 29 without either.
- **Smaller fixes:**
    - Filling the two missing patient values is now stated as an assumption.
    - The relevant lines of the authors' script are printed.
    - Conclusions that depend on the ICA seed now say so.

## Not done
- **Comparison with MATLAB's EEGLAB and MARA:** MATLAB is not available here. With the authors' filters, my cleaned EEG correlates with theirs at only 0.49, against 0.85 between two of my own seeds. A difference between my Python versions and the originals is therefore not ruled out, and the notebook says so.
- **One wrong last digit:** the rejected-components conclusion says 0.997 where the output shows 0.998. Correcting it needs another 86-minute run, which did not fit. It is noted in the record for the next revision.
- **Questions for a reader:** none, since the verifier found no misreading of the paper.

Some filter (b) values moved slightly from the first run because the ICA is sensitive to the processor. The conclusions use the new numbers.

## End of run

38 turns, 205 minutes, $5.62 at API prices, result: success.
