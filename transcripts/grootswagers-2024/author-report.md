The reproduction of doi:10.1371/journal.pcbi.1011760 on ds004357 (snapshot 1.0.1) is finished: all 33 claims are `reproduced`, and one of them depends on an assumption about the EEG reference. `entry.py check` gives 0 errors, both notebooks passed the clean run, and the handover is written. Nothing was committed and no claim was changed. I did not verify my own work.

## 1. Outcome per claim

Times are in ms. "Subsets" are the 120 leave-two-participants-out subsets, and BF is the Bayes factor.

| Claim | Outcome | Main result |
|---|---|---|
| fig2a-features-decodable | reproduced | All four features at both rates; orientation starts after 90 ms, as in Table 1 |
| table1-feature-onsets | reproduced | 8 of 8 within tolerance, 7 equal |
| table1-feature-peaks | reproduced | 8 of 8 within tolerance, 7 equal |
| fig2a-peak-order | reproduced | Holds at both rates in 120 of 120 subsets |
| fig2a-orientation-weakest | reproduced | Peak 0.266 and 0.263; lowest in 16 of 16 participants |
| fig2a-onset-overlap | reproduced | The three intervals share 72 ms |
| fig2a-20hz-later-onset | reproduced | 72 to 80 for colour and contrast |
| fig2a-peaks-same-across-rates | reproduced | Differences of 4, 0, 0 and 0 |
| fig2a-higher-accuracy-667 | reproduced | All four features |
| fig2a-central-occipital | reproduced | 16 of 16 maps (wider channel set), 15 of 16 (narrower) |
| fig2a-double-peak | reproduced | All four features at both rates |
| fig2b-two-stages | reproduced | 4 of 4 features in reading (b), 2 of 4 in (a) |
| fig3-individual-subjects | reproduced | 15 participants for orientation, 16 for the others |
| disc-prolonged-decoding | reproduced | Reading (c) holds; (a) and (b) each fail in one case |
| fig4-colour-contrast-by-sf | reproduced | All marked pairs have BF above 10 |
| fig4-sf-contrast-by-colour | reproduced | Full pattern |
| fig4-sf-by-contrast | reproduced | 0.385 falls to 0.331 |
| fig4-colour-not-by-contrast | reproduced | Largest BF 0.18 |
| fig4-no-orientation-interactions | reproduced, `assumed` | 0 of 36 pairs as recorded (largest BF 6.9); 1 of 36 with the average reference |
| fig4-orientation-above-chance | reproduced | 12 of 12 above 0.25; BF above 10 in 9 |
| s6-interactions-20hz | reproduced | All five directions |
| fig5b-conjunctions-reliable | reproduced | Onsets 88, 84, 80 and 104 |
| fig5b-orientation-conjunctions-absent | reproduced | No sustained evidence for either |
| table1-conjunction-onsets | reproduced | 9 of 9 equal |
| table1-conjunction-peaks | reproduced | 12 of 12 equal |
| fig5b-onset-progression | reproduced | 117 of 120 subsets |
| fig5b-conjunction-onset-later | reproduced | 8 to 16 later |
| fig5b-sf-colour-peak-later | reproduced | 8 later |
| disc-conjunction-shorter | reproduced | 4 of 4 |
| methods-models-orthogonal | reproduced | r = -0.008 and -0.007 |
| fig6b-behaviour-feature-models | reproduced | r = 0.567, 0.497, 0.118 and 0.054 |
| fig6d-neural-behaviour-timing | reproduced | 80, 84, 108 and 112, all equal |
| fig6d-neural-behaviour-sustained | reproduced | 268 at 6.67 Hz; only 104 at 20 Hz |

Where a claim could be read in more than one way, its notebook section and notes show each reading.

## 2. Dataset, assumptions and questions

**Dataset**
- **sub-02 event table (critical):** `events.tsv` lists sequences 0 to 59, but the recording holds 20 to 79. With its labels no feature can be decoded. I took the correct rows from the authors' deposited epochs.
- **Deposited epochs (major):** those of sub-07 to sub-16 have an average reference and an extra "Cz" channel. This is not documented; sub-01 to sub-06 are as recorded.
- **Smaller problems:**
  - The EEG sidecar gives 63 channels and a Cz reference. The recordings have 127 channels, and the paper names FCz.
  - Event durations are in milliseconds, and the `sample` column is not described.
  - There are no channel or electrode files.
  - Stimulus logs are missing for sub-01 to sub-05.
  - sub-02 has 60 whole sequences where the paper describes 80.

**Assumption:** I used the data as recorded, because the Methods name no other reference. I ran the average-reference version too. Only `fig4-no-orientation-interactions` changes; it would then be not reproduced (BF 12.6).

**Question for the paper's authors:** which EEG reference did the reported analyses use, and why do the deposited epochs of ten participants have an average reference?

**Paper and code:**
- The Results say "below 90 ms", but Table 1 gives 92 and 96 for orientation.
- The Discussion's start of about 100 ms at 20 Hz differs from 72 and 80 in Table 1.
- The time generalisation script uses two folds where the Methods imply leaving one sequence out.
- One statistics script uses 0.5 as chance where it should be 0.25.

**Outside input:** the behavioural judgements are not in the dataset. I read them from the paper's code repository at a fixed commit.

**Questions asked to a reader:** none.

## 3. Points where the protocol was unclear, wrong or missing

1. **Paper and deposited derivatives disagree.** It does not say which one is "the paper's method". I followed the Methods, ran both, and recorded the assumption.
2. **`assumed` when only a variant changes the outcome.** It was unclear whether the flag applies. I set it on the one claim affected.
3. **Wrong event tables.** There is no rule for labels that can be repaired from the dataset's own derivatives. I used the repaired rows and recorded a finding and a deviation.
4. **Developing on a subset.** This does not suit group statistics that need every participant. I developed on cached results from all 16.
5. **Text edits void the clean run.** Any edit costs another run of about 56 minutes. I finished the text first and left the entry unchanged afterwards.
6. **Listing the `id` of every file read.** This is long for 16 participants, so the notebooks print it.
7. **OpenNeuro advice.** It does not cover parallel range requests or reading HDF5 derivatives remotely. I wrote helpers for both.

## 4. Runtime and failures

- **Clean run:** 37 minutes for the decoding notebook and 19 for the similarity notebook. `entry.yaml` lists 35 and 25.
- **Whole attempt:** about four hours, from 12:26 to 16:23 UTC.
- **Failures during development, all fixed:**
  - The fast solver did not converge for sub-05, sub-09 and sub-14, so a direct solution is used there.
  - One scratch script timed out.
  - Competing threads slowed the computation.
  - The attempt file was first written as invalid YAML.
- **Nothing failed in the final run.**

The attempt record is `attempts/grootswagers-2024-01.yaml`, the entry is in `entries/grootswagers-2024/`, and the handover is in `executed/grootswagers-2024/handover`.
