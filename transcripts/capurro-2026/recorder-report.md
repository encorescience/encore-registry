# capurro-2026, Capurro et al. 2026

Five claims reproduced on the dataset and one partially; none is not
reproduced and none is blocked. The 41 claims that pool all three of the
paper's datasets (`with_inputs`) are counted apart, with one partially
reproduced and 40 blocked, and so are the ten on datasets 1 and 2 alone (`data:
elsewhere`), with three reproduced, two partially and five blocked. All 45
blocks are `dataset_missing`: the 15 young adults of dataset 1 are not in any
open archive. Eight outcomes rest on an assumption, four on the second night of
each Sleep-EDF subject and four on the channel of each dataset 2 recording,
neither of which the paper gives. The first verification round agreed with 56
of the 57 outcomes and held that `isolated-consecutive-morphology` was blocked
too broadly, as its elderly group is complete; the author changed it to
partially reproduced. That round accepted `ds2-shorter-trains` as reproduced
only by the letter of the claims file, and the author changed it to not
reproduced; the second round agreed with the other 56 outcomes and graded this
one partially reproduced, the author proposed that, and a third round reviewed
that one claim and agreed. The attempt pins version 1.0.0. The paper, Capurro,
Radloff, Gonzalez, Gorosito, Brusco, Ramele and Forcato (PNAS Nexus,
doi:10.1093/pnasnexus/pgag108), detects slow oscillations (SOs) in the sleep
EEG of 57 young and 51 elderly adults and reports that elderly adults have more
isolated SOs and shorter SO trains, and that SO density alone does not explain
the difference. Its dataset 3 is Sleep-EDF, with 19 young and 21 elderly
adults. The claims were written from the version of record and the supplement,
without the images of Figures 2 to 4, and the paper links no analysis code. The
six claims on dataset 3 and the five on dataset 2 (OpenNeuro ds005555) could be
tested; the randomization, single-stage, sleep architecture and power claims
could not. The isolated proportion in dataset 3 is 0.592 in young and 0.8494 in
elderly adults against 0.59 and 0.87, and the claim is partial because the
elderly mean is 0.0006 below its tolerance; on the first night it would be
reproduced. Trains of length 2 are 0.679 and 0.818 of all trains, young adults
have more consecutive SOs at every threshold from 1 to 10 s and at 2 to 7 SOs
per epoch, and the group effect at mean density is 0.161 (paper 0.18). The
density by group interaction (-0.037, p = 0.034) is fragile: it is absent on
the first night (p = 0.94) and without subject SC408 (p = 0.35). In dataset 2
the isolated proportions are 0.577 and 0.806, `ds2-density-regression` is
partial because its interaction depends on the channel, and `ds2-shorter-trains`
fails only at length 7 (p = 0.073 and 0.060). That grade depends on the cutoff
of 60 noisy epochs for leaving C3, chosen after seeing the data: any cutoff from
78 to 143 keeps one recording, sub-5, on C3 and gives the full claim. The
morphology claim holds in the elderly adults, with consecutive SOs 12.3 uV
larger (paper 14.9). As a variant that decides nothing, the pooled analysis was
run on the 93 of 108 subjects whose data are public; most values are close to
the paper's, but the randomized results and the elderly awakenings are not.
Round 1 also found that the rule for readings was applied differently to the two
datasets and that one odd run in SC458 decides `ds3-isolated-higher`; its
question on the elderly awakenings exposed an error in the notebook, which had
dropped dataset 1 epochs marked as artifacts from the hypnogram, and fixing it
moved them from 11.3 to 11.8 (paper 13.5). Round 2 found that the paper's Table
S7 speaks against the cleaner channel of each recording, which the first
revision had assumed, and the author replaced it with C3, and C4 where C3 is
noisy, grading the elderly adults over all 65,536 channel choices. The beta and
Dirichlet regressions were rewritten in Python and not checked against
glmmTMB and DirichletReg, as R is not in the environment. The author asked a
reader no questions. The author's session took about 1 h, and the notebook ran
in 237 s at first and 410 s at the end. A DataCite search for the missing
recordings failed (timeout and 503), so the search covered OSF, Zenodo and
figshare only, and physionet.org timed out in round 2, so the files are now read
from PhysioNet's public S3 bucket with the same checksums.

SC4582 (subject 58, night 2) has a run of 6 minutes scored as stage 2 that holds
205 of the 412 SOs detected in the night and looks like an artifact, which the
hypnogram does not mark (major): 78% of its Fpz-Cz power lies at 0.8 to 1.2 Hz,
against 21% in the night's other stage 2 epochs, while Pz-Oz and the EOG are not
larger than usual. It moves the mean isolated proportion of the 21 elderly
adults from 0.866 to 0.849. For SC4121 (subject 12, night 1) `SC-subjects.xls`
gives a lights-off time 8.80 h after the recording starts, but the hypnogram
scores 47 minutes of sleep running up to that time without a break and on after
it, so an analysis that starts at lights off loses them (minor). The paper says
the young adults of dataset 1 are publicly available but gives no repository;
the article it cites gives raw data of its studies 1 and 2 only, and these
subjects are from its experiment 3. The 23 young and 16 elderly recordings of
dataset 2 come from 22 and 10 people, and the paper's tests treat them as
independent; the main group difference stays with one recording per person. In
the paper, the log-normal values for the randomized data are the same, digit for
digit, as those of the observed data; the Results say that the randomized data
differ for trains of length 2 and 3, where Table S3 has lengths 3 and 4; and two
printed p-values do not fit their statistics (z = 4.10 with p = 0.035, and t(25)
= 3.96 with p = 0.008). On the complete elderly group the paper's SO power is
15.7 times the value found here in stage 2, 5.8 times in SWS and 22.3 times in
REM, which is unexplained. The questions put to the paper's authors are which
night was used for each Sleep-EDF subject, which channel for each recording of
datasets 1 and 2, which epochs were excluded as artifacts and by what rule,
where the night ends, whether SO times were randomized within each stage or over
all NREM sleep, how awakenings were counted and band power computed, and how the
beta and Dirichlet regressions were set up.

The author's points on the protocol: step 1.6 adopts the best supported reading
while the claims file accepts a match under any one, and one night was used for
all dataset 3 claims; the text supports either `data_missing` or
`dataset_missing` when one of a paper's several datasets is not public, and the
second was used; `papers/datasets/capurro-2026.yaml` lists only sleep-edfx, so
ds005555 and OSF b6afs were recorded as `inputs`; the locked environment has no
R, so the two regressions were rewritten in Python and checked on simulated data
only; the task mentions wfdb but the files are EDF, so a small reader was
written; OSF has no version of a project, so version 1 of each file was used and
its SHA-256 printed; and the severity scale does not clearly cover a possible
artifact that the data cannot confirm, which was rated major.

---

The paper's main findings on aging largely held up in the Sleep-EDF recordings: elderly adults had more isolated slow oscillations and shorter trains than young adults, and the difference remained at equal slow-oscillation density. The elderly share of isolated slow oscillations fell just short of the reported value (0.849 against 0.87), most likely because of one apparent artifact that the sleep scoring does not mark. The paper's second dataset gave a similar picture, though some results there depend on an EEG channel choice the paper does not list. The findings pooled over three datasets, including the comparison with randomized slow-oscillation times, could not be tested because the young adults of the first dataset are not public.
