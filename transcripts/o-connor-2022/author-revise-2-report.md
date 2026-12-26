The round-2 revision of `o-connor-2022-01` is done, and no outcome changed: 9 claims are reproduced, 9 partially reproduced and 11 not reproduced. The verifier agreed with all 29 outcomes, so I proposed no changes and a third round isn't needed. All three notebooks passed clean runs, the numbers match the conclusions, and `entry.py check` gives 0 errors.

## Marked as assumed
Three outcomes now carry `assumed: true` and "rests on a choice":
- **`fig7b-cell-types`**: the criterion doesn't say whose standard deviation applies. I kept the smaller of each pair, which gives partially reproduced. The larger would give reproduced.
- **`fig5-seed-maps-bilateral` and `suppfig3-4-som-distinct`**: both depend on how the atlas is registered.

## Added
- **Stricter mask and three atlas shifts:** these now run on six runs per session, and for the Figure 7 spectra too.
    - `fig6-pv-vip-similar` stays not reproduced with the stricter mask, by one comparison.
    - Eight outcomes would change under at least one of these four variants. The conclusions say so.
- **`fig7a-wakefulness-delta-biphasic`:** I added the spread over mice. The return above 2.5 Hz can't be told from zero (95% CI -0.0030 to +0.0011). I kept reproduced because the criterion judges group means.
- **`fig6-som-distinct`:** the notebook now shows how few combinations support partial (9 of 72), and the conclusion calls the outcome fragile.
- **New finding for the authors (number 15):** it asks how similarity was judged in Figure 7B.

## Corrected
- I fixed every sentence the verifier quoted, including one wrong round-1 response.
- The new variants also disproved two "no other choice" sentences, in `fig5-som-distinct-from-pv-vip` and `suppfig3-4-som-distinct`, so I fixed those.
- The README no longer quotes run times or memory; the notebooks print them.

## Not done
- **`entry.py all` as one command:** the three notebooks take 144 minutes and a command here is stopped at 120. I ran each with `entry.py run` separately (47, 40 and 57 minutes). There is therefore no clean-run stamp, and the pull request check will execute them again. The cell-types notebook is close to the 60-minute limit.
- **Preprocessing:** the motion estimate, median filter and pixel size were still not tested against the paper's methods.
- **Other limits that remain:** graphs have 35 to 37 regions where the paper has 56, and SLC03 and SLC08 were included on three runs only.
- **Reader questions and critical findings:** there were none to record.
