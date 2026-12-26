The round-2 revision of `solyga-2021-01` is finished: no outcome changed and none is proposed, so a third verification round has nothing to review. The entry re-ran cleanly with 0 check errors. All 39 conclusions in the notebooks match the record. Nothing was committed.

## Outcomes
The totals stay at 29 reproduced, 7 partially reproduced, 3 not reproduced and 13 blocked. The verifier agreed with all 52.

## Corrected
- **`fig7s2-noise-no-duration-increase`:** I removed the sentence saying the data support the claim. The text now gives the correlation at each interval. In AAF the rate rises with duration at four of the six intervals and falls at 2000 ms.
- **`fig3c-offset-late-decode-better`:** I replaced the sentence saying that the choice of sessions explains most of the gap with figures for each window. The text now says the random-draw comparison is one-sided, because only the offset window can be drawn again.
- **`fig4s1-nine-clusters`:** the assumption now says which ranges of cluster numbers would give partially reproduced or reproduced.
- **Wording:** I also fixed the smaller points the verifier listed:
  - the cells that change class in Figure 5e
  - the 248 MGB onset-only cells in Figure 2 supplement 2g
  - the swapped MGB shares, which the Figure 4b legend prints too
  - the finding on the laser during the sound
  - the two decoder sessions that are exceptions to the trial rule

## Added
- **`fig7-noise-rebound`:** a noise test of the small local peaks near 200 ms.
  - Noise alone gives peaks as high in 19 to 77% of draws, so they are not counted.
  - The first clear local peak is at 222.5 ms, just outside the tolerance.
  - The text says that a literal reading of the criterion would give reproduced.
- **Field lists:** every distinct data file's fields are now printed. None of the Figure 3 files marks the laser, the tone duration or the animal.
- **Substitute for blocked claims:** the Figure 3 files hold best frequencies, which I had missed. In those task cells, the ones tuned to 6 to 30 kHz do have larger offset responses, unlike the paper's report for `fig2s2e-splatter-best-frequency`. The difference is as large with the slow ramp, so it does not point to splatter. The claim stays blocked, because it rests on passive recordings that are not in the dataset.

## Finding severities
I took the verifier's rating in both cases:
- **Finding 1 (swapped region codes):** critical to major.
- **Finding 6 (decoder sessions that share units):** major to critical.

## Not done
- **Other decoder readings:** laser-off trials only, 1 s tones only, and random draws for the other windows cannot be run from the deposited files.
- **Reader questions:** I added none. The one misreading the verifier reported, the layer border at 350 µm, has been in `questions/solyga-2021.yaml` since round 1.
- **Other changes in the tree:** `tools/build_site.py` and two site assets were already modified, and I left them alone.
