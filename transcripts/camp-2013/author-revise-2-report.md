The round 2 revision of `camp-2013-01` is finished. No outcome changed, and nothing is proposed for a third round. The entry passes its checks and ran from a clean environment in 261 s. Nothing is committed.

## Outcomes
The totals stay at 6 reproduced, 11 partially reproduced, 8 not reproduced and 2 blocked. The verifier agreed with all 27, and rated no finding critical.

## Why the text and outputs disagreed
The spike sort depended on the machine, for two reasons:
- **Equal peaks:** the filtered traces have many equally high peaks, and which one was dropped depended on the processor. The earlier peak is now kept.
- **k-means:** with 10 starts it settled on different, nearly equal sorts. It now keeps the best of 1000.

Turning off the processor's AVX-512 instructions now changes no printed number. All five seeds give the same sort in six recordings, and differ by two spikes in n80108.

## Close call: `fig9-other-odours`
This outcome turns on one spike. I first kept the later of two equal peaks, which made the claim partially reproduced. I then switched to the earlier peak, because a trigger running forward in time would take it. Eight random orders also give "not reproduced", so I kept the verified outcome. The notebook and the record both say this.

## Added or corrected
- **Quoted numbers:** every sentence the verifier listed, the `measured` lists and the wrong round-1 responses now match the final run.
- **Sort stability:** every claim is judged again under the near-equal sorts and the next-best unit numbering of n90122ri and n80108. No outcome changes.
- **Overstated text:** the notebook and finding 10 no longer say the sort is close to the author's in time course. A comparison with units firing evenly is printed.
- **Colocalization:** the conclusion now calls the result fragile. It names the weak channel evidence and possible bleed-through in n80108, and gives the count without that case (3 of 4).
- **n90122b stimuli:** the limit of the pulse-code argument is stated in the notebook and in finding 2.

## Not done
- **`fig3-dye-coupling`** stays blocked as `other`, because the protocol rules out `data_missing` for data in another archive. The record now cites that rule.
- **Questions file:** there is none, because the verifier found no misreading of the paper that changes an outcome.
- **Repository tests:** I did not run them, because `pytest` is not installed here.
- **Unit-level failures:** they still cannot be told apart from sorting differences without the author's own sort.
