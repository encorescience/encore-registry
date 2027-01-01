## Round 2 revision of `bursley-2016-01`

**Outcomes:** none changed and none are proposed for change. The verifier agreed with all 13: 5 reproduced, 1 partially reproduced, 6 not reproduced and 1 blocked. The full run passed in 14 minutes, the entry check gives 0 errors, and every analysis number is the same as in the previous run.

### Outputs added to the notebook
- **Snapshots:** 00001 and 1.0.0 are now compared file by file. Only `CHANGES` and `dataset_description.json` differ.
- **Earlier realignment:** the header description of all 35 BOLD files reads FSL5.0. A word search of the README, `CHANGES` and JSON files finds no mention of realignment or motion correction.
- **Data read:** the image processing reads 3.75 GB.
- **Temporal claim, reading (b):** p is 0.05 or more in 4 of its 24 two-block rows. The conclusion now calls this reading mixed; reading (a) still decides.

### Wording corrected
- **All nine unsupported sentences:** each is now removed, reworded or backed by a printed output.
- **Left DLPFC encoding:** the README and summary table now say "unstable" beside this outcome. The notebook and record say that the files cannot confirm when the joint mean was chosen.
- **PrC encoding:** the record now gives the three-block variant (55.7%, p = 0.049). The README no longer says this result depends on dropping the first 4 volumes.
- **My summary of round 1:** I added two sensitivity results I had left out of the verifier's reason for left DLPFC encoding (p = 0.003 and p = 0.024).

### Critical finding (sub-07 and sub-11 share images)
The verifier agreed with the `critical` rating, so it stays. The finding now names the two other cells that support it. It also says that 15 subjects share that task order, so the order alone does not identify the person.

### Not done
- **SPM8:** not run, because it needs MATLAB. The PrC match in the encoding map therefore still depends on the ANTs normalization.
- **Subject-specific hippocampus:** not run. The paper names no segmentation tool, the criterion lets the atlas decide, and the verifier accepted this.
- **Classifier power:** not measured. The text now says slow signal change "probably" leaves little power.
- **Questions for a reader:** none added, as the verifier found no misreading in the claims file.
- **Runtime:** the README and `entry.yaml` give about 20 minutes. The last two runs took 14 and 19.
