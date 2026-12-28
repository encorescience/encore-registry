# findley-2021 · claims-check · run 48182113309

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper/ | grep -i findley; cat claims/findley-2021.yaml; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d959f8f3-51fe-4982-8169-631ee40fa1d5/tool-results/b2q04erh2.txt"
}
```

```
1	# Claims for Findley, Wyrick, Cramer, Brown, Holcomb, Attey, Yeh, Monasevitch, Nouboussi, Cullen,
2	# Songco, King, Ahmadian & Smear (2021), eLife 10, e58523, doi:10.7554/elife.58523, on dandiset 000217.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
4	# protocol pilot-20 as stated in docs/protocol.md (Reader).
5	#
6	# Text read: the version of record, as served by Europe PMC (PMC8169121, open access JATS), under
7	# paper/. It holds the main text, the Materials and methods, the legends of Figures 1 to 10 and of
8	# every figure supplement (Figure 1 supplements 1 and 2, Figure 2 supplements 1 and 2, Figure 3
9	# supplement 1, Figure 5 supplements 1 and 2, Figure 6 supplements 1 to 5, Figure 8 supplements 1
10	# and 2, Figure 9 supplement 1, Figure 10 supplement 1) and of the videos. eLife has no separate
11	# supplementary text. No PDF was supplied, so the figures were not seen; claims rest on the text and
12	# legends. The equations of the AR-HMM section are missing from the flattened text (Equations 1 to
13	# 3); their content is described in the prose around them.
14	#
15	# Code: the paper links https://github.com/Smear-Lab/Olfactory_Search (Data availability; archived
16	# at Software Heritage rev fcb2c2aa1a4438f22d622f29b01a0c64e8e4df85). Read at commit
17	# a53d1c7af85a24aa0586c1c3a8cd88e1a64963b9, which adds the ARHMM-code folder and thermistor
18	# protocols to the archived revision and leaves the analysis scripts unchanged. It holds the task
19	# control code (behavioral_assay/, with a data key: condition 0 = 100:0, 1 = 80:20, 2 = 60:40,
20	# 3 = 0:0 control; response 1 = correct), Python scripts for Figure 1E and Figure 2 (analysis/data
[... 783 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper/ | grep -i findley; python tools/claims_check.py claims/findley-2021.yaml paper/findley-2021.txt 2>&1 | tail -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d959f8f3-51fe-4982-8169-631ee40fa1d5/tool-results/b2q04erh2.txt",
 "offset": 803
}
```

```
803	  statement: Mice investigate mainly near the initiation port and approach mainly near the decision
804	    line, with the two occupancy maps overlapping between them, and most change in the
805	    investigation-approach index occurs between 5 and 10 cm from the initiation port.
806	  source: Results, Investigation and approach occupancy maps suggest a serial-sniff comparison
807	    strategy, paragraph 2; Figure 9A and 9D
808	  quote: As expected from the temporal structure of investigation and approach ( Figure 7C, D ), the
809	    mice primarily investigate near the initiation port ( Figure 9A ; n = 9 mice) and primarily
810	    approach close to the decision line ... Along the longitudinal axis, most of the change in this
811	    index occurred between inflection points at 5 and 10 cm
812	  criterion: Occupancy as the Methods (Figures 9 and 10) give it, nose position in a 25 x 15 grid of
813	    1 cm bins, separate for investigation and approach frames, normalized by total occupancy per
814	    bin; I.A.I. = (I - A)/(I + A) from the projections onto the longitudinal axis, per mouse. The
815	    Gaussian smoothing width is not given; 1 bin SD is used, and no smoothing is a variant.
816	    Reproduced when the mean I.A.I. across 9 mice is positive in the bin nearest the initiation
817	    port and negative in the bin before the decision line, and the bins between 5 and 10 cm hold
818	    at least half of its total change from the initiation port to the decision line.
819	  depends_on:
820	  - fig7a-two-motif-clusters
821	- id: fig9-switch-on-chosen-side
822	  statement: With trials oriented so the chosen side is up, the overlap of investigation and
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/findley-2021.yaml paper/10.7554-elife.58523.txt 2>&1 | tail -30; awk '/^## Reader/,/^## [^R]/' docs/protocol.md; wc -l claims/findley-2021.yaml; tail -3 claims/findley-2021.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
wc -c paper/10.7554-elife.58523.txt; grep -n "p<\|p=\|p>\|p <<\|n = " paper/10.7554-elife.58523.txt | head -80
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes (41 claims, 0 problems). Now reading the paper to check each claim.

