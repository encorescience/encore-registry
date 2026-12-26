# Report: filzmayer-2020 on SPARC:124, version 2

All 39 claims are blocked. The dataset holds one voltage trace for each of 158 pig neurons, and it lacks the labels and measurements the claims need. The entry passes its checks (0 errors), runs cleanly, and the handover is built. I have not verified my own work.

## 1. Outcomes

| Claims | Outcome | Reason |
|---|---|---|
| fig1a, fig1b, fig2a, fig2b (counts and burst frequency by region) | blocked, `metadata_insufficient` | No proximal or distal label |
| no-age-effect-responsiveness | blocked, `metadata_insufficient` | The criterion needs a within-region test; pooled comparison shown |
| fig1-compression-reproducible, fig2-stretch-reproducible | blocked, `data_missing` | One recording per neuron |
| compression-sensitive-percent, stretch-sensitive-percent | blocked, `data_missing` | No neuron totals |
| stretch-area-change, fig3a, fig3b, similar-distortion-nonresponders | blocked, `data_missing` | No neuron areas or non-responders |
| fig4 (3 claims) | blocked, `data_missing` | No ganglion has both stimuli |
| Staining, neuron counts and NOS (13 claims) | blocked, `data_missing` | No immunohistochemistry |
| Human (9 claims), pig-human-comparable | blocked, `data_missing` | No human recordings |

**Age claim, with regions pooled:**
- **Responsive neurons per ganglion:** no difference between age groups (compression p = 0.133, stretch p = 0.927).
- **Burst frequency under compression:** no difference at any of 14 spike-detector settings.
- **Burst frequency under stretch:** higher at 24 weeks at every setting. It is significant at 3 of 14 settings per neuron and 1 of 14 per ganglion.

## 2. The dataset, assumptions and questions

**Findings about the data** (12 findings in the record, 10 about the data; the primary files are identical in versions 1 and 2):
- **Critical:** `sub-20190912_G1` and `sub-20190912_G2` hold the same trace, with different stretch marks.
- **Major:**
  - There is no region label.
  - Repeat applications and neuron totals are missing.
  - Areas, staining, paired ganglia and human data are missing.
  - `subject_id` identifies a ganglion, not a pig: there are 54 ids, against at most 46 pigs in the paper.
  - The compression mark lasts 400 ms at 1.25 kHz, but the stated injection is 500 ms.
- **Minor:**
  - Two files are dated differently from their folders.
  - There are 29 compression and 24 distinct stretch ganglia, against 31 and 26 in the paper.
  - How the deposited neurons were chosen is not stated.
  - The legend calls raw intensities "change in fluorescence", and all pigs are listed as adult.

**Assumptions**, used only in the pooled age comparison:
- The spike detection rule is mine.
- Each trace is taken as one responsive neuron.

I looked at the pooled p-values while developing the detector. The record describes the settings tried.

**Questions for the paper's authors:**
- Which region is each ganglion from?
- Which application is each trace from?
- How were spikes detected, and how was the duration of discharge bounded?

I asked the reader no questions.

## 3. Points where the protocol was unclear

1. It does not say what to do when a criterion needs two readings and the data allow only one. I blocked the claim and showed the reading that runs. A verifier could prefer a tested outcome resting on an assumption.
2. It has no rule for a paper that leaves signal processing open, such as spike detection. I ran a grid of settings and reported all of them.
3. It does not say how to choose between `data_missing` and `metadata_insufficient` when both apply. I used `metadata_insufficient` where the traces exist but cannot be assigned, and named the other gaps in the notes.
4. It does not describe an entry with no testable claim. I kept the notebook for the data checks and the pooled comparison.
5. The SPARC guide asks for each file's SHA-256 in the header, which makes a 55-row table here. I included it, and the helper also checks the hashes.
6. The severity table rates a scale that is off by a small factor as `major` and a wrong unit as `minor`. The compression mark fits neither well; I chose `major`.

## 4. Runtime and failures

The notebook runs in 17 s, and the work finished at 17:00 UTC. No run of the notebook failed. Two mistakes in early drafts, a wrong regular expression and a wrong claim count, were fixed before the final run. The protocols.io API needs a login, so I read the dataset's two protocols from their public PDFs.

The files are `entries/filzmayer-2020/` and `attempts/filzmayer-2020-01.yaml`. Nothing was committed, and the claims file is unchanged.
