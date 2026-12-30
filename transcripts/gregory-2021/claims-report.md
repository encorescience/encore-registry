`claims/gregory-2021.yaml` is written, with 30 claims, and is not committed. The one thing I could not use is the paper's EEG analysis scripts. They are deposited only inside the dataset, so I did not open them.

## Text read
- **Main text:** the PubMed Central copy of the published paper (PMC9164206), including the Methods and figure legends.
- **Supplement:** the full text of `scan-21-182-File002.docx`, plus its cluster-plot and individual-differences figures.
- **Also read:** the linked preregistration, and the file list and read-me files of the linked OSF project, which has no EEG analysis scripts.

## Claims
- All 30 have a quote and a criterion, 27 have statistics, and 13 have expected values.
- Three rest on data held elsewhere: two on the online Experiment 2 and one on the avatar ratings, both on OSF.
- **Quote check:** 0 problems when the checker gets the main text and the text I extracted from the docx.
- **Main text alone:** it reports 19 problems, all in the seven claims quoted from the supplement. The second reader needs the supplement as text too.

## Details the paper leaves open

| Detail | Readings named |
|---|---|
| Rejected trials and ICA components | authors' own cleaned data or lists; a new cleaning held against the printed averages |
| Two-tailed cluster P | two-sided P; one tail's P against 0.05 |
| Minimum neighbouring electrodes | FieldTrip default (none); 2 |
| CPz after re-referencing | left out; restored |
| EEG participants (47, inferred from the ERP tests) | the 47 the authors used; everyone with usable EEG |
| Joining valid and invalid trials in cue comparisons | pooled trials; mean of the two averages |
| Electrodes for the post hoc theta test | union of both lists; non-social list; electrodes in both |
| Electrodes behind the Figure 3 sentence | both sets; anterior for theta and posterior for alpha |
| Reaction-time summary | mean; median |
| ERP trials | correct location answers only; all clean trials |
| ERP cue side | participant's view; avatar's own side |
| Test for the avatar ratings | paired over participants; over all single ratings |

If the deposited scripts settle any of these, the file tells the author to follow the scripts and cite them.

## Missing or inconsistent in the paper
- **Not supplied:** the images of Figures 2 to 4, which I read from their legends.
- **Not printed:** P values for the alpha cue-shift and 1.5 to 2.5 s comparisons, the sample size for the cluster tests, and units for the ERP amplitudes (microvolts assumed).
- **Printed statistics that disagree:** t(48) = 1.102 with P = 0.315, and F(1,48) = 0.142 with P = 0.798. The criteria do not use either as a value to match.
- **Wording that disagrees:** the Abstract says theta increased during cueing, while the Results say it decreased. The Results also cite Figure 4 Panel C for a theta effect that the legend places in Panel B.
