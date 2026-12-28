**No outcome changed, and I propose no changes.** The round-2 verifier agreed with all 26: 8 reproduced, 4 partially reproduced and 14 not reproduced. The final re-run passed with 0 errors in about 10 minutes. Earlier numbers came out the same, apart from the sign of one value that rounds to zero.

**Outputs added**
- **Right hemisphere claim (cell 71):** left and right channels are now also counted at stricter thresholds. The verifier was right that the equal 52 and 52 was a ceiling effect. With the EEG level removed, the right side is still ahead (39 against 28 at p < 0.002), so I withdrew the sentence that credited the margin to EEG amplitude.
- **Seizure timing (cell 10):** heart rate is now counted as well as EEG. The EEG doubles near the listed onset in 45 of 47 seizures and heart rate rises in 44. Both happen in 42, and at least one in all 47.
- **Header filters (cell 18):** the 50 Hz notch filter that every header states is now tested in all 41 recordings, and none shows its dip. The general statement now covers only the notch; the other filters were checked in three recordings.

**Text corrected**
- **`figs4b-far-vs-postictal-several`:** it no longer says the result holds "for the 2019 code only". One form of the 2025 model also reproduces it when the far window starts 1 h before onset.
- **Heart-to-brain differences from LF power:** the summary and README now say where these appear and at how many channels.
- **EEG amplitude:** the brain-to-HF effect is now described as "not from EEG amplitude alone".
- **What the assumed outcomes rest on:** the README names the two that do not depend on the model version or power settings.
- **Whole-recording power:** the text now says this variant would also fully reproduce `fig1-bth-hf-central`, and that it mixes the periods before and after the seizure.
- **Attempt record:** I removed a misplaced assumption from `figs1-short-windows-weaker`, reworded finding 9 and fixed the round-1 paraphrases. New finding 16 asks the authors what two ambiguous sentences mean.

Round 2 is recorded under `verifications` for all 26 claims. No finding is rated critical, so that round has no `findings` entry. The verifier found no misreading in the claims file, so I added no reader question.

**Not done**
- **For the authors:** the model version, the power settings and the paper's list of 38 seizures can only come from them.
- **MATLAB:** its exact behaviour is still unconfirmed, because it could not be run here.

Nothing is committed or pushed.
