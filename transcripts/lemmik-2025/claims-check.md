# lemmik-2025 · claims-check · run 50766976807

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i lemmik; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80; cat claims/lemmik-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/; awk '/^## Reader/,/^## [^R]/' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/lemmik-2025.yaml"
}
```

```
1	# Claims for Lemmik, Kim, MacNicol et al. (2025), Brain Communications fcaf422, "Complement
2	# receptor C3ar1 deficiency does not alter brain structure or functional connectivity across
3	# early life development", on OpenNeuro ds006670.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
5	# 2026-12-21, protocol pilot-20 as stated in docs/protocol.md.
6	#
7	# Text read: the version of record, open access full text from Europe PMC (PMC12646079, JATS XML
8	# flattened to text): main text, Methods, figure legends, Tables 1 to 3 and Data availability.
9	# The supplement (fcaf422_supplementary_data.pdf, 19 pages) was read in full: Supplemental
10	# methods (animals, RT-PCR and qPCR, MRI acquisition parameters, structural, diffusion and BOLD
11	# preprocessing, ex vivo MRI, behavioural procedures, exclusions), Supplemental figures 1 to 12
12	# and Supplemental tables 1 to 6. Supplemental figure 5, the only supplement figure on the
13	# dataset's cohort, was viewed as an image; its regions carry no labels.
14	#
15	# Code read: https://github.com/hannalemmik/C3ar1_longitudinal_MRI_paper_2025 at commit
16	# 5eb7c86244f0cc2e8b5fac483ef1fca06cd8ebf7. It holds Jupyter notebooks for the figures
17	# (Fig1D_E_Supp3C_D_E, Fig2B_C, Fig2E_F_G, Figure3B, Figure4, Figure5C, Figure6) and
18	# intermediary files (total and regional volumes per cohort, white matter FA medians, Pearson
19	# and Fisher matrices, graph metrics, PPI and qPCR tables). It does not hold the MRI
20	# preprocessing, template construction, Jacobian or FSL randomise steps ("Additional MRI
[... 552 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/lemmik-2025.yaml paper/10.1093-braincomms-fcaf422.txt; wc -c paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-braincomms-fcaf422.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-braincomms-fcaf422.txt",
 "offset": 537,
 "limit": 700
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes (0 problems). I've read the main text; now reading the supplement portion.

**Agent calls Bash**

```bash
cd  sed -n '1236,2696p' paper/10.1093-braincomms-fcaf422.txt | grep -v '^\s*$' | awk 'length>0' | sed -n '1,400p'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '1236,2696p' paper/10.1093-braincomms-fcaf422.txt | grep -v '^\s*$' | sed -n '400,1200p'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '1236,2696p' paper/10.1093-braincomms-fcaf422.txt | grep -v '^\s*$' | sed -n '1200,1600p'
```

Result: not kept, because it reads the paper's text.

**Agent**

Now viewing Supplemental figure 5 (the only figure on the dataset's cohort).

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-braincomms-fcaf422.supp-fcaf422_supplementary_data.pdf",
 "pages": "9"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python -c "
import fitz
d=fitz.open('paper/10.1093-braincomms-fcaf422.supp-fcaf422_supplementary_data.pdf')
p=d[8]; p.get_pixmap(dpi=150).save('s9.png'); print('ok')
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; python -c "import pypdfium2" 2>&1; python -c "import pypdf; print('pypdf')" 2>&1; which mutool gs convert magick qpdf 2>&1 | head
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdfium2
ModuleNotFoundError: No module named 'pypdfium2'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf; print('pypdf')
    ^^^^^^^^^^^^
ModuleNotFoundError: No module named 'pypdf'
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && pip install --target $TMPDIR/pylib pymupdf -q 2>&1 | tail -2; PYTHONPATH=$TMPDIR/pylib python -c "
import fitz
d=fitz.open('paper/10.1093-braincomms-fcaf422.supp-fcaf422_supplementary_data.pdf')
d[8].get_pixmap(dpi=200).save('$TMPDIR/s9.png'); print('ok')
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s9.png"
}
```

Result: no output.

## Prompt

[Image: original 1654x2339, displayed at 1414x2000. Multiply coordinates by 1.17 to map to original image.]

**Agent calls Bash**

```bash
cd $TMPDIR && PYTHONPATH=$TMPDIR/pylib python -c "
import pymupdf as fitz
d=fitz.open('paper/10.1093-braincomms-fcaf422.supp-fcaf422_supplementary_data.pdf')
p=d[8]; r=p.rect
clip=fitz.Rect(r.width*0.28, r.height*0.38, r.width*0.67, r.height*0.55)
p.get_pixmap(dpi=500, clip=clip).save('$TMPDIR/s5z.png'); print('ok')
" 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s5z.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR && PYTHONPATH=$TMPDIR/pylib python -c "
import pymupdf as fitz
d=fitz.open('paper/10.1093-braincomms-fcaf422.supp-fcaf422_supplementary_data.pdf')
p=d[8]; r=p.rect
clip=fitz.Rect(r.width*0.28, r.height*0.47, r.width*0.67, r.height*0.55)
p.get_pixmap(dpi=500, clip=clip).save('$TMPDIR/s5z2.png'); print('ok')
" 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s5z2.png"
}
```

Result: no output.

**Agent**

Crop bounds are off; rendering the bottom rows.

**Agent calls Bash**

```bash
cd $TMPDIR && PYTHONPATH=$TMPDIR/pylib python -c "
import pymupdf as fitz
d=fitz.open('paper/10.1093-braincomms-fcaf422.supp-fcaf422_supplementary_data.pdf')
p=d[8]; r=p.rect
clip=fitz.Rect(r.width*0.28, r.height*0.52, r.width*0.67, r.height*0.64)
p.get_pixmap(dpi=500, clip=clip).save('$TMPDIR/s5z3.png'); print('ok')
" 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s5z3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  grep -n "checks\|inferred\|ready\|changes" tools/claims_check.py | head -30; grep -l "^checks:" claims/*.yaml | head -2 | xargs -I{} sh -c 'sed -n "/^checks:/,\$p" {} | head -20'
```

```
5:Validates the file against schemas/claims.schema.json, checks every quote word for word
checks:
- date: 2026-12-03
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
  - Header O8. The mapping put the semicolon and slash among the right-hand keys, while Table 6 says punctuation keys were removed from Group B. The mapping now covers letter keys only, punctuation dropped.
  - Header, standard choices. Folds were fixed as formed without shuffling, called unable to change the outcome; fold assignment can change it, and Pre-processing paragraph 2 says the data were separated randomly. Folds and split are now drawn at random with the stated seeds.
  - table3-all-participants. The statement gives Medium 70 and Severe 24 but expected lacked them; added (Table 3, 10%).
  - table3-analysis-subset. The statement gives 27 female and sidedness 7, 8 and 5 but expected lacked them; added (Table 3, 10%).
  - ensemble-better-than-single-models, lda-improves-accuracy, weight-1-2-optimal. Source cited Data reliability and cross-validation paragraph 3, which is ambiguous with the bulleted list; now the paragraph after the list.
  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 over both groups) had no claim; how the groups are combined is not 
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;s=json.load(open('schemas/claims.schema.json'))
c=s['\$defs'] if '\$defs' in s else s.get('definitions')
print(list(c.keys()))
" ; grep -n '"inferred"\|oneOf\|anyOf\|"not"' schemas/claims.schema.json | head
```

```
['expected', 'statistic']
98:          "inferred": {
105:            "oneOf": [
163:            "not": {
166:                "inferred"
182:              "not": {
184:                  "inferred"
278:      "anyOf": [
```

**Agent calls Bash**

```bash
cd  sed -n 150,200p schemas/claims.schema.json
```

```
"minLength": 1
          },
          "datasets": {
            "description": "Only when the paper is tested on more than one dataset: the folder names of those this claim rests on.",
            "type": "array",
            "items": {
              "type": "string"
            },
            "minItems": 1
          }
        },
        "allOf": [
          {
            "not": {
              "required": [
                "quote",
                "inferred"
              ]
            }
          },
[... 31 more lines not kept]
```

**Agent**

Quote and `inferred` can't coexist, so I'll keep the quote and note in the criterion that the directions are read from the figure. Making the edits now.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lemmik-2025.yaml",
 "old_string": "    In Cohort 2, adult in vivo TBM shows sex differences in relative regional volume with\n    genotypes combined, with regions larger in females and regions larger in males at\n    FWE-corrected p < 0.05, as Cohort 1 showed in adulthood.",
 "new_string": "    In Cohort 2, adult in vivo TBM shows sex differences in relative regional volume with\n    genotypes combined, with regions larger in females and regions larger in males at\n    FWE-corrected p < 0.05 (Supplemental figure 5, which the Results cite beside the Cohort 1\n    finding that many adolescent sex differences were no longer seen in adulthood)."
}
```

```
The file claims/lemmik-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lemmik-2025.yaml",
 "old_string": "    not reproduced when neither does. The legend does not name the regions; the figure image\n    shows significant female-larger clusters mostly in dorsal and lateral cortex and smaller\n    male-larger clusters ventrally and caudally. The regions",
 "new_string": "    not reproduced when neither does. The legend does not name the regions or the directions;\n    both directions are read from the figure image, which shows outlined (FWE p < 0.05)\n    female-larger clusters mostly in dorsal and lateral cortex and in a lateral subcortical\n    region at mid levels, and smaller outlined male-larger clusters near the midline at mid\n    levels and in the most rostral slices (slices run caudal at top to rostral at bottom, as\n    in Fig. 2D). The regions"
}
```

```
The file claims/lemmik-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lemmik-2025.yaml",
 "old_string": "    C3ar1 tm1Cge/tm1Cge bone marrow-derived macrophages express no detectable C3ar1 transcript\n    in M0-like or IL4-induced M2-like state (PCR and qPCR, 4 mice per genotype).",
 "new_string": "    C3ar1 tm1Cge/tm1Cge bone marrow-derived macrophages express no detectable C3ar1 transcript\n    (PCR gels on IL4-induced M2-like macrophages; qPCR, lower than wild type, in M0-like and\n    M2-like macrophages, 4 mice per genotype)."
}
```

```
The file claims/lemmik-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lemmik-2025.yaml",
 "old_string": "  - quantity: overall regional CV ex vivo\n    value: 4.2\n    tolerance: 0.42\n    unit: \"%\"\n  data: elsewhere\n  where: OpenNeuro ds006663 v1.0.1 (Cohort 1, doi:10.18112/openneuro.ds006663.v1.0.1)\n  criterion: >-\n    CV = SD / mean per atlas region and genotype, CSF regions removed (66 regions), KO against\n    WT by Kruskal-Wallis per scan, as in Fig2E_F_G.ipynb. Reproduced when all three tests have p\n    >= 0.05 and the values fall in the widened ranges.",
 "new_string": "  - quantity: overall regional CV ex vivo\n    value: 4.2\n    tolerance: 0.42\n    unit: \"%\"\n  - quantity: hippocampal CV in vivo, lower bound of range\n    value: 3.7\n    tolerance: 0.37\n    unit: \"%\"\n  - quantity: hippocampal CV in vivo, upper bound of range\n    value: 3.8\n    tolerance: 0.38\n    unit: \"%\"\n  - quantity: hippocampal CV ex vivo\n    value: 4.2\n    tolerance: 0.42\n    unit: \"%\"\n  data: elsewhere\n  where: OpenNeuro ds006663 v1.0.1 (Cohort 1, doi:10.18112/openneuro.ds006663.v1.0.1)\n  criterion: >-\n    CV = SD / mean per atlas region and genotype, CSF regions removed (66 regions, Figure 2E to\n    G legend; the Methods say 72 regions, the count before CSF removal), KO against WT by\n    Kruskal-Wallis per scan, as in Fig2E_F_G.ipynb. Reproduced when all three tests have p >=\n    0.05 and the values fall in the ranges widened by 10% of each bound. The paper does not say\n    how \"overall variability\" is summarised; the readings are the median and the mean of the\n    66 regional CVs, per genotype and scan (in vivo values over adolescence and adulthood and\n    both genotypes form the 4.2 to 5.5% range). Which regions give \"hippocampal variability\" is\n    not said; the readings are the dorsal and the ventral hippocampus regions of Figure 2E to G\n    (D. hipp, v. hipp), each per genotype and scan."
}
```

```
The file claims/lemmik-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lemmik-2025.yaml",
 "old_string": "  - quantity: Cohen's d, upper bound of range\n    value: 0.32\n    tolerance: 0.032\n  data: elsewhere\n  where: OpenNeuro ds006663 v1.0.1 (Cohort 1, doi:10.18112/openneuro.ds006663.v1.0.1)",
 "new_string": "  - quantity: Cohen's d, upper bound of range\n    value: 0.32\n    tolerance: 0.032\n  data: elsewhere\n  where: OpenNeuro ds006663 v1.0.1 (Cohort 1, doi:10.18112/openneuro.ds006663.v1.0.1)\n  criterion: >-\n    Global efficiency and clustering coefficient per sparsity level (5 to 50% in 5% steps) as\n    in fig4-global-connectivity-null, adulthood minus adolescence per mouse, genotypes combined;\n    two-sided one-sample t test of the change against 0 at each sparsity level, BH over the ten\n    levels (Methods, Functional connectivity and graph theory analysis, paragraph 2; Figure 4\n    legend). Reproduced when, for both measures, the change is positive with adjusted p < 0.05\n    at 30 to 50% sparsity and not at 5 to 25%, and the significant levels have Cohen's d within\n    0.30 to 0.32 widened by 10% of each bound (0.27 to 0.352). Cohen's d of a one-sample test is\n    not defined in the paper; the standard mean change over its SD is used."
}
```

```
The file claims/lemmik-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lemmik-2025.yaml",
 "old_string": "    permutations of maximal component size (Methods). Reproduced when no edge survives FDR and\n    no component has NBS p < 0.05.",
 "new_string": "    permutations of maximal component size (Methods). Reproduced when no edge survives FDR and\n    no component has NBS p < 0.05. What N counts is open: the Figure 5A legend calls it \"the\n    number of connections in the | t | ≥ 2 adjacency matrix components\", and N = 1 for change\n    means edges, not ROIs. The readings are (a) all edges with |t| >= 2 in the upper triangle\n    and (b) the edges of the largest component of more than one ROI."
}
```

```
The file claims/lemmik-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  cat >> claims/lemmik-2025.yaml <<'EOF'
checks:
- date: 2026-12-21
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - c2-sex-regional-volume. The statement said Cohort 2 shows sex differences "as Cohort 1 showed in adulthood"; the paper makes no such comparison, it cites Supplemental figure 5 beside the Cohort 1 sentence that many sex differences were no longer observed in adulthood. Reworded to say that.
  - c2-sex-regional-volume. The criterion placed the male-larger clusters "ventrally and caudally". In the figure (slices caudal at top to rostral at bottom, as Fig. 2D gives bregma -7.6 mm for the top row) the outlined male-larger clusters lie near the midline at mid levels and in the most rostral slices. Corrected, and the criterion now says the directions are read from the image, since the legend states none.
  - fig1-ko-validation. The statement put PCR on both M0-like and M2-like cells; the gels (Figure 1B and C legend) are of M2-like macrophages only, and qPCR covers both. Corrected.
  - fig2efg-volume-variability. The statement gives hippocampal CV 3.7 to 3.8% in vivo and 4.2% ex vivo but expected lacked them; added (10%). The criterion did not say which value is compared with the ranges; it now names the readings for "overall variability" (median or mean of the 66 regional CVs per genotype and scan) and for "hippocampal variability" (dorsal or ventral hippocampus region), and notes the Methods' 72 regions against the legend's 66.
  - fig4-maturation-efficiency-clustering. The claim says the increase is significant only at 30 to 50% sparsity, which its expected values alone cannot settle, and it had no criterion. Added one from the Methods and the Figure 4 legend (one-sample t tests of change, genotypes combined, BH over ten levels); the definition of Cohen's d is not given and the standard one is named as a choice.
  - fig5a-edges-nbs-null. The expected values are N = 68, 15 and 1, but whether N is all edges at |t| >= 2 or the edges of the largest component is not said (Figure 5A legend; Methods, network-based statistics). The criterion now names both readings.
  - Open. The GLM design of the Cohort 2 voxel-wise contrasts (sex as covariate or not) and any Jacobian smoothing are not stated in the paper, supplement or code; c2-tbm-no-genotype, c2-sex-regional-volume and c2-fa-null name readings. If the readings of the absence claims disagree, the Study design sentence (Cohort 2 powered "with sexes combined") favours sexes pooled.
  - Open. c2-fa-null rests on the paper's one sentence that Cohort 2 FA gave null results; its test is borrowed from the Cohort 1 FA methods, and the in-house 72-region atlas is not public, so the white matter ROIs are approximated with Allen CCF regions.
  - Open. fig5c-networks-null. The Figure 5C legend (mixed effects models, Bonferroni) and the Methods (Student's t tests, BH) name different tests; the file follows the legend, which states the test behind the figure's P values, and shows the Methods' test as a variant. Not settled by the paper.
  - Open. Minor findings have no claim (Supplemental figure 7, larger cortical growth in females; Supplemental figure 8, subthreshold FA sex differences; Table 2, no sex effect on node strength; Supplemental figure 12, cage-mate effects). They are not main findings and none rests on ds006670.
EOF
python tools/claims_check.py claims/lemmik-2025.yaml paper/10.1093-braincomms-fcaf422.txt; grep -n ' — \|rather' claims/lemmik-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '/^checks:/,$p' claims/lemmik-2025.yaml | grep -n '^  - .*: ' ; git status --short
```

```
M claims/lemmik-2025.yaml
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
?? scripts
```

**Agent**

I checked `claims/lemmik-2025.yaml` against the paper, made six corrections across five claims, and the file is ready for an attempt.

**Checker result** (the same before and after my edits): `claims/lemmik-2025.yaml: 22 claims, 22 quotes, 21 statistical values, 0 problems`

**Changes, by claim**
- **c2-sex-regional-volume**:
  - The statement said Cohort 2 shows sex differences "as Cohort 1 showed in adulthood". The paper never makes that comparison; it only cites Supplemental figure 5 beside the Cohort 1 sentence that many sex differences were gone by adulthood. I reworded it to say that.
  - The criterion said the male-larger clusters were "ventrally and caudally". I looked at the figure itself: they sit near the midline at mid levels and in the most rostral slices. I corrected this. The criterion now also says the directions are read from the image, because the legend gives none.
- **fig1-ko-validation**: the statement had the PCR gels covering both M0-like and M2-like cells. The gels are M2-like only; qPCR covers both. Corrected.
- **fig2efg-volume-variability**:
  - The hippocampal CV values in the statement (3.7 to 3.8% in vivo, 4.2% ex vivo) had no expected entries; I added them with 10% tolerance.
  - The criterion now names the possible readings of "overall" variability (median or mean of the 66 regional CVs) and "hippocampal" variability (dorsal or ventral hippocampus).
  - It also notes that the Methods say 72 regions and the legend 66.
- **fig4-maturation-efficiency-clustering**: the claim that the increase is significant only at 30 to 50% sparsity had no criterion. I added one from the Methods and the Figure 4 legend: one-sample t tests of the change, genotypes combined, BH correction over the ten sparsity levels. The paper doesn't define its Cohen's d, so the criterion uses the standard one and says so.
- **fig5a-edges-nbs-null**: the paper doesn't say whether N = 68, 15 and 1 counts all edges with |t| ≥ 2 or only the edges of the largest component. The criterion now names both readings.

**Still open** (each recorded under `checks`)
- **Cohort 2 design**: the paper, supplement and code don't give the Cohort 2 voxel-wise model (sex as a covariate or not) or any Jacobian smoothing, so the criteria list readings. If the readings disagree, the paper's statement that Cohort 2 was powered "with sexes combined" favours pooling the sexes.
- **c2-fa-null**: it rests on one sentence saying Cohort 2 FA gave null results. Its test is borrowed from the Cohort 1 methods, and the paper's 72-region atlas isn't public, so the white matter regions are approximated from the Allen atlas.
- **fig5c-networks-null**: the figure legend and the Methods name different tests. The file follows the legend and shows the Methods' test as a variant.
- **Minor findings without claims**: Supplemental figures 7, 8 and 12, and the sex result in Table 2. None of them is a main finding or uses ds006670.

All of the paper's main findings have a claim, and every claim comes from this paper.

Only the claims file is changed; nothing is committed. `git status` also lists untracked files I didn't create (`.bashrc`, `.idea`, `scripts` and others); I left them alone. I installed PyMuPDF into `$TMPDIR` to render Supplemental figure 5, since no PDF renderer was available.

## End of run

33 turns, 3 minutes, $1.65 at API prices, result: success.
