The round-2 revision of `holtze-2021-01` is finished, and no outcome changed: 24 claims are reproduced and 1 is blocked. The verifier agreed with all 25, so there is nothing under `proposed`. The final full run passed in 290 s with 0 check errors, and every number in the conclusions matches its output.

**Corrected**
- **15 Hz envelope count:** the README, summary and finding 12 now say six outcomes would change, not five. The sixth is `fig6-p3-ignored-change` (r = 0.615, limit 0.594).
- **Boundary events:** the text now says the recording jumps 102 ms before the event at 84 of 105 block starts, not at all of them.
- **Finding 8:** 0.361 is now called close to the paper's rho, not equal to it.
- **Finding 4:** it now points to the check of the response to the start of the sound, which does not use the paper's values.
- **Finding 3:** it now names the cells that show its effects on results.
- **Shifted events:** the `fig3b` and `fig6-changes-correlation` text now says that moving events 102 ms later takes them out of tolerance (rho = 0.299, r = 0.344). The clock checks exclude that shift.
- **Round-1 record:** it now says which notebook its cell numbers refer to, includes the shift result it had left out, and lists the general problems.

**Added to the notebook**
- **Filters ending at the joins:** this variant is now also printed for the P3 latency and scalp map, both tracking maps and the control profile. It changes no outcome in any test.
- **15 Hz envelope:** both tracking maps and the control profile are now printed with it. They still hold, which confirms the count of six.
- **Running time:** the last cell prints it (4.8 minutes), and the README now says about five.

Round 2 is recorded under `verifications`. It has no `findings` entry because no finding is rated `critical`.

**Not done**
- **No question to a reader:** the claims file's header describes the envelopes as 15 Hz low-passed. That is what the paper says, though it is not true of the files, so it is not a misreading. The notebook now says so.
- **Only one filter length** was tried for the 15 Hz envelope. The verifier noted this but did not ask for more, and the text says so.
- **Two outcomes still rest on assumptions** only the authors can settle: which channels count as fronto-central (`fig4-ignored-peak`), and what "increase" means (`figs2-increase-in-both-conditions`).
