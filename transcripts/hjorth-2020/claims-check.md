# hjorth-2020 · claims-check · run 49487827229

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper/; cat claims/hjorth-2020.yaml; python tools/claims_check.py claims/hjorth-2020.yaml paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f94d6f3b-7aca-4e2c-965d-9308ade624a2/tool-results/boofbquj1.txt"
}
```

```
1	10.1073-pnas.2000671117.supp-pnas.2000671117.sapp.pdf
2	10.1073-pnas.2000671117.txt
3	# Claims for Hjorth, Kozlov, Carannante, Frost Nylen, Lindroos, Johansson, Tokarska, Dorst,
4	# Suryanarayana, Silberberg, Hellgren Kotaleski & Grillner (2020), "The microcircuits of striatum
5	# in silico", PNAS 117(17):9554-9565, doi:10.1073/pnas.2000671117, tested on EBRAINS:3NTS-Q0B,
6	# EBRAINS:487V-4AQ, EBRAINS:5GE0-6MF and EBRAINS:MZE0-BH5.
7	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-15,
8	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
9	#
10	# Text read. The version of record as served by Europe PMC (PMC7197017, open access JATS),
11	# paper/10.1073-pnas.2000671117.txt: Significance, introduction, Results, figure legends,
12	# Discussion and the short Materials and Methods of the main text, and the SI Appendix
13	# (pnas.2000671117.sapp.pdf, 39 pages, extracted into the same text file): the full Materials and
14	# Methods, Figs. S1 to S9 legends, Tables S1 to S11 and the SI references. The main-text reference
15	# list is not in the extracted text; references are named here by the paper's numbers. No PDF page
16	# was opened; the figures themselves were not read. This is a modelling paper: it reports no
17	# statistical tests, and most of its findings are properties of its model.
18	#
19	# Code read. github.com/Hjorthmedh/Snudda at commit ff6e2bad22af4122c1190b450a0ba4104f439c3a
20	# (30 April 2020, the last commit before publication). It holds the network builder (init.py,
[... 457 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "reader" -A3 docs/protocol.md | head -80; wc -l paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 43,
 "limit": 150
}
```

```
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
[... 130 more lines not kept]
```

**Agent**

Now the paper.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2000671117.txt",
 "limit": 400
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2000671117.txt",
 "offset": 400,
 "limit": 700
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2000671117.txt",
 "offset": 1100,
 "limit": 860
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2000671117.txt",
 "limit": 200
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2000671117.txt",
 "offset": 200,
 "limit": 200
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -l "^checks:" claims/*.yaml | head -3; f=$(grep -l "^checks:" claims/*.yaml | head -1); sed -n '/^checks:/,$p' "$f" | head -30
```

```
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/aksenov-2026.yaml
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
  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 over both groups) had no claim; how the groups are combined is not said, so mean and p
[... 3 more lines not kept]
```

**Agent**

