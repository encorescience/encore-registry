The round-2 revision is done. `python tools/entry.py all entries/srirangarajan-2021` passed (32 min), and the final check gives 0 errors. Nothing is committed or pushed.

## Outcomes
No verified outcome changed. I propose five changes for round 3, all with the same cause:

| Claim | Kept | Proposed |
|---|---|---|
| `fig3a-nacc-effect-size` | not reproduced | partially reproduced |
| `fig3a-mpfc-effect-size` | partially reproduced | reproduced |
| `tables2-nacc-activity` | not reproduced | partially reproduced |
| `fig5-acme` | not reproduced | partially reproduced |
| `figs5-downsampled-mediation` | reproduced | partially reproduced |

My high-pass filter removes one frequency (0.0103 Hz) that the authors' published time courses keep. AFNI's `3dFourier` also keeps it, and with that filter 170 of 180 time courses agree better with theirs. The paper doesn't name the program, and I looked at the filter only after the results were known. The notebook and record say both.

## Added
- **Filter:** a new notebook section repeats every imaging criterion with the `3dFourier` filter under all five alignment seeds.
- **Alignment:** the check is now also run on the round-1 alignment and on the version without a rigid start.
- **`fig5-acme`:** the notebook now shows that only scan order coded as a number gives the paper's t values, with the results under that coding.
- **Figure S5:** a comparison with its printed values. Three of four are closer without detrending, which speaks against the assumption this outcome rests on.
- **Smaller checks:** agreement for the MPFC outcome contrast, and the row count of the cut-off OSF file.
- **Record:** the round 2 verification, with a response for each of the 28 claims and the three findings.
- **Questions:** two new ones on the Figure S3 claims, and a new finding asking which AFNI filter program was used.

## Corrected
- **Severity:** finding 2 (slice timing) is now critical, and finding 3 (trial labels) is now minor.
- **Wording:** several inexact statements in the notebook, README and findings.
- **Task model fit:** my first full run of this round shifted its numbers slightly, because single voxels are sensitive to rounding. I restored the original order of calculation, so the verified values are back, and described the sensitivity in the notebook.

## Not done
- **Smoothing** was not varied, because every run would need preprocessing again.
- **Images of the paper's Figures 1 to 5** are not supplied.
- **Detrending in Figure S5** stays an assumption, because the authors' table has no downsampled TSNR. It is an open question to them.

The diff of the attempt record looks large mainly because its lines were re-wrapped. Comparing the parsed content showed changes only in outcome notes, deviations, proposals, findings and verifications.
