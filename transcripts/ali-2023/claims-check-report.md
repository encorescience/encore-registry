**Checker:** `claims/ali-2023.yaml: 25 claims, 23 quotes, 107 statistical values, 0 problems`

I also compared the recorded p-values, and the means and percent changes from Tables 2 to 7, with their table rows. All matched. The sources, the mean deviations and the "31 of 45" and "11 of 15" counts hold too, apart from the one figure corrected below.

**Changes, by claim**
- **Header:**
  - The second excluded patient's ECG during distension was "not recorded"; the file said "lacked some".
  - Open detail O9 is new. The paper gives no rule for excluding the two outlier patients, and every n = 17 claim depends on that choice.
  - The percentage formula matches the printed values only within rounding, and the header now says so.
- **`visit1-si-largest-change`:** the statement now uses the paper's "largest percent increase". The criterion says why it compares absolute size.
- **`si-increase-every-visit`:** the quote also mentions a shift in autonomic balance. The criterion now says this is reported but not judged, and why.
- **`si-change-exceeds-parasympathetic`:** this is a new claim. Results, paragraph 7 says distension affected the sympathetic system more than the parasympathetic, and no claim covered that across visits.
- **`frequency-domain-unchanged`:** I cut "The overall comparisons also indicated similar results" from the quote, because in the paper it refers to the overall sympathetic and parasympathetic changes. The five-visit part is now cited to Table 7.
- **`visit-means-within-two-sd`:** I added the Discussion sentence on SI (the Sympathetic Index) to the quote. The criterion now notes that "baseline" is inferred from Tables 8 and 9.
- **`baseline-percent-variation`:** the SI figure is 7.8%, not 7.7% (7.75% from Table 8).

**Still open**
- **Methods the paper does not give:** the SI histogram bin, spectral method and units, RSA algorithm, artifact removal, and how the Shapiro-Wilk step was applied. Values recomputed from the ECG will rest on assumptions.
- **This file's own choices:** the 50 ms bin, the decibel reading of HF and LF, and the cut-offs for partial reproduction.
- **Pain correlation:** the paper gives no coefficient, p-value, n or method. The claim lists possible readings and allows a block.
- **Inconsistencies in the paper:** for example, SDNN and SDNN Index have identical means in Table 3, and HFn and LFn in Table 7 do not fit the visit tables. No PDF was supplied to check these against.

**Ready:** yes. The `checks` entry has `ready: true`. I did not open the dataset's data, and nothing was committed or pushed.
