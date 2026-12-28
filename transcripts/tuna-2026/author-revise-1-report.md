The round-1 revision is done. The entry re-ran cleanly from a fresh environment with `python tools/entry.py all entries/tuna-2026`: 0 errors, about 15 minutes. Two full runs gave identical numbers, and every conclusion in the notebook, record and README matches them. Nothing is committed.

**Outcome changes**
- **fig5ij-extinction-plv-above-null: reproduced → partially reproduced** (marked as resting on an assumption). Point B4 was right, so I now use the circular shift for the PLV null. The paper's code calls its shuffle a circular shift, and the Methods speak of "shuffling insertion". The other reading cuts each trial into 50-ms pieces, which destroys the 8-Hz phase structure (mCherry z about 11).
  - Under the circular shift, PL-dHPC holds on 119/128 pairs.
  - For IL-dHPC only the ChR2 part holds on a majority (94/112 pairs; the full condition on 48/112), which is the criterion's partial clause. All five seeds agree.
- All other outcomes are unchanged.

**Added or corrected**
- **Channel choice (B1):** every LFP claim now shows its outcome four ways: every channel, majority (the reading I adopted, with its reason now in the header), any channel, and each animal's average over a region's channels. The summary prints this as a table.
  - Under the any-channel and region-average readings, the two "no difference" claims (fig2jl-off, fig4kl-off) give not reproduced. The notes say so, and the outcomes stay as tested under the majority rule.
  - fig5ij and figs4 come out reproduced under the any-channel and average readings; requiring every channel gives not reproduced for most claims.
- **psd-8hz-peak (B2):** I added the question to `questions/tuna-2026.yaml` and left the claim unchanged. I also added the local-peak measure as a variant. ChR2 has a local 8-Hz peak on 7/7 IL and 8/8 PL channels, and on 16/16 and 11/16 dHPC channels; mCherry has none. The outcome stays not reproduced, as the criterion is written.
- **figs4 (B3):** reading a now compares each animal with its own pre-stimulation PLV. Under it the claim fails on both pair types (24/112 and 41/128 pairs), but reading b still holds for PL-dHPC, so the outcome stays partially reproduced.
- **Power-null calibration (B8):** I ran the test on 10-s segments with no light. The ChR2 group-median z is above 1.68 on 31/31 channels in laser-off segments and 26/31 in pre-stimulation pieces. So this null, read as a 200-segment permutation, does not isolate the stimulation.
  - fig2gi and fig3gi stay reproduced, because the criterion fixes this null and is met as written.
  - The calibration is recorded in their notes and in the shuffle_esc finding.
- **Smaller fixes:**
  - The observed power and its null now use the same estimator; no outcome changed (B6).
  - The meaningless code-rows variants are removed from the notebook and the helper (B5).
  - fig3jl's notes now say its outcome rests on reading a alone (B7).
- **Record and README:** the attempt record has the revised notes and deviations, the updated findings 5 and 6 (findings keep their order), and the round-1 `verifications` block with the verifier's reasons and my responses for all 24 claims. The README is updated. There are no critical findings, so no findings review was needed.

**Not done**
- **mCherry clock (B9):** I did not look for a laser or TTL artefact in the wideband signal; streaming the wideband files was too costly for this run. The event channel EVT03 is the source of the stimulation table, so it cannot show the signal's clock. The mCherry clock is still stated as assumed.
- **Summary cells (B10):** the conclusion and summary cells stay in the full notebook, as round 2 expects. The verifier asked for nothing here.
