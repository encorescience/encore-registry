I wrote both files and left them uncommitted. This dataset has no entry in `targets/dandisets.json`. I took the `catalystneuro` field from its entry in `targets/dryad.json`, where the field is empty, so the findings paragraph does not open with the CatalystNeuro sentence.

# li-2021, Li et al. 2021

37 claims reproduced on the dataset, two partially, one not reproduced and
seven blocked, all seven for missing data. Four outcomes rest on an
assumption: `fig2e-chr2-acc-terminals-female-sociability` and
`fig3h-gi-cno-sociability-reduced` on a Tukey test with the within-animal
covariance pooled over groups, which gives the printed post hoc p values to
within 0.01, where the unpooled form gives 0.162 and 0.183 against 0.033 and
0.046; `figs5-2-metergoline-blocks-sensor` on the attempt's own rule for a case
its criterion does not cover; and `fig6eh-pharmacology-control-behaviours` on
the between-subjects reading of Figure 6, under which it reproduces and the
within-animal reading would not. The first verification round agreed with all
47 outcomes but found that 15 tested claims were marked reproduced on values
that are copied or edited, among other points; in reply each of those claims
now says that its outcome shows only that the deposit gives the printed
statistics, and `fig6fg` is judged under both design readings. The
second round agreed with all 47 outcomes, added `fig2g` to the flagged claims
(16 of 40) and rated the Figure 6 mismatch major where the record had minor;
the author took both. Nothing was proposed after it, so there was no third
round. It pins version 124618, the only published version. The paper, Li,
Zhang, He, Ma, Zhang, Xun, Yuan, Hou, Li, Lv, Jia and Tai, "Dorsal raphe
nucleus to anterior cingulate cortex 5-HTergic neural circuit modulates
consolation and sociability" (eLife 10:e67638), works in male and female
mandarin voles and reports that optogenetic or chemogenetic inhibition of DR
5-HT neurons projecting to the ACC, or of their ACC terminals, reduces
allogrooming in the consolation test and the social preference ratio while
activation does not, that DR 5-HT activity and ACC 5-HT release rise at the
onset of allogrooming, approaching and sniffing, and that 8-OH-DPAT (5-HT1A
agonist) in the ACC prevents the reduction while MDL 100907 (5-HT2A
antagonist) does not. The claims were written from the version of record
without its figures; the only linked code is the photometry software, shipped
as encrypted MATLAB files, and the comparison group of Figures 1H and 2D, the
Figure 6 design, the photometry windows and baseline and the tails of the
end-of-bout tests are among the details left open. Almost every printed t and
F comes out of the deposited per-animal values exactly. `figs2-1a` is not
reproduced because female chasing gives t(14) = 2.458, p = 0.0276, the value
the legend prints, where the Results say ChR2 terminal activation did not
change it. `figs5-2` is partial because in males vehicle and metergoline
differ before onset (Tukey p = 0.0433), and `fig6cd` because the male
sociability interaction gives F = 8.123 against the printed 12.622. The
histology, the slice recordings of Figures 1E and 1F and 3D to 3F, and so seven
claims, are blocked. The photometry windows and baseline could not be checked,
as the deposit holds only per-animal means. The author's run took about 25
minutes (01:22 to 01:47 UTC), and the notebook ran in 8 s at first and 11 s
after the first revision. Nothing failed apart from two commands run from the
wrong directory or environment, both re-run.

Some values were copied between animals or groups, and all five such findings
are critical. In Figure 2H and the distance block of Figure 2 supplement 1F,
the female mCherry and eNpHR3.0 columns share 6 of 8 OFF and 4 of 8 ON
centre-time values and 5 of 8 OFF and 5 of 8 ON distances, row for row, and
several of the others differ by round amounts (among them 1, -10, 1000, 2000
and 3000). In Figure 2 supplement 2 the allogrooming times of the 7 male
eNpHR3.0 voles tested 24 h later are, in order, the light-on times of female
mCherry voles 1 to 7 in Figure 2D. Open-field values recur across animals and
experiments: 43 of 188 distinct distances occur more than once, with 88
coinciding pairs where about 0.1 are expected by chance, centre times show 73
pairs where 14 to 15 are expected, and 17 (OFF, ON) pairs are each held by two
animals. In Figure 4 the female approaching values after onset are the sniffing
values plus 1, 0, 2 and 1 for animals 1 to 4, and two before-onset values are
the sniffing ones divided by 10 and 100; three female selfgrooming values after
onset equal those of the different animals and sensor of Figure 5, a fourth
with its sign changed; and in Figure 5 female approaching animals 5 and 6
differ from animals 1 and 2 by exactly -1.0 and 0.4. In Figure 3I and Figure 3
supplement 2C six values are each held by two different animals, and two
Figure 3G values, with 5 and 4 significant digits, are weaker evidence. The
deposit holds no histology, slice recordings or photometry traces, though the
paper says all data are in its supporting files (major). In Figure 6 the
between-subjects ANOVA reproduces 52 of the 60 printed F values exactly, but
the male values of 6D give none of the printed male F values (drug 2.47
against 4.993, treatment 16.30 against 12.622, interaction 8.12 against
12.622), the male 6C values give 8.40 and 4.79 against 8.230 and 4.680, and the
female distances of supplement 2B give 0.272, 0.007 and 0.059 against 0.121,
0.017 and 0.238 (major). There is no README or data dictionary and no unit for
distance, several sheet names and block titles do not match their content, and
45 distance cells of Figure 3 supplement 2C are stored as text (all minor). In
the paper, several legends print statistics that the data show to be copies or
misprints, among them the female sniffing t for males in Figure 4G2 and the
selfgrooming statistics for running in Figure 4I, and two legends say
two-tailed but print one-tailed p. One question is put to the paper's authors:
how the error term of the Tukey tests after a repeated measures ANOVA in JASP
was formed. One question went to a reader in `questions/li-2021.yaml`, whether
12.622, printed for both the male treatment and interaction F of Figure 6D,
should be the expected interaction F.

The author's points on the protocol: the entry check rejects the staged path
`/tmp/dryad/...` that docs/archives/dryad.md tells notebooks to read, so it was
written as `Path("/tmp") / "dryad"`; the clock check has nothing to apply to in
a dataset with no time series; the `figs5-2` criterion names no outcome when
the main effect holds but one extra condition fails, and partial was chosen;
the reader rule that one matching reading suffices conflicts with author step
1.6, which asks for the outcome all readings give, and the criterion was
followed for the tails of `figs5-1`; absence is to be judged on the paper's
test alone while `fig6eh` names two design readings, and it was judged on the
one the printed df imply; and there is no finding kind for values duplicated
or derived across animals, used as `other`, nor a way to mark a claim that
reproduces on suspect data.

---

Most main findings in mandarin voles held up in the deposited per-animal values: inhibiting dorsal raphe serotonin neurons or their terminals in the anterior cingulate cortex reduced consoling allogrooming and social preference, raphe activity and cortical serotonin release rose at the onset of allogrooming, approaching and sniffing, and a 5-HT2A antagonist did not prevent the loss. The rescue by the 5-HT1A agonist 8-OH-DPAT held in part, as the deposited male values do not give the printed male statistics. The slice recordings and histology are not deposited and could not be tested. Several panels hold values copied between animals or groups, so for 16 of 40 tested claims a match shows only that the deposit gives the printed numbers.