Now the edits. First fig9a (statement overstates "several sources") and the PPR measure.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/hjorth-2020.yaml",
 "old_string": "  statement: Cortical inputs to dSPNs (ipsilateral and contralateral M1, S1) are depressing during\n    20 Hz trains, while thalamic input to dSPNs is facilitating.",
 "new_string": "  statement: Input to dSPNs from several cortical sources, including contralateral M1, is depressing\n    during 20 Hz trains, while thalamic input to dSPNs is facilitating."
}
```

```
The file claims/hjorth-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/hjorth-2020.yaml",
 "old_string": "    shows example traces, and the paper defines no index. Open, with two readings of the measure,\n    both run, (a) the second over the first PSP amplitude, or (b) the eighth over the first.",
 "new_string": "    shows example traces, and the paper defines no index for these inputs. Open, with two readings\n    of the measure, both run, (a) the second over the first PSP amplitude, the paired pulse ratio\n    the paper names for the intrastriatal synapses (SI, Synaptic dynamics), or (b) the eighth over\n    the first, the change across the train. The paper's other named ratio, RTR (last to first\n    peak), is the recovery pulse and is not a measure of facilitation in the train."
}
```

```
The file claims/hjorth-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/hjorth-2020.yaml",
 "old_string": "    PlanertFitting-DD-tmgaba-fit.json is run on the eight-pulse 20 Hz protocol. Reproduced when\n    the second over first peak (reading a) or the eighth over first peak (reading b) exceeds 1 in\n    both the surrogate data and the model.",
 "new_string": "    PlanertFitting-DD-tmgaba-fit.json is run on the eight-pulse 20 Hz protocol. Reproduced when\n    the second over first peak (reading a, the PPR the SI names) or the eighth over first peak\n    (reading b, the change across the train; the paper names no train measure) exceeds 1 in both\n    the surrogate data and the model."
}
```

```
The file claims/hjorth-2020.yaml has been updated successfully.
```

**Agent**

Now fig8a: statement and quote, source, and the text's pair counts.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/hjorth-2020.yaml",
 "old_string": "  statement: After pruning, the model's pairwise connection probabilities onto dSPNs, iSPNs, FS,\n    LTS and ChINs as a function of distance match the experimental connection probabilities\n    within their Wilson score intervals.\n  source: Results, Distributing Cells and Predicting Intrastriatal Synapse Statistics, paragraphs 9\n    and 10; Figure 8A; SI Appendix, Figs. S4A to S7A\n  quote: All these steps are probability based, and together they allow the pairwise connection\n    probability as shown in Fig. 8 A",
 "new_string": "  statement: After pruning, the model's pairwise connection probabilities onto dSPNs, iSPNs, FS,\n    LTS and ChINs as a function of distance match the experimentally observed connection\n    probabilities.\n  source: Results, Distributing Cells and Predicting Intrastriatal Synapse Statistics, paragraphs 4\n    to 6 (experimental values) and 8 to 10; Figure 8A; SI Appendix, Figs. S4A to S7A\n  quote: In the second step, the sets of putative synapses are pruned to match the experimentally\n    observed connection probabilities"
}
```

```
The file claims/hjorth-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/hjorth-2020.yaml",
 "old_string": "    text gives are dSPN-dSPN 26%, dSPN-iSPN 6%, iSPN-dSPN 36%, iSPN-iSPN 28% within 50 um (ref.\n    81); dSPN-dSPN 7%, dSPN-iSPN 4.5%, iSPN-iSPN 23%, iSPN-dSPN 13% within 100 um (ref. 43);\n    FS-dSPN 89%, FS-iSPN 67% within 100 um (ref. 43); FS-LTS 2 of 12 pairs (SI ref. 32); ChIN\n    from SPN about 0.7% (Fig. S7A). Reproduced when the model's probability over each experimental\n    distance range lies within the 95% Wilson score interval of the experimental proportion, with\n    the pair counts taken from the cited papers; partly reproduced when this holds for most pairs.",
 "new_string": "    text gives are dSPN-dSPN 26%, dSPN-iSPN 6%, iSPN-dSPN 36%, iSPN-iSPN 28% within 50 um (ref.\n    81, n = 105 pairs in all); dSPN-dSPN 7%, dSPN-iSPN 4.5%, iSPN-iSPN 23%, iSPN-dSPN 13% within\n    100 um (ref. 43, n = 294 pairs in all); FS-dSPN 89%, FS-iSPN 67% within 100 um (ref. 43);\n    FS-LTS 2 of 12 pairs (SI ref. 32; the main text gives about 14%, ref. 44); ChIN from SPN about\n    0.7% (Fig. S7A). The comparison with the experimental Wilson score interval is the one Fig. 8A\n    and Figs. S4A to S7A draw (legends); the interval's level is not given, and 95% is a standard\n    choice. Reproduced when the model's probability over each experimental distance range lies\n    within the Wilson score interval of the experimental proportion, with the per-type pair counts\n    taken from the cited papers (the text gives only the totals); partly reproduced when this\n    holds for most pairs."
}
```

```
The file claims/hjorth-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/hjorth-2020.yaml",
 "old_string": "    0.5, or (b) the fitted length constant is below 100 um. Reproduced when this holds for the dSPN\n    models and the mean iSPN length constant exceeds the mean dSPN length constant.",
 "new_string": "    0.5, or (b) the fitted length constant is below 100 um (both thresholds are this file's\n    readings of \"within about 100 um\"; the paper gives none). The SI compares the fits with\n    experiments, so the points digitized from Day et al. 2008 are fitted the same way and judged\n    by the same reading. Reproduced when this holds for the dSPN models and for the experimental\n    points, and the mean iSPN length constant exceeds the mean dSPN length constant."
}
```

