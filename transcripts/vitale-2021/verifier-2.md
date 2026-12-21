# vitale-2021 · verifier-2 · run 50229169871

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper; cat round-1-report.md; ls docs 2>/dev/null
```

```
Exit code 2
total 336
drwxr-xr-x 6 runner runner    4096 Dec 18 05:34 .
drwxr-xr-x 8 runner runner    4096 Dec 18 05:34 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 18 05:02 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 18 05:02 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 18 05:34 .claude
-rw-r--r-- 1 runner runner       0 Dec 18 05:34 .env
-rw-r--r-- 1 runner runner       0 Dec 18 05:34 .env.development
-rw-r--r-- 1 runner runner       0 Dec 18 05:34 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 18 05:34 .env.local
-rw-r--r-- 1 runner runner       0 Dec 18 05:34 .env.production
-rw-r--r-- 1 runner runner       0 Dec 18 05:34 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 18 05:34 .env.test
-rw-r--r-- 1 runner runner       0 Dec 18 05:34 .env.test.local
drwx------ 2 runner runner    4096 Dec 18 05:34 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 18 05:02 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 18 05:02 .github
-rw-r--r-- 1 runner runner       0 Dec 18 05:34 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 18 05:02 .idea
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,200p round-1-report.md | cut -c1-2000 | head -c 12000 | tail -c 5000; echo; echo ======; cat README.md
```

```
utcome that depends on the shift is fig4a-apwidth-10m-narrower, and the narrowing-size claim at 10m.

## B. Problems

1. **[affects a conclusion]** Cell 8, `load_cells`: cell selection. The dataset has 73 neurons where the paper has 67 at these ages: 1, 2, 2 and 1 extra in WT-4m, AD-4m, WT-10m and AD-10m. The notebook uses all 73. It does not try to identify the paper's exclusions, and it runs no sensitivity analysis, such as leaving out each candidate extra cell. That leaves several outcomes resting on single comparisons near 0.05 open:
   - tau-10m, p_b 0.040
   - sag-10m, p_b 0.048
   - apwidth-10m, p_b 0.049
   - spike count 10m, p about 0.09 to 0.15
   - sag at 4m

   The spike-count means at 10m are about 2.3 below the paper's in both groups, which is consistent with a different cell set.
