# feng-2021 · author-revise-2 · run 53106765386

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/feng-2021/verifier-2-report.md; ls -R entries/feng-2021 | head -60; ls transcripts/feng-2021 paper questions registry* 2>/dev/null; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c30531cd-5f38-49fc-aec4-72f14c895968/tool-results/b132wi1dx.txt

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
Fri Jan  1 07:48:13 UTC 2027
**Round 2 verification: doi:10.1016/j.neuroimage.2021.118565, ds003764 v1.0.5**

The claims file has 39 claims. The attempt record has 39 outcomes: 18 reproduced, 11 partially reproduced, 10 not reproduced, 0 blocked. Cell numbers are 0-based indices in the current notebook.

## 1. Outcomes and assumptions

**I agree with all 39 stated outcomes.** The four I disputed in round 1 now match mine: `fig3b-feedback-group-by-block`, `fig4b-rsa-profiles`, `fig4c-ii-brain-behaviour` and `fig4c-rb-no-brain-behaviour`. I have a reservation about how two outcomes are justified.

- **`fig3b-feedback-group-by-block` (partially reproduced).**
  - The five-degree F test finds 3/9 regions, or at most 4/9. Under the region rule that alone is *not reproduced*. The line at the random-field extent finds 9/9, which is *reproduced*.
  - "Partial" comes from the permutation extent (5/9, cell 86), and the conclusion should say so.
  - The result is stable. The five seeds give extents of 183 to 296 voxels, which leave 8/9 to 5/9 regions, all partial.
- **`fig4c-ii-correlation-grows` (partially reproduced).**
  - The RB claim is judged on the one reading that supports the II claim. In that same reading r grows in both regions (0.125→0.472 and 0.303→0.411, cell 138), which would be *reproduced*.
  - "Partial" is a defensible, cautious choice because other readings disagree. The different rule must be stated.

**Assumptions.** Fifteen outcomes carry `assumed: true`. Each assumption is stated, and each is reasonable:

