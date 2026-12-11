**Verifier report, round 2: Inagaki, Chen et al. 2022 on DANDI:000221 (attempt inagaki-2022-02)**

Counts come from the files. The claims file now has 58 claims: the original 57 plus the attempt's link claim `ccf-coordinates-link`. The attempt record has 58 outcomes: 18 reproduced, 4 partially reproduced (one of them the link claim), 11 not reproduced and 25 blocked. Cell indices below are those of the re-executed notebook, which differ from round 1.

**1. Outcomes**

I agree with every outcome except these:

- **fig6b-stimulation-triggers-licks:** I still disagree with "reproduced". The record states the problem fairly, but the outcome rests on how few iterations were run. At the claim's seed, 1000 iterations give 0 of 1000, which only means p ≤ about 0.001. With 10,000 iterations (cell 27) the claim's seed gives p = 0.0016, above the criterion's 0.001, and the five seeds give 0.0008 to 0.0020. The criterion does not fix the number of iterations. I would rate it partially_reproduced: the increase holds but the threshold does not.
- **fig1f-selectivity-explained and figs1i-activity-explained (not_reproduced, `assumed`):** These follow the criterion as written, so I accept them as outcomes under the claims file. The assumption is stated, but it is weakly founded. In the Methods, "Projections are boxcar filtered (causal, 10 ms window)" follows the sentence on Figures 1G, 5E and 5F. The 10 ms filter reaches Figure 1F only through the claims file's opening comment, and I still report that as a misreading of the paper. The smoothing decides the outcome (cell 73):
  - 10 ms: 39.8 to 58.3%
  - 50 ms: 68.5% (held-out readings inside the paper's interval)
  - 100 ms: 75.4% (held-out readings inside the paper's interval)

  The record keeps the disagreement and sends the question to a reader and to the paper's authors.

The other assumptions are stated and reasonable:

- **figs2g-network-effect:** what "falls" is measured against.
- **fig6e-stimulation-mode-switch:** sessions with at least one stimulation-triggered lick. The outcome does not depend on this, since the 23-session variant also fails (p = 0.671).
- **figs6k-population-similarity:** which cells are used. The all-sessions variant gives the same direction.
- **fig7e-attenuation-predicts-no-lick:** the 0.6 s lick window, as in fig7b reading (a). With the 1.5 s variant, seeds +1000 and +2000 reach p < 0.05, but the claim's seed does not.
- **fig7f-onset-not-correlated:** the definitions of the loss and the onset response. It is weak evidence of absence: r = 0.76, driven by two sessions.

**fig5a-fast-go-responses** is correctly marked seed_sensitive, but the evidence is thin:

- NLL rests on one cell at 14 ms of 5 cells (cell 54), and none under reading (b).
- One MGB "fast" cell has a 1 ms latency, which points to false positives.
- The CCF link it depends on fails its NLL count (5 cells against 23).

The blocks are as I confirmed in round 1. The newly examined ones also stand: fig5g, because no column names the tone and the PPN code-9 trials are 75 to 78% hits at every delay (cell 15); and fig3b and fig5f, whose testable parts are now shown as variants.

**2. Sentences the outputs do not support**

- **README:** "runs in about 16 minutes and uses about 4 GB". Cell 119 prints 20.7 min and 3.7 GB.
- **Cell 53 and the ccf-coordinates-link notes:** "MRN, PRNr and PPN the commonest structures" for the PPN recordings and the Syn+ and CamKII+ sessions. Cell 52 shows this only for CamKII+:
  - PPN recordings: MRN, PPN, P, PCG.
  - Syn+: MRN, MB, scp, NLL.

  "With MRN [, PRNr and SNr] below them" is ambiguous. In the SC recording sessions MRN (312) outnumbers every SC subdivision, and PPN/MRN (339) outnumbers SC (244). Those 339 cells are 48% of the 704 PPN/MRN cells in figs5d.
- **Cell 110 and the fig7d-modes-go-response-lost notes:** "The negative control CD_response change comes from the data, not only from D_go leaking". Cell 109 does not support this:
  - Orthogonalizing CD_response to D_go takes the change from −0.290 to −0.045.
  - Correct trials alone give −0.139.
  - The orthogonalized variant uses a different trial set (n = 1410 against 1187), so it is not like-for-like.

  The outputs show both causes at work, with leakage the larger. The outcome is unaffected.
- **Cell 64 and the fig7c-alm-go-response-lost notes:** "44 of 635 … matching the paper's 44 of 635". Cell 63 shows 549 cells analysed out of 635 units. The paper's 635 is its analysed pool ("44/635 cells", Fig. 7C legend).
- **Cell 100 and the fig6e-stimulation-mode-switch notes:** "p = 0.295 (0.116 to 0.286 over five seeds)". The five-seed range includes 0.295 (cell 99).
- **fig1-selective-neurons notes:** "Selective cells are found in every mouse, at a lower rate than the paper's". Cell 39 has mice above the paper's rates, for example HI188 (30 of 57 delay-selective, 40 of 57 response-selective) and HI173 (49 of 69 response-selective).
- **fig1f-selectivity-explained notes and cell 74:** "The time courses dip in the 100 ms after the Go cue under every smoothing". This holds for selectivity explained. Activity explained rises after the cue instead (cell 73: 54 to 73% at 5 ms, 68 to 81% at 10 ms).
- **fig5g-ppn-cue-specific notes (and the cell 15 comment):** "in some SC mice nearly all of them are no-response trials". Cell 15 prints only pooled values (0.443 overall, 0.627 in one delay group). Nothing is printed per mouse.
- **fig7c-alm-go-response-lost verification response:** "Both functions report … (21 ms for a step at 20 ms)". In cell 20, reading (a) gives a median of 22.0 ms, with a 2.5th percentile of 9.0 ms.

Every other "**Result:**" sentence, the Summary, the rest of the README and the record's notes match the printed outputs.

The verifications section gives my round-1 reasons faithfully, mostly in my own words and merging the table entries with the B-list points.

**3. Round-1 points**

Resolved:
- B3: a PPN/MRN-restricted variant was added, and it still fails.
- B5: fig3b (ALM part), fig5a, figs5d, fig5f (per-area part) and fig5g are now tested or examined.
- B6: CD_response is compared unsigned on both sides.
- B7: the notes now say how many trials each session contributes.
- B8: the synthetic latency checks are in the notebook and are cited.
- B9 and B11: added to the notes.
- B10: fig2g now runs under five seeds and is marked seed_sensitive.
- B12: the 1.5 s lick window is labelled as a variant.
- All of section C.

Investigated but not fully resolved:
- B4 (fig7d): investigated, but the explanation is overstated (section 2).

Still bearing on a conclusion:
- B1 (fig1f and figs1i): the smoothing is unresolved and the claims-file misreading stands. Both outcomes depend on it.
- B2 (fig6b): the p-value sits at the 0.001 threshold. I disagree with "reproduced".

**4. Critical findings**

Finding 1 (`finding-duplicate-file`) is the only one rated critical.

- **What the output shows:** cell 7 prints `sub-HI159/sub-HI159_ecephys+ogen.nwb` and `sub-HI159/sub-HI159_ses-HI159-090418_ecephys+ogen.nwb` with the same size (6309876) and the same SHA-256. That is what the finding states.
- **Rating:** critical is right. One session is deposited as two files, and an analysis over all assets would count session HI159_090418 twice.
- **Versions:** the finding gives no `versions` or `fixed_in`.

A finding I would rate higher than major: `finding-laser-timing-description` (cell 16). The PhotostimulationType description puts the perturbation laser 600 ms after the Go cue, but cell 16 shows it starting 600 ms before. The file's own label for the condition is wrong, and an analysis that trusts it uses the wrong window. That fits the critical definition.
