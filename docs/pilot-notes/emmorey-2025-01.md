# emmorey-2025, Emmorey et al. 2025

Thirty claims reproduced on the dataset, three partially and eight not
reproduced, and two blocked for missing data. Seventeen outcomes rest on an
assumption: ten on the channels searched for artifacts and the reference, five
on the d' formula (two of them also on the error term of the Tukey tests) and
two on the names of the frontal sites. Both verification rounds agreed with
all 43 outcomes and nothing was proposed after the second, so there was no
third round. It pins version 1.0.1. The paper, Emmorey, Akers, Martinez,
Midgley and Holcomb (Neuropsychologia, 2025, 109171), records EEG while 31
deaf ASL signers and 31 hearing English speakers read sentences word by word
and judge their acceptability, and reports that semantic violations give a
larger N400 in deaf readers, that verb agreement violations give a P600 in
hearing readers only, that word order violations give a P600 in both groups,
and that ERP effects go with reading comprehension in hearing readers only.
The claims were written from the author manuscript in PubMed Central, without
the figure images, so the six prefrontal and frontal sites, named only in
Figure 2, are a reading; the paper links no code. Every claim could be tested
but the two on the multiple regressions of Tables 6 and 7, which need years of
education. The semantic N400 is larger in deaf readers (-1.53 uV against -0.30
uV, p = 0.0070), the word order P600 is 1.39 uV across groups (p = 0.0001),
and the final word is more negative after all four violation types, with no
group difference. Hearing readers show the agreement P600 (+1.00 uV, p =
0.0119) and deaf readers do not, but the interaction between the groups has p
= 0.0610 against .0234 in the paper; the other three named readings give p =
0.0209 to 0.0464. The hearing group's correlation of the semantic N400 with
reading comprehension is r = .102 against .374, and no reading or variant
makes it significant. Sensitivity to agreement violations differs between the
groups (one-tailed p = 0.0471, t = 1.70 against 0.43) and correlates with
reading in hearing readers (r = .452, p = 0.0106), where the paper has
neither. The artifact threshold of 100 uV on the eye and scalp channels
rejects 8.1% of deaf and 8.8% of hearing trials, the reverse of the paper's
order (9.3% and 7.8%); 70 uV on the eye channels alone comes closer (9.6% and
7.5%) and would change nine outcomes, four for the better and five for the
worse, but the wider set was kept because the paper speaks of artifact
including eye movements and blinks. Round 1 found that this mismatch was not
mentioned, that the Tukey error term, chosen after the results were tabulated,
alone decides `dprime-semantic-double-no-difference` under the adopted d', and
that variants were missing for the two late recordings, the frontal sites and
a minimum number of trials; in reply these were run, F7 and F8 in place of F3
and F4 changing five outcomes, and the statement that most readings were fixed
before any comparison was seen was withdrawn, as no dated record shows it.
Round 2 found that the text understated how many variants change two of the
absence claims (five and six of the twelve do) and that the summary left out
the nine critical-word outcomes that a minimum number of trials changes, which
were corrected. The author asked a reader no questions. The author's run took
about 30 minutes, and the notebook takes about 90 seconds and streams about
8.6 GB. No notebook run failed; a few of the author's own scripts crashed
during development and were fixed.

Years of education are not in the dataset, which gives only the highest
degree, and this blocks the two regression claims (major). The paper calls the
deposited EEG raw, but the processing history in all 62 .set files shows a
band-pass filter of 0.01 to 30 Hz applied before deposit, the JSON sidecars
give another pass band, .1-30Hz, and the unfiltered recording is not available
(major). The ASL-SRT scores of the deaf group have a mean of 13.67 (SD 3.61)
in 30 participants where the paper's Table 1 gives 23.6 (SD 5.3), and the
column has no description, so which version or scoring it holds cannot be told
(major). The other findings on the data are minor. The events JSON file is
empty, seven columns of participants.tsv have an empty description, among them
all scores, the Group codes 1 and 2 are not explained, the channels files give
no type or unit, and the README describes a keyboard and a headset where the
paper has a gamepad. Of 136580 events, 188 have codes defined nowhere in the
dataset, eighteen sentences have no usable response code, sub-14 and sub-50
each lack a final-word code and sub-35 lacks one sentence. The dataset holds
the 62 participants analysed and does not mention the four excluded, and the
original file names mark four deaf participants with the letter N that all
hearing participants have. Two deaf-group means differ slightly from Table 1,
PPVT 197.81 against 198.1 and Reading Fluency 78.42 against 78.9. In sub-10
and sub-16 the brain response to each word comes 56 and 40 ms later than in
the others, which could be a constant offset of the event codes or a slow
response; correcting it or leaving the two out changes no outcome. In the
paper, t(60) = -1.57 is printed with p < .002 but has p = .06 one-tailed, the
Discussion gives the link between reading and sensitivity to word order
violations to hearing readers where the Results and Table 4 give it to deaf
readers, and the rejected trials (11.4, 9.3%, and 8.7, 7.8%) imply about 123
and 112 trials per participant where the design has 180. Three questions are
put to the paper's authors: how trials with artifact were found and whether
the data were re-referenced, how d' was calculated, whether the t-tests were
one-tailed and which ANOVA stands behind the Tukey tests, and whether the
final-word window was 350 to 550 or 350 to 500 ms.

The author's points on the protocol: it does not say when to choose the
adopted reading if the readings may differ; it says the rule for several
readings does not apply to claims of absence, but here the paper's own test is
underspecified, so every reading was run and one adopted as an assumption;
when all readings agree the artifact threshold is still not the paper's, and
`assumed` was left off with a deviation recorded; it does not cover blocked
claims with a possible stand-in, and the regressions were blocked with a fit
on years guessed from the degree shown and labelled as not a test; its
examples of a clock check do not fit word-by-word EEG, and the response to
each word by thirds of the session and the blinks after the cross that permits
them were used; 189 checksums are too many for the notebook's header, so a
cell prints them; and the filter history sits at the end of large `.set`
files, so byte ranges of the pinned address were read.
