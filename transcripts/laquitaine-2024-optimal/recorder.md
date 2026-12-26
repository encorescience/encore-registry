# laquitaine-2024-optimal · recorder · run 51943123230

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; python tools/readme_row.py laquitaine-2024-optimal; ls transcripts/laquitaine-2024-optimal summaries | tail -n 40; wc -c attempts/laquitaine-2024-optimal-01.yaml claims/laquitaine-2024-optimal.yaml transcripts/laquitaine-2024-optimal/*report.md
```

**Agent calls Bash**

```bash
grep -n -B8 -A25 "26363740" targets/dandisets.json | head -n 120; cat claims/laquitaine-2024-optimal.yaml
```

```
<persisted-output>
Output too large (37.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/17cdbe90-040f-4782-8dfb-b5566ac84f01/tool-results/bo4srodjy.txt

Preview (first 2KB):
=== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 14 more lines not kept]
```

```
<persisted-output>
Output too large (69.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/17cdbe90-040f-4782-8dfb-b5566ac84f01/tool-results/bi5v8uwu2.txt

Preview (first 2KB):
# Claims for Laquitaine et al. (2024), Nat Commun, "Optimal level of human intracranial theta
# activity for behavioral switching in the subthalamo-medio-prefrontal circuit", whose data are
# in figshare 26363740.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC11380695), in
# paper/10.1038-s41467-024-52290-w.txt, with its Methods and figure legends. That file has no
# supplement. The Supplementary Information (MOESM1, Figs. S1 to S17 and Tables S1 to S3), the
# Peer Review File (MOESM2) and the images of Figures 1 to 4 were fetched during this run from
# Europe PMC (PMC11380695, supplementaryFiles) and read; they are not under paper/. Every quote
# is from the main text. Where a claim or a method uses the supplement or the review file, it
# says so. Values "read by eye" come from the figure images. The Reporting Summary (MOESM3) gave
# no extractable text and was not read.
#
# Code read. None. "The custom codes used to generate the figures and statistics are available
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/laquitaine-2024-optimal-01.yaml"
}
```

```
1	schema_version: 3
2	id: laquitaine-2024-optimal-01
3	datasets:
4	- archive: figshare
5	  id: '26363740'
6	  version: '1'
7	  doi: 10.6084/m9.figshare.26363740.v1
8	  relation: primary
9	paper: doi:10.1038/s41467-024-52290-w
10	date: 2026-12-26
11	entry: laquitaine-2024-optimal
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1660 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/laquitaine-2024-optimal/*report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (42.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/17cdbe90-040f-4782-8dfb-b5566ac84f01/tool-results/bchxbjup0.txt

Preview (first 2KB):
=== transcripts/laquitaine-2024-optimal/author-report.md
# Attempt `laquitaine-2024-optimal-01`

I tested 31 of the 53 claims: 23 are reproduced, 5 partially reproduced and 3 not reproduced. The other 22 are blocked because the data they need are not in the deposit. The entry is locked, passes its checks with 0 errors, runs in 499 s, and the handover package is built. Nothing is committed.

## 1. Outcome per claim

An asterisk marks an outcome that rests on an assumption.

| Claims | Outcome |
|---|---|
| `fig1b-interaction-rt`, `fig1b-switch-cost-rt`, `fig1b-error-rt`, `fig1b-switch-cost-errors`, `fig1b-healthy-controls`, `tables3-each-patient`, `figs8bc-switch-cost-anticipation` | Reproduced |
| `fig3a-stn-theta-rule`, `fig2a-dmpfc-highgamma-rule`, `fig3a-stn-highgamma-rule`, `fig2a-dmpfc-beta-response` | Reproduced |
| `fig2c-dmpfc-theta-error-higher`, `fig2e-dmpfc-highgamma-error-higher`, `fig3c-stn-theta-error-higher`, `fig3e-stn-highgamma-no-accuracy-effect` | Reproduced |
| `fig2c-dmpfc-theta-peak-timing`\*, `fig2e-dmpfc-highgamma-peak-timing`\*, `fig2ce-gamma-follows-theta`\*, `fig3c-stn-theta-peak-timing`\* | Reproduced |
| `fig4b-starting-point-best`, `fig4c-starting-point-lower`, `figs13-healthy-starting-point`, `figs14-s15-posterior-predictive` | Reproduced |
[... 6 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/17cdbe90-040f-4782-8dfb-b5566ac84f01/tool-results/bo4srodjy.txt"
}
```

```
1	=== docs/pilot-notes/adams-2017-01.md
2	# adams-2017, Adams et al. 2017
3	
4	Three claims reproduced on the dataset and seven not reproduced; the four
5	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
6	`with_inputs`) are counted apart, with one reproduced and three not
7	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
8	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
9	`table3-analysis-subset`, that a PD participant with an empty Impact field
10	counts as Mild, and `individual-features-unreliable` and
11	`under-400-words-sufficient`, on the readings and cleaning used where the
12	criterion fixes only the evaluation scheme. The first verification round
13	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
14	the record had not reproduced; the author took it. The second round agreed
15	with all 15, and nothing was proposed after it, so there was no third round.
16	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
17	detection of early Parkinson's Disease using multiple characteristics of
18	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
19	time and latency features from keystrokes that 217 people with and without
20	PD logged at home with the Tappy app, passes them through LDA and an
[... 541 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/17cdbe90-040f-4782-8dfb-b5566ac84f01/tool-results/bchxbjup0.txt"
}
```

```
1	=== transcripts/laquitaine-2024-optimal/author-report.md
2	# Attempt `laquitaine-2024-optimal-01`
3	
4	I tested 31 of the 53 claims: 23 are reproduced, 5 partially reproduced and 3 not reproduced. The other 22 are blocked because the data they need are not in the deposit. The entry is locked, passes its checks with 0 errors, runs in 499 s, and the handover package is built. Nothing is committed.
5	
6	## 1. Outcome per claim
7	
8	An asterisk marks an outcome that rests on an assumption.
9	
10	| Claims | Outcome |
11	|---|---|
12	| `fig1b-interaction-rt`, `fig1b-switch-cost-rt`, `fig1b-error-rt`, `fig1b-switch-cost-errors`, `fig1b-healthy-controls`, `tables3-each-patient`, `figs8bc-switch-cost-anticipation` | Reproduced |
13	| `fig3a-stn-theta-rule`, `fig2a-dmpfc-highgamma-rule`, `fig3a-stn-highgamma-rule`, `fig2a-dmpfc-beta-response` | Reproduced |
14	| `fig2c-dmpfc-theta-error-higher`, `fig2e-dmpfc-highgamma-error-higher`, `fig3c-stn-theta-error-higher`, `fig3e-stn-highgamma-no-accuracy-effect` | Reproduced |
15	| `fig2c-dmpfc-theta-peak-timing`\*, `fig2e-dmpfc-highgamma-peak-timing`\*, `fig2ce-gamma-follows-theta`\*, `fig3c-stn-theta-peak-timing`\* | Reproduced |
16	| `fig4b-starting-point-best`, `fig4c-starting-point-lower`, `figs13-healthy-starting-point`, `figs14-s15-posterior-predictive` | Reproduced |
17	| `fig2a-3a-response-locked`\*, `figs7-theta-peak-dmpfc-before-stn`\*, `fig4g-stn-theta-model`, `fig4f-dmpfc-theta-z-negative`\*, `fig4h-stn-theta-z-negative`\* | Partially reproduced |
18	| `fig2a-dmpfc-theta-rule` (smallest corrected p = 0.118), `figs7-theta-onset-dmpfc-before-stn`, `fig4e-dmpfc-theta-model`\* | Not reproduced |
19	| `fig2b-dmpfc-responsive-counts`, `figs4a-*` (3), `figs4b-stn-coupling-absent`, `figs5b-stn-highgamma-laterality`, `figs6-stn-theta-ipsilateral`, `figs8a-dmpfc-beta-anticipation`, `figs9-s10-*` (2), `figs11-baseline-no-effect`, `fig2d-*` (2), `fig3d-*` (2), `fig2f-*` (2), `figs12a-dmpfc-beta-hit`, `figs16-pre-rule-theta`, `figs
[... 436 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/17cdbe90-040f-4782-8dfb-b5566ac84f01/tool-results/bi5v8uwu2.txt"
}
```

```
1	# Claims for Laquitaine et al. (2024), Nat Commun, "Optimal level of human intracranial theta
2	# activity for behavioral switching in the subthalamo-medio-prefrontal circuit", whose data are
3	# in figshare 26363740.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-26, protocol as stated in docs/protocol.md.
6	#
7	# Text read. The version of record from PubMed Central (PMC11380695), in
8	# paper/10.1038-s41467-024-52290-w.txt, with its Methods and figure legends. That file has no
9	# supplement. The Supplementary Information (MOESM1, Figs. S1 to S17 and Tables S1 to S3), the
10	# Peer Review File (MOESM2) and the images of Figures 1 to 4 were fetched during this run from
11	# Europe PMC (PMC11380695, supplementaryFiles) and read; they are not under paper/. Every quote
12	# is from the main text. Where a claim or a method uses the supplement or the review file, it
13	# says so. Values "read by eye" come from the figure images. The Reporting Summary (MOESM3) gave
14	# no extractable text and was not read.
15	#
16	# Code read. None. "The custom codes used to generate the figures and statistics are available
17	# from the lead contact (JB) upon request" (Code availability).
18	#
19	# Dataset. Its title and archive entry only. The names of the first three files, two time-
20	# frequency tables for the STN and one for the dmPFC, were seen by accident in
[... 1051 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1679,$p' attempts/laquitaine-2024-optimal-01.yaml; grep -n -i -B12 -A20 "laquitaine\|26363740" targets/dandisets.json | head -n 80; grep -rn -i "26363740" targets | cut -c1-400 | head; ls summaries | tail -n 3; f=$(ls -t summaries/*.md | head -n 2); cat $f; cat docs/pilot-notes/knierim-2000-02.md | head -n 5
```

```
text below it states what supports each course.
targets/figshare.json:1189:   "id": "26363740",
targets/figshare.json:1191:   "url": "https://springernature.figshare.com/articles/dataset/Optimal_level_of_human_intracranial_theta_activity_for_behavioral_switching_in_the_subthalamo-medio-prefrontal_circuit/26363740",
targets/figshare.json:1192:   "doi": "10.6084/m9.figshare.26363740.v1",
zhu-2023-02.md
zhuang-2025-01.md
zynudheen-2026-01.md
The behavioural findings held up in this data, the population state shift held for hard boundaries only, and the neuron-level findings could not be tested. Hard boundaries lowered temporal order accuracy, slowed responses and lowered confidence, and scene recognition did not differ by boundary type. The population state moved further after hard boundaries than before them, but after soft boundaries it was no larger than before. Boundary and event cells could not be tested because the Methods do not give a procedure that reproduces the paper's counts (1 unit found here against 42). Links to memory and reinstatement could not be tested because test trials cannot be matched to their clips, and theta phase needs field potentials the dataset lacks.
Most of the paper's findings on how honeybee mushroom body output neurons combine light and odour hold up in this data, but the sizes of the response classes do not. The recordings give 31 bimodal neurons of 140 against the paper's 15 to 18, most likely because the paper gives neither its kernel width nor its exact response test. Enhancement and suppression of compound responses, up and down modulation of unimodal neurons, and faster light than odour responses held, though light setting the compound latency in bimodal neurons held under few readings. More tonic activity with odours was not seen. The circuit model, simulated from the printed equations, behaved as described.
# 001754 again, on the fixed draft (2026-10-15)

The first repeat attempt, under the rules added for it (docs/agents/auth
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/laquitaine-2024-optimal-01.md <<'EOF'
# laquitaine-2024-optimal, Laquitaine et al. 2024

Twenty-three claims reproduced on the dataset, five partially, three not
reproduced and 22 blocked, all 22 for missing data. Nine outcomes rest on an
assumption: the four response-locked peak timing claims, on the interval
searched for the peak; `figs7-theta-peak-dmpfc-before-stn`, on the windows the
Methods print; `fig2a-3a-response-locked`, on taking clusters from the
time-frequency map; and `fig4e-dmpfc-theta-model`, `fig4f-dmpfc-theta-z-negative`
and `fig4h-stn-theta-z-negative`, on the normalization, link and group-level
parameters of the neural models. The first verification round agreed with 52 of
the 53 outcomes and gave `fig4e-dmpfc-theta-model` as partially reproduced where
the record had not reproduced; the author kept the outcome, as the reading
closest to the Methods fails the first part of the criterion under all five
seeds. The second round agreed with all 53, and nothing was proposed after it,
so there was no third round. It pins version 1, the only version. The paper,
Laquitaine et al., "Optimal level of human intracranial theta activity for
behavioral switching in the subthalamo-medio-prefrontal circuit" (Nat Commun),
records the subthalamic nucleus (STN) of four OCD patients and the dorsomedial
prefrontal cortex (dmPFC) of three epileptic patients during a rule-switching
task, with ten healthy controls for behavior, and reports that theta and
high-gamma power rise on switches, that theta is higher and peaks later on
failed switches, that hit rate falls as theta rises, and that switch costs are a
shift of the starting point of a drift diffusion model that follows
single-trial theta. The claims were written from the version of record, its
supplement and its peer review file; the code is available only on request. The
behavioral claims reproduce, often with the printed values (switch cost 98.7 ms,
t(6) = 9.14), as do the STN theta and the dmPFC and STN high-gamma increases at
rule onset and the higher theta on failed switches in both regions. The paper
shuffles trial labels, and the deposit has only T-values, so the cluster tests
flip the sign of whole contact-pairs. `fig2a-dmpfc-theta-rule` then has no
significant cluster (smallest corrected p 0.118 under the claim's seed), a
result the record calls not firm: under a simulated label-shuffle null one
reading of four passes, at p = 0.032. The four timing claims give the printed
values almost exactly when the search ends with the paper's own error against
hit cluster, and fail over -1.5 to 1 s. No reading gives an earlier theta onset
in the dmPFC than in the STN, and the earlier peak holds only with some search
windows. The starting point model has the lowest DIC of the four one-parameter
models in patients and controls, with z 0.223 on switch and 0.442 on non-switch
trials. Of the neural models, high-gamma beats theta in the dmPFC under the main
reading, while the eight readings split into four reproduced, two partial and
two not; in the STN theta beats high-gamma but both combined models are lower
still. Theta coupling to high-gamma, the relation of theta and high-gamma to hit
rate, laterality, the mixed models, pre-rule theta and the anterior insula are
blocked. HDDM was not installed, and its likelihood and default priors were
rewritten with another sampler. Round 1 found that the cluster null, the peak
interval, the split of the `fig4e-dmpfc-theta-model` readings, two broadband
clusters behind the response-locked result and the mismatch with the deposited
neural fits bore on conclusions; in reply the simulated null and variants were
added and the dependences stated. Round 2 found that the record quoted drift
diffusion numbers from another run, as chains took another path on another
processor; the sampler was rewritten to avoid this and the models run again after
the review, which changed no outcome. It also found that the convergence
statement was wrong again and that `fig2c-dmpfc-theta-peak-timing` depends more
on the interval than the record said, and both were corrected. The notebook ran
in 499 s at first, about 12.5 minutes after round 1 and about 9 minutes at the
end. The author's download of the supplement failed in the first run and again in
the first revision, so the criteria that rest on it were taken from the claims
file, and early notebook runs hit two code errors, both fixed.

The columns headed `nswe` in the eight files of theta and high-gamma time
courses, which read as non-switch error, hold incorrect switch trials (critical):
their response-locked peaks are 171.6 ± 51.2 ms (STN theta) and 90.0 ± 39.6 ms
(dmPFC high-gamma), the values the paper prints for incorrect switches (172 ± 51
and 90 ± 40). The match is an inference from two of the files, and the other six
carry the same header. The deposit has no single-trial power by contact-pair, no
side of the response, no session labels, no beta power, no pre-rule power and
nothing from the anterior insula, which blocks the 22 claims (major). The STN T
maps hold 18 contact-pairs from 3 patients where the paper has 24 from 4 (major).
The dmPFC time courses do not match the dmPFC T maps: only 1 of 14 theta and 1 of
9 high-gamma courses follow a map contact-pair with r above 0.98, against 6 of 8
for STN high-gamma and 4 of 8 for STN theta, so the maps may not be the data
behind the paper's figures (major). The theta power in the per-trial files is
centred over all trials of a patient, not normalized per patient and trial type
as the Methods state, with an SD of 1.00 in the epileptic patients and 0.76 to
0.97 in the OCD patients (major). The STN per-trial file has 828 trials of ocd-3
where the behavior file has 957, and there is no README, with columns such as
BBG (a noise regressor) and presstemporL (the response time limit) not defined
(both minor). The deposited DIC values of the behavioral models fit all 17
subjects better than the 7 patients the paper names (-4177 deposited for z,
against a refit of -4092 with the 10 controls and -1814 without). The deposited
neural fits have a negative drift rate (-4.07 in the dmPFC and -7.72 in the STN)
where a refit has 2.37 and 2.73. In the paper, the difference of STN theta peaks
is printed as -219 ± 39 ms where the printed means give -248 ms, and t(6) = 8.09
is printed with p = 1.09e-4 where it has p = 1.91e-4. Six questions are put to
the paper's authors: over what interval the peaks were searched, how the theta
onset of Figure S7 was found, which statistic and domain the cluster test used,
which settings the neural models had, which subjects were in the model of
Figures 4b and 4c, and how responses were coded in the neural models. One
question went to a reader in `questions/laquitaine-2024-optimal.yaml`, whether
the beta window of `figs8a-dmpfc-beta-anticipation` is relative to the rule and
not to the response; the claim is blocked either way.

The author's points on the protocol: it blocks claims that depend on a blocked
one, while the claims file puts a deposited selection first, and the dependents
of `fig2b-dmpfc-responsive-counts` were tested on that selection; it does not say
when a substitute test is acceptable for a criterion whose data the deposit only
summarizes, and sign flips across contact-pairs replaced the trial shuffling; it
does not say whether a reading may be chosen because it matches the printed
numbers, which was done for the peak interval and disclosed; `not_runnable` does
not mention rewriting a method whose software cannot be installed, and HDDM was
judged not to install, without trying, and rewritten; many criteria rest on a
supplement that is not under `paper/`; no rule covers using a column against its
label, and the `nswe` columns were used as switch errors with the identification
in its own cell; and exploration comes before the final choice of readings, so
the main reading of the neural models was chosen after exploratory fits, which
the record says.
EOF
cat > summaries/laquitaine-2024-optimal-01.md <<'EOF'
The behavioral costs of switching rules held up in this data, as did their account as a lower starting point of evidence accumulation. Theta was stronger and peaked later on failed switches in both regions, though the timing depends on a search interval the paper does not state. Switching raised subthalamic theta, but the prefrontal theta increase at rule onset was not significant, possibly because the paper's test needs single trials that are not deposited. Higher theta went with a lower starting point on switches, but theta alone was not the best neural model in either region, most likely because the model settings are not fully described. Whether hit rate falls as theta rises could not be tested without single-trial power per contact.
EOF
wc -w summaries/laquitaine-2024-optimal-01.md; awk 'length>84' docs/pilot-notes/laquitaine-2024-optimal-01.md
grep -n -i "rather\|—\|\*\*" docs/pilot-notes/laquitaine-2024-optimal-01.md summaries/laquitaine-2024-optimal-01.md
sed -n 1180,1215p targets/figshare.json | cut -c1-300; ls attempts | grep laquitaine; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/, most likely because the model settings are not fully described/, most likely because its settings are not fully described/; s/ on failed switches in both regions, though the timing depends on/ on failed switches in both regions, though timing depends on/; s/^The behavioral costs of switching rules held up in this data, as did their account as/The costs of switching rules held up in this data, as did their account as/; s/could not be tested without single-trial power per contact/could not be tested without single-trial power/' summaries/laquitaine-2024-optimal-01.md
sed -i 's/the paper.s test needs single trials that are not deposited/the paper'"'"'s test needs undeposited single trials/' summaries/laquitaine-2024-optimal-01.md
wc -w summaries/laquitaine-2024-optimal-01.md; cat summaries/laquitaine-2024-optimal-01.md docs/pilot-notes/laquitaine-2024-optimal-01.md | tail -n +1 | head -n 3; grep -A60 '"id": "26363740"' targets/figshare.json | grep -m1 catalystneuro; git diff --stat; grep -n -m2 "^paper" attempts/laquitaine-2024-01.yaml
```

```
115 summaries/laquitaine-2024-optimal-01.md
The costs of switching rules held up in this data, as did their account as a lower starting point of evidence accumulation. Theta was stronger and peaked later on failed switches in both regions, though timing depends on a search interval the paper does not state. Switching raised subthalamic theta, but the prefrontal theta increase at rule onset was not significant, possibly because the paper's test needs undeposited single trials. Higher theta went with a lower starting point on switches, but theta alone was not the best neural model in either region, most likely because its settings are not fully described. Whether hit rate falls as theta rises could not be tested without single-trial power.
# laquitaine-2024-optimal, Laquitaine et al. 2024

9:paper: doi:10.1101/2024.12.04.626805
```

**Agent calls Bash**

```bash
python3 -c "
import json
def w(o):
    if isinstance(o,dict):
        if str(o.get('id'))=='26363740': print({k:v for k,v in o.items() if k=='catalystneuro'})
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(json.load(open('targets/figshare.json')))"; cat docs/pilot-notes/laquitaine-2024-optimal-01.md
```

```
{'catalystneuro': []}
# laquitaine-2024-optimal, Laquitaine et al. 2024

Twenty-three claims reproduced on the dataset, five partially, three not
reproduced and 22 blocked, all 22 for missing data. Nine outcomes rest on an
assumption: the four response-locked peak timing claims, on the interval
searched for the peak; `figs7-theta-peak-dmpfc-before-stn`, on the windows the
Methods print; `fig2a-3a-response-locked`, on taking clusters from the
time-frequency map; and `fig4e-dmpfc-theta-model`, `fig4f-dmpfc-theta-z-negative`
and `fig4h-stn-theta-z-negative`, on the normalization, link and group-level
parameters of the neural models. The first verification round agreed with 52 of
the 53 outcomes and gave `fig4e-dmpfc-theta-model` as partially reproduced where
the record had not reproduced; the author kept the outcome, as the reading
closest to the Methods fails the first part of the criterion under all five
seeds. The second round agreed with all 53, and nothing was proposed after it,
so there was no third round. It pins version 1, the only version. The paper,
Laquitaine et al., "Optimal level of human intracranial theta activity for
behavioral switching in the subthalamo-medio-prefrontal circuit" (Nat Commun),
records the subthalamic nucleus (STN) of four OCD patients and the dorsomedial
prefrontal cortex (dmPFC) of three epileptic patients during a rule-switching
[... 87 more lines not kept]
```

**Agent**

One sentence in the notes said more than the record does: under one reading the dmPFC onset is earlier, just not significantly. I'm fixing that now.

**Agent calls Bash**

```bash
python3 - <<'E'
p='docs/pilot-notes/laquitaine-2024-optimal-01.md'
s=open(p).read()
a="""No reading gives an earlier theta onset
in the dmPFC than in the STN, and the earlier peak holds only with some search
windows."""
assert a in s
s=s.replace(a,"""No reading gives a significantly
earlier theta onset in the dmPFC than in the STN, and the earlier peak holds only
with some search windows.""")
open(p,'w').write(s)
E
grep -n -A3 "No reading gives" docs/pilot-notes/laquitaine-2024-optimal-01.md; git status --short docs summaries
```

```
35:hit cluster, and fail over -1.5 to 1 s. No reading gives a significantly
36-earlier theta onset in the dmPFC than in the STN, and the earlier peak holds only
37-with some search windows. The starting point model has the lowest DIC of the four one-parameter
38-models in patients and controls, with z 0.223 on switch and 0.442 on non-switch
?? docs/pilot-notes/laquitaine-2024-optimal-01.md
?? summaries/laquitaine-2024-optimal-01.md
```

**Agent calls Bash**

```bash
python3 - <<'E'
import textwrap
p='docs/pilot-notes/laquitaine-2024-optimal-01.md'
ps=open(p).read().strip().split('\n\n')
open(p,'w').write('\n\n'.join([ps[0]]+[textwrap.fill(' '.join(x.split()),80,break_on_hyphens=False,break_long_words=False) for x in ps[1:]])+'\n')
E
awk 'length>90' docs/pilot-notes/laquitaine-2024-optimal-01.md; wc docs/pilot-notes/laquitaine-2024-optimal-01.md
```

```
108 1324 7969 docs/pilot-notes/laquitaine-2024-optimal-01.md
```

**Agent**

I wrote both files and changed nothing else; nothing is committed.

- **Conversion field:** this dataset has no entry in `targets/dandisets.json`. It is listed in `targets/figshare.json`, where `catalystneuro` is empty, so the notes do not have the CatalystNeuro sentence.
- **Length:** the summary is 115 words in five sentences.

## `docs/pilot-notes/laquitaine-2024-optimal-01.md`

# laquitaine-2024-optimal, Laquitaine et al. 2024

Twenty-three claims reproduced on the dataset, five partially, three not reproduced and 22 blocked, all 22 for missing data. Nine outcomes rest on an assumption: the four response-locked peak timing claims, on the interval searched for the peak; `figs7-theta-peak-dmpfc-before-stn`, on the windows the Methods print; `fig2a-3a-response-locked`, on taking clusters from the time-frequency map; and `fig4e-dmpfc-theta-model`, `fig4f-dmpfc-theta-z-negative` and `fig4h-stn-theta-z-negative`, on the normalization, link and group-level parameters of the neural models. The first verification round agreed with 52 of the 53 outcomes and gave `fig4e-dmpfc-theta-model` as partially reproduced where the record had not reproduced; the author kept the outcome, as the reading closest to the Methods fails the first part of the criterion under all five seeds. The second round agreed with all 53, and nothing was proposed after it, so there was no third round. It pins version 1, the only version. The paper, Laquitaine et al., "Optimal level of human intracranial theta activity for behavioral switching in the subthalamo-medio-prefrontal circuit" (Nat Commun), records the subthalamic nucleus (STN) of four OCD patients and the dorsomedial prefrontal cortex (dmPFC) of three epileptic patients during a rule-switching task, with ten healthy controls for behavior, and reports that theta and high-gamma power rise on switches, that theta is higher and peaks later on failed switches, that hit rate falls as theta rises, and that switch costs are a shift of the starting point of a drift diffusion model that follows single-trial theta. The claims were written from the version of record, its supplement and its peer review file; the code is available only on request. The behavioral claims reproduce, often with the printed values (switch cost 98.7 ms, t(6) = 9.14), as do the STN theta and the dmPFC and STN high-gamma increases at rule onset and the higher theta on failed switches in both regions. The paper shuffles trial labels, and the deposit has only T-values, so the cluster tests flip the sign of whole contact-pairs. `fig2a-dmpfc-theta-rule` then has no significant cluster (smallest corrected p 0.118 under the claim's seed), a result the record calls not firm: under a simulated label-shuffle null one reading of four passes, at p = 0.032. The four timing claims give the printed values almost exactly when the search ends with the paper's own error against hit cluster, and fail over -1.5 to 1 s. No reading gives a significantly earlier theta onset in the dmPFC than in the STN, and the earlier peak holds only with some search windows. The starting point model has the lowest DIC of the four one-parameter models in patients and controls, with z 0.223 on switch and 0.442 on non-switch trials. Of the neural models, high-gamma beats theta in the dmPFC under the main reading, while the eight readings split into four reproduced, two partial and two not; in the STN theta beats high-gamma but both combined models are lower still. Theta coupling to high-gamma, the relation of theta and high-gamma to hit rate, laterality, the mixed models, pre-rule theta and the anterior insula are blocked. HDDM was not installed, and its likelihood and default priors were rewritten with another sampler. Round 1 found that the cluster null, the peak interval, the split of the `fig4e-dmpfc-theta-model` readings, two broadband clusters behind the response-locked result and the mismatch with the deposited neural fits bore on conclusions; in reply the simulated null and variants were added and the dependences stated. Round 2 found that the record quoted drift diffusion numbers from another run, as chains took another path on another processor; the sampler was rewritten to avoid this and the models run again after the review, which changed no outcome. It also found that the convergence statement was wrong again and that `fig2c-dmpfc-theta-peak-timing` depends more on the interval than the record said, and both were corrected. The notebook ran in 499 s at first, about 12.5 minutes after round 1 and about 9 minutes at the end. The author's download of the supplement failed in the first run and again in the first revision, so the criteria that rest on it were taken from the claims file, and early notebook runs hit two code errors, both fixed.

The columns headed `nswe` in the eight files of theta and high-gamma time courses, which read as non-switch error, hold incorrect switch trials (critical): their response-locked peaks are 171.6 ± 51.2 ms (STN theta) and 90.0 ± 39.6 ms (dmPFC high-gamma), the values the paper prints for incorrect switches (172 ± 51 and 90 ± 40). The match is an inference from two of the files, and the other six carry the same header. The deposit has no single-trial power by contact-pair, no side of the response, no session labels, no beta power, no pre-rule power and nothing from the anterior insula, which blocks the 22 claims (major). The STN T maps hold 18 contact-pairs from 3 patients where the paper has 24 from 4 (major). The dmPFC time courses do not match the dmPFC T maps: only 1 of 14 theta and 1 of 9 high-gamma courses follow a map contact-pair with r above 0.98, against 6 of 8 for STN high-gamma and 4 of 8 for STN theta, so the maps may not be the data behind the paper's figures (major). The theta power in the per-trial files is centred over all trials of a patient, not normalized per patient and trial type as the Methods state, with an SD of 1.00 in the epileptic patients and 0.76 to 0.97 in the OCD patients (major). The STN per-trial file has 828 trials of ocd-3 where the behavior file has 957, and there is no README, with columns such as BBG (a noise regressor) and presstemporL (the response time limit) not defined (both minor). The deposited DIC values of the behavioral models fit all 17 subjects better than the 7 patients the paper names (-4177 deposited for z, against a refit of -4092 with the 10 controls and -1814 without). The deposited neural fits have a negative drift rate (-4.07 in the dmPFC and -7.72 in the STN) where a refit has 2.37 and 2.73. In the paper, the difference of STN theta peaks is printed as -219 ± 39 ms where the printed means give -248 ms, and t(6) = 8.09 is printed with p = 1.09e-4 where it has p = 1.91e-4. Six questions are put to the paper's authors: over what interval the peaks were searched, how the theta onset of Figure S7 was found, which statistic and domain the cluster test used, which settings the neural models had, which subjects were in the model of Figures 4b and 4c, and how responses were coded in the neural models. One question went to a reader in `questions/laquitaine-2024-optimal.yaml`, whether the beta window of `figs8a-dmpfc-beta-anticipation` is relative to the rule and not to the response; the claim is blocked either way.

The author's points on the protocol: it blocks claims that depend on a blocked one, while the claims file puts a deposited selection first, and the dependents of `fig2b-dmpfc-responsive-counts` were tested on that selection; it does not say when a substitute test is acceptable for a criterion whose data the deposit only summarizes, and sign flips across contact-pairs replaced the trial shuffling; it does not say whether a reading may be chosen because it matches the printed numbers, which was done for the peak interval and disclosed; `not_runnable` does not mention rewriting a method whose software cannot be installed, and HDDM was judged not to install, without trying, and rewritten; many criteria rest on a supplement that is not under `paper/`; no rule covers using a column against its label, and the `nswe` columns were used as switch errors with the identification in its own cell; and exploration comes before the final choice of readings, so the main reading of the neural models was chosen after exploratory fits, which the record says.

## `summaries/laquitaine-2024-optimal-01.md`

The costs of switching rules held up in this data, as did their account as a lower starting point of evidence accumulation. Theta was stronger and peaked later on failed switches in both regions, though timing depends on a search interval the paper does not state. Switching raised subthalamic theta, but the prefrontal theta increase at rule onset was not significant, possibly because the paper's test needs undeposited single trials. Higher theta went with a lower starting point on switches, but theta alone was not the best neural model in either region, most likely because its settings are not fully described. Whether hit rate falls as theta rises could not be tested without single-trial power.

## End of run

14 turns, 2 minutes, $1.45 at API prices, result: success.
