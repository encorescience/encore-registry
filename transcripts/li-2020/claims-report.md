I wrote `claims/li-2020.yaml` with 26 claims. It passes the schema, and all 21 quotes match the text. Nothing was committed.

**Checker exit code:** `claims_check.py` still exits non-zero. It lists 20 p-values as "VALUE NOT FOUND (confirm by reading)", because they appear only in the supplement PDF, which has no text file. I read each one from Table S3 or the figure labels in that PDF.

## Text read
- **Paper:** the version of record from PubMed Central (PMC7335074), main text and Methods.
- **Supplement:** the MOESM3 PDF, with Tables S1 to S3 and the supplementary figures. MOESM1 and MOESM2 are mp4 videos, which I did not view.
- **Figures:** there is no main PDF, so I viewed Figures 3 to 7 on the publisher's site. Figures 8 to 11 were read only through their legends and the Results.
- **Code:** the paper links no analysis code. I read public copies of the HOMER2 functions, plus Homer3's version of the motion correction; the commits are recorded in the file. They show what the functions do, not the settings the authors used.

## Counts

| | Claims |
|---|---|
| Quote | 21 |
| `inferred` note (supplement legends) | 5 |
| Statistics | 18 |
| Expected values | 4 |
| Criterion | 26 |

## Details left open, with the readings named
These apply across claims:
- **Participants:** all 21, or the 18 with usable digitization. The paper does not say which three were excluded.
- **80 and 140 dB limits:** 20 log10 or 10 log10 of mean raw intensity.
- **Motion correction settings:** not given. Only the software's documented values are named (p = 0.99, 10 s frame).
- **"Six-order" filter:** one order-6 band-pass, or HOMER2's low-pass and high-pass pair.
- **Drift order in the GLM:** 3 or 0.
- **Combining the three runs:** a trial-weighted average, or one concatenated GLM.
- **Right IPL channels:** the five in Table S2, or those plus channel 14. The figure icons mark six channels.

These apply to single claims:
- **Observation simple against control:** no time window is given, so 7 to 10 s or 6 to 12 s.
- **Time to peak:** region, conditions and search interval are all open, with two readings each.
- **Image reconstruction:** how a map's peak is defined has two readings.
- **"Marginally significant" and "no change" without left-handers:** neither is defined, so each criterion states how it is read.

## Missing or inconsistent in the paper
- Observation complex against control in right M1 and right IPL is "< 0.05" in the Results but 0.05 in Table S3, right at the threshold.
- No p-values are printed for observation simple against control, for the HbR time-to-peak test, or for the analysis without left-handers.
- The spread on the peak times is large (up to ± 4.91 s) and unlabelled. Used as the tolerance, it makes those expected values a weak check.
- Channel numbers are not matched to source and detector pairs in the text, so the author must match them by position.
