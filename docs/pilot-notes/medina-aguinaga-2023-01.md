# medina-aguinaga-2023, Medina-Aguinaga et al. 2023

Seven claims reproduced on the dataset, 17 partially reproduced, none not
reproduced and four blocked, all four for missing data. Four outcomes rest on an
assumption: `baseline-sham-cystometry`, `baseline-dsd-values`, `fig3b-sham-ici`
and `fig3c-sham-burst-duration-ns`. The first verification round agreed with 24
of the 28 outcomes and gave `sci-filling-phase` as partially reproduced where
the record had reproduced, and `baseline-sham-cystometry`,
`fig3cd-sham-high-parameters-reduce` and
`discussion-frequency-dependent-increase` as partially reproduced where it had
blocked; the author took the first two and kept the last two blocked, as they
depend on a blocked claim. The second round agreed with all 28, and nothing was
proposed after it, so there was no third round. It pins version 1, the only
version. The paper, Medina-Aguinaga et al., "Mid-lumbar (L3) epidural
stimulation effects on bladder and external urethral sphincter in non-injured
and chronically transected urethane-anesthetized rats" (Scientific Reports,
doi:10.1038/s41598-023-39388-9), records filling cystometry and the EMG of the
external urethral sphincter (EUS) in 8 sham and 7 transected rats, and reports
that stimulation at 300 uA lowers the voided volume and lengthens the interval
between voids (ICI) in shams, that transected rats show three patterns of
dysfunction (partial bursting, detrusor sphincter dyssynergia or DSD, and
overflow incontinence), and that the EUS follows the stimulation trains. The
claims were written from the version of record and its supplement, without the
figure images; the paper links no code and gives no rule for detecting a void,
an EUS burst, a non-voiding contraction or the opening pressure, so the burst
rule is the attempt's own. The sham ICI at 30 Hz and 300 uA is 195.3 s in 6
shams against 107.6 s at baseline, with a Sidak p of 0.0484 over all 25
combinations, but this rests on counting a cycle without a void up to the next
void, a reading the claims file does not list; under the two it does list, p is
0.55. No combination changes the sham burst duration significantly when voids
without bursts are left out; counted as 0 s, 30 and 45 Hz are significant over
the five combinations at 300 uA (smallest p 0.027). At 300 uA the EUS follows the
trains in 6 of 7 shams, and at 30 Hz the bladder pressure rises with every train
in 4 of 6. The three patterns are found with counts of 1, 6 and 2 against 1, 4
and 2, and bursting in the partial burst rat is faster than in shams (7.99
against 6.67 Hz) but short of the paper's 12 Hz. That rat's ICI at 5 Hz and 150
uA is 22.56 s against 22.45, with a ratio of volume voided to volume infused of
7.22 against 13.68. The EUS follows the trains in all six DSD type rats and both
overflow rats, while pressure rises and timed drops hold in only some of them.
At 5 Hz and 300 uA the DSD volume is 0.245 ml (paper 0.26) and the overflow
volume 0.92 ml (paper 1.03), each from one rat. The sham volume and in-out ratio
claims, and the two that depend on the ratio, are blocked. Round 1 also found
that the time to overflow had not been computed as the notebook said, that
abolished bursting dropped out of the burst duration test, that the filling
measures of the overflow rats began after their first drop, and that a void at
45 Hz and 150 uA had collected no fluid; in reply the readings were added, the
measures redone and the false void removed, which left the fall in volume of
`fig8a-partial-burst-void-volume-trend` at about 5%. The median burst duration
behind `baseline-sham-cystometry` (2.99 s, against 2.82 s at the setting used
elsewhere) was chosen after round 1 with the values known, as the record says.
Round 2 found sentences the outputs did not support, which were corrected, and
the test of the sham ICI was repeated under three stricter rules for a void,
which give p from 0.049 to 0.142 over all combinations. The author's session
took 52 minutes, and the notebook ran in about 145 s, about 110 s of them reading
17.8 GB, with peak memory about 8 GB, and in about three minutes with up to about
11 GB at the end. The first full run failed on a reused variable name, and one
development version of the loader ran out of memory; both were fixed.

No voided volume is in the dataset for 11 of the 17 rats, all 8 shams and STxF14,
STxF21 and STxF22: their recordings have no volume channel, and the balance
readings the paper says were kept in Excel are not deposited (major). The dataset
holds 9 transected rats where the paper reports data from 7, and no file says
which two were left out or which group a rat is in; the paper says that no data
were collected from the three rats missing from its 15, but full recordings with
stimulation, 117 to 181 minutes long, are there for all nine transected rats, and
only two rats of the DSD type have 300 uA where Supplemental Table 2 heads that
column N=4 (major). In IF16 the block at 2658 s is labelled 5 Hz and 300 uA, but
the pulses came at 10 Hz and evoked no EUS response, so the rat has no valid 300
uA block (major). In IF23 the blocks labelled 30 Hz at 50, 75 and 100 uA, and the
first part of the one at 150 uA, hold single pulses mostly 0.33 s apart (about 3
Hz) (major). In 9 of the 17 rats most stimulation blocks last a fixed 2 minutes
(115 to 119 trains), not one micturition cycle as in the Methods, so a choice is
needed of which void is the stimulated one (major). Stimulation frequency and
intensity are recorded only as typed keystrokes, some 30 of them incomplete or
mistyped; STxF14 has an undescribed second EUS channel, a copy with the
stimulated segments cut out, and a filtered version of it; and in subjects.xlsx
the strain RRID counts up by one from IF16 to IF21, the log file of IF14 is given
a name that does not exist, and the protocol link is a private protocols.io
address where dataset_description.xlsx gives a public DOI (all minor). In the
paper, the in-out ratio of 13.68 and volume of 1.28 ml of the partial burst rat
match the sum of two voids, the one just before stimulation and the stimulated
one (1.25 ml, ratio 13.30); the DSD volume decrease is significant in the Figure
6 legend and not in the Results; recordings are 6 weeks after injury in the
Results and twelve in the Figure 2 legend; the baseline ratio of the partial
burst rat is 1.01 and 1.27; Supplemental Table 1 gives 0 bursts per void for
shams; the 2.47 s of the partial burst rat is an inactivity in the Results and a
burst duration in the table; and spreads said to be SEM match the SD over rats in
the sham baseline. The questions put to the paper's authors are how voids,
bursts, non-voiding contractions and opening pressure were detected; how the
mixed model of Figure 3 was set up; which rats form each group and which two were
excluded and why; whether the 1.28 ml includes the void just before the
stimulation; whether the balance readings of the shams can be deposited; and
which of its two labels the 2.47 s has.

The author's points on the protocol: it asks for partial reads and no downloads,
but the Spike2 reader needs a file path and its channels are interleaved, so each
file was read whole into memory; it has no rule for a claim where some expected
values cannot be tested, which was blocked when the testable ones could not reach
the threshold for partial; a claim that depends on a blocked one must be blocked
even if half of it can be tested, and two were, with the burst half in the notes;
`measured` has no entry for a value not in the data, and it was left out for
`supptable2-sham-5hz-300ua`; criteria judged by inspection do not suit an agent,
and stated measures were used beside a look at the traces; `sci-three-patterns`
does not define partially reproduced, and the general definition was used; and it
is unclear whether `assumed` applies when a choice is open but every reading gives
the same outcome, and it was set only where the outcome or the values rest on the
choice.
