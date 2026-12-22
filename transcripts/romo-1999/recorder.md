# romo-1999 · recorder · run 51019366193

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; cat docs/pilot-notes/knierim-2000-02.md; python tools/readme_row.py romo-1999; ls -la transcripts/romo-1999 summaries | head -60; grep -n -B5 -A25 'pfc-4' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat attempts/romo-1999-01.yaml
```

```
<persisted-output>
Output too large (42.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7427c78f-c347-453c-8a39-411725902f01/tool-results/bgx9l44xt.txt

Preview (first 2KB):
== docs/pilot-notes/adams-2017-01.md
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

**Agent calls Bash**

```bash
cat claims/romo-1999.yaml
```

```
<persisted-output>
Output too large (47.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7427c78f-c347-453c-8a39-411725902f01/tool-results/bw2aehw9u.txt

Preview (first 2KB):
schema_version: 3
id: romo-1999-01
datasets:
- archive: crcns
  id: pfc-4
  version: unversioned
  doi: 10.6080/K0V40S4D
  relation: primary
missing_datasets:
- archive: mendeley
  id: 9zd4yhkgb3
  name: Single-neuron spike trains from macaque prefrontal and secondary somatosensory cortex during a
    vibrotactile frequency-discrimination working-memory task (Serrano-Fernandez, Romo and Parga, 2026)
  why: Public (doi:10.17632/9zd4yhkgb3.1, CC BY 4.0) and names this paper as an original publication,
    with PFC and S2 recordings of monkey RR13 and S2 recordings of RR11. The site answers automated file
    requests with a browser check (HTTP 403), and the registry has no reader for Mendeley Data. That RR13
[... 38 more lines not kept]
```

```
<persisted-output>
Output too large (39.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7427c78f-c347-453c-8a39-411725902f01/tool-results/b6g6ktwad.txt

Preview (first 2KB):
# Claims for Romo, Brody, Hernandez & Lemus (1999), "Neuronal correlates of parametric working
# memory in the prefrontal cortex", Nature 399, 470-473, on CRCNS:pfc-4.
#
# Text read: the version of record, all four pages (main text, figure legends and Methods). The
# paper cites no supplement and links no code or data deposit, so no code was read. Figures 1b, 1c
# and 3 were read from the PDF, because the text garbles them. The file under paper/ begins with the
# end of another article that shares the first page; nothing here comes from it.
#
# Data the paper used:
# - Four macaques (Macaca mulatta) discriminating two vibrations given in sequence to one fingertip.
#   Base stimulus (500 ms in Figure 1a), delay, comparison stimulus, then key release (KU) and a push
#   button to say whether the comparison was higher or lower than the base.
# - Single neurons from seven microelectrodes in the inferior convexity of the prefrontal cortex
#   (PFC), left hemisphere of three monkeys and right hemisphere of two (Methods).
# - Stimulus set A (first three monkeys), base>comparison in Hz, read from Figure 1b: 10>18, 14>22,
#   18>26, 18>10, 22>30, 22>14, 26>34, 26>18, 30>22, 34>26. 493 neurons judged task-related during
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/romo-1999; for f in *-report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (34.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7427c78f-c347-453c-8a39-411725902f01/tool-results/b0r8ho4f9.txt

Preview (first 2KB):
=== author-report.md
The attempt on romo-1999 is finished through step 6: 6 claims reproduced, 2 partially reproduced, 1 not reproduced and 14 blocked. The entry passes its checks and ran from a clean environment in 138 s. I have not verified it, and nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| fig1c-setb-performance | reproduced: in monkey RR014 all 12 pairs are within 2.5 points |
| fig1b-seta-performance | partially reproduced: 6 or 7 of 10 pairs, from six runs of RR014 |
| seta-motor-probability | reproduced |
| setb-motor-probability | reproduced |
| shuffle-false-positive-rate | not reproduced: 0.146 to 0.398, paper 0.04 |
| fig2-example-neurons | reproduced, on set B neurons |
| fig3af-both-signs-per-group | reproduced |
| fig3g-signal-time-course | partially reproduced, resting on an assumption |
| firing-depends-on-time | reproduced |
[... 18 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7427c78f-c347-453c-8a39-411725902f01/tool-results/bgx9l44xt.txt"
}
```

```
1	== docs/pilot-notes/adams-2017-01.md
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
[... 591 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7427c78f-c347-453c-8a39-411725902f01/tool-results/bw2aehw9u.txt"
}
```

```
1	schema_version: 3
2	id: romo-1999-01
3	datasets:
4	- archive: crcns
5	  id: pfc-4
6	  version: unversioned
7	  doi: 10.6080/K0V40S4D
8	  relation: primary
9	missing_datasets:
10	- archive: mendeley
11	  id: 9zd4yhkgb3
12	  name: Single-neuron spike trains from macaque prefrontal and secondary somatosensory cortex during a
13	    vibrotactile frequency-discrimination working-memory task (Serrano-Fernandez, Romo and Parga, 2026)
14	  why: Public (doi:10.17632/9zd4yhkgb3.1, CC BY 4.0) and names this paper as an original publication,
15	    with PFC and S2 recordings of monkey RR13 and S2 recordings of RR11. The site answers automated file
16	    requests with a browser check (HTTP 403), and the registry has no reader for Mendeley Data. That RR13
17	    worked with set A is inferred from the companion paper, not checked in the files.
18	paper: doi:10.1038/20939
19	date: '2026-12-22'
20	entry: romo-1999
[... 779 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7427c78f-c347-453c-8a39-411725902f01/tool-results/b6g6ktwad.txt"
}
```

```
1	# Claims for Romo, Brody, Hernandez & Lemus (1999), "Neuronal correlates of parametric working
2	# memory in the prefrontal cortex", Nature 399, 470-473, on CRCNS:pfc-4.
3	#
4	# Text read: the version of record, all four pages (main text, figure legends and Methods). The
5	# paper cites no supplement and links no code or data deposit, so no code was read. Figures 1b, 1c
6	# and 3 were read from the PDF, because the text garbles them. The file under paper/ begins with the
7	# end of another article that shares the first page; nothing here comes from it.
8	#
9	# Data the paper used:
10	# - Four macaques (Macaca mulatta) discriminating two vibrations given in sequence to one fingertip.
11	#   Base stimulus (500 ms in Figure 1a), delay, comparison stimulus, then key release (KU) and a push
12	#   button to say whether the comparison was higher or lower than the base.
13	# - Single neurons from seven microelectrodes in the inferior convexity of the prefrontal cortex
14	#   (PFC), left hemisphere of three monkeys and right hemisphere of two (Methods).
15	# - Stimulus set A (first three monkeys), base>comparison in Hz, read from Figure 1b: 10>18, 14>22,
16	#   18>26, 18>10, 22>30, 22>14, 26>34, 26>18, 30>22, 34>26. 493 neurons judged task-related during
17	#   recording, 318 of them monotonic in the delay, 260 of those studied with a fixed 3-s delay, and
18	#   43 also with a 6-s delay.
19	# - Stimulus set B (a fourth monkey), read from Figure 1c: 10>18, 10>6, 14>22, 14>8, 18>26, 18>10,
20	#   24>32, 24>16, 30>38, 30>22, 34>44, 34>26. The axis has no tick at 24, 8, 16, 32 or 44 Hz; these
[... 455 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7427c78f-c347-453c-8a39-411725902f01/tool-results/b0r8ho4f9.txt"
}
```

```
1	=== author-report.md
2	The attempt on romo-1999 is finished through step 6: 6 claims reproduced, 2 partially reproduced, 1 not reproduced and 14 blocked. The entry passes its checks and ran from a clean environment in 138 s. I have not verified it, and nothing is committed.
3	
4	## 1. Outcomes
5	
6	| Claim | Outcome |
7	|---|---|
8	| fig1c-setb-performance | reproduced: in monkey RR014 all 12 pairs are within 2.5 points |
9	| fig1b-seta-performance | partially reproduced: 6 or 7 of 10 pairs, from six runs of RR014 |
10	| seta-motor-probability | reproduced |
11	| setb-motor-probability | reproduced |
12	| shuffle-false-positive-rate | not reproduced: 0.146 to 0.398, paper 0.04 |
13	| fig2-example-neurons | reproduced, on set B neurons |
14	| fig3af-both-signs-per-group | reproduced |
15	| fig3g-signal-time-course | partially reproduced, resting on an assumption |
16	| firing-depends-on-time | reproduced |
17	| setb-monotonic-fraction | blocked, `methods_underspecified`: 0.506 in RR014, 0.583 in RR015, paper 0.69 |
18	| setb-sign, setb-timing-groups, setb-smooth-shape, setb-encodes-base-not-motor | blocked, `methods_underspecified`: they depend on setb-monotonic-fraction |
19	| seta-monotonic-fraction, seta-sign, seta-fit-shape, seta-timing-groups, setab-similar-responses | blocked, `dataset_missing` |
20	| s2-early-like-neurons | blocked, `dataset_missing` |
[... 369 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls targets; grep -rn -i 'pfc-4\|romo' targets | cut -c1-600; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'));print(type(d),len(d), list(d)[:3] if isinstance(d,dict) else d[0])
E
cat summaries/README.md summaries/adams-2017-01.md summaries/asari-2009-01.md summaries/alonso-2020-01.md; ls docs/pilot-notes | grep -i 'brody\|asari\|romo'; head -c 2500 docs/pilot-notes/asari-2009-01.md; git status --short
```

```
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
targets/crcns.json:2651:   "id": "pfc-4",
targets/crcns.json:2653:   "url": "http://crcns.org/data-sets/pfc/pfc-4",
targets/physionet.json:3428:     "title": "Correspondences Between Music and Involuntary Human Micromotion During Standstill",
targets/dandisets.json:1512:     "title": "Transcranial ultrasound neuromodulation induces neuronal correlation change in the rat somatosensory cortex",
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 2640,2700p targets/crcns.json; grep -c catalystneuro targets/crcns.json targets/dandisets.json
cat > docs/pilot-notes/romo-1999-01.md <<'E'
# romo-1999, Romo et al. 1999

Six claims reproduced, two partially, one not reproduced and 14 blocked, six
because a dataset is missing, five because the methods are underspecified and
three for missing data; one outcome, `fig3g-signal-time-course`, rests on an
assumption. The first verification round agreed with 21 of the 23 outcomes and
gave `setb-timing-groups` as not reproduced and `setb-encodes-base-not-motor`
as reproduced where the record had both blocked; the author kept both, as the
protocol blocks a claim that depends on a blocked claim. The second round
agreed with 22, accepting the first block and still holding that
`setb-encodes-base-not-motor` reproduces; the disagreement is recorded, and
nothing was proposed, so there was no third round. The version is recorded as
`unversioned`. The paper, Romo, Brody, Hernandez and Lemus, "Neuronal
correlates of parametric working memory in the prefrontal cortex" (Nature
399:470-473), records single neurons in the inferior convexity of the
prefrontal cortex (PFC) of four macaques that compare two vibrations separated
by a delay, and reports that the delay firing of 65% of task-related neurons
varies monotonically with the frequency of the first (base) vibration, that
these neurons carry the signal early, late or throughout the delay, and that
the same holds with a second stimulus set, B, in which the base frequency does
not predict the motor act. The claims were written from the version of record;
the paper has no supplement and links no code. The performance and design
claims, the existence of each neuron type and the time course could be tested;
the shares of neurons, the 6-s delay, the recording sites and the
somatosensory comparisons could not. Performance with set B reproduces in
monkey RR014, with all 12 pairs within 2.5 points with trials pooled (3.2 with
the mean over sessions), so RR014 is probably the paper's fourth monkey. With
set A, 6 of 10 pairs are within 10% with trials pooled and 7 with the mean over
sessions, a weak test, as the 452 trials are from RR014 and not from the first
three monkeys the paper used. Positive and negative neurons with soft sigmoid
fits occur (23 and 5 of 310 in RR014, on set B neurons), both signs occur in
the early, persistent and late groups of both monkeys, and the rate changes
between the first and last second of the delay in 0.745 (RR014) and 0.683
(RR015) of the marked neurons. The marking of monotonic neurons, as published,
marks 0.146 (RR014) and 0.398 (RR015) of the marked neurons again after the
base labels are shuffled, against the paper's 0.04, so
`shuffle-false-positive-rate` is not reproduced; the record takes this to show
that the procedure is incomplete as published or was read differently, not that
the paper's rate is wrong. The monotonic share with set B is 0.506 (RR014) and
0.583 (RR015) against 0.69, and no reading or combination of readings gives
both the paper's share and its chance rate, which blocks that claim and the
four that depend on it. For Figure 3g the pooled counts are 250, 144 and 280 in
the first, middle and last second, partially reproduced; set A alone meets the
tolerances (0.400, 0.160 and 0.440), but on 25 marked neurons of which 0.760
are marked again after shuffling, and the assumption is that this match is not
a reproduction. Round 1 found that this match had not been compared with its
tolerances, that the set A runs were used for some claims and not others
without a caveat, and that the slope test has the wrong size at these trial
counts; in reply synthetic untuned units were added, which are marked about as
often as the shuffled neurons. Round 2 found that the sentence calling the
Figure 3g shape absent in shuffled data was false, and that nothing shows RR015
to be one of the paper's four monkeys; both were corrected, and three of five
single shuffles of the pooled neurons turned out to meet the partial mark as
well. The author asked a reader no questions. The author's work took about half
an hour, and the notebook ran in about 2.2 minutes at first, with 1.5 GB, and
in about 7 minutes at the end. The only failure in the first run was the
download of a second deposit (Mendeley Data 9zd4yhkgb3), and one command in the
first revision hung for an hour, which cost no analysis.

The dataset holds two monkeys where the paper has four, and whether RR015 is one
of the four is not known; set A, used with the first three, is in six runs of
RR014 only (452 trials, 39 electrodes with spikes, against 493 neurons), and no
run has the 6-s delay (major). The Mendeley deposit names this paper as an
original publication and holds PFC and S2 recordings of monkey RR13 and S2
recordings of RR11, and its companion paper describes stimuli that fit set A,
but the site answers automated file requests with a browser check (HTTP 403),
so it was not read. Nothing says which neurons, or which monkey, the paper
analysed: RR014 has 310 electrodes with spikes under set B and RR015 has 996,
against the paper's 123 neurons judged task-related (major). On 48 of 1699
electrodes a unit that averages 5 or more spikes in its other trials has 10 or
more trials in a row without a spike, up to 178, and the files give these as
empty trains without saying that the unit was not being recorded (major). In
RR015 the key release time is empty in 96% of trials, and the push button time
is 3000 ms after the end of the comparison in most trials, so its reaction
times cannot be had (major). The description gives both monkeys the base
frequencies 10, 14, 18, 24, 30 and 34 Hz, but 54 of 267 runs use others; the
column of2 has no description, differs from f2 in 2142 trials and reaches
522818.1; and one trial has no comparison onset and a base stimulus of zero
length (minor). Several sessions have more than one file, and the description
does not say whether an electrode holds the same neuron in them (minor). The
questions put to the paper's authors are how the significance of the slope was
computed from the standard errors, whether a least duration, a time step or a
correction over time was applied, whether error trials were used, how neurons
were judged task-related, and what rule defines "approximately linear" and what
the 2 and 4 degrees of freedom are.

The author's points on the protocol: a claim that depends on a blocked one must
be blocked even when its own criterion corrects for chance, as with
`setb-encodes-base-not-motor`; it does not say whether the chance-rate rule
covers claims that use the selection without a declared dependency, and three
were kept as tested; it does not say whether a mismatch in the chance rate
itself is not reproduced or blocked, and not reproduced was used; nothing covers
a criterion met by chance, and an assumption was recorded; no block reason fits
public data that software cannot fetch, in an archive the registry does not
read, and `dataset_missing` was used; it does not say whether to test set A
trials from a different animal than the paper's, and performance was tested and
the neuron claims blocked; it does not say what a session is when some have
several files, and each file was treated as one; and it does not say how to
show blocked claims that were still run, which were given tagged sections with a
"Result: blocked" line.
E
cat > summaries/romo-1999-01.md <<'E'
The paper's main finding, that many prefrontal neurons hold a remembered vibration frequency in graded delay firing, could be tested only in part. Neurons whose firing rises or falls with the frequency were found, with early, persistent and late types, and firing also changed over the delay. The reported shares of such neurons could not be tested, because the described selection marks far more shuffled neurons than the paper's 4%, so a step is probably missing or was read differently. That block extends to whether the neurons encode the stimulus and not the coming movement, though a verifier judged this reproduced. Shares for the first three monkeys and the 6-s delay result lack their recordings.
E
wc -w summaries/romo-1999-01.md; grep -n '—\|\brather\b\|\*\*' docs/pilot-notes/romo-1999-01.md summaries/romo-1999-01.md; awk 'length>80' docs/pilot-notes/romo-1999-01.md; git status --short docs summaries
```

```
{
     "doi": "10.1016/j.neuron.2006.06.032",
     "title": "Representation of Spatial Goals in Rat Orbitofrontal Cortex",
     "relation": "IsDescribedBy",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "pfc-4",
   "name": "Single-neuron spike train recordings from macaque prefrontal cortex during a somatosensory working memory task.",
   "url": "http://crcns.org/data-sets/pfc/pfc-4",
   "doi": "10.6080/K0V40S4D",
   "published_version": null,
   "asset_count": 3,
   "size_gb": 0.07,
   "data_standards": [
    "compressed archives"
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
def sub(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,a
        s=s.replace(a,b)
    open(p,'w').write(s)
sub('docs/pilot-notes/romo-1999-01.md',[
("a weak test, as the 452 trials are from RR014 and not from the first\nthree monkeys the paper used.","a weak test, as the 452 trials are from RR014, probably not one of the\nthree monkeys behind the paper's values."),
("RR015 the key release time is empty in 96% of trials, and the push button time\nis 3000 ms after the end of the comparison in most trials, so its reaction\ntimes cannot be had (major).","RR015 the key release time (KU) is empty in 96% of trials, PK and RW in nearly\nall, and PU is 3000 ms after the end of the comparison in most trials, so its\nreaction times cannot be had (major)."),
])
sub('summaries/romo-1999-01.md',[("so a step is probably missing or was read differently","so it is incompletely described or was read differently here")])
E
wc -w summaries/*romo*; awk 'length>80' docs/pilot-notes/romo-1999-01.md; cat docs/pilot-notes/romo-1999-01.md summaries/romo-1999-01.md
```

```
115 summaries/romo-1999-01.md
three monkeys behind the paper's values. Positive and negative neurons with soft sigmoid
reaction times cannot be had (major). The description gives both monkeys the base
# romo-1999, Romo et al. 1999

Six claims reproduced, two partially, one not reproduced and 14 blocked, six
because a dataset is missing, five because the methods are underspecified and
three for missing data; one outcome, `fig3g-signal-time-course`, rests on an
assumption. The first verification round agreed with 21 of the 23 outcomes and
gave `setb-timing-groups` as not reproduced and `setb-encodes-base-not-motor`
as reproduced where the record had both blocked; the author kept both, as the
protocol blocks a claim that depends on a blocked claim. The second round
agreed with 22, accepting the first block and still holding that
`setb-encodes-base-not-motor` reproduces; the disagreement is recorded, and
nothing was proposed, so there was no third round. The version is recorded as
`unversioned`. The paper, Romo, Brody, Hernandez and Lemus, "Neuronal
correlates of parametric working memory in the prefrontal cortex" (Nature
399:470-473), records single neurons in the inferior convexity of the
prefrontal cortex (PFC) of four macaques that compare two vibrations separated
by a delay, and reports that the delay firing of 65% of task-related neurons
[... 84 more lines not kept]
```

**Agent**

The text is final. I'm only rewrapping two overlong lines in the notes.

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/romo-1999-01.md'
s=open(p).read()
ps=s.strip().split('\n\n')
new='\n\n'.join([ps[0]]+[textwrap.fill(' '.join(x.split()),79,break_on_hyphens=False,break_long_words=False) for x in ps[1:]])+'\n'
assert new.split()==s.split()
open(p,'w').write(new)
E
awk 'length>79' docs/pilot-notes/romo-1999-01.md; git status --short docs summaries; git diff --stat; cat docs/pilot-notes/romo-1999-01.md
```

```
?? docs/pilot-notes/romo-1999-01.md
?? summaries/romo-1999-01.md
# romo-1999, Romo et al. 1999

Six claims reproduced, two partially, one not reproduced and 14 blocked, six
because a dataset is missing, five because the methods are underspecified and
three for missing data; one outcome, `fig3g-signal-time-course`, rests on an
assumption. The first verification round agreed with 21 of the 23 outcomes and
gave `setb-timing-groups` as not reproduced and `setb-encodes-base-not-motor`
as reproduced where the record had both blocked; the author kept both, as the
protocol blocks a claim that depends on a blocked claim. The second round
agreed with 22, accepting the first block and still holding that
`setb-encodes-base-not-motor` reproduces; the disagreement is recorded, and
nothing was proposed, so there was no third round. The version is recorded as
`unversioned`. The paper, Romo, Brody, Hernandez and Lemus, "Neuronal
correlates of parametric working memory in the prefrontal cortex" (Nature
399:470-473), records single neurons in the inferior convexity of the
prefrontal cortex (PFC) of four macaques that compare two vibrations separated
by a delay, and reports that the delay firing of 65% of task-related neurons
varies monotonically with the frequency of the first (base) vibration, that
[... 82 more lines not kept]
```

**Agent**

I wrote both files, `docs/pilot-notes/romo-1999-01.md` and `summaries/romo-1999-01.md`, and changed nothing else. This dataset has no entry in `targets/dandisets.json`. I read its `catalystneuro` field in `targets/crcns.json` instead; it is empty, so the notes leave out the conversion sentence.

# romo-1999, Romo et al. 1999

Six claims reproduced, two partially, one not reproduced and 14 blocked, six because a dataset is missing, five because the methods are underspecified and three for missing data; one outcome, `fig3g-signal-time-course`, rests on an assumption. The first verification round agreed with 21 of the 23 outcomes and gave `setb-timing-groups` as not reproduced and `setb-encodes-base-not-motor` as reproduced where the record had both blocked; the author kept both, as the protocol blocks a claim that depends on a blocked claim. The second round agreed with 22, accepting the first block and still holding that `setb-encodes-base-not-motor` reproduces; the disagreement is recorded, and nothing was proposed, so there was no third round. The version is recorded as `unversioned`. The paper, Romo, Brody, Hernandez and Lemus, "Neuronal correlates of parametric working memory in the prefrontal cortex" (Nature 399:470-473), records single neurons in the inferior convexity of the prefrontal cortex (PFC) of four macaques that compare two vibrations separated by a delay, and reports that the delay firing of 65% of task-related neurons varies monotonically with the frequency of the first (base) vibration, that these neurons carry the signal early, late or throughout the delay, and that the same holds with a second stimulus set, B, in which the base frequency does not predict the motor act. The claims were written from the version of record; the paper has no supplement and links no code. The performance and design claims, the existence of each neuron type and the time course could be tested; the shares of neurons, the 6-s delay, the recording sites and the somatosensory comparisons could not. Performance with set B reproduces in monkey RR014, with all 12 pairs within 2.5 points with trials pooled (3.2 with the mean over sessions), so RR014 is probably the paper's fourth monkey. With set A, 6 of 10 pairs are within 10% with trials pooled and 7 with the mean over sessions, a weak test, as the 452 trials are from RR014, probably not one of the three monkeys behind the paper's values. Positive and negative neurons with soft sigmoid fits occur (23 and 5 of 310 in RR014, on set B neurons), both signs occur in the early, persistent and late groups of both monkeys, and the rate changes between the first and last second of the delay in 0.745 (RR014) and 0.683 (RR015) of the marked neurons. The marking of monotonic neurons, as published, marks 0.146 (RR014) and 0.398 (RR015) of the marked neurons again after the base labels are shuffled, against the paper's 0.04, so `shuffle-false-positive-rate` is not reproduced; the record takes this to show that the procedure is incomplete as published or was read differently, not that the paper's rate is wrong. The monotonic share with set B is 0.506 (RR014) and 0.583 (RR015) against 0.69, and no reading or combination of readings gives both the paper's share and its chance rate, which blocks that claim and the four that depend on it. For Figure 3g the pooled counts are 250, 144 and 280 in the first, middle and last second, partially reproduced; set A alone meets the tolerances (0.400, 0.160 and 0.440), but on 25 marked neurons of which 0.760 are marked again after shuffling, and the assumption is that this match is not a reproduction. Round 1 found that this match had not been compared with its tolerances, that the set A runs were used for some claims and not others without a caveat, and that the slope test has the wrong size at these trial counts; in reply synthetic untuned units were added, which are marked about as often as the shuffled neurons. Round 2 found that the sentence calling the Figure 3g shape absent in shuffled data was false, and that nothing shows RR015 to be one of the paper's four monkeys; both were corrected, and three of five single shuffles of the pooled neurons turned out to meet the partial mark as well. The author asked a reader no questions. The author's work took about half an hour, and the notebook ran in about 2.2 minutes at first, with 1.5 GB, and in about 7 minutes at the end. The only failure in the first run was the download of a second deposit (Mendeley Data 9zd4yhkgb3), and one command in the first revision hung for an hour, which cost no analysis.

The dataset holds two monkeys where the paper has four, and whether RR015 is one of the four is not known; set A, used with the first three, is in six runs of RR014 only (452 trials, 39 electrodes with spikes, against 493 neurons), and no run has the 6-s delay (major). The Mendeley deposit names this paper as an original publication and holds PFC and S2 recordings of monkey RR13 and S2 recordings of RR11, and its companion paper describes stimuli that fit set A, but the site answers automated file requests with a browser check (HTTP 403), so it was not read. Nothing says which neurons, or which monkey, the paper analysed: RR014 has 310 electrodes with spikes under set B and RR015 has 996, against the paper's 123 neurons judged task-related (major). On 48 of 1699 electrodes a unit that averages 5 or more spikes in its other trials has 10 or more trials in a row without a spike, up to 178, and the files give these as empty trains without saying that the unit was not being recorded (major). In RR015 the key release time (KU) is empty in 96% of trials, PK and RW in nearly all, and PU is 3000 ms after the end of the comparison in most trials, so its reaction times cannot be had (major). The description gives both monkeys the base frequencies 10, 14, 18, 24, 30 and 34 Hz, but 54 of 267 runs use others; the column of2 has no description, differs from f2 in 2142 trials and reaches 522818.1; and one trial has no comparison onset and a base stimulus of zero length (minor). Several sessions have more than one file, and the description does not say whether an electrode holds the same neuron in them (minor). The questions put to the paper's authors are how the significance of the slope was computed from the standard errors, whether a least duration, a time step or a correction over time was applied, whether error trials were used, how neurons were judged task-related, and what rule defines "approximately linear" and what the 2 and 4 degrees of freedom are.

The author's points on the protocol: a claim that depends on a blocked one must be blocked even when its own criterion corrects for chance, as with `setb-encodes-base-not-motor`; it does not say whether the chance-rate rule covers claims that use the selection without a declared dependency, and three were kept as tested; it does not say whether a mismatch in the chance rate itself is not reproduced or blocked, and not reproduced was used; nothing covers a criterion met by chance, and an assumption was recorded; no block reason fits public data that software cannot fetch, in an archive the registry does not read, and `dataset_missing` was used; it does not say whether to test set A trials from a different animal than the paper's, and performance was tested and the neuron claims blocked; it does not say what a session is when some have several files, and each file was treated as one; and it does not say how to show blocked claims that were still run, which were given tagged sections with a "Result: blocked" line.

**Summary**

The paper's main finding, that many prefrontal neurons hold a remembered vibration frequency in graded delay firing, could be tested only in part. Neurons whose firing rises or falls with the frequency were found, with early, persistent and late types, and firing also changed over the delay. The reported shares of such neurons could not be tested, because the described selection marks far more shuffled neurons than the paper's 4%, so it is incompletely described or was read differently here. That block extends to whether the neurons encode the stimulus and not the coming movement, though a verifier judged this reproduced. Shares for the first three monkeys and the 6-s delay result lack their recordings.

## End of run

13 turns, 1 minutes, $1.04 at API prices, result: success.
