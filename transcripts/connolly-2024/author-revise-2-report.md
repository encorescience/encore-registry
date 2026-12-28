# Revision after round 2: connolly-2024-01

**Outcomes:** nothing changed. All 20 claims stay `blocked`, `data_missing`. The verifier agreed with all 20, and I propose no changes. The clean run passed in 325 s, the entry's checks give 0 errors, and the block counts are the same as before.

## Corrected or added
- **Search for the GIN recordings:** the notebook now shows the DANDI and Zenodo searches that nine notes cited without an output. They found no other deposit. The one other penicillin seizure dandiset (001069) has only 2000 Hz recordings, and the GIN recordings were at 500 Hz.
- **Dandiset description:** it is now printed, and it does cover both cohorts.
- **Analog inputs (finding 4):** the statement was too broad. `ainp1`, `ainp2` and `ainp4` pulse in the 26 blocks and the four files with sustained stimulation. In the eight other files with over 3000 pulses, `ainp1` stays flat throughout and `ainp2` around the longest run of pulses. The ranges are now printed in the cell that finding points to.
- **2020-10-26-001 (finding 5):** this file is now listed as stimulation the paper does not describe. Its trains start every 20.0 s for about 6 min, confirmed with a scan up to 40 s.
- **Days with a single pulse rate:** the text now says that two of the three days have only 31 Hz blocks, which could be two settings.
- **Dory as EPC 2:** this is now listed as an assumption among the deviations.
- **File overlap check:** it now counts gaps inside split files. The result is the same, with a shortest gap of 0.6 s between files.
- **README:** the run time that could not be checked is gone.

## Critical finding
The verifier agreed that finding 6, the 78 draft recordings deposited twice, is `critical`, so I kept the rating. The notebook now also shows that the published version has no copies: its 117 files have 117 different start times and 117 different lists of chunk sizes.

Round 2 is recorded under `verifications`, with a reason and response for each claim and for finding 6.

## Not done
- **Criterion of `epc-sessions-blocks`:** it does not say what happens when an animal is missing. I left it alone because authors cannot change criteria. I put no question to a reader, because the verifier found no misreading of the paper that changes how a claim is judged.
- **Open for the paper's authors:** which 31 Hz blocks are Wide Ring and which Dual Ring, and which days were penicillin sessions. The files cannot settle either, and both are in the record as questions.
- **Files under `tools/`:** three were already modified when this run started. I did not touch them, so check them before the workflow commits.
