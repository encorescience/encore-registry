I wrote `claims/willett-2016.yaml` with 24 claims. The quote and schema checker reports 0 problems. Nothing was committed.

**Text read**
- I read the full text from PubMed Central (PMC4757778, Europe PMC JATS, flattened). It includes the Methods, Tables 1 to 3, the figure legends and the review synthesis.
- The text cites no supplement and links no code.
- No PDF was supplied, so I did not see the figures themselves.
- I did not look at the dataset's data or files.

**Counts**

| | Claims |
|---|---|
| Total | 24 |
| With a quote | 20 |
| `inferred` (Table 1 rows no sentence names: resting potential, capacitance, sag index, rheobase) | 4 |
| With statistics | 20 |
| With expected values | 20 |
| With a criterion | 24 |

- **Coverage:** there are 16 claims for the Table 1 properties, 3 for mEPSCs and 1 overall claim of no sex difference. The other 4 cover the Figure 4C F test, its attribution to a few male neurons, no bimodality and no spontaneous firing.
- **Judging:** the 19 property claims use the test the table names, at p < 0.05. The tolerance on each mean is the paper's SEM.

**Details the paper leaves open**
- **Figure 4C F test:** the test, variables and degrees of freedom are not stated. I read it as an ANCOVA of voltage change on injected current. The F is either (a) the slope difference or (b) the elevation difference.
- **"Minority of neurons in the male dataset":** not identified. The readings are males above the highest female value in (a) Figure 4D, (b) Figure 4E or (c) both. This cut is an assumption.
- **FI slope line:** either (a) a least-squares fit or (b) the line between the first and last points.
- **Bimodality:** no test is named. The readings are inspection of (a) each sex or (b) both pooled. Neither has a decision rule, so the claim is flagged as a candidate for `methods_underspecified`.
- **Delay to first spike:** 10 neurons have no value and no reason is given. The claim uses all neurons that have one.
- **Spontaneous firing:** the observation period is not stated. The claim uses all recording without injected current, or a per-neuron record.
- **Definitions left to cited papers:** these are the action potential amplitude and afterhyperpolarization references, the delay current, rheobase, mEPSC decay, and the rectification formulas and current. No readings are listed for these. They matter only if values must be measured from recordings.

**Problems in the paper's printed statistics** (recorded as printed and noted in the file)
- The t values for capacitance (1.17) and rheobase (0.03) do not fit their own rows. The means and SEMs give about 1.73 and 1.4, which fit the printed p values.
- The confidence interval for mEPSC amplitude does not fit its means.
- The Results give degrees of freedom of 61 and 51 where 60 and 50 are expected.
- The Results print the three rectification U values as t.
- The Results cite the mEPSC panels as Figure 4, but they are in Figure 5.

**Missing from the paper:** no claim was dropped for missing text. The gaps that weigh most are the details of the Figure 4C test, the neurons behind it, and any bimodality method.
