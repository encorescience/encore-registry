I wrote `claims/payne-2023.yaml` with 34 claims, and the quote checker passes with 0 problems. The supplement was not supplied, but no claim needed it.

**Text read**
- I read the full article as served by Europe PMC (PMC10625482): main text, Methods, Tables I to III and legends.
- There was no PDF, so I saw no figures.
- The paper links no code. The analysis used custom IGOR Pro software, and data are offered on request only.
- For the dataset, I read only its title and description on the archive.

**Missing: supplementary Table 1**
- By the paper's description it holds only bladder (urodynamic) parameters and their ANOVAs. No neural result rests on it, so I went ahead.
- The urodynamic outcomes are given only there, so they have no claim. If you supply the table, claims can be added.

**Claims**

| | Count |
|---|---|
| Claims | 34 |
| With a quote | 32 |
| Inferred (numbers only in Table III) | 2 |
| With statistics | 11 |
| With expected values | 25 |
| With a criterion | 34 |

`fig2-synthetic-model` is a simulation and uses no recordings.

**Details left open, with the readings named**
- **Cross-correlation scale:** normalised or not.
- **Segment per void:** the whole-void heatmap mean, or one 30 s segment.
- **Peak value:** at a fixed lag, or each void's local peak.
- **Control against intervention t-test:** unpaired or paired, and which voids were used.
- **Pressure correlation:**
  - voids pooled, taken one by one, or averaged
  - signed or rectified activity
  - the 120 s window kept whole, or cut at the previous void
- **"Abolished", "distinct peak" and response detection:** the paper gives no threshold, so two readings are named for each.
- **Accessory nerve cut example:** compared with the PGE2 voids or with saline.
- **ECAP peaks:** how they are assigned to P1, P2 and P3, and the current at which latency was read.
- **Pressure marks (TP, OP, CP, BP):** no detection rule, so supplied marks come first, then the paper's verbal definitions.
- **Example rats:** never identified, so every eligible rat is run.
- **Figure 4 wording ("minimal", "more rapid"):** the paper gives no measure. The ordinal tests and cut-offs are my choices, and most are marked as such in the criteria.

**Problems in the paper, noted in the file**
- **P = 0.54 for capsaicin:** this value and the 0.59 mean appear only in the Abstract. The claim quotes the Discussion, and the six printed R² values give P of about 0.55 with a paired t-test.
- **Accessory nerve mean (-76 ± 18.1%):** it matches four cut rats plus the TTX rat, not the five cuts one sentence states.
- **Conflicting details:** the paper disagrees with itself on which electrode pair is nearer the spine, the C-fiber lag (3.55 to 5.7 ms), the capsaicin lags and the number of pelvic nerve rats.