**Agent calls Bash**

```bash
wc -l paper/10.7554-elife.58523.txt; awk '{print NR": "length($0)" "substr($0,1,80)}' paper/10.7554-elife.58523.txt | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.58523.txt",
 "offset": 11,
 "limit": 140
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.58523.txt",
 "offset": 151,
 "limit": 150
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.58523.txt",
 "offset": 300,
 "limit": 120
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Grep**

```json
{
 "pattern": "^## ",
 "path": "paper/10.7554-elife.58523.txt",
 "offset": 50
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.58523.txt",
 "offset": 419,
 "limit": 230
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/findley-2021.yaml",
 "offset": 155,
 "limit": 15
}
```

```
155	- id: fig2b-first-session-above-chance
156	  statement: In the first 100:0 search session, almost all mice perform above chance (24 of 25 by
157	    binomial test at p < 0.05), at 75 ± 9.2% correct.
158	  source: Results, Olfactory search in noisy gradients of airborne odor, paragraph 3; Figure 2B
159	  quote: Almost all mice performed above chance in the first session ( Figure 2B ; binomial test,
160	    p<0.05 for 24 out of 25 mice, 75 ± 9.2% correct, mean ± sd)
161	  statistics:
162	  - test: binomial test, per mouse
163	    p: 0.05
164	    p_relation: "<"
165	    n: 24 of 25 mice
166	  expected:
167	  - quantity: mice above chance in first 100:0 session
168	    value: 24
169	    tolerance: 2.4
```

**Agent**

I've read the paper and found several problems: threshold p-values recorded as results, a wrong rationale about the binomial p, and a few made-up criterion parts. Applying the fixes now.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/findley-2021.yaml",
 "old_string": "    p<0.05 for 24 out of 25 mice, 75 ± 9.2% correct, mean ± sd)\n  statistics:\n  - test: binomial test, per mouse\n    p: 0.05\n    p_relation: \"<\"\n    n: 24 of 25 mice\n  expected:",
 "new_string": "    p<0.05 for 24 out of 25 mice, 75 ± 9.2% correct, mean ± sd)\n  expected:"
}
```

```
The file claims/findley-2021.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/findley-2021.yaml",
 "old_string": "    basis was able to perform above chance for eight out of nine mice ( Figure 6D ; p<0.01)\n  statistics:\n  - test: label permutation test\n    p: 0.01\n    p_relation: \"<\"\n    n: 9 mice, 80:20 trials\n  expected:",
 "new_string": "    basis was able to perform above chance for eight out of nine mice ( Figure 6D ; p<0.01)\n  expected:"
}
```

```
The file claims/findley-2021.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/findley-2021.yaml",
 "old_string": "    SD from the mean are excluded once, as the legend says. The tolerance",
 "new_string": "    SD from the mean are excluded once, as the legend says. Whether the reported mean and SD are\n    of the 301 latencies before exclusion (the distribution the 2 SD rule is applied to) or of the\n    287 kept is open; both are computed, and the claim holds under either. The tolerance"
}
```

