I wrote `claims/matsumoto-2016.yaml` with 42 claims and did not commit it. It passes the schema, and the checker finds every quote. The checker still reports 2 problems and so exits non-zero. Both are p-values it cannot match because of a trailing zero ("2.0 × 10 −4" and "7.0 × 10 −4"); I confirmed both in the text.

**Text read**
- I read the version of record in full (PMC5070948): main text, Methods, Table 1, and all figure and figure-supplement legends. The text names no other supplement.
- I also read the linked code, `hide-matsumoto/prog_hide_matsumoto_2016` at commit 2f308d7. It only extracts eye area from video, so it settles no spike, lick or statistics choices.

**Counts**

| Item | Claims |
|---|---|
| Total | 42 |
| With a quote | 42 |
| With statistics | 29 (48 p-values) |
| With expected values | 11 |
| With a criterion | 42 |

**Details the paper leaves open, with the readings named**
- **Predicted air puff or water:** after Odor C (or A) only, or also after Odor D.
- **"Inhibited" or "excited" neurons, where undefined:** by the sign of the response, or by a one-sample t-test against baseline. "Vast majority" is read as more than 75%.
- **Effect of prediction (Figure 4):** the legend's literal subtraction order gives the opposite sign to the printed r. I used unpredicted minus predicted and show the other order.
- **Late inhibition (92% and 82%):** the two reward probability tasks, or the pooled contexts.
- **Single-neuron test for air puff CS below nothing CS:** not named. I used the unpaired t-test that other panels name.
- **Peak and trough timing:** 26, 38 or all 72 neurons.
- **Inhibition "only" when blinking:** compared with no-blink trials of the low reward task, or with all other groups.
- **Figure 6F neurons (9 of 34):** at least one trial of each kind, or the minimum trial count that gives 9.
- **Blink and lick percentages:** pooled trials or session means; one or both 90% water tasks.
- **Lick rates:** one value per neuron or per session.
- **Selection not explained:** 37 of 38 neurons for water, and 23 of 29 for blinking.
- **Bonferroni correction:** the Methods mention it, but the 15 t-test p-values I recomputed look uncorrected.

**Inconsistencies in the paper**
- The Results describe the 100% and 65% of Figure 5K as air puff CS against nothing CS. The legend and counts say against baseline, and the claim follows those.
- The blinking supplement covers 171 sessions from 8 animals. The Methods give 58 sessions from 7 mice for those two tasks.

**Missing**
- **Figure images:** no PDF was supplied. The shares in Figure 5—figure supplement 1G and 1H are therefore not expected values, and some t values in Figure 2H and Figure 6—figure supplement 2I are not tied to a specific comparison.
- **Eye data:** the blinking claims need the eye area from the video. The paper names no deposit for it.

**Disclosure:** while looking up the target I opened `papers/match/dryad-8cz8w9gxj.yaml`, which gives unit counts taken from the dataset's file names (74 units). I opened no data, no criterion uses those counts, and the file's opening comment says so.
