No outcome changed in the round 1 revision. The record still has 6 claims reproduced, 2 partially reproduced, 1 not reproduced and 14 blocked. The entry was re-run from a clean environment (409 s) and its checks give 0 errors. The main results came out the same as before.

## Outcomes
The verifier agreed on 21 of 23 claims. I kept my outcome on the other two and recorded the disagreement:

| Claim | Verifier | Kept as |
|---|---|---|
| `setb-encodes-base-not-motor` | reproduced | blocked, `methods_underspecified` |
| `setb-timing-groups` | not reproduced | blocked, `methods_underspecified` |

Both depend on `setb-monotonic-fraction`, which is blocked, and the protocol says a dependent claim is blocked for the same reason. The verifier said it did not have the protocol. By their own criteria alone, the verifier's outcomes would hold under every reading. The notebook, the notes and the README now say so.

For six claims (the set A neuron claims, `setab-similar-responses` and `s2-early-like-neurons`) we agree on "blocked" but not on the reason. I kept `dataset_missing` because a Mendeley deposit that appears to fit exists but could not be read.

## Added or corrected
- **`fig3g-signal-time-course`:** set A alone literally meets the criterion for "reproduced". The notebook now says this and why I don't adopt it: the match fails under several readings and variants, and redrawing the 25 neurons meets the tolerances only about 2% of the time.
- **Chance rate:**
  - Synthetic untuned units with the same trials and rates are marked about as often as the shuffled neurons. The excess, and the gap between the two monkeys, therefore comes from the procedure at these trial counts.
  - Some combined readings bring RR014 to 0.051 to 0.062, near the paper's 0.04, but mark only about 0.31 of its neurons against the paper's 0.69.
- **Other outputs asked for:**
  - the hash of the streamed data, which matches the published one
  - the raw header and an example row
  - signs and timing groups after shuffling
  - set A and B counts without units that may repeat
- **Text:**
  - why the set A runs are used for some claims and not others
  - that reading 3b contradicts the paper
  - that `firing-depends-on-time` rests on reading (a)

## Not done
- There is no question for a reader, because the verifier found no misreading in the claims file.
- The status table in the notebook header stays, although it shows the verifier which claims are blocked, because the protocol requires it.
- There are no `critical` findings to review in round 2.
- Nothing is committed.

One of my commands hung for an hour, but this cost no analysis.
