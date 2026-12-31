**10.3389/fnhum.2017.00193** (Perronnet et al. 2017, "Unimodal Versus Bimodal EEG-fMRI Neurofeedback of a Motor Imagery Task"): `primary`.

**Deciding evidence:** the dataset's file list shows the same recording gaps the paper reports.
- The paper says MI_pre and MI_post could not be acquired for two of its ten participants. The dataset has no such runs for sub-xp101 and sub-xp104.
- The paper says the EEG of those runs was accidentally lost for one more subject. The dataset has only the BOLD files for sub-xp109.

**Supporting evidence:** the paper itself names no dataset. The archive's README says the acquisition methods "have been described in Perronnet et al. (2017, Frontiers in Human Neuroscience)". The ten subjects, six-run protocol, 3T Verio scanner and 64-channel EEG sampled at 5 kHz also match.

**For whoever attempts it:**
- **Missing run:** version 2.0.2 lists no BOLD file for the EEG-NF run of sub-xp102, a gap the paper does not mention. The paper's comparison of bimodal with EEG-only neurofeedback may therefore have one subject fewer. This is not recorded in the match file.
- **Excluded participant:** the paper drops one participant for motion artifacts, one of the two without MI_pre and MI_post, so sub-xp101 or sub-xp104.
- **Questionnaire:** the paper also reports questionnaire results. The README does not mention them, and I did not look for them elsewhere in the dataset.

`papers/match/openneuro-ds002336.yaml` passes validation and its status is `matched`. I opened no data files.
