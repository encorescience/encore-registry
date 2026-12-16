I finished steps 1 to 6 of the Author section. Seven of the 37 claims were tested and 30 are blocked, mostly because the data they need are not in the dataset. The last clean `python tools/entry.py all entries/brondi-2020` passed: 0 check errors, and the notebooks took 7 and 39 minutes. The handover is in `executed/brondi-2020/handover/`. Nothing was committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| figs6abc-rate-vs-cells-surround | Partially reproduced. Part C holds in 9 of 9 FOVs (paired t p about 0.001). Parts A and B need slice data that are not in the dataset. |
| figs6d-expression-level | Not reproduced, resting on assumptions about which FOVs and what fluorescence measure the paper used |
| fig3b-large-artifacts-discarded | Not reproduced. 1 of 28 awake acquisitions is flagged (paper 5 of 26); 21 or 13 of 260 anesthetized ones are flagged, depending on the reading (paper 0 of 22). |
| fig3de-pixel-reassignment | Reproduced under the count reading the claims file allows (14.6 against 10 ± 8). SNR is higher after reassignment. |
| methods-pc1-variance | Reproduced: 15.8, 12.5, 34.5 and 63.5%, all within the paper's SDs |
| fig4cd-neuropil-pc1-correlation | Partially reproduced. Panel D holds. Panel C's mean r is 0.494 at surround 0. |
| fig4f-neuropil-reduces-correlation | Reproduced: all three strategies lower the correlation, p ≈ 0 |
| fig3f-reassignment-tracks-y, fig3f-x-not-significant | Blocked (`other`): NoRMCorre was not run |
| 28 others (Figures 2, 3A, 5–7, S1, S2, S4, S5, S7–S9, intro, SVM, photodamage) | Blocked (`data_missing`) |

**2. Dataset, assumptions and questions**
- **What it holds:** EBRAINS 74DX-JVC v1, the only published version, which the paper does not cite. It has 289 SLS acquisitions from 26 mice, one segmentation `.mat` per trajectory, air-puff `.abf` files, and one raster example.
- **What is missing:** the raster series compared with SLS, the juxtasomal recordings, the test scans and the histology (major). Nothing links an acquisition to a figure, and the dataset holds more mice than the paper reports (major).
- **Minor findings:**
  - Three acquisitions lack `.tif` files that their `.xml` lists.
  - One acquisition (902) is stub files, and its folder's `.mat` cannot be read.
  - `data_summary.csv` omits three folders.
  - The per-file time stamps in the `.xml` follow the raster frame period, not the timing of the lines.
  - Pixel size, dwell time and bit depth differ from the paper.
  - The `.mat` and `.abf` fields are not described.
- **Duplicates:** none; all .tif checksums are distinct.
- **Assumptions:** for figs6d, which FOVs were used, the `reference_image` mean as the FOV fluorescence, and how the rate test was paired. For fig3de, global neuropil subtraction comes before reassignment.
- **Questions for the authors:** recorded as a `methods_unavailable` finding. They ask which acquisitions each figure used, what is scaled by 0.7 in the neuropil subtraction, how reassigned pixels are counted, and how local neuropil is defined at surrounds 0 and 1. A `paper_inconsistency` finding covers the Figure 4C legend's test of surround 3 against 4 while the panel spans 0 to 3.
- **Questions to a reader:** none.

**3. Where the protocol was unclear or did not fit**
1. The protocol has no rule for a claim whose paper subset (for example "26 awake, 22 anesthetized") cannot be identified among more data. I used every acquisition, reported counts per mouse, and recorded this as a deviation without `assumed`.
2. A claim that needs software I did not install (NoRMCorre) fits no `blocked_by` value well. I used `other` and said in the notes that it was not tried.
3. There is no guidance for counting claims as "partial" when part of the criterion cannot be tested, as opposed to failing. I recorded figs6abc as partially reproduced and said why in the notes.
4. Pixel reassignment over every line, as the Methods describe, was too slow for the time limit. I moved the window by 5 s and recorded that as a deviation.
5. Several `.xml` files and cells share the `sanity` tag, and there is no rule for which one a finding's `output` should name. I gave each finding a cell of its own.
6. The EBRAINS listing returns at most 1000 objects per page, which `ebrains.md` does not mention, and a full listing takes about 4 minutes. I listed folders by prefix instead.

**4. Runtime and failures**
- The run took about 3.5 h of wall time, including three full runs of the pixel notebook (about 40 minutes each).
- The data proxy sometimes returned 404 or 500 for listed files; one run lost 11 acquisitions this way. I added retries with pauses and a second attempt in the notebook, and the final run read all 288 readable acquisitions.
- The `runtime_minutes` in `entry.yaml` (6 and 45) were estimates and not updated, because editing it would invalidate the run stamp.
- A few device-node dotfiles and an empty `.claude/` folder appear in the checkout; they come from the sandbox, not from me.
