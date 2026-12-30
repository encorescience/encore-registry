# Robinson et al. (2025) from OpenNeuro ds005087

Tests the findings of [Robinson et al. (2025)](https://doi.org/10.1126/sciadv.adq0889) on [OpenNeuro ds005087](https://openneuro.org/datasets/ds005087/versions/1.0.1), snapshot 1.0.1, EEG of 20 adults who saw objects and words in the left and right visual fields.

45 of 49 claims are reproduced, 2 partially reproduced and 2 not reproduced.

| Claim | Outcome | |
|---|---|---|
| With single peripheral stimuli, decoding over the left hemisphere is higher and starts earlier for contralateral (right visual field, RVF) than for ipsilateral (left visual field, LVF) stimuli. (`fig2a-single-left-hemisphere`) | Reproduced | Rests on an assumption |
| With single peripheral stimuli, decoding over the right hemisphere is higher and starts earlier for contralateral (LVF) than for ipsilateral (RVF) stimuli. (`fig2b-single-right-hemisphere`) | Reproduced | Changes with the random draw |
| With single peripheral stimuli, decoding of each hemifield's stimuli peaks earlier in the contralateral than in the ipsilateral hemisphere. (`table1-single-peak-times`) | Reproduced | Changes with the random draw |
| Each hemisphere also holds information about ipsilateral stimuli, decoded above chance both when a stimulus is shown alone and when two are shown at once. (`fig2-fig3-ipsilateral-above-chance`) | Reproduced |  |
| With single peripheral stimuli, contralateral stimuli are decoded better over the right hemisphere than over the left. (`fig2c-single-right-stronger-contra`) | Reproduced |  |
| With single peripheral stimuli, ipsilateral stimuli are decoded better over the right hemisphere than over the left. (`fig2c-single-right-stronger-ipsi`) | Reproduced | Rests on an assumption, changes with the random draw |
| The right hemisphere advantage is not driven by faces, as nonface objects analyzed alone are also decoded better over the right hemisphere. (`figs6-nonface-objects-right-stronger`) | Reproduced |  |
| For faces alone and for words alone, decoding is numerically stronger over the right than the left hemisphere, but not reliably so. (`figs7s8-faces-words-right-numerically-stronger`) | Partially reproduced | Changes with the random draw |
| With two simultaneous stimuli, decoding over the left hemisphere is higher and starts earlier for contralateral (RVF) than for ipsilateral (LVF) stimuli. (`fig3a-dual-left-hemisphere`) | Partially reproduced | Changes with the random draw |
| With two simultaneous stimuli, decoding over the right hemisphere is higher and starts earlier for contralateral (LVF) than for ipsilateral (RVF) stimuli. (`fig3b-dual-right-hemisphere`) | Reproduced | Changes with the random draw |
| With two simultaneous stimuli, decoding peaks earlier for contralateral than for ipsilateral stimuli. (`table1-dual-peak-times`) | Reproduced | Rests on an assumption, changes with the random draw |
| With two simultaneous stimuli, contralateral stimuli are reliably decoded better over the right than the left hemisphere. (`fig3c-dual-right-stronger-contra`) | Reproduced |  |
| With two simultaneous stimuli, decoding of ipsilateral stimuli is not reliably better over the right than the left hemisphere. (`fig3c-dual-right-not-stronger-ipsi`) | Reproduced |  |
| In both conditions and hemispheres, contralateral decoding begins before 80 ms and ipsilateral decoding tends to begin after 90 ms, so a second stimulus does not change the start of processing. (`table1-onsets-contra-before-ipsi`) | Reproduced | Rests on an assumption, changes with the random draw |
| Decoding of contralateral stimuli is stronger when a stimulus is shown alone than when a second stimulus is shown in the other visual field. (`fig4-dual-weaker-contra`) | Reproduced |  |
| Decoding of ipsilateral stimuli is stronger when a stimulus is shown alone than when a second stimulus is shown in the other visual field. (`fig4-dual-weaker-ipsi`) | Reproduced |  |
| The loss of information with a second stimulus appears only after the initial stages of processing, later than 150 ms, in both the contralateral and the ipsilateral hemisphere. (`fig4-interference-after-150ms`) | Reproduced | Changes with the random draw |
| The difference in decoding between single and dual presentation is more robust in the ipsilateral than the contralateral hemisphere. (`fig4-interference-more-robust-ipsi`) | Reproduced |  |
| The advantage of single over dual presentation holds in each hemisphere separately, for both contralateral and ipsilateral stimuli. (`figs9-interference-each-hemisphere`) | Reproduced |  |
| Representational structure is shared between the contralateral and ipsilateral hemispheres, mainly between 100 and 300 ms after stimulus onset. (`fig5b-shared-representations`) | Reproduced |  |
| Correlations between the hemispheres are more reliable with one stimulus than with two. (`fig5b-single-more-reliable-than-dual`) | Reproduced |  |
| The highest correlations between the hemispheres occur when the contralateral time is earlier than the ipsilateral time. (`fig5b-highest-correlations-contra-earlier`) | Reproduced | Rests on an assumption |
| Time points with reliable correlations between the hemispheres are earlier for the contralateral than for the ipsilateral hemisphere. (`fig5c-contra-times-earlier`) | Reproduced | Rests on an assumption, changes with the random draw |
| With single stimuli, correlations between the hemispheres are reliably higher when the contralateral hemisphere leads than when the ipsilateral leads by the same delay, for delays of 14 to 38 ms. (`fig5d-single-delay-asymmetry`) | Not reproduced | Rests on an assumption |
| With two simultaneous stimuli there is no reliable difference between contralateral-earlier and ipsilateral-earlier correlations. (`fig5d-dual-no-asymmetry`) | Reproduced |  |
| The asymmetry in favor of contralateral-earlier delays, present with single and absent with dual stimuli, is also found when only the 24 object images are analyzed. (`figs10-objects-only-asymmetry`) | Not reproduced | Rests on an assumption |
| For left and for right visual field stimuli taken separately, most of the highest correlations between the hemispheres occur with the contralateral hemisphere leading. (`figs11-asymmetry-each-hemifield`) | Reproduced |  |
| The contralateral hemisphere holds information that is not shared, as its split-half consistency is higher than the correlation across hemispheres. (`fig6-contra-within-above-across`) | Reproduced |  |
| The ipsilateral hemisphere shows no unique information, as its split-half consistency does not differ reliably from the correlation across hemispheres. (`fig6-ipsi-within-equals-across`) | Reproduced |  |
| For left and for right visual field stimuli separately, the contralateral hemisphere has consistency above the across-hemisphere correlation and the ipsilateral hemisphere does not. (`figs12-consistency-each-hemifield`) | Reproduced | Rests on an assumption |
| A model separating images from words correlates with dissimilarity judgments in the image task (0.81) and, less, in the concept task (0.28). (`fig7-image-model-correlations`) | Reproduced |  |
| A model of the six object categories, regardless of image or word, correlates with judgments in the image task (0.30) and, more, in the concept task (0.59). (`fig7-concept-model-correlations`) | Reproduced |  |
| Dissimilarities from the image task and the concept task are correlated with each other (0.61). (`fig7-tasks-correlated`) | Reproduced |  |
| The image model fits the image task better than the concept task, and the concept model fits the concept task better than the image task. (`fig7-task-model-asymmetry`) | Reproduced |  |
| Neural dissimilarities in the contralateral hemisphere correlate above zero with behavioral dissimilarities from both the image and the concept task. (`fig8b-contra-reflects-behavior`) | Reproduced |  |
| Neural dissimilarities in the ipsilateral hemisphere also correlate reliably with behavior on both tasks, more weakly than in the contralateral hemisphere, above all for the image task. (`fig8b-ipsi-reflects-behavior`) | Reproduced | Rests on an assumption |
| In the contralateral hemisphere the neural-behavior correlation is higher for the image task than for the concept task. (`fig8b-contra-image-above-concept`) | Reproduced |  |
| In the ipsilateral hemisphere the neural-behavior correlation is similar for the image and the concept task. (`fig8b-ipsi-tasks-similar`) | Reproduced | Rests on an assumption |
| In the ipsilateral hemisphere the correlation with behavior is statistically better supported for the concept task than for the image task. (`fig8b-ipsi-concept-more-reliable`) | Reproduced | Rests on an assumption, changes with the random draw |
| The larger correlation with the image task than the concept task for contralateral stimuli holds in the left and the right hemisphere, and the gap is smaller for ipsilateral stimuli. (`figs13-image-above-concept-each-hemisphere`) | Reproduced |  |
| Neural-behavior correlations are stronger in the right than the left hemisphere for the image task, with no left hemisphere advantage for the concept task. (`figs13-image-task-right-advantage`) | Reproduced | Rests on an assumption |
| The image task explains unique variance in the neural data of both the contralateral and the ipsilateral hemisphere. (`fig8c-image-unique-both`) | Reproduced |  |
| The concept task explains a small but reliable amount of unique variance in the contralateral hemisphere and none in the ipsilateral hemisphere. (`fig8c-concept-unique-contra-only`) | Reproduced | Rests on an assumption, changes with the random draw |
| Variance common to the image and concept tasks is present in the neural data of both hemispheres. (`fig8c-common-variance-both`) | Reproduced |  |
| Common variance makes up a much larger proportion of the explained variance in the ipsilateral than in the contralateral hemisphere. (`fig8c-common-share-larger-ipsi`) | Reproduced | Rests on an assumption |
| Across the scalp, decoding is highest over the hemisphere contralateral to the stimulus. (`figs2-searchlight-contralateral`) | Reproduced |  |
| The pattern of decoding across conditions does not depend on the electrodes chosen, as larger clusters that reach more anterior electrodes give the same results. (`figs3s4-larger-clusters`) | Reproduced |  |
| Frontal electrodes give minimal decoding above chance, and later than posterior electrodes, which the authors read as likely activity in frontal cortex and not stimulus-specific eye movements. (`figs5-frontal-minimal-decoding`) | Reproduced | Changes with the random draw |
| The same decoding results are found when only the 17 right-handed participants are analyzed. (`figs14-right-handers-same`) | Reproduced |  |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Checks made on the data, all passed: the counts of participants, sequences and repeats per stimulus match the paper; event times match the stimulus clock within 1 ms; the 20 recordings are distinct; in the three stretches of 40 s compared, the authors' preprocessed files match the raw recordings on every channel that was not interpolated; the interpolated channels are those the paper's kurtosis rule picks; the current source density epochs match the authors' own at the four channels and two times compared; decoding is at chance before stimulus onset and above it from 100 to 300 ms.

Two choices matter most. The Methods analyze 48 randomly drawn repeats of each word and the code all 96. The entry follows the Methods, but all 96 match the paper's Table 1 more closely, and 13 outcomes change with the draw. For four of them (`fig4-interference-after-150ms`, `table1-dual-peak-times`, `table1-onsets-contra-before-ipsi`, `figs7s8-faces-words-right-numerically-stronger`) most other draws give a different outcome from the one recorded. The Methods and the code also split the data into halves differently. The Methods' halves decide, and the two claims not reproduced depend on that, as do four of the reproduced ones.

The triplet judgments of Figures 7 and 8 come from the paper's GitHub repository. The attempt record, with the reasons and the differences from the paper's method, is [`attempts/robinson-2025-01.yaml`](../../attempts/robinson-2025-01.yaml).

- `reproduce_robinson_2025.ipynb`: the analysis. Depending on the machine it takes about 35 to 70 minutes, most of it reading and decoding, and streams about 24 GB.
- `hemifield.py`: reading the snapshot, the CSD transform, pairwise and searchlight decoding, Bayes factors, correlations across hemispheres and the commonality analysis. Other notebooks on this dataset can import it.