| Assumption | Outcomes | Support |
[... 523 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,330p docs/protocol.md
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
[... 250 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,819p docs/protocol.md
```

```
- When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
[... 470 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rl feng-2021 --include=* . 2>/dev/null | grep -v '^./.git/' | head -30; cat transcripts/feng-2021/author-revise-1-report.md; cat entries/feng-2021/README.md entries/feng-2021/entry.yaml; wc entries/feng-2021/*; cat questions/feng-2021.yaml; cat tools/entry.py | head -80
```

```
./papers/keys.yaml
./entries/feng-2021/reproduce_feng_2021.ipynb
./entries/feng-2021/README.md
./entries/feng-2021/entry.yaml
./executed/feng-2021/reproduce_feng_2021.ipynb
./executed/feng-2021/.clean-run.json
./executed/feng-2021/.venv/lib/python3.13/site-packages/mistune/renderers/__pycache__/__init__.cpython-313.pyc
./executed/feng-2021/.venv/lib/python3.13/site-packages/mistune/renderers/__pycache__/html.cpython-313.pyc
./executed/feng-2021/.venv/lib/python3.13/site-packages/mistune/plugins/__pycache__/footnotes.cpython-313.pyc
./executed/feng-2021/.venv/lib/python3.13/site-packages/mistune/plugins/__pycache__/__init__.cpython-313.pyc
./executed/feng-2021/.venv/lib/python3.13/site-packages/mistune/plugins/__pycache__/table.cpython-313.pyc
./executed/feng-2021/.venv/lib/python3.13/site-packages/mistune/plugins/__pycache__/formatting.cpython-313.pyc
./executed/feng-2021/.venv/lib/python3.13/site-packages/mistune/_inline/__pycache__/__init__.cpython-313.pyc
./executed/feng-2021/.venv/lib/python3.13/site-packages/mistune/_inline/__pycache__/links.cpython-313.pyc
./executed/feng-2021/.venv/lib/python3.13/site-packages/mistune/_inline/__pycache__/emphasis.cpython-313.pyc
./executed/feng-2021/.venv/lib/python3.13/site-packages/mistune/_inline/__pycache__/delimiters.cpython-313.pyc
./executed/feng-2021/.venv/lib/python3.13/site-packages/mistune/__pycache__/__init__.cpython-313.pyc
./executed/feng-2021/.venv/lib/python3.13/site-packages/mistune/__pycache__/list_parser.cpython-313.pyc
./executed/feng-2021/.venv/lib/python3.13/site-packages/mistune/__pycache__/core.cpython-313.pyc
./executed/feng-2021/.venv/lib/python3.13/site-packages/mistune/__pycache__/inline_parser.cpython-313.pyc
[... 222 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR; cat > $TMPDIR/show.py <<'E'
import nbformat,sys
p,a,b,mode=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
nb=nbformat.read(p,4)
for i,c in enumerate(nb.cells[a:b],a):
    if c.cell_type=='markdown':
        print(f'\n=== [{i}] md\n{c.source}')
    else:
        print(f'\n=== [{i}] code {c.metadata.get("tags")}')
        if 'c' in mode: print(c.source)
        if 'o' in mode:
            for o in c.outputs:
                t=o.get('text') or (o.get('data',{}).get('text/plain') if 'data' in o else str(o.get('evalue')))
                print('--out:\n'+str(t)[:9000])
E
python $TMPDIR/show.py executed/feng-2021/reproduce_feng_2021.ipynb 0 73 o > $TMPDIR/a.txt
python $TMPDIR/show.py executed/feng-2021/reproduce_feng_2021.ipynb 73 112 o > $TMPDIR/b.txt
python $TMPDIR/show.py executed/feng-2021/reproduce_feng_2021.ipynb 112 200 o > $TMPDIR/c.txt
wc -c $TMPDIR/?.txt; cat attempts/feng-2021-01.yaml | wc; python tools/entry.py run --help | tail -20; cat executed/feng-2021/.clean-run.json
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/a.txt
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/a.txt | head -c 29000
```

```
49207 /tmp/claude-1001/a.txt
 50882 /tmp/claude-1001/b.txt
122364 /tmp/claude-1001/c.txt
222453 total
   1304   14119   91029
script itself. The entry's own dependencies come only from its lock file.

positional arguments:
  {lock,check,run,all,handover,upgrade-python,hash}
  entry                 the entry directory, e.g.
                        entries/000582-sargolini-2006; `check` takes several

options:
  -h, --help            show this help message and exit
  --output-dir OUTPUT_DIR
                        where executed notebooks go
  --timeout TIMEOUT     seconds allowed per cell
  --max-minutes MAX_MINUTES
                        a notebook that takes longer than this fails
  --fresh               run: execute even when the executed copies were made
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/b.txt
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/b.txt
```

```
=== [0] md
# Reproducing Feng et al. (2021) from OpenNeuro ds003764

Paper. Feng G, Gan Z, Yi HG, Ell SW, Roark CL, Wang S, Wong PCM, Chandrasekaran B (2021). Neural dynamics
underlying the acquisition of distinct auditory category structures. *NeuroImage* 244, 118565.
[doi:10.1016/j.neuroimage.2021.118565](https://doi.org/10.1016/j.neuroimage.2021.118565). The claims were written
from the author manuscript in PubMed Central (PMC8785192); the supplement was not available.

Dataset. [OpenNeuro ds003764](https://openneuro.org/datasets/ds003764/versions/1.0.5), version 1.0.5,
[doi:10.18112/openneuro.ds003764.v1.0.5](https://doi.org/10.18112/openneuro.ds003764.v1.0.5). The paper cites no
version. This is the newest published one, and the first versions lack the events files and the raw behaviour.

Files. The archive's API lists this snapshot wrongly, so the file list comes from the snapshot's git tag, and
each file is read from the archive by the S3 version whose size and MD5 the tag names (`ds003764.py`).

What was run. Everything starts from the raw images and events. The paper used SPM12; `imaging.py` does the
same steps with other software, and the normalization is a substitute. The authors' deposited maps, fits and code
(`derivatives/`, `codes/`) are used to settle open details, as the regions of Figures 4B and 4C, and as references
beside the results. They never supply an outcome. The only random draws are the null datasets that check the
cluster correction, under each claim's seed and four more. They decide no outcome.
[... 443 more lines not kept]
```

```
numeric block    group F(1,356) = 1.824, p = 0.178; block F(1,356) = 129.818, p = 7.5e-26; inter F(1,356) = 0.021, p = 0.886
  Fisher z (b)                       intercept        group F(1,348) = 1.829, p = 0.177; block F(5,348) = 29.033, p = 1.28e-24; inter F(5,348) = 0.706, p = 0.619

--out:
  Fisher z (b)                       intercept+slope  group F(1,348) = 1.829, p = 0.177; block F(5,348) = 18.650, p = 2.01e-16; inter F(5,348) = 0.855, p = 0.511
  Fisher z (b)                       numeric block    group F(1,356) = 1.829, p = 0.177; block F(1,356) = 127.886, p = 1.53e-25; inter F(1,356) = 0.031, p = 0.86
RDM log, no response as a fifth answer: mean II 0.177, RB 0.136
  correlation (a)                    intercept        group F(1,348) = 2.609, p = 0.107; block F(5,348) = 33.138, p = 1.22e-27; inter F(5,348) = 0.883, p = 0.493

--out:
  correlation (a)                    intercept+slope  group F(1,348) = 2.609, p = 0.107; block F(5,348) = 20.892, p = 2.91e-18; inter F(5,348) = 1.016, p = 0.408
  correlation (a)                    numeric block    group F(1,356) = 2.609, p = 0.107; block F(1,356) = 146.419, p = 1.82e-28; inter F(1,356) = 0.498, p = 0.481
  Fisher z (b)                       intercept        group F(1,348) = 2.652, p = 0.104; block F(5,348) = 32.522, p = 3.4e-27; inter F(5,348) = 0.896, p = 0.484

--out:
  Fisher z (b)                       intercept+slope  group F(1,348) = 2.652, p = 0.104; block F(5,348) = 20.214, p = 1.04e-17; inter F(5,348) = 1.029, p = 0.4
  Fisher z (b)                       numeric block    group F(1,356) = 2.652, p = 0.104; block F(1,356) = 144.408, p = 3.73e-28; inter F(1,356) = 0.578, p = 0.448


=== [48] md
[... 221 more lines not kept]
```

```
=== [73] code ['claim:figs4a-feedback-activation']
--out:
  II p 0.005, complete mask, regressor for no response clusters  5, voxels [2618, 1850, 787, 408, 338]; 7/7 L.IFG/MFG(316) R.IFG/MFG(688) L.IPL(235) R.IPL(111) insula(292) L.MTG(11) occipital(1804)
  II p 0.001, complete mask, regressor for no response clusters  7, voxels [1985, 630, 592, 436, 284]; 7/7 L.IFG/MFG(226) R.IFG/MFG(525) L.IPL(194) R.IPL(91) insula(237) L.MTG(4) occipital(1432)
  RB p 0.005, complete mask, regressor for no response clusters  5, voxels [3275, 2191, 1002, 633, 177]; 7/7 L.IFG/MFG(507) R.IFG/MFG(792) L.IPL(284) R.IPL(122) insula(372) L.MTG(9) occipital(1873)
  RB p 0.001, complete mask, regressor for no response clusters  9, voxels [2549, 602, 518, 480, 454]; 7/7 L.IFG/MFG(367) R.IFG/MFG(655) L.IPL(247) R.IPL(103) insula(299) L.MTG(5) occipital(1508)

--out:
  II p 0.005, complete mask, no response unmodelled clusters  6, voxels [2352, 877, 638, 599, 307]; 7/7 L.IFG/MFG(225) R.IFG/MFG(494) L.IPL(209) R.IPL(91) insula(219) L.MTG(10) occipital(1672)
  II p 0.001, complete mask, no response unmodelled clusters  8, voxels [1676, 487, 447, 253, 239]; 6/7 L.IFG/MFG(169) R.IFG/MFG(397) L.IPL(170) R.IPL(75) insula(180) occipital(1205)
  RB p 0.005, complete mask, no response unmodelled clusters  7, voxels [2875, 1463, 592, 508, 472]; 7/7 L.IFG/MFG(473) R.IFG/MFG(646) L.IPL(248) R.IPL(103) insula(275) L.MTG(5) occipital(1721)
  RB p 0.001, complete mask, no response unmodelled clusters 10, voxels [1231, 971, 864, 442, 434]; 7/7 L.IFG/MFG(343) R.IFG/MFG(485) L.IPL(229) R.IPL(82) insula(213) L.MTG(2) occipital(1389)

--out:
  II p 0.005, 54+ mask, regressor for no response clusters  5, voxels [5084, 2504, 1002, 660, 507]; 7/7 L.IFG/MFG(401) R.IFG/MFG(1019) L.IPL(319) R.IPL(203) insula(314) L.MTG(111) occipital(2869)
  II p 0.001, 54+ mask, regressor for no response clusters  6, voxels [3976, 1241, 742, 561, 539]; 7/7 L.IFG/MFG(285) R.IFG/MFG(741) L.IPL(263) R.IPL(174) insula(251) L.MTG(6) occip
[... 342 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/c.txt
```

```
regressor for no response, IFG of 2 parts: caudate F 8.39, p 0.004, q 0.012; putamen F 10.41, p 0.001, q 0.006; IFG F 9.97, p 0.002, q 0.006; IPL F 13.06, p 0.000, q 0.002; PreCG F 18.99, p 0.000, q 0.000
mixed model, no response unmodelled, IFG of 3 parts: caudate F 2.36, p 0.040, q 0.082; putamen F 2.72, p 0.020, q 0.051; IFG F 2.89, p 0.014, q 0.043; IPL F 4.34, p 0.001, q 0.003; PreCG F 4.78, p 0.000, q 0.002
cells only, no response unmodelled, IFG of 3 parts: caudate F 2.05, p 0.071, q 0.169; putamen F 1.92, p 0.090, q 0.169; IFG F 1.75, p 0.123, q 0.201; IPL F 2.56, p 0.027, q 0.097; PreCG F 2.86, p 0.015, q 0.080
mixed, numeric block, no response unmodelled, IFG of 3 parts: caudate F 9.48, p 0.002, q 0.006; putamen F 12.90, p 0.000, q 0.001; IFG F 13.56, p 0.000, q 0.001; IPL F 18.41, p 0.000, q 0.000; PreCG F 18.57, p 0.000, q 0.000
mixed model, no response unmodelled, IFG of 2 parts: caudate F 2.36, p 0.040, q 0.082; putamen F 2.72, p 0.020, q 0.051; IFG F 2.82, p 0.016, q 0.049; IPL F 4.34, p 0.001, q 0.003; PreCG F 4.78, p 0.000, q 0.002
cells only, no response unmodelled, IFG of 2 parts: caudate F 2.05, p 0.071, q 0.169; putamen F 1.92, p 0.090, q 0.169; IFG F 1.72, p 0.129, q 0.212; IPL F 2.56, p 0.027, q 0.097; PreCG F 2.86, p 0.015, q 0.080
mixed, numeric block, no response unmodelled, IFG of 2 parts: caudate F 9.48, p 0.002, q 0.006; putamen F 12.90, p 0.000, q 0.001; IFG F 13.00, p 0.000, q 0.001; IPL F 18.41, p 0.000, q 0.000; PreCG F 18.57, p 0.000, q 0.000


=== [95] md
**Result: partially reproduced.** In the mixed model three of five regions meet their threshold: IPL (q = 0.018), PreCG (q = 0.001) and the putamen (uncorrected p = 0.046). The IFG (q = 0.091) and caudate (q = 0.157) do not. With no response unmodelled the IFG does too (q = 0.043). The choice of model is decisive: with cells only, one region or none passes, which would be not reproduced, and with the block as a number all five pass (caudate q = 0.012). The paper's F(5,348) has fiv
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/c.txt | head -c 29500
```

```
=== [112] md
### sound-activation-no-group-difference

Sound categorization activation shows no main effect of group and no group-by-block interaction in any region.

> No region showed a significant main effect of group or group-by-block interaction effect

(Results, Feedback-related corticostriatal activations, paragraph 4)

=== [113] code ['claim:sound-activation-no-group-difference']
--out:
complete mask, subject factor, p 0.005: group effect 9 clusters (6 with RB higher), [1852, 427, 227, 183, 165, 139] voxels; interaction F(5) 0, linear 0 clusters
       1852 voxels, cluster p 0.0000, peak 74.42 at (-3, -7, 61) Supp_Motor_Area_L
        427 voxels, cluster p 0.0000, peak 72.00 at (-42, -37, 16) Temporal_Sup_L
        227 voxels, cluster p 0.0004, peak 39.88 at (51, -13, 55) Precentral_R
        183 voxels, cluster p 0.0016, peak 46.27 at (-45, -58, 25) Angular_L
        165 voxels, cluster p 0.0032, peak 48.60 at (-69, -49, 4) Temporal_Mid_L
        139 voxels, cluster p 0.0085, peak 52.78 at (66, -19, 4) Temporal_Sup_R
complete mask, subject factor, p 0.001: group effect 17 clusters (11 with RB higher), [791, 244, 149, 128, 110, 105] voxels; interaction F(5) 0, linear 0 clusters

[... 333 more lines not kept]
```

```
tor, F(4), p 0.005 clusters  0, voxels []; 0/2 
  log, 80 trials RDM, complete, subject factor, linear F(1), p 0.005 clusters  0, voxels []; 0/2 
  log, 80 trials RDM, complete, subject factor, F(4), p 0.001 clusters  0, voxels []; 0/2 
  log, 80 trials RDM, complete, subject factor, linear F(1), p 0.001 clusters  0, voxels []; 0/2 
  log, 80 trials RDM, complete, no subject, F(4), p 0.005 clusters  0, voxels []; 0/2 
  log, 80 trials RDM, complete, no subject, linear F(1), p 0.005 clusters  0, voxels []; 0/2 
  log, 80 trials RDM, complete, no subject, F(4), p 0.001 clusters  0, voxels []; 0/2 
  log, 80 trials RDM, complete, no subject, linear F(1), p 0.001 clusters  0, voxels []; 0/2 
    log, 80 trials RDM, complete, F(1) at the deposited extent 80 clusters  3, voxels [195, 129, 106]; 1/2 L.STG(18)
  log, single blocks RDM, complete, subject factor, F(5), p 0.005 clusters  0, voxels []; 0/2 
  log, single blocks RDM, complete, subject factor, linear F(1), p 0.005 clusters  0, voxels []; 0/2 
  log, single blocks RDM, complete, subject factor, F(5), p 0.001 clusters  0, voxels []; 0/2 
  log, single blocks RDM, complete, subject factor, linear F(1), p 0.001 clusters  0, voxels []; 0/2 

--out:
  log, single blocks RDM, complete, no subject, F(5), p 0.005 clusters  0, voxels []; 0/2 
  log, single blocks RDM, complete, no subject, linear F(1), p 0.005 clusters  0, voxels []; 0/2 
  log, single blocks RDM, complete, no subject, F(5), p 0.001 clusters  0, voxels []; 0/2 
  log, single blocks RDM, complete, no subject, linear F(1), p 0.001 clusters  0, voxels []; 0/2 
    log, single blocks RDM, complete, F(1) at the deposited extent 80 clusters  0, voxels []; 0/2 
[... 262 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +59001 $TMPDIR/c.txt
```

```
<persisted-output>
Output too large (61.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c30531cd-5f38-49fc-aec4-72f14c895968/tool-results/by8abkmoq.txt

Preview (first 2KB):
0.489, Spearman +0.346 to +0.457
(a) sph, raw RDM, same blocks, blocks 1-2 to 5-6: L.STG Pearson +0.069 to +0.372, Spearman +0.150 to +0.341; L.IFGtri Pearson +0.404 to +0.377, Spearman +0.330 to +0.270
(a) sph, raw RDM, all blocks, blocks 1-2 to 5-6: L.STG Pearson +0.083 to +0.528, Spearman +0.149 to +0.444; L.IFGtri Pearson +0.309 to +0.440, Spearman +0.307 to +0.320
(a) aal, log RDM, same blocks, blocks 1-2 to 5-6: L.STG Pearson +0.080 to +0.452, Spearman +0.133 to +0.384; L.IFGtri Pearson +0.366 to +0.509, Spearman +0.341 to +0.424
(a) aal, log RDM, all blocks, blocks 1-2 to 5-6: L.STG Pearson +0.114 to +0.580, Spearman +0.101 to +0.540; L.IFGtri Pearson +0.197 to +0.633, Spearman +0.224 to +0.554
(a) aal, raw RDM, same blocks, blocks 1-2 to 5-6: L.STG Pearson +0.193 to +0.419, Spearman +0.233 to +0.376; L.IFGtri Pearson +0.392 to +0.531, Spearman +0.391 to +0.466
(a) aal, raw RDM, all blocks, blocks 1-2 to 5-6: L.STG Pearson +0.198 to +0.548, Spearman +0.190 to +0.467; L.IFGtri Pearson +0.175 to +0.637, Spearman +0.246 to +0.572


=== [139] md
**Result: partially reproduced.** In the left STG the correlation grows from blocks 1-2 to 5-6 in nearly every reading (0.127 to 0.473 with the mean over spheres in the deposited clusters, 0.167 to 0.372 with one RDM). In the IFG it depends on the reading: with the mean over spheres it grows by Pearson's r (0.303 to 0.409) and not by Spearman's (0.351 to 0.308), and with one RDM from the deposited cluster it hardly changes (0.073 to 0.086). In the whole AAL2 regions it grows in both under every reading. The paper gives no test of the change and neither does this.

=== [140] md
### fig4c-rb-no-brain-behaviour

In RB learners the neural representations in the left STG and left triangular IFG ar
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +59001 $TMPDIR/c.txt | head -c 29000
```

```
0.489, Spearman +0.346 to +0.457
(a) sph, raw RDM, same blocks, blocks 1-2 to 5-6: L.STG Pearson +0.069 to +0.372, Spearman +0.150 to +0.341; L.IFGtri Pearson +0.404 to +0.377, Spearman +0.330 to +0.270
(a) sph, raw RDM, all blocks, blocks 1-2 to 5-6: L.STG Pearson +0.083 to +0.528, Spearman +0.149 to +0.444; L.IFGtri Pearson +0.309 to +0.440, Spearman +0.307 to +0.320
(a) aal, log RDM, same blocks, blocks 1-2 to 5-6: L.STG Pearson +0.080 to +0.452, Spearman +0.133 to +0.384; L.IFGtri Pearson +0.366 to +0.509, Spearman +0.341 to +0.424
(a) aal, log RDM, all blocks, blocks 1-2 to 5-6: L.STG Pearson +0.114 to +0.580, Spearman +0.101 to +0.540; L.IFGtri Pearson +0.197 to +0.633, Spearman +0.224 to +0.554
(a) aal, raw RDM, same blocks, blocks 1-2 to 5-6: L.STG Pearson +0.193 to +0.419, Spearman +0.233 to +0.376; L.IFGtri Pearson +0.392 to +0.531, Spearman +0.391 to +0.466
(a) aal, raw RDM, all blocks, blocks 1-2 to 5-6: L.STG Pearson +0.198 to +0.548, Spearman +0.190 to +0.467; L.IFGtri Pearson +0.175 to +0.637, Spearman +0.246 to +0.572


=== [139] md
**Result: partially reproduced.** In the left STG the correlation grows from blocks 1-2 to 5-6 in nearly every reading (0.127 to 0.473 with the mean over spheres in the deposited clusters, 0.167 to 0.372 with one RDM). In the IFG it depends on the reading: with the mean over spheres it grows by Pearson's r (0.303 to 0.409) and not by Spearman's (0.351 to 0.308), and with one RDM from the deposited cluster it hardly changes (0.073 to 0.086). In the whole AAL2 regions it grows in both under every reading. The paper gives no test of the change and neither does this.

=== [140] md
### fig4c-rb-no-brain-behaviour

In RB learners the neural representations in the left STG and left triangular IFG are not correlated with accuracy.

> but not among RB learners in the L.STG (block 1-2: r = −0.26, P = 0.17, block 3-4: r = 0.01, P = 0.99, and block 5-6: r = −0.06, P = 0.73) nor L.IFGtri (block 1-2: r = 0.11, P = 0.55, block 3-4: r = 
[... 276 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88001 $TMPDIR/c.txt | head -c 20000
```

```
sters  0, voxels []
  log RDM, 54+, one group, subject factor, p 0.005 clusters  0, voxels []
  log RDM, 54+, two groups, p 0.005            clusters  0, voxels []
  log RDM, 54+, two groups, subject factor, p 0.005 clusters  0, voxels []
  raw RDM, 54+, one group, p 0.005             clusters  0, voxels []
    same, at the deposited extent 80           clusters  0, voxels []
  raw RDM, 54+, one group, subject factor, p 0.005 clusters  0, voxels []
  raw RDM, 54+, two groups, p 0.005            clusters  0, voxels []
  raw RDM, 54+, two groups, subject factor, p 0.005 clusters  0, voxels []
  log, 80 trials RDM, complete, one group, p 0.005 clusters  0, voxels []
    same, at the deposited extent 80           clusters  0, voxels []
  log, 80 trials RDM, complete, one group, subject factor, p 0.005 clusters  0, voxels []
  log, 80 trials RDM, complete, two groups, p 0.005 clusters  0, voxels []
  log, 80 trials RDM, complete, two groups, subject factor, p 0.005 clusters  0, voxels []
  raw, 80 trials RDM, complete, one group, p 0.005 clusters  0, voxels []
    same, at the deposited extent 80           clusters  0, voxels []
  raw, 80 trials RDM, complete, one group, subject factor, p 0.005 clusters  0, voxels []
  raw, 80 trials RDM, complete, two groups, p 0.005 clusters  0, voxels []
  raw, 80 trials RDM, complete, two groups, subject factor, p 0.005 clusters  0, voxels []
inverted-U v2 [-0.8  1.2  0.4  0.  -0.8]
[... 254 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +108001 $TMPDIR/c.txt
```

```
DM, 54+, one group, p 0.005             clusters  0, voxels []; 0/5 
    same, at the deposited extent 60           clusters  2, voxels [148, 66]; 1/5 R.PreCGv(45)
  raw RDM, 54+, one group, subject factor, p 0.005 clusters  0, voxels []; 0/5 
  raw RDM, 54+, two groups, p 0.005            clusters  0, voxels []; 0/5 
  raw RDM, 54+, two groups, subject factor, p 0.005 clusters  0, voxels []; 0/5 
  log, 80 trials RDM, complete, one group, p 0.005 clusters  0, voxels []; 0/5 
    same, at the deposited extent 60           clusters  1, voxels [94]; 0/5 
  log, 80 trials RDM, complete, one group, subject factor, p 0.005 clusters  0, voxels []; 0/5 
  log, 80 trials RDM, complete, two groups, p 0.005 clusters  0, voxels []; 0/5 
  log, 80 trials RDM, complete, two groups, subject factor, p 0.005 clusters  0, voxels []; 0/5 
  raw, 80 trials RDM, complete, one group, p 0.005 clusters  0, voxels []; 0/5 
    same, at the deposited extent 60           clusters  2, voxels [115, 62]; 1/5 R.PreCGv(40)
  raw, 80 trials RDM, complete, one group, subject factor, p 0.005 clusters  0, voxels []; 0/5 
  raw, 80 trials RDM, complete, two groups, p 0.005 clusters  0, voxels []; 0/5 
  raw, 80 trials RDM, complete, two groups, subject factor, p 0.005 clusters  0, voxels []; 0/5 
variant v3 [-0.8  0.   0.4  1.2 -0.8]
  log RDM, complete, one group, p 0.005        clusters  0, voxels []; 0/5 

--out:
    same, at the deposited extent 60           clusters  0, voxels []; 0/5 
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,420p attempts/feng-2021-01.yaml
```

**Agent calls Bash**

```bash
sed -n 420,860p attempts/feng-2021-01.yaml
```

```
schema_version: 3
id: feng-2021-01
datasets:
- archive: openneuro
  id: ds003764
  version: "1.0.5"
  doi: 10.18112/openneuro.ds003764.v1.0.5
  relation: primary
paper: doi:10.1016/j.neuroimage.2021.118565
date: 2026-12-31
entry: feng-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 400 more lines not kept]
```

```
<persisted-output>
Output too large (33.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c30531cd-5f38-49fc-aec4-72f14c895968/tool-results/be96r7k9s.txt

Preview (first 2KB):
  notes: All 15 regions are found under every reading, in one cluster of about 10,000 voxels.
  deviations:
  - The images were processed with this entry's own code in place of SPM12, with an affine and diffeomorphic
    normalization to the MNI152NLin2009cAsym template in place of SPM's unified segmentation. The other steps
    follow the Methods (Univariate activation analysis, paragraphs 1 and 2).
  - Group tests use the voxels where all 60 participants have gray-matter data (30,110 of 68,870), which leaves
    out much of the pallidum, putamen and superior parietal cortex. A mask of voxels with at least 54 participants
    is shown as a variant.
  - The voxel threshold is p 0.005, which the Figure 5 legend gives and the headers of the deposited maps
    show for Figures 3B to 6. p 0.001 is shown.
- claim: figs5b-sound-activation-decreases-ii
  outcome: reproduced
  notebook: reproduce_feng_2021.ipynb
  output: claim:figs5b-sound-activation-decreases-ii
  assumed: true
  notes: With a subject factor, clusters with lower activation in block 6 lie in the STG and in SMG/IPL/PreCG
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 860,1304p attempts/feng-2021-01.yaml
```

```
so the headers are consistent with the data and the described gap is not. No sidecar gives the slice thickness
    or spacing.
  notebook: reproduce_feng_2021.ipynb
  output: finding-slice-spacing
- kind: metadata_error
  severity: minor
  statement: Every event has a duration of 0 in all 360 events files, though the sidecar describes the column
    as the duration of the sound or feedback. The paper gives 0.5 s and 0.75 s.
  notebook: reproduce_feng_2021.ipynb
  output: finding-durations
- kind: metadata_insufficient
  severity: minor
  statement: There is no participants.tsv. Group, sex and age are only in sourcedata/Participant_info.xlsx,
    and the group also in the structure column of the events files.
  notebook: reproduce_feng_2021.ipynb
  output: finding-participants
- kind: other
  about: data
  severity: minor
  statement: The folder metadata/ holds the same 17 files as derivatives/, with the same checksums and nothing
[... 425 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/feng-2021/groupstats.py; nproc; free -g | head -2; lscpu | grep Model
```

```
"""Group statistics for ds003764: factorial models over participants x levels, cluster correction, and the region rule.

- Cluster FWER 0.05 by random-field theory as SPM12 computes it (spm_P_RF, spm_est_smoothness; Friston et al. 1994,
  Worsley et al. 1996). Methods: "cluster-level FWER ... as implemented in the SPM package".
- Factorial(subject=True) has a subject factor, so every effect is tested against the within-participant error with
  (n-2)(K-1) degrees of freedom. This is what the degrees of freedom in the headers of the deposited maps show
  (290 for six blocks, 232 for five windows; O6a). subject=False has group and block cells only (O6b).
- Both error models test the group effect on the same error as the block effect, which is not an error between
  participants. OneSample with g is the two-sample t-test on participants' means.
- permuted: the largest cluster of each effect when group labels are permuted or participants' changes over blocks
  change sign. It gives the extent for cluster FWER 0.05 without the random-field formula, and keeps the variation
  between participants. A check of the correction, not the paper's method.
- The region rule (claims file, header) uses AAL2. The names map to AAL2 regions as REG lists. IFG is the opercular,
  triangular and orbital parts (IFG_Orb_2), MFG is Frontal_Mid_2, medial SFG/ACC is Frontal_Sup_Medial and
  Cingulate_Ant, dmPFC is Frontal_Sup_Medial. A Table 1 cluster is the AAL2 region that holds, or is nearest to, its peak."""
import math
import numpy as np
from scipy import ndimage as ndi, stats
from scipy.special import gammaln
from imaging import GA, GSH, GX3, ap
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,640p attempts/feng-2021-01.yaml
```

```
notes: All 15 regions are found under every reading, in one cluster of about 10,000 voxels.
  deviations:
  - The images were processed with this entry's own code in place of SPM12, with an affine and diffeomorphic
    normalization to the MNI152NLin2009cAsym template in place of SPM's unified segmentation. The other steps
    follow the Methods (Univariate activation analysis, paragraphs 1 and 2).
  - Group tests use the voxels where all 60 participants have gray-matter data (30,110 of 68,870), which leaves
    out much of the pallidum, putamen and superior parietal cortex. A mask of voxels with at least 54 participants
    is shown as a variant.
  - The voxel threshold is p 0.005, which the Figure 5 legend gives and the headers of the deposited maps
    show for Figures 3B to 6. p 0.001 is shown.
- claim: figs5b-sound-activation-decreases-ii
  outcome: reproduced
  notebook: reproduce_feng_2021.ipynb
  output: claim:figs5b-sound-activation-decreases-ii
  assumed: true
  notes: With a subject factor, clusters with lower activation in block 6 lie in the STG and in SMG/IPL/PreCG
    at p 0.005 for both the five-degree test and a falling line. The two parts are not equally strong. SMG/IPL/PreCG
    holds 125 voxels of two clusters with peaks at the dorsal precentral and superior frontal cortex. The
    STG holds 6 voxels of a cluster whose peak is in the right middle temporal gyrus, so that part counts
    by the region rule but may be spill-over. Without a subject factor at most one of the two is found. The
[... 201 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 640,862p attempts/feng-2021-01.yaml
```

```
beside them and decide no outcome.
- claim: fig4c-ii-brain-behaviour
  outcome: partially_reproduced
  notebook: reproduce_feng_2021.ipynb
  output: claim:fig4c-ii-brain-behaviour
  measured:
  - 0.137
  - 0.473
  - 0.377
  - 0.409
  assumed: true
  notes: 'The criterion counts any combination of readings. With the mean over spheres in the deposited clusters
    (log RDM, same blocks, Pearson) three of the four correlations are positive with p < 0.05, in both regions:
    STG blocks 5-6 r = 0.473, IFG blocks 3-4 r = 0.377 and blocks 5-6 r = 0.409. The STG value for blocks
    3-4 is not significant (0.137), and no reading gives it (0.52 in the paper; at most 0.173 here). The whole
    AAL2 regions, which were not chosen on these data, give the same three, with one neural RDM per region
    (0.402, 0.504 and 0.490) and with the mean over spheres. With one RDM from the deposited clusters only
    the STG at blocks 5-6 is significant (0.372), so the outcome rests on the reading. Question for the authors,
    are the ROI fits one RDM per region or the mean of the searchlight map, in which voxels, over which blocks
    is accuracy taken, and which coefficient is reported?'
[... 203 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1290,1304p attempts/feng-2021-01.yaml; cat > $TMPDIR/code.py <<'E'
import nbformat
nb=nbformat.read('entries/feng-2021/reproduce_feng_2021.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type=='code': print(f'\n=== [{i}] {c.metadata.get("tags")}\n{c.source}')
E
python $TMPDIR/code.py > $TMPDIR/code.txt; wc $TMPDIR/code.txt; grep -n '=== \[7[01]\]\|=== \[11[56]\]' $TMPDIR/code.txt
```

```
of 60 voxels.
  - claim: fig6b-rb-inverted-u
    agrees: true
    outcome: not_reproduced
    reason: At most 1/5 (R.PreCGv) at FWER 0.05 (cell 113). (C) The share of each deposited cluster inside
      the masks would show whether failures come from coverage or from weak effects.
    response: No change of outcome. The coverage section shows that the right IPL/SPL is poorly covered (40%).
      At the permutation extent (284 voxels) nothing survives on the main reading.
  - claim: fig6c-rb-increasing
    agrees: true
    outcome: not_reproduced
    reason: 0/3 at FWER 0.05 under all readings (cell 115). (C) The share of each deposited cluster inside
      the masks would show whether failures come from coverage or from weak effects.
    response: No change of outcome. The coverage section shows that the right IPL is poorly covered (29%).
      The permutation extent (290 voxels) changes nothing.
  480  6301 49274 /tmp/claude-1001/code.txt
195:=== [71] None
333:=== [116] None
```

**Agent calls Bash**

```bash
sed -n 1,60p $TMPDIR/code.txt; echo ------; sed -n 190,345p $TMPDIR/code.txt
```

```
=== [1] None
import math, os
for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[k] = "1"   # many small fits
import time, warnings
import numpy as np, pandas as pd, matplotlib.pyplot as plt
from joblib import Parallel, delayed
from scipy import io as sio, ndimage as ndi, stats
import io, zlib
import behaviour as bh, ds003764 as ds, groupstats as gs, imaging as im
warnings.filterwarnings("ignore", category=RuntimeWarning); np.set_printoptions(legacy="1.25"); pd.set_option("display.width", 200, "display.max_columns", 40)
started = time.time(); snap = ds.Snapshot(); trials = ds.events(snap); sounds = ds.sounds(snap); S = ds.SUBJECTS
g = trials.groupby("sub").group.first()[S].values; GN = ["II", "RB"]
table = lambda col, d=trials: d.groupby(["sub", "block"])[col].mean().unstack().loc[S].values
print(f"{ds.DATASET} {ds.VERSION}: {len(snap.large)} large files matched to an S3 version by MD5 and size, among {snap.n_versions} versions; {len(snap.small)} small files from the tag; {time.time()-started:.0f} s")

=== [3] ['sanity']
print("participants per group:", dict(zip(GN, np.bincount(g))), "; trials", len(trials), "; trials per block", sorted(trials.groupby(["sub", "block"]).size().unique()), "; every sound once per block:", bool((trials.groupby(["sub", "block"]).item.nunique() == 40).all()))
info = snap.excel("sourcedata/Participant_info.xlsx"); print("Participant_info.xlsx:", info.shape, list(info.columns)); print(info.describe(include="all").T.iloc[:, :8].to_string())
x = snap.excel("sourcedata/Participants_behav.xlsx"); x.columns = [c.replace("subject code", "sub").replace("stim.", "") for c in x.columns]; x = x.sort_values(["sub", "block", "stim_onset"]).reset_index(drop=True)
print("events.tsv against Participants_behav.xlsx: largest onset difference %.1e s, items equal %s, responses equal %s, RT difference %.1e ms" % (abs(x.stim_onset-trials.onset).max(), (x.item == trials.item).all(), (x.RESP.fillna(0) == trials.resp).all(), abs(x.R
[... 196 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 345,480p $TMPDIR/code.txt; grep -n -i "feng-2021" -r papers/keys.yaml; grep -n "figs5cd\|fig4c-ii-correlation\|fig3b-feedback" -A25 claims/feng-2021.yaml | head -150
```

```
for (m, n), (X, M, two) in FA.items():
        for sf, A in two.items():
            up = gs.volume(A.group()[1], M) if sign else None
            for p in P2:
                tests = (("F(1)", A.group()[0], 1),) if what == "group" else ((f"F({A.K-1})", A.omni(what), A.K-1), ("linear F(1)", A.line(what, wk(A))[0], 1))
                for nm, st, df in tests: atlas.line(f"{n} RDM, {m}, {'subject factor' if sf else 'no subject'}, {nm}, p {p}", A.clusters(st, "F", df, p), key, up)
        A = two[True]; st = A.group()[0] if what == "group" else A.line(what, wk(A))[0]; c = A.clusters(st, "F", 1, .005, extent=extent); atlas.line(f"  {n} RDM, {m}, F(1) at the deposited extent {extent}", c, key, gs.volume(A.group()[1], M) if sign else None)
        if m == "complete" and n == "log": atlas.table(c, key=key)
xyz = im.GX3.reshape(im.GSH+(3,))

=== [118] ['claim:fig4a-rsa-main-effect-block']
rsa_effect("block", "block", 60)
X, M, two = FA["complete", "log"]; A = two[True]; D = deposited["main_effect_of_block"][0]
weights(A, "block", {"line": w5, "learning curve, II": np.array([-.07, 0, .02, .02, .03]), "learning curve, RB": np.array([-.07, -.02, .01, .03, .05]), "windows 1-2 against 4-5": np.array([-1, -1, 0, 1, 1.]), "last minus first": np.array([-1, 0, 0, 0, 1.]), "first against the rest": np.array([-4, 1, 1, 1, 1.]), "inverted U": np.array([-.8, .2, 1.2, .2, -.8])}, D, M, "block")
k, _ = perm("fig4a-rsa-main-effect-block", X, M, "block", A, w5, deposited=60); atlas.line(f"linear F(1) at the permutation extent {k}", A.clusters(A.line("block", w5)[0], "F", 1, .005, extent=k), "block")

=== [121] ['claim:fig4a-rsa-main-effect-group']
rsa_effect("group", "group", 60, True)
for i, n in enumerate(RDMS):
    X, M = grp.maps(RS[:, :, i].mean(1)); O = gs.OneSample(X, M, g)
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 44,150p claims/feng-2021.yaml; sed -n 845,935p claims/feng-2021.yaml; grep -n "proposed" -B3 -A25 schemas/attempt*.json | head -120
```

```
#   residual degrees of freedom, as in the results; the numeric block is a variant.
# - Perceptual RDM (Behavioral data modeling, paragraph 2; stRSA, paragraph 3): standardized Euclidean
#   distance (each dimension divided by its SD over the 40 sounds) between the sounds of a structure on
#   log-transformed spectral and temporal modulation frequency.
# - Strategy models (Model-Based Analyses): per learner and block, unidimensional (UC, 2 versions, 4
#   parameters), conjunctive (CC, 3, and its optimal version, 1), CC* (2 versions, 4), linear (LC, 5, and
#   its optimal version, 1), minimum distance (MDC, 6), equal response frequency (0) and biased response
#   frequency (3). Maximum likelihood, BIC = r ln N - 2 ln L, smallest BIC wins.
# - Univariate GLM (Univariate activation analysis): SPM12; realignment, T1 coregistered to the mean
#   functional image, segmentation-normalization to MNI, 6 mm FWHM smoothing; regressors for sound
#   categorization, correct feedback and incorrect feedback, canonical HRF without derivatives, 128 s high
#   pass, AR(1), regressors for outlier scans (outside 3 SD of the global mean or composite movement above
#   1 mm), six movement parameters and session mean, gray-matter mask. No slice-timing correction is
#   mentioned. The normalized voxel size is not given; 3 mm is used, as the peaks of Table 1 lie on a 3 mm
#   grid. How no-response feedback was modelled is not said; the readings are a regressor of no interest,
#   or left unmodelled. Feedback against baseline is read as correct and incorrect together.
# - ROI analysis (same section, last paragraph): 12 AAL regions (IFG, IPL, putamen, caudate, STG, PreCG in
#   each hemisphere), estimates averaged over voxels per block and participant; the two hemispheres are
#   combined in the Results. AAL has three IFG parts (opercular, triangular, orbital) and the paper does
#   not say which make the IFG; the readings are all three, or the opercular and triangular parts. The
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import re,os
t=open(os.environ.get('TMPDIR','/tmp')+'/c.txt').read()
rows=re.findall(r'^\((a|b)\) (dep|sph|aal), (log|raw) RDM, (same|all) blocks, blocks 1-2 to 5-6: L.STG Pearson (\S+) to (\S+), Spearman (\S+) to (\S+); L.IFGtri Pearson (\S+) to (\S+), Spearman (\S+) to (\S+)',t,re.M)
from collections import Counter
C=Counter();D={}
for r in rows:
    v=list(map(lambda s: float(s.rstrip(',;')),r[4:]))
    for n,i in(('P',0),('S',2)):
        s=v[i+1]>v[i]; f=v[i+5]>v[i+4]; k='both' if s and f else 'one' if s or f else 'none'
        C[k]+=1; D.setdefault((r[0],r[1]),Counter())[k]+=1; D.setdefault((r[0],n),Counter())[k]+=1
print(len(rows),C);[print(k,dict(v)) for k,v in sorted(D.items())]
E
```

```
24 Counter({'both': 34, 'one': 13, 'none': 1})
('a', 'P') {'both': 11, 'one': 1}
('a', 'S') {'one': 3, 'both': 9}
('a', 'aal') {'both': 8}
('a', 'dep') {'both': 6, 'one': 2}
('a', 'sph') {'both': 6, 'one': 2}
('b', 'P') {'both': 8, 'one': 4}
('b', 'S') {'one': 5, 'none': 1, 'both': 6}
('b', 'aal') {'both': 8}
('b', 'dep') {'both': 3, 'one': 4, 'none': 1}
('b', 'sph') {'one': 5, 'both': 3}
```

**Agent calls Bash**

```bash
date -u; cp -r executed/feng-2021/reproduce_feng_2021.ipynb $TMPDIR/old_exec.ipynb
cat > $TMPDIR/patch1.py <<'E'
p='entries/feng-2021/groupstats.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rep('''  Cingulate_Ant, dmPFC is Frontal_Sup_Medial. A Table 1 cluster is the AAL2 region that holds, or is nearest to, its peak."""''',
'''  Cingulate_Ant, dmPFC is Frontal_Sup_Medial. A Table 1 cluster is the AAL2 region that holds, or is nearest to, its peak.
- The 54+ mask fills a participant without data with the mean of their group, and its rows keep the full degrees of freedom,
  which understates the variance a little. The mask "54+ counted" is the same voxels with only the participants who have
  data counted, in the means, the degrees of freedom and the standard errors, voxel by voxel (seen, Fit.count)."""''')
rep('''class Fit:
''','''def seen(Y, g):
    """Y with NaN for participants without data at a voxel: filled with the group's mean (so their residual is 0), and the
    number of participants with data per group and voxel, or None when nobody is missing."""
    ok = np.isfinite(Y.reshape(len(Y), -1, Y.shape[-1])).all(1)
    if ok.all(): return Y, None
    Y = Y.copy(); c = np.unique(g)
    for a in c:
        i = np.flatnonzero(g == a); w = ok[i].reshape(len(i), *[1]*(Y.ndim-2), -1); m = np.where(w, Y[i], 0).sum(0)/ok[i].sum(0); Y[i] = np.where(w, Y[i], m)
    return Y, np.stack([ok[g == a].sum(0) for a in c])
class Fit:
''')
rep('''s.R = resels(mask, s.fw)
''','''s.R = resels(mask, s.fw); s.dfv = s.seen = None
    def count(s, n, ng, per):
        """Mean square and degrees of freedom of the participants with data (n: groups x voxels, ng: all, per: df per participant)."""
        if n is not None: s.seen = n; s.dfv = (n.sum(0)-len(n))*per; s.r = (1/n).sum(0)/(1/np.asarray(ng)).sum(); s.ms = s.ms*s.df/s.dfv*s.r
''')
rep('''        lab, n = ndi.label(v > u, G18); out = []''','''        uv = u if s.dfv is None else volume(stats.t.isf(p, s.dfv) if kind == "T" else stats.f.isf(p, df1, s.dfv), s.mask)
        lab, n = ndi.label(v > uv, G18); out = []''')
rep('''        s.Y = Y; s.g = np.asarray(g); s.n,''','''        s.g = np.asarray(g); Y, n = seen(Y, s.g); s.Y = Y; s.n,''')
rep('''        super().__init__(r.reshape(-1, Y.shape[2]).astype(np.float32), (s.n-2)*(s.K-1 if subject else s.K), mask)
''','''        super().__init__(r.reshape(-1, Y.shape[2]).astype(np.float32), (s.n-2)*(s.K-1 if subject else s.K), mask); s.count(n, s.ng, s.K-1 if subject else s.K)
''')
rep('''        w = np.asarray(w, float); return np.tensordot(w, s.M[a], 1)/np.sqrt(s.ms*(w@w)/s.ng[a])''','''        w = np.asarray(w, float); k = 1 if s.seen is None else s.ng[a]/s.seen[a]/s.r; return np.tensordot(w, s.M[a], 1)/np.sqrt(s.ms*k*(w@w)/s.ng[a])''')
rep('''        s.n, s.K, _ = Y.shape; s.M = Y.mean(0); r = Y-s.M''','''        Y, n = seen(Y, np.zeros(len(Y), int)); s.n, s.K, _ = Y.shape; s.M = Y.mean(0); r = Y-s.M''')
rep('''(s.n-1)*(s.K-1 if subject else s.K), mask)
''','''(s.n-1)*(s.K-1 if subject else s.K), mask); s.count(n, [s.n], s.K-1 if subject else s.K)
''')
rep('''        if g is None: r = Y-Y.mean(0); df = len(Y)-1''','''        Y, n = seen(Y, np.zeros(len(Y), int) if g is None else np.asarray(g))
        if g is None: r = Y-Y.mean(0); df = len(Y)-1''')
rep('''        super().__init__(r.astype(np.float32), df, mask); s.stat''','''        super().__init__(r.astype(np.float32), df, mask); s.count(n, [len(Y)] if g is None else np.bincount(g), 1); s.stat''')
rep('''brain voxels, returned on the mask: "complete" (voxels with data in all 60, main) or "54+" (at least 54, a
    participant without data taking the mean of their group at that level)."""''','''brain voxels, returned on the mask: "complete" (voxels with data in all 60, main), "54+" (at least 54, a
    participant without data taking the mean of their group at that level) or "54+ counted" (the same voxels, NaN for a
    participant without data, which the models above leave out)."""''')
rep('''(54 if mask == "54+" else len(s.g))''','''(54 if mask[:3] == "54+" else len(s.g))''')
open(p,'w').write(s)
E
python $TMPDIR/patch1.py
cat > $TMPDIR/test.py <<'E'
import sys; sys.path.insert(0,'entries/feng-2021')
import numpy as np, groupstats as gs
from scipy import stats
rng=np.random.default_rng(0); mask=np.zeros((9,9,9),bool); mask[1:8,1:8,1:8]=1; V=mask.sum(); g=np.repeat([0,1],30); rng.shuffle(g)
Y=rng.normal(size=(60,5,V))+rng.normal(size=(60,1,V)); w=np.arange(5)-2.
for v in range(0,V,2): Y[rng.choice(60,rng.integers(1,7),replace=False),:,v]=np.nan
def ols(y,X,c):
    b,_,r,_=np.linalg.lstsq(X,y,rcond=None); e=y-X@b; df=len(y)-r; ms=e@e/df; C=np.atleast_2d(c); q=C@b; return float(q@np.linalg.pinv(C@np.linalg.pinv(X.T@X)@C.T)@q/np.linalg.matrix_rank(C)/ms),df
mx=0
for v in list(range(6)):
    ok=np.isfinite(Y[:,0,v]); y=Y[ok][:,:,v]; gg=g[ok]; n=len(y); cell=np.zeros((n*5,10)); [cell.__setitem__((i*5+j,gg[i]*5+j),1) for i in range(n) for j in range(5)]
    sub=np.kron(np.eye(n),np.ones((5,1)))
    for sf in (0,1):
        A=gs.Factorial(Y,g,mask,bool(sf)); X=np.hstack([cell,sub]) if sf else cell; pad=np.zeros(n if sf else 0)
        for what,c in (("block",np.r_[w,w,pad]),("inter",np.r_[w,-w,pad])):
            f,df=ols(y.ravel(),X,c); mx=max(mx,abs(f/A.line(what,w)[0][v]-1)); assert df==(A.df if A.dfv is None else A.dfv[v])
        D=np.array([np.r_[np.eye(5)[j]-np.eye(5)[4],-(np.eye(5)[j]-np.eye(5)[4]),pad] for j in range(4)]); mx=max(mx,abs(ols(y.ravel(),X,D)[0]/A.omni("inter")[v]-1))
        if not sf: mx=max(mx,abs(ols(y.ravel(),X,np.r_[np.ones(5),-np.ones(5)])[0]/A.group()[0][v]-1))
        for a in (0,1): mx=max(mx,abs(ols(y.ravel(),X,np.r_[w*(a==0),w*(a==1),pad])[0]/A.one(a,w)[v]**2-1))
        B=gs.OneGroup(Y[g==0],mask,bool(sf)); k=gg==0; yy=y[k]; m=len(yy); c5=np.kron(np.ones((m,1)),np.eye(5)); XX=np.hstack([c5,np.kron(np.eye(m),np.ones((5,1)))]) if sf else c5
        mx=max(mx,abs(ols(yy.ravel(),XX,np.r_[w,np.zeros(m if sf else 0)])[0]/B.t(w)[v]**2-1))
    z=y.mean(1); mx=max(mx,abs(stats.ttest_ind(z[gg==0],z[gg==1])[0]/gs.OneSample(Y.mean(1),mask,g).stat[v]-1), abs(stats.ttest_1samp(z[gg==0],0)[0]/gs.OneSample(Y.mean(1)[g==0],mask).stat[v]-1))
print("largest relative difference from direct fits",mx)
A=gs.Factorial(Y,g,mask); print(len(A.clusters(A.line("block",w)[0],"F",1,.3,extent=1)))
E
ls executed/feng-2021/.venv/bin/python && executed/feng-2021/.venv/bin/python $TMPDIR/test.py
```

```
Fri Jan  1 07:50:28 UTC 2027
executed/feng-2021/.venv/bin/python
largest relative difference from direct fits 4.7146363935102187e-07
2
```

**Agent**

The participant-counting version matches direct least-squares fits to within 5e-7. Now the notebook code.

**Agent calls Bash**

```bash
cat > $TMPDIR/patch2.py <<'E'
import nbformat
p='entries/feng-2021/reproduce_feng_2021.ipynb'; nb=nbformat.read(p,4); C=nb.cells
def rep(i,a,b):
    assert C[i].source.count(a)==1,(i,C[i].source.count(a),a); C[i].source=C[i].source.replace(a,b)
# perm keeps every seed's extent
rep(71,'print(f"  permutation: extent','perm.extents = k; print(f"  permutation: extent')
# fig3b rows as a function, so that the last section can repeat them
src=C[85].source; head,body=src.split('\nfor Ys, nm in',1); body='for Ys, nm in'+body
C[85].source=head+'\ndef interaction_rows(D=D):\n'+'\n'.join('    '+l for l in body.split('\n'))+'\ninteraction_rows()'
C[86].source+='''
for j, e in enumerate(perm.extents): atlas.line(f"  seed {'of the claim' if not j else f'plus {1000*j}'}, extent {e}", A.clusters(A.line("inter", lin6)[0], "F", 1, .005, extent=e), "fig3b")'''
rep(110,'decrease(1, "figs5d")','''decrease(1, "figs5d")
print("the 54+ mask again, with only the participants who have data counted"); KEEP, MASKS = MASKS, ("54+ counted",); decrease(1, "figs5d"); MASKS = KEEP''')
s=C[113].source; a,b=s.split('\nprint("variant, two-sample',1)
C[113].source='def sound_rows():\n'+'\n'.join('    '+l for l in a.split('\n'))+'\nsound_rows()\nprint("variant, two-sample'+b
s=C[131].source; i=s.index('\nX, M, _ = FA["complete", "log"]')
C[131].source='def slope_rows():\n'+'\n'.join('    '+l for l in s[:i].split('\n'))+'\nslope_rows()'+s[i:]
# fig4c-ii-correlation-grows: count of readings, and the uncertainty of the change
new=nbformat.v4.new_code_cell('''# In how many readings is r higher in blocks 5-6 than in blocks 1-2, and how uncertain is the change?
acc = lambda w, an: (ACC[g == 0][:, w:w+2] if an == "same blocks" else ACC[g == 0]).mean(1); rows = []
for o, src, n in VAR:
    for an in ("same blocks", "all blocks"):
        for cn, f in (("Pearson", stats.pearsonr), ("Spearman", stats.spearmanr)):
            d = [f(FIT[o, src, r, n][g == 0, 4], acc(4, an))[0]-f(FIT[o, src, r, n][g == 0, 0], acc(0, an))[0] for r in im.PEAKS]; rows.append(dict(fit=o[0], source=src, RDM=n, accuracy=an, r=cn, STG=d[0] > 0, IFG=d[1] > 0, both=d[0] > 0 and d[1] > 0))
rows = pd.DataFrame(rows); print(f"{len(rows)} readings: r grows in both regions in {rows.both.sum()}, in the left STG in {rows.STG.sum()}, in the left IFG in {rows.IFG.sum()}, in neither in {(~rows.STG & ~rows.IFG).sum()}")
for c in ("fit", "source", "RDM", "accuracy", "r"): print(f"  both regions, by {c}:", "; ".join(f"{k} {v.sum()} of {len(v)}" for k, v in rows.groupby(c).both))
q = rows[(rows.source == "dep") & (rows.RDM == "log") & (rows.r == "Pearson")]; print(f"  deposited clusters, log RDM, Pearson: both regions in {q.both.sum()} of {len(q)}")
seed = zlib.crc32(b"feng-2021/fig4c-ii-correlation-grows"); zs = lambda a: (a-a.mean(-1, keepdims=True))/a.std(-1, keepdims=True)
for o in ("a, mean over spheres", "b, one RDM per region"):
    for r in im.PEAKS:
        y = FIT[o, "dep", r, "log"][g == 0]; out = []
        for j in range(5): i = np.random.default_rng(seed+1000*j).integers(0, 30, (5000, 30)); b = (zs(y[i, 4])*zs(acc(4, "same blocks")[i])).mean(1)-(zs(y[i, 0])*zs(acc(0, "same blocks")[i])).mean(1); out.append((np.mean(b > 0), *np.percentile(b, (2.5, 97.5))))
        d = stats.pearsonr(y[:, 4], acc(4, "same blocks"))[0]-stats.pearsonr(y[:, 0], acc(0, "same blocks"))[0]; out = np.array(out); print(f"({o}) deposited cluster, log RDM, same blocks, Pearson, {r}: change of r {d:+.3f}, bootstrap 95% interval {out[0, 1]:+.2f} to {out[0, 2]:+.2f}, above 0 in {out[0, 0]:.0%} of samples (five seeds {out[:, 0].min():.1%} to {out[:, 0].max():.1%})")''',metadata=dict(tags=["claim:fig4c-ii-correlation-grows"]))
md=nbformat.v4.new_markdown_cell('''### The 54+ mask and participants without data

In the rows marked 54+ above, a participant without data at a voxel takes the mean of their group, and the degrees of freedom stay those
of 60 participants. That understates the variance. The next cell repeats every 54+ row of the imaging claims with only the participants who
have data counted, in the means, the standard errors and the degrees of freedom ("54+ counted" in `groupstats.py`), and lists each row whose number of regions or
of surviving clusters changes.''')
chk=nbformat.v4.new_code_cell('''import contextlib, re
FULL = dict(FA=FA, ONE=ONE, MASKS=MASKS)
def captured(mask):
    """Every row of the imaging claims on one mask, as text, by claim."""
    global FA, ONE, MASKS
    MASKS = (mask,); FA = {}
    for i, n in enumerate(RDMS): X, M = grp.maps(RS[:, :, i], mask); FA[mask, n] = (X, M, {sf: gs.Factorial(X, g, M, sf) for sf in (True, False)})
    ONE = {(mask, n, k, sf): gs.OneGroup(X[g == k], M, sf) for (_, n), (X, M, _) in FA.items() for k in (0, 1) for sf in (False, True)}
    D3 = snap.brain_map("Fig. 3B_Feedback_group-by-block_Interaction")[0]
    runs = {"figs4a-feedback-activation": lambda: per_group(feedback, "figs4a"), "feedback-no-group-difference": lambda: two_sample(feedback), "figs4b-feedback-valence-striatum": lambda: per_group(valence, "figs4b"), "feedback-valence-no-group-difference": lambda: two_sample(valence), "fig3b-feedback-group-by-block": lambda: interaction_rows(D3),
      "figs5a-sound-activation-ii": lambda: per_group({"sound": sound}, "figs5a", (0,)), "figs5b-sound-activation-decreases-ii": lambda: decrease(0, "figs5b"), "figs5cd-sound-activation-rb": lambda: (per_group({"sound": sound}, "figs5a", (1,)), decrease(1, "figs5d")), "sound-activation-no-group-difference": lambda: (sound_rows(), two_sample({"sound": sound})),
      "fig4a-rsa-main-effect-block": lambda: rsa_effect("block", "block", 60), "fig4a-rsa-main-effect-group": lambda: rsa_effect("group", "group", 60, True), "fig4a-rsa-interaction": lambda: rsa_effect("inter", "inter", 80), "rsa-slope-ii-faster": slope_rows, "fig5a-ii-increasing": lambda: pattern(0, II_UP, "fig5a", 80, (.005,)),
      "fig5a-ii-no-other-pattern": lambda: [pattern(0, w, None, 80, (.005,)) for w in (-II_UP, *HUMP.values())], "fig6a-rb-decreasing": lambda: pattern(1, -RB_UP, "fig6a"), "fig6b-rb-inverted-u": lambda: [pattern(1, w, "fig6b") for w in HUMP.values()], "fig6c-rb-increasing": lambda: pattern(1, RB_UP, "fig6c")}; out = {}
    for c, f in runs.items():
        with contextlib.redirect_stdout(io.StringIO()) as b: f()
        out[c] = [l.strip() for l in b.getvalue().splitlines() if "cluster" in l and "deposited clusters" not in l]
    return out
filled, counted = captured("54+"), captured("54+ counted"); FA, ONE, MASKS = FULL["FA"], FULL["ONE"], FULL["MASKS"]
cov = grp.cov[grp.cov >= 54]; print(f"participants with data in the {len(cov)} voxels of the 54+ mask: {np.mean(cov == 60):.0%} have all 60, {np.mean(cov < 60):.0%} fewer, mean {cov.mean():.1f}")
def what(l): a = re.search(r"clusters +(\\d+)|effect (\\d+) clusters|: (\\d+) surviving", l); r = re.search(r"(\\d+)/\\d+ ", l+" "); return next(x for x in a.groups() if x), r and r.group(0).strip()
for c in filled:
    assert len(filled[c]) == len(counted[c]); d = [(a, b) for a, b in zip(filled[c], counted[c]) if what(a) != what(b)]; r = [(a, b) for a, b in d if what(a)[1] != what(b)[1]]
    print(f"{c}: {len(filled[c])} rows; the number of surviving clusters or of regions changes in {len(d)}, the number of regions in {len(r)}")
    for a, b in d: print("    filled  ", re.sub(" +", " ", a)[:190]); print("    counted ", re.sub(" +", " ", b)[:190])
print(f"notebook time {(time.time()-started)/60:.0f} min")''')
C[160].source=C[160].source.replace('\nprint(f"notebook time {(time.time()-started)/60:.0f} min")','')
out=C[:139]+[new]+C[139:162]+[md,chk,nbformat.v4.new_markdown_cell('PLACEHOLDER')]+C[162:]
nb.cells=out
for c in nb.cells:
    c.pop('id',None) if nb.nbformat_minor<5 else c.setdefault('id',nbformat.v4.new_code_cell('').id)
nbformat.validate(nb); nbformat.write(nb,p); print(len(out))
E
grep -c '"id"' entries/feng-2021/reproduce_feng_2021.ipynb; python $TMPDIR/patch2.py && git diff --stat && (time python tools/entry.py all entries/feng-2021) 2>&1 | tail -30; date -u
```

```
163
167
 entries/feng-2021/groupstats.py             |  42 +++++--
 entries/feng-2021/reproduce_feng_2021.ipynb | 174 +++++++++++++++++++++-------
 2 files changed, 162 insertions(+), 54 deletions(-)
Installed kernelspec registry-feng-2021 in executed/feng-2021/.venv/share/jupyter/kernels/registry-feng-2021
0 error(s)
pass  reproduce_feng_2021.ipynb  (1279 s)

real	21m41.567s
user	66m35.206s
sys	1m36.570s
Fri Jan  1 08:12:42 UTC 2027
```

**Agent**

The run passed in 21 minutes. I need just one more full run, once the text is final, so first I'm comparing the new outputs with the previous ones.

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp.py <<'E'
import nbformat,difflib,sys,os
T=os.environ['TMPDIR']
def outs(p):
    nb=nbformat.read(p,4); return [(c.metadata.get('tags'), '\n'.join((o.get('text') or o.get('data',{}).get('text/plain','')) for o in c.outputs).splitlines()) for c in nb.cells]
a=outs(T+'/old_exec.ipynb'); b=outs('executed/feng-2021/reproduce_feng_2021.ipynb')
al=[l for t,o in a for l in o if l.strip()]; bl=[l for t,o in b for l in o if l.strip()]
n=0
for l in difflib.unified_diff(al,bl,lineterm='',n=0):
    if l[0] in '+-': n+=1
    print(l[:330])
print(n,len(al),len(bl))
E
python $TMPDIR/cmp.py > $TMPDIR/diff.txt; tail -1 $TMPDIR/diff.txt; head -c 9000 $TMPDIR/diff.txt; python $TMPDIR/show.py executed/feng-2021/reproduce_feng_2021.ipynb 139 140 o;  python $TMPDIR/show.py executed/feng-2021/reproduce_feng_2021.ipynb 164 165 o
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py executed/feng-2021/reproduce_feng_2021.ipynb 86 87 o | tail -12; python $TMPDIR/show.py executed/feng-2021/reproduce_feng_2021.ipynb 110 111 o | tail -14
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/cmp.py", line 5, in <module>
    a=outs(T+'/old_exec.ipynb'); b=outs('executed/feng-2021/reproduce_feng_2021.ipynb')
  File "/tmp/claude-1001/cmp.py", line 4, in outs
    nb=nbformat.read(p,4); return [(c.metadata.get('tags'), '\n'.join((o.get('text') or o.get('data',{}).get('text/plain','')) for o in c.outputs).splitlines()) for c in nb.cells]
                                                                                                                                        ^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/_struct.py", line 129, in __getattr__
    raise AttributeError(key) from None
AttributeError: outputs

=== [139] code ['claim:fig4c-ii-correlation-grows']
--out:
48 readings: r grows in both regions in 34, in the left STG in 47, in the left IFG in 34, in neither in 1
  both regions, by fit: a 20 of 24; b 14 of 24
  both regions, by source: aal 16 of 16; dep 9 of 16; sph 9 of 16
  both regions, by RDM: log 20 of 24; raw 14 of 24
  both regions, by accuracy: all blocks 20 of 24; same blocks 14 of 24
  both regions, by r: Pearson 19 of 24; Spearman 15 of 24
  deposited clusters, log RDM, Pearson: both regions in 4 of 4
(a, mean over spheres) deposited cluster, log RDM, same blocks, Pearson, L.STG: change of r +0.347, bootstrap 95% interval -0.11 to +0.75, above 0 in 94% of samples (five seeds 92.9% to 93.6%)
[... 74 more lines not kept]
```

```
210 voxels, cluster p 0.0008, peak 17.94 at (3, 47, 34) Frontal_Sup_Medial_L; overlap mSFG/ACC(200)
        111 voxels, cluster p 0.0299, peak 20.22 at (15, 8, -11) Caudate_R; overlap R.putamen(14) caudate(52)

--out:
  permutation: extent for FWER 0.05 241 voxels (five seeds 183 to 296), random-field theory 99; null datasets with a cluster that random-field theory passes 20.0% (five seeds 16.4% to 23.4%); that reaches the deposited extent of 70 voxels 30%
  linear F(1) at the permutation extent 241    clusters  3, voxels [588, 504, 287]; 5/9 L.PreCG(234) R.MFG(118) L.IPL(154) R.IPL(12) occipital(36)
    seed of the claim, extent 241              clusters  3, voxels [588, 504, 287]; 5/9 L.PreCG(234) R.MFG(118) L.IPL(154) R.IPL(12) occipital(36)
    seed plus 1000, extent 212                 clusters  4, voxels [588, 504, 287, 218]; 7/9 L.PreCG(234) R.MFG(118) L.IPL(154) R.IPL(12) occipital(36) L.putamen(29) caudate(27)
    seed plus 2000, extent 183                 clusters  5, voxels [588, 504, 287, 218, 210]; 8/9 L.PreCG(234) R.MFG(118) L.IPL(154) R.IPL(12) mSFG/ACC(200) occipital(36) L.putamen(29) caudate(27)
    seed plus 3000, extent 296                 clusters  2, voxels [588, 504]; 5/9 L.PreCG(49) R.MFG(118) L.IPL(154) R.IPL(12) occipital(36)
    seed plus 4000, extent 239                 clusters  3, voxels [588, 504, 287]; 5/9 L.PreCG(234) R.MFG(118) L.IPL(154) R.IPL(12) occipital(36)


--out:
  54+ counted, subject factor, falling line F(1), p 0.001 clusters 11, voxels [224, 184, 172, 157, 96]; 3/3 dmPFC(10) SMG(35) MTG(69)

--out:
  54+ counted, no subject factor, F(5), p 0.005 clusters  1, voxels [134]; 0/3 

--out:
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i "s/for o in c.outputs)/for o in c.get('outputs',[]))/" $TMPDIR/cmp.py; python $TMPDIR/cmp.py | grep '^-' | head -30; echo; python - <<'E'
import nbformat
nb=nbformat.read('executed/feng-2021/reproduce_feng_2021.ipynb',4)
t=''.join(o.get('text','') for o in nb.cells[164].outputs); print(t[t.index('fig6b'):]); print(nb.cells[5].outputs[0].text[:200])
import re; print(re.findall(r'^\S+: (\d+) rows.*changes in (\d+), the number of regions in (\d+)',t,re.M)); r=re.findall(r'^\S+: (\d+) rows.*changes in (\d+), the number of regions in (\d+)',t,re.M); print([sum(map(int,x)) for x in zip(*r)])
E
```

```
--- 
-{'L.PreCG': 234, 'R.MFG': 118, 'L.IPL': 154, 'R.IPL': 12, 'occipital': 36}
-notebook time 20 min

fig6b-rb-inverted-u: 54 rows; the number of surviving clusters or of regions changes in 2, the number of regions in 1
    filled   same, at the deposited extent 60 clusters 4, voxels [310, 86, 81, 62]; 2/5 R.PreCGv(210) R.ACC(48)
    counted  same, at the deposited extent 60 clusters 3, voxels [296, 82, 79]; 2/5 R.PreCGv(207) R.ACC(46)
    filled   same, at the deposited extent 60 clusters 2, voxels [148, 66]; 1/5 R.PreCGv(45)
    counted  same, at the deposited extent 60 clusters 1, voxels [145]; 0/5
fig6c-rb-increasing: 18 rows; the number of surviving clusters or of regions changes in 2, the number of regions in 1
    filled   same, at the deposited extent 60 clusters 4, voxels [176, 76, 72, 66]; 2/3 SMA(62) R.PreCGd(32)
    counted  same, at the deposited extent 60 clusters 3, voxels [166, 71, 68]; 1/3 SMA(57)
    filled   same, at the deposited extent 60 clusters 3, voxels [120, 71, 60]; 1/3 SMA(55)
    counted  same, at the deposited extent 60 clusters 2, voxels [113, 66]; 1/3 SMA(52)
notebook time 21 min

60 participants in 12.1 min; largest process 1.7 GB
  correlation of the normalized T1 with the template: 0.785 to 0.839
  normalized mutual information of EPI and T1: 1.11 to 1.15
  largest coregistr
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch3.py <<'E'
import nbformat
p='entries/feng-2021/reproduce_feng_2021.ipynb'; nb=nbformat.read(p,4); C=nb.cells
def rep(i,*prs):
    for a,b in prs:
        assert C[i].source.count(a)==1,(i,C[i].source.count(a),a); C[i].source=C[i].source.replace(a,b)
rep(0,("The only random draws are the null datasets that check the\ncluster correction, under each claim's seed and four more. They decide no outcome.",
"The random draws are the null datasets that check the\ncluster correction and one bootstrap, under each claim's seed and four more. One outcome uses them: fig3b-feedback-group-by-block is\npartial because of the regions left at the extent the null datasets ask for. They decide no other outcome."))
rep(4,("The 54+ mask is a variant with more coverage.","The 54+ mask is a variant with more coverage. In it a participant\nwithout data at a voxel takes the mean of their group and the degrees of freedom are not reduced, which understates the variance. The last section before\nthe Summary repeats its rows with only the participants who have data counted."))
rep(69,("p 0.49 to 0.85","p 0.49 to 0.87"),("0.91% (II","0.90% (II"),("most of the 0.91%","most of the 0.90%"))
rep(77,("39 voxels (p = 0.84)","38 voxels (p = 0.854)"),("1378 against 1062","1377 against 1063"))
C[87].source="""**Result: partially reproduced.** The outcome is decided by what the permutations leave of a line over the blocks, and two other readings taken alone would give other outcomes. The interaction F test with five degrees of freedom, which the criterion names, finds 3 of 9 regions (left PreCG, right MFG, left IPL), and 4 of 9 with the 54+ mask (3 when only participants with data are counted there, last section). That alone is below half and would be not reproduced. The deposited map is a contrast with one degree of freedom (its threshold of 8.001 is F(1,290) at p 0.005). A line over the blocks with a subject factor finds all nine at the random-field extent, which alone would be reproduced. But the line is this entry's choice and decides the count: the learning curve as weights also gives nine, late against early blocks five, and block 6 against 1 or block 1 against the rest three. The deposited F values do not identify the weights (the best ones correlate with them at 0.18). The line is also tested against an error pooled over the blocks, which is too small for it: with group labels permuted, 20% of null datasets have a cluster that passes. At the extent the permutations ask for (241 voxels) five of nine regions are left, which is partial. The five seeds give extents of 183 to 296 voxels and leave five to eight regions, partial each time. Two of the nine regions rest on few voxels (right IPL 12, right putamen 14). Without a subject factor at most 2 of 9 are found, and correct minus incorrect shows no cluster."""
rep(92,("q = 0.075","q = 0.076"),("q = 0.091","q = 0.092"),("q = 0.054","q = 0.055"),("0.22 to 0.98","0.21 to 0.98"))
rep(95,("The IFG (q = 0.091) and caudate (q = 0.157)","The IFG (q = 0.092) and caudate (q = 0.155)"))
rep(98,("p 0.108, q 0.177","p 0.109, q 0.179"),("That model tests the group effect against variation within participants, and it","The error of that model pools the variation within and between participants, and so understates the error of a group effect. It also"))
rep(101,("0.122, p = 0.132","0.121, p = 0.133"))
rep(104,("under every reading, in one cluster of about 10,000 voxels.","under every reading. They lie in one cluster of 8,760 to 13,395 voxels, except with the 54+ mask at p 0.001, where a second cluster of 63 voxels survives beside one of 11,630."))
rep(108,("125 voxels","128 voxels"),("The STG holds 6 voxels","The STG holds 5 voxels"))
rep(111,("With the 54+ mask and a falling line all three do, so the outcome rests on the mask.","With the 54+ mask and a falling line all three do, so the outcome rests on the mask. That mask fills participants without data with their group's mean, but all three are also found when only the participants with data are counted."),("8 to 13 voxels","5 to 13 voxels"))
rep(114,("1863 voxels","1852 voxels"),("99.6%","99.4%"),("5309 and 1826","5321 and 1832"))
rep(119,("543 voxels","547 voxels"),("662 voxels","667 voxels"))
rep(122,("(964 voxels at p 0.005 with a subject factor, 124 of them","(961 voxels at p 0.005 with a subject factor, 123 of them"),
 ("with single blocks and the raw RDM at p 0.001 only the PreCG is found.","the exception is single blocks with the raw RDM, where only the PreCG is found at p 0.001, and neither region at p 0.005 without a subject factor."),
 ("permuted 17% of","permuted 17.6% of"),("finds the effect too: one cluster of 424 voxels","finds the effect too at p 0.005: one cluster of 422 voxels"),("76 voxels in the left PreCG and 23","75 voxels in the left PreCG and 22"),
 ("(p = 0.022; 2.0% of null datasets have one as large).","(p = 0.023; 2.2% of null datasets have one as large). At p 0.001 it finds only the PreCG, with either RDM."))
rep(125,("with 74 and 14","with 75 and 14"),("716 voxels","717 voxels"),("mean F 5.21","mean F 5.26"))
rep(129,("-0.0023","-0.0024"),("(+0.0039, and","(+0.0038, and"))
rep(132,("Clusters of 20 voxels or more touch the left STG/SMG and left IFG on log frequencies (97 and 20 voxels among them, the IFG with a single voxel), far below the 301 voxels needed and the 197 that permutations ask for,",
"Without correction, two clusters of 20 voxels or more touch the named regions on log frequencies, one of 47 voxels the left STG/SMG and one of 21 voxels the left STG/SMG and, with a single voxel, the left IFG. The largest cluster, 97 voxels, is postcentral and touches neither. All are far below the 301 voxels needed and the 200 that permutations ask for,"))
rep(136,("r = 0.473","r = 0.472"),("r = 0.377","r = 0.378"),("r = 0.409","r = 0.411"),("(0.137)","(0.136)"),("(0.402, 0.504 and 0.490)","(0.404, 0.504 and 0.491)"),("(0.372)","(0.369)"))
C[140].source="""**Result: partially reproduced.** This is the outcome verified in round 2, and a change to reproduced is proposed for a third round. In the one reading on which the two other claims of Figure 4C are judged (mean over spheres in the deposited clusters, log RDM, same blocks, Pearson), r grows from blocks 1-2 to 5-6 in both regions, 0.125 to 0.472 in the left STG and 0.303 to 0.411 in the left IFG, which the criterion calls reproduced. The partial outcome follows another rule: it takes all the readings, and they disagree on the IFG. In the left STG r grows in 47 of 48 readings, in the left IFG in 34, and in both regions in 34. In the IFG the deposited cluster with the mean over spheres and the same blocks gives a rise by Pearson's r and a fall by Spearman's (0.368 to 0.314); with all blocks Spearman's rises too (0.358 to 0.437). On 9 mm spheres with the raw RDM and the same blocks Pearson's r falls (0.404 to 0.377). With one RDM from the deposited cluster it hardly changes (0.076 to 0.085). In the whole AAL2 regions r grows in both under all 16 readings. The change is uncertain: for the reading of the other two claims the bootstrap 95% interval is -0.11 to +0.75 in the STG and -0.31 to +0.47 in the IFG. The paper gives no test of the change and the criterion asks for none."""
rep(143,("r = 0.429, p = 0.018","r = 0.427, p = 0.019"),("the 0.377 of","the 0.378 of"),("(r = -0.367, p = 0.046; an earlier run of the same code gave p = 0.051)","(r = -0.371, p = 0.044)"),("(p = 0.151)","(p = 0.150)"))
rep(150,("t is 3.42","t is 3.44"),("(280 voxels)","(277 voxels)"),("or two groups with the 54+ mask)","or two groups with the 54+ mask, where five regions become four when only participants with data are counted, last section)"))
rep(153,("91 voxels (p = 0.67)","89 voxels (p = 0.686)"))
rep(156,("(125 voxels, corrected p = 0.39)","(124 voxels, corrected p = 0.397)"),("with 10 voxels","with 11 voxels"))
rep(159,("(284 voxels)","(276 voxels)"))
rep(162,("two of three on the 54+ mask\nwith the log RDM" if "two of three on the 54+ mask\nwith" in C[162].source else "two of three on the 54+ mask with the log RDM","two of three on the 54+ mask with the log RDM (one when only participants with data are counted, last section)"),("(290 voxels)","(289 voxels)"))
assert C[165].source=='PLACEHOLDER'
C[165].source="""The filling matters little. Of the 42,203 voxels 71% have data from all 60 participants, and the mean is 59.3. Of 284 rows, 26 change in the number of surviving
clusters or of regions, and 7 in the number of regions. None of them sets an outcome, as the complete mask is the main reading throughout. The five-degree
interaction of Figure 3B goes from 4 to 3 of 9 regions. The block effect on the stRSA maps loses its two or three regions in three rows, the increasing pattern of Figure 5A
goes from 5 to 4 of 7 in one, and Figures 6B and 6C each lose a region in one row at the deposited extent of 60 voxels. The three regions of the decrease in RB learners (figs5cd-sound-activation-rb)
stay, with 13, 154 and 198 voxels at p 0.005 in place of 13, 159 and 216."""
S=166; assert C[S].source.startswith('## Summary')
rep(S,('outcome that rests on a choice the paper leaves open.','outcome that rests on a choice the paper leaves open. For one claim, fig4c-ii-correlation-grows, a change to reproduced is proposed and\nwaits for a third round of verification.'),
 ("| fig4c-ii-correlation-grows | partially reproduced (assumption) |","| fig4c-ii-correlation-grows | partially reproduced (assumption; reproduced proposed) |"),
 ("and the group mask needs data in all participants.","and the group mask needs data in all participants. A wider mask (54+) is a variant that fills missing participants with their group's mean; counting only those with data changes no outcome."),
 ("With those extents more of the named regions appear, but at most half of them on the main reading.","With those extents more of the named regions of the claims that fail appear, but at most half of them on the main reading."),
 ("so they do not hold a cluster FWER of 0.05 here.","and by 99% for the group effect, so they do not hold a cluster FWER of 0.05 here."))
nbformat.validate(nb); nbformat.write(nb,p)

p='entries/feng-2021/README.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("mostly do not survive the cluster correction. The deposited maps use cluster extents that 23 to 80% of null datasets reach here.",
"mostly do not survive the cluster correction. The deposited similarity maps use cluster extents that 23 to 80% of null datasets reach here in the\ntests of blocks, interaction and patterns, and 99% in the test of the group effect.")
r('"Assumption" marks an outcome that rests on a choice the paper leaves open.','"Assumption" marks an outcome that rests on a choice the paper leaves open. For the growth of the correlation in II learners a change to\nreproduced is proposed and waits for a third round of verification.')
r("in most the effect is weak.","in most the effect is weak.\nA wider mask, which fills missing participants with their group's mean, is shown as a variant; counting only those with data changes no outcome.")
open(p,'w').write(s)
E
python $TMPDIR/patch3.py && grep -n "runtime\|20 minutes" entries/feng-2021/*.yaml entries/feng-2021/README.md; python - <<'E'
import json
s=json.load(open([f for f in __import__('glob').glob('schemas/attempt*.json')][0]))
v=s['properties']['verifications']; print(json.dumps(v,indent=1)[:5000])
E
git diff --stat; (python tools/entry.py check entries/feng-2021 2>&1 | tail -5)
```

```
entries/feng-2021/entry.yaml:14:  runtime_minutes: 25
entries/feng-2021/README.md:65:- `reproduce_feng_2021.ipynb`: the analysis, from the raw images. It takes about 20 minutes on four CPUs and up to 2 GB per process.
{
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "date",
   "kind",
   "by",
   "results"
  ],
  "properties": {
   "date": {
    "type": "string",
    "format": "date"
   },
   "kind": {
    "enum": [
[... 96 more lines not kept]
```

**Agent**

Text and checks are clean. The full run is a single notebook, so I can't split it. I'm starting it now and writing the record in parallel, since the run doesn't read that file.

**Agent calls Bash**

```bash
date -u; (time python tools/entry.py all entries/feng-2021) 2>&1 | tail -6; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,nbformat,re,sys
P='attempts/feng-2021-01.yaml'; raw=open(P).read(); R=yaml.safe_load(raw)
dump=lambda d: yaml.safe_dump(d,sort_keys=False,width=110,allow_unicode=True)
print('round trip identical:', dump(R)==raw)
nb=nbformat.read('entries/feng-2021/reproduce_feng_2021.ipynb',4)
con={};cur=None
for c in nb.cells:
    if c.cell_type=='markdown':
        m=re.match(r'### (\S+)\n',c.source); cur=m.group(1) if m else cur
        m=re.match(r'\*\*Result: ([^*]+?)\.\*\* (.*)',c.source,re.S)
        if m: con[cur]=(m.group(1).replace(' ','_'),' '.join(m.group(2).split()))
O={o['claim']:o for o in R['outcomes']}; assert set(con)==set(O),(set(con)^set(O))
FILL=" A participant without data there takes the mean of their group, with the degrees of freedom not reduced, which understates the variance; counting only the participants with data is shown too and changes no outcome."
def swap(l,a,b):
    n=sum(a in x for x in l); assert n==1,(a,n); return [x.replace(a,b) for x in l]
for k,o in O.items():
    assert con[k][0]==o['outcome'],k
    q=re.search(r' Question for the authors, .*$',o['notes'],re.S); o['notes']=con[k][1]+(q.group(0) if q else '')
    o['deviations']=[d.replace('30,110','30,111').replace('A mask of voxels with at least 54 participants is shown as a variant.','A mask of voxels with at least 54 participants is shown as a variant.'+FILL) for d in o['deviations']]
O['outlier-scans']['measured']=[0.90,0.92,0.89]; O['fig4c-ii-brain-behaviour']['measured']=[0.136,0.472,0.378,0.411]
d=O['figs5cd-sound-activation-rb']; d['deviations']=swap(d['deviations'],'all three regions are found and the claim would be reproduced.','all three regions are found and the claim would be reproduced. That variant fills a participant without data with the mean of their group and does not reduce the degrees of freedom, which understates the variance; with only the participants who have data counted, all three regions are still found.')
d=O['fig3b-feedback-group-by-block']; d['deviations']=swap(d['deviations'],'The outcome is set by that F test and by what is left of the line at the extent the permutations ask for.','That F test alone would give not reproduced and the line at the random-field extent alone reproduced. The outcome is set by what is left of the line at the extent the permutations ask for, 5 of 9 regions.')
d=O['fig4c-ii-correlation-grows']
d['deviations']=swap(d['deviations'],'The RB claim is judged on the same one.','The RB claim is judged on the same one. This claim is not. Its criterion does not say that one combination is enough, so its verified outcome takes all the readings, which disagree in the left IFG. On the one combination of the other two claims it would be reproduced, which is proposed.')
d['proposed']=dict(outcome='reproduced',reason="The criterion asks only whether r is higher for blocks 5-6 than for blocks 1-2 in both regions, and takes the correlations of fig4c-ii-brain-behaviour. In the combination of readings on which that claim and fig4c-rb-no-brain-behaviour are judged (mean over spheres in the deposited clusters, log RDM, same blocks, Pearson), r grows from 0.125 to 0.472 in the left STG and from 0.303 to 0.411 in the left IFG. When readings disagree the protocol asks for one reading to be adopted as an assumption (Author, step 1.6), and the three claims on Figure 4C should rest on the same one. The partial outcome follows a mixed rule that the criterion does not give, since its partial grade is for growth in one region. r grows in both regions in 34 of 48 readings, among them all four with the deposited clusters, the log RDM and Pearson's r, and all 16 with the whole AAL2 regions. Against the change, the growth in the left IFG is small and uncertain (bootstrap 95% interval of the change -0.31 to +0.47, and -0.11 to +0.75 in the left STG), and with one RDM per region it is only 0.076 to 0.085. The criterion asks for no test of the change. The analysis is in the second cell tagged claim:fig4c-ii-correlation-grows.")
for f in R['findings']:
    if 'so the weights decide the count' in f['statement']:
        assert 'finds 9, and other contrasts 3 to 5' in f['statement']; f['statement']=f['statement'].replace('finds 9, and other contrasts 3 to 5','finds 9, late against early blocks 5, and other contrasts 0 to 3')
# round 1 responses: the numbers of the final run
fix={'figs5b-sound-activation-decreases-ii':[('125 voxels','128 voxels'),('the STG on 6 of','the STG on 5 of')],'figs5cd-sound-activation-rb':[('8 to 13','5 to 13')],'sound-activation-no-group-difference':[('99.6%','99.4%')],
 'fig4a-rsa-main-effect-group':[('424 voxels','422 voxels'),('has 76 voxels','has 75 voxels'),('and 23 in','and 22 in'),('2.0%','2.2%'),('(17%)','(17.6%)')],'rsa-slope-ii-faster':[('197 voxels','200 voxels')],
 'fig4c-rb-no-brain-behaviour':[('r = -0.367, p = 0.046), where the first run had p = 0.051.','r = -0.371, p = 0.044).')],'fig6b-rb-inverted-u':[('284','276')],'fig6c-rb-increasing':[('290','289')]}
for r in R['verifications'][0]['results']:
    for a,b in fix.get(r['claim'],[]): assert r['response'].count(a)==1,(r['claim'],a); r['response']=r['response'].replace(a,b)
AG="I agree with all 39 stated outcomes."
NUM=lambda s: "The conclusions were not updated after the final execution. None of these differences changes an outcome or crosses a threshold. Text and printed values, "+s
NC="No change."
U="Updated the conclusion and the notes to the printed values."
X={ # claim: (reason after AG, response)
'rdm-ii-rb-correlation':("B9, the perceptual RDM, is resolved. It is a finding, and both RDMs are shown.",NC),
'fig3a-ii-learners-use-ii-strategies':("The assumption of strategy model forms and normalized space is stated and reasonable, since the deposited BICs fit this space (cell 54). B5 is resolved as far as possible. The gap to the deposited fits stays unexplained, and this is stated.",NC),
'outlier-scans':("Cell 69 says \"p 0.49 to 0.85\", and cell 67 shows 0.49 to 0.87. "+NUM("0.91% against 0.90%."),"Corrected both in the conclusion and the notes, and the measured value to 0.90."),
'figs4a-feedback-activation':("The assumption of a regressor for no response is stated and reasonable. It is standard practice, and the alternative is shown. B11, registration, is resolved, with overlays and Dice values in cell 6.",NC),
'feedback-no-group-difference':(NUM("39 voxels, p 0.84 against 38, p 0.854; 1378 and 1062 against 1377 and 1063."),U),
'fig3b-feedback-group-by-block':("The five-degree F test finds 3/9 regions, or at most 4/9. Under the region rule that alone is not reproduced. The line at the random-field extent finds 9/9, which is reproduced. \"Partial\" comes from the permutation extent (5/9, cell 86), and the conclusion should say so. The result is stable. The five seeds give extents of 183 to 296 voxels, which leave 8/9 to 5/9 regions, all partial. Cell 0 says the null datasets \"decide no outcome\", which the record of this claim contradicts. Cell 87 says \"Without a subject factor at most 3 of 9 are found\", and cell 85 shows at most 2/9. The assumed contrast weights are open, and several are shown. B2 is resolved.",
 "The conclusion now opens by saying that the permutation extent decides, and what the F test and the line would each give alone. The header names this claim as the one outcome that uses the null datasets. The regions left at the extent of each of the five seeds are now printed (5, 7, 8, 5 and 5 of 9). Corrected 3 of 9 to 2 of 9 and the extent from 242 to 241."),
'fig3c-roi-main-effect-block':("The assumed mixed model for ROIs is stated and reasonable. It alone gives the paper's behavioural F values (cell 89). B1 is resolved. "+NUM("q 0.075, 0.091, 0.054 against 0.076, 0.092, 0.055; 0.22 against 0.21."),U),
'fig3c-roi-interaction':("The assumed mixed model for ROIs is stated and reasonable. It alone gives the paper's behavioural F values (cell 89). B1 is resolved. "+NUM("q 0.091, 0.157 against 0.092, 0.155."),U),
'fig3c-roi-no-group-effect':("The assumed mixed model for ROIs is stated and reasonable. It alone gives the paper's behavioural F values (cell 89). Cell 98 says \"That model tests the group effect against variation within participants\". The cells-only error pools variation within and between participants. The criticism of that model still holds. "+NUM("p 0.108, q 0.177 against 0.109, 0.179."),"The conclusion now says that the error of the cells-only model pools the variation within and between participants. Updated p and q."),
'fig3c-direction-of-change':("B10, units, is resolved. "+NUM("0.122, p 0.132 against 0.121, p 0.133."),U),
'figs5a-sound-activation-ii':("Cell 104 says \"under every reading, in one cluster of about 10,000 voxels\". Cell 103 shows 8,760 to 13,395 voxels, and two clusters in one reading.","Corrected. The conclusion gives the range and the reading with a second cluster of 63 voxels."),
'figs5b-sound-activation-decreases-ii':("The assumed subject factor is stated and reasonable, from the degrees of freedom of the deposited two-group maps. "+NUM("125 and 6 voxels against 128 and 5."),U),
'figs5cd-sound-activation-rb':("The assumed complete mask is reasonable, but missing participants in the 54+ mask are filled with their group's mean (groupstats.py, Group.maps), and the degrees of freedom are not reduced. This understates variance. The record says figs5cd \"would be reproduced\" with this mask but mentions the filling nowhere. Cell 111 says \"The dorsal medial prefrontal part rests on 8 to 13 voxels\", and cell 110 shows 5 to 13.",
 "The filling is now stated in the notebook, the helper and the deviations. groupstats.py can also count only the participants with data, in the means, the standard errors and the degrees of freedom, and that was run on every 54+ row of the imaging claims. All three regions of this claim are still found with a falling line. Of 284 rows, 26 change in clusters or regions, 7 of them in regions, and no outcome rests on any. Corrected 8 to 13 to 5 to 13."),
'sound-activation-no-group-difference':("B3, the group error term, is resolved by the permutation. "+NUM("1863 against 1852; 99.6% against 99.4%; 5309 and 1826 against 5321 and 1832."),U),
'fig4a-rsa-main-effect-block':("B2 and B8 are resolved. Other weights, the permutation and O7b and O6d were run, and O8b is explained. "+NUM("543 against 547; 662 against 667."),U),
'fig4a-rsa-main-effect-group':("Cell 122 says \"with single blocks and the raw RDM at p 0.001 only the PreCG is found\". This leaves out that the same data without a subject factor at p 0.005 give 0/2 (cell 121). Cell 122 says \"The two-sample t-test ... finds the effect too\". At p 0.001 it finds only the PreCG (1/2), with either RDM. This should be added. The README says \"The deposited maps use cluster extents that 23 to 80% of null datasets reach here\". For the deposited group-effect map it is 99% (cell 121). "+NUM("964, 124 against 961, 123; 17% against 17.6%; 424, 76, 23 against 422, 75, 22; p 0.022 against 0.0229; 2.0% against 2.2%."),
 "Added both missing results to the conclusion, and the 99% to the README and the Summary. Updated the numbers."),
'fig4a-rsa-interaction':("B7, the cluster extents, is resolved by permutation. "+NUM("74 against 75; 716 against 717; 5.21 against 5.26."),U),
'fig4b-rsa-profiles':("I disputed this outcome in round 1 and it now matches mine. The assumed regions and ROI reading are reasonable. Selection bias is stated, and whole AAL2 regions are shown. B4 is resolved. "+NUM("-0.0023 against -0.0024; +0.0039 against +0.0038."),U),
'rsa-slope-ii-faster':("Cell 132 says \"Clusters of 20 voxels or more touch the left STG/SMG and left IFG on log frequencies (97 and 20 voxels among them ...)\". In cell 131 the 97-voxel cluster is postcentral and touches neither region. The clusters that do have 47 and 21 voxels. "+NUM("197 against 200."),"Corrected. The conclusion names the clusters of 47 and 21 voxels and says that the largest, of 97, is postcentral. Updated the permutation extent."),
'fig4c-ii-brain-behaviour':("I disputed this outcome in round 1 and it now matches mine. The assumed regions and ROI reading are reasonable. Selection bias is stated, and whole AAL2 regions are shown. "+NUM("0.137, 0.473, 0.377, 0.409 against 0.136, 0.472, 0.378, 0.411; 0.402, 0.490 against 0.404, 0.491; 0.372 against 0.369."),U+" The measured values are updated too."),
'fig4c-ii-correlation-grows':("The RB claim is judged on the one reading that supports the II claim. In that same reading r grows in both regions (0.125→0.472 and 0.303→0.411, cell 138), which would be reproduced. \"Partial\" is a defensible, cautious choice because other readings disagree. The different rule must be stated. Cell 139 says \"with the mean over spheres it grows by Pearson's r ... and not by Spearman's\". This holds only for the deposited cluster with the same blocks. With all blocks Spearman grows (0.358→0.437). With 9 mm spheres, raw RDM and same blocks, Pearson falls (0.404→0.377) (cell 138).",
 "The verified outcome is kept, and the conclusion and a deviation now state its different rule. Looking for a reason for that rule, none was found in the criterion, so reproduced is proposed for a third round, on the reading of the other two claims. A new cell counts the readings in which r grows (both regions in 34 of 48) and gives a bootstrap interval of the change. Corrected the sentence on Pearson and Spearman and updated the numbers."),
'fig4c-rb-no-brain-behaviour':("I disputed this outcome in round 1 and it now matches mine. Cell 142 says \"an earlier run of the same code gave p = 0.051\". No printed output shows this. "+NUM("0.429, p 0.018 against 0.427, p 0.019; 0.377 against 0.378; -0.367, p 0.046 against -0.371, p 0.044; p 0.151 against 0.150."),"Removed the sentence on the earlier run and updated the numbers."),
'fig5a-ii-increasing':("The assumed one-group model without subject factor is stated and reasonable, from the deposited t(145). B6, mask coverage, is partly resolved. Coverage was added (cell 145); the filling of missing data is not addressed. "+NUM("3.42 against 3.44; 280 against 277."),
 "Updated the numbers. The 54+ rows were repeated with only the participants who have data counted. One row of this claim changes, from five to four of seven regions, and the conclusion says so."),
'fig5a-ii-no-other-pattern':("The record says \"Assumed the model of one group\" without the flag. That is acceptable, because no model changes the outcome. "+NUM("91, p 0.67 against 89, p 0.686."),U+" The flag stays off, as no model changes the outcome."),
'fig6a-rb-decreasing':("The record says \"Assumed the model of one group\" without the flag. That is acceptable, because no model changes the outcome. "+NUM("125, p 0.39 against 124, p 0.397; 10 voxels against 11 voxels."),U+" The flag stays off, as no model changes the outcome."),
'fig6b-rb-inverted-u':("The record says \"Assumed the model of one group\" without the flag. That is acceptable, because no model changes the outcome. "+NUM("284 against 276."),U+" The flag stays off, as no model changes the outcome."),
'fig6c-rb-increasing':("The record says \"Assumed the model of one group\" without the flag. That is acceptable, because no model changes the outcome. "+NUM("290 against 289."),U+" The flag stays off, as no model changes the outcome. The conclusion adds that the two regions found at the deposited extent on the 54+ mask become one when only participants with data are counted."),
}
X['fig3a-rb-learners-use-rb-strategies']=X['fig3a-strategy-group-difference']=X['fig3a-ii-learners-use-ii-strategies']
assert set(X)<=set(O)
R['verifications']=[v for v in R['verifications'][:1]]+[dict(date='2027-01-01',kind='agent',by=R['verifications'][0]['by'],
 reviewed="Round 2. The full executed notebook of the first revision with its conclusions and summary, the helper modules, the README, the claims file and the attempt record, with the paper's full text. Cell numbers are 0-based indices in that notebook. The verifier found no misreading of the paper in the claims file that changes an outcome, so no question was filed. No finding is rated critical, and the verifier would not raise any to critical. Its report is transcripts/feng-2021/verifier-2-report.md.",
 results=[dict(claim=k,agrees=True,outcome=O[k]['outcome'],reason=(AG+' '+X[k][0]) if k in X else AG,response=X[k][1] if k in X else NC) for k in O])]
open(P,'w').write(dump(R))
E
cp attempts/feng-2021-01.yaml $TMPDIR/attempt_before.yaml; python $TMPDIR/rec.py && git diff --stat attempts && grep -nP '\x{2014}|\brather\b' attempts/feng-2021-01.yaml entries/feng-2021/README.md entries/feng-2021/*.py entries/feng-2021/*.ipynb; date -u
```

```
Fri Jan  1 08:14:18 UTC 2027
0 error(s)
pass  reproduce_feng_2021.ipynb  (1241 s)

real	21m2.136s
user	64m42.803s
sys	1m8.019s
Fri Jan  1 08:35:20 UTC 2027
```

```
round trip identical: False
 attempts/feng-2021-01.yaml | 1959 ++++++++++++++++++++++++++------------------
 1 file changed, 1149 insertions(+), 810 deletions(-)
Fri Jan  1 08:35:21 UTC 2027
[This command modified 1 file you've previously read: attempts/feng-2021-01.yaml. Call Read before editing.]
```

**Agent**

The final run passed. The record's diff is noisy because the YAML wrapping differs, so I'll match the original layout, then check every number in the text against the new outputs.

**Agent calls Bash**

```bash
cat > $TMPDIR/w.py <<'E'
import yaml,difflib,os
T=os.environ['TMPDIR']; raw=open(T+'/attempt_before.yaml').read(); R=yaml.safe_load(raw)
best=min(((sum(1 for l in difflib.ndiff(raw.splitlines()[:400],yaml.safe_dump(R,sort_keys=False,width=w,allow_unicode=True).splitlines()[:400]) if l[0] in '+-'),w) for w in range(98,116)))
print(best)
E
python $TMPDIR/w.py
cat > $TMPDIR/num.py <<'E'
# every number in a conclusion or note: is it printed in the outputs of the claim's section, or elsewhere?
import nbformat,re
nb=nbformat.read('executed/feng-2021/reproduce_feng_2021.ipynb',4); txt={};cur='top';allt=''
outs=[''.join(str(o.get('text') or o.get('data',{}).get('text/plain','')) for o in c.get('outputs',[])) for c in nb.cells]; allt='\n'.join(outs)
def nums(s): return {float(x.replace(',','')) for x in re.findall(r'(?<![\w.])[-+]?\d[\d,]*\.?\d*(?:e-?\d+)?',s) if x.strip('+-,')}
def near(x,t,S):
    dp=len(t.split('.')[1]) if '.' in t and 'e' not in t else 0
    return any(abs(round(abs(y),dp)-abs(x))<1e-9 or abs(abs(y)-abs(x))<.5000001*10**-dp for y in S)
sec=[];N=nums(allt)
for i,c in enumerate(nb.cells):
    if c.cell_type=='markdown' and c.source.startswith('###'): sec=[]
    if c.cell_type=='code': sec.append(outs[i])
    if c.cell_type=='markdown' and '**Result' in c.source or i==165:
        S=nums('\n'.join(sec)); m=[]
        for t in re.findall(r'(?<![\w.])[-+]?\d[\d,]*\.?\d*(?:e-?\d+)?',c.source):
            t=t.rstrip(',.');  x=float(t.replace(',',''))
            if not near(x,t,S): m.append(t+('*' if near(x,t,N) else '!!'))
        print(i,re.match(r'\S+ \S+',c.source).group(0)[:20],m)
E
python $TMPDIR/num.py; python $TMPDIR/show.py executed/feng-2021/reproduce_feng_2021.ipynb 139 140 o > $TMPDIR/n1; cp executed/feng-2021/reproduce_feng_2021.ipynb $TMPDIR/final_exec.ipynb; python $TMPDIR/cmp.py | grep '^-'
```

```
(2, 104)
26 **Result: reproduced ['0.001*']
29 **Result: reproduced ['0.001*']
32 **Result: reproduced []
35 **Result: not []
38 **Result: reproduced ['1219*', '1155*']
41 **Result: reproduced []
45 **Result: reproduced ['0.001*', '24.2!!']
48 **Result: reproduced ['0.070*']
51 **Result: reproduced []
58 **Result: partially ['180*', '23.2*', '28.3!!']
61 **Result: partially ['180*', '42*']
64 **Result: partially ['0.05*', '0.391*']
69 **Result: partially []
74 **Result: reproduced []
77 **Result: reproduced []
80 **Result: reproduced []
83 **Result: reproduced []
87 **Result: partially []
92 **Result: partially []
[... 26 more lines not kept]
```

**Agent**

All numbers trace to printed outputs; the unmatched ones are paper values, tolerances or percent/fraction conversions. Now rewriting the record at the original width and running the final checks.

**Agent calls Bash**

```bash
cp $TMPDIR/attempt_before.yaml attempts/feng-2021-01.yaml; sed -i 's/width=110/width=104/; s/^open(P,.w.).write(dump(R))/open(P,"w").write(dump(R).replace("version: 1.0.5\\n","version: \\"1.0.5\\"\\n"))/' $TMPDIR/rec.py; python $TMPDIR/rec.py; git diff --stat; git status --short | head
python tools/entry.py check entries/feng-2021 | tail -3; python tools/entry.py run entries/feng-2021 | tail -2
python - <<'E'
import yaml,collections
R=yaml.safe_load(open('attempts/feng-2021-01.yaml')); print(collections.Counter(o['outcome'] for o in R['outcomes']),[o['claim'] for o in R['outcomes'] if 'proposed' in o],[ (len(v['results']),v['date']) for v in R['verifications']],len(R['findings']),[f.get('severity') for f in R['findings']])
E
grep -nP '\x{2014}|\brather\b' attempts/feng-2021-01.yaml entries/feng-2021/*.{md,py,ipynb}; git diff attempts | grep '^[-+]' | sed -n 1,75p; ls .github/workflows tools | head -60; date -u
```

```
round trip identical: False
 attempts/feng-2021-01.yaml                  | 658 ++++++++++++++++++++++------
 entries/feng-2021/README.md                 |   7 +-
 entries/feng-2021/groupstats.py             |  42 +-
 entries/feng-2021/reproduce_feng_2021.ipynb | 246 +++++++----
 4 files changed, 731 insertions(+), 222 deletions(-)
 M attempts/feng-2021-01.yaml
 M entries/feng-2021/README.md
 M entries/feng-2021/groupstats.py
 M entries/feng-2021/reproduce_feng_2021.ipynb
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
0 error(s)
pass  reproduce_feng_2021.ipynb  (1241 s, reused)
reused the executed copies of 2027-01-01 08:35 UTC: nothing the run reads has changed since (hash 248418cb22e3). Nothing was executed and no environment was built; --fresh runs it again.
Counter({'reproduced': 18, 'partially_reproduced': 11, 'not_reproduced': 10}) ['fig4c-ii-correlation-grows'] [(39, '2026-12-31'), (39, '2027-01-01')] 18 ['minor', 'minor', 'minor', 'minor', 'minor', None, None, None, None, None, None, None, None, None, None, None, None, None]
[... 137 more lines not kept]
```

**Agent**

The round 2 revision of `feng-2021-01` is finished. No outcome changed: still 18 reproduced, 11 partially reproduced and 10 not reproduced. One change is proposed for a third round. The full run passed (21 minutes), the entry check gives 0 errors, and I checked the numbers in the conclusions against the new outputs. Nothing is committed.

**Proposed change**
- **`fig4c-ii-correlation-grows`, from partially reproduced to reproduced.** The verifier asked why this claim is not judged on the single reading used for the other two Figure 4C claims. I found no reason in the criterion. On that reading the correlation grows in both regions (0.125 to 0.472 and 0.303 to 0.411).
- **Across all readings:** it grows in both regions in 34 of 48.
- **Against the change:** the growth is uncertain. The bootstrap interval for the left IFG is -0.31 to +0.47. The proposal says so.

**Corrected**
- All 12 sentences the verifier listed, and every number left over from an earlier run, in the conclusions, notes, measured values and round 1 responses.
- `fig3b-feedback-group-by-block` now says that the permutation extent decides the outcome, and what the two other tests alone would give. The regions left under each of the five seeds are printed (5 to 8 of 9).
- The question to the authors on contrast weights gave the wrong range of regions for the other contrasts. I found and fixed this myself.

**Added**
- **Wider group mask (54+):** the notebook, helper and record now state that missing participants are filled with their group's mean. I repeated all 284 rows that use this mask, counting only participants with data. The number of regions found changes in 7 rows, and no outcome rests on any of them. The new code matches direct model fits on synthetic data.
- **Round 2 record:** all 39 claims are entered, with the verifier's reasons and my replies.

**Not done, and why**
- **Question for a reader:** none filed, because the verifier found no misreading that changes an outcome.
- **Critical findings:** none to record, because no finding is rated critical.
- **Supplement:** it was never supplied, so the strategy model forms stay assumed and the gap to the deposited fits stays unexplained.
- **Assumption flag:** left off the four Figure 5 and 6 claims the verifier named. It called this acceptable, as no model changes those outcomes.

## End of run

38 turns, 48 minutes, $3.55 at API prices, result: success.
