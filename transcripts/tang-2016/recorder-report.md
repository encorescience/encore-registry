# tang-2016, Tang et al. 2016

Fourteen claims reproduced on the dataset, 11 partially, 12 not reproduced and
six blocked, five for missing data and `fig7ad-contrast-response-types` as
`methods_underspecified`. Ten outcomes rest on an assumption, among them that
the spatial frequency fit has no sign bounds, that the flicker response starts at
the 50 ms bin with the largest rise, and that ON or OFF is the sign of the
largest deviation of the stored spike-triggered average. The first verification
round agreed with 39 of the 43 outcomes; the author took two of the other four,
`fig1d-rf-centres` from reproduced to partially reproduced and
`dsos-noncircular` from partially reproduced to not reproduced, and kept
`fig1e-circular-fields` and `fig9c-mostly-transient`. The second round agreed
with 42, accepting `fig9c-mostly-transient`, and would still call
`fig1e-circular-fields` not reproduced where the record has partially
reproduced; the disagreement stands. Nothing was proposed after it, so there was
no third round. It pins Dryad version 2614. The paper, Tang, Ardila Jimenez,
Chakraborty and Schultz, "Visual Receptive Field Properties of Neurons in the
Mouse Lateral Geniculate Nucleus" (PLOS ONE, doi:10.1371/journal.pone.0146017),
records 185 LGN units in anesthetized mice and describes their receptive fields,
firing rates, tuning to gratings and flicker responses, how ON-centre and
OFF-centre cells differ, and where the cells lie in a 3D model of the LGN. The
claims were written from the version of record; it has no supplement and links no
code, no figure image was opened, and the MATLAB sample code is one of the
dataset's files. Everything but the four contrast response types, for which the
paper gives no rule, and the five claims on Figure 11 could be tested. The
ON and OFF counts (87 and 98), the spontaneous rates (80.5% of units below 5
spikes/s), the spatial frequency claims (85 well-fitted units, 47.1% low-pass,
median preferred frequency 0.034 c/deg, cut-off 0.149 c/deg) and the median DSI
and OSI (0.0717 and 0.1332, the printed values) reproduce. The largest gap is in
linearity: 41.2% of units have F1/F0 above 1 against 95.6%, and the median F1/F0
is 0.86 against 13.66, which implies a scale the paper does not give. The evoked
rate (median 12.06 spikes/s against 7.3), the contrast gain and the mean C50
(0.362 against 0.51) also fail. ON cells have a lower C50 than OFF cells in all
eight readings, with means outside the tolerances, but the reported differences
in contrast gain, preferred temporal frequency, bandwidth and low50 are not
significant under any main reading. `on-off-other-properties-comparable` is
fragile, as OSI has p = 0.051 and reading the polarity at the stored centre would
make it partial, and the partial match of `fig5-low-high-pass-values` is little
evidence, as random values do as well in 17% to 18% or 33% to 34% of draws.
Round 1 found that the flicker onset rule passes most units with no response; in
reply the onset was taken from half of the presentations and the index from the
other half, which gives 95.4% to 98.5% transient units against 48% to 50% for
random spikes. Counted from stimulus onset at most 84.7% are transient, outside
the tolerance. Round 2 found sentences the outputs did not support, among them
that failed fits account for the miss of `fig1e-circular-fields`, when a refit of
every unit misses too (65.9%), which were corrected. The author asked a reader no
questions. The author's run took about 35 minutes and the notebook about 55 s.
The one failure left was in `tools/entry.py check`, which rejects the staged
`/tmp/dryad` path and passes only with `ENCORE_LOCAL_DATA` set to that folder.

Units of one session share spikes (critical): in six pairs 45% to 78% of the
smaller unit's spikes coincide within 0.5 ms with a spike of the larger unit,
where 0.5% to 1.5% would by chance, and 15 of 698 pairs share at least 20%. This
is consistent with one neuron's spikes having been sorted into two units, and
nothing in the file marks them; no outcome changed where the tests were repeated
without five of these units. The fields `c_gain` and `c_c50` are described as the
contrast gain and C50 but hold the parameters Rmax - b and h of a fit to
peak-normalised rates, and `c_c50` is above 1, beyond full contrast, in 41 units
(major). No unit has a location in the LGN or an ON or OFF label, the
reconstructed volume is not in the dataset, and temporal frequency has no fits or
derived values (major). In 42 units of six sessions the flicker phases last 1.0 s,
not 0.6 s, which the README does not say; the stored receptive field fit is
degenerate in 11 units and not marked as failed; and 137 units have direction
indices where the paper has 129, while the unit names hold 17 mouse numbers where
the paper has 20 mice, one of them with four penetrations against a stated limit
of three (all minor). In the paper, the printed 92 and 128 well-fitted units are
the numbers of stored curves with a summed squared error below 0.05, not of those
explaining 95% of the variance (83 and 104), though the same rule gives 106 units
for temporal frequency where the paper prints 58. The printed mean contrast gain
and C50 are those of the stored fit parameters over 87 of the 128 units, not of
the quantities the Methods define; the 87 were found from the printed range, so
the match suggests what was done and does not prove it. The questions put to the
paper's authors are how F1/F0 was computed and scaled, how the evoked rate was
computed, whether the difference of Gaussians was bounded, what rules defined the
tuning types, the response amplitude and the four contrast types, how the flicker
onset was found and which stimulus was used, and which units enter Figure 10C to
10F and how their polarity was read.

The author's points on the protocol: the entry check forbids the `/tmp/dryad`
path that the Dryad page tells notebooks to read; the rule against reading local
paths conflicts with staged archives in the same way; the Dryad page says staging
checks SHA-256 where this file list has only MD5, and both were recorded; the
reader's step counts a match under any listed reading as reproduced while the
author's step 1.6 adopts one reading as an assumption, and each was used in
places; some criteria give no rule for a partial match, and partial was used when
part of the finding held; it does not cover an apparent rule of the authors that
differs from the paper's wording, and the criterion was kept with their rule as a
variant; and it covers whole duplicate recordings but not units that share part
of their spikes, which were all kept, with some results repeated without five of
them.

---

Basic mouse LGN receptive field properties held up in this data, but mostly linear responses, the contrast gain and most ON/OFF differences did not. ON and OFF cells were similarly frequent, preferred spatial frequencies were low, few cells were direction or orientation selective, and most responded transiently to flicker when timed from response onset. Only 41.2% of cells responded linearly against the paper's 95.6%, probably because the paper does not give the scale of its linearity index. ON cells had a lower C50, but not the reported higher contrast gain or different temporal frequency tuning, possibly because missing ON/OFF labels had to be inferred. Cell locations within the LGN could not be tested, as none are deposited.