```
The file claims/hjorth-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/hjorth-2020.yaml",
 "old_string": "    hyperpolarizing step of the recorded protocol is used (open). Reproduced when the model fires\n    with no injected current, fires",
 "new_string": "    hyperpolarizing step of the recorded protocol is used (open). The SI says spontaneous activity\n    arises \"with minimal stimulation\", so the holding current is open, with two readings, both\n    run, (a) no injected current, or (b) the smallest holding current in the model's optimization\n    protocols. Reproduced when the model fires under a reading, fires"
}
```

```
The file claims/hjorth-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/hjorth-2020.yaml",
 "old_string": "    \"high\". Reproduced when the dataset holds nine such series and, at currents that differ by\n    less than 1 pA across series, the range of steady-state voltage across the series is larger\n    than the voltage change between neighbouring current steps of one series, so that the\n    voltage-current relations of different experiments overlap, as Fig. 4C shows.",
 "new_string": "    \"high\", and the rule that follows is this file's reading of the overlap Fig. 4C shows (open).\n    Reproduced when the dataset holds at least nine such series of that cell (if more, the count is\n    reported and all are used) and, at currents that differ by less than 1 pA across series (the\n    legend gives differences of a few hundredths of a pA), the range of steady-state voltage\n    across the series is larger than the voltage change between neighbouring current steps of one\n    series, so that the voltage-current relations of different experiments overlap."
}
```

```
The file claims/hjorth-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/hjorth-2020.yaml",
 "old_string": "  statement: The recorded ChIN shows a prominent Ih-mediated sag in its responses to\n    hyperpolarizing current steps.",
 "new_string": "  statement: The recorded ChIN shows a prominent Ih current, seen as a sag in its responses to\n    hyperpolarizing current steps."
}
```

```
The file claims/hjorth-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/hjorth-2020.yaml",
 "old_string": "    The paper does not quantify \"prominent\". Open, with two readings, both run, reproduced when",
 "new_string": "    The paper does not quantify \"prominent\", and both thresholds below are this file's readings,\n    not the paper's (open). Open, with two readings, both run, reproduced when"
}
```

```
The file claims/hjorth-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/hjorth-2020.yaml",
 "old_string": "    read, cell proportions 47.5% dSPN, 47.5% iSPN, 1.3% FS, 1.1% ChIN, 0.8% LTS. The random seed is\n    not given (a standard choice is used; it cannot change the count beyond the tolerance).",
 "new_string": "    read, cell proportions 47.5% dSPN, 47.5% iSPN, 1.3% FS, 1.1% ChIN, 0.8% LTS, density 80,500\n    neurons/mm3 (Results). The random seed is not given (a standard choice); the counts from three\n    seeds are reported. The shape of the volume the 10,000 neurons fill (a cube, or a part of the\n    striatal mesh) is not given (open); the snudda init default for that size is used."
}
```

```
The file claims/hjorth-2020.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
tail -5 claims/hjorth-2020.yaml
```

```
depends_on:
  - fig10-network-6-46-million-synapses
  criterion: The paper gives neither the simulated rates nor a tolerance. Open, with two readings,
    both run, the mean rate of each type in the baseline period lies (a) within the range of rates
    reported for that type in SI ref. 39, or (b) within a factor of two of the mean reported there.
```

**Agent calls Bash**

