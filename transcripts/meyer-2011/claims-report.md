I wrote `claims/meyer-2011.yaml` with 50 claims, and it fits the schema. Every quote matches the text word for word. The checker still exits with one problem: it can't find p < 10⁻⁵ (Figure 10A) because the text extraction lost the exponent's minus sign. I confirmed that value on PDF page 8 and noted it in the file.

**Text read:** the version of record in full, including the Methods. The paper cites no supplement and links no code. The extracted text loses signs such as <, >, = and minus, so I read those and the figures from PDF pages 3 to 9. I used the data set's description only to see which experiments it should hold, and did not look at the data.

| Claims | Count |
|---|---|
| Total | 50 |
| With quotes | 50 |
| With statistics | 23 |
| With expected values | 29 |
| With criteria | 50 |

**Details the paper leaves open, with the readings named (main reading first):**
- **Responsiveness test:** each stimulus tested separately, all trials of a set pooled, or the best stimulus only.
- **Unstable recordings:** cut to a stable run of trials, or all correct trials kept. The paper gives no rule for the cut.
- **Neurons counted:** those recorded with either stimulus set, or only those recorded with both.
- **Base for selectivity:** neurons responsive to either set, or to the set in question.
- **Pretraining comparison group:** the same monkeys or all four. The main reading is the same monkeys, and individual claims say where the paper points to one or the other.
- **Test variants:** Student or Welch t test, and chi-square without or with continuity correction.
- **Single claims:** these cover the stimuli and epoch averaged for firing rates, what the 25% and 31% index differences are relative to, the Figure 10 ANOVA design, and how performance and response bias are averaged.

**Missing from the paper:**
- **Response latency:** no definition, test or values are given, so that claim can't be judged by the paper's method.
- **Values shown only in figures:** several means, such as the dorsal selectivity index before training, are not printed. I give approximate figure readings in the criteria, not as expected values.
- **Unnamed subjects and neurons:** the paper does not name the fourth monkey, the one trained on the delayed response variant, the one recorded in both hemispheres, or the example neuron in Figure 4.

**Inconsistencies in the paper, noted in the file:**
- **Two chi-square p values don't follow from the printed percentages and counts:**
  - Delay spatial selectivity before training is printed as p < 10⁻²⁰; the numbers give about 10⁻¹⁰.
  - The drop from 70 to 47% is printed as p = 0.05; the numbers give about 0.0006.
- **Shape index before training:** it is cited to the wrong figure panels.
- **Superior-lateral shape index:** it is printed as both 0.35 and 0.34.
- **Figure 10A:** the legend and axis labels give the two tasks in opposite order.