```
The file claims/findley-2021.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/findley-2021.yaml",
 "old_string": "    the magnitude orders 100:0 > 80:20 > 60:40 and the trial-to-trial coefficient of variation of\n    the concentration within trials is above zero at the sampled points.",
 "new_string": "    the magnitude orders 100:0 > 80:20 > 60:40 and the concentration fluctuates within trials (the\n    within-trial SD of the 25 ms chunk means, as the Methods chunk the PID trials, is above zero at\n    the sampled points)."
}
```

```
The file claims/findley-2021.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/findley-2021.yaml",
 "old_string": "    them, from the 80:20 sessions with interleaved probe trials (code folder 80-20, conditions 1\n    and 3). The paper does not say whether trials are pooled across mice or whether the test is\n    one- or two-sided; the main reading pools all 0:0 trials and tests one-sided for above-chance\n    performance, which is the reading under which a p near 1 can arise; per-mouse tests are a\n    variant.",
 "new_string": "    them, from the 80:20 sessions with interleaved probe trials (code folder 80-20, conditions 1\n    and 3). The paper does not say whether trials are pooled across mice or whether the test is\n    one- or two-sided; the main reading pools all 0:0 trials and tests one-sided for above-chance\n    performance, as the Methods (Figure 2) say the binomial test was used for above-chance\n    performance; a two-sided test and per-mouse tests are variants. A p near 1 arises one-sided\n    when correct 0:0 trials fall below half, and two-sided when they are close to half."
}
```

```
The file claims/findley-2021.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/findley-2021.yaml",
 "old_string": "    across mice, using the mice with data in each pair. Reproduced when performance and\n    tortuosity show no pair different at p < 0.05,",
 "new_string": "    across mice, using the mice with data in each pair. Reproduced when performance and\n    tortuosity show neither stitch pair (stitch against sham, stitch against no stitch) different\n    at p < 0.05 (sham against no stitch is reported),"
}
```

```
The file claims/findley-2021.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/findley-2021.yaml",
 "old_string": "    initiation and falls afterward, and the mean sniff rate in the third of the arena nearest the\n    initiation port exceeds that in the third nearest the decision line in at least 8 of 11 mice.",
 "new_string": "    initiation and falls afterward, and in the grand-mean sniff-rate map (Figure 3G, n = 11) the\n    mean rate in the third of the arena nearest the initiation port exceeds that in the third\n    nearest the decision line. The one-second window and the division into thirds are choices the\n    paper does not make; the count of mice for which the map comparison holds is reported."
}
```

```
The file claims/findley-2021.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/findley-2021.yaml",
 "old_string": "    pixels per frame dropped. Sniff-aligned mean per mouse, then grand mean over 11 mice. The\n    shuffle pairs the sniff times of one trial with the kinematics of another trial of the same\n    mouse, 1000 times; the statistic compared is open,",
 "new_string": "    pixels per frame dropped. Sniff-aligned mean per mouse, then grand mean over 11 mice. The\n    paper says only that the 1000 shuffles are trial shuffles; pairing the sniff times of one\n    trial with the kinematics of another trial of the same mouse is the reading used. The\n    statistic compared is open,"
}
```

```
The file claims/findley-2021.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/findley-2021.yaml",
 "old_string": "    sniffs from the decision line to reward-port entry (Figure 5 supplement 2 legend). Reproduced\n    when,",
 "new_string": "    sniffs from the decision line to reward-port entry (Figure 5 supplement 2 legend). The paper\n    gives no test, count or direction for these two observations; the count of mice and the\n    signed-rank test below are choices it does not make. Reproduced when,"
}
```

```
The file claims/findley-2021.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/findley-2021.yaml",
 "old_string": "    sniffs. The coherence\n    estimator is not given; magnitude-squared coherence on the 400 ms window (32 samples) is used,\n    a standard choice.",
 "new_string": "    sniffs. The coherence\n    estimator is not given; magnitude-squared coherence on the 400 ms window (32 samples) is used,\n    a standard choice. The 4 to 15 Hz band and the 50 ms lag bound are choices the paper does not\n    make."
}
```

