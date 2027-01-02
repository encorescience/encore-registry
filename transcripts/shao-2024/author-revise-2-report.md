The round-2 revision of `shao-2024-01` is finished. No outcome changed: 19 claims are reproduced, 17 partially reproduced and 3 not reproduced. The final full run passed in 47 minutes, `tools/entry.py check` gives 0 errors, and the conclusions match its output. Nothing is committed or pushed.

**Why the verifier's numbers differed**
- OpenBLAS picks its routines by processor type. The registration turns last-digit differences into small differences in the maps, and then into different MARS models.
- `bbb.py` now fixes the processor type. With it fixed, the notebook prints the numbers the conclusions already quoted, so most of the reported mismatches needed no change in the text.
- Repeated runs on this machine now agree. I could not test the fixed version on a second machine.

**Outcomes**
- **Hippocampal CBF (Figure 2F):** the verifier calls it reproduced. I kept partially reproduced and recorded the disagreement.
    - No reading meets the criterion at the claim's seed, and one does at one of the other four seeds.
    - I fixed the processor type after seeing both runs' results, and that choice decides this outcome. The notebook and record say so.
- **Assumptions:** no sex difference in gray matter kw (Figure 1B) and the CBF clusters (Figure 5B) are now marked `assumed: true`.
- **`proposed`:** no change is proposed.

**Added**
- A comparison of two processor types, and a test of whether rounding moves an outcome.
- A search of the dataset's text files for any mention of repeat scans (none found), and a check that the maps lie on the T1w image.
- Plots of the free-model (step A) counts and of the readings that decide an outcome.
- The plot fixes the verifier asked for. I looked at the plots I added or changed.

**Corrected**
- The Figure 5B conclusion is rewritten.
- The false sentence about the sex main effect in temporal lobe kw is fixed.
- The text on sub-090, on chance selection and on the independent MARS program is corrected.
- The conclusions now state how fragile Figures 1D, 2F and 5B are.

**Round 2 in the record:** all 39 claims have an entry (38 agree). The verifier agreed with the critical finding on repeat scans, so its severity stays.

**Not done, or kept against the report**
- The code is still not compared with SAS MARS, which could not be run here.
- `seed_sensitive` stays false for Figure 1B (no sex difference), because its outcome is the same at all five protocol seeds. The record notes that the term is absent at two of five other seeds.
- `questions/shao-2024.yaml` is unchanged, as the verifier found no misreadings.
