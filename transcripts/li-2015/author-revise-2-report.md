The round-2 revision of `li-2015-03` is finished. No outcome changed, and nothing is entered under `proposed`, so round 3 has nothing to review. The verifier agreed with all 38 outcomes: 21 reproduced, 3 partially reproduced, 3 not reproduced and 11 blocked.

The entry was re-run with `tools/entry.py all`. It passes with 0 errors, every earlier result is unchanged, and the conclusions match the outputs.

**Added**
- **IT jitter after the second pulse (ed5g):** I added the row the verifier asked for.
  - In the 16 neurons whose second peak is not shifted earlier, jitter falls from 0.25 to 0.19 ms, in 12 of 16 (P = 0.051).
  - In the 10 neurons with peaks within 0.5 ms of each other the fall is small (P = 0.56). The text gives both.
- **Support for unbacked statements:** the notebook now prints or quotes:
  - the DANDI draft's file count and the unit counts of the four weak sessions;
  - the absence of light in the imaging sessions;
  - the authors' lines that resample mice and set the 15-trial rule;
  - the jitter figures under the round-1 collision rule, which the verifier could not check.

**Corrected**
- **PT contra-selectivity (fig. 3f):** the text now calls this a near miss and lists the three situations that give the paper's pattern.
  - I also found an error the verifier did not report: the ends of the test windows were mislabelled.
  - With true ends printed, all five windows tested that end between 0.23 and 1.03 s after the cue give the paper's three test results.
  - The claims file names neither these windows nor any like them, so "not reproduced" stands. I added the point to the question for the authors.
- **Same-type distance:** the text now names all three mice the result depends on.
- **PT contra-preference:** the note on the first-to-last-spike rule no longer contradicts itself.
- **Smaller wording points:** I fixed the spike-width groups, the reaction-time range, the peak-width sentence, the restarted-session neuron and the run time.

**Kept:** the citation for the 15-trial rule was already right, because both scripts contain it. Both are now cited and quoted.

**Not done:** I added no question for a reader, because the verifier found no place where the claims file misreads the paper. Nothing was committed or pushed.
