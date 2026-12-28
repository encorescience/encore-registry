The round-2 report is dealt with: **no outcome changed and nothing is proposed for a third round**. The verifier agreed with all 42 outcomes: 18 reproduced, 4 partially reproduced, 4 not reproduced and 16 blocked. I re-ran the entry (92 s); the checks pass with 0 errors, and I updated the conclusions to match the new outputs.

**Corrected, as the report asked**
- **README run time:** it now says about two minutes instead of five, and `entry.yaml` matches.
- **Nine time-course claims, record:** the deviations now limit t(19) to the tests on participants' data. They name the motion-energy test as t(78).
- **Nine time-course claims, notebook:** each conclusion now says why the pooled t-test was chosen and that the contrast's sign is assumed. The round-1 responses that wrongly said this was already there are corrected.
- **`fig4g-ifg-triang-shifted`:** the conclusion and note now say that reading (i) would give "not reproduced" at either extreme correlation (r = −1 or +1).
- **`roi-rendering-absent`:** the conclusion and note now report that six of the nine spheres are significant when the whole cluster is counted. The ninth finding and the README now carry the dependent-bins caveat.
- **Round-1 cell numbers:** the record now says they refer to the round-1 notebook.

**Added beyond the report**
- **New output:** the region tables now also show the whole-cluster result with dependent bins, and the `roi-rendering-absent` cell lists which cluster each significant sphere meets.
- **What it shows:** the report says three region effects are lost in the dependent-bins variant. That holds only at the two levels the criteria use. Counting the whole cluster, PMvi, the right pITS and the left FFA effect stay significant. The text now says so.

Round 2 is recorded for all 42 claims. It has no `findings` block because no finding is rated `critical`, and the verifier agreed that none should be.

**Not done**
- **No question for a reader:** the verifier noted that "only" in the `fig4d-left-ips-trend` statement is the reader's word, but found no misreading that changes a test. The criterion doesn't depend on it, so I noted it in the conclusion and the record instead.
- **Limits of the deposit:** the exact t(19) tests and the levels against rest still can't be computed from this record.

I did not commit or push. `tools/build_site.py` and `tools/site_assets/list.js` were already modified before this run, and I left them alone.
