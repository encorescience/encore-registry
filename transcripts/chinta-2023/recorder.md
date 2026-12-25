# chinta-2023 · recorder · run 51755302985

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "== $f"; cat $f; done; python tools/readme_row.py chinta-2023; ls transcripts/chinta-2023 summaries; wc attempts/chinta-2023-01.yaml claims/chinta-2023.yaml transcripts/chinta-2023/*report.md
```

```
<persisted-output>
Output too large (50.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/378296d0-867e-41ed-bd3a-8ddc22a517a9/tool-results/bgc8fe6xp.txt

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
cat attempts/chinta-2023-01.yaml; python -c "
import json
d=json.load(open('targets/dandisets.json'))
def f(x):
    if isinstance(x,dict):
        if any('000301' in str(v) for v in x.values() if isinstance(v,str)): print(json.dumps(x,indent=1)); return
        for k,v in x.items():
            if '000301' in k: print(k,json.dumps(v,indent=1))
            else: f(v)
    elif isinstance(x,list): [f(i) for i in x]
f(d)"
```

```
<persisted-output>
Output too large (103.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/378296d0-867e-41ed-bd3a-8ddc22a517a9/tool-results/bty1jrnb2.txt

Preview (first 2KB):
schema_version: 3
id: chinta-2023-01
datasets:
- archive: dandi
  id: '000301'
  version: 0.230806.0034
  doi: 10.48324/dandi.000301/0.230806.0034
  relation: primary
paper: doi:10.1038/s41467-023-41755-z
date: 2026-12-25
entry: chinta-2023
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 28 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/chinta-2023.yaml"
}
```

```
1	# Claims for Chinta & Pluta (2023, Nature Communications), "Neural mechanisms for the
2	# localization of unexpected external motion".
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-25, protocol as stated in docs/protocol.md.
5	#
6	# Text read. The version of record, full text from PubMed Central (PMC10542789, JATS), with the
7	# Supplementary Information (Supplementary Figs. 1 to 8, text and PDF), the peer review file
8	# (text), the descriptions of the movies, and the Reporting Summary (PDF, as its text was not
9	# extracted). The PDF of the main paper is not stored, so main Figs. 1 to 6 were not seen and are
10	# known from their legends and the Results. The Source Data file is not stored and was not read.
11	# The supplementary movies were not seen. Some p-values of the supplement (Supplementary Figs. 1c,
12	# 4e, 4f, 5b) are printed only inside the figures and were read from the PDF by eye.
13	#
14	# Code. The paper links no analysis code of its own ("available from the authors upon request").
15	# The Reporting Summary names the Neural Decoding Toolbox (http://www.readout.info/), Kilosort
16	# 2.0, phy 2.0 and DeepLabCut 2.1. The toolbox was read for its defaults, as the Methods give only
17	# some settings: https://github.com/emeyers/Neural_Decoding_Toolbox at commit
18	# bcc081caf017972b766c9cbe806166553919527a (directory ndt.1.0.5.9999; the paper does not say which
19	# version it used). Files read: libsvm_CL.m, standard_resample_CV.m, basic_DS.m and
20	# zscore_normalize_FP.m.
[... 919 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/chinta-2023/*report.md; do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (40.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/378296d0-867e-41ed-bd3a-8ddc22a517a9/tool-results/b3e0kptia.txt

Preview (first 2KB):
== transcripts/chinta-2023/author-report.md
The attempt on chinta-2023 is finished: of 40 claims, 14 are reproduced, 5 partially reproduced, 3 not reproduced and 18 blocked. Steps 1 to 6 are done, the entry's checks show 0 errors, and the notebook ran from a clean environment. Nothing is committed, and I have not verified my own work.

## 1. Outcomes

"A" means the outcome rests on a stated assumption. "S" means it changes with the random seed.

| Claim | Outcome | Key result (paper) |
|---|---|---|
| tactile-responsive-fraction | reproduced, A | 61.8% (67 ± 6) |
| running-and-whisking-rates | blocked, data missing | no speed in the files; whisking 10.2 to 15.8 Hz (19 ± 1) |
| fig1a-whiskers-track-surface | reproduced | ordered in 9 of 12 mice, p = 0.0095 |
| figs1c-whisk-frequency-stable | reproduced | p = 0.955 and 0.966 |
| fig2a-no-transient-without-contact-change | partial, A | 17.0% transient against 61.4% for GoW/LoW; criterion allows 5% |
| fig2-single-whisker-sufficient | reproduced, A | gain p = 6e-9, loss p = 1e-4 |
| figs2b-gow-preferred | reproduced, A | 52.1% (55 ± 4); 12 of 48 readings meet the criterion |
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/378296d0-867e-41ed-bd3a-8ddc22a517a9/tool-results/b3e0kptia.txt",
 "allow_large": true
}
```

```
1	== transcripts/chinta-2023/author-report.md
2	The attempt on chinta-2023 is finished: of 40 claims, 14 are reproduced, 5 partially reproduced, 3 not reproduced and 18 blocked. Steps 1 to 6 are done, the entry's checks show 0 errors, and the notebook ran from a clean environment. Nothing is committed, and I have not verified my own work.
3	
4	## 1. Outcomes
5	
6	"A" means the outcome rests on a stated assumption. "S" means it changes with the random seed.
7	
8	| Claim | Outcome | Key result (paper) |
9	|---|---|---|
10	| tactile-responsive-fraction | reproduced, A | 61.8% (67 ± 6) |
11	| running-and-whisking-rates | blocked, data missing | no speed in the files; whisking 10.2 to 15.8 Hz (19 ± 1) |
12	| fig1a-whiskers-track-surface | reproduced | ordered in 9 of 12 mice, p = 0.0095 |
13	| figs1c-whisk-frequency-stable | reproduced | p = 0.955 and 0.966 |
14	| fig2a-no-transient-without-contact-change | partial, A | 17.0% transient against 61.4% for GoW/LoW; criterion allows 5% |
15	| fig2-single-whisker-sufficient | reproduced, A | gain p = 6e-9, loss p = 1e-4 |
16	| figs2b-gow-preferred | reproduced, A | 52.1% (55 ± 4); 12 of 48 readings meet the criterion |
17	| fig2c-transient-larger-than-self | reproduced | 24 of 24 readings, p < 0.0001 |
18	| fig2c-mean-rates | partial, A | 14.5 and 10.8 spikes/s; one matches with the legend's labels exchanged |
19	| figs2c-whisker-trimming | partial, A | 77.4% to 27.0% (59 to 6) |
20	| fig2d-gow-and-low-facilitated | reproduced, A | 51.4% (47.4 ± 4.7); 10 of 24 readings |
[... 416 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/378296d0-867e-41ed-bd3a-8ddc22a517a9/tool-results/bgc8fe6xp.txt",
 "allow_large": true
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
[... 1140 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/378296d0-867e-41ed-bd3a-8ddc22a517a9/tool-results/bty1jrnb2.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: chinta-2023-01
3	datasets:
4	- archive: dandi
5	  id: '000301'
6	  version: 0.230806.0034
7	  doi: 10.48324/dandi.000301/0.230806.0034
8	  relation: primary
9	paper: doi:10.1038/s41467-023-41755-z
10	date: 2026-12-25
11	entry: chinta-2023
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1593 more lines not kept]
```

**Agent calls Bash**

```bash
cat summaries/README.md; for f in alasfour-2024 allen-2026 alonso-2020; do echo "== $f"; cat summaries/$f-01.md; done; git status --short
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
== alasfour-2024
The paper's main finding, that talking and watching TV can be told apart from ECoG band power in five participants with inferior temporal high gamma decoding best, held up in this data, as did the effects of brain region and frequency band on accuracy. The finer patterns of which regions and bands decode, and of gamma rising and theta and alpha falling during talking, each held only under a few of the many analysis choices the paper leaves open, and no single choice reproduced them together. The abstract's per-participant result held only in part: no reading put all five participants above 70%. The participant table did not reproduce, and minor claims on single participants and three-class decoding held partly.
== allen-2026
The paper's main physiological and behavioural findings on squid reared under ocean acidification hold up in this data: chronic exposure raises metabolic rate and blood PCO2 and bicarbonate and lowers ammonia excretion, acutely exposed squid stay high in the arena and hunt longer, exposed squid attack prey less, and flicker fusion frequency is unchanged. The decline of the ERG response at high flicker frequencies did not reproduce on the deposited group means, partly because they are rounded to FFT bins. The optic lobe gene set results match the authors' saved analysis, which could not be rerun here; chronic samples separate on the second principal component only under one reading. Tracks, ERG recordings and seawater chemistry are not deposited.
== alonso-2020
In simulations of the deposited models, the paper's central result held in part: frequency rose with temperature as stated and 36 of 38 models stayed triphasic, but duty cycles and phases did not stay approximately constant in example models. The shift from A to K
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/chinta-2023-01.md <<'EOF'
# chinta-2023, Chinta et al. 2023

Fifteen claims reproduced on the dataset, six partially, one not reproduced and
18 blocked, ten for missing data and eight for insufficient metadata. Nineteen
outcomes rest on an assumption, all of them on a contact index the author built
from whisker curvature to say which surface movements gained (GoW) or lost (LoW)
whisker contact, as neither the files nor the paper list them; the index is not
checked against video. Two outcomes, `fig6a-chance-before-motion` and
`fig6d-accuracy-follows-contact-change`, change with the random seed. The first
verification round agreed with 39 of the 40 outcomes and gave
`fig6d-accuracy-follows-contact-change` as partially reproduced where the record
had not reproduced; the author took it, and also moved `fig5b-whisking-stable`
from not reproduced to reproduced after a point the round raised on the order of
scaling and averaging. The second round agreed with all 40, eight of the tested
outcomes and one blocked one with low confidence, and nothing was proposed after
it, so there was no third round. It pins version 0.230806.0034, the only
published version. The paper, Chinta and Pluta, "Neural mechanisms for the
localization of unexpected external motion" (Nature Communications,
doi:10.1038/s41467-023-41755-z), records single units in the superior colliculus
of head-fixed mice running on a treadmill while a surface moves against their
whiskers, and reports that external motion evokes a transient response when a
whisker gains or loses contact, that this response is larger than the activity
of self-generated touch and habituates with repetition, and that the population
encodes the location of the surface. The claims on the main experiment (12 mice,
873 units) could mostly be tested; those on external against self-generated
touch (Figures 3 and 4), on two movement velocities, on running speed and on
spike amplitude could not. The claims were written from the version of record
and its supplement without the main figures or the Source Data file, and the
paper links no analysis code. 61.8% of neurons respond to surface movement
against 67 ± 6%, but only when each movement type enters the ANOVA alone;
pooling the trials gives 44.1%, and the same test before movement calls 11.9 to
14.1% responsive. The transient response is larger than the self-generated one
in all 24 readings (14.5 against 10.8 spikes/s), which agrees with the Results
and not with the legend of Figure 2C, whose labels appear to be exchanged. It
declines with repetition (p = 2.1e-12 over 255 neurons, though p = 0.061 over the
10 mouse means) while the self-generated response does not (p = 0.18), and the
selected GoW movements are 67.4 s apart against 67 ± 5 s. Movements without a
contact change still make 17.0% of neurons transient, against 61.4% for GoW/LoW
movements and the 5% the criterion allows, so
`fig2a-no-transient-without-contact-change` is partial. Trimming lowers the
responsive share from 77.4% to 27.0%, where the paper has 59% to 6%, and in M38
18 of the 23 points come with fewer trials. In M42, taken as the example mouse,
decoding peaks at 89.4% with simultaneous trials, just inside 99 ± 9.9%, and at
95.9% with the toolbox defaults, which fail the timing condition; accuracy before
movement is 36.5% against a limit of 36.7%, and 4 of 10 runs are outside. The
external selective and self-responsive groups peak at 70.6% and 95.3%, not
equally high. The three groups of Figure 6D give 55.4, 45.6 and 46.7% against 94,
71 and 56% at the adopted contact threshold of 2, where their order fails; it
holds at the five other thresholds, which the outcome follows.
`figs4e-gow-whisker-number` is not reproduced on a small difference (12.8 against
11.9 spikes/s) that depends on the measure, and `figs8d-whisker-map` reproduces
in M41 with two movements that both go caudally, so the paper's rostral and
caudal pair was not tested. Round 1 also found that the start of trimming in M38
was assumed, that decoding had been run at one contact threshold only, that the
timing condition of `fig6a-decoding-accuracy` was never evaluated and that the
reason given for blocking the Figure 3 claims was partly wrong; in reply the
readings were rerun for two other trial selections in M38 and at six thresholds,
the condition was evaluated, and the seven Figure 3 claims that depend on touch
onset moved from `methods_underspecified` to `metadata_insufficient`. Round 2
found sentences the outputs did not support, among them that fewer trials do not
explain the fall after trimming and that the electrode table does not separate
the shanks, which were corrected. After the first full run the author had
changed `fig3e-external-over-self-gow` from reproduced to blocked, and the six
claims that depend on it, as the self touches found in M50 were not touches. The
author's run used about two of its five hours, and the notebook ran in about
12.5 minutes at first, over the ten-minute aim, and in 24 minutes at the end.

Nothing in the files says which surface movements gained or lost whisker
contact, which whisker was gained, which whiskers were tracked or when a whisker
touched the surface, and most of the paper's analyses start from these labels
(major). Two of the four mice of Figure 3 are present (M50 and M52), and the
matched touch experiment of Figure 4 (2 mice, 74 neurons) and the two mice
recorded at two velocities (33 and 81 neurons) are absent; the 12 mice and 873
units of the main experiment are complete (major). Running speed is in no file,
though the paper reports it and uses it to select data, and nothing marks
running or rejected trials (major). Trimming is not marked in sub-M38, whose
video ends at trial 205 and whose last 51 trials are probably the trimmed ones,
though responses persist until about trial 234, so an analysis of all its trials
mixes the two conditions (major). The units table has no spike amplitudes or
waveforms (major). The x, y and z columns of the electrodes are all described as
"my description", and by the NWB convention x orders the shanks of sub-M41
opposite to the paper, so a map made from x alone may be reversed; M26, M27 and
M29 have 64 channels on 4 shanks where the Methods describe a 3-shank,
128-channel probe (raised from minor to major after round 2, which did not
review that rating). The minor findings are whisker angles of sub-M36 and
sub-M37 in radians labelled degrees, whisker label positions that look like
pixels labelled mm, and curvature labelled degrees; surface positions labelled mm
that hold inches, and a first trial of sub-M45 with the wrong location; the
control flag for trimming set on single trials of sub-M29, sub-M41, sub-M42 and
sub-M52 that trimming cannot explain; two trials of sub-M29 with location 0 that
hold movement times; no video for the last 20 trials of sub-M37 and the last 51
of sub-M38; video at 250 frames/s in sub-M26 and sub-M27 where the Methods give
500; surface movements of about 210 to 690 ms where the peer review file gives
about 175 ms; and a strain of EMX or DRD where the Methods say CD-1, with M50 and
M52 19.8 and 20.8 weeks old against 9 to 15. In the paper, the legend of Figure
2C contradicts the Results and prints "p = 526". The questions put to the
paper's authors are which movements were GoW, LoW or no change in each mouse,
with the whiskers engaged and the mice of the Figure 6D groups; how movements
entered the ANOVA; how touch onset was found and over what period the self-motion
rate was taken; which GoW movement was used for habituation and where neurons
both transient and sustained belong; at which trial M38 was trimmed, which mouse
Figure 6A shows and which movements gained C1 and C3; and over what range whisker
position was normalized.

The author's points on the protocol: it does not say what to do when one of two
expected values cannot be tested, and the claim was blocked with the other value
reported; it has no rule for choosing among many crossed readings when one open
choice feeds most claims, and one set was adopted throughout with the others
shown; it does not say whether "within tolerance under a reading" still counts
when most readings fail, and the criterion was applied as written with the
counts given; a claim that depends on a blocked claim must be blocked even if its
own result is consistent; it does not say how to check a detector the paper
leaves undescribed, and the step of the population rate at onset was used; it is
unclear whether `assumed` applies when all the readings run agree; it gives no
advice on caching during development when nothing may be written to disk, and the
files were streamed again each time; the header table must list blocked claims,
so the verifier's round 1 package shows them; and the example entry follows an
older protocol, so its findings lack `severity` and `output`, and the schema was
used instead.
EOF
cat > summaries/chinta-2023-01.md <<'EOF'
Most of the paper's findings on how the mouse superior colliculus responds to a surface moving against the whiskers held up in this data, but its comparison of external with self-generated touch onsets could not be tested. The transient response to external motion exceeded sustained activity during self-generated touch and weakened with repetition, and population activity encoded surface location. The claim that only gained or lost whisker contact evokes this response held in part: 17% of neurons also responded without a contact change, possibly because contact had to be inferred from whisker curvature. Decoding was best in mice with more contact changes at most thresholds, but less accurate than reported. The touch comparisons lack touch times, two mice and the whole matched experiment.
EOF
wc -w summaries/chinta-2023-01.md; grep -nE '—|\brather\b|\*\*' docs/pilot-notes/chinta-2023-01.md summaries/chinta-2023-01.md; awk 'length>82' docs/pilot-notes/chinta-2023-01.md; git status --short docs summaries
```

```
123 summaries/chinta-2023-01.md
?? docs/pilot-notes/chinta-2023-01.md
?? summaries/chinta-2023-01.md
```

**Agent calls Bash**

```bash
cat > summaries/chinta-2023-01.md <<'EOF'
Most of the paper's findings on how the mouse superior colliculus responds to a surface moving against the whiskers held up in this data, but its comparison of external with self-generated touch onsets could not be tested. The transient response to external motion exceeded sustained activity during self-generated touch and weakened with repetition, and population activity encoded surface location. That only gained or lost whisker contact evokes this response held in part: 17% of neurons also responded without a contact change, possibly because contact was inferred from whisker curvature. Decoding was best in mice with more contact changes under most contact thresholds, but less accurate than reported. The touch comparisons lack touch times and several mice.
EOF
python - <<'EOF'
p='docs/pilot-notes/chinta-2023-01.md'
s=open(p).read()
a="""Figure 6A shows and which movements gained C1 and C3; and over what range whisker
position was normalized."""
assert a in s
s=s.replace(a,"""Figure 6A shows and which movements gained C1 and C3; whether the labels of the
Figure 2C legend are exchanged; and over what range whisker position was
normalized.""")
open(p,'w').write(s)
EOF
wc -w summaries/chinta-2023-01.md; git status --short docs summaries; cat docs/pilot-notes/chinta-2023-01.md
```

```
116 summaries/chinta-2023-01.md
?? docs/pilot-notes/chinta-2023-01.md
?? summaries/chinta-2023-01.md
# chinta-2023, Chinta et al. 2023

Fifteen claims reproduced on the dataset, six partially, one not reproduced and
18 blocked, ten for missing data and eight for insufficient metadata. Nineteen
outcomes rest on an assumption, all of them on a contact index the author built
from whisker curvature to say which surface movements gained (GoW) or lost (LoW)
whisker contact, as neither the files nor the paper list them; the index is not
checked against video. Two outcomes, `fig6a-chance-before-motion` and
`fig6d-accuracy-follows-contact-change`, change with the random seed. The first
verification round agreed with 39 of the 40 outcomes and gave
`fig6d-accuracy-follows-contact-change` as partially reproduced where the record
had not reproduced; the author took it, and also moved `fig5b-whisking-stable`
from not reproduced to reproduced after a point the round raised on the order of
scaling and averaging. The second round agreed with all 40, eight of the tested
outcomes and one blocked one with low confidence, and nothing was proposed after
it, so there was no third round. It pins version 0.230806.0034, the only
published version. The paper, Chinta and Pluta, "Neural mechanisms for the
[... 103 more lines not kept]
```

**Agent**

# chinta-2023, Chinta et al. 2023

Fifteen claims reproduced on the dataset, six partially, one not reproduced and
18 blocked, ten for missing data and eight for insufficient metadata. Nineteen
outcomes rest on an assumption, all of them on a contact index the author built
from whisker curvature to say which surface movements gained (GoW) or lost (LoW)
whisker contact, as neither the files nor the paper list them; the index is not
checked against video. Two outcomes, `fig6a-chance-before-motion` and
`fig6d-accuracy-follows-contact-change`, change with the random seed. The first
verification round agreed with 39 of the 40 outcomes and gave
`fig6d-accuracy-follows-contact-change` as partially reproduced where the record
had not reproduced; the author took it, and also moved `fig5b-whisking-stable`
from not reproduced to reproduced after a point the round raised on the order of
scaling and averaging. The second round agreed with all 40, eight of the tested
outcomes and one blocked one with low confidence, and nothing was proposed after
it, so there was no third round. It pins version 0.230806.0034, the only
published version. The paper, Chinta and Pluta, "Neural mechanisms for the
localization of unexpected external motion" (Nature Communications,
doi:10.1038/s41467-023-41755-z), records single units in the superior colliculus
of head-fixed mice running on a treadmill while a surface moves against their
whiskers, and reports that external motion evokes a transient response when a
whisker gains or loses contact, that this response is larger than the activity
of self-generated touch and habituates with repetition, and that the population
encodes the location of the surface. The claims on the main experiment (12 mice,
873 units) could mostly be tested; those on external against self-generated
touch (Figures 3 and 4), on two movement velocities, on running speed and on
spike amplitude could not. The claims were written from the version of record
and its supplement without the main figures or the Source Data file, and the
paper links no analysis code. 61.8% of neurons respond to surface movement
against 67 ± 6%, but only when each movement type enters the ANOVA alone;
pooling the trials gives 44.1%, and the same test before movement calls 11.9 to
14.1% responsive. The transient response is larger than the self-generated one
in all 24 readings (14.5 against 10.8 spikes/s), which agrees with the Results
and not with the legend of Figure 2C, whose labels appear to be exchanged. It
declines with repetition (p = 2.1e-12 over 255 neurons, though p = 0.061 over the
10 mouse means) while the self-generated response does not (p = 0.18), and the
selected GoW movements are 67.4 s apart against 67 ± 5 s. Movements without a
contact change still make 17.0% of neurons transient, against 61.4% for GoW/LoW
movements and the 5% the criterion allows, so
`fig2a-no-transient-without-contact-change` is partial. Trimming lowers the
responsive share from 77.4% to 27.0%, where the paper has 59% to 6%, and in M38
18 of the 23 points come with fewer trials. In M42, taken as the example mouse,
decoding peaks at 89.4% with simultaneous trials, just inside 99 ± 9.9%, and at
95.9% with the toolbox defaults, which fail the timing condition; accuracy before
movement is 36.5% against a limit of 36.7%, and 4 of 10 runs are outside. The
external selective and self-responsive groups peak at 70.6% and 95.3%, not
equally high. The three groups of Figure 6D give 55.4, 45.6 and 46.7% against 94,
71 and 56% at the adopted contact threshold of 2, where their order fails; it
holds at the five other thresholds, which the outcome follows.
`figs4e-gow-whisker-number` is not reproduced on a small difference (12.8 against
11.9 spikes/s) that depends on the measure, and `figs8d-whisker-map` reproduces
in M41 with two movements that both go caudally, so the paper's rostral and
caudal pair was not tested. Round 1 also found that the start of trimming in M38
was assumed, that decoding had been run at one contact threshold only, that the
timing condition of `fig6a-decoding-accuracy` was never evaluated and that the
reason given for blocking the Figure 3 claims was partly wrong; in reply the
readings were rerun for two other trial selections in M38 and at six thresholds,
the condition was evaluated, and the seven Figure 3 claims that depend on touch
onset moved from `methods_underspecified` to `metadata_insufficient`. Round 2
found sentences the outputs did not support, among them that fewer trials do not
explain the fall after trimming and that the electrode table does not separate
the shanks, which were corrected. After the first full run the author had
changed `fig3e-external-over-self-gow` from reproduced to blocked, and the six
claims that depend on it, as the self touches found in M50 were not touches. The
author's run used about two of its five hours, and the notebook ran in about
12.5 minutes at first, over the ten-minute aim, and in 24 minutes at the end.

Nothing in the files says which surface movements gained or lost whisker
contact, which whisker was gained, which whiskers were tracked or when a whisker
touched the surface, and most of the paper's analyses start from these labels
(major). Two of the four mice of Figure 3 are present (M50 and M52), and the
matched touch experiment of Figure 4 (2 mice, 74 neurons) and the two mice
recorded at two velocities (33 and 81 neurons) are absent; the 12 mice and 873
units of the main experiment are complete (major). Running speed is in no file,
though the paper reports it and uses it to select data, and nothing marks
running or rejected trials (major). Trimming is not marked in sub-M38, whose
video ends at trial 205 and whose last 51 trials are probably the trimmed ones,
though responses persist until about trial 234, so an analysis of all its trials
mixes the two conditions (major). The units table has no spike amplitudes or
waveforms (major). The x, y and z columns of the electrodes are all described as
"my description", and by the NWB convention x orders the shanks of sub-M41
opposite to the paper, so a map made from x alone may be reversed; M26, M27 and
M29 have 64 channels on 4 shanks where the Methods describe a 3-shank,
128-channel probe (raised from minor to major after round 2, which did not
review that rating). The minor findings are whisker angles of sub-M36 and
sub-M37 in radians labelled degrees, whisker label positions that look like
pixels labelled mm, and curvature labelled degrees; surface positions labelled mm
that hold inches, and a first trial of sub-M45 with the wrong location; the
control flag for trimming set on single trials of sub-M29, sub-M41, sub-M42 and
sub-M52 that trimming cannot explain; two trials of sub-M29 with location 0 that
hold movement times; no video for the last 20 trials of sub-M37 and the last 51
of sub-M38; video at 250 frames/s in sub-M26 and sub-M27 where the Methods give
500; surface movements of about 210 to 690 ms where the peer review file gives
about 175 ms; and a strain of EMX or DRD where the Methods say CD-1, with M50 and
M52 19.8 and 20.8 weeks old against 9 to 15. In the paper, the legend of Figure
2C contradicts the Results and prints "p = 526". The questions put to the
paper's authors are which movements were GoW, LoW or no change in each mouse,
with the whiskers engaged and the mice of the Figure 6D groups; how movements
entered the ANOVA; how touch onset was found and over what period the self-motion
rate was taken; which GoW movement was used for habituation and where neurons
both transient and sustained belong; at which trial M38 was trimmed, which mouse
Figure 6A shows and which movements gained C1 and C3; whether the labels of the
Figure 2C legend are exchanged; and over what range whisker position was
normalized.

The author's points on the protocol: it does not say what to do when one of two
expected values cannot be tested, and the claim was blocked with the other value
reported; it has no rule for choosing among many crossed readings when one open
choice feeds most claims, and one set was adopted throughout with the others
shown; it does not say whether "within tolerance under a reading" still counts
when most readings fail, and the criterion was applied as written with the
counts given; a claim that depends on a blocked claim must be blocked even if its
own result is consistent; it does not say how to check a detector the paper
leaves undescribed, and the step of the population rate at onset was used; it is
unclear whether `assumed` applies when all the readings run agree; it gives no
advice on caching during development when nothing may be written to disk, and the
files were streamed again each time; the header table must list blocked claims,
so the verifier's round 1 package shows them; and the example entry follows an
older protocol, so its findings lack `severity` and `output`, and the schema was
used instead.

---

Most of the paper's findings on how the mouse superior colliculus responds to a surface moving against the whiskers held up in this data, but its comparison of external with self-generated touch onsets could not be tested. The transient response to external motion exceeded sustained activity during self-generated touch and weakened with repetition, and population activity encoded surface location. That only gained or lost whisker contact evokes this response held in part: 17% of neurons also responded without a contact change, possibly because contact was inferred from whisker curvature. Decoding was best in mice with more contact changes under most contact thresholds, but less accurate than reported. The touch comparisons lack touch times and several mice.

## End of run

11 turns, 1 minutes, $1.36 at API prices, result: success.
