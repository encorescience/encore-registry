I finished author steps 1 to 5 and built the handover. The entry passes `check` and ran from a clean environment (`entry.py all`); the executed notebook took 19.9 min with 1.1 GB peak memory. The dataset holds no stimulus, so none of the paper's findings on its recordings can be tested; only the paper's models could be.

The entry is `entries/gonzalez-suarez-2022/`, the record is `attempts/gonzalez-suarez-2022-01.yaml`, and the handover is in `executed/gonzalez-suarez-2022/handover/`. Nothing is committed.

**1. Outcomes (45 claims: 7 reproduced, 3 partially reproduced, 35 blocked)**

| Claim | Outcome |
|---|---|
| fig1d-pure-delay-peak | reproduced |
| fig1j-excitatory-tau, fig1m-inhibitory-tau, figs1-spatial-and-isolated | partially reproduced |
| figs7-bl-inhibitory-rise | reproduced |
| fig7fh, fig7jl, fig7op, fig7qr (circuit model, on the code's kernels) | reproduced |
| figs7-model-robustness | reproduced, resting on an assumption |
| fig7d-model-wildtype, fig7-model-shifts-smaller | blocked: they depend on blocked claims |
| 20 kernel claims, 12 T4 imaging claims, 1 behaviour claim | blocked, data_missing |

- **The three partial outcomes:** with A = 6, the value the Methods give, every PD response at 500 deg/s is 0. The criterion's ordering at 500 deg/s therefore fails, while the centre-of-mass orderings hold. With A = 2, the value in the code, both orderings hold for fig1j and fig1m, but figs1 still fails for the isolated point.
- **The model claims don't test the dataset:** the circuit-model outcomes rest on the averaged kernels in the paper's code repository (TimingModels at commit 100bb2f), the variant the claims file names for this model. The data-free toy models (fig1d to figs7-bl) also count towards the dataset under the current rules.
- **fig7d values:** shown in the notebook for information only. The model's centre of mass is 28.47 deg/s against 32 ± 3.2, so it would miss the tolerance even if it were not blocked.

**2. The dataset, assumptions and questions**
- **Version:** 0.220805.1724, the only published version; the paper cites none. The draft has the same files.
- **Missing data (major):** each of the 1278 files holds one movie and a genotype label. There is no stimulus, no epoch timing, no ROIs and no behaviour, and the paper gives its stimulus code as available on request.
- **Frame rate (major):** the series gives 3.0 Hz while the imaging plane gives 13 Hz. The response repeats every 130 frames, which is 10 s at 13 Hz.
- **Units (minor):** the movies are labelled ΔF/F but hold non-negative integers from 0 to 16394, which look like raw fluorescence.
- **Duplicates (critical, needs the verifier's agreement):** one movie is deposited twice under the same label. Another is labelled both CT1_GC6f_Lobula (wild type) and CT1_GC6f_cacRNAi, so one genotype label is wrong.
- **Duplicates (major):** 16 more pairs share a movie under a dendrite and an axon label, or a medulla and a lobula label, with nothing saying they are one recording.
- **Subjects and selection (major):** subject IDs don't identify flies, and 16 of them span several days. There are more recordings than the paper analysed, with nothing marking which were used.
- **Code findings (about the paper):**
  - The spatial-filter script mixes seconds and milliseconds, so its filter is 1000 times too narrow.
  - The Methods give A = 6 for Figures 1 and S1; the code uses A = 2.
  - The Figure S7 gain-sweep and silencing scripts deconvolve the kernels a second time and don't run as committed.
- **Assumption:** for figs7-model-robustness part 3, I read "lower Mi4 gain gives a higher centre of mass" as gains below the default. Over the full 0 to 4x sweep the centre of mass rises again slightly above 3x.
- **Tie-break:** for fig1d the ND response is 0 over a band of velocities, so I took the band's midpoint and recorded it as a deviation.
- **Questions for the paper's authors** (recorded as a methods_unavailable finding): can the stimulus files and ROIs be deposited; what the gain-sweep reading should be; was Figure 1 made with A = 6 or A = 2.
- **Questions to a reader:** none.

**3. Protocol gaps**
1. Claims that need no data (the toy models) count towards the dataset, and there is no `data` field on an outcome to separate them. I followed the rules as written and say so in the deviations.
2. A criterion's comparison can tie at zero, as with A = 6. The tie rule covers "two candidates tied", not equal zero responses. I applied the criteria strictly and showed the non-strict comparisons.
3. "Reported apart" in the claims file for a variant, when the main reading cannot run, is not defined. I decided the circuit-model outcomes on the variant and recorded that as a deviation.
4. Duplicates that look deliberate (two ROI sites from one recording) don't fit the severity table, where "one recording deposited as two" is critical. I rated these major and gave the reason.

**4. Runtime and failures**
- The notebook took 19.9 min to execute (two full runs, plus one test run on a cached survey). Most of the time goes to reading every file's metadata from the archive; one pass over the 1278 files takes about 16 min.
- The whole author run took about 1 h 45 min, from 05:33 to 07:16 UTC.
- My first redirect handling returned HTTP 403 from S3; I fixed it to read the redirect location.
- Nothing else failed.
- The untracked dotfiles in the repository root are sandbox device nodes that were already there at 05:32; I left them alone.
