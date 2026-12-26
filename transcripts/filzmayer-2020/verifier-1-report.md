**Verifier report, round 1: doi:10.1038/s41598-020-70216-6 against SPARC:124 v2**

All 39 claims in the claims file come out blocked. That matches the notebook, and I found no problem that changes an outcome.

My view was not fully independent, because the status table was left in cell 0 and I saw the author's 39 statuses before judging. I based each outcome on the notebook outputs, the claims file and my own archive queries.

**Archive check.** I queried the API and read `readme.md`, the metadata CSVs, `subjects.xlsx`, `samples.xlsx`, `dataset_description.xlsx` and `primary/manifest.xlsx`.
- `files/` holds 54 trace workbooks (29 compression, 25 stretch) and four metadata sheets.
- `samples.xlsx` gives "Colon, inner submucosal plexus" for all 54 samples. The `involvesAnatomicalRegion` field is empty for all 54.
- There are no images, staining, neuron areas or human files.
- The readme and `dataset_description.xlsx` name proximal and distal colon only for the study as a whole.

## A. Outcomes

| Claim id | Outcome | Reason |
|---|---|---|
| fig1-compression-reproducible | blocked: data_missing | One trace per neuron (cells 3, 6). Both readings need a second injection. |
| fig1a-compression-count-by-region | blocked: metadata_insufficient | No region or application label (cell 5; confirmed in the archive metadata). |
| fig1b-compression-burst-by-region | blocked: metadata_insufficient | As fig1a. Burst frequency can be computed but not split by region. |
| fig2-stretch-reproducible | blocked: data_missing | One trace per neuron, no second stretch. |
| fig2a-stretch-count-by-region | blocked: metadata_insufficient | No region or application label. |
| fig2b-stretch-burst-by-region | blocked: metadata_insufficient | As fig2a. |
| compression-sensitive-percent | blocked: data_missing | No count of all neurons per ganglion, and no region. |
| stretch-sensitive-percent | blocked: data_missing | Same. |
| stretch-area-change | blocked: data_missing | No neuron areas or images, and no region. |
| fig3a-stretch-spikes-proximal | blocked: data_missing | Spikes can be counted, but there is no stretch index and no region. |
| fig3b-stretch-spikes-distal | blocked: data_missing | Same. |
| similar-distortion-nonresponders | blocked: data_missing | No areas, and no neurons labelled as non-responding. |
| fig4-paired-percent-burst | blocked: data_missing | No ganglion has both stimuli (cell 5 prints 0). |
| fig4-paired-overlap | blocked: data_missing | Same. |
| fig4-both-burst | blocked: data_missing | Same. |
| neurons-per-ganglion | blocked: data_missing | No immunohistochemistry counts. |
| nos-proportion-overall | blocked: data_missing | No immunohistochemistry. |
| fig6a-compression-code-proximal | blocked: data_missing | No staining result per neuron. |
| fig6a-compression-code-distal | blocked: data_missing | Same. |
| fig6b-stretch-code-proximal | blocked: data_missing | Same. |
| fig6b-stretch-code-distal | blocked: data_missing | Same. |
| sp-only-with-chat | blocked: data_missing | Same. |
| fig6-majority-chat | blocked: data_missing | Same. |
| fig6-nos-men-higher-distal | blocked: data_missing | No staining, no region. |
| nos-men-significant-distal | blocked: data_missing | Same. |
| chat-sp-no-region-difference | blocked: data_missing | Same. |
| nos-men-reflect-overall | blocked: data_missing | Same. |
| no-age-effect-responsiveness | blocked: metadata_insufficient | Either verdict needs grouping (a), within region, which cannot be formed. Grouping (b), pooled, gives counts p = 0.133 and 0.927. Burst p < 0.05 occurs in 0 of 28 compression tests and 4 of 28 stretch tests (cell 13). |
| no-age-effect-chemical-code | blocked: data_missing | Ages are present, staining is not. |
| human-compression-sensitive | blocked: data_missing | All 54 samples are Sus scrofa. |
| human-stretch-spikes | blocked: data_missing | No human recordings. |
| human-efs-calcium | blocked: data_missing | No human or Ca data. |
| fig7b-human-stretch-calcium | blocked: data_missing | Same. |
| human-stretch-ganglion-area | blocked: data_missing | Same. |
| fig7b-human-second-stretch | blocked: data_missing | Same. |
| fig7b-human-peak-similar | blocked: data_missing | Same. |
| human-time-to-peak-similar | blocked: data_missing | Same. |
| human-slowly-adapting | blocked: data_missing | Same. |
| pig-human-comparable | blocked: data_missing | The human side is absent. The criterion also gives no decision rule. |

**Could any blocked claim be partly tested?** Only `no-age-effect-responsiveness`, under grouping (b), and the notebook runs it. The other porcine imaging claims allow description only.

**Other datasets.** Author and topic searches on the archive found no other deposit of this paper's data. SPARC:209 covers ChAT and NOS in porcine submucosal plexus, but it belongs to a different paper (10.1007/s00441-020-03286-7). It does not unblock the NOS claims.

