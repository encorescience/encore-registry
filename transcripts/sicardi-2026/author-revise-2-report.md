No outcome changed and I proposed no changes. The ICA numbers in the text now match a fresh run; the entry re-ran cleanly (37.5 min) and `entry.py check` reports 0 errors.

**The main point: the group ICA cannot be made the same on every machine.** I tested this directly. Multiplying the PCA output by (1 + 1e-12 × Gaussian noise), about the size of rounding, changes 18 to 21 of the 30 components (each correlates below 0.9 with its best match in the unperturbed run). The earlier fix (float64 on one BLAS thread) does not prevent this, so I withdrew that claim from cell 46, the README, the Summary and the deviations. On one machine the result is repeatable: three runs here gave the same numbers. In their place:
- The seed cell now runs 20 seeds plus three perturbed runs of the claim's seed.
- The dual-regression cell adds the correction over all 60 component-directions, and the perturbed runs.
- The conclusions say the component numbers belong to this executed copy only.

**ICA outcomes, rewritten from this run's outputs:**
- **figs3-known-networks** stays partially reproduced. The claim's seed finds 3 of 4 networks and no hypothalamic one. Over 20 seeds it is an even split: 10 find all four, 10 find three. Two of the three perturbed runs find four.
- **fig8a-novel-hypothalamic-components** stays reproduced. Six components meet the rule here, and every seed and perturbed run gives 4 or more. But randomly moved maps would meet it 4.9 times by chance, so six is close to chance.
- **ica-no-sex-difference** stays not reproduced. One component-direction passes here (component 18, F>M, p 0.0025), and none passes the correction across all 60 (smallest p 0.088). Seven of the eight seed and perturbed runs give the same outcome. One perturbed run finds no difference, which would make it reproduced; the notes say so. They also say that in the copy the verifier read, one difference survived the correction across all 60.

**Other corrections:**
- **Cell 16:** removed the sentence no output supported.
- **Frame count:** "2 of 9600 frames" is now "2 of 9576", as cell 13 prints.
- **Runtime:** the README now says about 40 minutes, and `entry.yaml` says 39.
- **README:** the fc-arh-vmh row now notes that the result does not hold with the atlas moved one voxel on z.
- **Finding 6, item (5):** rewritten from this run's numbers.
- **Round-1 responses:** the ICA ones now say their numbers came from revision 1's run.

**Questions file:** I added the verifier's point on atlas-24-nuclei as a question for a reader: four midline nuclei (ME, MnPO, SuM, VOLT) have one label each, and the paper cannot mean they should have two. The claim is unchanged. I also updated the numbers in the two existing questions.

**Record:** round 2 is under `verifications`, with all 34 claims (the verifier agreed with every outcome), its reasons in its words and my responses. No finding is rated critical and the verifier said none should be, so the round has no `findings` list.

**Not done:** the verifier's section C is still open. There is no comparison with FSL randomise and no Melodic maps, because FSL cannot be installed in the entry's environment. The sex of the mice named female51 and female52 cannot be checked, because the files do not record sex.

If the workflow re-runs the notebook on another machine, the ICA numbers will change again. The text says so and gives the spread across runs for each ICA claim.