```bash
cat >> claims/hjorth-2020.yaml <<'EOF'
- id: fig8d-spn-spn-distal-synapses
  statement: To match the experimentally observed SPN to SPN voltage deflections while keeping the
    observed connection probabilities, synapse strength and failure rates, the fraction of proximal
    SPN to SPN synapses had to be reduced in the model.
  source: Results, Distributing Cells and Predicting Intrastriatal Synapse Statistics, paragraph 10;
    Figure 8D i and ii; SI Appendix, Materials and Methods, Synaptic dynamics, paragraph 3; Fig. S4D
    i and ii; Table S11 legend
  quote: to match experimentally observed voltage deflections for pairwise connection strength
    between SPNs ... we had to reduce the fraction of proximal synapses
  data: elsewhere
  where: GitHub Hjorthmedh/Snudda at commit ff6e2bad22af4122c1190b450a0ba4104f439c3a (network and
    virtual slice code); experimental PSP amplitudes from Planert et al. 2010 (paper ref. 43, SI
    ref. 20), failure rates from Taverna et al. 2008 (paper ref. 81, SI ref. 30)
  criterion: Virtual slice experiment of the SI (Synaptic dynamics), SPN to SPN conductance drawn
    from a normal distribution with mean 240 pS and SD 100 pS, chloride reversal potential -40 mV,
    failure rates from Taverna et al., the pruning parameters of Table S11. The response is
    compared with the mean and SD of the experimental peaks (Fig. 8D and Fig. S4D insets). Run
    with the distal-favoring pruning rule 1-exp(-(d/150 um)^2) for synapses from SPNs (Table S11
    legend) and without it, with f1 or a3 retuned so that the connection probability is unchanged.
    How the probability is held when the rule is removed is not given (open, both f1 and a3 run).
    Reproduced when the model's mean peak lies within the experimental mean plus or minus one SD
    with the distal rule and above it without the rule.
- id: figs4d-fs-spn-matched-untuned
  statement: In virtual replications of the optogenetic FS stimulation of Straub et al. 2016, the
    FS to SPN response matched the experiment without additional tuning.
  source: SI Appendix, Materials and Methods, Synaptic dynamics, paragraph 5; Figure 8D iii; Fig.
    S4D iii
  quote: The FS to SPN response matched without any additional tuning.
  data: elsewhere
  where: GitHub Hjorthmedh/Snudda at commit ff6e2bad22af4122c1190b450a0ba4104f439c3a
    (model_current_injections.py); experimental responses from Straub et al. 2016 (paper ref. 90,
    SI ref. 33)
  criterion: Virtual experiment of the SI, FS population stimulated, response recorded in dSPN and
    iSPN in voltage clamp at -70 mV with chloride reversal potential 0 mV. The paper gives no
    tolerance for "matched"; the comparison is with the experimental mean and SD in the Fig. 8D iii
    and Fig. S4D iii insets. Reproduced when the model's mean response lies within the experimental
    mean plus or minus one SD for both dSPN and iSPN.
checks:
- date: 2026-12-15
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig9a-cortical-depressing-thalamic-facilitating. The statement said all three cortical inputs (both M1, S1) are depressing; the paper says "several sources ... including the contralateral M1". Restated to match; the criterion already allowed two or three sources.
  - fig9a-cortical-depressing-thalamic-facilitating, fig9b-dspn-dspn-facilitating. Reading (a) is now tied to the paired pulse ratio the SI names (Synaptic dynamics, PPR second to first peak); reading (b), eighth over first, is marked as a reading the paper does not name, and RTR (last to first) is noted as the recovery pulse.
  - fig8a-connection-probabilities-match. The statement added "within their Wilson score intervals", which is a criterion, not the paper's claim; the quote did not state a match. Quote now the sentence that says the synapses are pruned to match the observed probabilities, source now paragraphs 4 to 6 and 8 to 10, where the experimental values and that sentence are. Added the totals the text gives (n = 105, n = 294), the main-text FS-LTS value (14%, ref. 44), and that the Wilson comparison is the one the legends draw, with 95% a standard choice.
  - fig2e-bap-calcium-falloff. The statement says "as in experiments" and the SI says the fits were compared with experiments, but the criterion tested only the models; the Day et al. points are now fitted and judged the same way. The two thresholds are marked as this file's readings.
  - fig5ce-chin-rebound-pause. The criterion required firing with no injected current; the SI says spontaneous activity "with minimal stimulation". Two readings of the holding current are now named.
  - fig4c-lts-subthreshold-variability. Required exactly nine series in the dataset; the nine are those the figure shows, so at least nine is required and any more are reported. The overlap rule is marked as this file's reading.
  - fig5b-chin-ih-sag. The statement called the sag Ih-mediated, which the recordings alone cannot show; restated as the paper puts it (a prominent Ih current), seen as a sag. The thresholds are marked as this file's readings.
  - fig10-network-6-46-million-synapses. Removed the unsupported assertion that the seed cannot move the count beyond the tolerance; counts from three seeds are now reported. Added the density and named the volume shape as open.
  - fig8d-spn-spn-distal-synapses. Added. The Results state as a finding of the model that proximal SPN-SPN synapses had to be reduced to match the experimental deflections; it had no claim.
  - figs4d-fs-spn-matched-untuned. Added. The SI reports that the FS to SPN response matched Straub et al. without tuning; it had no claim.
  - Open. Most criteria rest on thresholds the paper does not give ("close similarity", "high", "prominent", "similar", "matched"); each is named in its criterion as this file's reading, and outcomes on them rest on assumptions.
  - Open. The code-based details (model folder names, recorded cell identifiers, the PSP amplitude method, file names in the input dataset) were not checked against the Snudda repository in this check; they are taken as the first reader recorded them.
  - Open. Which of M1LH and M1RH is ipsilateral is not stated in the paper.
  - Open. The Chuhma et al. replication (10% of SPNs activated) is described in the SI, but no outcome is stated beyond its use for tuning SPN-ChIN, so no claim was added.
EOF
python tools/claims_check.py claims/hjorth-2020.yaml paper/10.1073-pnas.2000671117.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -e "—" -e "rather" claims/hjorth-2020.yaml; python -c "import yaml;d=yaml.safe_load(open('claims/hjorth-2020.yaml'));print(len(d['claims']),d['checks'][-1]['ready'])"; git status --short
```

