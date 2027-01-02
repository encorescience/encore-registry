I wrote `claims/moerel-2025.yaml` with 20 claims. The checker finds every quote and the schema is valid, with 0 problems. Nothing is committed.

**Text read**
- I read the PubMed Central full text (PMC12628313): main text, Methods and legends. It mentions no supplement.
- No PDF was supplied, so I read the figures from the authors' own PNG files on OSF.
- I read all five scripts and the Bayes factor wrapper in OSF project yjxkn. OSF has no commits, so the file records hashes and dates.
- I did not open the example data and derivatives in that project, or the dataset.

**Claims**

| | Number |
|---|---|
| Claims | 20 (6 behavioural, 9 on Figure 2, 5 on Figure 3) |
| With quotes | 20 |
| With criteria | 20 |
| With expected values | 5 |
| With statistics | 0 |

- **No statistics:** the paper reports only Bayes factors, with no p-values or numeric intervals.
- **Bayes factors:** the printed maxima are in the criteria, not in `expected`, because they shift by far more than 10% with the random pseudo-trials.
- **Values read from figures:** the Figure 1 medians and means were read off the plots. They carry tolerances of 0.5 or 1 point, with the reason stated.

**Details the paper leaves open, and the readings named**
- **Bayes factor that counts as evidence:** no cut is stated. The text calls 4 "anecdotal" and 8 "evidence", so the readings are a value that rounds to above 4, or to 8 or more. Claims of absence alone use the lower cut. This matters most for "losers only", because winners reach about 3 to 4 in Figure 3D.
- **Scope of "winners did not":** the same phase, or all 20 time bins.
- **Games counted for outcomes and response shares:** games where both players responded (the code), or all games (the participant's own responses, for the shares).
- **"Most participants" above chance in the Markov chain:** at every window, averaged over windows, or at window 100.
- **Posterior channels in the topographies:** P, PO, O and I, or PO, O and I only. The paper compares the maps by eye, so the measure is an assumption.
- **"Many", "very similar" and "spread":** no number is given, so these are judged on the plotted distributions.
- **Random seeds:** the MATLAB draws cannot be repeated exactly in other software.

**Settled by the code:** the Bayes factor prior and null intervals, the paired comparison of winners and losers, the removal of each block's first game, and the Markov chain details. The code re-references after channel repair while the Methods do it first, so the code's order is a variant.

**Missing from the paper:** numeric values for Figure 1C, 1E and 1F and the Figure 1D distributions, and a Bayes factor for Figure 3B. None of these stopped a claim from being written.

The Abstract says losers "uniquely" represent prior trials, but the paper's direct comparison of the groups mostly favours no difference. Both are recorded as claims.
