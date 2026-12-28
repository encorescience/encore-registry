Round 1 is recorded for `bellet-2021-01`. The verifier agreed with all 38 outcomes, and none changed: 28 reproduced, 6 partially reproduced, 1 not reproduced, 3 blocked. The final clean run of both notebooks passed (10 and 21 minutes) and the entry's checks report no errors. I have not committed or pushed anything.

**One flag changed.** `participation-ratio` stays partially reproduced but is now marked seed-sensitive.

**The two points that could have changed an outcome**
- **Across-session null (Figure 5):** I added label shuffles shared by all training axes, which is how the Methods word it, next to the code's separate shuffles. Both give the same outcomes. Context generalization in monkey H stays significant, but it is weak and not consistent across sessions (p = 0.24).
- **Participation ratio:** the code's measure now uses the code's own item decoder. 14 of 16 values are within tolerance, up from 12, and one of the five seeds would give a full reproduction.

**Other checks added**
- **Context decoding:** with whole blocks held out, context is not decoded before the sequence in either monkey. The check is hard on the claim, and the notebook says why. The outcome follows the criterion, but the caution is now stated.
- **Rare xx trials, monkey H:** the further deviation is 0.027, with an interval of -0.063 to 0.117, so it is not told from zero.
- **Habituation slopes:** halving the difference between blocks puts both slopes inside the paper's intervals. Neither the Methods nor the code does this, so the outcome stays partial.
- **Neuron selection:** the code's exact windows give 68 responsive neurons; the code itself prints 67.
- **Control experiment:** I tested the Methods' restriction on training images, and ranked and tested channels on separate halves of the trials. Under the restriction, the Figure 6C contrast is not significant.
- **Text:** I added the differences from the Figure S4 legend and the discussion of Table S3's first row.

**New findings about the paper**
- The "757 unique images" in the Methods is the count for any chunk. Only 38 images are the last item of both XXXY and XXXX.
- The code's responsiveness window starts 50 ms before the last onset.

**Not done**
- I added no question for a reader, because the verifier found no misreading that changes an outcome.
- The EBRAINS search service timed out for me too, so I could not check its version history there. DataCite lists only v1.
