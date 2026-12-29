I've written `claims/cui-2013.yaml` with 29 claims, and all 29 quotes pass the checker. The checker still exits non-zero on three p-values. The text extraction garbles their exponents, so I confirmed them on the rendered PDF pages: p < 10⁻⁶ (Fig. 5B) and p < 10⁻¹¹ twice (Fig. 7B). Nothing is committed.

**Text read:** the version of record (J Neurosci 33(42):16715–16728), full text with Methods. The extraction garbles symbols such as =, <, > and ±, so I read those from PDF pages rendered with a library I downloaded to the temp directory. The paper refers to no supplement and links no code. I read the dataset's description, but not its data or files.

**Counts:** all 29 claims have a quote and a criterion, 17 have statistics and 16 have expected values. None are `inferred`.

**Details the paper leaves open** (O-labels are defined in the file's opening comment)

| Detail | Readings named |
|---|---|
| Zero of the likelihood percentages (O1) | gain over the null model, relative to the MO (motion-opponency) model or to the full model |
| Reference model (O2) | MO is the same as excitation-only, or has weights free in sign |
| Penalty strengths (O3) | sparseness common to all cells, or set per cell |
| Kernel range (O4) | 1 s, or 600 ms |
| Grid center (O5) | mean aperture position, or screen |
| Average of an improvement (O10) | mean or median |
| Unnamed tests, Fig. 5B–E (O11) | Wilcoxon signed-rank, or paired t test |
| Boundaries of the three suppression groups, Fig. 5F | 45°/135°, or the same plus an overlap floor for opponent cells |
| Unit kept per multisite experiment | at least 1000 random choices |
| Distance and dispersion, Fig. 5D–E | weights normalized or raw; receptive field size from excitatory spread or size tuning |
| Lag between flow and response, Fig. 7A | kernel peak, kernel convolution, or zero |
| Simulated stimuli, Fig. 7B–C | power or amplitude; firing rate or generating signal; three ways to combine the two translations |
| Decoder error, Fig. 8 | held-out motions, training motions with Poisson noise, or noiseless training error |

- **Decoder:** as literally described, it could fit its 200 training stimuli almost exactly, which contradicts the errors plotted.
- **Speed-tuning centers and random split:** standard choices are used.

**Missing from the paper**
- Size-tuning extent and NS-Sup (non-direction-selective suppression) strength are not defined, so that claim may end up blocked.
- The example neuron of Figs. 2–3 is not identified.
- The off-center decoding claim has no data, displacement or test.
- The microsaccade algorithm's parameters are not given.
- Three claims need the random-dot tuning measurements, which the dataset description does not list: preferred direction, size tuning and suppression below baseline.

**Inconsistencies in the paper, noted in the file**
- The MO model is said to have 307 parameters, but the listed parts add up to 278.
- The Discussion says most cells have both kinds of suppression, but the Results give 33 of 94.
- The 14.6% and 20.7% improvements describe the same 33 cells, probably as median and mean.
- The text calls the tuning width of direction-selective suppression (DS-Sup) "comparable" to excitation, but Fig. 5B marks the difference as p < 0.05.
