# celotto-2020, Celotto et al. 2020

Ten claims reproduced on the dataset, one partially and seven not reproduced;
none is blocked. Five outcomes rest on an assumption: `fig5-mask-counts` on an
automatic mask drawn at Otsu's level with the top 20 rows cut, where the paper
drew its mask by hand, `fig13-origin-frontal` on the anterior end being to the
left of the images, and `fig19b-simulated-speed`,
`fig19a-simulated-excitability-gaussian` and `sim-excitability-map-random` on
the Toy Model's Down firing rate, which the paper does not give, and for fig19a
on comparing with the Keta2 distribution of Figure 15b. The first verification
round agreed with 17 of the 18 outcomes and gave `fig17-simulated-spectrum` as
reproduced where the record had partially reproduced; the author took it. The
second round agreed with all 18, and nothing was proposed after it, so there
was no third round. It pins version v2, the only version with the eight sets
per mouse the paper describes (v1 has three). The paper, Celotto, De Luca,
Muratore et al., "Analysis and Model of Cortical Slow Waves Acquired with
Optical Techniques" (Methods and Protocols 3(1):14), images GCaMP6f
fluorescence through the skull over one hemisphere of two mice under ketamine
and xylazine (Keta1 and Keta2, eight sets of 1000 frames at 25 Hz each),
detects transition times, groups them into waves with WaveHunt, and reports
delta-band spectral peaks at about 1.7 and 1.9 Hz, global waves that start
mostly in the prefrontal cortex, mean speeds of 26 ± 8 and 30 ± 8 mm/s,
excitability distributions and maps, and a Toy Model driven by the
experimental transition times that reproduces the spectrum and signal and
gives 18 ± 6 mm/s. The claims were written from the version of record, which
has no supplement; the flattened text lacks equations 4 to 6, and the paper
links no code, as CaImanSWAP has no repository and WaveHunt is MATLAB code
cited to its reference 29, so every method comes from the text and nine
details are left open (O1 to O9). The spectral claims for Keta1, the similarity
of the two spectra and the small content above 3 Hz reproduce, the Keta1 peak
only in one set of eight (t8, 1.725 Hz), while no Keta2 set peaks inside 1.71
to 2.09 Hz (the average peaks at 1.3 Hz). Global waves are found in both mice,
the speeds reproduce (28.20 mm/s, SD 11.20, and 31.07 mm/s, SD 9.65, under the
main reading) and so does the frontal origin, under the assumed orientation;
with anterior to the right it fails. No reading of the units matches the
printed excitability means (29.41 and 33.93 F/Fmax per s^2 under the main
reading), the distribution is close to symmetric with the median above the
mean in 15 of 16 rows, and the map's maximum lies at the medial edge in all 16
rows. Of the Toy Model claims the spectrum reproduces in 6 of 8 Keta2 sets,
with the agreement partly built in, the signal does not (median lags 5.4 to
518.6 ms against 2.93 ms), the simulated speed is 4.75 mm/s at Down rate 1 and
8.32 mm/s at Down rate 5, and the random map is partial. Round 1 found that the
orientation decides fig13, that the fig19b outcome rests on Down rates that
may not include the paper's value, that the normalization by the absolute
maximum was missing, that lags on the edge of the fig18 search window were
reported as real, and asked for WaveHunt's final lag; printing it showed that
the reduction always stopped at a 5 ms floor in the helper without reaching
unicity, 79 (Keta1) and 61 (Keta2) of the main reading's global waves holding
a pixel twice, so the reduction now runs until unicity (final lags 0.09 to 1.8
ms), the main reading became the lag reduced inside the waves that break
unicity, and no outcome changed. A sweep of the Down rate to 100 spikes per
neuron per second was added, under which 50 and 100 meet the fig19b criterion
(18.34 ± 5.90 and 22.45 ± 8.22 mm/s) while every simulated map has structure,
and three questions went to a reader in `questions/celotto-2020.yaml` (the
Down rates, the fig13 posterior-spot test and the absolute maximum). Round 2
found sentences the outputs did not support, which were corrected. The
author's session took about 50 minutes, and the notebook ran in 4.6 minutes at
first, with peak memory about 1.9 GB, and 7.8 and 6.2 min at the end. Nothing
failed.

The data descriptor gives the image orientation two ways that disagree (major):
it says "left = caudal up = medial", and then that the images show the right
hemisphere "specular due to the camera optics", which with medial up puts the
anterior end to the left; the paper calls the imaged hemisphere the left one,
the files hold no orientation or atlas registration, and which end is anterior
decides where the waves start. Set t4 of GCaMP6f_Ketamine I holds 971 frames,
numbered 30 to 1000, with frames 1 to 29 missing. The folder listing gives
three sets per mouse where v2 holds eight, the metadata sheet lists a Ketamine
II t3 sample that does not exist, three subjects where there are two folders,
and the strain GP5.5Dkim where the paper names GP5.17, and the descriptor's
folder names do not match the folders. The pixel size is not in the files, and
the descriptor's "field of view of 5,2 mm2" for 100 x 100 pixels does not match
the paper's 50 um pixels and 5 mm x 5 mm field, so the speeds rest on the
paper's value; a 23 um pixel would put a scale of 0.46 on every speed. In the
paper, the mean excitabilities are printed as 1.0 ± 0.6 × 10^-3 s^-2 and 1.5 ±
0.5 × 10^2 s^-2, called compatible, five orders apart. Three questions are put
to the paper's authors: which end of the images is anterior, which initial lag
and reduction rule WaveHunt used with the mask level and the sets the figures
show, and what Down firing rate the Toy Model used and how the 2.93 ms shift of
Figure 18 was computed.

The author's points on the protocol: docs/archives/ebrains.md covers only
MATLAB and HDF5 files, and the RAR archives were read in memory with
`libarchive-c`; it does not say what to do when the archive metadata contradict
themselves, and the orientation was treated as a method choice, run both ways,
assumed and asked of the authors; "holds for the set or sets run" could mean
any set or every set; it does not say how to give the versions of a finding on
EBRAINS, given as v1 and v2 after checking the shared files' MD5 hashes; and
the descriptor PDF was first saved in the temporary directory to read it, then
deleted, against the rule not to download files to disk.
