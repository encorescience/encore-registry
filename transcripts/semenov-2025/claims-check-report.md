`claims/semenov-2025.yaml` is ready for an attempt (`ready: true`).

**Checker:** `claims/semenov-2025.yaml: 44 claims, 42 quotes, 10 statistical values, 0 problems`. It was 43 claims and 41 quotes, also with 0 problems, before my edits.

**Changes, by claim**
- **`ap-amplitude-duration`**: the criterion averaged every neuron with APs. It now applies the paper's own selection, AP peaks above 5% dF.
- **`fig1-more-and-longer-aps`** (new): the paper says the number and duration of APs rose with field strength, but only the firing rate had a claim.
- **`fig2-modulated-locks-to-beats`**:
  - The statement said all firing above threshold locked to the beats. The paper says isolated APs just above threshold came at seemingly random times, so I restated it.
  - The window around each beat peak covers half the beat, so "most APs" could be met by chance. The share must now exceed 50% by the t test the Methods name.
- **`figs2-neurons-tested`**: the statement gave the tetrodotoxin experiment a replication the paper states only in general. It now follows the quoted sentence.
- **`fig5fg-no-migration`**: I added the paper's conclusion that the polarized area probably did not migrate, and a mention of ROIs 10 and 11.
- **Header, O9**: the 12 x 12 pixel ROI size is now marked as a standard choice, because the Methods give none.

The statistics and expected values in the original claims match the paper. The values read from Figures S1 to S4 are right, and the header's account of the datasets matches their DANDI titles and descriptions. I did not open any data.

**What remains open** (all recorded in the file)
- **Figures 1 to 6:** their images are not under `paper/`, so anything resting on them is unchecked. The main case is which of the 16 ROIs in Figure 5E belong to 5F and which to 5G, which is an inference.
- **Missing measures:** the paper defines none for AP detection, sustained firing, sustained depolarization, ROI size or the LOESS fit. Outcomes that turn on these rest on assumptions.
- **Unstated details:** the paper does not say which dataset holds which figure, or whether 57.7 V/cm is the 1-AP or the 5-AP threshold.
- **Heating at the Figure 3C block:** the paper's limit of 1.2 °C has no expected value, because the field and time behind it are not given.

Nothing was committed or pushed.
