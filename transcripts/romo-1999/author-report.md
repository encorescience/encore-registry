The attempt on romo-1999 is finished through step 6: 6 claims reproduced, 2 partially reproduced, 1 not reproduced and 14 blocked. The entry passes its checks and ran from a clean environment in 138 s. I have not verified it, and nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| fig1c-setb-performance | reproduced: in monkey RR014 all 12 pairs are within 2.5 points |
| fig1b-seta-performance | partially reproduced: 6 or 7 of 10 pairs, from six runs of RR014 |
| seta-motor-probability | reproduced |
| setb-motor-probability | reproduced |
| shuffle-false-positive-rate | not reproduced: 0.146 to 0.398, paper 0.04 |
| fig2-example-neurons | reproduced, on set B neurons |
| fig3af-both-signs-per-group | reproduced |
| fig3g-signal-time-course | partially reproduced, resting on an assumption |
| firing-depends-on-time | reproduced |
| setb-monotonic-fraction | blocked, `methods_underspecified`: 0.506 in RR014, 0.583 in RR015, paper 0.69 |
| setb-sign, setb-timing-groups, setb-smooth-shape, setb-encodes-base-not-motor | blocked, `methods_underspecified`: they depend on setb-monotonic-fraction |
| seta-monotonic-fraction, seta-sign, seta-fit-shape, seta-timing-groups, setab-similar-responses | blocked, `dataset_missing` |
| s2-early-like-neurons | blocked, `dataset_missing` |
| late-neurons-scale-with-delay, inferior-convexity-only, s1-no-delay-response | blocked, `data_missing` |

## 2. Dataset, assumptions and questions

**What the dataset holds**
- RR014's performance matches Figure 1c almost exactly, so it is probably the paper's fourth monkey.
- Set A appears only in six short RR014 runs, and there are no 6-s delays.
- RR015 has almost no key release times.
- On 48 electrodes the unit has 10 or more trials in a row without a spike, and the files do not say it was not being recorded.
- Nothing marks the 123 neurons the paper analysed.
- 54 of 267 runs use base frequencies that the description does not give.

**A second deposit to list for this paper:** [Mendeley Data 9zd4yhkgb3](https://data.mendeley.com/datasets/9zd4yhkgb3/1) (doi:10.17632/9zd4yhkgb3.1).
- It names this paper as an original source and holds prefrontal and S2 recordings of monkey RR13.
- Its [companion paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12772205) describes stimuli that fit set A. I inferred that and have not seen the files.
- The site answers automated file requests with a browser check (HTTP 403), and I did not try to get around it.
- If someone supplies the files, up to six blocked claims might become testable.

**Assumptions**
- fig3g: set A alone matches the paper's numbers, but I did not count that as a reproduction. It rests on 25 neurons, 76% of which are marked again after shuffling.
- Three smaller choices do not change an outcome: where the kernel is cut, dropping trials where the unit looks unrecorded, and the bounds on the sigmoid's midpoint.

**Questions for the paper's authors**
- How was the slope's significance computed, and was a minimum duration or a correction over time applied?
- Were error trials used?
- How were neurons judged task-related?
- What counts as "approximately linear", and what do the 2 and 4 degrees of freedom mean?

I asked a reader nothing.

## 3. Where the protocol was unclear

1. **Dependent claims:** a claim that depends on a blocked one must be blocked, even when its own criterion corrects for chance. setb-encodes-base-not-motor would otherwise be reproduced under every reading with the claim's seed. In RR014 alone its late-neuron share is close to chance. I followed the rule and recorded the numbers.
2. **Reach of the chance-rate rule:** it does not say whether it covers claims that use the selection without a declared dependency. I kept fig3af, fig3g and firing-depends-on-time as tested because every reading gives the same outcome.
3. **The chance-rate claim itself:** the protocol does not say whether a mismatch there is "not reproduced" or "blocked". I used "not reproduced".
4. **A criterion met by chance:** nothing covers this case (fig3g, set A alone). I recorded an assumption.
5. **Public data that software cannot fetch, in an archive the registry does not read:** no block reason fits exactly. I used `dataset_missing`.
6. **Set A trials from a different animal than the paper's:** the protocol does not say whether to test these. I tested performance and blocked the neuron claims.
7. **What a session is:** some sessions have several files. I treated each file as a session, as the description does, and showed one run per session as a variant.
8. **Blocked claims that were still run:** the protocol does not say how to show them. I gave them tagged sections with a "Result: blocked" line.

## 4. Runtime and failures

- The notebook takes about 2.2 minutes and 1.5 GB, and two clean runs gave identical results. The work took about half an hour.
- The only failure was the Mendeley download.
- Git lists files such as `.bashrc`, `.mcp.json` and `scripts` as untracked. They are sandbox placeholders, so the workflow should stage only `entries/romo-1999/` and `attempts/romo-1999-01.yaml`.