## B. Problems

1. [does not affect a conclusion] **Stimulus artefacts count as spikes (cell 13, `spikes`).**
   - At window 25 and threshold 5, inverted compression traces give 68 detections against 363 upright, compared with 5 against 131 for stretch.
   - The Figure 4 legend says the first deflection after compression is a mechanical artefact, and it is not excluded.
   - In the cell 14 figure, the only detection in 20190326_G3 sits at stretch onset, at the start of an oscillation.
   - Compression burst frequencies should not be quoted as measurements.

2. [does not affect a conclusion] **The stretch age result depends on the detector (cell 13).**
   - The four significant settings all use window 41: neuron unit at thresholds 5, 5.5 and 6 (p = 0.049, 0.027, 0.013) and ganglion unit at 6 (p = 0.048).
   - The 24-week group is higher in 13 of 14 settings for each unit.
   - Any summary should not say that the pooled data show no age effect on stretch burst frequency.

3. [does not affect a conclusion] **Many traces drop out of the burst tests (cell 13).** At the default setting, 29 of 60 stretch traces and 21 of 97 compression traces have fewer than two spikes. This follows from the claims file's first-to-last-spike reading.

4. [does not affect a conclusion] **Responsive neurons are counted under one reading only (cell 13).**
   - Every deposited trace is taken as a responder, and this is stated as an assumption. Counting only traces with a detected spike was not run.
   - The assumption is plausible. The paper's percentages and neuron totals imply about 89 compression and 64 stretch responders, against 97 and 60 distinct traces.

5. [does not affect a conclusion] **The search for missing labels is incomplete (cell 5).**
   - It reads only the first 1000 rows of each sheet, omits `dataset_description.xlsx` and the readme, and uses whole words only, so "prox" or "1st" would be missed.
   - I read the omitted files, and neither gives a region per sample.

6. [does not affect a conclusion] **Signs that the deposit is incomplete are not reported (cells 0, 6).**
   - The readme says the dataset is "currently undergoing image registration and will be updated" and gives a size of about 1 GB. The API reports about 23 MB.
   - `dataset_description.xlsx` marks completeness as "hasNEXT" and names a parent dataset.
   - These support the data_missing outcomes and belong in the notebook.

7. [does not affect a conclusion] **One of two linked protocols is cited (`men_traces.py` docstring).** The archive also links 10.17504/protocols.io.bpcamise, from which btv3nn8n was forked. The statement that the protocol gives no spike rule covers only btv3nn8n.

8. [does not affect a conclusion] **The time base is unresolved (cells 4, 11, 12).**
   - The 500-frame compression mark is 400 ms at 1.25 kHz, not the stated 500 ms. The 1.6 s recording length supports 1.25 kHz.
   - The notebook reports the conflict. A single different rate would rescale every burst frequency and leave the Mann-Whitney p values unchanged.

9. [does not affect a conclusion] **Some file identities are doubtful (cells 3, 7).**
   - One stretch trace is filed under two subjects, and the notebook handles this by counting it once.
   - Two file names disagree with their folders (20181010 against 20191010, 20190916_2 against 20190912_2). The age is taken from the folder without comment.

10. [does not affect a conclusion] **Block reasons for the four region claims name only the metadata.** With one trace per neuron, the second-stimulus half of fig1a, fig1b, fig2a and fig2b is also missing data.

**Checks that passed**
- The numbers derive from the loaded files, which are checked by SHA-256. There is no training and test split.
- `burst_frequency` returned 15.0 spikes/s for three spikes over 0.2 s, and undefined for one spike.
- On synthetic traces with five spikes, the detector found 4.94 on average at 5 times the noise and 5.0 at 8 times. It gave 0.015 false detections per noise-only trace and 0.72 with added vibration.
- Cell 0 lists the same 39 ids as the claims file.

**Claims file.** Every quote is in the paper text, and I found no misreading. Its arithmetic for the distal SP percentage (no count up to 150 fits reading (b)) also holds.

## C. What I could not check

- **Workbook contents.** I did not download the trace workbooks. Printing each workbook's sheet names, legend text and column headers, plus the number of empty columns dropped by `ganglion()`, would show whether any label or non-responding neuron was missed.
- **Detector accuracy on real traces.** A figure of raw and standardised traces for all 157 distinct neurons, with detections marked, would allow a check by eye. Cell 14 shows six.
- **Artefact influence.** Rerunning the cell 13 tests without detections close to stimulus onset would show how far the burst results depend on them.
- **Protocol steps.** The protocols.io pages gave me only the abstracts, so I could not confirm that neither protocol has a spike rule. Quoting the analysis steps of both would settle it.
- **Portal searches.** Cell 6 says these were run outside the notebook. Including the queries and results would make them checkable.
- **Reference documents.** `docs/protocol.md` and `docs/archives/` were not in my materials, so I worked from the task's description of them.
