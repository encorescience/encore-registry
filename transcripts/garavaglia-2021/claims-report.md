I wrote `claims/garavaglia-2021.yaml`, and it passes the quote checker with 0 problems. Nothing is committed.

## Text read
- **Paper:** the version of record (PMC8500436), including Methods, legends and Tables 1 to 9. It has no supplement and links no code.
- **From the PLOS page:** the stored text lacks the reference list and the Data Availability statement, so I read those there. I also read Figures 1 to 4 there as images.
- **Preprint:** I read the authors' arXiv:1810.04269 for method details only. No quote or expected value comes from it.
- **Dataset:** only its PhysioNet description. It has 147 people, against the 154 volunteers in the paper.

## Claims

| | Count |
|---|---|
| Claims | 30 |
| With quotes | 30 |
| With criteria | 30 |
| With statistics | 10 |
| With expected values | 11 |
| `dataset` | 13 |
| `with_inputs` | 17 |

- **`dataset` claims:** the trends in the volunteers' own series, the rMSSD and pNN50 fits below 12 years, and most of the α and β findings.
- **`with_inputs` claims:** these need values from other studies, two PhysioNet databases, or both. Volunteers-only results are shown as a variant and do not decide them.

## Open details and the readings named
- **Age exactly 12:** put in the lower group, or left out.
- **Gender ANCOVA:** common slope, or with an age by gender product. Claims of no difference use the common slope.
- **Frequency range for β:** "optimal for each participant", with no rule given. The readings are a fixed range per beat, the same range in Hz, or an upper limit chosen per person.
- **Locating the minimum near one year:** two joined lines, or a quadratic in log age.
- **The 41 PhysioNet series:** not listed. Either those passing the artifact criteria, or all recordings.
- **Cut at 12 years and two laws against a quadratic:** two measures of fit each.
- **Source of the gender data above 12:** references 33 and 35, or 33 alone.
- **Rise in old age:** starting at 30 or at 40 years.
- **Spread of α0:** raw, or after removing the age trend.
- **Standard choices:** significance at 0.05, no spectral taper, and every integer DFA scale.

Where the paper gives no measure or test, some thresholds are my own and are mostly labelled as rules of the file. Examples are 0.5 to 2 years for "around one year", and 90% of points inside a band. The second reader should look at these first.

Tolerances are the paper's error or 10%, whichever is larger. Some printed errors are too small for the reported spread and N.

## Missing from the paper
- The values taken from references 2, 33, 34 and 35, and how they were extracted. This may block many of the `with_inputs` claims.
- Which PhysioNet recordings were used, and why N differs between the fits.
- The β procedure and quality criteria, which are in references 47 and 48. I did not read either.
- Any test for the α and β findings, or for gender below 12 years.

## Inconsistencies in the paper
The file's opening comment lists six. The main ones:
- The paper takes 28 series from a database that holds 18 recordings, so the two counts may be swapped.
- Table 9 and Table 7 name different source studies.
- One Table 8 entry for pNN50 is impossible: the model mean square is larger than the total sum of squares.
