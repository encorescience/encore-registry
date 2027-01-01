I wrote `claims/schonberg-2012.yaml`. The checker reports 0 problems on schema, quotes and p-values.

**Text read.** I read the version of record from PubMed Central (PMC3366349) in full, with Methods, Tables 1 and 2 and the legends. The paper cites no supplement and links no analysis code. No PDF was supplied, so I saw no figure and took no value from one. I did not open the dataset or its page.

**Counts.** There are 32 claims: 10 behavioural, 21 imaging and 1 on NeuroSynth.
- 31 have quotes. The other (`table2-peak-z`) is marked `inferred`, because its numbers appear only in a table.
- 20 have statistics, 8 have expected values, and all 32 have criteria.
- 10 are claims of absence, judged on the paper's own test.

**Details the paper leaves open, with the readings named**

Behaviour:
- **Exploding press:** counted as a pump, or not.
- **Collapsing over runs:** trials pooled, or run averages averaged.
- **Starred means in Table 1:** 14 participants, or all 16.
- **Trials cut off by the end of a run:** left out, or counted.
- **Win per trial:** never defined. The printed means fit 0.25 x (pumps + 1) on cash-out trials. The other readings are 0.25 x pumps, and all trials with explosions as zero. Cells with no cash-outs are set to zero, or their participant is dropped.

Imaging:
- **Exploding press:** a pump event followed by an explosion, or an explosion only.
- **Motion regressors:** none, or the six MCFLIRT parameters.
- **Fixed duration of cash-outs and explosions:** average cash-out RT for cash-outs and average pump RT for explosions, or average pump RT for both.
- **Demeaning of cash-out and explosion pump numbers:** within the run, or across all of a participant's trials.
- **Onset timing:** from the first acquired volume, or the first one kept. The author settles this from the data.
- **Balloon colour comparison:** the contrasts are not given, so all pairwise differences are tested.
- **Ventral striatum:** not defined, so the nucleus accumbens is used, with a wider region as a variant.

**My own choices, for the second reader to check.** The paper gives no rule for these:
- A Table 2 peak counts as found if it lies in a significant cluster, or within 10 mm of a local maximum of one.
- Regions named without coordinates use the Harvard-Oxford atlas.
- Partial-reproduction thresholds are mine.
- Tolerances on the Table 1 means are standard errors derived from the printed SDs.
- Cluster sizes are reported but not judged.

**Missing or inconsistent in the paper**
- No coordinates are given for Baseline > Pumps Parametric, and no statistics for the balloon by run interaction.
- No NeuroSynth version is given.
- The text and Table 2 disagree on two regions. The text says medial temporal lobe where the table has temporal pole, and right inferior frontal gyrus where the table has right insula. Both readings are allowed.
- One "R" fusiform peak in Table 2 has a negative (left) x coordinate.
- The Methods allow at most 12 balloons per colour, but Table 1 shows about 24. I read the limit as per run.
