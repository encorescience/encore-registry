I've answered every point in the round-2 report, and all 54 outcomes stay as verified: 33 reproduced, 15 partially reproduced and 6 not reproduced. No change is proposed. The full run passed in 39 minutes with a peak of 11.4 GB of memory, and `entry.py check` gives 0 errors. The notebook, notes and README match the new numbers, and nothing is committed or pushed.

## Outcomes
- **Letter against judgement:** `fig2e-fsb-layers` stays not reproduced. The result now says this goes against the letter of the criterion. Over the nine flies, the first peak can't be told apart from the trough behind it (p = 1.000 and 0.301).
- **Sign of the turn:** `figs3d-acceleration-same-pattern` stays partially reproduced. The text now says it would be reproduced if positive dRotLabZ is a left turn.

## Added
- **Other pairing of turn and side:** now also run for the lobula, the fan-shaped body, the filters chosen by correlation, the network searches and the NBLAST replacement.
    - The lobula claim would meet its criterion.
    - The turning network would have at most 12 cells, so the network-size and descending-neuron claims would not be reproduced.
- **Other walking variables:** now run for figs6c and figs7, and both claims hold.
- **figs6a:** five seeds in all nine flies, both bins for 100 um, and a comparison with the paper's values in both units.

## Corrected
- **figs6a:** our values are 229 to 882 times the paper's per voxel, and 7 to 26 times per um3. With the other pairing, three to five flies pass depending on the seed. The `measured` values now match the output.
- **Pairing:** it is no longer called the paper's own. The text now cites the script comment that labels positive dRotLabZ as left.
- **Smaller fixes:** wording for fig3cd and fig6b, findings 2, 7 and 12, two missing `assumed` flags, and the round-1 entries, including the dropped "†" and "(weak)" marks.
- **Code:** movie chunks are now added in a fixed order, so repeated runs agree. Expired download links for the atlas files are renewed.

## Not done
- **Findings 10 and 11 are not merged**, because findings must keep their order and numbers.
- **Mirroring is unresolved:** the files can't show whether exactly one of the two images is mirrored. It remains a stated assumption and a question for the authors.
- **Nothing to record in two places:** no finding is rated `critical`, and the verifier found no misreading in the claims file, so there is no questions file.
