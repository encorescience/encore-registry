The goard-2016 attempt is written and handed over, but **the plain `python tools/entry.py check` still fails with 1 error, and `check.yml` runs that same check**. The error is `goard.py: names a local path`, meaning the staged Dryad file. With `ENCORE_LOCAL_DATA=/tmp/dryad/km140/464` set, the check gives 0 errors and the clean run passes. Nothing is committed, and I did not verify my own work.

## 1. Outcomes

Of 46 claims, 12 are reproduced, 13 partially reproduced, 6 not reproduced and 15 blocked. An asterisk marks the 20 outcomes that rest on an assumption about method.

| Claim | Outcome |
|---|---|
| fig1c-performance-above-chance | reproduced* |
| fig3a-six-response-types | reproduced* |
| fig3c-v1-stim-only | reproduced |
| fig3c-regional-differences | reproduced* |
| fig2-sustained-delay-activity | reproduced |
| disc-steady-state-delay-activity | reproduced* |
| fig4d-latency-differs-v1-ppc | reproduced* |
| fig4d-latency-same-fmc | reproduced* |
| fig5b-go-preference | reproduced |
| fig5c-regional-dynamics | reproduced* |
| fig6a-miss-hit-correlation | reproduced* |
| fig7ad-v1-stimulus-axis | reproduced |
| fig1-active-neurons | partially reproduced |
| fig1-responsive-neurons | partially reproduced* |
| fig3-suppressed-share | partially reproduced |
| fig3c-ppc-heterogeneous | partially reproduced* |
| fig3c-fmc-response-and-delay | partially reproduced |
| fig4c-enhanced-more-selective | partially reproduced |
| fig4e-delay-modulation | partially reproduced |
| fig5d-latency-order | partially reproduced* |
| fig6a-hit-fa-correlation | partially reproduced* |
| fig6-v1-stimulus | partially reproduced* |
| fig6-fmc-stimulus-absent | partially reproduced* |
| fig7be-ppc-mixed | partially reproduced |
| fig7cf-fmc-choice-axis | partially reproduced |
| fig4d-suppressed-latency-slow | not reproduced* |
| fig6-v1-choice-weak | not reproduced* |
| fig6-ppc-stimulus | not reproduced* |
| fig6-ppc-choice | not reproduced* |
| fig6-fmc-choice | not reproduced* |
| fig7-suppressed-little-coding | not reproduced* |
| fig1s1, fig1s2, fig1s3, fig2s1, fig8b, fig8d (one claim each) | blocked, data missing |
| fig8s1 (2 claims), fig9c (5), fig9d, fig9s1 | blocked, data missing |

All six "not reproduced" outcomes depend on which reading is adopted. Each would be partially reproduced under some other reading, and the record says which.

## 2. Dataset, assumptions and questions

**Dataset**
- **Missing fMC neurons:** there are 2,362 where the paper has 2,903, and 140 on the suppressed lists where it has 231. The V1 and PPC counts match exactly.
- **One dF/F per neuron:** the files do not say whether it is corrected for neuropil. The paper's selection needs both versions, so it cannot be re-run, and I used the authors' neuron lists.
- **No identity or timing information:** there is no mouse, date, trial order, time axis or unit. I read the stimulus onset from the traces (sample 5).
- **Inconsistencies with the paper:** 62 neurons are on both the enhanced and suppressed lists, and sessions fMC-5 and fMC-6 fall below the paper's own performance criterion.
- **Not deposited:** photoinhibition behavior, video, electrophysiology, histology, orientation tuning and interneuron imaging.

**Main assumptions**
- The rule of three error trials per type counts trials over all delays. This drives the Figure 6 outcomes.
- The latency threshold uses the SD of the neuron's mean trace.
- The latency tests use only responses that fall in the stimulus and delay epochs. The fMC "no difference" result depends on this.
- Clustering uses the three delays joined, with preference by the integrated response.
- Delay activity is measured in the last second of the delay.

**Questions for the paper's authors** (all in the record)
- How were responsive neurons selected, and which dF/F was deposited?
- How was the response in the selectivity index computed?
- What are the exact latency rules?
- For decoding, how many trials were drawn, and how does the error-trial rule count them?
- Which axis was kept unchanged in Figure 7?
- How were hit or false alarm rates of 0 or 1 handled in d-prime?

**Reader questions:** none. I found no misreading in the claims file.

## 3. Protocol problems

1. **Local path rule.** The protocol and the checker forbid local paths, but `docs/archives/dryad.md` tells notebooks to read `/tmp/dryad`. I kept the path visible and set `ENCORE_LOCAL_DATA` for my runs. The checker or `check.yml` needs a change to allow staged directories.
2. **`ENCORE_LOCAL_DATA` is documented only in the code,** and there only for `encore check`. I used it for the staged directory, which goes beyond that description.
3. **Digest wording.** The Dryad guide's last bullet asks for SHA-256, but Dryad lists only MD5 for these files. I gave the MD5s, as the "Versions" bullet allows.
4. **Many readings, no rule for choosing.** I called a claim reproduced if one combination of the criterion's readings meets it. Otherwise the first or best supported reading decides.
5. **A missing reading.** The criteria do not say how the error-trial rule counts trials, though it changes several outcomes. I ran both ways and recorded my choice.
6. **No partial rule for fig1-active-neurons.** One of its six numbers is out of tolerance, so I rated it partially reproduced.
7. **`measured` has no way to say "no interval found".** I left it out for three decoding claims and explained in the notes.

## 4. Runtime and failures

- The notebook takes 346 s (about 6 minutes on 4 CPUs). Two clean runs gave the same results.
- After the first clean run I corrected several conclusion texts that left out or misstated alternative readings, then ran everything again. No outcome changed.
- The only remaining failure is the plain check described at the top.