```
24 True
 M claims/hjorth-2020.yaml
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

I checked `claims/hjorth-2020.yaml` and it is ready for an attempt. I added a `checks` entry with `ready: true`. Nothing was committed.

**Checker:** `claims/hjorth-2020.yaml: 24 claims, 24 quotes, 0 statistical values, 0 problems` (the original file gave 22 claims and 0 problems).

**Changes, by claim**
- **fig9a-cortical-depressing-thalamic-facilitating:** the statement said all three cortical inputs depress. The paper only says "several sources ... including the contralateral M1", so I narrowed the statement to that.
- **fig9a and fig9b-dspn-dspn-facilitating:** reading (a), second over first PSP, is now tied to the paired pulse ratio (PPR) the SI defines. Reading (b), eighth over first, is marked as a measure the paper doesn't name. The paper's other ratio, RTR (last to first), is noted as measuring the recovery pulse.
- **fig8a-connection-probabilities-match:** the statement had added "within their Wilson score intervals", which belongs in the criterion, and the old quote never said the model matches. I replaced the quote with the sentence saying synapses are pruned to match the observed probabilities. I fixed the paragraph numbers in the source and added the pair totals the text gives (n = 105 and n = 294). I also added the main text's FS-LTS figure of 14%. The criterion now notes that the figure legends draw the Wilson comparison and that 95% is a standard choice, not the paper's.
- **fig2e-bap-calcium-falloff:** the statement says the models behave "as in experiments", but the criterion only tested the models. The Day et al. data points are now fitted and judged the same way. Both thresholds are marked as this file's choices.
- **fig5ce-chin-rebound-pause:** the criterion required spontaneous firing with no injected current. The SI says "with minimal stimulation", so two readings of the holding current are now named.
- **fig4c-lts-subthreshold-variability:** the criterion required exactly nine series. It now requires at least nine. The overlap rule is marked as this file's reading.
- **fig5b-chin-ih-sag:** the statement called the sag "Ih-mediated", which recordings alone can't show. It now follows the paper's wording: a prominent Ih current, seen as a sag. The thresholds are marked as this file's choices.
- **fig10-network-6-46-million-synapses:** I removed the unsupported assertion that the random seed can't move the synapse count past the tolerance. Counts from three seeds are now reported, the cell density is added, and the shape of the simulated volume is named as open.
- **New claims:** `fig8d-spn-spn-distal-synapses` (the model needed fewer proximal SPN-SPN synapses to match the experiments) and `figs4d-fs-spn-matched-untuned` (the FS to SPN response matched Straub et al. without tuning). Both are findings the paper reports that had no claim.

**Still open**
- Most criteria use thresholds the paper never gives, for words like "close", "high", "prominent", "similar" and "matched". Each criterion names them as this file's reading, so outcomes on those claims rest on assumptions.
- I did not check the details taken from the Snudda code against the repository: cell identifiers, model folders, the PSP amplitude method and the input file names.
- The paper doesn't say which of the M1LH and M1RH files is ipsilateral.
- The SI describes a replication of Chuhma et al. (10% of SPNs activated) but states no result apart from its use in tuning, so I added no claim for it.

## End of run

25 turns, 3 minutes, $1.37 at API prices, result: success.
