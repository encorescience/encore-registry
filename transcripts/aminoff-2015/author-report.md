The aminoff-2015 attempt is finished and handed over, with nothing committed or pushed. Of the 30 claims, 10 are reproduced, 6 partially reproduced, 6 not reproduced and 8 blocked. The final clean run passed with 0 check errors, and I did not verify my own work.

The main result holds: learned associations raise activity in the scene regions, and their patterns resemble those of scenes. Three things don't hold:
- Identity associations (ID) also raise activity, which the paper says they don't.
- The corrected whole-brain map of SPID (spatial plus identity) against NA (no association) is empty.
- Average activity in left PPA shows no gradient.

## 1. Outcomes

"Assumed" means the outcome rests on a rule the paper leaves open.

| Claim | Outcome | Key numbers |
|---|---|---|
| `fig2b-association-main-effect` | reproduced, assumed | p = .030 or lower in all six regions |
| `fig2b-sp-above-na` | partially, assumed | 5 of 6 regions; left PPA p = .080 |
| `fig2b-spid-above-na` | reproduced, assumed | left RSC not significant, as in the paper |
| `fig2b-id-not-above-na` | **not reproduced** | right PPA p = .007, right OPA p = .021 |
| `fig2b-no-roi-prefers-na` | reproduced | 0 of 18 differences negative |
| `pattern-association-scene-correlation` | reproduced, assumed | all six means within tolerance; right PPA weak (p = .043) |
| `pattern-scenes-over-objects` | partially | right PPA fails (p = .39) |
| `lh-ppa-average-gradient` | **not reproduced**, assumed | interaction p = .52, trend p = .85 |
| `rh-ppa-average-no-gradient` | reproduced, assumed | p = .22 |
| `fig3a-lh-pattern-gradient` | partially, assumed | trend p = .016, interaction p = .17 |
| `s1fig-rh-pattern-no-interaction` | reproduced, assumed | trend p = .16 |
| `s1fig-rh-spatial-gradient` | partially, assumed | higher at the posterior end, but not at every step |
| `fig3b-cumulative-extent` | reproduced, assumed | the two ends are the extremes |
| `fig3a-gradient-within-halves` | reproduced, assumed, **seed sensitive** | 3 of 5 seeds |
| `gradient-individual-participants` | reproduced, assumed, **seed sensitive** | 13 of 15 participants; 4 of 5 seeds |
| `ppa-subregion-voxel-counts` | **not reproduced**, assumed | 39.5 and 34.5 voxels, against 127 and 141 |
| `fig2a-overlap-scene-regions`, `fig2a-overlap-other-regions`, `spid-unique-regions` | **not reproduced** | no SPID voxel passes the FDR |
| `scenes-more-extensive` | reproduced | 7747 voxels against 0 |
| `tables2-missed-trials-runs-1-2`, `tables3-movement-runs` | partially | runs 1 and 2 match; later runs are absent |
| `behav-association-learning`, `rsc-learning-correlation`, `opa-learning-negative-correlation`, `rh-ppa-learning-one-participant`, `group-effect-rsc-opa`, `fig2b-above-chance-group` | blocked: data missing | no learning scores |
| `figs2-adaptation-decrease`, `figs2-adaptation-lh-opa` | blocked: data missing | runs 3 to 6 absent |

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Truncated file (major):** `sub-01` run 1 is cut off at 132 of 224 volumes, in both snapshots.
- **Events out of order (major):** the localizer events of `sub-06` are out of time order and have wrong durations, in both snapshots. Sorting by onset repairs them.
- **Missing data (major):** runs 3 to 6 and the learning tests are not there.
- **Undocumented events (minor):** the columns are not described, and the fixation colours are coded opposite to the paper.
- **Empty slices (minor):** `sub-01`'s two experimental runs have five empty slices.

**Assumptions**, fixed before I looked at any claim result:
- **Regions:** a region with fewer than 10 voxels at FWE p < .01 gets the next looser threshold that gives 10. Regions are bounded by Harvard-Oxford labels.
- **PPA sections:** each is loosened separately, because no participant has all five at FWE p < .01.
- **Software:** SPM8, MarsBaR and rWLS steps are rewritten in Python, with ANTs for registration.

**Questions for the paper's authors**
- What threshold was used for participants without a region, and how were region borders drawn?
- How were the PPA sections defined, and on what voxel grid were they counted?
- Which FDR variant and search volume were used?
- What measure showed the gradient to be "highly reliable" in individuals?

The paper also gives 10 s of fixation between blocks where the data have 8 s. It calls the localizer contrast "objects/scrambled", though the localizer had no scrambled images. I have no questions for a reader.

## 3. Protocol points

1. **Seeds are per claim, but one registration serves every claim.** I used one seed made from the paper key and "preprocessing".
2. **The outcome follows the claim's own seed even when others disagree.** I followed this and set `seed_sensitive`.
3. **Nothing asks for proof that a seed takes effect.** Mine didn't at first (see section 4). I suggest requiring two runs to match.
4. **No rule covers a criterion's threshold that leaves no participants.** I used a looser threshold and marked the outcome assumed.
5. **Partial or blocked is unclear when only some runs exist.** I followed the criteria, which allow partial.
6. **`measured` has no form for missing expected values.** I left it out for `tables3-movement-runs` and gave the values in the notes.
7. **`measured` takes the first matching reading listed.** For `tables2-missed-trials-runs-1-2` that is (a), though (b) is closer to the paper.
8. **An atlas is outside input, but the claims file names none.** I recorded it under `inputs`.
9. **There is no clear severity for a colour code opposite to the paper's.** I chose minor, because the responses show which colour is the target.
10. **The advice to stream large files doesn't fit gzipped images.** I read each one whole into memory.

## 4. Runtime and failures

- **Runtime:** the notebook takes about 13 minutes with four processes, over the protocol's ten-minute aim but under its limit. I finished at 21:36 UTC.
- **Seed ignored:** the first clean run didn't match my draft, because `antspyx` silently ignores the seed argument I was passing. I fixed it and recomputed everything. Three clean runs since then gave identical numbers.
- **Wrong flags:** a last check found two seed flags left over from the draft. I corrected them, then repeated the run and the handover.
