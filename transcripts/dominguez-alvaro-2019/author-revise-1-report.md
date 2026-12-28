All 42 outcomes stand after round 1: 16 reproduced, 3 partially reproduced and 23 blocked. The verifier agreed with every one. The entry re-runs from a clean environment in 41 s with 0 errors, and every recorded value is unchanged. Nothing is committed.

## Corrected
- **Figure 5 (single and multiple synapses):** the conclusion now says the outcome depends on which annotations are used. Without the Notes column of M16 stack 3, all four values pass and the claim would be reproduced. Leaving out the head with three AS gives 6.27% multiple synapses, still outside tolerance.
- **Symmetric 35:** both claims resting on this assumption now say the choice comes from the paper's own Table 2-1. For the Table 2 claim, the agreement is therefore partly circular.
- **Partial outcomes:** the three partial claims now say this is a judgement, because their criteria do not define a partial result.
- **Pooling five people:** this is now stated as a deviation, with p-values by case for the main tests. Not every case is significant alone, and in M16 the SS share on aspiny shafts is not raised.

## Added
- **Shared spines:** all 27 groups are printed. All are reciprocal, none has a single member, and one member has no target tag; leaving it out does not change the outcome.
- **Counting frames:** the 65 synapses included only in "Espacial" and those found in one spreadsheet only are listed, with both frames' margins. The frame geometry shows "Espacial" follows the orthogonal frame and "Morfologia y Post" the adaptive one.
- **Doubtful tags:** leaving out the three doubtful AS moves no share by more than 0.1 points.
- **EspINA sessions:** all 15 are now compared with their spreadsheets. Symmetric 262, Symmetric 35 and the Notes pairs match.
- **New minor finding:** two sessions differ from their spreadsheets. AB1 stack 1 holds other tags, and AB1 stack 2 notes one more shared-spine pair, which is shown as a variant.
- **AD data:** the EBRAINS search lists no AD dataset by these authors.

Round 1 is recorded under `verifications`, and three existing findings were made more precise.

## Not done
- **Shape and target calls** cannot be checked, because the dataset has no image stacks.
- **AB1 stack 1** has no distances to the adaptive frame, because its session does not store the tissue edges.
- **No question to a reader** was added, since the verifier found no misreading in the claims file. No finding is rated `critical`.

`git status` also lists untracked items such as `.bashrc`, `.mcp.json` and `scripts`, which I did not create; the dotfiles look like sandbox placeholders. The workflow should stage only the attempt record and the entry's `README.md`, notebook and `tec_synapses.py`.