2. **[does not affect a conclusion]** Cell 29, `refit`: the refit was called with `max_nfev=60`, although the helper's default is 400. With 9 parameters and finite differences, that is about 6 iterations. There is no convergence status and no multi-start, so the 0.29 and 0.18 ratios do not show where a full fit lands. It does show that a lower-error parameter set exists far from Table 2. The outcome is set by part 1 anyway.
3. **[affects a conclusion]** Cell 28, `IhModel`: NEURON printed "could not parse" for lines 5 to 15 of `fx_CA1_8.CNG.swc`. The notebook never checks that the morphology loaded fully, or that dt, v_init, celsius and the holding current match the ModelDB run. Part 1's errors (RMSE 0.34 to 0.60) are close to the 0.3 threshold, the error measure is unstated, and MSE passes 5 of 6 traces. So the table2-ih-model-10m outcome depends on this unverified setup.
4. **[does not affect a conclusion]** table2-ih-model-1m-4m: the 4m half (WT-4m against AD-4m refits) was testable with these data and was not run. The claim stays blocked because the 1m half is missing.
5. **[does not affect a conclusion]** Cell 9: the text says the closest pair differs by 0.36 mV, but the 
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat vitale-2021-01.yaml
```

```
<persisted-output>
Output too large (40.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/9c949c9b-b453-4232-8f0f-cd85a0045b83/tool-results/bh4d9cj6z.txt

Preview (first 2KB):
schema_version: 3
id: vitale-2021-01
datasets:
- archive: ebrains
  id: yjfw-hpy
  version: v1
  doi: 10.25493/YJFW-HPY
  relation: primary
paper: doi:10.3389/fnagi.2021.668948
date: 2026-12-18
entry: vitale-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('reproduce_vitale_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    print(f"=== [{i}] {c['cell_type']}")
    print(src)
    if c['cell_type']=='code':
        for o in c.get('outputs',[]):
            if 'text' in o: print('--OUT--'); print(''.join(o['text']))
            elif 'data' in o:
                d=o['data']
                if 'text/plain' in d: print('--OUT--');print(''.join(d['text/plain'])[:3000])
            elif o.get('output_type')=='error': print('--ERR--', o['ename'], o['evalue'])
EOF
```

```
<persisted-output>
Output too large (125.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/9c949c9b-b453-4232-8f0f-cd85a0045b83/tool-results/bw2vf7msx.txt

Preview (first 2KB):
=== [0] markdown
# Reproducing Vitale et al. (2021) from EBRAINS dataset 10.25493/YJFW-HPY

Paper: Vitale, Salgueiro-Pereira, Lupascu, Willem, Migliore, Migliore and Marie (2021), "Analysis of
Age-Dependent Alterations in Excitability Properties of CA1 Pyramidal Neurons in an APPPS1 Model of
Alzheimer's Disease", Front. Aging Neurosci. 13, 668948, doi:10.3389/fnagi.2021.668948.

Dataset: EBRAINS, "Excitability profile of CA1 pyramidal neurons in APPPS1 Alzheimer disease mice and
control littermates", DOI 10.25493/YJFW-HPY, version v1 (Knowledge Graph id
bd5f91ff-e829-4b85-92eb-fc56991541f1), read anonymously through the EBRAINS data proxy. Version: the
paper cites no version (its Data Availability names the EBRAINS live paper page). v1 is the only
published version (the registry's target list gives one version, flagged as the latest), so it is
pinned.

Claims: `claims/vitale-2021.yaml`, written from the version of record (Europe PMC, PMC8230571) and
its Supplementary Material (Tables S1 to S4).
[... 20 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/9c949c9b-b453-4232-8f0f-cd85a0045b83/tool-results/bh4d9cj6z.txt"
}
```

```
1	schema_version: 3
2	id: vitale-2021-01
3	datasets:
4	- archive: ebrains
5	  id: yjfw-hpy
6	  version: v1
7	  doi: 10.25493/YJFW-HPY
8	  relation: primary
9	paper: doi:10.3389/fnagi.2021.668948
10	date: 2026-12-18
11	entry: vitale-2021
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 662 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/9c949c9b-b453-4232-8f0f-cd85a0045b83/tool-results/bw2vf7msx.txt"
}
```

```
1	=== [0] markdown
2	# Reproducing Vitale et al. (2021) from EBRAINS dataset 10.25493/YJFW-HPY
3	
4	Paper: Vitale, Salgueiro-Pereira, Lupascu, Willem, Migliore, Migliore and Marie (2021), "Analysis of
5	Age-Dependent Alterations in Excitability Properties of CA1 Pyramidal Neurons in an APPPS1 Model of
6	Alzheimer's Disease", Front. Aging Neurosci. 13, 668948, doi:10.3389/fnagi.2021.668948.
7	
8	Dataset: EBRAINS, "Excitability profile of CA1 pyramidal neurons in APPPS1 Alzheimer disease mice and
9	control littermates", DOI 10.25493/YJFW-HPY, version v1 (Knowledge Graph id
10	bd5f91ff-e829-4b85-92eb-fc56991541f1), read anonymously through the EBRAINS data proxy. Version: the
11	paper cites no version (its Data Availability names the EBRAINS live paper page). v1 is the only
12	published version (the registry's target list gives one version, flagged as the latest), so it is
13	pinned.
14	
15	Claims: `claims/vitale-2021.yaml`, written from the version of record (Europe PMC, PMC8230571) and
16	its Supplementary Material (Tables S1 to S4).
17	
18	The dataset holds 73 recordings of the 3-4 month (4m) and 9-10 month (10m) groups only. The 1-month
19	recordings, the resting potentials and holding currents, and the biochemistry are not in it.
20	
[... 790 more lines not kept]
```

**Agent**

Read through cell 34 so far; outputs agree with the record up to here. Continuing with the rest of the notebook.

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work--temp-work/9c949c9b-b453-4232-8f0f-cd85a0045b83/tool-results/; sed -n '811,2293p' bw2vf7msx.txt | grep -v -E '^\s*[01]\s*$' > $TMPDIR/rest.txt; wc -l $TMPDIR/rest.txt
```

```
1317 /tmp/claude-1001/rest.txt
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/rest.txt",
 "limit": 660
}
```

```
1	
2	--OUT--
3	Warning: no DISPLAY environment variable.
4	--No graphics will be displayed.
5	
6	--OUT--
7	Table 2 parameters as set by Figure3D.hoc:
8	                   WT         AD
9	gpas_all     0.000035   0.000038
10	epas_all   -87.480000 -88.610000
11	peack_cond   0.000016   0.000023
12	kl_hd      -10.000000 -15.620000
13	vhalfl_hd  -80.860000 -81.210000
14	vhalft_hd  -76.850000 -82.220000
15	a0t_hd       0.003100   0.003590
16	zetat_hd     2.220000   5.000000
17	gmt_hd       0.439000   0.514000
18	group  current  rmse   mse   mae  rmse_step  mae_step
19	   WT     -150 0.416 0.173 0.270      0.369     0.266
20	   WT     -100 0.388 0.151 0.322      0.383     0.324
[... 640 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/rest.txt",
 "offset": 660,
 "limit": 660
}
```

```
660	                         n_ad_lower_in_mean=int((t.ad < t.wt).sum())))
661	print(pd.DataFrame(rows).to_string(index=False))
662	--OUT--
663	--- reading a, 4m, shift 15 (Hz)
664	           1       2       3       4       5       6       7       8       9       10
665	n_wt   13.000  13.000  13.000  13.000  13.000  13.000  13.000  13.000  13.000  13.000
666	n_ad   16.000  16.000  16.000  16.000  16.000  16.000  16.000  16.000  15.000  15.000
667	wt    118.978  88.651  77.187  66.846  65.901  62.465  59.225  56.497  56.436  53.881
668	ad    120.469  94.176  81.953  73.744  69.172  63.190  58.015  59.263  58.763  59.025
669	p_t     0.914   0.647   0.632   0.388   0.612   0.911   0.833   0.614   0.610   0.251
670	p_b     0.914   0.647   0.632   0.388   0.612   0.911   0.833   0.614   0.610   0.251
671	--- reading a, 10m, shift 15 (Hz)
672	           1        2       3       4       5       6       7       8       9       10
673	n_wt   21.000   21.000  21.000  20.000  19.000  19.000  19.000  19.000  19.000  19.000
674	n_ad   22.000   22.000  22.000  22.000  22.000  22.000  22.000  21.000  21.000  21.000
675	wt    117.682   89.598  77.275  69.770  61.512  59.713  57.314  54.130  52.342  51.842
676	ad    142.765  104.375  84.460  76.479  68.008  64.343  60.969  60.974  56.974  56.624
677	p_t     0.026    0.108   0.345   0.265   0.202   0.363   0.418   0.106   0.215   0.216
678	p_b     0.026    0.108   0.345   0.265   0.488   0.448   0.601   0.303   0.218   0.216
679	--- reading b, 4m, shift 15 (Hz)
[... 639 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '/table2-ih-model-10m/,/## B/p' round-1-report.md
```

```
| table2-ih-model-10m | not_reproduced | Part 1 fails. With the Table 2 parameters, RMSE is 0.34 to 0.60 mV and MAE 0.26 to 0.37 mV, above 0.3; MSE is above 0.3 only for AD at −150 pA (0.365). Part 2's refit has a lower error than Table 2, with AD/WT ratios of 0.29 (conductance) and 0.18 (kl), against about 1.5 in the paper (cells 28 and 29). See problems 2 and 3. |
| table2-ih-model-1m-4m | blocked (data_missing) | The 1m data are missing. The 4m half could have been run (problem 4). |
| fig4a-apwidth-1m-wider | blocked (data_missing) | No 1-month recordings. |
| fig4a-apwidth-4m-narrower | reproduced | With AP_width, AD is significantly narrower at 6 of 6 currents and wider at none, under both shifts and both tests (cell 32). At 300 pA, AD is 0.88 against 0.93±0.03. |
| fig4a-apwidth-10m-narrower | partially_reproduced | With shift 15, AP_width is significant at one current only (250 pA, p_b 0.049). With shift 0, none is (cell 32). |
| discussion-apwidth-narrowing-size | reproduced | With shift 15 and AP_width, narrowing is 13.8% and 14.7% at 4m and 9.9% and 9.2% at 10m, all inside 9 to 16.5% (cell 34). The 10m values sit at the edge, and with shift 0 the 10m value is 3.5%. |
| fig4c-dvdt-unchanged | reproduced (4m and 10m; 1m blocked) | Peak dV/dt: p_t 0.433 and 0.835. Mean dV/dt: 0.865 and 0.202 (cell 36). |
| fig5b-spikecount-1m-lower | blocked (data_missing) | No 1-month recordings. |
| fig5b-spikecount-4m-normal | reproduced | At 350 and 400 pA, p_b is 0.426 and 1.000. The 50 pA deficit in Table S4 also appears here (1.8 against 4.2, p_b 0.033; cell 38). |
| fig5b-spikecount-10m-higher | not_reproduced | AD is higher in mean, but p is 0.094 to 0.156 at 350 and 400 pA under every reading and shift. Both groups' means are about 2.3 spikes below the paper's, outside tolerance (cell 38). |
| fig6b-instfreq-1m-lower | blocked (data_missing) | No 1-month recordings. |
| fig6b-instfreq-4m-normal | reproduced | No ISI is significant under any reading, shift or test (
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^- id:\|^  - id:\|^    id:\|^- claim_id\|^  id:" vitale-2021.yaml | head -40; grep -n -A40 "id: table2-ih-model-10m" vitale-2021.yaml | head -70
```

```
78:- id: fig1b-abeta-load-rises
111:- id: fig1a-immunoblot
121:- id: fig2a-input-resistance-unchanged
173:- id: fig2b-rmp-unchanged
218:- id: fig2e-tau-1m-slower
264:- id: fig2e-tau-4m
299:- id: fig2e-tau-10m-faster
340:- id: fig2e-tau-falls-with-hyperpolarization
354:- id: fig3a-sag-present
365:- id: fig3a-sag-1m-4m-unchanged
380:- id: fig3a-sag-10m-smaller
418:- id: table2-ih-model-10m
456:- id: table2-ih-model-1m-4m
496:- id: fig4a-apwidth-1m-wider
545:- id: fig4a-apwidth-4m-narrower
585:- id: fig4a-apwidth-10m-narrower
620:- id: discussion-apwidth-narrowing-size
634:- id: fig4c-dvdt-unchanged
660:- id: fig5b-spikecount-1m-lower
693:- id: fig5b-spikecount-4m-normal
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for r in 218,420 545,660 693,745 782,935; do sed -n "${r}p" vitale-2021.yaml | grep -v -E "^\s+(value|tolerance|unit):" ; done
```

```
- id: fig2e-tau-1m-slower
  statement: In 1-month APPPS1 mice the membrane time constant is slower (larger) than in WT
    littermates, at every hyperpolarizing current from -200 to -50 pA.
  source: Results, Membrane Time Constant Is Differentially Affected, paragraph 1; Figure 2D and 2E;
    Supplementary Table S2
  quote: suggest that AD-1m mice exhibited a significantly slower membrane time constant compared to
    WT-1m littermates
  statistics:
  - about: -200 pA
    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)
    p: 0.034
    n: 14 WT and 11 AD neurons
  - about: -150 pA
    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)
    p: 0.004
  - about: -100 pA
    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)
    p: 0.009
  - about: -50 pA
    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)
[... 411 more lines not kept]
```

**Agent**

# Round 2 verification: vitale-2021-01 (Vitale et al. 2021, EBRAINS YJFW-HPY v1)

Counts are taken from the claims file and the attempt record. There are 29 claims and 29 outcomes: 10 reproduced, 4 partially reproduced, 4 not reproduced and 11 blocked (data missing).

## 1. Outcomes and assumptions

I agree with all 29 outcomes. Each one follows its criterion in the claims file when applied to the printed outputs.

- **Blocked (11 claims).** I agree with all of them. The dataset has no 1-month recordings, no resting potentials or holding currents, and no biochemistry (cells 3, 4, 7 and 10).
- **fig2e-tau-4m, reproduced.** The direct fit gives AD faster at all four currents and slower at none (cells 21 and 22).
- **fig2e-tau-10m-faster, partially reproduced.** The eFEL fit is significant at -200 pA (p_b 0.040), and AD is faster in mean at all four currents.
- **fig2e-tau-falls-with-hyperpolarization and fig3a-sag-present, reproduced.** I agree, with one note: the criterion asks for all six groups, and these were tested on the four present. That is stated as a deviation in each case.
- **fig3a-sag-1m-4m-unchanged, not reproduced.** At 4m, three of four currents are significant (cell 31).
- **fig3a-sag-10m-smaller, partially reproduced.** Only -50 pA is significant (p_b 0.048).
- **table2-ih-model-10m, not reproduced.** Part 1 fails under RMSE, MAE and MSE (one trace has MSE 0.365; cell 34). That alone rules out a partial outcome. The refits also reverse the direction of the effect (cell 36).
- **AP width at 4m, reproduced; dV/dt, reproduced.** I agree (cells 40 and 48).
- **fig4a-apwidth-10m-narrower, partially reproduced; discussion-apwidth-narrowing-size, reproduced.** Both are marked `assumed: true`. The assumption is that the -10 mV threshold applies to traces shifted by -15 mV. It is stated in the deviations and is reasonable:
  - the ModelDB traces are dataset sweeps offset by exactly 15.0 mV (residual standard deviation at most 0.0002 mV; cell 17);
  - Table S2's voltage_base is about 15 mV below the files (cell 16).

  Other outcomes that use the shift come out the same without it, so they rightly carry no flag.
- **Spike count, instantaneous frequency and first-ISI claims.** I agree with all of them (cells 51, 54 and 59).
- **supp-other-features-mostly-unchanged, reproduced.** 4 of 112 comparisons are significant (cell 62).
- **table3-classify-genotype-by-age, partially reproduced.** Every reading is above chance, but no reading puts both ages within tolerance (cell 65).

## 2. Text against the printed outputs

Almost every sentence checks against the outputs. Five small mismatches remain. None of them changes an outcome.

1. **AP width at 4m, half-width p-values.** The attempt record says: "The half-width reading gives no significant current from 100 to 350 pA (p 0.086 to 0.127)". In cell 39, half-width at shift 15 over 100 to 350 pA gives p 0.094 to 0.127. The 0.086 is the 400 pA value.
2. **Spikes that barely cross the threshold.** Cell 43 and the attempt record both say: "first spikes that peak less than 1 mV above the -10 mV threshold … at 100 to 250 pA". In cell 42, 191122001_rita_S77 at 150 pA peaks at -8.96 mV, which is 1.04 mV above the threshold.
3. **README.** The README says: "while the 4-month outcomes stay as they are". In cell 73, the 4m sag claim comes out reproduced on 74 of the 1768 subsets.
4. **Cell 75.** It says the three 10m outcomes are "not reproduced on 50% to 62% of the subsets". For the AP width claim, the figure is 2294 of 4620, which is 49.7% (cell 73).
5. **Cell 52.** It says: "smallest p at 350 or 400 pA: 0.089, unshifted p_t". The within-step variant gives 0.087 at 350 pA unshifted (cell 51). As a minor rounding point, the record gives the MSE range as "0.11 to 0.36"; the printed maximum is 0.365 (cell 34).

Everything else checks against cells 4 to 77, including all p-values, means, tolerance flags, subset counts, refit values and classification accuracies. That covers every other "**Result:" sentence, the Summary, the rest of the README, and the attempt record's notes and findings.

The attempt record's `results` give my round-1 reasons faithfully and in my wording. For fig3a-sag-10m-smaller, my round-1 reason said the means were within tolerance. That was wrong: cell 77 shows two of the four just outside. The record keeps my reason as written and corrects it in the response, which is the right way to handle it.

## 3. Round-1 points

**Resolved:**
- **Point 1, cell selection.** Cell 10 adds a per-cell table, and cells 72 to 75 re-run every borderline claim on every possible subset of the size the paper used. The results are disclosed in the notes.
- **Point 2, refit convergence.** Cell 36 shows status, number of evaluations and number of Jacobian evaluations, from two starts, all stopping on a tolerance. The author's correction is right: nfev does not include the Jacobian evaluations, so my estimate of about 6 iterations was wrong.
- **Point 3, NEURON setup.** Cell 35 shows that the morphology lengths equal the SWC file's, the unparsed lines are empty comment lines, the settings are printed, and the unmodified Figure3D.hoc gives the same traces to within 5e-7 mV.
- **Point 4, the untested 4m half of the model claim.** I accept the reply: ModelDB has no 4m traces, and the claim stays blocked on its 1m half either way.
- **Point 5.** The closest-pair difference is corrected to 0.14 mV (cell 11).
- **Point 6.** The file suffix is now confirmed against the Knowledge Graph subjects (cell 10).
- **Points 9 and 10.** Both are now stated as deviations.
- **Point 8.** No change was needed.
- **Section C items.** Package versions are printed (cell 1), and there is a consolidated table of expected against measured values (cell 77). I accept on the author's word that the data descriptor holds no resting potentials or exclusion lists, and that the `taul` formula matches h.mod. I cannot check either from these files.

**Point 7 is resolved but opened a new issue.** The width screen (cell 42) shows that AP_width is affected too, not only the half-width.

**What remains that bears on a conclusion** (all disclosed):
- **fig4a-apwidth-10m-narrower.** The partial outcome rests on three things:
  - the -15 mV shift;
  - one comparison at p_b 0.049 that includes a 0.1 ms width from a spike that barely crosses the threshold (without the four implausible widths, nothing is significant);
  - using all 43 neurons (not reproduced on 2294 of 4620 subsets).

  I accept the partial outcome because the claims file takes eFEL AP_width as it comes. Not reproduced would also be a defensible reading.
- **fig2e-tau-10m-faster and fig3a-sag-10m-smaller.** Each partial outcome rests on a single comparison near 0.05. They come out not reproduced on 2379 and 2854 of the 4620 subsets respectively.
- **table2-ih-model-10m.** The paper does not say which error measure its 0.3 mV threshold uses. The outcome is the same under all three measures, so this does not change it.

## 4. Critical findings

No finding is rated `critical`.

I checked the other ratings:
- **Finding 1 (data missing), rated major.** Correct: main analyses are blocked and a user would notice. Cell 7 shows no 1m recordings and a holding command of 0.
- **Finding 3 (the unstated -15 mV offset), rated minor.** Acceptable. The files hold the recorded voltages, which are not wrong. Cells 16 and 17 show the offset, and it changes only the 10m AP width outcome.
- **Finding 4 (descriptor errors, rated minor).** It names no cell. The file side is shown in cell 4.
- **Findings 2 and 5, rated minor.** Supported by cells 6, 8 and 10.

## End of run

13 turns, 2 minutes, $1.35 at API prices, result: success.
