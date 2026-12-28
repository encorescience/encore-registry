I've worked through all of the verifier's round-1 points and re-run the entry. The final run passes in 32.4 minutes and the entry checks report 0 errors. I checked the conclusions against the final outputs, and the new round is recorded under `verifications`. Nothing is committed.

**What changed in the outcomes**
- **brain-contrast-performed-unknown: reproduced → partially_reproduced.** The verifier pointed out (B4) that the notebook never fitted the brain-model formula the claims file fixes, which is the one the paper's Results print. Under that formula, left IFG, MFG and STG are below 0, but right MC is −0.132 [−0.267, 0.008] on all five seeds, so 3 of 4 regions hold. The analysis script's formula, whose deposited fit gives Table 1, still gives all four. It is now shown as a variant, and a new finding asks the authors which formula they intended.
- **Main brain test:** the printed formula is now the main test for all five brain claims, following the claims file and the protocol's rule that the paper's text comes before its code. The other four brain outcomes keep their value.
- **Now marked seed-sensitive:**
  - brain-aggregated-ipl-trends: 4 of 5 seeds; seed +4000 puts the right IPL upper bound at −0.001.
  - brain-performed-negative: only the claim's own seed gives all four regions; the others give 2 or 3.
- **Now marked as resting on an assumption:**
  - body-competence-empathy-negative: it rests on the deposited fit's priors. It is not reproduced under either of the claims file's prior readings, and the conclusion now says so plainly.
  - recognition-none: it rests on the script's per-participant recognition rate being the paper's predictor. That rate, under the criterion's default priors, gives −1.15 [−10.02, 7.20], including 0 on all five seeds. Applied literally, the criterion's rule picks the per-trial "performed" response, which excludes 0 on all five seeds (−3.94 to −3.92).
  - The brain claims: their other open details are taken from the script.

**What I added or corrected**
- **Analysis script printed:** the notebook now prints the script's data preparation, model calls and prior blocks verbatim.
- **Refits checked against the authors' fits:** I added a reader for the posterior draws stored in the authors' fitted models (`synchrony.rds_draws`). All six refits match the deposited posteriors to within 0.045 posterior SD. This also settles which priors each fit used (B7).
- **Missing trials and recognition rates (B6):** the 11 participants with missing trials are exactly the 11 whose recognition rate disagrees with the trial column. Both rates turn out to be counts over 20 trials. Findings 1 and 2 are updated.
- **Seed checks:**
  - recognition-none: five-seed checks at 8000 draws under default priors, for both the rate and the per-trial response.
  - empathy and right IPL: the share of seeds meeting the criterion is now printed.
- **Text:**
  - complexity-negative now says the paper's −35.60 is shrunk by the script's prior.
  - The record's recognition value is corrected from −2.80 (a lower-draw variant) to −2.89.
  - The unused variable `kind` is removed.
  - The helper docstrings are updated.
- **Findings and documents:**
  - Finding 6 (`code_mismatch`) is added at the end, so existing finding numbers are unchanged.
  - The notebook summary, README and `runtime_minutes` (now 35) are updated.

**What I did not do**
- No `questions/moffat-2025.yaml` entry: the verifier reported no place where the claims file misreads the paper. The formula difference is between the paper and its own code, so it went to the authors as a finding.
- No round-2 review of critical findings: the record has none rated critical.
