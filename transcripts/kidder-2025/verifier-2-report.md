# Verifier report, round 2: doi:10.1162/imag.a.1051 on ds005648 v1.0.3

I checked the record against the printed outputs and read the changed code, but did not re-run anything. The claims file, attempt record, notebook (cells 180 and 181), "**Result:" lines and README agree on all 39 outcomes: 27 reproduced, 8 partially reproduced, 4 not reproduced.

## 1. Outcomes and assumptions

**I agree with all 39 stated outcomes.** That includes the two changed since round 1, fig5-aspect-first and fig5a-category-best-intact. Four need a qualification:

- **fig5-aspect-first (partially reproduced): weak agreement.**
  - The partial result holds in 2 of 8 adopted readings (cell 135). Both are one model, imde, at two thresholds.
  - It uses median coding m, which the criterion does not list. With listed coding a, the supported readings give not_reproduced.
  - It also needs "first" to mean the run at each model's own peak. In imde silhouettes, category is best at 55 ms and pixel at 70 to 75 ms, before aspect ratio's run from 90 ms (cells 135, 174).
  - It is lost with the three-class matrix (cell 174).
  - I accept it because m is the authors' own coding (cell 29) and the notes disclose the dependence on m.
- **fig5b-aspect-silhouette (partially reproduced): fragile.** It rests on 1 of 8 adopted readings and is lost with the deposited dissimilarities. The notes say so.
- **fig5a-pixel-intact (reproduced): conditional.** It holds in 2 of 8 adopted readings, with pixel distance e and T2 only. The notes say so.
- **fig4-below-chance-at-offset (partially reproduced): depends on the mean reference.** Without it the outcome is reproduced (cell 177). The claims file prescribes the reference, 19 of 20 participants support it (cell 8), and the notes disclose the change.

**Assumptions (`assumed: true`).** All 25 are stated and reasonable.
- The main one is judging Figure 5 on the readings the deposited files support, with R2. Cell 29 supports it for all 20 participants and both stimulus types. Extending it to the model with the pixel predictor is an inference, and the record says so.
- The flag is applied unevenly. fig4a-category-intact-generalizes, fig4-stability-reverses and fig4c-generalization-differs rest on the registry's measures but are not flagged. fig2-topography-similar rests on one and is flagged. No outcome is affected.

**Claims file against the paper.** The header says "200 ms per image without a gap". The paper says "5 Hz (200 ms/image) in a continuous stream", so "without a gap" is the reader's addition. The data contradict it: images were on for 100 ms (cell 12). I found no other misreading that changes an outcome.

## 2. Statements the numbers do not support

**Bearing on a conclusion**

1. **Finding 11:** "category has evidence in silhouettes at 12 to 23% of the time points, mainly after 200 ms".
   - The percentages are right, but "mainly after 200 ms" is not supported.
   - From the periods in cell 174, points after 200 ms are 13 of 25 (iade), 12 of 24 (imde) and 19 of 41 (iadf and imdf).
   - This matters because the phrase supports the suggestion that Figure 5 used three classes.
2. **Cell 175:** "With the three-class matrix some of the paper's Figure 5 times come closer."
   - Of the three examples given, only category in silhouettes comes closer.
   - For intact category, imde gives 105–155 and 165–430 ms with four classes, and 105–145 and 165–415 ms with three.
   - Aspect ratio's start moves from 70 to 60 ms, away from the paper's 70.
   - Finding 11 says "Other times of the figure do not improve", which contradicts this cell and is the better statement.
3. **Cell 142 and the fig5a-aspect-unique-intact notes:** "In iade and iadf there is no evidence between 120 and 150 ms."
   - No output prints this, and no threshold is given.
   - Cell 132 shows no evidence at 125 ms, but BF 2.2 (iade) and 1.9 (iadf) at 150 ms with positive betas, which is evidence under T1.
   - The outcome is unaffected.

**Minor**

