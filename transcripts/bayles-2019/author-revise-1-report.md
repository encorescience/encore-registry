Round 1 is recorded and no outcomes changed: the verifier's outcome matches the record on all 36 claims (19 reproduced, 3 not reproduced, 14 blocked). The final `python tools/entry.py all` run passes with 0 errors, and the conclusions match its numbers.

**Conclusions corrected**
- **`fig1c-right-atrium-ne-ach`:** the text now gives both results. It is reproduced with the paper's five females and would not be with all six. It also says Female Rat 3 was picked by matching Figure 1C, so the matching means are not independent evidence. That rat is an outlier by Grubbs' test (1.91 and 2.01, limit 1.887).
- **`gene-filter-count`:** now described as close to circular. I removed the sentence saying the rule made the table.
- **`fig1b-base-to-apex-gradient`:** now says p < 0.0001 needs the right ventricle in the model. The left ventricle alone gives p = 0.0028, or 0.0034 with a sphericity correction.
- **`rnaseq-depth-and-mapping`:** the mapping half is now called weak evidence.

**Outputs added**
- **Read sample:** pairs from the middle of each file map at the same rate as the first pairs (83.5% and 83.7%, with the same bases unknown in both).
- **Blots:** I added saturation per band and eight sets of measurement choices. The apex p runs from 0.030 to 0.102, so the claim stays blocked. One reading (optical density, main band) comes close to Figure 5B and gives p = 0.061; the conclusion says so.
- **HPLC workbook:** the sheet headers and all text cells are printed. There is no exclusion note and no detection limit.
- **Other checks:** the analysis report in `files/docs` was made from other counts, no figure label was missed, and the Bardsley data (SPARC:139) are compared without a judgement.

I also added a question for a reader in `questions/bayles-2019.yaml`: the claims file says both to use all values and to use five females.

**Not done, and why**
- **PCR images not displayed:** the entry rules allow no figure read from an image file. I counted the marks in each panel instead, and there are no individual points.
- **One library missing from the mapping rate:** the European Nucleotide Archive stopped serving the second read file of SRR8258208 during this session. The rates now cover 11 libraries (97.26% mapped, 85.13% uniquely). The notebook includes that library again if the file returns, and the numbers in the text would then need updating.
- **Helper functions:** I did not test them on synthetic inputs, which the verifier also could not do.
