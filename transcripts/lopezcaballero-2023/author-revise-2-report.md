**No outcome changed and none is proposed.** The verifier agreed with all 34: 21 reproduced, 4 partially reproduced, 6 not reproduced and 3 blocked. The entry check gives 0 errors. Nothing is committed.

## Corrected
- **Stale text:** the conclusions, summary, record notes, `measured` values and README now carry the numbers of this execution. All statements the verifier listed as contradicted are fixed.
- **Variation between runs:** I found the cause. OpenBLAS picks its routines by processor type, and they round differently. The fit of the head positions then stops at slightly different places.
    - The routines are now fixed. Apart from the cells I changed, the main notebook's printed results match the copy the verifier reviewed exactly.
- **Incomplete artefact removal:** the record, notebook and README now say that five outcomes would change without the ten participants concerned (two C, seven FEsz, one FEAff).
- **Plots:** I looked at each changed plot.
    - The source locations now have a side view, with every marker visible.
    - The belt means show the two values that are not judged.
    - Two legends no longer cover data.

## Added
- A section repeats four participants with another processor's routines. In two of them a component crosses the 0.25 limit, so the list of ten itself depends slightly on rounding.
- The notebook now prints how the files type the eye and heart electrodes (finding 7).
- The four extra registration seeds are now in two notebooks, `registration_seeds_1.ipynb` and `registration_seeds_2.ipynb`, in place of one. No outcome changes under any seed.
- Round 2 is recorded for every claim. No finding is rated `critical`, so that round has no findings list.

## Not done as asked
- **The single `entry.py all` command was not run.** The three notebooks together need about 3 h 10 min, and one command here is limited to 2 hours.
    - I ran each with `tools/entry.py run` from identical copies of the entry, then put the executed notebooks in `executed/`.
    - I merged `result.json` by hand. There is no reuse stamp, so the next `run` will execute everything again.
- **Run times:** the notebooks took 59, 65 and 65 minutes. The two seed notebooks exceed the 60-minute aim but stay under the 80 allowed for a re-run. I raised the time limit to 80 minutes for these runs, and the README gives the measured times.
- **Agreement with Brainstorm** is still untested, because it cannot be installed in the locked environment.
- **No question for a reader** was added, as the verifier found no misreading in the claims file.
