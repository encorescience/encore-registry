There was one question. It is answered, and the claims file did not change.

**`fig3-significant-contact-counts`** (should sound onset be time zero for spoken numbers and beeps?): the claim stands, and onset stays a variant.
- **Methods:** "-1 s prior to number stimulus presentation to 1 s afterward" does not say whether a sound is timed from its start or its end.
- **Results:** for beeps, the text settles it with "before the end of the audio presentation at 0 s".
- **Spoken numbers:** the text gives no time zero, so this rests on the linked code. `00_ieeg_preprocessing.py` moves the "Cue" event to the end of the sound for both formats, and the classifier uses "Cue".
- **The attempt's counts:** onset giving counts closer to the printed ones is a result from the data, not evidence of what the paper says. The attempt can show the onset variant and raise the difference with the paper's authors.

The same answer covers the other claims on spoken numbers and beeps, including `fig5a-6a-left-putamen-best-subcortical`.

`tools/claims_check.py` reports 28 claims, 28 quotes and 0 problems. Only `questions/rockhill-2024.yaml` was edited, and nothing was committed.