```
<tool_use_error>String to replace not found in file.
String:     sniffs. The coherence
    estimator is not given; magnitude-squared coherence on the 400 ms window (32 samples) is used,
    a standard choice.</tool_use_error>
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/findley-2021.yaml",
 "old_string": "    a standard choice. Reproduced when, for all three parameters, the grand-mean peak absolute",
 "new_string": "    a standard choice. The 4 to 15 Hz band and the 50 ms lag bound are choices the paper does not\n    make. Reproduced when, for all three parameters, the grand-mean peak absolute"
}
```

```
The file claims/findley-2021.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/findley-2021.yaml",
 "old_string": "    the same direction as at S = 16 by a two-sided Mann-Whitney test at p < 0.05 over motif\n    instances;",
 "new_string": "    the same direction as at S = 16 by a two-sided Mann-Whitney test at p < 0.05 over motif\n    instances (a test the paper does not give);"
}
```

```
The file claims/findley-2021.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/findley-2021.yaml",
 "old_string": "    Reproduced when, under one reading, the two-cluster split has a silhouette score above 0.25\n    and each group holds at least two motifs;",
 "new_string": "    Reproduced when, under one reading, the two-cluster split has a silhouette score above 0.25\n    and each group holds at least two motifs (both bounds are choices the paper does not make);"
}
```

```
The file claims/findley-2021.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/findley-2021.yaml",
 "old_string": "  criterion: The paper gives no number for \"common\". Per trial,",
 "new_string": "  criterion: The paper gives no number for \"common\" (the Discussion says switches \"occurred on\n    many trials\"), so the 25% bound is a choice it does not make. Per trial,"
}
```

```
The file claims/findley-2021.yaml has been updated successfully.
```

**Agent calls Read**

```json
{
 "file_path": "claims/findley-2021.yaml",
 "offset": 770,
 "limit": 40
}
```

```
770	  - about: approach motifs, phase, second motif
771	    test: permutation test
772	    p: 0.001
773	    p_relation: "<"
774	    n: 4 mice
775	  criterion: As the Methods (Figure 8) and the Figure 8 legend give it. Time, a peristimulus
776	    histogram of inhalation times around each motif onset; phase, a histogram of motif onsets in
777	    sniff phase (onset latency from the preceding inhalation over that sniff's duration), bins of
778	    12.5 ms in time; per mouse, then the mean over the 4 mice; modulation index (max - min)/(max +
779	    min) of the mean histogram, against 1000 trial-shuffled means. The window of the time
780	    histogram is open; plus and minus 200 ms, the window of the kinematic analyses, is used, and
781	    plus and minus 500 ms is a variant. The number of phase bins is open; 20 is used, a standard
782	    choice. Reproduced when every investigation motif has p < 0.01 in both coordinates and at most
783	    a third of approach motifs do in either; partially reproduced when most investigation motifs
784	    do. The legend's half-filled convention (left half for time) is the reverse of the Results'
785	    wording; the counts are judged without it.
786	  depends_on:
787	  - fig7a-two-motif-clusters
788	  - fig3bc-shorter-sniffs-in-trials
789	- id: fig8d-phase-consistent-across-mice
[... 20 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/findley-2021.yaml",
 "old_string": "    sniff phase (onset latency from the preceding inhalation over that sniff's duration), bins of\n    12.5 ms in time; per mouse, then the mean over the 4 mice; modulation index (max - min)/(max +\n    min) of the mean histogram, against 1000 trial-shuffled means. The window of the time\n    histogram is open; plus and minus 200 ms, the window of the kinematic analyses, is used, and\n    plus and minus 500 ms is a variant. The number of phase bins is open; 20 is used, a standard\n    choice. Reproduced when every investigation motif has p < 0.01 in both coordinates and at most\n    a third of approach motifs do in either; partially reproduced when most investigation motifs\n    do. The legend's half-filled convention (left half for time) is the reverse of the Results'\n    wording; the counts are judged without it.",
 "new_string": "    sniff phase (onset latency from the preceding inhalation over that sniff's duration); per\n    mouse, then the mean over the 4 mice; modulation index (max - min)/(max + min) of the mean\n    histogram, against 1000 trial-shuffled means. The legend gives a bin width of 12.5 ms (one\n    frame) for the Figure 8C histogram; it is used for the time histogram. The window of the time\n    histogram is open; plus and minus 200 ms, the window of the kinematic analyses, is used, and\n    plus and minus 500 ms is a variant. The number of phase bins is open; 20 is used, a standard\n    choice. The significance threshold is open: the Figure 8E legend gives p < 0.01, while the\n    Results count an approach motif at p = 0.015 as significant, so p < 0.01 and p < 0.05 are both\n    read. Reproduced when every investigation motif has p < 0.01 in both coordinates and, under one\n    threshold, no more than one approach motif is significant in time and no more than two in\n    phase; partially reproduced when every investigation motif is significant and more approach\n    motifs are. The legend's half-filled convention (left half for time) is the reverse of the\n    Results' wording; the counts are judged without it."
}
```

