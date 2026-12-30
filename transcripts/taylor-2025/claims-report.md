I've written `claims/taylor-2025.yaml` with 33 claims. It passes the schema, and every quote matches its source text. I haven't committed it.

**Text read**
- **Article:** the published version from PubMed Central (PMC12534030).
- **Supplement:** all sections, A to G, extracted from the PDF.
- **Figures:** the article PDF wasn't supplied, so I read the figures from the image files in the authors' repository.
- **Code:** the authors' GIN repository at commit `cb102ba`, plus the source of rsatoolbox v0.1.3, the version it pins. I didn't open the EEG, epoch, neural RDM, noise-ceiling or posterior-draw folders.

**Counts**

| Item | Claims |
|---|---|
| Quote | 32 |
| `inferred` (noise ceiling, read by eye from Figure 4) | 1 |
| Statistics | 4 |
| Expected values | 14 |
| Criterion | 33 |
| `with_inputs` (word frequencies, phonology, neural networks, or no EEG) | 10 |

**Checker**
- **Main text alone:** it reports 8 problems. Seven are quotes that appear only in the supplement PDF.
- **With the supplement text added:** one remains, the paper's misprint "−008" for −0.008, which Figure 4 confirms.

**Where the code departs from the Methods**

I found these by reading the source, not by running it. The Methods decide each criterion, and the code's choices are named as variants. The printed numbers come from the code, so exact values may not match.
- **Averaging:** the code averages over time within each window, while the Methods concatenate the samples.
- **Letter order:** the code appears to mislabel ä, ö, ü and ß in the neural RDMs, which affects 110 of 435 letter pairs.
- **Smaller ones:** the filter on the ICA copy, some prior and sampling settings, and the translation bounds.

**Details left open, with the readings named**
- **Dropped epochs:** which key presses exclude an epoch, −450 to 1250 ms or −250 to 1000 ms.
- **Exclusion percentage:** whether the base is 750 trials or the epochs kept.
- **Loose wording with no test in the paper:** "very high", "among the worst", "somewhat consistently", "consistently negative", "early periods", "no clear effect", "similarly" and "generally deep". Each criterion gives its reading or readings.
- **Bayes factors:** I judge these against the paper's own bound of 15, not the exact printed values.

**Missing from the paper**
- **Trained networks:** I found no trained weights or training script for the letter-trained networks, so `supp-g-ann-letter-accuracy` probably can't be tested.
- **Pilot data:** the paper names no deposit for it, so I left out the pilot and its power simulation.
- **Preregistration:** I didn't read it.
