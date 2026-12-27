Round 2 is recorded. No outcome changed: 28 reproduced, 12 partially reproduced, 4 not reproduced and 7 blocked. I propose no changes, so a third verification round isn't needed. The full clean re-run passed in 43 minutes with 0 check errors. Every earlier result came out the same, apart from the seed the verifier wanted marked not evaluable.

**New output**
- **VIS files of unknown depth:** I added a variant that drops the five VIS files with a zero or negative depth. It matters more than the report suggested, because four outcomes would differ without them:

| Claim | Recorded outcome | Without the five files |
|---|---|---|
| `fig2a-run-onset-offset` | reproduced | partially reproduced |
| `fig2b-offset-decay-by-area` | not reproduced | partially reproduced |
| `fig2e-decay-not-modulated` | reproduced | partially reproduced |
| `fig6d-running-little-changed` | partially reproduced | reproduced |

  I kept the files because nothing in them shows a depth of 100 µm or more, which is what the Methods exclude. All four outcomes are now marked as resting on that assumption.
- **Discarded axon scans:** the missing rows for fig4f and fig4g now exist, and both outcomes hold. Only two of the three scans can be kept, because 27224_1_1 also fails the dF/F rule. The text now says so everywhere.
- **fig7e:** an area with a single held-out epoch now shows as not evaluable.

**Corrections**
- All eight unsupported sentences are fixed, including the fig4b one: both decay medians are outside tolerance.
- The missing assumptions are added for the lambda, fig2b decay, fig2c, fig4c and fig4e claims. In total 24 outcomes now rest on an assumption, up from 21.
- fig7e now says that its hold-out was changed after round 1, departs from the Methods, and gives weak support.
- In the round-1 record, problem 1 is now attached to all the fig7 claims, and the wrong fig4b reply is corrected.
- Two questions for the paper's authors were added as findings 23 (lambda) and 24 (the depth of the five files). Finding order is unchanged, and none is rated critical.

**Not done**
- The 256-unit LSTM is still fitted only with gradient steps. The other splits and scalings are still not run for the pupil-only, speed-only, null and still models. The reason is run time, and the record says so.
- I added no reader question, because the verifier found no misreading in the claims file.
- The README and `entry.yaml` say about 47 minutes, while this run took 43. I left that, since any edit to the entry forces another full run.

Nothing is committed or pushed.
