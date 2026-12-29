The attempt on SPARC:338 is finished and handed over for verification. Of the 28 claims, 8 are reproduced, 15 are partially reproduced and 5 are blocked. The entry runs cleanly from the archive in about 2.5 minutes, and `check` gives 0 errors. Nothing is committed or pushed, and I did not verify my own work.

## 1. Outcomes

| Claim | Outcome | Main reason |
|---|---|---|
| baseline-sham-cystometry | blocked, data missing | Volume and ratio are not in the data; ICI (time between voids) and pressure fit, burst duration is just outside |
| baseline-sham-phasic-eus | reproduced | All 8 shams |
| fig2ef-burst-frequency | partially | Faster with shorter silences, but about 8 to 9 Hz, not 12 |
| sci-three-patterns | partially | Counts of 1, 6 and 2, against 1, 4 and 2 |
| sci-filling-phase | reproduced | Holds for group means; the EUS (sphincter) part is weak rat by rat |
| baseline-partial-burst-values | partially | 5 of 7 values fit |
| baseline-dsd-values | partially, assumed | 3 of 5 values fit |
| baseline-overflow-values | partially | 4 of 5 values fit |
| fig3a-sham-void-volume | blocked, data missing | No sham volumes |
| fig3b-sham-ici | reproduced, assumed | 195 s against 108 s, Šídák p = 0.048; fragile |
| discussion-ici-parameter-dependent | reproduced | Largest increases at 300 uA and high frequency |
| fig3c-sham-burst-duration-ns | reproduced | Nothing significant, with low power at 300 uA |
| fig3d-sham-in-out-ratio-ns | blocked, data missing | No sham volumes |
| fig3cd-sham-high-parameters-reduce | blocked, data missing | Depends on fig3d |
| discussion-frequency-dependent-increase | blocked, data missing | Depends on fig3d |
| fig4-sham-burst-disruption | reproduced | 6 of 7 shams |
| fig4-sham-bladder-oscillations | reproduced | 5 of 6 shams at 30 Hz |
| supptable2-sham-5hz-300ua | partially | ICI and pressure fit; bursts do not |
| fig5-partial-burst-5hz-150ua | partially | ICI 22.56 s fits; ratio and volume are half the paper's |
| fig5-partial-burst-immediate-voids | partially | First void at 45 Hz expelled nothing |
| supptable2-partial-burst-5hz-150ua | partially | Only the pressure fits |
| fig6-dsd-eus-follows-trains | partially | EUS follows in all 6 rats; fluid is not timed to the trains |
| fig6b-8b-dsd-void-volume | partially | 0.245 ml fits, but in one rat and not significant |
| supptable2-dsd-5hz-300ua | partially | ICI and pressure fit, in two rats |
| fig8a-partial-burst-void-volume-trend | reproduced | Small without the 45 Hz void |
| fig7-overflow-eus-follows-trains | partially | EUS follows in both rats; pressure and drop timing each hold in only one |
| fig7-overflow-immediate-voids | partially | Volume is known in only one rat |
| fig8c-overflow-void-volume | partially | Volume rises at all five frequencies, in one rat |

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Missing volumes:** 11 of 17 rats have no voided volume, including all 8 shams.
- **Extra rats:** there are 9 transected rats where the paper has 7, with no group labels or list of exclusions.
- **IF16:** the block labelled 5 Hz and 300 uA ran at 10 Hz and evoked no response.
- **IF23:** four blocks labelled 30 Hz begin with, or consist only of, single pulses about 0.33 s apart.
- **Stimulation length:** in 9 rats most blocks last a fixed 2 minutes, not void to void.
- **Minor:** conditions exist only as typed notes, some 30 of them faulty. One channel is undescribed, four strain identifiers are wrong, and the protocol link is private.

**Assumptions that outcomes rest on**
- **fig3b-sham-ici:** cycles without a void count up to the next expelled fluid, with no sphericity correction and all combinations as one family. Other readings give p from 0.0099 to 0.9995.
- **baseline-dsd-values:** all six rats of this type are used. No choice of four fits all five values.

The burst detection rule is also my own. I set it by how well it separates shams from tonic rats, not by the durations it gives, and the notebook shows other settings.

**Questions for the paper's authors**
1. How were voids, bursts, non-voiding contractions and opening pressure detected?
2. How was the Figure 3 model set up: cycles without a void, which cycle was used, sphericity, and the family of comparisons?
3. Which rats form each group, and which two were excluded?
4. Does the 1.28 ml in the partial burst rat include the void just before stimulation? Counting both voids gives 1.25 ml and a ratio of 13.30, close to the paper's 13.68.
5. Can the sham balance readings be deposited?
6. Is the 2.47 s a burst duration or an inactive period?

I asked a reader nothing, as I found no misreading in the claims file.

## 3. Protocol points

1. **Partial reads:** the rules ask for no downloads and partial reads, but the Spike2 reader needs a file path and its channels are interleaved. I read each file whole into memory; nothing went to disk.
2. **Untestable values:** there is no rule for a claim where some expected values cannot be tested. I blocked it when the testable ones could not reach the "partially" threshold, and otherwise applied the criterion.
3. **Dependent claims:** a claim that depends on a blocked one must be blocked, even if half of it can be tested. I blocked two and gave the burst half in the notes.
4. **`measured`:** it takes one number per expected value and has no entry for "not in the data". I left it out for supptable2-sham-5hz-300ua.
5. **Judging by eye:** "by inspection" criteria do not suit an agent. I used stated measures with references, and also looked at the traces.
6. **Counts without a partial rule:** sci-three-patterns does not define "partially". I used the general definition, because all three patterns are present.
7. **Unmarked choices:** it is unclear whether `assumed` applies when a choice is open but every reading gives the same outcome. I set it only where the outcome or the values rest on the choice.

## 4. Runtime and failures

- **Runtime:** work ended at about 17:55 UTC, 52 minutes after the start. The notebook takes about 145 s, of which about 110 s is reading 17.8 GB. Memory peaked at about 8 GB.
- **Failures:** the first full run failed on a variable name I had reused. I fixed it and two later full runs passed, with the same numbers as my development run. While I was developing the loader, one version ran out of memory, and I rewrote it to work in pieces.
- **Edit after the last run:** I changed one phrase in the attempt record's notes and re-ran `check`. The notebook and helper are unchanged since that run.
- **For the commit step:** `git status` lists sandbox placeholders in the repository root, such as `.bashrc`, `.mcp.json` and `scripts`. Only `entries/medina-aguinaga-2023/` and `attempts/medina-aguinaga-2023-01.yaml` should be committed.
