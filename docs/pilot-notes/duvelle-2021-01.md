# duvelle-2021, Duvelle et al. 2021

Thirty claims reproduced on the dataset, three partially and two not
reproduced, and none is blocked; every claim is on the dataset, and no outcome
rests on an assumption. Before round 1 a reader answered the author's question
on `fig1i-time-per-box` by changing the criterion's variable from the
proportion of session time to the time per box in seconds, which moved the
claim from partially reproduced (assumed) to reproduced. The first
verification round agreed with all 35 outcomes; in reply the author read the
paper's MATLAB code, which is deposited in the dataset, ran its
`runRMANOVA.m` and `runANOVAN.m` designs, and five outcomes moved from
partially reproduced to reproduced: `fig1d-closed-door-pushes`,
`fig1fg-first-quarter`, `fig1j-speed-after-bell`, `fig2n-individual-remapping`
and `figs5-field-shift`. The second round agreed with all 35 and rated the
waveform height finding minor where the record had major, which the author
took; nothing was proposed after it, so there was no third round. It pins
version v1, the only published version. The paper, Duvelle, Grieves, Liu,
Jedidi-Ayoub, Holeniewska, Harris, Nyberg, Donnarumma, Lefort, Jeffery,
Summerfield, Pezzulo and Spiers, "Hippocampal place cells encode global
location but not connectivity in a complex space" (Current Biology 31,
1221-1233), records dorsal CA1 units with tetrodes in five rats that forage
and run to a bell-cued goal box in four connected boxes, with one door locked
(Closed-Door) or all doors locked one way (One-Way) in sessions C1 and C2, and
reports that the rats learned the changes quickly while place cells did not
remap with connectivity, kept their field number, size and rate, did not
over-represent doors, and encoded position mainly in a global frame, with
little repetition of fields across boxes and decoding accurate to box and
quadrant. The claims were written from the version of record and Documents S1
and S2; the claims writer did not read the deposited code. The dataset holds
derived rate maps, fields, cell types and behaviour tables, and the attempt
uses these deposited columns, checked against recomputation where cheap, and
does not recompute them from spikes and positions. With the paper's own
design, Table 1 rows D, E, F, G and J reproduce, and row I under the code's
Closed-Door-only design. `fig1de-one-way-learned-better` is not reproduced:
on the locked-side push rate the C1 post hoc gives p = 0.44 against the
paper's 0.0016, while the closed minus open difference gives F = 7.94, 32.53
and 7.54, the three values of Table 1, and C1 p = 0.0026, so the paper most
likely tested the difference; that question is open with a reader in
`questions/duvelle-2021.yaml`. `fig1m-correct-first-foraging` is partial, as
O2 distance 2 is significant (Holm p = 0.029). Every claim that place cells do
not respond to connectivity reproduces, many with the paper's F values (O2-C1
against O1-O2, F(1, 509) = 5.98, p = 0.015, O2-C1 higher).
`fig2n-individual-remapping` gives 13 connectivity cells and 201 stable under
the claim's seed, and 10 under each of the four further seeds, outside 13 +-
1.3, so it is marked seed sensitive, as is `figs3-no-task-remapping`; the
authors' deposited shuffle gives 13 and 205. `fig4d-limited-repetition` is
not reproduced: the Closed-Door O2 median cross-box correlation is 0.075,
outside 0.10 +- 0.01, and the data differ from the 2-field shuffle (Holm p =
0.00058). Decoding is above chance only for the correct box and quadrant
(0.232, Holm p = 0.0077). `sample-counts` is partial, its counts exact but
chi2(1) = 8.78, p = 0.003, and `tables2-cluster-quality` is partial on
waveform height. Round 1 found that the post hoc tests only approximated the
paper's anovan design, that `fig2n-individual-remapping` did not use the
deposited shuffle, that the dummy doors of Figure 3D and 3H were the author's
assumption with the code unread, and that the bell counts were not
reconciled; in reply the paper's designs were run, the code's rules for
Figure 2N were followed, and 1807 bells were counted, all 1719 trials
starting at one. Round 2 found that the ANOVA helper computed type III sums of
squares with treatment contrasts, now sum-to-zero as in anovan, and sentences
the outputs did not support, among them "seven of the eight conditions" for
`fig1m-correct-first-foraging` where five of six hold, which were corrected;
in reply the code for Figure 3D and 3H was read, its dummy doors (9 cm outside
the wall midpoints) were used, and the assumption was removed. The notebook
ran in 291 s at first, with peak memory 4.5 GB, and 464 s at the end, and the
author's work finished around 13:02 UTC. The first attempt to read the files
lost about 50 minutes to HTTP range reads through the EBRAINS data proxy that
did not finish and then failed with a 500 error; each file was then read whole
into memory through the address the proxy redirects to.

The deposited code computes Figure 4D on session O1 where the text and legend
say O2, and draws its repetition shuffles from random place cells where the
Methods use the cell's own maps; O1 gives the reported median (0.101) but
still differs from the 2-field shuffle (Holm p = 0.0075). For Figure 3D and
3H the code counts fields within 20 cm where the Methods say 25 cm, and the N
in Table 3 rows D and H (951 and 560) is a variable left over from panel C,
the number of O3 fields inside the maze, where the test's totals are 617 and
358; the code's procedure gives chi2 values of 2.14 to 3.55, not the paper's
3.59 to 8.19. The paper's chi2(1) = 0.021, p = 0.89 cannot come from 261 of
325 against 161 of 232 place cells, which give chi2(1) = 8.78, p = 0.003. The
text says O2-C1 correlations "were not different" from O1-O2 while Table 2 row
C gives p = 0.015, and Table 2 row I repeats row C. The waveform height of
place cells is 85.0 and 73.7 uV by the paper's definition and 84.7 and 74.1 by
its code, against 48.4 and 45.5 uV in Table S2, while isolation distance and
width from the same rows match; the mean over the four channels gives 51.4 and
45.2, and the readme gives no unit (minor). The deposited Fuhs matrices follow
the code's compare_maps.m, which does not mean-subtract the second map as the
Methods describe; both give the same direction across sessions. The readme
gives the push rates per second where they are per minute (minor), and
place_field_data holds 123 all-NaN rows, one per cell and session without a
field, so counting rows gives 7832 fields against the paper's 7709 (minor).
The code reads the Figure 1D and 1E O2 post hoc p from a row of multcompare
that compares two different sessions, though the correct pair also gives no
difference; it takes Closed-Door sequences only for Table 1 row I, where the
legend combines both types; and it uses sequences with at least 10 place cells
and remapping at or below the 95th percentile, where the Methods say more than
10 and lower than. Two questions are put to the paper's authors: which fields
enter the Figure S5D t test, which only the code settles, and which session's
fields define the cells near the locked door in Figure 2O, where O2 gives the
paper's 56 cells (55 here).

The author's points on the protocol: several readings with different outcomes
on a claim of absence put its rules for readings and for absence in conflict,
and the reading the paper best supports was taken with a question to a reader;
it does not say how to use partially reproduced where a criterion has no
partial clause, and the protocol's definition was used; it has no case for
the paper's code deposited inside the dataset, which was read only to settle
open details and record mismatches and not listed under `inputs`; it does not
say whether deposited maps and fields may stand in for recomputing them from
spikes, and they were used and checked where cheap; and `docs/archives/ebrains.md`
suggests fsspec range reads, which did not work through the data proxy.
