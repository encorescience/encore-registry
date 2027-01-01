Round 3 is recorded. No outcome changed, and the one proposal still stands without the verifier's agreement. The full clean run passed (35 and 37 minutes), and `entry.py check` gives 0 errors. Nothing is committed or pushed.

**Outcomes changed:** none. The record still has 33 reproduced, 1 partially reproduced, 4 not reproduced and 3 blocked.

**Proposal that stands:** `prbt-human-regression-breakpoint-not-time`, from reproduced to partially reproduced. The outcome stays reproduced, and the verifier's view is added to the proposal's reason. I accept its argument.

**Why our numbers differed:** the component analysis reaches different solutions on different machines.

| Run | p, reading (a) | p, reading (b) | By the criterion |
|---|---|---|---|
| The run the verifier read | 0.0499 | 0.0480 | reproduced |
| My round-2 run, and today's clean run | 0.0518 | 0.0515 | partially reproduced |

- **Split result:** over the main solution and five seeded starts in both runs, 6 of 12 reproduce the claim and 6 are partial.
- **Today's output differs from the record:** the executed notebook prints "partially_reproduced" for this claim, while the recorded outcome is reproduced. The notebooks, notes and README now explain this and give both runs. A pull-request run could print either outcome.

**Text corrected:** all eight points the verifier listed are fixed in both notebooks, the README and the record. This includes the finding on the removed blink components, which no longer says the main blink rule fails. The human EEG conclusions match today's outputs.

**For a later attempt:** the claim's own seed gives a partial result in both runs. The protocol lets that seed decide when an analysis uses random draws. The main analysis uses none, so I did not apply that rule, but the round-3 response mentions it.
