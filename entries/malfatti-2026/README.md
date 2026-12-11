# Malfatti, Velica et al. (2026) from dandiset 002056

Tests the findings of [Malfatti, Velica et al. (2026)](https://doi.org/10.7554/elife.109286) that can
be tested on [DANDI:002056](https://dandiarchive.org/dandiset/002056/0.261113.1541), version
0.261113.1541. The dandiset holds DeepLabCut tracking of a single pellet prehension task for a
behaviour-only learning group (13 mice), an LFP group (11 mice, one LFP channel, sessions 8 to 13)
and a miniscope group (7 mice, sessions 1, 2, 5 and 6), with the miniscope recordings as raw video.

| Claim | Outcome |
|---|---|
| Genotype had no effect on prehension counts or success ratio in the learning group | Reproduced |
| Training session affected prehension counts and success ratio | Reproduced |
| Prehensions within 2 s of another, more often for failed ones (percentages per session) | Partially reproduced |
| CLZ raised the success ratio of Cre+ mice in the LFP group, not of controls | Reproduced |
| Theta and low theta power higher in Cre+ mice around prehensions | Not reproduced |
| High theta power higher on successful prehensions | Not reproduced |
| Gamma effects in session 13 (genotype and accuracy) | Not reproduced, on an assumption (only the LFP files whose clock is shown to match the tracking) |
| LFP power outside prehensions: genotype by session interactions | Not reproduced |
| Calcium imaging and assembly findings (21 claims) | Blocked: too large (no cell traces, raw video only) |
| c-Fos validation, caspase ablation and its behaviour (5 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data (shown in the notebook's data check): subject and session counts by group
and genotype; tracking rate, duration, position and likelihood ranges; LFP rate, duration, start
times and values; the clock shared by tracking and LFP (prehension-triggered LFP with the onsets
shifted by -20 to 20 s); the paper's own classification code (ReachClassify, run on twelve files,
gives the same classes as this entry's port); the contents of the miniscope files; and duplicate recordings.

What was found about the dataset: the learning group's Session6 file is an exact copy of its
Session5 file in all 13 mice; in four of the six control mice of the LFP group, the tracking and the
LFP are on different clocks (where the offset can be measured, the LFP leads by 6.75 to 8.75 s), so
their prehension-locked LFP is misplaced; on the files' clock they have the lowest low gamma power
around prehensions in session 13 and Cre+ gamma power comes out higher, while the two controls whose
clock is established show no genotype difference, too few to show that the offset makes it; the
miniscope files hold raw video only; one session's
tracking is 20 s long; LFP values labelled volts are microvolts, one channel per file, described only as "All accepted MOp5 channels"; the frame size of the tracked video is not given;
and several metadata fields (sex, session dates, one genotype) are wrong or placeholders. The attempt
record, with the reasons and the differences from the paper's method, is
[`attempts/malfatti-2026-02.yaml`](../../attempts/malfatti-2026-02.yaml).

- `reproduce_malfatti_2026.ipynb`: the analysis. It took 22 minutes in the last run, most of it streaming the
  tracking of 224 files and the LFP of 33.
- `malfatti.py`: streaming, prehension detection and the port of the paper's prehension
  classification, LFP band power, the clock check, the mixed ANOVA and the ANOVA-type statistic (as nparLD computes it). Other notebooks on this
  dandiset can import it.
