I wrote `claims/nwakamma-2024.yaml` with 25 claims. It passes the schema check and all 22 quotes are word for word. I didn't commit or push.

**Text read**
- **Main text:** the version of record from PubMed Central (PMC11044859), with Methods, legends and Tables 1 to 3.
- **Supplement:** the 3-page PDF.
- **Code:** the paper links none. I read the two public packages it names for defaults: HAPPE 3.3 (commit 80a389a) and FOOOF 1.0.0. The exact HAPPE 3.3 commit the authors ran is not stated.

**Counts**

| | Claims |
|---|---|
| Total | 25 |
| With a quote | 22 |
| With an `inferred` note (found only in the supplement) | 3 |
| With statistics | 20 |
| With a criterion | 25 |
| With expected values | 12 |

**Checker result:** run on the `.txt` alone, it reports 47 values not found and exits non-zero. All 47 are printed only in the supplement PDF. With a temporary transcription of the supplement's tables added, it reports 0 problems.

**Details the paper leaves open, with the readings named**
- **Eyes-closed samples:** both ends of the recording joined, the first period only, or the last only. The reported file length of about 120 s helps decide.
- **CPz reference channel:** left out (main) or restored before average referencing.
- **1 Hz spectra:** whole-number frequencies (main) or the 0.5 Hz grid.
- **Welch's method:** over joined segments or within each segment.
- **Regional spectrum:** mean of linear power (main), mean of log power, or one fit per channel.
- **FOOOF peak measures:** bandwidth as twice the Gaussian SD or as the SD itself. The reported means, near 1.4 Hz, are impossible for the first under the stated settings. Power is the height above the aperiodic fit (main) or the Gaussian height.
- **Relative power:** sums or trapezoidal integrals.
- **Canonical alpha peak:** searched over 8 to 12 Hz or 9 to 12 Hz.
- **Mixed model:** time as session number or months. The random slope variable, degrees of freedom and SD basis for the simple slopes are also open.
- **Single claims:** how group-level peaks were found, what "several" participants means, and how "more pronounced" slowing was compared.

**Inconsistencies in the paper, noted in the file**
- Three log odds in Table 2 lie outside their own intervals and match rows of the supplement's table. One control mean also repeats another row. None of these is used as a target.
- The three simple slopes (0.10, 0.12, 0.20) are not equally spaced, as one linear interaction requires. That claim is judged on significance.
- The abstract and Discussion say slowing went with improvement; the Results show the opposite direction. The claim follows the Results.

**Missing from the paper**
- There is no PDF of the main article, so I read Figures 1 to 4 from their legends only.
- The month-4 dropout details that the Discussion says are in the supplement are not there.
- The Methods describe multiple regressions whose results are never reported, so they have no claim.
- None of these gaps stopped a claim from being written.
