There was one question, and I changed the claims file to answer it.

**fig4-pyr-theta-peak (and every claim that uses local cells): changed.** The figure legends say local cells are those "within 100 um of the reference electrode". The paper's code does not fix that number: SimTracker calls `NearElectrode.m` without a radius (`SimTracker.m` line 1074 and `SDFwalkthru.m`). It then keeps cells within the run's `MaxEDist` setting of the run's `ElectrodePoint`. In the model code, `MaxEDist` is also the radius for full LFP contributions (`npole_lfp.hoc`). Reader step 2 says that when the legends and the code disagree, the legends stay the main reading and the code's choice is named as a variant, so I did that:
- **Header:** the local-cells method now says where the code gets its radius and electrode point.
- **Open detail 4:** it now has two readings. (i) 100 um around the Methods' electrode point (200, 500, 120 um). (ii) The run's own `MaxEDist` and `ElectrodePoint`, as the code uses them. An outcome under (ii) is marked as resting on the code.
- **Criteria:** detail 4 now applies to every criterion that uses local cells. The fig5a and fig6a to fig6e criteria cite it directly.

No expected value or tolerance changed. The variant comes from the code; I did not look at the run's parameters or the attempt's results.

`python tools/claims_check.py` reports 0 problems, and the question has `answered: 2026-12-14`. Only `claims/bezaire-2016.yaml` and `questions/bezaire-2016.yaml` are modified. I left alone the untracked dotfiles and `scripts/` that `git status` shows, since I didn't create them. Nothing is committed.
