# farrokhi-2020, Farrokhi et al. 2020

Fourteen claims reproduced on the dataset, 19 partially reproduced, two not
reproduced and one blocked, `fig10-contra-reach-example`, as
`metadata_insufficient`, because the figure names neither session nor reach and
no reach stands out as the one drawn. 24 outcomes rest on an assumption, most
often how movement was labelled, that the ten cross-validation folds are
contiguous blocks, that each session and direction is one value in the tests, or
which hand is which in four bilateral sessions. The first verification round
agreed with all 36 outcomes, then 18 reproduced, 15 partially, two not and one
blocked, but objected that the hand names were treated inconsistently; in reply
the author exchanged the hands of sessions S1 to S4 in the base reading, which
moved `fig14-right-hand-performance`, `fig14-left-hand-performance`,
`left-right-hand-no-difference` and `fig15-right-hand-lda-pls-better` from
reproduced to partially reproduced. The second round agreed with all 36, and
nothing was proposed after it, so there was no third round. The dataset has one
release, recorded as `unversioned`. The paper, Farrokhi and Erfanian, "A
state-based probabilistic method for decoding hand position during movement from
ECoG signals in non-human primate" (J. Neural Eng. 17 026042), decodes 3-D wrist
position from 64-channel subdural ECoG over the right hemisphere of one rhesus
macaque retrieving food with the right hand (ipsilateral, 10 sessions), the left
hand (contralateral, 10) or both in turn (bilateral, 6), and reports that a
state-based decoder, which weights one linear model per movement state by the
state's probability, outperforms PLSR and a Kalman filter, that ipsilateral
movement is decoded as well as contralateral, and that LDA+PLS features improve
bilateral decoding over PLS or PCA. The claims were written from the revised
author manuscript with its 15 figures; the paper cites no supplement and links
no code, and eight details are left open (O1 to O8), each varied one at a time
from a base reading. The state-based method gives mean r 0.739 for ipsilateral
and 0.767 for contralateral movement, against 0.76 and 0.78, and the two do not
differ (p = 0.41). It has the higher r in 118 of 120 comparisons, where the
paper has all, and its gains are significant in every condition but often differ
in size: for contralateral movement the gain over PLSR is 0.046 against 0.16,
because PLSR does better here (0.721 against 0.62). For bilateral movement it is
better than both methods on both measures, and LDA+PLS is better than PLS and
PCA for both hands with gains of other sizes than the paper's. With the files'
hand names the four changed claims reproduce. With random folds the state-based
method loses its advantage in r for ipsilateral movement, and
`fig12-ipsi-performance`, `fig12-unilateral-nrms` and `fig9a-ipsi-example` are
among ten outcomes that change; the second verifier held block folds the better
choice, as neighbouring intervals overlap by 900 ms. The fall in theta-alpha and
beta power during movement reproduces, but the gamma and hfECoG rise after
movement is significant in none of eight band and paradigm pairs against the
criterion's idle baseline, which contains the slow decay of a gamma3 rise seen
after isolated movements. The better contralateral decoding from high bands
reproduces but is confounded with mains interference: against the three cleaner
ipsilateral sessions only gamma3 and hfECoG remain better. The contralateral
example of Figure 9(b) has 3 of 15 values within tolerance. Round 1 also found
that the end of a movement was any downward threshold crossing and that the
search for the number of components stopped at 40 under random folds; in reply
merged and isolated movements were tested, with at most two of eight pairs
rising, and the limit was removed. Round 2 found four sentences the outputs did
not support, which were corrected, and noted that the hand classifier might
follow movement size; a test on matched movements kept the split. The author's
first full version averaged the spectrum on 40 frequencies per band, which
misjudged the mains peak, and was replaced by an exact band mean, which changed
three outcomes. The author's run took about 2 h 20 min, and the notebook ran in
about 13 minutes at first and 19 minutes at the end.

The names of the two hands in Motion.mat are not consistent between the six
bilateral sessions (critical): a classifier of the moving hand, trained in one
session and tested in another, has a balanced accuracy of 0.65 to 0.81 among S1
to S4 and 0.65 to 0.72 between S5 and S6, but 0.20 to 0.38 across the two
groups. Trained on the unilateral sessions it agrees with the names in S5 and S6
(0.59 and 0.66) and not in S1 to S4 (0.30 to 0.40), and Figure 13, which S1
matches, draws the hands the other way round, so the names in S1 to S4 are the
likely wrong ones; results per hand that pool the six sessions mix the two
hands. The direction of Y differs between sessions (major): in ipsilateral
session 2018-05-03_(S3) Y rises in the reaches that Figure 7(a) draws falling,
in bilateral S2 and S5 it rises for both hands where the other sessions have
opposite signs, and the description does not say which way is positive. The rest
are minor. The ECoG holds 50 Hz mains interference that neither the description
nor the paper mentions, a median 2958 times the power beside it in ipsilateral
sessions against 104 in contralateral and 97 in bilateral ones. In six of the
ten ipsilateral sessions 1.9 to 13.3% of samples have at least one channel at
the limit of the recorder. The recordings last 15.12 to 17.23 min and 12.58 to
17.07 min where the description gives 15 and 12, so the paper's testing data
cannot be placed exactly. Wrist positions are described as sampled at 50 Hz, but
the time steps range from 3 to 249 ms (median 20), and the motion record runs
1.8 to 7.0 s past the end of the ECoG. The files and description give no
electrode positions, channel order or ECoG unit; the channel order is consistent
with the numbering of Figure 1(c). In the paper, the left hand's r in Z is 0.75
on Figure 14 and 0.77 on Figure 15, and the p bounds and the bands whose
information maps differ vary between sections. The questions put to the paper's
authors are how samples were labelled idle or movement, where the 1 s interval
lies, how the folds were formed and the other open details of the decoders, what
the Kalman state was, which test and unit lie behind each p-value, which mutual
information estimator was used, which session and reach Figure 10 shows with the
baseline of Figure 7, and which hand is which in the files of S1 to S4. No
question went to a reader.

The author's points on the protocol: it does not say which reading is the base
when readings disagree, and the first one the claims file lists was used; it
does not cover seeds for a random method that is only an alternative reading,
and all five were run with nothing marked seed-sensitive; it has no rule for the
testing stretch when recordings are longer than described, and the nominal
minutes were used with two alternatives; it gives no guidance on hand labels
that contradict the paper, and the file's names were kept at first with the
exchange as a variant; wrong labels count as critical but unsettled cases are
capped at major, so the hands finding was first rated major, which required no
verifier to review it; finding cells that load only what they need are
impractical with a single 5.5 GB archive; an example that cannot be identified
could be blocked as `metadata_insufficient` or `methods_underspecified`, and the
first was chosen; and numerical choices are treated as harmless where the
frequency grid was not, so a convergence check would be a useful addition.
