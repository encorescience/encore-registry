# rioult-pedotti-2015, Rioult-Pedotti et al. 2015

Twenty-one claims reproduced on the dataset and five blocked, all five for
missing data; none is partially reproduced or not reproduced. Two outcomes rest
on an assumption: `fig5a-plc-agonist-rescues-ltp-d2`, that all 11 unlabelled
columns of its workbook are raclopride + agonist recordings, and
`fig5a-plc-agonist-alone-ltp-unchanged`, that the LTP baseline is the 42
responses before induction. Both verification rounds agreed with all 26
outcomes, and no outcome was proposed for change, so there was no third round.
It pins version 2823, the only version. The paper, "Dopamine Promotes Motor
Cortex Plasticity and Motor Skill Learning via PLC Activation" (PLoS ONE,
doi:10.1371/journal.pone.0124986), reports that blocking PLC, but not PKA, in
rat motor cortex (M1) impairs learning of a reaching task and reduces LTP in
layer II/III, that PLC inhibition affects neither the learned skill nor baseline
transmission, and that a PLC agonist prevents the learning deficits and the
loss of LTP caused by D1 and D2 antagonists. The claims were written from the
text of the version of record without its figures; the text cites no supplement
and links no code, and leaves open the error term of Dunnett's test, the LTP
test and the window over which LTP is averaged. The learning and latency claims
reproduce, often with the printed F and differences, except the latencies of the
cannula experiment (Fig 2B), which are not deposited. So do the PLC and PKA
inhibitor LTP claims (117.20% and 148.45% of baseline against 160.13% in
control). LTP with raclopride alone, LTP with SCH23390 + agonist and baseline
transmission under the PKA inhibitor are blocked, as is Fig 5B, which has three
of its five conditions; those three agree with the claim. The Fig 2A learning
deficit (interaction F(16, 168) = 2.557, p = 0.0015) is judged on the file as
deposited and depends on controls shared with Fig 4B: without the 5 shared
agonist rats it would be partially reproduced with the pooled error and
reproduced with the residual error, and without all 8 shared rats not reproduced
and partially reproduced. The acute impairment of Fig 2B rests on the
interaction (p = 0.0297), with a PLC inhibitor mean only 3.18 points below
control over days 2 and 3. Round 1 found that Dryad describes the raclopride +
agonist LTP workbook as holding two groups, that the Fig 2A conclusion had to
state its dependence on the shared rats, and that the search for missing data
was narrower than the text claimed; in reply the first Fig 5A outcome above was
marked as assumed, every sheet, table and cached link was listed, and the copied
responses described below were found. Round 2 found sentences the outputs did
not support, among them the Fig 2A results without the shared rats, given for
the pooled error only, and a smallest p of 0.253 in Fig 2B that is 0.240, which
were corrected. The author asked a reader no questions. The author's work took
about 25 minutes, and the notebook ran in about 20 seconds at first and 26 s
after round 1. The only entry check failure was the staged `/tmp/` path.

Eight of the 12 control rats of the Fig 2A success table have the same 8 success
rates as rats of the raclopride experiment of Fig 4B, three of them its vehicle
controls and five in its PLC agonist group, though the paper describes the first
as infused by minipump and the second as injected on days 2 and 3; the files do
not say which experiment and treatment is right (critical). In many slice
recordings a run of responses repeats an earlier stretch of the same recording
to the last decimal, unmarked: 14 of the 31 LTP recordings, 12 of the 29
amplitude recordings and 3 of the 7 cached amplitude recordings, and in 12 LTP
recordings at least 16 of the 20 responses behind the deposited value are
copies; leaving them out changes no outcome (critical). The first session is
entered twice for every rat in the files of Fig 2A and Fig 3A, and without the
repeat the Fig 2A interaction is F(14, 147) = 2.030, p = 0.0192 (critical). Two
recordings are in both the PLC inhibitor and the raclopride + agonist amplitude
workbooks, in all 143 responses; one belongs to the inhibitor group and the
other is not settled (critical). The files lack slices with raclopride alone and
with SCH23390 + agonist, amplitudes before and after the PKA inhibitor, and the
latencies of the cannula experiment (major). LTP with the PLC agonist alone has
no sheet and survives only as Excel's cache of a linked workbook (major). The
raclopride + agonist LTP workbook holds unlabelled blocks of 5 and 6 recordings,
which Dryad describes as PLC agonist and PLC agonist + raclopride groups, while
its caption, mean and SEM treat the 11 as one group, as the paper does; if only
the last six were co-treated the mean would be 178.58%, against 162.85%, and the
claim partially reproduced. The amplitude workbook, with blocks of 7 and 6, has
the same problem (major). The Prism files have no rat identifiers, there is no
README, the unit of the latencies and the times of drug and stimulation are not
given, and averaging formulas in three slice workbooks leave out recordings or
divide by the wrong number (all minor). In the paper, the printed p-values of
Fig 5B are close to those of unpaired tests, though each recording is compared
with itself, and the latencies it calls significantly longer in all training
sessions are so by the post hoc tests in sessions 3, 4 and 6 only, with the
pooled error. The questions put to the paper's authors are which baseline was
used for the PLC agonist group of Fig 5A, which columns of the two raclopride +
agonist workbooks were co-treated, whether the 8 shared rats were infused or
injected and whether five of them had the agonist or vehicle, and whether
shorter recordings were filled up to a common length.

The author's points on the protocol: the Dryad page tells notebooks to read
`/tmp/dryad/...` while the entry check rejects any literal `/tmp/` path, so the
path was built from parts, which avoids the check, and an exception is needed;
the rule to stream the data and read no local paths contradicts staged archives,
and the Dryad page was followed; that page asks for SHA-256 where Dryad lists
only MD5 for these files, which was recorded and checked; it does not say
whether a claim with some of its conditions missing is blocked or tested in
part, and Fig 5B was blocked with the other three conditions shown; it says to
count each recording once, but the criterion fixes the paper's 9-session ANOVA,
so the claim was judged on the file as deposited with the results without the
duplicates shown; and it does not say whether data cached inside a workbook
count as part of the dataset, and they were used and recorded as a deviation.
