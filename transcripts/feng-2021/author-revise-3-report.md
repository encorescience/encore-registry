Round 3 is recorded, and the one proposed change is applied. The full re-run passed in 16 minutes, and `tools/entry.py check` gives 0 errors. Nothing is committed or pushed.

**Outcome changed**
- `fig4c-ii-correlation-grows` goes from partially reproduced to **reproduced**. The verifier agreed. It stays marked as resting on an assumption, and `proposed` is removed.
- In the reading shared by the three Figure 4C claims, r grows from blocks 1-2 to blocks 5-6 in both regions: 0.128 to 0.473 in the left STG and 0.304 to 0.409 in the left IFG.
- The notebook, README and notes keep the verifier's limits. The direction matches, but the growth is not statistically established, and in the left IFG it depends on the reading.

**Proposals that stand:** none. The totals are now 19 reproduced, 10 partially reproduced and 10 not reproduced.

**Numbers that moved in the re-run**
- **What changed:** late digits differ from the run the verifier read, although no code changed. Every other outcome holds.
- **Effect on this claim:** r now grows in both regions in 31 of 48 readings, where the verifier counted 34. With one RDM per region, r in the left IFG now falls slightly (0.086 to 0.072) where it had risen slightly. The adopted reading is not affected, and my response in the record says all this.
- **Effect on `fig4c-rb-no-brain-behaviour`:** one correlation in the one-RDM reading moved from p = 0.044 to p = 0.051. That alternative reading now supports the paper's claim. The outcome stays not reproduced, because it is judged on the shared reading.
- **Likely cause:** the compiled code depends on the processor. Two runs on this machine gave identical results. In a test on one participant, compiling for another processor type shifted the maps slightly. I could not confirm that the earlier run used a different processor.
- **What I updated:** the conclusions, notes and measured values now match the final run. The notebook and README have a short note on repeatability.
