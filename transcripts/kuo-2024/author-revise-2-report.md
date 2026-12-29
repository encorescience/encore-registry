Round 2 is recorded, and **no outcome changed**: 9 claims are reproduced, 1 partially reproduced and 12 blocked. The verifier agreed with all 22, so there are no disagreements and no `proposed` changes. The final run passes with 0 errors. The only outputs that differ from the reviewed notebook are the three extended problem cells and the timings.

**Errors in finding 2**

Extending the cells to all 61 participants, as the verifier's points called for, showed two mistakes of mine that the report had not caught:
- **Answers:** I had said they are not in `events.tsv`. In fact 8 participants have 121 button-code rows there, 95 of them in `sub-059`, against 31,086 in the `.set` files.
- **Conditions:** I had said they can be read only from `code/PY_BinDesc.txt`. The Excel stimulus lists also give them, and the two sources agree on every non-practice line.

**Text corrected**
- **Rejection rates:** the text now says that every reading *with the overall mean within tolerance* is partial, and that the scalp-only step reading (6.09%) is not reproduced. It also says that only one other denominator was tried.
- **Finding 5:** it no longer calls the "any sample" reading the literal one, and it gives the count for the step reading too.
- **README and summary:** the two assumptions are now stated separately, with the claims that rest on each. Both say that other readings would reverse the N400 interaction result. The README's running time is also corrected.
- **Search for the missing scores:** the notebook and notes now call it limited and say it was made outside the notebook.
- **Round-1 reasons:** the two remarks the verifier said were dropped are back.

**Output added**
- The problem cells now print `participants.json`, the source of the filter, the epoch end, the channel counts and what the dataset's documents say about the answers. Findings 1 to 4 now match what their cells show.

**Not done**
- **Reader question:** none added, because the verifier found no misreading that bears on a tested claim.
- **Critical findings:** no review is recorded, because no finding is rated critical.
- **Gap in rejection rates:** the cause is still unknown, and the notebook says so.
- **Temporary files:** a cleanup command was blocked, so some scratch files remain in the temp folder, outside the repository.

Nothing is committed or pushed. The changes are in `entries/kuo-2024/` and `attempts/kuo-2024-01.yaml`.
