I've worked through every point in the round-1 report. The entry was re-run with `python tools/entry.py all entries/reichmann-2022`: it passes, takes about 3 minutes and peaks at 0.54 GB, and every conclusion matches the new outputs. The record validates against the schema. Nothing is committed.

**Outcome changed**
- **fig9df-stripes: reproduced → not_reproduced, marked `assumed`.** The verifier was right (problem 2). A new cell prints the grayscale group means side by side. The 1D and 2D stripes score far below the whole body (means 49.07 and 46.60 against 114.34), so lower values are darker, which is also Fiji's default scale. HAZ have the higher 2D values (57.76 against 35.44), so their 2D stripes are lighter, the opposite of the claim. One measure does not fit: panel S9h (2V stripe, mean 130.00) sits above the whole body. Under the opposite scale the claim holds in full. The paper does not state the scale, so the record has:
  - a deviation stating the assumption;
  - a new `paper_inconsistency` finding (the paper says darker, its own data say lighter);
  - a new `methods_unavailable` finding asking the authors which way the scale runs.

The tally is now 10 reproduced, 4 not_reproduced, 30 blocked. All other outcomes match the verifier's and are unchanged.

**Added or corrected**
- **Additional file 2 (problem 1):** a cell now lists all 81 sheets with their shapes. It also shows that the cohort 2 DEG tables share `baseMean`, so the paper ran one DESeq2 model per experiment. A note explains why the paper's own RNAseq tables are not used: the claims file has those claims use the dataset. The 13 cohort 2 and WGCNA blocked claims now say so in their notes.
- **Missing F0 male (problem 3):** a sensitivity cell adds the missing 18th male at a range of values. If that male scored 14.5 s or less, P is 0.05 or more; above that, P stays below 0.05. The fig1b notes, conclusion and finding 5 now state this dependence, and the Welch test is described as not deciding the claim. The outcome stays not_reproduced, since it is the result on the 39 fish the sheet holds.
- **fig2el (problem 4):** the result under the paper's own interpretation (positive correlation) is now printed, and every part holds under it. The outcome stays not_reproduced on the claim as written.
- **Raw or trimmed reads (problem 5):** I read the smallest sample (F0_LAZ7) in full: 8,008,421 reads in each of read 1 and read 2, every one 150 bp. So the deposited files hold untrimmed reads. This uses a new helper, `fastq_scan`.
- **Smaller fixes:**
  - The notebook now cites the 60-minute limit from `docs/protocol.md`.
  - fig8a is now described as blocked directly on counts (problem 6).
  - The streaming rate varies between runs (4.4 to 5.7 MB/s per stream, about 11 h for one stream), so the notebook and record give it as a range.
  - The README and summary are updated.
- **`questions/reichmann-2022.yaml` (new), two questions for a reader:**
  - fig2el: should the criterion follow the paper's word "negative" or its interpretation, which implies a positive correlation?
  - The claims file header says Additional file 2 holds only behavioural, morphometric and qPCR values. In fact it also holds RNAseq tables. Should the cohort 2 claims be tested on those tables?
- **`verifications`:** round 1 is recorded for all 44 claims, with the verifier's reasons in its own words and my responses. The verifier disagreed only on fig9df-stripes.

**Not done**
- The 30 count-based claims stay blocked as `too_large`. Testing them on the paper's tables in Additional file 2 would go against the claims file, so that is left to the reader question.
- No critical findings exist, so there is nothing under the round's `findings`.
