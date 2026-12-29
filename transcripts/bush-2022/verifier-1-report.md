**Disclosure.** Cell 0 of the notebook still holds the author's outcome table (37 claims), so I saw it before forming my view. My outcomes below come from the cell outputs, my own recalculation and the archive's file list. The claims file has 37 claims.

I treated the README as a dataset file and did not download it. The repository's `docs/` pages, including the protocol, were not among my materials.

## A. Outcomes

### Tested claims

| Claim | My outcome | Reason |
|---|---|---|
| fig2c-cno-nrem-six-hours | **reproduced** | Cell 20, reading (a): day F(1,8)=12.30, p=0.0080; interaction F(5,40)=8.03, p=2.6e-05. Under all four post hoc variants NREM is higher at ZT 12, 14 and 16 only (6 h). Reading (b) agrees, and I recovered its F values (21.3 and 10.4) from the printed per-mouse differences. The outcome holds with any one mouse left out (cell 21). |
| fig4s1b-more-fragmentation-after-defeat | **partially_reproduced**, resting on an assumption | The criterion's stress by phenotype ANOVA cannot be run without phenotypes. With no phenotype factor (cell 23), dark-period bouts (p=0.0005), shifts (0.0012) and arousals (0.020 or 0.0035) hold, but 18 h bouts do not (0.064 or 0.054). If none of the seven mice was an excluded one, 2 to 4 of the 4 tests hold for every labelling the notebook tried. See B2. |

### Claims with measures in the files but no groups shown

| Claim | My outcome | Reason |
|---|---|---|
| fig1c-sleep-replete-half-resilient | blocked: other | The file has 16 mice against the paper's 15, and the notebook shows no group. The result depends on the zone and the grouping (cells 17 and 26). The README is listed but was not staged. |
| fig1c-sleep-restriction-no-resilience | blocked: other | Same reason. No interact zone gives the counts, and an approach zone gives them for some groupings only. |
| fig2b-sleep-amount-change | blocked: data_missing, plus labels | CNO-day files last 10.9 to 12.1 h, so the criterion's minutes per 24 h cannot be formed even with labels. There are 13 mice, not 15, and 5 lack day 10 (cell 14). |
| fig2b-cno-dreadd-sleep-anova | blocked: data_missing, plus labels | Same gaps. One baseline is also unscored for 21.6 h. A 12 h version would be possible with labels. |
| fig2e-increased-sleep-resilience | blocked: other | The file has 22 mice in four experiments against the paper's 13, with no group shown (cell 26). |
| fig4c-susceptible-more-recovery-before-defeat, fig4c-similar-sleep-lost, fig4c-percent-recovered | blocked: other | Phenotypes are not shown, and 7 of 13 mice are deposited. Cell 28 shows the outcome varies with the labels (6, 978 and 84 of 1092 labellings pass). |
| fig4d-recovery-after-defeat | blocked: other | Same reason, with six mice after defeat (2 of 260 labellings pass). |
| fig4e-swa-baseline-before-defeat, fig4f-swa-after-defeat, fig4g-swa-after-restriction-before-defeat | blocked: other | Needs phenotypes and which lead is frontal. Only fixed-band powers exist, so the 0.1 Hz FFT, and 4G's 0.5 to 30 Hz total, could only be approximated. |
| fig4s1a-longer-nrem-bouts-resilient | blocked: other | Phenotypes are not shown. No labelling passes at both times and 55 to 66 of 1092 pass at one, so within the labellings tried full reproduction is excluded. |

### Claims with no usable recordings or measures

I checked these against Dryad's API: 101 files, and 207467 is the only version listed.

| Claim | My outcome | Reason |
|---|---|---|
| fig1d-corticosterone-unchanged | blocked: data_missing | No listed file name points to an assay, and the behaviour files have no such column. |
| fig1e-distance-unchanged, fig2d-distance-unchanged | blocked: data_missing | The behaviour files give seconds in zones, not distance. |
| fig3c (2 claims), fig3d (2), fig3e (2) | blocked: data_missing | The only Figure 3 file is `defeat_ratios_Fig_3.csv`, with no sleep recordings. Its ratios could be inspected, but no claim tests them alone. |
| fig3s1-novel-cage-control | blocked: data_missing | No novel cage recordings are listed. |
| fig5a-lfp-slow-wave-power, fig5a-eeg-power-no-difference, fig5s1a-rem-power-no-difference | blocked: data_missing | Baseline scores and five band powers for three leads exist, but no spectra. With phenotypes and lead names, a coarse band comparison could be made, not the criterion's test by frequency. |
| fig5b-faster-recovery-resilient, fig5e-wave-incidence-unchanged-susceptible, fig5f-wave-incidence-rises-resilient, fig5s1c-more-slow-wave-energy-susceptible | blocked: data_missing | No restriction day is deposited for the SDF mice. 5E and 5F also need raw signals. |
| fig5s1b-power-after-defeat | blocked: data_missing | No recording after defeat is deposited for the SDF mice. |
| fig6a (2 claims), fig6b (2) | blocked: data_missing | Coherence needs raw signals at a common time base, and none are deposited. |

