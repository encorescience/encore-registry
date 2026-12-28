# forger-2011 · recorder · run 52214007543

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; echo; head -5 docs/pilot-notes/knierim-2000-02.md; python tools/readme_row.py forger-2011; ls -la transcripts/forger-2011 summaries | head -60; wc attempts/forger-2011-01.yaml claims/forger-2011.yaml transcripts/forger-2011/*report.md; grep -n -i -B3 -A25 'sgamp' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat claims/forger-2011.yaml; cat transcripts/forger-2011/author-report.md
```

**Agent calls Read**

```json
{
 "file_path": "attempts/forger-2011-01.yaml"
}
```

```
<persisted-output>
Output too large (41KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bccf3667-c5fa-4db2-8a19-88926270a674/tool-results/bhmq1k94x.txt

Preview (first 2KB):
== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
[... 14 more lines not kept]
```

```
1	schema_version: 3
2	id: forger-2011-01
3	datasets:
4	- archive: physionet
5	  id: sgamp
6	  version: 1.0.0
7	  doi: 10.13026/c25c73
8	  relation: primary
9	paper: doi:10.1371/journal.pcbi.1002089
10	date: '2026-12-27'
11	entry: forger-2011
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 924 more lines not kept]
```

```
<persisted-output>
Output too large (46.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bccf3667-c5fa-4db2-8a19-88926270a674/tool-results/bs347o24l.txt

Preview (first 2KB):
# Claims for Forger, Paydarfar & Clay (2011), "Optimal Stimulus Shapes for Neuronal Excitation",
# PLoS Computational Biology. Dataset named by the registry: PhysioNet sgamp.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md (version pilot-20, Reader). The reader did not
# look at the dataset's data or files, only its title and description on the archive.
#
# Text read. The full text as served by PubMed Central (PMC3131391, open access JATS), in
# paper/10.1371-journal.pcbi.1002089.txt (main text, Methods, legends), and the supplement Text S1
# (paper/10.1371-journal.pcbi.1002089.supp-pcbi.1002089.s003.doc). No PDF was supplied. The images of
# Figures 2 to 7 were read from the journal's website for what the text does not give (axes, ranges);
# values read from them are approximate and are marked as read from the figure. Figures S1 and S2
# (TIF) were not seen by the reader; the checker read them. Equations 1, 3 and 4 are images missing
# from the text, as is the denominator in "d . s / was used in Figure 7".
#
# Code. The paper links none. It names Matlab's bvp4c and Mathematica for the calculus of variations
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bccf3667-c5fa-4db2-8a19-88926270a674/tool-results/bhmq1k94x.txt; head -c 21000 $f
```

```
== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
the figure images, so counts printed only in figures are not held to a value.
Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
BK49's own dependence on session type could not. Cell type depends on session
type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bccf3667-c5fa-4db2-8a19-88926270a674/tool-results/bhmq1k94x.txt; tail -c +21001 $f
```

**Agent calls Bash**

```bash
head -c 24000 claims/forger-2011.yaml
```

```
ated minor; 116 SHA-256 values do not fit in the
notebook's header, so the first code cell prints them; reading only what is
needed was much slower than reading whole files into memory, as the small data
streams are scattered through each file; and the supplement's bucket gives no
object version, so it was pinned by hash.
== docs/pilot-notes/aimon-2019-01.md
# aimon-2019, Aimon et al. 2019

Four claims reproduced on the dataset and 21 blocked, 14 for insufficient
metadata and seven for missing data; the two claims on data elsewhere are
counted apart, with `s2-psf-resolution`, tested on the paper's own bead widths
in S1 Data, reproduced and `s27-two-photon-comparison` blocked, as the
two-photon data of Mann and colleagues cannot be identified. Two outcomes rest
on an assumption: `fig5-turning-components-r` and `fig5-v-precedes-lag` take
the inverted V and claw-like shapes from the colours the paper's code gives the
components, as the shapes could not be judged from the maps. The first
verification round agreed with 25 of the 27 outcomes and gave
`fig5-turning-components-r` as partially reproduced and `fig5-v-precedes-lag`
as blocked where the record had reproduced and not reproduced; the author kept
the first, and with saved checkpoint copies of the turning notebooks that
[... 282 more lines not kept]
```

```
# Claims for Forger, Paydarfar & Clay (2011), "Optimal Stimulus Shapes for Neuronal Excitation",
# PLoS Computational Biology. Dataset named by the registry: PhysioNet sgamp.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md (version pilot-20, Reader). The reader did not
# look at the dataset's data or files, only its title and description on the archive.
#
# Text read. The full text as served by PubMed Central (PMC3131391, open access JATS), in
# paper/10.1371-journal.pcbi.1002089.txt (main text, Methods, legends), and the supplement Text S1
# (paper/10.1371-journal.pcbi.1002089.supp-pcbi.1002089.s003.doc). No PDF was supplied. The images of
# Figures 2 to 7 were read from the journal's website for what the text does not give (axes, ranges);
# values read from them are approximate and are marked as read from the figure. Figures S1 and S2
# (TIF) were not seen by the reader; the checker read them. Equations 1, 3 and 4 are images missing
# from the text, as is the denominator in "d . s / was used in Figure 7".
#
# Code. The paper links none. It names Matlab's bvp4c and Mathematica for the calculus of variations
# and LabView for the stimulus.
#
# The data the paper used.
# - Preparation: squid giant axons, membrane potential and applied current. Species, sampling rate
[... 309 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 claims/forger-2011.yaml
```

```
te (V, m, n, h), started from the ends of the two
    pulses of Figure 2, changing one variable at a time and keeping a change that gives a spike with a
    lower RMS current, until a local minimum is reached; each minimum is checked by a small perturbation
    of the end state (Methods, Calculus of variations). The step sizes and the refined end states are
    not given. The step cannot matter if the search converges, which the author shows with two step
    sizes. The model readings (P1, P2, E1, E2) in the opening comment apply. RMS is over the 20 msec of
    the optimization. Reproduced when two distinct minima are found and the reduction is within
    tolerance under any of them; partially reproduced when the depolarizing one has the lower RMS
    current but the reduction is outside it.
- id: fig5b-model-matches-noise
  statement: The more optimal waveform of the Hodgkin and Huxley model closely matches the noise-derived
    optimal stimulus of the example axon.
  source: Results, Comparison of the noise and calculus of variations methods, paragraph 2; Figure 5B
  quote: This waveform compares favorably with the optimal stimulus determined from the noise analysis in
    Figure 3 , as shown in Figure 5B
  data: with_inputs
  depends_on:
  - fig4-two-phases
  - fig5a-two-minima-rms
  criterion: The depolarizing optimum of fig5a-two-minima-rms, computed from the equations in the paper
[... 199 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/forger-2011/author-report.md; ls transcripts/forger-2011 summaries | tail -40
```

```
The attempt on forger-2011 is recorded and the entry passes its checks. Of the 24 claims, 7 were reproduced, 4 partially reproduced, 2 not reproduced, and 11 are blocked because the data are missing. The final clean run took 130 s with 0 errors, and the handover package is built. Nothing is committed.

The record is `attempts/forger-2011-01.yaml` and the entry is `entries/forger-2011/`.

## 1. Outcomes

"Assumed" means the outcome rests on my rule for which spikes count (section 2).

| Claim | Outcome | Main numbers |
|---|---|---|
| `fig2b-depolarizing-rms` | not reproduced | 11% less RMS current over the same 20 msec, or 60% with each RMS over its own duration; paper 40% |
| `fig2b-oscillatory-component` | reproduced | current goes positive, negative, positive under both phi values |
| `fig2c-rebound-rms` | not reproduced | 5 to 6%, or 33%; paper 22% |
| `figs1-endogenous-similar` | reproduced | cosine 0.99 and 1.00 with phi 1; not solved with phi 1.5 |
| `fig3d-index-gaussian` | reproduced | holds under every reading |
| `fig3d-spikes-above-2sd` | reproduced, assumed | 6 of 6 spikes, in two axons |
| `fig4-two-phases` | reproduced, assumed | 2 of 2 axons; 7 of 8 with the wider spike selection |
| `fig4-peak-few-msec` | reproduced, assumed | 2.2 and 1.7 msec before the peak |
| `fig4-early-depolarization-varies` | reproduced, assumed | axon 2 has it, axon 6 does not |
| `seven-axons-confirmed` | partially reproduced, assumed | two axons, two of the four parts |
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/forger-2011; for f in $(ls *-report.md | grep -v author); do echo "== $f"; cat $f; done | head -c 28000
```

```
== claims-check-report.md
**Checker result:** `claims/forger-2011.yaml: 24 claims, 24 quotes, 0 statistical values, 0 problems`

**The file is ready for an attempt** (`ready: true`). Only `claims/forger-2011.yaml` changed, and no claim ids changed. I read the text, Text S1 and Figures 2 to 7, S1 and S2 from the journal's site. I also ran the paper's model equations to check its printed values. I did not look at the dataset.

**Changes, by claim**
- **All seven model claims** (`fig2b-depolarizing-rms`, `fig2b-oscillatory-component`, `fig2c-rebound-rms`, `figs1-endogenous-similar`, `fig5a`, `fig5b`, `fig5c`): phi = 1 is added as a reading beside the stated 1.5. The printed end state (V, m, n) follows from the equations with phi = 1, not 1.5.
- **`fig2b-depolarizing-rms`**: the criterion fixed h at the printed 0.5954, probably a misprint. The equations give 0.535, and Figure 2A also draws h well below rest. The model's own end state is added as a reading.
- **`fig2b-depolarizing-rms`, `fig2c-rebound-rms`**: mean squared current is added as a variant that does not decide the outcome (see the first open item).
- **`fig3c` (both claims)**: there is now a rule for when the example axon cannot be identified. The same-RMS check now has two readings, the last 20 msec or the whole applied stimulus.
- **`seven-axons-confirmed`**: the Gaussian histogram is added, since the paper confirms all of Figure 3B to 3D. The unsupported word "consistent" is removed.
- **`fig5c-revised-model-matches`**: the comparison with the original model now cites the Discussion.
- **`fig7a-short-excite-long-inhibit`**: the only measure, a mean over 5 to 10 msec, is not in the paper, and the paper's own figure would fail it against the early-level baseline. A second reading, based on the legend, is added.
- **`fig7b-correlations`**: the statement no longer credits the text with a conclusion about long-PSC spikes that only the figure shows.
- **`fig7c-high-ph-shapes`**: the omitted weaker fluctuation in
[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for i in 1 2 3; do cat transcripts/forger-2011/author-revise-$i-report.md; echo; echo ----; done; tail -22 transcripts/forger-2011/verifier-3-report.md; cat summaries/README.md; for s in abramson-2023 adams-2017 aimon-2019 agarwal-2018; do cat summaries/$s-01.md; echo; done; cat tools/readme_row.py | head -60; grep -n 'Reproduced\|with_inputs\|(+' README.md | head -8
```

```
The round 1 revision of `forger-2011-01` is finished. The entry re-ran cleanly (144 s, 0 errors), and the round is recorded under `verifications`. The 24 claims now stand at 6 reproduced, 4 partially reproduced, 4 not reproduced and 10 blocked.

**Outcomes that changed**

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig5b-model-matches-noise` | partially reproduced | not reproduced | One of two axons matches. The criterion needs more than half and gives no partial credit. The verifier gave this outcome. |
| `fig4-balanced-ratio` | blocked | partially reproduced | The criterion gives partial credit for one half, and the median ratio for balanced currents is 0.71, inside 0.4 to 1.1. The verifier gave this outcome. |
| `fig4-early-depolarization-varies` | reproduced | not reproduced | The verifier had called this "reproduced by the letter" but doubted axon 6. Measured from the trough just before the spike, both axons have the early phase, so none lacks it. |

The third change goes against the verifier's stated outcome and rests on a choice of which trough counts as the hyperpolarization. Every reading is shown, and some still give "reproduced", so round 2 should look at it closely.

**Corrected**
- **Upstroke search:** it could not get closer than 0.32 msec to the peak. It now runs up to the peak, and starts fall 0.16 to 0.48 msec before it.
- **Wording:** I fixed the text on the unsolved printed end state, the perturbed searches, phi 1.5 in the Text S1 test, and trials taken one at a time.
- **Dependence on the spike rule:** the conclusions now say which outcomes depend on it, and that the recordings rest on six spikes in two axons.

**Added**
- **Spike checks:** the six deciding spikes are the same at all nine detector settings. Their voltage traces show no missed spike in the silences before them.
- **Noise limits:** plots and times for the nine rare-spike trials.
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d),len(d),list(d)[:5] if isinstance(d,dict) else d[0])
def w(o,p=''):
    if isinstance(o,dict):
        if any(isinstance(v,str) and ('sgamp' in v.lower() or 'squid' in v.lower()) for v in o.values()) or any('sgamp' in k.lower() for k in o): print(p,json.dumps({k:v for k,v in o.items() if 'sgamp' in k.lower() or not isinstance(v,(dict,list))} ,indent=1)[:3000])
        for k,v in o.items(): w(v,p+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'/'+str(i))
w(d)
E
git status --short; ls targets; grep -rln sgamp targets
```

```
<class 'dict'> 5 ['schema_version', 'generated', 'source', 'counts', 'targets']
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
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B12 -A25 'sgamp' targets/physionet.json | cut -c1-600 | head -80; grep -c catalystneuro targets/physionet.json; ls -ld scripts; for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | grep -v '/\(abr\|ada\|aga\|aim\|aks\)' | head -400); do grep -l -i 'physionet' $f; done | head -5
```

```
60466-   "papers": [
60467-    {
60468-     "doi": "10.1162/netn_a_00367",
60469-     "title": "Impaired brain-heart axis in focal epilepsy: Alterations in information flow and implications for seizure dynamics",
60470-     "relation": "given",
60471-     "resource_type": "JournalArticle",
60472-     "preprint": false
60473-    }
60474-   ],
60475-   "catalystneuro": []
60476-  },
60477-  {
60478:   "id": "sgamp",
60479-   "name": "Squid Giant Axon Membrane Potential",
60480:   "url": "https://physionet.org/content/sgamp/1.0.0/",
60481-   "doi": "10.13026/c25c73",
60482-   "published_version": "1.0.0",
60483-   "core_doi": "",
60484-   "versions": [
60485-    "1.0.0"
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json
d=json.load(open('targets/physionet.json'))
def w(o):
    if isinstance(o,dict):
        if o.get('id')=='sgamp': print({k:v for k,v in o.items() if k not in('files',)})
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)"
```

```
{'id': 'sgamp', 'name': 'Squid Giant Axon Membrane Potential', 'url': 'https://physionet.org/content/sgamp/1.0.0/', 'doi': '10.13026/c25c73', 'published_version': '1.0.0', 'core_doi': '', 'versions': ['1.0.0'], 'version_dois': ['10.13026/c25c73'], 'resource_type': 'Database', 'access_policy': 'Open', 'dua': None, 'published': '2016-04-15', 'license': 'Open Data Commons Attribution License v1.0', 'description': 'The SGAMP database contains single-unit neuronal recordings of North Atlantic squid (Loligo pealei) giant axons in response to stimulus currents. The membrane potential and stimulus current are given for a total of 170 trials across 8 different axons.', 'asset_count': 343, 'size_gb': 0.9454, 'data_standards': ['WFDB', 'no extension', 'ods', 'text'], 'checksums': {'url': 'https://physionet.org/files/sgamp/1.0.0/SHA256SUMS.txt', 'sha256': '2aef9d09de84c7a662289e2dba66ea63bd9cd574ad1b268354a006897d75a40f'}, 'readme': False, 'code': [], 'species': [], 'approaches': [], 'keywords': ['neuroelectric', 'neuron'], 'papers': [{'doi': '10.1371/journal.pcbi.1002089', 'title': 'Optimal Stimulus Shapes for Neuronal Excitation', 'relation': 'given', 'resource_type': 'JournalArticle', 'preprint': False}], 'catalystneuro': []}
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.txt <<'E'
Three claims reproduced on the dataset, two partially and two not reproduced, and nine blocked for missing data; the three claims that also use the computed model (`with_inputs`) are counted apart, with `fig5c-revised-model-matches` partially reproduced, `fig5b-model-matches-noise` not reproduced and `fig6b-inhibitory-matches-second-optimum` blocked, and so are the five on the model alone (`data: elsewhere`), with two reproduced, one partially and two not reproduced. Seven outcomes rest on an assumption, the rule for which spikes enter an average, as the axons of the dataset also fire on their own, which the paper does not foresee: only trials with 0.05 to 1 Hz are used, and from them the spikes that follow at least 50 msec of silence. The first verification round agreed with 22 of the 24 outcomes and gave `fig5b-model-matches-noise` as not reproduced and `fig4-balanced-ratio` as partially reproduced where the record had partially reproduced and blocked; the author took both, and on the verifier's doubt about axon 6 also changed `fig4-early-depolarization-varies` from reproduced to not reproduced. The second round agreed with all 24, with `fig4-two-phases` only provisionally; the author then proposed changing that claim from reproduced to not reproduced, and a third round reviewed it alone and agreed. It pins version 1.0.0. The paper, Forger, Paydarfar and Clay, "Optimal Stimulus Shapes for Neuronal Excitation" (PLoS Computational Biology, doi:10.1371/journal.pcbi.1002089), looks for the stimulus that evokes a spike with the least current, by averaging the noise current before rare spikes in squid giant axons and by the calculus of variations in the Hodgkin and Huxley model, and compares the two. The claims were written from the full text, Text S1 and the figures; the paper links no code. The similarity index, the shape of the average before a spike and its match to the model could be tested; the replayed average, the rectangular pulses and model waveforms of equal RMS current, the 100 sec example trial, inhibitory currents alone, 20 msec currents and raised pH could not. The tests on recordings rest on six spikes, four in axon 2 and two in axon 6, where the paper has seven axons, and whether any axon is one of the paper's seven cannot be settled from the archive. The index is near Gaussian under every reading, and all six spikes exceed 2 SD, though random times do as well in 49 to 58% of repeats for axon 6, so only axon 2 is a real test. The two phases fail because two of the four spikes of axon 2 follow the same stretch of noise: counted once, its trough is 1.81 SEM below zero against the 2 SEM required, where it is 2.83 with every spike counted, and the record calls this weak evidence against the paper. The early depolarizing phase is in both axons, where the paper has it in some and not in others, and that outcome would be reversed under other readings. The depolarizing optimum of the model matches axon 2 (cosine 0.85 to 0.86 with phi 1.5 and the maxima aligned) and not axon 6; the revised model matches axon 2 better, but its early phase, 0.107 of the late maximum, does not fall below 0.1. On the model alone, the optimized stimuli use 11.5% and 4.5% less RMS current than the depolarizing and hyperpolarizing pulses over the same 20 msec (phi 1.5), against about 40% and 22%, and no reading comes within tolerance; the depolarizing optimum has 55.2% less than the hyperpolarizing one, against 38%. Round 1 also found that the search for the upstroke stopped 0.32 msec before the peak, which was fixed, and round 2 found the repeated stretch in axon 2 and seven sentences that the outputs did not support, which were corrected. The author asked a reader no questions. The author's work took from 22:23 to about 22:50 UTC, and the notebook ran in 130 s at first and 144 s after round 1. The solver did not reach the printed end state of the depolarizing pulse, a first search of the revised model settled on a poor solution and was replaced, and the first check of the record failed on missing `inputs`, which were added.

The dataset holds the conditions of the 2006 paper that the archive names as its source, not most of those of this paper, which the archive lists as also using it: there are no trials with inhibitory currents only, with 20 msec currents, with a replayed average or model waveform, with rectangular pulses of equal RMS current or with a stated raised pH, and no 100 sec trial, so ten of the 24 claims cannot be tested and two others only in part (major). Most trials replay one of two noise stimuli, which neither the trial table nor the project page says (major): of 160 noise trials longer than 2.1 sec, 56 share one stimulus and 53 another, across several axons, and in 115 of the 116 trials longer than 10.25 sec the first 250 msec of the noise come again later in the trial, in 112 of them after 10.004 sec. Trials, axons and spikes are therefore not independent samples of the noise, and pooling them as if they were understates the error of an average. The other findings on the data are minor. The voltage channel of trial 1.10 does not follow the axon, staying between -42.0 and -39.7 mV under a stimulus that gives over 1,100 spikes in trials 1.08 and 1.09, and nothing marks it as unusable. The RMS currents in `Irms.txt` differ from the traces by more than 3% in seven trials; trial 2.07 is listed as 2.450 uA/cm2 and measures 2.161. The trial table labels the pulse trials as 25 uA/cm2, while the stimulus channel holds pulses of 5 uA/cm2 in five of the seven and 10 uA/cm2 in two. In the paper, the Methods set phi to 1.5, but the printed end of the 4 msec pulse is what the equations give with phi 1, and the printed h (0.5954) is close to its resting value where the equations give 0.535; the mean Poisson rate is 1 per msec in the legend of Figure 3 and 10 per msec in the Methods, with which the trial table agrees; and the Methods give 10 sec periods where the Results give a 100 sec trial. The questions put to the paper's authors are which spikes enter an average when an axon also fires on its own, whether spikes on a repeated stretch of noise were counted separately, when an early depolarizing phase counts as apparent and which of two troughs is the hyperpolarization, how the waveforms of Figure 5B were aligned, what the reductions of about 40% and 22% measure, and which phi was used for Figures 2, 5, S1 and S2.

The author's points on the protocol: a claim that depends on a blocked claim must be blocked, but the criterion of `seven-axons-confirmed` allows a partial test, and the criterion was followed; it has no rule for a test that passes on very few samples, and how often random times pass was reported; for readings listed in a criterion, "matches under any" and "the outcome they all give" conflict, and one reading was adopted as an assumption where the criterion did not say; the optimized stimulus always uses less current than the pulse, so a weaker effect means little, and `fig2b-depolarizing-rms` and `fig2c-rebound-rms` were recorded as not reproduced; the checker requires `inputs` for `data: elsewhere` even when no data are used, and the source of the equations was listed; it is unclear whether a near condition, 10 msec currents for 20 msec, can test a claim, and those claims were blocked with the substitute shown; and listing the hash of each of over 300 files in the notebook's header is impractical, so the header gives the hash of the checksum list and a cell prints the first 16 characters for each file.
E
(echo '# forger-2011, Forger et al. 2011'; echo; fmt -w 79 $TMPDIR/n.txt) > docs/pilot-notes/forger-2011-01.md
cat > summaries/forger-2011-01.md <<'E'
The paper's main findings could be tested only in part in this data, with mixed results. As reported, the current before each spike closely resembled the optimal stimulus derived from noise, but its two-phase shape and its match to the Hodgkin-Huxley model did not hold across axons, most likely because only six spikes in two axons were usable. Whether that stimulus evokes a spike where equally strong rectangular pulses fail could not be tested, nor could the effects of inhibitory-only input, longer currents or raised pH, because those trials are not in the dataset. In the model itself, optimized stimuli saved current, but not by the reported amounts, and the paper leaves open how the saving was measured.
E
cat docs/pilot-notes/forger-2011-01.md; wc -w summaries/forger-2011-01.md docs/pilot-notes/forger-2011-01.md; grep -niE '—|rather|\*\*' summaries/forger-2011-01.md docs/pilot-notes/forger-2011-01.md; git status --short docs summaries attempts claims entries
```

```
# forger-2011, Forger et al. 2011

Three claims reproduced on the dataset, two partially and two not reproduced,
and nine blocked for missing data; the three claims that also use the computed
model (`with_inputs`) are counted apart, with `fig5c-revised-model-matches`
partially reproduced, `fig5b-model-matches-noise` not reproduced and
`fig6b-inhibitory-matches-second-optimum` blocked, and so are the five
on the model alone (`data: elsewhere`), with two reproduced, one partially
and two not reproduced. Seven outcomes rest on an assumption, the rule for
which spikes enter an average, as the axons of the dataset also fire on
their own, which the paper does not foresee: only trials with 0.05 to 1 Hz
are used, and from them the spikes that follow at least 50 msec of silence.
The first verification round agreed with 22 of the 24 outcomes and gave
`fig5b-model-matches-noise` as not reproduced and `fig4-balanced-ratio`
as partially reproduced where the record had partially reproduced and
blocked; the author took both, and on the verifier's doubt about axon 6
also changed `fig4-early-depolarization-varies` from reproduced to not
reproduced. The second round agreed with all 24, with `fig4-two-phases`
only provisionally; the author then proposed changing that claim from
reproduced to not reproduced, and a third round reviewed it alone and
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/^and that outcome would be reversed under other readings\. The depolarizing$/and that outcome would be reversed under some other readings. The depolarizing/' docs/pilot-notes/forger-2011-01.md && grep -n 'some other readings' docs/pilot-notes/forger-2011-01.md; awk 'length>80' docs/pilot-notes/forger-2011-01.md
```

```
42:and that outcome would be reversed under some other readings. The depolarizing
```

**Agent**

# forger-2011, Forger et al. 2011

Three claims reproduced on the dataset, two partially and two not reproduced, and nine blocked for missing data; the three claims that also use the computed model (`with_inputs`) are counted apart, with `fig5c-revised-model-matches` partially reproduced, `fig5b-model-matches-noise` not reproduced and `fig6b-inhibitory-matches-second-optimum` blocked, and so are the five on the model alone (`data: elsewhere`), with two reproduced, one partially and two not reproduced. Seven outcomes rest on an assumption, the rule for which spikes enter an average, as the axons of the dataset also fire on their own, which the paper does not foresee: only trials with 0.05 to 1 Hz are used, and from them the spikes that follow at least 50 msec of silence. The first verification round agreed with 22 of the 24 outcomes and gave `fig5b-model-matches-noise` as not reproduced and `fig4-balanced-ratio` as partially reproduced where the record had partially reproduced and blocked; the author took both, and on the verifier's doubt about axon 6 also changed `fig4-early-depolarization-varies` from reproduced to not reproduced. The second round agreed with all 24, with `fig4-two-phases` only provisionally; the author then proposed changing that claim from reproduced to not reproduced, and a third round reviewed it alone and agreed. It pins version 1.0.0. The paper, Forger, Paydarfar and Clay, "Optimal Stimulus Shapes for Neuronal Excitation" (PLoS Computational Biology, doi:10.1371/journal.pcbi.1002089), looks for the stimulus that evokes a spike with the least current, by averaging the noise current before rare spikes in squid giant axons and by the calculus of variations in the Hodgkin and Huxley model, and compares the two. The claims were written from the full text, Text S1 and the figures; the paper links no code. The similarity index, the shape of the average before a spike and its match to the model could be tested; the replayed average, the rectangular pulses and model waveforms of equal RMS current, the 100 sec example trial, inhibitory currents alone, 20 msec currents and raised pH could not. The tests on recordings rest on six spikes, four in axon 2 and two in axon 6, where the paper has seven axons, and whether any axon is one of the paper's seven cannot be settled from the archive. The index is near Gaussian under every reading, and all six spikes exceed 2 SD, though random times do as well in 49 to 58% of repeats for axon 6, so only axon 2 is a real test. The two phases fail because two of the four spikes of axon 2 follow the same stretch of noise: counted once, its trough is 1.81 SEM below zero against the 2 SEM required, where it is 2.83 with every spike counted, and the record calls this weak evidence against the paper. The early depolarizing phase is in both axons, where the paper has it in some and not in others, and that outcome would be reversed under some other readings. The depolarizing optimum of the model matches axon 2 (cosine 0.85 to 0.86 with phi 1.5 and the maxima aligned) and not axon 6; the revised model matches axon 2 better, but its early phase, 0.107 of the late maximum, does not fall below 0.1. On the model alone, the optimized stimuli use 11.5% and 4.5% less RMS current than the depolarizing and hyperpolarizing pulses over the same 20 msec (phi 1.5), against about 40% and 22%, and no reading comes within tolerance; the depolarizing optimum has 55.2% less than the hyperpolarizing one, against 38%. Round 1 also found that the search for the upstroke stopped 0.32 msec before the peak, which was fixed, and round 2 found the repeated stretch in axon 2 and seven sentences that the outputs did not support, which were corrected. The author asked a reader no questions. The author's work took from 22:23 to about 22:50 UTC, and the notebook ran in 130 s at first and 144 s after round 1. The solver did not reach the printed end state of the depolarizing pulse, a first search of the revised model settled on a poor solution and was replaced, and the first check of the record failed on missing `inputs`, which were added.

The dataset holds the conditions of the 2006 paper that the archive names as its source, not most of those of this paper, which the archive lists as also using it: there are no trials with inhibitory currents only, with 20 msec currents, with a replayed average or model waveform, with rectangular pulses of equal RMS current or with a stated raised pH, and no 100 sec trial, so ten of the 24 claims cannot be tested and two others only in part (major). Most trials replay one of two noise stimuli, which neither the trial table nor the project page says (major): of 160 noise trials longer than 2.1 sec, 56 share one stimulus and 53 another, across several axons, and in 115 of the 116 trials longer than 10.25 sec the first 250 msec of the noise come again later in the trial, in 112 of them after 10.004 sec. Trials, axons and spikes are therefore not independent samples of the noise, and pooling them as if they were understates the error of an average. The other findings on the data are minor. The voltage channel of trial 1.10 does not follow the axon, staying between -42.0 and -39.7 mV under a stimulus that gives over 1,100 spikes in trials 1.08 and 1.09, and nothing marks it as unusable. The RMS currents in `Irms.txt` differ from the traces by more than 3% in seven trials; trial 2.07 is listed as 2.450 uA/cm2 and measures 2.161. The trial table labels the pulse trials as 25 uA/cm2, while the stimulus channel holds pulses of 5 uA/cm2 in five of the seven and 10 uA/cm2 in two. In the paper, the Methods set phi to 1.5, but the printed end of the 4 msec pulse is what the equations give with phi 1, and the printed h (0.5954) is close to its resting value where the equations give 0.535; the mean Poisson rate is 1 per msec in the legend of Figure 3 and 10 per msec in the Methods, with which the trial table agrees; and the Methods give 10 sec periods where the Results give a 100 sec trial. The questions put to the paper's authors are which spikes enter an average when an axon also fires on its own, whether spikes on a repeated stretch of noise were counted separately, when an early depolarizing phase counts as apparent and which of two troughs is the hyperpolarization, how the waveforms of Figure 5B were aligned, what the reductions of about 40% and 22% measure, and which phi was used for Figures 2, 5, S1 and S2.

The author's points on the protocol: a claim that depends on a blocked claim must be blocked, but the criterion of `seven-axons-confirmed` allows a partial test, and the criterion was followed; it has no rule for a test that passes on very few samples, and how often random times pass was reported; for readings listed in a criterion, "matches under any" and "the outcome they all give" conflict, and one reading was adopted as an assumption where the criterion did not say; the optimized stimulus always uses less current than the pulse, so a weaker effect means little, and `fig2b-depolarizing-rms` and `fig2c-rebound-rms` were recorded as not reproduced; the checker requires `inputs` for `data: elsewhere` even when no data are used, and the source of the equations was listed; it is unclear whether a near condition, 10 msec currents for 20 msec, can test a claim, and those claims were blocked with the substitute shown; and listing the hash of each of over 300 files in the notebook's header is impractical, so the header gives the hash of the checksum list and a cell prints the first 16 characters for each file.

---

The paper's main findings could be tested only in part in this data, with mixed results. As reported, the current before each spike closely resembled the optimal stimulus derived from noise, but its two-phase shape and its match to the Hodgkin-Huxley model did not hold across axons, most likely because only six spikes in two axons were usable. Whether that stimulus evokes a spike where equally strong rectangular pulses fail could not be tested, nor could the effects of inhibitory-only input, longer currents or raised pH, because those trials are not in the dataset. In the model itself, optimized stimuli saved current, but not by the reported amounts, and the paper leaves open how the saving was measured.

## End of run

16 turns, 1 minutes, $1.10 at API prices, result: success.
