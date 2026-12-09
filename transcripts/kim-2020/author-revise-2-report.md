No outcome changed, since round 2 doesn't allow it. I've proposed three changes for a third round, made every fix the verifier asked for, and re-ran the entry: `python tools/entry.py all entries/kim-2020` gives 0 errors and the notebook passes in 933 s. Every number in the notes, notebook and README matches the new output. Nothing is committed.

**The verifier's problem A holds.** The way significant pixels are picked lets about 5% of pixels through in any STRF that has at least one event. So the 37-neuron main group is really "neurons with at least one spike". The 3 neurons left out are the 3 with no spike, and the group includes neurons with 1 and 3 spikes, both with a spike FSI of 1.00. I re-ran every spike comparison without the neurons that have fewer than 10, 50 and 100 spikes, and I propose a change only where all three cut-offs agree:

| Claim | Verified outcome (kept) | Proposed | Why |
|---|---|---|---|
| tab1-fsi-spikes-higher-than-large | reproduced | not reproduced | Spikes no longer exceed large PSPs (p = 0.0544, 0.396, 0.792) |
| fig6d-spike-threshold-transition-covary | partially reproduced | not reproduced | The spike correlation disappears (r = -0.14, 0.01, 0.03) |
| tab2-btmf-currents-higher-than-spikes | not reproduced | reproduced | At 40 pA, under reading D11 (a), EPSC and IPSC bTMFs exceed spikes at every cut-off. This is 1 of the 9 combinations of reading and event set tried |

Three claims change grade at some cut-offs and not others, so I kept their outcomes, proposed nothing and recorded the dependence in their notes:
- **fig6bc:** two correlations become significant at 10 spikes, none at 50 or 100.
- **fig6efg:** would be partially reproduced at 10 spikes only.
- **tab1-modulation:** differs under bandpass reading (b) at 50 and 100 spikes.

tab2-fsi still holds at 10 and 50 spikes but fails at 100 (p = 0.048).

**What I added or corrected:**
- **Helper and notebook:**
  - A second significance test that compares how many pixels pass against the shifted STRFs. It leaves 3 neurons with all three STRFs and 16 with PSP but not spike STRFs, so fig2-strf-significance-groups is still not reproduced.
  - A per-neuron table of spike count, FSI, threshold and transition. Spike count and FSI are almost perfectly related (Spearman r = -0.96).
  - A "main group with at least 10 spikes" (35 neurons) shown alongside the other groups for every Table 1 claim.
- **fig1fgh:** now flagged as resting on an assumption, with a deviation for the pooled baseline s.d. The per-tone s.d. also gives partially reproduced.
- **Clamp modes:** the three voltage-clamp outcomes that pass only with the pre-stimulus s.d. now say this is the opposite choice from current clamp, and why. The summary says so too.
- **README:** adds the missing fig4b row, says that BF, bandwidth, latency and double-peak claims use only cluster-test subfields (15 of the 37 for fig5b), and mentions problem A and the proposals.
- **Summary cell:** I fixed the three sentences the verifier quoted: the one on tone findings and "paper's definitions", the mV-or-pA wording, and "every recording" (now limited to the main figures).
- **`questions/kim-2020.yaml`:** a new question for a reader. Under its own significance detail (D6), the claims file's two readings of "significant STRF" (D7) cannot tell a significant STRF from an empty one. The claim itself is unchanged.
- **Attempt record:** a round-2 entry under `verifications` for all 45 claims, with 43 agreeing. For tab1-fsi and fig6d it records `agrees: false` with no alternative outcome, because the verifier held them without naming one.

**What I did not do:**
- I didn't make a minimum spike count the main rule or propose changes that depend on which cut-off is chosen. Nothing in the paper or the claims file fixes a minimum.
- I didn't re-run tab2-nonlinearity-ei on the restricted groups. The verifier didn't ask for it, and the closest event set met 5 of the 10 comparisons where 8 are needed.
- fig3f stays reproduced, as the verifier accepted. Its notes already say it matches in 1 of 12 combinations, with groups of 9 and 26.
