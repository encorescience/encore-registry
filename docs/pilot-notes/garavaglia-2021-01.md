# garavaglia-2021, Garavaglia et al. 2021

Nine claims reproduced on the dataset, four partially, none not reproduced and
none blocked; the 17 claims that also use values from other studies or two
PhysioNet databases (`with_inputs`) are counted apart, with one partially
reproduced and 16 blocked for missing data. Four outcomes rest on an assumption:
`fig2-beta-minimum-near-one-year` and `fig4-q-deviates-at-young-ages` on one
frequency range for beta for everyone, `fig3b-alpha1-minimum-near-one-year` on
preferring neither way of locating a minimum, and `fig23-rise-in-old-age` on
counting intervals above 3 s as gaps. The first verification round agreed with
29 of the 30 outcomes and gave the alpha1 minimum as partially reproduced where
the record had reproduced; the author took it. The second round agreed with all
30 and no change was proposed after it, so there was no third round. It pins
version 1.0.0. The paper, Garavaglia, Gulich, Defeo, Thomas Mailland and Irurzun
(PLOS ONE 16(10), doi:10.1371/journal.pone.0255894), analyses 24-hour series of
the intervals between heartbeats (RR) of 154 healthy volunteers aged 1 month to
55 years, with 41 PhysioNet series and values from earlier studies, and reports
that the mean interval grows with age as one power law, that three variability
indices (SDRR, rMSSD and pNN50) rise up to about 12 years and fall afterwards,
and that the scale factors alpha and beta have a minimum near one year. The
claims were written from the version of record; the paper has no supplement and
links no code. The findings on the volunteers' own series could be tested, on
136 people. The pooled power laws, the 12-year threshold, the comparison of two
laws with a quadratic, the gender differences above 12 years and the agreement
with earlier studies could not, as the paper does not list the values it took
from its references 2, 33, 34 and 35. Mean RR rises with age (exponent 0.123 up
to 12 years, p = 3.4e-39, and 0.072 over 12, p = 0.27, which the criterion does
not require), but with the PhysioNet series added the exponent over 12 is -0.004
and the claim would be partial. All three variability indices rise and then
fall, but over 12 years, with 15 people, only the fall of rMSSD is significant
(p = 0.049). Below 12 years pNN50 is 0.0374 x^0.821 against the paper's
0.037 x^0.78, while rMSSD is 36.7 x^0.236 against 18.6 x^0.34, a difference that
no filter tried explains. Beta turns at 0.81 years and alpha2 at 0.72; alpha1
turns at 1.75 years with two joined lines and at 3.62 with a quadratic, which
fit equally well. With the upper frequency limit chosen per participant the beta
and q claims would be partial. From 30 years on beta (p = 0.008) and alpha2
(p = 0.005) rise and alpha1 does not significantly (p = 0.095), but all 13
comparison series over 60 years come from one database, so the rise cannot be
attributed to age, and it fails when only intervals above 10 s count as gaps.
Of the high-frequency exponents, alpha1 responds to the DFA polynomial degree as
the paper says and alpha0 only in part. Round 1 also asked for the outcomes to
name the frequency readings they rest on, for the small number of adults to be
stated, for results against the paper on blocked claims to be shown and for a
visible search for the literature values; in reply these were added, with power
estimates and a test of other gap thresholds, which led to the assumption on
`fig23-rise-in-old-age` being marked. Round 2 found sentences the outputs did
not support, which were corrected, and that the search had not looked inside
reference 35; its full text was then read and only plots the exponents. The
thesis that is reference 34 refused the runner's requests (HTTP 403), so whether
it tabulates values is unchecked. Two questions went to a reader in
`questions/garavaglia-2021.yaml`: whether `fig1a-rr-monotonic` should be judged
on all 195 series, and whether the claims file misreads the paper's use of line
segments for alpha1. The notebook ran in about 2 minutes at first and about 2.5
minutes at the end. The first record written was invalid YAML, which was fixed
and everything rerun.

Files 403.txt and 404.txt are the same recording, byte for byte (105,037
intervals), listed as a person of 13 years and one of 5, both of unknown sex, and
nothing in the files says which age is right or whose recording is missing
(critical); it was left out of the analyses by age, and counting it at either
age changes no outcome. Nine series have no row in `patient-info.csv`, so no age
or sex, and nine rows have no series, with nothing to say whether these are the
same people under other numbers (major). The other findings on the data are
minor. The archive says the series contain no artifacts, but 85 of 147 hold
intervals under 200 ms (804 in all, 388 of them in 4064.txt, down to 7 ms), and
successive intervals that jump by more than 20% are a median 0.75% of the
differences up to 12 years and carry 56% of their sum of squares, so rMSSD
depends on how they are treated; the jumps are not shown to be artifacts, and the
finding was rated major and lowered to minor in round 2. `patient-info.csv` lists
147 people where the paper analysed 154, with the largest gap between 12 and 30
years (9 against 15), and it has more people than the paper from 0.67 to 1 year
(14 against 12), so it is not the 154 with some left out, unless ages differ.
008.txt ends with a line holding the character @, which a numeric reader
rejects. In the paper, 28 series are said to come from reference 56, which has 18
recordings, and 13 from reference 55, which has 54, so the counts may be swapped;
the notes of Tables 7 and 9 name different source studies for the same indices;
Table 8 gives the quadratic fit of pNN50 a model mean square (56) above the total
sum of squares (46); and the text says the data of reference 35 decrease with
age, where that article reports an exponent from 10 to 50 s that rises. Four
questions are put to the paper's authors: which frequency range was used for beta
in each participant and by what rule, how the minimum of alpha1 was located,
whether intervals were filtered before rMSSD and which 116 people are in its fit
below 12 years, and whether the literature values and the list of the 41
PhysioNet recordings can be shared, with how their gaps were treated.

The author's points on the protocol: it does not say what to do with values a
paper read off other papers' figures, and they were treated as not public and
the claims blocked; the rule to count each recording once does not cover one
recording listed under two ages, which was left out with both ages shown as
variants; it gives no place for results on blocked claims, which went in one cell
tagged `variant:new-series-only`; it does not say whether series without an age
may be used where no age is needed, and they were used for the correlation of
alpha2 with beta, with the result without them shown; the PhysioNet page's
`pn_dir` advice is dated, as wfdb 7.0.0 deprecates it and needs `wfdb[cloud]`;
and the example entry uses bold in its header, against the instruction given.
