`claims/cavanagh-2021.yaml` is written with 40 claims, but I did not read the paper's Matlab code. The paper says the code is only on OpenNeuro, inside ds003638, and I was told not to open that dataset's files. Some details listed as open below may be settled there, so the author should check it first.

**Text read**
- The version of record from PubMed Central (PMC8448772): main text, Methods and Tables 1 to 3.
- The Supplemental Material (a .docx), including Figures S2 to S4.
- There is no PDF, so for the main figures I read only the legends.

**Claims**

| | Count |
|---|---|
| Claims | 40 |
| With a quote | 39 (the other is marked `inferred`, from Table 1) |
| With statistics | 37 |
| With a criterion | 40 |
| With expected values | 5 |

- **Quote check:** given the main text plus text extracted from the .docx, the checker reports 0 problems. Given only `paper/*.txt`, it reports 5 quotes not found. All 5 come from the supplement, and the file's opening comment says so.
- **Mice:** the archive lists 57 subjects, which matches the number of humans recruited. The mouse claims are included, but their data may not be in the dataset.

**Details the paper leaves open, with the readings named**
- **Artifact rejection:** no thresholds are given, nor how FASTER and `pop_rejchan` are combined (either method flags a channel, or both do). The rule for picking blink components is left as an assumption.
- **Baseline event:** before the trial's imperative stimulus, or before the event the epoch is locked to.
- **Baseline average:** per condition, or across conditions.
- **Frequency band edges:** grid frequencies inside the band, or nearest to its edges.
- **Wavelet width:** grows in logarithmic or linear steps.
- **ANOVA with unequal sex groups:** type III or type II.
- **PRBT:**
  - 1 s markers: from the recording, or constructed.
  - Breakpoint: which subjects count for humans; mean or most common value for mice.
  - Regression: F change, or F of the whole model.
- **PLT accuracy:** all trials, or only those with a response. How the paper's F tests chance is unclear, so the criterion uses a one-sample t test.
- **5C-CPT:**
  - Hits: correct direction, or any response.
  - Reaction time: mean or median.
  - Hit and false alarm rates of 0 or 1: two corrections.
  - Bias: no formula is given, so criterion c is assumed.
  - Nontarget lock: 1 s after stimulus onset, or after offset.
- **Mouse pre-training:** five or six stages.
- **Mouse artifact rejection:** not described at all, so no readings could be named.

**Inconsistencies in the paper, noted in the file**
- **PRBT alpha direction:** the Results say late > early, while the Abstract, Discussion and Table 3 note say the opposite. The claims follow the Results.
- **Degrees of freedom and sample sizes:** some do not agree, for example the human 5C-CPT ANOVA and the mouse PLT and PRBT tests.
- **Figure S3G and S3H:** the bar labels contradict the text.

**Missing from the paper:** apart from the unread code and the main figure images, nothing a claim needed was absent beyond the open details above.
