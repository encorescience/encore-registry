I wrote `claims/lahijanian-2024.yaml`: 27 claims, all 27 with a quote and a criterion, 10 with statistics, and 4 with expected values.

The checker finds every quote and the schema is valid, but it exits non-zero on two p-values. The paper prints them with trailing zeros, "3.2280e−10" and "2.6000e−04", and the checker looks for 3.228e-10 and 0.00026. I confirmed both by reading and left the checker alone.

**Text read**
- I read the full text as served by PubMed Central (PMC11161471), with Methods and legends, and the supplement PDF (Supplementary Tables 1 and 2).
- No PDF of the paper was supplied, so I read Figures 1 to 4 from the publisher's image files.
- The paper links no analysis code. I consulted the preprocessing wiki page it cites through page summaries, covering about 200,000 of its 251,513 characters.

**Exposure to the dataset:** while looking for its description, I printed the registry's archive listing for ds005048, which gives file names, counts and sizes. I opened no dataset file, no criterion uses the listing, and the file's header says so.

**Details the paper leaves open, with the readings named (O1 to O10 in the header)**

| Detail | Readings |
|---|---|
| Cleaning parameters | the wiki's values, or no source rejection; recordings already preprocessed are used as deposited |
| Spectrum estimator | 20 s segments, or whole intervals; the scores in Figure 1c rule out 0.5 Hz spacing |
| Entrainment score per participant | mean over trials, or from the trial-averaged spectrum |
| Filter for phase locking | two meanings of "second-order", each run one-way or forward and backward |
| Rest intervals | between trials only, or also after the last trial |
| Time stamp of 2 s windows | window end, or centre |
| Trials in Figure 4b | all trials, or the first six |
| AD group | with or without the one Moderate AD participant |
| "Most responsive" sources | top one per participant, all weighted by response, or response of 1 or more |
| Density kernel, atlas and default mode network map | not given; choices of this file |

Some claims have further readings in their own criteria, such as how the time to maximum or the initial level is defined.

**Missing from the paper**
- **Tests:** several findings are judged by eye with no test (Figures 1b, 2c, 3 and 4a, and the Figure 4b timings). Their decision rules are this file's and are labelled so. The "no cumulative effect" claim rests on an assumption.
- **Source claims:** the two Figure 3 claims need an outside atlas, and the first also needs a default mode network map. The paper names neither, so both are marked `with_inputs`.

**Inconsistencies in the paper**
- The Introduction says synchrony rises significantly in all three sets of sites, but the Results find no significant rise for the frontal set. The claims follow the Results.
- In Figure 1b, P8 looks higher than Pz and P3, although the text does not list it among the highest channels.
