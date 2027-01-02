The attempt is finished: of 43 claims, 14 are reproduced, 9 partially reproduced, 13 not reproduced and 7 blocked. The behaviour matches the paper closely. The EEG outcomes are much weaker evidence, because the authors' cleaned data and decomposition are not available. The entry passes its checks and its clean run, and the handover package is built. I have not committed or verified anything.

## 1. Outcomes

"(a)" means the outcome rests on an assumption. "(s)" means it changes between the five seeds.

| Claim | Outcome |
|---|---|
| fig1d-physr-smaller-error, -eccentricity-effect, -interaction, -error-by-eccentricity, -physr-135-only, -physr-45-90-same | reproduced |
| fig1d-joyr-increases | reproduced (a) |
| supp-relative-direction, supp-relative-joyr-larger | reproduced |
| supp-relative-eccentricity, supp-relative-interactions | reproduced (a) |
| supp-relative-flip-110 | partially reproduced |
| supp-reaction-time | reproduced |
| supp-reaction-time-no-direction | reproduced (a) |
| supp-velocity-bins | not reproduced (durations match, none of the ten bin edges do) |
| supp-presence, supp-sickness-increase, supp-sickness-same | blocked, `data_missing` |
| fig1e-rsc-cluster | partially reproduced (a, s) |
| fig1e-parietal-occipital-clusters | not reproduced (a) |
| fig1e-eye-neck-clusters | not reproduced (a, s) |
| fig2-eye-amplitude-velocity | reproduced (a, s) |
| fig2-neck-amplitude-velocity, fig2-brain-amplitude-falls | partially reproduced (a, s) |
| fig2-joyr-broad-distance, fig2-physr-narrow-distance | partially reproduced (a) |
| fig2-occipital-physr-none | not reproduced (a, s) |
| supp-rsa-rsc, supp-rsa-parietal | partially reproduced (a) |
| supp-rsa-eye | partially reproduced (a, s) |
| supp-rsa-neck | not reproduced (a) |
| supp-rsa-occipital | not reproduced (a, s) |
| fig3-neck-ersp, -eye-ersp, -rsc-difference, -rsc-physr-synchronization, -parietal-joyr, -parietal-physr, -alpha-desync-joyr | not reproduced (a) |
| fig3-parietal-occipital-difference, -occipital-joyr, -occipital-physr, -no-alpha-desync-physr | blocked, `other` (s) |

- **RSC spectral changes:** they go the paper's way in alpha and beta but miss FDR 0.01. The smallest corrected p for the physR/joyR difference is 0.023.
- **The four blocked fig3 claims:** the occipital cluster keeps only 6 participants after ICLabel cleaning, so the test cannot reach p < 0.01 whatever the data show.

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Critical:** the age, sex and handedness of sub-11 to sub-20 exactly repeat those of sub-01 to sub-10.
- **Major:** the sickness and presence questionnaires are missing.
- **Minor:**
  - up to 27% of head-tracking frames are lost in physR, and sub-06 has a 26 s gap
  - `/sourcedata` and some PhaseSpace files are absent
  - one motion file is stored twice
  - sub-01 and sub-02 have no logged yaw, so their clock could not be confirmed
  - marker strings are undocumented
  - three EEG channels are empty
  - some motion units are wrong or undefined

**Main assumptions**
- Automatic cleaning and infomax ICA stand in for the authors' manual cleaning and AMICA.
- Where the qualifying cluster is too far from the paper's centroid, the nearest one with at least 10 participants is used.
- Components with an ICLabel artefact class above 0.7 are removed from the brain clusters.
- Heading errors are taken modulo 360°.
- The post hoc family has 3 comparisons.
- The movement threshold is 5% of the maximum, as the Methods say.

**Questions for the paper's authors** (in the record)
1. Can the cleaned EEG, the rejection lists, the AMICA decomposition and the cluster memberships be shared?
2. How were the four clusters other than RSC picked, and how was the ICLabel threshold applied?
3. Was joyR velocity computed as if sampled at 90 Hz when it is 60 Hz? That would bring all ten bin edges within tolerance.
4. Were heading errors wrapped, which outlier rule was used, and how many comparisons were corrected for?
5. Which fine threshold did the movement detector use?

The supplement's text and its Figure 1 name opposite cells for the signed error; the data agree with the figure. I had no questions for a reader, because I found no misreading in the claims file.

## 3. Protocol points

1. **Five seeds and an expensive step:** the protocol does not say what to do when one seed takes minutes. I used 10,000 clusterings for the claim's seed and 1,000 for each check seed.
2. **Seeds of dependent claims:** the protocol does not say which seed applies to an upstream random step. I used the cluster claim's seed for the clustering and each claim's own seed for its tests. The fig2 claims share the RSA claims' seeds.
3. **Claims that depend on a claim that was not reproduced:** only dependence on a blocked claim is covered. I tested them anyway with a fallback cluster rule.
4. **Nearest qualifying cluster** (claims file): this can select a different source, up to 47 units away. I followed it for the fig1e claims and used the fallback elsewhere.
5. **Tests that cannot reach significance:** "not reproduced", or a "reproduced" absence, would mean nothing there. I blocked a claim only when its outcome depended on the untestable cluster. I added this rule after the first full run, and the notebook says so.
6. **Seed-sensitive and blocked together:** the protocol does not say whether both can apply. I set both on those four claims.
7. **Small numerical changes:** the protocol asks about seeds only. A rounding-level change in my code also moved the clusters. I noted this in the notebook without numbers.
8. **`measured` with several values for one expected value** (flip-110): I left it out and explained in the notes.
9. **README in the run hash:** correcting one word there forces a full re-run. I re-ran.
10. **Running `entry.py`:** it needs packages the default Python lacks. I ran it through `uv run --with`.

## 4. Runtime and failures

- **Runtime:** `behaviour.ipynb` takes 55 s and `eeg.ipynb` about 36 min, which is under the limit of 60 but well over the ten-minute aim.
- **Runs:** I did three full clean runs. All passed, with identical numbers apart from the added blocking rule and per-seed printouts.
- **Failures:** no run failed, and no claim was blocked for time.
- **Not pinned:** I read EEGLAB's `develop` branch for method details without recording its commit; the record says so.