```
The file claims/findley-2021.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/findley-2021.yaml",
 "old_string": "    between every pair of the 4 mice (circular correlation above zero) and the investigation motifs\n    span mean phases both before and after the mean end of inhalation.",
 "new_string": "    between every pair of the 4 mice (circular correlation above zero, a bound the paper does not\n    give) and the motifs span mean phases both before and after the mean end of inhalation."
}
```

```
The file claims/findley-2021.yaml has been updated successfully.
```

**Agent calls Read**

```json
{
 "file_path": "claims/findley-2021.yaml",
 "offset": 855,
 "limit": 40
}
```

```
855	    p_relation: "<"
856	    n: 9 mice
857	  criterion: Longitudinal I.A.I. in 2.5 cm bins (Figure 10C legend) for correct and incorrect trials
858	    per mouse; the grand mean of per-mouse differences, against 1000 shuffles of correct and
859	    incorrect labels within each mouse (Methods, Figures 9 and 10). How significance is assigned to
860	    bins is open; the readings are (a) per bin, the real difference outside the 0.5 to 99.5
861	    percentile of its shuffles, and (b) per bin, outside the range of the 1000 shuffles. "Past the
862	    decision zone" is read as the bins beyond 10 cm. Reproduced when, under one reading, a bin in
863	    7.5 to 10 cm is significant with correct higher and a bin beyond 10 cm is significant with
864	    incorrect higher.
865	  depends_on:
866	  - fig9a-investigate-near-port
867	- id: fig10g-investigate-across-midline
868	  statement: Within the transition zone, correct trials have more investigation at and on the
869	    unchosen side of the midline, and incorrect trials more investigation laterally, downwind of
870	    the odor port (permutation test, p < 0.001).
871	  source: Results, Investigation and approach occupancy maps suggest a serial-sniff comparison
872	    strategy, paragraph 6; Figure 10G
873	  quote: Correct trials featured significantly increased investigation at and on the unchosen side
874	    of the midline relative to incorrect trials ( Figure 10G ; permutation test, p<0.001, n = 9
[... 20 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/findley-2021.yaml",
 "old_string": "    bins is open; the readings are (a) per bin, the real difference outside the 0.5 to 99.5\n    percentile of its shuffles, and (b) per bin, outside the range of the 1000 shuffles. \"Past the",
 "new_string": "    bins is open; with 1000 shuffles a p below 0.001 needs the real value beyond every shuffle, so\n    the readings are (a) per bin, the real difference outside the range of that bin's 1000\n    shuffled values, and (b) per bin, its absolute value above the largest absolute shuffled\n    difference over all bins (a global envelope). \"Past the"
}
```

