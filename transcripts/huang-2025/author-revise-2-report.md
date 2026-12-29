The round-2 revision of `huang-2025-01` is done, and no recorded outcome changed: 21 reproduced, 7 partially reproduced, 11 not reproduced and 7 blocked. I propose one change for a third round. `entry.py check` gives 0 errors, but `entry.py all` did not finish in one go (see "Not done"). Nothing is committed.

## Outcomes
The verifier agreed with 45 of 46. It said three k-means seeds were too few to settle the outcomes that depend on the seed. I repeated the clustering with 10 seeds on the developmental data and 20 on the DREADD data. The rule, written before that run, takes the outcome that more than half of the seeds give.

| Claim | Recorded | Across seeds | Decision |
|---|---|---|---|
| fig2f, figs3e, fig3a | partially, reproduced, partially | 9 of 10 agree for each | kept |
| figs6c, subnetwork number unchanged by CNO | reproduced | 14 of 20 agree | kept |
| fig5fgh, neuron configuration after CNO | not reproduced | 11 not reproduced, 9 partially | kept, disagreement recorded |
| figs6efg, topography unchanged by CNO | not reproduced | 11 reproduced, 9 not | **change to reproduced proposed** |

The last two are close to a coin flip, and the text says so. All nine figs6efg failures come from the two male mice.

## Added or corrected
- **New notebooks:** `kmeans_seeds.ipynb` and `kmeans_seeds_dreadd.ipynb` hold the seed runs.
- **Main reading:** the Summary and README now list the 12 of 13 assumed outcomes that differ from the claims file's main reading.
- **Sex U files:** the clustering notebook now also counts these 12 files as male; no outcome changes.
- **Wording:** I corrected the sentences the verifier found overstated, the bootstrap dropout figures and five round-1 responses.
- **README:** it now marks assumed outcomes and calls figs6efg undetermined.

## Not done
- **Full run in one go:** `entry.py all` hit the 2-hour command limit after three of the five notebooks. I ran the last two with the same command and environment, and all five finished without errors. There is no clean-run stamp, and a full run needs just over two hours.
- **Order of choices:** the outputs cannot show that the assumption was chosen without regard to the outcomes. The notebook now says so.
- **Mutual information claims:** all five stay blocked. The question about the 256 bins was already in `questions/huang-2025.yaml`.
- **Model name:** `provenance` still names the model of the first run.
