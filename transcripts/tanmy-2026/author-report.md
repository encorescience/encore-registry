I finished steps 1 to 5 of the Author section and ran the handover. The entry passes `check`, and the notebook runs cleanly from a fresh environment in 381 s. Nothing is committed.

## 1. Outcomes (26 claims)

| Claim | Outcome |
|---|---|
| table1-percent-change-consistent | reproduced |
| fig1h-ap5-blocks-nmda | reproduced (assumed) |
| fig1j-nmda-amplitude | reproduced (assumed) |
| fig1k-nmda-area | partially reproduced |
| fig1-nmda-p7-p14-area-not-amplitude | reproduced |
| fig2b-dnqx-blocks-ampa | reproduced |
| fig2d-ampa-amplitude, fig2e-ampa-area | partially reproduced |
| fig2-ampa-pairwise | partially reproduced |
| fig2-ampa-residual-p21 | reproduced |
| fig3b-mglur-antagonists-block-dhpg | blocked: metadata_insufficient |
| fig3d-dhpg-amplitude, fig3e-dhpg-area | partially reproduced |
| fig3-dhpg-p7-to-p14 | not reproduced (assumed) |
| fig4-relative-contributions | not reproduced |
| ampa-declines-less-than-nmda-dhpg | reproduced |
| fig5b-ap-probability-no-age-difference | partially reproduced (assumed) |
| fig5-ap-probability-bimodal | partially reproduced (assumed) |
| fig5c-frequency-dependence | reproduced |
| table3-synaptic-10hz, -50hz, -100hz | not reproduced |
| fig5-synaptic-developmental-decline | partially reproduced |
| fig6-gaba-glycine-neonatal | not reproduced |
| fig6de-gaba-glycine-regression | not reproduced |
| agonist-spike-probability | blocked: metadata_insufficient |

Totals: 8 reproduced, 9 partially reproduced, 7 not reproduced, 2 blocked.

## 2. The dataset, assumptions and questions

**What the dataset holds.** I pinned DANDI:002058 version 0.261204.1934, the only published version; the paper cites none. There are 251 files:
- **241 imaging files.** Each has the raw movie but no ROIs, traces, or drug or stimulus times. The authors' own Excel and Prism analysis files are embedded in each, so every calcium measure comes from their ROI-averaged traces.
- **10 whole-cell recordings.** They have no stimulus, frequency or agonist labels. I recovered the 10, 50 and 100 Hz trains from the stimulus artifacts in the voltage.

**Problems found** (recorded as findings, with a notebook cell for each):
- **Critical:** 8 bath-application traces are each filed in two or three files, 4 of them under a different agonist or age. For example, one trace is NMDA at P14 in one file and DHPG at P7 in another.
- **Critical:** 26 stimulation response windows are identical across 28 of the 52 stimulation files, across animals and ages.
- **Major:**
  - The Prism projects contain data sheets copied from other experiments.
  - The movies have no ROIs, traces or event times, so the paper's measures can't be repeated from them.
  - Subject IDs are inconsistent: 8 IDs have two dates of birth, and 3 disagree with the authors' folder names.
  - The whole-cell recordings are unlabelled.
- **Minor:** counts differ from the paper's. For example, there are four files at P13, outside the paper's age groups.

**Assumptions** (each is a deviation in the record, with the outcome marked as resting on it):
- **Amplitude and area baseline.** I measure from the level just before the response, not the first frame. This follows the field's standard practice, and the authors' own Prism analyses set their baseline closer to that level in 48 of 74 cases. The notebook shows both readings; the choice decides fig1j and fig3-dhpg-p7-to-p14.
- **AP width.** An AP must stay above -20 mV for at least 0.1 ms, to reject artifacts that also cross -20 mV. The notebook shows 0.05 and 0.2 ms too; with 0.2 ms the bimodal claim would be reproduced.
- **Antagonist windows.** I took the authors' AP5 windows to be NMDA under AP5, going by their sheet names.

**Questions for the paper's authors** (recorded as methods_unavailable findings):
- Which baseline was used for Tables 2 and 3, and over which frames?
- Is the area unit percent times minutes?
- How were the antagonists applied, and which part of each 30-min recording was measured?

Also recorded:
- **Table 3 inconsistency (paper):** the 10 Hz P21 amplitude is printed as 8.0%; the data give 0.77%, which points to a misplaced decimal.
- **Age-group question (selection_undocumented):** were the P13 files and the GABA files at P14 and P21 excluded, or are their ages misrecorded?

**Questions to a reader:** none.

## 3. Where the protocol was unclear or didn't fit

1. **Conflicting rules for several readings.** Reader step 3 says a claim is reproduced if it matches under any listed reading. Step 1.6 says that when readings disagree, adopt the best-supported one as an assumption. For the baseline question I followed 1.6.
2. **A missing reading.** The claims file's units readings left out the unit the authors' own files use (percent times minutes). The criterion asks for "the reading that brings P7 within tolerance", so I added it and cited the dataset's Prism analyses.
3. **Analysis files inside the dataset.** The protocol doesn't say whether the authors' embedded Excel and Prism files count as the dataset's data or as derived results. I treated them as data.
4. **"Count each recording once" doesn't say which label to keep.** For copies filed under different labels I dropped both. For copies under the same label I kept one. The files as deposited are shown as a variant.
5. **Clock check not possible.** No file records drug or stimulus times, so I named every session as unchecked, as the protocol allows.
6. **Recovering missing labels from the signal.** The protocol doesn't say whether this is allowed or whether the claim should be blocked as metadata_insufficient. I recovered the trains from the artifacts and marked the AP-width choice as an assumption.
7. **Which reading goes in `measured`.** The protocol says to record "the first reading the criterion lists", which clashes with an adopted assumption. I recorded the adopted reading's values.

## 4. Runtime and failures

Analysis ran from 08:33 to about 09:52 UTC. The notebook takes 381 s: about 195 s streaming the analysis files and 160 s the whole-cell recordings. Nothing failed; the full notebook ran four times with no errors.

The ten files with odd names that git shows as untracked (`.bashrc`, `scripts`, `.mcp.json` and so on) were not made by this run. They are character devices the sandbox created at 08:32, before the run started, and I left them alone.