```
The file claims/findley-2021.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/findley-2021.yaml",
 "old_string": "    midline or on the unchosen half is significant with correct higher and a lateral bin on the\n    chosen side (outer third) is significant with incorrect higher; partially reproduced when the\n    first holds only.",
 "new_string": "    midline or on the unchosen half is significant with correct higher and a lateral bin (outer\n    third) is significant with incorrect higher; partially reproduced when the first holds only.\n    The sentence does not say on which side the lateral excess lies; the chosen side is the main\n    reading, and either side is a variant."
}
```

```
The file claims/findley-2021.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
grep -n "^checks" claims/findley-2021.yaml; cat >> claims/findley-2021.yaml <<'EOF'
checks:
- date: 2026-12-08
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig2b-first-session-above-chance, removed the statistics entry; p < 0.05 is the threshold used to count mice above chance (24 of 25), a method and not a result; the count stays in expected.
  - fig6d-mouse-identity-decoded, removed the statistics entry for the same reason; p < 0.01 is the threshold used to count decoded mice (8 of 9).
  - fig1e-thermistor-latency, named as open whether the legend's mean and SD are of the 301 latencies before exclusion or the 287 kept; the legend gives them as the basis of the 2 SD rule.
  - fig1d-odor-gradients, replaced the self-contradictory "trial-to-trial coefficient of variation within trials" with the within-trial SD of the 25 ms chunk means the Methods use.
  - fig2c-omission-chance, corrected the reason for the one-sided reading; a p near 1 also arises two-sided when performance is near half. The one-sided reading now rests on the Methods (binomial test for above-chance performance), and two-sided is a variant.
  - fig2f-naris-occlusion, the absence part now covers the stitch pairs only; the paper says naris occlusion did not affect performance or tortuosity and says nothing of sham against no stitch.
  - fig3a-sniff-time-course, the spatial part is judged on the grand-mean map as Figure 3G shows it; the per-mouse 8 of 11 count went beyond the paper. Named the window and thirds as choices the paper does not make.
  - fig5a-kinematics-locked-to-sniff, named the construction of the trial shuffle as a reading; the paper says only "trial-shuffled".
  - fig5bc-cross-correlation-coherence, fig5s2-premature-initiation, fig6s2-robust-to-state-number, fig7a-two-motif-clusters, fig7cd-approach-switches-back, fig8d-phase-consistent-across-mice, marked the tests, counts and bounds that do not come from the paper as choices it does not make.
  - fig8e-motif-onsets-locked-to-sniff, replaced the invented rule "at most a third of approach motifs" with the paper's counts (one in time, two in phase); named the significance threshold as open (legend p < 0.01, Results count p = 0.015 as significant); attributed the 12.5 ms bin width to the Figure 8C legend, where it is given.
  - fig8d-phase-consistent-across-mice, the phase span is judged over the motifs, as the paper says "some motifs", not over investigation motifs alone.
  - fig10c-correct-more-investigation-transition-zone, replaced reading (a), a per-bin 0.5 to 99.5 percentile test that is weaker than the reported p < 0.001, with a global envelope reading; with 1000 shuffles p < 0.001 needs the real value beyond every shuffle. Inherited by fig10g, fig10hi and fig10s1.
  - fig10g-investigate-across-midline, the paper does not say on which side the lateral excess on incorrect trials lies; chosen side kept as the main reading, either side added as a variant.
  - Open, not settled from the text. Figure 2B is n = 26 in the legend and 25 in the text; the Methods say 100:0 training took 1 to 4 sessions to exceed 80% for all 26 mice, while the Results give 19 of 26 within four sessions. The Figure 8E legend and the Results give opposite half-filled conventions. The paper's code was not re-read in this check, so criteria that cite it (Figure 1E and Figure 2 scripts, ARHMM-code) were checked only for consistency with the Methods. The figures were not seen (no PDF).
EOF
python tools/claims_check.py claims/findley-2021.yaml paper/10.7554-elife.58523.txt 2>&1 | tail -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/The significance threshold is open: the Figure 8E legend gives/The significance threshold is open. The Figure 8E legend gives/' claims/findley-2021.yaml; grep -nE '^\s+[^#].*[^"]: ' claims/findley-2021.yaml | grep -vE '^\s*[0-9]+:\s+(- )?[a-z_]+: ' | head; python tools/claims_check.py claims/findley-2021.yaml paper/10.7554-elife.58523.txt 2>&1 | tail -5
```

