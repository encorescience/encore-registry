# xiao-2024, Xiao et al. 2024

Eight claims reproduced on the dataset, two partially, three not reproduced and
three blocked, all three for time (`other`); the twelve claims that also use
outside inputs (`with_inputs`) are counted apart and are all blocked, the seven
face-neuron claims for time and the five model claims as `not_runnable`, and
the link claim `code-db-link`, which the author added, is reproduced. No
outcome is marked as resting on an assumption. The first verification round
agreed with 28 of the 29 outcomes and gave `fig1g-fr-follows-presentation` as
not reproduced where the record had partially reproduced; the author took it,
and in the same revision tested `fig4c-no-integration`, until then blocked for
time, which was not reproduced. The second round agreed with all 29, and
nothing was proposed after it, so there was no third round. It pins version
0.240501.1912; the paper cites no version, and all five published versions
have the same 2,037 assets and byte count. The paper, Xiao, Sharma, Kreiman and
Livingstone, "Feature-selective responses in macaque visual cortex follow eye
movements during natural vision" (Nature Neuroscience, 2024), records from V1,
V2, V4, PIT, CIT and AIT of 13 macaques freely viewing natural images (679
sessions, 883 h, 4.6 million fixations), and reports that face neurons and
visually selective neurons respond to what lies at the current fixation, as
measured by return-fixation self-consistency, with a precision down to 0.25 dva
and no integration across fixations, that latencies after fixation onset are
mostly positive with limited evidence for predictive remapping, and that
image-computable models built on a ViT predict per-fixation responses and map
retinotopic RFs with no perisaccadic expansion. The claims were written from
the version of record (the open access text from Europe PMC with the Extended
Data legends) without its figures, and the paper's code was read at commit
8b0c4af, whose `db/` tables are the attempt's outside input. The scale,
presentation design and eye movement claims reproduce (fixations 275.8 +/- 48.5
ms, saccades 49.7 +/- 4.7 ms and 5.42 +/- 0.93 dva), and so do the
gaze-specificity results: 26,257 of 63,734 units (41.2%) are visually
selective, 96.4% of them have higher return than same-image self-consistency
and 65.7% significantly so, the example neuron's four values hold under all
five seeds, and current-return exceeds previous-return self-consistency after
fixation onset, and the reverse before it, in every area and within and between
presentations. `ed2bc-zeroth-vs-nonzeroth` is partial, as the same-image r is
0.276 against 0.35, and r ranges from 0.25 to 0.68 with the minimum pair count
and the reading of nonzeroth; `fig4a-spatial-precision` is partial, as in V1
and PIT the value at 0.5 dva is the highest, by less than the bootstrap m.a.d.
`fig1g-fr-follows-presentation` is not reproduced: rates rise after onset in
every area, but the criterion's separate CIs hold only in V2 and PIT, and in V1
the rise is not significant (0.018, -0.045 to 0.076) and the rate does not
return to baseline. `fig4c-no-integration` is not reproduced: return, same-image
and distant self-consistency are ordered in all 30 windows only in V4 and CIT,
and the CIs are apart in at most 17 of 30 windows; whether the claims file's
first-to-last reading of the drop fits the paper went to a reader in
`questions/xiao-2024.yaml`, though the outcome does not depend on it.
`areas-per-monkey` fails on the code's region table, which gives CIT in 9
monkeys and AIT in 8 against 8 and 7. The latency claims and the matched-saccade
control of `fig5hi-no-individual-feature-prediction` were not run in the time,
though the data allow them, and the model claims need ViT-large features whose
cache the code's README puts at about 200 GB, beyond the runner's 84 GB of free
disk, on 4 CPUs without a GPU. Round 1 found that the per-unit tests used 1,000
permutations where the code uses 10,000, that the reading of nonzeroth
fixations and the pair counts behind ed2bc were not checked, that the code's
time-course reading was not run, that the raster start time and the unit of the
presentation positions were not checked, and that sessions where no clock check
passed were kept; in reply the fig3c test moved to 10,000 permutations, the
code's reading of nonzeroth was cited and minimum-count variants added, the
code's time-course reading was run, and the raster rate became a finding. Round
2 found sentences the outputs did not support, among them that the unit counts
matched the paper (66,745 and 63,734 against 66,260) and the count of fig4c
units judged, which were corrected, and asked about Re200908, a large session
with no established clock; in reply the sessions without an established clock
were scanned over offsets of -10 to 10 s, which gave a new finding, and fig1g,
fig3h, fig4a and fig4c were run without the 11 sessions, with the same
outcomes. The author's work ran from about 02:15 to 04:07 UTC, and the notebook
took 28 minutes at first, with 1.5 GB peak memory per worker, and 44.7 min at
the end. In the first revision the first full run timed out at 60 minutes, and
the analysis was made faster and the permutation counts split before the run
that passed.

The raster files have no electrodes table, device, electrode group, array or
region, and the descriptions of the rasters and unit names are "TODO" (major),
so the region of each unit, which every per-area analysis needs, comes only from
the paper's code. In three sessions of monkey Re (Re200908, Re200911 and
Re200923; 373 min, 64 units each) neither image onsets nor fixations evoke a
response at any offset from -10 to 10 s, and the files do not show whether the
arrays were unresponsive or the rasters run on another clock than the
behaviour. The dandiset names sessions by date and time where the code names
them by date with a suffix, and 19 sessions can be matched to the code's names
only by assuming the suffixes follow time order. Some fixation positions lie
thousands of dva from the screen centre: in 22 sessions 877 saccades exceed 100
dva, up to 15,497 dva. The spike rasters give a rate of 0.001, the row spacing
in seconds, where NWB's rate is in Hz, so a 0.94-h session read as stored would
span 107 years. The presentation positions carry no unit, though their range
(-11 to 11 in x, -8.5 to 8.5 in y) is consistent with dva, and the images are
not in the dandiset but on OSF. In the paper, CIT is reported in eight monkeys
and AIT in seven, where the code's array table gives nine and eight. No
question is put to the paper's authors.

The author's points on the protocol: the seed rule expects one generator per
claim section, while one pass over the sessions serves several claims here, so
a per-session generator from the fig3b seed was used and recorded as a
deviation; permutation tests under five seeds would multiply the runtime by
five, so the extra seeds re-draw the pairs and use a t-test P; there is no
`blocked_by` reason for not implemented in time, and `other` was used; the
protocol has the author add link claims and their `depends_on` entries while
only reader runs write the claims file; the entry check that forbids reading
figures would also block reading the face-ROI PNG masks, which are data inputs;
there is no clock-check recipe for continuous free viewing, and two checks were
used; some criteria have no partial rule; `not_runnable` asks to say what was
tried, and the model was not tried; and the prompt gave a start time of 02:05
where `date -u` read 02:15.

---

The paper's central result, that feature-selective neurons from V1 to AIT respond to what lies at the current fixation during free viewing, held up: 41.2% of units were visually selective (paper 40.7%), with gaze-specific responses in every area. The evidence against integration across fixations did not reproduce as tested, holding throughout presentations only in V4 and CIT, while fine spatial precision held in most areas. Firing rates rose with each image in every area but cleared the criterion's non-overlapping confidence intervals only in V2 and PIT. The face-neuron, latency and remapping results were not run in the agent's time limit, though the data allow them, and the ViT model analyses needed more disk and compute than the runner had.
