I wrote `claims/escalona-vargas-2015.yaml` with 11 claims, and the quote checker passes with 0 problems. Nothing is committed.

**Text read:** the version of record, open access, from Europe PMC (PMC4624716). That covers the main text, Methods, Table 1, the figure legends and the Discussion. The paper has no supplement and links no code. No PDF was supplied, so I could not see Figures 1 to 6. The table of average delays and speeds for subject 202 (Fig 3c) is only in the figure, so no claim uses it.

**Counts:**
- **Quotes:** all 11 claims have one.
- **Statistics:** 3 claims have entries, all Kruskal-Wallis followed by "Tukey's least significant difference correction with 99% CI". The paper prints no p-values. I recorded a bound of 0.01, the level its 99% CI implies, and noted that in the opening comment. It is "<" for the two significant results (Fig 4b crossed pairs, Fig 6b) and ">" for the claim of no difference (Fig 4b within orientation).
- **Expected values:** 5 claims carry them:
  - subject counts
  - delay and distance ranges for subject 202
  - the range of per-subject average speeds, 1.3 to 9.5 cm/s
  - the six median speeds per quadrant pair
  - the high-speed outliers
- **Criteria:** all 11 claims have one.

**Details the paper leaves open, with the readings named:**
- **Left and right of the quadrants** (Fig 3a, not seen): (a) Q1 upper on the subject's right, or (b) Q1 upper on the subject's left. The text does fix upper and lower: Q1 and Q2 are upper, Q3 and Q4 lower.
- **Where the quadrants are split:** at the midpoint of the range of sensor positions, or at the median of the positions.
- **Filter design:** a standard choice (zero-phase Butterworth).
- **Movement exclusion and contraction detection:** the paper gives these only by citing its refs 25 and 26. Readings: (a) the cited method as described, or (b) no movement exclusion, with bursts found by a threshold on the Hilbert envelope.
- **What series is cross-correlated:** (a) the weighted signal strength of the quadrant, or (b) the CoG coordinates over time. Weights are (i) absolute amplitude or (ii) squared amplitude.
- **Maximum lag:** 20 s, or the whole 30 s window. The example delays reach 16 s, so the range must allow at least that.
- **Bootstrap test for a delay:** delays kept only when significant at 0.05, or all peaks kept.
- **Distance between centers of gravity:** 3D or 2D (projected onto the array plane).
- **Per-subject grand average speed:** the mean over all segments, or the mean of the six pair means.
- **Post hoc test:** Tukey-Kramer or Fisher's LSD on mean ranks, at 0.01 either way.
- **Fig 5 "higher number":** the total over subjects or the median.
- **Threshold for "relatively high" speed:** above 20 or above 30 cm/s.
- **"15 subjects delivering ≤ 3 days":** Table 1 lists 16 subjects at 3 days or fewer and 15 at fewer than 3. Both readings are named.
- **Multidirectional-propagation claim:** I added a bound of my own (vertical pairs hold at least a tenth of the segments with a delay). The criterion says the bound is mine, not the paper's.

**Missing from the paper:**
- **Code:** none is linked, so nothing settles the method choices above.
- **Method details:** the movement exclusion, burst detection, CoG cross-correlation and bootstrap test are given only by citation (refs 24 to 27).
- **Figures:** without the PDF, the values printed only in Figures 3 to 6 are unavailable, including the quadrant orientation in Fig 3a and the table in Fig 3c.
- **Excluded recordings:** the 11 left out are not described as deposited.
