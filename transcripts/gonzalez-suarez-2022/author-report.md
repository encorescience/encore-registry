I've finished the attempt: the entry is at `entries/gonzalez-suarez-2022`, the record is `attempts/gonzalez-suarez-2022-02.yaml`, and the verifier's package has been built. The dataset has no stimulus, so 40 of the 45 claims are blocked; only the five toy-model claims, which need no recordings, could be tested. `tools/entry.py check` reports 0 errors and the notebook runs cleanly from a fresh environment. I did not come across any earlier attempt.

### 1. Outcomes

| Claim(s) | Outcome |
|---|---|
| fig1d-pure-delay-peak | reproduced |
| fig1j-excitatory-tau | partially reproduced |
| fig1m-inhibitory-tau | partially reproduced |
| figs1-spatial-and-isolated | partially reproduced |
| figs7-bl-inhibitory-rise | reproduced, resting on an assumption (`assumed: true`) |
| 20 kernel claims (Figures 2–4, S1–S4, Discussion) | blocked: data_missing |
| 12 T4 tuning claims (Figures 5, 6, S5–S7) | blocked: data_missing |
| figs5m-tnt-blocks-t4t5-behavior | blocked: data_missing |
| 7 circuit-model claims (Figures 7, S7) | blocked: data_missing |

- **Why fig1j and fig1m are partial:** with the Methods' inhibitory weight A = 6, the PD response at 500 deg/s is 0 for every time constant. The centre-of-mass orderings still hold. With the code's A = 2, every part of both claims holds.
- **Circuit-model variant:** the claims file names the kernels shipped with the paper's code as a variant, so I ran the model on them and reported the results in the notes; they decide no outcome.
  - The four excitatory shifts go the stated way, the three-input model reverses, and the parallel model keeps its direction.
  - The wild-type center of mass (28.47 deg/s) and the ND/PD ratio (0.215) both fall below fig7d's tolerances.

### 2. The dataset, assumptions and questions

**What the 1278 files hold:** one raw two-photon movie each, plus a free-text genotype label. There is no stimulus, epoch table, timestamps or ROIs (finding rated major).

Other findings:
- **Duplicates (critical):** 18 movies are deposited twice under the same subject, 17 of them under two labels. This fits axon and dendrite (or medulla and lobula) ROIs drawn in one movie, but nothing in the files says so.
- **Genotype conflict (critical):** one of those movies is labelled both `CT1_GC6f_Lobula` (wild type) and `CT1_GC6f_cacRNAi`.
- **Fly counts (major):** subject counts differ from the paper's for 44 of 48 genotypes (40 have more, 4 fewer).
- **Missing data (major):** the walking behaviour, the Mi9 kernels, a separate label for the second Tm3 slo-RNAi construct, and the dendritic Tm3 cac-RNAi kernels.
- **Frame rate (major):** the series rate is 3 Hz, the imaging rate 13 Hz. The data are consistent with 13 Hz.
- **Minor:** values labelled dF/F are raw integer counts; ArcLight files list GCaMP6f as their indicator; genotype appears only in free text, with inconsistent spelling.

**Assumption:** in the toy models, each passing of the point is a unit impulse in time. The paper's code does this, and the Methods' "C0 = 1 second" implies it. figs7-bl-inhibitory-rise depends on it: under the literal reading (area 1/|v| per passing) it would not reproduce.

**Questions for the paper's authors** (recorded as findings):
- Was A = 6 (Methods) or A = 2 (code) used for Figures 1 and S1?
- Is each passing a unit impulse in time or of area 1/|v|?
- The stimulus and analysis code are "available upon request" only.

**Questions for a reader:** none.

### 3. Where the protocol was unclear

1. A blocked claim can have a runnable variant on outside data that the claims file names. The protocol has no field for such a result, so I put the circuit-model numbers in the notes and kept the outcomes blocked.
2. Rectification makes the criteria tie at exact zeros ("ND below PD", "ordered" when all three are 0, "velocity of strongest suppression"). I broke ties as stated in the deviations: the centre of the first run of tied values, and all-zero orderings counted as not holding.
3. The protocol's severity table lists "one recording deposited as two" as critical, but here the duplicates may be legitimate reuse of one movie for two ROI sets. I rated it critical and explained.
4. The check that every data stream shares the clock of the trial tables cannot apply with no trial tables. I checked the frame rate against the stimulus repeat period instead, as "consistent with" 13 Hz.
5. It isn't clear whether code read only for method details belongs under `inputs`. I listed it there alongside the kernel files.

### 4. Runtime and failures

- The notebook takes about 5 minutes (296–301 s); peak memory was about 0.7 GB in my preparatory run.
- The whole run took 08:51 to 09:45 UTC.
- Nothing failed. Early on, a HEAD request on the signed S3 address returned 403; the helper now uses the address in each asset's metadata.