4. **fig4b-animacy-category-silhouette-little notes:** "under T2 all off-diagonal cells give 9.4 and 12.5%". Those are the shares outside 680 to 800 ms (cell 117). All off-diagonal cells give 7.1 and 9.3% (cell 120).
5. **README:** "takes about 50 minutes". Cell 180 prints 41.8 minutes. The 12 GB memory figure is not printed anywhere.
6. **Response to fig5b-category-absent-silhouette:** it says the summary and README "now say that the difference probably comes in large part from the model matrix". They say only that the result "comes closer" with three classes. The conclusion (cell 151) and the notes do say it.
7. **Response to fig4-below-chance-at-offset:** "all three qualify under one reading". Cell 177 shows two, T1 and T2, both with the 200 to 300 ms window and either stimulus type.
8. **fig5-aspect-first, measured values [70, 95]:** these are for intact stimuli only, and both are within tolerance. Read alone, they hide why the outcome is partial. The silhouette start is 90 ms.

I found no other unsupported sentence in the "**Result:" conclusions, Summary, README or notes. A few statements about what is not deposited, such as the missing images and searchlight results, are not printed by any cell.

**My round-1 reasons.** They are in my own words, nearly verbatim, with the lettered problems added correctly. Two omissions:
- Problem 9 leaves out my sentence that the claims file's "without a gap" is wrong for these data.
- Problems 11 and 12 appear only in responses, not as reasons.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 aspect-first | Resolved. The outcome changed and both facts are stated. |
| B2 averaged trials | Resolved. Single trials are confirmed for 20 of 20 participants and both types (cell 29). |
| B3 image format | Resolved. The outcome survives JPG quality 50 to 95 and differences up to 5, and is lost at 10 (cell 146). |
| B4 neighborhoods | Resolved. The biosemi64 layout is used, and tie and cap variants change no outcome (cell 82). |
| B5 ceiling | Resolved. It is stated, and a graded measure is added (cells 67, 68). |
| B6 10% cut-offs | Resolved in the conclusions, notes, Summary and README. |
| B7 three-class matrix | Resolved in the conclusion and notes. See items 1, 2 and 6 above. |
| B8 overstated match | Mostly resolved. The gap and the short best period are given, but item 2 remains. |
| B9 image duration | Resolved in the notebook, with windows near 100 ms added (cell 126). The claims file header is still wrong. |
| B10 one-sided factors | Resolved (cell 129). |
| B11 high-pass filter | Resolved (cell 62). |
| B12 mixed readings | Resolved (cells 132, 133). |
| Section C checks | Done for layout, first best model, trial averaging, image format, labels (cell 4) and no reference (cell 177). Figure 5 without the reference was compared on 31 time points but not judged. No comparison with the paper's plots was possible. |

**What remains that bears on a conclusion**
- Correct items 1 to 3.
- State in the README or Summary that the partial result for fig5-aspect-first rests on a median coding the criterion does not list.
- State in the README that images were on for 100 ms. Several rows of its table give times "after stimulus offset", counted from 200 ms.

## 4. Critical findings

**No finding is rated `critical`**, and I would not raise any to it. The two nearest cases:

- **Finding 1 (100 ms images), major:** cell 12 shows it. The events files hold `stimdur` and `time_stimoff`, so the files themselves reveal it. Major is right.
- **Finding 3 (three-class category matrix), major:** cell 15 shows it. The matrix differs from the paper's description, and using it changes the silhouette category result. It is a derivative whose classes are evident from its values (1014 alike pairs against 676). Major is right, though this is the closest to critical.

No finding gives `versions` or `fixed_in`.

**Cell references to fix**
- Finding 7 (images, pixel model and other results not deposited; major) names `finding-linear-model`, which is cell 26. That cell prints the script line, the beta comparison and the trial check, and does not show what is missing.
- Findings 9, 10 and 16 name no cell, though cells 23, 26 and 8 show their main points.
