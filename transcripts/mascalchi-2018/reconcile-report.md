The reconciliation of `mascalchi-2018-02` with `mascalchi-2018-01` is written. `entry.py check` gives 0 errors, both notebooks passed a clean run, and nothing is committed. No verifier has reviewed `-02`, despite the brief saying both attempts had been through verification.

## 1. Was the author blind?
I set `blind: false`. The author run, which made every outcome, number and finding, saw nothing of `-01`. The later `author-revise-2` run did: `-01`'s transcripts were still in the folder, so it read that attempt's verifier and revision reports, including outcomes and numbers. It noticed and changed nothing; its commit adds only its own transcript and report.

## 2. Earlier findings
All ten are still present. Four were not reported blind, so I checked them in `earlier_findings.ipynb` and added them as `on_prompt`.

| Earlier | Subject | Status | Now |
|---|---|---|---|
| 1 | No clinical data | still present | 1 |
| 2 | The two visits' diffusion images differ | still present, added | 8 |
| 3 | `sub-SCA206` has 11 of 15 directions | still present | 2 |
| 4 | Intervals differ from the paper | still present | 3 |
| 5 | `T1w.json` is not valid UTF-8 | still present, added | 9 |
| 6 | Follow-up scans cut off the cerebellum | still present, added | 10 |
| 7 | Edited masks not shared | still present | 7 |
| 8 | Voxels with no value | still present | 6 |
| 9 | Correction family, noise level, response mean formula | still present | 6 |
| 10 | Wrong unit in the abstract | still present, added | 11 |

- **Finding 6:** confirmed for `sub-control07` (10.3% missed) and `sub-control03` (3.6%). For `sub-control16` I get 0.3%, where `-01` had 4%.
- **Finding 9:** `-02`'s finding 6 does not mention the noise level.

## 3. New findings
Findings 4 and 5 of `-02` are new: the orientation of the T1 images, and the missing diffusion sidecars. `-01` mentioned the missing sidecars only in passing, in its finding 5.

## 4. Outcomes that changed
Both have cause `reading`, with medium confidence. I named no supported outcome for either. To find the cause I exchanged parts of the two pipelines on the 18 patient examinations. That check is not in the entry.

| Claim | `-01` | `-02` | Open choice |
|---|---|---|---|
| `rate-bc-md-median` | partially reproduced | reproduced | How diffusion volumes are aligned to the b0 image |
| `srm-bc-md-median` | reproduced | not reproduced | Which labels stand in for the edited masks, and whether voxels with no value count |

- **Rate:** the group test holds in both attempts; only the patients' value differs (0.0288 against 0.0188, limit 0.024). Using `-01`'s aligned volumes raises `-02`'s value to 0.0261, and the tensor fit changes nothing. With voxels without a value left out, `-01`'s rate sits on the limit.
- **Response mean:** exchanging the labels alone reverses both outcomes, though `-02` then lands only just inside the tolerance (1.08). Over all exchanges it runs from 0.90 to 2.03, so neither outcome is firm.

## 5. What did not fit the protocol
1. **`-02` still needs its verification rounds.** `-01`'s transcripts should move to `attempt-01/` first. `blind.sh hide` moves them for the author run, but `restore` puts them back where later runs look for their own.
2. **The earlier entry was not supplied.** `earlier-entry/` was empty, and in the one-commit clone the `git log` command pointed at the new entry. I fetched more history from origin and used commit `61f63e80`.
3. **`-02`'s numbers shift between runs.** All 14 tested outcomes held in my run, but the smallest corrected p for the cerebrum claim was 0.086 (recorded 0.056). Counting only voxels with a tensor also gave 0.086 (recorded 0.045), so the readings no longer disagree. The cause may be the processor, as `-01` found for its own code; I did not test that. I left the record's notes alone, so its next revision should address this.
4. **No place for diagnostic code.** The protocol does not say where checks behind an `outcomes` diagnosis should be kept.
5. **Privacy point still open.** `-01`'s revision report says the public image headers may contain people's names, and that its first author transcript prints some. I did not check whether anyone has acted on it.
