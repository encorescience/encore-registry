There was one question. I amended its claim's criterion and marked it answered 2027-01-02.

**`fig2d-tau-i-above-one`: claims file changed, criterion only.**
- **Should the code's form decide? No.** The Methods restrict participants' tau_i "to positive values" and the code does not. The protocol makes the Methods the main result and the code a variant.
- **Was the quantity tested right? No.** The paper reports a group mean ("τ i mean = 1.8"), which the code takes from `mu.tau_i` in an untruncated normal. Once the distribution is truncated at zero, `mu.tau_i` is only its location and lies below the mean.
- **What decides now:** the mean of the truncated group distribution, computed from mu and sigma at each posterior sample.
- **What is shown as a variant:** the participants' mean that the question proposes, `mu.tau_i` in the truncated model, and the code's form.
- **What stands:** the statement, source, quote, expected value (1.8) and tolerance (0.6).

**For the author:** the question does not give the value that now decides, so this claim must be re-run. I don't know what outcome it will give.

**Not changed, but related:** `figs1-replication-tau-i-near-one` also tests `mu.tau_i` against 1 using this model. It has the same problem, but no question was asked about it. A reader should align it if that claim is ever tested.

**Quote check:** `tools/claims_check.py` found every quote. It exits with one problem, 5e-07 in `fig2b-ambiguity-degree`. The claims file already explains it: the paper prints the value as "5-e7".

Nothing was committed or pushed.