Result: not kept, because it reads the paper's text.

**Agent**

I've checked and corrected `claims/findley-2021.yaml`, and it is ready for an attempt. Nothing was committed or pushed.

**Checker:** `claims/findley-2021.yaml: 41 claims, 41 quotes, 25 statistical values, 0 problems`. It reported 27 statistical values before my changes; two threshold entries were removed.

**Changes, by claim**
- **fig2b-first-session-above-chance, fig6d-mouse-identity-decoded:** removed the `statistics` entries. The p < 0.05 and p < 0.01 there are thresholds used to count mice (24 of 25, 8 of 9), not results. The counts stay under `expected`.
- **fig1e-thermistor-latency:** it is now named as open whether the reported mean and SD are from the 301 latencies before exclusion or the 287 kept.
- **fig1d-odor-gradients:** the criterion asked for a "trial-to-trial coefficient of variation within trials", which contradicts itself. It now uses the spread of the 25 ms chunk means within each trial, which is how the Methods cut up the odor-sensor (PID) recordings.
- **fig2c-omission-chance:** the file said only a one-sided test can give p near 1. That is wrong: a two-sided test gives p near 1 when performance is close to half. The one-sided reading now rests on the Methods ("above-chance performance"), and two-sided is a variant.
- **fig2f-naris-occlusion:** the "no effect" test now covers only the comparisons involving the stitch. The paper says nothing about sham against no stitch.
- **fig3a-sniff-time-course:** the spatial part is judged on the across-mouse mean map, as Figure 3G shows it. The per-mouse "8 of 11" rule went beyond the paper.
- **fig8e-motif-onsets-locked-to-sniff:** replaced the made-up "at most a third of approach motifs" with the paper's counts (one approach motif in time, two in phase). The significance threshold is now open: the legend gives p < 0.01, but the Results count p = 0.015 as significant. The 12.5 ms bin width is now credited to the Figure 8C legend, where it is given.
- **fig8d-phase-consistent-across-mice:** the phase spread is judged over all motifs, as the paper says "some motifs", not over investigation motifs only.
- **fig10c-correct-more-investigation-transition-zone:** reading (a), a per-bin 0.5 to 99.5 percentile test, was weaker than the reported p < 0.001. It is replaced with a reading that compares each bin with the largest shuffled difference over all bins. fig10g, fig10hi and fig10s1 inherit this.
- **fig10g-investigate-across-midline:** the paper does not say on which side the extra lateral investigation on incorrect trials lies. The chosen side stays the main reading, and either side is a variant.
- **fig5a-kinematics-locked-to-sniff:** how the trial shuffle is built is now named as a reading; the paper says only "trial-shuffled".
- **fig5bc, fig5s2, fig6s2, fig7a, fig7cd, fig8d:** tests, counts and bounds the paper does not give are now labelled as choices.

**Still open (recorded in the check entry)**
- Figure 2B gives n = 26 in the legend and 25 in the text.
- The Methods say all 26 mice passed 80% within 1 to 4 sessions, while the Results say 19 of 26 did within four.
- The Figure 8E legend and the Results use opposite conventions for the half-filled symbols.
- I did not re-read the paper's code. Criteria that cite it were checked only against the Methods.
- There is no PDF, so I did not see the figures.

Every main finding has a claim, and every claim comes from this paper.

## End of run

37 turns, 3 minutes, $1.77 at API prices, result: success.
