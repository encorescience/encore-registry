# Kidder, Quek & Grootswagers (2025) from OpenNeuro ds005648

Tests the findings of [Kidder et al. (2025)](https://doi.org/10.1162/imag.a.1051) on
[OpenNeuro ds005648](https://openneuro.org/datasets/ds005648/versions/1.0.3), snapshot 1.0.3: raw EEG of
20 participants who saw 52 objects and their silhouettes at five images per second.

| Claim | Outcome |
|---|---|
| Aspect ratio, category and animacy can each be decoded above chance from whole-head EEG, for intact and for silhouette stimuli. | Reproduced |
| Decoding begins at a similar time for aspect ratio, category and animacy, in both stimulus types. | Reproduced |
| Aspect ratio decoding peaks at about 93 ms after stimulus onset, earlier than animacy (about 118 ms) and category (about 125 ms), in both intact and silhouette stimuli. | Reproduced |
| Every dimension has a second decoding peak in both stimulus types. It is lower than the first for aspect ratio, and as high as or higher than the first for animacy and category. | Reproduced |
| Above-chance decoding outlasts the stimulus for every dimension, ending at about 500 ms for aspect ratio, 525 ms for animacy and 550 ms for category, in both stimulus types. | Partially reproduced |
| Aspect ratio is decoded more accurately from silhouettes (peak about 63%) than from intact stimuli (peak about 57%). | Reproduced |
| Strong evidence that aspect ratio decoding differs between intact and silhouette stimuli starts before the first decoding peak, at about 65 ms, and lasts until about 145 ms. | Reproduced |
| Animacy and category are decoded more accurately from intact stimuli (about 61.5% and 35.5%) than from silhouettes (about 56% and 31%). | Reproduced |
| Evidence that animacy and category decoding differ between intact and silhouette stimuli starts later than for aspect ratio, at about 100 ms, and is more sustained, continuing after the stimulus has gone. | Reproduced |
| In the sensor searchlight, information on each dimension sits mainly in posterior occipital sensors, most of all 50 to 150 ms after onset, and then reaches more sensors, spreading forward along occipital and temporal sites. | Partially reproduced |
| Decoding accuracies are lower in the sensor searchlight than in whole-head decoding. | Reproduced |
| In the sensor searchlight too, aspect ratio is decoded better from silhouettes, and category and animacy better from intact stimuli. | Reproduced |
| The spread of information over the sensors is largely similar for the three dimensions and for the two stimulus types. | Reproduced |
| For intact stimuli, the topography of animacy and category information shifts at about 200 ms towards occipito-temporal sensors, while aspect ratio information stays mainly occipital. | Reproduced |
| Aspect ratio can be decoded across a change of animacy, and animacy across a change of aspect ratio, in both intact and silhouette stimuli. | Reproduced |
| Cross-decoding of animacy is stronger for intact stimuli, and cross-decoding of aspect ratio is stronger for silhouettes. | Reproduced |
| Cross-decoding of aspect ratio peaks at about 95 ms after onset, for both intact and silhouette stimuli. | Reproduced |
| For intact stimuli, cross-decoding of animacy peaks at about 115 ms and stays above chance until about 340 ms after the stimulus has gone (540 ms after onset). | Reproduced |
| For silhouettes, cross-decoding of animacy is above chance from about 60 ms for the rest of the stimulus, but peaks only after it has gone, at about 215 ms. | Reproduced |
| For intact stimuli, aspect ratio hardly generalizes over time, and is not decoded above chance at any pair of times after 500 ms. | Not reproduced |
| For silhouettes, aspect ratio generalizes over time from about 86 ms and on past stimulus offset; the patterns of 86 to 185 ms generalize to as late as 600 ms after stimulus offset. | Partially reproduced |
| For intact stimuli, animacy generalizes over time, from about 90 ms and again from about 180 ms to 35 ms after stimulus offset, off the diagonal between about 200 and 550 ms, and weakly between about 300 and 550 ms after stimulus offset. | Reproduced |
| For intact stimuli, category generalizes over time in almost the same pattern as animacy, with off-diagonal decoding in several periods during and after the stimulus. | Reproduced |
| For silhouettes, animacy and category show almost no off-diagonal generalization, apart from weak classification between about 480 and 600 ms after stimulus offset. | Not reproduced |
| Aspect ratio is more transient than category and animacy for intact stimuli; for silhouettes this reverses, and aspect ratio is the more strongly represented and the more stable. | Reproduced |
| For every dimension there is strong evidence that temporal generalization accuracy differs between intact and silhouette stimuli. | Reproduced |
| Every dimension shows below-chance temporal generalization, mostly and most strongly when the training or testing time is near stimulus offset. | Partially reproduced |
| For both stimulus types the aspect ratio model is the first to explain the neural dissimilarities best, from about 70 ms, with a peak at about 95 ms. | Partially reproduced |
| For intact stimuli, the category model explains the neural data best from about 110 ms, through the rest of the stimulus, until about 225 ms after its offset (425 ms after onset). | Partially reproduced |
| For intact stimuli, aspect ratio keeps explaining a unique part of the neural data until about 20 ms after stimulus offset (220 ms after onset). | Reproduced |
| For intact stimuli, the pixel model explains a unique part of the neural data from about 140 ms to about 10 ms after stimulus offset (210 ms after onset). | Reproduced |
| For silhouettes, there is no evidence that the category model explains the neural data at almost any time, except briefly, for about 25 ms, after stimulus offset. | Not reproduced |
| For silhouettes, the aspect ratio model explains the neural data best until about 120 ms and explains a unique part of it until 200 ms after stimulus offset (400 ms after onset). | Partially reproduced |
| For silhouettes, the pixel model explains neural variance from about 105 ms and is the best model from about 150 ms, but its Bayes factors are weaker overall than those of the aspect ratio model. | Not reproduced |
| The category model accounts better for the neural data of intact stimuli, and the aspect ratio model better for those of silhouettes. | Reproduced |
| The pixel model explains the neural data of both stimulus types, but not better than the dominant dimension, which is category for intact stimuli and aspect ratio for silhouettes. | Partially reproduced |
| With the pixel model in the linear model, aspect ratio and category still explain unique parts of the neural data, so neither can be reduced to pixel information. | Reproduced |
| The betas of all three models differ between intact and silhouette stimuli, mainly early for aspect ratio, and later and more consistently, past stimulus offset too, for category and pixel. | Reproduced |
| Adding a model of animacy to the linear model leaves the results largely as reported. | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

For two claims on temporal generalization (aspect ratio in intact stimuli, animacy and category in silhouettes)
"not reproduced" means that a 10% cut-off set by the registry is missed. The authors' own deposited accuracies
miss it too. The claims on Figure 5 are judged over the ways of building the linear model that the authors'
deposited files support. The absence of category in silhouettes fails with the four categories the paper
describes, and comes closer with the three classes of the deposited category matrix, so the difference
probably comes in large part from the model matrix. The partial result for aspect ratio as the first best model
rests on the authors' deposited coding of the images of median aspect ratio, which the claim's criterion does not
list. With the coding it lists, the outcome would be not reproduced.

Times "after stimulus offset" in the table are the paper's, counted from 200 ms after onset. In these data each
image was on for 100 ms, and 200 ms is the onset of the next image.

Checks made on the data: trial counts, triggers against the events files, the clocks of the log and the
recording, the aspect ratio classes against the images, duplicate recordings, and the authors' deposited
accuracies against those computed here. The deposited dissimilarities, betas and Bayes factors were also
used to find how the linear model of Figure 5 was set up. The checks passed, apart from the problems listed in the attempt record,
[`attempts/kidder-2025-01.yaml`](../../attempts/kidder-2025-01.yaml).

The claims on Figure 5 also use the stimulus images, which are on OSF (node c9wqt) and not in the dataset.
The searchlight uses the sensor positions of FieldTrip's biosemi64 layout.

- `reproduce_kidder_2025.ipynb`: the analysis. It streams 16 GB of recordings and takes 40 to 50 minutes on
  four CPUs. Its last code cell prints the time and the peak memory, about 1 GB for the notebook and up to 3 GB for
  each of four worker processes.
- `objspace.py`: loading of the recordings and events, the classifiers, the Bayes factors and the model
  matrices. Other notebooks on this dataset can import it.
