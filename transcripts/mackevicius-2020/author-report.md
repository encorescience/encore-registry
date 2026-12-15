I finished steps 1 to 5 and ran the handover. 12 of the 19 recorded-data claims were tested: 8 reproduced, 9 partially reproduced and 2 not reproduced; 5 claims are blocked. The checks pass (`entry.py check` gives 0 errors), the notebook passed `entry.py all` in 44 minutes, and the handover is in `executed/mackevicius-2020/handover/`. Nothing is committed.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| fig2e-projector-population-peak | Partially reproduced: peak at -19 ms, but 610 of 5×10⁶ controls reach it |
| fig2e-projectors-song-locked | Reproduced: 19 of 29 locked, the same under all five seeds |
| fig2e-projector-latencies | Reproduced: median -15 ms, range -42 to +26 ms |
| figs2-nonidentified-population-peak | Reproduced: +15 ms, no control above the peak |
| figs2-nonidentified-song-locked | Reproduced under reading (b): 36 locked, 19 peaking after onset, 17 before |
| fig3-subsong-onset-bursts | Partially reproduced: 17 units are 50 dph or younger; the stage label gives exactly 6 (4 projectors) |
| fig3c-latencies-before-onset | Reproduced, only under the Gaussian-smoothing readings: 80%, 80%, 89–90% |
| fig3cd-nif-earlier-tighter-than-hvc | Blocked (too large): the HVC data are CRCNS am-3, about 50 GB, not processed |
| figs3-no-latency-position-correlation | Partially reproduced: R² = 0.144 matches, but both tests find a correlation |
| methods-isolate-vs-raised | Not reproduced: all 8 numbers match, but song locking differs between groups (Fisher p = 0.04, t-test p = 0.006) |
| fig4-singing-syllable-selectivity | Reproduced, as an assumption (set taken from the paper's code): 6 of 8 |
| fig4e-example-neuron-singing | Not reproduced as the criterion selects; the unit the paper's code plots (row 31) matches exactly |
| fig5g-tutoring-population-peak | Partially reproduced: peaks at 14, 2 and 15 ms; the projector peak has p ≈ 0.011 |
| fig5-tutor-locked-neurons | Reproduced: 50 neurons, 8 projectors, median 13 ms |
| fig5-tutor-dips | Partially reproduced, seed-sensitive: counts 6 and 1 match; rate changes do not |
| overlap-singing-and-tutoring | Partially reproduced, seed-sensitive: counts match; tutoring mean 17.8 ms |
| figs4-no-offset-response | Partially reproduced, seed-sensitive: no population modulation; 1 unit under the claim's own seed, 2 under the four others |
| fig6-tutoring-syllable-selectivity | Reproduced: 6 of 8, mean F 13.9 |
| fig6d-example-neuron-tutoring | Partially reproduced: 351 syllables and P above S match; F is 14.4, not 8.5 |
| 4 model claims (Figs. 7–9) | Blocked (not runnable): MATLAB simulations, not run |

### 2. Dataset, assumptions, questions
- **Version:** the data set is unversioned; I pinned it by DOI and the MD5 sums, and the notebook header says why.
- **Data:** the data are one 16.7 GB `data.tar.gz`, streamed once (about 15 minutes) to read the annotation files. Counts match the paper: 89 and 103 single units, 29 projectors in each, 24 units in both contexts, 20 birds.
- **Code:** the paper's analysis code is in `code.zip`, and I took the open method details from it. My per-unit results agree with the authors' own results in the spreadsheet for 189 of 192 tests.
- **Data findings (all minor):**
  - The spreadsheet lacks the `SONG_INCLUDE_KS` and `TUTOR_INCLUDE_KS` columns that the figure code selects on.
  - Five annotation files are in MATLAB 7.3 format, each beside an undocumented `analysis_old.mat`.
  - Row 311 has 24 neural files for 12 audio files.
  - The units recorded on the second rig have no histology positions.
  - The Fig. 4d,e example unit is not marked as a projector in the spreadsheet, though the paper calls it one.
- **Paper findings:**
  - "5×10⁶ controls" does not fit "p < 2×10⁻⁶"; 5×10⁵ would.
  - The paper's six subsong neurons do not fit the "50 dph or younger" definition in the Fig. 3c legend.
- **Assumptions:** one, on fig4 (the code's set). Two questions are recorded for the paper's authors: how the Fig. 6d F of 8.5 was computed, and which test found no isolate difference.
- **Questions to a reader** (`questions/mackevicius-2020.yaml`), on three claims:
  - the subsong rule (fig3-subsong-onset-bursts);
  - which unit is the Fig. 4e example (fig4e-example-neuron-singing);
  - which comparison the population test uses (fig2e-projector-population-peak, also bearing on fig5g).

### 3. Protocol gaps
1. **Tar.gz data sets:** `docs/archives/crcns.md` covers zip only, and a tar.gz cannot be opened in place. I streamed it with `tarfile` in `r|gz` mode over fsspec.
2. **Development cache:** the 15-minute streaming pass made it impractical to develop on the live stream. I kept reduced copies of the annotation files in `$TMPDIR` for development only; the entry streams.
3. **Shared tests:** the single-unit tests feed many claims, and the protocol assumes one generator per claim. I used one seed family per context (singing, tutoring) and recorded this as a deviation.
4. **Example units:** "Take from the code" and "the criterion binds" conflict when the paper's code names an example unit that the criterion's selection excludes. I followed the criterion and asked a reader.
5. **README invalidates the run:** the README is part of the run hash, so writing it after the run forced a third full 44-minute run. The protocol could say to write the README before the final run.
6. **Finding cells:** the rule giving each data finding its own tagged cell is easy to miss until late, and adding the cells cost a re-run.
7. **Questions file key:** the `dataset` key format for a CRCNS data set is not specified. I used `crcns:am-4`.

### 4. Runtime and failures
- **Notebook:** 44 minutes per run (about 15 minutes of it streaming the data), peak memory 0.7 GB. It ran three times; outputs were identical apart from the added cells.
- **Failures:** nothing failed in the final runs. The five MATLAB 7.3 annotation files first broke `scipy.io.loadmat`, so I added an h5py reader.
- **Not done:** the MATLAB model claims and the am-3 HVC comparison.
- **Stray files:** empty `.claude/` and `scripts/` folders and some dotfiles in the repository root appeared during the session; I did not create them and left them alone.
