The attempt on Vinje & Gallant (2000) is finished and handed over: one claim is partially reproduced, and the other 20 are blocked because CRCNS pvc-4 lacks the data they need. The entry's checks give 0 errors, and nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| `fixation-average-lowers-sparseness` | **Partially reproduced** |
| `fig1-example-neuron`, `fig2-mean-sparseness`, `sparseness-increases-with-size`, `sparseness-saturates`, `fig2-sshift`, `fig2-individual-neurons`, `fixation-average-still-increases`, `population-kurtosis` | Blocked, `data_missing`: only 3 neurons have a movie at the size of the classical receptive field (CRF); the paper has 47 |
| `frames-modulated`, `suppression-exceeds-excitation`, `excitation-at-onset` | Blocked, `data_missing`: no neuron has one movie at two sizes |
| `fig3-separation-angle`, `decorrelation-other-measures`, `decorrelation-identical-crf-size` | Blocked, `data_missing`: no two neurons share a movie at 1x |
| `gratings-as-sparse-as-movies` | Blocked, `data_missing`: too few movies at 1x and 2x |
| `ring-control`, `free-viewing-matches-movies`, `fig4-diverse-ncrf-domains`, `fig4-example-neurons` | Blocked, `data_missing`: recordings not deposited |

**The tested claim**
- **At 4x:** mean sparseness falls from 72.2% to 45.9% (paper: 62 to 45%), in 44 of 44 neurons, p = 0.001.
- **At 1x, 2x and 3x:** it falls in all 3, 5 and 5 neurons, but not significantly. The means at 2x and 3x are outside tolerance.
- **Robustness:** the outcome is the same under all 16 readings, both permutations and five seeds.
- **Caution:** some decrease follows from the arithmetic of averaging, so its size says more than its p-value.

**4x values for blocked claims (shown without an outcome)**

| Quantity | All neurons | Recordings with 10 or more repeats | Paper |
|---|---|---|---|
| Mean sparseness | 72.2% | 63.6% | 62% |
| Kurtosis | 11.6 | 11.8 | 10.2 |
| Separation angle | 74.2° | 66.7° | 67° |

## 2. The dataset, assumptions and questions

**Findings about the data**
- **Critical:** r0217B's 50 s `mountlake` file contains 25 trials of the 10 s `patamonks` movie. Five are exact copies. I left all 25 out.
- **Major:**
  - The size conditions are missing.
  - The ring, free-viewing and compound-grating recordings are missing.
  - 19 of 239 listed recordings are not in the zip.
  - `svsizemult` in file names is undefined.
- **Minor:**
  - The stored average is not the mean of the trials in two files.
  - The `spikes` field is not the total number of spikes.
  - No file names the monkey.
  - 17 of the 52 cells have files dated after the paper was accepted.

**Assumptions** (none changes the outcome)
- Sizes are assigned to the nearest of the paper's four.
- Fixations are found from the movie frames, with a median of 361 ms against the paper's 350 ms.
- Response latency is estimated from the movies.

**Questions for the paper's authors**
- For the fixation averages: what were n and the delay, where did saccade frames go, and how were several movies combined?
- What did the randomization tests permute?
- Can the responses at the other sizes be deposited?

I asked the readers no questions.

## 3. Protocol points

1. **Claims with only a few of the paper's units.** The protocol does not say whether 3 of 47 neurons means "test with a deviation" or "blocked". I blocked claims that rest on the 1x sample and showed the numbers. A verifier may see this differently.
2. **Dependent claims.** A claim that depends on a blocked one must be blocked. I tested the fixation claim anyway, because it compares two measures of the same responses, and recorded this as a deviation.
3. **Partial outcomes.** The criterion requires significance at every size, which 3 to 5 neurons cannot reach with the paired test. I used the protocol's general definition, "holds only in part".
4. **Values without an outcome.** There is no place in the record for partial values of blocked claims, so they are in the notes and an untitled-by-claim notebook cell.
5. **Checksums.** The CRCNS page asks for MD5 sums, but the zip cannot be verified without downloading it. I quoted the published sums and said so.
6. **File dates.** Nothing covers dates suggesting that some units postdate the paper. I kept all cells and also showed the earlier ones alone.

## 4. Runtime and failures

The notebook takes about 47 s, and the whole run took about 20 minutes. Nothing failed in the final run. During development, one scratch script crashed on a typo.
