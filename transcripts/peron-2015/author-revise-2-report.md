The round-2 revision is written and `entry.py check` gives 0 errors, but I did not complete a full `entry.py all`. The learning, seeds and detector notebooks have not been executed in their final form.

## Outcomes
- **Unchanged:** all 51 outcomes and measured values are as they were.
- **One proposed change:** `fig6h-days-different` is proposed as `reproduced`. With all frames it is within tolerance under all five seeds. It is not robust to every reading: using only red-nucleus neurons, the first value is 46 and misses the tolerance.

## Added
- **Seeds notebook:** touch and whisking fractions of Figure 6B on all neurons under four more seeds.
    - Touch misses the 0.10 bound narrowly with the main seed (0.0987, 0.1017, 0.0972) and meets the criterion with the other four.
    - Whisking holds under all five.
- **Detector notebook:** decoder chance level, the effect of the rebuilt event detector, and further readings of Figures 6H and S7. S7 is not reproduced under any reading.
- **Learning notebook:** red-nucleus results for every learning claim.
- **New critical finding (19):** in `an171923_2012_06_04` the imaging trials are labelled one too high in the whole session. The volume model now realigns it. This moved pooled values by about 0.001, for example whisking from 20.0% to 19.9%. No verifier has reviewed this finding yet.

## Corrected
- The details of finding 2, the wording the report quoted, several round-1 responses and the README.
- The red-nucleus neuropil fraction is now given as 0.166 or 0.167, because one neuron near the threshold differs between runs.

## Not done
- **Full run:** the runner was about half as fast as before, and a hung timing script cost about an hour.
- **Run in full:** the main (20 min), neuropil (10 min) and controls notebooks. I made a one-sentence text fix to the neuropil notebook after its run.
- **Not run in full:** learning, seeds and detector. Their numbers come from development runs of the same helper functions and, for unchanged parts of learning, from the earlier run. I tested their code cells with saved or stand-in results in place of the heavy passes.
- **Executed copies:** the learning copy is the old version, seeds and detector have none, and the stamp in `executed/` no longer matches the entry.

**Next step:** the workflow needs to run the whole entry, and the text of those three notebooks should be checked against its output. The runtimes in `entry.yaml` total about 2.5 hours and may be low on a runner this slow; main is listed at 16 minutes and took 20.

Nothing was committed or pushed. The claims file is untouched, and `questions/peron-2015.yaml` needed no change.
