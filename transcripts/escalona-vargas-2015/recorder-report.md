I wrote both files and committed nothing. `targets/dandisets.json` has no entry for PhysioNet mmgdb, so the notes have no CatalystNeuro sentence. The root has untracked files I didn't create (`.bashrc`, `.gitconfig`, `scripts` and others), which the author's report also mentioned. I left them alone, but the workflow's commit may pick them up.

`docs/pilot-notes/escalona-vargas-2015-01.md`:

# escalona-vargas-2015, Escalona-Vargas et al. 2015

Nine claims reproduced, one partially and one not reproduced, with none
blocked. Ten outcomes rest on an assumption, all but `cohort`: the paper gives
contraction detection, the center of gravity (CoG) cross-correlation and the
bootstrap only by citation, so they follow the cited papers (refs 24, 26 and
27), with per-sensor detection, centred CoGs, the removal of channels whose SD
exceeds 10 times the record's median, +y of the sensor positions up and an
envelope factor of 1.5 assumed. Both verification rounds agreed with all 11
outcomes, and nothing was proposed after the second, so there was no third
round. It pins version 1.0.0, the only version. The paper, Escalona-Vargas,
Govindan, Furdea, Murphy, Lowery and Eswaran (PLoS ONE 10(10):e0140894),
records uterine magnetomyography with the 151 channel SARA array in women at
term, splits the sensors into four quadrants, finds delays between the
quadrants' CoGs by cross-correlation and reports per-subject average speeds of
1.3 to 9.5 cm/s, faster speeds in the crossed pairs, more active segments and
more segments with delay in the lower pair Q3-Q4, and propagation in both
horizontal and vertical directions. The claims were written from the version
of record without its figures, as no PDF was supplied, so Fig 3a, which fixes
the left and right of the quadrants, was not seen; the paper links no code.
The criteria count a claim as reproduced when one combination of readings
matches, and many outcomes rest on few: the speed range on 8 of 384
combinations, all with the envelope detection, the crossed-pair differences on
56 of 384, the Fig 6a count on 84 of 192 and the Fig 6b test on 1 of 192, by
protected LSD only. The median speeds are partial, with at best five of six
within 10%, and the two high-speed outliers are not reproduced (0 of 384);
both outcomes depend on the seed, as one bootstrap combination puts all six
medians within tolerance under the seed plus 4000 and one meets every part of
the outlier claim under each of the four other seeds. With +y down the Fig 5
claim holds in 0 of 8 cases and the Fig 6b test in none. Round 1 found that the
cited detection marks 74% of sensor-windows contractile, that the orientation
was never run the other way, and that the bootstrap had been run on only 7 of
the 48 pipelines; in reply it was run on all 48 under all five seeds, which
made two outcomes seed-sensitive, +y down was added as a variant and Fisher's
LSD now requires a significant Kruskal-Wallis test. Round 2 found sentences the
outputs did not support, on the high-speed pipelines and the 7.2% of sensors
with every window marked, which were corrected. The author's run took about 2 h
5 min, and the notebook 33 min at first, with peak memory 2.1 GB, and 39 min
at the end. Nothing failed; the S3 address returns 404 for mmgdb, so the files
were read from physionet.org.

The sensor positions carry no orientation (major): neither the headers, the
project page nor figure1.png and figure2.png say which axis points to the
fundus or which side is the subject's right, so the paper's quadrants cannot be
placed on the array from the dataset alone, and with +y down the pair found
most active here is the upper one. Four of the 25 records hold unmarked
artefact channels far larger than the uterine signal, 211_37w2d MLJ3 with an
SD of 3473 pT (15,910 times the record's median channel SD) and 235_39w0d MRC2
with 9808 pT (14,994 times), though the project page describes the records as
cleaned; the finding was rated major and lowered to minor in round 2, as
keeping the channels changes no outcome. The dataset holds the processed
signals but no contraction markers, active windows or delays, so every result
rests on a re-implementation. The project page refers to SARAarray.eps and
SARAarray.tif, which are not in version 1.0.0. The 25 records match the 25
subjects of Table 1, each as long as its minutes analysed, and the 11 excluded
recordings are not deposited. Seven questions are put to the paper's authors:
how the detection threshold was applied per sensor, whether the CoG series were
centred and were 3D, the maximum lag, whether the bootstrap had to pass, where
the quadrants were split and which way the array lay, whether bad channels
were removed, and how the grand average speed was formed.

The author's points on the protocol: with this many readings the rule that one
matching combination reproduces a claim makes reproduction easy, so the count
of matching combinations was given for every claim; it does not say whether a
value from a cited paper, here ref 24's 15 s maximum lag, replaces or joins the
claims file's readings, and it was added as a third reading; seeds are set per
claim while one bootstrap feeds ten claims, so the first claim's seed was used
for the whole pipeline; it does not say which upstream pipeline reading a claim
of absence is judged on, and the cited-methods reading was used; the bootstrap
on all 48 pipelines would have taken about 45 minutes, so it was first run on 7
of them; and `wfdb` does not expose the bytes for the hash check, so the .dat
files were read with fsspec and decoded by hand.

`summaries/escalona-vargas-2015-01.md` (118 words):

Most of this paper's findings on uterine magnetomyography at term hold up in this data: subject speeds in the paper's range, propagation along horizontal and vertical quadrant pairs, faster speeds between crossed pairs, and more activity and more delayed segments in the lower quadrant pair. Several hold only under a few of 384 analysis variants, because the paper gives contraction detection and the delay method only by citation. The lower-pair findings also depend on how the sensor array lay on the body, which the dataset does not record; turned the other way, the activity result and the delay-count test fail. Median speeds matched in five of six pairs, and two high-speed outliers from the Discussion were not found.
