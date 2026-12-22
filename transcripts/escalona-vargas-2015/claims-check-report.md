I checked the claims file against the paper, corrected what was wrong, and judge it ready for an attempt. Nothing is committed.

**Checker result:** `claims/escalona-vargas-2015.yaml: 11 claims, 11 quotes, 3 statistical values, 0 problems`. It gave the same line before and after my edits.

**Changes, by claim:**
- **fig6a-more-delay-q3q4:** A delay of exactly 0.5 s was counted as "with delay". The Methods put -0.5 to 0.5 s in the "without delay" class, so "with delay" now means a delay over 0.5 s. I also added a second reading, the median over subjects, which is what Fig 6b plots.
- **multidirectional-propagation:** I removed a made-up rule that vertical pairs must hold at least one tenth of the delayed segments. The paper only says propagation was seen in both vertical and horizontal pairs.
- **fig4b-no-difference-within-orientation:** This claim says there is no difference, so it has to be judged on one test. The criterion ran two follow-up tests without saying how to combine them. It is now judged on Tukey-Kramer, which fits the paper's "Tukey's ... correction"; the other test is shown as a variant.
- **example-subject-202:** The criterion presented its comparison of median distances as the paper's method. It is now labelled as one reading, with a second reading taken from Discussion paragraph 2 (crossed-pair distances over 20 cm). I added that paragraph to the source.
- **fig4a-speed-range:** I dropped "within the physiological range" from the statement. It comes from the Abstract, not the quoted sentence, and nothing tests it.
- **cohort:** The statement now says "≤ 3 days", as the paper prints it. The paper's text says 15 subjects, but Table 1 lists 16; the criterion keeps both readings.
- **fig4b-crossed-differ, fig4b-median-speeds, high-speed-outliers:** I marked which parts are the reader's choices, not the paper's:
  - which pairs are faster is read from the Fig 4b medians;
  - leaving out subjects with no delayed segment in a pair is not stated in the paper;
  - the 20 and 30 cm/s speed cut-offs and the 1 s delay bound were chosen by the reader.
- **Opening comment:** I added a second reading for the "< 20% active" class: both quadrants under 20%.

**Still open:**
- The paper prints no p-values. The 0.01 recorded for its three tests is only the level implied by its "99% CI". I kept it because the file format requires either a p-value or an interval.
- I could not see Fig 3a because no PDF was supplied. That figure fixes which quadrants are left and right, so both left-right readings stay in the file.

Every main finding has a claim, and every claim comes from this paper. The entry under `checks` records 13 lines, `ready: true`.
