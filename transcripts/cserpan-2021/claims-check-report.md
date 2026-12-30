**Checker:** `claims/cserpan-2021.yaml: 20 claims, 20 quotes, 25 statistical values, 0 problems` (the same before and after my edits).

I read the file against the full text, recomputed Table 1, and read the detector code at the cited commit. The quotes, statistics, expected values and tolerances are the paper's, and I changed none. Every main finding has a claim, and no claim comes from another source.

**Changes, by claim**
- **`fig2a-reliability-10min` (and header), forming 10-min intervals:** dropping an odd last 5-min interval could decide the claim, but Table 1 rules it out. Its values of 17%, 50% and 83% cannot come from 3 pairs, and patients 14 and 27 would have no pair. It is now a variant only.
- **`fig2a-reliability-10min` (and header), which patients:** the file treated ">20 min" as four or more intervals. By Table 1, 24 patients have 20 min or more and only 19 have more than 20. Both are now readings, beside the 26 patients with a value in Table 1.
- **`rate-csws-highest`:** the statement left out "regardless of aetiology", which the quoted sentence says. I added it.
- **`table2-seizure-frequency-rba`:** the logarithm's base was left open. Table 1's values give the printed coefficient and interval with base 10 and not with the natural logarithm, so base 10 is now compared and the natural logarithm is shown beside it.
- **Header only:** I added the dataset version the paper cites (1.0.1) and two details of the code's artefact rejection (Stage III).

**Still open**

These are named in the file with their readings:
- How one HFO rate per patient is formed: the channel with the highest rate, or all channels together.
- How the random products are pooled in the reliability measure.
- The formula for HFO frequency.
- The windows for ripple band activity.
- The settings of the SPSS procedure.
- Which patients had a hemispherotomy.

Two other points remain:
- **The paper disagrees with itself on reliability:** Table 1 has 16 of 26 patients at 100% and a median of 100% in older children, while the text has 15 and 80%. The expected values follow the text.
- **Figures not checked:** there is no PDF, so only the legends were read.

**Ready:** yes. The file is fit for an attempt (`ready: true`, recorded under `checks`). Nothing was committed or pushed.
