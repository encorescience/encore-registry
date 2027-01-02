I wrote `claims/braboszcz-2017.yaml`. The quote checker reports 0 problems.

**Text read**
- I read the PubMed Central version of record (PMC5261734): main text, Methods, Tables 1 to 3 and figure legends. It lists no supplement, and no PDF was supplied.
- I checked Tables 1 and 2 against the JATS XML and viewed Figures 3 to 6 on the publisher's site.
- **Code:** the data availability statement is missing from the stored text. It points to Zenodo 57911, which holds two R scripts, for the ANOVAs and the boxplot, and I read both. I listed that record's file names but opened no data file. For ds003969 I read only the title, README and reference link.

**Counts**

| Claims | With quote | With statistics | With criterion | With expected values |
|---|---|---|---|---|
| 43 | 43 | 31 | 42 | 9 |

The one claim without a criterion, `table2-depth-ratings`, is settled by its expected values.

**Details the paper leaves open, with the readings named**
- **Which 64 subjects:** identified by the dataset or Zenodo; groups redrawn to the stated constraints; or all recorded subjects.
- **Preprocessing by eye:** the removed electrodes, removed components and changed thresholds are not listed, so any stand-in is an assumption. Removed electrodes may be interpolated or left missing.
- **Parieto-occipital electrodes:** those marked in all three Fig 4A maps (read off the image); all P, PO, O and Iz; or PO and O only.
- **Frontal electrodes:** Fp, AF and F, with or without FC.
- **Power measures:** the order of averaging, how MED and IMW are combined, and mean or median band power per electrode.
- **Cluster test:** 0.05 or 0.025 per tail.
- **Fig 3:** which groups are compared.
- **Gamma to low-frequency ratio:** the band (60-110 or 60-100 Hz), linear or dB, the electrodes, paired or unpaired (the paper's 15 degrees of freedom imply paired), and the Bonferroni count.
- **Artifact components:** the clustering threshold, the test and the band.
- **Questionnaires:** how relaxation and hindrance items are combined.
- **Himalayan yoga 10-11 Hz decrease:** what it is relative to. It appears only in the Abstract and Discussion, and the Results report no such test.

**Registry choices, not the paper's:** a few dividing lines are mine, because the paper gives no number. They are half of the electrode set for Fig 4A, more than half of the bins for Fig 3, and p from 0.05 to 0.10 for a trend. The Fig 4A line is flagged in its criterion; the other two are stated there but not marked as registry choices.

**Inconsistencies noted in the file**
- Table 2's column headings do not fit the text.
- The boxplot script and the Fig 4C legend name different conditions.
- Fig 4C and Fig 4D show different value ranges for the same measure.
- The ANOVA script's function is not the classical mixed ANOVA that the reported degrees of freedom imply. The Methods version decides, and the script's is a variant.

**Missing from the paper:** the subject list, the electrode lists, the preprocessing records, and the EEG, permutation and correlation code. None of these stopped a claim from being written.