## B. Problems

1. **[affects a conclusion] `defeat_ratios_Fig_3.csv` is never examined (cells 3, 4 and 12).** Cell 3 prints its column names, which include `status`, `animal`, `condition`, `aproach ratio` and `interact ratio`. Cell 4 then says no behaviour file gives a group, and no cell prints the file's values.
   - `status` may be the phenotype. If any `animal` matches the BJB or SDF mice, the label blocks on Figure 4 could lift.
   - The ratio columns could also show which zone, and which direction of the ratio, the authors used. That bears on Figures 1C and 2E.
   - Whether any of this holds is unknown from the notebook.

2. **[affects a conclusion] The fig4s1b outcome depends on the unknown phenotypes (cells 23 and 24).**
   - With exclusions allowed (type III, bout and arousal readings (a)), 154 of 1092 labellings give all four tests, 846 give two or three, and 92 give none or one. The outcome could therefore be any of the three.
   - Partial reproduction needs the stated assumption that no deposited mouse was excluded, or that phenotype can be dropped. Even then, 28 of 112 labellings give full reproduction.
   - The repeated measures variant, without phenotype, has all four tests significant under bout reading (a) (p=0.022, 0.0009, 0.0017 and 0.0035). The ordinary form is the criterion's main one.
   - The notebook blocks fig4s1a and fig4c because their outcomes vary with the labels, yet scores this claim. The report should justify the difference.

3. **[affects a conclusion] The README gap is an access limit, not an archive limit (cells 0 and 1).** Dryad lists `README_file.txt` (10,042 bytes, file 1940472) with a download link. The "other" blocks are provisional and should be revisited once a person supplies it.

4. **[does not affect a conclusion] The blocking reason for the two fig2b claims is incomplete (cell 0 against cell 14).** Labels alone would not allow the 24 h test. "Data missing" should be stated too.

5. **[does not affect a conclusion] Raw identifiers in the Figure 1 and 2 behaviour files are not shown (cell 3).** The values of `Trial` and `animal #` are not printed, so the statement that no group is given cannot be confirmed. If they encode groups, this would matter for 1C and 2E.

6. **[does not affect a conclusion] The ZT 10 start in fig2c is inferred (cells 5, 6 and 19).** The AAV files start at 18.25 to 18.30 UTC, while the VLPO and Figure 4 files start at 11 or 12 UTC, apparently at lights on. On that schedule the AAV start would be about ZT 6 to 7. The baseline sleep drop after 2 h supports ZT 10 on a different light schedule, but the mismatch is not mentioned. The 6 h span does not depend on it.

7. **[does not affect a conclusion] The labelling search requires at least two mice per phenotype (`assignments`, cell 24).** This is the author's choice and is only noted in a comment. Allowing groups of one, with no exclusions, I still found 2 to 4 tests holding.

8. **[does not affect a conclusion] Recovered NREM is far below the paper's range (cell 28).** The seven mice recover -14 to 64 min by ZT 24, against about 60 to 130 min in the panel. No group of two or more can average above 45 min. The notebook prints both figures without comment. Either the deposited mice differ from the paper's or the claims file's definition of recovery is wrong.

9. **[does not affect a conclusion] Claims file, fig4s1b.**
   - The statement says "in both phenotypes", but the criterion tests only the main effect of stress.
   - The legend labels the bout-number test "24 hr", while the criterion uses the 18 h recovery, citing the panel title. The notebook does not run a 24 h version. This is the one test of four that fails, so the reading deserves a check.

10. **[does not affect a conclusion] Outcomes were left in cell 0.** This weakens the independence of this round.

**Checks that passed**
- `split_plot`, `within_two_way`, `two_way` (type III) and `holm_sidak` match independent calculations on synthetic data. `runs` and `fragmentation` give the right counts on a hand-made sequence.
- I reproduced the cell 23 p-values I checked (18 h and dark bouts, dark shifts and dark arousals) from the printed per-mouse table, and the cell 24 no-exclusion counts for three of the four reading combinations.
- I found no hard-coded result in the two tested claims, and leakage does not apply. The staged files match Dryad's digests (cell 1).
- The duplicated SDF-19-01 and SDF-19-02 recording enters no test.

## C. What I could not check

1. **Whether phenotypes or groups are in the deposited files.** Printing all 64 rows of `defeat_ratios_Fig_3.csv`, and the `Trial`, `animal #` and experiment columns of the other three behaviour files, would settle B1 and B5.
2. **What the README says** about groups, zones, leads and exclusions. Its text in the notebook would let me judge every "other" block.
3. **Whether the seven BJB mice were all analysed in the paper.** This decides how firm the fig4s1b outcome is.
4. **fig4s1b bout number over 24 h.** A table for ZT 0 to 24 beside the 18 h one would show whether the failing test depends on the window.
5. **Scores and epoch alignment at source.** I saw only aggregated outputs. NREM minutes per bin for each AAV mouse and day, not just the differences, would let me recompute reading (a) of fig2c in full.
6. **Details the claims file read from eLife's figure images** (stars, bins and panel counts). The images were not in my materials.
